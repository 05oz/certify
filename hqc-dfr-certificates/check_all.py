#!/usr/bin/env python3
"""
check_all.py: the single entry point for the fast checks of this folder. Python standard library only.

    python3 -I check_all.py          (on Windows: python -I check_all.py)

It refuses to run without -I or under -O. Without -I, PYTHONPATH and this folder can put other modules ahead of the
standard library; under -O, Python drops the assert statements that guard the ranges of a configuration.

Runs in this one process, in this order:
  0. the files: SHA256SUMS lists exactly the fourteen hashed files and each has its listed SHA-256 value; the folder
     holds no other Python module or package; the five certificates carry the published messages, the SHA-256 of
     their numerators of L, and the decimals of README section 1; every file that hqc-bracket/SHA256SUMS and
     team-code-runs/SHA256SUMS list has its listed SHA-256 value, and neither folder holds a Python module or
     compiled file that its list does not name; the records of the upper side carry the published log2 values of
     README section 1, and L <= P_G_lo <= U and, for HQC-3, P_G_lo <= U3 <= U and U3 < 2^-192 hold as comparisons
     of integers on the recorded values (which are not recomputed here);
  1. verify_hqc_lb.py --selftest              the building blocks, against exact rationals and enumeration;
  2. verify_hqc_lb.py cert/HQC-1.cert.json    recomputes L for the HQC-1 message of version 0.21.1 and decides
                                              L > 2^-127;
  3. verify_hqc_lb.py cert/HQC-5.cert.json    recomputes L for the HQC-5 message of version 0.21.1 and decides
                                              L > 2^-256;
  4. tie_rule_check.py                        the separately written check of the decoder facts, the tie rule at
                                              every offset, the parameters and the messages of version 0.21.1;
  5. verify_hqc_lb.py hqc-bracket/HQC-1.best.cert.json
                                              recomputes L for the HQC-1 message of version 0.23.0 and decides
                                              L > 2^-127;
  6. verify_hqc_lb.py hqc-bracket/HQC-3.best.cert.json
                                              recomputes L for the HQC-3 message of version 0.23.0. That L is below
                                              2^-192, so the verifier's last check, L > 2^-192, fails and it prints
                                              CERTIFICATE REJECTED; this step passes iff that is its only failed
                                              check;
  7. verify_hqc_lb.py hqc-bracket/HQC-5.best.cert.json
                                              recomputes L for the HQC-5 message of version 0.23.0 and decides
                                              L > 2^-256;
  8. hqc-bracket/hqc3_params_check.py         the parameters of HQC-3, transcribed a third time, against the
                                              specification's rule for n and the values of its Table 15.
The three programs are not imported: each is read once, its SHA-256 compared with SHA256SUMS (for the third, with
hqc-bracket/SHA256SUMS), and those same bytes compiled and run here, so a cached file or a same-named module
elsewhere cannot stand in for them. This folder is taken off the module path before anything else is imported. Exit
code 0 iff all nine steps pass. Writes no files. A few minutes on a laptop; step 6 takes the longest.

SHA256SUMS also lists hqc-bracket/SHA256SUMS and team-code-runs/SHA256SUMS. They list the other files of the bracket
(its programs, configurations, records and logs) and of the runs on the HQC team's code (predictions, harnesses,
judgements and logs). Step 0 checks those two files' own SHA-256 and then every file they list. The bracket programs
and the runs on the team's code are not repeated here; they are among the longer runs listed at the end.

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
import math     # noqa: E402
import time     # noqa: E402
import types    # noqa: E402

HASHED = ["build/config_HQC-1.json", "build/config_HQC-5.json", "cert/HQC-1.cert.json", "cert/HQC-5.cert.json",
          "check_all.py", "check_all.sh", "hqc-bracket/HQC-1.best.cert.json", "hqc-bracket/HQC-3.best.cert.json",
          "hqc-bracket/HQC-5.best.cert.json", "hqc-bracket/SHA256SUMS", "tamper/run_tamper_tests.py",
          "team-code-runs/SHA256SUMS", "tie_rule_check.py", "verify_hqc_lb.py"]
PROGRAMS = ("check_all.py", "tie_rule_check.py", "verify_hqc_lb.py")
# The published values (README section 1): the message of each certificate, the SHA-256 of its results.L.num_hex,
# and the decimals of L and of L / 2^claim, rounded down (results.L.decimal_floor, results.L.ratio_to_claim_floor).
PUBLISHED = {
    "cert/HQC-1.cert.json": (
        "f570f07678ee76f77df3f66c7afd76f8",
        "a7a3c4cf4953f5a666fb9336d89361bad9d4e4864ad6cdbee6b4fe331651d352",
        "8.99437948451110569e-39", "1.53031436998728471e0"),
    "cert/HQC-5.cert.json": (
        "79fffc707273f77878f7787476f6f0fdf4fc7577fae16a6367e76b78fee47ee3",
        "3fd79ab3747ee40754a5a8a409c76157d9b2d19b69c043e65b21c26eb8414afd",
        "1.18081902468345097e-77", "1.36729501879266830e0"),
    "hqc-bracket/HQC-1.best.cert.json": (
        "fbfe6674f976fbff706f7c68fdfff7fc",
        "9d9cc0f4a8e5326418f1c12066b5387f03d542bd5aac847e317521545b72e658",
        "9.77451859730148772e-39", "1.66304816190124079e0"),
    "hqc-bracket/HQC-3.best.cert.json": (
        "fffaf77c7b7df5f67f78fbf9f8fe7e7fef6aef6feef0697a",
        "bab7b97f0e8b380933a3cc4c63c6946ba52f8bd05e798354c5a34a6359ae0276",
        "6.05569400271897021e-59", "3.80122073334379630e-1"),
    "hqc-bracket/HQC-5.best.cert.json": (
        "f16ee7f1fbfb78edf7ff78fb6bfb74776c75f4fe7fff777ffd7e6cfffdfeff7e",
        "ba0b42524a006657187b8f1313e4bc9548aed71288fb94fce048727f0b589460",
        "1.74501905675287569e-77", "2.02059402340346317e0"),
}
# The two folders whose files are listed in their own SHA256SUMS (step 0 checks every listed file).
NESTED = ("hqc-bracket", "team-code-runs")
COMPILED = (".py", ".pyw", ".pyc", ".pyo", ".pyd", ".so")
# The bracket of section 5 of the note, as recorded in hqc-bracket/: for each set the certificate of L, the record of
# the upper side, and for P_G_lo, the enclosure value U_ds and the second-order U: the published log2, to six
# decimals as the record prints it (README section 1 and the table of section 5 of the note), the SHA-256 of the
# numerator num_hex, and the log2 of the denominator.
BRACKET = {
    "HQC-1": ("hqc-bracket/HQC-1.best.cert.json", "hqc-bracket/upper-HQC-1.json", (
        ("P_G_lo", "-125.464951", "e0c9e432c3350fff1a8bfc66ef18af79b8f2b7eb1cab1e6377ff8a8e9fd1b84b", 1152),
        ("U_ds", "-125.464950", "cb76cd1ee0e339d24f91c77a769d3f2da66cc9aa7a2282256d79244ced090032", 2048),
        ("U", "-122.222065", "06098bffed1313059bc0ef933393e3456438227e15ea2639712cf7631c9380ec", 2048))),
    "HQC-3": ("hqc-bracket/HQC-3.best.cert.json", "hqc-bracket/upper-HQC-3.json", (
        ("P_G_lo", "-192.855075", "105a35a9dfa86191721993bce001b8e18db6227b690270f616f3d48ecd7801b4", 1280),
        ("U_ds", "-192.855075", "7fc9ffd545bf01cc64dda50f4ec57483b615d765017f22890c2e3cd3e6b8f8ac", 2048),
        ("U", "-190.638727", "417d9a4c512035bfc1cb46498be72659d6b5961ff742a9fac1ef8d06dbff71d7", 2048))),
    "HQC-5": ("hqc-bracket/HQC-5.best.cert.json", "hqc-bracket/upper-HQC-5.json", (
        ("P_G_lo", "-253.848752", "892599ccb00d0d267320e8fb463892e9a7d2e501b856dd02529769353122f8ae", 1152),
        ("U_ds", "-253.848752", "65010a3423ce5ad0dd3637bb2966add84853a6df7730169580b009bc95b2391c", 2048),
        ("U", "-247.997270", "0727a09da6e533edce05bf59e040e177389234706f504a542454a9055614a6be", 2048))),
}
# The record of stage 2 for HQC-3: the same for the third-order U3, and the Table 8 exponent that U3 is below.
STAGE2 = ("hqc-bracket/stage2-HQC-3.json",
          ("U_stage2", "-192.245268", "d9ee5b28366929fc62e55ce76ee07fbc47dd0d0e050ac5c674769ae4e09a5fab", 2048), -192)
# The HQC-3 certificate records an L below 2^-192: the verifier's last check, this one, fails on it by design.
LCHECK = "L > 2^claim (exact integers)"

NOT_REPEATED = [
    ("tamper battery: 31 certificates with one field changed must be rejected, the 2 unchanged ones accepted",
     "python3 -I tamper/run_tamper_tests.py --hqc5",
     "logs/tamper_tests.log and logs/tamper_cpython*.log, .time"),
    ("rebuild of the five certificates from their configurations; the output equals the shipped certificates "
     "except the build record under info (the build times, and the interpreter's version when another one is "
     "used); the build for HQC-3 writes its certificate and exits with code 1, since its L is below 2^-192",
     "python3 -I verify_hqc_lb.py --build HQC-1 build/config_HQC-1.json <out.json>  (and the same for HQC-5; "
     "for the three of version 0.23.0 see README section 2)",
     "logs/rebuild_cpython*.log"),
    ("the bracket of section 5 of the note, for each set: the lower certificate checked by the unchanged verifier, "
     "P_G_lo, the enclosure value and U recomputed and compared with the record as integers, and the order "
     "L <= P_G_lo <= U",
     "cd hqc-bracket ; python3 -I -B bracket_check.py HQC-1 HQC-1.best.cert.json upper-HQC-1.json  (and HQC-3, HQC-5)",
     "hqc-bracket/logs/runner/ (480 s, 2657 s and 5648 s on GitHub-hosted runners)"),
    ("stage 2 for HQC-3: the self-test of the third-order counts, then the third-order table and U3 recomputed",
     "cd hqc-bracket ; python3 -I -B block_s3.py --selftest ; python3 -I -B stage2_check.py HQC-3 upper-HQC-3.json "
     "stage2-HQC-3.json",
     "hqc-bracket/logs/runner/ (1810 s on a GitHub-hosted runner)"),
    ("the recount of the third-order counts for HQC-3 by a second program",
     "cd hqc-bracket ; python3 -I -B s3_recount.py ../verify_hqc_lb.py",
     "hqc-bracket/logs/s3_recount.HQC-3.log"),
    ("the runs on the HQC team's code (D1 and item 6) need its sources, GCC 13 and Linux x86_64; their stored logs "
     "can be judged again on any machine with Python 3.10 or later, and the output equals the shipped judgement",
     "cd team-code-runs ; python3 -I d1/harness/evaluate.py d1/run2/logs  (and d1/run1/logs; "
     "python3 -I d1/item6/item6_eval.py d1/item6/item6-logs d1/item6/cases.json)",
     "team-code-runs/d1/run1/RESULTS-v2.md, d1/run2/RESULTS-v2.md, d1/item6/item6-logs/RESULT.txt"),
    ("the same nine steps under other interpreters",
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


def read_nested(folder):
    """the list FOLDER/SHA256SUMS as a dict name -> digest; a name listed twice, or a name that is not a plain
    relative path inside the folder, is an error"""
    listed = {}
    for raw in read_file(folder + "/SHA256SUMS").decode("utf-8").splitlines():
        if not raw.strip():
            continue
        digest, name = raw.split("  ", 1)
        if "\\" in name or name == "SHA256SUMS" or any(p in ("", ".", "..") for p in name.split("/")):
            raise ValueError("%s/SHA256SUMS lists %r, which is not a file inside that folder" % (folder, name))
        if name in listed:
            raise ValueError("%s/SHA256SUMS lists %s twice" % (folder, name))
        listed[name] = digest
    return listed


def unlisted_code(folder, listed):
    """Python modules, packages and compiled files in FOLDER, at any depth, that its list does not name; a
    __pycache__ folder counts as one entry (Python can load the compiled files in it in place of the sources)"""
    found = []
    top = os.path.join(HERE, folder)
    for root, dirs, files in os.walk(top):
        rel = os.path.relpath(root, top).replace(os.sep, "/")
        rel = "" if rel == "." else rel + "/"
        for d in sorted(dirs):
            if d == "__pycache__":
                found.append(rel + d + "/")
        dirs[:] = [d for d in dirs if d != "__pycache__"]
        for f in sorted(files):
            importable = f.split(".")[0].isidentifier()        # names such as ._x.py cannot be imported
            if importable and f.endswith(COMPILED) and (rel + f) not in listed:
                found.append(rel + f)
    return found


def dyadic(rec):
    """a recorded value num_hex / 2^den_log2 as (numerator, log2 of the denominator)"""
    return int(rec["num_hex"], 16), int(rec["den_log2"])


def at_most(a, b):
    """a <= b, for two dyadic rationals given as (numerator, log2 of the denominator), as integers"""
    (x, p), (y, q) = a, b
    m = max(p, q)
    return x << (m - p) <= y << (m - q)


def pinned(rec, field):
    """(shown, ok): the record's log2 to six decimals as it prints it, once its log2 field agrees with its integers;
    ok iff that is the published value and the SHA-256 of its numerator and its denominator are the pinned ones"""
    published, digest, den = field[1:]
    num, d = dyadic(rec)
    if num <= 0 or abs(rec["log2"] - (math.log2(num) - d)) > 1e-9:
        shown = "(its log2 field does not match its integers)"
    else:
        shown = "%.6f" % rec["log2"]
    same = hashlib.sha256(rec["num_hex"].encode("ascii")).hexdigest() == digest and d == den
    return shown, shown == published and same


def check_nested():
    """step 0, the files listed in hqc-bracket/SHA256SUMS and team-code-runs/SHA256SUMS"""
    problems = []
    for folder in NESTED:
        try:
            listed = read_nested(folder)
        except (OSError, ValueError, UnicodeDecodeError) as ex:
            print("%s/SHA256SUMS: unreadable (%s: %s)" % (folder, type(ex).__name__, ex))
            problems.append("%s/SHA256SUMS is unreadable" % folder)
            continue
        differ = []
        for name in sorted(listed):
            try:
                got = hashlib.sha256(read_file(folder + "/" + name)).hexdigest()
            except OSError:
                got = "missing"
            if got != listed[name]:
                differ.append(name)
        extra = unlisted_code(folder, listed)
        print("%s/SHA256SUMS: %d files listed, %d differ%s; Python modules or compiled files not listed: %s" % (
            folder, len(listed), len(differ), (": " + ", ".join(differ[:10]) + (" ..." if len(differ) > 10 else ""))
            if differ else "", ", ".join(extra) if extra else "none"))
        if differ:
            problems.append("%d files of %s/ differ from its SHA256SUMS" % (len(differ), folder))
        if extra:
            problems.append("Python modules or compiled files in %s/ that its SHA256SUMS does not list" % folder)
    return problems


def check_bracket():
    """step 0, the records of the upper side: the published values, and L <= P_G_lo <= U as integers"""
    problems = []
    try:
        s2 = json.loads(read_file(STAGE2[0]).decode("utf-8"))
        for setname in sorted(BRACKET):
            cert_name, rec_name, fields = BRACKET[setname]
            cert = json.loads(read_file(cert_name).decode("utf-8"))
            rec = json.loads(read_file(rec_name).decode("utf-8"))
            if rec.get("set") != setname:
                raise ValueError("%s is not the record of %s" % (rec_name, setname))
            shown = [pinned(rec[f[0]], f) for f in fields]
            L = dyadic(cert["results"]["L"])
            P, D, U = dyadic(rec["P_G_lo"]), dyadic(rec["U_ds"]), dyadic(rec["U"])
            order = at_most(L, P) and at_most(P, D) and at_most(P, U)
            same = all(ok for _, ok in shown)
            print("%s: %s: log2 P_G_lo, U_ds, U = %s: %s; L <= P_G_lo <= U_ds and P_G_lo <= U as integers: %s" % (
                setname, rec_name, ", ".join(v for v, _ in shown), "the published values and numerators" if same
                else "NOT the published values and numerators", "yes" if order else "NO"))
            if not same:
                problems.append("%s does not carry the published values and numerators" % rec_name)
            if not order:
                problems.append("%s: L <= P_G_lo <= U_ds and P_G_lo <= U do not hold as integers" % setname)
            if setname == "HQC-3":
                field3, claim = STAGE2[1], STAGE2[2]
                shown3, same3 = pinned(s2[field3[0]], field3)
                U3 = dyadic(s2[field3[0]])
                base = s2.get("set") == setname and dyadic(s2["base"]["P_G_lo"]) == P and dyadic(s2["base"]["U"]) == U
                order3 = at_most(P, U3) and at_most(U3, U)
                below = U3[0] < (1 << (U3[1] + claim))
                print("%s: %s: log2 U3 = %s: %s; its P_G_lo and U are those of %s: %s; P_G_lo <= U3 <= U as "
                      "integers: %s; U3 < 2^%d as integers: %s" % (
                          setname, STAGE2[0], shown3, "the published value and numerator" if same3 else
                          "NOT the published value and numerator", rec_name, "yes" if base else "NO",
                          "yes" if order3 else "NO", claim, "yes" if below else "NO"))
                if not (same3 and base and order3 and below):
                    problems.append("%s: the published U3, its base, the order or U3 < 2^%d fails" % (STAGE2[0], claim))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as ex:
        print("the records of the upper side are unreadable or not those of their sets (%s: %s)" % (type(ex).__name__, ex))
        problems.append("the records of the upper side are unreadable or not those of their sets")
    return problems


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
    print("SHA256SUMS: %d files listed (the %d hashed files: %s), %d differ%s" % (
        len(listed), len(HASHED), "yes" if sorted(listed) == sorted(HASHED) else "NO", len(differ),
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
    for name, published in sorted(PUBLISHED.items()):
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
    problems += check_nested()
    problems += check_bracket()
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


def load_nested_program(folder, name):
    """as load_program, for a program listed in FOLDER/SHA256SUMS (itself one of the fourteen hashed files)"""
    source = read_file(folder + "/" + name)
    if hashlib.sha256(source).hexdigest() != read_nested(folder).get(name):
        raise RuntimeError("%s/%s differs from %s/SHA256SUMS: not run" % (folder, name, folder))
    module = types.ModuleType(name[:-3])
    module.__file__ = os.path.join(HERE, folder, name)
    exec(compile(source, module.__file__, "exec"), module.__dict__)
    return module


def verify_below_claim(verifier, path):
    """the verifier in full on a certificate whose L is below the claim: the step passes iff the verifier's only
    failed check is its last one, L > 2^claim"""
    verifier.verify(path)
    failed = [c[0] for c in verifier.CHECKS if not c[1]]
    ok = bool(verifier.CHECKS) and verifier.CHECKS[-1][0] == LCHECK and failed == [LCHECK]
    print("")
    print("this step: the only failed check is the last one, '%s' (README section 1): %s" % (LCHECK, "yes" if ok else "NO"))
    return 0 if ok else 1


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
        ("0: files (the three SHA256SUMS, modules, published values)", check_files),
        ("1: verify_hqc_lb.py --selftest", lambda: program("verify_hqc_lb.py").selftest()),
        ("2: verify_hqc_lb.py cert/HQC-1.cert.json", lambda: program("verify_hqc_lb.py").verify("cert/HQC-1.cert.json")),
        ("3: verify_hqc_lb.py cert/HQC-5.cert.json", lambda: program("verify_hqc_lb.py").verify("cert/HQC-5.cert.json")),
        ("4: tie_rule_check.py", lambda: program("tie_rule_check.py").main()),
        ("5: verify_hqc_lb.py hqc-bracket/HQC-1.best.cert.json",
         lambda: program("verify_hqc_lb.py").verify("hqc-bracket/HQC-1.best.cert.json")),
        ("6: verify_hqc_lb.py hqc-bracket/HQC-3.best.cert.json",
         lambda: verify_below_claim(program("verify_hqc_lb.py"), "hqc-bracket/HQC-3.best.cert.json")),
        ("7: verify_hqc_lb.py hqc-bracket/HQC-5.best.cert.json",
         lambda: program("verify_hqc_lb.py").verify("hqc-bracket/HQC-5.best.cert.json")),
        ("8: hqc-bracket/hqc3_params_check.py",
         lambda: load_nested_program("hqc-bracket", "hqc3_params_check.py").main()),
    ]
    outcome = []
    for label, function in steps:
        code, seconds = run_step(label, function)
        outcome.append((label, code, seconds))
    print("")
    print("=" * 100)
    for label, code, seconds in outcome:
        print("  %-56s %-6s %6.1f s" % (label, "PASS" if code == 0 else "FAIL", seconds))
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
