#!/usr/bin/env python3
"""Standard-library detector-error-model (DEM) derivation from a stim circuit file.

No stim. Supports the instruction subset used by the Tesseract BB circuits:
QUBIT_COORDS, R, RX, M(p), MX(p), MR, H, CZ, CX/CNOT, X_ERROR, Z_ERROR, Y_ERROR,
DEPOLARIZE1, DEPOLARIZE2, DETECTOR, OBSERVABLE_INCLUDE, SHIFT_COORDS, TICK,
REPEAT n { ... }.

Method: backward Pauli sensitivity propagation. For every qubit q we keep two
Python-int bitmasks AX[q], AZ[q] over (detectors + observables): bit b of AX[q]
is set iff an X error on q at the current point of the circuit flips detector b
(or observable b-ND).  Going backwards: a Z-measurement of q producing record r
does AX[q] ^= mask(r); a reset clears; H swaps; CZ(a,b): AX[a]^=AZ[b],
AX[b]^=AZ[a]; CX(c,t): AX[c]^=AX[t], AZ[t]^=AZ[c].  Every elementary fault
(each non-identity Pauli of each DEPOLARIZE1/2, each X/Z/Y_ERROR, each
measurement flip) contributes the mask of the detectors/observables it flips.
Determinism of every detector/observable is checked on the fly: at every
Z-reset, Z-measurement and at the circuit start the detector's back-propagated
operator must commute with Z (AZ bit clear); at X-type ones with X.
"""
import re

class CircuitError(Exception):
    pass

_tok_re = re.compile(r'^([A-Z_0-9]+)(\(([^)]*)\))?\s*(.*)$')

def parse(text):
    lines = [l.split('#')[0].strip() for l in text.splitlines()]
    pos = [0]
    def block():
        out = []
        while pos[0] < len(lines):
            l = lines[pos[0]]; pos[0] += 1
            if not l:
                continue
            if l == '}':
                return out
            m = _tok_re.match(l)
            if not m:
                raise CircuitError('bad line: ' + l)
            name, args, rest = m.group(1), m.group(3), m.group(4)
            if name == 'REPEAT':
                rest = rest.strip()
                if not rest.endswith('{'):
                    raise CircuitError('bad REPEAT')
                n = int(rest[:-1].strip())
                body = block()
                out.append(('REPEAT', n, body))
                continue
            a = [float(x) for x in args.split(',')] if args else []
            out.append((name, a, rest.split()))
        return out
    prog = block()
    return prog

def flatten(prog):
    flat = []
    def rec(p):
        for ins in p:
            if ins[0] == 'REPEAT':
                for _ in range(ins[1]):
                    rec(ins[2])
            else:
                flat.append(ins)
    rec(prog)
    return flat

MEAS_Z = {'M', 'MZ', 'MR', 'MRZ'}
MEAS_X = {'MX', 'MRX'}
RESET_Z = {'R', 'RZ'}
RESET_X = {'RX'}
IGNORED = {'QUBIT_COORDS', 'TICK', 'SHIFT_COORDS'}

def derive(text):
    """Return dict with num_detectors, num_observables, det_coords, and
    'faults': list of (mask, label) for every elementary fault, where mask is an
    int: bits 0..ND-1 detectors, bits ND.. observables."""
    flat = flatten(parse(text))
    # forward pass: assign measurement records, detectors, observables, coords
    nrec = 0
    rec_of = []          # per instruction: list of record indices of its measurements
    dets = []            # list of lists of records
    det_coords = []
    obs = {}
    shift = [0.0] * 8
    nq = 0
    for ins in flat:
        name, a, t = ins
        recs = None
        if name in MEAS_Z or name in MEAS_X:
            recs = []
            for q in t:
                recs.append(nrec); nrec += 1
        elif name == 'DETECTOR':
            rr = []
            for x in t:
                m = re.match(r'^rec\[-(\d+)\]$', x)
                if not m:
                    raise CircuitError('bad detector target ' + x)
                k = int(m.group(1))
                if k > nrec:
                    raise CircuitError('rec out of range')
                rr.append(nrec - k)
            dets.append(rr)
            det_coords.append(tuple(a[i] + shift[i] for i in range(len(a))))
        elif name == 'OBSERVABLE_INCLUDE':
            i = int(a[0])
            for x in t:
                m = re.match(r'^rec\[-(\d+)\]$', x)
                if not m:
                    raise CircuitError('bad observable target ' + x)
                obs.setdefault(i, []).append(nrec - int(m.group(1)))
        elif name == 'SHIFT_COORDS':
            for i in range(len(a)):
                shift[i] += a[i]
        rec_of.append(recs)
        if name not in ('DETECTOR', 'OBSERVABLE_INCLUDE', 'SHIFT_COORDS', 'TICK'):
            for x in t:
                if x.isdigit():
                    nq = max(nq, int(x) + 1)
    ND = len(dets)
    NO = (max(obs) + 1) if obs else 0
    recmask = [0] * nrec
    for d, rr in enumerate(dets):
        for r in rr:
            recmask[r] ^= (1 << d)
    for i, rr in obs.items():
        for r in rr:
            recmask[r] ^= (1 << (ND + i))
    AX = [0] * nq
    AZ = [0] * nq
    faults = []
    for idx in range(len(flat) - 1, -1, -1):
        name, a, t = flat[idx]
        if name in IGNORED or name in ('DETECTOR', 'OBSERVABLE_INCLUDE'):
            continue
        qs = [int(x) for x in t]
        if name in MEAS_Z or name in MEAS_X:
            recs = rec_of[idx]
            p = a[0] if a else 0.0
            for j in range(len(qs) - 1, -1, -1):
                q = qs[j]; r = recs[j]
                if name in ('MR', 'MRZ', 'MRX'):
                    # reset happens after the measurement: errors after M not seen
                    if (name == 'MRX' and AX[q]) or (name != 'MRX' and AZ[q]):
                        raise CircuitError('nondeterministic detector at reset')
                    AX[q] = 0; AZ[q] = 0
                if name in MEAS_Z:
                    if AZ[q]:
                        raise CircuitError('nondeterministic detector at Z measurement')
                    AX[q] ^= recmask[r]
                else:
                    if AX[q]:
                        raise CircuitError('nondeterministic detector at X measurement')
                    AZ[q] ^= recmask[r]
                if p > 0:
                    faults.append((recmask[r], ('MFLIP', idx, q)))
        elif name in RESET_Z or name in RESET_X:
            for q in qs:
                if name in RESET_Z and AZ[q]:
                    raise CircuitError('nondeterministic detector at Z reset')
                if name in RESET_X and AX[q]:
                    raise CircuitError('nondeterministic detector at X reset')
                AX[q] = 0; AZ[q] = 0
        elif name == 'H':
            for q in qs:
                AX[q], AZ[q] = AZ[q], AX[q]
        elif name == 'CZ':
            if len(qs) % 2:
                raise CircuitError('odd CZ')
            for j in range(0, len(qs), 2):
                u, v = qs[j], qs[j + 1]
                AX[u] ^= AZ[v]; AX[v] ^= AZ[u]
        elif name in ('CX', 'CNOT', 'ZCX'):
            for j in range(0, len(qs), 2):
                c, tt = qs[j], qs[j + 1]
                AX[c] ^= AX[tt]; AZ[tt] ^= AZ[c]
        elif name == 'X_ERROR':
            for q in qs: faults.append((AX[q], ('X', idx, q)))
        elif name == 'Z_ERROR':
            for q in qs: faults.append((AZ[q], ('Z', idx, q)))
        elif name == 'Y_ERROR':
            for q in qs: faults.append((AX[q] ^ AZ[q], ('Y', idx, q)))
        elif name == 'DEPOLARIZE1':
            for q in qs:
                faults.append((AX[q], ('X', idx, q)))
                faults.append((AX[q] ^ AZ[q], ('Y', idx, q)))
                faults.append((AZ[q], ('Z', idx, q)))
        elif name == 'DEPOLARIZE2':
            for j in range(0, len(qs), 2):
                u, v = qs[j], qs[j + 1]
                mu = (0, AX[u], AX[u] ^ AZ[u], AZ[u])
                mv = (0, AX[v], AX[v] ^ AZ[v], AZ[v])
                for pu in range(4):
                    for pv in range(4):
                        if pu or pv:
                            faults.append((mu[pu] ^ mv[pv], ('P2', idx, u, v, pu, pv)))
        else:
            raise CircuitError('unsupported instruction ' + name)
    # circuit start: qubits begin in |0>
    for q in range(nq):
        if AZ[q]:
            raise CircuitError('nondeterministic detector at circuit start')
    return {'num_detectors': ND, 'num_observables': NO, 'det_coords': det_coords,
            'faults': faults}

def mechanisms(info):
    """Distinct nonzero fault masks, sorted by (lowest detector, mask)."""
    s = set(m for m, _ in info['faults'] if m)
    return sorted(s)

def split(mask, ND):
    dm = mask & ((1 << ND) - 1)
    om = mask >> ND
    return dm, om

def bits(x):
    out = []
    while x:
        lb = x & -x
        out.append(lb.bit_length() - 1)
        x ^= lb
    return out

# ---------------------------------------------------------------------------
# Part 2: relaxed DEM, symmetries, ladder, CNF generation, witness check
# ---------------------------------------------------------------------------
import json, os, sys, subprocess, hashlib

def load_full(circuit_path):
    txt = open(circuit_path).read()
    info = derive(txt)
    return txt, info

def relaxed_dem(info, keep_x_parity):
    """Keep only detectors whose x-coordinate has parity keep_x_parity (dropping
    detector constraints is a relaxation: any undetectable logical fault set of
    the full DEM yields one of no larger weight in the relaxed DEM).
    Returns dict: dets (list of original indices), coords, cols (list of
    (dbits, obits)) sorted, colindex dict dbits->index."""
    ND = info['num_detectors']
    co = info['det_coords']
    keep = [i for i in range(ND) if int(co[i][0]) % 2 == keep_x_parity]
    newidx = {d: j for j, d in enumerate(keep)}
    cols = set()
    for m, _ in info['faults']:
        if not m:
            continue
        dm = m & ((1 << ND) - 1)
        ob = m >> ND
        nb = 0
        for b in bits(dm):
            j = newidx.get(b)
            if j is not None:
                nb |= 1 << j
        if nb or ob:
            cols.add((nb, ob))
    cols = sorted(cols, key=lambda c: ((c[0] & -c[0]).bit_length(), c[0], c[1]))
    return {'dets': keep, 'coords': [co[d] for d in keep], 'cols': cols,
            'NO': info['num_observables']}

def full_mech_set(info):
    return set(m for m, _ in info['faults'] if m)

def det_maps(rd, LX, LY, gens, dt=-1):
    """Detector permutations for coordinate translations (dx,dy) mod (LX,LY), and
    the time shift t -> t-1 (partial)."""
    key = {}
    for j, c in enumerate(rd['coords']):
        k = (c[0], c[1], c[2])
        if k in key:
            raise ValueError('duplicate detector coordinates')
        key[k] = j
    perms = []
    for dx, dy in gens:
        p = []
        for c in rd['coords']:
            k = ((c[0] + dx) % LX, (c[1] + dy) % LY, c[2])
            if k not in key:
                raise ValueError('translation does not map detectors')
            p.append(key[k])
        if sorted(p) != list(range(len(p))):
            raise ValueError('not a permutation')
        perms.append(p)
    tshift = []
    for c in rd['coords']:
        tshift.append(key.get((c[0], c[1], c[2] + dt)))
    return perms, tshift

def map_bits(x, p):
    y = 0
    for b in bits(x):
        if p[b] is None:
            return None
        y |= 1 << p[b]
    return y

def gf2_basis(rows):
    """Return reduced basis as dict pivot->row (pivot = lowest set bit)."""
    basis = {}
    for r in rows:
        while r:
            lb = (r & -r).bit_length() - 1
            if lb in basis:
                r ^= basis[lb]
            else:
                basis[lb] = r
                break
    return basis

def gf2_reduce(basis, r):
    while r:
        lb = (r & -r).bit_length() - 1
        if lb in basis:
            r ^= basis[lb]
        else:
            return r
    return 0

def symmetry_data(rd, LX, LY, gens, dt=-1):
    """Verify generators are automorphisms of the relaxed DEM (detector sets) and
    preserve the 'flips an observable on the zero-syndrome space' predicate.
    Return column permutations, time-shift partial map, S set, orbits."""
    cols = rd['cols']
    nc = len(cols)
    byD = {}
    for i, (d, o) in enumerate(cols):
        if d in byD:
            raise ValueError('two relaxed columns with identical detector set -> weight-2 logical')
        byD[d] = i
    for i, (d, o) in enumerate(cols):
        if d == 0:
            raise ValueError('column with observable but no detector -> weight-1 logical')
    perms, tshift = det_maps(rd, LX, LY, gens, dt)
    colperms = []
    for p in perms:
        cp = []
        for (d, o) in cols:
            nd = map_bits(d, p)
            j = byD.get(nd)
            if j is None:
                raise ValueError('generator is not a DEM automorphism')
            cp.append(j)
        if sorted(cp) != list(range(nc)):
            raise ValueError('column map not a permutation')
        colperms.append(cp)
    # observable predicate invariance: rowspan(H)+rowspan(O) invariant
    ndet = len(rd['dets'])
    NO = rd['NO']
    Hrows = [0] * ndet
    Orows = [0] * NO
    for i, (d, o) in enumerate(cols):
        for b in bits(d):
            Hrows[b] |= 1 << i
        for b in bits(o):
            Orows[b] |= 1 << i
    basis = gf2_basis(Hrows + Orows)
    for cp in colperms:
        for i in range(NO):
            r = 0
            for e in range(nc):
                if (Orows[i] >> cp[e]) & 1:
                    r |= 1 << e
            if gf2_reduce(basis, r):
                raise ValueError('observable predicate not invariant')
    # time shift partial map: e in R iff shifted detector set exists with same obs
    R = []
    tau = {}
    for i, (d, o) in enumerate(cols):
        nd = map_bits(d, tshift)
        if nd is None:
            continue
        j = byD.get(nd)
        if j is None or cols[j][1] != o:
            continue
        tau[i] = j
        R.append(i)
    Rset = set(R)
    S = [i for i in range(nc) if i not in Rset]
    Sset = set(S)
    # orbits of S under group generated by colperms
    seen = set()
    orbits = []
    for i in S:
        if i in seen:
            continue
        orb = {i}
        stack = [i]
        while stack:
            a = stack.pop()
            for cp in colperms:
                b = cp[a]
                if b not in orb:
                    orb.add(b); stack.append(b)
        if not orb <= Sset:
            raise ValueError('S is not invariant under the group')
        seen |= orb
        orbits.append(sorted(orb))
    orbits.sort(key=lambda o: o[0])
    return {'colperms': colperms, 'tau': tau, 'S': S, 'orbits': orbits,
            'Hrows': Hrows, 'Orows': Orows}

def adjacency(rd):
    cols = rd['cols']
    ndet = len(rd['dets'])
    touch = [[] for _ in range(ndet)]
    for i, (d, o) in enumerate(cols):
        for b in bits(d):
            touch[b].append(i)
    return touch

def ball(rd, touch, rep, radius, banned):
    dist = {rep: 0}
    frontier = [rep]
    cols = rd['cols']
    for r in range(radius):
        nf = []
        for a in frontier:
            for b in bits(cols[a][0]):
                for c in touch[b]:
                    if c in banned or c in dist:
                        continue
                    dist[c] = r + 1
                    nf.append(c)
        frontier = nf
    return dist

class CNF:
    def __init__(self):
        self.nv = 0
        self.cl = []
    def new(self):
        self.nv += 1
        return self.nv
    def xor_small(self, vs, parity):
        # clauses forbidding assignments of vs whose XOR != parity
        k = len(vs)
        for a in range(1 << k):
            if bin(a).count('1') % 2 != parity:
                # forbid assignment where var j is True iff bit j of a
                self.cl.append([(-vs[j] if (a >> j) & 1 else vs[j]) for j in range(k)])
    def xor_def(self, vs):
        """Return a literal equal to XOR(vs) (vs nonempty), chained in steps of 2."""
        vs = list(vs)
        cur = vs[0]
        i = 1
        while i < len(vs):
            grp = [cur] + vs[i:i + 2]
            i += 2
            t = self.new()
            self.xor_small(grp + [t], 0)
            cur = t
        return cur
    def xor_eq0(self, vs):
        vs = list(vs)
        while len(vs) > 4:
            grp = vs[:3]
            vs = vs[3:]
            t = self.new()
            self.xor_small(grp + [t], 0)
            vs.append(t)
        self.xor_small(vs, 0)
    def atmost(self, xs, k):
        """Sinz sequential counter: at most k of xs true."""
        n = len(xs)
        if k >= n:
            return
        if k == 0:
            for x in xs:
                self.cl.append([-x])
            return
        s = [[self.new() for _ in range(k)] for _ in range(n - 1)]
        self.cl.append([-xs[0], s[0][0]])
        for j in range(1, k):
            self.cl.append([-s[0][j]])
        for i in range(1, n - 1):
            self.cl.append([-xs[i], s[i][0]])
            self.cl.append([-s[i - 1][0], s[i][0]])
            for j in range(1, k):
                self.cl.append([-xs[i], -s[i - 1][j - 1], s[i][j]])
                self.cl.append([-s[i - 1][j], s[i][j]])
            self.cl.append([-xs[i], -s[i - 1][k - 1]])
        self.cl.append([-xs[n - 1], -s[n - 2][k - 1]])
    def dimacs(self):
        out = ['p cnf %d %d' % (self.nv, len(self.cl))]
        for c in self.cl:
            out.append(' '.join(map(str, c)) + ' 0')
        return '\n'.join(out) + '\n'

def subproblem_cnf(rd, touch, sym, k, w, conn=True, support=False):
    """CNF for ladder step k: column rep(O_k) present, columns of O_1..O_{k-1}
    absent, all columns outside the radius-(w-1) ball (in the graph without the
    banned columns) absent, at most w columns, zero syndrome, some observable
    flipped, and (conn) the chosen set is connected to rep: z[e,s] means
    'e chosen and within s adjacency steps of rep through chosen columns'."""
    orbits = sym['orbits']
    banned = set()
    for o in orbits[:k]:
        banned.update(o)
    rep = orbits[k][0]
    dist = ball(rd, touch, rep, w - 1, banned)
    var_cols = sorted(dist)
    cols = rd['cols']
    f = CNF()
    var = {}
    for c in var_cols:
        var[c] = f.new()
    f.cl.append([var[rep]])
    dets = {}
    for c in var_cols:
        for b in bits(cols[c][0]):
            dets.setdefault(b, []).append(var[c])
    for b in sorted(dets):
        f.xor_eq0(dets[b])
    if support:
        # implied by the parity constraint: a chosen column's detector is
        # touched by at least one other chosen column
        for b in sorted(dets):
            vs = dets[b]
            for v in vs:
                f.cl.append([-v] + [u for u in vs if u != v])
    obsl = []
    for i in range(rd['NO']):
        vs = [var[c] for c in var_cols if (cols[c][1] >> i) & 1]
        if vs:
            obsl.append(f.xor_def(vs))
    f.cl.append(obsl)
    if conn:
        nbr = {}
        for c in var_cols:
            s = set()
            for b in bits(cols[c][0]):
                for e in touch[b]:
                    if e in dist and e != c:
                        s.add(e)
            nbr[c] = sorted(s)
        z = {}
        for s in range(1, w):
            for c in var_cols:
                if c != rep and dist[c] <= s:
                    z[(c, s)] = f.new()
        for s in range(1, w):
            for c in var_cols:
                if c == rep or dist[c] > s:
                    continue
                v = z[(c, s)]
                f.cl.append([-v, var[c]])
                if rep in nbr[c]:
                    continue
                cl = [-v]
                if (c, s - 1) in z:
                    cl.append(z[(c, s - 1)])
                for e in nbr[c]:
                    if (e, s - 1) in z:
                        cl.append(z[(e, s - 1)])
                f.cl.append(cl)
        for c in var_cols:
            if c != rep:
                f.cl.append([-var[c], z[(c, w - 1)]])
    f.atmost([var[c] for c in var_cols], w)
    return f, var_cols


def projected_dem(rd):
    """Time projection: the linear map on detector space sending the kept detector
    at (x,y,t) to the 'spatial' detector (x,y).  Returns (prd, pclass) where prd is
    an rd-like structure (coords (x,y,0)) of distinct nonzero projected columns and
    pclass[i] is the projected-column index of relaxed column i (None if zero)."""
    key = {}
    for c in rd['coords']:
        key.setdefault((c[0], c[1]), len(key))
    newb = [key[(c[0], c[1])] for c in rd['coords']]
    proj = []
    for (d, o) in rd['cols']:
        nd = 0
        for b in bits(d):
            nd ^= 1 << newb[b]
        proj.append((nd, o))
    pcols = sorted(set(x for x in proj if x != (0, 0)),
                   key=lambda c: ((c[0] & -c[0]).bit_length(), c[0], c[1]))
    pidx = {c: i for i, c in enumerate(pcols)}
    pclass = [pidx.get(x) for x in proj]
    coords = [None] * len(key)
    for (x, y), j in key.items():
        coords[j] = (x, y, 0.0)
    prd = {'dets': list(range(len(key))), 'coords': coords, 'cols': pcols, 'NO': rd['NO']}
    return prd, pclass, newb

def refined_subproblem_cnf(rd, touch, sym, k, w, pclass, newb):
    """Ladder CNF plus constraints valid for solutions of weight exactly w when the
    projected DEM has no solution of weight <= w-1: no column with zero
    projection, at most one column per projected class, and the projected parity
    constraints (implied by the detector parities)."""
    f, var_cols = subproblem_cnf(rd, touch, sym, k, w)
    var = {c: i + 1 for i, c in enumerate(var_cols)}
    cls = {}
    for c in var_cols:
        pc = pclass[c]
        if pc is None:
            f.cl.append([-var[c]])
        else:
            cls.setdefault(pc, []).append(var[c])
    for pc in sorted(cls):
        vs = cls[pc]
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                f.cl.append([-vs[i], -vs[j]])
    pd = {}
    for c in var_cols:
        nd = 0
        for b in bits(rd['cols'][c][0]):
            nd ^= 1 << newb[b]
        for b in bits(nd):
            pd.setdefault(b, []).append(var[c])
    for b in sorted(pd):
        f.xor_eq0(pd[b])
    return f, var_cols

def blocked_ladder_cnf(prd, ptouch, psym, k, w, blocked):
    """Projected ladder step k with the listed solutions (lists of projected column
    indices) excluded by blocking clauses."""
    f, vc = subproblem_cnf(prd, ptouch, psym, k, w)
    var = {c: i + 1 for i, c in enumerate(vc)}
    for P in blocked:
        if not all(c in var for c in P):
            raise ValueError('blocked solution outside the step variables')
        f.cl.append([-var[c] for c in sorted(P)])
    return f, vc

def preimage_cnf(rd, pclass, P, extra_zero=0, wmax=None):
    """Relaxed-DEM CNF over the columns whose projection lies in P (exactly one per
    class of P), optionally plus up to extra_zero columns of zero projection; zero
    syndrome on every kept detector; some observable flipped."""
    Pset = set(P)
    cols = rd['cols']
    groups = {}
    zero = []
    for i, pc in enumerate(pclass):
        if pc in Pset:
            groups.setdefault(pc, []).append(i)
        elif pc is None and extra_zero:
            zero.append(i)
    var_cols = sorted([i for g in groups.values() for i in g] + zero)
    f = CNF()
    var = {}
    for c in var_cols:
        var[c] = f.new()
    for pc in sorted(Pset):
        vs = [var[c] for c in groups.get(pc, [])]
        f.cl.append(vs)
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                f.cl.append([-vs[i], -vs[j]])
    dets = {}
    for c in var_cols:
        for b in bits(cols[c][0]):
            dets.setdefault(b, []).append(var[c])
    for b in sorted(dets):
        f.xor_eq0(dets[b])
    obsl = []
    for i in range(rd['NO']):
        vs = [var[c] for c in var_cols if (cols[c][1] >> i) & 1]
        if vs:
            obsl.append(f.xor_def(vs))
    f.cl.append(obsl)
    if zero:
        f.atmost([var[c] for c in zero], extra_zero)
    return f, var_cols

def check_witness(info, witness):
    """witness: list of fault labels [kind, instr_index, qubits..., paulis]."""
    ND = info['num_detectors']
    lab = {}
    for m, l in info['faults']:
        lab.setdefault(tuple(l), m)
    masks = []
    for wl in witness:
        t = tuple(wl)
        if t not in lab:
            return False, 'unknown fault label %r' % (wl,)
        masks.append(lab[t])
    if len(set(masks)) != len(masks) or 0 in masks:
        return False, 'fault masks not distinct/nonzero mechanisms'
    tot = 0
    for m in masks:
        tot ^= m
    if tot & ((1 << ND) - 1):
        return False, 'witness flips detectors'
    if not (tot >> ND):
        return False, 'witness flips no observable'
    return True, 'weight %d, flips observables %s' % (len(masks), bits(tot >> ND))

# ---------------------------------------------------------------------------
# Part 3: main
# ---------------------------------------------------------------------------
def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def run_lrat(lrat, f, prf, tmpd, tag):
    cnf = os.path.join(tmpd, tag + '.cnf')
    open(cnf, 'w').write(f.dimacs())
    r = subprocess.run([sys.executable, '-I', lrat, cnf, prf], stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, text=True)
    os.remove(cnf)
    last = r.stdout.strip().splitlines()[-1] if r.stdout.strip() else 'no output'
    return (r.returncode == 0 and 'VERIFIED' in r.stdout), last

def run_jobs(lrat, jobs, tmpd, quiet=False):
    """Replay every (description, CNF, proof, tag) job; all must verify.  The environment
    variable DCIRC_JOBS (default 1) sets how many lrat_check.py subprocesses run at once;
    results are printed in job order and the verdict does not depend on it."""
    n = int(os.environ.get('DCIRC_JOBS', '1'))
    def one(job):
        desc, f, prf, tag = job
        return run_lrat(lrat, f, prf, tmpd, tag)
    if n <= 1:
        res = []
        for job in jobs:
            r = one(job); res.append(r)
            if not quiet or not r[0]:
                print(job[0] + r[1], flush=True)
            if not r[0]:
                return False
        return True
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=n) as ex:
        res = list(ex.map(one, jobs))
    good = True
    for job, r in zip(jobs, res):
        if not quiet or not r[0]:
            print(job[0] + r[1], flush=True)
        good = good and r[0]
    return good

def check_proj_route(info, lb, base, lrat):
    """d_circ >= w+1 via the time projection (see README section 'projection route')."""
    import tempfile
    w = lb['w']
    gens = [tuple(g) for g in lb['gens']]
    rd = relaxed_dem(info, lb['keep_x_parity'])
    sym = symmetry_data(rd, lb['LX'], lb['LY'], gens)
    prd, pclass, newb = projected_dem(rd)
    psym = symmetry_data(prd, lb['LX'], lb['LY'], gens)
    # commutation of projection with the translations
    for cp, pcp in zip(sym['colperms'], psym['colperms']):
        for c in range(len(rd['cols'])):
            a = pclass[cp[c]]
            b = pclass[c]
            if (a is None) != (b is None) or (b is not None and pcp[b] != a):
                print('FAIL: projection does not commute with translation'); return False
    nzero = sum(1 for x in pclass if x is None)
    print('projected DEM: %d spatial detectors, %d columns; %d relaxed columns project to zero'
          % (len(prd['dets']), len(prd['cols']), nzero))
    print('verified: translations act on relaxed and projected DEMs and commute with the projection')
    sols = json.load(open(os.path.join(base, lb['solutions'])))
    K = len(psym['orbits'])
    if len(lb['proj_proofs']) != K:
        print('FAIL: need %d projected-ladder proofs' % K); return False
    ptouch = adjacency(prd)
    tmpd = tempfile.mkdtemp(prefix='dcirc_chk_')
    allP = []
    jobs = []
    for k in range(K):
        blocked = [sorted(P) for P in sols.get(str(k), [])]
        for P in blocked:
            if len(set(P)) != len(P) or not (w - 1 <= len(P) <= w):
                print('FAIL: listed projected solution has wrong size'); return False
            # PATCH (referee): the argument 'gQ contains P and |P| >= w-1 => gQ = P' needs
            # zero projected syndrome of P; also require P to flip an observable.
            dP = 0; oP = 0
            for c in P:
                if not (0 <= c < len(prd['cols'])):
                    print('FAIL: listed projected solution has an out-of-range column'); return False
                dP ^= prd['cols'][c][0]; oP ^= prd['cols'][c][1]
            if dP or not oP:
                print('FAIL: listed projected set %s is not a projected logical set' % P); return False
        pk = lb['proj_proofs'][k]
        if isinstance(pk, list):
            # Cube split (gross-code addition).  L = the columns other than rep_k that touch
            # the lowest projected detector of rep_k, restricted to the step's variables, in
            # increasing order.  Cube i < |L|: x[L[i]] = 1 and x[L[j]] = 0 for all j < i;
            # cube |L|: x[L[j]] = 0 for all j.  Every assignment satisfies exactly one cube
            # (the least i with x[L[i]] = 1, or the last cube if there is none).  Each listed
            # set P lies in exactly one cube (same rule applied to its indicator vector), and
            # the cube-i CNF is: step CNF without blocking clauses, then the cube's unit
            # clauses, then the blocking clauses of the listed sets lying in cube i.  A model
            # of the step CNF with all blocks lies in some cube i and satisfies that cube's
            # CNF; so if every cube CNF is UNSAT, the blocked step CNF is UNSAT.
            f, vc = blocked_ladder_cnf(prd, ptouch, psym, k, w, [])
            var = {c: i + 1 for i, c in enumerate(vc)}
            for P in blocked:
                if not all(c in var for c in P):
                    print('FAIL: blocked solution outside the step variables'); return False
            rep = psym['orbits'][k][0]
            b0 = bits(prd['cols'][rep][0])[0]
            L = sorted(c for c in ptouch[b0] if c != rep and c in var)
            if len(pk) != len(L) + 1:
                print('FAIL: step %d needs %d cube proofs, manifest lists %d' % (k, len(L) + 1, len(pk))); return False
            def cube_of(Pset):
                for j, c in enumerate(L):
                    if c in Pset:
                        return j
                return len(L)
            for ci in range(len(L) + 1):
                g = CNF(); g.nv = f.nv; g.cl = list(f.cl)
                if ci < len(L):
                    g.cl.append([var[L[ci]]])
                for j in range(min(ci, len(L))):
                    g.cl.append([-var[L[j]]])
                mine = [P for P in blocked if cube_of(set(P)) == ci]
                for P in mine:
                    g.cl.append([-var[c] for c in P])
                jobs.append(('  projected step %d cube %d/%d: rep %d, %d columns, %d blocked, %d vars, %d clauses: '
                             % (k, ci, len(L) + 1, rep, len(vc), len(mine), g.nv, len(g.cl)),
                             g, os.path.join(base, pk[ci]), 'pk%d_c%d' % (k, ci)))
        else:
            f, vc = blocked_ladder_cnf(prd, ptouch, psym, k, w, blocked)
            jobs.append(('  projected step %d: rep %d, %d columns, %d blocked, %d vars, %d clauses: '
                         % (k, psym['orbits'][k][0], len(vc), len(blocked), f.nv, len(f.cl)),
                         f, os.path.join(base, pk), 'pk%d' % k))
        allP.extend(blocked)
    if not run_jobs(lrat, jobs, tmpd):
        print('FAIL'); return False
    if len(lb['preimage_proofs']) != len(allP):
        print('FAIL: need %d preimage proofs' % len(allP)); return False
    m0 = min([len(P) for P in allP], default=w + 1)
    print('  listed projected solutions: %d (sizes %s); projected minimum >= %d' % (len(allP), sorted(set(len(P) for P in allP)), m0))
    pjobs = []
    for j, P in enumerate(allP):
        f, vc = preimage_cnf(rd, pclass, P, extra_zero=w - len(P))
        pjobs.append(('  preimage %d (|P| = %d, %d vars, %d clauses): ' % (j, len(P), f.nv, len(f.cl)),
                      f, os.path.join(base, lb['preimage_proofs'][j]), 'pre%d' % j))
    if not run_jobs(lrat, pjobs, tmpd, quiet=True):
        print('FAIL'); return False
    print('  %d listed projected solutions: every lift refuted (LRAT verified)' % len(allP))
    os.rmdir(tmpd)
    print('lower bound (projection route): PASS -- no set of <= %d DEM mechanisms flips no detector and flips an observable' % w)
    return True

def main():
    if len(sys.argv) < 2:
        print('usage: check_dcirc.py manifest.json [--skip-lrat]')
        return 2
    man_path = os.path.abspath(sys.argv[1])
    skip_lrat = '--skip-lrat' in sys.argv
    base = os.path.dirname(man_path)
    man = json.load(open(man_path))
    here = os.path.dirname(os.path.abspath(__file__))
    # LRAT replay uses Part G's stdlib checker, ../k34-scripts/lrat_check.py
    # relative to this file; the environment variable LRAT_CHECK overrides it.
    # (gross-code copy) default: the byte-identical copy bundled next to this file.
    lrat = os.path.abspath(os.environ.get('LRAT_CHECK') or os.path.join(here, 'lrat_check.py'))
    if not os.path.isfile(lrat):
        print('FAIL: LRAT checker not found at', lrat); return 2
    print('LRAT checker', lrat, 'sha256', sha256(lrat))
    circ = os.path.join(base, man['circuit'])
    print('circuit', man['circuit'], 'sha256', sha256(circ))
    if 'circuit_sha256' in man and man['circuit_sha256'] != sha256(circ):
        print('FAIL: circuit hash mismatch'); return 1
    txt, info = load_full(circ)
    mech = full_mech_set(info)
    print('full DEM (stdlib re-derivation): detectors %d observables %d distinct mechanisms %d'
          % (info['num_detectors'], info['num_observables'], len(mech)))
    ok_all = True
    W = None
    if man.get('witness'):
        wit = json.load(open(os.path.join(base, man['witness'])))
        ok, msg = check_witness(info, wit['faults'])
        print('witness:', 'PASS' if ok else 'FAIL', msg)
        if not ok:
            return 1
        W = len(wit['faults'])
    lb = man.get('lower_bound')
    w = None
    if lb:
        w = lb['w']
        rd = relaxed_dem(info, lb['keep_x_parity'])
        print('relaxed DEM: kept detectors %d (x parity %d), columns %d'
              % (len(rd['dets']), lb['keep_x_parity'], len(rd['cols'])))
        try:
            sym = symmetry_data(rd, lb['LX'], lb['LY'], [tuple(g) for g in lb['gens']])
        except ValueError as e:
            print('FAIL: symmetry verification:', e); return 1
        print('verified: %d translation generators are DEM automorphisms preserving the logical predicate'
              % len(lb['gens']))
        print('time-shift partial map defined on %d columns; non-shiftable set S has %d columns in %d orbits'
              % (len(sym['tau']), len(sym['S']), len(sym['orbits'])))
        if len(lb['proofs']) != len(sym['orbits']):
            print('FAIL: need %d proofs, manifest lists %d' % (len(sym['orbits']), len(lb['proofs'])))
            return 1
        touch = adjacency(rd)
        import tempfile
        tmpd = tempfile.mkdtemp(prefix='dcirc_chk_')
        for k in range(len(sym['orbits'])):
            f, vc = subproblem_cnf(rd, touch, sym, k, w)
            cnf = os.path.join(tmpd, 'k%d.cnf' % k)
            open(cnf, 'w').write(f.dimacs())
            prf = os.path.join(base, lb['proofs'][k])
            if skip_lrat:
                print('  step %d: CNF regenerated (%d vars, %d clauses); LRAT replay SKIPPED' % (k, f.nv, len(f.cl)))
                ok_all = False
                continue
            r = subprocess.run([sys.executable, '-I', lrat, cnf, prf], stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, text=True)
            good = (r.returncode == 0 and 'VERIFIED' in r.stdout)
            print('  step %d: rep column %d, %d columns, %d vars, %d clauses: %s'
                  % (k, sym['orbits'][k][0], len(vc), f.nv, len(f.cl), r.stdout.strip().splitlines()[-1] if r.stdout.strip() else 'no output'))
            os.remove(cnf)
            if not good:
                print('FAIL: LRAT step %d' % k); return 1
        os.rmdir(tmpd)
        if ok_all:
            print('lower bound: PASS -- no set of <= %d DEM mechanisms flips no detector and flips an observable' % w)
    lbp = man.get('lower_bound_proj')
    if lbp:
        if not check_proj_route(info, lbp, base, lrat):
            return 1
        w = lbp['w'] if w is None else max(w, lbp['w'])
    if skip_lrat:
        print('INCOMPLETE (LRAT skipped)')
        return 1
    if W is not None and w is not None:
        if W <= w:
            print('FAIL: witness weight %d contradicts the lower bound d_circ >= %d' % (W, w + 1)); return 1
        if W == w + 1:
            print('PASS: d_circ = %d' % W)
        else:
            print('PASS: %d <= d_circ <= %d' % (w + 1, W))
    elif W is not None:
        print('PASS: d_circ <= %d' % W)
    elif w is not None:
        print('PASS: d_circ >= %d' % (w + 1))
    return 0

if __name__ == '__main__':
    sys.exit(main())
