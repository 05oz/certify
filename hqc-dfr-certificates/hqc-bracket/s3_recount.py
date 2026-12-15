#!/usr/bin/env python3
"""
s3_recount.py: a separately written recount of the third-order sum S3 of one inner block
(review item task 12, fix 4).  Standard library only, exact integers only.

    python3 -I s3_recount.py VERIFIER --selftest     enumeration tests on the small codes only
    python3 -I s3_recount.py VERIFIER                self-tests, then the recount for HQC-3
    python3 -I s3_recount.py VERIFIER HQC-1          the same for another parameter set

VERIFIER is the path of verify_hqc_lb.py.  Its bytes must have the SHA-256 pinned below; the module is
executed from the bytes that were hashed.  Used from it: SPEC, codeword_bits, block_counts, digest.

WHAT IS COUNTED
  Block of nb = 4h positions, d = 2h, words x_1..x_K (K = 127), s_k = |e & x_k|, and for h <= j < d
      G_k = { s_k >= h  or  j - s_k >= h }.
  N3[j] = sum over the C(K,3) triples k < l < m of #{ e of weight j : e in G_k and G_l and G_m },
  so that S3(j) = N3[j] / C(nb, j).  For j < d the two alternatives of G_k exclude each other
  (s_k >= h and j - s_k >= h give j >= 2h), so the count of a triple is the sum over the 8 sign choices
  (y_i = x_i or its complement) of #{ e : |e & y_i| >= h for i = 1, 2, 3 }.

HOW
  1. For every triple the eight cell sizes are taken from the supports by popcount.  Cell index
     v = b1 + 2 b2 + 4 b3, b_i = 1 inside set i.  A triple is dependent iff x_k xor x_l = x_m.
     A sign choice sg permutes the cells: cells_y[v] = cells_x[v xor sg].
  2. triple_counts(cells, theta) returns, for every weight, the number of patterns with
     |e & y_i| >= theta_i (i = 1, 2, 3), for ANY cell sizes and thresholds.  With i_v the number of
     chosen positions in cell v, u = i3 + i7 and sigma = i5 + i6, the three conditions read
         i1 >= theta1 - u - i5,     i2 >= theta2 - u - i6,     i7 >= theta3 - sigma - i4.
     For fixed u:  D[sigma] = sum_{i5+i6=sigma} C(c5,i5) C(c6,i6) Tail1(theta1-u-i5) Tail2(theta2-u-i6)
     (polynomials in the weight of cells 1 and 2), and
         V[sigma][w] = C(c4,w) * #{ (i3,i7) : i3 + i7 = u, i7 >= theta3 - sigma - w }   (suffix sums).
     The answer is (1+x)^c0 * sum_{u,sigma} x^(u+sigma) D[sigma] V[sigma].  Polynomials are packed
     integers with slots of more than nb bits; every coefficient counts patterns of the block, so it
     is at most 2^nb and no slot overflows.
  3. Checks: enumeration on small cell vectors of unequal sizes; enumeration of the events G_k on
     RM(1,3) x1, x2 and RM(1,4) x1; S1 and S2 against block_counts; the three pair marginals
     (thresholds (h,h,0), (h,0,h), (0,h,h)) of every signed cell vector against Q2; closed forms at
     the lowest weights; and two inequalities every family of events satisfies,
         3 S3 S1 >= S2 (2 S2 - S1)      and      3 S3 <= (K-2) S2.
     Closed forms: eight cells of size g = h/2: zero for 2j < 5g, C(g,g/2)^3 at j = 5g/2 (g even).
     Star (one common cell, sizes h): 1 at j = h, 3h at j = h+1.
     Triangle (three pairwise cells, sizes h): zero for 2j < 3h, C(h,h/2)^3 at j = 3h/2 (h even).

OUTPUT, printed only if every check passed (single spaces, one line each):
      S3N <set> j=<j> <x>                  j decimal, ascending from h to d-1; x = N3[j] in lowercase
                                           hex, no prefix, no leading zeros
      S3N_SHA256 <set> j=<h>..<d-1> <s>    s = SHA-256 of the ASCII string of those hex values joined
                                           by commas (this is digest() of the verifier)
      S3PART <set> cells=<c0.c1...c7> weight=<w> sha256=<s>
                                           per signed cell vector: the count for ONE triple and ONE
                                           sign choice, hashed the same way; N3 = sum of weight * part
"""
import sys

if __name__ == "__main__" and (not sys.flags.isolated or sys.flags.optimize or sys.version_info < (3, 12)):
    sys.stderr.write("s3_recount.py: run it as  python3 -I s3_recount.py VERIFIER [--selftest | SET]  "
                     "(Python 3.12 or later, isolated mode, without -O)\n")
    sys.exit(2)
import hashlib
import time
import types
from collections import Counter
from math import comb

VERIFIER_SHA256 = "6c74f80a02d4616fe3cdbd59d2a0e65952107c4bcac259048d511107311c7185"
CHECKS = []


def check(name, ok, detail=""):
    CHECKS.append((name, bool(ok)))
    print("  [%s] %-50s %s" % ("PASS" if ok else "FAIL", name, detail))
    sys.stdout.flush()
    return bool(ok)


def load_verifier(path):
    with open(path, "rb") as f:
        data = f.read()
    got = hashlib.sha256(data).hexdigest()
    if got != VERIFIER_SHA256:
        sys.stderr.write("s3_recount.py: %s has SHA-256 %s, the pin is %s; nothing was run\n" % (path, got, VERIFIER_SHA256))
        sys.exit(2)
    mod = types.ModuleType("verify_hqc_lb")
    mod.__file__ = path
    exec(compile(data, path, "exec"), mod.__dict__)
    return mod


def digest(ints):
    return hashlib.sha256(",".join("%x" % v for v in ints).encode("ascii")).hexdigest()


def cells_text(vec):
    return ".".join(str(c) for c in vec)


# ------------------------------------------------------------------------------------------------
# The counter: any eight cell sizes, any three thresholds, all weights
# ------------------------------------------------------------------------------------------------
def pack(lst, sb):
    return int.from_bytes(b"".join(x.to_bytes(sb, "little") for x in lst), "little")


def unpack(z, ncoef, sb):
    zb = z.to_bytes(ncoef * sb, "little")
    return [int.from_bytes(zb[i:i + sb], "little") for i in range(0, ncoef * sb, sb)]


def triple_counts(cells, theta):
    """cells[v], v = b1 + 2 b2 + 4 b3: sizes of the eight cells of three sets y1, y2, y3.
       Returns the list over j = 0..n of #{ e of weight j : |e & y_i| >= theta[i-1], i = 1, 2, 3 }."""
    c0, c1, c2, c3, c4, c5, c6, c7 = cells
    th1, th2, th3 = theta
    n = sum(cells)
    sb = n // 8 + 1
    W = 8 * sb
    row = [[comb(c, a) for a in range(c + 1)] for c in cells]
    full1 = pack(row[1], sb)
    full2 = pack(row[2], sb)
    t1 = [full1 >> (r * W) for r in range(c1 + 1)]          # sum_{a >= r} C(c1,a) x^(a-r)
    t2 = [full2 >> (r * W) for r in range(c2 + 1)]
    row4, row5, row6 = row[4], row[5], row[6]
    PT = {}
    R = 0
    for u in range(c3 + c7 + 1):
        wa = [comb(c7, i7) * comb(c3, u - i7) if 0 <= u - i7 <= c3 else 0 for i7 in range(c7 + 1)]
        suf = [0] * (c7 + 2)
        for i7 in range(c7, -1, -1):
            suf[i7] = suf[i7 + 1] + wa[i7]
        D = [0] * (c5 + c6 + 1)
        for i5 in range(c5 + 1):
            r5 = max(th1 - u - i5, 0)
            if r5 > c1:
                continue
            f5 = row5[i5]
            for i6 in range(c6 + 1):
                r6 = max(th2 - u - i6, 0)
                if r6 > c2:
                    continue
                key = (r5, r6)
                p = PT.get(key)
                if p is None:
                    p = (t1[r5] * t2[r6]) << ((r5 + r6) * W)
                    PT[key] = p
                D[i5 + i6] += (f5 * row6[i6]) * p
        for sigma in range(c5 + c6 + 1):
            dp = D[sigma]
            if not dp:
                continue
            v = [row4[w] * suf[min(max(th3 - sigma - w, 0), c7 + 1)] for w in range(c4 + 1)]
            if not any(v):
                continue
            R += (dp * pack(v, sb)) << ((u + sigma) * W)
    return unpack(R * pack(row[0], sb), n + 1, sb)


def brute_cells(cells, theta):
    """the same list by enumerating all patterns (tiny sizes only)"""
    n = sum(cells)
    y = [0, 0, 0]
    pos = 0
    for v, c in enumerate(cells):
        for _ in range(c):
            for i in range(3):
                if (v >> i) & 1:
                    y[i] |= 1 << pos
            pos += 1
    out = [0] * (n + 1)
    for e in range(1 << n):
        if (e & y[0]).bit_count() >= theta[0] and (e & y[1]).bit_count() >= theta[1] and (e & y[2]).bit_count() >= theta[2]:
            out[e.bit_count()] += 1
    return out


def lcg_stream(seed):
    s = seed
    while True:
        s = (s * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
        yield s >> 33


def random_cells_test():
    rng = lcg_stream(20261218)
    ok = True
    ncase = 0
    npat = 0
    while ncase < 60:
        cells = [next(rng) % 3 for _ in range(8)]
        cells[next(rng) % 8] += next(rng) % 3
        theta = tuple(next(rng) % 5 for _ in range(3))
        if sum(cells) > 13:
            continue
        cells = tuple(cells)
        if triple_counts(cells, theta) != brute_cells(cells, theta):
            ok = False
        ncase += 1
        npat += 1 << sum(cells)
    check("counter vs enumeration, unequal cells", ok, "%d cell vectors with random thresholds, %d patterns, every weight" % (ncase, npat))


# ------------------------------------------------------------------------------------------------
# Supports, cells, sums
# ------------------------------------------------------------------------------------------------
def toy_supports(m, mult):
    M = 1 << m
    sup = []
    for k in range(1, M):
        v = 0
        for x in range(M):
            if (k & x).bit_count() & 1:
                for c in range(mult):
                    v |= 1 << (M * c + x)
        sup.append(v)
    return sup, M * mult


def classify(sup, nb):
    """cell sizes of every word, pair and triple, by popcount on the supports"""
    full = (1 << nb) - 1
    K = len(sup)
    comp = [full ^ s for s in sup]
    singles = Counter()
    pairs = Counter()
    triples = Counter()
    for s in sup:
        w = s.bit_count()
        singles[(nb - w, w)] += 1
    for k in range(K):
        xk, nk = sup[k], comp[k]
        for l in range(k + 1, K):
            xl, nl = sup[l], comp[l]
            q0, q1, q2, q3 = nk & nl, xk & nl, nk & xl, xk & xl
            n0, n1, n2, n3 = q0.bit_count(), q1.bit_count(), q2.bit_count(), q3.bit_count()
            pairs[(n0, n1, n2, n3)] += 1
            xkl = xk ^ xl
            for xm in sup[l + 1:]:
                h0 = (q0 & xm).bit_count()
                h1 = (q1 & xm).bit_count()
                h2 = (q2 & xm).bit_count()
                h3 = (q3 & xm).bit_count()
                triples[(n0 - h0, n1 - h1, n2 - h2, n3 - h3, h0, h1, h2, h3, xkl == xm)] += 1
    return singles, pairs, triples


def signed(cells, sg):
    return tuple(cells[w ^ sg] for w in range(len(cells)))


def brute_sums(sup, nb, h):
    """S1, S2, S3 as counts, from the definition: sum over patterns of C(nu, i), nu = number of events G_k"""
    d = 2 * h
    S1 = [0] * h
    S2 = [0] * h
    S3 = [0] * h
    for e in range(1 << nb):
        j = e.bit_count()
        if not (h <= j < d):
            continue
        nu = 0
        for s in sup:
            sk = (e & s).bit_count()
            if sk >= h or j - sk >= h:
                nu += 1
        S1[j - h] += nu
        S2[j - h] += nu * (nu - 1) // 2
        S3[j - h] += nu * (nu - 1) * (nu - 2) // 6
    return S1, S2, S3


def spot_values(vec, h):
    """(shape name, [(j, exact value)]) from closed forms at the lowest weights, or (None, [])"""
    g = h // 2
    star = tuple(h if v in (1, 2, 4, 7) else 0 for v in range(8))
    tri = tuple(h if v in (0, 3, 5, 6) else 0 for v in range(8))
    if h % 2 == 0 and vec == (g,) * 8:
        out = [(j, 0) for j in range(h, 2 * h) if 2 * j < 5 * g]
        if g % 2 == 0:
            out.append((5 * g // 2, comb(g, g // 2) ** 3))
        return "eight cells of size h/2", out
    if vec == star:
        return "star, four cells of size h", [(h, 1)] + ([(h + 1, 3 * h)] if h >= 2 else [])
    if vec == tri:
        out = [(j, 0) for j in range(h, 2 * h) if 2 * j < 3 * h]
        if h % 2 == 0:
            out.append((3 * h // 2, comb(h, h // 2) ** 3))
        return "triangle, four cells of size h", out
    return None, []


def analyse(V, sup, nb, h, label, toy):
    K = len(sup)
    d = 2 * h
    t0 = time.perf_counter()
    print("%s: %d words, block length %d, d = %d, h = %d, weights j = %d..%d" % (label, K, nb, d, h, h, d - 1))
    singles, pairs, triples = classify(sup, nb)
    ndep = sum(mlt for key, mlt in triples.items() if key[8])
    nind = sum(mlt for key, mlt in triples.items() if not key[8])
    check(label + ": block is 4h, words have weight 2h", nb == 4 * h and dict(singles) == {(d, d): K}, "from the supports")
    check(label + ": every pair has four cells of size h", dict(pairs) == {(h, h, h, h): comb(K, 2)}, "%d pairs" % comb(K, 2))
    if K == 127:
        expect = (2667, 330708)
    else:
        expect = (K * (K - 1) // 6, comb(K, 3) - K * (K - 1) // 6)
    check(label + ": dependent and independent triples", (ndep, nind) == expect and ndep + nind == comb(K, 3),
          "found %d and %d, expected %d and %d" % (ndep, nind, expect[0], expect[1]))
    for key in sorted(triples):
        print("      cells %s : %d %s triples" % (cells_text(key[:8]), triples[key], "dependent" if key[8] else "independent"))
    print("      (cells of all triples: %.1f s)" % (time.perf_counter() - t0))
    sys.stdout.flush()
    # ---- S1 and S2 by the same counter, from the cells found above
    S1 = [0] * h
    for cells, mlt in singles.items():
        for sg in range(2):
            lst = triple_counts(signed(cells, sg) + (0,) * 6, (h, 0, 0))
            for i in range(h):
                S1[i] += mlt * lst[h + i]
    S2 = [0] * h
    for cells, mlt in pairs.items():
        for sg in range(4):
            lst = triple_counts(signed(cells, sg) + (0,) * 4, (h, h, 0))
            for i in range(h):
                S2[i] += mlt * lst[h + i]
    # ---- S3: every triple, every sign choice, grouped by the signed cell vector
    weight = Counter()
    for key, mlt in triples.items():
        for sg in range(8):
            weight[signed(key[:8], sg)] += mlt
    parts = {}
    S3 = [0] * h
    for vec in sorted(weight):
        tv = time.perf_counter()
        lst = triple_counts(vec, (h, h, h))[h:d]
        parts[vec] = (weight[vec], lst)
        for i in range(h):
            S3[i] += weight[vec] * lst[i]
        print("      signed cells %s : weight %d  (%.1f s)" % (cells_text(vec), weight[vec], time.perf_counter() - tv))
        sys.stdout.flush()
    check(label + ": sign choices account for 8 per triple", sum(weight.values()) == 8 * comb(K, 3), "%d signed cell vectors" % len(weight))
    # ---- against the verifier's frozen counts
    T1, B1, Q2, ident = V.block_counts(h)
    check(label + ": S1 = K (B1 + T1) of block_counts", ident and S1 == [K * (B1[i] + T1[i]) for i in range(h)], "every j")
    check(label + ": S2 = 4 C(K,2) Q2 of block_counts", S2 == [4 * comb(K, 2) * Q2[i] for i in range(h)], "every j")
    # ---- pair marginals of every signed cell vector, and closed forms at the lowest weights
    for vec in sorted(parts):
        tv = time.perf_counter()
        okm = all(triple_counts(vec, th)[h:d] == Q2 for th in ((h, h, 0), (h, 0, h), (0, h, h)))
        check(label + ": pair marginals, cells " + cells_text(vec), okm,
              "thresholds (h,h,0), (h,0,h), (0,h,h) each give Q2 for every j  (%.1f s)" % (time.perf_counter() - tv))
        if toy:
            check(label + ": all patterns, cells " + cells_text(vec),
                  triple_counts(vec, (0, 0, 0)) == [comb(nb, j) for j in range(nb + 1)], "thresholds 0 give C(%d,j)" % nb)
        name, spots = spot_values(vec, h)
        check(label + ": closed forms, cells " + cells_text(vec),
              name is not None and all(parts[vec][1][j - h] == val for j, val in spots),
              "%s: %d weights" % (name, len(spots)))
    # ---- two inequalities that hold for any family of events
    check(label + ": 3 S3 S1 >= S2 (2 S2 - S1)", all(3 * S3[i] * S1[i] >= S2[i] * (2 * S2[i] - S1[i]) for i in range(h)),
          "floor on S3 from S1 and S2, every j")
    check(label + ": 3 S3 <= (K-2) S2", all(3 * S3[i] <= (K - 2) * S2[i] for i in range(h)), "ceiling on S3, every j")
    if toy:
        b1, b2, b3 = brute_sums(sup, nb, h)
        check(label + ": S1, S2, S3 vs enumeration of the G_k", (S1, S2, S3) == (b1, b2, b3), "all 2^%d patterns" % nb)
    return dict(S3=S3, parts=parts)


def selftests(V):
    print("self-tests")
    random_cells_test()
    for m, mult in ((3, 1), (3, 2), (4, 1)):
        sup, nb = toy_supports(m, mult)
        analyse(V, sup, nb, nb // 4, "RM(1,%d) x%d" % (m, mult), toy=True)


def run_set(V, setname):
    mult = V.SPEC[setname]["mult"]
    d = 64 * mult
    h = d // 2
    nb = 2 * d
    print("")
    words = [V.codeword_bits(k) for k in range(1, 128)]
    full = (1 << 128) - 1
    wset = set(words)
    check(setname + ": 127 non-trivial words of codeword_bits",
          V.codeword_bits(0) == 0 and V.codeword_bits(0x80) == full and len(wset) == 127
          and all(0 < w < full and (w ^ full) not in wset for w in words),
          "bytes 1..127: distinct, none zero or all-ones, no two complementary")
    if setname == "HQC-3":
        check("HQC-3: block length 640, h = 160", nb == 640 and h == 160, "mult %d from SPEC (384 is the HQC-1 block)" % mult)
    sup = []
    for w in words:
        v = 0
        for c in range(mult):
            v |= w << (128 * c)
        sup.append(v)
    res = analyse(V, sup, nb, h, setname, toy=False)
    S3 = res["S3"]
    check(setname + ": digest convention equals the verifier's", digest(S3) == V.digest(S3), "sha256 of comma-joined lowercase hex")
    if not all(c[1] for c in CHECKS):
        print("")
        print("a check failed: the S3 table is NOT printed")
        return
    print("")
    for i, v in enumerate(S3):
        print("S3N %s j=%d %x" % (setname, h + i, v))
    print("S3N_SHA256 %s j=%d..%d %s" % (setname, h, d - 1, digest(S3)))
    for vec in sorted(res["parts"]):
        wt, lst = res["parts"][vec]
        print("S3PART %s cells=%s weight=%d sha256=%s" % (setname, cells_text(vec), wt, digest(lst)))


def main(argv):
    args = argv[1:]
    if not args or args[0].startswith("-") or len(args) > 2:
        print(__doc__)
        return 2
    t0 = time.perf_counter()
    V = load_verifier(args[0])
    rest = args[1:]
    if rest and rest[0] != "--selftest" and rest[0] not in V.SPEC:
        print(__doc__)
        return 2
    selftests(V)
    if rest != ["--selftest"]:
        run_set(V, rest[0] if rest else "HQC-3")
    npass = sum(1 for c in CHECKS if c[1])
    nfail = len(CHECKS) - npass
    print("")
    print("%d checks passed, %d failed ; run time %.1f s" % (npass, nfail, time.perf_counter() - t0))
    if nfail:
        print("RECOUNT FAILED: " + ", ".join(c[0] for c in CHECKS if not c[1]))
        return 1
    print("RECOUNT COMPLETE")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
