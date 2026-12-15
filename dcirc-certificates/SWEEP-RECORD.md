# Sweep record for the Tesseract circuit-distance certificates

What was read and searched for prior work before release: on 2026-12-09 between 23:02 and 23:19, with the additions
of section 6 made between 23:34 and 23:42. All times are UTC. The reading and the searches were done by Claude models
directed by the author. The claim this record supports is the sentence of the note's section 5: for the
[[90,8,10]] and [[108,8,10]] files, no complete public proof object tied to the files' bytes, or to a circuit
for which its author states that circuit-distance results carry over to these files, was found in the parts of
the sources that were read, as of 2026-12-09 (UTC). It is a statement about the sources
below, not about the literature. The question was not whether the values are public (they are), but whether a
checkable proof file (LRAT, DRAT, VeriPB or Lean) is public for the same file, or for a rebuild, or for a circuit
for which its author states that circuit-distance results carry over to it.

No search query carried a value of the circuit distance together with the circuit it belongs to.

## 1. The six files

Source: quantumlib/tesseract-decoder, `testdata/bivariatebicyclecodes/`, the p = 0.001 SI1000 files. The record pins
commit `8ea54e2916e965b2f289c65e105540e2245fdc7f`. All six blobs are unchanged at the head of 2026-12-09,
`e93559ae8cd6d1679acc9812805ab4f8ed564a9b` (checked at 23:11 by git blob SHA-1).

| file | cycles | SHA-256 | git blob SHA-1 |
|---|---|---|---|
| bb72_Z | 6 | `ad8e873640e9df904eda417387a952ddad2084e472c37ce9efd0329f54622c42` | `0b2d3a05ef70e2ee3d742bcf6ebd39e8f3803f28` |
| bb72_X | 6 | `f21c1395413338c305e8592b64c93505de8c5392f7b07edfe71107ca4d247333` | `3490f98b0f8e57e430977ef2db5121861b4b6d79` |
| bb90_Z | 10 | `6a69d7b6b726bcc1711175fda1be46f8ea5905a579f97ad7fb4940681f50a37f` | `8628df5a076d4cd7f2b526ba76424c5e3eb3a7b9` |
| bb90_X | 10 | `f31c3a228b5d68f818100f9e73195f758983592a3bf8c44f57d9ed7af552d913` | `a5a1a6d23c1f37d3f19457a966a5727442cb154a` |
| bb108_Z | 10 | `55da155c20afaff05f53f4c62558a167a2ff170c4df1fdfabc0d51347104d0b3` | `474ee4e57f19ecfc83440340192064bfa0ac1435` |
| bb108_X | 10 | `c328da0e9414cd4d19c3f7d8497ddae6ddb223e5a03aef0fe7edda7b10fd12d1` | `49ebc6b86f3d0f341f6edd6cf9ed481fd72a242e` |

## 2. Findings by file

**[[72,12,6]].** Value 6 public: arXiv:2503.10988 (Aghababaie Beni, Higgott, Shutty), appendix D, as reported by
Kornstein (main.tex line 40, which names no method and no basis); Crocker's record description (Zenodo 23452754) names
MaxSAT for this value and states neither the basis nor the circuit version; the primary was not read. Webster, Jacob and Higgott: 6 for the Z file with
Gurobi and a connected-cluster search (as reported by Kornstein, line 40). tropidist (Feng Pan), on the same bytes,
both files (`docs/notes/BB_CIRCUITS.md` lines 44 to 51). Kornstein (data 2026-10-15, paper 2026-10-29).
arXiv:2611.08247 v1, one value for the code, without naming the basis or the file. dist-m4ri: 6 for the X file of its
p = 1e-4 copy, by its CC search; for the Z file, 6 as a lower bound on a stripped model only (`BENCHMARK.md` line
1020). Proof object: Kornstein's DRAT proofs, 120 unsatisfiable formulas at weight 5 (T = 1 to 5, 12 symmetry cases,
both fault types; main.tex line 113), which with a lemma proved by hand give d_circ ≥ 6 for IBM's depth-8 cycle at
every T. They reach this file through Kornstein's Proposition 3 (lines 59 to 63), a computation on Stim detector error
models at T = d outside the proofs (line 195). Released in Zenodo 23394575 as one archive of 202,550,864 bytes, which
was not opened; that the proofs are inside rests on the paper (lines 31 and 71). Verdict: a proof object is public for
a circuit for which its author states that circuit-distance results carry over to this file at T = d, not on
this file's bytes.

**[[90,8,10]].** Value 8 public: arXiv:2503.10988 (as above), tropidist on the same bytes (both files), Crocker
(search, no certificate; basis and circuit version not stated in its description), arXiv:2611.08247 v1 (one value for the code, no basis
or file named); dist-m4ri gives 8 for the X file of its p = 1e-4 copy. Proof object: none found. Kornstein's proofs
for this code are for IBM's cycle, and Kornstein states that the Tesseract file is a different circuit (line 177). G.
Pan's work on this code is on G. Pan's own circuits and on IBM's cycle: the Zenodo README marks g8, g9, b9, b10 and
IBM's circuits as not certified (line 98) and certifies c11, a [[90,8,10]] circuit of G. Pan's own, of period 11, with
d_circ = 10 in both bases (lines 97 and 191); none is this file. The board's circuit for this code is its own
schedule, with an upper bound only. Verdict: not found in the sources read, as of 2026-12-09.

**[[108,8,10]].** Value 8 public: tropidist on the same bytes (both files); Crocker, for IBM's circuit and for the
Tesseract version, by search without certificate (basis not stated in its description); Kornstein for IBM's cycle at
every T, tied to this file at T = d by Proposition 3; G. Pan, E-037 (2026-10-25) on a rebuild and E-045 (2026-11-04)
on IBM's model at every R; arXiv:2611.08247 v1 (one value for the code, no basis or file named); dist-m4ri gives 8 for
the X file of its p = 1e-4 copy. Proof object: no complete one found. Kornstein's DRAT proofs cover part of the
argument; the bound also rests on enumerations of logical operators of an extended code that carry no certificate
(lines 31 and 71). G. Pan's E-037 reports VeriPB 3.0.2 checks in both bases on an SD6 rebuild of IBM's cycle with R =
10 (5,508 columns, 594 detectors) and on a model of IBM's own noise; minimality and symmetry are argued outside the
certificate; the proof files were deleted after checking and only their SHA-256 kept (E-037 line 61); none is in G.
Pan's Zenodo package. No source read states that this instance is isomorphic to these files; E-045 limits its
isomorphism claim to the gross-code files. Verdict: not found in the sources read, as of 2026-12-09.

dist-m4ri's benchmark files are the p = 1e-4 versions of these circuits: different bytes, so its values are for
sibling files. (Its `BENCHMARK.md` gives two sizes for the [[72,12,6]] X file, 432 x 17,280 at lines 257 and 1137 and
432 x 16,200 at lines 1076 and 1367; its reduced sizes at lines 1137 to 1142, 252 x 2,232, 495 x 4,590 and 594 x
5,508, equal ours.) Daugherty, Ryan and Ward (doi:10.5281/zenodo.23382175) certified, according to Kornstein (line
40), the depth-8 cycle with two cycles: a different number of cycles, not tied to these files; their record was not
read on 2026-12-09.

## 3. Owner's tracker searched (PROTOCOL 20, line one), 2026-12-09

Tracker: quantumlib/tesseract-decoder, issues and pull requests, open and closed, with comments. GitHub search API
queries `repo:quantumlib/tesseract-decoder distance`, `... certificate`, `... proof`, `... certified` and `... LRAT`
at 23:11:01 (a first attempt at 23:10:29 timed out on three of the five and was repeated). A full pull of all 351
issues and pull requests, 309 issue comments and 376 review comments from 23:10:02 to 23:10:24, searched locally for
distance, circuit distance, certif*, proof*, LRAT, DRAT, VeriPB and lower bound. Result: no issue, pull request or
comment on circuit-distance values, certificates or proofs for these circuits. The hits were code-distance parameters
in examples (#88, #129, #130, #190, #270, #345), "proof-of-concept" (#46), a CA-certificate note in a dependency bump
(#339), decoder LP lower bounds (#34, #230), a decoder-scoring comment (#297), the string "drat" inside "quadratic"
(#208, #210, #276, #284) and a certifi dependency bump (#285).

## 4. Saved pages read (PROTOCOL 20, line two), 2026-12-09

160 saved files in 10 subfolders of the author's sweep folder, each listed with its read status: 10 read in full, 3
in full by machine search with every hit read in context, 52 in part, 4 searched, 88 for metadata fields only, 2 saved
but not read, 1 archive listed. One more file was saved and read in full in section 6.

*Read in full:* Crocker's Zenodo records 23452754 and 23633600 (API); tropidist `README.md` and
`docs/notes/BB_CIRCUITS.md` at 6dfdc65; G. Pan's journal entries E-037 and E-045 at 1381129; the README of
QCL-SUAT/QECCertificates at 3a9cda5; `TRACKS.md` of unitaryfoundation/qldpc-challenge at 0df667f;
`docs/CIRCUIT_DISTANCE.txt` of yeon-lee/QEDist at aeb7006; the circuit-distance table of arXiv:2611.08247 v1. *In full
by machine search:* the issues, issue comments and review comments of the Tesseract repository. *In part:* Kornstein's
main.tex (lines 1 to 120, 177, 179, 195, 197, 199, 239 to 240), the rest of arXiv:2611.08247 v1, dist-m4ri
(`README.md`, `benchmark/BENCHMARK.md`, the manifest and schema files), G. Pan's README, state file, Zenodo README,
audits, experiment files and other journal entries, the board's schema, audits, notes and field notes,
QECCertificates' `LRATDataCircuit.lean`, QEDist's other documents, RuiZhu1/qec-certify (it certifies decoder
optimality, not distance). *Searched:* the file trees of the board (by blob SHA-1: none of our six files present),
tropidist (all six present under `circuits/`), the Tesseract head (all six present) and G. Pan's repository (no proof
files, no results folder, no journal entry after E-045). *Saved but not read:* two Lean files of QECCertificates. *Listed:* Kornstein's source archive, whose
main.tex was hashed (SHA-256 `5fa45f851567b72d48b8256e62be0f4afd9f89f05cab3284596026be8e52bea4`) and whose MD5
equals the Zenodo checksum.

*Sources by topic.* The board has a circuit tier, with witness-backed upper bounds only and an exact tier postponed
(`TRACKS.md` lines 219 to 280, `SCHEMA.md` lines 81 to 82); its circuits are its own schedules, and its certificates
are for code distances. tropidist has no releases or tags. dist-m4ri's values come from its CC search, with no proof
files for these circuits in its master or dev-qec-cert trees; its qec_cert engine is an optional external package, and
a GitHub repository search for `qec-cert` (23:14:52) found no such public repository. A search for `qeccert` found
QECCertificates, a Lean 4 library with a kernel-checked LRAT checker, whose circuit-level LRAT data covers two small
timelike instances only. QEDist's circuit runs are rerunnable execution records, not proof objects, and none of these
circuits is in its documents or tree. Crocker's record 23633600 is a colour-code package, not about these files.

tropidist states that its lower bounds rest on exhaustive search code, not on a machine-checkable proof
(`docs/notes/BB_CIRCUITS.md` line 145). arXiv:2611.08247 v1 defines a certificate as a run of an evaluator whose
completeness is proved, plus an explicit error (ncs.tex lines 639 to 641), and its data statement names result
records and errors, not proof files (lines 811 to 817; read on 2026-12-10).

## 5. Not read

arXiv:2503.10988 (Tesseract), arXiv:2603.22532 (Webster, Jacob, Higgott) and the paper of Bravyi et al. (Nature 627,
2024) themselves: their values are cited as reported by others. Daugherty, Ryan and Ward's record, on 2026-12-09.
Kornstein's 202 MB data archive. Not searched on this question: web search engines, Google Scholar, MathSciNet,
zbMATH, and arXiv beyond the papers named. A proof object in a source that these readings and searches did not reach would be missed.

## 6. Additions made before release, 2026-12-09

- 23:34:08. Kornstein cites a staged, unreleased version of these certificates in the author's repository 05oz/certify
  (reference [Kir26] of that paper). The README of that staged version was read through the GitHub API: it is
  byte-identical (SHA-256 `4e6a863121618b5adbfff23c7c830feee259a16ae9d9a8d9c72176a916c18656`, 32,901 bytes) to the
  staged README held in the author's records. It says that a novelty audit judged the [[108,8,10]] result new, that
  only upper bounds had been published for that code, and that the X-basis file had no published distance computation.
  That wording is withdrawn: as of 2026-12-09 it is wrong, since tropidist states the values of all six files on
  the same bytes (`docs/notes/BB_CIRCUITS.md` lines 44 to 51 at 6dfdc65). The date from which this was public is
  not settled here: tropidist's first commit, 2c3c75b, is dated 2026-10-07 and already holds the values, but the
  author's records of 2026-11-25 place the repository's change to public between 2026-11-05 and 2026-11-06 (UTC). The released note and README do not repeat it, and they credit the public values to their sources. The
  staged checker (SHA-256 `986f700c255beea37593fd1c39c12327aabed1148953cb88331ca52ed1b16e15`) accepted the forged
  manifest of `controls/forged-bb72/`; the released checker rejects it. The six manifests of this record are
  byte-identical to the staged ones held in the author's records.
- 23:41:52. The Tesseract repository's top-level listing at the pinned commit (no NOTICE file) and its licence
  (Apache-2.0).
