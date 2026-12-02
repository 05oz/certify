#!/usr/bin/env python3
"""Write rows 1..NR and columns 1..NB of the 6 x 28 table file as a matrix file for qcdfs.c:
"NR NB" on the first line, then one line "r b v" per table entry (r and b counted from 0, v the
exponent). Standard library only.

Usage: python3 mk_tri.py <table 6x28> <NR> <NB> <out.tri>
       4 26 gives the 4-layer code, 5 27 the 5-layer code, 6 28 the 6-layer code (unpunctured).
With qcdfs option "-d -1", bit (b, t) is the coefficient of x^t of block b + 1 in the notation of
arXiv:2607.04716. The punctured 4-layer code needs mk_punct_tri.py instead.
"""
import hashlib
import sys

TABLE_SHA256 = "188e5c37425d31eb88bf6bec71d3207a8ed43a662ccac96df0fc14b41239bdd2"


def main(argv):
    if len(argv) != 5:
        print(__doc__)
        return 2
    raw = open(argv[1], "rb").read()
    digest = hashlib.sha256(raw).hexdigest()
    lines = raw.decode("ascii").split("\n")
    rows, cols = (int(v) for v in lines[0].split())
    table = [[int(v) for v in lines[1 + i].split()] for i in range(rows)]
    nr, nb = int(argv[2]), int(argv[3])
    if (rows, cols) != (6, 28) or not (1 <= nr <= 6 and 1 <= nb <= 28):
        print("table must be 6 x 28, NR <= 6, NB <= 28")
        return 2
    out = ["%d %d" % (nr, nb)]
    for r in range(nr):
        for b in range(nb):
            if table[r][b] >= 0:
                out.append("%d %d %d" % (r, b, table[r][b]))
    text = "\n".join(out) + "\n"
    with open(argv[4], "w", encoding="ascii") as f:
        f.write(text)
    print("table sha256 %s (%s)" % (digest, "as expected" if digest == TABLE_SHA256 else "NOT THE EXPECTED TABLE"))
    print("wrote %s: %d monomials ; sha256 %s" % (argv[4], len(out) - 1, hashlib.sha256(text.encode("ascii")).hexdigest()))
    return 0 if digest == TABLE_SHA256 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
