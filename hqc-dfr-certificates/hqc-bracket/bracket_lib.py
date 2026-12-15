# hqc-bracket/bracket_lib.py
#!/usr/bin/env python3
"""bracket_lib.py: loader for the unchanged verifier and the chain driver (design section 3).

    python3 -I bracket_lib.py selftest                    the verifier's self-test, run through the loader
    python3 -I bracket_lib.py control SET FILE            P3; FILE is a certificate or a builder configuration
    python3 -I bracket_lib.py rank SET BASE SEARCH OUT    L for BASE's message and the top 8 of SEARCH, same
                                                          configuration; writes the best as a builder configuration
    python3 -I bracket_lib.py widen SET FILE              task 4 test: every window 25% wider
"""
import sys

if sys.version_info < (3, 12) or not sys.flags.isolated or sys.flags.optimize:
    sys.exit("run as  python3 -I <script> ...  (Python 3.12 or later, isolated mode, without -O)")
import hashlib
import json
import os
import types
from fractions import Fraction
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
VERIFIER_PATH = os.path.join(HERE, os.pardir, "verify_hqc_lb.py")          # assumption A2
VERIFIER_SHA256 = "6c74f80a02d4616fe3cdbd59d2a0e65952107c4bcac259048d511107311c7185"  # A1: SHA256SUMS of v0.21.1, line 9


def need(ok, what):
    if not ok:
        raise RuntimeError("check failed: " + what)


def load_verifier():
    with open(VERIFIER_PATH, "rb") as f:
        raw = f.read()
    got = hashlib.sha256(raw).hexdigest()
    if got != VERIFIER_SHA256:
        sys.exit("verify_hqc_lb.py has SHA-256 %s, pinned is %s: nothing is run" % (got, VERIFIER_SHA256))
    mod = types.ModuleType("verify_hqc_lb")
    mod.__file__ = VERIFIER_PATH
    exec(compile(raw, VERIFIER_PATH, "exec"), mod.__dict__)     # the bytes that were hashed are the bytes that run
    return mod


V = load_verifier()
_TABS = {}
_E8 = {}


def sizes(setname):
    S = V.SPEC[setname]
    d = 64 * S["mult"]
    return S, d, d // 2, 2 * d, S["n1"] * 2 * d                 # S, d, h, nb, N


def lg(r):
    return V.l2(r["num"], r["den_log2"])


def tabs_for(setname):
    """exact block counts of step (3), after the code facts they rest on"""
    mult = V.SPEC[setname]["mult"]
    if mult not in _TABS:
        need(V.check_code_facts(mult), "inner code facts")
        T1, B1, Q2, ident = V.block_counts(32 * mult)
        need(ident, "all-pattern identity")
        _TABS[mult] = (T1, B1, Q2)
    return _TABS[mult]


def symbols(setname, message_hex):
    S = V.SPEC[setname]
    g = V.RS_GEN_PRINTED[setname]
    need(g == V.rs_generator_from_roots(S["t1"]), "printed generator = product over the roots")
    msg = list(bytes.fromhex(message_hex))
    need(len(msg) == S["k1"], "message has k1 bytes")
    cw = V.rs_encode(msg, S["n1"], S["k1"], g)
    need(cw[S["n1"] - S["k1"]:] == msg and all(V.poly_eval(cw, V.gf_pow(3, i)) == 0 for i in range(1, 2 * S["t1"] + 1)),
         "systematic codeword with zero syndromes")
    return cw


def low7_of(setname, message_hex):
    return [c & 0x7F for c in symbols(setname, message_hex)]


def chain(setname, low7, kern, Wk, t_eff, cfg):
    """run_dp with threshold t_eff, then the Phi_0 stage of compute(), eq8 and weight_chain.
       Returns a lower bound num / 2^den_log2 on Pr[more than t_eff blocks are counted]."""
    S, d, h, nb, N = sizes(setname)
    n, we = S["n"], S["we"]
    R, _ = V.run_dp(S["n1"], t_eff, low7, Wk, kern, cfg)
    P, c, PPHI = cfg["P_dp"], cfg["c_shift"], cfg["P_phi"]
    pn, pk = cfg["tilt"]
    qn = (1 << pk) - pn
    ulo, uhi = cfg["u_window"]
    need(0 < ulo <= uhi < N, "u window in range")
    shift = pk * N + PPHI - P - c * (t_eff + 1)
    need(shift >= 0, "P_phi large enough")
    den = comb(N, ulo) * pn ** ulo * qn ** (N - ulo)
    Phi0 = []
    for u in range(ulo, uhi + 1):
        Phi0.append((R[u - ulo] << shift) // den)
        den, rem = divmod(den * (N - u) * pn, (u + 1) * qn)
        need(rem == 0, "binomial recurrence exact")
    need(max(Phi0) <= 1 << PPHI, "Phi_0 at most 1")
    key = (setname, cfg["Q"], cfg["QF"], cfg["KS"], tuple(cfg["m_window"]), cfg["Q_hg"])
    if key not in _E8:                                           # message-independent; one entry is kept
        e8 = V.eq8(n, S["w"], S["wr"], cfg)
        need(e8["vandermonde"] and e8["mean_exact"] and 0 < e8["Dn_lo"] <= e8["Dn_hi"] < 1 << cfg["Q"]
             and sum(e8["PT"]) < 1 << cfg["Q"], "Equation (8) checks of compute()")
        F = V.Fact(n, cfg["QF"])
        QH = cfg["Q_hg"]
        for i, a, b in ((0, 1, 1), (3, 10, 7), (we // 3, we, we), (we, n // 4, we)):
            exact = Fraction(comb(a, i) * comb(n - a, b - i), comb(n, b))
            lo = Fraction(F.hg_lo(i, n, a, b, QH), 1 << QH)
            need(lo <= exact <= lo + exact / (1 << (cfg["QF"] - 40)) + Fraction(1, 1 << QH), "factorial tables")
        _E8.clear()
        _E8[key] = (e8["PT"], F)
    PT, F = _E8[key]
    wc = V.weight_chain(n, N, we, cfg["m_window"][0], PT, ulo, uhi, Phi0, cfg, F)
    return dict(num=wc["L_num"], den_log2=wc["L_den_log2"], terms=wc["terms"])


def direct(setname, low7, cfg):
    """the note's lower chain for a list of low 7 bits: a real message, or [127] * n1 for P_G_lo"""
    S = V.SPEC[setname]
    Wk, kern, ok = V.build_kernels(S["mult"], sorted(set(low7)), tabs_for(setname), cfg)
    need(ok, "0 <= lower count <= C(nb,j)")
    return chain(setname, low7, kern, Wk, S["t1"], cfg)


def widened(setname, cfg):
    """every window 25% longer (an eighth of its length on each side), clipped to the ranges the verifier asserts"""
    S, d, h, nb, N = sizes(setname)
    s = S["w"] * S["wr"]
    out = json.loads(json.dumps(cfg))

    def grow(key, lo_min, hi_max, step=1):
        lo, hi = cfg[key]
        e = -(-(hi - lo) // 8)
        e += -e % step
        out[key] = [max(lo_min, lo - e), min(hi_max, hi + e)]
    grow("u_window", 1, N - 1)
    grow("block_window", 0, nb)
    mtop = min(s - 2, S["n"] - 1)
    grow("m_window", 2 - s % 2, mtop - (mtop - s) % 2, 2)       # step 2 keeps the parity of w * wr
    out["c_centre"]["half"] += -(-cfg["c_centre"]["half"] // 4)
    out["KS"] += -(-cfg["KS"] // 4)
    for k in ("Kb", "H0"):
        out["dp_window"][k] += -(-cfg["dp_window"][k] // 4)
    return out


def widen_move(setname, low7, cfg, r=None):
    """(log2 L(widened) - log2 L(cfg), widened configuration, its result)"""
    r = r or direct(setname, low7, cfg)
    wide = widened(setname, cfg)
    r2 = direct(setname, low7, wide)
    return lg(r2) - lg(r), wide, r2


def rank(setname, base_path, search_path, out_path):
    with open(base_path) as f:
        base = json.load(f)
    with open(search_path) as f:
        top = json.load(f)["top"]
    cfg = base["config"]
    best = None
    for mh in dict.fromkeys([base["message_hex"]] + [t["message_hex"] for t in top[:8]]):
        low7 = low7_of(setname, mh)
        r = direct(setname, low7, cfg)                           # same configuration, so same denominator
        print("%s  mean low7 %.4f  log2 L = %.6f" % (mh, sum(low7) / len(low7), lg(r)))
        sys.stdout.flush()
        if best is None or r["num"] > best[0]:                   # the base message is first and wins ties
            best = (r["num"], mh, lg(r))
    with open(out_path, "w") as f:
        json.dump({"config": cfg, "message_hex": best[1], "date": "",
                   "notes": "best of the base message and the top 8 of %s" % os.path.basename(search_path)}, f, indent=1, sort_keys=True)
        f.write("\n")
    print("P4 %s: best message %s, log2 L = %.6f, written to %s" % (setname, best[1], best[2], out_path))
    return 0


def main(argv):
    cmd = argv[1] if len(argv) > 1 else ""
    if cmd == "selftest":
        return V.selftest()
    if cmd == "rank" and len(argv) == 6:
        return rank(*argv[2:6])
    if cmd in ("control", "widen") and len(argv) == 4:
        setname = argv[2]
        with open(argv[3]) as f:
            spec = json.load(f)
        low7 = low7_of(setname, spec["message_hex"])
        r = direct(setname, low7, spec["config"])
        print("%s message %s: log2 L = %.6f" % (setname, spec["message_hex"], lg(r)))
        if cmd == "widen":
            move = widen_move(setname, low7, spec["config"], r)[0]
            print("widening every window by 25%% moves log2 L by %+.3e bits (task 4 asks for under 1e-4)" % move)
            return 0 if abs(move) < 1e-4 else 1
        if "results" in spec:
            same = V.hx(r["num"]) == spec["results"]["L"]["num_hex"] and r["den_log2"] == spec["results"]["L"]["den_log2"]
            print("P3 %s: L_num %s the certificate's" % ("PASS" if same else "FAIL", "identical to" if same else "DIFFERS from"))
            return 0 if same else 1
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
