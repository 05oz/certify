#!/usr/bin/env python3
"""From the complete list of codewords of weight <= W of the punctured 4-layer code C'(E[4],Z),
list every codeword of weight <= W of C'(E[4],2Z). Standard library only.

WHY THIS IS COMPLETE. Reduction modulo x^Z + 1 ("folding": positions t and t + Z of every block
are added) maps C'(E[4],2Z) into C'(E[4],Z) (the note, section 3; check_facts.py). Let v be a codeword of
weight <= W at size 2Z and u its fold.
  * If u = 0, every block of v has two equal halves and v is the double of a codeword of weight
    wt(v)/2 at size Z.
  * Otherwise u is a nonzero codeword at size Z with wt(u) = wt(v) - 2p, where p is the number of
    positions t at which v has both t and t + Z. Then v consists of one of the two positions
    (t or t + Z) for each bit of u, and of p full pairs at positions outside the support of u.
So every codeword at 2Z is found by going through the list at Z, all 2^wt(u) choices of positions,
and all sets of p <= (W - wt(u))/2 full pairs. This script handles p = 0 and p = 1 and stops with
an error if the input would need p >= 2. Shifting by Z at size 2Z swaps t and t + Z, so the bit of
u at exponent 0 of its lowest block (every listed word has one) is kept at exponent 0.

Membership in C'(E[4],2Z) is tested from the definition, not from the derived rows used by
lowweight_search.py: a set of transmitted positions is a word of C' exactly when the sum of its
columns of the 4-row matrix lies in the span of the columns of blocks 1 and 2. Each column is
replaced by its remainder modulo an echelon basis of that span; the word is in C' exactly when
the remainders sum to zero.

Input: the file written by  lowweight_search.py <table> punct4 Z W --out <file>  (paper notation).
Usage: python3 lift_check.py <table> <file> <Z> <W> [--expect-none]
"""
import hashlib
import sys
import time

TABLE_SHA256 = "188e5c37425d31eb88bf6bec71d3207a8ed43a662ccac96df0fc14b41239bdd2"


def load_table(path):
    raw = open(path, "rb").read()
    lines = raw.decode("ascii").split("\n")
    nr, nc = (int(x) for x in lines[0].split())
    tab = [[int(x) for x in lines[1 + i].split()] for i in range(nr)]
    return tab, hashlib.sha256(raw).hexdigest()


class Punctured:
    def __init__(self, tab, Z):
        self.Z = Z
        self.E = [[v % Z if v >= 0 else None for v in row[:26]] for row in tab[:4]]
        self.basis = {}
        for j in (0, 1):
            for t in range(Z):
                v = self.col(j, t)
                while v:
                    h = v.bit_length() - 1
                    b = self.basis.get(h)
                    if b is None:
                        self.basis[h] = v
                        break
                    v ^= b
        self.pivots = sorted(self.basis, reverse=True)
        self.rank = len(self.basis)
        self.cache = {}

    def col(self, j, t):
        """column of bit x^t of block j (from 0) in the 4-row matrix"""
        Z = self.Z
        m = 0
        for i in range(4):
            e = self.E[i][j]
            if e is not None:
                m |= 1 << (i * Z + (t + e) % Z)
        return m

    def g(self, j, t):
        """remainder of the column modulo the span of the columns of blocks 1 and 2"""
        key = (j, t)
        v = self.cache.get(key)
        if v is None:
            v = self.col(j, t)
            for p in self.pivots:
                if (v >> p) & 1:
                    v ^= self.basis[p]
            self.cache[key] = v
        return v


def read_words(path, W):
    words = []
    for ln in open(path):
        if ln.startswith("#") or not ln.strip():
            continue
        f = ln.split()
        anchor, w = int(f[0]), int(f[1])
        bits = []
        for item in f[3:]:
            j, ts = item.split(":")
            for t in ts.split(","):
                bits.append((int(j), int(t)))
        assert len(bits) == w
        if w <= W:
            words.append((anchor, bits))
    return words


def canonical(bits, Z2):
    """smallest shift-image among those with a bit of the lowest block at exponent 0"""
    lowest = min(j for j, t in bits)
    best = None
    for (j, t) in bits:
        if j != lowest:
            continue
        img = tuple(sorted((jj, (tt - t) % Z2) for jj, tt in bits))
        if best is None or img < best:
            best = img
    return best


def main(argv):
    if len(argv) < 5:
        print(__doc__)
        return 2
    t0 = time.process_time()
    tab, digest = load_table(argv[1])
    Z, W = int(argv[3]), int(argv[4])
    Z2 = 2 * Z
    words = read_words(argv[2], W)
    print("claim: complete list of the codewords of weight <= %d of C'(E[4],%d), from the list at size %d" % (W, Z2, Z))
    print("table sha256 %s (%s)" % (digest, "as expected" if digest == TABLE_SHA256 else "NOT THE EXPECTED TABLE"))
    print("input %s: sha256 %s ; %d listed words of weight <= %d" % (
        argv[2], hashlib.sha256(open(argv[2], "rb").read()).hexdigest(), len(words), W))
    ok = digest == TABLE_SHA256
    lo, hi = Punctured(tab, Z), Punctured(tab, Z2)
    print("rank of the columns of blocks 1, 2: %d of %d at size %d ; %d of %d at size %d" % (lo.rank, 2 * Z, Z, hi.rank, 2 * Z2, Z2))
    ok = ok and lo.rank == 2 * Z and hi.rank == 2 * Z2
    wmin = min((len(b) for _, b in words), default=None)
    by_w = {}
    for _, b in words:
        by_w[len(b)] = by_w.get(len(b), 0) + 1
    print("listed words by weight: %s" % dict(sorted(by_w.items())))
    # every input word must be a codeword at size Z with a bit at exponent 0 of its lowest block
    for anchor, bits in words:
        s = 0
        for (j, t) in bits:
            s ^= lo.g(j - 1, t)
        assert s == 0, "an input word is not a codeword at size %d" % Z
        assert min(j for j, t in bits) == anchor and (anchor, 0) in bits and all(j >= 3 for j, t in bits)
    if wmin is not None and (W - wmin) // 2 >= 2:
        print("ERROR: this input would need two or more full pairs; not handled")
        return 2
    # full pairs at size 2Z: remainder of (t) + (t + Z), for p = 1
    pair_index = None
    if wmin is not None and (W - wmin) // 2 >= 1:
        pair_index = {}
        for j in range(2, 26):
            for t in range(Z):
                pair_index.setdefault(hi.g(j, t) ^ hi.g(j, t + Z), []).append((j + 1, t))
    found = {}
    tested = 0
    for anchor, bits in words:
        w0 = len(bits)
        rest = [b for b in bits if b != (anchor, 0)]
        base = hi.g(anchor - 1, 0)
        delta = []
        for (j, t) in rest:
            a, b = hi.g(j - 1, t), hi.g(j - 1, t + Z)
            base ^= a
            delta.append(a ^ b)
        p_max = (W - w0) // 2
        sig, gray = base, 0
        for n in range(1 << len(rest)):
            if n:
                k = (n & -n).bit_length() - 1
                gray ^= 1 << k
                sig ^= delta[k]
            tested += 1
            lift = [(anchor, 0)] + [(j, t + (Z if (gray >> k) & 1 else 0)) for k, (j, t) in enumerate(rest)]
            if sig == 0:
                found[canonical(lift, Z2)] = len(lift)
            elif p_max >= 1:
                for (j, t) in pair_index.get(sig, ()):
                    if (j, t) in bits:
                        continue
                    v = lift + [(j, t), (j, t + Z)]
                    found[canonical(v, Z2)] = len(v)
    # doubles of codewords of weight <= W/2
    for anchor, bits in words:
        if 2 * len(bits) <= W:
            v = [(j, t) for (j, t) in bits] + [(j, t + Z) for (j, t) in bits]
            found[canonical(v, Z2)] = len(v)
    # re-check every found word from scratch
    for v in found:
        s = 0
        for (j, t) in v:
            s ^= hi.g(j - 1, t)
        assert s == 0 and len(set(v)) == len(v)
    print("choices of positions tested: %d ; cpu %.1f s" % (tested, time.process_time() - t0))
    tally = {}
    for v, w in found.items():
        tally[w] = tally.get(w, 0) + 1
    if not found:
        print("RESULT: no codeword of weight <= %d in C'(E[4],%d) (given that the input list at size %d is complete)" % (W, Z2, Z))
    else:
        print("RESULT: codewords of weight <= %d in C'(E[4],%d), up to cyclic shift, by weight: %s" % (W, Z2, dict(sorted(tally.items()))))
        for v in sorted(found, key=lambda x: (len(x), x))[:40]:
            by = {}
            for (j, t) in v:
                by.setdefault(j, []).append(t)
            print("   weight %d: %s" % (len(v), " ".join("%d:%s" % (j, ",".join(str(t) for t in ts)) for j, ts in sorted(by.items()))))
    if "--expect-none" in argv and found:
        ok = False
    print("exit status %d" % (0 if ok else 1))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
