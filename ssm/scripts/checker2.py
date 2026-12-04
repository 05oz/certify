#!/usr/bin/env python3
"""
checker2.py -- a second checker for certificates that the dimer-singlet product
state |D> is a ground state of the spin-1/2 Shastry-Sutherland model at coupling
ratio alpha = J'/J = alpha* (and hence, by convexity, for 0 <= alpha <= alpha*).

Written from the mathematical statement and the certificate format only
(README-kit.md and the certificate files); the first checker's code was not read.

Usage
    python3 -I checker2.py CERT.json                  full check, prints VERDICT
    python3 -I checker2.py CERT.json --crosscheck     also run a second PSD route
                                                      (S^z = 0 sector, small n only)
    python3 -I checker2.py --selftest                 internal tests
Options
    --sectors 0,2,...   check only these total-spin sectors (prints PARTIAL)
    --engine flint|stdlib   exact product engine (default: flint if importable)
    --tamper-hint       corrupt the floating-point hint on purpose (must FAIL)
    --json FILE         append a one-line JSON verdict record to FILE

Needs Python >= 3.12 (math.sumprod).  python-flint (fmpz_mat) is used for exact
integer matrix products when present; the stdlib engine computes the same exact
products with packed Python integers (slower).

Arithmetic policy.  Every decisive step is exact (int or Fraction).  Floating
point is used in exactly one place: to compute an approximate Cholesky factor
that serves as a hint.  The hint is rounded to an integer matrix R and the
conclusion K >= 0 is drawn only from the exact integer identity
2^(2s) K = R R^T + E together with an exact diagonal-dominance test on E.
A bad hint can only make the check FAIL; it cannot make it PASS wrongly.
"""

import sys
import json
import hashlib
import time
import random
import argparse
import platform
from fractions import Fraction
from math import comb, sumprod, sqrt, ldexp, lcm
from array import array
from collections import defaultdict

try:
    import flint
    HAVE_FLINT = True
except Exception:  # pragma: no cover
    flint = None
    HAVE_FLINT = False

T0 = time.time()


def log(*a):
    print('[%8.1fs]' % (time.time() - T0), *a, flush=True)


class CheckFail(Exception):
    pass


def require(cond, msg):
    if not cond:
        raise CheckFail(msg)


# ---------------------------------------------------------------------------
# 1. Lattice
# ---------------------------------------------------------------------------
# Definition used here.  Sites are Z^2.  Square-lattice nearest-neighbour (NN)
# bonds are {a, a+(1,0)} and {a, a+(0,1)}.  Dimers sit on alternate plaquettes:
# the plaquette with lower-left corner p=(x,y) carries a dimer iff x+y is even
# (a checkerboard of plaquettes).  On such a plaquette the dimer is one of the
# two diagonals.  The Shastry-Sutherland condition is that the dimers of two
# dimer plaquettes sharing a corner are orthogonal; we anchor plaquette (0,0)
# to carry the diagonal (0,0)-(1,1).  propagate_orientation() derives every
# orientation from these two rules alone, and check_lattice_definition()
# confirms that the result is the closed-form rule orientation() below, which
# is the rule stated in the certificate format.  H = J sum_dimers S.S
# + alpha J sum_NN S.S.

def is_dimer_plaquette(p):
    return (p[0] + p[1]) % 2 == 0


def dimer_of(p, o):
    x, y = p
    if o == '/':
        return ((x, y), (x + 1, y + 1))
    return ((x + 1, y), (x, y + 1))


def orientation(p):
    # closed form; equal to the propagated orientation (checked on a window)
    return '/' if p[0] % 2 == 0 else '\\'


def propagate_orientation(R):
    orient = {(0, 0): '/'}
    stack = [(0, 0)]
    while stack:
        p = stack.pop()
        flip = '\\' if orient[p] == '/' else '/'
        for dx in (-1, 1):
            for dy in (-1, 1):
                q = (p[0] + dx, p[1] + dy)
                if max(abs(q[0]), abs(q[1])) > R:
                    continue
                if q in orient:
                    require(orient[q] == flip,
                            'orthogonality rule inconsistent at plaquette %s' % (q,))
                else:
                    orient[q] = flip
                    stack.append(q)
    return orient


def partner(a):
    """Dimer partner of site a, found from the plaquettes having a as a corner."""
    hits = []
    for dx in (0, 1):
        for dy in (0, 1):
            p = (a[0] - dx, a[1] - dy)
            if is_dimer_plaquette(p):
                u, v = dimer_of(p, orientation(p))
                if a == u:
                    hits.append(v)
                elif a == v:
                    hits.append(u)
    require(len(hits) == 1, 'site %s lies on %d dimers' % (a, len(hits)))
    return hits[0]


def check_lattice_definition(R=10):
    orient = propagate_orientation(R)
    nplaq = 0
    for x in range(-R, R + 1):
        for y in range(-R, R + 1):
            p = (x, y)
            if is_dimer_plaquette(p):
                require(p in orient, 'plaquette %s not reached' % (p,))
                require(orient[p] == orientation(p),
                        'propagated orientation differs from the format rule at %s' % (p,))
                nplaq += 1
            else:
                require(p not in orient, 'non-dimer plaquette %s got a dimer' % (p,))
    # the format rule: plaquette (x,y), x+y even: (x,y)-(x+1,y+1) if x even,
    # (x+1,y)-(x,y+1) if x odd
    for p in orient:
        x, y = p
        want = ((x, y), (x + 1, y + 1)) if x % 2 == 0 else ((x + 1, y), (x, y + 1))
        require(dimer_of(p, orient[p]) == want, 'format rule mismatch at %s' % (p,))
    cover = defaultdict(int)
    for p, o in orient.items():
        for s in dimer_of(p, o):
            cover[s] += 1
    nsite = 0
    for x in range(-R + 1, R):
        for y in range(-R + 1, R):
            require(cover[(x, y)] == 1, 'site %s covered %d times' % ((x, y), cover[(x, y)]))
            nsite += 1
    for x in range(-6, 7):
        for y in range(-6, 7):
            a = (x, y)
            b = partner(a)
            require(partner(b) == a, 'partner not an involution at %s' % (a,))
            require(abs(b[0] - a[0]) == 1 and abs(b[1] - a[1]) == 1, 'dimer not diagonal')
            for t in ((2, 0), (0, 2)):
                at = (x + t[0], y + t[1])
                require(partner(at) == (b[0] + t[0], b[1] + t[1]), 'not 2Z^2-periodic')
    broken = []
    for t in ((1, 0), (0, 1), (1, 1)):
        ok = all(partner((x + t[0], y + t[1])) == (partner((x, y))[0] + t[0], partner((x, y))[1] + t[1])
                 for x in range(-2, 3) for y in range(-2, 3))
        broken.append(not ok)
    require(all(broken), 'pattern invariant under a unit translation (unexpected)')
    return nplaq, nsite


# ---------------------------------------------------------------------------
# 2. Covering identity
# ---------------------------------------------------------------------------

def pair_class(a, b):
    """Class of the unordered pair {a,b} modulo translations by 2Z x 2Z."""
    k1 = ((a[0] % 2, a[1] % 2), (b[0] - a[0], b[1] - a[1]))
    k2 = ((b[0] % 2, b[1] % 2), (a[0] - b[0], a[1] - b[1]))
    return min(k1, k2)


def class_coefficient(cls, J, alpha):
    """Coefficient of S_a.S_b in H for any pair {a,b} of the class (H is 2Z^2-invariant)."""
    base, dd = cls
    a = base
    b = (base[0] + dd[0], base[1] + dd[1])
    if partner(a) == b:
        return J
    if abs(dd[0]) + abs(dd[1]) == 1:
        return alpha * J
    return Fraction(0)


def hamiltonian_classes(J, alpha):
    H = {}
    for u in (0, 1):
        for v in (0, 1):
            a = (u, v)
            for b in ((u + 1, v), (u, v + 1)):
                H[pair_class(a, b)] = alpha * J
            H[pair_class(a, partner(a))] = J
    return H


def check_covering_classes(coup, J, alpha):
    Hc = hamiltonian_classes(J, alpha)
    require(len(Hc) == 10, 'expected 10 coupling classes of H, got %d' % len(Hc))
    require(sum(1 for v in Hc.values() if v == J) == 2 and
            sum(1 for v in Hc.values() if v == alpha * J) == 8 or alpha == 1,
            'class census of H wrong')
    for cls, v in Hc.items():
        require(class_coefficient(cls, J, alpha) == v, 'class coefficient mismatch')
    # every bond of H near the origin falls into one of the 10 classes with its value
    for x in range(-3, 4):
        for y in range(-3, 4):
            a = (x, y)
            for b in ((x + 1, y), (x, y + 1), (x - 1, y), (x, y - 1)):
                require(Hc.get(pair_class(a, b)) == alpha * J, 'NN bond class missing')
            require(Hc.get(pair_class(a, partner(a))) == J, 'dimer bond class missing')
    sums = defaultdict(Fraction)
    for (a, b, x) in coup:
        sums[pair_class(a, b)] += x
    bad = []
    classes = set(sums) | set(Hc)
    for cls in sorted(classes):
        want = class_coefficient(cls, J, alpha)
        if sums.get(cls, Fraction(0)) != want:
            bad.append((cls, sums.get(cls, Fraction(0)), want))
    return len(classes), len(Hc), bad


def chebyshev_diameter(sites):
    return max(max(abs(a[0] - b[0]), abs(a[1] - b[1])) for a in sites for b in sites)


def check_torus(sites, coup, J, alpha, L):
    require(L % 2 == 0, 'L must be even')
    lhs = defaultdict(Fraction)
    for tx in range(0, L, 2):
        for ty in range(0, L, 2):
            img = {s: ((s[0] + tx) % L, (s[1] + ty) % L) for s in sites}
            require(len(set(img.values())) == len(img), 'cluster not injective on the %dx%d torus' % (L, L))
            for (a, b, x) in coup:
                A, B = img[a], img[b]
                lhs[(A, B) if A < B else (B, A)] += x
    rhs = defaultdict(Fraction)
    for X in range(L):
        for Y in range(L):
            a = (X, Y)
            for b in (((X + 1) % L, Y), (X, (Y + 1) % L)):
                rhs[(a, b) if a < b else (b, a)] += alpha * J
            p = partner(a)
            pb = (p[0] % L, p[1] % L)
            if a < pb:
                rhs[(a, pb)] += J
    lhs = {k: v for k, v in lhs.items() if v != 0}
    rhs = {k: v for k, v in rhs.items() if v != 0}
    nd = sum(1 for v in rhs.values() if v == J)
    return lhs == rhs, len(lhs), len(rhs), nd


# ---------------------------------------------------------------------------
# 3-4. Operators on the cluster, energy, eigenvector
# ---------------------------------------------------------------------------
# Basis: Ising configurations as n-bit integers; site k <-> bit (n-1-k) (site 0
# is the most significant bit); bit 1 = spin up.  For spin 1/2,
# 4 S_i.S_j = 2 P_ij - 1 with P_ij the swap of spins i and j (checked in
# --selftest against Pauli matrices).  With Q = common denominator of the
# couplings and q_ij = Q x_ij (integers):
#   4Q H_C = 2 sum q_ij P_ij - (sum q_ij) 1,
#   M := 4Q (H_C - E_C) = 2 sum q_ij P_ij + c0 1,   c0 = -sum q_ij - 4Q E_C.

def bitpos(n, k):
    return 1 << (n - 1 - k)


def apply_4QH(vec, qterms):
    out = defaultdict(int)
    for c, v in vec.items():
        for (bi, bj, q) in qterms:
            if ((c & bi) == 0) == ((c & bj) == 0):
                out[c] += q * v
            else:
                out[c ^ bi ^ bj] += 2 * q * v
                out[c] -= q * v
    return {k: v for k, v in out.items() if v != 0}


def dimer_state(n):
    """D = prod_k (|up_2k down_2k+1> - |down_2k up_2k+1>), sites 2k,2k+1 partners."""
    vec = {0: 1}
    for k in range(n // 2):
        a, b = bitpos(n, 2 * k), bitpos(n, 2 * k + 1)
        new = {}
        for c, v in vec.items():
            new[c | a] = v
            new[c | b] = -v
        vec = new
    return vec


# ---------------------------------------------------------------------------
# 5. Total-spin highest-weight sectors
# ---------------------------------------------------------------------------
# HW_S = {v : S^z v = S v, S^+ v = 0}.  Basis of HW_S: one vector per ballot
# string (n/2+S letters u, n/2-S letters d, every prefix has #u >= #d).  The
# string is read as parentheses: each d is matched with the nearest unmatched u
# on its left, giving arcs (a,b), a<b; unmatched u are free sites.  The vector
# is prod_arcs (|up_a down_b> - |down_a up_b>) x prod_free |up>.  Its largest
# configuration (configurations compared as n-bit numbers, site 0 most
# significant) is the string itself, with coefficient +1, because flipping any
# set of arcs moves an up spin to a later site.  Distinct strings give distinct
# leading configurations, so the vectors are linearly independent.

def ballot_strings(n, S):
    nu, nd = n // 2 + S, n // 2 - S
    out = []

    def rec(prefix, u, d):
        if u == nu and d == nd:
            out.append(prefix)
            return
        if u < nu:
            rec(prefix + 'u', u + 1, d)
        if d < nd and d < u:
            rec(prefix + 'd', u, d + 1)
    rec('', 0, 0)
    return out


def pairing(s):
    stack, arcs = [], []
    for pos, ch in enumerate(s):
        if ch == 'u':
            stack.append(pos)
        else:
            arcs.append((stack.pop(), pos))
    return arcs, stack


def hw_vector(n, s):
    arcs, free = pairing(s)
    base = 0
    for f in free:
        base |= bitpos(n, f)
    terms = [(base, 1)]
    for (a, b) in arcs:
        ba, bb = bitpos(n, a), bitpos(n, b)
        terms = [(c | ba, sg) for (c, sg) in terms] + [(c | bb, -sg) for (c, sg) in terms]
    return terms


def hw_basis(n, S, check=True):
    strings = ballot_strings(n, S)
    expect = comb(n, n // 2 - S) - (comb(n, n // 2 - S - 1) if S < n // 2 else 0)
    require(len(strings) == expect, 'ballot count %d != %d' % (len(strings), expect))
    vecs = [hw_vector(n, s) for s in strings]
    if check:
        leads = set()
        for s, terms in zip(strings, vecs):
            lead = 0
            for k, ch in enumerate(s):
                if ch == 'u':
                    lead |= bitpos(n, k)
            cmax, sg = max(terms)
            require(cmax == lead and sg == 1, 'leading term wrong for %s' % s)
            require(len({c for c, _ in terms}) == len(terms), 'repeated configuration')
            leads.add(lead)
            for c, _ in terms:
                require(bin(c).count('1') == n // 2 + S, 'S^z wrong')
        require(len(leads) == len(strings), 'leading configurations not distinct')
        for terms in vecs:  # S^+ v = 0, exactly
            acc = defaultdict(int)
            for c, sg in terms:
                for k in range(n):
                    bk = bitpos(n, k)
                    if not c & bk:
                        acc[c | bk] += sg
            require(all(v == 0 for v in acc.values()), 'S^+ v != 0')
    return strings, vecs


W = 64
BIAS = 1 << (W - 1)


def configs_with_ups(n, m):
    out = []
    for bits in range(1 << n):
        if bin(bits).count('1') == m:
            out.append(bits)
    return out


def build_K(n, S, vecs, qterms, c0, chunk=1024):
    """K = B^T M B (exact), B = matrix whose columns are the HW_S basis vectors.
    Rows of B and of M B are packed into Python integers with 64-bit fields
    (an exact Kronecker substitution); see README for the field bound."""
    cfgs = configs_with_ups(n, n // 2 + S)
    index = {c: i for i, c in enumerate(cfgs)}
    N, d = len(cfgs), len(vecs)
    mnorm = abs(c0) + 2 * sum(abs(q) for (_, _, q) in qterms)
    require((1 << (n // 2 - S)) * mnorm < BIAS, 'packed field bound fails')
    diagc = [0] * N
    swaps = [None] * N
    for ci, c in enumerate(cfgs):
        dc = c0
        lst = []
        for (bi, bj, q) in qterms:
            if ((c & bi) == 0) == ((c & bj) == 0):
                dc += 2 * q
            else:
                lst.append((index[c ^ bi ^ bj], 2 * q))
        diagc[ci] = dc
        swaps[ci] = lst
    vidx = [[(index[c], sg) for (c, sg) in terms] for terms in vecs]
    K = [array('q', bytes(8 * d)) for _ in range(d)]
    for a0 in range(0, d, chunk):
        a1 = min(d, a0 + chunk)
        width = a1 - a0
        PB = [0] * N
        for a in range(a0, a1):
            unit = 1 << (W * (a - a0))
            for (ci, sg) in vidx[a]:
                if sg > 0:
                    PB[ci] += unit
                else:
                    PB[ci] -= unit
        PX = [0] * N
        for ci in range(N):
            acc = diagc[ci] * PB[ci]
            for (cj, q2) in swaps[ci]:
                acc += q2 * PB[cj]
            PX[ci] = acc
        del PB
        bias = int.from_bytes((b'\x00' * 7 + b'\x80') * width, 'little')
        top = 1 << (W * width)
        for a in range(d):
            acc = 0
            for (ci, sg) in vidx[a]:
                if sg > 0:
                    acc += PX[ci]
                else:
                    acc -= PX[ci]
            u = acc + bias
            require(0 <= u < top, 'packed value out of range')
            f = array('Q')
            f.frombytes(u.to_bytes(8 * width, 'little'))
            if sys.byteorder != 'little':
                f.byteswap()
            K[a][a0:a1] = array('q', [v - BIAS for v in f])
        del PX
    return K, N


# ---------------------------------------------------------------------------
# PSD certification of an integer symmetric matrix
# ---------------------------------------------------------------------------
# Lemma.  Let K be an integer symmetric d x d matrix, s >= 0 an integer, R any
# integer d x d matrix, and E = 2^(2s) K - R R^T (exact).  If
# E_ii > sum_{j != i} |E_ij| for every i, then every eigenvalue of E is > 0
# (Gershgorin), so 2^(2s) K = R R^T + E is positive definite.  R comes from a
# floating-point Cholesky factor of K - c 1 (c > 0 a small shift) scaled by
# 2^s and rounded; it is a hint only.

def float_cholesky(K, c):
    d = len(K)
    Loff, diag = [], []
    for i in range(d):
        a = [float(v) for v in K[i][:i + 1]]
        a[i] -= c
        row = []
        for j in range(i):
            row.append((a[j] - sumprod(row, Loff[j])) / diag[j])
        t = a[i] - sumprod(row, row)
        if not t > 0.0:
            return None, i, (Loff, diag, row)
        diag.append(sqrt(t))
        Loff.append(row)
    return (Loff, diag), d, None


def negative_witness(K, p, partial):
    """The unshifted floating-point Cholesky stopped at pivot p, with factor L of
    the leading p x p block and computed row l.  In exact arithmetic the vector
    y = (-L^-T l, 1, 0, ..., 0) has y^T K y equal to the Schur complement at p.
    Round 2^40 y / max|y| to integers Y and return the exact integer Y^T K Y.
    A negative value proves that K is not positive semidefinite."""
    Loff, diag, row = partial
    x = [-v for v in row]
    for i in range(p - 1, -1, -1):
        xi = x[i] / diag[i]
        x[i] = xi
        if i:
            x[:i] = [q - l * xi for q, l in zip(x, Loff[i])]
    y = x + [1.0]
    m = max(abs(v) for v in y)
    Y = [round(ldexp(v / m, 40)) for v in y]
    val = 0
    for i in range(p + 1):
        if Y[i]:
            Ki = K[i]
            val += Y[i] * sum(Ki[j] * Y[j] for j in range(p + 1) if Y[j])
    return val


def chol_solve(Loff, diag, y):
    d = len(diag)
    z = []
    for i in range(d):
        z.append((y[i] - sumprod(Loff[i], z)) / diag[i])
    x = z
    for i in range(d - 1, -1, -1):
        xi = x[i] / diag[i]
        x[i] = xi
        if i:
            x[:i] = [p - l * xi for p, l in zip(x, Loff[i])]
    return x


def lambda_min_estimate(fac, iters=25):
    Loff, diag = fac
    d = len(diag)
    rnd = random.Random(20261111)
    x = [rnd.random() - 0.5 for _ in range(d)]
    nx = sqrt(sumprod(x, x))
    x = [v / nx for v in x]
    est = None
    for _ in range(iters):
        y = chol_solve(Loff, diag, x)
        est = sumprod(x, y)
        ny = sqrt(sumprod(y, y))
        x = [v / ny for v in y]
    return 1.0 / est


def residual_rows_flint(K, R, s, strip=256):
    d = len(K)
    Rm = flint.fmpz_mat(d, d)
    for i in range(d):
        Ri = R[i]
        for j in range(i + 1):
            v = Ri[j]
            if v:
                Rm[i, j] = v
    RT = Rm.transpose()
    del Rm
    scale = 1 << (2 * s)
    for i0 in range(0, d, strip):
        i1 = min(d, i0 + strip)
        b = i1 - i0
        Rs = flint.fmpz_mat(b, d)
        Ks = flint.fmpz_mat(b, d)
        for r in range(b):
            Ri = R[i0 + r]
            Ki = K[i0 + r]
            for j in range(i0 + r + 1):
                v = Ri[j]
                if v:
                    Rs[r, j] = v
            for j in range(d):
                v = Ki[j]
                if v:
                    Ks[r, j] = v
        Es = Ks * scale - Rs * RT
        ent = Es.entries()
        for r in range(b):
            yield i0 + r, [int(v) for v in ent[r * d:(r + 1) * d]]


def residual_rows_stdlib(K, R, s):
    d = len(K)
    maxR = max(max(abs(v) for v in row) for row in R)
    bound = d * maxR * maxR
    w = 8
    while (1 << (w - 1)) <= bound:
        w += 8
    wb = w // 8
    biasb = b'\x00' * (wb - 1) + b'\x80'
    halfw = 1 << (w - 1)
    allbias = int.from_bytes(biasb * d, 'little')
    # packed columns of R: PC[k] = sum_j R[j][k] * 2^(w j)
    PC = []
    for k in range(d):
        u = int.from_bytes(b''.join((R[j][k] + halfw).to_bytes(wb, 'little') if j >= k
                                    else biasb for j in range(d)), 'little')
        PC.append(u - allbias)
    top = 1 << (w * d)
    scale = 1 << (2 * s)
    for i in range(d):
        Ri = R[i]
        acc = 0
        for k in range(i + 1):
            v = Ri[k]
            if v:
                acc += v * PC[k]
        u = acc + allbias
        require(0 <= u < top, 'stdlib packed product out of range')
        raw = u.to_bytes(wb * d, 'little')
        Ki = K[i]
        yield i, [scale * Ki[j] - (int.from_bytes(raw[j * wb:(j + 1) * wb], 'little') - halfw)
                  for j in range(d)]


def psd_certify(K, label, engine='flint', tamper_hint=False, shift_exp=24, target_bits=46):
    """Return (ok, info).  ok=True means K is proved positive definite exactly."""
    d = len(K)
    info = {'label': label, 'dim': d}
    t0 = time.time()
    if d == 0:
        info['note'] = 'empty block'
        return True, info
    for i in range(d):
        for j in range(i):
            require(K[i][j] == K[j][i], '%s: K not symmetric at (%d,%d)' % (label, i, j))
    Kmax = max(K[i][i] for i in range(d))
    if Kmax <= 0:
        info['reason'] = 'nonpositive diagonal'
        return False, info
    tries = []
    c = ldexp(float(Kmax), -shift_exp)
    fac, piv, _ = float_cholesky(K, c)
    tries.append((c, piv))
    if fac is None:
        fac0, piv0, part0 = float_cholesky(K, 0.0)
        if fac0 is None:
            info['reason'] = 'floating-point Cholesky of K fails at pivot %d' % piv0
            wval = negative_witness(K, piv0, part0)
            info['witness_yKy'] = wval
            if wval < 0:
                info['not_psd_proved'] = True
                info['reason'] += ('; exact witness: integer y with y^T K y = %.4e < 0 (exact '
                                   'integer of %d bits), so K is NOT positive semidefinite'
                                   % (wval, abs(wval).bit_length()))
            else:
                info['reason'] += '; no exact negative witness found'
            info['tries'] = tries
            return False, info
        lam = lambda_min_estimate(fac0)
        info['lambda_min_float_estimate'] = lam
        c = lam / 4.0
        for _ in range(6):
            fac, piv, _ = float_cholesky(K, c)
            tries.append((c, piv))
            if fac is not None:
                break
            c /= 4.0
        if fac is None:
            info['reason'] = 'no shifted floating-point Cholesky succeeded'
            info['tries'] = tries
            return False, info
    t1 = time.time()
    Loff, diag = fac
    s = max(0, target_bits - (Kmax.bit_length() + 1) // 2)
    R = []
    for i in range(d):
        R.append(array('q', [round(ldexp(x, s)) for x in Loff[i]] + [round(ldexp(diag[i], s))]))
    del Loff, diag, fac
    if tamper_hint and d > 1:
        # deliberate corruption of the hint: one off-diagonal entry of R moved by ~R_ii/64
        i = d // 2
        R[i][0] += max(1, abs(R[i][i]) // 64)
        info['hint_corrupted_entry'] = (i, 0)
    rows = residual_rows_flint(K, R, s) if engine == 'flint' else residual_rows_stdlib(K, R, s)
    worst = None
    nfail = 0
    first_fail = None
    for i, Erow in rows:
        dgl = Erow[i]
        off = sum(abs(v) for v in Erow) - abs(dgl)
        ratio = Fraction(off, dgl) if dgl > 0 else Fraction(10 ** 9)
        if not dgl > off:
            nfail += 1
            if first_fail is None:
                first_fail = i
        if worst is None or ratio > worst:
            worst = ratio
    t2 = time.time()
    info.update({'shift_c': c, 'shift_over_Kmax': c / Kmax, 'scale_s': s, 'Kmax': Kmax,
                 'max_abs_R': max(max(abs(v) for v in row) for row in R),
                 'max_offdiag_over_diag': float(worst), 'rows_failing': nfail,
                 'tries': tries, 'time_float_hint_s': round(t1 - t0, 2),
                 'time_exact_s': round(t2 - t1, 2), 'engine': engine})
    if nfail:
        info['reason'] = ('exact residual not diagonally dominant in %d rows (first row %d)'
                          % (nfail, first_fail))
        return False, info
    return True, info


# ---------------------------------------------------------------------------
# Certificate loading and the full check
# ---------------------------------------------------------------------------

def load_cert(path):
    with open(path) as f:
        cert = json.load(f)
    J = Fraction(cert['J'])
    alpha = Fraction(cert['alpha'])
    sites = [tuple(int(v) for v in s) for s in cert['sites']]
    plaqs = [tuple(int(v) for v in p) for p in cert['dimer_plaquettes']]
    raw = [(int(i), int(j), Fraction(x)) for (i, j, x) in cert['couplings']]
    return cert, J, alpha, sites, plaqs, raw


def check_certificate(path, sectors=None, engine='flint', crosscheck=False,
                      tamper_hint=False):
    report = {'cert': path, 'checks': {}}
    tstart = time.time()
    cert, J, alpha, sites, plaqs, raw = load_cert(path)
    name = cert.get('name', path)
    report['name'] = name
    log('certificate %s: J = %s, alpha* = %s, %d sites, %d couplings'
        % (name, J, alpha, len(sites), len(raw)))
    log('claim: H_C - E_C >= 0 on the cluster, H = sum_t H_C(t); hence |D> is a ground '
        'state on L x L tori (L even, L > 2 diam) for 0 <= alpha <= %s' % alpha)
    require(J == 1, 'J must be 1 (got %s)' % J)
    require(alpha > 0, 'alpha must be positive')

    # (1) lattice --------------------------------------------------------
    t = time.time()
    nplaq, nsite = check_lattice_definition()
    log('(1) lattice definition: orthogonality propagation reproduces the format rule on '
        '%d dimer plaquettes; perfect dimer covering of %d sites; period 2Z^2' % (nplaq, nsite))
    n = len(sites)
    require(len(set(sites)) == n, 'repeated site')
    require(n % 2 == 0 and n > 0, 'odd number of sites')
    require(len(set(plaqs)) == len(plaqs), 'repeated plaquette')
    union = set()
    for p in plaqs:
        require(is_dimer_plaquette(p), 'plaquette %s carries no dimer' % (p,))
        u, v = dimer_of(p, orientation(p))
        union.update((u, v))
    require(union == set(sites), 'sites are not the union of the listed dimers')
    for a in sites:
        require(partner(a) in union, 'partner of %s not in cluster' % (a,))
    # my own site order: dimers sorted by plaquette, partners adjacent
    my_sites = []
    for p in sorted(plaqs):
        u, v = sorted(dimer_of(p, orientation(p)))
        my_sites += [u, v]
    pos = {s: k for k, s in enumerate(my_sites)}
    for k in range(0, n, 2):
        require(partner(my_sites[k]) == my_sites[k + 1], 'site order: partners not adjacent')
    report['checks']['lattice'] = 'ok'
    log('(1) cluster: %d sites = %d complete dimers; every partner inside (%.2f s)'
        % (n, n // 2, time.time() - t))

    # couplings
    seen = set()
    coup = []
    for (i, j, x) in raw:
        require(0 <= i < n and 0 <= j < n and i != j, 'bad coupling index (%d,%d)' % (i, j))
        key = frozenset((sites[i], sites[j]))
        require(key not in seen, 'repeated pair (%d,%d)' % (i, j))
        seen.add(key)
        coup.append((sites[i], sites[j], x))

    # (2) covering --------------------------------------------------------
    t = time.time()
    ncls, nH, bad = check_covering_classes(coup, J, alpha)
    if bad:
        for cls, got, want in bad[:5]:
            log('    class %s: sum %s, H needs %s' % (cls, got, want))
    require(not bad, 'covering identity fails in %d classes' % len(bad))
    log('(2) covering, class form: %d classes checked (all %d coupling classes of H '
        'included): dimer classes sum to J, NN classes to alpha J, all others to 0'
        % (ncls, nH))
    diam = chebyshev_diameter(sites)
    L1 = 2 * diam + 2
    for L in (L1, L1 + 2, L1 + 4):
        ok, nl, nr, nd = check_torus(sites, coup, J, alpha, L)
        require(ok, 'torus identity fails for L = %d' % L)
        log('(2) covering, torus form: L = %d: sum over %d translates equals H_torus '
            'pair by pair (%d nonzero pairs, %d dimers)' % (L, (L // 2) ** 2, nr, nd))
    report['checks']['covering'] = 'ok (%d classes; tori L=%d,%d,%d; diam=%d)' % (
        ncls, L1, L1 + 2, L1 + 4, diam)
    log('(2) done (%.2f s); Chebyshev diameter %d' % (time.time() - t, diam))

    # (3) energy ------------------------------------------------------------
    Q = 1
    for (_, _, x) in coup:
        Q = lcm(Q, x.denominator)
    qterms = []
    for (a, b, x) in coup:
        q = x * Q
        require(q.denominator == 1, 'Q scaling')
        qterms.append((bitpos(n, pos[a]), bitpos(n, pos[b]), int(q)))
    EC = Fraction(-3, 4) * sum((x for (a, b, x) in coup if partner(a) == b), Fraction(0))
    require(EC == Fraction(-3, 2) * J, 'E_C = %s, not -3/2 J' % EC)
    D = dimer_state(n)
    HD = apply_4QH(D, qterms)
    direct = Fraction(sum(HD.get(c, 0) * v for c, v in D.items()),
                      sum(v * v for v in D.values())) / (4 * Q)
    require(direct == EC, '<D|H_C|D> = %s differs from %s' % (direct, EC))
    log('(3) energy: E_C = -3/4 sum(dimer couplings) = %s = -3/2 J per unit cell; '
        '<D|H_C|D>/<D|D> = %s (exact)' % (EC, direct))
    report['checks']['energy'] = str(EC)

    # (4) eigenvector -------------------------------------------------------
    target = {c: int(4 * Q * EC) * v for c, v in D.items()}
    require(4 * Q * EC == int(4 * Q * EC), '4Q E_C not an integer')
    require(HD == target, 'H_C D != E_C D')
    log('(4) eigenvector: H_C|D_C> = E_C|D_C> exactly on all %d components of the '
        '2^%d space touched (Q = %d)' % (len(set(HD) | set(D)), n, Q))
    report['checks']['eigenvector'] = 'ok'
    c0 = -sum(q for (_, _, q) in qterms) - int(4 * Q * EC)

    # (5) PSD ---------------------------------------------------------------
    allS = list(range(n // 2 + 1))
    todo = allS if sectors is None else [S for S in allS if S in sectors]
    dims = {S: comb(n, n // 2 - S) - (comb(n, n // 2 - S - 1) if S < n // 2 else 0) for S in allS}
    require(sum((2 * S + 1) * dims[S] for S in allS) == 2 ** n, 'sector dimension count')
    log('(5) PSD: total-spin sectors S = 0..%d, multiplicities %s (sum (2S+1) d_S = 2^%d)'
        % (n // 2, [dims[S] for S in allS], n))
    psd = {}
    all_ok = True
    for S in sorted(todo, key=lambda S: dims[S]):
        ts = time.time()
        strings, vecs = hw_basis(n, S)
        t_basis = time.time() - ts
        K, N = build_K(n, S, vecs, qterms, c0)
        t_K = time.time() - ts - t_basis
        if S == 0:
            k0 = strings.index('ud' * (n // 2))
            require(dict(vecs[k0]) == D, 'basis vector for (ud)^n/2 is not D')
            require(all(v == 0 for v in K[k0]) and all(K[a][k0] == 0 for a in range(len(K))),
                    'row/column of D in K_0 not zero')
            keep = [a for a in range(len(K)) if a != k0]
            K = [array('q', [K[a][b] for b in keep]) for a in keep]
            log('    S=0: D is basis vector %d; its row and column of K_0 are exactly 0; '
                'removed' % k0)
        ok, info = psd_certify(K, 'S=%d' % S, engine=engine, tamper_hint=tamper_hint)
        info.update({'S': S, 'sector_dim_Sz': N, 'time_basis_s': round(t_basis, 2),
                     'time_K_s': round(t_K, 2), 'time_total_s': round(time.time() - ts, 2)})
        psd[S] = info
        if ok:
            log('    S=%d: block %d x %d (S^z=S space %d): positive definite PROVED; '
                'max_i sum_j|E_ij|/E_ii (j != i) = %.3e, c/Kmax = %.2e, s = %d, '
                'max|R| < 2^%d; %.1f s (basis %.1f, K %.1f, hint %.1f, exact %.1f)'
                % (S, len(K), len(K), N, info['max_offdiag_over_diag'], info['shift_over_Kmax'],
                   info['scale_s'], info['max_abs_R'].bit_length(), info['time_total_s'],
                   info['time_basis_s'], info['time_K_s'], info['time_float_hint_s'],
                   info['time_exact_s']))
        else:
            all_ok = False
            log('    S=%d: block %d x %d: NOT certified: %s' % (S, len(K), len(K),
                                                                 info.get('reason')))
            break
    report['psd'] = psd
    report['sectors_checked'] = sorted(psd)
    if crosscheck and all_ok:
        ok2, info2 = crosscheck_sz0(n, qterms, c0, D, engine)
        report['crosscheck_sz0'] = info2
        log('(5x) cross-check, S^z = 0 sector (%d x %d) with rank-one deflation of D: %s; %s'
            % (info2['dim'], info2['dim'], 'positive definite PROVED' if ok2 else
               'FAILED: ' + str(info2.get('reason')),
               'max ratio %.3e' % info2['max_offdiag_over_diag'] if ok2 else ''))
        all_ok = all_ok and ok2
    total = time.time() - tstart
    report['time_s'] = round(total, 1)
    full = sectors is None or set(todo) == set(allS)
    if all_ok and full:
        report['verdict'] = 'PASS'
    elif all_ok:
        report['verdict'] = 'PARTIAL PASS (sectors %s)' % sorted(psd)
    else:
        report['verdict'] = 'FAIL'
        report['reason'] = 'PSD not certified in sector %s (%d x %d block): %s' % (
            S, psd[S]['dim'], psd[S]['dim'], psd[S].get('reason'))
    return report


def crosscheck_sz0(n, qterms, c0, D, engine):
    """Second PSD route for small n: the whole S^z = 0 sector, M_0 + t D D^T."""
    cfgs = configs_with_ups(n, n // 2)
    index = {c: i for i, c in enumerate(cfgs)}
    N = len(cfgs)
    rows = [array('q', bytes(8 * N)) for _ in range(N)]
    for ci, c in enumerate(cfgs):
        dc = c0
        for (bi, bj, q) in qterms:
            if ((c & bi) == 0) == ((c & bj) == 0):
                dc += 2 * q
            else:
                rows[ci][index[c ^ bi ^ bj]] += 2 * q
        rows[ci][ci] += dc
    Kmax = max(rows[i][i] for i in range(N))
    t = max(1, Kmax >> (n // 2))
    sup = [(index[c], v) for c, v in D.items()]
    for (i, vi) in sup:
        for (j, vj) in sup:
            rows[i][j] += t * vi * vj
    ok, info = psd_certify(rows, 'Sz=0 deflated', engine=engine)
    info['deflation_t'] = t
    return ok, info


# ---------------------------------------------------------------------------
# Self-tests
# ---------------------------------------------------------------------------

def selftest():
    rnd = random.Random(7)
    # (a) 4 S.S = 2P - 1 from Pauli matrices, exact Gaussian integers (re, im)
    sx = [[(0, 0), (1, 0)], [(1, 0), (0, 0)]]
    sy = [[(0, 0), (0, -1)], [(0, 1), (0, 0)]]
    sz = [[(1, 0), (0, 0)], [(0, 0), (-1, 0)]]

    def cmul(a, b):
        return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])

    four = [[(0, 0)] * 4 for _ in range(4)]
    for sg in (sx, sy, sz):
        for r in range(4):
            for c in range(4):
                v = cmul(sg[r >> 1][c >> 1], sg[r & 1][c & 1])
                four[r][c] = (four[r][c][0] + v[0], four[r][c][1] + v[1])
    swap = [[1 if (r == c and r in (0, 3)) or (r, c) in ((1, 2), (2, 1)) else 0
             for c in range(4)] for r in range(4)]
    for r in range(4):
        for c in range(4):
            require(four[r][c] == (2 * swap[r][c] - (1 if r == c else 0), 0), 'Pauli identity')
    log('selftest (a): sx.sx + sy.sy + sz.sz = 2 P - 1 on two spins (exact)')
    # (b) apply_4QH against an explicit tensor-product construction, n = 6
    n = 6
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    rnd.shuffle(pairs)
    pairs = pairs[:9]
    qs = [rnd.randint(-9, 9) for _ in pairs]
    dim = 1 << n
    Hd = [[0] * dim for _ in range(dim)]
    for (i, j), q in zip(pairs, qs):
        for c in range(dim):
            si, sj = (c >> (n - 1 - i)) & 1, (c >> (n - 1 - j)) & 1
            for ti in (0, 1):
                for tj in (0, 1):
                    r = (c & ~((1 << (n - 1 - i)) | (1 << (n - 1 - j)))) | (ti << (n - 1 - i)) | (tj << (n - 1 - j))
                    v = four[2 * ti + tj][2 * si + sj]
                    Hd[r][c] += q * v[0]
    qterms = [(bitpos(n, i), bitpos(n, j), q) for (i, j), q in zip(pairs, qs)]
    for c in range(dim):
        col = apply_4QH({c: 1}, qterms)
        for r in range(dim):
            require(col.get(r, 0) == Hd[r][c], 'apply_4QH mismatch')
    log('selftest (b): swap-form operator equals the tensor-product construction, n = 6')
    # (c) highest-weight bases: counts, leading terms, S^+ v = 0
    for n in (2, 4, 6, 8, 10):
        tot = 0
        for S in range(n // 2 + 1):
            strings, vecs = hw_basis(n, S)
            tot += (2 * S + 1) * len(strings)
        require(tot == 2 ** n, 'dimension count n=%d' % n)
    log('selftest (c): HW bases for n = 2..10: independent, in ker S^+, sum (2S+1) d_S = 2^n')
    # (d) packed K equals dense B^T M B, n = 8, random couplings
    n = 8
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    qterms = [(bitpos(n, i), bitpos(n, j), rnd.randint(-50, 50)) for (i, j) in pairs if rnd.random() < 0.6]
    c0 = rnd.randint(-100, 100)
    for S in range(n // 2 + 1):
        strings, vecs = hw_basis(n, S)
        K, N = build_K(n, S, vecs, qterms, c0, chunk=3)
        for a in range(len(vecs)):
            Mv = apply_4QH(dict(vecs[a]), qterms)
            for c, v in vecs[a]:
                Mv[c] = Mv.get(c, 0) + (c0 + sum(q for (_, _, q) in qterms)) * v
            for b in range(len(vecs)):
                want = sum(Mv.get(c, 0) * v for c, v in vecs[b])
                require(K[b][a] == want, 'packed K mismatch S=%d (%d,%d)' % (S, b, a))
    log('selftest (d): packed K = B^T M B equals direct evaluation, n = 8, all S, chunked')
    # (e) psd_certify: positive and negative controls, both engines
    d = 40
    A = [[rnd.randint(-30, 30) for _ in range(d)] for _ in range(d)]
    Kp = [array('q', [sum(A[i][k] * A[j][k] for k in range(d)) + (5 if i == j else 0)
                      for j in range(d)]) for i in range(d)]
    A2 = [[rnd.randint(-30, 30) for _ in range(d - 1)] for _ in range(d)]
    Kn = [array('q', [sum(A2[i][k] * A2[j][k] for k in range(d - 1)) - (1 if i == j else 0)
                      for j in range(d)]) for i in range(d)]
    engines = ['stdlib'] + (['flint'] if HAVE_FLINT else [])
    for eng in engines:
        okp, _ = psd_certify(Kp, 'pos', engine=eng)
        okn, infn = psd_certify(Kn, 'neg', engine=eng)
        okt, inft = psd_certify(Kp, 'pos-tampered-hint', engine=eng, tamper_hint=True)
        require(okp and not okn and not okt, 'psd_certify controls (%s)' % eng)
    log('selftest (e): A A^T + 5I proved PD; rank-deficient A A^T - I rejected (%s); '
        'corrupted hint rejected; engines %s' % (infn.get('reason'), engines))
    # (f) lattice
    nplaq, nsite = check_lattice_definition()
    log('selftest (f): lattice definition consistent (%d plaquettes, %d sites)' % (nplaq, nsite))
    log('SELFTEST PASS')
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cert', nargs='?')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--sectors', default=None)
    ap.add_argument('--engine', default=None, choices=['flint', 'stdlib'])
    ap.add_argument('--crosscheck', action='store_true')
    ap.add_argument('--tamper-hint', action='store_true')
    ap.add_argument('--json', default=None)
    args = ap.parse_args()
    log('checker2.py; Python %s; python-flint %s; %s' % (
        platform.python_version(), flint.__version__ if HAVE_FLINT else 'absent', platform.platform()))
    if args.selftest:
        try:
            selftest()
        except CheckFail as e:
            log('SELFTEST FAIL:', e)
            sys.exit(1)
        sys.exit(0)
    engine = args.engine or ('flint' if HAVE_FLINT else 'stdlib')
    require(engine != 'flint' or HAVE_FLINT, 'python-flint not available')
    sectors = None if args.sectors is None else {int(v) for v in args.sectors.split(',')}
    try:
        rep = check_certificate(args.cert, sectors=sectors, engine=engine,
                                crosscheck=args.crosscheck, tamper_hint=args.tamper_hint)
    except CheckFail as e:
        rep = {'cert': args.cert, 'verdict': 'FAIL', 'reason': str(e),
               'time_s': round(time.time() - T0, 1)}
    except Exception as e:  # malformed input or any unexpected error: never a PASS
        rep = {'cert': args.cert, 'verdict': 'FAIL',
               'reason': 'error %s: %s' % (type(e).__name__, e),
               'time_s': round(time.time() - T0, 1)}
    with open(args.cert, 'rb') as f:
        rep['sha256'] = hashlib.sha256(f.read()).hexdigest()
    rep['engine'] = engine
    if args.json:
        with open(args.json, 'a') as f:
            f.write(json.dumps(rep, default=str) + '\n')
    log('VERDICT %s: %s%s  (%.1f s)' % (rep.get('name', args.cert), rep['verdict'],
                                         '' if rep['verdict'] != 'FAIL' else ' -- ' + rep.get('reason', ''),
                                         rep['time_s']))
    sys.exit(0 if rep['verdict'] in ('PASS',) or rep['verdict'].startswith('PARTIAL') else 1)


if __name__ == '__main__':
    main()
