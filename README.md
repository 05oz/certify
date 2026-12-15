# Certify: replayable certificates for machine-checked mathematics

**Archival records (Zenodo):** all versions [doi:10.5281/zenodo.21799111](https://doi.org/10.5281/zenodo.21799111) · Part A (v0.1.x) [doi:10.5281/zenodo.21799112](https://doi.org/10.5281/zenodo.21799112), erratum (v0.1.2) [doi:10.5281/zenodo.21831894](https://doi.org/10.5281/zenodo.21831894) · Part B (v0.2.0) [doi:10.5281/zenodo.21799780](https://doi.org/10.5281/zenodo.21799780), update (v0.2.1) [doi:10.5281/zenodo.21831995](https://doi.org/10.5281/zenodo.21831995) · Part C (v0.3.0) [doi:10.5281/zenodo.21816010](https://doi.org/10.5281/zenodo.21816010) · Part D (v0.4.0) [doi:10.5281/zenodo.21816018](https://doi.org/10.5281/zenodo.21816018) · Part E (v0.5.0) [doi:10.5281/zenodo.21831896](https://doi.org/10.5281/zenodo.21831896) · Part F (v0.6.0) [doi:10.5281/zenodo.21832028](https://doi.org/10.5281/zenodo.21832028) · Part G (v0.7.0) [doi:10.5281/zenodo.21890619](https://doi.org/10.5281/zenodo.21890619) · Part H (v0.8.0) [doi:10.5281/zenodo.21895825](https://doi.org/10.5281/zenodo.21895825) · Part I (v0.9.0) [doi:10.5281/zenodo.21897011](https://doi.org/10.5281/zenodo.21897011) · Part J (v0.10.0) [doi:10.5281/zenodo.21898266](https://doi.org/10.5281/zenodo.21898266) · Part K (v0.11.0) [doi:10.5281/zenodo.21898343](https://doi.org/10.5281/zenodo.21898343) · Part L (v0.12.0) [doi:10.5281/zenodo.21898722](https://doi.org/10.5281/zenodo.21898722) · [erratum v0.12.1: doi:10.5281/zenodo.21910159](https://doi.org/10.5281/zenodo.21910159) · Part M (v0.13.0) [doi:10.5281/zenodo.21898996](https://doi.org/10.5281/zenodo.21898996) · Part N (v0.16.0) [doi:10.5281/zenodo.23792064](https://doi.org/10.5281/zenodo.23792064) · Part L correction and addendum (v0.17.0) [doi:10.5281/zenodo.24123940](https://doi.org/10.5281/zenodo.24123940) · Part O (v0.19.0) [doi:10.5281/zenodo.24550669](https://doi.org/10.5281/zenodo.24550669) · Part P (v0.20.0) [doi:10.5281/zenodo.24737984](https://doi.org/10.5281/zenodo.24737984) · Part Q (v0.21.0) [doi:10.5281/zenodo.24763552](https://doi.org/10.5281/zenodo.24763552), revision (v0.23.0) [doi:10.5281/zenodo.25228847](https://doi.org/10.5281/zenodo.25228847) · Part R (v0.22.0) [doi:10.5281/zenodo.24807564](https://doi.org/10.5281/zenodo.24807564) · Part S (stand-alone record of 2026-12-09) [doi:10.5281/zenodo.25005673](https://doi.org/10.5281/zenodo.25005673), in Certify v0.24.0 [doi:10.5281/zenodo.25257174](https://doi.org/10.5281/zenodo.25257174) · Part T (stand-alone record of 2026-12-10) [doi:10.5281/zenodo.25034804](https://doi.org/10.5281/zenodo.25034804), in Certify v0.24.0 [doi:10.5281/zenodo.25257174](https://doi.org/10.5281/zenodo.25257174) · Part U (stand-alone record of 2026-12-10) [doi:10.5281/zenodo.25070833](https://doi.org/10.5281/zenodo.25070833), in Certify v0.24.0 [doi:10.5281/zenodo.25257174](https://doi.org/10.5281/zenodo.25257174) · correction rounds v0.14.0 [doi:10.5281/zenodo.21922469](https://doi.org/10.5281/zenodo.21922469), v0.15.0 [doi:10.5281/zenodo.21933031](https://doi.org/10.5281/zenodo.21933031), v0.18.0 [doi:10.5281/zenodo.24547538](https://doi.org/10.5281/zenodo.24547538) and v0.21.1 [doi:10.5281/zenodo.24770244](https://doi.org/10.5281/zenodo.24770244) (a correction of Part Q)

Author: Daniel Kirtchakov (Independent researcher, Half Ounce Research) — daniel@halfounce.io. Repository: https://github.com/05oz/certify. Date of this snapshot: 2026-12-15.

> **Part A erratum — v0.1.2 (2026-08-06).** The Theorem D fiber count of the note over the pullback of `{Δ₂ = 0}` was wrong (stated as 2). The correct set-theoretic fiber sizes are **{3, 1, 0}**; over `{Δ₂ = 0}` the fiber has **three distinct** points (an *apparent* branch locus). No other claim depended on it. v0.1.2 supersedes v0.1.0/v0.1.1 on this point only. Details and independent re-verification: [`paper/ERRATUM-v0.1.2.md`](paper/ERRATUM-v0.1.2.md), scripts in [`scripts/erratum-check/`](scripts/erratum-check/).

Twenty-one parts, A to U, live here, sharing a method rather than a subject: **produce an artifact a skeptic can re-check without trusting the tool that made it, then say exactly what still has to be believed.** The two parts that came first are compared in the table below; every part is listed in the parts index further down.

| | Part A — Alpöge Keller map (v0.1.2) | Part B — quantum code distances (v0.2.1) |
|---|---|---|
| Subject | Degree minimality in the equivariant class of the Alpöge Keller map; moment-map structure of its cotangent lift | Certified minimum distances of eleven stabilizer codes, including the exact **d = 18** of IBM's [[288,12,18]] and a lower bound for [[360,12,≤24]] (here until 2026-11-17: "a first lower bound") |
| Artifact | 8 msolve Gröbner unit-ideal certificates + SymPy verification scripts | witness pairs + LRAT unsatisfiability proofs + ZX-duality permutations |
| Checker | `scripts/` (SymPy) | `qec-scripts/` — four checkers, 1,146 lines of Python (1,144 before the D4 fix of 2026-11-17), standard library only |
| Paper | `paper/preprint-dixmier-poisson.*` | `paper/preprint-qec-distances.*` |
| Certificates | `certificates/` | `qec-certificates/` |
| Provenance | [PROVENANCE.md](PROVENANCE.md) §§1–4 | [PROVENANCE.md](PROVENANCE.md) §5, [SWEEP-RECORD-QEC-2026-08-04.md](SWEEP-RECORD-QEC-2026-08-04.md) |

Every mathematical claim in either preprint maps to a script whose `assert` statements pass, or to a stored certificate a checker accepts. Nothing is conjectural unless labeled so.

**Since v0.3.0 two further parts live here under the same method:** **Part C** (v0.3.0) — the first certified determination of the tournament packing numbers ν₃(9) = 9 and ν₃(10) = 12, extending the verified range of Yuster's 2004 formula from n ≤ 8 to n ≤ 10 (`tt3-paper/`, `tt3-certificates/`, `tt3-scripts/`); **Part D** (v0.4.0) — a certificate-backed automorphism exclusion for the [[14,3,5]] quantum code existence question, which remains open (the [[14,3]] entry records lower bound 4 and upper bound 5; codetables.de, retrieved 2026-08-05): any such code has monomial automorphism group of order 2^a·3^b·5^c (`qec1435-paper/`, `qec1435-certificates/`, `qec1435-scripts/`). Both notes passed a three-lens adversarial review (claims-vs-artifacts, priority against primary sources, and a replay audit with negative controls) before release; the decision logs ship as `FIXLOG.md` in each paper directory.

**Parts E and F (v0.5.0, v0.6.0, released 2026-08-06), same method and same review pipeline:** **Part E** — an explicit 5×25 circular Florentine rectangle establishing **F_c(25) ≥ 5**, one more than the lower bound of 4 recorded in Table 62.27 (p. 677) of the *Handbook of Combinatorial Designs*, 2nd ed. (2006); verified exhaustively and exactly by a self-contained standard-library checker; H.-Y. Song's 2000 paper gives the same lower bound 4 for n = 25, and Table 62.27 is out of date at other n, so exceeding it is not by itself evidence of novelty *(correction, 2026-11-17: this sentence said no priority was claimed over Song's paper, "which we could not access"; it has since been read in full; see the note, §5)* (`cfr-paper/`, `cfr-certificates/`, [SWEEP-RECORD-CFR-2026-08-06.md](SWEEP-RECORD-CFR-2026-08-06.md)). **Part F** — a bond-dimension-2 matrix-product state with integer transfer matrices that is an exact zero-energy eigenstate, at every length L, of the periodic spin-½ chain H = −Σᵢ(I+Xᵢ)(Xᵢ₊₁+Zᵢ₊₁), proved by a sixteen-equation integer telescoping certificate (technique due to Derrida–Evans–Hakim–Pasquier 1993, Gehrmann–Essler, and Garre Rubio et al., credited at point of use); no claim is made about the remainder of the spectrum (`mps-paper/`, `mps-certificates/`, [SWEEP-RECORD-MPS-2026-08-06.md](SWEEP-RECORD-MPS-2026-08-06.md)).

## Parts index

Dates are the Zenodo publication dates of the records. Each part's folders hold its note (PDF and Markdown, and the LaTeX source for every part but N, P, Q, S, T and U), its
certificates and its checkers; the dated novelty sweep of each part is the `SWEEP-RECORD-*.md` file at the top level (for Part O, section 6 of `k36/note.md`; for Part R, section 5.4 of `ssm/note.md`; for Part S, `k42/SWEEP-RECORD.md` and section 5 of `k42/NOTE.md`; for Part T, `dcirc-certificates/SWEEP-RECORD.md` and section 5 of `dcirc-certificates/NOTE.md`; for Part U, `ml-d3-certificates/SWEEP-RECORD.md` and section 5 of `ml-d3-certificates/NOTE.md`).

| Part | Subject | Releases: version, DOI, date | Folders |
|---|---|---|---|
| A | Degree minimality in the equivariant class of the Alpöge Keller map | v0.1.1, [10.5281/zenodo.21799112](https://doi.org/10.5281/zenodo.21799112), 2026-08-04; erratum v0.1.2, [10.5281/zenodo.21831894](https://doi.org/10.5281/zenodo.21831894), 2026-08-06 | `paper/` (`preprint-dixmier-poisson.*`), `certificates/`, `scripts/` |
| B | Certified minimum distances of stabilizer codes | v0.2.0, [10.5281/zenodo.21799780](https://doi.org/10.5281/zenodo.21799780), 2026-08-04; v0.2.1, [10.5281/zenodo.21831995](https://doi.org/10.5281/zenodo.21831995), 2026-08-06 | `paper/` (`preprint-qec-distances.*`), `qec-certificates/`, `qec-scripts/` |
| C | Tournament packing numbers ν₃(9) and ν₃(10) | v0.3.0, [10.5281/zenodo.21816010](https://doi.org/10.5281/zenodo.21816010), 2026-08-05 | `tt3-paper/`, `tt3-certificates/`, `tt3-scripts/` |
| D | [[14,3,5]]: a certificate-backed automorphism exclusion | v0.4.0, [10.5281/zenodo.21816018](https://doi.org/10.5281/zenodo.21816018), 2026-08-05 | `qec1435-paper/`, `qec1435-certificates/`, `qec1435-scripts/` |
| E | A 5 × 25 circular Florentine rectangle, F_c(25) ≥ 5 | v0.5.0, [10.5281/zenodo.21831896](https://doi.org/10.5281/zenodo.21831896), 2026-08-06 | `cfr-paper/`, `cfr-certificates/` |
| F | An exact zero-energy MPS eigenstate of an East-type chain | v0.6.0, [10.5281/zenodo.21832028](https://doi.org/10.5281/zenodo.21832028), 2026-08-06 | `mps-paper/`, `mps-certificates/` |
| G | The oriented Ramsey value k(3,4) = 21 | v0.7.0, [10.5281/zenodo.21890619](https://doi.org/10.5281/zenodo.21890619), 2026-08-11 | `k34-paper/`, `k34-certificates/`, `k34-scripts/` |
| H | Certified sub-threshold logical error brackets | v0.8.0, [10.5281/zenodo.21895825](https://doi.org/10.5281/zenodo.21895825), 2026-08-11 | `wedge-paper/`, `wedge-certificates/` |
| I | Kelmans' 1984 problem through 22 vertices | v0.9.0, [10.5281/zenodo.21897011](https://doi.org/10.5281/zenodo.21897011), 2026-08-12 | `kelmans-paper/`, `kelmans-certificates/`, `kelmans-scripts/` |
| J | The k(3,4) extremal graph is not unique | v0.10.0, [10.5281/zenodo.21898266](https://doi.org/10.5281/zenodo.21898266), 2026-08-11 | `k34add-paper/`, `k34add-certificates/`, `k34add-scripts/` |
| K | The exact logical error probability | v0.11.0, [10.5281/zenodo.21898343](https://doi.org/10.5281/zenodo.21898343), 2026-08-12 | `wedge2-paper/`, `wedge2-certificates/`, `wedge2-scripts/` |
| L | Certified Newell demagnetization-tensor tables | v0.12.0, [10.5281/zenodo.21898722](https://doi.org/10.5281/zenodo.21898722), 2026-08-12; erratum v0.12.1, [10.5281/zenodo.21910159](https://doi.org/10.5281/zenodo.21910159), 2026-08-12; correction and addendum v0.17.0, [10.5281/zenodo.24123940](https://doi.org/10.5281/zenodo.24123940), 2026-11-10 | `demag-paper/`, `demag-certificates/`, `demag-scripts/` |
| M | Certified ZEFOZ brackets for ¹⁶⁷Er³⁺:Y₂SiO₅ | v0.13.0, [10.5281/zenodo.21898996](https://doi.org/10.5281/zenodo.21898996), 2026-08-12 | `zefoz-paper/`, `zefoz-certificates/`, `zefoz-scripts/` |
| N | Circuit-level distances of the Kishony–Fowler colour-code circuit, d = 3 to 15 | v0.16.0, [10.5281/zenodo.23792064](https://doi.org/10.5281/zenodo.23792064), 2026-10-29 | `colorcode-dcirc-paper/`, `colorcode-dcirc-certificates/` |
| O | An explicit oriented graph gives k(3,6) ≥ 73 (Erdős Problem #112) | v0.19.0, [10.5281/zenodo.24550669](https://doi.org/10.5281/zenodo.24550669), 2026-11-26 | `k36/` |
| P | Minimum distances of 5G NR LDPC codes of base graph 1, a check of arXiv:2607.04716 | v0.20.0, [10.5281/zenodo.24737984](https://doi.org/10.5281/zenodo.24737984), 2026-12-02 | `nr-ldpc-paper/`, `nr-ldpc-certificates/`, `nr-ldpc-scripts/` |
| Q | HQC v5.1: certified bounds in Model 2 on the probability that more than t1 inner blocks fail, from below for fixed messages and from above for every message | v0.21.0, [10.5281/zenodo.24763552](https://doi.org/10.5281/zenodo.24763552), 2026-12-02; corrected in v0.21.1, [10.5281/zenodo.24770244](https://doi.org/10.5281/zenodo.24770244), 2026-12-03; revised in v0.23.0, [10.5281/zenodo.25228847](https://doi.org/10.5281/zenodo.25228847), 2026-12-15 | `hqc-dfr-paper/`, `hqc-dfr-certificates/` |
| R | The dimer singlet state of the spin-1/2 Shastry–Sutherland model is a ground state for 0 ≤ J'/J ≤ 1217/2000 | v0.22.0, [10.5281/zenodo.24807564](https://doi.org/10.5281/zenodo.24807564), 2026-12-04 | `ssm/` |
| S | A 5-colouring of K₄₂ with no monochromatic K₂,₃: R₅(K₂,₃) ≥ 43, a bound in one case of Erdős Problem #558 | first published as a stand-alone record, version 1.0, [10.5281/zenodo.25005673](https://doi.org/10.5281/zenodo.25005673), 2026-12-09; in Certify from v0.24.0, [10.5281/zenodo.25257174](https://doi.org/10.5281/zenodo.25257174), 2026-12-15 | `k42/` |
| T | Circuit-level distances of six bivariate-bicycle memory circuits from the Tesseract test data | first published as a stand-alone record, version 1.0, [10.5281/zenodo.25034804](https://doi.org/10.5281/zenodo.25034804), 2026-12-10; in Certify from v0.24.0, [10.5281/zenodo.25257174](https://doi.org/10.5281/zenodo.25257174), 2026-12-15 | `dcirc-certificates/` |
| U | The maximum-likelihood decoder for the distance-3 model of Part K (an addendum to Part K) | first published as a stand-alone record, version 1.0, [10.5281/zenodo.25070833](https://doi.org/10.5281/zenodo.25070833), 2026-12-10; in Certify from v0.24.0, [10.5281/zenodo.25257174](https://doi.org/10.5281/zenodo.25257174), 2026-12-15 | `ml-d3-certificates/` |
| Corrections | Correction rounds across the parts, indexed in [CORRECTIONS.md](CORRECTIONS.md) | v0.14.0, [10.5281/zenodo.21922469](https://doi.org/10.5281/zenodo.21922469), 2026-08-13; v0.15.0, [10.5281/zenodo.21933031](https://doi.org/10.5281/zenodo.21933031), 2026-08-14; v0.18.0, [10.5281/zenodo.24547538](https://doi.org/10.5281/zenodo.24547538), 2026-11-25 | top level |

Zenodo archived release v0.2.1 twice: [10.5281/zenodo.21832017](https://doi.org/10.5281/zenodo.21832017) is a
byte-identical second record of [10.5281/zenodo.21831995](https://doi.org/10.5281/zenodo.21831995), which is the one to cite.
The concept DOI [10.5281/zenodo.21799111](https://doi.org/10.5281/zenodo.21799111) resolves to the latest version.

---

# Part A — the Alpöge Keller map

**Degree minimality in the equivariant class of the Alpöge Keller map, and the moment-map structure of its cotangent lift — certificates, verification scripts, and preprint.** All computations carried out with Claude (Fable 5), SymPy 1.14, msolve 0.10.1. Everything here is in characteristic zero.

## Credit — read this first

- **The map.** The degree-7 Keller counterexample F to the Jacobian conjecture in dimension 3 is **Levent Alpöge's**, announced **2026-07-19**. The problem was posed by **Akhil Mathew**; per the announcement, the search that produced the map was run with Claude Fable 5. Everything in this repository is downstream of that example. See T. Tao's expository post (terrytao.wordpress.com, 2026-07-21) and the Secret Blogging Seminar thread (sbseminar.wordpress.com, 2026-07-20).
- **The Dixmier corollary AND the symplectic cotangent lift.** Both are **W. G. P. Mayner's**, from the same repository and the same day. The statement that DC_n is false for n ≥ 3, with the explicit Weyl-algebra endomorphism Ψ_F as witness, was first stated publicly in a Secret Blogging Seminar comment (2026-07-20, 22:08), backed by a GitHub note prepared with Claude Fable 5 (github.com/wmayner/dixmier-counterexample, two commits on 2026-07-21). The accompanying `REPORT.md` §8 in that same repository contains the cotangent lift Φ(q,p) = (F(q), G(q)p), machine-verified there to preserve the standard symplectic form *exactly*, to have det DΦ = 1, and to be non-injective; his priority section §12 lists "the symplectic lift to C⁶" explicitly. **We credit both fully and claim neither.** An earlier version of this README credited Mayner for the Weyl endomorphism only — that was an attribution error, now corrected.
- **Most of the structural material here was anticipated.** The master equation, the anchor lemma, the parked square, the S₃/discriminant computation, the trace identity, and the exact image theorem were all obtained independently here and then found to have earlier public sources: T. Shaska, *Graded Keller maps and the Jacobian Conjecture*, arXiv:2607.20210 (v1 2026-07-22, v2 2026-07-25); the anonymous note at ulam.ai/research/jacobian.pdf (2026-07-20); MathOverflow 513387 (2026-07-20); A. Lou (2026-07-20); and Mayner. [PROVENANCE.md](PROVENANCE.md) §2b gives the claim-by-claim table with dates and theorem numbers. We retain those results for self-containedness and credit priority to those sources.
- **What is actually new here** (as of 2026-08-04): (1) the **degree-minimality theorem** in the weight-(1,−1,−2) equivariant class — no Keller lift of degree ≤ 6 exists at all in the sector containing Alpöge's map, and every degree-≤6 lift elsewhere in the class is an automorphism, by eight msolve unit-ideal certificates over Q reproduced mod 32003; (2) the **moment-map identity** ν∘Φ = μ and the **no-go lemma** (s-free C with s-affine A, B ⟹ automorphism, all weights k, all degrees); and (3) a **reframing**, not a new object: Mayner's Φ identified as an explicit PC_n witness via Adjamagbo–van den Essen, with degrees, momenta, and the quantization identity gr Ψ_F = Φ*. The k = 1, 3 certificates are in progress and are **not** claimed.
- **Open, and not claimed settled here:** JC_2, DC_1 (Zheglov's claimed proof is under review), DC_2, and unconditional minimality of degree 7 among all counterexamples in C^3. Note also that PC_n false for n > 2 is *not* our result — it follows formally from Mayner's ¬DC_3, and is already asserted in secondary sources.

## Errata

- **v0.1.2 (2026-08-06) — Theorem D fiber count over `{Δ₂ = 0}`.** Releases v0.1.0 and v0.1.1 stated that the fiber of `F` drops to **two** points over the pullback of `{Δ₂ = 0}` ("two sheets merge"). This is wrong: that fiber has **three distinct** points. `{Δ₂ = 0}` is an *apparent* branch locus — the invariant `u = 1+xy` fails to separate two of the three unramified sheets, which is exactly why `Δ₂` appears **squared** in `disc = −4·Δ₁·Δ₂²` (claims-table row 6, unaffected). The achievable set-theoretic fiber sizes are exactly **{3, 1, 0}**; `2` never occurs. Independently re-verified in exact arithmetic from the raw map: [`scripts/erratum-check/`](scripts/erratum-check/) (`fibre_check.py`, `exhibit2.py`, `structural.py`). No other claim in the note used the erroneous value — generic degree 3, the image `im F = ℂ³ ∖ Γ` (row 8), and the `S₃` monodromy (row 6) are all unaffected. Full write-up: [`paper/ERRATUM-v0.1.2.md`](paper/ERRATUM-v0.1.2.md). **This supersedes v0.1.0/v0.1.1 on this point only.**

## The claims table

Each row: claim → certificate/artifact → how to re-run. All scripts are pure SymPy and terminate with all asserts passing; the msolve certificates are re-run from their stored input files. **The "Origin" column records who first stated the claim publicly** — "ours" means we have found no earlier public source; everything else is credited. Verification status and priority are independent: a row marked *Mayner* or *Shaska* is still machine-checked here.

| # | Claim | Origin | Certificate / artifact | Re-run |
|---|-------|--------|------------------------|--------|
| 1 | F is Keller: det JF = −2 identically; matches the published form; degrees (7,6,4) | Alpöge (2026-07-19) | `scripts/core_verify.py` (PASS lines) | `python scripts/core_verify.py` |
| 2 | Rational triple collision F(1,−3/2,13/2) = F(−1,3/2,13/2) = F(0,0,−1/4) = (−1/4,0,0) | Alpöge (2026-07-19) | `scripts/core_verify.py` | same |
| 3 | Master equation (all weights k): det JG = C^k · [C·J(B,A) + k·A·J(B,C) + B·J(C,A)]; example bracket = 2 | **Shaska**, arXiv:2607.20210v2 Thm. 8.3 (2026-07-25); divisorial form v1 Thm. 6.1 (07-22) | `scripts/core_verify.py` | same |
| 4 | Critical-line restriction, Wronskian = 2; no-go lemma layer identities | no-go lemma **ours**; critical-line contraction in Shaska Prop. 5.1(1) | `scripts/core_verify.py` | same |
| 5 | Minimal cubic of the cover, trace identity (no u² term: fiber u-values sum to 0) | phenomenon in **Mayner** §4.2 (coord. x) and **Shaska** Rem. 5.4 (coord. s); u-coordinate version ours | `scripts/cover_verify.py` | `python scripts/cover_verify.py` |
| 6 | disc = −4·Δ₁·Δ₂², Δ₁ irreducible ⇒ monodromy full S₃ (cover not Galois) | **MathOverflow 513387** and **Lou** (both 2026-07-20); also Mayner §4.4, Shaska Thm. 4.4(2) | `scripts/cover_verify.py` | same |
| 7 | s ∈ Q(u,p,q) ⇒ F is generically exactly 3:1 | **ulam.ai** Thm. 4.2 / **MO 513387** (2026-07-20) | `scripts/cover_verify.py` | same |
| 8 | Exact image: F misses precisely the punctured curve (4/(27t²), 4/(3t), t), t ≠ 0 | **ulam.ai** Thm. 4.2 (2026-07-20); also Mayner §4.3, Shaska Prop. 5.1 | `scripts/cover_verify.py` (+ preprint §5) | same |
| 9 | Ψ_F is a well-defined unital endomorphism of W₃: (A) [D_j,F_i] = δ_ij, (B) [D_i,D_j] = 0 (all 9 + 9 identities) | **Mayner** (2026-07-20/21) | `scripts/weyl_verify.py`; expanded operators in `scripts/weyl_endomorphism.txt` | `python scripts/weyl_verify.py` |
| 10 | Cotangent lift Φ(q,p) = (F(q), (JF)^{-T} p) is polynomial, MᵀΩM = Ω exactly, det M = 1 | **Mayner**, `REPORT.md` §8 (2026-07-21) | `scripts/dixmier_symplectic_verify.py` | `python scripts/dixmier_symplectic_verify.py` |
| 10b | Component degrees of Φ are (7,6,4,9,10,12) | ours | `scripts/dixmier_symplectic_verify.py` | same |
| 11 | Φ has a rational triple collision in C⁶ (generically 3:1); Φ* is therefore an injective non-surjective Poisson endomorphism — a PC_n witness | non-injectivity of Φ is **Mayner's**; PC_n false for n > 2 follows formally from Mayner's ¬DC_3 via Adjamagbo–van den Essen and is already asserted in secondary sources; the **explicit identification, the momenta, and gr Ψ_F = Φ*** are ours | `scripts/dixmier_symplectic_verify.py` | same |
| 12 | Moment-map preservation: ν∘Φ = μ with μ = xp₁ − yp₂ − 2zp₃ (Hamiltonian C*-equivariance) | **ours** — no occurrence of "moment map" found in the 2026-07/08 literature on this example | `scripts/dixmier_symplectic_verify.py` | same |
| 13 | Degree minimality in the equivariant class: no Keller lift of degree ≤ 6 in the s-in-C sector; eight unit-ideal certificates over Q | **ours** — cf. Shaska Thm. 10.10 (weaker: A, B degree one in the invariants; general case explicitly open) and Mayner §7 (different ansatz, covering degree) | `certificates/ms_*_c0.ms` → `certificates/out_*_q.txt` (each basis = `[1]`) | `msolve -g 2 -f certificates/ms_I-A2c-g1_c0.ms -o out.txt` etc. (8 files) |
| 14 | Same eight certificates reproduced mod 32003 | ours | `certificates/ms_*_c32003.ms` → `certificates/out_*_p.txt` (each basis = `[1]`) | same, on the `_c32003` inputs |
| 15 | Positive control: the degree-7 example satisfies the identical normalized degree-7 system (pipeline provably contains the counterexample) | ours | `scripts/min_verify.py` part `d7control` (exact scaled substitution, asserted); computational record in `certificates/D7CONTROL-NEGATIVE-RESULT.md` (the msolve reduced-basis run on `certificates/ms_D7control_c32003.ms` did not terminate in 600 s — expected for a nonempty variety) | `python scripts/min_verify.py d7control` |

The eight emptiness certificates are the six Branch-I systems `I-A2c-g1`, `I-A2c-g2`, `I-A2L-g1`, `I-A2L-g2`, `I-B2-g1`, `I-B2-g2` and the two full-generality Branch-II systems `II-f0`, `II-f1` (18 and 19 unknowns respectively). Naming: `*_c0` = characteristic 0 input, `*_c32003` = mod 32003 input; `out_*_q.txt` = char-0 output, `out_*_p.txt` = mod-32003 output. A stored output whose reduced Gröbner basis is `[1]` is a Nullstellensatz certificate that the corresponding system is empty.

## Quickstart

```sh
python3 -m venv venv
venv/bin/pip install sympy

venv/bin/python scripts/core_verify.py                 # map, det, collisions, master equation, no-go identities
venv/bin/python scripts/cover_verify.py                # cubic, trace, discriminant, S3, 3:1, image locus
venv/bin/python scripts/weyl_verify.py                 # Weyl endomorphism: CCR (A) and (B), writes weyl_endomorphism.txt
venv/bin/python scripts/dixmier_symplectic_verify.py   # symplectomorphism, C^6 collision, moment map
venv/bin/python scripts/min_verify.py ident            # anchor lemma, layer identities, image certificate at (7/3, 4/27)
venv/bin/python scripts/min_verify.py d7control        # degree-7 positive control (exact scaled substitution)
venv/bin/python scripts/min_verify.py kdet             # det JF = -bracket_k upstairs, k = 1,2,3
venv/bin/python scripts/min_verify.py axis             # axis-target uniqueness certificate
venv/bin/python scripts/min_verify.py I                # SymPy GB reproduction, six Branch-I leaves, mod 32003
venv/bin/python scripts/min_verify.py II               # SymPy GB reproduction, two Branch-II leaves, mod 32003 (may TIMEOUT; see below)

# msolve (https://github.com/algebraic-solving/msolve), v0.10.1 used here:
brew install msolve          # macOS; or build from source
for f in certificates/ms_I-*_c0.ms certificates/ms_II-*_c0.ms;         do msolve -g 2 -f "$f" -o "${f%.ms}.out"; done   # 8 unit ideals over Q
for f in certificates/ms_I-*_c32003.ms certificates/ms_II-*_c32003.ms; do msolve -g 2 -f "$f" -o "${f%.ms}.out"; done   # mod-32003 reproductions
```

Every Python script must end with its `PASS` lines and no assertion failures — with one documented exception: `min_verify.py II` re-derives the two largest systems in SymPy under a 150 s per-leaf alarm, and on many machines prints `[II-f0] TIMEOUT after 150s` / `[II-f1] TIMEOUT after 150s` instead of a result. A timeout is **inconclusive, not a failure**: the proof of Branch-II emptiness is the stored msolve certificates (`ms_II-*` → reduced basis `[1]`), which the loop below replays; the SymPy run is a convenience cross-check. To give SymPy longer over ℚ, `venv/bin/python scripts/min_verify.py QQ II-f0 II-f1` uses a 240 s alarm. Every `ms_I-*`/`ms_II-*` msolve run must output the reduced basis `[1]`, matching the stored `out_*_q.txt` (char 0) and `out_*_p.txt` (mod 32003). Expected runtimes: the six Branch-I systems finish in well under a second each; the two `ms_II-*_c0.ms` char-0 runs take on the order of **5 minutes each** — do not interrupt them. Do not loop `ms_D7control_c32003.ms` in: that reduced-basis run does not terminate in reasonable time (see `certificates/D7CONTROL-NEGATIVE-RESULT.md`); the asserted positive control is `scripts/min_verify.py d7control`.

---

# Part B — certified quantum code distances

**Replayable minimum-distance certificates for stabilizer codes, with no solver and no proof assistant in the trusted base: the bivariate-bicycle family, and the exact distance of [[288,12,18]].** Paper: [`paper/preprint-qec-distances.pdf`](paper/preprint-qec-distances.pdf).

This is a **verification contribution.** The exact distance values are, with one exception, already known and are credited below; what did not exist is a standalone artifact anyone can replay without a SAT solver and without a proof assistant.

> **Update (2026-08-06).** [[288,12,18]] is upgraded from the lower bound `d_X ≥ 14` to the **exact value `d = 18`**, certified end to end by a profile-normalisation (`prof`) encoding plus two on-paper lemmas — Lemma P (all X-logicals even; Okada–Kasai) and Lemma S (the encoding's completeness; a standard lex-leader symmetry break) — and the shipped duality certificate. This **confirms** IBM's uncertified ILP value; it does **not** correct it. A **lower bound for [[360,12,≤24]]** is added (`16 ≤ d ≤ 24`: the lower end certified here, the upper end cited from Bravyi et al.). *(Correction, 2026-11-17: this said "a first lower bound of any kind"; others have since reported d = 24 for this code, see "[[360,12,≤24]], stated correctly" below.)* *(Correction, 2026-11-25: nor was it the first; two lower bounds were on record before it, see the same bullet.)* The `prof` certificates are checked by a fourth standard-library checker, [`qec-scripts/check_prof.py`](qec-scripts/check_prof.py). The encoding is characterized only relative to a lex-leader baseline over the same group; it is **not** benchmarked against automated symmetry-breaking tools (BreakID, satsuma), so no novelty-versus-tools claim is made. The one honest dependency: the weight-16 exclusion (the rung that reaches 18 rather than 16) is proved only in the `prof` encoding; an independent encoding corroborates the ladder to `d_X ≥ 12`.

## Lead with the audit

The corpus was re-checked by an auditing agent acting as an independent re-checker. Its report is [INDEPENDENT-VERIFICATION.md](INDEPENDENT-VERIFICATION.md). *(Correction, 2026-11-17: this said "a separate agent instance with no access to the generating pipeline"; the report states no access rule, and it records reading the pipeline's own outputs, which it did not take on trust.)*

| | |
|---|---|
| Certificate checks run | **47** |
| Passed / failed | **47 / 0** |
| LRAT bytes replayed | **5,459,315,046 (5.08 GiB)**, in **pure Python** — no compiled code in the trusted base |
| Peak resident set, worst case | **79 MB** (the 2.94 GB proof) |
| IBM BB parity-check matrices vs. arXiv:2308.07915 | **byte-identical, all five codes** |
| `manifest.json` SHA-256 entries re-hashed | **182 / 182 match** |
| Negative controls | **11 / 11 correctly rejected** |
| Brute-force cross-checks (codes small enough) | **6 / 6 agree** |

## Results

| code | n, k | certified | lower-bound proof | in this repo? |
|---|---|---|---|---|
| Steane [[7,1,3]] | 7, 1 | **d = 3** | 699 B each sector | yes |
| five-qubit [[5,1,3]] (non-CSS) | 5, 1 | **d = 3** | 1,514 B | yes |
| rotated surface d=3 / 5 / 7 | 9 / 25 / 49, 1 | **d = 3 / 5 / 7** | 518 B – 75 kB | yes |
| Golay [[23,1,7]] | 23, 1 | **d = 7** | 226 kB each | yes |
| IBM BB [[72,12,6]] | 72, 12 | **d = 6** | 1.5 / 1.9 MB | yes |
| IBM BB [[90,8,10]] | 90, 8 | **d = 10** | 128 / 151 MB | yes (gzipped) |
| IBM BB [[108,8,10]] | 108, 8 | **d = 10** | 72 / 82 MB | yes (gzipped) |
| **IBM gross [[144,12,12]]** | 144, 12 | **d = 12** | 124 MB symmetry-broken; **868 / 672 MB symmetry-FREE** | symmetry-broken yes; symmetry-free regenerable |
| **IBM BB [[288,12,18]]** | 288, 12 | **d = 18** (exact) | 358 MB (`prof` ladder: 48 MB + 310 MB) | K14 rung ships; K16-exact regenerable |
| IBM BB [[360,12,≤24]] | 360, 12 | **d ≥ 16** (`d ≤ 24` cited, not certified here) | 43 MB (`prof` K14) + 14.7 MB (K12) | yes (gzipped); replays `d_X ≥ 16` — no duality certificate ships for n = 360 |

Five proofs (79 MB–646 MB compressed) are too large for git — the four `check_lower` proofs and the 310 MB exact-weight-16 `prof` proof that supplies the top rung at n = 288. [`qec-certificates/REGENERATE.md`](qec-certificates/REGENERATE.md) gives the exact CaDiCaL command, expected byte count, and expected SHA-256 for each. Everything else ships, so a reader with nothing but CPython can replay a certified **d = 12 for the gross code**, **d_X ≥ 16 at n = 288** (`prof` K14, `check_prof.py`), and **d_X ≥ 16 at n = 360** (`prof` K14, `check_prof.py`) — the final step to the exact **d = 18** is one regenerated proof away. At n = 360 the passage from `d_X ≥ 16` to `d ≥ 16` rests on the ZX-duality lemma, verified for that code in exact F₂ arithmetic but — unlike n = 288 — not shipped as a standalone certificate.

## Credit — read this first

- **The codes and the distances are IBM's.** The bivariate-bicycle family, including the gross code, is Bravyi, Cross, Gambetta, Maslov, Rall and Yoder, *Nature* **627** (2024) 778 / arXiv:2308.07915. Their distances were computed there by the MIP method of Landahl, Anderson and Rice (arXiv:1108.5738). The gross-code value `d = 12` was confirmed exactly, at MIP gap 0, by Cruz-Benito, Cross, Kremer and Faro (IBM, arXiv:2606.02418, 1 Jun 2026). **We claim no distance value.**
- **`d_X = d_Z` for BB codes is Bravyi et al.'s lemma**, from their supplemental material. Only the explicit permutation, packaged as a ~15 ms checkable certificate, is ours.
- **Machine-checked quantum distance proofs are LEAN-QEC's** (arXiv:2605.16523). Their *paper* dispatches the gross code to `cvc5` outside the Lean kernel and calls kernel replay "the next concrete engineering target" — but **their repository has moved past their paper**: commit `c73827d` (2026-07-10) records a full [[144,12,12]] verification via `bv_decide` in about 30 minutes, including kernel replay. **We claim no priority for a machine-checked gross-code distance.** What differs, at that commit: their `BB144.lean` carries two `sorry`s (`BB144_X_ker_rank` L69, `BB144_Z_ker_rank` L72) that `BB144_dist_12` routes through; three lemmas use `native_decide`, which their own paper notes extends the trusted base with Lean's compiler; no LRAT artifact is committed for BB144; and their encoding is symmetry-broken only. Ours has no admitted lemmas, ships the artifacts, includes symmetry-**free** proofs, and needs no proof assistant. Their kernel-checked ladder should **not** be described as reaching n = 108 either: `BB108.lean` carries `sorry` at L120 and L132 with `--bv_decide` commented out. *(Noted 2026-11-17: the same repository has held `LeanQEC/Stabilizer/Examples/BB/BB288.lean` since 2026-06-04, two months before Part B. It states `18 ≤ d` for [[288,12,18]] as a Lean theorem resting on four rank lemmas left as `sorry` (stated without proof), three `native_decide` lemmas and two `bv_decide` lemmas, and the repository's README lists [[288,12,18]] as a later goal. Our sweep of 2026-08-04 inspected the tree at `c73827d`, which held the file, and did not name it.)*
- **[[288,12,18]], stated correctly.** Bravyi et al. assert `d = 18` **exactly**, by ILP, without shipping a checkable artifact — their Table 3 lists it with no "≤", unlike [[360,12,≤24]]. The value `d = 18` is theirs; **we claim no distance value, only a replayable determination of it.** We now certify `d = 18` end to end (upper: weight-18 witness; lower: the `prof` ladder + Lemma P + duality), **confirming** their value rather than correcting it. Chen, Jafari and Lai (arXiv:2606.12445) report `d ≥ 11` solver-asserted with no proof artifact and with every configuration timing out. Ours determines this distance with replayable artifacts and two lemmas proved on paper (Lemma P and Lemma S), with no admitted step; Lean-QEC's `BB288.lean` (above) states the lower bound in Lean with four rank lemmas left as `sorry`. *(Correction, 2026-11-17: this bullet said "only its first replayable determination" and "ours is the first machine-checkable determination of this distance on record".)* Honest caveat: the weight-16 exclusion is single-encoding (`prof` only), corroborated by an independent encoding to `d_X ≥ 12`.
- **The even-weight lemma and symmetry breaking are prior art.** Lemma P (odd `H_Z` column weights ⟹ all-even `Z`-kernel ⟹ `d_X` even) is **Okada–Kasai's** (arXiv:2607.14091, Sec. V-A); we use it, claim it nowhere. The `prof` symmetry break (Lemma S) is an instance of **lexicographic-leader** symmetry breaking — **Crawford–Ginsberg–Luks–Roy** (KR 1996), automated in **BreakID** (Devriendt et al., SAT 2016) and **satsuma** (Anders et al., SAT 2024). We measure `prof` only against a lex-leader over the same translation group, not against those tools (not installable here), so novelty-versus-tools stays open and unclaimed.
- **[[360,12,≤24]], stated correctly.** Bravyi et al. give only the upper bound `d ≤ 24` (Table 3, marked "≤"). We certify `d ≥ 16` by the same `prof` + Lemma P + duality method — the **only new distance information** in this update — and cite their `d ≤ 24`. *(Correction, 2026-11-25: through v0.17.0 this bullet said "no lower bound of any kind had been reported". At least two were on record. Chen, Jafari and Lai (arXiv:2606.12445) ran their solvers on this code too: all 46 configurations time out, with `d ≥ 11` the best lower bound reached, solver-asserted as for [[288,12,18]] above. And a theorem of Symons, Rajput and Browne (arXiv:2511.13560, November 2025) gives `d ≥ 6` for it as a 5-fold cover of [[72,12,6]], though their paper does not say so of this code. The certified `d ≥ 16` is above both.)* *(Later work, noted 2026-11-17, updated 2026-11-25: d = 24 has since been reported for this code by G. Lee's bicycle-race database (github.com/gideonlsx/bicycle-race, first release 2026-10-11), by Crocker (Zenodo 10.5281/zenodo.23405904, version 1.3 of 2026-10-15; first version 2026-10-13), by Daugherty, Ryan and Ward (Zenodo 10.5281/zenodo.23382175, 2026-10-14), by tropidist (B. Cheng, N. Guo and F. Pan; paper arXiv:2611.08247, 2026-11-05; the result file for this code is in the first commit of github.com/Fanerst/tropidist, dated 2026-10-07, and, by GitHub's event record, that repository was made public on 2026-11-05) and by QEDist 0.1 (J. Y. Lee, 2026-11-16; a completed search that QEDist's documents call an execution record, relying on the correctness of the recorded search implementation). Their matrices have not been compared with ours, with one exception noted on 2026-11-25: Crocker's record defines the same parity-check matrices as `check_prof.py` builds for this code, entry for entry. What Part B certifies stays d ≥ 16.)* *(Addition, 2026-11-25: the manuscript of Daugherty, Ryan and Ward states that the certificates they ship prove 19 ≤ d ≤ 24 for this code, a lower bound above the 16 that Part B certifies, and that their exact value 24 comes from an exhaustive enumeration and not from a shipped certificate. Their certificates were not replayed for this correction.)*
- **Also prior art, cited at point of use:** QDistRnd (JOSS 2022, upper bounds only, "no performance guarantee"); Stim's `search_for_undetectable_logical_errors` (documented verbatim as "THIS IS A HEURISTIC METHOD"); the Webster–Jacob–Higgott survey (arXiv:2603.22532); PBLean (arXiv:2602.08692); Heule's `drat-trim`/LRAT; Biere's CaDiCaL; Sinz's cardinality encoding; Tseitin's gate encoding.

The dated adversarial sweep behind these statements is [SWEEP-RECORD-QEC-2026-08-04.md](SWEEP-RECORD-QEC-2026-08-04.md). It broke two claims of an earlier draft; both were withdrawn.

## Quickstart (Part B)

No virtual environment, no packages, no compiled binary — the checkers import only the Python standard library.

```sh
# small, instant
python3 qec-scripts/check_witness.py  qec-certificates/steane/witness_X.json
python3 qec-scripts/check_lower.py    qec-certificates/steane/lower_X_K2.json
python3 qec-scripts/check_lower.py    qec-certificates/golay/lower_X_K6.json

# the gross code, d = 12, from artifacts in this repository
# check_lower.py descriptors name the UNCOMPRESSED .lrat, so decompress first;
# check_prof.py descriptors name the .lrat.gz, so never gunzip a *_prof_*.lrat.gz
gunzip qec-certificates/bb144/lower_*.lrat.gz
python3 qec-scripts/check_witness.py  qec-certificates/bb144/witness_X.json     # d_X <= 12
python3 qec-scripts/check_lower.py    qec-certificates/bb144/lower_X_K11_sym.json  # d_X >= 12
python3 qec-scripts/check_duality.py  qec-certificates/bb144/duality.json       # d_X = d_Z

# n = 288: the exact d = 18, via the profile-normalisation ladder
# (no gunzip step here: check_prof.py reads its LRAT gzipped)
python3 qec-scripts/check_prof.py     qec-certificates/bb288/bb288_prof_K14.json   # d_X >= 16 (with Lemma P)
python3 qec-scripts/check_witness.py  qec-certificates/bb288/witness_X.json        # d_X <= 18
python3 qec-scripts/check_duality.py  qec-certificates/bb288/duality.json          # d_X = d_Z
# the final rung d_X >= 18 (weight-16 exclusion) is the one proof too large for git;
# regenerate its 310 MB LRAT from the shipped CNF per qec-certificates/REGENERATE.md, then:
#   python3 qec-scripts/check_prof.py qec-certificates/bb288/bb288_prof_K16_exact.json

# n = 360: a lower bound (correction, 2026-11-25: not the first, two were on record before it, see above); what this artifact replays is d_X >= 16
python3 qec-scripts/check_prof.py     qec-certificates/bb360/bb360_prof_K14.json   # d_X >= 16 (with Lemma P)

# integrity: re-hash every audited artifact against the manifest
python3 qec-scripts/verify_manifest.py
```

Expected runtimes: the small checks are seconds; the bb144 `lower_X_K11_sym` replay is
~10–15 s in pure Python, `bb288_prof_K14` ~62 s, and `bb360_prof_K14` ~40 s. The
`prof` certificates are checked by `check_prof.py`, which rebuilds `H_X, H_Z` from each
code's polynomial spec, regenerates the CNF clause-for-clause, and replays the LRAT — so
it trusts neither the shipped matrices nor the shipped `.cnf`.

`verify_manifest.py` reports `172 match, 0 mismatch, 10 absent` on a fresh clone: the
ten "absent" are the six proofs that ship gzipped (decompress them and they match, since
the manifest hashes the *uncompressed* bytes) and the four that are too large for git.
After `gunzip qec-certificates/*/lower_*.lrat.gz` the count is 178 match, 4 absent. That
glob is deliberately restricted to the `check_lower` proofs: the three shipped
`*_prof_*.lrat.gz` are named in compressed form by their own descriptors, are not manifest
entries, and must stay gzipped.

Note that `qec-scripts/manifest.py` is the *pipeline's* manifest generator, not a verifier:
it expects a `certificates/` directory beside itself and it **overwrites** `manifest.json`.
It is included because it is part of the pipeline, and the pipeline is explicitly not trusted.

`check_lower.py` never reads the shipped `.cnf`: it regenerates the CNF from the raw parity-check matrices and replays the LRAT against its own clause list. Corrupting a shipped `.cnf` changes nothing, and the audit confirmed that by doing it.

## Known gaps in Part B

1. `bb288/duality.json` was generated **after** the audit closed — it passes `check_duality.py` and its permutation was independently re-verified, but it is outside the 47 audited checks and absent from `manifest.json`.
2. `manifest.json` covers the audited corpus including the large proofs this repository does not carry. The `prof` certificates (the `d = 18` ladder at n = 288 and the n = 360 bound) **postdate the audit and the manifest** — they are checked directly by `check_prof.py`, which regenerates every CNF from the polynomial spec, and each was replayed independently before release, but they are not among the 47 audited checks.
3. **The `d ≥ 18` rung at n = 288 is single-encoding.** The weight-16 exclusion (the step that reaches 18 rather than 16) is proved only in the `prof` encoding; an independent, differently structured encoding corroborates the ladder to `d_X ≥ 12`, and the retained symmetry-broken Sinz ladder audited earlier reaches `d_X ≥ 14`. The completeness of `prof` is the on-paper Lemma S (machine-checked hypotheses; conclusion tested against brute force on 31 small codes and against the known weight-18 logical at n = 288, but not by a second encoding at the decisive rung). The `prof` encoding is **not** benchmarked against automated symmetry-breaking tools, so no novelty-versus-tools claim is made.
4. The shipped `check_lower.py` was 488 lines through v0.17.0, and is 490 since the D4 fix of 2026-11-17 (§8 of the paper); the auditor read 419. The difference is an optional totalizer cardinality encoding that no `check_lower` certificate in this release selects. The whole audited corpus was re-run against the shipped 488-line checker before release — 20 witnesses, 5 duality certificates, 23 lower-bound certificates, **48 in all, every one accepted**, including a second pure-Python replay of the 2.94 GB proof.
5. `run_all.sh` expects a `tools-drat-trim/lrat-check` binary that is not vendored. The pure-Python path needs nothing but CPython and is what every number in the paper reports.

Three further defects the audit found are reported verbatim in §8 of the paper, including a latent soundness hole in a checker branch that no shipped certificate exercises; that hole (D4) was fixed on 2026-11-17. A paper about trusted bases that suppresses its own audit findings is not one.

---

# Part C — tournament packing numbers ν₃(9), ν₃(10)

**The first certified determination of ν₃(9) = 9 and ν₃(10) = 12**, where ν₃(n) is the minimum over all n-vertex tournaments of the maximum number of arc-disjoint transitive triples, confirming Yuster's conjectured formula ⌈n(n−1)/6 − n/3⌉ at n = 9, 10. Paper: [`tt3-paper/note.pdf`](tt3-paper/note.pdf).

- **Credit.** The quantity and the formula are R. Yuster's (2004), who verified n ≤ 8 (n ≤ 7 by direct argument, n = 8 by computer, uncertified); the matching upper-bound constructions are also **Yuster's (2004)** — the note's new content is the certified integral **lower bounds** over all isomorphism classes (191,536 at n = 9; 9,733,056 at n = 10), plus SAT optimality certificates on the minimizing tournaments. Kabiya–Yuster 2008 supplies the fractional strengthening and is credited at point of use.
- **Declared trust assumption:** `gentourng` (nauty) enumerates completely — cross-validated exhaustively for n ≤ 7 and count-validated against OEIS A000568 and exact Burnside numbers at n = 9, 10.
- **Replay:** exact commands, file inventory, and all 32 MD5 pins are in [`tt3-paper/note.md`](tt3-paper/note.md) §6 ("Artifacts"); certificates in `tt3-certificates/` (LRAT optimality proofs `min9_ge10.lrat`, `min10_ge13.lrat` replay against `tt3-scripts/` with stock Python), full sweep logs included. Expected runtimes: the n = 9 sweep verification is seconds; the full n = 10 sweep verification over all sixteen gzipped slices takes ~2–3 minutes.
- The adversarial review that preceded release re-verified the sweeps with independently written code (fresh enumeration, an independent exact solver on both minimizers, negative controls); the dated novelty sweep is [SWEEP-RECORD-TT3-2026-08-05.md](SWEEP-RECORD-TT3-2026-08-05.md).

# Part D — [[14,3,5]]: a certificate-backed automorphism exclusion

**If a [[14,3,5]] qubit stabilizer code exists, its monomial automorphism group has order 2^a·3^b·5^c** — no automorphism of order divisible by 7, 11, or 13 is possible. The existence question itself **remains open and is not claimed**: the [[14,3]] entry records lower bound 4, from a construction dated June 30, 2005, and upper bound 5 (codetables.de, retrieved 2026-08-05). Paper: [`qec1435-paper/note.pdf`](qec1435-paper/note.pdf).

- **Credit.** The open entry is recorded in M. Grassl's codetables.de; the automorphism question descends from Ball–Centelles–Huber 2020 (Research Problem 1). The **CSS case is settled by Koh et al., arXiv:2601.20927** (exhaustive CSS enumeration at n ≤ 14; their Table VI gives max CSS [[14,3]] distance 4) — that result is theirs, cited and not claimed; an earlier in-house CSS derivation is subsumed and appears only as a remark. Cross–Vandeth arXiv:2501.17447 covers general stabilizer enumeration at n ≤ 9.
- **What ships:** 43 certificate files (`qec1435-certificates/`, SHA-256-pinned in the paper), the generators and the independent checker (`qec1435-scripts/`, incl. `check1435.c` and `verify_1435.py`), and the classical code tables used (`qec1435-scripts/data/`). Every candidate of every nonzero symmetry class was distance-checked; an exact-rational Krawtchouk LP lemma closes the fixed-qubit branches (a second LP lemma belongs to the order-5 work in progress, outside the theorem). Scope, gaps, and unarchived intermediate runs are disclosed in the paper itself (§5, §7).
- **Replay:** commands in [`qec1435-paper/note.md`](qec1435-paper/note.md) §7; quick control: `python3 qec1435-scripts/verify_1435.py qec1435-scripts/data/ct_14_3_stab.txt` reproduces the d = 4 control verdict. Dated novelty sweep: [SWEEP-RECORD-1435-2026-08-05.md](SWEEP-RECORD-1435-2026-08-05.md).

---

# Part E: a 5 × 25 circular Florentine rectangle, F_c(25) ≥ 5 (v0.5.0)

Summarized in the introduction above ("Parts E and F"). Note: [`cfr-paper/note.pdf`](cfr-paper/note.pdf);
certificate and checker: `cfr-certificates/`; replay: `python3 cfr-certificates/verify_cfr525.py`. Dated sweep:
[SWEEP-RECORD-CFR-2026-08-06.md](SWEEP-RECORD-CFR-2026-08-06.md).

# Part F: an exact zero-energy MPS eigenstate of an East-type spin-½ chain (v0.6.0)

Summarized in the introduction above ("Parts E and F"). Note: [`mps-paper/note.pdf`](mps-paper/note.pdf);
certificates and checker: `mps-certificates/`. Dated sweep: [SWEEP-RECORD-MPS-2026-08-06.md](SWEEP-RECORD-MPS-2026-08-06.md).

---

## Part G — the oriented Ramsey value k(3,4) = 21 (v0.7.0)

**A previously unknown value in Erdős Problem #112, determined and certified.** Let k(n,m) be the
least N such that every oriented graph on N vertices contains an independent set of size n or a
transitive tournament on m vertices. The published bounds for k(3,4) were 9 ≤ k(3,4) ≤ 25
(Ihringer–Rajendraprasad–Weinert 2021). *(Correction, 2026-11-17: the first arXiv version of
that paper, v1 of 2017, which the note did not read in August, states r(I₃,L₄) ≤ 24, with a proof
by an integer program, and remarks that the largest {I₃,L₄}-free Cayley graph has 20 vertices, so
k(3,4) ≥ 21; neither is in its later versions. The reviewers at erdosproblemaday.com pointed out
the remark on 2026-11-16.)* We determine **k(3,4) = r(I₃,L₄) = 21**: an explicit
20-vertex oriented graph containing neither pattern (`k34-certificates/witness_sat_3_4_20.json`,
checkable in milliseconds), together with an exhaustion of the 21-vertex case — a neighbourhood
decomposition into 346 SAT instances, every one refuted with an LRAT certificate replayed by an
independently written standard-library checker. From the same campaign, `29 ≤ k(6,3) ≤ 33` (the
lower bound new, by a vertex-transitive 28-vertex witness; upper bound IRW's). Paper:
[`k34-paper/note.pdf`](k34-paper/note.pdf).

- **Reproducible without trusting us.** `k34-scripts/gen_cnf.py` builds the base propositional
  encoding directly from the definitions (no symmetry breaking on the UNSAT path), so the encoding
  the proofs are checked against is re-derivable from the problem statement alone.
  `k34-scripts/lrat_check.py` is standard-library Python and replays any LRAT certificate against
  its CNF. The LRAT proofs of the N = 21 layer (~245 GB) are a regenerable cache: 336 of the 346
  were deleted after verification, and ten are stored;
  [`k34-certificates/CERTLOG.txt`](k34-certificates/CERTLOG.txt) records every
  certificate's verdict, checked-step count, and SHA-256. In August every proof was checked by
  `lrat_check.py`, our own checker, and no established LRAT checker was run. On 2026-11-17
  drat-trim's `lrat-check` accepted 30 of the 445 certificates (note, §7, item 1). On
  2026-11-18 the reviewers at erdosproblemaday.com completed an outside check from commit
  4794560: by their record all 445 formulas regenerate to the ledger's `cnf_sha256`, and
  cake_lpr, which the record describes as an LRAT checker with a soundness proof in the HOL4
  theorem prover, accepted a proof of each, made with their own build of CaDiCaL 3.0.1; 307 of
  those proofs equal the ledger's in SHA-256 and size (their record:
  <https://erdosproblemaday.com/day/112-kirtchakov-k34-certificates-checked-by-a-verified-checker>;
  note, §7, item 1). The check is theirs and was not repeated by us.
  *(Correction, 2026-11-17: through v0.17.0 this bullet said the proofs were deleted after
  verification, without the ten that are stored.)* *(Addition, 2026-11-25: the sentences on the
  outside check of 2026-11-18.)*
- **What regenerating the 346 case CNFs takes.** The case CNFs come from `make_structured.py`
  applied to the 72 block-class representatives (70 block files and two witness files), and the
  solver command lines are in four queue files. The representatives, the queue files and
  `k34-scripts/verify_chain.py` were added to this repository after release v0.17.0. Releases up
  to v0.17.0 and their Zenodo records do not contain them. From this repository a reader can
  regenerate every case CNF to its recorded `cnf_sha256`, run its recorded solver command, and
  check the proof. [`k34-certificates/REGENERATE.md`](k34-certificates/REGENERATE.md) gives the
  procedure, the record of what was tested, and the list of files that remain with the author.
- **Replay the witness now:** `python3 k34-scripts/verify_witness.py k34-certificates/witness_sat_3_4_20.json 3 4`.
- Every component was confirmed by an adversarial referee whose load-bearing checks used code
  written fresh for that pass; the decision log ships as `k34-paper/FIXLOG.md`. *(Correction,
  2026-11-17: this read "writing fresh code throughout"; the pass also re-ran one audit script of
  the pipeline; see the note, §4.2.)*

## Part H — certified sub-threshold logical error brackets (v0.8.0)

**Superseded by Part K (v0.11.0):** the two-sided bracket below is replaced by the exact rational value of the logical error probability for these configurations; see the Part K section.

**Exact uncorrectable-set counts and a two-sided rational bracket on the logical error
probability of the rotated surface code, re-verifiable in the standard library.** Mullan,
Weippert, and Brown (arXiv:2607.27153) name the deep sub-threshold regime as inaccessible to
direct Monte Carlo simulation and answer it with a sampler. We answer it with a *certificate*.
At the operating points below a `10^7`-shot Monte Carlo run does resolve `P_L` (at d = 5,
p = 10^-3 to about 12 percent either side); what the certificate adds there is exactness.
*(Added 2026-11-17: through v0.17.0 this section let the regime's description stand for these
points; see the note, §4.)*
For the distance-3 and distance-5 rotated surface codes under one round of circuit-level
depolarizing noise and a fixed lookup-table (coset-leader) decoder, we compute in exact
arithmetic the integer counts `A_w` of uncorrectable weight-`w` fault sets up to a truncation
weight `WMAX`, and convert them into a two-sided exact-rational bracket **`L ≤ P_L ≤ U`** on the
decoder's logical error probability for Stim's independent-mechanism detector error model, with
width equal to an exactly-computed Poisson-binomial tail `T = P(W ≥ WMAX+1)`. Paper:
[`wedge-paper/note.pdf`](wedge-paper/note.pdf).

- **Both verdicts, stated honestly.** Deep sub-threshold, at `p = 10^-3`, the bracket is far
  tighter than a `10^7`-shot Monte Carlo interval — about **18,500×** at `d = 3` and **626×** at
  `d = 5` (matching it by sampling would take ~`3.9×10^12` shots). The advantage is a
  deep-sub-threshold phenomenon that degrades as the expected number of firing mechanisms grows:
  at `p = 10^-2` the bracket still wins at `d = 3` (~2.3×) but **loses** at `d = 5` (~20×), because
  the weight-truncation tail is fat there — **not** because a threshold has been crossed (the
  logical rate still falls with distance, `P_L(d=5) < P_L(d=3)` at `p = 10^-2`).
- **Reproducible without trusting us.** The public unit is *certificate JSON + standard-library
  checker only.* `wedge-certificates/check_wedge.py` (d=3) and `check_wedge_d5.py` (d=5) rebuild
  the decoder, re-enumerate the fault sets, reproduce every count `A_w`, and recompute `L`, `T`,
  `U` in exact rational arithmetic from the certificate alone, failing loudly (`CHECK FAIL`, exit
  nonzero) on any mismatch. Both import only the Python standard library; no signals, subprocesses,
  network, or wall-clock. Verified on system `python3` 3.9.6.
- **Trust root, stated plainly.** Each checker certifies `L ≤ P_L ≤ U` *given* the `(det, obs, p)`
  mechanism list embedded in the certificate; it does not (and from the public artifact cannot)
  re-verify that this list equals Stim's DEM at the stated `p` — that binding lives in the private
  generator, which is **not** in this repository. The bracket bounds the independent-mechanism DEM,
  not the physical depolarizing circuit; "circuit-level" names the DEM's origin. Stim is a
  generator only and is not trusted.
- **Replay a bracket now:** `python3 wedge-certificates/check_wedge_d5.py
  wedge-certificates/certificate_d5_r1_p1over1000.json` (≈34 s → `CHECK PASS`, prints
  `2.6135024167e-05 ≤ P_L ≤ 2.6144956889e-05`). The d=3 checks are sub-second; the optional
  tighter `WMAX = 6` certificate (`certificate_d5_r1_p1over1000_w6.json`) also verifies but is
  heavy (order ten-plus minutes) — it is the edge of what a portable pure-Python checker reaches.
- **The wall (open frontier).** Exact re-verification at weight 7 (`C(77,7) = 2,404,808,340`
  subsets plus tens of millions of big-integer terms) exceeds a pure-Python checker — the next
  engine's target. The three-lens review (claims-vs-artifacts, replay with tamper controls,
  novelty/priority) found no MUST-level defect; the decision log ships as `wedge-paper/FIXLOG.md`
  and the dated sweep as [SWEEP-RECORD-WEDGE-2026-08-11.md](SWEEP-RECORD-WEDGE-2026-08-11.md).

## Part I — Kelmans' 1984 problem, verified through 22 vertices (v0.9.0)

**The first recorded computational verification of Kelmans' 1984 problem at any order.**
Let λ(G) be the maximum number of vertex-disjoint 3-vertex paths in G; counting vertices
gives λ(G) ≤ ⌊v(G)/3⌋. Kelmans asked in 1984 (Problem 1.10 of arXiv:0910.2766) whether
equality holds for every cubic 3-connected graph; at orders divisible by 3 this is the
Akiyama–Kano P₃-factor conjecture, and a positive answer would give Reed's domination
conjecture for cubic 3-connected graphs. The problem is open, and no computational
verification of it at any order appears in the record. We supply one: for **every**
3-connected cubic graph on at most 22 vertices — all **6,339,157** of them —
**λ(G) = ⌊v(G)/3⌋**, together with the applicable strong forms of Kelmans' equivalence
theorem ((z2),(z3),(z7),(z8) at orders 6, 12, 18; (t2) at 8, 14, 20; (f1),(f2) at 4, 10, 16
and (f1) at 22). Those equivalences are constructive, so a single failure at any of these
orders would have yielded an explicit cubic 3-connected graph of order divisible by 6 with
no Λ-factor. None was found. Paper: [`kelmans-paper/note.pdf`](kelmans-paper/note.pdf).

- **Reproducible without trusting us.** The public unit is *certificates + standard-library
  checkers only*. **53,356** Λ-factor certificates ship — all 43,580 through order 22 and
  9,776 at order 24 — each carrying only a `graph6` string, the vertex triples forming the
  paths, and the avoided vertices. Two checkers written separately from the searchers,
  [`kelmans-scripts/verify_cert.py`](kelmans-scripts/verify_cert.py) and
  [`kelmans-scripts/refcert.py`](kelmans-scripts/refcert.py), re-derive everything from the
  `graph6` string: own decoder, cubicity, 3-connectivity re-proved by exhaustive vertex-pair
  deletion, each triple a path, triples plus avoided vertices a partition with
  `|avoided| = n mod 3`. Both import only the Python standard library; verified on system
  CPython 3.9.6 and 3.14.2. **Every one of the 53,356 certificates passes both, 0 rejected.**
  The two are not independent of each other: they share their 3-connectivity routine, the same
  85-token routine under renaming (`kelmans-certificates/verdict-n22-24.md` §6.1).
  *(Correction, 2026-11-17: this bullet said they were "written independently of each other".)*
- **Replay the whole corpus now:** `python3 kelmans-scripts/verify_cert.py
  kelmans-certificates/certs_n*.txt` (about 35 s → `VERIFIED 53356 certificates`).
- **Two pipelines with disjoint function inventories.** Different connectivity tests (bitmask BFS vs.
  union–find), different search orders, different failure caches; they agree on every count
  at every order and report zero failures. *(Correction, 2026-11-17: this bullet was headed
  "Two pipelines, no shared code". That the two C searchers share no code was reasoned from
  their function inventories and never measured with a tool, and the searchers are not
  deposited; untested, not refuted.)* Generated counts match OEIS A002851 and
  Brinkmann–Goedgebeur–McKay; filtered counts match OEIS A204198 at every order and
  McKay–Royle at orders 10–20. Per-slice summaries for both pipelines ship in
  [`kelmans-certificates/summaries/`](kelmans-certificates/summaries/).
- **Both failure paths are exercised.** With the 3-connectivity filter disabled the sweep
  finds the unique sub-3-connected base-claim failure at orders 10–16 (`O???E?oBEAWOKGK_@o?W_`,
  λ = 4 < 5), and the strong-form paths fire at orders 10, 12, 14, 16 with a recorded
  per-type breakdown. Eight distinct classes of doctored certificate are each rejected by
  the gate that targets them: `refcert.py`, run with `--g6set` and `--check3c`, rejects all
  eight; `verify_cert.py` carries no membership gate, so it rejects seven and accepts the
  certificate written for a non-canonical relabelling of the graph. Two
  controls-on-the-controls confirm the diagnosis. See
  [`kelmans-certificates/controls/`](kelmans-certificates/controls/).
- **Stated at exactly the strength the recount supports.** Orders ≤ 20 carry the referee's
  signed verdict of 2026-08-06; order 22's independent recount completed 2026-08-11 (read
  7,319,447, kept 5,909,292, zero failures, all 5,904 certificates cross-checked with
  membership and 3-connectivity). **Order 24 is search-side complete only** — 98,101,019
  graphs, zero failures, counts matching the published enumeration — with **no independent
  recount**, and is reported at that strength and no higher, in the paper and in
  [`kelmans-certificates/verdict-n22-24.md`](kelmans-certificates/verdict-n22-24.md).
- **Not in this deposit:** the two searchers. A reader can re-check every positive answer
  they gave and reproduce the enumeration counts, but cannot re-run a sweep from this
  deposit alone; the paper says so in §4. Replay instructions, exact commands and SHA-256
  hashes: [`kelmans-certificates/REGENERATE.md`](kelmans-certificates/REGENERATE.md).
- The three-lens review (claims-vs-artifacts, replay with tamper controls,
  novelty/priority) produced five must-fix entries in the fix pass's log: two about the
  cited source (the smallest member of Kelmans' R_s family is cyclically 5-connected, not
  6-connected; the page range of the Kostochka–Stodolsky reference), two about this
  deposit's own records (the per-type breakdown of the order-12 negative control, and an
  n = 22 referee verdict that had been left an unsigned stub), and one about the tense of
  the deposit sentence. None of the five changed a theorem or a proposition; M-1 corrected the per-type
  breakdown of a negative control and added an order-16 line the draft had omitted. The decision log ships as
  [`kelmans-paper/FIXLOG.md`](kelmans-paper/FIXLOG.md) and the dated sweep as
  [SWEEP-RECORD-KELMANS-2026-08-11.md](SWEEP-RECORD-KELMANS-2026-08-11.md).

## Part J — the k(3,4) extremal graph is not unique (v0.10.0)

Part G left open (its Question 8.1) whether the 20-vertex extremal graph for k(3,4) = 21 is
unique up to isomorphism. **It is not.** At least **thirteen** pairwise non-isomorphic
{I₃,TT₄}-free oriented graphs on 20 vertices exist, and every one of the thirteen is *rigid* — trivial
automorphism group. A vertex-transitive extremal graph exists as well, the circulant
Cay(ℤ₂₀,{2,4,5,7,11,14}), which appears in the working report of Erdős Problem a Day on problem 112
(dated 2026-08-12) and in Muhamadiev Faridun's repository (22 September 2026), and which the
reviewers at erdosproblemaday.com pointed out to us; it is isomorphic
to none of the thirteen, so at least fourteen extremal graphs exist (note, §6). *(Correction,
2026-11-17: through v0.17.0 this paragraph said "every one of them is rigid", which read as a
statement about all extremal graphs.)* Each of the thirteen is verified free of both patterns by an exhaustive test
(`k34add-scripts/verify_witnesses.py`) over all C(20,3) = 1140 triples, none independent, and all
C(20,4) = 4845 quadruples, none transitive. That tester is not code-independent of the private
structure-mining dig; the rigidity and non-isomorphism verdicts around it rest on a
Weisfeiler–Leman refinement and canonical form that are.

The note also proves that the Paley tournament QR₇ inside these graphs is **forced, not designed**:
a vertex's non-neighbourhood induces a tournament with no transitive quadruple, such tournaments
have at most 7 vertices, and on 7 vertices there is exactly one — so any vertex with seven
non-neighbours necessarily carries a QR₇ block (`k34add-scripts/verify_qr7_lemma.py`). A third
script shows that the largest {I₃,TT₄}-free tournament blow-up is QR₇[I₂] on 14 vertices, six
short of the extremal order 20, so a tournament blow-up gives only k(3,4) ≥ 15
(`k34add-scripts/blowup_bound.py`). *(Correction, 2026-11-17: through v0.17.0 this sentence said
"the algebraic route yields only k(3,4) ≥ 15" and concluded that the extremal family is
substantially non-algebraic; that conclusion is withdrawn.)*

Paper: [`k34add-paper/note.pdf`](k34add-paper/note.pdf). Witnesses and verifiers:
`k34add-certificates/`, `k34add-scripts/`.

## Part K — the exact logical error probability (v0.11.0)

**The Part H bracket, collapsed to a single exact rational — and the weight-7 wall broken at
d≤5.** Part H (v0.8.0, DOI [10.5281/zenodo.21895825](https://doi.org/10.5281/zenodo.21895825))
certified two-sided rational brackets `L ≤ P_L ≤ U` on the logical error probability of the
d=3 and d=5 rotated surface codes (one round, circuit-level depolarizing noise, lookup-table
coset-leader decoder) and named its own frontier: exact re-verification at weight 7 exceeds a
pure-Python checker, because it enumerates `C(77,7) = 2,404,808,340` fault sets. This part
removes both the truncation and the wall: a syndrome-space character sum (a MacWilliams-type
Walsh–Hadamard argument, Theorems 2.1–2.2 of the note) computes **every** uncorrectable count
`A_w` in one `O(2^n n)` pass — delivering the previously unreachable **`A_7 = 832,441,445`**
and the full spectrum through `A_77 = 1` — and its probability-weighted variant computes the
**exact** dyadic-rational `P_L`, eliminating the bracket. At all four published operating
points the exact value lies strictly inside the Part H bracket (positions 0.36–0.52 of the
width), inside the tighter optional WMAX=6 bracket at d=5, p=1/1000, and inside both 10^7-shot
MC confidence intervals. Paper: [`wedge2-paper/note.pdf`](wedge2-paper/note.pdf).

- **Supersedes our own Part H core result, and nothing external.** The brackets survive inside
  the new certificates in one role: as published independent enclosures the exact values are
  verified to satisfy. The DEMs, decoder, hashes, and trust architecture are Part H's,
  byte-identical.
- **Reproducible without trusting us.** The public unit is *certificates + standard-library
  checker only*: [`wedge2-certificates/check_wedge2.py`](wedge2-certificates/check_wedge2.py)
  rebuilds the full BFS decoder, verifies syndrome-space spanning, runs the Walsh–Hadamard
  transforms on `array('q')` buffers, and re-derives the full `A_w` and `N_w` spectra, the
  circuit-level distance, two closed-form invariants (`sum A_w = 2^{m-1}`,
  `sum N_w = 2^{m-n-1}`), the exact `P_L` numerator/denominator, and the Part H bracket
  containment. Imports only `hashlib, json, sys, array, fractions`; no signals, subprocesses,
  network, or wall-clock. **All four certificates: `CHECK PASS`.**
- **Replay now:** `python3 wedge2-certificates/check_wedge2.py
  wedge2-certificates/certificate_d3_r1_p1over1000_exact.json` (0.15 s → `CHECK PASS`); the
  d=5 certificates verify in ≈129 s each within 0.85 GB. Identity self-test:
  `python3 wedge2-scripts/identity_selftest.py` (both theorems vs. exact brute force on random
  small DEMs). Tamper battery: `python3 wedge2-scripts/tamper_demo_w2.py
  wedge2-certificates/check_wedge2.py wedge2-certificates/certificate_d3_r1_p1over1000_exact.json`
  (8/8 corruption classes rejected).
- **Verification battery behind the release:** at d=3, three independent exact routes
  (character sum, CRT-reconstructed syndrome convolution, Gray-code full 2^23 enumeration)
  agree digit-for-digit at both operating points; at d=5 the character-sum values were checked
  against the independent convolution route modulo 24 distinct 25-bit primes (~600 bits of
  agreement) and the spectrum against every Part H certified count plus both invariants.
  Log: [`wedge2-paper/FIXLOG.md`](wedge2-paper/FIXLOG.md).
- **The honest trade, stated in §6 of the note:** the `C(m,w)` enumeration wall is exchanged
  for a `2^n` syndrome-space wall. One-round d=7 has n≈48 detectors (`2^48` syndromes), so d=7
  remains out of reach on a laptop by this method; the obstruction (the global
  minimum-cardinality decoder blocks localisation) is named precisely, and the note's
  questions ask for the structure that would break it.
- **Trust root unchanged:** the mechanism list (hash-pinned, identical to Part H) and its
  private binding to Stim's DEM; the certified `P_L` is the DEM's, not the physical
  circuit's. Dated sweep:
  [SWEEP-RECORD-WEDGE2-2026-08-12.md](SWEEP-RECORD-WEDGE2-2026-08-12.md).

## Part L — certified Newell demagnetization-tensor reference table (v0.12.0; erratum v0.12.1; correction and addendum v0.17.0)

**Two-sided rational enclosures of the Newell demagnetization-tensor entries, and a rigorous
map of where double-precision micromagnetics loses its digits.** OOMMF and other finite-difference
micromagnetic simulators build their demagnetizing field from Newell's demagnetization tensor of a
pair of uniformly magnetized rectangular cells (Newell–Williams–Dunlop, *J. Geophys. Res.* 98
(1993) 9551); some evaluate Newell's closed form, while MuMax3 computes the tensor by numerical
integration. It is
documented but uncertified that the closed-form evaluation loses all significant digits to
catastrophic cancellation once the cells are more than a few hundred cell widths apart
(Chernyshenko–Fangohr, arXiv:1403.1978: relative error `~10^-15 r^6`, no significant digits past
`~300` cells). We pin each entry with a certified interval `[N_lo, N_hi]` of dyadic rationals,
`N_lo ≤ N_true ≤ N_hi`, obtained by evaluating Newell's formulas in outward-rounded interval
arithmetic (77-digit working precision; `sqrt`, `atan`, `log` enclosed by rigorously-truncated
series), and measure the floating-point failure against it. Paper:
[`demag-paper/note.pdf`](demag-paper/note.pdf) (revised in v0.17.0, [doi:10.5281/zenodo.24123940](https://doi.org/10.5281/zenodo.24123940)).

- **The pathology, certified.** For the canonical cube on-axis `Nxx`, the naive double-precision
  analytic value falls by ~6 correct decimal digits per decade of separation — from **15.2** digits
  at one cell to **0.4** near `n = 300` (no correct significant figure, the documented breakdown)
  to **−8.9** at `n = 10^4`, where it returns `+1.2×10^-4` for a true value of `−1.6×10^-13`
  (wrong sign, nine orders of magnitude too large). The breakdown radius is **not** a universal
  300: across common geometries it ranges from `~100` cells (elongated cells, off-diagonal) to
  `~2000` (a thin film's out-of-plane `Nzz`); the certificate maps it for each of 50
  geometry/component pairs. A truncated asymptotic expansion is the mirror image, poor at short
  range and good at long, and the crossover is bracketed rigorously for each truncation. *(Through
  v0.16.0 this entry called the three-term form "OOMMF's asymptotic expansion". It is a three-term
  truncation taken from the demagderiv notebook; OOMMF's `demagcoef.cc` carries a fourth term and,
  since 2.0a2, chooses its switching radii from assumed error and speed models. See note §4 and CORRECTIONS.md.)*
- **Addendum (v0.17.0): a proven bound on the asymptotic truncation error.** For two identical
  axis-parallel cells with diagonal `D` and centre offset `r > D`, every tensor component and every
  odd truncation order `n ≥ 3`, the series truncated at order `n` has error at most
  `V D^(n−3) / (2π r^(n−2) (r² − D²))`, with a sharper shape-dependent form. This is the form of
  OOMMF's assumed error model with the cell diagonal in place of the longest edge and `1/(2π)` in
  place of `1/5`; the constant is attained in the limit of a thin needle, and the bound is loose for compact
  cells (about 105 times the true leading error for a cube at `n = 11`). Proof: note §8. Replay:
  `python3 demag-scripts/check_remainder_bound.py demag-certificates/demag_certificate_six_cells.json`
  tests both forms on all 1,162 certified entries with `r > D`. A second certificate,
  `demag_certificate_six_cells.json` (1,310 entries), adds the thin-film cells `(1,1,1/10)` and
  `(1,1.3,1/10)` and passes the unchanged checker; its other 862 entries are identical to the first.
- **Tighter than double precision everywhere.** At the worst point (`n = 10^4`) the enclosure is
  ~54 digits tight where double precision has none. Pre-registered kill condition (DEAD if
  enclosures cannot beat double precision anywhere in the regime): **not triggered — LIVE.**
- **Reproducible without trusting us.** The public unit is *certificate JSON + standard-library
  checker only.* [`demag-certificates/check_demag.py`](demag-certificates/check_demag.py)
  recomputes every enclosure by interval arithmetic and Newell evaluation that is not
  independent of the private engine (see note §5),
  verifies containment (`N_lo ≤ N_true ≤ N_hi`) with a width-sanity bound, recomputes each naive
  double (to a relative 1e-4; bit for bit with `--strict-naive`), recomputes every rigorous
  digit-loss bracket, and re-tests the tensor's own
  identities (trace encloses 0 at all 136 mutual points; each self-term's three diagonals sum to
  enclose 1). It imports only `sys, json, math, hashlib, fractions, collections`; no signals,
  subprocesses, network, or wall-clock. **All 862 entries: `CHECK PASS`.**
- **Replay now:** `python3 demag-certificates/check_demag.py
  demag-certificates/demag_certificate.json --sample 40` (seconds → `CHECK PASS` on a
  deterministic sample); the full 862-entry verification is `CHECK PASS` in ≈7.5 min. Independent
  anchor: `python3 demag-scripts/anchor_check.py` confirms that the 16 anchor rows taken from the
  31-row OOMMF/Maple 50-digit check table in `demagcoef.cc` agree with the recomputed enclosures
  to ≥49.6 digits; `python3 demag-scripts/tamper_demo.py`
  runs six corruption controls, all rejected.
- **Trust root, stated plainly.** The certificate bounds the value of the *analytic Newell tensor
  entry* the simulators compute; whether that entry is the right physical kernel for a given
  discretization is Newell's modelling choice, cited not claimed. The generator and the
  interval/Newell engine that built the certificate are **not** in this repository; the checker
  recomputes every enclosure, naive value and digit-loss bracket from the certificate alone
  (`demag-scripts/four_term_digits.py` recomputes the three-term truncation behind the stored
  asymptotic value) but shares 212 of its 558
  executable lines with them (counted on the v0.15.0 file; 568 since v0.16.0); the external anchor is 16 rows of OOMMF's Maple table, and the consistency
  identities cover all 862 entries. Build/verification
  log: [`demag-paper/FIXLOG.md`](demag-paper/FIXLOG.md); dated sweep:
  [SWEEP-RECORD-DEMAG-2026-08-12.md](SWEEP-RECORD-DEMAG-2026-08-12.md).

## Part M — certified ZEFOZ brackets for ¹⁶⁷Er³⁺:Y₂SiO₅ (v0.13.0)

**Existence, location, and curvature of the published ZEFOZ points, certified in exact rational
arithmetic — and a pre-registered kill condition that fired on the completeness question.** The
zero-first-order-Zeeman (ZEFOZ) points of ¹⁶⁷Er³⁺:Y₂SiO₅ — the magnetic fields at which a hyperfine
transition frequency is stationary — set the predicted coherence times of a leading solid-state
quantum-memory platform. The published atlas (Matsuura et al., *Phys. Rev. B* **113**, 085421 (2026);
arXiv:2412.10126) is produced by Newton iteration from finite grids, carries no error bounds on its
locations, frequencies, or curvatures, and its authors state that the number of points found depends
on the initial grid. We certify the points; we do not certify the list. Paper:
[`zefoz-paper/note.pdf`](zefoz-paper/note.pdf).

- **The twenty published nonzero-field points, certified.** For each of the twenty entries of v3
  Table 5 (ten per crystallographic site) the certificate proves, at an exactly specified dyadic
  rational field: eigenvalue brackets of width 2e-10 MHz (hence 4e-10 MHz on the transition), a
  gradient bound `|∇f| ≤ 3.2e-37` MHz/mT, two-sided brackets of width ≤ 2.1e-15 MHz/mT² on all three
  eigenvalues of the 3×3 frequency Hessian with certified signs, and — by a Krawczyk contraction with
  a rigorous third-derivative bound — **existence and local uniqueness of an exact stationary point
  within 2.9e-14 mT** (worst contraction ratio 0.096). The certified signatures settle the
  stationary-point types: **none of the twenty is a local minimum** of its transition frequency —
  thirteen are saddles, seven are local maxima.
- **Zero field, exactly.** A signed-permutation time-reversal identity (`M conj(H₀) Mᵀ = H₀`,
  `M conj(Z_k) Mᵀ = −Z_k`) holds exactly over Q[√7,√12,√15] for both sites, so the spectrum is even
  in **B** and all **120 transitions of both sites are stationary at B = 0** — the folklore statement
  upgraded to a machine-checked identity — with certified curvature brackets for the ten published
  zero-field pairs.
- **The completeness question is reported dead, by a pre-registered rule.** Kill condition K2 was
  registered in advance: if measured statistics project more than 200 laptop-hours to close the box
  `‖B‖∞ ≤ 100` mT, kill the claim. Six stratified branch-and-bound sample chunks give a **strict**
  lower bound above 7.9e5 laptop-hours per site — more than three orders of magnitude over budget.
  **K2 fired.** The obstruction is named and quantified rather than left as a gap: quasi-degenerate
  hyperfine doublets force the per-level spectral-gap machinery below its validity radius. The
  measured statistics ship as run logs in `zefoz-scripts/kill-logs/` and are **not** part of the
  certified surface.
- **Three errata in the reference, recorded with version history.** A load-bearing sign error in the
  printed site-1 quadrupole matrix (`Q₂₃ = +15.5` MHz) stood through arXiv v1 and v2 for eleven
  months and was corrected upstream in v3 — credited, not claimed; two v3 Table 5 frequencies are
  inconsistent with their own stationary points by 2.74 and 4.34 MHz (certified restatements given);
  and one printed field vector carries an inconsistent sign pairing. Any reader who rationalized v1
  or v2 as printed inherited a wrong Hamiltonian.
- **Reproducible without trusting us.** The public unit is *certificate JSON + standard-library
  checker only.* [`zefoz-certificates/zefoz_checker2.py`](zefoz-certificates/zefoz_checker2.py)
  re-derives every claim from the certificate alone as inequalities among exact rationals. It imports
  only `sys, json, math, fractions`; no floating point, no eigensolver, no signals, subprocesses,
  network, or wall-clock. 247 of its 541 executable lines are shared with the private
  certification engine; the interval arithmetic and the inertia count are not. Containment of
  all 352 eigenvalue brackets is separately confirmed by `zefoz-scripts/anchor_check.py`, which
  shares 14 of 100 lines with that engine. **23-object certificate: exit 0.**
- **Replay now:** `python3 zefoz-certificates/zefoz_checker2.py zefoz-certificates/certificate2.json`
  (1.9 MB certificate, ≈40 s → `CERTIFICATE VERIFIED`, exit 0; also passes on CPython 3.9.6); the re-verified pilot is
  `python3 zefoz-certificates/zefoz_checker_pilot.py zefoz-certificates/certificate_pilot.json`
  (≈47 s, exit 0). Independent anchor: `python3 zefoz-scripts/anchor_check.py` confirms containment
  against an independent 60-digit diagonalization; `python3 zefoz-scripts/tamper_demo.py` runs six
  corruption controls plus an untampered control, all correctly decided.
- **Trust root, stated plainly.** The certificate is unconditional about the mathematics of the
  exact effective spin Hamiltonian and **silent about the spectroscopy** — whether that Hamiltonian
  describes the physical crystal is a separate, experimental question, and the printed matrix
  entries are adopted exactly as published. The identification of certified points with rows of
  Table 5 is by proximity of the published rounded coordinates. The search engine and the
  interval-arithmetic generator are **not** in this repository. Build/verification log:
  [`zefoz-paper/FIXLOG.md`](zefoz-paper/FIXLOG.md); dated sweep:
  [SWEEP-RECORD-ZEFOZ-2026-08-12.md](SWEEP-RECORD-ZEFOZ-2026-08-12.md).

## Part N — circuit-level distances of the Kishony–Fowler colour-code circuit, d = 3 to 15 (v0.16.0)

**d_circ = 2, 4, 6, 7, 9, 11, 12 at d = 3, 5, 7, 9, 11, 13, 15, for d rounds and for one round,
which equals d − ⌊(d+3)/6⌋ at every point.** The circuit is the single-auxiliary colour-code
syndrome-extraction circuit of Kishony and Fowler (arXiv:2603.28852), built by their own companion
code (Classiq/classiq-library at commit a43d3bd4) with their default schedule and two-qubit
depolarising noise after every CNOT, as a Z-basis memory experiment. Every value is two-sided: an
explicit fault set, and an LRAT proof that no smaller set exists. A standard-library checker
re-derives the fault mechanisms from the hash-pinned circuit text without Stim, regenerates each
formula and replays each proof; at d = 15 drat-trim's `lrat-check` also accepted the refutation.
Paper: [`colorcode-dcirc-paper/note.pdf`](colorcode-dcirc-paper/note.pdf).

- **Credit.** The circuit, its schedule and the formula are Kishony and Fowler's; they state that
  the formula holds numerically up to d = 13. The extended code through which the lower bounds at
  d ≥ 11 go is Strikis, Browne and Beverland's (arXiv:2603.05481), and the projection check is the
  one Kornstein makes for bivariate-bicycle cycles (doi:10.5281/zenodo.23394575). The values at
  rounds = d for d = 3–9 and at one round for d = 5–11 reproduce qsim-lab's
  (github.com/dylanneve1/qsim-lab). Later results on the same CNOT schedule are Crocker's
  (doi:10.5281/zenodo.23633600) and Issa and Martonosi's (arXiv:2610.33347). What was and was not
  found elsewhere, with its as-of date and the sources read, is stated in
  [`colorcode-dcirc-certificates/README.md`](colorcode-dcirc-certificates/README.md) and
  [SWEEP-RECORD-COLORCODE-DCIRC-2026-10-20.md](SWEEP-RECORD-COLORCODE-DCIRC-2026-10-20.md).
- **Replay now:** from `colorcode-dcirc-certificates/`, `python3 run_all.py --fast` (about 10–15 s)
  or `python3 run_all.py` (everything shipped plus the tamper battery, about 1.5–2.5 minutes).
  Standard-library Python 3.9 or later.
- **Not in git:** five proofs larger than 50 MB, among them the refutations at d = 13 and d = 15.
  They are attached to the GitHub release v0.16.0, the two larger than 2 GiB in parts.
  [`colorcode-dcirc-certificates/REGENERATE.md`](colorcode-dcirc-certificates/REGENERATE.md) gives
  the joining commands, the SHA-256 of each file and the route to regenerate them. Without them,
  the shipped proofs cover every value up to d = 11.
- Build and verification log: [`colorcode-dcirc-paper/FIXLOG.md`](colorcode-dcirc-paper/FIXLOG.md)
  and `colorcode-dcirc-certificates/VERIFY.log`. Dated record:
  [`colorcode-dcirc-paper/PROVENANCE.md`](colorcode-dcirc-paper/PROVENANCE.md).

## Part O: an explicit oriented graph gives k(3,6) ≥ 73, Erdős Problem #112 (v0.19.0)

**k(3,6) = r(I₃, L₆) ≥ 73.** A Cayley digraph G72 on ℤ₂₄ × ℤ₃ with 25 generators has no three pairwise
non-adjacent vertices (a short proof by hand: the non-neighbour differences have sum-free ℤ₂₄
coordinates) and no transitive tournament on six vertices (checked on the whole graph by two
independently written standard-library programs; by vertex-transitivity it is a check of a
25-vertex subdigraph). The largest published lower bound found is 71 (T. S. Orden, Zenodo,
2026-11-20, doi:10.5281/zenodo.24390891). Paper: [`k36/note.pdf`](k36/note.pdf), with its Markdown
twin [`k36/note.md`](k36/note.md).

- **Credit.** The part also records two graphs for k(7,3) ≥ 39 and k(8,3) ≥ 47. Those bounds are
  Orden's, published first in the record above; the two graphs are his up to the explicit
  relabellings given in the note, which `k36/scripts/check_same_graphs.py` checks.
- **Replay now:** from `k36/`, the seven commands of section 4 of the note (standard-library
  Python 3.9 or later; Part G's checker is `k34-scripts/verify_witness.py` of this repository).
  The fast ones take under a second; Part G's brute-force checker takes a few minutes in all.
- **One machine.** Every check ran on one machine; a replay on a second machine has not been made.

## Part P: minimum distances of 5G NR LDPC codes of base graph 1, a check of arXiv:2607.04716 (v0.20.0)

**The [9984, 8448] code of 5G NR base graph 1 has minimum distance between 10 and 13, and three entries
of a published table are corrected.** Danilko, Mogilnykh and Tikhomolov (arXiv:2607.04716v1) bound the
minimum distances of the quasi-cyclic LDPC codes of 5G NR, base graph 1, set index 1, and give the range
8 to 14 for the high-rate [9984, 8448] code, which is the punctured 6-layer code with lifting size 384.
This part checks the entries for 4, 5 and 6 layers. In the paper's notation:
d(C'(E[4],48)) = 5 (printed 6), d(C(E[4],192)) = 10 (printed 8), d(C'(E[4],192)) = 9 (printed 7 to 8),
d(C(E[4],384)) = 11 and d(C'(E[4],384)) = 10 (printed 8 to 14 and 7 to 14), d(C(E[5],384)) = 11,
d(C(E[6],384)) = 13, and 10 <= d(C'(E[6],384)) <= 13 for the [9984, 8448] code. The exact value for that
code is open. Rows q = 3 and q = 6 of the paper's Table 2 are the spectra of the 6-layer code, and the 240
words of weight 5 of the punctured code at q = 24 have ten block supports, not four. Every number of
codewords in the paper's Table 3 is reproduced. Paper: [`nr-ldpc-paper/note.pdf`](nr-ldpc-paper/note.pdf).

- **Credit.** The problem, the methods, the notation and the tables are Danilko, Mogilnykh and
  Tikhomolov's; the lower bound 10 for the [9984, 8448] code is their inequality (7) applied to the value
  for the punctured 4-layer code. The codes are those of 3GPP TS 38.212. No priority and no method is
  claimed. What was searched and read, with dates, is in
  [SWEEP-RECORD-NR-LDPC-2026-11-17.md](SWEEP-RECORD-NR-LDPC-2026-11-17.md); the dated record, with the
  private notice given to the paper's submitting author before release, is in
  [`nr-ldpc-paper/PROVENANCE.md`](nr-ldpc-paper/PROVENANCE.md).
- **Kinds of evidence.** Every upper bound is an explicit codeword, checked from the code's definition
  in under a second. Every lower bound is an exhaustive search that a reader can repeat; it is not a
  proof object. Each search was made by two programs that share no code. The step from 4 to 5 and 6
  layers is a short written argument.
- **Replay now:** build the table file once (it is the standard's text and is not stored here; a script
  builds it from the ETSI text or from a public transcription and every checker tests its SHA-256), then
  from `nr-ldpc-certificates/`: `sh check_all.sh bg1_ls1_rows0-5.txt` (about one minute), or
  `python3 check_all.py bg1_ls1_rows0-5.txt` on any system. Standard-library Python 3.10 or later.
  The searches that take minutes to hours are not repeated by that script; their logs are stored, and
  [`nr-ldpc-certificates/README.md`](nr-ldpc-certificates/README.md) gives the commands and the recorded times.
- Decision log: [`nr-ldpc-paper/FIXLOG.md`](nr-ldpc-paper/FIXLOG.md).

## Part Q: HQC v5.1, the tie rule of its inner decoder, and certified bounds in Model 2 on the probability that more than t1 inner blocks fail, from below for fixed messages and from above for every message (v0.21.0; corrected in v0.21.1; revised in v0.23.0)

**Inside the HQC specification's own Model 2 and for its decoder pseudocode, the probability that more than t1
inner blocks fail is above the Table 8 value for two fixed messages of HQC-1 and two of HQC-5, and below 2^-192 for
every message of HQC-3.** The HQC specification, Version 5.1 (2026/11/09), derives its decryption failure rate (Section
6.1, Tables 8 and 16) for a uniformly random message, while the delta-correctness of its Definition 6.2.1, used by
Theorem 6.4, takes the maximum over messages; Section 6.2.2 joins the two by stating that the failure condition,
which it writes as a condition on the weight of the error, does not depend on the message. With the decoder that
the specification states, which breaks ties in the inner code by the smallest index, a block whose byte has low 7
bits a loses an exact two-way tie with probability a/127 in the specification's error models, so the failure of an
inner block, and the event that Section 6.1 bounds, depend on the message. From below, for one message per
parameter set (the largest of nine computed, from a search of a stated family), the certified lower bounds are 2^-126.27 for HQC-1 (message
`fbfe6674f976fbff706f7c68fdfff7fc`) and 2^-254.99 for HQC-5, above the Table 8 values 2^-127 and 2^-256, and
2^-193.40 for HQC-3, below 2^-192. From above, for every message: at most 2^-122.22 for HQC-1, at most 2^-247.99
for HQC-5, and below 2^-192 for HQC-3 (at most 2^-192.24). The bounds concern the event that Equation (9) of the
specification counts (more than t1 wrong inner blocks); the upper bounds do not depend on the message, so inside
Model 2, and under a supposition on RS.Decode taken from the specification and not checked, they also bound the
delta of Definition 6.2.1. No lower bound on decryption failure itself is given, the
note does not show that delta exceeds a Table 8 value, and no attack is claimed. The certificates of v0.21.1, for
two other messages (2^-126.39 for HQC-1 and 2^-255.55 for HQC-5), remain valid. Paper:
[`hqc-dfr-paper/note.pdf`](hqc-dfr-paper/note.pdf) (revised in v0.23.0, [doi:10.5281/zenodo.25228847](https://doi.org/10.5281/zenodo.25228847)).

- **Credit.** The scheme, its decoder, the tie-breaking lemma (Lemma 6.2) and the tables are the HQC team's; the
  specification credits Model 2 and Equation (9) to its references. The general point that a failure rate gives
  delta-correctness when decryption failure does not depend on the message is due to Drucker, Gueron, Kostic and
  Persichetti (2021). The HQC decoder audit of pq-verify (N. C. Maino, October 2026) had run the HQC team's
  reference decoder on tied blocks before this note, and its source states in general form a fact of section
  3 (section 7 of the note); section 8.5 of the note says what it covers. The tests of the team's code in v0.23.0
  compare its outputs with a model of the specification, the way of testing of pq-verify, and their results on the
  team's AVX2 decoder reproduce one of the two defects that N. C. Maino and T. Ahmadieh report and are consistent
  with the other. No priority and no method is claimed. What
  was searched and read, with dates, is in
  [SWEEP-RECORD-HQC-DFR-2026-11-17.md](SWEEP-RECORD-HQC-DFR-2026-11-17.md); the dated record, with the private
  notices given to the HQC team before release, is in [`hqc-dfr-paper/PROVENANCE.md`](hqc-dfr-paper/PROVENANCE.md).
- **Kinds of evidence.** The lower bounds are certificates: a standard-library verifier recomputes every number
  of the bound in integer arithmetic, with every rounding in the direction that lowers L, and decides the
  comparison with Table 8 as a comparison of integers. The upper bounds are certified the same way, by
  recomputation: the bracket programs, loading the same verifier unchanged, recompute each recorded bound in
  integer arithmetic, with every rounding in the direction that keeps it a bound; for each parameter set the same
  programs recomputed them on GitHub-hosted runners (8 to 94 minutes each), a replay and not an independent
  implementation. `check_all.py` checks the records' hashes, published values and order without recomputing them. The facts about the
  decoder are exact and are checked again by a second, separately written program, which also checks the tie rule
  at every offset at multiplicity 3 and the parameters of HQC-1 and HQC-5 against values the specification
  derives from them; those of HQC-3, by a third program (`hqc-bracket/hqc3_params_check.py`, step 8 of
  `check_all.py`), against the specification's rule for n and the values of its Table 15. The
  runs on the HQC team's code are tests on chosen inputs, not proofs. The step in the specification's text is an
  argument, stated in the note with its citations. `check_all.py` has run on macOS (CPython 3.9, 3.14 and 3.15)
  and, from a clean copy, on a GitHub-hosted Linux runner (CPython 3.9, 3.12, 3.14 and 3.15); the bracket
  programs, which load the verifier, also ran on GitHub-hosted Linux runners (CPython 3.12.16).
- **Replay now:** from `hqc-dfr-certificates/`, `python3 -I check_all.py` (138 to 155 s in the
  recorded replay; standard-library Python 3.9 or later), or `sh check_all.sh`: the five certificates, the
  separate check, the hashed files and records of the bracket and of the runs on the team's code, and the
  parameters of HQC-3, in nine steps. The bracket checks, the tamper battery and the rebuild take longer, and the
  runs on the HQC team's code need its sources, GCC 13 and Linux on x86_64;
  [`hqc-dfr-certificates/README.md`](hqc-dfr-certificates/README.md) gives the commands and the recorded times.
- **v0.23.0 (revision).** New: section 5 of the note, with the upper bound for every message, inside Model 2 and for the
  decoder of Section 3.5 (Theorem 2), and the bound on delta that follows, under a supposition on RS.Decode taken from the specification; three messages found by a search of stated families, with their
  certificates; the runs of 3 and 4 December 2026 on release v5.1.0 of the HQC team's code; the paragraph on
  hybrids. The predictions for every quantity of the bracket were fixed by SHA-256 before any bracket program
  existed; three missed, all for HQC-3
  ([`hqc-bracket/RESULTS-bracket.md`](hqc-dfr-certificates/hqc-bracket/RESULTS-bracket.md)). The sentences of
  v0.21.1 that said the team's code had not been compiled or run, true when v0.21.1 was released, are replaced.
  The verifier, the two certificates of v0.21.1 and their numbers are unchanged. Claude Mythos 5.2 (Anthropic)
  reviewed the candidate of this revision three times: twice on 5 December 2026 (00:43 to 00:56 UTC and 05:07 to
  05:20 UTC) and once on 8 December 2026 (22:20 to 22:32 UTC), the third time with the release notes, the commit
  message, the release script and the two texts that give notice of the results (to the HQC team, and a comment for
  public posting). Each time it read the files and ran nothing, and nothing it found moves a published number. A
  separate check by Claude tested each finding against the files, or by experiment on copies, before any change: of
  the 28 findings and doubts of the first review, 22 were confirmed, two confirmed in part, three answered and one
  refuted; of the 16 of the second, 13 were confirmed (one of them wider than stated) and the three doubts refuted;
  of the 23 of the third, the 16 findings were confirmed and, of the seven doubts, three were taken, one confirmed,
  two refuted and one left unchanged. After the second review `check_all.py` passed from a clean copy on a
  GitHub-hosted Linux runner (5 December 2026, 05:33 to 05:47 UTC). On 8 December 2026 (09:57 to 11:21 UTC) a
  session of Claude Fable 5.2 (Anthropic) that had made none of the changes gated the fourth candidate: it ran
  `check_all.py` under three interpreters and through `check_all.sh`, the tamper battery, the longer runs and every
  earlier test case of the checker, and compared the texts with the shipped files. Of the five defects it reported,
  all in texts, a separate check confirmed four, which were fixed, and refuted one. A second such session then
  gated the fifth candidate and the staged release (11:43 to 11:57 UTC), with three trial runs of the release
  script on copies; it found no defect in the candidate and one in the release script, which was fixed, and it
  checked the two texts of notice against the note (nine findings, fixed or answered; its second pass found none).
  The changes that followed the third review were made by a session of Claude Fable 5.2 (Anthropic) and are the
  sixth candidate. A fresh agent of Claude Fable 5.2 that had made none of the changes, started and briefed by that
  session, then checked the sixth candidate, the staged release and the two texts of notice (8 December 2026, 23:35
  UTC, to 9 December 2026, 00:24 UTC), with `check_all.py` from a clean copy and runs of the release script on
  copies: no defect in the candidate or in the texts of notice, and two in a working description of the staged
  release, which were corrected. The HQC team was given private notice of the results on 9 December 2026 (01:31
  UTC), with the sixth candidate attached. The notice had first been planned for 10 December 2026; the one date
  that names its day, in the comment, was changed to match before the send, and a fresh agent that had not made
  the change found it to be the only difference from the checked texts. The date of the notice in the note, its
  row in the provenance table and this record were entered afterwards and are outside those checks; they change
  no file of `hqc-dfr-certificates/`. Every review was made by Claude. Details: the changes section of the note,
  section 11 of [`hqc-dfr-certificates/README.md`](hqc-dfr-certificates/README.md), and H-55 to H-71 of the
  decision log.
- **v0.21.1 (correction).** A review of the released files by Claude Mythos 5.2 (Anthropic) found nothing that
  moves the numbers, but found that the checks anchored less than they appeared to and that six statements of
  the note, the README and the verifier said more than the code did. A separate check tested each finding
  against the code, confirming the defects and refuting three of the doubts, and the same model reviewed the
  corrections before their release. v0.21.1 corrects the statements and hardens the checks; the certificates and
  the numbers are unchanged. Details: section 12 of [`hqc-dfr-certificates/README.md`](hqc-dfr-certificates/README.md)
  and H-49 to H-54 of the decision log.
- Decision log: [`hqc-dfr-paper/FIXLOG.md`](hqc-dfr-paper/FIXLOG.md).

## Part R: the dimer singlet state of the spin-1/2 Shastry–Sutherland model is a ground state for 0 ≤ J'/J ≤ 1217/2000 (v0.22.0)

**α_c ≥ 1217/2000 = 0.6085 on every even torus with L ≥ 12.** The product of dimer singlets is a ground state of the spin-1/2
Shastry–Sutherland model for 0 ≤ J'/J ≤ 1217/2000 on every even L × L torus with L ≥ 12, and for
0 ≤ J'/J ≤ 3/5 with L ≥ 10; on the infinite lattice the same ranges hold in the sense of a
decomposition into local positive terms that annihilate the dimer state. Each bound uses one cluster
of 16 (or 14) spins and its translates, with weights on pairs of sites that cancel over the
translates, and an exact integer certificate that H_C − E_C, the cluster operator minus its energy on the dimer state, is positive semidefinite.
The largest earlier lower bound found that rests on a proof is 0.5914 (U. Löw and E.
Müller-Hartmann, J. Low Temp. Phys. 2002), whose cluster energies were computed in floating point;
numerical estimates of the edge run from 2/3 on a 16-site torus to 0.682 on a cylinder of circumference 6,
with an older estimate of 0.7 ± 0.01 (section 5.2 of the note). Paper: [`ssm/note.pdf`](ssm/note.pdf) ([doi:10.5281/zenodo.24807564](https://doi.org/10.5281/zenodo.24807564)), with its Markdown twin [`ssm/note.md`](ssm/note.md).

- **Credit.** Weights on pairs that are not bonds of H, cancelling over the translates, are a freedom of
  Anderson's construction. Among the sources read, its first explicit statement for Anderson-type cluster
  bounds is by P. Kránitz and K. Penc (arXiv:2601.07800), and the relaxation viewpoint is in Barthel and
  Hübener, Baumgratz and Plenio, and Kull, Schuch, Dive and Navascués; an earlier statement in the unread
  papers listed in section 5.4 of the note is not excluded. Section 5.3 of the note gives the credit in
  full, and section 5.4 what was searched and read, with dates.
- **Replay now:** from `ssm/`, the commands of section 4 of the note (`check_ssm.py`: standard-library
  Python 3; `checker2.py`: Python 3.12 or later, python-flint optional). The 14-spin certificate takes
  seconds; the 16-spin certificate takes 2 to 7 minutes with `checker2.py` and python-flint, up to 18
  minutes with Python integers only, and 28 to 65 minutes with `check_ssm.py` (41 minutes in one run over
  both blocks).
- **Second machine.** Both checkers were replayed on GitHub-hosted runners on 2026-12-03 (section 4 of the
  note says which checker ran on which certificate).
- **Review.** All reviews of the note were made by Claude (Anthropic), which also produced it. No
  independent mathematics review took place: the argument from the certificate checks to the Theorem has
  had no reader outside this project.

## Part S: a 5-colouring of K₄₂ with no monochromatic K₂,₃, R₅(K₂,₃) ≥ 43, a bound in one case of Erdős Problem #558 (v0.24.0)

**R₅(K₂,₃) ≥ 43.** The 42 maps x ↦ ux + a of the integers modulo 7, with u ≠ 0, form a group of order 42 that is
not abelian. A table of five colours on its 41 elements other than the identity, which gives each map and its
inverse the same colour, colours the edge {g, h} of K₄₂, whose vertices are these maps, by its entry at g⁻¹h. In
no colour do two vertices have three common neighbours, so no copy of K₂,₃ has its six edges in one colour. The
survey Small Ramsey Numbers (S. P. Radziszowski, revision 18, 24 April 2026) has no entry for K₂,₃ with five
colours; the best lower bound the sources read give, by steps made in the note, is 34; a higher lower bound, or a
colouring of a complete graph on 34 or more vertices with five colours and no monochromatic K₂,₃, was not found in
the sources read, as of 2026-12-09. A repeat of the same searches on 2026-12-15 found nothing more; its log is
not part of this release. With the upper bound 56 of Theorem 1 of a paper by Omar in the GitHub
repository omar7550/math-open-problems (2026-12-07), 43 ≤ R₅(K₂,₃) ≤ 56. Not claimed: the value of R₅(K₂,₃), or
anything about K₄₃. Paper: [`k42/NOTE.pdf`](k42/NOTE.pdf), with its Markdown twin [`k42/NOTE.md`](k42/NOTE.md).

- **First published on 2026-12-09** as a stand-alone Zenodo record, version 1.0,
  [doi:10.5281/zenodo.25005673](https://doi.org/10.5281/zenodo.25005673). The seven files of `k42/` are the files
  of that record, byte for byte: the SHA-256 of `k42/SHA256SUMS` is
  `7e7d89b2c1b706dc246e9170b57e1525079c50d2ac688eca6fe7219780a37a7e`, the value published in the record's
  description. To cite the result, cite the stand-alone record, doi:10.5281/zenodo.25005673 (version 1.0,
  2026-12-09). In `k42/README.md` and `k42/NOTE.md`, "the record", "this record" and "the release", where no other
  is named, mean the stand-alone Zenodo record 25005673 and its seven files, not a version of Certify; `README.md`
  and `SWEEP-RECORD.md` there mean the files of `k42/`.
- **Credit.** The upper bound 56 is Theorem 1 of a paper by Omar in the GitHub repository
  omar7550/math-open-problems (2026-12-07); section 4 of the note repeats its argument for five colours. For three
  colours, the bracket 20 to 22, with the colouring of K₁₉ by cubic residues and the same kind of upper-bound
  argument, is in the Erdős Problem a Day report on problem 558 (dated 2026-07-27), and the value 20 is claimed by
  R. Kawane (Zenodo, first version 2026-12-05); R₄(K₂,₃) ≥ 33 is due to F. Lazebnik and D. Mubayi (2002).
  Colouring the edge {x, y} of a group by a function of x + y or of x − y is classical (Chung and Graham 1975; Ling
  2003; Dong and Li 2010). Section 5 of the note lists what was read in full, in part and not at all;
  `k42/SWEEP-RECORD.md` gives dates, files and queries.
- **Replay now:** from `k42/`, `python3 -I check_k42.py` (standard-library Python 3; on Windows
  `py -I check_k42.py`); the runs on the machine of the next bullet took between 7 and 21 seconds. The program
  requires its folder to hold exactly the files that `SHA256SUMS` lists and `SHA256SUMS` itself (names beginning
  with a dot are ignored); they are the seven files of the record when the SHA-256 it prints for `SHA256SUMS` is
  the value above. Its expected output is in `k42/README.md`.
- **One machine.** The shipped program passed under Python 3.9.6, 3.12.14, 3.14.7 and 3.15.2 on one machine on
  2026-12-09; a replay on a second machine has not been made.
- **Review.** The colouring, the program and the note were produced with Claude (Anthropic), directed by the
  author. Two separate checks by Claude Opus instances that built none of the files they checked, both on
  2026-12-09 (UTC): one of the record before it was published, which asked for eight corrections of text and
  suggested one more, and one of the patch that brought it into Certify, which asked for nine fixes; all were
  applied after each check. On 2026-12-10 (UTC) Claude Mythos 5.2 (claude-mythos-5-2, Anthropic) reviewed this
  integration once. It read the four text edits of the patch with their context, `k42/NOTE.md`, `k42/README.md`,
  `k42/SHA256SUMS`, `k42/check_k42.py`, `k42/K42_5col.txt`, the release instructions, the go record, the test log
  and the fixes of the second check, in copies with the author's name and contact replaced; it did not see
  `k42/NOTE.pdf`, `k42/SWEEP-RECORD.md` or the program that builds the patch, opened no source and ran nothing. It
  reported checking by hand that the table gives each map and its inverse one colour, the sizes of the five
  classes, parts of the matrix against the table, the common neighbours of three pairs of vertices and the
  agreement of the published counts, and it read the whole checker and found no input that it accepts wrongly.
  Its verdict was FIX, with five points to correct, all in the Certify texts and the release instructions, none in
  the seven files of the record. A separate check by a Claude Opus instance on 2026-12-10 (UTC) confirmed the five
  points, by runs and at the sources, and refuted four of its doubts; the corrections that this check asked for were
  applied on 2026-12-10 (UTC) and were not checked again by a separate party. `k42/README.md` is a file of the
  record of 2026-12-09 and still says that no such review was made and that the first check is the only
  examination by a model that did not build the record; both were true on that date. No human referee has read
  the note, and there is no formal proof.

## Part T: circuit-level distances of six bivariate-bicycle memory circuits from the Tesseract test data (v0.24.0)

**d_circ = 6 for the [[72,12,6]] circuits and 8 for the [[90,8,10]] and [[108,8,10]] circuits, in both memory
bases.** The six circuits ship as test data with the Tesseract decoder (quantumlib/tesseract-decoder at commit
8ea54e29, `testdata/bivariatebicyclecodes/`, the files with p = 0.001 and SI1000 noise, with 6 and 10 rounds); each
is pinned by its SHA-256. Every value is two-sided: a set of d_circ fault mechanisms that flips no detector and flips a
logical observable, and LRAT proofs that no smaller set does. A standard-library checker derives the detector error
model from the circuit text without Stim, checks the premises of six reduction lemmas, regenerates every formula and
replays every proof. All six values were public before. For the [[90,8,10]] and [[108,8,10]] files, a complete
public proof object tied to the files' bytes, or to a circuit for which its author states that circuit-distance
results carry over to these files, was not found in the parts of the sources that were read, as of 2026-12-09 (UTC);
for the [[72,12,6]] files, M. Kornstein's DRAT proofs cover IBM's depth-8 cycle, for which Kornstein states that
circuit-distance results carry over to these files at T = d. Paper: [`dcirc-certificates/NOTE.pdf`](dcirc-certificates/NOTE.pdf), with
its Markdown twin [`dcirc-certificates/NOTE.md`](dcirc-certificates/NOTE.md).

- **First published on 2026-12-10** as a stand-alone Zenodo record, version 1.0,
  [doi:10.5281/zenodo.25034804](https://doi.org/10.5281/zenodo.25034804). The files of `dcirc-certificates/` are the files of that record, byte
  for byte, without 18 proofs (217 MB together), which are in the record only;
  [`dcirc-certificates/REGENERATE.md`](dcirc-certificates/REGENERATE.md), added here, lists them with their SHA-256.
  The SHA-256 of `dcirc-certificates/SHA256SUMS` is `4fdcf5a4b4395a4abe8ef180dfb0ade918df62d6963ec1629a942e6d646889e8`, the value published in the record's description.
- **Credit.** The circuits are the Tesseract authors' (Apache License 2.0). The six values were stated before on the
  same files by F. Pan's tropidist; some of them were also computed by Aghababaie Beni, Higgott and Shutty, by
  C. Crocker and by Cheng, Guo and Pan (section 5 of the note says which); M. Kornstein's DRAT proofs cover IBM's
  depth-8 cycle, which Kornstein relates to the [[72,12,6]] and [[108,8,10]] files. Section 5 of the note lists what was
  read in full, in part and not at all;
  `dcirc-certificates/SWEEP-RECORD.md` gives dates, files and queries. Part N applies the same kind of certificate to
  a colour-code circuit.
- **A staged version.** A staged, unreleased version of this folder was prepared in October 2026, and Kornstein's
  paper cites it. Its README's wording on novelty is withdrawn, and its checker is replaced by one that also rejects
  the forged manifest of `dcirc-certificates/controls/forged-bb72/`; the six manifests are unchanged (PROVENANCE.md
  §12).
- **Replay now:** from `dcirc-certificates/`, `python3 -I check_dcirc.py bb108_Z.manifest.json`, and the same for
  `bb108_X`, about 10 to 50 seconds each on one core; the four other manifests need the 18 proofs of
  `REGENERATE.md` first. `python3 -I tamper/run_tamper.py` runs the 16 tamper controls (about one to two minutes).
  Standard-library Python 3; the checker passed on all six manifests under Python 3.9.6, 3.14.7 and 3.15.2 on one
  machine.
- **Review.** On 2026-10-14 a separate Claude agent that had not read the search code checked the six values by its
  own route. On 2026-12-10 (UTC) one separate check was made by a Claude Opus instance that built none
  of the files. On the same day Claude Mythos 5.2 reviewed the record by reading it, without running anything
  (verdict FIX, with three must-fix points, all in the texts), and a separate Claude agent checked each of its
  findings by runs and against the sources. The corrections were made after these checks and were not checked again
  by a separate party. A replay on a second machine and a human review were not made, and the six lemmas are
  pen-and-paper arguments, not formal proofs.

## Part U: the maximum-likelihood decoder for the distance-3 model of Part K (v0.24.0)

**P_L of the maximum-likelihood decoder = 2.862084619110e-4 at p = 1/1000 and 2.350829737225e-2 at p = 1/100, as exact
rationals, for the two distance-3 certificates of Part K**, against 3.358965645735e-4 and 2.714610979781e-2 for Part
K's lookup decoder (13 significant digits). The two decoders decide differently at 54 of the 256 syndromes, the same
54 at both values of p, and no syndrome is a tie. Part K's Question 7.2 asked for this value at distance 5, where Z.
He answered it (see Credit). A standard-library checker computes the joint law of syndrome and observable flip exactly
from each certificate's mechanism list, rebuilds both decoders, checks the lookup decoder's value against Part K's, and compares every field of the claim files with
the value it computes or with a fixed text. Paper: [`ml-d3-certificates/NOTE.pdf`](ml-d3-certificates/NOTE.pdf), with its
Markdown twin [`ml-d3-certificates/NOTE.md`](ml-d3-certificates/NOTE.md).

- **First published on 2026-12-10** as a stand-alone Zenodo record, version 1.0,
  [doi:10.5281/zenodo.25070833](https://doi.org/10.5281/zenodo.25070833). The files of `ml-d3-certificates/` are the files of that record,
  byte for byte; `partK/` in it holds copies of the two certificates of `wedge2-certificates/` that it reads. The
  SHA-256 of `ml-d3-certificates/SHA256SUMS`, the value published in the record's description, is
  `e4f22c73e84651703c52184126eba2769d57e64057d78a9d25f71882011c4510`.
- **Credit.** The lookup decoder is the lookup-table decoder of Y. Tomita and K. M. Svore (Phys. Rev. A 90 (2014),
  062320), as Part K credits it, and its values are Part K's. Choosing the likelier value of the observable at each
  syndrome is the standard optimal rule (Bravyi, Suchara and Vargo, 2014). Z. He
  ([doi:10.5281/zenodo.24701997](https://doi.org/10.5281/zenodo.24701997), Zenodo publication date 2026-12-01) answered Part K's Question 7.2
  at distance 5, with the exact maximum-likelihood values of both distance-5 models of Part K from a certified sign
  table and an integer Walsh transform, and states that these distance-3 models were run as arithmetic controls,
  giving the full sign tables and exact scalars, without printing any distance-3 value; Part U does not claim the
  first computation of these values. Z. He ([doi:10.5281/zenodo.24699438](https://doi.org/10.5281/zenodo.24699438))
  shows that independent mechanisms with the ideal probabilities give the circuit's law exactly (crediting the exact
  treatment at the ideal probabilities to the documentation of Stim's `analyze_errors` command and to Tinelli, Lázaro
  and García Herrero, arXiv:2611.26395, neither read for Part U), and bounds the difference between the
  circuit law and the archived independent-mechanism law for these same models. The exact maximum-likelihood values of
  the two distance-3 models, the syndromes at which the two decoders decide differently, and a standard-library
  checker for them were not found in the sources read, as of 2026-12-10 (UTC). Section 5 of the note lists what was read;
  `ml-d3-certificates/SWEEP-RECORD.md` gives dates, files and queries.
- **Not compared:** any decoder other than Part K's lookup decoder, in particular weighted matching; the values say
  nothing about what a decoder in use would gain.
- **Replay now:** from `ml-d3-certificates/`, `python3 -I check_ml_d3.py claims/ml_d3_p1over1000.json` and the same
  for `claims/ml_d3_p1over100.json`, under a second each; `python3 -I tamper/run_tamper.py` runs 48 cases (2 must
  pass, 46 must fail). The README of the folder gives the one-line comparison of the two claim files that, with the two
  PASS runs, decides the statements that compare the two values of p. Standard-library Python 3.
- **Review.** The second program, `second-program/ml_d3_b.py`, was written by a separate Claude agent that did not open
  the first program or the checker; on 2026-12-10 (UTC) one separate check by a Claude Opus instance that
  built none of the files, whose corrections were made after it and were not checked again by a separate party. Then
  a review by Claude Mythos 5.2 (model claude-mythos-5-2, Anthropic) was made on 2026-12-10 (UTC) by
  reading, with nothing run, verdict FIX; a separate Claude agent checked each of its findings by runs and against the
  sources; the corrections, which include a stricter checker and 32 more tamper cases, were made after these checks and
  were not checked again by a separate party. A replay on a second machine and a human review were not made.

## Layout

```
README.md            this file
CORRECTIONS.md       dated index of the correction rounds (v0.14.0, v0.15.0, v0.17.0, v0.18.0, v0.21.1, v0.23.0)
PROVENANCE.md        timeline, what is new, how to verify, what is not claimed (§§1-4 Part A, §5 Part B)
SWEEP-RECORD-2026-08-05.md  the pre-release prior-art record of the first public release (Part A)
CITATION.cff         citation metadata
.zenodo.json         Zenodo deposit metadata
LICENSE-CODE         Apache-2.0 (code and machine-readable certificates)
LICENSE-DOCS         CC-BY-4.0 (prose and paper)
paper/               both preprints (LaTeX + PDF + readable Markdown mirror)

  -- Part A: Alpoge Keller --
certificates/        17 msolve input files (ms_*.ms) + stored outputs (out_*.txt) + D7 control record
scripts/             the verification scripts (incl. min_verify.py) + expanded Weyl operators

  -- Part B: quantum code distances --
qec-certificates/    the certificate corpus, by code; manifest.json; REGENERATE.md
qec-scripts/         the four checkers (check_witness / check_lower / check_duality /
                     check_prof), verify_manifest.py, and the (untrusted) generating pipeline
INDEPENDENT-VERIFICATION.md   the audit: 47/47 checks, 5.08 GiB replayed in pure Python
SWEEP-RECORD-QEC-2026-08-04.md   the dated adversarial prior-art sweep

  -- Part C: tournament packing (v0.3.0) --
tt3-paper/           note (LaTeX + PDF + Markdown mirror) + FIXLOG.md review log
tt3-certificates/    minimizers, SAT optimality certificates (LRAT), full sweep logs, MD5SUMS.txt
tt3-scripts/         tt3pack.c searcher, CNF encoder, stdlib-only independent verifiers
SWEEP-RECORD-TT3-2026-08-05.md   dated novelty sweep

  -- Part D: [[14,3,5]] automorphism exclusion (v0.4.0) --
qec1435-paper/       note (LaTeX + PDF + Markdown mirror) + FIXLOG.md review log
qec1435-certificates/  43 SHA-256-pinned certificates by symmetry class
qec1435-scripts/     generators, check1435.c, verify_1435.py, data/ classical code tables
SWEEP-RECORD-1435-2026-08-05.md  dated novelty sweep

  -- Part E: circular Florentine rectangles, F_c(25) >= 5 (v0.5.0) --
cfr-paper/           note (LaTeX + PDF + Markdown mirror) + FIXLOG.md review log
cfr-certificates/    CFR_5_25.json (the explicit 5x25 rectangle) + stdlib checker
                     (verify_cfr525.py, exhaustive and exact)
SWEEP-RECORD-CFR-2026-08-06.md   dated novelty sweep

  -- Part F: exact all-length zero-energy MPS eigenstate (v0.6.0) --
mps-paper/           note (LaTeX + PDF + Markdown mirror) + FIXLOG.md review log
mps-certificates/    object.json (the bond-dimension-2 MPS + telescoping certificate)
                     + stdlib checker (reverify.py, exact integers/Fractions);
                     xcheck.py is an auxiliary numpy cross-check, NOT trusted base
SWEEP-RECORD-MPS-2026-08-06.md   dated novelty sweep

  -- Part G: the oriented Ramsey value k(3,4) = 21 (v0.7.0) --
k34-paper/           note (LaTeX + PDF + Markdown mirror) + FIXLOG.md review log
                     + REFEREE-k63.md
k34-certificates/    the two lower-bound witnesses + CERTLOG.txt (per-certificate
                     verdict, checked-step count, SHA-256) + REGENERATE.md
                     + the 72 block-class representatives and four queue
                     files (added after v0.17.0);
                     the ~245 GB LRAT corpus is a regenerable cache, not shipped
k34-scripts/         gen_cnf.py encoder, make_structured.py (structured-instance
                     builder), lrat_check.py and verify_witness.py (stdlib
                     checkers), audit_cnf.py, audit_multiset.py and
                     verify_chain.py (added after v0.17.0);
                     see k34-certificates/REGENERATE.md
SWEEP-RECORD-K34-2026-08-11.md   dated novelty sweep

  -- Part H: certified sub-threshold logical error brackets (v0.8.0) --
wedge-paper/         note (LaTeX + PDF + Markdown mirror) + FIXLOG.md review log
wedge-certificates/  5 certificate JSONs (d=3, d=5; WMAX 4/5, plus optional WMAX 6)
                     + two stdlib checkers (check_wedge.py, check_wedge_d5.py); NO generator
SWEEP-RECORD-WEDGE-2026-08-11.md  dated novelty + verification sweep

  -- Part I: Kelmans' 1984 problem, verified through 22 vertices (v0.9.0) --
kelmans-paper/       note (LaTeX + PDF + Markdown mirror) + FIXLOG.md review log
kelmans-certificates/  53,356 Lambda-factor certificates by order + per-slice summaries
                     + negative controls + both referee verdict records + REGENERATE.md
kelmans-scripts/     the two stdlib checkers (verify_cert.py, refcert.py; they share a routine),
                     the 3-connectivity recount driver, the control builder; NO searchers
SWEEP-RECORD-KELMANS-2026-08-11.md  dated novelty + verification sweep

  -- Part J: the k(3,4) extremal graph is not unique (v0.10.0) --
k34add-paper/        note (LaTeX + PDF + Markdown mirror)
k34add-certificates/ the 13 pairwise non-isomorphic rigid witnesses (w01_W.json,
                     w02-w13.json) + README.md inventory
k34add-scripts/      the three stdlib verifiers: verify_witnesses.py (both patterns,
                     all 1140 triples and all 4845 quadruples), verify_qr7_lemma.py,
                     blowup_bound.py; NO searchers
SWEEP-RECORD-K34ADD-2026-08-11.md  dated novelty + verification sweep

  -- Part K: the exact logical error probability (v0.11.0) --
wedge2-paper/        note (LaTeX + PDF + Markdown mirror) + FIXLOG.md build/verification log
wedge2-certificates/ 4 exact-P_L certificate JSONs (d=3, d=5; p=1/1000, 1/100; full A_w and
                     N_w spectra + exact rational P_L) + stdlib checker (check_wedge2.py);
                     NO generator, NO transform engine
wedge2-scripts/      identity_selftest.py (both theorems vs. brute force, stdlib) +
                     tamper_demo_w2.py (8 controls)
SWEEP-RECORD-WEDGE2-2026-08-12.md  dated novelty + verification sweep

  -- Part L: certified Newell demagnetization-tensor table (v0.12.0) --
demag-paper/         note (LaTeX + PDF + Markdown mirror) + FIXLOG.md build/verification log
demag-certificates/  demag_certificate.json (862 certified enclosures) +
                     demag_certificate_six_cells.json (1,310; v0.17.0) + stdlib checker
                     (check_demag.py); NO generator, NO interval/Newell engine
demag-scripts/       anchor_check.py (16-row anchor subset of the OOMMF/Maple table)
                     + tamper_demo.py (6 controls); v0.17.0: series_terms.py (the asymptotic
                     series to any order), check_remainder_bound.py (tests the note's §8
                     bound on every certified entry with r > D), four_term_digits.py (Table 1)
SWEEP-RECORD-DEMAG-2026-08-12.md  dated novelty + verification sweep
SWEEP-RECORD-DEMAG-BOUND-2026-11-10.md  dated sweep for the v0.17.0 addendum

  -- Part M: certified ZEFOZ brackets, 167Er3+:Y2SiO5 (v0.13.0) --
zefoz-paper/         note (LaTeX + PDF + Markdown mirror) + FIXLOG.md build/verification log
zefoz-certificates/  certificate2.json (time-reversal identity; 2 zero-field points; 20
                     Krawczyk existence points with gradient/Hessian/signature brackets)
                     + stdlib checker (zefoz_checker2.py); the re-verified pilot
                     certificate_pilot.json + zefoz_checker_pilot.py; NO generator
zefoz-scripts/       anchor_check.py (independent 60-digit containment, mpmath) +
                     tamper_demo.py (6 tampers + control) + kill-logs/ (the measured
                     branch-and-bound statistics that fired kill condition K2)
SWEEP-RECORD-ZEFOZ-2026-08-12.md  dated novelty + verification sweep

  -- Part N: Kishony–Fowler colour-code circuit distances, d = 3 to 15 (v0.16.0) --
colorcode-dcirc-paper/        note (Markdown + PDF) + FIXLOG.md + PROVENANCE.md
colorcode-dcirc-certificates/ 24 objects, 25 witnesses, 16 lower-bound records, 11 shipped LRAT
                              proofs (5 more attached to the v0.16.0 release and regenerable,
                              REGENERATE.md) + stdlib checkers (run_all.py, certs/check_dcirc.py,
                              certs/lemma_b_check.py) + certs/tamper_demo.py (15 controls) +
                              tools/ (CNF emitter, binary-LRAT converter, untrusted witness
                              lifter); the build's own CNF encoder and the solver drivers
                              are not included
SWEEP-RECORD-COLORCODE-DCIRC-2026-10-20.md  dated novelty sweep

  -- Part O: an explicit oriented graph gives k(3,6) >= 73, Erdős Problem #112 (v0.19.0) --
k36/                          note (Markdown, LaTeX, PDF); certificates/ (three JSON arc lists:
                              k36_N72.json, k73_N38.json, k83_N46.json); scripts/ (verify_bounds.py,
                              check_constructions.py, test_check_constructions.py,
                              check_same_graphs.py; standard library only)

  -- Part P: minimum distances of 5G NR LDPC codes, base graph 1 (v0.20.0) --
nr-ldpc-paper/         note (Markdown + PDF) + FIXLOG.md + PROVENANCE.md
nr-ldpc-certificates/  12 explicit codewords, 11 lists of low-weight codewords, the recorded search
                       logs + stdlib checkers (check_all.py, check_words.py, check_lists.py,
                       check_facts.py, check_pairs.py, check_spectra.py, check_logs.py, nrcode.py)
                       + the search program (lowweight_search.py, restricted_search.py,
                       lift_check.py) + bg1tab.py, which builds the table file; the table of
                       TS 38.212 itself is not stored
nr-ldpc-scripts/       tamper_demo.py (41 controls) + the second search program (qcdfs.c, with
                       mk_tri.py, mk_punct_tri.py and run_qcdfs.sh)
SWEEP-RECORD-NR-LDPC-2026-11-17.md  dated record of what was searched and read

  -- Part Q: HQC v5.1, more than t1 inner-block failures in Model 2, from both sides (v0.21.0; v0.21.1; v0.23.0) --
hqc-dfr-paper/         note (Markdown + PDF) + FIXLOG.md + PROVENANCE.md
hqc-dfr-certificates/  five certificates (cert/HQC-1.cert.json, cert/HQC-5.cert.json of v0.21.1; the three
                       of v0.23.0 in hqc-bracket/) + stdlib verifier and builder (verify_hqc_lb.py)
                       + tie_rule_check.py (separate check of the decoder facts, the tie rule at every offset
                       and the parameters) + check_all.py and check_all.sh (nine steps)
                       + tamper/run_tamper_tests.py (31 one-field tampers)
                       + build/ (the two configurations of v0.21.1) + logs/ + SHA256SUMS
                       + hqc-bracket/ (the message search, the upper bounds and their checks, the
                       predictions, results and logs) + team-code-runs/ (the runs on the HQC team's code:
                       predictions, harnesses, workflows, logs and judgements)
SWEEP-RECORD-HQC-DFR-2026-11-17.md  dated record of what was searched and read

  -- Part R: the dimer singlet state of the Shastry-Sutherland model, J'/J <= 1217/2000 (v0.22.0) --
ssm/                          note (Markdown, LaTeX, PDF); certificates/ (cert_c7b.json, 14 spins,
                              alpha* = 3/5; cert_b33m.json, 16 spins, alpha* = 1217/2000;
                              cert_b32.json, a 12-spin control, not claimed); scripts/
                              (check_ssm.py, checker2.py, tamper_test.py, tamper2.py, structure.py,
                              float_crosscheck.py)

  -- Part S: a 5-colouring of K_42 with no monochromatic K_{2,3}, R_5(K_{2,3}) >= 43 (v0.24.0) --
k42/                          the seven files of Zenodo record 25005673, byte for byte: NOTE.md, NOTE.pdf,
                              README.md, K42_5col.txt (the colouring, a 42 x 42 matrix), check_k42.py
                              (standard library only), SWEEP-RECORD.md, SHA256SUMS

  -- Part T: circuit-level distances of six Tesseract bivariate-bicycle circuits (v0.24.0) --
dcirc-certificates/           the files of the stand-alone record of Part T, byte for byte, without 18 proofs,
                              and REGENERATE.md, added here, which lists them: NOTE.md, NOTE.pdf, README.md,
                              SWEEP-RECORD.md, LICENSE, SHA256SUMS; check_dcirc.py and lrat_check.py (standard
                              library only); six manifests; circuits/, witnesses/, certs/, proofs/ (105 of the
                              123 LRAT proofs, gzip); expected-output/, tamper/, controls/forged-bb72/, figure/

  -- Part U: the maximum-likelihood decoder for the distance-3 model of Part K (v0.24.0) --
ml-d3-certificates/           the files of the stand-alone record of Part U, byte for byte: NOTE.md, NOTE.pdf,
                              README.md, SWEEP-RECORD.md, LICENSE, SHA256SUMS; check_ml_d3.py (standard library
                              only); partK/ (copies of two wedge2-certificates/ files), claims/, expected-output/,
                              second-program/, tamper/, figure/
```

For Part A, the reduction library and the system generators are intentionally not part of this repository; the published claims are the certificates themselves plus the verification scripts, which are self-contained. For Part B, the generating pipeline **is** included (`qec-scripts/certify.py`, `qec_lib.py`, `run_all.sh`) precisely because it is *not* trusted: it can be deleted and every certificate still verifies.

## Licensing

Dual license by content type:

- **Code and machine-readable certificate files** — everything under `scripts/`, `certificates/`, `qec-scripts/`, `qec-certificates/`, and the corresponding `*-scripts/` and `*-certificates/` directories of the later parts (`tt3-`, `qec1435-`, `cfr-`, `mps-`, `k34-`, `wedge-`, `kelmans-`, `k34add-`, `wedge2-`, `demag-`, `zefoz-`, `colorcode-dcirc-`, `nr-ldpc-`, `hqc-dfr-`), and `k36/scripts/` and `k36/certificates/` of Part O — are licensed under the **Apache License 2.0** ([LICENSE-CODE](LICENSE-CODE)).
- **Documentation and the paper** — `paper/`, `README.md`, `PROVENANCE.md`, and all other prose — are licensed under **CC BY 4.0** ([LICENSE-DOCS](LICENSE-DOCS)).
- **Lines of the HQC team's code quoted in Part Q** (in `hqc-dfr-certificates/team-code-runs/d1/D1-PREDICTIONS-v1.md`: field F4, the fragments in fields F2 and F8, and section 11; and the messages of GCC in the build logs of `hqc-dfr-certificates/team-code-runs/`) are the team's code, in the public domain according to the file LICENSE of its release v5.1.0; neither license above applies to them.
- **Parts S, T and U are also exceptions to both:** every file of `k42/`, of `dcirc-certificates/` and of `ml-d3-certificates/`, notes and READMEs included, is licensed under the **Apache License 2.0** ([LICENSE-CODE](LICENSE-CODE)), the license under which these files were first published in the stand-alone records of Parts S, T and U (`dcirc-certificates/REGENERATE.md`, added here, was in neither record). The six circuit files of `dcirc-certificates/circuits/` are unmodified copies from quantumlib/tesseract-decoder, under the same license.

## Platforms

The **trusted base is operating-system-independent**: every checker in this repository is Python,
with no OS-specific calls on any default verification path — the one opt-in exception is noted
below — and verification requires nothing else. **Part A** (`scripts/`) is the one part whose
checkers need a third-party package — standard library plus SymPy. **The checkers of every other
part, B through U, are standard library only**, with one optional engine noted below. Checked import-by-import: Part B
`qec-scripts/check_witness.py`, `check_lower.py`, `check_duality.py`, `check_prof.py`,
`verify_manifest.py`; Part C `tt3-scripts/verify_minimizer.py`, `verify_sweep.py`; Part D
`qec1435-scripts/verify_1435.py`; Part E `cfr-certificates/verify_cfr525.py`; Part F
`mps-certificates/reverify.py`; Part G `k34-scripts/verify_witness.py`, `lrat_check.py`; Part H
`wedge-certificates/check_wedge.py`, `check_wedge_d5.py`; Part I `kelmans-scripts/verify_cert.py`,
`refcert.py`; Part J `k34add-scripts/verify_witnesses.py`, `verify_qr7_lemma.py`, `blowup_bound.py`;
Part K `wedge2-certificates/check_wedge2.py`; Part L `demag-certificates/check_demag.py`, `demag-scripts/check_remainder_bound.py`, `series_terms.py`; Part M
`zefoz-certificates/zefoz_checker2.py`, `zefoz_checker_pilot.py`; Part N
`colorcode-dcirc-certificates/run_all.py`, `certs/check_dcirc.py`, `certs/dem_from_circuit.py`,
`certs/extcode_from_circuit.py`, `certs/purex_from_object.py`, `certs/lemma_b_check.py`; Part O `k36/scripts/verify_bounds.py`, `check_constructions.py`, `check_same_graphs.py`; Part P
`nr-ldpc-certificates/check_all.py`, `nrcode.py`, `check_facts.py`, `check_words.py`, `check_lists.py`,
`check_pairs.py`, `check_spectra.py`, `check_logs.py`, `lowweight_search.py`, `restricted_search.py`,
`lift_check.py`, `bg1tab.py`; Part Q
`hqc-dfr-certificates/verify_hqc_lb.py`, `tie_rule_check.py`, `check_all.py`, the twelve programs of
`hqc-dfr-certificates/hqc-bracket/` (which also import one another) and the ten Python scripts of
`hqc-dfr-certificates/team-code-runs/`; Part R
`ssm/scripts/check_ssm.py`, `checker2.py`, `tamper_test.py`, `tamper2.py`, `structure.py`; Part S `k42/check_k42.py`; Part T `dcirc-certificates/check_dcirc.py`, `lrat_check.py`, `tamper/run_tamper.py`, `figure/make_figure_1.py`; Part U `ml-d3-certificates/check_ml_d3.py`, `second-program/ml_d3_b.py`, `tamper/run_tamper.py`, `figure/make_figure_1.py`. Between
them they import nothing outside the Python standard library (re-confirmed by AST scan over all
23 files, 2026-08-12; Part N's six on 2026-10-29; Part L's `check_remainder_bound.py` and
`series_terms.py` on 2026-11-10; Part P's twelve and Part Q's three on 2026-11-17; Part R's five on 2026-12-04; Part Q's twenty-two new files on 2026-12-05; Part S's one on 2026-12-09; Part T's four on 2026-12-09; Part U's four on 2026-12-10), with one optional exception: Part R's `checker2.py` imports python-flint when it is installed and then uses its exact integer matrix products; without it, or with `--engine stdlib`, it computes the same products with Python integers.

Outside Part A, and apart from the optional python-flint engine of Part R's `checker2.py` described
above, six scripts use third-party packages, and none is in any trusted base. Three are
auxiliary cross-checks: `mps-certificates/xcheck.py` (numpy), an independent cross-check of Part F's
stdlib checker, `zefoz-scripts/anchor_check.py` (mpmath), Part M's independent 60-digit anchor, and
`ssm/scripts/float_crosscheck.py` (numpy), Part R's floating-point cross-check.
Three are generators this README already labels untrusted: `qec-scripts/certify.py` and
`qec-scripts/qec_lib.py` (numpy), and `qec1435-scripts/gen_generic.py` (sympy). Deleting all six
leaves every certified claim verifiable. One further caveat, documented since the Part B audit: the
only non-portable call anywhere in a checker is the `os.mkfifo` in `check_lower.py`'s **opt-in**
`--external BINARY` path, which hands LRAT replay to a compiled third-party checker that this
repository deliberately does not vendor. That path is outside the trusted base by construction (see
[INDEPENDENT-VERIFICATION.md](INDEPENDENT-VERIFICATION.md) §5.1), was never invoked for any published
number, and is not needed to verify anything shipped here. On Windows, substitute the platform's usual
forms: `venv\Scripts\python` for `venv/bin/python`, backslash paths, and
`python -m gzip -d <file>.lrat.gz` where the quickstart uses `gunzip`. The `for` loops in the
quickstarts are POSIX-shell; on Windows run the listed commands individually or use WSL or
Git Bash. C sources (`tt3-scripts/tt3pack.c`, `qec1435-scripts/check1435.c`) are portable C
and are **not** part of any trusted base — the Python verifiers stand alone.

**Regeneration** (as opposed to verification) uses solver toolchains — msolve, CaDiCaL,
nauty/gentourng — that are routinely built on Linux and macOS; on Windows we recommend WSL
for regeneration. Verifying the shipped certificates never requires them.

Development and the pre-release replay audit were performed on macOS. **Windows: tested.** On
2026-08-07 an independent replay on native Windows CPython 3.14.0 (not WSL) ran nine checks
across Parts A–D — the Part B witness/lower-bound/duality checkers, the Part C minimizer
verifiers, the Part D control (`verify_1435.py`, expected distance-4 verdict with exit 1 by
design), and the Part A SymPy suite including `min_verify.py I` after the SIGALRM-portability
fix — all nine at their documented exit codes. Not yet covered on Windows: the large bb288/bb360
LRAT replays and the full n = 10 tournament sweep. That replay predates Parts G–M and did not include Parts E and F,
which were released the day before it; those checkers are standard-library-only and
OS-independent by inspection but have not been independently replayed on Windows. Part N was run on
2026-10-28 on GitHub-hosted Linux and Windows runners under Python 3.9 and 3.14; see
`colorcode-dcirc-certificates/README.md`, Platforms. Part P has been run on macOS only (CPython 3.15); its second search program is C and is not needed for any check. Part Q's `check_all.py` has been run on macOS (CPython 3.9, 3.14 and 3.15) and, from a clean copy, on a GitHub-hosted Linux runner (CPython 3.9, 3.12, 3.14 and 3.15); its bracket programs, which load its verifier, also ran on GitHub-hosted Linux runners (CPython 3.12.16), and the runs on the HQC team's code were made on GitHub-hosted Linux runners only. Reports from other platforms are welcome and will be credited.

## Citing

See [CITATION.cff](CITATION.cff). Archival DOIs are minted per release on Zenodo — concept DOI for all versions [10.5281/zenodo.21799111](https://doi.org/10.5281/zenodo.21799111); Part A (v0.1.x) [10.5281/zenodo.21799112](https://doi.org/10.5281/zenodo.21799112); Part B (v0.2.0) [10.5281/zenodo.21799780](https://doi.org/10.5281/zenodo.21799780); Part B update (v0.2.1) [10.5281/zenodo.21831995](https://doi.org/10.5281/zenodo.21831995); Part C (v0.3.0) [10.5281/zenodo.21816010](https://doi.org/10.5281/zenodo.21816010); Part D (v0.4.0) [10.5281/zenodo.21816018](https://doi.org/10.5281/zenodo.21816018); Part E (v0.5.0) [10.5281/zenodo.21831896](https://doi.org/10.5281/zenodo.21831896); Part F (v0.6.0) [10.5281/zenodo.21832028](https://doi.org/10.5281/zenodo.21832028); Part G (v0.7.0) [10.5281/zenodo.21890619](https://doi.org/10.5281/zenodo.21890619); Part H (v0.8.0) [10.5281/zenodo.21895825](https://doi.org/10.5281/zenodo.21895825); Part I (v0.9.0) [10.5281/zenodo.21897011](https://doi.org/10.5281/zenodo.21897011); Part J (v0.10.0) [10.5281/zenodo.21898266](https://doi.org/10.5281/zenodo.21898266); Part K (v0.11.0) [10.5281/zenodo.21898343](https://doi.org/10.5281/zenodo.21898343); Part L (v0.12.0) [10.5281/zenodo.21898722](https://doi.org/10.5281/zenodo.21898722); Part L erratum (v0.12.1) [10.5281/zenodo.21910159](https://doi.org/10.5281/zenodo.21910159); Part M (v0.13.0) [10.5281/zenodo.21898996](https://doi.org/10.5281/zenodo.21898996); Part N (v0.16.0) [10.5281/zenodo.23792064](https://doi.org/10.5281/zenodo.23792064); Part L correction and addendum (v0.17.0) [10.5281/zenodo.24123940](https://doi.org/10.5281/zenodo.24123940); Part O (v0.19.0) [10.5281/zenodo.24550669](https://doi.org/10.5281/zenodo.24550669); Part P (v0.20.0) [10.5281/zenodo.24737984](https://doi.org/10.5281/zenodo.24737984); Part Q (v0.21.0) [10.5281/zenodo.24763552](https://doi.org/10.5281/zenodo.24763552); Part Q revision (v0.23.0) [10.5281/zenodo.25228847](https://doi.org/10.5281/zenodo.25228847); Part R (v0.22.0) [10.5281/zenodo.24807564](https://doi.org/10.5281/zenodo.24807564); Part S (stand-alone record of 2026-12-09) [10.5281/zenodo.25005673](https://doi.org/10.5281/zenodo.25005673), in Certify v0.24.0 [10.5281/zenodo.25257174](https://doi.org/10.5281/zenodo.25257174); Part T (stand-alone record of 2026-12-10) [10.5281/zenodo.25034804](https://doi.org/10.5281/zenodo.25034804), in Certify v0.24.0 [10.5281/zenodo.25257174](https://doi.org/10.5281/zenodo.25257174); Part U (stand-alone record of 2026-12-10) [10.5281/zenodo.25070833](https://doi.org/10.5281/zenodo.25070833), in Certify v0.24.0 [10.5281/zenodo.25257174](https://doi.org/10.5281/zenodo.25257174); correction rounds v0.14.0 [10.5281/zenodo.21922469](https://doi.org/10.5281/zenodo.21922469), v0.15.0 [10.5281/zenodo.21933031](https://doi.org/10.5281/zenodo.21933031), v0.18.0 [10.5281/zenodo.24547538](https://doi.org/10.5281/zenodo.24547538) and v0.21.1 [10.5281/zenodo.24770244](https://doi.org/10.5281/zenodo.24770244); the Part A erratum (v0.1.2) is [10.5281/zenodo.21831894](https://doi.org/10.5281/zenodo.21831894). The record [10.5281/zenodo.21832017](https://doi.org/10.5281/zenodo.21832017) is a byte-identical second archive of v0.2.1; cite 10.5281/zenodo.21831995. To cite an individual result, cite its note and the matching version DOI. External timestamps for this repository's claims begin at the first public push and the Zenodo deposits — not at local file dates (see PROVENANCE.md §3).

## Contact

Daniel Kirtchakov — daniel@halfounce.io
