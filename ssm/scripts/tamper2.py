#!/usr/bin/env python3
"""
tamper2.py -- build tampered certificates from a valid one and run checker2.py
on each.  Every tampered certificate must be rejected (exit code 1, verdict
FAIL); the stage named in the rejection is recorded and compared with the
stage the tampering is designed to break.

Usage:  python3 -I tamper2.py CERT.json OUTDIR [--skip-psd-only]

The tampered certificates are written to OUTDIR as JSON.  The constructions use
the certificate format's own dimer rule (plaquette (x,y), x+y even: dimer
(x,y)-(x+1,y+1) if x even, (x+1,y)-(x,y+1) if x odd), not checker2's code.
"""

import sys
import os
import json
import copy
import time
import subprocess
from fractions import Fraction
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))


def fmt_dimer(p):
    x, y = p
    return ((x, y), (x + 1, y + 1)) if x % 2 == 0 else ((x + 1, y), (x, y + 1))


def pclass(a, b):
    k1 = ((a[0] % 2, a[1] % 2), (b[0] - a[0], b[1] - a[1]))
    k2 = ((b[0] % 2, b[1] % 2), (a[0] - b[0], a[1] - b[1]))
    return min(k1, k2)


def build(cert):
    sites = [tuple(s) for s in cert['sites']]
    idx = {s: k for k, s in enumerate(sites)}
    dimers = [fmt_dimer(tuple(p)) for p in cert['dimer_plaquettes']]
    dimer_pairs = {frozenset((idx[u], idx[v])) for (u, v) in dimers}
    return sites, idx, dimers, dimer_pairs


def tampered(cert):
    out = []
    alpha = Fraction(cert['alpha'])
    sites, idx, dimers, dimer_pairs = build(cert)

    t = copy.deepcopy(cert)
    t['alpha'] = str(alpha + Fraction(1, 1000))
    out.append(('alpha_raised_1_1000', t, 'covering',
                'alpha field raised by 1/1000, couplings unchanged'))

    t = copy.deepcopy(cert)
    i, j, x = t['couplings'][0]
    t['couplings'][0] = [i, j, str(Fraction(x) + Fraction(1, 1024))]
    out.append(('one_coupling_changed', t, 'covering',
                'coupling (%d,%d) changed by +1/1024' % (i, j)))

    t = copy.deepcopy(cert)
    k = max(range(len(t['couplings'])), key=lambda m: abs(Fraction(t['couplings'][m][2])))
    i, j, x = t['couplings'].pop(k)
    out.append(('one_coupling_deleted', t, 'covering',
                'coupling (%d,%d) = %s deleted' % (i, j, x)))

    t = copy.deepcopy(cert)
    s = t['sites'][3]
    occupied = set(sites)
    for mv in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1)):
        if (s[0] + mv[0], s[1] + mv[1]) not in occupied:
            break
    t['sites'][3] = [s[0] + mv[0], s[1] + mv[1]]
    out.append(('site_moved', t, 'lattice',
                'site 3 moved by %s to an empty lattice site' % (mv,)))

    t = copy.deepcopy(cert)
    p = tuple(t['dimer_plaquettes'][0])
    u, v = fmt_dimer(p)
    shift = (20, 0)
    t['dimer_plaquettes'][0] = [p[0] + shift[0], p[1] + shift[1]]
    for site in (u, v):
        k = idx[site]
        t['sites'][k] = [site[0] + shift[0], site[1] + shift[1]]
    out.append(('dimer_translated', t, 'covering',
                'dimer of plaquette %s and both its sites translated by %s (still a valid '
                'cluster of complete dimers)' % (p, shift)))

    # covering-preserving change that breaks the eigenvector: move eps between two
    # listed pairs of one class whose pairs are not dimer bonds
    t = copy.deepcopy(cert)
    bycls = defaultdict(list)
    for m, (i, j, x) in enumerate(t['couplings']):
        if frozenset((i, j)) in dimer_pairs:
            continue
        bycls[pclass(sites[i], sites[j])].append(m)
    cands = sorted((c for c in bycls if len(bycls[c]) >= 2),
                   key=lambda c: (abs(c[1][0]) + abs(c[1][1]) != 1, c))
    cls = cands[0]
    m1, m2 = bycls[cls][0], bycls[cls][1]
    eps = Fraction(1, 64)
    i1, j1, x1 = t['couplings'][m1]
    i2, j2, x2 = t['couplings'][m2]
    t['couplings'][m1] = [i1, j1, str(Fraction(x1) - eps)]
    t['couplings'][m2] = [i2, j2, str(Fraction(x2) + eps)]
    out.append(('covering_preserving_eigvec_break', t, 'eigenvector',
                '1/64 moved from pair (%d,%d) to pair (%d,%d), same class %s' %
                (i1, j1, i2, j2, cls)))

    # valid decomposition at alpha + 1/50 that is not PSD:
    # x' = r x - (r - 1) x0, r = alpha'/alpha, x0 = dimer-only decomposition of H(0)
    # with weight J/m_k on each cluster dimer of class k
    t = copy.deepcopy(cert)
    a2 = alpha + Fraction(1, 50)
    r = a2 / alpha
    J = Fraction(cert['J'])
    mcount = defaultdict(int)
    for p in cert['dimer_plaquettes']:
        mcount[p[0] % 2] += 1
    x0 = {}
    for p, (u, v) in zip(cert['dimer_plaquettes'], dimers):
        x0[frozenset((idx[u], idx[v]))] = J / mcount[p[0] % 2]
    newc = {}
    for (i, j, x) in cert['couplings']:
        newc[frozenset((i, j))] = [i, j, r * Fraction(x)]
    for key, w in x0.items():
        if key in newc:
            newc[key][2] -= (r - 1) * w
        else:
            i, j = sorted(key)
            newc[key] = [i, j, -(r - 1) * w]
    t['alpha'] = str(a2)
    t['couplings'] = [[i, j, str(x)] for (i, j, x) in newc.values()]
    out.append(('rescaled_to_alpha_plus_1_50', t, 'psd',
                'consistent decomposition at alpha + 1/50 = %s: covering, energy and '
                'eigenvector all hold, only PSD can fail' % a2))
    return out


def run_checker(path, extra=()):
    t0 = time.time()
    p = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'checker2.py'), path] + list(extra),
                       capture_output=True, text=True)
    dt = time.time() - t0
    lines = p.stdout.strip().splitlines()
    verdict = [ln for ln in lines if 'VERDICT' in ln]
    return p.returncode, (verdict[-1] if verdict else '(no verdict line)'), dt, p.stdout


STAGES = [
    ('lattice', ('union of the listed dimers', 'partner of', 'repeated site',
                 'repeated plaquette', 'carries no dimer', 'odd number of sites', 'lies on')),
    ('covering', ('covering identity fails', 'torus identity fails', 'not injective on the')),
    ('energy', ('e_c = ', '<d|h_c|d> = ')),
    ('eigenvector', ('h_c d != e_c d',)),
    ('psd', ('psd not certified',)),
]


def stage_of(verdict_line):
    v = verdict_line.lower()
    for stage, keys in STAGES:
        if any(k in v for k in keys):
            return stage
    return 'other'


def main():
    cert_path, outdir = sys.argv[1], sys.argv[2]
    skip_psd_only = '--skip-psd-only' in sys.argv
    os.makedirs(outdir, exist_ok=True)
    with open(cert_path) as f:
        cert = json.load(f)
    name = cert.get('name', 'cert')
    rows = []
    allok = True
    cases = tampered(cert)
    for (tag, t, expect, desc) in cases:
        if skip_psd_only and expect == 'psd':
            continue
        path = os.path.join(outdir, '%s__%s.json' % (name, tag))
        with open(path, 'w') as f:
            json.dump(t, f, indent=1)
        rc, verdict, dt, _ = run_checker(path)
        got = stage_of(verdict)
        ok = (rc == 1 and 'FAIL' in verdict and got == expect)
        allok &= ok
        rows.append((tag, expect, got, rc, ok, dt, desc, verdict))
        print('%-34s expect %-11s got %-11s exit %d  %s  (%.1f s)' %
              (tag, expect, got, rc, 'REJECTED as designed' if ok else 'PROBLEM', dt), flush=True)
        print('    %s' % desc, flush=True)
        print('    %s' % verdict.split('] ', 1)[-1], flush=True)
    # corrupted floating-point hint on the valid certificate (checker2 --tamper-hint)
    rc, verdict, dt, _ = run_checker(cert_path, ['--tamper-hint'])
    got = stage_of(verdict)
    ok = (rc == 1 and 'FAIL' in verdict and got == 'psd')
    allok &= ok
    print('%-34s expect %-11s got %-11s exit %d  %s  (%.1f s)' %
          ('psd_hint_corrupted', 'psd', got, rc, 'REJECTED as designed' if ok else 'PROBLEM', dt),
          flush=True)
    print('    valid certificate, but one entry of checker2\'s own integer factor R is '
          'perturbed by about R_ii/64', flush=True)
    print('    %s' % verdict.split('] ', 1)[-1], flush=True)
    # control: the certificate's psd and group fields are not used by checker2
    t = copy.deepcopy(cert)
    t['psd'] = {'k': 1, 'tD': 0, 'c': [0]}
    t['group'] = [list(range(len(cert['sites'])))[::-1]]
    path = os.path.join(outdir, '%s__control_unused_fields_altered.json' % name)
    with open(path, 'w') as f:
        json.dump(t, f, indent=1)
    rc, verdict, dt, _ = run_checker(path, ['--sectors', '0'])
    print('%-34s control: psd and group fields replaced by junk; checker2 does not read '
          'them; exit %d (%.1f s, sector 0 only)' % ('control_unused_fields', rc, dt), flush=True)
    print('    %s' % verdict.split('] ', 1)[-1], flush=True)
    print('TAMPER SUMMARY %s: %s' % (name, 'ALL REJECTED AS DESIGNED' if allok else 'PROBLEM'),
          flush=True)
    sys.exit(0 if allok else 1)


if __name__ == '__main__':
    main()
