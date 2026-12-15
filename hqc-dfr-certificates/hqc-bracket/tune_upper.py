#!/usr/bin/env python3
"""tune_upper.py: design task 8.  Timing run, projection, and the wide configurations of the upper side.

    python3 -I tune_upper.py time [LOWER]    HQC-1, Phi_0 = 1, the windows of LOWER (default HQC-1.best.config.json)
                                             at the wide precision: seconds per inner term of weight_chain, seconds
                                             per cell of the programme, three checks of this file against the frozen
                                             code, the projection for each set; writes upper-timing.json
    python3 -I tune_upper.py tune SET        start configuration, then at most three widenings.  Writes
                                             SET.upper.config.json and exits 0 once the slack target is met; prints a
                                             STOP RULE 6 line and exits 6 if it is not.  Always writes tune-SET.json
    python3 -I tune_upper.py fits SET SECS   exit 0 iff run book step 10 for SET is projected to fit in SECS seconds
                                             (exit 3 otherwise); needs the files written by "time" and "tune"

Slack.  The swapped programme of bracket_upper is run with the all-zero G table.  Every block is then "not in G",
the event "more than n1 - t1 - 1 blocks not in G" is certain, and the chain's output is the mass the configuration
keeps.  slack = 1 - that output; the target is the integer comparison slack_num <= 2^(den + claim - 12).
With delta = 0 the windows of the programme do not depend on the state, so what a real table loses to windows it
loses here too.  Nothing computed here enters a bound: the frozen scripts recompute everything in steps 10 and 11,
and P7 of step 11 is the certified measure of the slack.  The frozen scripts are not changed; phi0_of and tail
repeat stages of bracket_lib.chain, and "time" checks that they give the same integers."""
import sys

if sys.version_info < (3, 12) or not sys.flags.isolated or sys.flags.optimize:
    sys.exit("run as  python3 -I tune_upper.py ...  (Python 3.12 or later, isolated mode, without -O)")
import json
import os
import time
from fractions import Fraction
from math import ceil, comb, log, sqrt

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(HERE)
import bracket_lib as B                  # pins the verifier by SHA-256 before anything runs
import bracket_upper as U

V = B.V
SETS = ("HQC-1", "HQC-3", "HQC-5")
KEYS = {"P_dp", "c_shift", "tilt", "block_window", "u_window", "dp_window", "Q", "Q_hg", "QF", "P_phi", "KS",
        "m_window", "c_centre"}
SLACK_BITS = 12        # target: slack <= 2^(claim - 12)                      (design task 8)
GATE_BITS = 15         # stages A and B: each at most 2^(claim - 15)
PAD_BITS = 16          # windows are sized for Gaussian tails of 2^(claim - 12 - 16) ...
SAFETY = 1.125         # ... and then made 12.5% longer, because the tails are not Gaussian
BITS = 512             # every precision of the start configuration            (assumption T1)
TILT_BITS = 12         # reference probability = mean bit error rate, rounded to 12 bits
MAX_WIDENINGS = 3      # stop rule 6
DIRECT_ALLOW = 1800    # seconds allowed for the narrow P_G_lo chain in "fits" (assumption T7)
MARGIN = 1.5           # "fits" asks for this factor of room
TIMING = os.path.join(HERE, "upper-timing.json")


def say(text):
    print(text)
    sys.stdout.flush()


def here(name):
    return os.path.join(HERE, name)


def dump(name, obj):
    with open(here(name), "w") as f:
        json.dump(obj, f, indent=1, sort_keys=True)
        f.write("\n")


def at_most(num, den_log2, e):
    """num / 2^den_log2 <= 2^e, integers only"""
    k = den_log2 + e
    return num <= (1 << k) if k >= 0 else num == 0


def lg2(num, den_log2):
    return V.l2(num, den_log2) if num > 0 else None


def show(x):
    return "-inf" if x is None else "%.2f" % x


def zsig(setname, extra=0):
    """number of standard deviations whose Gaussian tail is 2^(claim - 12 - 16 - extra)"""
    return sqrt(2 * log(2) * (SLACK_BITS + PAD_BITS + extra - V.SPEC[setname]["claim_log2"]))


# ---------------------------------------------------------------- start configuration
def natural(setname):
    """floating-point centres and variances of Model 2 at its typical point.  They only place windows:
       if they are wrong the gates fail, they cannot make a bound wrong."""
    S, d, h, nb, N = B.sizes(setname)
    n, w, wr, we = S["n"], S["w"], S["wr"], S["we"]
    Ct = comb(n, wr)
    hq = [comb(w, j) * comb(n - w, wr - j) / Ct for j in range(min(w, wr) + 1)]     # Pr[one coordinate = j]
    lam = sum(j * x for j, x in enumerate(hq))
    B.need(abs(lam * n - w * wr) < 1e-6 * w * wr, "float mean of one coordinate")
    po = sum(hq[1::2])                                                              # Pr[coordinate odd]
    vx = sum(j * j * x for j, x in enumerate(hq)) - lam * lam
    cov = sum(j * x for j, x in enumerate(hq) if j & 1) - po * lam
    m0 = n * po                                         # weight of t_i
    vm = n * (po * (1 - po) - cov * cov / vx)           # its variance given the sum (Gaussian conditioning)
    i0 = m0 * m0 / n                                    # overlap of t_1 and t_2
    vi = i0 * (1 - m0 / n) ** 2
    c1 = 2 * m0 - 2 * i0
    vc = 2 * vm * (1 - 2 * m0 / n) ** 2 + 4 * vi
    W1 = c1 + we - 2 * c1 * we / n
    vW = vc * (1 - 2 * we / n) ** 2 + 4 * (c1 * we / n) * (1 - c1 / n) * (1 - we / n)
    pbar = W1 / n                                       # mean bit error rate
    vu = vW * (N / n) ** 2 + (n - N) * pbar * (1 - pbar)
    return dict(m0=m0, sm=sqrt(vm), si=sqrt(vi), u1=N * pbar, su=sqrt(vu), pbar=pbar)


def start(setname):
    S, d, h, nb, N = B.sizes(setname)
    n, s = S["n"], S["w"] * S["wr"]
    nat, z = natural(setname), zsig(setname)
    nats = log(2) * (SLACK_BITS + PAD_BITS + 10 - S["claim_log2"])    # 10 more bits: the tail is divided by Dn
    ks = 1
    while s * ((1 + ks / s) * log(1 + ks / s) - ks / s) < nats:       # Chernoff exponent of a Poisson upper tail
        ks += 1
    m0, hm = round(nat["m0"]), ceil(SAFETY * z * nat["sm"])
    mtop = min(s - 2, n - 1)
    mtop -= (mtop - s) % 2
    mlo = max(2 - s % 2, m0 - hm)
    mlo += (mlo - s) % 2                                              # parity of w * wr
    mhi = min(mtop, m0 + hm)
    mhi -= (mhi - s) % 2
    u0, hu = round(nat["u1"]), ceil(SAFETY * z * nat["su"])
    ulo, uhi = max(1, u0 - hu), min(N - 1, u0 + hu)
    pm = min(0.5, uhi / N)
    s0 = 2 * m0
    half = ceil(SAFETY * z * 2 * nat["si"]) + ceil(72 * nat["sm"] ** 2 / n) + 2    # second term: the centre is not linear
    cfg = {"P_dp": BITS, "P_phi": BITS, "Q": BITS, "QF": BITS, "Q_hg": BITS, "KS": ceil(SAFETY * ks), "c_shift": 1,
           "tilt": [round(nat["pbar"] * (1 << TILT_BITS)), TILT_BITS], "block_window": [0, nb],
           "u_window": [ulo, uhi], "m_window": [mlo, mhi],
           "dp_window": {"delta": 0, "Kb": ceil(SAFETY * zsig(setname, 8)), "sig2": ceil(nb * pm * (1 - pm)), "H0": 8},
           "c_centre": {"c0": round(s0 - s0 * s0 / (2 * n)), "sigma0": s0, "num": round((1 - s0 / n) * 4096),
                        "den": 4096, "half": half}}
    B.need(set(cfg) == KEYS and mlo <= mhi and ulo <= uhi, "start configuration has the thirteen keys and non-empty windows")
    return cfg


# ---------------------------------------------------------------- sizes, for the projection
def count_terms(setname, cfg):
    """inner terms of weight_chain's main loop if no PT entry is zero (same index arithmetic as the frozen code)"""
    S, d, h, nb, N = B.sizes(setname)
    n, we = S["n"], S["we"]
    ulo, uhi = cfg["u_window"]
    clo, chi = ulo - we, uhi + (n - N) + we
    clo += clo % 2
    chi -= chi % 2
    cen = cfg["c_centre"]
    mlo, mhi = cfg["m_window"]
    tot = 0
    for a in range(mlo, mhi + 1, 2):
        for b in range(a, mhi + 1, 2):
            sab = a + b
            mid = cen["c0"] + (cen["num"] * (sab - cen["sigma0"])) // cen["den"]
            wlo, whi = max(clo, mid - cen["half"]), min(chi, mid + cen["half"])
            lo, hi = max(0, sab - n, (sab - whi + 1) // 2), min(a, (sab - wlo) // 2)
            if lo <= hi:
                tot += hi - lo + 1
    return tot


def dp_cells(setname, cfg):
    """entries kept by the swapped programme over all blocks and live states (delta = 0: one window per block)"""
    S, d, h, nb, N = B.sizes(setname)
    n1 = S["n1"]
    t = n1 - S["t1"] - 1
    tot = 0
    for i in range(1, n1):
        lo, hi = V.dp_window(i, 0, n1, t, cfg)
        lo, hi = max(lo, 0), min(hi, i * nb)
        tot += (min(i, t) - max(0, t + 1 - (n1 - i)) + 1) * max(0, hi - lo + 1)
    return tot


# ---------------------------------------------------------------- the three stages
def stage_a(setname, cfg):
    """Equation (8): (PT, numerator of 1 - sum PT in units 2^-Q, whether the enclosure of Dn is tight enough)"""
    S = V.SPEC[setname]
    Q = cfg["Q"]
    e8 = V.eq8(S["n"], S["w"], S["wr"], cfg)
    B.need(e8["vandermonde"] and e8["mean_exact"] and 0 < e8["Dn_lo"] <= e8["Dn_hi"] < 1 << Q
           and sum(e8["PT"]) < 1 << Q, "Equation (8) checks of compute()")
    ks_ok = (e8["Dn_hi"] - e8["Dn_lo"]) << (GATE_BITS + 1 - S["claim_log2"]) <= e8["Dn_lo"]
    return e8["PT"], (1 << Q) - sum(e8["PT"]), ks_ok


def zero_dp(setname, cfg):
    """the swapped programme with the all-zero G table: (R, threshold, Wk, kernel)"""
    S, d, h, nb, N = B.sizes(setname)
    t_eff = S["n1"] - S["t1"] - 1
    Wk, k0 = U.swap_kernels(nb, [Fraction(0)] * (nb + 1), cfg)
    R, _ = V.run_dp(S["n1"], t_eff, [0] * S["n1"], Wk, {0: k0}, cfg)
    return R, t_eff, Wk, k0


def phi0_of(setname, R, t_eff, cfg):
    """the Phi_0 stage of bracket_lib.chain, repeated.  Also returns (lsum, wsum): sum over the u window of
       weight * (2^P_phi - Phi_0) and of weight, the weight being the reference probability of u times 2^(pk N)."""
    S, d, h, nb, N = B.sizes(setname)
    P, c, PPHI = cfg["P_dp"], cfg["c_shift"], cfg["P_phi"]
    pn, pk = cfg["tilt"]
    qn = (1 << pk) - pn
    ulo, uhi = cfg["u_window"]
    B.need(0 < ulo <= uhi < N, "u window in range")
    shift = pk * N + PPHI - P - c * (t_eff + 1)
    B.need(shift >= 0, "P_phi large enough")
    den = comb(N, ulo) * pn ** ulo * qn ** (N - ulo)
    Phi0, lsum, wsum = [], 0, 0
    for u in range(ulo, uhi + 1):
        x = (R[u - ulo] << shift) // den
        B.need(x <= 1 << PPHI, "Phi_0 at most 1")
        Phi0.append(x)
        lsum += den * ((1 << PPHI) - x)
        wsum += den
        den, rem = divmod(den * (N - u) * pn, (u + 1) * qn)
        B.need(rem == 0, "binomial recurrence exact")
    return Phi0, lsum, wsum


def tail(setname, PT, Phi0, cfg):
    """the weight chain of bracket_lib.chain on a given Phi_0: (numerator, log2 of the denominator, inner terms)"""
    S, d, h, nb, N = B.sizes(setname)
    F = V.Fact(S["n"], cfg["QF"])
    ulo, uhi = cfg["u_window"]
    wc = V.weight_chain(S["n"], N, S["we"], cfg["m_window"][0], PT, ulo, uhi, Phi0, cfg, F)
    return wc["L_num"], wc["L_den_log2"], wc["terms"]


def attempt(setname, cfg):
    claim = V.SPEC[setname]["claim_log2"]
    out = {"config": cfg, "failed": None, "widen": [], "seconds": {}}
    t0 = time.perf_counter()
    PT, lost, ks_ok = stage_a(setname, cfg)
    out["seconds"]["A"] = round(time.perf_counter() - t0, 1)
    out["A_lost_log2"] = lg2(lost, cfg["Q"])
    if not at_most(lost, cfg["Q"], claim - GATE_BITS):
        out.update(failed="A", widen=["m_window"] if ks_ok else ["KS"])
        return out
    t0 = time.perf_counter()
    R, t_eff, _, _ = zero_dp(setname, cfg)
    Phi0, lsum, wsum = phi0_of(setname, R, t_eff, cfg)
    out["seconds"]["B"] = round(time.perf_counter() - t0, 1)
    B.need(wsum > 0, "reference mass of the u window is positive")
    out["B_lost_log2"] = None if lsum == 0 else V.l2(lsum, cfg["P_phi"]) - V.l2(wsum, 0)
    if lsum << (GATE_BITS - claim) > wsum << cfg["P_phi"]:
        out.update(failed="B", widen=["dp_window"])
        return out
    t0 = time.perf_counter()
    num, den, terms = tail(setname, PT, Phi0, cfg)
    out["seconds"]["C"] = round(time.perf_counter() - t0, 1)
    slack = (1 << den) - num
    B.need(slack > 0, "kept mass is below 1")
    out.update(terms=terms, slack_log2=lg2(slack, den))
    if not at_most(slack, den, claim - SLACK_BITS):
        out.update(failed="C", widen=["u_window", "c_centre"])
    return out


def cmd_tune(setname):
    claim = V.SPEC[setname]["claim_log2"]
    cfg = start(setname)
    say("%s start configuration: %s" % (setname, json.dumps(cfg, sort_keys=True)))
    attempts = []
    for k in range(MAX_WIDENINGS + 1):
        a = attempt(setname, cfg)
        attempts.append(a)
        say("%s after %d widenings: A lost 2^%s ; B lost 2^%s ; slack 2^%s (target 2^%d) ; terms %s ; seconds %s" % (
            setname, k, show(a.get("A_lost_log2")), show(a.get("B_lost_log2")) if "B_lost_log2" in a else "not run",
            show(a["slack_log2"]) if "slack_log2" in a else "not run", claim - SLACK_BITS, a.get("terms", "not run"),
            json.dumps(a["seconds"], sort_keys=True)))
        if a["failed"] is None:
            break
        say("   stage %s failed its gate%s" % (a["failed"], "; widening %s by 25%%" % " and ".join(a["widen"]) if k < MAX_WIDENINGS else ""))
        if k < MAX_WIDENINGS:
            wide = B.widened(setname, cfg)              # the frozen 25% rule; only the failed stage's keys are taken
            cfg = json.loads(json.dumps(cfg))
            for key in a["widen"]:
                cfg[key] = wide[key]
    ok = attempts[-1]["failed"] is None
    dump("tune-%s.json" % setname, {"set": setname, "status": "written" if ok else "stop rule 6", "attempts": attempts,
                                    "target_log2": claim - SLACK_BITS, "python": sys.version.split()[0]})
    if ok:
        dump("%s.upper.config.json" % setname, {"config": cfg})
        say("%s: slack 2^%s <= 2^%d as integers; written %s.upper.config.json" % (
            setname, show(attempts[-1]["slack_log2"]), claim - SLACK_BITS, setname))
        return 0
    say("STOP RULE 6: %s slack target not met after %d widenings; no configuration is written and the upper side "
        "of %s is reported as not computed" % (setname, MAX_WIDENINGS, setname))
    return 6


# ---------------------------------------------------------------- timing run and projection
def toy_zero():
    """3 blocks of 4 bits: with the all-zero table the frozen run_dp returns the reference mass of each weight"""
    n1, t1, nb, P, c = 3, 1, 4, 64, 1
    cfg = dict(P_dp=P, c_shift=c, tilt=[3, 3], block_window=[0, 4], u_window=[0, 12],
               dp_window=dict(delta=0, Kb=100, H0=100, sig2=1))
    Wk, k0 = U.swap_kernels(nb, [Fraction(0)] * (nb + 1), cfg)
    T = n1 - t1 - 1
    R, _ = V.run_dp(n1, T, [0] * n1, Wk, {0: k0}, cfg)
    ok = True
    for u in range(13):
        exact = Fraction(comb(12, u) * 3 ** u * 5 ** (12 - u), 8 ** 12)
        got = Fraction(R[u], 1 << (P + c * (T + 1)))
        ok &= got <= exact and exact - got < Fraction(1, 1 << 50)
    return ok


def cmd_time(lower_path):
    setname = "HQC-1"
    S, d, h, nb, N = B.sizes(setname)
    n1 = S["n1"]
    with open(lower_path) as f:
        low = json.load(f)["config"]
    B.need(set(low) == KEYS, "LOWER has the thirteen keys")
    cfg = dict(low, P_dp=BITS, P_phi=BITS, Q=BITS, QF=BITS, Q_hg=BITS, c_shift=1, dp_window=dict(low["dp_window"], delta=0))
    checks = [("the all-zero table keeps the whole mass (toy, frozen run_dp)", toy_zero())]
    t0 = time.perf_counter()
    PT, _, _ = stage_a(setname, cfg)
    t_a = time.perf_counter() - t0
    ulo, uhi = cfg["u_window"]
    t0 = time.perf_counter()
    num, den, terms = tail(setname, PT, [1 << BITS] * (uhi - ulo + 1), cfg)          # Phi_0 = 1
    t_c = time.perf_counter() - t0
    mine = count_terms(setname, cfg)
    checks.append(("inner terms counted here against the frozen weight_chain", mine == terms if all(PT) else mine >= terms))
    say("HQC-1, Phi_0 = 1, narrow windows, %d bits: Equation (8) %.1f s ; weight chain %.1f s for %d inner terms = "
        "%.3e s per term ; mass kept 2^%s" % (BITS, t_a, t_c, terms, t_c / terms, show(lg2(num, den))))
    Wk, k0 = U.swap_kernels(nb, U.g_table(h, 127, B.tabs_for(setname), "upper"), cfg)
    t0 = time.perf_counter()
    _, st = V.run_dp(n1, n1 - S["t1"] - 1, [0] * n1, Wk, {0: k0}, cfg)
    t_dp = time.perf_counter() - t0
    B.need(st["sum_len"] > 0, "the narrow programme keeps some states")
    rate = t_dp / (st["sum_len"] * (nb + 1))
    say("HQC-1, swapped programme, upper table, narrow windows: %.1f s for %d cells = %.3e s per cell and kernel entry" % (
        t_dp, st["sum_len"], rate))
    Rz, t_eff, Wkz, kz = zero_dp(setname, cfg)
    Phi0, _, _ = phi0_of(setname, Rz, t_eff, cfg)
    got = tail(setname, PT, Phi0, cfg)
    ref = B.chain(setname, [0] * n1, {0: kz}, Wkz, t_eff, cfg)
    checks.append(("phi0_of and tail against bracket_lib.chain (numerator and denominator)",
                   got[0] == ref["num"] and got[1] == ref["den_log2"]))
    proj = {}
    for sn in SETS:
        w = start(sn)
        tw, cw = count_terms(sn, w), dp_cells(sn, w)
        table = t_c / terms * tw + rate * cw * (B.sizes(sn)[3] + 1)
        proj[sn] = {"terms": tw, "dp_cells": cw, "table_seconds": round(table)}
        say("%s start configuration: %.2e inner terms, %.2e programme cells ; one wide table about %.0f min ; tune "
            "(one table per attempt, less the programme) and step 10 (two tables), without Equation (8): about %.1f h" % (
                sn, tw, cw, table / 60, 3 * table / 3600))
    for name, ok in checks:
        say("  [%s] %s" % ("PASS" if ok else "FAIL", name))
    good = all(ok for _, ok in checks)
    dump(os.path.basename(TIMING), {"seconds_per_term": t_c / terms, "dp_seconds_per_cell": rate, "bits": BITS,
                                    "projection": proj, "checks_passed": good, "python": sys.version.split()[0]})
    say("TIMING CHECKS %s" % ("PASSED" if good else "FAILED: do not tune"))
    return 0 if good else 1


def cmd_fits(setname, secs):
    with open(here("tune-%s.json" % setname)) as f:
        rec = json.load(f)
    with open(TIMING) as f:
        tim = json.load(f)
    with open(here("%s.upper.config.json" % setname)) as f:
        cfg = json.load(f)["config"]
    last = rec["attempts"][-1]
    B.need(rec["status"] == "written" and last["config"] == cfg and tim["checks_passed"], "tune record, configuration and timing agree")
    sec = last["seconds"]
    dp = tim["dp_seconds_per_cell"] * dp_cells(setname, cfg) * (B.sizes(setname)[3] + 1)
    need_s = DIRECT_ALLOW + sec["A"] + 2 * (dp + sec["B"] + sec["C"])
    fit = MARGIN * need_s <= secs
    say("%s step 10 projected: %.0f s (narrow chain %d allowed, Equation (8) %.0f, two tables of programme %.0f + "
        "Phi_0 %.0f + weight chain %.0f) ; times %.1f = %.0f s against %.0f s available: %s" % (
            setname, need_s, DIRECT_ALLOW, sec["A"], dp, sec["B"], sec["C"], MARGIN, MARGIN * need_s, secs,
            "FITS" if fit else "DOES NOT FIT"))
    return 0 if fit else 3


def main(argv):
    if len(argv) in (2, 3) and argv[1] == "time":
        return cmd_time(argv[2] if len(argv) == 3 else here("HQC-1.best.config.json"))
    if len(argv) == 3 and argv[1] == "tune" and argv[2] in SETS:
        return cmd_tune(argv[2])
    if len(argv) == 4 and argv[1] == "fits" and argv[2] in SETS:
        return cmd_fits(argv[2], float(argv[3]))
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
