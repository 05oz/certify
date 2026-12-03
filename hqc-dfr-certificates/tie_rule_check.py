#!/usr/bin/env python3
"""
tie_rule_check.py: a second, separately written check of the facts about the inner decoder, the tie rule and
the two messages that the note uses. HQC specification Version 5.1 (2026/11/09), Section 3.5.

Python standard library only. Exact integer and rational arithmetic; the random words of check D come from a
seeded generator. No network, no files written.

    python3 -I tie_rule_check.py         exit 0 iff every check passes (a few seconds)

It refuses to run without -I or under -O.

Written on 2026-11-17 for this folder, from the pseudocode and the tables of the specification; checks A and T
added for version 0.21.1. It does not import verify_hqc_lb.py. Both programs port the same pseudocode
and copy the same generator matrix, so some lines read alike (the rows of the matrix, and FindPeaks with the
specification's own variable names); the Reed-Solomon encoder here works by polynomial division, not by the LFSR of
RS.Encode. It does not check the lower bound L; verify_hqc_lb.py does that. The only things it reads from this folder
are the fields params, claim_log2, message_hex and results.rs_codeword_hex of the two certificates, which it compares
with its own values.

Checks (the labels are printed with each result):
  G  The field GF(2^8) with X^8 + X^4 + X^3 + X + 1, and alpha = 0x03 of order 255. The generator polynomials
     printed in Section 3.5.2 for HQC-1 and HQC-5 equal (X + alpha)(X + alpha^2) ... (X + alpha^(2 t1)).
  P  The parameters (n, n1, k1, t1, multiplicity, w, wr, we) of Tables 6, 7, 8 and the exponents of the DFR
     column of Table 8, as transcribed here, equal those in the two certificates.
  A  The parameters against numbers the specification derives from them, not only against a second transcription:
     n is the smallest prime above n1 x 128 x multiplicity for which 2 is primitive (Section 2 calls a prime n
     primitive when (X^n - 1)/(X - 1) is irreducible over F2, that is when 2 has order n - 1 modulo n; Section 4.1
     takes the smallest such n above n1 n2'); and p* of Proposition 6.1.2 (Equation (2), with p~ of Proposition
     6.1.1), computed exactly from n, w, wr, we, gives the Model 1 mean n1 n2' p* and variance n1 n2' p* (1 - p*)
     printed in Table 15 for HQC-1 and HQC-5, and the p* = 0.3449 of Table 12 for HQC-1. The comparisons are exact:
     each rational value must lie within half a unit of the last printed digit. A change of one unit in w, wr or we,
     or in wr and we together, moves the Model 1 mean enough to fail the check.
  R  The Reed-Solomon codewords of the two messages, computed by polynomial division (Section 3.5.2, "Encoding RS
     codes"; not the LFSR of RS.Encode): the message occupies the last k1 positions, all 2 t1 syndromes are zero,
     the codeword equals results.rs_codeword_hex of the certificate, and the smallest low-7-bit value over the n1
     symbols is 108 (HQC-1) and 97 (HQC-5).
  D  A literal port of RM.Encode, dRM.Encode, dRM.Decode.ExpandAndSum, dRM.Decode.Hadamard and
     dRM.Decode.FindPeaks (Section 3.5.3): bit p of the codeword of a byte b, in the order ExpandAndSum reads the
     bits, is b7 + <a, p> (a = low 7 bits of b, <a, p> = parity of a AND p); every byte decodes without noise
     (multiplicity 3 and 5); the output
     of Hadamard equals d(y, c_i) - d for every index i on 200 random words per multiplicity, with the distances
     computed directly (c_i is the codeword of the byte i, d = 64 x multiplicity); and one error pattern e makes
     the codeword sent and exactly one other codeword nearest, and the same e is decoded correctly when 0x00 is
     sent and to 0x00 when 0x7F is sent.
  T  The tie rule at every offset, not only between a and a xor 0x7F: for two low-7-bit values s != o, flipping
     the first d/2 positions (in block order) where the codewords of s and o differ gives a word that is an exact
     two-way tie (the codewords of s and o are the only nearest ones), and the port decodes it to min(s, o). At
     multiplicity 3 for every ordered pair (16256 words, the two-way property read from the Hadamard output that
     check D ties to distances); at multiplicity 5 for designed pairs with offsets 0x7F, 0x40, 0x3F, 0x01 in both
     halves of the index range, with the two-way property from distances computed directly.
  K  For every a in 0..127, exactly a of the 127 values k in 1..127 satisfy (a xor k) < a.
  L  The analogue of Lemma 1 of the note for a decoder written here that keeps the first strict maximum, as
     FindPeaks does (the ported decoder runs on 128 positions only), by enumeration of every error pattern on the
     small codes RM(1,2) x3, RM(1,2) x4, RM(1,3) x2 and RM(1,4) x1, at every weight j with d/2 <= j < d: conditional on the codeword sent and
     exactly one other codeword being nearest, the index offset k of the other codeword takes every nonzero
     value equally often, the decoder with the smallest-index rule is wrong exactly when (a xor k) < a, and so
     it is wrong for exactly the fraction a / (2^m - 1) of these patterns, for every low-index value a.
     RM(1,3) x1 is left out: below weight d it has no such pattern, because every pair of positions lies in
     three of its words of weight 4. Control: on RM(1,4) x1 with the largest index winning instead, the same
     enumeration must fail the statement and give the fraction (15 - a)/15.
  F  The event F depends on the message: the error pattern E that has the pattern e of check D in each of the
     last t1 + 1 blocks and no error elsewhere makes exactly t1 + 1 blocks decode wrongly when the HQC-1 (or
     HQC-5) message of the certificate is sent, and no block when the all-zero message is sent.
"""
import sys

if __name__ == "__main__" and (not sys.flags.isolated or sys.flags.optimize):
    sys.stderr.write("tie_rule_check.py: run it as  python3 -I tie_rule_check.py  (isolated mode, without -O); README section 2\n")
    sys.exit(2)
import json
import os
import random
import time
from fractions import Fraction
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = []


def report(label, ok, text):
    RESULTS.append(bool(ok))
    print("  %s  %-4s %s" % (label, "PASS" if ok else "FAIL", text))
    sys.stdout.flush()


def popcount(x):
    return bin(x).count("1")


# ------------------------------------------------------------------------------------------------------------------
# Values transcribed from the specification (v5.1, 2026/11/09): Tables 6, 7, 8 and the generator polynomials
# printed in Section 3.5.2, constant term first.
# ------------------------------------------------------------------------------------------------------------------
TABLES = {
    # set: (n, n1, k1, t1, multiplicity, w, wr, we, exponent of the DFR column of Table 8)
    "HQC-1": (17669, 46, 16, 15, 3, 67, 76, 76, -127),
    "HQC-5": (57637, 90, 32, 29, 5, 132, 150, 150, -256),
}
G_PRINTED = {
    "HQC-1": [74, 81, 224, 114, 221, 115, 110, 88, 91, 151, 139, 151, 84, 184, 21, 242, 97, 199, 87, 113, 104,
              184, 197, 111, 89, 81, 156, 71, 128, 217, 1],
    "HQC-5": [35, 203, 35, 52, 165, 121, 125, 73, 136, 42, 235, 82, 232, 122, 67, 98, 51, 188, 230, 82, 164, 117,
              103, 184, 209, 218, 244, 181, 122, 10, 25, 138, 216, 182, 225, 145, 100, 244, 5, 142, 213, 238, 15,
              150, 59, 28, 244, 222, 252, 85, 125, 59, 52, 215, 180, 34, 173, 208, 1],
}
TABLE15_MODEL1 = {                     # Table 15, rows "Model 1": mean and variance of the truncated error weight
    "HQC-1": ("6092.9", "3991.3"),
    "HQC-5": ("21598.5", "13499.6"),
}
TABLE12_PSTAR = ("HQC-1", "0.3449")    # Table 12: p* for HQC-1
RM_GENERATOR = [                       # rm_generator_matrix, Section 3.5.3, one row per line, 16 bytes each
    [0xFF] * 16,
    [0x00] * 8 + [0xFF] * 8,
    ([0x00] * 4 + [0xFF] * 4) * 2,
    ([0x00] * 2 + [0xFF] * 2) * 4,
    [0x00, 0xFF] * 8,
    [0x0F] * 16,
    [0x33] * 16,
    [0x55] * 16,
]


# ------------------------------------------------------------------------------------------------------------------
# GF(2^8) by exponent and logarithm tables of alpha = 0x03
# ------------------------------------------------------------------------------------------------------------------
FIELD_POLY = 0x11B
EXP = [0] * 510
LOG = [None] * 256


def times_x(v):
    v <<= 1
    return v ^ FIELD_POLY if v & 0x100 else v


def build_field():
    v = 1
    for i in range(255):
        EXP[i] = v
        LOG[v] = i
        v = times_x(v) ^ v                 # v * (X + 1), that is v * 0x03
    for i in range(255, 510):
        EXP[i] = EXP[i - 255]
    return v == 1 and len(set(EXP[:255])) == 255 and 0 not in EXP[:255]


def gf_times(a, b):
    if a == 0 or b == 0:
        return 0
    return EXP[LOG[a] + LOG[b]]


def poly_times(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] ^= gf_times(a, b)
    return out


def poly_value(p, x):
    acc = 0
    for c in reversed(p):                  # Horner
        acc = gf_times(acc, x) ^ c
    return acc


def rs_codeword_by_division(message, n1, k1, g):
    """c(X) = b(X) + X^(n1-k1) u(X), b = remainder of X^(n1-k1) u(X) modulo the monic g; coefficients low first."""
    r = n1 - k1
    work = [0] * r + list(message)
    for top in range(n1 - 1, r - 1, -1):
        lead = work[top]
        if lead:
            for i in range(r + 1):
                work[top - r + i] ^= gf_times(lead, g[i])
    if any(work[r:]):
        raise ValueError("division left a remainder of too high a degree")
    return work[:r] + list(message)


# ------------------------------------------------------------------------------------------------------------------
# The inner code and its decoder, ported line by line from the pseudocode of Section 3.5.3
# ------------------------------------------------------------------------------------------------------------------
def byte_to_bit(x, i):
    return (x >> i) & 1


def rm_encode(message_byte):
    codeword = [0] * 16
    for i in range(8):
        if byte_to_bit(message_byte, 7 - i) == 1:
            for j in range(16):
                codeword[j] ^= RM_GENERATOR[i][j]
    return codeword


def drm_encode_block(message_byte, multiplicity):
    first = rm_encode(message_byte)
    return first * multiplicity


def expand_and_sum(duplicated_word, multiplicity):
    bit_sums = [0] * 128
    for i in range(multiplicity):
        for j in range(16):
            for k in range(8):
                bit_sums[8 * j + k] += byte_to_bit(duplicated_word[i * 16 + j], 7 - k)
    return bit_sums


def hadamard(bit_sums, multiplicity):
    work = list(bit_sums)
    coeffs = [0] * 128
    for stage in range(7):
        for j in range(64):
            a = work[2 * j]
            b = work[2 * j + 1]
            coeffs[j] = a + b
            coeffs[j + 64] = a - b
        if stage != 6:
            coeffs, work = work, coeffs
    coeffs[0] = coeffs[0] - 64 * multiplicity
    return coeffs


def find_peaks(coeffs):
    decoded_byte = 0
    peak_magnitude = 0
    for i in range(128):
        current_magnitude = abs(coeffs[i])
        if current_magnitude > peak_magnitude:
            peak_magnitude = current_magnitude
            decoded_byte = i
    if coeffs[decoded_byte] > 0:
        decoded_byte = decoded_byte | 0x80
    return decoded_byte


def drm_decode_block(duplicated_word, multiplicity):
    return find_peaks(hadamard(expand_and_sum(duplicated_word, multiplicity), multiplicity))


def block_bits(duplicated_word):
    """the bits of a block as a list, in the order ExpandAndSum reads them (copy, byte, bit 7 first)"""
    return [byte_to_bit(byte, 7 - k) for byte in duplicated_word for k in range(8)]


def flip(duplicated_word, positions):
    """flip the bits at the given block positions (position 128 c + 8 j + k is bit 7 - k of byte 16 c + j)"""
    out = list(duplicated_word)
    for p in positions:
        out[p // 8] ^= 1 << (7 - (p % 8))
    return out


def tie_pattern(multiplicity):
    """the last d/2 positions, in block order, of the support of the codeword of 0x7F"""
    support = [p for p, bit in enumerate(block_bits(drm_encode_block(0x7F, multiplicity))) if bit]
    half = 32 * multiplicity
    return support[len(support) - half:]


def tie_pattern_between(bits_s, bits_o, multiplicity):
    """the first d/2 positions, in block order, where two codewords (given as bit lists) differ"""
    differ = [p for p in range(len(bits_s)) if bits_s[p] != bits_o[p]]
    return differ[:32 * multiplicity]


def is_prime(p):
    if p < 2:
        return False
    i = 2
    while i * i <= p:
        if p % i == 0:
            return False
        i += 1
    return True


def prime_factors(m):
    out = []
    i = 2
    while i * i <= m:
        if m % i == 0:
            out.append(i)
            while m % i == 0:
                m //= i
        i += 1
    if m > 1:
        out.append(m)
    return out


def two_is_primitive(p):
    """2 has order p - 1 modulo the prime p"""
    return all(pow(2, (p - 1) // q, p) != 1 for q in prime_factors(p - 1))


# ------------------------------------------------------------------------------------------------------------------
# Checks
# ------------------------------------------------------------------------------------------------------------------
def check_field_and_generators():
    ok_field = build_field()
    report("G", ok_field, "GF(2^8) with X^8+X^4+X^3+X+1: 0x03 has order 255")
    for name in ("HQC-1", "HQC-5"):
        t1 = TABLES[name][3]
        g = [1]
        for i in range(1, 2 * t1 + 1):
            g = poly_times(g, [EXP[i], 1])         # (X + alpha^i)
        report("G", g == G_PRINTED[name], "%s: printed generator polynomial (degree %d) = product of (X + alpha^i), "
               "i = 1..%d" % (name, len(G_PRINTED[name]) - 1, 2 * t1))


def load_certificate(name):
    with open(os.path.join(HERE, "cert", "%s.cert.json" % name)) as f:
        return json.load(f)


def check_parameters_and_codewords():
    keys = ("n", "n1", "k1", "t1", "mult", "w", "wr", "we")
    codewords = {}
    for name in ("HQC-1", "HQC-5"):
        cert = load_certificate(name)
        mine = dict(zip(keys, TABLES[name][:8]))
        same = cert.get("params") == mine and cert.get("claim_log2") == TABLES[name][8]
        report("P", same, "%s: parameters %s and Table 8 exponent %d equal the certificate's" % (
            name, ", ".join("%s=%d" % (k, mine[k]) for k in keys), TABLES[name][8]))
        n1, k1, t1 = mine["n1"], mine["k1"], mine["t1"]
        message = list(bytes.fromhex(cert["message_hex"]))
        c = rs_codeword_by_division(message, n1, k1, G_PRINTED[name])
        syndromes_zero = all(poly_value(c, EXP[i]) == 0 for i in range(1, 2 * t1 + 1))
        systematic = c[n1 - k1:] == message and len(message) == k1
        same_word = bytes(c).hex() == cert["results"]["rs_codeword_hex"]
        low7 = [v & 0x7F for v in c]
        report("R", syndromes_zero and systematic and same_word,
               "%s: codeword of %s by division: %d syndromes zero, message in the last %d positions, equal to the "
               "certificate's rs_codeword_hex" % (name, cert["message_hex"], 2 * t1, k1))
        expected_min = {"HQC-1": 108, "HQC-5": 97}[name]
        report("R", min(low7) == expected_min, "%s: smallest low-7-bit value of the %d symbols is %d (at position %d); "
               "%d of %d symbols have low 7 bits >= 64" % (name, n1, min(low7), low7.index(min(low7)),
                                                           sum(1 for v in low7 if v >= 64), n1))
        codewords[name] = c
    return codewords


def check_parameter_anchors():
    pstar_of = {}
    for name in ("HQC-1", "HQC-5"):
        n, n1, k1, t1, mult, w, wr, we = TABLES[name][:8]
        N = n1 * 128 * mult                                   # n1 n2'
        p = N + 1
        while not (is_prime(p) and two_is_primitive(p)):
            p += 1
        report("A", p == n, "%s: the smallest prime above n1 n2' = %d for which 2 is primitive is %d; n = %d"
               % (name, N, p, n))
        # Proposition 6.1.1: p~ = (1 / (C(n,w) C(n,wr))) x sum over odd l of C(n,l) C(n-l,w-l) C(n-w,wr-l)
        total = sum(comb(n, l) * comb(n - l, w - l) * comb(n - w, wr - l) for l in range(1, min(w, wr) + 1, 2))
        pt = Fraction(total, comb(n, w) * comb(n, wr))
        # Proposition 6.1.2, Equation (2)
        ps = 2 * pt * (1 - pt) * (1 - Fraction(we, n)) + ((1 - pt) ** 2 + pt ** 2) * Fraction(we, n)
        pstar_of[name] = ps
        mean, var = N * ps, N * ps * (1 - ps)
        printed_mean, printed_var = TABLE15_MODEL1[name]
        ok = abs(mean - Fraction(printed_mean)) <= Fraction(1, 20) and abs(var - Fraction(printed_var)) <= Fraction(1, 20)
        report("A", ok, "%s: Model 1 mean n1 n2' p* = %.3f and variance n1 n2' p* (1 - p*) = %.3f lie within 0.05 of "
               "%s and %s, as printed in Table 15 (w = %d, wr = we = %d)"
               % (name, float(mean), float(var), printed_mean, printed_var, w, wr))
    name, printed = TABLE12_PSTAR
    report("A", abs(pstar_of[name] - Fraction(printed)) <= Fraction(1, 20000), "%s: p* = %.6f lies within 0.00005 of %s, "
           "as printed in Table 12" % (name, float(pstar_of[name]), printed))


def check_ties_at_every_offset():
    mult = 3
    words = [drm_encode_block(i, mult) for i in range(128)]
    bits = [block_bits(word) for word in words]
    two_way = 0
    not_two_way = 0
    wrong = 0
    for s in range(128):
        for o in range(128):
            if o == s:
                continue
            y = flip(words[s], tie_pattern_between(bits[s], bits[o], mult))
            h = hadamard(expand_and_sum(y, mult), mult)
            top = max(abs(v) for v in h)
            if [i for i in range(128) if abs(h[i]) == top] != sorted((s, o)) or h[s] >= 0 or h[o] >= 0:
                not_two_way += 1
                continue
            two_way += 1
            if find_peaks(h) != min(s, o):
                wrong += 1
    report("T", two_way == 128 * 127 and wrong == 0,
           "multiplicity 3, every ordered pair (s, o) of distinct low-7-bit values, s sent: %d exact two-way ties, %d "
           "constructions not two-way, %d decoded to other than min(s, o)" % (two_way, not_two_way, wrong))
    mult = 5
    all_bits = [block_bits(drm_encode_block(b, mult)) for b in range(256)]
    designed = [(0x00, 0x7F), (0x3F, 0x40), (0x00, 0x40), (0x3F, 0x7F), (0x00, 0x3F), (0x40, 0x7F),
                (0x00, 0x01), (0x3E, 0x3F), (0x40, 0x41), (0x7E, 0x7F)]
    ok = True
    for s, o in designed:
        for sent, other in ((s, o), (o, s)):
            y = flip(drm_encode_block(sent, mult), tie_pattern_between(all_bits[sent], all_bits[other], mult))
            ybits = block_bits(y)
            dist = [sum(1 for u, v in zip(ybits, all_bits[b]) if u != v) for b in range(256)]
            nearest = [b for b in range(256) if dist[b] == min(dist)]
            if nearest != sorted((s, o)) or drm_decode_block(y, mult) != min(s, o):
                ok = False
    report("T", ok, "multiplicity 5, %d designed pairs, each sent both ways (offsets 0x7F, 0x40, 0x3F and 0x01, in "
           "both halves of the index range): exact two-way ties by direct distances to all 256 codewords, each "
           "decoded to the smaller index" % len(designed))


def check_decoder_port():
    rng = random.Random(20261117)
    formula = all(block_bits(rm_encode(b))[p] == ((b >> 7) ^ (popcount((b & 0x7F) & p) & 1))
                  for b in range(256) for p in range(128))
    report("D", formula, "RM.Encode: for all 256 bytes b and 128 positions p (ExpandAndSum order), bit p of the "
           "codeword is b7 + <a, p>, a = low 7 bits of b, <a, p> = parity of a AND p")
    for mult in (3, 5):
        roundtrip = all(drm_decode_block(drm_encode_block(b, mult), mult) == b for b in range(256))
        report("D", roundtrip, "multiplicity %d: all 256 bytes decode without noise" % mult)
        d = 64 * mult
        words = [block_bits(drm_encode_block(i, mult)) for i in range(128)]
        good = True
        for trial in range(200):
            y = [rng.randrange(256) for _ in range(16 * mult)]
            ybits = block_bits(y)
            h = hadamard(expand_and_sum(y, mult), mult)
            for i in range(128):
                dist = sum(1 for u, v in zip(ybits, words[i]) if u != v)
                if h[i] != dist - d:
                    good = False
        report("D", good, "multiplicity %d: Hadamard[i] = d(y, c_i) - %d for all 128 i on 200 random words" % (mult, d))
        e = tie_pattern(mult)
        y0 = flip(drm_encode_block(0x00, mult), e)
        h0 = hadamard(expand_and_sum(y0, mult), mult)
        top = max(abs(v) for v in h0)
        nearest = [i for i in range(128) if abs(h0[i]) == top]
        two_way = nearest == [0, 0x7F] and h0[0] < 0 and h0[0x7F] < 0
        out0 = drm_decode_block(y0, mult)
        out7f = drm_decode_block(flip(drm_encode_block(0x7F, mult), e), mult)
        report("D", two_way and out0 == 0x00 and out7f == 0x00,
               "multiplicity %d: pattern e of weight %d (inside the support of the codeword of 0x7F): the nearest "
               "codewords are exactly those of 0x00 and 0x7F; with e, 0x00 sent -> 0x%02X, 0x7F sent -> 0x%02X"
               % (mult, len(e), out0, out7f))


def check_count():
    ok = all(sum(1 for k in range(1, 128) if (a ^ k) < a) == a for a in range(128))
    report("K", ok, "for every a in 0..127, exactly a values of k in 1..127 have (a xor k) < a")


def lemma_on_small_code(m, mult, largest_wins=False):
    """exhaustive check of Lemma 1 on RM(1, m) repeated mult times. With largest_wins=True the decoder keeps the
       largest index among equal peaks instead (a control: then the statement of Lemma 1 must fail)."""
    size = 1 << m                       # positions of one copy, and number of indices
    n = size * mult                     # block length
    d = n // 2
    linear = []                         # codeword of index i (top bit 0), as a bit mask over the block
    for i in range(size):
        v = 0
        for c in range(mult):
            for p in range(size):
                if popcount(i & p) & 1:
                    v |= 1 << (c * size + p)
        linear.append(v)
    full = (1 << n) - 1
    by_weight = {}
    for e in range(1 << n):
        j = popcount(e)
        if not (d // 2 <= j < d):
            continue
        dist = [popcount(e ^ linear[i]) for i in range(size)]
        candidates = [(dist[i], i, 0) for i in range(size)] + [(n - dist[i], i, 1) for i in range(size)]
        best = min(x[0] for x in candidates)
        nearest = [x for x in candidates if x[0] == best]
        if len(nearest) != 2 or (best, 0, 0) not in nearest:
            continue
        partner = [x for x in nearest if x != (best, 0, 0)][0]
        k = partner[1]
        rec = by_weight.setdefault(j, {"offsets": [0] * size, "wrong": [0] * size, "rule": True})
        rec["offsets"][k] += 1
        for a in range(size):
            y = e ^ linear[a]
            value = [popcount(y ^ linear[i]) - d for i in range(size)]
            peak, mag = 0, 0
            for i in range(size):                  # FindPeaks: strict comparison, smallest index wins
                if abs(value[i]) > mag or (largest_wins and abs(value[i]) == mag):
                    mag, peak = abs(value[i]), i
            decoded = linear[peak] ^ (full if value[peak] > 0 else 0)
            wrong = decoded != linear[a]
            if wrong != ((a ^ k) < a):
                rec["rule"] = False
            rec["wrong"][a] += wrong
    ok = bool(by_weight)
    mirror = bool(by_weight)                       # the control's expected outcome: fraction (2^m - 1 - a)/(2^m - 1)
    lines = []
    for j in sorted(by_weight):
        rec = by_weight[j]
        counts = rec["offsets"][1:]
        total = sum(counts)
        uniform = rec["offsets"][0] == 0 and len(set(counts)) == 1
        fractions = all(Fraction(rec["wrong"][a], total) == Fraction(a, size - 1) for a in range(size))
        ok = ok and uniform and fractions and rec["rule"]
        mirror = mirror and uniform and all(Fraction(rec["wrong"][a], total) == Fraction(size - 1 - a, size - 1)
                                            for a in range(size))
        lines.append("j=%d: %d patterns, %d per offset" % (j, total, counts[0]))
    if largest_wins:
        report("L", (not ok) and mirror, "control on RM(1,%d) x%d: with the largest index winning instead, the "
               "statement fails and the wrong fraction is (%d - a)/%d for every a, as it must be"
               % (m, mult, size - 1, size - 1))
        return
    report("L", ok, "RM(1,%d) x%d, all 2^%d patterns: offsets uniform, wrong iff (a xor k) < a, wrong fraction = "
           "a/%d for every a (%s)" % (m, mult, n, size - 1, "; ".join(lines)))


def check_event_depends_on_message(codewords):
    for name in ("HQC-1", "HQC-5"):
        n1, k1, t1, mult = TABLES[name][1], TABLES[name][2], TABLES[name][3], TABLES[name][4]
        e = tie_pattern(mult)
        hit = list(range(n1 - t1 - 1, n1))           # the last t1 + 1 blocks
        results = []
        for label, symbols in (("message of the certificate", codewords[name]), ("all-zero message", [0] * n1)):
            wrong = 0
            changed_as_expected = True
            for i, s in enumerate(symbols):
                block = drm_encode_block(s, mult)
                if i in hit:
                    block = flip(block, e)
                out = drm_decode_block(block, mult)
                if out != s:
                    wrong += 1
                    if out != s ^ 0x7F:
                        changed_as_expected = False
            results.append((label, wrong, changed_as_expected))
        ok = (results[0][1] == t1 + 1 and results[0][2] and results[1][1] == 0)
        report("F", ok, "%s: the same E (pattern e in blocks %d..%d, none elsewhere) -> %d wrong blocks for the %s, "
               "%d for the %s (F means more than t1 = %d)" % (name, hit[0], hit[-1], results[0][1], results[0][0],
                                                               results[1][1], results[1][0], t1))


def main():
    t0 = time.perf_counter()
    print("tie_rule_check.py: inner decoder, tie rule and messages of HQC v5.1 (Section 3.5), checked separately")
    print("python %s" % sys.version.split()[0])
    check_field_and_generators()
    codewords = check_parameters_and_codewords()
    check_parameter_anchors()
    check_decoder_port()
    check_ties_at_every_offset()
    check_count()
    for m, mult in ((2, 3), (2, 4), (3, 2), (4, 1)):
        lemma_on_small_code(m, mult)
    lemma_on_small_code(4, 1, largest_wins=True)
    check_event_depends_on_message(codewords)
    passed = sum(RESULTS)
    print("")
    print("%d checks passed, %d failed ; run time %.1f s" % (passed, len(RESULTS) - passed, time.perf_counter() - t0))
    if passed == len(RESULTS) and RESULTS:
        print("ALL CHECKS PASSED")
        return 0
    print("SOME CHECK FAILED")
    return 1


if __name__ == "__main__":
    sys.exit(main())
