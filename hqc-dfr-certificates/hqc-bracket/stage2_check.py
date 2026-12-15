#!/usr/bin/env python3
"""stage2_check.py: checker of a stage 2 record.

    python3 -I stage2_check.py SET RECORD STAGE2    RECORD: the step 10 record; STAGE2: the record of bracket_stage2

Recomputed here, all compared as integers: the block table (frozen counts plus block_s3), P_G_lo (frozen
bracket_lib.direct, a = 127 in every block), U (frozen bracket_upper.complement, kind "upper") and U_stage2
(bracket_stage2.complement_with on the third-order table).
Exit 0 iff the two records agree with each other and with the recomputation, the gate P_G_lo < 2^claim < U holds
and the order P_G_lo <= U_stage2 <= U holds.  U_stage2 < 2^claim is reported and is not required."""
import sys

if sys.version_info < (3, 12) or not sys.flags.isolated or sys.flags.optimize:
    sys.exit("run as  python3 -I stage2_check.py ...  (Python 3.12 or later, isolated mode, without -O)")
import json
import os
import time

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import bracket_lib as B
import bracket_upper as U
import bracket_check as BC
import block_s3 as S3
import bracket_stage2 as ST

V = B.V


def run(setname, rec_path, st_path):
    claim = V.SPEC[setname]["claim_log2"]
    with open(rec_path) as f:
        rec = json.load(f)
    with open(st_path) as f:
        st = json.load(f)
    head = (rec["set"] == st["set"] == setname and st.get("stage") == 2 and st.get("control_U_identical") is True
            and st["lower_config"] == rec["lower_config"] and st["upper_config"] == rec["upper_config"]
            and all(st["base"][k]["num_hex"] == rec[k]["num_hex"] and st["base"][k]["den_log2"] == rec[k]["den_log2"]
                    for k in ("P_G_lo", "U")))
    if not head:
        print("\nREJECTED: the stage 2 record does not belong to this set and this step 10 record")
        return 1
    t0 = time.perf_counter()
    g3, info = S3.hqc_table(setname)
    same_block = S3.block_record(g3, info) == st["block"]
    print("      (block table: %.0f s)" % (time.perf_counter() - t0))
    sys.stdout.flush()
    r = B.direct(setname, [127] * V.SPEC[setname]["n1"], rec["lower_config"])
    P = (r["num"], r["den_log2"])
    print("      (P_G_lo: %.0f s so far)" % (time.perf_counter() - t0))
    sys.stdout.flush()
    Uu = U.complement(setname, rec["upper_config"], "upper")     # adjacent wide tables: Equation (8) is computed once
    print("      (U: %.0f s so far)" % (time.perf_counter() - t0))
    sys.stdout.flush()
    U2 = ST.complement_with(setname, rec["upper_config"], g3)
    print("      (three tables: %.0f s)" % (time.perf_counter() - t0))
    C = (1, -claim)
    same = same_block and ST.same(P, rec["P_G_lo"]) and ST.same(Uu, rec["U"]) and ST.same(U2, st["U_stage2"])
    gate = BC.lt(P, C) and BC.lt(C, Uu)
    order = not BC.lt(U2, P) and not BC.lt(Uu, U2)
    print("")
    print("%s, claim 2^%d, stage 2: third-order block bound in the complement programme" % (setname, claim))
    print("  record equals recomputation (block table, P_G_lo, U, U_stage2; numerators and denominators): %s" % same)
    print("  gate P_G_lo < 2^claim < U as integers: %s" % gate)
    print("  P5  log2 P_G_lo   = %.6f" % V.l2(*P))
    print("  P6  log2 U        = %.6f" % V.l2(*Uu))
    print("  P9  log2 U_stage2 = %.6f   U_stage2 < 2^claim: %s" % (V.l2(*U2), BC.lt(U2, C)))
    print("      %s" % ST.p9_text(setname, V.l2(*U2)))
    print("  order P_G_lo <= U_stage2 <= U as integers: %s" % order)
    print("  against Table 8 with the stage 2 upper end: %s" % ("below, for every message" if BC.lt(U2, C) else "not decided"))
    if BC.lt(U2, P):
        print("  CONTRADICTION: U_stage2 < P_G_lo, an upper bound on P_G below a lower bound on it. Treat as stop rule 2. Nothing is written.")
    ok = same and gate and order
    print("STAGE 2 %s" % ("CHECKED" if ok else "REJECTED"))
    return 0 if ok else 1


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] in V.SPEC:
        sys.exit(run(*sys.argv[1:4]))
    print(__doc__)
    sys.exit(2)
