# hqc-bracket/bracket_upper.py
#!/usr/bin/env python3
"""bracket_upper.py: the upper side (design steps U3 and U4) and the toy enumerations of tasks 6 and 7.

    python3 -I bracket_upper.py --selftest
    python3 -I bracket_upper.py SET LOWER WIDE OUT     LOWER: a file with "config" (the lower certificate);
                                                       WIDE: {"config": wide configuration}; writes the record OUT

G = "the codeword sent is not the unique nearest codeword".  For h <= j < d it is the union of
G_k = {s_k >= h or j - s_k >= h}, k = 1..K, and the number of weight-j patterns in G is at most
K (B1 + T1) - 4 (K - 1) Q2   (S1 - 2 S2 / K with S1, S2 exact; K = 127 gives 127 (B1 + T1) - 504 Q2)."""
import json
import os
import sys
import time
from fractions import Fraction
from math import comb

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import bracket_lib as B

V = B.V


def g_table(h, K, tabs, kind):
    """for j = 0 .. 4h, a number of weight-j patterns counted as "in G":
       kind "upper": an upper bound on |G| (0 below h, exact; everything from d on);
       kind "ds":    the a = K Dawson-Sankoff lower count of the note (0 outside h <= j < d)."""
    T1, B1, Q2 = tabs
    d, nb = 2 * h, 4 * h
    out = []
    for j in range(nb + 1):
        C = comb(nb, j)
        if kind == "ds":
            g = V.ds_count(K, T1[j - h], B1[j - h], Q2[j - h], K=K) if h <= j < d else Fraction(0)
        else:
            g = Fraction(0 if j < h else C if j >= d else min(C, K * (B1[j - h] + T1[j - h]) - 4 * (K - 1) * Q2[j - h]))
        B.need(0 <= g <= C, "0 <= count <= C(nb,j)")
        out.append(g)
    return out


def swap_kernels(nb, g, cfg):
    """kernels for run_dp with the roles exchanged: the counted event is "block not in G".
         U[j] = floor(2^(P+c) (C(nb,j) - g[j]) p^j q^(nb-j))      counted slot
         V[j] = floor(2^P g[j] p^j q^(nb-j))                      other slot
       Both are rounded down; every term of the programme is non-negative, so its output stays a lower bound."""
    P, c = cfg["P_dp"], cfg["c_shift"]
    pn, pk = cfg["tilt"]
    qn = (1 << pk) - pn
    jlo, jhi = cfg["block_window"]
    B.need(0 <= jlo <= jhi <= nb and 0 < pn < 1 << pk, "block window and reference probability in range")
    sh = pk * nb
    Wk, Uc, Vg = [], [], []
    for j in range(jlo, jhi + 1):
        pw = pn ** j * qn ** (nb - j)
        C = comb(nb, j)
        num, den = g[j].numerator, g[j].denominator
        Wk.append((C * pw << P) >> sh)
        Uc.append(((C * den - num) * pw << (P + c)) // (den << sh))
        Vg.append((num * pw << P) // (den << sh))
    lo, hi = 0, len(Uc)
    while lo < hi and Uc[lo] == 0:
        lo += 1
    while hi > lo and Uc[hi - 1] == 0:
        hi -= 1
    return Wk, (jlo + lo, Uc[lo:hi], jlo, Vg)


def complement(setname, cfg, kind):
    """1 - (lower bound on Pr[at most t1 blocks in G]) as (numerator, log2 of the denominator).
       "At most t1 in G" is "more than n1 - t1 - 1 blocks not in G"."""
    S, d, h, nb, N = B.sizes(setname)
    Wk, k0 = swap_kernels(nb, g_table(h, 127, B.tabs_for(setname), kind), cfg)
    r = B.chain(setname, [0] * S["n1"], {0: k0}, Wk, S["n1"] - S["t1"] - 1, cfg)
    num = (1 << r["den_log2"]) - r["num"]
    B.need(num > 0, "complement is positive")
    return num, r["den_log2"]


def bracket(setname, lower_cfg, wide_cfg):
    """P_G_lo (direct chain, a = 127 in every block), U_ds (complement, same Dawson-Sankoff table), U (complement, upper table)"""
    out = {}
    t0 = time.perf_counter()
    r = B.direct(setname, [127] * V.SPEC[setname]["n1"], lower_cfg)
    out["P_G_lo"] = (r["num"], r["den_log2"])
    for name, kind in (("U_ds", "ds"), ("U", "upper")):          # adjacent, so that Equation (8) is computed once
        print("      (%s: %.0f s so far)" % (name, time.perf_counter() - t0))
        sys.stdout.flush()
        out[name] = complement(setname, wide_cfg, kind)
    print("      (three tables: %.0f s)" % (time.perf_counter() - t0))
    return out


# ---------------------------------------------------------------- toy enumerations (tasks 6 and 7)
def toy_block(m, mult):
    """RM(1,m) repeated mult times, all 2^nb error patterns.  Returns (all checks hold, counts monotone in the integer order of a)."""
    M = 1 << m
    d = (M // 2) * mult
    h, nb, K = d // 2, 2 * d, M - 1
    lin = [sum(1 << (M * c + x) for c in range(mult) for x in range(M) if (k & x).bit_count() & 1) for k in range(M)]
    T1, B1, Q2, ok = V.block_counts(h)
    up, ds = g_table(h, K, (T1, B1, Q2), "upper"), g_table(h, K, (T1, B1, Q2), "ds")
    G, S1, S2 = [0] * (nb + 1), [0] * (nb + 1), [0] * (nb + 1)
    fail = [[0] * (nb + 1) for _ in range(M)]                    # fail[a][j]: patterns that decode byte a (top bit 0) wrongly
    for e in range(1 << nb):
        j = e.bit_count()
        D = [(e ^ c).bit_count() for c in lin]                   # distances to the words with top bit 0 ; D[0] = j
        nu = sum(1 for x in D[1:] if x <= j or nb - x <= j)      # number of k with G_k
        inG = nu > 0 or nb - j <= j                              # some other codeword is at least as near as the one sent
        G[j] += inG
        S1[j] += nu
        S2[j] += nu * (nu - 1) // 2
        mags = [abs(x - d) for x in D]
        top = max(mags)
        ks = [k for k in range(M) if mags[k] == top]
        for a in range(M):                                       # decoder model of the verifier's toy: first largest magnitude
            peak = min(a ^ k for k in ks) if top else 0
            hc = D[a ^ peak] - d                                 # Hadamard coefficient at the peak when the top bit sent is 0
            w0 = peak != a or hc > 0
            w1 = peak != a or hc >= 0                            # top bit sent 1: the coefficient is -hc
            ok &= inG or not (w0 or w1)
            fail[a][j] += w0
    for j in range(nb + 1):
        ok &= ds[j] <= G[j] <= up[j] and (j >= h or G[j] == 0)
        if h <= j < d:
            ok &= S1[j] == K * (B1[j - h] + T1[j - h]) and S2[j] == 4 * comb(K, 2) * Q2[j - h] and fail[K][j] == G[j]
    ok &= all(fail[a][j] <= fail[b][j] for a in range(M) for b in range(M) if a & b == a for j in range(nb + 1))
    return ok, all(fail[a][j] <= fail[a + 1][j] for a in range(M - 1) for j in range(nb + 1))


def toy_s2(h):
    """four cells of size h: the four sign choices of a pair are disjoint for j < d and each has Q2 patterns"""
    d = 2 * h
    y = (1 << d) - 1
    yp = ((1 << h) - 1) | (((1 << h) - 1) << d)
    cnt = [0] * h
    ok = True
    for e in range(1 << (4 * h)):
        j = e.bit_count()
        if h <= j < d:
            s, sp = (e & y).bit_count(), (e & yp).bit_count()
            hits = ((s >= h) + (j - s >= h)) * ((sp >= h) + (j - sp >= h))
            ok &= hits <= 1
            cnt[j - h] += hits
    return ok and cnt == [4 * q for q in V.block_counts(h)[2]]


def toy_complement():
    """3 blocks of 4 bits, t1 = 1: the swapped run_dp against exact rationals for Pr[at most 1 block in G, weight u]"""
    n1, t1, nb, P, c = 3, 1, 4, 64, 1
    F = Fraction
    gs = {0: [F(0), F(1, 4), F(1, 2), F(3, 4), F(1)], 1: [F(0), F(0), F(1, 3), F(2, 3), F(1)]}      # Pr[G | weight j]
    low7 = [0, 1, 0]
    cfg = dict(P_dp=P, c_shift=c, tilt=[3, 3], block_window=[0, 4], u_window=[0, 12], dp_window=dict(delta=0, Kb=100, H0=100, sig2=1))
    kern = {}
    for a, tb in gs.items():
        Wk, kern[a] = swap_kernels(nb, [tb[j] * comb(nb, j) for j in range(nb + 1)], cfg)
    T = n1 - t1 - 1
    R, _ = V.run_dp(n1, T, low7, Wk, kern, cfg)
    ok = True
    for u in range(13):
        exact = F(0)
        for j0 in range(5):
            for j1 in range(5):
                j2 = u - j0 - j1
                if 0 <= j2 <= 4:
                    g = [gs[0][j0], gs[1][j1], gs[0][j2]]
                    le1 = (1 - g[0]) * (1 - g[1]) * (1 - g[2]) + g[0] * (1 - g[1]) * (1 - g[2]) + (1 - g[0]) * g[1] * (1 - g[2]) + (1 - g[0]) * (1 - g[1]) * g[2]
                    exact += F(comb(4, j0) * comb(4, j1) * comb(4, j2) * 3 ** u * 5 ** (12 - u), 8 ** 12) * le1
        got = F(R[u], 1 << (P + c * (T + 1)))
        ok &= got <= exact and exact - got < F(1, 1 << 50)
    return ok


def selftest():
    del V.CHECKS[:]
    t0 = time.perf_counter()
    for m, mult in ((3, 1), (3, 2), (4, 1)):
        ok, mono = toy_block(m, mult)
        V.check("task 6: RM(1,%d) x%d, all patterns" % (m, mult), ok,
                "a wrong byte implies G for every byte, weight and top bit; Dawson-Sankoff count <= |G| <= upper count; |G| = 0 below h; "
                "S1 and S2 exact; the all-ones byte fails exactly on G; failures grow with the bit set of a. "
                "Counts monotone in the integer order of a: %s (recorded, not predicted)" % ("yes" if mono else "no"))
    for h in (1, 2, 3):
        V.check("task 6: S2 exact, h = %d" % h, toy_s2(h), "all 2^%d patterns, four disjoint sign choices of Q2 patterns each" % (4 * h))
    V.check("task 7: swapped run_dp (toy)", toy_complement(), "3 blocks of 4 bits: at most the exact value and within 2^-50")
    return V.finish(all(c[1] for c in V.CHECKS), t0, what="SELF-TEST", good="PASSED", bad="FAILED")


def main(argv):
    if len(argv) == 2 and argv[1] == "--selftest":
        return selftest()
    if len(argv) != 5 or argv[1] not in V.SPEC:
        print(__doc__)
        return 2
    setname = argv[1]
    with open(argv[2]) as f:
        lower_cfg = json.load(f)["config"]
    with open(argv[3]) as f:
        wide_cfg = json.load(f)["config"]
    got = bracket(setname, lower_cfg, wide_cfg)
    rec = {"set": setname, "lower_config": lower_cfg, "upper_config": wide_cfg, "python": sys.version.split()[0]}
    for k, (num, den) in got.items():
        rec[k] = {"num_hex": V.hx(num), "den_log2": den, "log2": V.l2(num, den)}
        print("%s %s: log2 = %.6f" % (setname, k, rec[k]["log2"]))
    with open(argv[4], "w") as f:
        json.dump(rec, f, indent=1, sort_keys=True)
        f.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
