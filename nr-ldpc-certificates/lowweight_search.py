#!/usr/bin/env python3
"""Exhaustive search for all codewords of weight <= wmax in the 4-layer 5G NR LDPC codes of base
graph 1, set index 1 (3GPP TS 38.212 Table 5.3.2-2): the code C(E[4],Z) on 26 blocks ("core4"), or
its left puncturing C'(E[4],Z) with blocks 1 and 2 deleted ("punct4"). The unpunctured 6-layer code
C(E[6],Z) on 28 blocks ("core6") is also supported. Standard library only.

Notation as in arXiv:2607.04716: blocks numbered from 1, block j is a polynomial c_j(x) in
F2[x]/(x^Z + 1), and check i reads  sum_j x^(E_ij mod Z) c_j(x) = 0. With --conv std the standard's
matrix convention is used instead (exponents negated); the two codes differ by a fixed permutation
of the positions inside each block, so all counts must agree.

THE PUNCTURED CODE. Write a_i, b_i for the exponents of blocks 1 and 2 in row i, and
rho_i = sum over blocks j >= 3 of x^(E_ij) c_j. Block 2 has no entry in row 2, and x^e is a unit, so
    row 2 gives   c_1 = x^(-a_2) rho_2,
    row 1 gives   c_2 = x^(-b_1) (rho_1 + x^(a_1 - a_2) rho_2),
and rows 3 and 4 become two checks on the transmitted blocks alone (i = 3, 4):
    x^(b_i - b_1) rho_1 + (x^(a_i - a_2) + x^(b_i - b_1 + a_1 - a_2)) rho_2 + rho_i = 0.
A transmitted word is in C' exactly when these two derived rows vanish. The program does not rely on
this algebra alone: it checks that the derived map kills every column of blocks 1 and 2 and has
rank 2Z (which, with the rank of the full matrix, forces kernel = C'), and it completes every word
it records to a full codeword and tests it against the original four rows.

THE SEARCH. The simultaneous cyclic shift of all blocks maps codewords to codewords. For each
"anchor" block j, in increasing order, bit x^0 of block j is put in the support, all lower blocks
are forbidden, and every codeword of weight <= wmax containing that bit and no bit of a lower block
is listed exactly once. Every nonzero codeword has a shift of this form for its lowest block, so an
empty list proves that there is no nonzero codeword of weight <= wmax. The number of codewords of
weight w with lowest block j is Z times the sum of 1/m over the listed words, m being the number
of bits of the word in block j.

At a node the support has s bits, r = wmax - s bits may still be added, sigma is the set of
unsatisfied checks and u its size. Any completion B (a set of at most r free bits whose columns sum
to sigma) must contain, for every check of sigma, a bit whose column contains that check. Hence:
  (a) for any one check c of sigma, B contains a free bit of c;
  (b) summing over sigma: the overlaps |column(x) & sigma|, x in B, add up to at least u, so B
      contains a free bit with overlap >= ceil(u / r), and the r largest overlaps among all free
      bits must add up to at least u (otherwise the node is closed);
  (c) u <= r * (largest column weight), and the same per block row of checks.
The node branches on the smaller of the two candidate sets given by (a) and (b). Branch k adds the
k-th candidate and forbids candidates 1..k-1 inside the branch, so the completions are split
without repetition and none is lost. When sigma is empty the support is a codeword: it is recorded,
and the search continues over every free bit so that codewords containing it are also listed.
Overlap counts for all bits are kept as bit-sliced counters in Python integers.

Usage:
  python3 lowweight_search.py <table> <core4|punct4|core6> <Z> <wmax> [--conv poly|std] [--anchors a:b]
          [--out file] [--expect w:n,w:n,...] [--dp] [--selfcheck n] [--quiet]
  --expect  exits 1 unless the exact numbers of codewords of the given weights are as stated
            (weights <= wmax that are not listed are not tested)
  --dp      also counts codewords by weight with an independent dynamic programme over all
            syndromes (only when there are at most 12 checks); must agree with the search
"""
import hashlib
import sys
import time
from fractions import Fraction

TABLE_SHA256 = "188e5c37425d31eb88bf6bec71d3207a8ed43a662ccac96df0fc14b41239bdd2"


def load_table(path):
    raw = open(path, "rb").read()
    lines = raw.decode("ascii").split("\n")
    nr, nc = (int(x) for x in lines[0].split())
    tab = [[int(x) for x in lines[1 + i].split()] for i in range(nr)]
    assert nr >= 4 and nc >= 26 and all(len(r) == nc for r in tab)
    return tab, hashlib.sha256(raw).hexdigest()


def gf2_rank(vectors):
    basis = {}
    for v in vectors:
        while v:
            h = v.bit_length() - 1
            b = basis.get(h)
            if b is None:
                basis[h] = v
                break
            v ^= b
    return len(basis)


def rot(v, e, Z):
    """multiply the polynomial v (bit t = coefficient of x^t) by x^e modulo x^Z + 1"""
    e %= Z
    if e == 0:
        return v
    return ((v << e) | (v >> (Z - e))) & ((1 << Z) - 1)


class Code:
    """columns of the parity-check matrix as integers (bit index = check index)"""

    def __init__(self, tab, kind, Z, conv):
        self.Z, self.kind, self.conv = Z, kind, conv
        if kind not in ("core4", "punct4", "core6"):
            raise ValueError(kind)
        fr, fc = (6, 28) if kind == "core6" else (4, 26)      # rows and blocks of the unpunctured code
        self.fr, self.fc = fr, fc
        sgn = 1 if conv == "poly" else -1
        E = [[(sgn * v) % Z if v >= 0 else None for v in row[:fc]] for row in tab[:fr]]
        self.E = E
        assert all(E[i][0] is not None for i in range(4)), "block 1 must have an entry in rows 1..4"
        assert E[0][1] is not None and E[1][1] is None and E[2][1] is not None and E[3][1] is not None, \
            "block 2 must have entries in rows 1, 3, 4 and none in row 2"
        # columns of the unpunctured matrix: bit (j, t) -> one polynomial per row, packed as one integer
        full = []
        for j in range(fc):
            for t in range(Z):
                m = 0
                for i in range(fr):
                    if E[i][j] is not None:
                        m |= 1 << (i * Z + (t + E[i][j]) % Z)
                full.append(m)
        self.full = full
        if kind == "punct4":
            self.first_block = 3              # label of the first block of the code (from 1)
            self.nblocks, self.nrows = 24, 2
            self.G = [self.derived(m) for m in full[2 * Z:]]
        else:
            self.first_block = 1
            self.nblocks, self.nrows = fc, fr
            self.G = full
        self.nbits = self.nblocks * Z
        self.nchk = self.nrows * Z

    def derived(self, m):
        """the two derived rows applied to a 4-row syndrome m"""
        Z, E = self.Z, self.E
        mask = (1 << Z) - 1
        s = [(m >> (i * Z)) & mask for i in range(4)]
        a = [E[i][0] for i in range(4)]
        b = [E[i][1] for i in range(4)]
        out = 0
        for k, i in enumerate((2, 3)):
            d = (rot(s[0], b[i] - b[0], Z) ^ rot(s[1], a[i] - a[1], Z)
                 ^ rot(s[1], b[i] - b[0] + a[0] - a[1], Z) ^ s[i])
            out |= d << (k * Z)
        return out

    def complete(self, bits):
        """bits: positions of a word of this code. Returns the full 26-block word as a set of
        positions j*Z + t (blocks from 0), with blocks 1 and 2 solved for when the code is C'."""
        Z, E = self.Z, self.E
        if self.kind != "punct4":
            return set(bits)
        word = set(x + 2 * Z for x in bits)
        mask = (1 << Z) - 1
        syn = 0
        for x in word:
            syn ^= self.full[x]
        s = [(syn >> (i * Z)) & mask for i in range(4)]
        c1 = rot(s[1], -E[1][0], Z)
        c2 = rot(s[0] ^ rot(c1, E[0][0], Z), -E[0][1], Z)
        for t in range(Z):
            if (c1 >> t) & 1:
                word.add(t)
            if (c2 >> t) & 1:
                word.add(Z + t)
        return word

    def full_syndrome(self, word):
        syn = 0
        for x in word:
            syn ^= self.full[x]
        return syn

    def self_test(self):
        """facts that make the derived rows a parity-check matrix of C'"""
        Z = self.Z
        rows = [0] * (self.fr * Z)
        for x, m in enumerate(self.full):
            while m:
                low = m & -m
                rows[low.bit_length() - 1] |= 1 << x
                m ^= low
        rk_full = gf2_rank(rows)
        rk_p = gf2_rank(self.full[:2 * Z])
        out = {"rank_H": rk_full, "rank_punctured_columns": rk_p}
        if self.kind == "punct4":
            kills = all(self.derived(m) == 0 for m in self.full[:2 * Z])
            rk_d = gf2_rank(list(self.G))
            out["derived_rows_kill_blocks_1_2"] = kills
            out["rank_derived"] = rk_d
            # C' is inside the kernel of the derived rows (they kill blocks 1, 2), and
            # dim C' = dim C = 26Z - rank H (blocks 1, 2 independent), dim kernel = 24Z - rank_derived
            out["kernel_is_Cprime"] = kills and rk_p == 2 * Z and (24 * Z - rk_d) == (26 * Z - rk_full)
        return out


class Search:
    def __init__(self, code, wmax, selfcheck=0, out=None, quiet=False):
        self.code, self.wmax = code, wmax
        G = code.G
        self.G = G
        self.Z, self.nbits, self.nchk = code.Z, code.nbits, code.nchk
        self.chk = []
        B = [0] * self.nchk
        for x, g in enumerate(G):
            lst = []
            m = g
            while m:
                low = m & -m
                c = low.bit_length() - 1
                lst.append((c, low))
                B[c] |= 1 << x
                m ^= low
            self.chk.append(lst)
        self.B = B
        self.maxw = max(len(l) for l in self.chk)
        assert self.maxw <= 7, "three counter planes hold overlaps up to 7"
        self.colmap = {}
        for x, g in enumerate(G):
            self.colmap.setdefault(g, []).append(x)
        Z = self.Z
        self.rowcaps = []
        for i in range(code.nrows):
            mask = ((1 << Z) - 1) << (i * Z)
            cap = max((g & mask).bit_count() for g in G)
            self.rowcaps.append((mask, cap))
        self.BIT = [1 << x for x in range(self.nbits)]
        self.sup = [0] * (wmax + 2)
        self.nodes = 0
        self.closed = {"cap": 0, "row": 0, "noT": 0, "cover": 0, "dead": 0}
        self.records = []           # (anchor block index, tuple of bits)
        self.selfcheck = selfcheck
        self.anchor_block = None
        self.out = out
        self.quiet = quiet

    # -- bookkeeping -------------------------------------------------------------------------
    def record(self, depth):
        bits = tuple(sorted(self.sup[:depth]))
        s = 0
        for x in bits:
            s ^= self.G[x]
        assert s == 0 and len(set(bits)) == depth, "internal error: recorded support is not a codeword"
        full = self.code.complete(bits)
        assert self.code.full_syndrome(full) == 0, "internal error: completion fails the original checks"
        self.records.append((self.anchor_block, bits, len(full) - len(bits)))

    def planes_from_scratch(self, sig):
        p0 = p1 = p2 = 0
        B = self.B
        m = sig
        while m:
            low = m & -m
            b = B[low.bit_length() - 1]
            m ^= low
            c1 = p0 & b
            p0 ^= b
            c2 = p1 & c1
            p1 ^= c1
            p2 ^= c2
        return p0, p1, p2

    # -- the recursion -----------------------------------------------------------------------
    def visit(self, sig, p0, p1, p2, F, r, depth):
        self.nodes += 1
        if self.selfcheck and self.nodes % self.selfcheck == 0:
            assert (p0, p1, p2) == self.planes_from_scratch(sig), "internal error: counters out of step"
        G, B, chk, BIT, sup = self.G, self.B, self.chk, self.BIT, self.sup
        if sig == 0:
            self.record(depth)
            if r == 0:
                return
            cand = F                                  # look for codewords containing this one
        else:
            if r == 0:
                return
            if r == 1:
                for x in self.colmap.get(sig, ()):
                    if F & BIT[x]:
                        sup[depth] = x
                        self.nodes += 1
                        self.record(depth + 1)
                return
            u = sig.bit_count()
            t = (u + r - 1) // r
            if t > self.maxw:
                self.closed["cap"] += 1
                return
            for (mask, cap) in self.rowcaps:
                if (sig & mask).bit_count() > cap * r:
                    self.closed["row"] += 1
                    return
            cand = None
            if t >= 2:
                # T = free bits whose column meets sigma in at least t checks
                if t == 2:
                    T = (p1 | p2) & F
                elif t == 3:
                    T = (p2 | (p1 & p0)) & F
                elif t == 4:
                    T = p2 & F
                elif t == 5:
                    T = p2 & (p1 | p0) & F
                elif t == 6:
                    T = p2 & p1 & F
                else:
                    T = p2 & p1 & p0 & F
                if not T:
                    self.closed["noT"] += 1
                    return
                # the r largest overlaps among free bits must add up to at least u
                need, k = u, r
                f2 = p2 & F
                for g in (7, 6, 5, 4):
                    if not f2:
                        break
                    if g == 7:
                        h = (f2 & p1 & p0).bit_count()
                    elif g == 6:
                        h = (f2 & p1 & ~p0).bit_count()
                    elif g == 5:
                        h = (f2 & ~p1 & p0).bit_count()
                    else:
                        h = (f2 & ~p1 & ~p0).bit_count()
                    if h:
                        take = h if h < k else k
                        need -= take * g
                        k -= take
                        if need <= 0 or k == 0:
                            break
                if need > 0 and k > 0:
                    f1 = F & ~p2
                    for g in (3, 2, 1):
                        if g == 3:
                            h = (f1 & p1 & p0).bit_count()
                        elif g == 2:
                            h = (f1 & p1 & ~p0).bit_count()
                        else:
                            h = (f1 & ~p1 & p0).bit_count()
                        if h:
                            take = h if h < k else k
                            need -= take * g
                            k -= take
                            if need <= 0 or k == 0:
                                break
                if need > 0:
                    self.closed["cover"] += 1
                    return
                cand = T
                nc = T.bit_count()
            if cand is None or nc > 8:
                # candidate set (a): free bits of the unsatisfied check with the fewest free bits
                best, bn = None, 1 << 30
                m = sig
                while m:
                    low = m & -m
                    m ^= low
                    fb = B[low.bit_length() - 1] & F
                    n = fb.bit_count()
                    if n < bn:
                        bn, best = n, fb
                        if n == 0:
                            break
                if bn == 0:
                    self.closed["dead"] += 1
                    return
                if cand is None or bn < nc:
                    cand = best
        r1 = r - 1
        d1 = depth + 1
        while cand:
            low = cand & -cand
            cand ^= low
            x = low.bit_length() - 1
            F ^= low                       # x leaves the free set for this branch and all later ones
            sup[depth] = x
            sig2 = sig ^ G[x]
            if r1 <= 1 and sig2:
                if r1 == 1:
                    for y in self.colmap.get(sig2, ()):
                        if F & BIT[y]:
                            sup[d1] = y
                            self.nodes += 1
                            self.record(d1 + 1)
                continue
            q0, q1, q2 = p0, p1, p2
            for (c, bitc) in chk[x]:
                b = B[c]
                if sig & bitc:             # check c becomes satisfied: subtract its bits
                    nb = b & ~q0
                    q0 ^= b
                    b = nb & ~q1
                    q1 ^= nb
                    q2 ^= b
                else:                      # check c becomes unsatisfied: add its bits
                    ca = q0 & b
                    q0 ^= b
                    cb = q1 & ca
                    q1 ^= ca
                    q2 ^= cb
            self.visit(sig2, q0, q1, q2, F, r1, d1)

    def run(self, a_lo=0, a_hi=None):
        Z = self.Z
        nb = self.code.nblocks
        if a_hi is None:
            a_hi = nb - 1
        t0 = time.process_time()
        for jb in range(a_lo, a_hi + 1):
            self.anchor_block = jb
            n0 = self.nodes
            F = ((1 << self.nbits) - 1) >> (jb * Z) << (jb * Z)
            x0 = jb * Z
            F ^= self.BIT[x0]
            self.sup[0] = x0
            sig = self.G[x0]
            p0, p1, p2 = self.planes_from_scratch(sig)
            self.visit(sig, p0, p1, p2, F, self.wmax - 1, 1)
            if not self.quiet:
                print("  anchor block %d: %d nodes, %d words so far, cpu %.1f s" % (
                    jb + self.code.first_block, self.nodes - n0, len(self.records), time.process_time() - t0), flush=True)
        return time.process_time() - t0

    def counts(self):
        Z = self.Z
        tot = {}
        reps = {}
        for (jb, bits, extra) in self.records:
            w = len(bits)
            m = sum(1 for x in bits if x // Z == jb)
            tot[w] = tot.get(w, Fraction(0)) + Fraction(Z, m)
            reps[w] = reps.get(w, 0) + 1
        out = {}
        for w, v in tot.items():
            assert v.denominator == 1, "internal error: non-integer count"
            out[w] = int(v)
        return out, reps


def dp_counts(G, nchk, wmax):
    """number of sets of exactly w columns with zero sum, w = 0..wmax, by dynamic programming over
    all 2^nchk syndromes; independent of the search"""
    size = 1 << nchk
    cnt = [[0] * size for _ in range(wmax + 1)]
    cnt[0][0] = 1
    for g in G:
        for w in range(wmax, 0, -1):
            lo, hi = cnt[w - 1], cnt[w]
            if g == 0:
                for s in range(size):
                    hi[s] += lo[s]
            else:
                # hi[s] += lo[s ^ g], in place: pairs (s, s ^ g) are disjoint
                for s in range(size):
                    v = lo[s ^ g]
                    if v:
                        hi[s] += v
    return [cnt[w][0] for w in range(wmax + 1)]


def fmt_word(code, bits):
    Z = code.Z
    by = {}
    for x in sorted(bits):
        by.setdefault(x // Z + code.first_block, []).append(x % Z)
    return " ".join("%d:%s" % (j, ",".join(str(t) for t in ts)) for j, ts in sorted(by.items()))


def main(argv):
    if len(argv) < 5:
        print(__doc__)
        return 2
    path, kind, Z, wmax = argv[1], argv[2], int(argv[3]), int(argv[4])
    opts = argv[5:]

    def opt(name, default=None):
        return opts[opts.index(name) + 1] if name in opts else default
    conv = opt("--conv", "poly")
    quiet = "--quiet" in opts
    selfcheck = int(opt("--selfcheck", "0"))
    outp = opt("--out")
    expect = {}
    if opt("--expect"):
        for item in opt("--expect").split(","):
            w, n = item.split(":")
            expect[int(w)] = int(n)
    tab, digest = load_table(path)
    code = Code(tab, kind, Z, conv)
    name = {"core4": "C(E[4],%d)", "punct4": "C'(E[4],%d)", "core6": "C(E[6],%d)"}[kind] % Z
    print("claim: complete list of the codewords of weight <= %d of %s" % (wmax, name))
    print("this script sha256 %s" % hashlib.sha256(open(argv[0], "rb").read()).hexdigest())
    print("table sha256 %s (%s) ; convention %s" % (digest, "as expected" if digest == TABLE_SHA256 else "NOT THE EXPECTED TABLE", conv))
    ok = digest == TABLE_SHA256
    st = code.self_test()
    print("length %d, %d checks ; rank of the unpunctured %d-row matrix %d (of %d rows) ; rank of the 2Z columns of blocks 1, 2: %d (of %d)" % (
        code.nbits, code.nchk, code.fr, st["rank_H"], code.fr * Z, st["rank_punctured_columns"], 2 * Z))
    if kind == "punct4":
        print("derived rows: zero on every column of blocks 1, 2: %s ; rank %d (of %d) ; kernel of the derived rows = C': %s" % (
            st["derived_rows_kill_blocks_1_2"], st["rank_derived"], 2 * Z, st["kernel_is_Cprime"]))
        ok = ok and st["kernel_is_Cprime"]
    srch = Search(code, wmax, selfcheck=selfcheck, out=outp, quiet=quiet)
    print("largest column weight %d ; per block row of checks at most %s ones per column" % (srch.maxw, [c for _, c in srch.rowcaps]))
    a_lo, a_hi = 0, code.nblocks - 1
    if opt("--anchors"):
        a_lo, a_hi = (int(v) for v in opt("--anchors").split(":"))
        a_lo -= code.first_block
        a_hi -= code.first_block
    cpu = srch.run(a_lo, a_hi)
    counts, reps = srch.counts()
    partial = (a_lo, a_hi) != (0, code.nblocks - 1)
    print("search: %d nodes ; closed by cap %d, row %d, no candidate %d, cover %d, dead check %d ; cpu %.1f s" % (
        srch.nodes, srch.closed["cap"], srch.closed["row"], srch.closed["noT"], srch.closed["cover"], srch.closed["dead"], cpu))
    print("every listed word was re-summed, completed to a full word of the unpunctured code where needed, and tested against its original rows")
    for w in range(1, wmax + 1):
        print("  weight %2d: %d codewords%s (%d anchored words listed)" % (
            w, counts.get(w, 0), " with lowest block among the anchors used" if partial else "", reps.get(w, 0)))
    if not partial:
        dmin = min(counts) if counts else None
        if dmin is None:
            print("RESULT: no nonzero codeword of weight <= %d in %s, so its minimum distance is at least %d" % (wmax, name, wmax + 1))
        else:
            print("RESULT: minimum distance of %s is exactly %d (%d codewords of that weight)" % (name, dmin, counts[dmin]))
    for w, n in sorted(expect.items()):
        good = counts.get(w, 0) == n
        print("expected %d codewords of weight %d: %s" % (n, w, "agrees" if good else "DISAGREES"))
        ok = ok and good
    if "--dp" in opts:
        if code.nchk > 12:
            print("--dp skipped: more than 12 checks")
        else:
            dp = dp_counts(code.G, code.nchk, wmax)
            agree = all(dp[w] == counts.get(w, 0) for w in range(1, wmax + 1))
            print("independent count by dynamic programming, weights 1..%d: %s : %s" % (wmax, dp[1:], "agrees" if agree else "DISAGREES"))
            ok = ok and agree
    if outp:
        with open(outp, "w") as f:
            f.write("# %s, weight <= %d, convention %s; block:exponents with blocks from 1; anchor block, weight, bits in blocks 1-2 of the full word\n" % (name, wmax, conv))
            for (jb, bits, extra) in srch.records:
                f.write("%d %d %d  %s\n" % (jb + code.first_block, len(bits), extra, fmt_word(code, bits)))
        print("wrote %d listed words to %s" % (len(srch.records), outp))
    print("exit status %d" % (0 if ok else 1))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
