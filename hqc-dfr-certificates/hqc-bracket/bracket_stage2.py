#!/usr/bin/env python3
"""bracket_stage2.py: stage 2 of the design (section 4).  The third-order block bound of block_s3 enters the
complement programme of bracket_upper and gives U_stage2 (prediction P9).

    python3 -I bracket_stage2.py SET RECORD OUT     RECORD: the step 10 record upper-SET.json; writes the record OUT

Order of work: (1) the gate P_G_lo < 2^claim < U on RECORD, as integers; exit 4 and nothing is run if it is closed.
(2) The block table, with its checks against the frozen code.  (3) Control: the path used here, fed with the frozen
second-order table, must give RECORD's U, numerator and denominator; exit 1 and nothing is written otherwise.
(4) U_stage2 with the wide configuration of RECORD.  The frozen scripts are imported and not changed."""
import sys

if sys.version_info < (3, 12) or not sys.flags.isolated or sys.flags.optimize:
    sys.exit("run as  python3 -I bracket_stage2.py ...  (Python 3.12 or later, isolated mode, without -O)")
import json
import os
import time

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import bracket_lib as B                  # pins the verifier by SHA-256 before anything runs
import bracket_upper as U
import bracket_check as BC               # only for lt; importing it runs nothing (assumption C5)
import block_s3 as S3

V = B.V
P9 = {"HQC-3": (-191.8, -192.4, -191.3)}     # copied from PREDICTIONS-bracket-v1.md; used for one printed line only


def pair(node):
    return int(node["num_hex"], 16), node["den_log2"]


def node(x):
    return {"num_hex": V.hx(x[0]), "den_log2": x[1], "log2": V.l2(*x)}


def same(x, nd):
    return V.hx(x[0]) == nd["num_hex"] and x[1] == nd["den_log2"]


def gate(setname, rec):
    """P_G_lo < 2^claim < U, integers only"""
    C = (1, -V.SPEC[setname]["claim_log2"])
    return BC.lt(pair(rec["P_G_lo"]), C) and BC.lt(C, pair(rec["U"]))


def p9_text(setname, x):
    if setname not in P9:
        return "no hashed P9 line for %s" % setname
    c, lo, hi = P9[setname]
    if lo <= x <= hi:
        where = "in range"
    else:
        where = "MISS, %s the range by %.3f (range width %.1f)" % ("below" if x < lo else "above", lo - x if x < lo else x - hi, hi - lo)
    return "hashed P9 line: %.1f (%.1f to %.1f): %s" % (c, lo, hi, where)


def complement_with(setname, cfg, g):
    """the body of bracket_upper.complement with the table passed in:
       1 - (lower bound on Pr[more than n1 - t1 - 1 blocks not in G]) as (numerator, log2 of the denominator)"""
    S, d, h, nb, N = B.sizes(setname)
    Wk, k0 = U.swap_kernels(nb, g, cfg)
    r = B.chain(setname, [0] * S["n1"], {0: k0}, Wk, S["n1"] - S["t1"] - 1, cfg)
    num = (1 << r["den_log2"]) - r["num"]
    B.need(num > 0, "complement is positive")
    return num, r["den_log2"]


def say(text):
    print(text)
    sys.stdout.flush()


def build(setname, rec_path, out_path):
    with open(rec_path) as f:
        rec = json.load(f)
    B.need(rec["set"] == setname, "the record is for this set")
    claim = V.SPEC[setname]["claim_log2"]
    if not gate(setname, rec):
        say("%s gate P_G_lo < 2^%d < U as integers: closed on %s. Nothing is run." % (setname, claim, rec_path))
        return 4
    say("%s gate P_G_lo < 2^%d < U as integers: open" % (setname, claim))
    wide = rec["upper_config"]
    S, d, h, nb, N = B.sizes(setname)
    t0 = time.perf_counter()
    g3, info = S3.hqc_table(setname)
    say("      (block table: %.0f s)" % (time.perf_counter() - t0))
    ctl = complement_with(setname, wide, U.g_table(h, 127, B.tabs_for(setname), "upper"))
    say("      (control: %.0f s so far)" % (time.perf_counter() - t0))
    if not same(ctl, rec["U"]):
        say("CONTROL FAIL: the stage 2 path with the frozen second-order table gives log2 = %.6f, the record's U is %.6f; "
            "numerator or denominator differ. Nothing is written." % (V.l2(*ctl), V.l2(*pair(rec["U"]))))
        return 1
    say("control PASS: the stage 2 path with the frozen second-order table gives the record's U, numerator and "
        "denominator identical (log2 = %.6f)" % V.l2(*ctl))
    u2 = complement_with(setname, wide, g3)
    say("      (stage 2 table: %.0f s so far)" % (time.perf_counter() - t0))
    out = {"set": setname, "stage": 2, "python": sys.version.split()[0], "lower_config": rec["lower_config"],
           "upper_config": wide, "base": {"P_G_lo": rec["P_G_lo"], "U": rec["U"]}, "block": S3.block_record(g3, info),
           "control_U_identical": True, "U_stage2": node(u2)}
    with open(out_path, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")
    x = out["U_stage2"]["log2"]
    say("%s U_stage2: log2 = %.6f   U_stage2 < 2^%d: %s" % (setname, x, claim, BC.lt(u2, (1, -claim))))
    say("   %s (laptop value; the official line is the check job's)" % p9_text(setname, x))
    say("written %s" % out_path)
    return 0


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] in V.SPEC:
        sys.exit(build(*sys.argv[1:4]))
    print(__doc__)
    sys.exit(2)
