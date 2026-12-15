# hqc-bracket/hqc3_config.py
#!/usr/bin/env python3
"""hqc3_config.py [SET [MESSAGE_HEX]] : derives SET.config.json (task 4).  Default: HQC-3 and the 7.3 message.

Floats are used only to choose windows; any configuration gives a valid lower bound.  The start is generous
(multipliers below are hand estimates, not measured).  Then every window is widened by 25% until that moves
log2 L by under 1e-4 bits, at most three times.  The configuration written is the one that passed the test."""
import json
import os
import sys
from math import comb, sqrt

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import bracket_lib as B

V = B.V
M73 = "7bf7fd7878fefaf87ff27270fef0f0f86c69e360eff3ebf7"


def start(setname):
    S, d, h, nb, N = B.sizes(setname)
    n, w, wr, we = S["n"], S["w"], S["wr"], S["we"]
    s = w * wr
    p = sum(comb(w, j) * comb(n - w, wr - j) for j in range(1, min(w, wr) + 1, 2)) / comb(n, wr)   # Pr[coordinate odd]
    mm, sm = n * p, sqrt(n * p * (1 - p))             # w(t_i): mean, unconditioned deviation
    si = sqrt(n) * p * (1 - p)                        # deviation of the overlap i of t_1 and t_2
    mu_c = 2 * n * p * (1 - p)
    mu_u = (mu_c + we - 2 * mu_c * we / n) * N / n    # mean weight of the truncated error
    su = sqrt(2 * sm * sm * (1 - 2 * p) ** 2 + 4 * si * si)
    ulo, uhi = int(mu_u), min(int(mu_u + 24 * su), N // 2)       # failures live well above the mean
    pt = (ulo + uhi) / (2 * N)
    sb = sqrt(nb * pt * (1 - pt))
    s0 = 2 * int(mm)

    def par(x):                                       # largest integer <= x with the parity of w * wr
        return int(x) - (int(x) - s) % 2
    return {"P_dp": 256, "c_shift": 8, "tilt": [round(pt * 65536), 16],
            "block_window": [max(0, int(nb * pt - 12 * sb)), min(nb, int(nb * pt + 12 * sb))],
            "u_window": [ulo, uhi],
            "dp_window": {"delta": 0, "Kb": 0, "H0": N, "sig2": 0},             # no pruning beyond the fixed-point floor
            "Q": 256, "Q_hg": 256, "QF": 256, "P_phi": 512, "KS": int(14 * sqrt(s)) + 1,
            "m_window": [par(mm - 4 * sm), par(mm + 14 * sm)],
            "c_centre": {"c0": int(s0 - s0 * s0 / (2 * n) + 8 * si), "sigma0": s0,
                         "num": round((1 - 2 * p) * 1024), "den": 1024, "half": int(24 * si)}}


def main(argv):
    setname = argv[1] if len(argv) > 1 else "HQC-3"
    mh = argv[2] if len(argv) > 2 else M73
    low7 = B.low7_of(setname, mh)
    cfg = start(setname)
    r = B.direct(setname, low7, cfg)
    for widenings in range(4):
        move, wide, r2 = B.widen_move(setname, low7, cfg, r)
        print("after %d widenings: log2 L = %.6f ; a further 25%% moves it by %+.3e bits" % (widenings, B.lg(r), move))
        sys.stdout.flush()
        if abs(move) < 1e-4:
            out = "%s.config.json" % setname
            with open(out, "w") as f:
                json.dump({"config": cfg, "message_hex": mh, "date": "",
                           "notes": "derived by hqc3_config.py, %d widenings" % widenings}, f, indent=1, sort_keys=True)
                f.write("\n")
            print("P3 %s, message %s: log2 L = %.6f ; written %s" % (setname, mh, B.lg(r), out))
            return 0
        cfg, r = wide, r2
    print("not stable after three widenings: nothing written; change the multipliers in start() and log why")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
