#!/usr/bin/env python3
"""D1: judge the logs against the predictions file version 1 (d1/D1-PREDICTIONS-v1.md). Writes RESULTS.md to stdout.
Every prediction is judged per configuration and per build (HQC-1, HQC-3, HQC-5); void and failed are kept apart (S9).
Usage: evaluate.py <log dir>"""
import glob
import hashlib
import os
import re
import sys

LOG = sys.argv[1]
CFGS = ["R-O3", "R-team", "V-O3", "V-O2", "V-team", "P-O3", "P-O2", "P-team", "V-O2nw"]
SETS = {"hqc-1": (46, 15, 3), "hqc-3": (56, 16, 5), "hqc-5": (90, 29, 5)}
rows, stops = [], []


def read(name):
    p = os.path.join(LOG, name)
    return open(p, encoding="utf-8", errors="replace").read() if os.path.exists(p) else None


def kv(line):
    toks = line.split()
    return {toks[i]: toks[i + 1] for i in range(len(toks) - 1)}


def parse(text):
    r = {}
    for line in (text or "").splitlines():
        if line.startswith("C1 "): r["C1"] = kv(line)
        elif line.startswith("K "): r["K"] = kv(line)
        elif line.startswith("A "): r[line.split()[1]] = kv(line)
        elif line.startswith("T "): r["T"] = kv(line)
        elif line.startswith(("B51 ", "B53 ", "B55 ", "B56 ")):
            t = line.split(); r[f"{t[0]} {t[1]}"] = kv(" ".join(t[1:]))
        elif line.startswith("B53a "): r["B53a"] = kv(line)
        elif line.startswith("B set"): r["Bset"] = line
    r["END"] = "END" in (text or "")
    return r


def row(check, cfg, st, predicted, observed, ok, void=False, rec=False):
    rows.append((check, cfg, st, predicted, observed,
                 "RECORDED" if rec else "VOID" if void else "PASS" if ok else "FAIL"))


def g(r, k, f):
    try:
        return int(r[k][f])
    except (KeyError, ValueError):
        return None


for cfg in CFGS:
    hdr = read(f"{cfg}-header.txt") or ""
    if cfg == "V-O2nw" and not hdr:
        continue
    c0 = "C0 avx2 yes" in hdr
    gcc = re.search(r"compiler (.*)", hdr)
    c3 = bool(gcc and " 13.3." in gcc.group(1))
    row("C0", cfg, "all", "runner reports AVX2", "yes" if c0 else "no", c0)
    row("C3", cfg, "all", "GCC 13.3.x as gcc-13", gcc.group(1) if gcc else "none", c3)
    for st, (n1, t1, m) in SETS.items():
        if f"C2_PASSED {st}" not in hdr:
            if f"BUILD_FAILED {st}" in hdr:
                row("build", cfg, st, "compiles (assumed in section 1, not a written prediction)", "build failed", False)
                if cfg == "V-O2":
                    row("7.3", cfg, st, "K: 128 wrong, every output x OR 0x80",
                        "not tested, no binary; cause not among version 1's void conditions", True, void=True)
                continue
            why = "C2 failed" if f"C2_FAILED {st}" in hdr else "not run"
            row("C2", cfg, st, "every file read matches F3", why, False)
            if "C2" in why: stops.append(f"S2 {cfg} {st}: C2 failed, configuration not run")
            continue
        row("C2", cfg, st, "every file read matches F3", "matched", True)
        R = {md: parse(read(f"{cfg}-{st}-{md}-run1.txt")) for md in ("c1k", "b", "a", "t")}
        for md in ("c1k", "b", "a", "t"):
            h = [hashlib.sha256((read(f"{cfg}-{st}-{md}-run{k}.txt") or "").encode()).hexdigest() for k in (1, 2)]
            row("C6", cfg, st, f"{md}: two runs, same log", "same" if h[0] == h[1] else "differ", h[0] == h[1] and R[md]["END"])
        bad = g(R["c1k"], "C1", "bad")
        row("C1", cfg, st, "encoder = model, 256 bytes, distinct blocks", f"bad {bad}", bad == 0)
        if bad != 0: stops.append(f"S3 {cfg} {st}: C1 failed, layout misread, predictions void")
        kw, k80 = g(R["c1k"], "K", "wrong_vs_x"), g(R["c1k"], "K", "eq_x_or_80")
        a = {f: R["a"].get(f, {}) for f in ("A1", "A2", "A3", "A4")}
        tM, tV = g(R["t"], "T", "mismatch_M"), g(R["t"], "T", "mismatch_V")
        if cfg.startswith("R-"):
            row("7.1 K", cfg, st, "0 of 256 wrong", kw, kw == 0)
            for f in a:
                mm = g(a, f, "mismatch_M")
                row(f"6.1 {f}", cfg, st, "0 mismatches with M", mm, mm == 0)
                cats = (g(a, f, "out_a"), g(a, f, "out_b"), g(a, f, "out_c"), g(a, f, "out_other"))
                want = (16256, 16256, 16256, 16256) if f == "A3" else (32512, 32512, 0, 0)
                row(f"6.2 {f}", cfg, st, f"a, b, c, other = {want}", cats, cats == want)
            row("7.1 T", cfg, st, "0 mismatches with M", tM, tM == 0)
            if tM != 0 or any(g(a, f, "mismatch_M") != 0 for f in a): stops.append(f"S6 {cfg} {st}: 6.1 or 7.1 failed")
            rv, fb = g(a, "A1", "vs_reversed"), g(a, "A1", "vs_fullbyte")
            if cfg == "R-O3":
                row("C4", cfg, st, "reversed 65024, full byte 16256", (rv, fb), (rv, fb) == (65024, 16256))
            if st in ("hqc-1", "hqc-5"):
                b = R["b"]
                for w in ("note", "zero"):
                    e = g(b, f"B51 {w}", "blocks_equal")
                    row(f"5.1 {w}", cfg, st, f"{n1} of {n1} blocks equal", e, e == n1)
                    if e != n1: stops.append(f"S4a {cfg} {st}: 5.1 failed for the {w} message, stop (b)")
                nw, fo, la, ob = (g(b, "B53 note", x) for x in ("wrong_blocks", "first", "last", "outside_B"))
                row("5.3", cfg, st, f"{t1 + 1} wrong, blocks {n1 - t1 - 1}..{n1 - 1}", (nw, fo, la, ob), (nw, fo, la, ob) == (t1 + 1, n1 - t1 - 1, n1 - 1, 0))
                sw, sm = g(b, "B53a", "single_block_wrong"), g(b, "B53a", "mismatch_model")
                row("5.3a", cfg, st, f"{n1} of {n1} single blocks wrong", (sw, sm), (sw, sm) == (n1, 0))
                zw = g(b, "B53 zero", "wrong_blocks")
                row("5.4", cfg, st, "0 wrong", zw, zw == 0)
                for w in ("note", "zero"):
                    mm = g(b, f"B55 {w}", "mismatch_model")
                    row(f"5.5 {w}", cfg, st, "0 blocks differ from M", mm, mm == 0)
                    if mm != 0: stops.append(f"S5 {cfg} {st}: 5.5 failed, stop all families, nothing public")
                z = g(b, "B56 zero", "code_decode_equals_message")
                row("5.6", cfg, st, "code_decode returns the all-zero message", z, z == 1)
                nt = g(b, "B56 note", "code_decode_equals_message")
                row("5.7 [D]", cfg, st, "code_decode output differs from the message", nt, nt == 0)
        elif cfg in ("V-O3", "V-team"):
            row("7.2a", cfg, st, "K: 0 of 256 wrong", kw, kw == 0)
            row("7.2", cfg, st, f"T: 2015744 mismatches with M, 0 with the emulation", (tM, tV), (tM, tV) == (2015744, 0), void=kw != 0)
            for f in ("A1", "A2", "A3", "A4"):
                mm, mv = g(a, f, "mismatch_M"), g(a, f, "mismatch_V")
                want = 32512 if f == "A4" else 0
                row(f"7.4 {f}", cfg, st, f"{want} mismatches with M, 0 with the emulation", (mm, mv), (mm, mv) == (want, 0))
            row("C5", cfg, st, "the width defect shows in T", tM, bool(tM))
            if not tM: stops.append(f"S7 {cfg} {st}: C5 failed")
        elif cfg == "V-O2nw":
            row("7.3 extra (recorded)", cfg, st, "outside version 1: -O2 without -Werror", (kw, k80), True, rec=True)
            for f in ("A1", "A2", "A3", "A4"):
                row(f"{f} extra (recorded)", cfg, st, "outside version 1", (g(a, f, "mismatch_M"), g(a, f, "mismatch_V")), True, rec=True)
            row("T extra (recorded)", cfg, st, "outside version 1", (tM, tV), True, rec=True)
        elif cfg == "V-O2":
            row("7.3", cfg, st, "K: 128 wrong, every output x OR 0x80", (kw, k80), (kw, k80) == (128, 256), void=not c3)
            for f in ("A1", "A2", "A3", "A4"):
                row(f"7.4 {f} (recorded)", cfg, st, "NOT PREDICTED", (g(a, f, "mismatch_M"), g(a, f, "mismatch_V")), True, rec=True)
            row("T (recorded)", cfg, st, "NOT PREDICTED", (tM, tV), True, rec=True)
        else:
            row("7.5 K", cfg, st, "0 of 256 wrong", kw, kw == 0)
            for f in ("A1", "A2", "A3", "A4"):
                mm = g(a, f, "mismatch_M")
                row(f"7.5 {f}", cfg, st, "0 mismatches with M", mm, mm == 0)
            row("7.5 T", cfg, st, "0 mismatches with M", tM, tM == 0)
            if kw != 0 or tM != 0 or any(g(a, f, "mismatch_M") != 0 for f in a):
                stops.append(f"S8 {cfg} {st}: 7.5 failed, rerun once, nothing public")

print("# D1 results against the predictions file version 1\n")
print(read("prepare.txt") or "(prepare log missing)")
n = {v: sum(1 for r in rows if r[5] == v) for v in ("PASS", "FAIL", "VOID", "RECORDED")}
print(f"\n**Rows:** {len(rows)}; PASS {n['PASS']}, FAIL {n['FAIL']}, VOID {n['VOID']}, RECORDED {n['RECORDED']} (recorded: outside version 1, or not predicted).\n")
print("**Stop rules triggered:** " + ("; ".join(stops) if stops else "none") + "\n")
print("| check | config | build | predicted | observed | verdict |\n|---|---|---|---|---|---|")
for r in rows:
    print("| " + " | ".join(str(x) for x in r) + " |")
