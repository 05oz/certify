# The maximum-likelihood decoder for the distance-3 surface-code model of Certify Part K: exact logical error probabilities

Version 1.0, December 2026. Daniel Kirtchakov (`05oz`), daniel@halfounce.io, ORCID 0009-0009-5213-4098.

The note is `NOTE.md`, typeset as `NOTE.pdf`. This file says how to replay the checks, lists the files and records
which checks were made before release and which were not.

**Result.** For the two hash-pinned distance-3 certificates of Certify Part K in `partK/` (rotated surface code, one
round, circuit-level depolarizing noise, p = 1/1000 and p = 1/100; 8 detectors, 1 observable, 23 mechanisms), the
maximum-likelihood decoder has the exact logical error probabilities 2.862084619110e-4 and 2.350829737225e-2 (13
significant digits; the exact rationals are in `claims/`), against Part K's 3.358965645735e-4 and 2.714610979781e-2
for its lookup decoder. The two decoders decide differently at 54 of the 256 syndromes, the same 54 at both values of
p, and no syndrome is a tie. These are values for the certificates' law of 23 independent mechanisms with the
stored double-precision probabilities, not for the circuit (the note, section 4).

## Replay

Python 3, standard library only. From this folder:

```sh
shasum -a 256 -c SHA256SUMS                    # or: sha256sum -c SHA256SUMS
python3 -I check_ml_d3.py claims/ml_d3_p1over1000.json
python3 -I check_ml_d3.py claims/ml_d3_p1over100.json
python3 -I -c "import json;a,b=[json.load(open('claims/ml_d3_p1over%s.json'%p)) for p in ('1000','100')];print(all(a[k]==b[k] for k in ('lookup_decision','ml_decision','syndromes_decided_differently')))"
python3 -I tamper/run_tamper.py                # 48 cases: 2 must pass, 46 must fail
python3 -I second-program/ml_d3_b.py partK/certificate_d3_r1_p1over1000_exact.json partK/certificate_d3_r1_p1over100_exact.json
python3 -I figure/make_figure_1.py             # optional: redraws figure/figure-1.svg from the files
```

Expected last lines of the two checker runs, the comparison of the two claim files and the tamper script, in order:

```
PASS: every value field of ml_d3_p1over1000.json equals the value computed from the mechanism list of partK/certificate_d3_r1_p1over1000_exact.json, and every text field its fixed text.
PASS: every value field of ml_d3_p1over100.json equals the value computed from the mechanism list of partK/certificate_d3_r1_p1over100_exact.json, and every text field its fixed text.
True
48 cases, 48 as expected, 0 not
```

Each checker run decides one claim file. The comparison prints `True` when the two claim files have equal fields
`lookup_decision`, `ml_decision` and `syndromes_decided_differently`; with the two PASS runs, this decides the
statements that compare the two values of p (the note, section 3).

The full standard output of every program is in `expected-output/`. The second program also writes the Python version
and its elapsed time to standard error; they are not part of its expected output. The checker and the
second program run in under a second, the tamper script in a few seconds. The checker and the tamper script exit
nonzero on any failure.

## Definitions

A syndrome s is an 8-bit integer whose bit i is detector i, as in the masks `det` of the certificates. P(s, o) is the
probability that the mechanisms that fire have syndrome s (the XOR of their masks) and observable flip o (the XOR of
their observable bits), each mechanism firing independently with the exact probability `p_num / p_den` of the
certificate. For a decoder D, P_L = sum over s of P(s, 1 - D(s)). The lookup decoder is the one of the certificate's
`decoder_spec`: breadth-first search from syndrome 0 with D(0) = 0, the mechanisms applied in their listed order, the
first assignment winning. The maximum-likelihood decoder takes at each s the o with the larger P(s, o).

## What `check_ml_d3.py` does

It reads one claim file and the Part K certificate it names, checks the certificate's SHA-256 against the value pinned
in the program and against the claim, and checks the certificate's `mechanism_list_sha256` by recomputing it as the
certificate's `mechanism_hash_spec` says. It then computes P(s, o) for all 512 pairs in exact rational arithmetic,
rebuilds the lookup decoder and checks that its P_L equals the certificate's `P_L_exact`, rebuilds the
maximum-likelihood decoder (failing if any syndrome is a tie) and lists the syndromes decided differently. It checks
that the claim file is one JSON object with exactly the expected 16 fields in order and no repeated key at any
level, and compares each value field with the value computed: both decision tables (strings of 256 digits,
character s for syndrome s), the list and number of syndromes decided differently, the ties, both values of P_L as
numerator and denominator in lowest terms, in ASCII digits and each with a power-of-2 denominator, and four
decimals rounded half up to 13 significant digits. Numbers must be JSON integers, not floats or booleans.
`source_certificate` must have exactly the fields `file`, `sha256`, `origin` and `mechanism_list_sha256`. The six
descriptive text fields and `source_certificate.origin` are compared with fixed texts; the title's value of p is
taken from the certificate's `model.p`. Any difference, and any malformed input, ends the run with `FAIL` and exit
code 1.

## Controls

`tamper/run_tamper.py` copies the checker, `partK/` and `claims/` into a new temporary folder and runs 48 cases
there: the two claim files, which must pass, and 46 altered cases, which must fail.

* 42 altered claim files, 38 from the claim of p = 1/1000 and 4 from that of p = 1/100: an entry of the
  maximum-likelihood table flipped at a syndrome decided differently and at one decided alike, an entry of the
  lookup table flipped, a syndrome dropped from the list and one added, a changed count, number of ties or number
  of syndromes, the numerator of either value of P_L plus 2 (still in lowest terms) and either denominator doubled,
  P_L (ML) not in lowest terms, a numerator in Arabic-Indic digits, the last digit of each of the four decimals
  changed, a number written as a float or as `false`, a field removed, added or moved, four files that repeat a
  key (written as text), a wrong SHA-256 or mechanism hash in the claim, a claim pointed at the other certificate
  (alone, and with that certificate's two hashes), a fifth key or another `origin` in `source_certificate`, a
  `source_certificate` that is not an object, the title of the other value of p, a changed text field, and in the
  claim of p = 1/100 a flipped entry, a changed numerator, and the decimals and the values of P_L of p = 1/1000.
* Two edits behind the pin: one mechanism probability of the certificate changed, run with a copy of the checker
  pinned to the edited file, once alone (stopped by the certificate's mechanism hash) and once with that hash
  updated (stopped by the comparison with `P_L_exact`).
* Two edits stopped by the pin: one mechanism probability of the certificate changed (the file rewritten in its own
  layout, so that only the edit changes its bytes) and one byte appended.

It deletes its temporary folder at the end.

## Trust base

Trusted: Python and its standard library, and `check_ml_d3.py`. Not trusted: the program that wrote the claim files
(not shipped), `second-program/ml_d3_b.py` (a cross-check written apart: the same values by its own code, with P(s, o)
computed by convolution and again by an inverse Walsh-Hadamard transform) and `figure/make_figure_1.py`. In the second
program, "the note" means Part K's note and "program A" the program that wrote the claim files; the two certificates
must be given as arguments, as above (the default folder it names is not part of this record).

## Checks made, and checks not made

Made on 2026-12-10 (UTC) on the author's machine: the checker on both claim files and the 48 tamper cases under Python
3.9.6, 3.14.7 and 3.15.2, with output identical to `expected-output/` each time; the comparison of the two claim
files, which prints `True`; the second program and the figure script under Python 3.15.2; an AST scan showing that
the four programs import only the standard library. The second
program was written by a separate Claude Opus agent that did not open the first program or the checker, and run by it
under Python 3.9.6, 3.12.14, 3.14.7 and 3.15.2 with byte-identical standard output (155 lines, 18,151 bytes), equal to
`expected-output/second-program.txt`. On 2026-12-10 (UTC) a separate Claude Opus agent that built none of the files
re-ran the programs in a fresh folder and compared the statements of the note and of this file with their sources;
the corrections it asked for were made after that check and were not checked again by a separate party.

On 2026-12-10 (UTC), before release, one review by Claude Mythos 5.2 (model claude-mythos-5-2, Anthropic) read
copies of NOTE.md and README.md with the author's name, address and ORCID removed, SWEEP-RECORD.md, check_ml_d3.py,
SHA256SUMS, the two claim files, the two Part K certificates, the second program, the tamper script, three expected
outputs, the facts printed by the figure script and the list of corrections made after the first check. It ran
nothing and did not see the figure or its script, the PDF, the licence, the second program's output or any outside
source. By reading, without running code, it recomputed the range of the mechanism probabilities, the difference and
ratio of Table 1, the lookup table for syndromes 0 to 31, the syndromes below 48 that are decided differently and
the leading terms at six syndromes, and found no wrong value. Its verdict was FIX, with three must-fix findings (the
sentences comparing the two values of p are decided by no run of the checker; the statement about Z. He's
distance-3 controls; the checker accepts a claim file that repeats a key) and further should-fix findings. A
separate Claude agent then checked each of its findings by runs and against the sources; the corrections, which
include a stricter checker and 32 more tamper cases, were made after these checks and were not checked again by a
separate party. After them the checker and the tamper cases were run again under Python 3.9.6, 3.14.7 and 3.15.2,
with output identical to `expected-output/` each time.

In those checks, on 2026-12-10 (UTC), the same separate agent made two comparisons with scripts that are not part
of this record. No program of the record compares the second program's output with the claim files; the agent
compared `expected-output/second-program.txt` with the two claim files: at both values of p the numerator and
denominator of P_L (ML), the 54 syndromes, the two decisions printed at each of them and the four decimals are
equal. The second program prints the decision tables only at those 54 syndromes. The agent also compared the field
`lookup_decision` of both claim files with the field `decoder_table` of Part H's public distance-3 certificates in
Certify (`wedge-certificates/certificate_d3_r1_p1over1000.json` and `certificate_d3_r1_p1over100.json`, whose
`mechanism_list_sha256` equals that of Part K's certificates): the observable column of each table equals
`lookup_decision` at all 256 syndromes, at both values of p.

Not made: a human review; a replay on a second machine; a comparison with any decoder other than Part K's lookup
decoder (in particular weighted matching); a comparison with an outside exact maximum-likelihood tool, such as the
floating-point `ExactMLDecoder` of qec-certify ([Zhu26] in the note); any computation at distance 5 or with more
than one round; a comparison with the distance-3 controls of Z. He's record doi:10.5281/zenodo.24701997, whose
values are not published (the note, section 5).

## Files

* `NOTE.md`, `NOTE.pdf`: the note. `README.md`: this file. `SWEEP-RECORD.md`: the prior-art sweep. `LICENSE`: the
  Apache License 2.0. `SHA256SUMS`: SHA-256 of every other file.
* `check_ml_d3.py`: the checker.
* `partK/certificate_d3_r1_p1over1000_exact.json`, `partK/certificate_d3_r1_p1over100_exact.json`: byte-for-byte
  copies of Certify's `wedge2-certificates/` files of the same names (Part K, unchanged since v0.11.0,
  doi:10.5281/zenodo.21898343), under the Apache License 2.0 as in Certify.
* `claims/ml_d3_p1over1000.json`, `claims/ml_d3_p1over100.json`: the claims.
* `expected-output/`: `check_p1over1000.txt`, `check_p1over100.txt`, `tamper.txt`, `second-program.txt`.
* `second-program/ml_d3_b.py`; `tamper/run_tamper.py`.
* `figure/make_figure_1.py` and its output `figure-1.svg`; `figure-1.pdf` and `figure-1.png`, made from
  `figure-1.svg` with rsvg-convert 2.62.3 (librsvg): `rsvg-convert -f pdf` and `rsvg-convert -f png -z 4.1667`.

## Licence and citation

Apache License 2.0 for every file of the record (SPDX identifier Apache-2.0; the text is in `LICENSE`). Cite the
record by its DOI, shown on the record's page.
