#!/usr/bin/env python3
"""
check_all.py: the single entry point for the fast checks of this folder. Python standard library only.

    python3 check_all.py             (on Windows: python check_all.py)

Runs in this one process, in this order:
  0. every file listed in SHA256SUMS has the listed SHA-256 value;
  1. verify_hqc_lb.py --selftest              the building blocks, against exact rationals and enumeration;
  2. verify_hqc_lb.py cert/HQC-1.cert.json    recomputes L for the HQC-1 message and decides L > 2^-127;
  3. verify_hqc_lb.py cert/HQC-5.cert.json    recomputes L for the HQC-5 message and decides L > 2^-256;
  4. tie_rule_check.py                        the separately written check of the decoder facts and the messages.
Exit code 0 iff all five steps pass. Writes no files. About half a minute on a laptop.

check_all.sh runs steps 1 to 3 in a POSIX shell. At the end this program lists the longer runs that it does not
repeat, with their recorded times.
"""
import hashlib
import os
import sys
import time

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import verify_hqc_lb       # noqa: E402
import tie_rule_check      # noqa: E402

NOT_REPEATED = [
    ("tamper battery: 23 certificates with one field changed must be rejected, the 2 unchanged ones accepted",
     "python3 tamper/run_tamper_tests.py --hqc5",
     "112 s on 2026-11-17 (CPython 3.15.2); 123 s to 270 s on 2026-11-11"),
    ("rebuild of both certificates from their configurations; the output equals cert/ except the build times "
     "under info",
     "python3 verify_hqc_lb.py --build HQC-1 build/config_HQC-1.json <out.json>  (and the same for HQC-5)",
     "2.6 s and 17.3 s on 2026-11-17 (CPython 3.15.2)"),
    ("the same five steps under other interpreters",
     "python3.9 check_all.py, python3.14 check_all.py, ...",
     "CPython 3.15.2, 3.14.7 and 3.9.6 on 2026-11-17: logs/"),
]


def check_sums():
    listed = 0
    bad = []
    with open(os.path.join(HERE, "SHA256SUMS")) as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.strip():
                continue
            digest, name = line.split("  ", 1)
            listed += 1
            try:
                with open(os.path.join(HERE, *name.split("/")), "rb") as g:
                    got = hashlib.sha256(g.read()).hexdigest()
            except OSError:
                got = "missing"
            if got != digest:
                bad.append(name)
    print("SHA256SUMS: %d files listed, %d differ%s" % (listed, len(bad), (": " + ", ".join(bad)) if bad else ""))
    return 0 if (listed and not bad) else 1


def run_step(label, function, *args):
    print("")
    print("=" * 100)
    print("step %s" % label)
    print("=" * 100)
    sys.stdout.flush()
    t0 = time.perf_counter()
    try:
        code = function(*args)
    except Exception as ex:                      # any error of a step counts as a failure
        print("step stopped with %s: %s" % (type(ex).__name__, ex))
        code = 1
    return code, time.perf_counter() - t0


def main():
    os.chdir(HERE)
    t_all = time.perf_counter()
    print("check_all.py ; python %s ; folder hqc-dfr-certificates" % sys.version.split()[0])
    steps = [
        ("0: file hashes (SHA256SUMS)", check_sums),
        ("1: verify_hqc_lb.py --selftest", verify_hqc_lb.selftest),
        ("2: verify_hqc_lb.py cert/HQC-1.cert.json", verify_hqc_lb.verify, "cert/HQC-1.cert.json"),
        ("3: verify_hqc_lb.py cert/HQC-5.cert.json", verify_hqc_lb.verify, "cert/HQC-5.cert.json"),
        ("4: tie_rule_check.py", tie_rule_check.main),
    ]
    outcome = []
    for step in steps:
        code, seconds = run_step(step[0], *step[1:])
        outcome.append((step[0], code, seconds))
    print("")
    print("=" * 100)
    for label, code, seconds in outcome:
        print("  %-48s %-6s %6.1f s" % (label, "PASS" if code == 0 else "FAIL", seconds))
    print("")
    print("Not repeated here (longer runs; commands from this folder):")
    for what, command, recorded in NOT_REPEATED:
        print("  - %s" % what)
        print("      %s" % command)
        print("      recorded: %s" % recorded)
    print("")
    failed = [label for label, code, seconds in outcome if code != 0]
    total = time.perf_counter() - t_all
    if failed:
        print("RESULT: %d OF %d STEPS FAILED (%s) ; %.1f s" % (len(failed), len(outcome), "; ".join(failed), total))
        return 1
    print("RESULT: ALL %d STEPS PASSED ; %.1f s" % (len(outcome), total))
    return 0


if __name__ == "__main__":
    sys.exit(main())
