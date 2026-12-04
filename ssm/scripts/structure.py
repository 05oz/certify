#!/usr/bin/env python3
"""Structure tabulation for one Shastry-Sutherland cluster certificate (JSON).

NOT a checker of the bound: there is no positivity (PSD) step here.  Written 2026-11-11 for the
note (note.md), from the definitions in note.md section 1, without reusing check_ssm.py.
Standard library only, exact Fraction arithmetic.  Reads the JSON named on the command line,
prints only, writes nothing, no network.

It reports:
  (a) cluster size, dimers (every site's partner must be in the cluster), diam(C) as defined in
      note.md (largest coordinate extent of the site set);
  (b) the couplings by pair type (dimer bond, square-lattice bond, other pair) and the pair
      classes modulo T = 2Z x 2Z: every dimer class must sum to 1 (J = 1), every square-lattice
      class to alpha, every other class to 0; it lists how many "other" classes carry nonzero
      entries (the terms that cancel over translates);
  (c) E_C = -3/4 * (sum of the dimer couplings);
  (d) for every two distinct dimers {a,b}, {c,e} of the cluster, the cross difference
      x_ac + x_be - x_ae - x_bc, which must vanish for |D_C> to be an eigenvector (note.md 3.2);
  (e) the torus identity sum_t H_C(t) = H_L, pair by pair, for the even L from 2*diam+2 to
      2*diam+8, with a check that the cluster sites stay distinct on the torus.
"""
import sys
import json
from fractions import Fraction


def partner(p):
    # dimer plaquettes [x,x+1]x[y,y+1] with x+y even; diagonal dimer if x even, anti-diagonal if odd
    X, Y = p
    found = []
    for sx, sy in ((X, Y), (X - 1, Y - 1), (X - 1, Y), (X, Y - 1)):
        if (sx + sy) % 2 != 0:
            continue
        if sx % 2 == 0:
            a, b = (sx, sy), (sx + 1, sy + 1)
        else:
            a, b = (sx + 1, sy), (sx, sy + 1)
        if p == a:
            found.append(b)
        elif p == b:
            found.append(a)
    if len(found) != 1:
        raise SystemExit('lattice definition error at %s' % (p,))
    return found[0]


def pair_type(p, q):
    if partner(p) == q:
        return 'dimer'
    if abs(p[0] - q[0]) + abs(p[1] - q[1]) == 1:
        return 'square'
    return 'other'


def pair_class(p, q):
    # unordered pair modulo translations by 2Z x 2Z: (parity of one end, displacement), canonical
    c1 = ((p[0] % 2, p[1] % 2), (q[0] - p[0], q[1] - p[1]))
    c2 = ((q[0] % 2, q[1] % 2), (p[0] - q[0], p[1] - q[1]))
    return min(c1, c2)


def main(path):
    cert = json.load(open(path))
    alpha = Fraction(cert['alpha'])
    J = Fraction(cert['J'])
    sites = [tuple(int(c) for c in p) for p in cert['sites']]
    n = len(sites)
    index = {p: i for i, p in enumerate(sites)}
    assert len(index) == n, 'repeated site'
    x = {}
    for i, j, v in cert['couplings']:
        i, j = int(i), int(j)
        key = (min(i, j), max(i, j))
        assert i != j and key not in x, 'bad or duplicate pair'
        x[key] = Fraction(v)
    print('cert %s: alpha = %s, J = %s, n = %d sites, %d couplings listed (%d nonzero)'
          % (cert.get('name'), alpha, J, n, len(x), sum(1 for v in x.values() if v != 0)))

    # (a) dimers and diam
    dimers = []
    for i, p in enumerate(sites):
        q = partner(p)
        if q not in index:
            raise SystemExit('site %s has its partner outside the cluster' % (p,))
        if i < index[q]:
            dimers.append((i, index[q]))
    xs = [p[0] for p in sites]
    ys = [p[1] for p in sites]
    diam = max(max(xs) - min(xs), max(ys) - min(ys))
    print('(a) %d dimers %s' % (len(dimers), dimers))
    print('    x range [%d, %d], y range [%d, %d]; diam(C) = %d; covered tori: L even, L > %d'
          % (min(xs), max(xs), min(ys), max(ys), diam, 2 * diam))

    # (b) pair types and classes
    by_type = {'dimer': 0, 'square': 0, 'other': 0}
    classes = {}
    for (i, j), v in x.items():
        p, q = sites[i], sites[j]
        t = pair_type(p, q)
        if v != 0:
            by_type[t] += 1
        k = pair_class(p, q)
        tot, cnt, tt = classes.get(k, (Fraction(0), 0, t))
        assert tt == t, 'pair type not constant on a class'
        classes[k] = (tot + v, cnt + 1, t)
    print('(b) nonzero couplings by pair type: dimer bonds %d, square-lattice bonds %d, other pairs %d'
          % (by_type['dimer'], by_type['square'], by_type['other']))
    want = {'dimer': J, 'square': alpha, 'other': Fraction(0)}
    bad = [k for k, (tot, cnt, t) in classes.items() if tot != want[t]]
    ncls = {'dimer': 0, 'square': 0, 'other': 0}
    nmulti = {'dimer': 0, 'square': 0, 'other': 0}
    for k, (tot, cnt, t) in classes.items():
        ncls[t] += 1
        if cnt > 1:
            nmulti[t] += 1
    print('    classes met by the cluster: dimer %d (of 2), square-lattice %d (of 8), other %d'
          % (ncls['dimer'], ncls['square'], ncls['other']))
    print('    classes holding more than one cluster pair: dimer %d, square-lattice %d, other %d'
          % (nmulti['dimer'], nmulti['square'], nmulti['other']))
    print('    class sums: %s' % ('all as required (dimer 1, square-lattice alpha, other 0)'
                                   if not bad and ncls['dimer'] == 2 and ncls['square'] == 8
                                   else 'MISMATCH %s' % bad))
    maxdisp = max(max(abs(sites[j][0] - sites[i][0]), abs(sites[j][1] - sites[i][1]))
                  for (i, j), v in x.items() if v != 0)
    print('    largest coordinate displacement over pairs with nonzero weight: %d' % maxdisp)

    # (c) energy
    EC = Fraction(-3, 4) * sum(x.get(d, Fraction(0)) for d in dimers)
    print('(c) E_C = -3/4 * (sum of dimer couplings) = %s' % EC)

    # (d) cross differences between dimers
    nonzero_blocks = 0
    failures = 0
    for s in range(len(dimers)):
        for t in range(s + 1, len(dimers)):
            a, b = dimers[s]
            c, e = dimers[t]
            def g(i, j):
                return x.get((min(i, j), max(i, j)), Fraction(0))
            vals = (g(a, c), g(a, e), g(b, c), g(b, e))
            if any(v != 0 for v in vals):
                nonzero_blocks += 1
            if g(a, c) + g(b, e) - g(a, e) - g(b, c) != 0:
                failures += 1
    npairs = len(dimers) * (len(dimers) - 1) // 2
    print('(d) dimer pairs %d, with some nonzero coupling %d; cross difference nonzero for %d pairs'
          % (npairs, nonzero_blocks, failures))

    # (e) torus identity at several even L in the covered range
    for L in range(2 * diam + 2, 2 * diam + 9, 2):
        if len({(p[0] % L, p[1] % L) for p in sites}) != n:
            print('(e) L = %d: cluster sites collide on the torus' % L)
            continue
        tot = {}
        for tx in range(0, L, 2):
            for ty in range(0, L, 2):
                for (i, j), v in x.items():
                    p = ((sites[i][0] + tx) % L, (sites[i][1] + ty) % L)
                    q = ((sites[j][0] + tx) % L, (sites[j][1] + ty) % L)
                    key = (min(p, q), max(p, q))
                    tot[key] = tot.get(key, Fraction(0)) + v
        HL = {}
        for X in range(L):
            for Y in range(L):
                p = (X, Y)
                q = partner(p)
                q = (q[0] % L, q[1] % L)
                if p < q:
                    HL[(p, q)] = HL.get((p, q), Fraction(0)) + J
                for r in (((X + 1) % L, Y), (X, (Y + 1) % L)):
                    key = (min(p, r), max(p, r))
                    HL[key] = HL.get(key, Fraction(0)) + alpha
        mism = sum(1 for k in set(tot) | set(HL) if tot.get(k, Fraction(0)) != HL.get(k, Fraction(0)))
        print('(e) L = %2d: %3d translates, %4d torus pairs with nonzero H_L coefficient; mismatching pairs: %d; '
              '(L/2)^2 * E_C = %s, -3/8 * L^2 = %s'
              % (L, (L // 2) ** 2, sum(1 for v in HL.values() if v != 0), mism,
                 (L // 2) ** 2 * EC, Fraction(-3, 8) * L * L))


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('usage: structure.py cert.json')
        sys.exit(2)
    main(sys.argv[1])
