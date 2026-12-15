# D1 predictions, section 2 and part (b), on an independent model of the duplicated RM(1,7) inner code.
# Block position q = 128*copy + p, p = 0..127 in the specification's block order (the order in which its ExpandAndSum
# reads a copy; note, sec. 3). In bytes, position 128c + 8j + k is bit 7 - k of byte 16c + j (the port's layout; the HQC
# v5.1.0 C encoder writes the same bytes: 0x55555555 for message bit 0, ... ; control C1 confirms at run time).
# Codeword of byte x: bit q is b7 XOR parity(a AND p).
# Model decoder M(y): the byte x minimising (dist(y, C(x)), x AND 0x7F). Cross-check: the repository's port of the
# specification pseudocode (tie_rule_check.py at tag v0.21.1, our own released code; never the HQC team's code).
import sys, json, hashlib, importlib.util
OUT = sys.argv[1]
spec = importlib.util.spec_from_file_location("trc", f"{OUT}/note/tie_rule_check.py"); trc = importlib.util.module_from_spec(spec); spec.loader.exec_module(trc)
assert trc.build_field()
par = lambda x: bin(x).count("1") & 1
REV = [int(f"{b:08b}"[::-1], 2) for b in range(256)]
def as_bytes(v, m): return bytes(REV[b] for b in v.to_bytes(16 * m, "little"))
def C(x, m):
    a, b7 = x & 0x7F, x >> 7
    w = sum(1 << p for p in range(128) if b7 ^ par(a & p))
    return sum(w << (128 * c) for c in range(m))
def nearest(y, CW):
    dist = [(y ^ CW[z]).bit_count() for z in range(256)]; dm = min(dist)
    return dm, [z for z in range(256) if dist[z] == dm]
def M_of(N):
    best = min(N, key=lambda x: x & 0x7F); assert [x & 0x7F for x in N].count(best & 0x7F) == 1; return best
R = {"checks": {}}
for m in (3, 5):
    d = 64 * m; CW = [C(x, m) for x in range(256)]; key = f"m={m}"
    assert all(CW[x].bit_count() == (0 if x == 0 else 2 * d if x == 0x80 else d) for x in range(256))
    layout_ok = all(as_bytes(CW[x], m) == bytes(trc.drm_encode_block(x, m)) for x in range(256))
    R["checks"][f"{key} encoder equals the repository's port of RM.Encode, all 256 bytes"] = layout_ok
    pairs = [s for s in range(1, 256) if s & 0x7F]
    for fam in ("A1", "A2", "A3", "A4"):
        sizes, outs, rev, full, a3rule, port_agree = {}, {}, 0, 0, 0, 0
        for s in pairs:
            S = [q for q in range(2 * d) if CW[s] >> q & 1]
            if fam == "A1": F = S[: d // 2]
            elif fam == "A2": F = S[d // 2:]
            else:
                F = []
                for c in range(m):
                    Sc = [q for q in S if 128 * c <= q < 128 * (c + 1)]; assert len(Sc) == 64
                    F += Sc[:32] if fam == "A3" else Sc[:31] + [Sc[32]]
            Fi = sum(1 << q for q in F); assert Fi.bit_count() == d // 2
            _, Z = nearest(Fi, CW); sizes[len(Z)] = sizes.get(len(Z), 0) + 1
            if fam == "A3":
                t = 5 if (s & 0x7F) == 0x40 else 6
                a3rule += sorted(Z) == sorted({0, s, 0x80 ^ (1 << t), s ^ (1 << t)})
            for a in range(256):
                b = a ^ s; N = [a ^ z for z in Z]; Mx = M_of(N)
                tag = "a" if Mx == a else "b" if Mx == b else ("a^0x80^2^t" if fam == "A3" and Mx ^ a == 0x80 ^ (1 << (5 if (s & 0x7F) == 0x40 else 6)) else "other")
                outs[tag] = outs.get(tag, 0) + 1
                if fam == "A1":
                    rev += max(N, key=lambda x: x & 0x7F) != Mx; full += min(N) != Mx
                if a % 37 == 0:  # sample: the ported pseudocode decoder on the same word
                    y = as_bytes(CW[a] ^ Fi, m)
                    port_agree += trc.drm_decode_block(list(y), m) == Mx
        R["checks"][f"{key} {fam} tie sizes |N| over 254 differences"] = sizes
        R["checks"][f"{key} {fam} outputs over 65024 ordered pairs"] = outs
        if fam == "A3": R["checks"][f"{key} A3 N = {{a, b, a^0x80^2^t, b^2^t}}, t = 6 except 5 when (a^b)&0x7F = 0x40"] = f"{a3rule} of 254 differences"
        if fam == "A1": R["checks"][f"{key} C4 on A1: reversed tie order mismatches / full-byte order mismatches"] = [rev, full]
        R["checks"][f"{key} {fam} ported pseudocode decoder agrees with M (sampled a = 0, 37, ..., 222 for every difference)"] = port_agree
    tbad = 0
    for s in pairs:
        S = [q for q in range(2 * d) if CW[s] >> q & 1]; Fi = 0
        for w in range(d + 1):
            if w: Fi |= 1 << S[w - 1]
            _, Z = nearest(Fi, CW)
            want = [0] if w < d // 2 else [s] if w > d // 2 else sorted([0, s])
            tbad += sorted(Z) != want
    R["checks"][f"{key} T: N(y) = {{a}} for w < d/2, {{b}} for w > d/2, {{a, b}} at w = d/2; differences x weights that fail"] = tbad
# Part (b): the note's two messages, E = the repository's tie pattern in the last t1 + 1 blocks.
for name, (n1, k1, t1, m), hexmsg in (("HQC-1", (46, 16, 15, 3), "f570f07678ee76f77df3f66c7afd76f8"), ("HQC-5", (90, 32, 29, 5), "79fffc707273f77878f7787476f6f0fdf4fc7577fae16a6367e76b78fee47ee3")):
    cert = json.load(open(f"{OUT}/note/{name}.cert.json")); CW = [C(x, m) for x in range(256)]
    assert cert["message_hex"] == hexmsg
    code = list(bytes.fromhex(cert["results"]["rs_codeword_hex"])); assert len(code) == n1
    assert code == trc.rs_codeword_by_division(list(bytes.fromhex(hexmsg)), n1, k1, trc.G_PRINTED[name])
    E = sum(1 << P for P in trc.tie_pattern(m)); assert E.bit_count() == 32 * m and E & ~CW[0x7F] == 0
    B = list(range(n1 - t1 - 1, n1)); rows, wrong_note, wrong_zero, port_ok = [], [], [], 0
    for i in range(n1):
        e = E if i in B else 0
        for msg_code, wl in ((code[i], wrong_note), (0, wrong_zero)):
            y = CW[msg_code] ^ e; _, N = nearest(y, CW); Mx = M_of(N)
            if Mx != msg_code: wl.append(i)
            if msg_code == code[i] and i in B:
                rows.append({"block": i, "c_i": f"{code[i]:02x}", "low7": code[i] & 0x7F, "N(y_i)": [f"{x:02x}" for x in sorted(N)], "M(y_i)": f"{Mx:02x}", "wrong": Mx != code[i]})
                port_ok += trc.drm_decode_block(list(as_bytes(y, m)), m) == Mx
    R[name] = {"B": [B[0], B[-1]], "min low7 over all n1 symbols": min(x & 0x7F for x in code),
               "5.3 note message: wrong blocks == B": wrong_note == B, "wrong count (note message)": len(wrong_note),
               "5.4 all-zero message: wrong blocks": len(wrong_zero), "ported decoder agrees on the B blocks": f"{port_ok} of {len(B)}", "table_5_2": rows}
txt = json.dumps(R, indent=1); open(f"{OUT}/model/model-results.json", "w").write(txt)
print(json.dumps({k: v for k, v in R.items() if k == "checks"}, indent=1))
for nm in ("HQC-1", "HQC-5"): print(nm, {k: v for k, v in R[nm].items() if k != "table_5_2"}, "first rows:", R[nm]["table_5_2"][:2])
print("results sha256", hashlib.sha256(txt.encode()).hexdigest(), "script sha256", hashlib.sha256(open(sys.argv[0], "rb").read()).hexdigest())
