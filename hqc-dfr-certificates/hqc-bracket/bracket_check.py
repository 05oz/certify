# hqc-bracket/bracket_check.py
#!/usr/bin/env python3
"""bracket_check.py: frozen by commit before the first run.

    python3 -I bracket_check.py SET CERT RECORD    recompute both sides and report the comparisons.
                                                   Exit 0 iff every recomputed field agrees, the order
                                                   L <= P_G_lo <= U holds and the enclosure (P7) is not negative.
                                                   L > 2^claim is reported and is not required.
    python3 -I bracket_check.py --tamper CERT      twelve changed fields must each be rejected (task 5)

Lower side: the unchanged verifier runs in full.  A certificate passes here iff the verifier's only failed
check, if any, is its last one, "L > 2^claim (exact integers)".
Upper side: the three numbers of the record are recomputed by bracket_upper.bracket and compared as integers."""
import json
import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import bracket_lib as B
import bracket_upper as U

V = B.V
LCHECK = "L > 2^claim (exact integers)"               # assumption A3


def lower(path):
    V.verify(path)
    names = [c[0] for c in V.CHECKS]
    return LCHECK in names and all(c[1] or c[0] == LCHECK for c in V.CHECKS)


def lt(a, b):
    """a < b for a, b = (numerator, log2 of the denominator), integers only"""
    return a[0] << b[1] < b[0] << a[1]


def run(setname, cert_path, rec_path):
    claim = V.SPEC[setname]["claim_log2"]
    if not lower(cert_path):
        print("\nLOWER SIDE REJECTED: a check other than '%s' failed" % LCHECK)
        return 1
    with open(cert_path) as f:
        cert = json.load(f)
    with open(rec_path) as f:
        rec = json.load(f)
    if not (cert["set"] == rec["set"] == setname and rec["lower_config"] == cert["config"]):
        print("\nREJECTED: set names differ, or the record's P_G_lo was not built with the certificate's configuration")
        return 1
    L = (int(cert["results"]["L"]["num_hex"], 16), cert["results"]["L"]["den_log2"])    # equal to the recomputation
    got = U.bracket(setname, cert["config"], rec["upper_config"])
    same = all(V.hx(got[k][0]) == rec[k]["num_hex"] and got[k][1] == rec[k]["den_log2"] for k in ("P_G_lo", "U_ds", "U"))
    P, Uds, Uu, C = got["P_G_lo"], got["U_ds"], got["U"], (1, -claim)
    order = not lt(P, L) and not lt(Uu, P)
    p7 = V.l2(*Uds) - V.l2(*P)
    print("")
    print("%s, claim 2^%d, message %s" % (setname, claim, cert["message_hex"]))
    print("  record equals recomputation (three numerators, three denominators): %s" % same)
    print("  P4  log2 L       = %.6f   L > 2^claim: %s" % (V.l2(*L), lt(C, L)))
    print("  P5  log2 P_G_lo  = %.6f   P_G_lo > 2^claim: %s" % (V.l2(*P), lt(C, P)))
    print("  P6  log2 U       = %.6f   U < 2^claim: %s" % (V.l2(*Uu), lt(Uu, C)))
    print("  P7  enclosure, complement minus direct on the a = 127 Dawson-Sankoff table: %+.6f bits ; not negative as integers: %s" % (p7, not lt(Uds, P)))
    print("  order L <= P_G_lo <= U as integers: %s" % order)
    print("  P8  against Table 8: %s" % ("above" if lt(C, L) else "below, for every message" if lt(Uu, C) else "not decided"))
    if lt(Uds, P) or lt(Uu, L):
        print("  STOP RULE 2: P7 is negative or U < L. Nothing is written.")
    ok = same and order and not lt(Uds, P)
    print("BRACKET %s" % ("CHECKED" if ok else "REJECTED"))
    return 0 if ok else 1


def flip(v):
    return v[:-1] + ("1" if v[-1] == "0" else "0")


TAMPER = [(("claim_log2",), lambda v: v - 1), (("params", "t1"), lambda v: v + 1), (("message_hex",), flip),
          (("config", "Q_hg"), lambda v: v + 8), (("results", "low7"), lambda v: [v[0] ^ 1] + v[1:]),
          (("results", "kernels_sha256"), flip), (("results", "dp", "R_sum_hex"), flip), (("results", "phi0", "sha256"), flip),
          (("results", "eq8", "PT_sum_hex"), flip), (("results", "phic", "sha256"), flip),
          (("results", "L", "num_hex"), flip), (("results", "L", "exceeds_claim"), lambda v: not v)]


def tamper(cert_path):
    with open(cert_path) as f:
        cert = json.load(f)
    lines = ["unchanged certificate: %s" % ("passes" if lower(cert_path) else "REJECTED")]
    tmp = cert_path + ".tampered.json"
    nrej = 0
    for path, fn in TAMPER:
        c = json.loads(json.dumps(cert))
        node = c
        for k in path[:-1]:
            node = node[k]
        node[path[-1]] = fn(node[path[-1]])
        with open(tmp, "w") as f:
            json.dump(c, f)
        rej = not lower(tmp)
        nrej += rej
        lines.append("changed %-28s %s" % (".".join(path), "rejected" if rej else "NOT REJECTED"))
    os.remove(tmp)
    print("\n" + "\n".join(lines))
    print("%d of %d changed fields rejected" % (nrej, len(TAMPER)))
    return 0 if lines[0].endswith("passes") and nrej == len(TAMPER) else 1


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--tamper":
        sys.exit(tamper(sys.argv[2]))
    if len(sys.argv) == 4 and sys.argv[1] in V.SPEC:
        sys.exit(run(*sys.argv[1:4]))
    print(__doc__)
    sys.exit(2)
