#!/usr/bin/env python3
"""D1 control C2: every file the compiler read for a team translation unit (the gcc -MD lists, headers included) has
the SHA-256 that F3 records for the configuration's commit (column git-06567cc for R and V, git-85777a6 for P); the P
list contains src/common/ct_opaque.h. Exit status 1 stops the configuration (stop rule S2).
Usage: check_deps.py <build dir> <tree> <SHA256-by-commit.json> <column>"""
import glob
import hashlib
import json
import os
import sys

B, T, J, COL = sys.argv[1:5]
ref = json.load(open(J))[COL]
root = os.path.realpath(T)
seen = {}
for d in sorted(glob.glob(os.path.join(B, "*.d"))):
    deps = open(d).read().replace("\\\n", " ").split(":", 1)[1].split()
    for p in deps:
        rp = os.path.realpath(p)
        if rp.startswith(root + os.sep):
            seen[os.path.relpath(rp, root)] = hashlib.sha256(open(rp, "rb").read()).hexdigest()
bad = sorted(p for p, h in seen.items() if ref.get(p) != h)
if COL == "git-85777a6" and "src/common/ct_opaque.h" not in seen:
    bad.append("src/common/ct_opaque.h (not read)")
for p in sorted(seen):
    print(f"  {p} {seen[p]} {'OK' if ref.get(p) == seen[p] else 'MISMATCH'}")
print(f"C2 column {COL} files {len(seen)} mismatched {len(bad)}")
sys.exit(1 if bad or not seen else 0)
