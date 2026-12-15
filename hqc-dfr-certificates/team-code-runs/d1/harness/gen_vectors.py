#!/usr/bin/env python3
"""D1: the model's codeword table, case data and expected outputs for harness.c (predictions file version 1,
d1/D1-PREDICTIONS-v1.md). The model is that of d1/scripts/model_checks.py and d1/scripts/emulate_and_assert.py, which
the predictions file names with their hashes: block position q = 128 copy + p in the specification's block order,
stored in memory as bit 7 - (q & 7) of byte q >> 3 of the block; the codeword of byte x has bit q = b7 XOR
parity(a AND p). For a received block y, t[i] = dist(y, C(i)) - d, i = 0..127. M(y): the lowest i with the largest
|t|, top bit set when t > 0 (the byte minimising distance, then low 7 bits). D_W: L = min(max|t| - 1, W), the lowest
i with |t| > L, top bit by the same sign. W = 1 << (5 + m/2) for V (F1), 1 << (6 + m/2) for P (F2).
Every count is checked against the hashed results before the files are written.
Usage: python3 -I gen_vectors.py <out dir> <dir with HQC-1.cert.json, HQC-5.cert.json, model-results.json,
emulation-results.json>"""
import hashlib
import json
import os
import sys

OUT, DATA = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
REV = bytes(int(f"{b:08b}"[::-1], 2) for b in range(256))
PAIRS = [s for s in range(1, 256) if s & 0x7F]
MR = json.load(open(os.path.join(DATA, "model-results.json")))["checks"]
ER = json.load(open(os.path.join(DATA, "emulation-results.json")))
manifest = {}


def par(x):
    return bin(x).count("1") & 1


def C(x, m):
    a, b7 = x & 0x7F, x >> 7
    w = sum(1 << p for p in range(128) if b7 ^ par(a & p))
    return sum(w << (128 * c) for c in range(m))


def mem(v, m):
    return bytes(REV[b] for b in v.to_bytes(16 * m, "little"))


def cbit(q):
    return 8 * (q >> 3) + 7 - (q & 7)


XORHI = [[bytes((a7 ^ u) | hi for a7 in range(128)) for hi in (0, 0x80)] for u in range(128)]


def outputs(dd, d, W):
    """256 output bytes, one per byte a, for y = C(a) XOR F, given dd[u] = w(F XOR C(u)) for u = 0..127."""
    h = [abs(x - d) for x in dd]
    mx = max(h)
    L = mx - 1 if W is None else min(mx - 1, W)
    U = [u for u in range(128) if h[u] > L]
    if len(U) == 1:
        u = U[0]
        t0 = dd[u] - d
        return XORHI[u][1 if t0 > 0 else 0] + XORHI[u][1 if t0 < 0 else 0]
    out = bytearray(256)
    for a7 in range(128):
        idx = min(a7 ^ u for u in U)
        t0 = dd[a7 ^ idx] - d
        out[a7] = idx | (0x80 if t0 > 0 else 0)
        out[a7 | 0x80] = idx | (0x80 if t0 < 0 else 0)
    return bytes(out)


def ndiff(x, y):
    return sum(map(int.__ne__, x, y))


def write(name, data):
    open(os.path.join(OUT, name), "wb").write(data)
    manifest[name] = hashlib.sha256(data).hexdigest()


for m in (3, 5):
    d = 64 * m
    CW = [C(x, m) for x in range(256)]
    Vw, Pw = 1 << (5 + m // 2), 1 << (6 + m // 2)
    write(f"cw_m{m}.bin", b"".join(mem(CW[x], m) for x in range(256)))
    exp = {k: bytearray(range(256)) for k in "MVP"}  # K: y = C(a); every model returns a
    mism = {"V": {"K": 0}, "P": {"K": 0}}
    fam_bytes = bytearray()
    for fam in ("A1", "A2", "A3", "A4"):
        cats, mv, mp = {}, 0, 0
        for s in PAIRS:
            S = [q for q in range(2 * d) if CW[s] >> q & 1]
            if fam == "A1":
                F = S[: d // 2]
            elif fam == "A2":
                F = S[d // 2:]
            else:
                F = []
                for c in range(m):
                    Sc = [q for q in S if 128 * c <= q < 128 * (c + 1)]
                    F += Sc[:32] if fam == "A3" else Sc[:31] + [Sc[32]]
            Fi = sum(1 << q for q in F)
            fam_bytes += mem(Fi, m)
            dd = [(Fi ^ CW[u]).bit_count() for u in range(128)]
            oM, oV, oP = outputs(dd, d, None), outputs(dd, d, Vw), outputs(dd, d, Pw)
            exp["M"] += oM
            exp["V"] += oV
            exp["P"] += oP
            mv += ndiff(oV, oM)
            mp += ndiff(oP, oM)
            t = 5 if (s & 0x7F) == 0x40 else 6
            for a in range(256):
                o = oM[a]
                c = "a" if o == a else "b" if o == a ^ s else (
                    "a^0x80^2^t" if fam == "A3" and o == a ^ 0x80 ^ (1 << t) else "other")
                cats[c] = cats.get(c, 0) + 1
        assert cats == MR[f"m={m} {fam} outputs over 65024 ordered pairs"], (m, fam, cats)
        mism["V"][fam], mism["P"][fam] = mv, mp
    write(f"fam_m{m}.bin", bytes(fam_bytes))
    col = [[CW[u] >> q & 1 for u in range(128)] for q in range(2 * d)]
    slist = bytearray()
    tbad = mv = mp = 0
    ident = bytes(range(256))
    for s in PAIRS:
        S = [q for q in range(2 * d) if CW[s] >> q & 1]
        slist += b"".join(cbit(q).to_bytes(2, "little") for q in S)
        gt = bytes(a ^ s for a in range(256))
        eq = bytes(a if (a & 0x7F) < ((a ^ s) & 0x7F) else a ^ s for a in range(256))
        dd = [CW[u].bit_count() for u in range(128)]
        for w in range(d + 1):
            if w:
                cq = col[S[w - 1]]
                dd = [dd[u] - 1 if cq[u] else dd[u] + 1 for u in range(128)]
            oM, oV, oP = outputs(dd, d, None), outputs(dd, d, Vw), outputs(dd, d, Pw)
            exp["M"] += oM
            exp["V"] += oV
            exp["P"] += oP
            tbad += ndiff(oM, ident if w < d // 2 else gt if w > d // 2 else eq)
            mv += ndiff(oV, oM)
            mp += ndiff(oP, oM)
    assert tbad == 0, ("T", m, tbad)
    mism["V"]["T"], mism["P"]["T"] = mv, mp
    for k, W in (("V", Vw), ("P", Pw)):
        assert mism[k] == ER[f"m={m} {k} (W = {W}) mismatches of D_W against M"], (m, k, mism[k])
    write(f"slist_m{m}.bin", bytes(slist))
    for k in "MVP":
        write(f"exp_{k}_m{m}.bin", bytes(exp[k]))
    print(f"m={m}: family outputs and the D_W mismatch counts equal the hashed results: {mism}")

for name, m, n1, k, t1 in (("HQC-1", 3, 46, 16, 15), ("HQC-5", 5, 90, 32, 29)):
    cert = json.load(open(os.path.join(DATA, f"{name}.cert.json")))
    msg = bytes.fromhex(cert["message_hex"])
    code = bytes.fromhex(cert["results"]["rs_codeword_hex"])
    assert len(msg) == k and len(code) == n1
    d = 64 * m
    CW = [C(x, m) for x in range(256)]
    supp = [q for q in range(2 * d) if CW[0x7F] >> q & 1]
    E = sum(1 << q for q in supp[-(d // 2):])
    B0, B1 = n1 - t1 - 1, n1 - 1
    oE = outputs([(E ^ CW[u]).bit_count() for u in range(128)], d, None)
    exp_note = bytes(oE[c] if B0 <= i <= B1 else c for i, c in enumerate(code))
    exp_zero = bytes(oE[0] if B0 <= i <= B1 else 0 for i in range(n1))
    exp_single = bytes(oE[c] for c in code)
    assert oE[0] == 0 and exp_single == bytes(c ^ 0x7F for c in code)
    assert [i for i in range(n1) if exp_note[i] != code[i]] == list(range(B0, B1 + 1))
    write(f"partb_{name}.bin", bytes([m, n1, k, t1, B0, B1]) + msg + code + mem(E, m) + exp_note + exp_zero + exp_single)
    print(f"{name}: part (b) data written; B = {B0}..{B1}")

json.dump(manifest, open(os.path.join(OUT, "manifest.json"), "w"), indent=1, sort_keys=True)
print("files:", len(manifest))
