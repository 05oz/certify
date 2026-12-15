"""ml_d3_b.py: program B for ML d3. For each d = 3 certificate: the exact joint
distribution P(s, o) of syndrome and observable flip; the logical error
probability of the certificate's lookup-table decoder, compared with its
P_L_exact; the logical error probability of the maximum-likelihood decoder;
and the syndromes on which the two decoders differ.

Written apart from program A, whose files were not opened. Python standard
library only, exact arithmetic only (Python integers and fractions.Fraction);
no floating point is used anywhere. Run it as

    python3 -I ml_d3_b.py [CERTIFICATE.json ...]

(default: the two certificates in input/ in the parent of this file's folder).

Model (from the certificate)
----------------------------
n = num_detectors = 8 detectors, one observable, m = 23 mechanisms. Mechanism
j has a detector mask d_j (an n-bit integer, "det"), an observable bit o_j
("obs") and the probability p_j = p_num/p_den; the mechanisms fire
independently. A fault set F has syndrome sigma(F) = XOR of the d_j over F and
observable flip obs(F) = XOR of the o_j over F. P(s, o) is the probability that
sigma(F) = s and obs(F) = o, for s in {0,1}^n and o in {0,1}. With
u = s + 2^n o and v_j = d_j + 2^n o_j, P is a distribution on the 2^(n+1) = 512
values of u.

Method
------
Every probability is an integer over the common denominator DEN = product of
the p_den: P(u) = N(u)/DEN. So every step is integer arithmetic.
(a) P by convolution: N = [1, 0, ..., 0], then for each mechanism
    N'(u) = N(u) (p_den - p_num) + N(u XOR v_j) p_num.
(b) P by a Walsh-Hadamard transform, computed apart from (a). The transform of
    P at y in {0,1}^(n+1), sum over u of (-1)^<y,u> P(u), is the product over
    j of (1 - 2 p_j) where <y, v_j> is odd and of 1 where it is even (the
    mechanisms are independent; a fired mechanism contributes
    (-1)^<y, v_j>). Times DEN: the product of (p_den - 2 p_num) or p_den. The
    inverse transform (the same butterflies, then an exact division by
    2^(n+1), whose remainder is checked to be 0) gives N. Required: (a) = (b)
    on all 512 values, N sums to DEN, and every P(s, o) > 0 (which holds iff
    the v_j span {0,1}^(n+1)).
(c) The lookup decoder, as the certificate's decoder_spec states it: a full
    FIFO breadth-first search over {0,1}^n from syndrome 0 (predicted
    observable 0), the mechanisms applied in canonical order (ascending by
    (det, obs)), first assignment wins; D(s) = pred[s]. Every syndrome must
    be assigned. Its logical error is P_L = sum over s of P(s, 1 - D(s)),
    compared exactly, as a Fraction, with the certificate's P_L_exact.
(d) The maximum-likelihood decoder of the note's Question 7.2 (section 7):
    q(s) = P(s, 0) - P(s, 1) and D_ML(s) = 1 if q(s) < 0, else 0. Its logical
    error is the sum over s of min(P(s, 0), P(s, 1)), whatever D_ML does where
    q(s) = 0 (a tie). Syndromes decided differently: D(s) != D_ML(s); ties are
    counted apart, and so are the syndromes where D(s) is strictly less likely
    than the other value.
(e) Cross-check of (c) and (d) by the identity of Theorem 2.2 of the note:
    P_L = 2^-(n+1) sum_y I^(y) * (transform of P at y), with I(s, b) = 1 iff
    b != D(s) and I^ its transform; computed for both decoders from the
    transform of (b), and required to equal the direct sums of (c) and (d).
(f) Decimals: 13 significant digits, rounded to nearest, by integer
    arithmetic only; the program reports a tie in the rounding if one occurs.
(g) The mechanism list hash, by the certificate's own mechanism_hash_spec:
    SHA-256 of the UTF-8 lines 'det:obs:p_num/p_den', each ending in a newline,
    in canonical order (ascending by (det, obs)), the integers in decimal as
    they stand in the file.

Controls
--------
(1) A brute-force sum over all 2^12 fault sets of the first 12 mechanisms of
    each certificate, equal to (a) and (b) on those 12 mechanisms.
(2) Two small models worked by hand, n = 1:
    H1: (det 1, obs 0, p 1/10), (det 1, obs 1, p 1/5). P(0,0) = 18/25,
        P(0,1) = 1/50, P(1,0) = 2/25, P(1,1) = 9/50. The lookup decoder sets
        D(1) = 0 (mechanism (1, 0) comes first), so P_L = 1/50 + 9/50 = 1/5;
        D_ML(1) = 1 and the ML P_L = 1/50 + 2/25 = 1/10; 1 syndrome differs,
        0 ties.
    H2: (det 1, obs 0, p 1/4), (det 1, obs 1, p 1/4). P(1,0) = P(1,1) = 3/16
        (a tie), P(0,0) = 9/16, P(0,1) = 1/16; both decoders give 1/4;
        0 syndromes differ, 1 tie.
(3) Tampering, in memory: P_L_exact's numerator plus 1 must not match (c);
    one p_num plus 1 must change the hash of (g).
(4) The 13-digit routine of (f) applied to P_L_exact must give the
    certificate's decimal_shadow.

Exit status: 0 if every check above passes for every certificate; 1 if one
fails; 3 if an input is refused (pinned SHA-256, form of the file).
"""

import hashlib
import json
import os
import sys
import time
from collections import deque
from fractions import Fraction

PINNED = {
    "certificate_d3_r1_p1over1000_exact.json":
        "5e298ab837f578c3746340f26a143bbdcbaa17f5a9f4ff69381115b48c5a1360",
    "certificate_d3_r1_p1over100_exact.json":
        "92b01298e42e73b9183eaae5fd1a7d24bda1d09cb54cc81bc44c008e29936ff6",
}
DEFAULT_ORDER = ["certificate_d3_r1_p1over1000_exact.json", "certificate_d3_r1_p1over100_exact.json"]


def parity(x):
    return bin(x).count("1") & 1


def product(values):
    out = 1
    for x in values:
        out *= x
    return out


def distribution_convolution(mechs, nbits):
    """(a): N with P(u) = N(u)/DEN, mechanism by mechanism."""
    size = 1 << (nbits + 1)
    dist = [0] * size
    dist[0] = 1
    for d, o, a, b in mechs:
        v = d | (o << nbits)
        keep = b - a
        dist = [dist[u] * keep + dist[u ^ v] * a for u in range(size)]
    return dist


def wht(values):
    """Unnormalised Walsh-Hadamard transform: out(y) = sum_u (-1)^<y,u> values(u)."""
    arr = list(values)
    size = len(arr)
    h = 1
    while h < size:
        for i in range(0, size, 2 * h):
            for k in range(i, i + h):
                x, y = arr[k], arr[k + h]
                arr[k], arr[k + h] = x + y, x - y
        h *= 2
    return arr


def transform_of_p(mechs, nbits):
    """(b): DEN times the transform of P, as a product over the mechanisms."""
    size = 1 << (nbits + 1)
    vs = [(d | (o << nbits), a, b) for d, o, a, b in mechs]
    out = []
    for y in range(size):
        h = 1
        for v, a, b in vs:
            h *= (b - 2 * a) if parity(y & v) else b
        out.append(h)
    return out


def distribution_wht(mechs, nbits):
    """(b): N by the inverse transform; also returns the transform."""
    size = 1 << (nbits + 1)
    hat = transform_of_p(mechs, nbits)
    dist = []
    for x in wht(hat):
        q, r = divmod(x, size)
        if r:
            raise ArithmeticError("inverse transform not divisible by 2^(n+1)")
        dist.append(q)
    return dist, hat


def distribution_brute(mechs, nbits):
    """Control (1): the sum over every fault set, from the definition."""
    size = 1 << (nbits + 1)
    dist = [0] * size
    for mask in range(1 << len(mechs)):
        u = 0
        w = 1
        for j, (d, o, a, b) in enumerate(mechs):
            if mask >> j & 1:
                u ^= d | (o << nbits)
                w *= a
            else:
                w *= b - a
        dist[u] += w
    return dist


def lookup_decoder(canon_mechs, nbits):
    """(c): FIFO BFS from syndrome 0, mechanisms in canonical order, first
    assignment wins. Returns (pred, depth); None where unassigned."""
    size = 1 << nbits
    pred = [None] * size
    depth = [None] * size
    pred[0], depth[0] = 0, 0
    queue = deque([0])
    while queue:
        s = queue.popleft()
        for d, o, _a, _b in canon_mechs:
            t = s ^ d
            if pred[t] is None:
                pred[t] = pred[s] ^ o
                depth[t] = depth[s] + 1
                queue.append(t)
    return pred, depth


def by_identity(decoder, hat, nbits):
    """(e): DEN * P_L = 2^-(n+1) sum_y I^(y) hat(y), I(s, b) = [b != D(s)]."""
    size = 1 << (nbits + 1)
    half = 1 << nbits
    indicator = [0] * size
    for s in range(half):
        indicator[s | ((1 - decoder[s]) << nbits)] = 1
    total = sum(x * y for x, y in zip(wht(indicator), hat))
    q, r = divmod(total, size)
    if r:
        raise ArithmeticError("identity sum not divisible by 2^(n+1)")
    return q


def sig13(fr):
    """13 significant digits of fr > 0, rounded to nearest (half to even),
    as d.dddddddddddde-XX; returns (text, tie)."""
    a, b = fr.numerator, fr.denominator
    if a <= 0:
        raise ValueError("sig13 needs a positive value")

    def at_least(e):  # a/b >= 10^e
        return a * 10 ** (-e) >= b if e < 0 else a >= b * 10 ** e

    e = len(str(a)) - len(str(b))
    while not at_least(e):
        e -= 1
    while at_least(e + 1):
        e += 1
    shift = 12 - e
    if shift >= 0:
        den = b
        q, r = divmod(a * 10 ** shift, den)
    else:
        den = b * 10 ** (-shift)
        q, r = divmod(a, den)
    tie = 2 * r == den
    if 2 * r > den or (tie and q % 2 == 1):
        q += 1
    if q == 10 ** 13:
        q //= 10
        e += 1
    digits = str(q)
    return "%s.%se%s%02d" % (digits[0], digits[1:], "-" if e < 0 else "+", abs(e)), tie


def mechanism_hash(canon_mechs):
    lines = "".join("%d:%d:%d/%d\n" % m for m in canon_mechs)
    return hashlib.sha256(lines.encode("utf-8")).hexdigest()


def analyse(mechs, nbits):
    """Everything of (a) to (e) for one model; returns a dict."""
    canon = sorted(mechs, key=lambda m: (m[0], m[1]))
    den = product(b for _d, _o, _a, b in mechs)
    n1 = distribution_convolution(mechs, nbits)
    n2, hat = distribution_wht(mechs, nbits)
    half = 1 << nbits
    pred, depth = lookup_decoder(canon, nbits)
    out = {"canon": canon, "den": den, "dist": n1, "hat": hat,
           "methods_equal": sum(x == y for x, y in zip(n1, n2)), "size": len(n1),
           "sum_ok": sum(n1) == den, "all_positive": all(x > 0 for x in n1),
           "pred": pred, "depth": depth, "assigned": sum(x is not None for x in pred)}
    if out["assigned"] != half:
        return out
    lookup_num = sum(n1[s | ((1 - pred[s]) << nbits)] for s in range(half))
    ml_dec = [1 if n1[s] - n1[s | half] < 0 else 0 for s in range(half)]
    ml_num = sum(min(n1[s], n1[s | half]) for s in range(half))
    out.update({
        "lookup": Fraction(lookup_num, den), "ml": Fraction(ml_num, den),
        "ml_dec": ml_dec,
        "differ": [s for s in range(half) if ml_dec[s] != pred[s]],
        "ties": [s for s in range(half) if n1[s] == n1[s | half]],
        "worse": [s for s in range(half) if n1[s | (pred[s] << nbits)] < n1[s | ((1 - pred[s]) << nbits)]],
        "identity_lookup": by_identity(pred, hat, nbits) == lookup_num,
        "identity_ml": by_identity(ml_dec, hat, nbits) == ml_num,
    })
    return out


def no_duplicate_keys(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate key in JSON object")
    return dict(pairs)


def bad_constant(name):
    raise ValueError("JSON constant %s refused" % name)


def is_int(x):
    return type(x) is int


def read_certificate(path):
    """Returns (name, raw size, digest, doc or None, mechs or None, message)."""
    with open(path, "rb") as fh:
        raw = fh.read()
    name = os.path.basename(path)
    digest = hashlib.sha256(raw).hexdigest()
    if PINNED.get(name) != digest:
        return name, len(raw), digest, None, None, "SHA-256 not the pinned value for this file name"
    try:
        doc = json.loads(raw.decode("utf-8"), object_pairs_hook=no_duplicate_keys,
                         parse_constant=bad_constant)
        nbits = doc["num_detectors"]
        mlist = doc["mechanisms"]
        mechs = [(m["det"], m["obs"], m["p_num"], m["p_den"]) for m in mlist]
        good = (is_int(nbits) and 1 <= nbits <= 16 and doc["num_observables"] == 1
                and doc["num_mechanisms"] == len(mechs)
                and all(len(m) == 4 for m in mlist)
                and all(is_int(d) and is_int(o) and is_int(a) and is_int(b) and 0 <= d < (1 << nbits)
                        and o in (0, 1) and 0 < a < b for d, o, a, b in mechs))
        Fraction(int(doc["P_L_exact"]["num"]), int(doc["P_L_exact"]["den"]))
    except (ValueError, KeyError, TypeError, ZeroDivisionError, UnicodeDecodeError) as exc:
        return name, len(raw), digest, None, None, "refused: %s" % exc
    if not good:
        return name, len(raw), digest, None, None, "refused: the model is not of the expected form"
    return name, len(raw), digest, doc, mechs, ""


def report(path):
    """Prints the findings for one certificate; returns (all_ok, refused)."""
    name, nbytes, digest, doc, mechs, msg = read_certificate(path)
    print("%s, %d bytes" % (name, nbytes))
    if doc is None:
        print("  sha256 = %s: %s" % (digest, msg))
        return False, True
    print("  sha256 = %s: equal to the pinned value" % digest)
    nbits = doc["num_detectors"]
    half = 1 << nbits
    checks = []
    dens_dyadic = all(b & (b - 1) == 0 for _d, _o, _a, b in mechs)
    print("  model: %d detectors, 1 observable, %d mechanisms; p = %s as stated; every p_den a power of 2: %s"
          % (nbits, len(mechs), doc["model"]["p"], "yes" if dens_dyadic else "no"))
    canon = sorted(mechs, key=lambda m: (m[0], m[1]))
    distinct = len(set((d, o) for d, o, _a, _b in mechs)) == len(mechs)
    print("  file order is the canonical order (ascending by (det, obs)): %s; (det, obs) pairs distinct: %s"
          % ("yes" if canon == mechs else "no", "yes" if distinct else "no"))
    checks.append(distinct)
    h = mechanism_hash(canon)
    hash_ok = h == doc["mechanism_list_sha256"]
    print("  (g) mechanism list SHA-256 by mechanism_hash_spec = %s: %s the certificate's value"
          % (h, "equal to" if hash_ok else "NOT equal to"))
    checks.append(hash_ok)

    res = analyse(mechs, nbits)
    print("  (a), (b) P(s, o): convolution and Walsh-Hadamard equal on %d of %d values; sum 1: %s;"
          " every value > 0: %s" % (res["methods_equal"], res["size"], "yes" if res["sum_ok"] else "no",
                                    "yes" if res["all_positive"] else "no"))
    checks += [res["methods_equal"] == res["size"], res["sum_ok"], res["all_positive"]]
    print("  (c) lookup decoder: %d of %d syndromes assigned by the BFS" % (res["assigned"], half))
    checks.append(res["assigned"] == half)
    if res["assigned"] != half:
        return False, False
    depths = {}
    for s in range(half):
        depths[res["depth"][s]] = depths.get(res["depth"][s], 0) + 1
    print("      syndromes by BFS depth: %s" % ", ".join("%d: %d" % kv for kv in sorted(depths.items())))
    cert = Fraction(int(doc["P_L_exact"]["num"]), int(doc["P_L_exact"]["den"]))
    reduced = cert.numerator == int(doc["P_L_exact"]["num"]) and cert.denominator == int(doc["P_L_exact"]["den"])
    equal = res["lookup"] == cert
    text, tie = sig13(res["lookup"])
    print("  (1) lookup decoder's P_L = %s (13 significant digits)%s" % (text, "; ROUNDING TIE" if tie else ""))
    print("      equal to the certificate's P_L_exact: %s; P_L_exact given in lowest terms: %s"
          % ("yes" if equal else "NO", "yes" if reduced else "no"))
    checks.append(equal)
    ctext, _ = sig13(cert)
    shadow_ok = ctext == doc["P_L_exact"]["decimal_shadow"]
    print("      control (4): P_L_exact to 13 digits = %s; certificate's decimal_shadow %s: %s"
          % (ctext, doc["P_L_exact"]["decimal_shadow"], "equal" if shadow_ok else "NOT equal"))
    checks.append(shadow_ok)
    ml = res["ml"]
    mtext, mtie = sig13(ml)
    den_pow = ml.denominator.bit_length() - 1 if ml.denominator & (ml.denominator - 1) == 0 else None
    print("  (2) ML decoder's P_L = %s (13 significant digits)%s" % (mtext, "; ROUNDING TIE" if mtie else ""))
    print("      as a reduced fraction%s:" % (", denominator 2^%d" % den_pow if den_pow is not None else ""))
    print("      numerator   = %d" % ml.numerator)
    print("      denominator = %d" % ml.denominator)
    gap = res["lookup"] - ml
    print("      lookup P_L - ML P_L = %s; ML P_L <= lookup P_L: %s"
          % (sig13(gap)[0] if gap > 0 else str(gap), "yes" if ml <= res["lookup"] else "NO"))
    checks.append(ml <= res["lookup"])
    if gap > 0:
        print("      ML P_L / lookup P_L = %s" % sig13(ml / res["lookup"])[0])
    print("  (3) syndromes decided differently (D(s) != D_ML(s), D_ML(s) = [q(s) < 0]): %d of %d; ties"
          " (q(s) = 0): %d; syndromes where D(s) is strictly the less likely value: %d"
          % (len(res["differ"]), half, len(res["ties"]), len(res["worse"])))
    dist = res["dist"]
    for s in res["differ"]:
        p0 = Fraction(dist[s], res["den"])
        p1 = Fraction(dist[s | half], res["den"])
        bits = [k for k in range(nbits) if s >> k & 1]
        print("      s = %3d (detectors %s), BFS depth %d: D = %d, D_ML = %d; P(s,0) = %s, P(s,1) = %s"
              % (s, ",".join(map(str, bits)), res["depth"][s], res["pred"][s], res["ml_dec"][s],
                 sig13(p0)[0], sig13(p1)[0]))
    print("  (e) identity of Theorem 2.2 equal to the direct sum: lookup %s, ML %s"
          % ("yes" if res["identity_lookup"] else "NO", "yes" if res["identity_ml"] else "NO"))
    checks += [res["identity_lookup"], res["identity_ml"]]

    # control (1): brute force on the first 12 mechanisms
    sub = mechs[:12]
    brute = distribution_brute(sub, nbits)
    conv = distribution_convolution(sub, nbits)
    viaw, _ = distribution_wht(sub, nbits)
    c1 = brute == conv == viaw
    print("  control (1): first 12 mechanisms, all 4096 fault sets summed: equal to (a) and (b) on %d values: %s"
          % (len(brute), "yes" if c1 else "NO"))
    checks.append(c1)
    # control (3): tampering in memory
    t_num = Fraction(int(doc["P_L_exact"]["num"]) + 1, int(doc["P_L_exact"]["den"]))
    t1 = res["lookup"] != t_num
    bumped = [list(m) for m in canon]
    bumped[0][2] += 1
    t2 = mechanism_hash([tuple(m) for m in bumped]) != doc["mechanism_list_sha256"]
    print("  control (3): P_L_exact numerator + 1 rejected: %s; first p_num + 1 changes the hash: %s"
          % ("yes" if t1 else "NO", "yes" if t2 else "NO"))
    checks += [t1, t2]
    ok = all(checks)
    print("  checks passed: %d of %d" % (sum(map(bool, checks)), len(checks)))
    return ok, False


def hand_controls():
    """Control (2): the two models worked by hand in the docstring."""
    results = []
    h1 = analyse([(1, 0, 1, 10), (1, 1, 1, 5)], 1)
    results.append(("H1", [Fraction(x, h1["den"]) for x in h1["dist"]]
                    == [Fraction(18, 25), Fraction(2, 25), Fraction(1, 50), Fraction(9, 50)]
                    and h1["pred"] == [0, 0] and h1["lookup"] == Fraction(1, 5)
                    and h1["ml"] == Fraction(1, 10) and len(h1["differ"]) == 1 and len(h1["ties"]) == 0
                    and h1["identity_lookup"] and h1["identity_ml"]))
    h2 = analyse([(1, 0, 1, 4), (1, 1, 1, 4)], 1)
    results.append(("H2", [Fraction(x, h2["den"]) for x in h2["dist"]]
                    == [Fraction(9, 16), Fraction(3, 16), Fraction(1, 16), Fraction(3, 16)]
                    and h2["pred"] == [0, 0] and h2["lookup"] == Fraction(1, 4)
                    and h2["ml"] == Fraction(1, 4) and len(h2["differ"]) == 0 and len(h2["ties"]) == 1
                    and h2["identity_lookup"] and h2["identity_ml"]))
    return results


def main():
    start = time.monotonic_ns()
    if not sys.flags.isolated:
        print("refused: run as python3 -I ml_d3_b.py", file=sys.stderr)
        return 3
    print("Python " + sys.version.split()[0], file=sys.stderr)
    here = os.path.dirname(os.path.abspath(__file__))
    paths = sys.argv[1:] or [os.path.join(here, os.pardir, "input", f) for f in DEFAULT_ORDER]
    print("ml_d3_b.py: program B, exact P(s, o), lookup and maximum-likelihood P_L for the d = 3 certificates")
    all_ok = True
    refused = False
    for path in paths:
        ok, ref = report(path)
        all_ok &= ok
        refused |= ref
    hand = hand_controls()
    print("control (2), models worked by hand: %s"
          % ", ".join("%s %s" % (name, "as computed by hand" if ok else "NOT as computed by hand")
                      for name, ok in hand))
    all_ok &= all(ok for _name, ok in hand)
    ns = time.monotonic_ns() - start
    print("elapsed: %d.%03d s" % (ns // 10 ** 9, ns // 10 ** 6 % 1000), file=sys.stderr)
    if refused:
        print("REFUSED: an input was refused")
        return 3
    if not all_ok:
        print("FAIL: a check did not pass")
        return 1
    print("PASS: every check passed for every certificate")
    return 0


if __name__ == "__main__":
    sys.exit(main())
