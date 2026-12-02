#!/usr/bin/env python3
"""Checks the recorded logs of the exhaustive searches against certs/recorded_runs.json.
Standard library only.

A LOG IS A RECORD, NOT A PROOF. This script does not repeat any search. It confirms that each
recorded run is complete and says what README.md and the note say it says, so that a truncated or
altered log, or a log of another program version, is noticed:
  program A (lowweight_search.py), files under logs/program-a/:
    - the log names the code and the weight bound of its entry;
    - the script hash printed in the log is the SHA-256 of the lowweight_search.py in this directory;
    - the table hash is the pinned one, and for C'(E[4],q) the log reports "kernel of the derived
      rows = C': True";
    - one line per weight 1..wmax, one "search:" line and the final "exit status 0" are present;
    - a run over all anchor blocks has its RESULT line; a run split by anchor blocks has one line
      per anchor block, and the files of an entry together cover every block exactly once;
    - the numbers of codewords by weight, added over the files, and the number of nodes are the
      ones of the entry.
  second program (qcdfs.c), files under logs/second-program/:
    - the header names the matrix, the lifting size, the weight bound, direction -1 and pruning mode 2;
    - one ANCHOR line per allowed block, one TOTAL line, one COUNT line per weight (one PARTIAL line
      per weight in a part of a split run), and "# exit 0";
    - the parts of a split run are parts k = 0..K-1 of the same split;
    - the numbers of codewords are recomputed from the TALLY lines (lifting size times the sum of
      count / m, the rule in the header of qcdfs.c); they equal the COUNT lines of an unsplit run;
    - counts and nodes, added over the parts, are the ones of the entry.

Usage: python3 check_logs.py [certs/recorded_runs.json [logs directory]]
"""
import hashlib
import json
import os
import re
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE_SHA256 = "188e5c37425d31eb88bf6bec71d3207a8ed43a662ccac96df0fc14b41239bdd2"
FIRST_LAST = {"core4": (1, 26), "punct4": (3, 26), "core6": (1, 28)}
NAME = {"core4": "C(E[4],%d)", "punct4": "C'(E[4],%d)", "core6": "C(E[6],%d)"}
BAD_WORDS = ("DISAGREES", "NOT THE EXPECTED", "internal error", "Traceback", "FATAL", "fatal:")


def read_lines(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read().split("\n")


def check_a(entry, script_sha, logs_dir):
    problems = []
    kind, q, wmax = entry["kind"], entry["q"], entry["wmax"]
    first, last = FIRST_LAST[kind]
    counts = {}
    nodes = 0
    cpu = 0.0
    covered = []
    for name in entry["files"]:
        path = os.path.join(logs_dir, "program-a", name)
        try:
            lines = read_lines(path)
        except OSError:
            problems.append("%s: missing" % name)
            continue
        text = "\n".join(lines)
        for bad in BAD_WORDS:
            if bad in text:
                problems.append("%s: contains '%s'" % (name, bad))
        want = "claim: complete list of the codewords of weight <= %d of %s" % (wmax, NAME[kind] % q)
        if lines[0] != want:
            problems.append("%s: first line is not '%s'" % (name, want))
        if "this script sha256 %s" % script_sha not in lines:
            problems.append("%s: not a log of the lowweight_search.py in this directory" % name)
        if "table sha256 %s (as expected) ; convention %s" % (TABLE_SHA256, entry.get("convention", "poly")) not in lines:
            problems.append("%s: table hash or convention line missing" % name)
        if kind == "punct4" and not any(ln.endswith("kernel of the derived rows = C': True") for ln in lines):
            problems.append("%s: no confirmation that the derived rows define C'" % name)
        search = [re.match(r"search: (\d+) nodes ; .* ; cpu ([\d.]+) s$", ln) for ln in lines]
        search = [m for m in search if m]
        if len(search) != 1:
            problems.append("%s: %d 'search:' lines" % (name, len(search)))
            continue
        nodes += int(search[0].group(1))
        cpu += float(search[0].group(2))
        anchors = [int(m.group(1)) for m in (re.match(r"  anchor block (\d+): \d+ nodes, ", ln) for ln in lines) if m]
        split = len(entry["files"]) > 1
        per_weight = {}
        for ln in lines:
            m = re.match(r"  weight +(\d+): (\d+) codewords( with lowest block among the anchors used)? \((\d+) anchored words listed\)$", ln)
            if m:
                w = int(m.group(1))
                if w in per_weight:
                    problems.append("%s: weight %d listed twice" % (name, w))
                if bool(m.group(3)) != split:
                    problems.append("%s: weight line is of the wrong kind (split or not)" % name)
                per_weight[w] = int(m.group(2))
        if sorted(per_weight) != list(range(1, wmax + 1)):
            problems.append("%s: weight lines are not exactly 1..%d" % (name, wmax))
        for w, n in per_weight.items():
            counts[w] = counts.get(w, 0) + n
        has_result = any(ln.startswith("RESULT: ") for ln in lines)
        if split:
            if has_result:
                problems.append("%s: a split run must not print a RESULT line" % name)
            if not anchors or anchors != list(range(anchors[0], anchors[-1] + 1)):
                problems.append("%s: anchor lines missing or not consecutive" % name)
            covered += anchors
        else:
            if not has_result:
                problems.append("%s: no RESULT line" % name)
            if anchors and anchors != list(range(first, last + 1)):
                problems.append("%s: anchor lines do not cover blocks %d..%d" % (name, first, last))
        tail = [ln for ln in lines if ln.strip()]
        if "exit status 0" not in tail[-3:]:
            problems.append("%s: does not end with 'exit status 0'" % name)
    if len(entry["files"]) > 1 and sorted(covered) != list(range(first, last + 1)):
        problems.append("the files do not cover the anchor blocks %d..%d exactly once" % (first, last))
    return problems, counts, nodes, cpu


def check_q(entry, logs_dir):
    problems = []
    q, wmax = entry["q"], entry["wmax"]
    counts = {}
    tally = {}
    nodes = 0
    cpu = 0.0
    parts = []
    for name in entry["files"]:
        path = os.path.join(logs_dir, "second-program", name)
        try:
            lines = read_lines(path)
        except OSError:
            problems.append("%s: missing" % name)
            continue
        text = "\n".join(lines)
        for bad in BAD_WORDS:
            if bad in text:
                problems.append("%s: contains '%s'" % (name, bad))
        head = [re.match(r"# qcdfs matfile=(\S+) Z=(\d+) wmax=(\d+) dir=(-?\d+) pmode=(\d) NR=(\d+) NB=(\d+) monomials=(\d+) ", ln) for ln in lines]
        head = [m for m in head if m]
        if len(head) != 1:
            problems.append("%s: %d header lines" % (name, len(head)))
            continue
        h = head[0]
        got = (h.group(1), int(h.group(2)), int(h.group(3)), int(h.group(4)), int(h.group(5)), int(h.group(8)))
        want = (entry["matrix"], q, wmax, -1, 2, entry["monomials"])
        if got != want:
            problems.append("%s: header %s, expected %s" % (name, got, want))
        allowed = [ln for ln in lines if ln.startswith("# allowed blocks:")]
        blocks = allowed[0].split(":")[1].split() if allowed else []
        if [int(b) for b in blocks] != entry["allowed_blocks_from_0"]:
            problems.append("%s: allowed blocks differ from the entry" % name)
        anchors = [int(m.group(1)) for m in (re.match(r"ANCHOR (\d+) nodes \d+ ", ln) for ln in lines) if m]
        if anchors != [int(b) for b in blocks]:
            problems.append("%s: ANCHOR lines are not one per allowed block" % name)
        total = [re.match(r"TOTAL nodes (\d+) cpu ([\d.]+)$", ln) for ln in lines]
        total = [m for m in total if m]
        if len(total) != 1:
            problems.append("%s: %d TOTAL lines" % (name, len(total)))
            continue
        nodes += int(total[0].group(1))
        cpu += float(total[0].group(2))
        sp = [re.match(r"# split: job (\d+) of (\d+) at depth (\d+)$", ln) for ln in lines]
        sp = [m for m in sp if m]
        parts.append((int(sp[0].group(1)), int(sp[0].group(2)), int(sp[0].group(3))) if sp else None)
        own = {}
        for ln in lines:
            m = re.match(r"TALLY (\d+) (\d+) (\d+) (\d+)$", ln)
            if m:
                w, bits, number = int(m.group(2)), int(m.group(3)), int(m.group(4))
                own[w] = own.get(w, Fraction(0)) + Fraction(q * number, bits)
        for w, v in own.items():
            tally[w] = tally.get(w, Fraction(0)) + v
        kind = "PARTIAL" if sp else "COUNT"
        per_weight = {}
        for ln in lines:
            m = re.match(r"%s (\d+) (\w+ )?(\d+)" % kind, ln)
            if m:
                per_weight[int(m.group(1))] = int(m.group(3))
        if sorted(per_weight) != list(range(1, wmax + 1)):
            problems.append("%s: %s lines are not exactly 1..%d" % (name, kind, wmax))
        if not sp:
            for w, n in per_weight.items():
                counts[w] = counts.get(w, 0) + n
                if own.get(w, Fraction(0)) != n:
                    problems.append("%s: COUNT %d is not what the TALLY lines give" % (name, w))
        if not any(ln.startswith("# exit 0 ") for ln in lines):
            problems.append("%s: no '# exit 0' line" % name)
    if len(entry["files"]) > 1:
        ks = sorted(p[0] for p in parts if p)
        same = len(set((p[1], p[2]) for p in parts if p)) == 1 and None not in parts
        if not same or ks != list(range(len(entry["files"]))) or parts[0][1] != len(entry["files"]):
            problems.append("the files are not the parts 0..K-1 of one split")
    elif parts and parts[0] is not None:
        problems.append("a single file must not be a part of a split")
    if len(entry["files"]) > 1:
        for w, v in tally.items():
            if v.denominator != 1:
                problems.append("the TALLY lines of the parts do not add up to a whole number at weight %d" % w)
            else:
                counts[w] = int(v)
    return problems, counts, nodes, cpu


def main(argv):
    path = argv[1] if len(argv) > 1 else os.path.join(HERE, "certs", "recorded_runs.json")
    logs_dir = argv[2] if len(argv) > 2 else os.path.join(HERE, "logs")
    print("claim: every recorded search log is complete and reports the counts stated in %s" % os.path.basename(path))
    print("       (a log is a record of a run; nothing is searched again here)")
    with open(os.path.join(HERE, "lowweight_search.py"), "rb") as f:
        script_sha = hashlib.sha256(f.read()).hexdigest()
    with open(path, encoding="ascii") as f:
        data = json.load(f)
    ok = True
    n = 0
    for entry in data["runs"]:
        n += 1
        try:
            if entry["program"] == "A":
                problems, counts, nodes, cpu = check_a(entry, script_sha, logs_dir)
            elif entry["program"] == "second":
                problems, counts, nodes, cpu = check_q(entry, logs_dir)
            else:
                raise ValueError("unknown program")
            stated = {int(w): c for w, c in entry["counts"].items()}
            got = {w: c for w, c in counts.items() if c}
            if not problems and got != stated:
                problems.append("codewords by weight %s, stated %s" % (got, stated))
            if not problems and nodes != entry["nodes"]:
                problems.append("%d nodes, stated %d" % (nodes, entry["nodes"]))
        except (KeyError, ValueError, TypeError, IndexError) as e:
            problems, nodes, cpu = ["malformed entry: %s" % e], 0, 0.0
        if problems:
            ok = False
            print("FAIL %-22s %s" % (entry.get("id", "?"), " ; ".join(problems)))
        else:
            what = ", ".join("%d of weight %d" % (c, w) for w, c in sorted(stated.items())) or "none"
            print("PASS %-22s %-13s weight <= %2d: codewords: %s ; %d nodes, %.1f CPU s, %d file%s" % (
                entry["id"], entry["code"], entry["wmax"], what, nodes, cpu, len(entry["files"]),
                "" if len(entry["files"]) == 1 else "s"))
    print("recorded runs checked: %d" % n)
    print("RESULT: %s" % ("PASS" if ok and n else "FAIL"))
    return 0 if ok and n else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
