#!/usr/bin/env python3
# Independent cross-check of a check_ssm certificate (written 2026-11-11).  NOT a certificate:
# the spectrum part is floating point.  Written from the definitions, without reusing the checker.
#   (a) lattice sanity: one dimer partner per site, diagonal dimers, period 2 in x and y, and every
#       square-lattice bond in exactly one dimer triangle (the property that makes |D> an eigenstate);
#   (b) exact (Fraction) torus covering identity at the smallest torus the note covers
#       (L = 2*diam + 2) and at 2*diam + 4, plus informational sizes below the stated range;
#   (c) float64 H_C - E_C on the S^z = 0 sector, the residual of |D_C>, and the lowest eigenvalues
#       on the orthogonal complement of |D_C> (Lanczos with full reorthogonalisation; dense
#       eigvalsh as well when the sector dimension is at most 4000).
# Reads only the JSON named on the command line. Prints only. No network, no file writes.
import sys, json, time
from fractions import Fraction
import numpy as np


def partner(p):
    X, Y = p
    out = []
    for sx, sy in ((X, Y), (X - 1, Y), (X, Y - 1), (X - 1, Y - 1)):
        if (sx + sy) % 2:
            continue
        a, b = ((sx, sy), (sx + 1, sy + 1)) if sx % 2 == 0 else ((sx + 1, sy), (sx, sy + 1))
        if p == a: out.append(b)
        elif p == b: out.append(a)
    if len(out) != 1:
        raise SystemExit('lattice: site %s has %d partners' % (p, len(out)))
    return out[0]


def nn(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1]) == 1


def lattice_sanity(R=8):
    for X in range(-R, R + 1):
        for Y in range(-R, R + 1):
            p = (X, Y); q = partner(p)
            assert partner(q) == p
            assert abs(q[0] - p[0]) == 1 and abs(q[1] - p[1]) == 1, 'dimer not diagonal'
            for t in ((2, 0), (0, 2)):
                assert partner((X + t[0], Y + t[1])) == (q[0] + t[0], q[1] + t[1]), 'not 2-periodic'
            for r in ((X + 1, Y), (X, Y + 1)):
                # bond (p, r): exactly one of the two triangles p-r-partner(r), r-p-partner(p) exists
                t1 = nn(p, partner(r)); t2 = nn(r, partner(p))
                assert t1 + t2 == 1, 'J-prime bond %s-%s not in exactly one dimer triangle' % (p, r)
    return True


def torus_identity(sites, x, L, alpha):
    if len({(p[0] % L, p[1] % L) for p in sites}) != len(sites):
        return False, 'cluster sites collide on the torus (not embedded)'
    tot = {}
    for tx in range(0, L, 2):
        for ty in range(0, L, 2):
            for (i, j), v in x.items():
                p = ((sites[i][0] + tx) % L, (sites[i][1] + ty) % L)
                q = ((sites[j][0] + tx) % L, (sites[j][1] + ty) % L)
                if p == q:
                    return False, 'pair wraps onto one site'
                k = (min(p, q), max(p, q))
                tot[k] = tot.get(k, Fraction(0)) + v
    want = {}
    for X in range(L):
        for Y in range(L):
            p = (X, Y); q = partner(p); q = (q[0] % L, q[1] % L)
            k = (min(p, q), max(p, q)); want[k] = want.get(k, Fraction(0)) + Fraction(1, 2)  # each dimer seen twice
            for r in (((X + 1) % L, Y), (X, (Y + 1) % L)):
                k = (min(p, r), max(p, r)); want[k] = want.get(k, Fraction(0)) + alpha
    bad = [k for k in set(tot) | set(want) if tot.get(k, Fraction(0)) != want.get(k, Fraction(0))]
    return (not bad), ('%d mismatching torus pairs' % len(bad) if bad else 'identity holds')


def lanczos_deflated(matvec, n, d, m, seed=12345):
    rng = np.random.default_rng(seed)
    v = rng.standard_normal(n); v -= d * (d @ v); v /= np.linalg.norm(v)
    V = np.zeros((m + 1, n)); a = np.zeros(m); b = np.zeros(m)
    V[0] = v
    mm = m
    for j in range(m):
        w = matvec(V[j])
        w -= d * (d @ w)
        a[j] = V[j] @ w
        w -= a[j] * V[j]
        if j: w -= b[j - 1] * V[j - 1]
        for _ in range(2):
            w -= V[:j + 1].T @ (V[:j + 1] @ w)
            w -= d * (d @ w)
        b[j] = np.linalg.norm(w)
        if b[j] < 1e-10:
            mm = j + 1; break
        V[j + 1] = w / b[j]
    T = np.diag(a[:mm]) + np.diag(b[:mm - 1], 1) + np.diag(b[:mm - 1], -1)
    th, S = np.linalg.eigh(T)
    res = np.abs(b[mm - 1] * S[-1, :])
    return th, res, mm


def main(path, m_lanczos):
    t0 = time.time()
    cert = json.load(open(path))
    alpha = Fraction(cert['alpha'])
    sites = [tuple(map(int, p)) for p in cert['sites']]
    n = len(sites); idx = {p: i for i, p in enumerate(sites)}
    x = {}
    for i, j, v in cert['couplings']:
        x[(min(int(i), int(j)), max(int(i), int(j)))] = Fraction(v)
    print('cert %s: alpha = %s (%.6f), %d spins, %d nonzero couplings' % (cert.get('name'), alpha, float(alpha), n, len(x)))
    print('(a) lattice sanity on a 17x17 window:', 'OK' if lattice_sanity() else 'FAIL')
    dimers = sorted({(min(i, idx[partner(p)]), max(i, idx[partner(p)])) for i, p in enumerate(sites)})
    assert len(dimers) * 2 == n, 'cluster is not a union of complete dimers'
    EC = Fraction(-3, 4) * sum(x.get(dm, Fraction(0)) for dm in dimers)
    print('    dimers in cluster: %d; E_C = -3/4 * sum(dimer couplings) = %s' % (len(dimers), EC))
    xs = [p[0] for p in sites]; ys = [p[1] for p in sites]
    diam = max(max(xs) - min(xs), max(ys) - min(ys))
    print('(b) diam (max coordinate extent) = %d; range in the note: L even, L > %d' % (diam, 2 * diam))
    for L in sorted({max(4, 2 * diam - 4), max(4, 2 * diam - 2), 2 * diam, 2 * diam + 2, 2 * diam + 4}):
        ok, msg = torus_identity(sites, x, L, alpha)
        tag = 'covered' if L > 2 * diam else 'outside stated range, info only'
        print('    torus %2dx%-2d (%s): %s' % (L, L, tag, msg))
    # (c) float Hamiltonian on S^z = 0
    states = np.array([s for s in range(1 << n) if bin(s).count('1') == n // 2], dtype=np.int64)
    dim = len(states)
    bits = ((states[:, None] >> np.arange(n)[None, :]) & 1).astype(np.int8)
    diag = np.full(dim, -float(EC))
    rows, cols, vals = [], [], []
    for (i, j), v in x.items():
        fv = float(v)
        same = bits[:, i] == bits[:, j]
        diag += np.where(same, 0.25 * fv, -0.25 * fv)
        src = np.nonzero(~same)[0]
        dst = np.searchsorted(states, states[src] ^ ((1 << i) | (1 << j)))
        rows.append(src); cols.append(dst); vals.append(np.full(len(src), 0.5 * fv))
    rows = np.concatenate(rows); cols = np.concatenate(cols); vals = np.concatenate(vals)

    def mv(v):
        return diag * v + np.bincount(rows, weights=vals * v[cols], minlength=dim)

    # |D_C>: singlet (|up,dn> - |dn,up>) on each dimer (a, b), a < b
    Dv = np.zeros(dim)
    for ch in range(1 << len(dimers)):
        s = 0; sg = 1.0
        for t, (a_, b_) in enumerate(dimers):
            if (ch >> t) & 1: s |= 1 << a_
            else: s |= 1 << b_; sg = -sg
        Dv[np.searchsorted(states, s)] = sg
    d = Dv / np.linalg.norm(Dv)
    print('(c) S^z=0 sector dim %d, %d off-diagonal entries; ||(H_C - E_C) D|| / ||D|| = %.2e'
          % (dim, len(rows), np.linalg.norm(mv(d))))
    gap_cert = cert.get('float_info', {}).get('gap_float')
    if dim <= 4000:
        Hd = np.zeros((dim, dim)); Hd[np.arange(dim), np.arange(dim)] = diag
        np.add.at(Hd, (rows, cols), vals)
        w_all = np.linalg.eigvalsh(Hd)
        w_def = np.linalg.eigvalsh(Hd + 50.0 * np.outer(d, d))
        del Hd
        print('    dense: lowest eigenvalues of H_C - E_C on S^z=0:', np.array2string(w_all[:4], precision=8))
        print('    dense: lowest on the complement of D (D lifted by 50):', np.array2string(w_def[:4], precision=8))
    th, res, mm = lanczos_deflated(mv, dim, d, m_lanczos)
    print('    Lanczos (%d steps, D deflated): lowest Ritz values %s, residuals %s'
          % (mm, np.array2string(th[:4], precision=8), np.array2string(res[:4], precision=1)))
    print('    float gap recorded in the certificate: %s' % gap_cert)
    print('    elapsed %.1f s' % (time.time() - t0))


if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 400)
