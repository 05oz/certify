# Tamper tests for check_ssm.py: each modified certificate must be rejected (nonzero exit).
import json, subprocess, sys, copy, os
from fractions import Fraction
base = sys.argv[1] if len(sys.argv) > 1 else 'cert_b32.json'
here = os.path.dirname(os.path.abspath(__file__))
cert = json.load(open(base))

def partner(p):
    x, y = p
    for s in [(x, y), (x - 1, y - 1), (x - 1, y), (x, y - 1)]:
        if (s[0] + s[1]) % 2: continue
        a, b = ((s[0], s[1]), (s[0] + 1, s[1] + 1)) if s[0] % 2 == 0 else ((s[0] + 1, s[1]), (s[0], s[1] + 1))
        if p == a: return b
        if p == b: return a

def run(c, label):
    fn = os.path.join(here, '_tamper.json')
    json.dump(c, open(fn, 'w'))
    r = subprocess.run([sys.executable, os.path.join(here, 'check_ssm.py'), fn], capture_output=True, text=True)
    last = (r.stdout.strip().splitlines() or [''])[-1]
    ok = r.returncode != 0
    print('%-55s exit=%d  %s  -> %s' % (label, r.returncode, last[:90], 'REJECTED (good)' if ok else 'ACCEPTED (BAD)'))
    return ok

allok = True
# 0. untampered must pass
r = subprocess.run([sys.executable, os.path.join(here, 'check_ssm.py'), base], capture_output=True, text=True)
print('untampered: exit', r.returncode, r.stdout.strip().splitlines()[-1][:80])
allok &= (r.returncode == 0)
sites = [tuple(p) for p in cert['sites']]
# 1. perturb one coupling by 1e-6
c = copy.deepcopy(cert); c['couplings'][0][2] = str(Fraction(c['couplings'][0][2]) + Fraction(1, 10 ** 6))
allok &= run(c, '1 coupling perturbed')
# 2. raise alpha only
c = copy.deepcopy(cert); c['alpha'] = str(Fraction(c['alpha']) + Fraction(1, 100))
allok &= run(c, '2 alpha raised, couplings unchanged')
# 3. consistent rescaling of all non-dimer couplings to alpha = 3/5 (valid decomposition, not PSD)
anew = Fraction(cert['alpha']) + Fraction(1, 50)
c = copy.deepcopy(cert); lam = anew / Fraction(cert['alpha'])
for t in c['couplings']:
    i, j = t[0], t[1]
    if partner(sites[i]) != sites[j]:
        t[2] = str(Fraction(t[2]) * lam)
c['alpha'] = str(anew)
allok &= run(c, '3 consistent decomposition at alpha+1/50 (non-PSD)')
# 4. break the D-eigenvector property: move weight between the two bonds of a triangle-type pair
c = copy.deepcopy(cert)
for t in c['couplings']:
    i, j = t[0], t[1]
    if abs(sites[i][0] - sites[j][0]) + abs(sites[i][1] - sites[j][1]) == 1:
        t[2] = str(Fraction(t[2]) + Fraction(1, 1000)); break
allok &= run(c, '4 single NN bond changed')
# 5. bogus symmetry element (transposition of two sites)
c = copy.deepcopy(cert); g = list(range(len(sites))); g[0], g[2] = g[2], g[0]
c['group'] = c['group'] + [g]
allok &= run(c, '5 bogus symmetry element added')
# 6. drop a symmetry group element (group not closed / basis changes) -- remove non-identity
if len(cert['group']) > 1:
    c = copy.deepcopy(cert); c['group'] = [g for g in c['group'] if g != list(range(len(sites)))]
    allok &= run(c, '6 identity removed from group')
# 7. huge PSD shift
c = copy.deepcopy(cert); c['psd']['c'] = [int(x) * 10 ** 6 for x in c['psd']['c']]
allok &= run(c, '7 PSD shift inflated')
# 8. remove a site's partner (lone site) / drop a coupling entirely
c = copy.deepcopy(cert); c['couplings'] = c['couplings'][1:]
allok &= run(c, '8 one coupling deleted')
# 9. covering-preserving shift between two pairs of the same NN class (breaks H_C|D>=E_C|D>)
def pclass(p, q):
    c1 = ((p[0] % 2, p[1] % 2), (q[0] - p[0], q[1] - p[1])); c2 = ((q[0] % 2, q[1] % 2), (p[0] - q[0], p[1] - q[1]))
    return min(c1, c2)
c = copy.deepcopy(cert); seen = {}; done = False
for t in c['couplings']:
    i, j = t[0], t[1]
    if abs(sites[i][0] - sites[j][0]) + abs(sites[i][1] - sites[j][1]) != 1: continue
    k = pclass(sites[i], sites[j])
    if k in seen:
        seen[k][2] = str(Fraction(seen[k][2]) + Fraction(1, 1000)); t[2] = str(Fraction(t[2]) - Fraction(1, 1000)); done = True; break
    seen[k] = t
if done:
    allok &= run(c, '9 covering-preserving NN shift (breaks D eigvec)')
print('ALL TAMPER TESTS REJECTED' if allok else 'SOME TAMPER TEST ACCEPTED -- PROBLEM')
sys.exit(0 if allok else 1)
