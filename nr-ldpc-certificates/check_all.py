#!/usr/bin/env python3
"""check_all.py: single entry point for the 5G NR LDPC distance checks. Standard library only; it
runs the same way on Linux, macOS and Windows (check_all.sh is a two-line POSIX wrapper around it).

    python3 check_all.py [<table>]            the fast checks, about one minute
    python3 check_all.py [<table>] --more     also the searches that take up to a minute each, and the
                                              small spectra again by program A (about four more minutes)

<table> is the 6 x 28 table file built by bg1tab.py (default: bg1_ls1_rows0-5.txt beside this file).
Python 3.10 or later. Do not run with python -O: the search program checks its own lists with
assert statements, and this script then refuses to start.

What it runs, in order (every step prints its own claim and RESULT line):
  1. check_facts.py     the table facts and identities behind the two short arguments of the note
  2. check_words.py     the twelve explicit codewords (every upper bound)
  3. check_lists.py     the lists of low-weight codewords: membership, distinct orbits, counts
  4. check_pairs.py     no word of weight 4 or less in C'(E[4],q), q = 24, 48, 96, by a count over all pairs
  5. check_spectra.py   Table 2 rows q = 3, 6 by MacWilliams and a direct count; Table 3 rows q = 3, 6, 12 by MacWilliams
  6. check_logs.py      the recorded logs of the long searches are complete and say what is stated
  7. lowweight_search.py and restricted_search.py (program A): the exhaustive searches that take
     seconds, each with the exact number of codewords of every weight up to its bound
  8. lift_check.py      from the list at size 96 (192): no word of weight 8 (9) or less at size 192 (384)
  9. ../nr-ldpc-scripts/tamper_demo.py   the tamper battery
It ends with the list of the long searches that it does NOT repeat, with their recorded times and
the commands that repeat them. Exit status 0 only if every step passed.
"""
import os
import runpy
import sys
import time

if sys.version_info < (3, 10):
    sys.exit("check_all.py: Python 3.10 or later is needed (lowweight_search.py and check_spectra.py use int.bit_count); "
             "this is Python %d.%d." % sys.version_info[:2])
if not __debug__:
    sys.exit("check_all.py: refusing to run with Python optimisation on (-O or PYTHONOPTIMIZE): "
             "lowweight_search.py checks its own lists with assert statements, which optimisation removes.")

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.join(HERE, "..", "nr-ldpc-scripts")
S7 = "5,8,9,15,18,25,26"


def expect(wmax, nonzero):
    """--expect string that fixes the number of codewords of every weight 1..wmax."""
    return ",".join("%d:%d" % (w, nonzero.get(w, 0)) for w in range(1, wmax + 1))


def run(path, args):
    """Run a script in this process as if from the command line; return (exit status, seconds)."""
    saved = sys.argv
    t0 = time.perf_counter()
    try:
        sys.argv = [path] + [str(a) for a in args]
        runpy.run_path(path, run_name="__main__")
        status = 0
    except SystemExit as e:
        status = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
    except Exception as e:                                # noqa: BLE001
        print("EXCEPTION %s: %s" % (type(e).__name__, e))
        status = 1
    finally:
        sys.argv = saved
    sys.stdout.flush()
    return status, time.perf_counter() - t0


def main(argv):
    more = "--more" in argv[1:]
    rest = [a for a in argv[1:] if a != "--more"]
    table = rest[0] if rest else os.path.join(HERE, "bg1_ls1_rows0-5.txt")
    if not os.path.exists(table):
        print("The table file is not here: %s" % table)
        print("It is not stored in this repository. Build it from a copy of TS 38.212 or of a public transcription:")
        print("    python3 bg1tab.py write sionna <5G_bg1.csv> bg1_ls1_rows0-5.txt")
        print("    python3 bg1tab.py write etsi <text of the ETSI PDF made with pdftotext -layout> bg1_ls1_rows0-5.txt")
        print("    python3 bg1tab.py write srsran <base_graph.c> bg1_ls1_rows0-5.txt")
        print("and run this script again. Every checker compares the file's SHA-256 with the pinned value.")
        return 2

    def here(name):
        return os.path.join(HERE, name)

    a = here("lowweight_search.py")
    r = here("restricted_search.py")
    plists = os.path.join(HERE, "certs", "program-a-lists")
    steps = [
        ("1 table facts and identities", here("check_facts.py"), [table]),
        ("2 explicit codewords", here("check_words.py"), [table]),
        ("3 lists of low-weight codewords", here("check_lists.py"), [table]),
        ("4 pairs: no word of weight <= 4, q = 24, 48, 96", here("check_pairs.py"), [table]),
        ("5 small spectra without a search", here("check_spectra.py"), [table]),
        ("6 recorded logs", here("check_logs.py"), []),
        ("7 A: C'(E[4],24), weight <= 5", a, [table, "punct4", 24, 5, "--quiet", "--selfcheck", 1009, "--expect", expect(5, {5: 240})]),
        ("7 A: C(E[4],24), weight <= 5", a, [table, "core4", 24, 5, "--quiet", "--selfcheck", 1009, "--expect", expect(5, {5: 96})]),
        ("7 A: C'(E[4],48), weight <= 5", a, [table, "punct4", 48, 5, "--quiet", "--selfcheck", 1009, "--expect", expect(5, {5: 96})]),
        ("7 A: C(E[4],48), weight <= 7", a, [table, "core4", 48, 7, "--quiet", "--selfcheck", 1009, "--expect", expect(7, {6: 144, 7: 96})]),
        ("7 A: C'(E[4],96), weight <= 6", a, [table, "punct4", 96, 6, "--quiet", "--selfcheck", 1009, "--expect", expect(6, {6: 96})]),
        ("7 A: C(E[4],96), weight <= 6", a, [table, "core4", 96, 6, "--quiet", "--selfcheck", 1009, "--expect", expect(6, {6: 96})]),
        ("7 A: C(E[4],192), weight <= 10", a, [table, "core4", 192, 10, "--quiet", "--selfcheck", 1009, "--expect", expect(10, {10: 384})]),
        ("7 A: blocks {%s}, q = 48" % S7, r, [table, 48, 14, S7, "--expect", expect(14, {8: 48, 12: 96, 14: 1584})]),
        ("7 A: blocks {%s}, q = 96" % S7, r, [table, 96, 14, S7, "--expect", expect(14, {14: 960})]),
        ("7 A: blocks {%s}, q = 192" % S7, r, [table, 192, 14, S7, "--expect", expect(14, {14: 1920})]),
        ("8 lift 96 -> 192, weight <= 8", here("lift_check.py"),
         [table, os.path.join(plists, "words_punct4_Z96_w8.txt"), 96, 8, "--expect-none"]),
        ("8 lift 192 -> 384, weight <= 9", here("lift_check.py"),
         [table, os.path.join(plists, "words_punct4_Z192_w9.txt"), 192, 9, "--expect-none"]),
        ("9 tamper battery", os.path.join(SCRIPTS, "tamper_demo.py"), [table]),
    ]
    if more:
        steps += [
            ("+ A: C(E[4],384), weight <= 11", a, [table, "core4", 384, 11, "--quiet", "--selfcheck", 1009, "--expect", expect(11, {11: 768})]),
            ("+ A: C(E[4],3), weight <= 8", a, [table, "core4", 3, 8, "--quiet", "--selfcheck", 1009, "--dp", "--expect",
                                                 "1:0,2:9,3:24,4:738,5:5673,6:74909,7:634113,8:5966145"]),
            ("+ A: C(E[6],3), weight <= 8", a, [table, "core6", 3, 8, "--quiet", "--selfcheck", 1009, "--expect",
                                                 "1:0,2:9,3:6,4:297,5:1317,6:21895,7:102864,8:1181970"]),
            ("+ A: C(E[4],6), weight <= 6", a, [table, "core4", 6, 6, "--quiet", "--selfcheck", 1009, "--expect", "1:0,2:6,3:0,4:219,5:1518,6:20252"]),
            ("+ A: C(E[6],6), weight <= 6", a, [table, "core6", 6, 6, "--quiet", "--selfcheck", 1009, "--expect", "1:0,2:6,3:0,4:87,5:288,6:5122"]),
            ("+ A: C(E[4],12), weight <= 5", a, [table, "core4", 12, 5, "--quiet", "--selfcheck", 1009, "--expect", "1:0,2:0,3:0,4:90,5:372"]),
            ("+ A: C'(E[4],3), weight <= 6", a, [table, "punct4", 3, 6, "--quiet", "--selfcheck", 1009, "--dp", "--expect",
                                                  "1:0,2:45,3:968,4:15852,5:218232,6:2442557"]),
            ("+ A: C'(E[4],6), weight <= 6", a, [table, "punct4", 6, 6, "--quiet", "--selfcheck", 1009, "--dp", "--expect",
                                                  "1:0,2:12,3:208,4:6621,5:140460,6:2979850"]),
            ("+ A: C'(E[4],12), weight <= 6", a, [table, "punct4", 12, 6, "--quiet", "--selfcheck", 1009, "--expect",
                                                   "1:0,2:0,3:28,4:540,5:7980,6:180720"]),
        ]
    results = []
    t_all = time.perf_counter()
    for label, path, args in steps:
        print("=" * 100)
        print("== %s" % label)
        status, seconds = run(path, args)
        results.append((label, status, seconds))
        print("== %s: %s (%.1f s)" % (label, "passed" if status == 0 else "FAILED, exit status %s" % status, seconds))
    print("=" * 100)
    print("SUMMARY")
    for label, status, seconds in results:
        print("  %-6s %-48s %6.1f s" % ("ok" if status == 0 else "FAILED", label, seconds))
    failed = [label for label, status, _ in results if status != 0]
    print()
    print("NOT REPEATED by this script (exhaustive searches of minutes to hours; step 6 only checked their logs).")
    print("CPU seconds as recorded on 2026-11-11 for program A and on 2026-11-17 for the second program; see README.md.")
    print("  program A, python3 lowweight_search.py <table> ... :")
    print("    punct4 96 8       complete list to weight 8 of C'(E[4],96)                   275 s")
    print("    punct4 192 8      no word of weight <= 8 in C'(E[4],192)                     279 s")
    print("    punct4 192 8 --conv std   the same in the standard's matrix convention       259 s")
    print("    punct4 192 9      exactly 192 words of weight 9 in C'(E[4],192)             3056 s")
    print("    punct4 384 9      no word of weight <= 9 in C'(E[4],384)                    2684 s")
    print("    core6 384 12      no word of weight <= 12 in C(E[6],384)                      82 s")
    print("    core6 384 13      exactly 384 words of weight 13 in C(E[6],384), none lighter 279 s")
    print("    punct4 24 7       control: the words of weight 5, 6, 7 of C'(E[4],24)        103 s")
    print("    punct4 48 8       control: the words of weight 5 to 8 of C'(E[4],48)         632 s")
    if not more:
        print("    core4 384 11      exactly 768 words of weight 11 in C(E[4],384)   56 s   (run by --more)")
    print("  second program (C), ../nr-ldpc-scripts/qcdfs.c: every run listed in certs/recorded_runs.json, each in")
    print("  seconds except these; build steps in README.md, section 6; then in ../nr-ldpc-scripts (k = 0, 1, 2, 3):")
    print("    sh run_qcdfs.sh <log> punct4.tri 192 9 -s k/4:3   exactly 192 words of weight 9 in C'(E[4],192)  6721 s")
    print("    sh run_qcdfs.sh <log> punct4.tri 384 9 -s k/4:3   no word of weight <= 9 in C'(E[4],384)         3893 s")
    print("    sh run_qcdfs.sh <log> punct4.tri 48 7 -s k/4:3    control of the split: 96, 288, 2544 words        87 s")
    print("    sh run_qcdfs.sh <log> punct4.tri 24 7             control: 240, 4084, 57336 words                283 s")
    print("    sh run_qcdfs.sh <log> punct4.tri 96 8             control: 96, 96, 768 words, the list lifted    597 s")
    print("    sh run_qcdfs.sh <log> punct4.tri 48 8             control: 96, 288, 2544, 27456 words           1816 s")
    print()
    if failed:
        print("RESULT: FAILED (%d of %d steps): %s   [%.1f s]" % (len(failed), len(results), "; ".join(failed), time.perf_counter() - t_all))
        return 1
    print("RESULT: ALL %d STEPS PASSED%s in %.1f s" % (len(results), "" if more else " (fast set)", time.perf_counter() - t_all))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
