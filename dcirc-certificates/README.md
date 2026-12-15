# Certificates for the circuit-level distance of six bivariate-bicycle memory circuits (Tesseract test data)

Version 1.0, December 2026. All dates are UTC. Daniel Kirtchakov (`05oz`), daniel@halfounce.io, ORCID 0009-0009-5213-4098.

The note is `NOTE.md`, typeset as `NOTE.pdf`. This file says how to replay the checks, states the lemmas that the
checker relies on, lists the files and records which checks were made before release and which were not.

**Result.** For the six hash-pinned circuit files in `circuits/`, the circuit-level distance of the detector error
model that `check_dcirc.py` derives from each file is 6 (`bb72_Z`, `bb72_X`) and 8 (`bb90_Z`, `bb90_X`, `bb108_Z`,
`bb108_X`). These values are public (section 5 of the note); the record adds proof objects tied to the files' bytes.

## Replay

Python 3, standard library only. From this folder:

```sh
shasum -a 256 -c SHA256SUMS                    # or: sha256sum -c SHA256SUMS
for m in bb72_Z bb72_X bb90_Z bb90_X bb108_Z bb108_X; do python3 -I check_dcirc.py $m.manifest.json; done
python3 -I tamper/run_tamper.py                # 16 controls on the two [[108,8,10]] manifests
cd controls/forged-bb72 && python3 -I ../../check_dcirc.py forged.manifest.json; cd ../..   # must FAIL
python3 -I figure/make_figure_1.py             # optional: redraws figure/figure-1.svg from the files
```

Expected last lines, in order:

```
PASS: d_circ = 6
PASS: d_circ = 6
PASS: d_circ = 8
PASS: d_circ = 8
PASS: d_circ = 8
PASS: d_circ = 8
16 controls, 16 as expected
ALL EXPECTATIONS MET
FAIL: listed projected set [0, 4, 87, 98, 107] is not a projected logical set
```

The full output of each manifest check is in `expected-output/`; there the first line, which names the folder of
`lrat_check.py`, reads `<dir>`. On one core each manifest took about 10 to 50 seconds in the runs made on
2026-12-09 and 2026-12-10 (UTC), under Python 3.9.6 to 3.15.2, and the tamper controls about one to two minutes. The
checker exits nonzero on any failure. Two environment variables are read. `LRAT_CHECK` names another LRAT
checker to use; with it set, the verdict rests on the program it names. For the replay of this record leave it
unset and check that the first output line shows SHA-256
`66674c545f34e102e666fc536e348255edc78cad38091dfeab3003c702717220`. `DCIRC_JOBS` (default 1) sets how many proof
replays run at once; the verdict does not depend on it.

## Definitions

A circuit's **detector error model** lists its **mechanisms**: the distinct nonzero pairs (detector set, observable
set) produced by one elementary fault, that is, by one non-identity Pauli of a `DEPOLARIZE1` or `DEPOLARIZE2`
channel, one `X_ERROR`, `Y_ERROR` or `Z_ERROR`, or one measurement flip. **d_circ** is the least number of distinct
mechanisms whose XOR flips no detector and flips at least one logical observable. This equals the least number of
elementary faults that do so, because a minimum set never uses two faults with the same mechanism, and a fault with no
effect never helps. In each TICK layer of these circuits every reset, gate and measurement, and every idle qubit after
its first reset, carries a fault channel (a reading of the files, not checked by `check_dcirc.py`); SI1000 sets only
the probabilities, so d_circ depends only on which mechanisms exist.

## What `check_dcirc.py` does

For a manifest it prints PASS or FAIL, or stops with a Python error; it exits nonzero on any failure. A manifest that
gives neither a witness nor a bound gets no verdict; all six manifests give both.

1. **Circuit.** It checks the circuit file's SHA-256 against the manifest, when the manifest gives one (all six do).
2. **Detector error model, without Stim.** It parses the `.stim` file, a subset of the format: `QUBIT_COORDS`,
   `R`/`RX`, `M`/`MX`/`MR`/`MRX`, `H`, `CZ`, `CX`, the Pauli and depolarizing channels, `DETECTOR`,
   `OBSERVABLE_INCLUDE`, `SHIFT_COORDS`, `TICK`, and `REPEAT`, which is flattened, and the aliases `MZ`, `MRZ`, `RZ`,
   `CNOT` and `ZCX`. Any other instruction is rejected. It back-propagates
   detector and observable sensitivities through H, CZ, CX, resets and measurements; each elementary fault becomes a
   bitmask over detectors and observables, and the distinct nonzero masks are the model. It checks determinism: at
   every Z reset, every Z measurement and the circuit start, the back-propagated operator of every detector and
   observable must commute with Z (and with X at the X-type ones). A `CX`, `CNOT` or `ZCX` instruction whose
   target pairs share a qubit is processed in the wrong order, and the parser accepts some inputs that Stim rejects
   (a stray `}`, `rec[-0]`, an observable record beyond the first measurement, zero-probability channels). The six
   files contain no CX, CNOT or ZCX instruction and none of these inputs.
3. **Upper bound.** The witness is a list of fault labels (flattened instruction index, qubits, Pauli). The checker
   recomputes each fault's mask from step 2 and requires the masks to be distinct and nonzero, their XOR to flip no
   detector, and the XOR to flip at least one observable.
4. **Lower bound.** It checks the premises of the lemmas below, regenerates every CNF deterministically from the model
   (no CNF is read from disk), and replays every LRAT proof against it with `lrat_check.py`. It requires every listed
   projected set to be a projected logical set, and it prints `PASS: d_circ = W` only when the witness weight W is
   exactly one more than the refuted weight w; otherwise it prints the interval.

## The lower-bound argument

Let M be the model, and let F ⊆ M be a *logical set*: zero syndrome and a nonzero observable.

**L1 (relaxation).** Keep only the detectors whose x-coordinate has a fixed parity: odd x (the Z checks) for Z memory,
even x for X memory. Project each mechanism onto the kept detectors plus the observables. The mechanisms of F that
survive with odd multiplicity form a relaxed logical set of size at most |F|, so it suffices to refute the relaxed
model. Dropping constraints is sound for any choice of kept detectors. The checker rejects a relaxed column with an
empty detector set (a logical set of weight 1) and two relaxed columns with the same detector set (weight 2).

**L2 (time projection).** Let φ be the linear map on relaxed detectors (x, y, t) ↦ (x, y), the sum over time. If F is
relaxed-logical, the classes of odd multiplicity under φ form a projected logical set, of weight exactly
|F| − z − 2p. Here z counts the columns of F with zero projection, which flip no observable: the checker rejects a projected
column with an empty detector set and a nonempty observable set, and two projected columns with the same detector
set and different observable sets (it stops with a Python error on either), so a class is determined by its
projected detector set; and p = Σ_c ⌊m_c / 2⌋ counts the cancelling pairs, where m_c is the
number of columns of F in the nonzero class c.

**L3 (translations).** The coordinate shifts (2, 0) and (0, 2) on the 2l × 2m torus act on detectors. For each
generator the checker verifies that the shift maps the detector set of every column onto the detector set of a
column (a column permutation); that rowspan(H) + rowspan(O) is invariant under it, so "zero syndrome and some
observable flipped" is preserved (in both directions, the group being finite); and that on the relaxed model the
action commutes with φ.

**L4 (connectivity).** A logical set of minimum weight is connected in the graph in which two columns are adjacent
when they share a detector: each connected component has zero syndrome, so a component with a nonzero observable is
itself logical. Hence, if w is the minimum, every element lies within distance w − 1 of any fixed element. The CNF
of step k uses only variables in the ball of radius w − 1 around rep_k, computed in the graph without the columns of
O_1, ..., O_{k−1} (L5 says why that suffices), with a sound reachability encoding: z[e, s] means "e is chosen and reachable from the
anchor in at most s steps through chosen columns", and every chosen column needs z[e, w − 1].

**L5 (ladder).** Let O_1, ..., O_K be the orbits of the translation group on the anchor set S, with representative
rep_k = min O_k. Step k forces x[rep_k] = 1 and excludes O_1, ..., O_{k−1}. Let F be a connected logical set of weight at most
w that meets S (by L6 on the direct route; always on the projected route, where S is every column). Let k be the
lowest index of an orbit that meets F, and translate an element of F ∩ O_k to rep_k. Orbits are invariant under the
group, so the translate meets no O_j with j < k; it is logical (L3), connected and of the same weight, and its
elements lie within w − 1 steps of rep_k along the translate itself, hence in the ball computed with O_1, ...,
O_{k−1} removed. It satisfies step k.
The checker verifies that S is a union of orbits.

**L6 (time shift; direct-ladder route only).** τ is the partial map on columns that shifts all detectors by t ↦ t − 1.
It is defined only where a column with the shifted detector set and the same observable set exists. If F ⊆ dom(τ), then
τF is logical, with the same size and connectivity, and its sum of t is strictly smaller. So F may be assumed to meet
S := M \ dom(τ), the round-0 anchor set.

**Direct-ladder route** ([[72,12,6]], w = 5) uses L1 and L3 to L6. Each orbit of S gets one CNF, with XOR chains (cut
size 3) for the kept detectors, an XOR-defined literal for each observable and their OR, a sequential counter for at
most w, the anchor, the exclusions and the reachability encoding of L4. For `bb72_Z` the relaxed model has 2,232
columns and S has 360 columns in 10 orbits.

**Projection route** ([[90,8,10]] and [[108,8,10]], w = 7).

* *(a) Projected ladder.* Apply L3 to L5 to the projected model, with all columns as the anchor set and no time shift.
  Every projected logical set of weight at most w found at step k is listed in `certs/*_solutions.json` and excluded
  by a blocking clause ¬x_{c1} ∨ ... ∨ ¬x_{cm}; each blocked step is refuted by an LRAT proof. The list comes from an
  untrusted enumeration; its completeness is shown by the refutation of the blocked step. The checker requires every
  listed set to be a projected logical set with w − 1 or w elements. A blocking clause excludes exactly the sets that
  contain its listed set. Let Q0 be a projected logical set of minimum weight m; Q0 is connected (L4). If m ≤ w − 2,
  a translate of Q0 satisfies a ladder step (L5) and contains no listed set, each of which has at least w − 1
  elements; so it satisfies the blocked step, which is refuted. Hence m ≥ w − 1.
* *Every projected logical set Q of weight at most w is connected.* Distinct components share no detector, so each has
  zero syndrome. One component flips an observable, so it has weight at least w − 1; the rest would then be a single
  column with zero syndrome, which cannot exist, since every projected column has a nonempty detector set (checked).
  So some translate gQ satisfies a ladder step without its blocking clauses and therefore contains a listed set P.
  Since |P| ≥ w − 1, the same one-column argument gives gQ = P.
* *(b) Lifts.* Let F be relaxed-logical with |F| ≤ w, and let Q be its classes of odd multiplicity under φ. Q is a
  projected logical set (L2) with |Q| = |F| − z − 2p. Since |Q| ≥ w − 1, this forces p = 0, so every class of Q holds
  exactly one column of F, and F also holds z ≤ w − |Q| columns with zero projection. Translate by g with gQ = P. The
  translation commutes with φ (L3), so gF is relaxed-logical: one column from each φ-preimage class of P plus at most
  w − |P| zero-projection columns. That is exactly the lift CNF for P, which is refuted by an LRAT proof for every
  listed P.
* Hence no relaxed logical set of weight at most w exists; by L1 no logical set does either, and d_circ ≥ w + 1. When
  the projected minimum is w (`bb90_Z`, `bb90_X`, `bb108_Z`), the lifts allow no zero-projection column; for `bb108_X`
  the projected minimum is 6 = w − 1, and the lifts of its 6-element listed sets allow one.

For `bb108_Z` the relaxed model (594 Z-type detectors) has 5,508 columns, the projected model has 270 columns on 54
spatial checks, and 540 relaxed columns project to zero (Figure 1 of the note).

## Controls

* `tamper/run_tamper.py` writes each modified input to a temporary folder (nothing here is changed) and runs the
  checker: T1 a witness fault dropped, T2 a witness fault label altered, T3 one LRAT hint deleted, T4 one listed set
  and its lift proof removed, T5 (`bb108_Z` only) the final data measurement made noiseless with the hash updated, T6 a
  wrong circuit hash, T7 generators of a proper subgroup ((2,0),(0,4)),
  which doubles the number of orbits so that the proof count no longer matches, T9 two ladder proofs swapped: all must FAIL. T8 (`bb108_Z`
  only) deletes one `DEPOLARIZE2` target pair inside the `REPEAT` block; other faults produce the same signatures, the
  mechanism set is unchanged (41,958), and the checker must PASS. On 2026-12-09 all 16 behaved as stated.
  No control gives the checker a translation that is not an automorphism; on the projection route that input stops
  with a Python error (ValueError), not a FAIL line.
* `controls/forged-bb72/` is a forged manifest for `bb72_Z` (true value 6) that claims a projection-route lower bound
  at w = 6 by listing and blocking 121 sets of 5 columns, at least one of which is not a projected logical set; its
  proofs replay under the earlier checker; this checker rejects it before any replay. An earlier version of the checker (SHA-256 `986f700c255beea37593fd1c39c12327aabed1148953cb88331ca52ed1b16e15`,
  staged in October 2026 and not released) accepted it and printed a false lower bound. This checker rejects it with
  the line shown above, as it rejects `forged_nowit.manifest.json`, the same manifest without a witness.

## Trust base

Trusted: Python 3 and its standard library; `check_dcirc.py` (SHA-256 `8cef810318e06759deabd70023eaaf2df57d53a2c1fd63332e2c2e4fbab5f8e8`),
that is, its parser and back-propagation, its checks of the premises of L1 to L6, and its CNF encodings (every
set that the lemmas assign to a CNF must satisfy it: for a ladder step k, the translate given by L5 of a connected
logical set of weight at most w, moved earlier by L6 on the direct route; for a lift of P, the translate gF of route
(b)); `lrat_check.py` (SHA-256
`66674c545f34e102e666fc536e348255edc78cad38091dfeab3003c702717220`), byte-identical to `k34-scripts/lrat_check.py`
of Certify Part G; and the lemmas L1 to L6, which are pen-and-paper arguments: the checker verifies their premises,
not the lemmas.

Not trusted: Stim; CaDiCaL, pysat and the proof trimmer (`lrat_trim.cpp`, the author's own, from the staged version;
not part of this record); every search script; the tools of the independent check.

## Checks made, and checks not made

Made on 2026-12-09 and 2026-12-10 (UTC) on the author's machine: the six manifests under Python 3.15.2, 3.14.7 and
3.9.6, with the same output each time; the 16 tamper controls, the two forged manifests and the figure script under
Python 3.15.2, with the results above. On 2026-12-10 (UTC) a separate Claude agent that built none of
the files re-ran the programs and compared the statements of the note and of this file with their sources. On the
same day Claude Mythos 5.2 reviewed the record by reading it, without running anything, and another separate Claude
agent checked each of its findings by runs and against the sources. The corrections asked for were made after these
checks, in the note, this file and the sweep record, and were not checked again by a separate party; the programs and
the certificate files did not change.

Made before (October and November 2026), in the author's records:
* An independent check (2026-10-14) by a separate Claude agent that had not read the search code: its own detector error model by
  forward Pauli-frame propagation, agreeing with Stim's set of mechanisms on all six circuits (16,164, 16,200, 34,965,
  35,010, 41,958 and 42,012 mechanisms); its own enumeration, without SAT or symmetry, of every projected logical set
  of weight at most 7 (at most 5 for [[72,12,6]]), with no lift found for any; its own CNF encodings, tested against
  brute force on small random instances, refuted by its own LRAT proofs; negative controls. For [[72,12,6]] it
  audited the encodings of ladder steps 1 to 9 only by replaying their proofs, and established the value 6 by its own
  route without symmetry.
* A comparison (2026-10-14) of the set of mechanisms that the checker's derivation gives with Stim 1.16.0's
  `detector_error_model(decompose_errors=False, flatten_loops=True)`, by `stim_crosscheck.py` of the staged version:
  equal sets, detector counts, observable counts and detector coordinates on all six files. It ran with the staged
  checker (SHA-256 `986f700c255beea37593fd1c39c12327aabed1148953cb88331ca52ed1b16e15`), whose parser and derivation
  (lines 1 to 712) are byte-identical to this checker's.
* A review found that the checker then in use accepted the forged manifest of `controls/forged-bb72/`; the checker was
  fixed, and the fixed checker is the one shipped. A later review ran the earlier and the fixed checker on all six
  manifests, with identical output on the genuine certificates, and further controls on each.
* 18 of the 123 proofs (6 for each [[72,12,6]] manifest, 3 for each [[90,8,10]] manifest) were not kept with the
  others and were regenerated from the same CNFs with CaDiCaL 3.0.1 and the proof trimmer (`lrat_trim.cpp`, the author's own,
  from the staged version; not part of this record). 17 of them are byte-identical,
  as uncompressed LRAT, to the proofs first produced; `proofs/proj_bb90_Z_w7_blk_k0.lrat.gz` differs (a different
  platform; the same proof on two runs). The checker replays it like every other proof.

Not made: a human review; a replay on a second machine; a derivation that these files
implement the syndrome-extraction schedule of [BCG24] (that statement is taken from the Tesseract repository and is
not used by any claim); a check of the files with other noise strengths; a reading of the primary sources [BHS25],
[WJH26] and [BCG24] (their values are cited as reported by others; see the note).

## Files

* `NOTE.md`, `NOTE.pdf`: the note. `README.md`: this file. `SWEEP-RECORD.md`: the prior-art sweep of 2026-12-09.
  `LICENSE`: the Apache License 2.0. `SHA256SUMS`: SHA-256 of every other file.
* `check_dcirc.py`: the checker. `lrat_check.py`: the LRAT checker it calls.
* `bb72_Z.manifest.json`, `bb72_X.manifest.json`, `bb90_Z.manifest.json`, `bb90_X.manifest.json`,
  `bb108_Z.manifest.json`, `bb108_X.manifest.json`: one per claim; circuit hash, witness, symmetry generators, proof
  lists.
* `circuits/` (6 files), `witnesses/` (6), `certs/` (the listed projected sets of the four projection-route
  manifests), `proofs/` (123 trimmed LRAT proofs, gzip, 357.9 MB).
* `expected-output/` (6): the checker's output on each manifest.
* `tamper/run_tamper.py`; `controls/forged-bb72/` (two forged manifests with their files and 126 proofs).
* `figure/make_figure_1.py` and its outputs `figure-1.svg`, `figure-1.pdf`, `figure-1.png`.

## Circuits: provenance and licence

The six circuit files are byte-for-byte copies of quantumlib/tesseract-decoder at commit
`8ea54e2916e965b2f289c65e105540e2245fdc7f`, `testdata/bivariatebicyclecodes/`, under the Apache License 2.0; they are
not modified. They are © the Tesseract decoder authors. All six were unchanged at that repository's head on
2026-12-09 (checked by git blob SHA-1).

| file | upstream file name | SHA-256 |
|---|---|---|
| `bb72_Z.stim` | `r=6,d=6,p=0.001,noise=si1000,c=bivariate_bicycle_Z,nkd=[[72,12,6]],q=144,iscolored=True,A_poly=x^3+y+y^2,B_poly=y^3+x+x^2.stim` | `ad8e873640e9df904eda417387a952ddad2084e472c37ce9efd0329f54622c42` |
| `bb72_X.stim` | `r=6,d=6,p=0.001,noise=si1000,c=bivariate_bicycle_X,nkd=[[72,12,6]],q=144,iscolored=True,A_poly=x^3+y+y^2,B_poly=y^3+x+x^2.stim` | `f21c1395413338c305e8592b64c93505de8c5392f7b07edfe71107ca4d247333` |
| `bb90_Z.stim` | `r=10,d=10,p=0.001,noise=si1000,c=bivariate_bicycle_Z,nkd=[[90,8,10]],q=180,iscolored=True,A_poly=x^9+y+y^2,B_poly=x^7+1+x^2.stim` | `6a69d7b6b726bcc1711175fda1be46f8ea5905a579f97ad7fb4940681f50a37f` |
| `bb90_X.stim` | `r=10,d=10,p=0.001,noise=si1000,c=bivariate_bicycle_X,nkd=[[90,8,10]],q=180,iscolored=True,A_poly=x^9+y+y^2,B_poly=x^7+1+x^2.stim` | `f31c3a228b5d68f818100f9e73195f758983592a3bf8c44f57d9ed7af552d913` |
| `bb108_Z.stim` | `r=10,d=10,p=0.001,noise=si1000,c=bivariate_bicycle_Z,nkd=[[108,8,10]],q=216,iscolored=True,A_poly=x^3+y+y^2,B_poly=y^3+x+x^2.stim` | `55da155c20afaff05f53f4c62558a167a2ff170c4df1fdfabc0d51347104d0b3` |
| `bb108_X.stim` | `r=10,d=10,p=0.001,noise=si1000,c=bivariate_bicycle_X,nkd=[[108,8,10]],q=216,iscolored=True,A_poly=x^3+y+y^2,B_poly=y^3+x+x^2.stim` | `c328da0e9414cd4d19c3f7d8497ddae6ddb223e5a03aef0fe7edda7b10fd12d1` |

## Licence and citation

Apache License 2.0 for every file of the record (SPDX identifier Apache-2.0; the text is in `LICENSE`). Cite the
record by its DOI, shown on the record's page.
