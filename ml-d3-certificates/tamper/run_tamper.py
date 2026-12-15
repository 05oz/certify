#!/usr/bin/env python3
"""Tamper controls for check_ml_d3.py. Standard library only.

Run, from the record's top folder:  python3 -I tamper/run_tamper.py
It copies check_ml_d3.py, partK/ and claims/ into a new temporary folder, runs the checker there on the two genuine
claim files (each must PASS) and on 46 altered cases (each must FAIL with exit code 1): 42 altered claim files (38
from the claim of p = 1/1000, 4 from that of p = 1/100), two edits to the certificate behind the pin (run with a copy
of the checker whose pin is the SHA-256 of the edited certificate) and two edits to the certificate stopped by the
pin. It prints one line per case and exits 0 only if every case behaves as expected. It writes nothing outside the
temporary folder.
"""
import sys

if not sys.flags.isolated:
    sys.exit("run as: python3 -I tamper/run_tamper.py")

import hashlib
import json
import os
import shutil
import subprocess
import tempfile

TOP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C1000 = "claims/ml_d3_p1over1000.json"
C100 = "claims/ml_d3_p1over100.json"
K1000 = "partK/certificate_d3_r1_p1over1000_exact.json"
K100 = "partK/certificate_d3_r1_p1over100_exact.json"


def flip(table, i):
    return table[:i] + ("1" if table[i] == "0" else "0") + table[i + 1:]


def edit_claim(claim, change):
    c = json.loads(json.dumps(claim))
    change(c)
    return c


def main():
    work = tempfile.mkdtemp(prefix="ml_d3_tamper_")
    for name in ("check_ml_d3.py",):
        shutil.copy2(os.path.join(TOP, name), work)
    for folder in ("partK", "claims"):
        shutil.copytree(os.path.join(TOP, folder), os.path.join(work, folder))
    claim = json.load(open(os.path.join(work, C1000), encoding="utf-8"))
    claim100 = json.load(open(os.path.join(work, C100), encoding="utf-8"))
    text = open(os.path.join(work, C1000), encoding="utf-8").read()
    diff = claim["syndromes_decided_differently"]
    same = next(s for s in range(256) if s not in diff)

    def bump_num(c):
        c["P_L_ml_exact"]["num"] = str(int(c["P_L_ml_exact"]["num"]) + 2)

    def unreduce(c):
        c["P_L_ml_exact"] = {k: str(2 * int(v)) for k, v in c["P_L_ml_exact"].items()}

    def last_digit(c):
        v = c["decimal_13_significant_digits"]["P_L_ml"]
        i = v.index("e") - 1
        c["decimal_13_significant_digits"]["P_L_ml"] = v[:i] + str((int(v[i]) + 1) % 10) + v[i + 1:]

    def plus_one(field, part):
        def f(c):
            c[field][part] = str(int(c[field][part]) * 2) if part == "den" else str(int(c[field][part]) + 2)
        return f

    def digit(key):
        def f(c):
            v = c["decimal_13_significant_digits"][key]
            i = v.index("e") - 1
            c["decimal_13_significant_digits"][key] = v[:i] + str((int(v[i]) + 1) % 10) + v[i + 1:]
        return f

    def drop(key):
        return lambda c: c.pop(key)

    def swap_first_two(c):
        items = list(c.items())
        c.clear()
        c.update([items[1], items[0]] + items[2:])

    def to_arabic(c):
        c["P_L_ml_exact"]["num"] = c["P_L_ml_exact"]["num"].translate(
            str.maketrans("0123456789", "".join(chr(0x660 + i) for i in range(10))))

    def full_swap(c):
        c["source_certificate"] = dict(claim100["source_certificate"])

    cases = [
        ("ml_decision flipped at a syndrome decided differently", lambda c: c.update(ml_decision=flip(c["ml_decision"], diff[0]))),
        ("ml_decision flipped at a syndrome decided alike", lambda c: c.update(ml_decision=flip(c["ml_decision"], same))),
        ("lookup_decision flipped at one syndrome", lambda c: c.update(lookup_decision=flip(c["lookup_decision"], same))),
        ("one syndrome dropped from the list", lambda c: c.update(syndromes_decided_differently=diff[1:])),
        ("one syndrome added to the list", lambda c: c.update(syndromes_decided_differently=sorted(diff + [same]))),
        ("count_decided_differently changed", lambda c: c.update(count_decided_differently=len(diff) + 1)),
        ("ties changed", lambda c: c.update(ties=1)),
        ("P_L_ml_exact numerator plus 2 (still in lowest terms)", bump_num),
        ("P_L_ml_exact not in lowest terms", unreduce),
        ("last digit of a decimal changed", last_digit),
        ("source SHA-256 in the claim changed", lambda c: c["source_certificate"].update(sha256="0" * 64)),
        ("claim names the other certificate", lambda c: c["source_certificate"].update(file="partK/certificate_d3_r1_p1over100_exact.json")),
        ("claim names the other certificate with its SHA-256 and mechanism hash", full_swap),
        ("mechanism_list_sha256 in the claim changed", lambda c: c["source_certificate"].update(mechanism_list_sha256="0" * 64)),
        ("source_certificate given a fifth key", lambda c: c["source_certificate"].update(note="x")),
        ("source_certificate.origin changed", lambda c: c["source_certificate"].update(origin="another record")),
        ("source_certificate not an object", lambda c: c.update(source_certificate="x")),
        ("title changed to that of the other value of p", lambda c: c.update(title=claim100["title"])),
        ("ml_decoder text changed", lambda c: c.update(ml_decoder=c["ml_decoder"].replace("No syndrome", "One syndrome"))),
        ("num_syndromes changed", lambda c: c.update(num_syndromes=255)),
        ("num_syndromes written as 2.56e2", lambda c: c.update(num_syndromes=256.0)),
        ("ties written as false", lambda c: c.update(ties=False)),
        ("count_decided_differently written as a float", lambda c: c.update(count_decided_differently=float(len(diff)))),
        ("a list entry written as a float", lambda c: c.update(syndromes_decided_differently=[float(diff[0])] + diff[1:])),
        ("P_L_lookup_exact numerator plus 2", plus_one("P_L_lookup_exact", "num")),
        ("P_L_lookup_exact denominator doubled", plus_one("P_L_lookup_exact", "den")),
        ("P_L_ml_exact denominator doubled", plus_one("P_L_ml_exact", "den")),
        ("P_L_ml_exact numerator in Arabic-Indic digits", to_arabic),
        ("last digit of the P_L_lookup decimal changed", digit("P_L_lookup")),
        ("last digit of the difference decimal changed", digit("P_L_lookup_minus_P_L_ml")),
        ("last digit of the ratio decimal changed", digit("ratio_P_L_ml_over_P_L_lookup")),
        ("a field removed", drop("ties")),
        ("two fields in the other order", swap_first_two),
        ("a field added", lambda c: c.update(extra=1)),
    ]
    raw_cases = [  # edits to the text of the claim file, for what json.dump cannot write
        ("a repeated key: ties 7, then ties 0 after the last field",
         text.replace('"ties": 0,', '"ties": 7,').rstrip()[:-1].rstrip() + ', "ties": 0\n}\n'),
        ("a repeated key: a false P_L_ml_exact before the true one",
         text.replace(' "P_L_ml_exact": {', ' "P_L_ml_exact": {"num": "1", "den": "2"},\n "P_L_ml_exact": {')),
        ("a repeated key inside P_L_ml_exact",
         text.replace('  "num": "' + claim["P_L_ml_exact"]["num"] + '",',
                      '  "num": "1",\n  "num": "' + claim["P_L_ml_exact"]["num"] + '",')),
        ("a repeated key inside the decimals",
         text.replace('  "P_L_ml": "', '  "P_L_ml": "1.000000000000e-1",\n  "P_L_ml": "')),
    ]
    results = []

    def run(label, path, want_pass, checker="check_ml_d3.py"):
        r = subprocess.run([sys.executable, "-I", "-B", checker, path], cwd=work,
                           capture_output=True, text=True)
        last = (r.stdout.strip().splitlines() or [""])[-1]
        ok = (r.returncode == 0 and last.startswith("PASS")) if want_pass else (r.returncode == 1 and last.startswith("FAIL"))
        results.append(ok)
        print(f"{'ok ' if ok else 'BAD'} {'PASS' if want_pass else 'FAIL'} expected, exit {r.returncode}: {label}: {last}")

    run("genuine claim, p = 1/1000", C1000, True)
    run("genuine claim, p = 1/100", C100, True)
    for i, (label, change) in enumerate(cases):
        path = f"claims/tampered_{i:02d}.json"
        with open(os.path.join(work, path), "w", encoding="utf-8") as f:
            json.dump(edit_claim(claim, change), f, indent=1)
        run(label, path, False)
    for i, (label, new_text) in enumerate(raw_cases):
        assert new_text != text and json.loads(new_text) is not None
        path = f"claims/tampered_raw_{i:02d}.json"
        with open(os.path.join(work, path), "w", encoding="utf-8") as f:
            f.write(new_text)
        run(label, path, False)
    for label, change in [("p = 1/100 claim: ml_decision flipped", lambda c: c.update(ml_decision=flip(c["ml_decision"], same))),
                          ("p = 1/100 claim: P_L_ml_exact numerator plus 2", bump_num),
                          ("p = 1/100 claim: decimals of p = 1/1000", lambda c: c.update(decimal_13_significant_digits=claim["decimal_13_significant_digits"])),
                          ("p = 1/100 claim: P_L values of p = 1/1000", lambda c: c.update(P_L_lookup_exact=claim["P_L_lookup_exact"], P_L_ml_exact=claim["P_L_ml_exact"]))]:
        path = "claims/tampered_100.json"
        with open(os.path.join(work, path), "w", encoding="utf-8") as f:
            json.dump(edit_claim(claim100, change), f, indent=1)
        run(label, path, False)
    # changes to the source certificate behind the pin: a copy of the checker pinned to the edited certificate
    raw = open(os.path.join(work, K1000), "rb").read()
    src = open(os.path.join(work, "check_ml_d3.py"), encoding="utf-8").read()
    pinned = hashlib.sha256(raw).hexdigest()
    assert src.count(pinned) == 1
    k = json.loads(raw.decode("utf-8"))
    k["mechanisms"][0]["p_num"] += 1
    for label, rehash in (("behind the pin: one mechanism probability changed", False),
                          ("behind the pin: one mechanism probability changed and mechanism_list_sha256 updated", True)):
        if rehash:
            k["mechanism_list_sha256"] = hashlib.sha256("".join(
                f"{x['det']}:{x['obs']}:{x['p_num']}/{x['p_den']}\n"
                for x in sorted(k["mechanisms"], key=lambda x: (x["det"], x["obs"]))).encode("utf-8")).hexdigest()
        new = json.dumps(k, indent=1).encode("utf-8")
        with open(os.path.join(work, K1000), "wb") as f:
            f.write(new)
        with open(os.path.join(work, "check_pinned.py"), "w", encoding="utf-8") as f:
            f.write(src.replace(pinned, hashlib.sha256(new).hexdigest()))
        c = edit_claim(claim, lambda c: c["source_certificate"].update(sha256=hashlib.sha256(new).hexdigest(),
                                                                      mechanism_list_sha256=k["mechanism_list_sha256"]))
        with open(os.path.join(work, "claims/tampered_pin.json"), "w", encoding="utf-8") as f:
            json.dump(c, f, indent=1)
        run(label, "claims/tampered_pin.json", False, "check_pinned.py")
    with open(os.path.join(work, K1000), "wb") as f:
        f.write(raw)
    # two changes to the source certificate itself
    raw = open(os.path.join(work, K1000), "rb").read()
    k = json.loads(raw.decode("utf-8"))
    k["mechanisms"][0]["p_num"] += 1
    assert json.dumps(json.loads(raw.decode("utf-8")), indent=1).encode("utf-8") == raw  # only the edit changes bytes
    with open(os.path.join(work, K1000), "w", encoding="utf-8") as f:
        json.dump(k, f, indent=1)
    run("one mechanism probability of the certificate changed", C1000, False)
    with open(os.path.join(work, K1000), "wb") as f:
        f.write(raw + b"\n")
    run("one byte appended to the certificate", C1000, False)
    shutil.rmtree(work)
    n_bad = results.count(False)
    print(f"{len(results)} cases, {len(results) - n_bad} as expected, {n_bad} not")
    sys.exit(0 if n_bad == 0 else 1)


if __name__ == "__main__":
    main()
