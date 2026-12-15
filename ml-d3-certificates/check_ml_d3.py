#!/usr/bin/env python3
"""Checker for the ML d3 record. Standard library only; exact arithmetic (fractions.Fraction); no floating point.

Run, from the folder that holds this file:
    python3 -I check_ml_d3.py claims/ml_d3_p1over1000.json
    python3 -I check_ml_d3.py claims/ml_d3_p1over100.json

A claim file names one of the two d = 3 certificates of Certify Part K (8 detectors, 1 observable, 23 mechanisms with
exact dyadic probabilities, firing independently). From that certificate's mechanism list alone, this program
  1. checks the certificate's bytes against the SHA-256 value pinned for it here and against the claim, and its
     mechanism_list_sha256;
  2. computes the joint law P(s, o) of the syndrome s and the observable flip o exactly, by adding one mechanism at a
     time over the 2^9 states (s, o);
  3. rebuilds the lookup decoder of the certificate's decoder_spec and checks that its P_L equals the certificate's
     P_L_exact;
  4. rebuilds the maximum-likelihood decoder (at each s, the o with the larger P(s, o)), failing if any s is a tie;
  5. checks that the claim file is one JSON object with exactly the expected 16 fields in order and no repeated key at
     any level, and compares every field with what it computed or with its fixed text: both decision tables, the list
     of syndromes where they differ, the ties, both exact values of P_L in lowest terms (each with a power-of-2
     denominator), the four decimals, the source_certificate fields and the six descriptive text fields. Numbers
     must be JSON integers.
It prints PASS and exits 0 if every comparison holds, and prints FAIL with the reason and exits 1 otherwise.
"""
import sys

if not sys.flags.isolated or sys.flags.optimize:
    sys.exit("run as: python3 -I check_ml_d3.py CLAIM.json (isolated mode, without -O)")

import hashlib
import json
import os
import re
from fractions import Fraction

PINNED = {
    "partK/certificate_d3_r1_p1over1000_exact.json":
        "5e298ab837f578c3746340f26a143bbdcbaa17f5a9f4ff69381115b48c5a1360",
    "partK/certificate_d3_r1_p1over100_exact.json":
        "92b01298e42e73b9183eaae5fd1a7d24bda1d09cb54cc81bc44c008e29936ff6",
}
CLAIM_KEYS = ["title", "source_certificate", "syndrome_encoding", "joint_law", "lookup_decoder", "ml_decoder",
              "P_L_definition", "num_syndromes", "lookup_decision", "ml_decision", "syndromes_decided_differently",
              "count_decided_differently", "ties", "P_L_lookup_exact", "P_L_ml_exact",
              "decimal_13_significant_digits"]
SOURCE_KEYS = ["file", "sha256", "origin", "mechanism_list_sha256"]
ORIGIN = "Certify Part K (v0.11.0), wedge2-certificates/, doi:10.5281/zenodo.21898343"
TITLE = ("Exact logical error probability of the maximum-likelihood decoder for the d = 3 rotated surface code model of "
         "Certify Part K, one round, circuit-level depolarizing noise, p = ")
TEXTS = {
    "syndrome_encoding": "A syndrome is the integer whose bit i is detector i, as in the masks det of the source "
                         "certificate. Character s of a decision string (counted from 0) is the predicted observable "
                         "flip at syndrome s.",
    "joint_law": "P(s, o) is the probability that the mechanisms that fire have syndrome s (the XOR of their det masks) "
                 "and observable flip o (the XOR of their obs bits), each mechanism firing independently with the "
                 "exact probability p_num / p_den of the source certificate.",
    "lookup_decoder": "The decoder of the source certificate's decoder_spec: FIFO breadth-first search from syndrome 0 "
                      "with predicted flip 0, mechanisms applied in their listed order, first assignment wins.",
    "ml_decoder": "At each syndrome s, the observable flip o with P(s, o) > P(s, 1 - o). No syndrome has "
                  "P(s, 0) = P(s, 1).",
    "P_L_definition": "For a decoder D, P_L = sum over all syndromes s of P(s, 1 - D(s)).",
}


def no_dup(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        fail("a JSON object in the claim file repeats a key")
    return dict(pairs)


def is_int(x):
    return type(x) is int


def fail(msg):
    print("FAIL:", msg)
    sys.exit(1)


def decimal(fr, digits=13):
    """A Fraction x with 0 < x < 1 as a decimal with `digits` significant digits, rounded half up (integers only)."""
    n, d = fr.numerator, fr.denominator
    if not 0 < n < d:
        fail("decimal() expects a value strictly between 0 and 1")
    e = 0
    while n * 10 < d:
        n *= 10
        e += 1
    q, r = divmod(n * 10 ** digits, d)
    if 2 * r >= d:
        q += 1
    s = str(q)
    if len(s) > digits:
        s, e = s[:-1], e - 1
    return f"{s[0]}.{s[1:]}e-{e + 1}"


def exact(field, name):
    """A {"num": str, "den": str} field as a Fraction; the strings must be the value in lowest terms."""
    if not (isinstance(field, dict) and sorted(field) == ["den", "num"]
            and all(isinstance(field[k], str) and re.fullmatch("[1-9][0-9]*", field[k]) for k in field)):
        fail(f"{name} is not of the form {{\"num\": digits, \"den\": digits}}")
    n, d = int(field["num"]), int(field["den"])
    fr = Fraction(n, d)
    if (fr.numerator, fr.denominator) != (n, d):
        fail(f"{name} is not in lowest terms")
    return fr


def main():
    if len(sys.argv) != 2:
        fail("give one claim file")
    here = os.path.dirname(os.path.abspath(__file__))
    claim_raw = open(sys.argv[1], "rb").read()
    claim = json.loads(claim_raw.decode("utf-8"), object_pairs_hook=no_dup)
    if type(claim) is not dict or list(claim) != CLAIM_KEYS:
        fail("the claim file does not have exactly the expected fields in the expected order")
    print(f"claim {os.path.basename(sys.argv[1])}: SHA-256 {hashlib.sha256(claim_raw).hexdigest()}")

    # 1. the source certificate
    src = claim["source_certificate"]
    if type(src) is not dict or list(src) != SOURCE_KEYS or src["origin"] != ORIGIN:
        fail("source_certificate does not have exactly the fields file, sha256, origin, mechanism_list_sha256, "
             "with the fixed origin")
    rel = src["file"]
    if rel not in PINNED:
        fail(f"the claim names {rel!r}, which is not one of the two pinned Part K certificates")
    raw = open(os.path.join(here, rel), "rb").read()
    h = hashlib.sha256(raw).hexdigest()
    if h != PINNED[rel]:
        fail(f"{rel} has SHA-256 {h}, not the pinned value {PINNED[rel]}")
    if src.get("sha256") != h:
        fail("the SHA-256 written in the claim differs from that of the certificate")
    c = json.loads(raw.decode("utf-8"))
    nd, no, m = c["num_detectors"], c["num_observables"], c["num_mechanisms"]
    if (nd, no, m) != (8, 1, 23) or len(c["mechanisms"]) != m:
        fail("the certificate does not have 8 detectors, 1 observable and 23 mechanisms")
    mech = []
    for x in c["mechanisms"]:
        d, o, pn, pd = x["det"], x["obs"], x["p_num"], x["p_den"]
        if not (type(d) is int and 0 < d < 2 ** nd and o in (0, 1) and type(pn) is int and type(pd) is int
                and 0 < pn < pd):
            fail(f"malformed mechanism {x}")
        mech.append((d, o, Fraction(pn, pd)))
    lines = "".join(f"{x['det']}:{x['obs']}:{x['p_num']}/{x['p_den']}\n"
                    for x in sorted(c["mechanisms"], key=lambda x: (x["det"], x["obs"])))
    if hashlib.sha256(lines.encode("utf-8")).hexdigest() != c["mechanism_list_sha256"]:
        fail("the certificate's mechanism_list_sha256 does not match its mechanism list")
    if src.get("mechanism_list_sha256") != c["mechanism_list_sha256"]:
        fail("the mechanism_list_sha256 written in the claim differs from the certificate's")
    print(f"source {rel}: SHA-256 pinned; {m} mechanisms; mechanism_list_sha256 {c['mechanism_list_sha256'][:16]}... "
          "matches")

    # 2. the joint law P(s, o), state index 2 * s + o
    S = 2 ** nd
    law = [Fraction(0)] * (2 * S)
    law[0] = Fraction(1)
    for d, o, p in mech:
        new = [Fraction(0)] * (2 * S)
        for idx, v in enumerate(law):
            if v:
                s, b = divmod(idx, 2)
                new[idx] += v * (1 - p)
                new[(s ^ d) * 2 + (b ^ o)] += v * p
        law = new
    if sum(law) != 1:
        fail("the joint law does not sum to 1")
    print(f"joint law over {2 * S} states (s, o): computed exactly, total 1")

    # 3. the lookup decoder of the certificate
    pred = [None] * S
    pred[0] = 0
    queue, head = [0], 0
    while head < len(queue):
        s = queue[head]
        head += 1
        for d, o, _ in mech:
            t = s ^ d
            if pred[t] is None:
                pred[t] = pred[s] ^ o
                queue.append(t)
    if any(x is None for x in pred):
        fail("the breadth-first search does not reach every syndrome")
    pl_lookup = sum(law[2 * s + (1 - pred[s])] for s in range(S))
    if pl_lookup != Fraction(int(c["P_L_exact"]["num"]), int(c["P_L_exact"]["den"])):
        fail("the lookup decoder's P_L differs from the certificate's P_L_exact")
    print(f"lookup decoder: all {S} syndromes assigned; P_L equals the certificate's P_L_exact")

    # 4. the maximum-likelihood decoder
    ties = sum(1 for s in range(S) if law[2 * s] == law[2 * s + 1])
    if ties:
        fail(f"{ties} syndromes are ties: the maximum-likelihood decoder is not defined as the note defines it")
    ml = [0 if law[2 * s] > law[2 * s + 1] else 1 for s in range(S)]
    pl_ml = sum(law[2 * s + (1 - ml[s])] for s in range(S))
    diff = [s for s in range(S) if ml[s] != pred[s]]
    if any(law[2 * s + (1 - pred[s])] <= law[2 * s + pred[s]] for s in diff):
        fail("a syndrome decided differently is not one where the lookup decision is the less likely one")
    print(f"maximum-likelihood decoder: ties {ties}; decided differently from the lookup decoder at {len(diff)} of "
          f"{S} syndromes")

    # 5. the claim, field by field
    if claim["title"] != TITLE + c["model"]["p"]:
        fail("title")
    for k, v in TEXTS.items():
        if claim[k] != v:
            fail(k)
    if not is_int(claim["num_syndromes"]) or claim["num_syndromes"] != S:
        fail("num_syndromes")
    if claim["lookup_decision"] != "".join(str(x) for x in pred):
        fail("lookup_decision differs from the rebuilt lookup decoder")
    if claim["ml_decision"] != "".join(str(x) for x in ml):
        fail("ml_decision differs from the rebuilt maximum-likelihood decoder")
    L = claim["syndromes_decided_differently"]
    if type(L) is not list or not all(is_int(x) for x in L) or L != diff:
        fail("syndromes_decided_differently differs from the computed list")
    if not is_int(claim["count_decided_differently"]) or claim["count_decided_differently"] != len(diff):
        fail("count_decided_differently")
    if not is_int(claim["ties"]) or claim["ties"] != ties:
        fail("ties")
    if exact(claim["P_L_lookup_exact"], "P_L_lookup_exact") != pl_lookup:
        fail("P_L_lookup_exact differs from the computed value")
    if exact(claim["P_L_ml_exact"], "P_L_ml_exact") != pl_ml:
        fail("P_L_ml_exact differs from the computed value")
    dec = {"P_L_lookup": decimal(pl_lookup), "P_L_ml": decimal(pl_ml),
           "P_L_lookup_minus_P_L_ml": decimal(pl_lookup - pl_ml),
           "ratio_P_L_ml_over_P_L_lookup": decimal(pl_ml / pl_lookup)}
    if claim["decimal_13_significant_digits"] != dec:
        fail("decimal_13_significant_digits differs from the computed decimals")
    for fr in (pl_lookup, pl_ml):
        if fr.denominator & (fr.denominator - 1):
            fail("a value of P_L does not have a power-of-2 denominator")
    power = f"2^{pl_ml.denominator.bit_length() - 1}"
    print(f"P_L of the lookup decoder         = {dec['P_L_lookup']}")
    print(f"P_L of the maximum-likelihood one = {dec['P_L_ml']} (exact, in lowest terms; denominator {power})")
    print(f"difference                        = {dec['P_L_lookup_minus_P_L_ml']}")
    print(f"ratio maximum-likelihood / lookup = {dec['ratio_P_L_ml_over_P_L_lookup']}")
    print(f"PASS: every value field of {os.path.basename(sys.argv[1])} equals the value computed from the mechanism "
          f"list of {rel}, and every text field its fixed text.")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        fail(f"malformed input ({type(e).__name__}: {e})"[:300])
