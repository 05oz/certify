#!/usr/bin/env python3
"""
hqc3_params_check.py: the parameters of HQC-3, transcribed here a third time from the specification v5.1, against
numbers the specification derives from them. Python standard library only; check_all.py runs it as its step 8.

    python3 -I hqc3_params_check.py          (from hqc-bracket/; on Windows: python -I hqc3_params_check.py)

verify_hqc_lb.py transcribes the parameters of all three sets, and tie_rule_check.py transcribes those of HQC-1 and
HQC-5 a second time and checks them against values the specification derives from them (its check A). For HQC-3
the verifier's transcription stood alone until this program. Checks (the labels are printed with each result):
  P  The parameters (n, n1, k1, t1, multiplicity, w, wr, we) of Tables 6, 7 and 8 and the exponent -192 of the DFR
     column of Table 8, as transcribed here, equal those of HQC-3.best.cert.json, which the verifier checks against
     its own transcription (check_all.py, step 6).
  T  The tables agree with each other: t1 = (d1 - 1) / 2 for the code [56, 24, 33] of Table 6; n2' = 128 x
     multiplicity for the code [640, 8, 320] of Table 7; and n1 n2' = 8 n1 n2 with n2 = 80 bytes (Tables 7 and 8).
  A  n is the smallest prime above n1 n2' = n1 x 128 x multiplicity for which 2 is primitive (Section 2 calls a prime
     n primitive when 2 has order n - 1 modulo n; Section 4.1 takes the smallest such n above n1 n2'); and p* of
     Proposition 6.1.2 (Equation (2), with p~ of Proposition 6.1.1), computed exactly from n, w, wr and we, gives
     the Model 1 mean n1 n2' p* and variance n1 n2' p* (1 - p*) printed in Table 15 for HQC-3, 13 030.2 and
     8 292.9, each within half a unit of the last printed digit.
  S  The comparison with Table 15 pins w, wr and we: a change of one unit in w, in wr, in we, or in wr and we
     together moves the mean or the variance outside that range.
Exit code 0 iff every check passes. Writes no files.
"""
import sys

if __name__ == "__main__" and (not sys.flags.isolated or sys.flags.optimize):
    sys.stderr.write("hqc3_params_check.py: run it as  python3 -I hqc3_params_check.py  (isolated mode, without -O)\n")
    sys.exit(2)
import json  # noqa: E402
import os  # noqa: E402
from fractions import Fraction  # noqa: E402
from math import comb  # noqa: E402

HERE = os.path.dirname(os.path.realpath(__file__))
# Transcribed from the specification v5.1 (edition of 9 November 2026): Table 6 (sRS [56, 24, 33], t1 = 16), Table 7
# (rm_multiplicity 5, dRM [640, 8, 320], n2 = 80), Table 8 (n1 56, n2 80, n 35 851, k 192, w 101, wr = we 114,
# DFR < 2^-192) and Table 15 (HQC-3, Model 1: mean 13 030.2, variance 8 292.9).
HQC3 = dict(n=35851, n1=56, k1=24, t1=16, mult=5, w=101, wr=114, we=114)
CLAIM = -192
RS_CODE = (56, 24, 33)
DRM_CODE = (640, 8, 320)
N2_BYTES = 80
TABLE15 = ("13030.2", "8292.9")
RESULTS = []


def report(label, ok, text):
    RESULTS.append(ok)
    print("  [%s] %s  %s" % ("PASS" if ok else "FAIL", label, text))


def is_prime(p):
    if p < 2:
        return False
    d = 2
    while d * d <= p:
        if p % d == 0:
            return False
        d += 1
    return True


def prime_factors(m):
    out, d = [], 2
    while d * d <= m:
        if m % d == 0:
            out.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        out.append(m)
    return out


def two_is_primitive(p):
    """2 has order p - 1 modulo the prime p"""
    return all(pow(2, (p - 1) // q, p) != 1 for q in prime_factors(p - 1))


def model1(n, w, wr, we, N):
    """the Model 1 mean N p* and variance N p* (1 - p*), exactly: p~ of Proposition 6.1.1, p* of Equation (2)"""
    total = sum(comb(n, l) * comb(n - l, w - l) * comb(n - w, wr - l) for l in range(1, min(w, wr) + 1, 2))
    pt = Fraction(total, comb(n, w) * comb(n, wr))
    ps = 2 * pt * (1 - pt) * (1 - Fraction(we, n)) + ((1 - pt) ** 2 + pt ** 2) * Fraction(we, n)
    return N * ps, N * ps * (1 - ps)


def near_table15(mean, var):
    half = Fraction(1, 20)
    return abs(mean - Fraction(TABLE15[0])) <= half and abs(var - Fraction(TABLE15[1])) <= half


def main():
    del RESULTS[:]
    print("hqc3_params_check.py ; python %s" % sys.version.split()[0])
    keys = ("n", "n1", "k1", "t1", "mult", "w", "wr", "we")
    try:
        with open(os.path.join(HERE, "HQC-3.best.cert.json")) as f:
            cert = json.load(f)
        same = cert.get("params") == HQC3 and cert.get("claim_log2") == CLAIM and cert.get("set") == "HQC-3"
    except (OSError, ValueError) as ex:
        same = False
        print("  HQC-3.best.cert.json unreadable: %s: %s" % (type(ex).__name__, ex))
    report("P", same, "parameters %s and Table 8 exponent %d equal those of HQC-3.best.cert.json"
           % (", ".join("%s=%d" % (k, HQC3[k]) for k in keys), CLAIM))
    n1, k1, d1 = RS_CODE
    report("T", (n1, k1) == (HQC3["n1"], HQC3["k1"]) and (d1 - 1) // 2 == HQC3["t1"] and d1 % 2 == 1,
           "Table 6: sRS [%d, %d, %d] corrects t1 = (d1 - 1) / 2 = %d errors" % (n1, k1, d1, (d1 - 1) // 2))
    N = HQC3["n1"] * 128 * HQC3["mult"]
    report("T", DRM_CODE[0] == 128 * HQC3["mult"] and N == 8 * HQC3["n1"] * N2_BYTES,
           "Table 7: n2' = 128 x %d = %d, the length of dRM %s; n1 n2' = %d = 8 n1 n2 with n2 = %d bytes (Table 8)"
           % (HQC3["mult"], 128 * HQC3["mult"], list(DRM_CODE), N, N2_BYTES))
    p = N + 1
    while not (is_prime(p) and two_is_primitive(p)):
        p += 1
    report("A", p == HQC3["n"], "the smallest prime above n1 n2' = %d for which 2 is primitive is %d; n = %d"
           % (N, p, HQC3["n"]))
    mean, var = model1(HQC3["n"], HQC3["w"], HQC3["wr"], HQC3["we"], N)
    report("A", near_table15(mean, var), "Model 1 mean n1 n2' p* = %.4f and variance n1 n2' p* (1 - p*) = %.4f lie "
           "within 0.05 of %s and %s, as printed in Table 15 (w = %d, wr = we = %d)"
           % (float(mean), float(var), TABLE15[0], TABLE15[1], HQC3["w"], HQC3["wr"]))
    for dw, dwr, dwe in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1), (0, 1, 1), (0, -1, -1)):
        m2, v2 = model1(HQC3["n"], HQC3["w"] + dw, HQC3["wr"] + dwr, HQC3["we"] + dwe, N)
        report("S", not near_table15(m2, v2), "w %+d, wr %+d, we %+d: mean %.4f, variance %.4f, not within 0.05 of "
               "Table 15" % (dw, dwr, dwe, float(m2), float(v2)))
    ok = all(RESULTS)
    print("RESULT: %d of %d checks passed%s" % (sum(RESULTS), len(RESULTS), "" if ok else " ; FAILED"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
