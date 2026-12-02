#!/usr/bin/env python3
"""Checks the finite facts that the two short arguments of the note use. Standard library only.

The note argues (section 3):
  (A) d(C'(E[4],q)) <= d(C'(E[6],q))        (projection to the first 26 blocks; inequality (7) of the paper);
  (B) d(C'(E[4],q)) <= d(C'(E[4],2q))       (reduction modulo x^q + 1; Theorem 3, part 3, of the paper).
They use three facts about the table and one about the codes:
  T1  block 2 has no entry in row 2; block 1 has entries in rows 1 and 2; block 2 has one in row 1;
  T2  rows 1 to 4 have no entry in columns 27 and 28;
  T3  inside rows 1 to 6, column 27 has one entry (exponent 0, row 5) and column 28 one (exponent 0, row 6);
  P   a word of C(E[4],q) or C(E[6],q) that vanishes on blocks 3 and higher is zero.
P follows from T1 to T3 by hand. This script reads T1 to T3 off the table and also confirms P by
exact rank computations for every lifting size of the set: the 2q columns of blocks 1 and 2 have
rank 2q. It then checks, for every bit of the 4-layer code and every doubling q -> 2q:
  F1  the checks of a bit at size 2q, folded (check k added to check k + q), are the checks of the
      folded bit at size q;
  F2  the two bits t and t + q together have the doubled checks of the bit t at size q.
F1 and F2 are what argument (B) uses. Last, it prints the lengths and dimensions.

Usage: python3 check_facts.py <table>
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)            # so that nrcode.py is found also under python -I
import nrcode as N  # noqa: E402


def row_space_rank(table, layers, q):
    """Rank of the binary parity-check matrix of C(E[layers],q): its rows as integers over the bits."""
    nrows, nblocks = N.shape(layers)
    rows = [0] * (nrows * q)
    for j in range(1, nblocks + 1):
        for t in range(q):
            m = N.column(table, layers, q, j, t)
            bit = 1 << ((j - 1) * q + t)
            while m:
                low = m & -m
                rows[low.bit_length() - 1] |= bit
                m ^= low
    return N.gf2_rank(rows)


def fold(m, layers, q):
    """Add check k and check k + q inside every row of a set of checks at size 2q."""
    out = 0
    for i in range(layers):
        part = (m >> (i * 2 * q)) & ((1 << (2 * q)) - 1)
        out |= ((part & ((1 << q) - 1)) ^ (part >> q)) << (i * q)
    return out


def double(m, layers, q):
    """Repeat every row of a set of checks at size q twice, to size 2q."""
    out = 0
    for i in range(layers):
        part = (m >> (i * q)) & ((1 << q) - 1)
        out |= (part | (part << q)) << (i * 2 * q)
    return out


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    print("claim: the table facts T1 to T3, fact P, and the identities F1 and F2 hold")
    try:
        table = N.pinned_table(argv[1])
    except N.TableError as e:
        print("RESULT: FAIL (%s)" % e)
        return 1
    ok = True
    t1, t2, t3 = N.table_facts(table)
    print("T1 %s (rows 1, 2 against blocks 1, 2: entries %s and %s) ; T2 %s ; T3 %s" % (
        t1, table[0][:2], table[1][:2], t2, t3))
    ok = ok and t1 and t2 and t3
    entries = [sum(1 for v in row if v >= 0) for row in table]
    print("entries per row: %s ; rows 5 and 6 touch blocks %s and %s" % (
        entries, [j + 1 for j in range(28) if table[4][j] >= 0], [j + 1 for j in range(28) if table[5][j] >= 0]))
    print("fact P and dimensions (exact ranks over GF(2)):")
    for q in N.SIZES:
        line = []
        for layers in (4, 6):
            nrows, nblocks = N.shape(layers)
            rp = N.gf2_rank([N.column(table, layers, q, j, t) for j in (1, 2) for t in range(q)])
            rh = row_space_rank(table, layers, q)
            ok = ok and rp == 2 * q and rh == nrows * q
            line.append("%d layers: blocks 1, 2 rank %d of %d, rank H %d of %d, C [%d, %d], C' [%d, %d]" % (
                layers, rp, 2 * q, rh, nrows * q, nblocks * q, nblocks * q - rh, (nblocks - 2) * q, nblocks * q - rh))
        print("   q = %3d : %s ; %s" % (q, line[0], line[1]))
    print("F1 and F2, every bit of the 4-layer code:")
    for q in N.SIZES[:-1]:
        bad1 = bad2 = 0
        for j in range(1, 27):
            for t in range(2 * q):
                if fold(N.column(table, 4, 2 * q, j, t), 4, q) != N.column(table, 4, q, j, t % q):
                    bad1 += 1
            for t in range(q):
                pair = N.column(table, 4, 2 * q, j, t) ^ N.column(table, 4, 2 * q, j, t + q)
                if pair != double(N.column(table, 4, q, j, t), 4, q):
                    bad2 += 1
        print("   %3d -> %3d : F1 fails for %d of %d bits ; F2 fails for %d of %d bits" % (
            2 * q, q, bad1, 26 * 2 * q, bad2, 26 * q))
        ok = ok and bad1 == 0 and bad2 == 0
    print("RESULT: %s" % ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
