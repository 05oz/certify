#!/usr/bin/env python3
"""
verify_hqc_lb.py -- verifier for a certified LOWER bound on a failure probability of HQC v5.1.

PYTHON STANDARD LIBRARY ONLY (json, sys, time, hashlib, math, fractions).  The decision L > 2^claim
uses integers only.  Seven floating-point fields of a certificate (log2 values and one sum, for reading)
must also agree with the recomputation, to within max(1e-10, 1e-12 x |value|), which allows only
differences in the last bits of a float between machines (a float step of log2 L_num is about 2e-13).
It runs only under python -I and without -O (under -O Python drops the assert statements that guard the
ranges of a configuration); it refuses otherwise.

    python3 -I verify_hqc_lb.py cert/HQC-1.cert.json       exit 0 iff the certificate is accepted
    python3 -I verify_hqc_lb.py --selftest                  quick tests of the building blocks
    python3 -I verify_hqc_lb.py --build HQC-1 config.json out.json [vectors.json]
                                                            builder mode (same code, writes a certificate)

The verifier RECOMPUTES every field of results from the parameter tuple, the message and the
configuration; the certificate is only compared against the recomputation.  A certificate must have
exactly the fields the builder writes, with the same JSON types; the fields date and info are a
record of the build and are not checked.

--------------------------------------------------------------------------------------------------
THE SENTENCE THAT IS CHECKED
--------------------------------------------------------------------------------------------------
Setting: HQC specification v5.1 (2026-11-09), one of its parameter sets, its Model 2 (Definition
6.1.2 and the three steps "weight of t_i" (Equation (8)), "sums", "truncation" of Section 6.1.4),
and its decoder pseudocode (Section 3.5).  Fix the k1-byte message m given in the certificate.

  Let F be the event "more than t1 of the n1 inner blocks are decoded to a wrong byte by
  dRM.Decode" when C.Encode(m) + Truncate(e', l) is decoded and e' follows Model 2.
  Then  Pr[F] >= L,  with L = L_num / 2^L_den_log2 the dyadic rational in the certificate,
  and L > 2^claim, where 2^claim is the Table 8 bound of that parameter set.

F is the event that Equation (9) of the specification counts.  It is NOT the same as a wrong
output of RS.Decode: for some outcomes in F the outer decoder can still return the right message
(possibly when every wrong block is a parity block and the error-locator polynomial that RS.Decode builds from more than t1 errors has no root at a message position).  That share is not quantified here.

--------------------------------------------------------------------------------------------------
WHY EVERY STEP IS A LOWER BOUND
--------------------------------------------------------------------------------------------------
(1) Model 2.  The truncated error E is uniform given its weight u.  With PT(m) = Pr[w(t_i) = m],
        Pr[F] = sum_{a,b} PT(a) PT(b) Psi(a,b),
        Psi(a,b)  = sum_i  HG(i ; n,a,b)  Phi_c(a+b-2i)        HG(i;n,a,b) = C(a,i)C(n-a,b-i)/C(n,b)
        Phi_c(c)  = sum_i' HG(i'; n,c,we) Phi_W(c+we-2i')
        Phi_W(W)  = sum_r  C(N,W-r) C(l,r) / C(n,W)  D(W-r)
        D(u)      = Pr[F | w(E) = u].
    All terms are non-negative, so restricting any sum to a window and replacing any factor by a
    lower bound gives a lower bound.
(2) D(u).  Given the block weights (j_1..j_n1) the blocks fail independently with probabilities
    q_{a_i}(j_i), a_i = low 7 bits of the i-th Reed-Solomon symbol.  The probability that more than
    t1 of independent events occur is non-decreasing in each probability, so q may be replaced by a
    lower bound.  The count of weight-u patterns is then a coefficient of a product of polynomials
    with non-negative coefficients, evaluated by a dynamic programme over the blocks in fixed point
    with every product rounded DOWN and entries outside a window dropped.
(3) q_a(j) for h <= j < d (d = 64*mult, h = d/2).  With s_k = |e & x_k| for the 127 codewords x_k
    of weight d (checked below: Hadamard coefficient = distance - d, weights, pairwise meets),
       F_k = {s_k > h or j-s_k > h} or ({s_k = h or j-s_k = h} and (a xor k) < a),  k = 1..127,
    and the block is decoded wrongly iff some F_k holds (smallest-index tie rule of FindPeaks).
       S1 = sum_k Pr[F_k] = (127 B1(j) + a T1(j)) / C(2d,j)                       (exact)
       S2 = sum_{k<l} Pr[F_k and F_l] <= 4 C(127,2) Q2(j) / C(2d,j)
    Dawson-Sankoff: for every integer kappa >= 1,
       Pr[union] >= 2 S1/(kappa+1) - 2 S2/(kappa (kappa+1)),
    because nu(2 kappa + 1 - nu) <= kappa(kappa+1) for every integer nu >= 1.  The right side
    decreases in S2, so the upper bound on S2 keeps it a lower bound.  For j < h and j >= d the
    table is 0 (trivial lower bound).
(4) PT(m) = C(n,m) [z^s] O(z)^m E(z)^(n-m) / [z^s] H(z)^n  (Equation (8)).
    Numerator: Binomial(n,p~)(m) times Pr[sum of m odd-parts + n-m even-parts = s], both rounded
    down.  Denominator: Dn = Pr[S_n = s] <= 1 - sum_{k != s} lower(Pr[S_n = k]) because H(1) = 1.
(5) Every hypergeometric factor is bounded below from tables lo(k!) <= k! <= hi(k!).

usage: see the top of this docstring.  Run time is printed at the end.
"""
import sys

if __name__ == "__main__" and (not sys.flags.isolated or sys.flags.optimize):
    sys.stderr.write("verify_hqc_lb.py: run it as  python3 -I verify_hqc_lb.py ...  (isolated mode, without -O); README section 2\n")
    sys.exit(2)
import json
import time
import hashlib
from math import comb, isqrt, log2
from fractions import Fraction

SCHEMA = "hqc-v5.1-fixed-message-lower-bound/1"
WHAT = "certified lower bound on Pr[more than t1 inner blocks decoded wrongly], HQC v5.1 Model 2, fixed message"
SPECIFICATION = "HQC specification Version 5.1 (2026/11/09), Sections 3.5 and 6.1.4, Tables 6, 7, 8"

# ------------------------------------------------------------------------------------------------
# Specification constants (HQC v5.1, 2026-11-09): Tables 6, 7, 8 and Section 3.5.2
# ------------------------------------------------------------------------------------------------
SPEC = {
    "HQC-1": dict(n=17669, n1=46, k1=16, t1=15, mult=3, w=67, wr=76, we=76, claim_log2=-127),
    "HQC-3": dict(n=35851, n1=56, k1=24, t1=16, mult=5, w=101, wr=114, we=114, claim_log2=-192),
    "HQC-5": dict(n=57637, n1=90, k1=32, t1=29, mult=5, w=132, wr=150, we=150, claim_log2=-256),
}
RS_GEN_PRINTED = {
    "HQC-1": [74, 81, 224, 114, 221, 115, 110, 88, 91, 151, 139, 151, 84, 184, 21, 242,
              97, 199, 87, 113, 104, 184, 197, 111, 89, 81, 156, 71, 128, 217, 1],
    "HQC-3": [56, 180, 145, 30, 131, 105, 28, 60, 107, 33, 206, 184, 155, 249, 153, 231,
              112, 11, 231, 1, 144, 201, 71, 62, 8, 150, 142, 246, 33, 214, 26, 150, 1],
    "HQC-5": [35, 203, 35, 52, 165, 121, 125, 73, 136, 42, 235, 82, 232, 122, 67, 98,
              51, 188, 230, 82, 164, 117, 103, 184, 209, 218, 244, 181, 122, 10, 25, 138,
              216, 182, 225, 145, 100, 244, 5, 142, 213, 238, 15, 150, 59, 28, 244, 222,
              252, 85, 125, 59, 52, 215, 180, 34, 173, 208, 1],
}
RM_GEN = [
    [0xFF] * 16,
    [0x00] * 8 + [0xFF] * 8,
    ([0x00] * 4 + [0xFF] * 4) * 2,
    ([0x00] * 2 + [0xFF] * 2) * 4,
    [0x00, 0xFF] * 8,
    [0x0F] * 16,
    [0x33] * 16,
    [0x55] * 16,
]

CHECKS = []


def check(name, ok, detail=""):
    CHECKS.append((name, bool(ok), detail))
    print("  [%s] %-34s %s" % ("PASS" if ok else "FAIL", name, detail))
    sys.stdout.flush()
    return bool(ok)


def hx(x):
    return "%x" % x


def digest(ints):
    """sha256 of a list of non-negative integers (hex, comma separated)"""
    hsh = hashlib.sha256()
    hsh.update(",".join("%x" % v for v in ints).encode("ascii"))
    return hsh.hexdigest()


def l2(num, den_log2):
    """log2(num / 2^den_log2) as a float, for printing only"""
    if num <= 0:
        return float("-inf")
    return log2(num) - den_log2


def dec_floor(num, den_log2, digits=18):
    """decimal string d.ddd..e-xx that is <= num / 2^den_log2 (truncated, integer arithmetic only)"""
    if num <= 0:
        return "0"
    K = 600
    t = (num * 10 ** K) >> den_log2 if den_log2 >= 0 else (num * 10 ** K) << (-den_log2)
    st = str(t)
    assert len(st) > digits
    return "%s.%se%d" % (st[0], st[1:digits], len(st) - 1 - K)


# ------------------------------------------------------------------------------------------------
# GF(2^8) and the Reed-Solomon encoder (pseudocode of Section 3.5.2)
# ------------------------------------------------------------------------------------------------
def gf_mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & 0x100:
            a ^= 0x11B
    return r


def gf_pow(a, e):
    r = 1
    for _ in range(e):
        r = gf_mul(r, a)
    return r


def rs_generator_from_roots(t1):
    g = [1]
    for i in range(1, 2 * t1 + 1):
        root = gf_pow(0x03, i)
        ng = [0] * (len(g) + 1)
        for j, c in enumerate(g):
            ng[j + 1] ^= c
            ng[j] ^= gf_mul(c, root)
        g = ng
    return g


def rs_encode(message, n1, k1, g):
    codeword = [0] * n1
    for i in range(k1):
        gate_value = message[k1 - 1 - i] ^ codeword[n1 - k1 - 1]
        for j in range(n1 - k1 - 1, 0, -1):
            codeword[j] = codeword[j - 1] ^ gf_mul(gate_value, g[j])
        codeword[0] = gf_mul(gate_value, g[0])
    codeword[n1 - k1:n1] = list(message)
    return codeword


def poly_eval(poly, x):
    r = 0
    xp = 1
    for c in poly:
        r ^= gf_mul(c, xp)
        xp = gf_mul(xp, x)
    return r


# ------------------------------------------------------------------------------------------------
# Duplicated Reed-Muller code: ports of the pseudocode of Section 3.5.3
# ------------------------------------------------------------------------------------------------
def rm_encode(message_byte):
    codeword = [0] * 16
    for i in range(8):
        if (message_byte >> (7 - i)) & 1:
            for j in range(16):
                codeword[j] ^= RM_GEN[i][j]
    return codeword


def expand_and_sum(duplicated_word, mult):
    bit_sums = [0] * 128
    for i in range(mult):
        for j in range(16):
            byte = duplicated_word[i * 16 + j]
            for k in range(8):
                bit_sums[8 * j + k] += (byte >> (7 - k)) & 1
    return bit_sums


def hadamard(bit_sums, mult):
    bit_sums_copy = list(bit_sums)
    hadamard_coeffs = [0] * 128
    for i in range(7):
        for j in range(64):
            a = bit_sums_copy[2 * j]
            b = bit_sums_copy[2 * j + 1]
            hadamard_coeffs[j] = a + b
            hadamard_coeffs[j + 64] = a - b
        if i != 6:
            hadamard_coeffs, bit_sums_copy = bit_sums_copy, hadamard_coeffs
    hadamard_coeffs[0] = hadamard_coeffs[0] - 64 * mult
    return hadamard_coeffs


def find_peaks(hadamard_coeffs):
    decoded_byte = 0
    peak_magnitude = 0
    for i in range(128):
        current_magnitude = abs(hadamard_coeffs[i])
        if current_magnitude > peak_magnitude:
            peak_magnitude = current_magnitude
            decoded_byte = i
    if hadamard_coeffs[decoded_byte] > 0:
        decoded_byte |= 0x80
    return decoded_byte


def drm_decode_block(duplicated_word, mult):
    return find_peaks(hadamard(expand_and_sum(duplicated_word, mult), mult))


def codeword_bits(byte):
    """the 128 bits of RM.Encode(byte) in the order used by ExpandAndSum, as an int (bit x = position x)"""
    cw = rm_encode(byte)
    v = 0
    for j in range(16):
        for k in range(8):
            if (cw[j] >> (7 - k)) & 1:
                v |= 1 << (8 * j + k)
    return v


class Lcg:
    """small deterministic generator for the sanity trials (no dependence on the random module)"""

    def __init__(self, seed):
        self.s = seed & ((1 << 64) - 1)

    def next(self):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
        return self.s >> 11

    def below(self, m):
        return self.next() % m


def check_code_facts(mult, trials=160, seed=20261111):
    """facts about the inner code and its decoder used in step (3) of the argument"""
    ok = True
    cb = [codeword_bits(b) for b in range(256)]
    full = (1 << 128) - 1
    # linearity, complements, weights, pairwise meets
    lin = all(cb[b1 ^ b2] == cb[b1] ^ cb[b2] for b1 in (1, 2, 4, 8, 16, 32, 64, 128) for b2 in range(256))
    comp = cb[0] == 0 and cb[128] == full
    wts = all(bin(cb[k]).count("1") == 64 for k in range(1, 128))
    meets = all(bin(cb[k] & cb[l]).count("1") == 32 for k in range(1, 128) for l in range(k + 1, 128))
    ok &= check("code: linear, 0x80 = all-ones", lin and comp)
    ok &= check("code: 127 words of weight 64", wts)
    ok &= check("code: 8001 pairs meet in 32", meets, "so each of x_k, ~x_k meets each of x_l, ~x_l (k != l) in d/2 positions")
    # Hadamard: linear map; on unit vectors it must equal (-1)^(codeword bit)
    had_ok = True
    for x in range(128):
        e = [0] * 128
        e[x] = 1
        hc = hadamard(e, 0)
        for i in range(128):
            if hc[i] != (1 - 2 * ((cb[i] >> x) & 1)):
                had_ok = False
    ok &= check("decoder: Hadamard[i] = dist - d", had_ok, "checked on the 128 unit vectors; the transform is linear")
    # noiseless round trip
    rt = all(drm_decode_block(rm_encode(b) * mult, mult) == b for b in range(256))
    ok &= check("decoder: 256 noiseless words", rt, "mult %d" % mult)
    # randomized agreement of the port with the event description (sanity, not part of the proof)
    d = 64 * mult
    h = d // 2
    nb = 2 * d
    rng = Lcg(seed + mult)
    sup = []
    for k in range(128):
        v = 0
        for c in range(mult):
            v |= cb[k] << (128 * c)
        sup.append(v)
    allpos = (1 << nb) - 1
    mism = 0
    nfail = 0
    ntie_only = 0
    ntie_won = 0
    for t in range(trials):
        b = rng.below(256)
        a = b & 0x7F
        j = d - 15 - rng.below(30)
        # random pattern of weight j (partial Fisher-Yates on positions)
        pos = list(range(nb))
        e = 0
        for q in range(j):
            r = q + rng.below(nb - q)
            pos[q], pos[r] = pos[r], pos[q]
            e |= 1 << pos[q]
        # received word bytes: codeword xor error ; bit x of copy c lives in byte 16c + x//8, bit 7 - x%8
        word = rm_encode(b) * mult
        for c in range(mult):
            for x in range(128):
                if (e >> (128 * c + x)) & 1:
                    word[16 * c + x // 8] ^= 1 << (7 - (x % 8))
        fail_port = drm_decode_block(word, mult) != b
        beat = False
        tie_lost = False
        tie_won = False
        for k in range(1, 128):
            sk = bin(e & sup[k]).count("1")
            ck = j - sk
            if sk > h or ck > h:
                beat = True
            elif sk == h or ck == h:
                if (a ^ k) < a:
                    tie_lost = True
                else:
                    tie_won = True
        fail_event = beat or tie_lost
        nfail += fail_port
        ntie_only += (tie_lost and not beat)
        ntie_won += (tie_won and not beat and not tie_lost)
        mism += (fail_port != fail_event)
    ok &= check("decoder: port agrees with events", mism == 0 and ntie_only + ntie_won > 0,
                "%d random blocks (mult %d): %d wrong (%d only through a lost tie), %d right with a tie won, %d mismatches; "
                "at least one block is decided by a tie" % (trials, mult, nfail, ntie_only, ntie_won, mism))
    # constructed exact two-way ties: smallest index wins
    def tie_word(sent, other):
        # flip h positions inside supp(c_sent xor c_other): equidistant from both
        diff = cb[sent] ^ cb[other]
        word = rm_encode(sent) * mult
        need = h
        for c in range(mult):
            for x in range(128):
                if need and (diff >> x) & 1:
                    word[16 * c + x // 8] ^= 1 << (7 - (x % 8))
                    need -= 1
        return word
    def tie_decoded_to_smaller(sent, other):
        # the word must be an exact two-way tie (exactly these two codewords nearest), and decode to the smaller index
        hc = hadamard(expand_and_sum(tie_word(sent, other), mult), mult)
        top = max(abs(v) for v in hc)
        two_way = [i for i in range(128) if abs(hc[i]) == top] == sorted((sent, other)) and hc[sent] < 0 and hc[other] < 0
        return two_way and find_peaks(hc) == min(sent, other)
    # offset 0x7F (bit 6 decides), and offsets below 64 inside each half of the index range (0x00..0x3F, 0x40..0x7F),
    # where a scan in another order would give a different answer
    tie_pairs = [(0x00, 0x7F), (0x3F, 0x40), (0x00, 0x01), (0x7E, 0x7F), (0x40, 0x41), (0x00, 0x3F)]
    t_ok = all(tie_decoded_to_smaller(s, o) and tie_decoded_to_smaller(o, s) for s, o in tie_pairs)
    ok &= check("decoder: smallest index wins a tie", t_ok, "constructed exact two-way ties, each sent both ways, at offsets "
                "0x7F, 0x01 (in both halves) and 0x3F, mult %d" % mult)
    return ok


# ------------------------------------------------------------------------------------------------
# Exact products of polynomials with non-negative integer coefficients (Kronecker substitution)
# ------------------------------------------------------------------------------------------------
def pack(lst, sb):
    return int.from_bytes(b"".join([x.to_bytes(sb, "little") for x in lst]), "little")


def conv_exact(xs, ys):
    """exact convolution of two lists of non-negative ints"""
    la, lb = len(xs), len(ys)
    if la == 0 or lb == 0:
        return []
    bits = max(xs).bit_length() + max(ys).bit_length() + min(la, lb).bit_length()
    sb = (bits + 7) // 8
    z = pack(xs, sb) * pack(ys, sb)
    nz = la + lb - 1
    zb = z.to_bytes(nz * sb, "little")
    fb = int.from_bytes
    return [fb(zb[i:i + sb], "little") for i in range(0, nz * sb, sb)]


def conv_school(xs, ys):
    out = [0] * (len(xs) + len(ys) - 1)
    for i, x in enumerate(xs):
        if x:
            for j, y in enumerate(ys):
                out[i + j] += x * y
    return out


def ptrim(off, lst):
    """(offset, list) with zeros removed at both ends, or None for the zero polynomial"""
    a0 = 0
    n = len(lst)
    while a0 < n and lst[a0] == 0:
        a0 += 1
    if a0 == n:
        return None
    a1 = n
    while lst[a1 - 1] == 0:
        a1 -= 1
    return (off + a0, lst[a0:a1])


def pmul_floor(x, y, q, maxidx):
    """polynomials as (offset, list) or None.  Returns floor(x*y / 2^q) entrywise, indices 0..maxidx only.
       Every entry of the result is <= the exact entry of the product (rounding down, dropping)."""
    if x is None or y is None:
        return None
    ox, xs = x
    oy, ys = y
    off = ox + oy
    keep = maxidx - off + 1                       # number of product entries wanted
    if keep <= 0:
        return None
    z = conv_exact(xs[:keep], ys[:keep])[:keep]
    return ptrim(off, [v >> q for v in z])


def ppow_floor(base, e, q, maxidx):
    """entrywise lower bound (fixed point, units 2^-q) of the e-th power of the polynomial base"""
    assert e >= 1
    res = base
    for bit in bin(e)[3:]:
        res = pmul_floor(res, res, q, maxidx)
        if bit == "1":
            res = pmul_floor(res, base, q, maxidx)
    return res


def pget(x, idx):
    if x is None:
        return 0
    off, lst = x
    k = idx - off
    return lst[k] if 0 <= k < len(lst) else 0


# ------------------------------------------------------------------------------------------------
# Step (3): exact integer counts for one inner block
# ------------------------------------------------------------------------------------------------
def block_counts(h):
    """block of 4h positions split into four cells of size h; d = 2h.  For j = h .. 2h-1:
         T1[j] = 2 C(d,h) C(d,j-h)            patterns in which one fixed position k ties
         B1[j] = 2 sum_{i>h} C(d,i) C(d,j-i)  patterns in which one fixed position k beats
         Q2[j] = #patterns e with |e & y| >= h and |e & y'| >= h, y,y' of weight d meeting in h positions
       all as lists indexed by j - h."""
    d = 2 * h
    ch = [comb(h, i) for i in range(h + 1)]
    cd = [comb(d, i) for i in range(d + 1)]

    def cdd(k):
        return cd[k] if 0 <= k <= d else 0
    # Ptau[m] = number of (iB, iC, iD) with iB, iC >= tau and iB + iC + iD = 2 tau + m, weighted by the binomials
    P = []
    for tau in range(h + 1):
        tail = ch[tau:]
        P.append(conv_exact(conv_exact(tail, tail), ch))
    T1, B1, Q2 = [], [], []
    for j in range(h, d):
        T1.append(2 * cd[h] * cdd(j - h))
        B1.append(2 * sum(cd[i] * cdd(j - i) for i in range(h + 1, d + 1)))
        tot = 0
        for iA in range(h + 1):
            tau = h - iA
            m = j - iA - 2 * tau
            if 0 <= m < len(P[tau]):
                tot += ch[iA] * P[tau][m]
        Q2.append(tot)
    # identity: with both thresholds 0 the same sum must count all patterns
    ident = True
    for j in range(0, 4 * h + 1):
        tot = 0
        for iA in range(h + 1):
            m = j - iA
            if 0 <= m < len(P[0]):
                tot += ch[iA] * P[0][m]
        if tot != comb(4 * h, j):
            ident = False
    return T1, B1, Q2, ident


def block_counts_brute(h):
    """the same three counts by enumerating all 2^(4h) patterns (tiny h only)"""
    d = 2 * h
    y = (1 << d) - 1                       # cells 0,1
    yp = ((1 << h) - 1) | (((1 << h) - 1) << d)   # cells 0,2
    T1 = [0] * h
    B1 = [0] * h
    Q2 = [0] * h
    for e in range(1 << (4 * h)):
        j = bin(e).count("1")
        if not (h <= j < d):
            continue
        s = bin(e & y).count("1")
        c = j - s
        sp = bin(e & yp).count("1")
        if s == h or c == h:
            T1[j - h] += 1
        if s > h or c > h:
            B1[j - h] += 1
        if s >= h and sp >= h:
            Q2[j - h] += 1
    return T1, B1, Q2


def ds_count(a, T1j, B1j, Q2j, K=127):
    """Dawson-Sankoff lower bound on the NUMBER of weight-j patterns that make a block with low 7 bits a fail.
       Any integer kappa >= 1 gives a valid bound; three values around the real optimum are tried.
       K = number of positions k != 0 (127 for RM(1,7); other values only in the self-test)."""
    S1 = K * B1j + a * T1j
    S2 = 4 * comb(K, 2) * Q2j
    if S1 <= 0:
        return Fraction(0)
    k0 = 1 + (2 * S2) // S1
    best = Fraction(0)
    for k in (k0 - 1, k0, k0 + 1):
        if k >= 1:
            v = Fraction(2 * k * S1 - 2 * S2, k * (k + 1))
            if v > best:
                best = v
    return best


# ------------------------------------------------------------------------------------------------
# Step (2): dynamic programme over the blocks, fixed point, every rounding down
# ------------------------------------------------------------------------------------------------
def build_kernels(mult, avals, tabs, cfg):
    """fixed-point kernels under the reference measure BSC(p), p = pn / 2^pk:
         Wk[j] = floor( 2^P  C(nb,j) p^j q^(nb-j) )                         (any outcome)
         V_a[j] = floor( 2^P  (C(nb,j) - l_a(j)) p^j q^(nb-j) )             (block not counted as failed)
         U_a[j] = floor( 2^(P+c) l_a(j) p^j q^(nb-j) )                      (block counted as failed)
       l_a(j) = Dawson-Sankoff count for h <= j < d, 0 otherwise.  j restricted to [jlo, jhi]."""
    T1, B1, Q2 = tabs
    d = 64 * mult
    h = d // 2
    nb = 2 * d
    P = cfg["P_dp"]
    c = cfg["c_shift"]
    pn, pk = cfg["tilt"]
    qn = (1 << pk) - pn
    jlo, jhi = cfg["block_window"]
    assert 0 <= jlo <= jhi <= nb and 0 < pn < (1 << pk), "block window or reference probability out of range"
    sh = pk * nb
    pw = [pn ** j * qn ** (nb - j) for j in range(nb + 1)]
    Wk = [(comb(nb, j) * pw[j] << P) >> sh for j in range(jlo, jhi + 1)]
    kern = {}
    ok = True
    for a in avals:
        U = []
        V = []
        for j in range(jlo, jhi + 1):
            if h <= j < d:
                l = ds_count(a, T1[j - h], B1[j - h], Q2[j - h])
            else:
                l = Fraction(0)
            cnb = comb(nb, j)
            if l < 0 or l > cnb:
                ok = False
            num, den = l.numerator, l.denominator
            U.append((num * pw[j] << (P + c)) // (den << sh))
            V.append(((cnb * den - num) * pw[j] << P) // (den << sh))
        # strip zeros of U
        lo = 0
        while lo < len(U) and U[lo] == 0:
            lo += 1
        hi = len(U)
        while hi > lo and U[hi - 1] == 0:
            hi -= 1
        kern[a] = (jlo + lo, U[lo:hi], jlo, V)
    return Wk, kern, ok


def dp_window(i, f, n1, t1, cfg):
    ulo, uhi = cfg["u_window"]
    w = cfg["dp_window"]
    Uc = (ulo + uhi) // 2
    Hend = (uhi - ulo + 1) // 2
    ff = min(f, t1 + 1)
    cen = (i * (Uc - (t1 + 1) * w["delta"])) // n1 + ff * w["delta"]
    hw = (Hend * i) // n1 + isqrt(w["Kb"] * w["Kb"] * w["sig2"] * i * (n1 - i) // n1) + w["H0"]
    return cen - hw, cen + hw


def run_dp(n1, t1, low7, Wk, kern, cfg):
    """returns (list over u = ulo..uhi, stats): entry u-ulo is a lower bound, in units 2^-(P + c (t1+1)), of
       Pr_BSC(p)[ more than t1 blocks counted as failed  and  total weight = u ].
       State f = number of blocks counted as failed so far (0..t1), plus one absorbing state "more than t1".
       new_f = floor( (cur_f * V_a + cur_(f-1) * U_a) / 2^P ) restricted to a window ; state f carries 2^(c f)."""
    P = cfg["P_dp"]
    c = cfg["c_shift"]
    assert P % 8 == 0, "P_dp must be a multiple of 8"
    shb = P // 8
    jlo, jhi = cfg["block_window"]
    ulo, uhi = cfg["u_window"]
    fb = int.from_bytes
    nW = len(Wk)
    kbW = max(Wk).bit_length()
    kinfo = {}
    for a, (uoff, U, voff, V) in kern.items():
        kinfo[a] = (uoff, U, len(U), max(U).bit_length() if U else 0, voff, V, len(V), max(V).bit_length())
    pcache = {}

    def packed_kernel(key, lst, sb):
        k = (key, sb)
        if k not in pcache:
            pcache[k] = pack(lst, sb)
        return pcache[k]

    cur = {0: (0, [1 << P])}
    absorb = None
    stats = dict(products=0, max_len=0, sum_len=0, states=0, max_slot_bytes=0)

    def combine(terms, lo, hi, sb):
        """terms: list of (offset, bigint, ncoef); sum them, floor each coefficient by 2^P, keep [lo, hi]"""
        base = min(t[0] for t in terms)
        top = max(t[0] + t[2] for t in terms)
        z = 0
        for off, big, nc in terms:
            z += big << (8 * sb * (off - base))
        start = max(lo, base)
        end = min(hi, top - 1)
        if start > end:
            return None
        zb = z.to_bytes((top - base) * sb, "little")
        return ptrim(start, [fb(zb[(u - base) * sb + shb:(u - base + 1) * sb], "little") for u in range(start, end + 1)])

    for i in range(1, n1 + 1):
        a = low7[i - 1]
        uoff, U, nU, kbU, voff, V, nV, kbV = kinfo[a]
        last = (i == n1)
        # a state f can still reach "more than t1 failures" only if f + (n1 - i) >= t1 + 1
        fmin = max(0, t1 + 1 - (n1 - i))
        use = dict((f, st) for f, st in cur.items() if f >= fmin - 1)
        # slot size: no coefficient of a sum of two products may reach 2^(8 sb)
        sbits = max([max(st[1]).bit_length() for st in use.values()] + ([max(absorb[1]).bit_length()] if absorb is not None else [0]))
        longest = max([len(st[1]) for st in use.values()] + ([len(absorb[1])] if absorb is not None else [1]))
        bits = sbits + max(kbU, kbV, kbW) + min(longest, max(nU, nV, nW)).bit_length() + 1
        sb = max((bits + 7) // 8, shb + 1)
        stats["max_slot_bytes"] = max(stats["max_slot_bytes"], sb)
        pkV = packed_kernel(("V", a), V, sb)
        pkU = packed_kernel(("U", a), U, sb) if nU else 0
        packed = dict((f, (off, pack(lst, sb), len(lst))) for f, (off, lst) in use.items())
        new = {}
        if not last:
            for f in range(fmin, min(i, t1) + 1):
                terms = []
                if f in packed:
                    off, big, nc = packed[f]
                    terms.append((off + voff, big * pkV, nc + nV - 1))
                    stats["products"] += 1
                if f - 1 in packed and nU:
                    off, big, nc = packed[f - 1]
                    terms.append((off + uoff, big * pkU, nc + nU - 1))
                    stats["products"] += 1
                if terms:
                    lo, hi = dp_window(i, f, n1, t1, cfg)
                    st = combine(terms, lo, hi, sb)
                    if st is not None:
                        new[f] = st
                        stats["max_len"] = max(stats["max_len"], len(st[1]))
                        stats["sum_len"] += len(st[1])
                        stats["states"] += 1
        # absorbing state: any outcome of the block, plus arrivals from state t1 through a failure
        terms = []
        if absorb is not None:
            off, lst = absorb
            terms.append((off + jlo, pack(lst, sb) * packed_kernel("W", Wk, sb), len(lst) + nW - 1))
            stats["products"] += 1
        if t1 in packed and nU:
            off, big, nc = packed[t1]
            terms.append((off + uoff, big * pkU, nc + nU - 1))
            stats["products"] += 1
        if terms:
            lo, hi = dp_window(i, t1 + 1, n1, t1, cfg)
            if last:
                lo, hi = max(lo, ulo), min(hi, uhi)
            absorb = combine(terms, lo, hi, sb)
        cur = new
    out = [0] * (uhi - ulo + 1)
    if absorb is not None:
        off, lst = absorb
        for k, v in enumerate(lst):
            out[off + k - ulo] = v
    return out, stats


# ------------------------------------------------------------------------------------------------
# Step (5): factorial tables with certified bounds, hypergeometric lower bounds
# ------------------------------------------------------------------------------------------------
class Fact:
    """lo(k!) = ml[k] 2^el[k] <= k! <= mh[k] 2^eh[k] = hi(k!), mantissas of at most QF (+1) bits"""

    def __init__(self, nmax, QF):
        self.QF = QF
        ml = [1] * (nmax + 1)
        el = [0] * (nmax + 1)
        mh = [1] * (nmax + 1)
        eh = [0] * (nmax + 1)
        a, ea, b, eb = 1, 0, 1, 0
        for k in range(1, nmax + 1):
            a *= k
            s = a.bit_length() - QF
            if s > 0:
                a >>= s                       # floor
                ea += s
            b *= k
            s = b.bit_length() - QF
            if s > 0:
                b = -((-b) >> s)              # ceiling
                eb += s
            ml[k], el[k], mh[k], eh[k] = a, ea, b, eb
        self.ml, self.el, self.mh, self.eh = ml, el, mh, eh

    def ratio_lo(self, nums, dens, q, factor=1):
        """floor-type lower bound, in units 2^-q, of factor * prod(x! for x in nums) / prod(y! for y in dens)"""
        mn = factor
        en = 0
        for x in nums:
            mn *= self.ml[x]
            en += self.el[x]
        md = 1
        ed = 0
        for y in dens:
            md *= self.mh[y]
            ed += self.eh[y]
        s = en - ed + q
        if s >= 0:
            return (mn << s) // md
        return mn // (md << (-s))

    def hg_lo(self, i, n, a, b, q):
        """lower bound (units 2^-q) of C(a,i) C(n-a,b-i) / C(n,b)"""
        return self.ratio_lo((a, n - a, b, n - b), (n, i, a - i, b - i, n - a - b + i), q)


def float_lo(x, q):
    """(m, e) with m 2^e <= x, m of at most q bits"""
    s = x.bit_length() - q
    if s > 0:
        return x >> s, s
    return x, 0


def float_hi(x, q):
    s = x.bit_length() - q
    if s > 0:
        return -((-x) >> s), s
    return x, 0


def fpow_lo(x, e, q):
    """(m, ex) with m 2^ex <= x^e"""
    m, ex = float_lo(x, q)
    rm, re = 1, 0
    for bit in bin(e)[2:]:
        rm, s = float_lo(rm * rm, q)
        re = 2 * re + s
        if bit == "1":
            rm, s = float_lo(rm * m, q)
            re = re + ex + s
    return rm, re


def fpow_hi(x, e, q):
    """(m, ex) with m 2^ex >= x^e"""
    m, ex = float_hi(x, q)
    rm, re = 1, 0
    for bit in bin(e)[2:]:
        rm, s = float_hi(rm * rm, q)
        re = 2 * re + s
        if bit == "1":
            rm, s = float_hi(rm * m, q)
            re = re + ex + s
    return rm, re


# ------------------------------------------------------------------------------------------------
# Step (4): Equation (8)
# ------------------------------------------------------------------------------------------------
def eq8(n, w, wr, cfg):
    """returns dict with Dn_lo, Dn_hi (units 2^-Q) and PT (list over m = mlo, mlo+2, .., mhi; units 2^-Q):
       PT[m] / 2^Q <= Pr[w(t_i) = m]   (Equation (8))."""
    Q = cfg["Q"]
    s = w * wr
    jm = min(w, wr)
    num = [comb(w, j) * comb(n - w, wr - j) for j in range(jm + 1)]       # h_j = num[j] / Ct
    Ct = comb(n, wr)
    vand = (sum(num) == Ct)
    mean_ok = (n * sum(j * num[j] for j in range(jm + 1)) == s * Ct)        # n E[h] = s exactly
    # ---- denominator Dn = [z^s] H(z)^n = Pr[S_n = s] <= 1 - sum_{k != s} lower(Pr[S_n = k])   (H(1) = 1)
    hfp = ptrim(0, [(v << Q) // Ct for v in num])
    KS = cfg["KS"]
    Hn = ppow_floor(hfp, n, Q, s + KS)
    Dn_lo = pget(Hn, s)
    Dn_hi = (1 << Q) - ((sum(Hn[1]) if Hn is not None else 0) - Dn_lo)
    # ---- numerators: C(n,m) [z^s] O^m E^(n-m) = Binomial(n,p~)(m) * [y^r] a(y)^m b(y)^(n-m),  r = (s-m)/2,
    #      a_k = h_(2k+1) / p~ ,  b_k = h_(2k) / (1-p~)
    Po = sum(num[j] for j in range(1, jm + 1, 2))
    Pe = sum(num[j] for j in range(0, jm + 1, 2))
    afp = ptrim(0, [(num[j] << Q) // Po for j in range(1, jm + 1, 2)])
    bfp = ptrim(0, [(num[j] << Q) // Pe for j in range(0, jm + 1, 2)])
    mlo, mhi = cfg["m_window"]
    assert (mlo - s) % 2 == 0 and (mhi - s) % 2 == 0 and 0 < mlo <= mhi < s and mhi < n, "m window: wrong parity or out of range"
    J = (mhi - mlo) // 2
    rmax = (s - mlo) // 2
    a2 = pmul_floor(afp, afp, Q, rmax)
    b2 = pmul_floor(bfp, bfp, Q, rmax)
    A = [ppow_floor(afp, mlo, Q, rmax)]
    for j in range(J):
        A.append(pmul_floor(A[-1], a2, Q, rmax))
    B = ppow_floor(bfp, n - mhi, Q, rmax)
    pi = [0] * (J + 1)                                             # units 2^-(2Q)
    for j in range(J, -1, -1):
        r = (s - (mlo + 2 * j)) // 2
        tot = 0
        if A[j] is not None and B is not None:
            oa, la = A[j]
            ob, lb = B
            # entries la[ka] * lb[r - oa - ka - ob]
            k0 = max(0, r - oa - ob - len(lb) + 1)
            k1 = min(len(la) - 1, r - oa - ob)
            if k0 <= k1:
                i1 = r - oa - ob - k0                                # index into lb for ka = k0, decreasing
                seg = lb[i1 - (k1 - k0):i1 + 1]
                seg.reverse()
                tot = sum(map(int.__mul__, la[k0:k1 + 1], seg))
        pi[j] = tot
        if j:
            B = pmul_floor(B, b2, Q, rmax)
    # ---- Binomial(n, p~)(m) = C(n,m) Po^m Pe^(n-m) / Ct^n, lower bound in units 2^-Q
    QF = cfg["QF"]
    cm, ce = float_lo(comb(n, mlo), QF)
    m1, e1 = fpow_lo(Po, mlo, QF)
    m2, e2 = fpow_lo(Pe, n - mlo, QF)
    m3, e3 = fpow_hi(Ct, n, QF)
    sh = ce + e1 + e2 - e3 + Q
    top = cm * m1 * m2
    x = (top << sh) // m3 if sh >= 0 else top // (m3 << (-sh))
    Po2 = Po * Po
    Pe2 = Pe * Pe
    binlo = [x]
    for j in range(J):
        m = mlo + 2 * j
        x = (x * ((n - m) * (n - m - 1) * Po2)) // ((m + 1) * (m + 2) * Pe2)
        binlo.append(x)
    den = Dn_hi << Q
    PT = [(binlo[j] * pi[j]) // den for j in range(J + 1)]
    return dict(vandermonde=vand, mean_exact=mean_ok, Dn_lo=Dn_lo, Dn_hi=Dn_hi, PT=PT, binlo=binlo, pi=pi,
                Po=Po, Pe=Pe, Ct=Ct)


# ------------------------------------------------------------------------------------------------
# Step (1): the sums over the weights (truncation, e, t1 + t2)
# ------------------------------------------------------------------------------------------------
def weight_chain(n, N, we, mlo, PT, ulo, uhi, Phi0, cfg, F):
    """L_num = sum_{a<=b in the m window} mult(a,b) PT[a] PT[b] sum_i HG_lo(i;n,a,b) Phi_c[a+b-2i]  with
         Phi_c[c] = floor( sum_i' HG_lo(i';n,c,we) Phi_W[c+we-2i'] / 2^QH )
         Phi_W[W] = floor( sum_r lo( C(N,W-r) C(l,r) / C(n,W) ) Phi_0[W-r] / 2^QH )
       Phi_0 in units 2^-P_phi, hypergeometric factors in units 2^-QH, PT in units 2^-Q.
       Result in units 2^-(2Q + P_phi + QH).  Every operation rounds down or drops non-negative terms."""
    QH = cfg["Q_hg"]
    ell = n - N
    Wlo, Whi = ulo, uhi + ell
    PhiW = []
    for W in range(Wlo, Whi + 1):
        acc = 0
        for r in range(0, ell + 1):
            u = W - r
            if ulo <= u <= uhi and Phi0[u - ulo]:
                tr = F.ratio_lo((N, W, n - W), (u, N - u, n), QH, factor=comb(ell, r))
                acc += tr * Phi0[u - ulo]
        PhiW.append(acc >> QH)
    clo = Wlo - we
    chi = Whi + we
    clo += clo % 2
    chi -= chi % 2
    Phic = []
    for cc in range(clo, chi + 1, 2):
        i_min = max(0, cc + we - n, (cc + we - Whi + 1) // 2)
        i_max = min(cc, we, (cc + we - Wlo) // 2)
        acc = 0
        if i_min <= i_max:
            i0 = (i_min + i_max) // 2
            x0 = F.hg_lo(i0, n, cc, we, QH)
            rest = n - cc - we
            x = x0
            acc = x0 * PhiW[cc + we - 2 * i0 - Wlo]
            for i in range(i0, i_max):
                x = x * ((cc - i) * (we - i)) // ((i + 1) * (rest + i + 1))
                acc += x * PhiW[cc + we - 2 * (i + 1) - Wlo]
            x = x0
            for i in range(i0, i_min, -1):
                x = x * (i * (rest + i)) // ((cc - i + 1) * (we - i + 1))
                acc += x * PhiW[cc + we - 2 * (i - 1) - Wlo]
        Phic.append(acc >> QH)
    cen = cfg["c_centre"]
    c0, s0, cnum, cden, chalf = cen["c0"], cen["sigma0"], cen["num"], cen["den"], cen["half"]
    assert cden > 0 and chalf >= 0, "c_centre out of range"
    nm = len(PT)
    Lnum = 0
    nterms = 0
    hg_lo = F.hg_lo
    for ia in range(nm):
        pa = PT[ia]
        if pa == 0:
            continue
        a = mlo + 2 * ia
        rowsum = 0
        for ib in range(ia, nm):
            pb = PT[ib]
            if pb == 0:
                continue
            b = mlo + 2 * ib
            sab = a + b
            mid = c0 + (cnum * (sab - s0)) // cden
            wlo = max(clo, mid - chalf)
            whi = min(chi, mid + chalf)
            i_min = max(0, sab - n, (sab - whi + 1) // 2)
            i_max = min(a, (sab - wlo) // 2)
            if i_min > i_max:
                continue
            i0 = (i_min + i_max) // 2
            x0 = hg_lo(i0, n, a, b, QH)
            nab = n - sab
            idx0 = (sab - 2 * i0 - clo) // 2
            acc = x0 * Phic[idx0]
            x = x0
            idx = idx0
            for i in range(i0, i_max):
                x = x * ((a - i) * (b - i)) // ((i + 1) * (nab + i + 1))
                idx -= 1
                acc += x * Phic[idx]
            x = x0
            idx = idx0
            for i in range(i0, i_min, -1):
                x = x * (i * (nab + i)) // ((a - i + 1) * (b - i + 1))
                idx += 1
                acc += x * Phic[idx]
            nterms += i_max - i_min + 1
            rowsum += (acc * pb) if ib == ia else (2 * acc * pb)
        Lnum += pa * rowsum
    return dict(L_num=Lnum, L_den_log2=2 * cfg["Q"] + cfg["P_phi"] + QH, Phic=Phic, c_window=[clo, chi], terms=nterms)


# ------------------------------------------------------------------------------------------------
# The whole chain
# ------------------------------------------------------------------------------------------------
def compute(setname, message_hex, cfg, verbose=True):
    """recompute everything from (parameter set, message, configuration); returns a dict of results"""
    t_all = time.perf_counter()
    S = SPEC[setname]
    n, n1, k1, t1, mult, w, wr, we = S["n"], S["n1"], S["k1"], S["t1"], S["mult"], S["w"], S["wr"], S["we"]
    d = 64 * mult
    h = d // 2
    nb = 2 * d
    N = n1 * nb
    ell = n - N
    s = w * wr
    res = dict(set=setname)
    tm = {}

    def stage(name, t0):
        tm[name] = round(time.perf_counter() - t0, 2)
        if verbose:
            print("      (%s: %.1f s)" % (name, tm[name]))
            sys.stdout.flush()

    # ---- parameters
    check("params: lengths", N <= n and ell >= 0 and k1 * 8 in (128, 192, 256) and n1 - k1 == 2 * t1,
          "n=%d N=n1*n2'=%d l=%d  RS [%d,%d] t1=%d  block length %d (d=%d)" % (n, N, ell, n1, k1, t1, nb, d))
    # ---- message, Reed-Solomon
    t0 = time.perf_counter()
    msg = list(bytes.fromhex(message_hex))
    check("message: k1 bytes", len(msg) == k1, message_hex)
    g = RS_GEN_PRINTED[setname]
    check("RS: printed generator = prod(X+alpha^i)", g == rs_generator_from_roots(t1), "i = 1..%d, alpha = 0x03, field polynomial 0x11B" % (2 * t1))
    cw = rs_encode(msg, n1, k1, g)
    synd = all(poly_eval(cw, gf_pow(0x03, i)) == 0 for i in range(1, 2 * t1 + 1))
    check("RS: codeword of the message", synd and cw[n1 - k1:] == msg, "systematic, %d syndromes zero" % (2 * t1))
    low7 = [c & 0x7F for c in cw]
    res["rs_codeword_hex"] = bytes(cw).hex()
    res["low7"] = low7
    if verbose:
        print("      low 7 bits of the %d symbols: min %d, max %d" % (n1, min(low7), max(low7)))
    stage("message", t0)
    # ---- inner code facts
    t0 = time.perf_counter()
    check_code_facts(mult)
    stage("inner code facts", t0)
    # ---- exact block counts
    t0 = time.perf_counter()
    T1, B1, Q2, ident = block_counts(h)
    check("counts: all-pattern identity", ident, "the Q2 sum with thresholds 0 equals C(%d,j) for every j" % nb)
    res["T1"], res["B1"], res["Q2"] = T1, B1, Q2
    stage("block counts", t0)
    # ---- dynamic programme
    t0 = time.perf_counter()
    avals = sorted(set(low7))
    Wk, kern, kok = build_kernels(mult, avals, (T1, B1, Q2), cfg)
    check("tables: 0 <= lower count <= C(nb,j)", kok, "%d distinct low-7-bit values" % len(avals))
    kd = []
    for a in avals:
        kd += [a, kern[a][0]] + kern[a][1] + kern[a][3]
    res["kernels_sha256"] = digest(Wk + kd)
    R, st = run_dp(n1, t1, low7, Wk, kern, cfg)
    res["R"] = R
    res["dp_stats"] = st
    stage("dynamic programme", t0)
    # ---- Phi_0(u) = lower bound on D(u)
    t0 = time.perf_counter()
    P = cfg["P_dp"]
    c = cfg["c_shift"]
    pn, pk = cfg["tilt"]
    qn = (1 << pk) - pn
    PPHI = cfg["P_phi"]
    ulo, uhi = cfg["u_window"]
    assert 0 < ulo <= uhi < N, "u window out of range"
    den = comb(N, ulo) * pn ** ulo * qn ** (N - ulo)
    shift = pk * N + PPHI - P - c * (t1 + 1)
    assert shift >= 0, "P_phi too small"
    Phi0 = []
    exact_div = True
    for u in range(ulo, uhi + 1):
        Phi0.append((R[u - ulo] << shift) // den)
        qd, rem = divmod(den * (N - u) * pn, (u + 1) * qn)
        if rem:
            exact_div = False
        den = qd
    check("Phi_0: binomial recurrence exact", exact_div and den == comb(N, uhi + 1) * pn ** (uhi + 1) * qn ** (N - uhi - 1))
    res["Phi0"] = Phi0
    stage("Phi_0", t0)
    # ---- Equation (8)
    t0 = time.perf_counter()
    e8 = eq8(n, w, wr, cfg)
    check("Eq.(8): sum_j h_j = 1 (Vandermonde)", e8["vandermonde"])
    check("Eq.(8): n E[h] = w wr", e8["mean_exact"])
    Q = cfg["Q"]
    check("Eq.(8): 0 < Dn_lo <= Dn_hi < 1", 0 < e8["Dn_lo"] <= e8["Dn_hi"] < (1 << Q),
          "Dn in [2^%.12f, 2^%.12f], width %.2e (relative)" % (l2(e8["Dn_lo"], Q), l2(e8["Dn_hi"], Q), (e8["Dn_hi"] - e8["Dn_lo"]) / e8["Dn_hi"]))
    PT = e8["PT"]
    check("Eq.(8): sum of PT lower bounds < 1", sum(PT) < (1 << Q), "sum over the m window = %.12f" % (sum(PT) / (1 << Q)))
    res["Dn_lo"], res["Dn_hi"], res["PT"] = e8["Dn_lo"], e8["Dn_hi"], PT
    stage("Equation (8)", t0)
    # ---- sums over the weights
    t0 = time.perf_counter()
    QH = cfg["Q_hg"]
    F = Fact(n, cfg["QF"])
    # self-check of the factorial bounds against exact values at a few points
    fok = True
    for (i_, a_, b_) in ((0, 1, 1), (3, 10, 7), (we // 3, we, we), (we, n // 4, we)):
        exact = Fraction(comb(a_, i_) * comb(n - a_, b_ - i_), comb(n, b_))
        lo = Fraction(F.hg_lo(i_, n, a_, b_, QH), 1 << QH)
        if not (lo <= exact and exact - lo <= exact * Fraction(1, 1 << (cfg["QF"] - 40)) + Fraction(1, 1 << QH)):
            fok = False
    check("factorial tables: lower bounds", fok, "hypergeometric lower bounds checked against exact rationals at 4 points")
    wc = weight_chain(n, N, we, cfg["m_window"][0], PT, ulo, uhi, Phi0, cfg, F)
    res["Phic"] = wc["Phic"]
    res["c_window"] = wc["c_window"]
    res["L_num"] = wc["L_num"]
    res["L_den_log2"] = wc["L_den_log2"]
    res["terms_ab_i"] = wc["terms"]
    stage("sums over the weights", t0)
    res["timings"] = tm
    res["seconds"] = round(time.perf_counter() - t_all, 2)
    return res


def result_fields(res, cfg, claim):
    """the certificate fields that are derived from a computation"""
    Q = cfg["Q"]
    Lnum, Lden = res["L_num"], res["L_den_log2"]
    return {
        "rs_codeword_hex": res["rs_codeword_hex"],
        "low7": res["low7"],
        "block_counts": {"j_first": 32 * SPEC[res["set"]]["mult"], "T1_hex": [hx(v) for v in res["T1"]],
                         "B1_hex": [hx(v) for v in res["B1"]], "Q2_hex": [hx(v) for v in res["Q2"]]},
        "kernels_sha256": res["kernels_sha256"],
        "dp": {"R_sha256": digest(res["R"]), "R_sum_hex": hx(sum(res["R"])),
               "R_sum_log2": l2(sum(res["R"]), cfg["P_dp"] + cfg["c_shift"] * (SPEC[res["set"]]["t1"] + 1))},
        "phi0": {"sha256": digest(res["Phi0"]), "max_log2": l2(max(res["Phi0"]), cfg["P_phi"])},
        "eq8": {"Dn_lo_hex": hx(res["Dn_lo"]), "Dn_hi_hex": hx(res["Dn_hi"]),
                "Dn_lo_log2": l2(res["Dn_lo"], Q), "Dn_hi_log2": l2(res["Dn_hi"], Q),
                "PT_sha256": digest(res["PT"]), "PT_sum_hex": hx(sum(res["PT"])), "PT_sum": sum(res["PT"]) / (1 << Q)},
        "phic": {"sha256": digest(res["Phic"]), "c_window": res["c_window"]},
        "L": {"num_hex": hx(Lnum), "den_log2": Lden, "log2": l2(Lnum, Lden),
              "decimal_floor": dec_floor(Lnum, Lden), "ratio_to_claim_floor": dec_floor(Lnum, Lden + claim),
              "exceeds_claim": bool(Lnum > (1 << (Lden + claim))), "margin_bits": l2(Lnum, Lden) - claim},
    }


EXACT_KEYS = [("rs_codeword_hex",), ("low7",), ("block_counts", "j_first"), ("block_counts", "T1_hex"), ("block_counts", "B1_hex"),
              ("block_counts", "Q2_hex"), ("kernels_sha256",), ("dp", "R_sha256"), ("dp", "R_sum_hex"), ("phi0", "sha256"),
              ("eq8", "Dn_lo_hex"), ("eq8", "Dn_hi_hex"), ("eq8", "PT_sha256"), ("eq8", "PT_sum_hex"), ("phic", "sha256"),
              ("phic", "c_window"), ("L", "num_hex"), ("L", "den_log2"), ("L", "decimal_floor"), ("L", "ratio_to_claim_floor"),
              ("L", "exceeds_claim")]
FLOAT_KEYS = [("dp", "R_sum_log2"), ("phi0", "max_log2"), ("eq8", "Dn_lo_log2"), ("eq8", "Dn_hi_log2"), ("eq8", "PT_sum"),
              ("L", "log2"), ("L", "margin_bits")]


TOP_KEYS = {"schema", "what", "specification", "date", "set", "params", "claim_log2", "message_hex", "config", "results", "info"}
PARAM_KEYS = ("n", "n1", "k1", "t1", "mult", "w", "wr", "we")


def getpath(dct, path):
    for k in path:
        dct = dct[k]
    return dct


def leaf_paths(dct, prefix=()):
    """the paths to the values of a nested dictionary other than non-empty dictionaries (a list is one value, and
       so is an empty dictionary, so that an added {} is seen)"""
    out = set()
    for k, v in dct.items():
        if isinstance(v, dict) and v:
            out |= leaf_paths(v, prefix + (k,))
        else:
            out.add(prefix + (k,))
    return out


def same_json(a, b):
    """equal as JSON values, with the same types (1 and true, 1152 and 1152.0 differ)"""
    return json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)


def verify(path):
    t0 = time.perf_counter()
    del CHECKS[:]
    print("certificate: %s" % path)
    try:
        return verify_inner(path, t0)
    except Exception as ex:                                  # malformed input of any kind rejects
        check("verifier ran to the end", False, "%s: %s" % (type(ex).__name__, ex))
        return finish(False, t0)


def no_duplicate_keys(pairs):
    keys = [k for k, v in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("a JSON object of the certificate repeats a key")
    return dict(pairs)


def verify_inner(path, t0):
    with open(path) as f:
        cert = json.load(f, object_pairs_hook=no_duplicate_keys)
    if not check("fields: exactly the builder's", isinstance(cert, dict) and set(cert) == TOP_KEYS,
                 "top level: %s" % ", ".join(sorted(TOP_KEYS))):
        return finish(False, t0)
    check("schema", cert.get("schema") == SCHEMA, str(cert.get("schema")))
    check("descriptive fields", cert.get("what") == WHAT and cert.get("specification") == SPECIFICATION, SPECIFICATION)
    setname = cert.get("set")
    if not check("parameter set known", setname in SPEC, str(setname)):
        return finish(False, t0)
    S = SPEC[setname]
    cp = cert.get("params")
    check("parameters equal the program's transcription of the specification",
          isinstance(cp, dict) and set(cp) == set(PARAM_KEYS) and all(type(cp[k]) is int and cp[k] == S[k] for k in PARAM_KEYS),
          "Tables 6, 7, 8 of v5.1 as transcribed here; tie_rule_check.py checks its own transcription, which must equal "
          "the certificate's parameters, against the specification's rule for n and its Tables 12 and 15: %s" % json.dumps({k: S[k] for k in PARAM_KEYS}, sort_keys=True))
    claim = S["claim_log2"]
    check("claim equals Table 8", type(cert.get("claim_log2")) is int and cert.get("claim_log2") == claim, "DFR < 2^%d" % claim)
    res_fields = cert.get("results")
    check("results: exactly the builder's %d fields" % (len(EXACT_KEYS) + len(FLOAT_KEYS)),
          isinstance(res_fields, dict) and leaf_paths(res_fields) == set(EXACT_KEYS) | set(FLOAT_KEYS),
          "%d compared exactly, with their JSON types; %d floating-point fields to within max(1e-10, 1e-12 x |value|)" % (len(EXACT_KEYS), len(FLOAT_KEYS)))
    cfg = cert.get("config")
    msg_hex = cert.get("message_hex")
    try:
        def int_list(v, k):
            return isinstance(v, list) and len(v) == k and all(type(x) is int for x in v)
        cfg_ok = (isinstance(cfg, dict) and type(msg_hex) is str and
                  set(cfg) == {"P_dp", "c_shift", "tilt", "block_window", "u_window", "dp_window", "Q", "Q_hg", "QF", "P_phi", "KS", "m_window", "c_centre"} and
                  all(type(cfg[k]) is int and cfg[k] > 0 for k in ("P_dp", "c_shift", "Q", "Q_hg", "QF", "P_phi", "KS")) and
                  cfg["P_dp"] % 8 == 0 and all(int_list(cfg[k], 2) for k in ("tilt", "block_window", "u_window", "m_window")) and
                  isinstance(cfg["dp_window"], dict) and set(cfg["dp_window"]) == {"delta", "Kb", "H0", "sig2"} and
                  all(type(x) is int for x in cfg["dp_window"].values()) and
                  isinstance(cfg["c_centre"], dict) and set(cfg["c_centre"]) == {"c0", "sigma0", "num", "den", "half"} and
                  all(type(x) is int for x in cfg["c_centre"].values()) and cfg["c_centre"]["den"] > 0 and
                  64 <= cfg["P_dp"] <= 1024 and 64 <= cfg["Q"] <= 1024 and 64 <= cfg["Q_hg"] <= 1024 and 64 <= cfg["QF"] <= 1024 and
                  64 <= cfg["P_phi"] <= 2048 and cfg["c_shift"] <= 16 and cfg["KS"] <= 100000)
    except Exception:
        cfg_ok = False
    if not check("configuration well formed", cfg_ok):
        return finish(False, t0)
    if not all(c[1] for c in CHECKS):
        print("  a header check failed: nothing is recomputed")
        return finish(False, t0)
    try:
        cl_num = int(cert["results"]["L"]["num_hex"], 16)
        cl_den = int(cert["results"]["L"]["den_log2"])
        cl_txt = "L = L_num / 2^%d, about 2^%.6f" % (cl_den, l2(cl_num, cl_den))
    except Exception:
        cl_txt = "L unreadable"
    print("  claim under test: for the %s message %s, in Model 2 of HQC v5.1," % (setname, msg_hex))
    print("      Pr[ more than t1 = %d inner blocks are decoded wrongly ] >= %s, and L > 2^%d" % (S["t1"], cl_txt, claim))
    print("  recomputing ...")
    try:
        res = compute(setname, msg_hex, cfg)
    except Exception as ex:                                  # any failure of the recomputation rejects
        check("recomputation ran", False, "%s: %s" % (type(ex).__name__, ex))
        return finish(False, t0)
    mine = result_fields(res, cfg, claim)
    for path_ in EXACT_KEYS:
        try:
            theirs = getpath(cert["results"], path_)
        except Exception:
            theirs = None
        check("cert == recomputed: " + ".".join(path_), same_json(theirs, getpath(mine, path_)))
    for path_ in FLOAT_KEYS:
        try:
            theirs = getpath(cert["results"], path_)
        except Exception:
            theirs = None
        m = getpath(mine, path_)
        check("cert ~ recomputed: " + ".".join(path_), type(theirs) is float and abs(theirs - m) <= max(1e-10, 1e-12 * abs(m)),
              "%.12f, to within max(1e-10, 1e-12 x |value|)" % m)
    Lnum, Lden = res["L_num"], res["L_den_log2"]
    decided = Lnum > (1 << (Lden + claim))
    check("L > 2^claim (exact integers)", decided, "L = L_num / 2^%d = 2^%.6f ; claim 2^%d ; margin %+.6f bits" % (Lden, l2(Lnum, Lden), claim, l2(Lnum, Lden) - claim))
    allok = all(c[1] for c in CHECKS)
    if allok:
        print("")
        print("  PROVEN, inside Model 2 of the HQC v5.1 specification and for the decoder of its pseudocode:")
        print("    for the %s message %s," % (setname, msg_hex))
        print("    Pr[ more than t1 = %d inner blocks are decoded wrongly ]  >=  L  =  L_num / 2^%d" % (S["t1"], Lden))
        print("    L >= %s = 2^%.6f  >  2^%d   (L / 2^%d >= %s)" % (dec_floor(Lnum, Lden), l2(Lnum, Lden), claim, claim, dec_floor(Lnum, Lden + claim, 10)))
        print("    The event is the one Equation (9) counts. It is not the same as a wrong output of RS.Decode (see README).")
        print("    Not checked by this program: the fields date and info of the certificate (a record of the build).")
    return finish(allok, t0)


def finish(ok, t0, what="CERTIFICATE", good="ACCEPTED", bad="REJECTED"):
    npass = sum(1 for c in CHECKS if c[1])
    nfail = sum(1 for c in CHECKS if not c[1])
    print("")
    print("%d checks passed, %d failed ; run time %.1f s" % (npass, nfail, time.perf_counter() - t0))
    if ok and nfail == 0:
        print("%s %s" % (what, good))
        return 0
    print("%s %s" % (what, bad) + (": " + ", ".join(c[0] for c in CHECKS if not c[1]) if nfail else ""))
    return 1


def build(setname, cfg_path, out_path, extra_path=None):
    with open(cfg_path) as f:
        spec = json.load(f)
    cfg = spec["config"]
    msg_hex = spec["message_hex"]
    S = SPEC[setname]
    res = compute(setname, msg_hex, cfg)
    cert = {
        "schema": SCHEMA,
        "what": WHAT,
        "specification": SPECIFICATION,
        "date": spec.get("date", ""),
        "set": setname,
        "params": {k: S[k] for k in ("n", "n1", "k1", "t1", "mult", "w", "wr", "we")},
        "claim_log2": S["claim_log2"],
        "message_hex": msg_hex,
        "config": cfg,
        "results": result_fields(res, cfg, S["claim_log2"]),
        "info": {"build_seconds": res["seconds"], "timings": res["timings"], "dp_stats": res["dp_stats"], "terms_ab_i": res["terms_ab_i"],
                 "python": sys.version.split()[0], "notes": spec.get("notes", ""), "float_reference": spec.get("float_reference", {}),
                 "not_verified": "everything under info is a record of the build and is not checked by the verifier"},
    }
    with open(out_path, "w") as f:
        json.dump(cert, f, indent=1, sort_keys=True)
        f.write("\n")
    if extra_path:
        with open(extra_path, "w") as f:
            json.dump({"set": setname, "config": cfg, "R_hex": [hx(v) for v in res["R"]], "Phi0_hex": [hx(v) for v in res["Phi0"]],
                       "PT_hex": [hx(v) for v in res["PT"]], "Phic_hex": [hx(v) for v in res["Phic"]],
                       "Dn_lo_hex": hx(res["Dn_lo"]), "Dn_hi_hex": hx(res["Dn_hi"])}, f)
            f.write("\n")
    nfail = sum(1 for c in CHECKS if not c[1])
    L = cert["results"]["L"]
    print("built %s : log2 L = %.6f, margin %+.6f bits, exceeds claim: %s ; %d internal checks failed ; %.1f s" % (
        out_path, L["log2"], L["margin_bits"], L["exceeds_claim"], nfail, res["seconds"]))
    return 0 if (nfail == 0 and L["exceeds_claim"]) else 1


def selftest():
    del CHECKS[:]
    t0 = time.perf_counter()
    print("self-test of the building blocks")
    rng = Lcg(7)
    okc = True
    for _ in range(30):
        xs = [rng.below(1 << 200) for _ in range(1 + rng.below(40))]
        ys = [rng.below(1 << 90) for _ in range(1 + rng.below(40))]
        if conv_exact(xs, ys) != conv_school(xs, ys):
            okc = False
    check("Kronecker product = schoolbook", okc, "30 random cases")
    for hh in (1, 2, 3):
        T1, B1, Q2, ident = block_counts(hh)
        check("block counts vs enumeration, h=%d" % hh, ident and (T1, B1, Q2) == block_counts_brute(hh), "all 2^%d patterns" % (4 * hh))
    # Dawson-Sankoff inequality on random small event families
    okd = True
    for _ in range(200):
        nev = 2 + rng.below(6)
        npts = 1 + rng.below(12)
        ev = [rng.below(1 << npts) for _ in range(nev)]
        union = 0
        for e in ev:
            union |= e
        pu = bin(union).count("1")
        s1 = sum(bin(e).count("1") for e in ev)
        s2 = sum(bin(ev[i] & ev[j]).count("1") for i in range(nev) for j in range(i + 1, nev))
        for kappa in range(1, 9):
            if Fraction(2 * kappa * s1 - 2 * s2, kappa * (kappa + 1)) > pu:
                okd = False
    check("Dawson-Sankoff inequality", okd, "200 random families of events, kappa = 1..8")
    # fixed-point power: lower bound and close to exact
    base = (0, [3 << 60, 5 << 60, 8 << 60])            # 3/16, 5/16, 8/16 in units 2^-64
    pw = ppow_floor(base, 9, 64, 18)
    ex = [1]
    for _ in range(9):
        ex = conv_school(ex, [3, 5, 8])
    okp = all(Fraction(pget(pw, k), 1 << 64) <= Fraction(ex[k], 16 ** 9) and
              Fraction(ex[k], 16 ** 9) - Fraction(pget(pw, k), 1 << 64) < Fraction(1, 1 << 50) for k in range(19))
    check("fixed-point power is a lower bound", okp)
    # directed floats
    x = 12345678901234567890123
    m, e = fpow_lo(x, 77, 64)
    m2, e2 = fpow_hi(x, 77, 64)
    check("directed powers enclose", m << e <= x ** 77 <= m2 << e2 and (m2 << e2) - (m << e) < (x ** 77 >> 50))
    F = Fact(300, 64)
    fct = 1
    okf = True
    for k in range(301):
        if k:
            fct *= k
        if not (F.ml[k] << F.el[k] <= fct <= F.mh[k] << F.eh[k]):
            okf = False
    check("factorial tables enclose", okf)
    okh = True
    for (i, n, a, b) in ((2, 300, 40, 30), (0, 300, 5, 7), (17, 300, 100, 50)):
        exact = Fraction(comb(a, i) * comb(n - a, b - i), comb(n, b))
        lo = Fraction(F.hg_lo(i, n, a, b, 80), 1 << 80)
        if not (lo <= exact and exact - lo < Fraction(1, 1 << 40)):
            okh = False
    check("hypergeometric lower bounds", okh)
    check("dynamic programme vs enumeration (toy)", toy_dp_check(), "3 blocks of 4 bits, t1 = 1, rational tables")
    ok1, ok2 = toy_eq8_check()
    check("Equation (8) = Definition 6.1.2 (toy)", ok1, "n = 8, w = 3, wr = 2: all integer vectors with the right sum enumerated")
    check("Equation (8) lower bounds (toy)", ok2, "n = 30, w = 4, wr = 3: fixed point against exact rationals")
    check("sums over the weights (toy)", toy_chain_check(), "n = 40, N = 36, we = 3: fixed point against exact rationals")
    for (mm, mu) in ((3, 1), (3, 2), (4, 1)):
        okb, npat, nj = toy_block_bound_check(mm, mu)
        check("step (3) on RM(1,%d) x%d by enumeration" % (mm, mu), okb,
              "%d patterns: decoder model = events F_k, and lower count <= exact count for every byte and %d weights" % (npat, nj))
    for mult in (3, 5):
        check_code_facts(mult, trials=40)
    return finish(all(c[1] for c in CHECKS), t0, what="SELF-TEST", good="PASSED", bad="FAILED")


def toy_block_bound_check(m, mult):
    """Step (3) end to end on the small code RM(1,m) repeated mult times, all error patterns enumerated:
       (i) a decoder model with the smallest-index tie rule fails exactly on the union of the events F_k;
       (ii) the Dawson-Sankoff count is <= the exact number of failing patterns for every low-index value a
            and every weight j in [h, d-1]."""
    M = 1 << m
    d = (M // 2) * mult
    h = d // 2
    nb = 2 * d
    K = M - 1
    lin = []                                       # codewords with top bit 0, as bit masks over mult copies
    for k in range(M):
        v = 0
        for x in range(M):
            if bin(k & x).count("1") & 1:
                for c in range(mult):
                    v |= 1 << (M * c + x)
        lin.append(v)
    full = (1 << nb) - 1
    T1, B1, Q2, ident = block_counts(h)
    exact = [[0] * (d - h) for _ in range(M)]      # exact[a][j-h] = number of failing patterns
    ok = ident
    for e in range(1 << nb):
        j = bin(e).count("1")
        if not (h <= j < d):
            continue
        beat = False
        ties = []
        for k in range(1, M):
            sk = bin(e & lin[k]).count("1")
            if sk > h or j - sk > h:
                beat = True
                break
            if sk == h or j - sk == h:
                ties.append(k)
        for a in range(M):
            fail = beat or any((a ^ k) < a for k in ties)
            if fail:
                exact[a][j - h] += 1
        # decoder model on a sample of (pattern, byte) pairs: every 7th pattern, both values of the top bit
        if e % 7 == 0:
            for a in (0, 1, M // 2, M - 1):
                for top in (0, 1):
                    r = lin[a] ^ (full if top else 0) ^ e
                    best = -1
                    peak = 0
                    for i in range(M):
                        mag = abs(bin(r ^ lin[i]).count("1") - d)
                        if mag > best:
                            best = mag
                            peak = i
                    if best == 0:
                        peak = 0
                    sign = 1 if bin(r ^ lin[peak]).count("1") - d > 0 else 0
                    wrong = (peak != a) or (sign != top)
                    if wrong != (beat or any((a ^ k) < a for k in ties)):
                        ok = False
    for a in range(M):
        for j in range(h, d):
            l = ds_count(a, T1[j - h], B1[j - h], Q2[j - h], K=K)
            if not (0 <= l <= exact[a][j - h]):
                ok = False
    return ok, 1 << nb, d - h


def toy_eq8_check():
    """(1) Equation (8) against a direct enumeration of Definition 6.1.2 for a tiny case;
       (2) the fixed-point lower bounds of eq8() against exact rationals for a small case."""
    # (1) n = 8, w = 3, wr = 2, s = 6: t^Z in {0,1,2}^8 i.i.d. hypergeometric, conditioned on the sum
    n, w, wr = 8, 3, 2
    s = w * wr
    jm = min(w, wr)
    hq = [Fraction(comb(w, j) * comb(n - w, wr - j), comb(n, wr)) for j in range(jm + 1)]
    dist = {}
    tot = Fraction(0)
    vec = [0] * n
    while True:
        if sum(vec) == s:
            pr = Fraction(1)
            for v in vec:
                pr *= hq[v]
            m = sum(v & 1 for v in vec)
            dist[m] = dist.get(m, Fraction(0)) + pr
            tot += pr
        k = 0
        while k < n and vec[k] == jm:
            vec[k] = 0
            k += 1
        if k == n:
            break
        vec[k] += 1

    def exact_eq8(n, w, wr):
        s = w * wr
        jm = min(w, wr)
        hq = [Fraction(comb(w, j) * comb(n - w, wr - j), comb(n, wr)) for j in range(jm + 1)]
        O = [hq[j] if j & 1 else Fraction(0) for j in range(jm + 1)]
        E = [hq[j] if not j & 1 else Fraction(0) for j in range(jm + 1)]

        def pmul(x, y):
            out = [Fraction(0)] * min(len(x) + len(y) - 1, s + 1)
            for i, xi in enumerate(x):
                if xi:
                    for j, yj in enumerate(y):
                        if i + j <= s and yj:
                            out[i + j] += xi * yj
            return out

        def ppow(x, e):
            r = [Fraction(1)]
            for _ in range(e):
                r = pmul(r, x)
            return r
        Hn = ppow(hq, n)
        den = Hn[s]
        out = {}
        for m in range(0, n + 1):
            pr = pmul(ppow(O, m), ppow(E, n - m))
            val = pr[s] if len(pr) > s else Fraction(0)
            out[m] = comb(n, m) * val / den
        return out, den
    ex, _ = exact_eq8(n, w, wr)
    ok1 = all(ex[m] == dist.get(m, Fraction(0)) / tot for m in range(n + 1)) and sum(ex.values()) == 1
    # (2) n = 30, w = 4, wr = 3, s = 12
    n, w, wr = 30, 4, 3
    ex, den = exact_eq8(n, w, wr)
    cfg = dict(Q=128, QF=128, KS=n * min(w, wr) - w * wr, m_window=[2, 10])     # KS covers the whole support of S_n
    r = eq8(n, w, wr, cfg)
    ok2 = r["vandermonde"] and r["mean_exact"]
    one = 1 << 128
    ok2 &= Fraction(r["Dn_lo"], one) <= den <= Fraction(r["Dn_hi"], one) and Fraction(r["Dn_hi"] - r["Dn_lo"], one) < Fraction(1, 1 << 90)
    for j, m in enumerate(range(2, 11, 2)):
        lo = Fraction(r["PT"][j], one)
        if not (lo <= ex[m] and ex[m] - lo < Fraction(1, 1 << 90)):
            ok2 = False
    return ok1, ok2


def toy_chain_check():
    """weight_chain() against the same sums in exact rationals (n = 40, N = 36, we = 3)"""
    n, N, we = 40, 36, 3
    ell = n - N
    rng = Lcg(99)
    mlo = 8
    Q, QH, PPHI = 96, 96, 128
    PT = [rng.below(1 << 90) for _ in range(5)]                    # m = 8, 10, 12, 14, 16
    ulo, uhi = 9, 24
    Phi0 = [rng.below(1 << 100) for _ in range(uhi - ulo + 1)]
    cfg = dict(Q=Q, Q_hg=QH, P_phi=PPHI, c_centre=dict(c0=0, sigma0=0, num=0, den=1, half=10 ** 6))
    F = Fact(n, 128)
    wc = weight_chain(n, N, we, mlo, PT, ulo, uhi, Phi0, cfg, F)

    def hg(i, nn, a, b):
        if i < 0 or i > a or b - i < 0 or b - i > nn - a:
            return Fraction(0)
        return Fraction(comb(a, i) * comb(nn - a, b - i), comb(nn, b))
    exact = Fraction(0)
    for ia in range(5):
        for ib in range(5):
            a = mlo + 2 * ia
            b = mlo + 2 * ib
            for i in range(0, min(a, b) + 1):
                c = a + b - 2 * i
                p1 = hg(i, n, a, b)
                if not p1:
                    continue
                for i2 in range(0, we + 1):
                    W = c + we - 2 * i2
                    p2 = hg(i2, n, c, we)
                    if not p2:
                        continue
                    for r in range(0, ell + 1):
                        u = W - r
                        if ulo <= u <= uhi and 0 <= W <= n:
                            p3 = Fraction(comb(N, u) * comb(ell, r), comb(n, W))
                            exact += Fraction(PT[ia] * PT[ib], 1 << (2 * Q)) * p1 * p2 * p3 * Fraction(Phi0[u - ulo], 1 << PPHI)
    got = Fraction(wc["L_num"], 1 << wc["L_den_log2"])
    return got <= exact and exact - got < exact * Fraction(1, 1 << 40)


def toy_dp_check():
    """3 blocks of length 4, t1 = 1: the programme's output must be <= the exact rational value and close to it"""
    n1, t1, nb = 3, 1, 4
    tabs = {0: [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)],
            1: [Fraction(0), Fraction(0), Fraction(1, 3), Fraction(2, 3), Fraction(1)]}
    low7 = [0, 1, 0]
    cfg = dict(P_dp=64, c_shift=4, tilt=[3, 3], block_window=[0, 4], u_window=[0, 12], dp_window=dict(delta=0, Kb=100, H0=100, sig2=1))
    P, c = 64, 4
    pn, pk = 3, 3
    qn = 8 - pn
    sh = pk * nb
    pw = [pn ** j * qn ** (nb - j) for j in range(nb + 1)]
    Wk = [(comb(nb, j) * pw[j] << P) >> sh for j in range(nb + 1)]
    kern = {}
    for a, tb in tabs.items():
        U = [(tb[j].numerator * comb(nb, j) * pw[j] << (P + c)) // (tb[j].denominator << sh) for j in range(nb + 1)]
        V = [((tb[j].denominator - tb[j].numerator) * comb(nb, j) * pw[j] << P) // (tb[j].denominator << sh) for j in range(nb + 1)]
        lo = 0
        while U[lo] == 0:
            lo += 1
        kern[a] = (lo, U[lo:], 0, V)
    R, _ = run_dp(n1, t1, low7, Wk, kern, cfg)
    # exact: enumerate block weights
    ok = True
    for u in range(0, 13):
        exact = Fraction(0)
        for j0 in range(5):
            for j1 in range(5):
                j2 = u - j0 - j1
                if not 0 <= j2 <= 4:
                    continue
                wgt = Fraction(comb(4, j0) * comb(4, j1) * comb(4, j2) * pn ** u * qn ** (12 - u), 8 ** 12)
                q = [tabs[0][j0], tabs[1][j1], tabs[0][j2]]
                p_le1 = (1 - q[0]) * (1 - q[1]) * (1 - q[2]) + q[0] * (1 - q[1]) * (1 - q[2]) + (1 - q[0]) * q[1] * (1 - q[2]) + (1 - q[0]) * (1 - q[1]) * q[2]
                exact += wgt * (1 - p_le1)
        got = Fraction(R[u], 1 << (P + c * (t1 + 1)))
        if not (got <= exact and exact - got < Fraction(1, 1 << 50)):
            ok = False
    return ok


def main(argv):
    if len(argv) >= 2 and argv[1] == "--selftest":
        return selftest()
    if len(argv) >= 5 and argv[1] == "--build":
        return build(argv[2], argv[3], argv[4], argv[5] if len(argv) > 5 else None)
    if len(argv) == 2:
        return verify(argv[1])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
