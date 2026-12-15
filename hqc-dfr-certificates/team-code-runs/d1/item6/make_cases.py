#!/usr/bin/env python3
"""Item 6 (task 12 fix 6): write cases.json, the messages and the Reed-Solomon codewords of OUR encoder that the
runner compares with the HQC team's reed_solomon_encode and code_encode (v5.1.0, src/ref).
Run once, on the laptop, before the predictions file is hashed:
    python3 -I make_cases.py VERIFIER BRACKET_DIR CERT_DIR > cases.json
VERIFIER is verify_hqc_lb.py of v0.21.1 (SHA-256 pinned below); BRACKET_DIR holds HQC-x.best.cert.json; CERT_DIR
holds the two certificates of v0.21.1.  Per set: best (the revision's message, with its certificate's codeword),
v0211 (HQC-1 and HQC-5: v0.21.1's message, a control), zero, unit-u for every bit u of the message, and rand-i,
64 messages from a fixed LCG.  Every codeword is recomputed with the verifier's rs_encode and must equal the
certificate's where there is one."""
import hashlib, json, os, sys, types

PIN = "6c74f80a02d4616fe3cdbd59d2a0e65952107c4bcac259048d511107311c7185"
vpath, bdir, cdir = sys.argv[1:4]
raw = open(vpath, "rb").read()
assert hashlib.sha256(raw).hexdigest() == PIN, "verifier hash"
V = types.ModuleType("verify_hqc_lb")
V.__file__ = vpath
exec(compile(raw, vpath, "exec"), V.__dict__)


def lcg(seed):
    s = seed
    while True:
        s = (s * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
        yield s >> 56


out = {"verifier_sha256": PIN, "sets": {}}
for setname in ("HQC-1", "HQC-3", "HQC-5"):
    S = V.SPEC[setname]
    n1, k1 = S["n1"], S["k1"]
    g = V.RS_GEN_PRINTED[setname]
    assert g == V.rs_generator_from_roots(S["t1"])
    enc = lambda m: bytes(V.rs_encode(list(m), n1, k1, g))
    cases = []
    cert_files = [("best", os.path.join(bdir, setname + ".best.cert.json"))]
    if setname != "HQC-3":
        cert_files.append(("v0211", os.path.join(cdir, setname + ".cert.json")))
    for lab, p in cert_files:
        c = json.load(open(p))
        m = bytes.fromhex(c["message_hex"])
        cw = bytes.fromhex(c["results"]["rs_codeword_hex"])
        assert len(m) == k1 and enc(m) == cw, (setname, lab)
        cases.append([lab, m.hex(), cw.hex(), os.path.basename(p) + " sha256 " + hashlib.sha256(open(p, "rb").read()).hexdigest()])
    z = bytes(k1)
    assert enc(z) == bytes(n1)
    cases.append(["zero", z.hex(), bytes(n1).hex(), "all-zero message"])
    for u in range(8 * k1):
        m = bytearray(k1)
        m[u >> 3] = 1 << (u & 7)
        cases.append(["unit-%d" % u, m.hex(), enc(m).hex(), "bit %d of byte %d" % (u & 7, u >> 3)])
    r = lcg({"HQC-1": 1, "HQC-3": 3, "HQC-5": 5}[setname] + 20261204)
    for i in range(64):
        m = bytes(next(r) for _ in range(k1))
        cases.append(["rand-%d" % i, m.hex(), enc(m).hex(), "lcg"])
    out["sets"][setname] = {"n1": n1, "k1": k1, "cases": cases}
json.dump(out, sys.stdout, indent=1)
sys.stdout.write("\n")
