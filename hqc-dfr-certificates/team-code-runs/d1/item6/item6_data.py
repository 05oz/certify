#!/usr/bin/env python3
"""Item 6: from cases.json write, for the harness, cases-<set>.txt (one case per line: label message_hex
codeword_hex) and the model's inner codeword tables cw_m3.bin and cw_m5.bin.  The model is D1's
(d1/harness/gen_vectors.py, functions C and mem, copied unchanged): block position q = 128 copy + p, stored as bit
7 - (q & 7) of byte q >> 3; the codeword of byte x has bit q = b7 XOR parity(a AND p).
Usage: python3 -I item6_data.py cases.json OUT_DIR"""
import hashlib, json, os, sys

CASES, OUT = sys.argv[1:3]
os.makedirs(OUT, exist_ok=True)
REV = bytes(int(f"{b:08b}"[::-1], 2) for b in range(256))


def par(x):
    return bin(x).count("1") & 1


def C(x, m):
    a, b7 = x & 0x7F, x >> 7
    w = sum(1 << p for p in range(128) if b7 ^ par(a & p))
    return sum(w << (128 * c) for c in range(m))


def mem(v, m):
    return bytes(REV[b] for b in v.to_bytes(16 * m, "little"))


d = json.load(open(CASES))
print("cases.json sha256", hashlib.sha256(open(CASES, "rb").read()).hexdigest())
for m in (3, 5):
    data = b"".join(mem(C(x, m), m) for x in range(256))
    open(os.path.join(OUT, f"cw_m{m}.bin"), "wb").write(data)
    print(f"cw_m{m}.bin {len(data)} bytes sha256 {hashlib.sha256(data).hexdigest()}")
for s, v in d["sets"].items():
    lines = "".join(f"{c[0]} {c[1]} {c[2]}\n" for c in v["cases"])
    p = os.path.join(OUT, f"cases-{s.lower()}.txt")
    open(p, "w").write(lines)
    print(f"{os.path.basename(p)} {len(v['cases'])} cases sha256 {hashlib.sha256(lines.encode()).hexdigest()}")
