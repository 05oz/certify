#!/usr/bin/env python3
"""Item 6: read the logs of the item6-run job and decide P1 to P4 of d1/item6/PREDICTIONS-item6-v1.md.
Usage: python3 -I item6_eval.py LOG_DIR CASES_JSON. Exit 0 only if every prediction holds."""
import json, os, re, sys

L, CJ = sys.argv[1:3]
d = json.load(open(CJ))
ok_all = True


def verdict(name, ok, detail):
    global ok_all
    ok_all &= bool(ok)
    print(f"{name}: {'PASS' if ok else 'FAIL'}  {detail}")


for s, v in d["sets"].items():
    tag = s.lower()
    n1, want = v["n1"], len(v["cases"])
    c2 = open(os.path.join(L, f"{tag}-C2.txt")).read() if os.path.exists(os.path.join(L, f"{tag}-C2.txt")) else ""
    m = re.search(r"C2 column git-06567cc files (\d+) mismatched (\d+)", c2)
    verdict(f"{s} P1 (C2)", m and m.group(2) == "0", m.group(0) if m else "no C2 line")
    runs = []
    for r in (1, 2):
        p = os.path.join(L, f"{tag}-run{r}.txt")
        runs.append(open(p).read() if os.path.exists(p) else "")
    t = runs[0]
    rows = re.findall(r"^I6 (\S+) rs_equal (\d) blocks_equal (\d+) of (\d+)$", t, re.M)
    labels = [c[0] for c in v["cases"]]
    complete = [r[0] for r in rows] == labels and "\nEND" in t
    bad_rs = [r[0] for r in rows if r[1] != "1"]
    bad_bl = [r[0] for r in rows if int(r[2]) != n1 or int(r[3]) != n1]
    verdict(f"{s} P2 (reed_solomon_encode equals our codeword)", complete and not bad_rs,
            f"{len(rows)} of {want} cases ran; mismatches {len(bad_rs)} {bad_rs[:5]}")
    verdict(f"{s} P3 (code_encode blocks equal the model's codewords)", complete and not bad_bl,
            f"{len(rows) - len(bad_bl)} of {want} cases with {n1} of {n1} blocks; others {bad_bl[:5]}")
    verdict(f"{s} P4 (run 1 equals run 2)", runs[0] != "" and runs[0] == runs[1], "byte-identical logs")
    for lab in ("best", "v0211"):
        r = [x for x in rows if x[0] == lab]
        if r:
            print(f"  {s} {lab}: rs_equal {r[0][1]}, blocks {r[0][2]} of {r[0][3]}")
print("ITEM 6:", "ALL PREDICTIONS HOLD" if ok_all else "A PREDICTION FAILED")
sys.exit(0 if ok_all else 1)
