#!/usr/bin/env python3
"""block_s3.py: design task 10.  Exact S3 for one inner block and the third-order upper bound on Pr[G].

    python3 -I block_s3.py --selftest     enumeration at h = 2 and h = 4, and the other tests of this file
    python3 -I block_s3.py SET            the stage 2 table of a parameter set, with its checks against the frozen code

Setting (design steps U1 and U3).  A block has 4h positions, d = 2h.  G_k = {s_k >= h or j - s_k >= h}, k = 1..K,
with s_k = |e & x_k| and j = |e|.  For j < d the two alternatives of G_k are disjoint, so with nu the number of
G_k that hold, S1 = E[nu], S2 = E[C(nu,2)] and S3 = E[C(nu,3)] are sums, over sign choices, of numbers of patterns
that put at least h errors into each chosen half.

S3.  A triple k < l < m is dependent if k xor l xor m = 0 and independent otherwise.
  Dependent (K(K-1)/6 triples; 2667 for K = 127).  x_k and x_l cut the block into four cells of size h, and the six
  halves x_k, ~x_k, x_l, ~x_l, x_m, ~x_m are the six pairs of cells.  Of the eight sign choices four are stars
  (three pairs through one cell) and four are triangles (the three pairs inside three cells).
  Independent (the other C(K,3) - K(K-1)/6 triples; 330708).  The three words cut the block into eight cells of
  size h/2, the corners of a cube; every sign choice is three faces through one corner and all eight counts are equal.
      C(4h,j) S3 = dependent * 4 * (star + triangle) + independent * 8 * cube          for j < d, exactly.

Bound.  For every integer i >= 1:   Pr[G] <= S1 - (2 (2i-1) S2 - 6 S3) / (i (i+1)),
because the right side is E[f(nu)] with f(0) = 0 and f(nu) - 1 = (nu-1)(nu-i)(nu-i-1) / (i (i+1)) >= 0 for nu >= 1.
The subtracted term grows from i to i+1 exactly when i S2 < S2 + 3 S3, so the best integer is i = 1 + ceil(3 S3 / S2).
With i = K-1 the bound is at most the second-order bound S1 - 2 S2 / K of the frozen code, since 3 S3 <= (K-2) S2.

Counting.  A polynomial in the weight is one Python integer with slots of fixed width.  Every coefficient met is a
number of distinct patterns on at most 4h positions, hence at most 2^(4h); a slot has 4h + 16 bits, so no slot
overflows.  Each counter takes three thresholds: (h,h,h) is the count wanted, and thresholds 0 turn the same code
into counts the frozen verifier already has (all patterns, one half, two halves), which is checked at full size."""
import sys

if sys.version_info < (3, 12) or not sys.flags.isolated or sys.flags.optimize:
    sys.exit("run as  python3 -I block_s3.py ...  (Python 3.12 or later, isolated mode, without -O)")
import os
import time
from fractions import Fraction
from math import comb, log2

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import bracket_lib as B                  # pins the verifier by SHA-256 before anything runs
import bracket_upper as U

V = B.V
_TABLE = {}


# ---------------------------------------------------------------- packed polynomials
def cl(t, top):
    return 0 if t < 0 else top if t > top else t


def slot(nb):
    return 8 * (nb // 8 + 2)


def tails(size, sb):
    """T[t] = sum over i >= t of C(size,i) x^i for t = 0..size, and T[size+1] = 0"""
    T = [0] * (size + 2)
    for t in range(size, -1, -1):
        T[t] = T[t + 1] + (comb(size, t) << (t * sb))
    return T


def unpack(z, sb, nb):
    """coefficients 0..nb; to_bytes raises OverflowError if the polynomial has a higher degree"""
    w = sb // 8
    zb = z.to_bytes((nb + 1) * w, "little")
    return [int.from_bytes(zb[j * w:(j + 1) * w], "little") for j in range(nb + 1)]


# ---------------------------------------------------------------- the three counters (lists over the weight j = 0..4h)
def star_w(h, t):
    """four cells A, B, C, D of size h: patterns with iA + iB >= t[0], iA + iC >= t[1], iA + iD >= t[2]"""
    nb = 4 * h
    sb = slot(nb)
    T = tails(h, sb)
    z = 0
    for a in range(h + 1):
        z += (comb(h, a) * T[cl(t[0] - a, h + 1)] * T[cl(t[1] - a, h + 1)] * T[cl(t[2] - a, h + 1)]) << (a * sb)
    return unpack(z, sb, nb)


def tri_w(h, t):
    """four cells of size h: patterns with iA + iB >= t[0], iA + iC >= t[1], iB + iC >= t[2]; D is free"""
    nb = 4 * h
    sb = slot(nb)
    T = tails(h, sb)
    ch = [comb(h, i) for i in range(h + 1)]
    z = 0
    for a in range(h + 1):
        for b in range(max(0, t[0] - a), h + 1):
            z += (ch[a] * ch[b] * T[cl(max(t[1] - a, t[2] - b), h + 1)]) << ((a + b) * sb)
    return unpack(z * T[0], sb, nb)


def cube_w(h, t):
    """eight cells of size g = h/2 at the corners of a cube; s_i = errors in the face b_i = 1.
       Patterns with s_1 >= t[0], s_2 >= t[1], s_3 >= t[2].
       Cell weights: u (111), p12 (110), p13 (101), p23 (011), q1 (100), q2 (010), q3 (001), z (000).
         q1 >= t[0] - (u + p12 + p13),   q2 >= (t[1] - u - p12) - p23,   q3 >= (t[2] - u - p13) - p23.
       F(A2, A3) = sum over p23 of C(g,p23) x^p23 Tail(A2 - p23) Tail(A3 - p23) is symmetric and depends on A2 and A3
       only through their values clipped to [0, 2g+1]; it is built once per unordered clipped pair."""
    B.need(h % 2 == 0, "h is even")
    g, nb = h // 2, 4 * h
    sb = slot(nb)
    T = tails(g, sb)
    cg = [comb(g, i) for i in range(g + 1)]
    TT = [[0] * (g + 2) for _ in range(g + 2)]                   # TT[a][b] = Tail(a) Tail(b); index g+1 is zero
    for a in range(g + 1):
        for b in range(a, g + 1):
            TT[a][b] = TT[b][a] = T[a] * T[b]
    rows = {}
    for c2 in range(2 * g + 1):                                  # c2 = u + p12, c3 = u + p13
        for c3 in range(2 * g + 1):
            key = tuple(sorted((cl(t[1] - c2, 2 * g + 1), cl(t[2] - c3, 2 * g + 1))))
            if key[1] > 2 * g:
                continue                                         # a threshold that p23 and q cannot meet
            row = rows.setdefault(key, {})
            for u in range(max(0, c2 - g, c3 - g), min(g, c2, c3) + 1):
                tau = c2 + c3 - u                                # u + p12 + p13
                if t[0] - tau <= g:
                    row[tau] = row.get(tau, 0) + cg[u] * cg[c2 - u] * cg[c3 - u]
    H = {}
    for (A2, A3), row in rows.items():
        if row:
            F = 0
            for p in range(g + 1):
                x = TT[cl(A2 - p, g + 1)][cl(A3 - p, g + 1)]
                if x:
                    F += (cg[p] * x) << (p * sb)
            for tau, wgt in row.items():
                H[tau] = H.get(tau, 0) + wgt * F
    z = 0
    for tau, poly in H.items():
        z += (poly * T[cl(t[0] - tau, g + 1)]) << (tau * sb)
    return unpack(z * T[0], sb, nb)


SHAPES = (("star", star_w), ("triangle", tri_w), ("cube", cube_w))


# ---------------------------------------------------------------- the bound
def triples(K):
    """(dependent, independent) triples k < l < m of 1..K, K = 2^m - 1"""
    dep = K * (K - 1) // 6
    return dep, comb(K, 3) - dep


def value(n1, n2, n3, i):
    """S1 - (2 (2i-1) S2 - 6 S3) / (i (i+1)) on the numerators"""
    return n1 - Fraction(2 * (2 * i - 1) * n2 - 6 * n3, i * (i + 1))


def best_i(n2, n3):
    """1 + ceil(3 S3 / S2)"""
    return 1 - (-3 * n3) // n2 if n2 else 1


def identities(h, tabs):
    """the three counters at thresholds 0 and h against the frozen counts.  Returns (all equal, the counts at
       (h,h,h), this file's count of one half, this file's count of two halves), the last three for j = h..d-1."""
    T1, B1, Q2 = tabs
    d, nb = 2 * h, 4 * h
    allp = [comb(nb, j) for j in range(nb + 1)]
    one = [(B1[i] + T1[i]) // 2 for i in range(h)]               # patterns with s >= h for one half
    ok = all((B1[i] + T1[i]) % 2 == 0 for i in range(h))
    full = {}
    for name, fn in SHAPES:
        ok &= fn(h, (0, 0, 0)) == allp
        for t in ((h, 0, 0), (0, h, 0), (0, 0, h)):
            ok &= fn(h, t)[h:d] == one
        for t in ((h, h, 0), (h, 0, h), (0, h, h)):
            ok &= fn(h, t)[h:d] == Q2
        full[name] = fn(h, (h, h, h))[h:d]
    return ok, full, cube_w(h, (h, 0, 0))[h:d], cube_w(h, (h, h, 0))[h:d]


def third_table(h, K, tabs):
    """(g, info): g[j] for j = 0..4h is a number of weight-j patterns that is at least |G|, as a Fraction:
       0 below h (exact), C(4h,j) from d on, and min(C(4h,j), third-order count with the best integer i) between.
       Same shape as bracket_upper.g_table(h, K, tabs, "upper"), which it never exceeds."""
    if (h, K) in _TABLE:
        return _TABLE[(h, K)]
    T1, B1, Q2 = tabs
    d, nb = 2 * h, 4 * h
    B.need(K >= 3 and K * (K - 1) % 6 == 0 and len(T1) == len(B1) == len(Q2) == h, "K and the frozen tables fit h")
    dep, ind = triples(K)
    ok, full, single, pair = identities(h, tabs)
    B.need(ok, "the counters of block_s3 at thresholds 0 and h equal the frozen counts")
    N1 = [2 * K * x for x in single]
    N2 = [4 * comb(K, 2) * x for x in pair]
    B.need(N1 == [K * (B1[i] + T1[i]) for i in range(h)] and N2 == [4 * comb(K, 2) * q for q in Q2],
           "S1 and S2 of block_s3 equal the frozen code's")
    N3 = [dep * 4 * (full["star"][i] + full["triangle"][i]) + ind * 8 * full["cube"][i] for i in range(h)]
    second, ds = U.g_table(h, K, tabs, "upper"), U.g_table(h, K, tabs, "ds")
    g, ibest = [], []
    for j in range(nb + 1):
        C = comb(nb, j)
        if not h <= j < d:
            g.append(Fraction(0 if j < h else C))
            continue
        n1, n2, n3 = N1[j - h], N2[j - h], N3[j - h]
        B.need(0 <= 3 * n3 <= (K - 2) * n2 and 2 * n2 <= (K - 1) * n1, "0 <= 3 S3 <= (K-2) S2 and 2 S2 <= (K-1) S1")
        i = best_i(n2, n3)
        v = value(n1, n2, n3, i)
        B.need(1 <= i <= K - 1 and v <= value(n1, n2, n3, i + 1) and (i == 1 or v <= value(n1, n2, n3, i - 1)),
               "i is the best integer")
        B.need(min(C, n1 - Fraction(2 * n2, K)) == second[j], "second-order count of block_s3 equals the frozen upper table")
        x = min(Fraction(C), v)
        B.need(ds[j] <= x <= second[j], "Dawson-Sankoff count <= third-order count <= second-order count")
        g.append(x)
        ibest.append(i)
    info = dict(h=h, K=K, dependent=dep, independent=ind, N1=N1, N2=N2, N3=N3, star=full["star"],
                triangle=full["triangle"], cube=full["cube"], i_best=ibest, second=second, ds=ds)
    _TABLE[(h, K)] = (g, info)
    return g, info


def block_record(g, info):
    """the fields of a stage 2 record that describe the block table (integers and strings only)"""
    return {"h": info["h"], "K": info["K"], "j_first": info["h"], "dependent_triples": info["dependent"],
            "independent_triples": info["independent"], "i_best": info["i_best"], "S3_sha256": V.digest(info["N3"]),
            "table_sha256": V.digest([x.numerator for x in g] + [x.denominator for x in g])}


def rm7_triples():
    """RM(1,7) as the verifier encodes it: weights 64, pairs meet in 32, the code is linear, a dependent triple has
       an empty common part and an independent triple meets in 16.  By inclusion and exclusion the four cells of a
       dependent triple then have 32 positions each and the eight cells of an independent triple 16 each; with mult
       copies that is h and h/2."""
    cb = [V.codeword_bits(k) for k in range(128)]
    ok = all(cb[k].bit_count() == 64 for k in range(1, 128))
    dep = ind = 0
    for k in range(1, 128):
        for l in range(k + 1, 128):
            kl = cb[k] & cb[l]
            ok &= kl.bit_count() == 32 and cb[k ^ l] == cb[k] ^ cb[l]
            for m in range(l + 1, 128):
                n = (kl & cb[m]).bit_count()
                if k ^ l ^ m:
                    ind += 1
                    ok &= n == 16
                else:
                    dep += 1
                    ok &= n == 0
    return ok and (dep, ind) == triples(127) == (2667, 330708)


def hqc_table(setname):
    """the stage 2 table of a parameter set: code facts first, then the counts"""
    S, d, h, nb, N = B.sizes(setname)
    tabs = B.tabs_for(setname)                                   # frozen: inner code facts and exact block counts
    B.need(rm7_triples(), "RM(1,7): 2667 dependent and 330708 independent triples with cells of 32 and 16 positions")
    return third_table(h, 127, tabs)


# ---------------------------------------------------------------- enumeration tests (task 10)
def cells_check(h):
    """all 2^(4h) patterns on explicit cells: each counter, for every threshold triple from {0, 1, h-1, h, h+1}"""
    g, nb = h // 2, 4 * h
    cell4 = [((1 << h) - 1) << (c * h) for c in range(4)]
    cell8 = [((1 << g) - 1) << (c * g) for c in range(8)]
    face = [sum(cell8[c] for c in range(8) if (c >> i) & 1) for i in range(3)]
    hist = {"star": {}, "triangle": {}, "cube": {}}
    for e in range(1 << nb):
        j = e.bit_count()
        a, b, c, dd = [(e & m).bit_count() for m in cell4]
        s = [(e & m).bit_count() for m in face]
        for name, key in (("star", (a + b, a + c, a + dd, j)), ("triangle", (a + b, a + c, b + c, j)),
                          ("cube", (s[0], s[1], s[2], j))):
            hist[name][key] = hist[name].get(key, 0) + 1
    vals = sorted({0, 1, h - 1, h, h + 1})
    ok = True
    for t in [(x, y, z) for x in vals for y in vals for z in vals]:
        for name, fn in SHAPES:
            want = [0] * (nb + 1)
            for (s0, s1, s2, j), n in hist[name].items():
                if s0 >= t[0] and s1 >= t[1] and s2 >= t[2]:
                    want[j] += n
            ok &= fn(h, t) == want
    return ok


def code_check(m, mult):
    """RM(1,m) repeated mult times, every pattern of weight h..d-1: S1, S2, the dependent and the independent part of
       S3 are exact; |G| is at most the bound for every i, the best i is the best, and the table lies between the
       Dawson-Sankoff count and the frozen second-order count."""
    M = 1 << m
    d = (M // 2) * mult
    h, nb, K = d // 2, 2 * d, M - 1
    lin = [sum(1 << (M * c + x) for c in range(mult) for x in range(M) if (k & x).bit_count() & 1) for k in range(M)]
    tabs = V.block_counts(h)[:3]
    g, info = third_table(h, K, tabs)
    dep, ind = info["dependent"], info["independent"]
    G, S1, S2, D3, I3 = ([0] * h for _ in range(5))
    for e in range(1 << nb):
        j = e.bit_count()
        if not h <= j < d:
            continue
        hit = []
        for k in range(1, M):
            s = (e & lin[k]).bit_count()
            if s >= h or j - s >= h:
                hit.append(k)
        nu = len(hit)
        if nu:
            hs = set(hit)
            p3 = sum(1 for x in range(nu) for y in range(x + 1, nu) if hit[x] ^ hit[y] in hs)   # 3 per dependent triple
            G[j - h] += 1
            S1[j - h] += nu
            S2[j - h] += nu * (nu - 1) // 2
            D3[j - h] += p3 // 3
            I3[j - h] += comb(nu, 3) - p3 // 3
    ntr = [0, 0]
    for k in range(1, M):
        for l in range(k + 1, M):
            for q in range(l + 1, M):
                ntr[1 if k ^ l ^ q else 0] += 1
    ok = (ntr[0], ntr[1]) == (dep, ind)
    for i in range(h):
        j = h + i
        ok &= S1[i] == info["N1"][i] == K * (tabs[1][i] + tabs[0][i])
        ok &= S2[i] == info["N2"][i] == 4 * comb(K, 2) * tabs[2][i]
        ok &= D3[i] == dep * 4 * (info["star"][i] + info["triangle"][i])
        ok &= I3[i] == ind * 8 * info["cube"][i] and D3[i] + I3[i] == info["N3"][i]
        vals = [value(S1[i], S2[i], D3[i] + I3[i], q) for q in range(1, 2 * K + 1)]
        ok &= all(G[i] <= v for v in vals) and min(vals) == vals[info["i_best"][i] - 1]
        ok &= info["ds"][j] <= G[i] <= g[j] <= info["second"][j] and g[j] == min(Fraction(comb(nb, j)), min(vals))
    ok &= all(g[j] == 0 for j in range(h)) and all(g[j] == comb(nb, j) for j in range(d, nb + 1))
    return ok


def ineq_check():
    """random families of events: the bound holds for i = 1..12 and best_i gives the smallest of them"""
    rng = V.Lcg(2026)
    ok = True
    for _ in range(300):
        nev = 3 + rng.below(7)
        npts = 1 + rng.below(14)
        ev = [rng.below(1 << npts) for _ in range(nev)]
        union = 0
        for e in ev:
            union |= e
        s1 = sum(e.bit_count() for e in ev)
        s2 = sum((ev[a] & ev[b]).bit_count() for a in range(nev) for b in range(a + 1, nev))
        s3 = sum((ev[a] & ev[b] & ev[c]).bit_count() for a in range(nev) for b in range(a + 1, nev) for c in range(b + 1, nev))
        vals = [value(s1, s2, s3, i) for i in range(1, 13)]
        ok &= all(v >= union.bit_count() for v in vals) and vals[best_i(s2, s3) - 1] == min(vals)
    return ok


def attempt(fn, *args):
    try:
        return bool(fn(*args)), ""
    except Exception as ex:
        return False, "%s: %s" % (type(ex).__name__, ex)


def selftest():
    del V.CHECKS[:]
    t0 = time.perf_counter()
    for h in (2, 4):
        ok, err = attempt(cells_check, h)
        V.check("task 10: cells, h = %d" % h, ok, err or "all 2^%d patterns: star, triangle and cube counters for every "
                "threshold triple from {0, 1, h-1, h, h+1}" % (4 * h))
    for m, mult in ((3, 1), (3, 2), (4, 1)):
        ok, err = attempt(code_check, m, mult)
        V.check("task 10: RM(1,%d) x%d, h = %d" % (m, mult, (1 << m) * mult // 4), ok, err or
                "S1, S2 and both parts of S3 exact; |G| <= bound for every i; best i; Dawson-Sankoff <= |G| <= third "
                "order <= second order")
    ok, err = attempt(ineq_check)
    V.check("third-order inequality", ok, err or "300 random families of events, i = 1..12; best_i is the best")
    ok, err = attempt(lambda: all(identities(hh, V.block_counts(hh)[:3])[0] for hh in (8, 16)))
    V.check("counters against the frozen counts", ok, err or "h = 8 and 16: thresholds 0 and h give C(4h,j), (B1+T1)/2 and Q2")
    ok, err = attempt(rm7_triples)
    V.check("RM(1,7): triples", ok, err or "2667 dependent (empty common part), 330708 independent (meet in 16)")
    return V.finish(all(c[1] for c in V.CHECKS), t0, what="SELF-TEST", good="PASSED", bad="FAILED")


def lgf(x):
    return log2(x.numerator) - log2(x.denominator) if x > 0 else float("-inf")


def report(setname):
    S, d, h, nb, N = B.sizes(setname)
    t0 = time.perf_counter()
    g, info = hqc_table(setname)                                 # raises if any check against the frozen code fails
    rec = block_record(g, info)
    ib = info["i_best"]
    below = sum(1 for j in range(h, d) if g[j] < info["second"][j])
    cap3 = min((j for j in range(h, d) if g[j] == comb(nb, j)), default=d)
    cap2 = min((j for j in range(h, d) if info["second"][j] == comb(nb, j)), default=d)
    print("")
    print("%s block: h = %d, d = %d, K = 127, %d dependent and %d independent triples" % (
        setname, h, d, info["dependent"], info["independent"]))
    print("  counters at thresholds 0 and h equal the frozen counts; S1 and S2 equal the frozen code's: True")
    print("  Dawson-Sankoff count <= third-order count <= second-order count for j = %d..%d: True" % (h, d - 1))
    print("  third-order count below the second-order count at %d of %d weights; best i from %d to %d" % (
        below, d - h, min(ib), max(ib)))
    print("  first weight with count C(%d,j): %d (third order), %d (second order)" % (nb, cap3, cap2))
    print("  log2 of count / C(%d,j), for reading only:" % nb)
    print("      j    i   Dawson-Sankoff    third order   second order")
    for j in range(h, d, max(1, (d - h) // 8)):
        C = comb(nb, j)
        print("    %3d  %3d   %14.6f %14.6f %14.6f" % (j, ib[j - h], lgf(info["ds"][j] / C), lgf(g[j] / C), lgf(info["second"][j] / C)))
    print("  S3 sha256    %s" % rec["S3_sha256"])
    print("  table sha256 %s" % rec["table_sha256"])
    print("  (%.0f s)" % (time.perf_counter() - t0))
    return 0


def main(argv):
    if len(argv) == 2 and argv[1] == "--selftest":
        return selftest()
    if len(argv) == 2 and argv[1] in V.SPEC:
        return report(argv[1])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
