# Sweep record for the maximum-likelihood values of the distance-3 model of Certify Part K

What was read and searched for prior work before release: on 2026-12-10 between 00:16 and 00:58. All times are UTC.
The reading and the searches were done by Claude models directed by the author. The claim this record supports is the
sentence of the note's section 5: a public statement of the exact maximum-likelihood P_L of the two distance-3 models
of Part K, of the syndromes at which Part K's lookup decoder and the maximum-likelihood decoder decide differently
there, or of a standard-library program that checks such values from the certificates, was not found in the sources
read, as of 2026-12-10. It is a statement about the sources below, not about the literature. Three questions were
asked of every source: (1) is the exact maximum-likelihood P_L of these two models public; (2) is a comparison of the
two decoders on them public, with the syndromes where they differ; (3) is a checkable method or program for such
values public.

No search query carried a value of P_L, a count of syndromes or any other number of the result. The queries used
general terms or the names of outside authors.

## 1. The two models

The certificates `certificate_d3_r1_p1over1000_exact.json` and `certificate_d3_r1_p1over100_exact.json` of Part K
(`wedge2-certificates/`, unchanged since v0.11.0; SHA-256 in the note): Stim 1.16.0, `surface_code:rotated_memory_z`,
distance 3, one round, the four noise parameters of the generator equal to p, at p = 1/1000 and 1/100; 8 detectors,
one observable, 23 mechanisms. Part K's lookup decoder is the lookup-table decoder of Y. Tomita and K. M. Svore (Phys.
Rev. A 90 (2014), 062320), as Part K credits it.

## 2. Findings

**Zixuan He, three Zenodo records of 2026-12-01, each one PDF, read in full.**

- doi:10.5281/zenodo.24701997, "Exact logical-risk certificates for full and projected surface-code decoders". It
  answers Part K's Question 7.2 at distance 5: the exact maximum-likelihood risks of both one-round distance-5 models
  of Part K (24 detectors, 77 mechanisms), at p = 1/1000 and 1/100, every sign strict, both below Part K's lookup
  values (Theorem 1 and Table 1 of the PDF). The method: the sign table certified by a rounded integer convolution,
  floored at each step, with an error bound (Lemma 1), and the exact value by an integer Walsh transform (equation 3),
  which the PDF describes as Part K's Theorem 2.2 in signed-syndrome coordinates. Appendix A.2 states that the
  distance-3 inputs (8 detectors, 23 mechanisms), run as arithmetic controls by direct big-integer convolution, give
  the same full sign tables and exact scalars, and that their lookup contractions recover Part K's published values.
  No distance-3 value, decision table, set of syndromes or digest is printed; its digests and numerators (Appendices
  B and C) and its mechanism lists (Appendix D) cover distances 5 and 7 only. The record holds no program or result
  file. On (1): not for these models. On (2): not
  for these models. On (3): yes, as a method, without a program.
- doi:10.5281/zenodo.24699438, "Exact circuit-to-archive risk corrections for rotated surface-code memories". For the
  same distance-3 and distance-5 inputs it compares the law of the Stim circuit with the archived law of independent
  mechanisms, for the lookup rule. It shows that independent mechanisms with the ideal probabilities give the
  circuit's joint law exactly (lines 13 to 14 and 131 to 133 of the text), crediting the exact treatment at the
  ideal probabilities to the documentation of Stim's `analyze_errors` command and to Tinelli, Lázaro and García
  Herrero, arXiv:2611.26395, section II-B and Theorem 1 (lines 35 to 37; neither source read for this record),
  so that the difference comes from the
  stored probabilities alone, and states (Theorem 1) total variation bounds between the circuit law and the archived
  law that also cover the difference of the least risks under the two laws: at distance 3, below 5.884524 x 10^-15 at
  p = 1/1000 and 1.089306 x 10^-15 at p = 1/100 (Table 1). No maximum-likelihood value.
- doi:10.5281/zenodo.24702003, "Exact temporal character sums with canonical FIFO decoder profiles". It answers Part
  K's Question 7.3 for the lookup rule, with exact distance-3 values at one, two and three rounds (Table 1). Nothing
  on maximum likelihood ("a minimum-cardinality rule, not a likelihood rule").

*Cross-check.* The author's records hold a floating-point (float64) computation of the distance-5 maximum-likelihood
value at p = 1/1000, made on 2026-11-10 and not published. It agrees with the decimal preview in Table 1 of
doi:10.5281/zenodo.24701997 to the six digits those records give.

**Other sources.**

- N. Agia, arXiv:2612.06400 (2026-12-03), read in part: the maximum-likelihood decoder computed exactly over all 2^24
  syndromes for a different distance-3 model (three rounds, 24 detectors, 219 mechanisms, p = 0.77%). Not the Part K
  model. No code or data link found for that computation.
- R. Zhu, qec-certify (github.com/RuiZhu1/qec-certify, head 0e536e8 of 2026-11-30): `ExactMLDecoder` computes the
  optimal logical error rate of any Stim detector error model of independent mechanisms by a dynamic program in
  float64 (`docs/certificates.md`: "Exact, up to float64 rounding"). Its circuit-level configurations use three rounds
  or d rounds; no value for the Part K one-round model was found in the 148 files read or searched (README.md and
  `src/qec_certify/decoders/ml_exact.py` read in full).
- B. Cheng and F. Pan, arXiv:2609.39556, read in part: exact maximum-likelihood decoding by rank-decomposition dynamic
  programming; its population values use certified numerical bounds with exact rational accumulation; circuit-level
  distance 3 appears with 7 and 9 rounds only; no code link found.
- G. Umbrarescu and D. Amaro, arXiv:2604.15043 (SyQMA), read in part: exact symbolic circuit-level maximum-likelihood
  tables for state-preparation circuits; no surface-code memory.
- NVIDIA CUDA-Q QEC (nvidia.github.io/cudaq-qec; NVIDIA/cudaq-qec head 3115fe2 of 2026-12-09): a tensor-network
  decoder listed as an exact maximum-likelihood decoder, in floating point; its distance-3 example (three rounds)
  prints no logical error rate.
- Deltakit tracker: issues 440 (opened by the GitHub user LandoArtisen) and 443 (opened by Eduardo77117711), of
  2026-11-24 and 2026-11-26, read in full: requests for an exact reference decoder; 443 proposes exact maximum
  likelihood by enumeration with Python fractions. No code, no comments.
- B. Heim, K. M. Svore and M. B. Hastings, arXiv:1609.06373 (2016), read in part: an optimal circuit-level decoder
  with sampled thresholds; no exact table for this model found in the parts read.
- K. M. Rahman and K. Y. Arafat (ZynoTech Intelligence), arXiv:2612.11630, and their repository; Molavi, Saad and
  Albarghouthi, arXiv:2603.20127; Maan and Paler, arXiv:2311.12503: nothing on (1), (2) or (3) for these models.
  Maximum likelihood appears in them only in a three-qubit repetition example of arXiv:2603.20127.
- Ramos do Rosario, doi:10.5281/zenodo.23749901 (2026-10-28), metadata only: rational sign certificates for decoding
  decisions on another code (the unrotated [[13,1,3]] code with phase errors and noisy measurements), with Python
  verification programs that were not read. Bears on (3) as a method of the same kind; not on these models.
- Ten further arXiv abstracts and four GitHub repositories found by search: nothing on (1) or (2).

## 3. Owner's tracker searched (PROTOCOL 20, line one), 2026-12-10

The question is Part K's own, so the owner's tracker is that of Certify, 05oz/certify: all issues and comments through
the GitHub API at 00:44:29 and 00:44:30; there are none. The tracker of the circuit generator, quantumlib/Stim: ten
issue searches from 00:17:46 to 00:18:24 (`"maximum likelihood"`, `"maximum-likelihood"`, `exact "logical error
rate"`, `"exact logical error"`, `"optimal decoder"`, `"lookup table" decoder`, `decoder` as a control, `likelihood`,
`"logical error" exact`, `optimal decoding`). Seven returned nothing; the 6 and 3 hits of `likelihood` and `"logical
error" exact` are not on exact maximum likelihood or exact logical error rates (titles read); the titles of the 48
hits of the control query `decoder` were not read. The Deltakit tracker: a full pull from 00:16:05 to 00:17:15 (446
issues and pull requests, 985 issue comments, 1,358 review comments, 12 releases), its 2,801 documents searched
locally for maximum likelihood, exact, logical error, lookup, coset and reference decoder; issues 440 and 443 read in
full.

## 4. Saved pages read (PROTOCOL 20, line two), 2026-12-10

867 saved files in the author's sweep folder, each listed with its SHA-256, time saved and read status: 118 read in
full (15 of them empty result lists or error pages), 16 in part, 403 searched, 24 for metadata only, 244 saved but not
read (the 170 data files of arXiv:2612.06400, 52 figures, 18 bibliography, style and figure-source files and four
00README.json files of arXiv source archives), 13 archives listed, 49 empty (empty bodies or redirects).

## 5. Queries

arXiv API, each run newest first (200 at most) and by relevance (20 at most), 00:29:01 to 00:33:45, every title and
abstract returned read: `"maximum likelihood" AND "surface code" AND exact AND "logical error"`; `"lookup table" AND
decoder AND "maximum likelihood" AND quantum`; `"coset leader" AND quantum AND decoder AND "surface code"`; `"detector
error model" AND exact AND "maximum likelihood"`; in abstracts, `"maximum likelihood decoding" AND "surface code"`,
`"optimal decoder" AND "circuit-level" AND "surface code"`, `exact AND "logical error rate" AND decoder AND
enumeration`, `"lookup table" AND decoder AND "surface code"`, `"most likely error" AND "maximum likelihood" AND
"surface code"`, `exact AND "maximum likelihood" AND "circuit-level noise"`, `"minimum weight" AND "maximum
likelihood" AND degenerate AND "logical error"`, `syndrome AND "lookup table" AND optimal AND "quantum code"`,
`symbolic AND "logical error rate" AND exact`, `"weight enumerator" AND "logical error rate" AND exact AND decoder`;
at 00:47:45 and 00:47:49, authors Cheng and Pan, and Guo and Pan, with `"maximum likelihood"` and `decoding` (two
earlier tries at 00:47:19 and 00:47:23 went to the http address and returned nothing).

GitHub repository search, 00:34:16 to 00:34:29: `maximum likelihood decoder surface code`, `exact logical error rate
detector error model`, `lookup table decoder stim surface code`, `exact maximum likelihood decoding stim`, `symbolic
exact logical error rate quantum`.

Zenodo, 00:35:13: `"maximum likelihood" AND "surface code" AND exact`, newest first, 7 hits; the metadata of all seven
read, and the PDF of doi:10.5281/zenodo.24701997 in full. DataCite, 00:44:34: the creator name He, Zixuan (9,288
records; the titles and dates of the newest 500 read, all dated 2026-12-08); 00:45:02: the same name with
surface-code, decoder, detector-error-model and maximum-likelihood terms (122 records; all titles read, five abstracts
read in full).

## 6. Not read

The result files, decision tables and program of doi:10.5281/zenodo.24701997, which are not in that record. The SyQMA
repository; the artifact of arXiv:2603.20127; the data files of arXiv:2612.06400; the files of
doi:10.5281/zenodo.23749901. A review of the field from May 2026, mentioned in the author's records, was not
identified. The unread parts of the papers marked as read in part above. Not searched on this question: web search
engines, Google Scholar, MathSciNet, zbMATH, and arXiv beyond the queries above. A statement in a source that these
readings and searches did not reach would be missed.
