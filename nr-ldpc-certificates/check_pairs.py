#!/usr/bin/env python3
"""No codeword of weight 4 or less in the punctured 4-layer code C'(E[4],q), by a complete elementary
count over all pairs of transmitted bits. Standard library only. No tree search and no pruning.

A set T of transmitted bits (blocks 3 to 26) is a word of C'(E[4],q) exactly when the sum of its
columns of the 4q x 26q matrix lies in the span V of the 2q columns of blocks 1 and 2 (then blocks 1
and 2 can be filled in). Let g(x) be the remainder of the column of bit x modulo V: the one vector
of the coset of V that is zero at every pivot of an echelon basis of V. The map g is linear, so
    T is a word of C'  <=>  the remainders g(x), x in T, add up to zero.
Hence, with n = 24q transmitted bits:
    weight 1  <=>  some g(x) = 0;
    weight 2  <=>  g(x) = g(y) for some x != y;
    weight 3  <=>  g(x) + g(y) = g(z) for distinct x, y, z;
    weight 4  <=>  g(x) + g(y) = g(z) + g(u) for two different pairs.
One pass over all n(n-1)/2 pairs decides all four. When there is no word of weight 1 or 2 the same
pass counts the words of weight 3 and 4 exactly (each is met three times).

Run for q = 12 (control: Table 3 of arXiv:2607.04716 prints 28 and 540 words of weight 3 and 4),
q = 24 (control: none up to weight 4), q = 48 and q = 96: no word of weight 4 or less. With the
explicit word W48 of certs/words.json this gives d(C'(E[4],48)) = 5.

Usage: python3 check_pairs.py <table> [q ...]        (default: 12 24 48 96; a few seconds)
"""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)            # so that nrcode.py is found also under python -I
import nrcode as N  # noqa: E402

EXPECT = {12: [0, 0, 28, 540], 24: [0, 0, 0, 0], 48: [0, 0, 0, 0], 96: [0, 0, 0, 0]}


def remainders(table, q):
    """g(x) for every transmitted bit, and the rank of the columns of blocks 1 and 2."""
    pivots = {}
    for j in (1, 2):
        for t in range(q):
            v = N.column(table, 4, q, j, t)
            while v:
                top = v.bit_length() - 1
                if top in pivots:
                    v ^= pivots[top]
                else:
                    pivots[top] = v
                    break
    order = sorted(pivots, reverse=True)

    def remainder(v):
        for p in order:                    # highest pivot first; a basis vector has no bit above its pivot
            if (v >> p) & 1:
                v ^= pivots[p]
        return v

    return [remainder(N.column(table, 4, q, j, t)) for j in range(3, 27) for t in range(q)], len(pivots)


def count_up_to_4(g):
    """[number of words of weight 1, 2, 3, 4]; the last two are exact only if the first two are 0."""
    n = len(g)
    n1 = sum(1 for v in g if v == 0)
    seen = {}
    for v in g:
        seen[v] = seen.get(v, 0) + 1
    n2 = sum(m * (m - 1) // 2 for m in seen.values())
    where = {}
    for idx, v in enumerate(g):
        where.setdefault(v, idx)
    hits3 = 0
    sums = {}
    for i in range(n):
        gi = g[i]
        for j in range(i + 1, n):
            s = gi ^ g[j]
            k = where.get(s)
            if k is not None and k != i and k != j:
                hits3 += 1
            sums[s] = sums.get(s, 0) + 1
    hits4 = sum(m * (m - 1) // 2 for m in sums.values())
    if n1 == 0 and n2 == 0:
        if hits3 % 3 or hits4 % 3:
            raise ArithmeticError("counts are not multiples of 3")
        return [0, 0, hits3 // 3, hits4 // 3], True
    return [n1, n2, hits3, hits4], False


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    sizes = [int(v) for v in argv[2:]] or [12, 24, 48, 96]
    print("claim: C'(E[4],q) has no codeword of weight 4 or less for q = 24, 48, 96 (q = 12: 28 and 540 of weight 3 and 4)")
    try:
        table = N.pinned_table(argv[1])
    except N.TableError as e:
        print("RESULT: FAIL (%s)" % e)
        return 1
    ok = True
    for q in sizes:
        t0 = time.perf_counter()
        g, rank = remainders(table, q)
        counts, exact = count_up_to_4(g)
        good = rank == 2 * q and exact and (q not in EXPECT or counts == EXPECT[q])
        ok = ok and good
        n = len(g)
        print("%s q = %3d : rank of blocks 1, 2 = %d of %d ; %d transmitted bits, %d pairs ; codewords of weight 1, 2, 3, 4: %s%s  [%.1f s]" % (
            "PASS" if good else "FAIL", q, rank, 2 * q, n, n * (n - 1) // 2, counts,
            "" if q not in EXPECT else " (expected %s)" % EXPECT[q], time.perf_counter() - t0))
    print("RESULT: %s" % ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
