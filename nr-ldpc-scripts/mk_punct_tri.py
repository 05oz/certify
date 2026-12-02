#!/usr/bin/env python3
"""Parity-check matrix of the punctured 4-layer code C'(E[4],Z), written for qcdfs.c, and its check.
Standard library only. It shares no code with lowweight_search.py: the two derived rows are
obtained here by elimination over Laurent polynomials, there from a closed formula.

NOTATION (arXiv:2607.04716). R_Z = F2[x]/(x^Z + 1). E[4] = rows 1-4, columns 1-26 of the table.
C(E[4],Z) is the set of (c_1, ..., c_26), c_j in R_Z, with sum_j x^(E_ij mod Z) c_j = 0 for
i = 1..4 (entry -1: no term). C'(E[4],Z) is C(E[4],Z) with blocks 1 and 2 deleted.

WRITE. Elimination over Laurent polynomials in x with monomial pivots, which are units in every R_Z:
row 2 has a monomial in block 1 (and nothing in block 2); it is added, times a monomial, to every
other row with a term in block 1. Then row 1 has a monomial in block 2; it is added, times a
polynomial, to rows 3 and 4. The new rows 3 and 4 have nothing in blocks 1 and 2. They are written
as a qcdfs matrix file: "2 24", then one line "r b v" per monomial (r = 0, 1 for rows 3, 4;
b = 0..23 for blocks 3..26; v an integer exponent). qcdfs reduces v mod Z and cancels equal pairs.
Use it with qcdfs option "-d -1": check (r,k) then contains bit (b, (k - v) mod Z), so bit (b, t)
is the coefficient of x^t in block b + 3, the paper's convention.

CHECK, for every Z given. H is the 4Z x 26Z matrix of C(E[4],Z); H' is the 2Z x 24Z matrix read
back from the written file exactly as qcdfs -d -1 reads it.
  (1) rank H = 4Z.
  (2) the 2Z columns of blocks 1, 2 of H have rank 2Z, so deleting blocks 1, 2 is one-to-one on
      C(E[4],Z) and dim C' = 26Z - rank H.
  (3) every row of H', extended by zeros on blocks 1, 2, lies in the row space of H; so every word
      of C' satisfies H'.
  (4) rank H' = 2Z, so dim ker H' = 24Z - 2Z.
From (1)-(4): C' is contained in ker H' and both have dimension 22Z, so ker H' = C'(E[4],Z).
Optional: compare with another qcdfs file (same monomials mod Z after cancelling pairs, every Z).

Usage: python3 mk_punct_tri.py <table 6x28> <out.tri> Z [Z ...] [--compare other.tri]
"""
import hashlib
import sys
import time

TABLE_SHA256 = "188e5c37425d31eb88bf6bec71d3207a8ed43a662ccac96df0fc14b41239bdd2"


def read_table(path):
    raw = open(path, "rb").read()
    lines = [ln for ln in raw.decode("ascii").split("\n") if ln.strip()]
    nr, nc = (int(x) for x in lines[0].split())
    rows = [[int(x) for x in ln.split()] for ln in lines[1:1 + nr]]
    if nr != 6 or nc != 28 or any(len(r) != nc for r in rows):
        raise SystemExit("table must be 6 x 28")
    return rows, hashlib.sha256(raw).hexdigest()


# Laurent polynomials over F2 as frozensets of integer exponents (addition = symmetric difference)
def padd(a, b):
    return a ^ b


def pmul(a, b):
    out = set()
    for s in a:
        for t in b:
            out ^= {s + t}
    return frozenset(out)


def eliminate(tab):
    P = [[frozenset([tab[i][j]]) if tab[i][j] >= 0 else frozenset() for j in range(26)] for i in range(4)]

    def add_multiple(dst, src, f):
        P[dst] = [padd(P[dst][j], pmul(f, P[src][j])) for j in range(26)]

    # pivot 1: row 2 (index 1), block 1 (index 0)
    piv = P[1][0]
    assert len(piv) == 1 and not P[1][1], "row 2 must have a monomial in block 1 and nothing in block 2"
    (a,) = tuple(piv)
    for i in (0, 2, 3):
        if P[i][0]:
            add_multiple(i, 1, frozenset(e - a for e in P[i][0]))
            assert not P[i][0]
    # pivot 2: row 1 (index 0), block 2 (index 1)
    piv = P[0][1]
    assert len(piv) == 1, "row 1 must have a monomial in block 2"
    (b,) = tuple(piv)
    for i in (2, 3):
        if P[i][1]:
            add_multiple(i, 0, frozenset(e - b for e in P[i][1]))
            assert not P[i][1]
    assert all(not P[i][j] for i in (2, 3) for j in (0, 1))
    return [P[2][2:], P[3][2:]]


def write_tri(rows, path):
    lines = ["2 24"]
    for r in range(2):
        for b in range(24):
            for v in sorted(rows[r][b]):
                lines.append("%d %d %d" % (r, b, v))
    text = "\n".join(lines) + "\n"
    with open(path, "w") as f:
        f.write(text)
    return hashlib.sha256(text.encode("ascii")).hexdigest(), len(lines) - 1


def read_tri_modZ(path, Z):
    """entries {(r,b): set of v mod Z}, equal values cancelling in pairs, as qcdfs does"""
    tok = open(path).read().split()
    nr, nb = int(tok[0]), int(tok[1])
    ent = {}
    for k in range(2, len(tok), 3):
        r, b, v = int(tok[k]), int(tok[k + 1]), int(tok[k + 2])
        ent.setdefault((r, b), set()).symmetric_difference_update({v % Z})
    return nr, nb, {key: s for key, s in ent.items() if s}


def rank_and_basis(vectors):
    basis = {}
    for v in vectors:
        while v:
            h = v.bit_length() - 1
            if h in basis:
                v ^= basis[h]
            else:
                basis[h] = v
                break
    return basis


def reduce(v, basis):
    while v:
        h = v.bit_length() - 1
        if h not in basis:
            return v
        v ^= basis[h]
    return 0


def check(tab, tri, Z, ent=None, quiet=False):
    # H: check (i, k) contains bit (j, (k - E_ij) mod Z); bit index j*Z + offset (blocks from 0)
    H = []
    for i in range(4):
        for k in range(Z):
            m = 0
            for j in range(26):
                if tab[i][j] >= 0:
                    m |= 1 << (j * Z + (k - tab[i][j]) % Z)
            H.append(m)
    bH = rank_and_basis(H)
    mask12 = (1 << (2 * Z)) - 1
    b12 = rank_and_basis([h & mask12 for h in H])     # row rank of the block 1, 2 columns = column rank
    if ent is None:
        nr, nb, ent = read_tri_modZ(tri, Z)
        assert (nr, nb) == (2, 24)
    Hp = []
    for r in range(2):
        for k in range(Z):
            m = 0
            for (rr, b), vs in ent.items():
                if rr != r:
                    continue
                for v in vs:
                    m ^= 1 << ((b + 2) * Z + (k - v) % Z)
            Hp.append(m)
    inside = sum(1 for h in Hp if reduce(h, bH) == 0)
    bHp = rank_and_basis(Hp)
    zero12 = all(h & mask12 == 0 for h in Hp)
    nmono = sum(len(vs) for vs in ent.values())
    colw = [sum(len(ent.get((r, b), ())) for r in range(2)) for b in range(24)]
    ok = (len(bH) == 4 * Z and len(b12) == 2 * Z and inside == 2 * Z and len(bHp) == 2 * Z and zero12)
    if quiet:
        return ok, inside
    print("Z = %3d: rank H = %d (of %d) ; rank of blocks 1, 2 = %d (of %d) ; rows of H' in rowspace(H): %d of %d ;"
          " rank H' = %d (of %d) ; monomials mod Z = %d ; largest column weight %d -> ker H' = C'(E[4],%d): %s" % (
              Z, len(bH), 4 * Z, len(b12), 2 * Z, inside, 2 * Z, len(bHp), 2 * Z, nmono, max(colw), Z, ok))
    return ok


def main(argv):
    args = [a for a in argv[1:]]
    other = None
    if "--compare" in args:
        k = args.index("--compare")
        other = args[k + 1]
        del args[k:k + 2]
    if len(args) < 3:
        print(__doc__)
        return 2
    t0 = time.process_time()
    tab, digest = read_table(args[0])
    out = args[1]
    sizes = [int(z) for z in args[2:]]
    ok = digest == TABLE_SHA256
    print("claim: the written file defines C'(E[4],Z) exactly (qcdfs -d -1) for Z in %s" % sizes)
    print("table sha256 %s (%s)" % (digest, "as expected" if ok else "NOT THE EXPECTED TABLE"))
    rows = eliminate(tab)
    h, n = write_tri(rows, out)
    print("wrote %s: %d monomials (integer exponents, after cancelling equal integers) ; sha256 %s" % (out, n, h))
    for Z in sizes:
        ok = check(tab, out, Z) and ok
    # negative control: one monomial moved by one position must break condition (3) at every Z
    for Z in sizes:
        _, _, ent = read_tri_modZ(out, Z)
        key = min(ent)
        v = min(ent[key])
        bad = {k: set(s) for k, s in ent.items()}
        bad[key].symmetric_difference_update({v, (v + 1) % Z})
        good, inside = check(tab, None, Z, ent=bad, quiet=True)
        print("   control Z = %3d: entry %s with x^%d replaced by x^%d: rows of H' in rowspace(H) %d of %d ; accepted: %s" % (
            Z, key, v, (v + 1) % Z, inside, 2 * Z, good))
        ok = ok and not good
    if other:
        print("compare with %s (sha256 %s):" % (other, hashlib.sha256(open(other, "rb").read()).hexdigest()))
        for Z in sizes:
            a = read_tri_modZ(out, Z)
            b = read_tri_modZ(other, Z)
            same = a == b
            print("   Z = %3d: same matrix after reduction mod Z and cancellation: %s" % (Z, same))
            ok = ok and same
    print("cpu %.1f s" % (time.process_time() - t0))
    print("RESULT: %s" % ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
