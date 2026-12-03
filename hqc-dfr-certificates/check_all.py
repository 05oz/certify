#!/usr/bin/env python3
"""
check_all.py: the single entry point for the fast checks of this folder. Python standard library only.

    python3 -I check_all.py          (on Windows: python -I check_all.py)

It refuses to run without -I or under -O. Without -I, PYTHONPATH and this folder can put other modules ahead of the
standard library; under -O, Python drops the assert statements that guard the ranges of a configuration.

Runs in this one process, in this order:
  0. the files: SHA256SUMS lists exactly the nine shipped files and each has its listed SHA-256 value; the folder
     holds no other Python module or package; the two certificates carry the published messages, the SHA-256 of
     their numerators of L, and the decimals of README section 1;
  1. verify_hqc_lb.py --selftest              the building blocks, against exact rationals and enumeration;
  2. verify_hqc_lb.py cert/HQC-1.cert.json    recomputes L for the HQC-1 message and decides L > 2^-127;
  3. verify_hqc_lb.py cert/HQC-5.cert.json    recomputes L for the HQC-5 message and decides L > 2^-256;
  4. tie_rule_check.py                        the separately written check of the decoder facts, the tie rule at
                                              every offset, the parameters and the messages.
The two programs are not imported: each is read once, its SHA-256 compared with SHA256SUMS, and those same bytes
compiled and run here, so a cached file or a same-named module elsewhere cannot stand in for them. This folder is
taken off the module path before anything else is imported. Exit code 0 iff all five steps pass. Writes no files.
Under a minute on a laptop.

check_all.py checks the other files; it cannot check itself. To confirm it, compare SHA256SUMS with an independent
tool (for example `shasum -a 256 -c SHA256SUMS`) and with the release.

check_all.sh runs this program, with python -I, from a POSIX shell. At the end this program lists the longer runs
that it does not repeat; their records are in logs/.
"""
import sys

if __name__ == "__main__" and (not sys.flags.isolated or sys.flags.optimize):
    sys.stderr.write("check_all.py: run it as  python3 -I check_all.py  (isolated mode, without -O); README section 2\n")
    sys.exit(2)
import os  # noqa: E402
HERE = os.path.dirname(os.path.realpath(__file__))
# Under -I this folder is not on the module path. Take it off in any case before importing anything that a file
# placed here could shadow (sys is built in, and os is imported only after the check above).
sys.path[:] = [p for p in sys.path if os.path.realpath(p or os.curdir) != HERE]
sys.dont_write_bytecode = True

import hashlib  # noqa: E402
import json     # noqa: E402
import time     # noqa: E402
import types    # noqa: E402

HASHED = ["build/config_HQC-1.json", "build/config_HQC-5.json", "cert/HQC-1.cert.json", "cert/HQC-5.cert.json",
          "check_all.py", "check_all.sh", "tamper/run_tamper_tests.py", "tie_rule_check.py", "verify_hqc_lb.py"]
PROGRAMS = ("check_all.py", "tie_rule_check.py", "verify_hqc_lb.py")
# The published values (README section 1): the message of each certificate, the SHA-256 of its results.L.num_hex,
# and the decimals of L and of L / 2^claim, rounded down (results.L.decimal_floor, results.L.ratio_to_claim_floor).
PUBLISHED = {
    "HQC-1": ("f570f07678ee76f77df3f66c7afd76f8",
              "a7a3c4cf4953f5a666fb9336d89361bad9d4e4864ad6cdbee6b4fe331651d352",
              "8.99437948451110569e-39", "1.53031436998728471e0"),
    "HQC-5": ("79fffc707273f77878f7787476f6f0fdf4fc7577fae16a6367e76b78fee47ee3",
              "3fd79ab3747ee40754a5a8a409c76157d9b2d19b69c043e65b21c26eb8414afd",
              "1.18081902468345097e-77", "1.36729501879266830e0"),
}

NOT_REPEATED = [
    ("tamper battery: 31 certificates with one field changed must be rejected, the 2 unchanged ones accepted",
     "python3 -I tamper/run_tamper_tests.py --hqc5",
     "logs/tamper_tests.log and logs/tamper_cpython*.log, .time"),
    ("rebuild of both certificates from their configurations; the output equals cert/ except the build record "
     "under info (the build times, and the interpreter's version when another one is used)",
     "python3 -I verify_hqc_lb.py --build HQC-1 build/config_HQC-1.json <out.json>  (and the same for HQC-5)",
     "logs/rebuild_cpython*.log"),
    ("the same five steps under other interpreters",
     "python3.9 -I check_all.py, python3.14 -I check_all.py, ...",
     "logs/check_all_py_cpython*.log, .time"),
]


def read_listing():
    """SHA256SUMS as a dict name -> digest; a name listed twice is an error"""
    listed = {}
    with open(os.path.join(HERE, "SHA256SUMS"), "rb") as f:
        for raw in f.read().decode("utf-8").splitlines():
            if not raw.strip():
                continue
            digest, name = raw.split("  ", 1)
            if name in listed:
                raise ValueError("SHA256SUMS lists %s twice" % name)
            listed[name] = digest
    return listed


def read_file(name):
    with open(os.path.join(HERE, *name.split("/")), "rb") as f:
        return f.read()


def check_files():
    """step 0: what runs, and what is published"""
    problems = []
    listed = read_listing()
    if sorted(listed) != sorted(HASHED):
        problems.append("SHA256SUMS lists %s; the shipped files are %s" % (", ".join(sorted(listed)), ", ".join(HASHED)))
    differ = []
    for name in sorted(listed):
        try:
            got = hashlib.sha256(read_file(name)).hexdigest()
        except OSError:
            got = "missing"
        if got != listed[name]:
            differ.append(name)
    print("SHA256SUMS: %d files listed (the nine shipped files: %s), %d differ%s" % (
        len(listed), "yes" if sorted(listed) == sorted(HASHED) else "NO", len(differ),
        (": " + ", ".join(differ)) if differ else ""))
    stray = []
    for entry in sorted(os.listdir(HERE)):
        path = os.path.join(HERE, entry)
        importable = entry.split(".")[0].isidentifier()          # names such as ._x.py or .#x.py cannot be imported
        if os.path.isdir(path):
            if importable and any(f.split(".")[0] == "__init__" for f in os.listdir(path)):
                stray.append(entry + "/ (a package)")
        elif importable and entry.endswith((".py", ".pyw", ".pyc", ".pyo", ".pyd", ".so")) and entry not in PROGRAMS:
            stray.append(entry)
    print("other Python modules or packages in this folder: %s" % (", ".join(stray) if stray else "none"))
    if stray:
        problems.append("modules or packages that are not shipped: " + ", ".join(stray))
    for setname, published in sorted(PUBLISHED.items()):
        name = "cert/%s.cert.json" % setname
        try:
            cert = json.loads(read_file(name).decode("utf-8"))
            L = cert["results"]["L"]
            got = (cert["message_hex"], hashlib.sha256(L["num_hex"].encode("ascii")).hexdigest(),
                   L["decimal_floor"], L["ratio_to_claim_floor"])
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as ex:
            got = ("unreadable (%s)" % type(ex).__name__, "", "", "")
        same = (got == published)
        print("%s: message %s, SHA-256 of results.L.num_hex %s..., L >= %s, L / 2^claim >= %s: %s" % (
            name, got[0], got[1][:16], got[2], got[3], "the published values" if same else "NOT the published values"))
        if not same:
            problems.append("%s does not carry the published message and numerator" % name)
    for p in problems:
        print("  problem: %s" % p)
    return 0 if not (problems or differ) else 1


def load_program(name):
    """read the program once, compare its SHA-256 with SHA256SUMS, and run those very bytes as a module"""
    source = read_file(name)
    if hashlib.sha256(source).hexdigest() != read_listing().get(name):
        raise RuntimeError("%s differs from SHA256SUMS: not run" % name)
    module = types.ModuleType(name[:-3])
    module.__file__ = os.path.join(HERE, name)
    exec(compile(source, module.__file__, "exec"), module.__dict__)
    return module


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
    programs = {}

    def program(name):
        if name not in programs:
            programs[name] = load_program(name)
        return programs[name]

    steps = [
        ("0: files (SHA256SUMS, modules, published values)", check_files),
        ("1: verify_hqc_lb.py --selftest", lambda: program("verify_hqc_lb.py").selftest()),
        ("2: verify_hqc_lb.py cert/HQC-1.cert.json", lambda: program("verify_hqc_lb.py").verify("cert/HQC-1.cert.json")),
        ("3: verify_hqc_lb.py cert/HQC-5.cert.json", lambda: program("verify_hqc_lb.py").verify("cert/HQC-5.cert.json")),
        ("4: tie_rule_check.py", lambda: program("tie_rule_check.py").main()),
    ]
    outcome = []
    for label, function in steps:
        code, seconds = run_step(label, function)
        outcome.append((label, code, seconds))
    print("")
    print("=" * 100)
    for label, code, seconds in outcome:
        print("  %-52s %-6s %6.1f s" % (label, "PASS" if code == 0 else "FAIL", seconds))
    print("")
    print("Not repeated here (longer runs; commands from this folder):")
    for what, command, recorded in NOT_REPEATED:
        print("  - %s" % what)
        print("      %s" % command)
        print("      recorded in: %s" % recorded)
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
