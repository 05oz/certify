#!/usr/bin/env python3
"""Tamper controls for check_dcirc.py on the two [[108,8,10]] certificates.

usage: python3 tamper/run_tamper.py        (standard library; any working directory)

Each control writes one modified input to a temporary directory, points a copy
of the manifest at it (absolute paths, all other inputs unchanged) and runs
check_dcirc.py. Nothing in this repository is modified.

  T1  one witness fault dropped                                  must FAIL
  T2  one witness fault label altered (qubit index + 1)          must FAIL
  T3  one LRAT hint deleted in the first lift proof              must FAIL
  T4  one listed projected set (and its lift proof) removed      must FAIL
  T5  circuit edited: final data measurement made noiseless,
      manifest hash updated to the edited file (bb108_Z only)    must FAIL
  T6  wrong circuit hash in the manifest                         must FAIL
  T7  wrong translation generators ((2,0),(0,4))                 must FAIL
  T9  two projected-ladder proofs swapped (steps 0 and 1)        must FAIL
  T8  control (bb108_Z only): delete one DEPOLARIZE2 target pair
      inside the REPEAT block. Other faults produce the same
      signatures, so the distinct-mechanism set is unchanged
      (41958) and the checker must PASS: the claim is a property
      of the detector error model.                               must PASS

Exit status 0 and final line 'ALL EXPECTATIONS MET' iff every control behaves
as stated.
"""
import gzip
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(HERE)                      # dcirc-certificates/
CHECK = os.path.join(D, 'check_dcirc.py')


def absman(name):
    m = json.load(open(os.path.join(D, name + '.manifest.json')))
    m['circuit'] = os.path.join(D, m['circuit'])
    m['witness'] = os.path.join(D, m['witness'])
    lb = m['lower_bound_proj']
    lb['solutions'] = os.path.join(D, lb['solutions'])
    lb['proj_proofs'] = [os.path.join(D, x) for x in lb['proj_proofs']]
    lb['preimage_proofs'] = [os.path.join(D, x) for x in lb['preimage_proofs']]
    return m


def copy(m):
    return json.loads(json.dumps(m))


results = []


def run(tmp, tag, m, expect_pass):
    p = os.path.join(tmp, tag + '.manifest.json')
    json.dump(m, open(p, 'w'))
    r = subprocess.run([sys.executable, '-I', CHECK, p], stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, text=True)
    lines = r.stdout.strip().splitlines()
    dec = [i for i, l in enumerate(lines) if 'FAIL' in l or l.startswith('PASS: ')]
    if dec:
        i = dec[-1]
        decisive = lines[i].strip()
        if decisive == 'FAIL' and i > 0:      # show the step that failed
            decisive = lines[i - 1].strip() + ' -> FAIL'
    else:
        decisive = lines[-1] if lines else 'no output'
    if expect_pass:
        good = r.returncode == 0 and decisive.startswith('PASS: ')
    else:
        good = r.returncode != 0 and 'FAIL' in r.stdout
    results.append(good)
    print('%-44s expect %-4s exit %d | %s | %s' % (tag, 'PASS' if expect_pass else 'FAIL',
          r.returncode, decisive, 'OK' if good else 'UNEXPECTED'), flush=True)
    return r.stdout


def controls(name, tmp):
    base = absman(name)
    w = json.load(open(base['witness']))
    # T1: drop one witness fault
    w1 = dict(w); w1['faults'] = w['faults'][:-1]
    p = os.path.join(tmp, name + '_wit_drop.json'); json.dump(w1, open(p, 'w'))
    m = copy(base); m['witness'] = p
    run(tmp, name + ' T1_witness_drop_fault', m, False)
    # T2: alter one fault label (first qubit index + 1)
    w2 = copy(w); w2['faults'][0][2] += 1
    p = os.path.join(tmp, name + '_wit_alter.json'); json.dump(w2, open(p, 'w'))
    m = copy(base); m['witness'] = p
    run(tmp, name + ' T2_witness_alter_fault', m, False)
    # T3: delete the last hint of the last addition step of the first lift proof
    src = base['lower_bound_proj']['preimage_proofs'][0]
    lines = gzip.open(src, 'rt').read().splitlines()
    idx = [i for i, l in enumerate(lines) if ' d ' not in l][-1]
    toks = lines[idx].split(); z = toks.index('0', 1); hints = toks[z + 1:-1]
    lines[idx] = ' '.join(toks[:z + 1] + hints[:-1] + ['0'])
    p = os.path.join(tmp, name + '_pre0_bad.lrat'); open(p, 'w').write('\n'.join(lines) + '\n')
    m = copy(base); m['lower_bound_proj']['preimage_proofs'][0] = p
    run(tmp, name + ' T3_proof_drop_hint', m, False)
    # T4: remove the first listed projected set of the first non-empty step,
    # together with its lift proof (so the proof count still matches)
    s = json.load(open(base['lower_bound_proj']['solutions']))
    ks = sorted(s, key=int)
    k0 = [k for k in ks if s[k]][0]
    j0 = sum(len(s[k]) for k in ks if int(k) < int(k0))
    s[k0] = s[k0][1:]
    p = os.path.join(tmp, name + '_sols_drop.json'); json.dump(s, open(p, 'w'))
    m = copy(base); m['lower_bound_proj']['solutions'] = p
    pp = m['lower_bound_proj']['preimage_proofs']; del pp[j0]
    run(tmp, name + ' T4_solution_list_drop', m, False)
    if name == 'bb108_Z':
        # T5: final data measurement made noiseless; hash updated
        c = open(base['circuit']).read()
        j = c.rindex('M(0.005)'); c3 = c[:j] + 'M' + c[j + len('M(0.005)'):]
        p = os.path.join(tmp, name + '_circ_edit.stim'); open(p, 'w').write(c3)
        m = copy(base); m['circuit'] = p
        m['circuit_sha256'] = hashlib.sha256(c3.encode()).hexdigest()
        run(tmp, name + ' T5_circuit_edit_final_meas_noiseless', m, False)
    # T6: wrong hash
    m = copy(base); m['circuit_sha256'] = '0' * 64
    run(tmp, name + ' T6_hash_mismatch', m, False)
    # T7: wrong generators
    m = copy(base); m['lower_bound_proj']['gens'] = [[2, 0], [0, 4]]
    run(tmp, name + ' T7_wrong_generators', m, False)
    # T9: swap the proofs of projected steps 0 and 1
    m = copy(base); pj = m['lower_bound_proj']['proj_proofs']; pj[0], pj[1] = pj[1], pj[0]
    run(tmp, name + ' T9_swap_projected_step_proofs', m, False)
    if name == 'bb108_Z':
        # T8: control -- drop the first target pair of the first DEPOLARIZE2 inside REPEAT
        c = open(base['circuit']).read()
        lines = c.split('\n')
        rep = [i for i, l in enumerate(lines) if l.strip().startswith('REPEAT')][0]
        j = [i for i in range(rep, len(lines)) if lines[i].strip().startswith('DEPOLARIZE2(')][0]
        toks = lines[j].split()
        lines[j] = '    ' + ' '.join(toks[:1] + toks[3:])
        c2 = '\n'.join(lines)
        p = os.path.join(tmp, name + '_circ_t8.stim'); open(p, 'w').write(c2)
        m = copy(base); m['circuit'] = p
        m['circuit_sha256'] = hashlib.sha256(c2.encode()).hexdigest()
        out = run(tmp, name + ' T8_control_drop_one_DEPOLARIZE2_pair', m, True)
        for l in out.splitlines():
            if l.startswith('full DEM'):
                print('    T8 edited circuit:', l.strip(), '| removed pair:', ' '.join(toks[1:3]))


def main():
    tmp = tempfile.mkdtemp(prefix='dcirc_tamper_')
    try:
        for name in ('bb108_Z', 'bb108_X'):
            controls(name, tmp)
    finally:
        shutil.rmtree(tmp)
    ok = all(results)
    print('%d controls, %d as expected' % (len(results), sum(results)))
    print('ALL EXPECTATIONS MET' if ok else 'SOME CONTROL DID NOT BEHAVE AS EXPECTED')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
