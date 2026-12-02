#!/usr/bin/env python3
"""Low-weight codewords of C(E[4],Z) whose block support lies inside a given set S of blocks,
that is, of the code C(E[4]^S, Z) of arXiv:2607.04716 (Section 4.2). Standard library only.

It reuses the search of lowweight_search.py (same folder) unchanged, with every bit outside the
blocks of S forbidden from the start and anchors taken only in S. The argument for completeness
is the one given there, applied to the columns of S alone.

Usage: python3 restricted_search.py <table> <Z> <wmax> <b,b,...> [--expect w:n,...]
       blocks are numbered from 1, for example 5,8,9,15,18,25,26
"""
import hashlib
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lowweight_search as L  # noqa: E402


def main(argv):
    if len(argv) < 5:
        print(__doc__)
        return 2
    path, Z, wmax = argv[1], int(argv[2]), int(argv[3])
    blocks = sorted(set(int(b) for b in argv[4].split(",")))
    expect = {}
    if "--expect" in argv:
        for item in argv[argv.index("--expect") + 1].split(","):
            w, n = item.split(":")
            expect[int(w)] = int(n)
    tab, digest = L.load_table(path)
    code = L.Code(tab, "core4", Z, "poly")
    print("claim: complete list of the codewords of weight <= %d of C(E[4],%d) supported on blocks %s" % (wmax, Z, blocks))
    print("search module sha256 %s" % hashlib.sha256(open(L.__file__, "rb").read()).hexdigest())
    print("table sha256 %s (%s)" % (digest, "as expected" if digest == L.TABLE_SHA256 else "NOT THE EXPECTED TABLE"))
    ok = digest == L.TABLE_SHA256
    srch = L.Search(code, wmax, selfcheck=1009, quiet=True)
    allowed = 0
    for b in blocks:
        allowed |= ((1 << Z) - 1) << ((b - 1) * Z)
    t0 = time.process_time()
    for b in blocks:
        jb = b - 1
        srch.anchor_block = jb
        F = allowed >> (jb * Z) << (jb * Z)          # allowed bits in blocks >= the anchor block
        x0 = jb * Z
        F ^= srch.BIT[x0]
        srch.sup[0] = x0
        sig = srch.G[x0]
        p0, p1, p2 = srch.planes_from_scratch(sig)
        srch.visit(sig, p0, p1, p2, F, wmax - 1, 1)
    counts, reps = srch.counts()
    print("search: %d nodes ; cpu %.1f s" % (srch.nodes, time.process_time() - t0))
    for w in sorted(counts):
        print("  weight %2d: %d codewords (%d anchored words listed)" % (w, counts[w], reps[w]))
    if counts:
        dmin = min(counts)
        ex = [bits for (jb, bits, extra) in srch.records if len(bits) == dmin][0]
        print("RESULT: the lightest nonzero codeword on these blocks has weight %d (%d codewords), for example %s" % (
            dmin, counts[dmin], L.fmt_word(code, ex)))
    else:
        print("RESULT: no nonzero codeword of weight <= %d on these blocks" % wmax)
    for w, n in sorted(expect.items()):
        good = counts.get(w, 0) == n
        print("expected %d codewords of weight %d: %s" % (n, w, "agrees" if good else "DISAGREES"))
        ok = ok and good
    print("exit status %d" % (0 if ok else 1))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
