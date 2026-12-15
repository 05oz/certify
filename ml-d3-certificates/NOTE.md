# The maximum-likelihood decoder for the distance-3 surface-code model of Certify Part K: exact logical error probabilities

**Daniel Kirtchakov.** Independent researcher (`05oz`), no institutional affiliation. daniel@halfounce.io, halfounce.io, ORCID [0009-0009-5213-4098](https://orcid.org/0009-0009-5213-4098). Version 1.0, December 2026.

> **Computation, authorship and review.** The claim files, the checker and this note were produced with Claude (Anthropic), directed by the author. Two programs written apart compute every value of Table 1 from the mechanism lists of the two Part K certificates, with the same result: the checker, and a second program by a separate Claude agent that did not open the first program or the checker (section 3). On 2026-12-10 (UTC) a separate Claude agent that built none of the files re-ran the programs and compared the statements of this note with their sources; the corrections it asked for were made after that check and were not checked again by a separate party. On 2026-12-10 (UTC), before release, one review by Claude Mythos 5.2 (model claude-mythos-5-2, Anthropic) read this note, the README, the sweep record, the checker, the second program, the tamper script, the claim files and the certificates; it ran nothing, found no wrong value and gave the verdict FIX. A separate Claude agent checked each of its findings by runs and against the sources; the corrections, which include a stricter checker and 32 more tamper cases, were made after these checks and were not checked again by a separate party. No human referee has read this note. `README.md` describes the checks made before release and says which were not made.

**Question.** Part K of Certify [Cer, PartK] gives, as exact rationals, the logical error probability $P_L$ of a lookup-table decoder for the distance-3 rotated surface code with one round of syndrome extraction under circuit-level depolarizing noise, at $p = 1/1000$ and $p = 1/100$. That decoder fills its table with a fewest-mechanism explanation of each syndrome and does not use the mechanisms' probabilities. Part K's Question 7.2 asks for the exact $P_L$ of the maximum-likelihood decoder at distance 5. Z. He answered it in [He26a] (Zenodo publication date 2026-12-01); that record reports running the distance-3 models as controls, without printing their values. What is the exact $P_L$ of the maximum-likelihood decoder for the two distance-3 models, and at which syndromes do the two decoders decide differently?

## 1. Result

**Theorem (at the strength of the checker and of the comparison of section 3).** For each of the two Part K certificate files named below Table 1, identified by its SHA-256, under the model of that certificate (23 fault mechanisms firing independently with the exact probabilities listed in it), the maximum-likelihood decoder has the logical error probability in the column $P_L$ (ML), an exact rational whose denominator is the power of 2 given. At no syndrome are the two values of the observable equally likely. The maximum-likelihood decoder and the lookup decoder of Part K decide differently at 54 of the 256 syndromes, the same 54 for both values of $p$, and the maximum-likelihood table is the same for both.

**Table 1.** The two models and the two decoders. $P_L$ (lookup) is Part K's certified value, recomputed here; the decimals are rounded to 13 significant digits.

| $p$ | $P_L$ (lookup) | $P_L$ (ML) | denominator of $P_L$ (ML) | difference | ratio ML / lookup | syndromes decided differently |
|-------|-------------------|-------------------|----------|-------------------|--------------|----------|
| 1/1000 | $3.358965645735\times 10^{-4}$ | $2.862084619110\times 10^{-4}$ | $2^{964}$ | $4.968810266248\times 10^{-5}$ | 0.8520732037686 | 54 of 256 |
| 1/100 | $2.714610979781\times 10^{-2}$ | $2.350829737225\times 10^{-2}$ | $2^{918}$ | $3.637812425561\times 10^{-3}$ | 0.8659913905655 | 54 of 256 |

The two certificate files are in Part K's `wedge2-certificates/`:

- `certificate_d3_r1_p1over1000_exact.json`, SHA-256\
  `5e298ab837f578c3746340f26a143bbdcbaa17f5a9f4ff69381115b48c5a1360`;
- `certificate_d3_r1_p1over100_exact.json`, SHA-256\
  `92b01298e42e73b9183eaae5fd1a7d24bda1d09cb54cc81bc44c008e29936ff6`.

The numerators of the two values of $P_L$ (ML), and both decision tables in full, are in the two claim files of the folder `claims/`, `ml_d3_p1over1000.json` and `ml_d3_p1over100.json`.

## 2. The model and the two decoders

**Model.** Each certificate lists $m = 23$ mechanisms on $n = 8$ detectors and one observable. Mechanism $j$ has a detector mask $d_j \in \{0,1\}^8$, an observable bit $o_j$ and a probability $p_j$, according to the certificate's field `model` the exact dyadic value of the double-precision number that Stim 1.16.0 [Gid21] wrote in the detector error model of its circuit `surface_code:rotated_memory_z` (distance 3, one round, the four noise parameters of the generator all equal to $p$). The mechanisms fire independently. The certificates give each mask as an integer; this record reads bit $i$ of it as detector $i$, the order of Stim's detector indices, which the certificates and Part K's note do not state. The $p_j$ run from 0.000533 to 0.00491 at $p = 1/1000$, a factor of 9.2, and from 0.00533 to 0.0473 at $p = 1/100$. For a syndrome $s \in \{0,1\}^8$ and $o \in \{0,1\}$, $P(s, o)$ is the probability that the mechanisms that fire have syndrome $s$ (the sum of their $d_j$ modulo 2) and observable flip $o$ (the sum of their $o_j$ modulo 2). For a decoder $D$, a map from syndromes to $\{0,1\}$,
$$P_L(D) = \sum_{s} P\bigl(s,\, 1 - D(s)\bigr).$$

**The lookup decoder of Part K.** A breadth-first search over the syndromes from $s = 0$, with $D(0) = 0$, applying the mechanisms in their listed order; the first assignment of a syndrome wins. In both certificates the listed order is the canonical order of the certificate's hash rule, ascending by (det, obs). It explains each syndrome by a fewest-mechanism set and does not use the $p_j$. Part K credits this lookup-table decoder to Tomita and Svore [TS].

**The maximum-likelihood decoder.** $D_{\mathrm{ML}}(s)$ is the $o$ with $P(s, o) > P(s, 1 - o)$; in both models there is no syndrome with $P(s, 0) = P(s, 1)$. For any $D$,
$$P_L(D) - P_L(D_{\mathrm{ML}}) = \sum_{s:\ D(s) \ne D_{\mathrm{ML}}(s)} \bigl|P(s, 1) - P(s, 0)\bigr|,$$
so each syndrome at which $D$ departs from $D_{\mathrm{ML}}$ adds a share to the difference, and no syndrome takes one away.

![Figure 1](figure/figure-1.png)

**Figure 1.** The 256 syndromes of the distance-3 model of Part K. (a) At $p = 1/1000$. The cell in row $r$ and column $c$ is the syndrome $s = r + 16c$, so that bit $i$ of $s$ is detector $i$: the row gives detectors 0 to 3 and the column detectors 4 to 7. The grey level is $\log_{10} P(s)$, with $P(s) = P(s,0) + P(s,1)$, on the scale at the right. Outlined: the 54 syndromes at which the two decoders decide differently. Filled: the ten among them with the largest shares of $P_L(\text{lookup}) - P_L(\text{ML})$; they carry 97.22% of it at $p = 1/1000$ and 90.10% at $p = 1/100$, and they are the same ten at both values of $p$. Over the 54, $P(s)$ runs from $10^{-9.74}$ to $10^{-4.60}$. (b) The cumulative share of $P_L(\text{lookup}) - P_L(\text{ML})$ over the 54 syndromes taken in decreasing order of their share, at $p = 1/1000$ (red) and $p = 1/100$ (grey). `figure/make_figure_1.py` draws the figure from the record's files, computes these shares, which `check_ml_d3.py` does not, and checks the 54 syndromes and both values of $P_L$ against the claim files.

## 3. The check

For each value of $p$ the record holds the Part K certificate, copied byte for byte from Certify (`wedge2-certificates/`, unchanged since v0.11.0), and a claim file. One program checks one claim:

`python3 -I check_ml_d3.py claims/ml_d3_p1over1000.json`

`check_ml_d3.py` is standard-library Python with exact rational arithmetic and no floating point. It checks the certificate's SHA-256 against the value pinned in the program and against the claim, and the certificate's hash of its own mechanism list. It computes $P(s, o)$ for all 512 pairs by adding one mechanism at a time, rebuilds the lookup decoder from the certificate's description and checks that its $P_L$ equals the certificate's `P_L_exact`, and rebuilds the maximum-likelihood decoder, failing if any syndrome is a tie. It then checks that the claim file is one JSON object with exactly the expected 16 fields, in order, and no repeated key at any level, and compares each field with what it computed or with its fixed text: both decision tables, the list and number of syndromes decided differently, the ties, both values of $P_L$ in lowest terms, in ASCII digits and each with a power-of-2 denominator, four decimals, the fields of `source_certificate` and the six descriptive text fields, of which the title takes its value of $p$ from the certificate. Numbers must be JSON integers. Any difference, and any malformed input, ends the run with a `FAIL` line and exit code 1. Each run takes under a second.

Each run decides one claim file. The two sentences of section 1 that compare the two values of $p$ (the same 54 syndromes, the same maximum-likelihood table) follow from the two PASS runs together with the equality of the fields `lookup_decision`, `ml_decision` and `syndromes_decided_differently` of the two claim files, which this command prints as `True`:

`python3 -I -c "import json;a,b=[json.load(open('claims/ml_d3_p1over%s.json'%p)) for p in ('1000','100')];print(all(a[k]==b[k] for k in ('lookup_decision','ml_decision','syndromes_decided_differently')))"`

The lookup table is the same for both because the search does not use the probabilities and the two certificates list the same masks and observable bits in the same order.

`second-program/ml_d3_b.py` was written apart from the checker, by a Claude agent that did not open it. It computes $P(s, o)$ in integers over a common denominator, once by the same kind of convolution and once by an inverse Walsh-Hadamard transform of the product formula for its transform, requires the two to agree on all 512 values, and prints the same values as Table 1 together with the 54 syndromes. `tamper/run_tamper.py` runs 48 cases: the two claim files, which must pass, and 46 altered cases, which must fail: 42 altered claim files (38 from the claim of $p = 1/1000$, 4 from that of $p = 1/100$; among the edits are flipped table entries, changed counts, numerators, denominators and decimals, numbers written as floats or as `false`, digits that are not ASCII, repeated keys, changed text fields, and a claim moved to the other certificate together with its hashes), two edits to the certificate behind the pin, run with a copy of the checker pinned to the edited file, and two edits to the certificate stopped by the pin. All 48 behave as stated.

*Trusted:* Python and its standard library, and `check_ml_d3.py`. *Not trusted:* the program that wrote the claim files, the second program, which is a cross-check, and `figure/make_figure_1.py`.

## 4. What is claimed and what is not

- *Claimed:* the values of Table 1 and the sentences of section 1, for the two certificate files with the SHA-256 given, as properties of their mechanism lists under the independent-mechanism model those files state.
- *No claim about the method.* Choosing the likelier value of the observable at each syndrome is the textbook optimal rule [BSV14]. For a model of 8 detectors it is a sum over $2^9$ pairs $(s, o)$, which the second program also computes by a Walsh-Hadamard transform, the route of Part K. [He26a] certifies this rule on the distance-5 models of Part K and computes its exact $P_L$ there, the latter by an integer Walsh transform (section 5).
- *The comparison is with Part K's lookup decoder only.* That decoder does not use the probabilities of the mechanisms, which span a factor of about 9 here. A decoder that weighs them, such as weighted matching, is not compared, so the ratios of Table 1 do not say what a decoder in use would gain.
- *Nothing about circuits.* The values are exact for the two mechanism lists, whose probabilities are the exact dyadic values of the double-precision numbers that Stim wrote. They are not values for the circuit's depolarizing channels: [He26b] shows that independent mechanisms with the ideal probabilities give the circuit's joint law exactly, and bounds the difference that the stored probabilities make, for these same models (section 5). Nor are they values for other circuits, numbers of rounds or noise models. The model has a single round of syndrome extraction. The certificates' field `model.semantics` calls the independent-mechanism model an approximation of the depolarizing channels; by [He26b] it is exact at the ideal probabilities. The certificate files are left as published because they are hash-pinned.
- *Distance 5 is not covered here.* [He26a] gives the exact values for both distance-5 models of Part K.

## 5. Prior art, as of 2026-12-10 (UTC)

**Values.**

- The lookup values of Table 1 are Part K's [PartK]; Part K credits the lookup-table decoder to Tomita and Svore [TS].
- *Distance 5.* [He26a] gives the exact maximum-likelihood $P_L$ of both one-round distance-5 models of Part K, at $p = 1/1000$ and $1/100$, shows that every sign of the decision is strict, and shows that both values lie below Part K's lookup values. Its method certifies the sign table by a rounded integer convolution with an error bound, and computes the exact value by an integer Walsh transform, which it describes as Part K's Theorem 2.2 in signed-syndrome coordinates. The record holds a PDF and no program.
- *Distance 3.* [He26a] (Zenodo publication date 2026-12-01) states, in its Appendix A.2, that the distance-3 models of Part K were run as arithmetic controls: by direct big-integer convolution they give the same full sign tables and exact scalars as its method, and their lookup contractions recover Part K's published values. Its author therefore computed the maximum-likelihood decision tables of both models and the exact quantities from which their maximum-likelihood values follow. It prints no distance-3 value, decision table, list of syndromes or digest (its Appendices B and C cover distances 5 and 7 only), and the record holds no program. For a different distance-3 model (three rounds, 24 detectors, 219 mechanisms, $p = 0.77\%$), [Agi26] computes the maximum-likelihood decoder exactly over all $2^{24}$ syndromes.
- *Circuit and archive.* For these two distance-3 models and the two distance-5 ones, [He26b] compares the law of Stim's circuit with the archived law of independent mechanisms. [He26b] attributes the exact treatment of factorable depolarizing noise at the ideal probabilities to the documentation of Stim's `analyze_errors` command and to [TLG26], section II-B and Theorem 1, and specializes it to these circuits; neither of these two sources was read for this record. [He26b] shows that independent mechanisms with the ideal probabilities give the circuit's joint law exactly, so that the difference comes from the stored probabilities alone. For distance 3 it states a bound on their total variation distance below $5.9 \times 10^{-15}$ at $p = 1/1000$ and $1.1 \times 10^{-15}$ at $p = 1/100$, and the bound also covers the difference between the least risks under the two laws. The values of Table 1 are for the archived law.

**Methods and tools.** [HSH16] gives an optimal decoder at circuit level. [Zhu26] computes the optimal logical error rate of any Stim detector error model of independent mechanisms by a dynamic program in floating point (float64). [CP26] gives exact maximum-likelihood decoding by rank-decomposition dynamic programming, with certified numerical bounds and exact rational accumulation for its population values. [UA26] gives exact symbolic maximum-likelihood tables at circuit level for state-preparation circuits. The tensor-network decoder of [NV26] is an exact maximum-likelihood decoder in floating point. Issue 443 of the Deltakit tracker [DK26] (GitHub date 2026-11-26) proposes an exact maximum-likelihood reference decoder in exact arithmetic; it has no code.

**Not found in the sources read.** None of the following was found in the sources read, as of 2026-12-10 (UTC): a public statement of the exact maximum-likelihood $P_L$ of the two distance-3 models of Part K; the syndromes at which Part K's lookup decoder and the maximum-likelihood decoder decide differently there; a standard-library program that checks such values from the certificates. This record does not claim the first computation of these values: [He26a] computed them as controls before this record, without printing them. What is claimed is that no public statement of them, of the two decision tables and the 54 syndromes, or of such a checker was found in the sources read. The values were not compared with those of [He26a], which are not published, and the records do not show any contact with Z. He before release. The reading and the searches were done by Claude models directed by the author; `SWEEP-RECORD.md` has dates, files and queries.

*Read in full:* [He26a], [He26b] and [He26c]; the README and `ml_exact.py` of [Zhu26]; issues 440 and 443 of [DK26]. *Read in part or searched:* [Agi26], [CP26], [UA26] and [HSH16]; the rest of [Zhu26]; the decoder pages of [NV26]; the issue trackers of Stim and Deltakit; the tracker of Certify, which has no issues. *Not read:* the result files and program of [He26a], which are not in its record; the SyQMA repository; the data files of [Agi26]; the files of doi:10.5281/zenodo.23749901 (rational sign certificates for decoding decisions on another code, seen as metadata only); the artifact of arXiv:2603.20127; a review of the field from May 2026 that was not identified. *Not searched:* web search engines, Google Scholar, MathSciNet and zbMATH. `SWEEP-RECORD.md`, section 6, has the full list. A statement in a source that these readings and searches did not reach would be missed.

## 6. What would falsify this

A value of Table 1 or a sentence of section 1 that `check_ml_d3.py`, with the comparison of the two claim files of section 3, does not reproduce from the two certificate files with the SHA-256 given; or a reading of Part K's decoder that differs from its own (the check that the rebuilt lookup decoder has exactly Part K's `P_L_exact` guards against this; it excludes every table that differs from Part K's at one syndrome, and any other table unless the gaps cancel exactly). Against the "not found" statement of section 5, not against the values: an earlier public statement of the exact maximum-likelihood $P_L$ of these two models.

## 7. Questions

1. [He26a] gives the distance-5 values in a record that holds no program. Can a standard-library checker re-derive them, over the $2^{24}$ syndromes of that model, in reasonable time?
2. How far is a decoder that uses the mechanism probabilities, such as weighted matching on the same mechanism list, from the maximum-likelihood decoder on these two models?
3. [He26c] gives exact lookup values at distance 3 with one, two and three rounds (Part K's Question 7.3). How many rounds can an exact maximum-likelihood computation reach? The number of detectors grows by 8 per round.

## References

- **[Cer]** D. Kirtchakov, *Certify: replayable certificates for machine-checked mathematics*, all versions doi:10.5281/zenodo.21799111; github.com/05oz/certify.
- **[PartK]** Certify v0.11.0, Part K, *The exact logical error probability of the rotated surface code under a lookup-table decoder*, doi:10.5281/zenodo.21898343; `wedge2-certificates/`.
- **[Gid21]** C. Gidney, *Stim: a fast stabilizer circuit simulator*, Quantum 5 (2021), 497.
- **[TS]** Y. Tomita and K. M. Svore, *Low-distance surface codes under realistic quantum noise*, Phys. Rev. A 90 (2014), 062320.
- **[BSV14]** S. Bravyi, M. Suchara and A. Vargo, *Efficient algorithms for maximum likelihood decoding in the surface code*, Phys. Rev. A 90 (2014), 032326; arXiv:1405.4883.
- **[He26a]** Z. He, *Exact logical-risk certificates for full and projected surface-code decoders*, Zenodo (2026), doi:10.5281/zenodo.24701997.
- **[He26b]** Z. He, *Exact circuit-to-archive risk corrections for rotated surface-code memories*, Zenodo (2026), doi:10.5281/zenodo.24699438.
- **[He26c]** Z. He, *Exact temporal character sums with canonical FIFO decoder profiles*, Zenodo (2026), doi:10.5281/zenodo.24702003.
- **[TLG26]** Tinelli, Lázaro and García Herrero, *Non-Binary Detector Error Models*, arXiv:2611.26395 (2026), section II-B and Theorem 1; cited from [He26b], not read for this record.
- **[Agi26]** N. Agia, *Cluster decoders part I: near-optimality on the surface code*, arXiv:2612.06400 (2026).
- **[CP26]** B. Cheng and F. Pan, *Exact maximum likelihood decoding beyond treewidth via rank-decomposition dynamic programming*, arXiv:2609.39556 (2026).
- **[UA26]** G. Umbrarescu and D. Amaro, *SyQMA: a memory-efficient, symbolic and exact universal simulator for quantum error correction*, arXiv:2604.15043 (2026).
- **[HSH16]** B. Heim, K. M. Svore and M. B. Hastings, *Optimal circuit-level decoding for surface codes*, arXiv:1609.06373 (2016).
- **[Zhu26]** R. Zhu, *qec-certify: learned quantum error-correction decoders with optimality certificates*, github.com/RuiZhu1/qec-certify, commit 0e536e8.
- **[NV26]** NVIDIA, *CUDA-Q QEC*, decoder documentation, nvidia.github.io/cudaq-qec; github.com/NVIDIA/cudaq-qec, commit 3115fe2.
- **[DK26]** Eduardo77117711 (GitHub user), *Exact maximum-likelihood reference decoder and exact logical error rates for small codes*, Deltakit issue 443, github.com/Deltakit/deltakit/issues/443 (GitHub date 2026-11-26).
