#!/usr/bin/env python3
"""Checks the explicit codewords of certs/words.json against the table. Standard library only.

For every word it tests, from the definition in nrcode.py:
  1. the word is well formed and every check of rows 1..layers holds (polynomial form);
  2. the same word, written as the standard writes its matrix, fails no scalar check;
  3. its weight, its number of bits in blocks 1 and 2 and its weight on the transmitted blocks are
     the stated ones;
  4. solving blocks 1 and 2 back from the transmitted blocks 3..26 alone gives the stated blocks 1
     and 2, so the transmitted part is a word of the punctured code with exactly this preimage;
  5. for a word with 5 or 6 layers: blocks 1..26 form a word of the 4-layer code, and rows 5 and 6
     force exactly the stated blocks 27 and 28;
  6. if the entry names a set of blocks, the word lies inside it.
Each word is an upper bound on a minimum distance. This script proves no lower bound.

Usage: python3 check_words.py <table> [certs/words.json] [--show ID]
       --show ID prints the term-by-term expansion of every row for that word.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)            # so that nrcode.py is found also under python -I
import nrcode as N  # noqa: E402


def check_entry(table, rec, show=False):
    """Return a list of failure messages for one entry (empty if it passes)."""
    problems = []
    layers, q = rec["layers"], rec["q"]
    nrows, nblocks = N.shape(layers)
    word = N.parse_word(rec["word"])
    if not N.well_formed(word, q, nblocks):
        return ["not a well-formed word of %d blocks at size %d" % (nblocks, q)]
    if show:
        for i in range(1, layers + 1):
            terms = N.row_terms(table, q, word, i)
            if not terms:
                print("      row %d: no block of the word has an entry" % i)
                continue
            parts = ["c_%d (E = %d): %s" % (j, e, " + ".join("x^%d" % k for k in exps)) for (j, e, exps) in terms]
            print("      row %d: %s   -> left over: %s" % (i, " ; ".join(parts), N.row_residue(table, q, word, i) or "nothing"))
    bad = N.failing_rows(table, layers, q, word)
    if bad:
        problems.append("rows that do not vanish: %s" % [i for i, _ in bad])
    nstd = N.standard_form_failures(table, layers, q, word)
    if nstd:
        problems.append("%d scalar checks fail in the standard's matrix form" % nstd)
    w, wt = N.weight(word), N.weight(word, 3)
    if w != rec["weight"]:
        problems.append("weight is %d, stated %d" % (w, rec["weight"]))
    if w - wt != rec["bits_in_blocks_1_2"]:
        problems.append("bits in blocks 1, 2: %d, stated %d" % (w - wt, rec["bits_in_blocks_1_2"]))
    if wt != rec["transmitted_weight"]:
        problems.append("weight on the transmitted blocks is %d, stated %d" % (wt, rec["transmitted_weight"]))
    core = {j: exps for j, exps in word.items() if 3 <= j <= 26}
    c1, c2 = N.solve_blocks_1_2(table, q, core)
    if c1 != sorted(word.get(1, [])) or c2 != sorted(word.get(2, [])):
        problems.append("solving blocks 1, 2 from blocks 3..26 gives %s and %s" % (c1, c2))
    first26 = {j: exps for j, exps in word.items() if j <= 26}
    if N.failing_rows(table, 4, q, first26):
        problems.append("blocks 1..26 are not a word of the 4-layer code")
    if layers >= 5:
        for row, block in ((5, 27), (6, 28)):
            if row > layers:
                continue
            forced = N.row_residue(table, q, first26, row)      # entry of the block is x^0 in this row (fact T3)
            if forced != sorted(word.get(block, [])):
                problems.append("row %d forces block %d = %s" % (row, block, forced))
    if "inside_blocks" in rec and not set(word) <= set(rec["inside_blocks"]):
        problems.append("the word leaves the stated blocks")
    return problems


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    show = argv[argv.index("--show") + 1] if "--show" in argv else None
    if show in args:
        args.remove(show)
    if len(args) < 1:
        print(__doc__)
        return 2
    path = args[1] if len(args) > 1 else os.path.join(HERE, "certs", "words.json")
    print("claim: every word of %s is a codeword with the stated weights" % os.path.basename(path))
    try:
        table = N.pinned_table(args[0])
    except N.TableError as e:
        print("RESULT: FAIL (%s)" % e)
        return 1
    if N.table_facts(table) != (True, True, True):
        print("RESULT: FAIL (table facts T1, T2, T3 do not hold)")
        return 1
    with open(path, encoding="ascii") as f:
        data = json.load(f)
    if data.get("table_sha256") != N.TABLE_SHA256:
        print("RESULT: FAIL (the file names another table)")
        return 1
    ok = True
    seen = set()
    for rec in data["words"]:
        if rec["id"] in seen:
            print("FAIL %s: identifier used twice" % rec["id"])
            ok = False
            continue
        seen.add(rec["id"])
        try:
            problems = check_entry(table, rec, show=(show == rec["id"]))
        except (KeyError, ValueError, TypeError) as e:
            problems = ["malformed entry: %s" % e]
        if problems:
            ok = False
            print("FAIL %-7s %s: %s" % (rec["id"], rec.get("code", "?"), " ; ".join(problems)))
        else:
            print("PASS %-7s %-13s weight %2d, %d in blocks 1, 2, transmitted weight %2d : %s" % (
                rec["id"], rec["code"], rec["weight"], rec["bits_in_blocks_1_2"], rec["transmitted_weight"], rec["shows"]))
            if show == rec["id"]:
                word = N.parse_word(rec["word"])
                print("      %s" % N.show_word(word))
                q = rec["q"]
                pos = sorted((j - 3) * q + t + 1 for j, exps in word.items() if j >= 3 for t in exps)
                print("      positions of the transmitted word, counted from 1 ((block - 3) * %d + exponent + 1): %s" % (q, pos))
    print("words checked: %d" % len(seen))
    print("RESULT: %s" % ("PASS" if ok and seen else "FAIL"))
    return 0 if ok and seen else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
