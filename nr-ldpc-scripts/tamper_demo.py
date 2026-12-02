#!/usr/bin/env python3
"""Tamper battery for the checkers in ../nr-ldpc-certificates. Standard library only.

Every control below changes one thing in a copy of a certificate, of the table or of a recorded
log, and the checker named with it must then reject the copy. The unchanged copies must pass.
Nothing in the repository is modified: all copies live in a temporary directory that is removed
at the end. The checkers are called as functions in this process; no child process is started.

  words      a bit moved, deleted, added or moved to another block; a wrong lifting size; wrong
             stated weights; a word that leaves its stated blocks
  lists      a changed exponent; a dropped orbit; the same orbit listed twice; a wrong count; a wrong
             weight bound; a wrong block support; a wrong number of bits in blocks 1 and 2
  table      a table file with one entry changed is refused by its hash; and, with the hash test
             set aside, every explicit word fails as soon as any one table entry that it uses is changed
  logs       a truncated log; a missing part of a split run; a changed count, node number, script
             hash or table hash; a second-program log without its COUNT lines or its exit line; a
             split run of the second program with a part missing, a part given twice, an anchor
             block cut out, or a reported word that the entry does not state

Usage: python3 tamper_demo.py <table>
"""
import contextlib
import copy
import io
import json
import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CERT = os.path.join(HERE, "..", "nr-ldpc-certificates")
sys.path.insert(0, CERT)
import check_lists  # noqa: E402
import check_logs  # noqa: E402
import check_words  # noqa: E402
import nrcode as N  # noqa: E402


def quiet(func, argv):
    """Run a checker's main() without its output; return its exit status (1 on any exception)."""
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            return func(argv)
    except Exception:                                   # noqa: BLE001  (a crash also counts as a rejection)
        return 1


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    table_path = argv[1]
    table = N.pinned_table(table_path)
    tmp = tempfile.mkdtemp(prefix="nr_ldpc_tamper_")
    results = []

    def expect(label, status, should_pass=False):
        good = (status == 0) if should_pass else (status != 0)
        results.append(good)
        print("[%s] %-78s %s" % ("OK " if good else "BAD", label, "accepted" if status == 0 else "rejected"))

    try:
        # ------------------------------------------------------------------ words
        with open(os.path.join(CERT, "certs", "words.json"), encoding="ascii") as f:
            words = json.load(f)
        wpath = os.path.join(tmp, "words.json")

        def run_words(data):
            with open(wpath, "w", encoding="ascii") as f:
                json.dump(data, f)
            return quiet(check_words.main, ["check_words.py", table_path, wpath])

        expect("words 0. control: unchanged copy", run_words(words), should_pass=True)
        index = {rec["id"]: n for n, rec in enumerate(words["words"])}

        def mutated(wid, change):
            data = copy.deepcopy(words)
            change(data["words"][index[wid]])
            return data

        def set_word(text):
            return lambda rec: rec.__setitem__("word", text)

        expect("words 1. W13: one bit moved by one position (x^330 -> x^331 in block 28)",
               run_words(mutated("W13", set_word("6:0 7:196 9:197 11:124 13:164 23:122 24:123 25:123 26:123,253,256 28:279,331"))))
        expect("words 2. W13: one bit deleted (x^279 of block 28)",
               run_words(mutated("W13", set_word("6:0 7:196 9:197 11:124 13:164 23:122 24:123 25:123 26:123,253,256 28:330"))))
        expect("words 3. W13: one bit added (x^5 in block 3)",
               run_words(mutated("W13", set_word("3:5 6:0 7:196 9:197 11:124 13:164 23:122 24:123 25:123 26:123,253,256 28:279,330"))))
        expect("words 4. W13: a bit moved to another block (x^122 from block 23 to block 22)",
               run_words(mutated("W13", set_word("6:0 7:196 9:197 11:124 13:164 22:122 24:123 25:123 26:123,253,256 28:279,330"))))
        expect("words 5. W13: stated weight 12 instead of 13",
               run_words(mutated("W13", lambda rec: rec.__setitem__("weight", 12))))
        expect("words 6. W48: stated transmitted weight 4 instead of 5",
               run_words(mutated("W48", lambda rec: rec.__setitem__("transmitted_weight", 4))))
        expect("words 7. W48: stated 0 bits in blocks 1, 2 instead of 1",
               run_words(mutated("W48", lambda rec: rec.__setitem__("bits_in_blocks_1_2", 0))))
        expect("words 8. W192: lifting size 96 instead of 192",
               run_words(mutated("W192", lambda rec: rec.__setitem__("q", 96))))
        expect("words 9. W384p: the bit of block 2 left out of the stated word",
               run_words(mutated("W384p", set_word("5:139 10:187 12:11 13:85,348 21:156 22:57 24:365 25:169 26:87"))))
        expect("words 10. S48: stated to lie inside blocks {5,8,9,15,25,26} (block 18 removed)",
               run_words(mutated("S48", lambda rec: rec.__setitem__("inside_blocks", [5, 8, 9, 15, 25, 26]))))
        expect("words 11. W13 checked as a word of 4 layers (block 28 does not exist there)",
               run_words(mutated("W13", lambda rec: rec.__setitem__("layers", 4))))

        # ------------------------------------------------------------------ lists
        with open(os.path.join(CERT, "certs", "lists.json"), encoding="ascii") as f:
            lists = json.load(f)
        lpath = os.path.join(tmp, "lists.json")
        lindex = {rec["id"]: n for n, rec in enumerate(lists["lists"])}

        def run_lists(data):
            with open(lpath, "w", encoding="ascii") as f:
                json.dump(data, f)
            return quiet(check_lists.main, ["check_lists.py", table_path, lpath])

        def lmut(lid, change):
            data = copy.deepcopy(lists)
            change(data["lists"][lindex[lid]])
            return data

        expect("lists 0. control: unchanged copy", run_lists(lists), should_pass=True)

        def bump_first_exponent(rec):
            head, rest = rec["orbits"][0]["word"].split(" ", 1)
            block, exps = head.split(":")
            first = exps.split(",")
            first[0] = str((int(first[0]) + 1) % rec["q"])
            rec["orbits"][0]["word"] = "%s:%s %s" % (block, ",".join(first), rest)

        expect("lists 1. punct4_q192_w9: one exponent of the weight-9 word changed", run_lists(lmut("punct4_q192_w9", bump_first_exponent)))
        expect("lists 2. punct4_q24_w5: one of the ten orbits dropped",
               run_lists(lmut("punct4_q24_w5", lambda rec: rec["orbits"].pop())))

        def duplicate_shifted(rec):
            w = N.shift(N.parse_word(rec["orbits"][0]["word"]), 7, rec["q"])
            twin = dict(rec["orbits"][0])
            twin["word"] = " ".join("%d:%s" % (j, ",".join(str(t) for t in w[j])) for j in sorted(w))
            rec["orbits"].append(twin)

        expect("lists 3. core4_q192_w10: a shifted copy of an orbit added as a new orbit", run_lists(lmut("core4_q192_w10", duplicate_shifted)))
        expect("lists 4. punct4_q48_w5: stated count 48 instead of 96",
               run_lists(lmut("punct4_q48_w5", lambda rec: rec["counts"].__setitem__("5", 48))))
        expect("lists 5. punct4_q384_w9: a count stated for the empty list",
               run_lists(lmut("punct4_q384_w9", lambda rec: rec["counts"].__setitem__("9", 384))))
        expect("lists 6. core6_q384_w13: weight bound 12 with the weight-13 orbit still listed",
               run_lists(lmut("core6_q384_w13", lambda rec: rec.__setitem__("wmax", 12))))
        expect("lists 7. punct4_q24_w5: only the four block supports of the unpunctured code stated",
               run_lists(lmut("punct4_q24_w5", lambda rec: rec.__setitem__(
                   "block_supports", [[4, 5, 8, 16, 26], [4, 9, 21, 22, 24], [5, 8, 12, 19, 25], [18, 20, 24, 25, 26]]))))
        expect("lists 8. punct4_q192_w9: 0 bits in blocks 1, 2 stated for the full word",
               run_lists(lmut("punct4_q192_w9", lambda rec: rec["orbits"][0].__setitem__("bits_in_blocks_1_2_of_the_full_word", 0))))
        expect("lists 9. punct4_q192_w9: the word given with its block-2 bit (not a transmitted word)",
               run_lists(lmut("punct4_q192_w9", lambda rec: rec["orbits"][0].__setitem__(
                   "word", "2:0 8:111 21:48 22:99 24:19,61,186 25:58,61,186"))))
        expect("lists 10. core4_q384_w11: stated as a list of C'(E[4],384)",
               run_lists(lmut("core4_q384_w11", lambda rec: rec.__setitem__("kind", "punct4"))))

        # ------------------------------------------------------------------ table
        raw = open(table_path, "rb").read().decode("ascii").split("\n")
        row = raw[1].split()
        row[5] = str(int(row[5]) + 1)                        # row 1, column 6: 181 -> 182
        raw[1] = " ".join(row)
        bad_table = os.path.join(tmp, "table_altered.txt")
        with open(bad_table, "w", encoding="ascii") as f:
            f.write("\n".join(raw))
        expect("table 1. one entry changed (row 1, column 6): check_words refuses the file",
               quiet(check_words.main, ["check_words.py", bad_table]))
        expect("table 2. the same file: check_lists refuses it",
               quiet(check_lists.main, ["check_lists.py", bad_table]))
        broken = total = 0
        for rec in words["words"]:
            word = N.parse_word(rec["word"])
            for i in range(rec["layers"]):
                for j in word:
                    if table[i][j - 1] < 0:
                        continue
                    alt = [list(r) for r in table]
                    alt[i][j - 1] += 1
                    total += 1
                    if N.failing_rows(alt, rec["layers"], rec["q"], word):
                        broken += 1
        good = broken == total and total > 0
        results.append(good)
        print("[%s] %-78s %d of %d" % ("OK " if good else "BAD",
              "table 3. hash test set aside: a word fails when a table entry it uses is changed", broken, total))

        # ------------------------------------------------------------------ logs
        with open(os.path.join(CERT, "certs", "recorded_runs.json"), encoding="ascii") as f:
            runs = json.load(f)
        rpath = os.path.join(tmp, "recorded_runs.json")
        with open(rpath, "w", encoding="ascii") as f:
            json.dump(runs, f)

        def run_logs(change=None, runs_data=None):
            logs = os.path.join(tmp, "logs")
            if os.path.isdir(logs):
                shutil.rmtree(logs)
            shutil.copytree(os.path.join(CERT, "logs"), logs)
            if change:
                change(logs)
            path = rpath
            if runs_data is not None:
                path = os.path.join(tmp, "runs_altered.json")
                with open(path, "w", encoding="ascii") as f:
                    json.dump(runs_data, f)
            return quiet(check_logs.main, ["check_logs.py", path, logs])

        def edit(rel, func):
            def change(logs):
                p = os.path.join(logs, rel)
                with open(p, encoding="utf-8") as f:
                    text = f.read()
                new = func(text)
                if new == text:
                    raise RuntimeError("the control did not change the log")
                with open(p, "w", encoding="utf-8") as f:
                    f.write(new)
            return change

        a384 = os.path.join("program-a", "punct4_Z384_w9_a8-26.log")
        a192 = os.path.join("program-a", "punct4_Z192_w9_a8-26.log")
        s13 = os.path.join("second-program", "core6_Z384_w13.log")
        expect("logs 0. control: unchanged copy", run_logs(), should_pass=True)
        expect("logs 1. program A, 384, weight <= 9: last part truncated after the search line",
               run_logs(edit(a384, lambda t: t[:t.index("every listed word")])))
        expect("logs 2. the same run: its middle part (anchor blocks 5 to 7) missing",
               run_logs(lambda logs: os.remove(os.path.join(logs, "program-a", "punct4_Z384_w9_a5-7.log"))))
        expect("logs 3. the same run: the lines of anchor blocks 20 to 26 cut out",
               run_logs(edit(a384, lambda t: "\n".join(ln for ln in t.split("\n") if not any(
                   ln.startswith("  anchor block %d:" % b) for b in range(20, 27))))))
        expect("logs 4. program A, 192, weight <= 9: '192 codewords' of weight 9 changed to '0 codewords'",
               run_logs(edit(a192, lambda t: t.replace("  weight  9: 192 codewords", "  weight  9: 0 codewords"))))
        expect("logs 5. the same log: node number changed",
               run_logs(edit(a192, lambda t: t.replace("search: 48815780 nodes", "search: 48815781 nodes"))))
        expect("logs 6. the same log: script hash line changed (a log of another program version)",
               run_logs(edit(a192, lambda t: t.replace("this script sha256 5", "this script sha256 6"))))
        expect("logs 7. the same log: table hash line changed",
               run_logs(edit(a192, lambda t: t.replace("table sha256 188e", "table sha256 288e"))))
        expect("logs 8. second program, C(E[6],384), weight <= 13: COUNT lines removed",
               run_logs(edit(s13, lambda t: "\n".join(ln for ln in t.split("\n") if not ln.startswith("COUNT ")))))
        expect("logs 9. the same log: the exit line removed",
               run_logs(edit(s13, lambda t: "\n".join(ln for ln in t.split("\n") if not ln.startswith("# exit ")))))
        altered = copy.deepcopy(runs)
        for entry in altered["runs"]:
            if entry["id"] == "A-punct4-384-w9":
                entry["counts"] = {"9": 384}
        expect("logs 10. the entry of the 384 run states 384 words of weight 9 (the logs state none)",
               run_logs(runs_data=altered))
        q384 = [os.path.join("second-program", "punct4_Z384_w9_s%dof4.log" % k) for k in range(4)]
        expect("logs 11. second program, 384, weight <= 9, four parts: part 2 missing",
               run_logs(lambda logs: os.remove(os.path.join(logs, q384[2]))))
        expect("logs 12. the same run: part 3 replaced by a copy of part 0",
               run_logs(lambda logs: shutil.copyfile(os.path.join(logs, q384[0]), os.path.join(logs, q384[3]))))
        expect("logs 13. the same run: the line of one anchor block cut out of part 1",
               run_logs(edit(q384[1], lambda t: "\n".join(ln for ln in t.split("\n") if not ln.startswith("ANCHOR 7 ")))))
        expect("logs 14. the same run: a line that reports one word of weight 9 added to part 0",
               run_logs(edit(q384[0], lambda t: t.replace("TOTAL nodes", "TALLY 5 9 1 1\nTOTAL nodes", 1))))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    ok = all(results)
    print("TAMPER BATTERY %s: %d of %d controls behaved as expected" % ("PASS" if ok else "FAIL", sum(results), len(results)))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
