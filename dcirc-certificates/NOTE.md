# Checkable certificates for the circuit-level distance of six bivariate-bicycle memory circuits from the Tesseract test data

**Daniel Kirtchakov.** Independent researcher (`05oz`), no institutional affiliation. daniel@halfounce.io, halfounce.io, ORCID [0009-0009-5213-4098](https://orcid.org/0009-0009-5213-4098). Version 1.0, December 2026. All dates are UTC.

> **Computation, authorship and review.** The certificates, the checker and this note were produced with Claude (Anthropic), directed by the author. How the certificates were found plays no part in their validity: each claim is a set of files that a standard-library Python program accepts, and that program derives the detector error model from the circuit file itself. On 2026-10-14 a separate Claude agent that had not read the search code checked the six claims by its own route (section 4). On 2026-12-10 (UTC) a separate Claude agent that built none of the files re-ran the programs and compared the statements of this note with their sources. On the same day Claude Mythos 5.2 reviewed the record by reading it, without running anything, and another separate Claude agent checked each of its findings by runs and against the sources. The corrections asked for were made after these checks and were not checked again by a separate party. No human referee has read this note. `README.md` describes the checks made before release and says which were not made.

**Question.** In a memory experiment a syndrome-extraction circuit runs for $T$ cycles, after which the data qubits are measured. Each elementary fault (one non-identity Pauli of a depolarizing channel, one Pauli error, or one measurement flip) flips a set of detectors and a set of logical observables. The distinct nonzero pairs (detector set, observable set) that arise are the *mechanisms* of the circuit's detector error model. The circuit-level distance $d_{\mathrm{circ}}$ is the least number of mechanisms whose sum modulo 2 flips no detector and flips at least one observable; it equals the least number of elementary faults that do so, since a minimum set never uses two faults with the same mechanism. For the bivariate-bicycle codes of [BCG24], the Tesseract decoder [BHS25] ships memory circuits as test data. The values of $d_{\mathrm{circ}}$ for its $[[72,12,6]]$, $[[90,8,10]]$ and $[[108,8,10]]$ files are public (section 5); they were obtained with MaxSAT, integer programming and exhaustive search. Can each of these values be backed by a proof object that is checked against the bytes of the circuit file, by a program short enough for a reader to audit?

## 1. Result

**Theorem (at the strength of the checker).** For each circuit file of Table 1, identified by its SHA-256, the detector error model that `check_dcirc.py` derives from the file has the circuit-level distance in the last column. For each file the record holds a set of that many mechanisms whose sum flips no detector and flips the observables listed, and LRAT proofs that no smaller set does so, given the lemmas L1 to L6 of `README.md`, whose premises the program checks.

**Table 1.** The six circuits. $T$ is the number of cycles; the observables are numbered as in the files.

| file | code | basis, $T$ | detectors / mechanisms | witness: weight; observables | lower bound | proofs: files, MB | $d_{\mathrm{circ}}$ |
|-----------|-------------|------|-------------|------------|-------------------------|-------|----|
| `bb72_Z.stim` | [[72,12,6]] | Z, 6 | 432 / 16,164 | 6; {1, 3, 10} | direct ladder, 10 steps | 10, 60.1 | 6 |
| `bb72_X.stim` | [[72,12,6]] | X, 6 | 432 / 16,200 | 6; {6, 7, 9, 11} | direct ladder, 10 steps | 10, 58.1 | 6 |
| `bb90_Z.stim` | [[90,8,10]] | Z, 10 | 900 / 34,965 | 8; {1, 2, 4, 5, 6, 7} | projection: 5 steps, 3 listed sets, 3 lifts | 8, 52.9 | 8 |
| `bb90_X.stim` | [[90,8,10]] | X, 10 | 900 / 35,010 | 8; {1, 2, 3, 4, 5, 7} | projection: 5 steps, 8 listed sets, 8 lifts | 13, 51.1 | 8 |
| `bb108_Z.stim` | [[108,8,10]] | Z, 10 | 1,080 / 41,958 | 8; {3, 4, 5} | projection: 5 steps, 4 listed sets, 4 lifts | 9, 65.5 | 8 |
| `bb108_X.stim` | [[108,8,10]] | X, 10 | 1,080 / 42,012 | 8; {0, 2} | projection: 5 steps, 68 listed sets, 68 lifts | 73, 70.1 | 8 |

The six files are byte-for-byte copies of `testdata/bivariatebicyclecodes/` of the Tesseract repository at commit `8ea54e2916e965b2f289c65e105540e2245fdc7f`, the versions with $p = 0.001$ and SI1000 noise. Their full names and SHA-256 are in `README.md`. All six were unchanged at that repository's head on 2026-12-09.

## 2. How the lower bound becomes a finite check

The lemmas are stated and proved in `README.md`; this is their shape. Call a set of mechanisms *logical* if its sum flips no detector and flips some observable.

- **L1 (relaxation).** Keep only the detectors of one type (the Z-type detectors for Z memory) and project each mechanism onto them and the observables. A logical set gives a relaxed logical set that is no larger.
- **L2 (time projection).** Sum the kept detectors over time, $(x, y, t) \mapsto (x, y)$. The classes of odd multiplicity of a relaxed logical set $F$ form a logical set of the projected model, of weight $|F| - z - 2p$, where $z$ counts the columns of $F$ that project to zero and $p$ the cancelling pairs.
- **L3 (translations).** The shifts by 2 in $x$ and in $y$ on the torus permute the columns and preserve the property of being logical; the checker verifies this for the generators given.
- **L4 (connectivity).** A logical set of minimum weight is connected through shared detectors, so a search may be confined to a ball around one of its elements.
- **L5 (ladder).** Let $O_1, \dots, O_K$ be the translation orbits of an anchor set. Step $k$ forces the representative of $O_k$ and excludes $O_1, \dots, O_{k-1}$; every connected logical set of weight at most $w$ that meets the anchor set has a translate that satisfies some step.
- **L6 (time shift; [[72,12,6]] only).** A logical set that avoids the columns that cannot be moved one cycle earlier can be moved one cycle earlier, so it may be assumed to meet them.

*Direct ladder* ([[72,12,6]], weight 5 refuted). One CNF per orbit of the anchor set from L6, 10 for each file, each refuted by an LRAT proof. *Projection route* ([[90,8,10]] and [[108,8,10]], weight 7 refuted). A ladder on the projected model, in which the listed projected sets of weight at most 7 are excluded by blocking clauses and every step is refuted by an LRAT proof; so every projected logical set of weight at most 7 is a translate of a listed set. Each listed set is then *lifted*: a CNF asks for a relaxed logical set of weight at most 7 that projects onto it, and an LRAT proof refutes it. The listed sets come from an untrusted enumeration; the refuted ladder steps are what show that the list is complete. Figure 1 shows the chain for `bb108_Z.stim`.

![Figure 1](figure/figure-1.png)

**Figure 1.** The certificate for `bb108_Z.stim`, the Z-memory circuit of the [[108,8,10]] code with 10 cycles. (a) The reductions that `check_dcirc.py` verifies, with the numbers it prints; the counts of kept detectors and of relaxed columns are computed by the figure script with the checker's own parser. (b) The witness on the qubit layout, read from the file's `QUBIT_COORDS` lines, on a torus of 18 by 12 units: four two-qubit faults of the depolarizing channel after CZ layer 6 of 7 of the tenth and last cycle, each an X on an X-check qubit and a Z on a data qubit (segments, cut at the boundary where they wrap around), and four flips of the final measurement of data qubits (rings). These 8 mechanisms flip no detector and flip observables 3, 4 and 5. Drawn by `figure/make_figure_1.py` from the files of the record.

## 3. The check

For each of the six files the record holds a manifest (`bbNN_B.manifest.json`), the circuit, the witness, the listed projected sets where they are used (`certs/`) and the LRAT proofs (`proofs/`; 123 files, 357.9 MB compressed). One program checks one manifest:

`python3 -I check_dcirc.py bb108_Z.manifest.json`

`check_dcirc.py` (SHA-256 `8cef810318e06759deabd70023eaaf2df57d53a2c1fd63332e2c2e4fbab5f8e8`) is standard-library Python. It checks the circuit file's SHA-256 against the manifest when the manifest gives one (all six do). It parses the file, a subset of the Stim format [Gid21] in which any other instruction is rejected, and derives the detector error model without Stim, by back-propagating detector and observable sensitivities; along the way it checks that every detector and observable is deterministic. It checks the witness and the premises of L1 to L6, regenerates every CNF from the derived model (no CNF is read from disk), and replays every LRAT proof with `lrat_check.py` (SHA-256 `66674c545f34e102e666fc536e348255edc78cad38091dfeab3003c702717220`), the standard-library LRAT checker of Part G of [Cer]. It prints `PASS: d_circ = W` only when the witness weight $W$ is one more than the refuted weight. On one core each file took about 10 to 50 seconds in the runs made (Python 3.9.6 to 3.15.2); the outputs are in `expected-output/`.

The checker also requires every listed projected set to be a projected logical set. Without that test a manifest could list sets that are not logical, block them, and obtain a false lower bound. `controls/forged-bb72/` holds such a manifest, which claims $d_{\mathrm{circ}} \ge 7$ for `bb72_Z.stim`; the checker rejects it. `tamper/run_tamper.py` runs 16 further controls on the two [[108,8,10]] manifests: a dropped or altered witness fault, a deleted LRAT hint, a dropped listed set, an edited circuit, a wrong hash, generators of a proper subgroup of the translations, swapped proofs, and one edit that must still pass because it leaves the set of mechanisms unchanged. All 16 behave as stated.

*Trusted:* Python and its standard library; `check_dcirc.py`, that is, its parser, its derivation of the detector error model, its checks of the premises and its CNF encodings; `lrat_check.py`; and the lemmas L1 to L6, which are pen-and-paper arguments. *Not trusted:* Stim, CaDiCaL, the proof trimmer, the search scripts and the tools of the independent check.

How the certificates were found plays no part in their validity: the witnesses by SAT searches over the detector error model, the listed projected sets by enumerating every model of each projected ladder step with pysat, and the proofs by CaDiCaL with LRAT output, trimmed and compressed.

## 4. What is claimed and what is not

- *Claimed:* the six values of Table 1, for the six files with the SHA-256 given, as properties of the detector error model that the checker derives from them.
- *No priority is claimed for any value.* All six values are public (section 5). The record adds proof objects tied to the files' bytes.
- *Nothing about other circuits.* That includes IBM's own CNOT circuit for the schedule of [BCG24], other builders of that schedule, other noise placements and other numbers of cycles. The witnesses sit at time boundaries, so $d_{\mathrm{circ}}$ at $T \ne d$ could differ. The [[144,12,12]] files of the same folder are not part of this record.
- *Noise strengths do not enter.* $d_{\mathrm{circ}}$ depends only on which mechanisms exist. The files with $p = 0.001$ are the ones checked.
- *Independent check.* On 2026-10-14 a separate Claude agent that had not read the search code built its own detector error model by forward Pauli-frame propagation, which agrees with Stim's set of mechanisms on all six files. It enumerated every projected logical set of weight at most 7 (at most 5 for [[72,12,6]]) by its own search without symmetry, found no lift of any of them, and refuted its own CNF encodings with its own LRAT proofs. For [[72,12,6]] it audited the encodings of ladder steps 1 to 9 only by replaying their proofs; it established the value 6 by its own route without symmetry. This is not a human review.
- *Nothing about decoders or logical error rates.*

## 5. Prior art, as of 2026-12-09 (UTC)

**Values.** All six values are public.

- [[72,12,6]]: 6, from MaxSAT, in [BHS25] (the value as reported in [Kor26], the method in [Cro26]; neither states the basis, [Cro26]'s description does not state the circuit version, and the primary was not read), and 6 for the Z file with Gurobi in [WJH26] (as reported in [Kor26]).
- [[90,8,10]]: 8, in [BHS25] (as above), and by search in [Cro26] (basis and circuit version not stated in its description).
- [[108,8,10]]: 8, by search in [Cro26], for IBM's circuit and for the Tesseract version (basis not stated in its description). [Kor26] and [GPa26] give 8 for IBM's depth-8 cycle of this code, and [Kor26] relates that cycle to these files (below).
- All six, on byte-identical copies of the files, in [Pan26], from exhaustive search code. [CGP26], which uses that code, gives one value for each of the three codes (6, 8 and 8) without naming the basis or the file. [Pry26] gives values or bounds for four of the six circuits, computed on their versions with $p = 10^{-4}$, which are different files.

**Proof objects.**

- [Kor26] gives DRAT proofs ([Kor26d]) that IBM's depth-8 cycle of the [[72,12,6]] code has $d_{\mathrm{circ}} \ge 6$ for every number of cycles, together with a lemma proved by hand. Proposition 3 of [Kor26], a computation on Stim detector error models outside the proofs, states that the Tesseract [[72,12,6]] and [[108,8,10]] files, restricted to the detectors of the memory basis, have the same columns as that cycle at $T = d$. For [[108,8,10]] the lower bound of [Kor26] also rests on enumerations that carry no certificate. [Kor26] states that the Tesseract [[90,8,10]] file is a different circuit from that cycle.
- [GPa26] reports VeriPB checks in both bases for a rebuild of IBM's [[108,8,10]] cycle; the proof files were deleted after checking and only their SHA-256 kept. No source read states that this rebuild is isomorphic to these files.
- [Pan26] states that its lower bounds rest on exhaustive search code, not on a machine-checkable proof; [CGP26] establishes its lower bounds by exhaustive computation. [Cro26] states that it has no machine-checkable certificate. [Pry26] has no proof files for these circuits.
- The board [UF26] lists, at its circuit tier, upper bounds backed by witnesses, for schedules of its own. [QCL] has circuit-level LRAT data for two small instances only. The circuit runs of [QED] are execution records, not proof objects, and do not include these circuits.

**Not found in the sources read.** For the [[90,8,10]] and [[108,8,10]] files, no complete public proof object tied to the files' bytes, or to a circuit for which its author states that circuit-distance results carry over to these files, was found in the parts of the sources that were read, as of 2026-12-09 (UTC). For [[108,8,10]] the nearest are the DRAT proofs of [Kor26], which its Proposition 3 relates to these files at $T = d$ and which leave part of the lower bound to enumerations without a certificate, and the VeriPB checks of [GPa26] on a model with as many columns and detectors as the relaxed models of the two files, whose proof files were deleted after checking and which no source read states to be isomorphic to these files. For the [[72,12,6]] files, the proofs of [Kor26] cover a circuit for which [Kor26] states that circuit-distance results carry over to these files at $T = d$; the proofs here are checked against the detector error model derived from the files' bytes. [Kor26], [CGP26], [GPa26], [Pan26], [UF26], [QCL], [QED] and [Pry26] were read in part and [Cro26] in its record description only; [BHS25], [WJH26], [BCG24] and [DRW26] were not read; no web search engine, Google Scholar, MathSciNet or zbMATH was queried. The reading and the searches were done by Claude models directed by the author; `SWEEP-RECORD.md` has dates, files and queries.

**A staged version.** [Kor26] cites a staged, unreleased version of these certificates in the author's repository (reference [Kir26] there); this record is their release. The README of the staged version says that the [[108,8,10]] result was new and that only upper bounds had been published for that code. That wording, and its statement that the X-basis file had no published distance computation, are withdrawn: as of 2026-12-09 (UTC) [Pan26] states the values of all six files on the same files, and [Cro26] and [Kor26] give 8 for [[108,8,10]]. The staged checker also lacked the test of section 3 that rejects the forged manifest; the manifests are unchanged, and they pass the released checker.

*Read in full:* the Zenodo record description of [Cro26] (its files were not opened); `README.md` and `docs/notes/BB_CIRCUITS.md` of [Pan26]; the journal entries E-037 and E-045 of [GPa26]; the circuit-distance table of [CGP26]; `TRACKS.md` of [UF26]; the README of [QCL]; `docs/CIRCUIT_DISTANCE.txt` of [QED]; all issues, pull requests and comments of the Tesseract repository, by machine search, with every hit read in context. *Read in part or searched:* [Kor26]; the rest of [CGP26], [GPa26], [UF26], [QCL] and [QED]; [Pry26]. *Not read:* [BHS25], [WJH26] and [BCG24] themselves; [DRW26], which according to [Kor26] certifies IBM's cycle with two cycles. A proof object in a source that these readings and searches did not reach would be missed.

## 6. What would falsify this

A logical set of fewer than $d_{\mathrm{circ}}$ mechanisms in one of the six detector error models; a mechanism of one of the circuits that the checker's derivation misses; a gap in one of the lemmas L1 to L6; or a file with a SHA-256 listed in `SHA256SUMS` on which `check_dcirc.py` does not print the verdict of Table 1. For priority, not for truth: an earlier public proof object for the [[90,8,10]] or [[108,8,10]] files, tied to their bytes or to a circuit for which its author states that circuit-distance results carry over to these files.

## 7. Questions

1. Can the lemmas L1 to L6 be checked by a proof assistant, so that the trusted base shrinks to the derivation of the detector error model and an LRAT checker? [QCL] has, in Lean 4, an LRAT checker with a proof of its soundness.
2. How far does the projection route reach on the larger Tesseract circuits ([[144,12,12]] and beyond), where the projected model may have logical sets below the circuit distance?
3. Is G. Pan's rebuild of IBM's [[108,8,10]] cycle at 10 rounds isomorphic, in each basis, to the relaxed model of `bb108_Z.stim` or `bb108_X.stim`? The sizes agree: 5,508 columns on 594 detectors in both bases in [GPa26], in Figure 1(a) for `bb108_Z.stim`, and for `bb108_X.stim` by the checker's own code.
4. Do the values hold for every number of cycles for these files? [Kor26] proves bounds for every number of cycles for IBM's depth-8 cycle.

## References

- [BCG24] S. Bravyi, A. W. Cross, J. M. Gambetta, D. Maslov, P. Rall, T. J. Yoder, High-threshold and low-overhead fault-tolerant quantum memory, Nature 627 (2024) 778-782, doi:10.1038/s41586-024-07107-7.
- [BHS25] L. Aghababaie Beni, O. Higgott, N. Shutty, Tesseract: a search-based decoder for quantum error correction, arXiv:2503.10988 (2025). Circuits: github.com/quantumlib/tesseract-decoder, `testdata/bivariatebicyclecodes/`, commit 8ea54e2.
- [Cer] D. Kirtchakov, Certify: replayable certificates for machine-checked mathematics, all versions doi:10.5281/zenodo.21799111; Part G, `k34-scripts/lrat_check.py`; github.com/05oz/certify.
- [CGP26] B. Cheng, N. Guo, F. Pan, Certifying quantum code and circuit distances at scale, arXiv:2611.08247v1 (2026).
- [Cro26] C. Crocker, The gross code's syndrome circuit has circuit-level distance 10: an exhaustive lower bound, Zenodo (2026), doi:10.5281/zenodo.23452754.
- [DRW26] B. W. Daugherty, S. Ryan, G. Ward, New distance-12 bivariate-bicycle codes with 20 and 24 logical qubits: an exhaustive classification and checkable distances to 360 qubits, Zenodo (2026), doi:10.5281/zenodo.23382175.
- [Gid21] C. Gidney, Stim: a fast stabilizer circuit simulator, Quantum 5 (2021) 497, doi:10.22331/q-2021-07-06-497.
- [GPa26] G. Pan, gross-code-distance-12, github.com/GavinNull/gross-code-distance-12, commit 1381129 (8 November 2026); research journal entries E-037 (2026-10-25) and E-045 (2026-11-04).
- [Kor26] M. Kornstein, The gross code's depth-8 syndrome cycle has circuit distance 10, Zenodo (2026), doi:10.5281/zenodo.23762167.
- [Kor26d] M. Kornstein, Data and code for "The gross code's depth-8 syndrome cycle has circuit distance 10", Zenodo (2026), doi:10.5281/zenodo.23394575.
- [Pan26] F. Pan, tropidist, github.com/Fanerst/tropidist, commit 6dfdc65 (3 December 2026), `docs/notes/BB_CIRCUITS.md`.
- [Pry26] L. P. Pryadko, W. Zeng, dist-m4ri, github.com/QEC-pages/dist-m4ri, `benchmark/BENCHMARK.md`, commit 012e294.
- [QCL] S. An, QECCertificates (QCL-SUAT), github.com/QCL-SUAT/QECCertificates, commit 3a9cda5.
- [QED] J. Y. Lee, QEDist (yeon-lee), github.com/yeon-lee/QEDist, commit aeb7006.
- [UF26] Unitary Foundation, qldpc-challenge, github.com/unitaryfoundation/qldpc-challenge, commit 0df667f.
- [WJH26] M. Webster, A. Jacob, O. Higgott, Distance-finding algorithms for quantum codes and circuits, arXiv:2603.22532v2 (2026).
