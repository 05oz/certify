#!/usr/bin/env python3
"""Checks the lists of low-weight codewords in certs/lists.json against the table. Standard library only.

Each list names a code, a weight bound wmax and the representatives of the shift orbits of all
nonzero codewords of weight wmax or less. This script tests what can be tested without a search:
  1. every representative is a codeword of the named code, from the definition in nrcode.py
     (for C'(E[4],q): blocks 1 and 2 are solved from rows 2 and 1, then rows 3 and 4 must hold);
  2. its weight is the stated one and is at most wmax;
  3. the representatives lie in distinct orbits (each is put in a canonical form first);
  4. the number of codewords of each weight, the sum of the orbit sizes q / |stabiliser|, is the stated one;
  5. the stated block supports, the number of bits each full word has in blocks 1 and 2, and the number
     of orbits with such a bit are the ones recomputed here; for a word of C(E[4],q), also its weight in
     the 5-layer code, where row 5 forces block 27;
  6. the two word files under certs/program-a-lists/, which lift_check.py reads, hold exactly the
     orbits of the lists punct4_q96_w8 and punct4_q192_w9.
IT DOES NOT TEST THAT A LIST IS COMPLETE. Completeness is the statement of an exhaustive search
(lowweight_search.py); README.md says which searches check_all runs and which are recorded only.

Usage: python3 check_lists.py <table> [certs/lists.json]
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)            # so that nrcode.py is found also under python -I
import nrcode as N  # noqa: E402

LAYERS = {"core4": 4, "punct4": 4, "core6": 6}
A_FILES = {"punct4_q96_w8": "words_punct4_Z96_w8.txt", "punct4_q192_w9": "words_punct4_Z192_w9.txt"}


def check_list(table, rec):
    """Return (problems, summary) for one list."""
    problems = []
    kind, q, wmax = rec["kind"], rec["q"], rec["wmax"]
    if kind not in LAYERS or q not in N.SIZES:
        return ["unknown code"], ""
    layers = LAYERS[kind]
    reps = {}
    counts = {}
    supports = set()
    with_bits = 0
    for n, orbit in enumerate(rec["orbits"], 1):
        word = N.parse_word(orbit["word"])
        if kind == "punct4":
            member = N.in_punctured_4(table, q, word)
            full = N.preimage(table, q, word) if member else word
            extra = N.weight(full) - N.weight(word)
        else:
            member = N.is_codeword(table, layers, q, word)
            extra = N.weight(word) - N.weight(word, 3)
        if not member:
            problems.append("orbit %d is not a codeword" % n)
            continue
        w = N.weight(word)
        if w != orbit["weight"] or w > wmax or w == 0:
            problems.append("orbit %d has weight %d (stated %d, bound %d)" % (n, w, orbit["weight"], wmax))
        if extra != orbit["bits_in_blocks_1_2_of_the_full_word"]:
            problems.append("orbit %d: %d bits in blocks 1, 2 of the full word, stated %d" % (
                n, extra, orbit["bits_in_blocks_1_2_of_the_full_word"]))
        if "weight_with_the_forced_block_27" in orbit:
            forced = N.row_residue(table, q, word, 5) if kind == "core4" else None     # block 27 has the entry x^0 in row 5
            if forced is None or w + len(forced) != orbit["weight_with_the_forced_block_27"]:
                problems.append("orbit %d: weight with the forced block 27 is not the stated one" % n)
        rep, stab = N.canonical(word, q)
        if rep in reps:
            problems.append("orbit %d repeats an earlier orbit" % n)
            continue
        if q % stab:
            problems.append("orbit %d: stabiliser size %d does not divide %d" % (n, stab, q))
            continue
        reps[rep] = stab
        counts[w] = counts.get(w, 0) + q // stab
        supports.add(tuple(N.block_support(word)))
        if extra:
            with_bits += 1
    stated = {int(w): n for w, n in rec["counts"].items()}
    if counts != stated:
        problems.append("codewords by weight %s, stated %s" % (dict(sorted(counts.items())), dict(sorted(stated.items()))))
    if sorted(supports) != sorted(tuple(s) for s in rec["block_supports"]):
        problems.append("block supports differ from the stated ones")
    if with_bits != rec["orbits_with_a_bit_in_blocks_1_2"]:
        problems.append("%d orbits have a bit in blocks 1, 2, stated %d" % (with_bits, rec["orbits_with_a_bit_in_blocks_1_2"]))
    if rec["id"] in A_FILES:
        path = os.path.join(HERE, "certs", "program-a-lists", A_FILES[rec["id"]])
        try:
            other = set()
            with open(path, encoding="ascii") as f:
                for ln in f:
                    if ln.startswith("#") or not ln.strip():
                        continue
                    other.add(N.canonical(N.parse_word(" ".join(ln.split()[3:])), q)[0])
            if other != set(reps):
                problems.append("%s does not hold the same orbits" % A_FILES[rec["id"]])
        except (OSError, ValueError) as e:
            problems.append("cannot read %s: %s" % (A_FILES[rec["id"]], e))
    summary = "%d orbits, codewords by weight %s, %d block supports" % (
        len(reps), dict(sorted(counts.items())) or "none", len(supports))
    return problems, summary


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    path = argv[2] if len(argv) > 2 else os.path.join(HERE, "certs", "lists.json")
    print("claim: every listed orbit representative of %s is a codeword, and the counts are as stated" % os.path.basename(path))
    print("       (not tested here: that the lists are complete)")
    try:
        table = N.pinned_table(argv[1])
    except N.TableError as e:
        print("RESULT: FAIL (%s)" % e)
        return 1
    with open(path, encoding="ascii") as f:
        data = json.load(f)
    if data.get("table_sha256") != N.TABLE_SHA256:
        print("RESULT: FAIL (the file names another table)")
        return 1
    ok = True
    seen = set()
    for rec in data["lists"]:
        try:
            if rec["id"] in seen:
                raise ValueError("identifier used twice")
            seen.add(rec["id"])
            problems, summary = check_list(table, rec)
        except (KeyError, ValueError, TypeError) as e:
            problems, summary = ["malformed entry: %s" % e], ""
        if problems:
            ok = False
            print("FAIL %-15s %s: %s" % (rec.get("id", "?"), rec.get("code", "?"), " ; ".join(problems)))
        else:
            print("PASS %-15s %-13s weight <= %2d: %s" % (rec["id"], rec["code"], rec["wmax"], summary))
    print("lists checked: %d" % len(seen))
    print("RESULT: %s" % ("PASS" if ok and seen else "FAIL"))
    return 0 if ok and seen else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
