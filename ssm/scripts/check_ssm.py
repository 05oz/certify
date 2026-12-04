#!/usr/bin/env python3
"""Standalone exact checker (Python standard library only) for a cluster-decomposition lower bound
on the exact-dimer phase of the spin-1/2 Shastry-Sutherland model

    H = J sum_{dimer bonds} S_i.S_j + J' sum_{square-lattice NN bonds} S_i.S_j ,  alpha = J'/J .

Certificate (JSON): a finite cluster C of lattice sites and rational couplings x_ij on pairs of
cluster sites (arbitrary pairs, not only bonds of H).  The checker verifies, in exact arithmetic:

 (1) translation-covering identity: for every class of site pairs modulo the translation lattice
     T = 2Z x 2Z, the sum of x_ij over the cluster pairs in that class equals the coefficient of
     that class in H (J for dimer bonds, alpha for NN bonds, 0 otherwise).  Every one of the 10
     coupling classes of H (2 dimer + 8 NN) is checked.  As an independent cross-check the same
     identity is verified explicitly on an L x L periodic torus by summing all translates.
     Hence H = sum_{t in T} H_C(t),  H_C = sum x_ij S_i.S_j.
 (2) E_C := -3/4 * sum_{dimer pairs in C} x_ij equals -3/2 J = the dimer-singlet energy per unit cell.
 (3) |D_C> (product of singlets on the dimers of C) is an exact eigenvector, H_C|D_C> = E_C|D_C>.
 (4) H_C - E_C >= 0 on the whole 2^n-dimensional cluster space.  It suffices to check the S^z=0
     sector (H_C is SU(2)-invariant and n is even, so every SU(2) multiplet has an m=0 member).
     The S^z=0 sector is split by the symmetry group G x {1,F} (G = site permutations preserving
     every x_ij, verified; F = global spin flip) into 1-dim real characters, using the integer
     orbit-sum basis v_{O,chi} (verified complete: the number of admissible (orbit, character)
     pairs equals the sector dimension, and vectors are pairwise orthogonal).  In each block the
     integer Gram matrix M_chi[O,O'] = v_O^T M v_O' (M = 4Q(H_C - E_C), Q = common denominator),
     plus t*(v_O^T D)(v_O'^T D) in the block containing D, is shown PSD by an exact integer
     Cholesky with rounding:  2^(2k) M_chi = R R^T + E with E symmetric, diagonally dominant and
     with nonnegative diagonal (Gershgorin) -- R R^T is PSD for any real R.
Conclusion: H - E_D >= 0 (E_D = -3/2 J per unit cell) on every even torus covered by (1), so
|D> is a ground state for alpha = alpha*, and by convexity for all 0 <= alpha <= alpha*.
Usage: python3 check_ssm.py cert.json      -> prints PASS and exits 0, else FAIL and exits 1.
"""
import sys, json, itertools
from fractions import Fraction
from math import isqrt
from operator import mul


def fail(msg):
    print('FAIL:', msg)
    sys.exit(1)


# ---------------- Shastry-Sutherland lattice (independent definition) ----------------
# dimer plaquettes: unit squares [x,x+1]x[y,y+1] with x+y even; dimer = diagonal (x,y)-(x+1,y+1)
# if x even, anti-diagonal (x+1,y)-(x,y+1) if x odd.  Every site lies on exactly one dimer.
def partner(p):
    x, y = p
    hits = []
    for s in [(x, y), (x - 1, y - 1), (x - 1, y), (x, y - 1)]:
        if (s[0] + s[1]) % 2 != 0:
            continue
        a, b = ((s[0], s[1]), (s[0] + 1, s[1] + 1)) if s[0] % 2 == 0 else ((s[0] + 1, s[1]), (s[0], s[1] + 1))
        if p == a: hits.append(b)
        if p == b: hits.append(a)
    if len(hits) != 1:
        fail('lattice definition error')
    return hits[0]


def is_nn(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1]) == 1


def Hcoef(p, q, J, alpha):
    if partner(p) == q: return J
    if is_nn(p, q): return alpha
    return Fraction(0)


def pclass(p, q):
    c1 = ((p[0] % 2, p[1] % 2), (q[0] - p[0], q[1] - p[1]))
    c2 = ((q[0] % 2, q[1] % 2), (p[0] - q[0], p[1] - q[1]))
    return min(c1, c2)


def main(path, only=None):
    cert = json.load(open(path))
    J = Fraction(cert['J']); alpha = Fraction(cert['alpha'])
    if J != 1 or alpha <= 0: fail('J must be 1 (units) and alpha positive')
    sites = [tuple(map(int, p)) for p in cert['sites']]
    n = len(sites)
    if len(set(sites)) != n: fail('repeated site')
    idx = {p: i for i, p in enumerate(sites)}
    x = {}
    for i, j, v in cert['couplings']:
        i, j = int(i), int(j)
        if not (0 <= i < n and 0 <= j < n and i != j): fail('bad pair')
        key = (min(i, j), max(i, j))
        if key in x: fail('duplicate pair')
        x[key] = Fraction(v)
    # dimers of the cluster; this checker handles clusters made of complete dimers only
    dimers = []
    for i, p in enumerate(sites):
        q = partner(p)
        if q not in idx: fail('site %s: partner not in cluster (lone sites unsupported here)' % (p,))
        if i < idx[q]: dimers.append((i, idx[q]))
    if n % 2: fail('n odd')
    # ---- (1) covering identity, class form
    csum = {}
    for (i, j), v in x.items():
        k = pclass(sites[i], sites[j]); csum[k] = csum.get(k, Fraction(0)) + v
    for k, v in csum.items():
        (px, py), d = k
        p = (px, py); q = (px + d[0], py + d[1])
        if v != Hcoef(p, q, J, alpha): fail('covering identity fails for class %s' % (k,))
    Hclasses = set()
    for px in range(2):
        for py in range(2):
            p = (px, py)
            Hclasses.add(pclass(p, partner(p)))
            for d in [(1, 0), (0, 1)]:
                Hclasses.add(pclass(p, (px + d[0], py + d[1])))
    if len(Hclasses) != 10: fail('class count')
    for k in Hclasses:
        (px, py), d = k
        if csum.get(k, Fraction(0)) != Hcoef((px, py), (px + d[0], py + d[1]), J, alpha):
            fail('H class %s not covered' % (k,))
    # ---- (1') explicit torus check
    xs = [p[0] for p in sites]; ys = [p[1] for p in sites]
    diam = max(max(xs) - min(xs), max(ys) - min(ys))
    L = 2 * diam + 4
    L += L % 2
    tot = {}
    for tx in range(0, L, 2):
        for ty in range(0, L, 2):
            for (i, j), v in x.items():
                p = ((sites[i][0] + tx) % L, (sites[i][1] + ty) % L)
                q = ((sites[j][0] + tx) % L, (sites[j][1] + ty) % L)
                key = (min(p, q), max(p, q))
                tot[key] = tot.get(key, Fraction(0)) + v
    def tpartner(p):
        q = partner(p); return (q[0] % L, q[1] % L)
    want = {}
    for X in range(L):
        for Y in range(L):
            p = (X, Y)
            qd = tpartner(p)
            if p < qd:  # each dimer bond once
                want[(p, qd)] = want.get((p, qd), Fraction(0)) + J
            for q in [((X + 1) % L, Y), (X, (Y + 1) % L)]:
                key = (min(p, q), max(p, q))
                want[key] = want.get(key, Fraction(0)) + alpha
    for key in set(tot) | set(want):
        if tot.get(key, Fraction(0)) != want.get(key, Fraction(0)):
            fail('torus identity fails at %s' % (key,))
    ncell = (L // 2) ** 2
    # ---- (2) energy bookkeeping
    EC = Fraction(-3, 4) * sum(x.get(d, Fraction(0)) for d in dimers)
    if EC != Fraction(-3, 2) * J: fail('E_C != -3/2 J')
    print('covering identity OK (classes and %dx%d torus, %d cells); E_C = %s' % (L, L, ncell, EC))
    # ---- integer Hamiltonian in S^z=0 Ising basis
    Q = 1
    for v in x.values():
        Q = Q * v.denominator // __import__('math').gcd(Q, v.denominator)
    pairs = sorted(x)
    xi = [int(x[pr] * Q) for pr in pairs]
    # M = 4Q (H_C - E_C):  4 S_i.S_j has diag +1 (equal spins) / -1 (opposite), offdiag 2
    E4 = int(4 * Q * EC)
    states = [b for b in range(1 << n) if bin(b).count('1') == n // 2]
    sidx = {b: k for k, b in enumerate(states)}
    dim = len(states)
    masks = [((1 << i) | (1 << j)) for (i, j) in pairs]
    bitsel = [(1 << i, 1 << j) for (i, j) in pairs]
    def row(b):
        dg = -E4; off = {}
        for (bi, bj), mk, c in zip(bitsel, masks, xi):
            if c == 0: continue
            if bool(b & bi) == bool(b & bj):
                dg += c
            else:
                dg -= c
                off[b ^ mk] = off.get(b ^ mk, 0) + 2 * c
        off[b] = off.get(b, 0) + dg
        return off
    # ---- (3) kernel vector D (singlet (|up,dn> - |dn,up>) on each dimer (a,b), a<b)
    D = {}
    m = len(dimers)
    for ch in range(1 << m):
        b = 0; sg = 1
        for t, (a, c) in enumerate(dimers):
            if (ch >> t) & 1: b |= 1 << a
            else: b |= 1 << c; sg = -sg
        D[b] = sg
    MD = {}
    for b, s in D.items():
        for b2, v in row(b).items():
            MD[b2] = MD.get(b2, 0) + v * s
    if any(v != 0 for v in MD.values()): fail('|D_C> is not an eigenvector with eigenvalue E_C')
    print('H_C |D_C> = E_C |D_C> verified exactly')
    # ---- (4) symmetry group
    G = [tuple(g) for g in cert['group']]
    ident = tuple(range(n))
    if ident not in G: fail('group lacks identity')
    Gs = set(G)
    if len(Gs) != len(G): fail('repeated group element')
    for g in G:
        if sorted(g) != list(range(n)): fail('not a permutation')
        for h in G:
            if tuple(g[h[i]] for i in range(n)) not in Gs: fail('not closed')
        for (i, j), v in x.items():
            a, b = g[i], g[j]
            if x.get((min(a, b), max(a, b)), Fraction(0)) != v: fail('group element does not preserve couplings')
    # full group G' = G x {1,F}; element = (g, f)
    full = [(g, f) for g in G for f in (0, 1)]
    allmask = (1 << n) - 1
    def act(el, b):
        g, f = el
        r = 0
        for i in range(n):
            if (b >> i) & 1: r |= 1 << g[i]
        return r ^ allmask if f else r
    def compose(e1, e2):  # e1 after e2
        g1, f1 = e1; g2, f2 = e2
        return (tuple(g1[g2[i]] for i in range(n)), f1 ^ f2)
    # characters: all homomorphisms G' -> {+1,-1}, enumerated by brute force
    chars = []
    for signs in itertools.product((1, -1), repeat=len(full)):
        chi = dict(zip(full, signs))
        if chi[(ident, 0)] != 1: continue
        if all(chi[compose(a, b)] == chi[a] * chi[b] for a in full for b in full):
            chars.append(chi)
    # orbits
    orb_of = {}; reps = []; elem_of = {}
    for b in states:
        if b in orb_of: continue
        o = len(reps); reps.append(b)
        for el in full:
            c = act(el, b)
            if c not in orb_of:
                orb_of[c] = o; elem_of[c] = el
    osize = [0] * len(reps)
    for b in states: osize[orb_of[b]] += 1
    stabs = [[] for _ in reps]
    for o, b in enumerate(reps):
        stabs[o] = [el for el in full if act(el, b) == b]
    blocks = []
    count = 0
    for chi in chars:
        adm = [o for o in range(len(reps)) if all(chi[el] == 1 for el in stabs[o])]
        blocks.append(adm); count += len(adm)
    if count != dim: fail('symmetry-adapted basis incomplete (%d vs %d)' % (count, dim))
    # orthogonality of v_{O,chi}, v_{O,chi'} on a common orbit (different orbits have disjoint support)
    bsets = [set(bl) for bl in blocks]
    for o in range(len(reps)):
        mem = [b for b in [act(el, reps[o]) for el in full]]
        mem = sorted(set(mem))
        for a1, a2 in itertools.combinations(range(len(chars)), 2):
            if o in bsets[a1] and o in bsets[a2]:
                if sum(chars[a1][elem_of[b]] * chars[a2][elem_of[b]] for b in mem) != 0:
                    fail('basis not orthogonal')
    print('symmetry: |G x Z2| = %d, %d real characters, %d orbits; basis complete (dim %d)' % (len(full), len(chars), len(reps), dim))
    # which block contains D: D[g b] = chi(g) D[b]
    def coefD(b): return D.get(b, 0)
    chiD = None
    for a, chi in enumerate(chars):
        if all(coefD(act(el, b)) == chi[el] * coefD(b) for el in full for b in D):
            chiD = a
    if chiD is None: fail('D not in a character block')
    psd = cert['psd']
    k = int(psd['k']); tD = int(psd['tD'])
    if tD <= 0 or k < 0: fail('bad psd params')
    cs = [int(c) for c in psd['c']]
    if len(cs) != len(chars): fail('need one shift per character block')
    S2k = 1 << (2 * k)
    # characters must be matched to the list of shifts in a canonical order: sort chars by sign vector
    order = sorted(range(len(chars)), key=lambda a: tuple(chars[a][el] for el in full))
    for pos, a in enumerate(order):
        if only is not None and pos not in only: continue
        chi = chars[a]; adm = blocks[a]
        bidx = {o: r for r, o in enumerate(adm)}
        d = len(adm)
        if d == 0: continue
        Mb = [dict() for _ in range(d)]
        for r, o in enumerate(adm):
            Mr = Mb[r]
            for b2, v in row(reps[o]).items():
                o2 = orb_of[b2]
                c2 = bidx.get(o2)
                if c2 is None: continue
                Mr[c2] = Mr.get(c2, 0) + osize[o] * chi[elem_of[b2]] * v
        if a == chiD:
            beta = [osize[o] * coefD(reps[o]) for o in adm]
            nzb = [c for c in range(d) if beta[c]]
            for r in nzb:
                Mr = Mb[r]
                for c in nzb:
                    Mr[c] = Mr.get(c, 0) + tD * beta[r] * beta[c]
        for r in range(d):
            for c, v in Mb[r].items():
                if Mb[c].get(r, 0) != v: fail('block matrix not symmetric')
        cpos = cs[pos]
        if cpos < 0: fail('negative shift')
        # exact integer Cholesky with rounding of S = 2^(2k) Mb - c I
        R = []
        rowsum = [0] * d
        diagres = [0] * d
        for i in range(d):
            if d > 2000 and i % 500 == 0:
                print('  block %d: row %d / %d' % (pos, i, d), flush=True)
            Si = Mb[i]
            Ri = [0] * (i + 1)
            for j in range(i):
                Rj = R[j]
                s = Si.get(j, 0) * S2k - sum(map(mul, Ri, Rj))
                rjj = Rj[j]
                q = (2 * s + rjj) // (2 * rjj)
                Ri[j] = q
                res = s - q * rjj
                if res < 0: res = -res
                rowsum[i] += res; rowsum[j] += res
            t = Si.get(i, 0) * S2k - cpos - sum(map(mul, Ri, Ri))
            if t <= 0: fail('block %d: nonpositive pivot at %d' % (pos, i))
            rii = isqrt(t)
            Ri[i] = rii
            diagres[i] = t - rii * rii
            R.append(Ri)
        for i in range(d):
            if diagres[i] + cpos < rowsum[i]:
                fail('block %d: residual not diagonally dominant at row %d' % (pos, i))
        print('block %d (dim %d%s): PSD certified' % (pos, d, ', contains D' if a == chiD else ''), flush=True)
    if only is not None and set(only) != set(range(len(order))):
        print('PARTIAL PASS: blocks %s of %d certified PSD (all other checks passed); '
              'full PASS requires every block' % (sorted(only), len(order)))
        sys.exit(0)
    print('PASS: H_C - E_C >= 0; |D> is a ground state of the Shastry-Sutherland model for alpha =', alpha,
          '(and all 0 <= alpha <= %s)' % alpha)
    sys.exit(0)


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('usage: check_ssm.py cert.json [block_index ...]'); sys.exit(2)
    only = [int(v) for v in sys.argv[2:]] if len(sys.argv) > 2 else None
    main(sys.argv[1], only)
