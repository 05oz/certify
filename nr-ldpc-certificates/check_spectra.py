#!/usr/bin/env python3
"""Low-weight spectra of the small codes by two routes that use no tree search. Standard library only.

What is checked (weights from 1 upward; "printed" means printed in arXiv:2607.04716v1):
  Table 2, row q = 3, printed 0 9 6 297 1317 21895 102864 1181970:
      this is the spectrum of the 6-layer code C(E[6],3); C(E[4],3) has 0 9 24 738 5673 74909 634113 5966145.
  Table 2, row q = 6, printed 0 6 0 87 288 5122:
      this is the spectrum of C(E[6],6); C(E[4],6) has 0 6 0 219 1518 20252.
  Table 3, rows q = 3, 6, 12 (punctured code C'(E[4],q)), as controls: every printed number of codewords
  is reproduced (by MacWilliams only).

Route 1, MacWilliams identity. The dual of C(E[r],q) is the row space of its parity-check matrix.
All of its words are listed (2^12, 2^18 or 2^24 of them), which gives the dual weight distribution
B_0, ..., B_n, and then
    A_w = 2^(-k) * sum_i B_i * K_w(i),     K_w(i) = sum_j (-1)^j C(i, j) C(n - i, w - j),
in exact integers (k is the dimension of the dual). For the punctured code the dual is the set of
words of the row space that vanish on blocks 1 and 2, with those two blocks removed.
Route 2, direct count. The number of codewords of weight w is the number of sets of w columns of
the parity-check matrix with zero sum. Every such set splits in one way into its a smallest and its
b largest columns (a = ceil(w/2)); the sets are counted by matching the sums of the two parts.
Used up to weight 6. It is the only route here for C(E[6],6), whose dual has 2^36 words.

Usage: python3 check_spectra.py <table>          (about 20 to 40 seconds)
"""
import os
import sys
import time
from bisect import bisect_left
from itertools import combinations
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)            # so that nrcode.py is found also under python -I
import nrcode as N  # noqa: E402

PRINTED_TABLE2_Q3 = [0, 9, 6, 297, 1317, 21895, 102864, 1181970]
PRINTED_TABLE2_Q6 = [0, 6, 0, 87, 288, 5122]
FOUR_LAYER_Q3 = [0, 9, 24, 738, 5673, 74909, 634113, 5966145]
FOUR_LAYER_Q6 = [0, 6, 0, 219, 1518, 20252]
PRINTED_TABLE3 = {3: [0, 45, 968, 15852, 218232, 2442557],
                  6: [0, 12, 208, 6621, 140460, 2979850],
                  12: [0, 0, 28, 540, 7980, 180720]}


def check_rows(table, layers, q):
    """Rows of the binary parity-check matrix of C(E[layers],q) as integers; bit (j-1)*q + t is the
    coefficient of x^t of block j."""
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
    return rows


def echelon_low(vectors):
    """Basis of the span in which every vector has a lowest set bit that no later-chosen vector has."""
    basis = {}
    for v in vectors:
        while v:
            low = v & -v
            if low in basis:
                v ^= basis[low]
            else:
                basis[low] = v
                break
    return basis


def macwilliams(dual_basis, n, wmax):
    """Numbers of codewords of weight 1..wmax of the code of length n whose dual has the given basis."""
    k = len(dual_basis)
    dist = [0] * (n + 1)
    dist[0] = 1
    cur = 0
    for i in range(1, 1 << k):
        cur ^= dual_basis[(i & -i).bit_length() - 1]
        dist[cur.bit_count()] += 1
    out = []
    for w in range(1, wmax + 1):
        total = 0
        for i, b in enumerate(dist):
            if b:
                total += b * sum((-1) ** j * comb(i, j) * comb(n - i, w - j) for j in range(0, min(i, w) + 1))
        if total % (1 << k):
            raise ArithmeticError("MacWilliams sum is not divisible by 2^k")
        out.append(total >> k)
    return out


def direct_counts(columns, wmax):
    """Numbers of sets of exactly w columns with zero sum, w = 1..wmax."""
    n = len(columns)
    tables = {}
    for a in range(1, (wmax + 1) // 2 + 1):
        d = {}
        for part in combinations(range(n), a):
            s = 0
            for x in part:
                s ^= columns[x]
            d.setdefault(s, []).append(part[-1])          # the largest column of the lower part
        for lst in d.values():
            lst.sort()
        tables[a] = d
    out = []
    for w in range(1, wmax + 1):
        a = (w + 1) // 2
        b = w - a
        d = tables[a]
        if b == 0:
            out.append(len(d.get(0, ())))
            continue
        count = 0
        for part in combinations(range(n), b):
            s = 0
            for x in part:
                s ^= columns[x]
            lst = d.get(s)
            if lst:
                count += bisect_left(lst, part[0])        # lower parts that end before this upper part starts
        out.append(count)
    return out


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    print("claim: the printed rows q = 3 and q = 6 of Table 2 are the spectra of the 6-layer code; the 4-layer")
    print("       code has other spectra; every printed number of codewords of Table 3 for q = 3, 6, 12 is reproduced")
    try:
        table = N.pinned_table(argv[1])
    except N.TableError as e:
        print("RESULT: FAIL (%s)" % e)
        return 1
    ok = True
    t0 = time.perf_counter()

    def report(name, got, want, method):
        nonlocal ok
        good = got == want
        ok = ok and good
        print("%s %-11s %-12s weights 1..%d: %s%s" % (
            "PASS" if good else "FAIL", name, method, len(got), " ".join(str(v) for v in got),
            "" if good else "   EXPECTED %s" % " ".join(str(v) for v in want)))

    cases = [(4, 3, FOUR_LAYER_Q3, "the 4-layer code, not the printed row"),
             (6, 3, PRINTED_TABLE2_Q3, "equals the printed row q = 3 of Table 2"),
             (4, 6, FOUR_LAYER_Q6, "the 4-layer code, not the printed row"),
             (6, 6, PRINTED_TABLE2_Q6, "equals the printed row q = 6 of Table 2")]
    for layers, q, want, remark in cases:
        nrows, nblocks = N.shape(layers)
        name = "C(E[%d],%d)" % (layers, q)
        print("%s : %s" % (name, remark))
        if nrows * q <= 24:
            basis = list(echelon_low(check_rows(table, layers, q)).values())
            if len(basis) != nrows * q:
                print("FAIL %s: the parity-check matrix does not have full rank" % name)
                ok = False
                continue
            report(name, macwilliams(basis, nblocks * q, len(want)), want, "MacWilliams")
        cols = [N.column(table, layers, q, j, t) for j in range(1, nblocks + 1) for t in range(q)]
        report(name, direct_counts(cols, 6), want[:6], "direct count")
    print("printed row q = 3 differs from the 4-layer spectrum: %s ; printed row q = 6 differs: %s" % (
        PRINTED_TABLE2_Q3 != FOUR_LAYER_Q3, PRINTED_TABLE2_Q6 != FOUR_LAYER_Q6))

    print("Table 3 (punctured 4-layer code), controls:")
    for q, want in sorted(PRINTED_TABLE3.items()):
        basis = echelon_low(check_rows(table, 4, q))
        keep = [v >> (2 * q) for low, v in basis.items() if low >= (1 << (2 * q))]
        if len(basis) != 4 * q or len(keep) != 2 * q:
            print("FAIL C'(E[4],%d): unexpected ranks %d and %d" % (q, len(basis), len(keep)))
            ok = False
            continue
        report("C'(E[4],%d)" % q, macwilliams(keep, 24 * q, len(want)), want, "MacWilliams")
    print("time %.1f s" % (time.perf_counter() - t0))
    print("RESULT: %s" % ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
