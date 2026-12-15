# PROVENANCE

This file states exactly who did what, when, what this repository claims as new, how each claim is verified, and what is not claimed. It is written to be checkable: every date below is either a public timestamp controlled by someone else, or a claim of ours whose external timestamp begins only when this repository is first pushed publicly or deposited with a DOI.

The repository now carries **twenty-one parts**, A through U (v0.1.0 through v0.24.0, with the correction rounds v0.14.0, v0.15.0, v0.17.0, v0.18.0 and v0.21.1; the parts index is in README.md). This file documents the provenance of the first four in detail; each later part's provenance is stated in its own paper directory's note and FIXLOG (for Parts N, P and Q also in a `PROVENANCE.md` there), and its dated novelty sweep ships as `SWEEP-RECORD-*.md`; Part O has no FIXLOG or sweep file, and its dated prior-art record is section 6 of `k36/note.md`; neither has Part R, whose dated prior-art record is section 5.4 of `ssm/note.md`. Part S, first published as a stand-alone record (§11), has no FIXLOG; its record of runs and checks is in `k42/README.md`, and it keeps its sweep record with its files, as `k42/SWEEP-RECORD.md`. Part T, first published the same way (§12), keeps its sweep record as `dcirc-certificates/SWEEP-RECORD.md`. Part U, first published the same way (§13), keeps its sweep record as `ml-d3-certificates/SWEEP-RECORD.md`. Part A (v0.1.0) is the Alpöge–Keller / Dixmier–Poisson material: §§1–4 below. Part B (v0.2.0) is the quantum error-correction certificate corpus: §5 below. Part C (v0.3.0, tournament packing numbers) and Part D (v0.4.0, the [[14,3,5]] automorphism exclusion) were added on 2026-08-05: see §6 below for their release-boundary facts. They share nothing but an author, a method, and a discipline about credit.

## 1. Timeline

| Date (2026) | Event | Actor | Evidence |
|---|---|---|---|
| Jul 19 | Announcement of an explicit degree-7 Keller counterexample F to the Jacobian conjecture in dimension 3 (JC₃ false, hence JC_n false for all n ≥ 3). The problem was posed by Akhil Mathew; per the announcement, the search that produced the map was run with Claude Fable 5. | Levent Alpöge | Public announcement of 2026-07-19; see the two posts below, which record and discuss it. |
| Jul 20, 04:32 EDT | Independent derivation of the map, explaining why geometric degree 3 is forced. | A. Lou | https://aaronlou.com/jacobian_counterexample_derivation.pdf (PDF CreationDate 2026-07-20 04:32 EDT) |
| Jul 20, 05:54 EDT | **Earliest published exact image theorem and fiber counts** (3/1/0) with the image complement Γ given explicitly (Thm. 4.2), plus a (λ,a,c,H) family (Thm. 5.1) and nonproper Keller maps of every generic degree ≥ 3 (Cor. 5.3). | Anonymous | https://ulam.ai/research/jacobian.pdf (PDF CreationDate 2026-07-20 05:54 EDT) |
| Jul 20, 07:56 UTC | **Earliest public S₃-monodromy analysis**: explicit cubic model, discriminant, full S₃, trivial deck group, and the Campbell/Razar/Wright Galois-case theorem invoked. Zero answers as of 2026-08-04. | MathOverflow 513387 | https://mathoverflow.net/q/513387 |
| Jul 20 | Expository blog post and comment thread on the counterexample. | D. E. Speyer (Secret Blogging Seminar) | https://sbseminar.wordpress.com/2026/07/20/the-new-counterexample-to-the-jacobian-conjecture/ |
| Jul 20, 22:08 | **First public statement of the Dixmier corollary**: DC_n is false for n ≥ 3, witnessed by the explicit Weyl-algebra endomorphism Ψ_F attached to F. | W. G. P. Mayner | Comment on the Secret Blogging Seminar thread above, timestamped 2026-07-20 22:08. |
| Jul 21, 05:36 + 06:41 UTC | GitHub repository with two artifacts: a six-page note (`dixmier-note.tex`) constructing Ψ_F, its exact image, non-members, codimension table and non-f.g. cokernel; and `REPORT.md`, a wider structural study whose **§8 contains the cotangent lift Φ(q,p) = (F(q), G(q)p)** with machine-verified statements that it preserves the standard symplectic form *exactly*, that det DΦ = 1, and that it is non-injective (verified-facts table item 24), and whose priority section §12 lists "the symplectic lift to ℂ⁶" as item 3. Also §4.2 the trace-zero cubic, §4.3 the exact image, §4.4 S₃ monodromy, §6 the ℂ*-equivariance, §7 a quadratic no-go in the line-congruence ansatz. Not on arXiv; no DOI. | W. G. P. Mayner | https://github.com/wmayner/dixmier-counterexample (both commits 2026-07-21, verified via the GitHub API) |
| Jul 21 | Expository post digesting the counterexample. | T. Tao | https://terrytao.wordpress.com/2026/07/21/a-digestion-of-the-jacobian-conjecture-counterexample/ |
| Jul 22 (v1), Jul 25 (v2) | **Graded Keller maps and the Jacobian Conjecture.** v1: Thm. 4.4(2) S₃ monodromy; Prop. 5.1 fiber counts 3/1/0 and the missed curve {(4/27·t⁻², 4/3·t⁻¹, t)}; Thm. 6.1 the order-two vanishing of the quotient Jacobian on the contracted locus. v2 adds: **Thm. 8.3 the master equation** (the same trilinear bracket identity, with Keller ⟺ constant), **Lem. 8.5 the base-point/anchor identity**, §9.2 "The master equation" in dimension n, and §10 a classification whose Thm. 10.10 gives emptiness only for A, B of degree one in the invariants (the general case explicitly left open). | T. Shaska | arXiv:2607.20210v1 (2026-07-22 14:30 UTC), v2 (2026-07-25 13:48 UTC); LaTeX source of both versions read directly. |
| Jul 22 – Jul 31 | Further consequence papers: Jelonek arXiv:2607.20597; Migus arXiv:2607.21572; Huq-Kuruvilla arXiv:2607.20968; Meng–Yang arXiv:2607.22198; Long arXiv:2607.18186; Zhu arXiv:2607.18166; Gao arXiv:2608.00222. **None contains Dixmier, Poisson, Weyl, symplectic or moment-map content** (checked by full-text grep of the arXiv sources). | various | arXiv |
| Aug 4 | This repository assembled: verification scripts (all asserts passing), eight Gröbner-basis emptiness certificates over ℚ reproduced mod 32003, and the preprint draft stating the results of §2 below. **A first-hand prior-art check on this date established that most of the structural material previously claimed here as new was anticipated by the July 2026 sources above; the preprint and this file were re-scoped accordingly.** Computations with Claude (Fable 5), SymPy 1.14, msolve 0.10.1. | Daniel Kirtchakov | This repository. **The external timestamp for everything in §2 begins at the first public push / DOI mint, not at this date.** |

| Aug 4 | QEC certificate corpus assembled and independently audited (47/47 checks passed, 5.08 GiB of LRAT replayed in pure Python, all five bivariate-bicycle parity-check matrices rebuilt byte-identically from arXiv:2308.07915). A full-text adversarial prior-art sweep on the same date withdrew two claims of an earlier draft; see `SWEEP-RECORD-QEC-2026-08-04.md` and §5 below. | Daniel Kirtchakov | This repository; `INDEPENDENT-VERIFICATION.md`. |

## 2. What this repository claims as new (as of 2026-08-04, after the prior-art check)

*(Part A — the Alpöge–Keller material. For the QEC claims see §5.)*

Two results, plus one reframing. Everything else in the preprint is either downstream of Alpöge's map or anticipated by the sources in §1, and is retained for self-containedness only.

1. **Degree minimality in the equivariant class.** In the weight-(1,−1,−2) class — maps F = (A/x², B/x, xC) with A, B, C ∈ ℂ[u,s] subject to the lift conditions — no Keller lift of degree ≤ 6 exists at all in the sector where C involves s (the sector containing Alpöge's map), and every degree-≤6 Keller lift elsewhere in the class is a polynomial automorphism of ℂ³. Eight msolve unit-ideal certificates over ℚ, reproduced mod 32003, plus a degree-7 positive control. *Nearest prior statements, and why they are different:* Shaska Thm. 10.10 (arXiv:2607.20210v2, 2026-07-25) proves emptiness only when A and B both have degree one in the invariants, and explicitly leaves the general case open ("whether 𝒦(3,(1,−1,−1)) is empty we do not know"); Mayner §7 proves a quadratic no-go about the *covering* degree in a different (line-congruence) ansatz; Jelonek (arXiv:2607.20597) proves the opposite kind of statement (generic elements of X(n,d) for d ≥ 6 are counterexamples, conditional on irreducibility).
2. **The moment-map identity, and the no-go lemma.** (a) The ℂ*-action lifts Hamiltonianly to T*ℂ³ ≅ ℂ⁶ with moment map μ = xp₁ − yp₂ − 2zp₃, the target carries the weight-(−2,−1,1) action with ν = −2Q₁P₁ − Q₂P₂ + Q₃P₃, and the cotangent lift preserves it exactly: **ν∘Φ = μ**. No occurrence of "moment map" was found anywhere in the July–August 2026 literature on this example. (b) The no-go lemma: if C is s-free and A, B are at most affine in s, every Keller lift is a polynomial automorphism — at any degree, for every weight k ≥ 1.
3. **A reframing, not a new object: the Poisson-conjecture identification.** The cotangent lift Φ(q,p) = (F(q), (JF(q))⁻ᵀ p), the fact that it preserves the symplectic form exactly, that det JΦ = 1, and that it is non-injective, are **W. G. P. Mayner's** (`REPORT.md` §8, commits of 2026-07-21). The conclusion that PC_n is false for n > 2 is also not new: it follows formally from ¬DC₃ via Adjamagbo–van den Essen, and Wikipedia already asserts it. What this repository adds is (i) the explicit identification of Φ* as the PC_n witness in the Adjamagbo–van den Essen formulation, (ii) the component degrees (7,6,4,9,10,12) and the explicit momenta of a rational triple collision in ℂ⁶, (iii) the quantization identity gr Ψ_F = Φ*, and (iv) a non-invertibility proof that is two lines from the collision. **An earlier version of this file credited Mayner for the Weyl endomorphism only, and claimed the symplectic lift as new. That was an attribution error and is corrected here.**
4. **The k = 1, 3 minimality certificates** (other torus weights): in progress; **not** part of this snapshot's claims and not to be cited as a result.

### 2b. Claim-by-claim priority for the material we do *not* claim

| Item as stated in the preprint | Earliest verified public source | Date (2026) |
|---|---|---|
| Weyl endomorphism Ψ_F, ¬DC_n for n ≥ 3 | Mayner, SBS comment; then `dixmier-note.tex` | Jul 20 / 21 |
| Cotangent lift Φ; Φ*ω = ω exactly; det DΦ = 1; non-injective | Mayner, `REPORT.md` §8 (table item 24; priority §12 item 3) | Jul 21 |
| Master equation (trilinear bracket = const ⟺ Keller) | Shaska, arXiv:2607.20210**v2**, Thm. 8.3 (§9.2 is titled "The master equation") | Jul 25 |
| Parked square / order-two vanishing on the contracted locus | Shaska, Thm. 7.1 of v2 = Thm. 6.1 of v1 | Jul 22 |
| Anchor lemma (base-point evaluation of the bracket) | Shaska, v2 Lem. 8.5 | Jul 25 |
| S₃ monodromy, non-Galois, disc not a square, Campbell's theorem as the reason | MathOverflow 513387; Lou; then Mayner §4.4, Shaska Thm. 4.4(2) | Jul 20 |
| Trace-free fiber cubic | Mayner §4.2 (coordinate x); Shaska Rem. 5.4 (coordinate s) | Jul 21 |
| Exact image: complement is a single punctured rational curve; fiber counts 3/1/0 | ulam.ai Thm. 4.2; also Mayner §4.3, Shaska Prop. 5.1 | Jul 20 |
| Leading-form / degree pattern analysis behind "anatomy of the exit at degree 7" | Shaska v2 Thm. 10.6 + Example 10.9 | Jul 25 |

**Limits of this survey.** The table rests on a targeted search of the July–August 2026 record and cannot prove a negative. MathOverflow question 513390, referenced in Mayner `REPORT.md` §12, could not be retrieved (404; absent from the StackExchange API) and is therefore neither cited nor relied upon.

## 3. How to verify

Every claim of §2 (items 1–3) maps to a script or certificate in this repository whose checks pass. Note that "verified" here means the mathematics is machine-checked; it says nothing about priority, for which see §2b.

| Claim | Verifier | Pass condition |
|---|---|---|
| Φ polynomial, MᵀΩM = Ω, det M = 1, triple collision in ℂ⁶, ν∘Φ = μ (Φ and the first three are Mayner's; ν∘Φ = μ is ours) | `scripts/dixmier_symplectic_verify.py` | all asserts pass |
| Ψ_F well defined (CCR identities (A) and (B)) — Mayner's construction, independently re-verified | `scripts/weyl_verify.py` | all asserts pass; prints `ALL CHECKS PASS` |
| det JF = −2, collisions, master equation, anchor/no-go layer identities | `scripts/core_verify.py` | all asserts pass; prints `ALL CORE CHECKS PASS` |
| Cover cubic, trace identity, disc = −4Δ₁Δ₂², S₃ monodromy, generic 3:1, image locus | `scripts/cover_verify.py` | all asserts pass |
| Eight emptiness certificates (degree ≤ 6, both branches) over ℚ | `certificates/ms_*_c0.ms` vs stored `certificates/out_*_q.txt` | msolve reduced basis = `[1]` (unit ideal) for all eight |
| Same, mod 32003 | `certificates/ms_*_c32003.ms` vs stored `certificates/out_*_p.txt` | reduced basis = `[1]` for all eight |
| Degree-7 positive control | `scripts/min_verify.py` part `d7control` (exact scaled substitution: nu^5 = 1/2, r = −1/nu, bracket == 1 with C1-coefficient == 1, asserted); record in `certificates/D7CONTROL-NEGATIVE-RESULT.md` | all asserts pass. (The msolve reduced-basis run on `certificates/ms_D7control_c32003.ms` did not terminate within a 600 s cap — expected for a nonempty positive-dimensional variety; the input file is retained for the record.) |

Two things stated plainly:

- **Local file dates prove nothing.** The modification times in this repository are local and freely editable; we do not offer them as evidence of anything. External, third-party-checkable timestamps for our claims begin at the **first public push of this repository and/or the minting of its Zenodo DOI** — whichever comes first — and priority questions should be judged from those, from the arXiv submission, and from the public record in §1.
- **Verification is independent of us.** The scripts are short, self-contained SymPy programs; the msolve inputs are plain-text ideal presentations. Anyone can re-run everything (see README quickstart) without trusting this repository's outputs.

## 4. What we do not claim

- **The counterexample itself.** F is Alpöge's (announced 2026-07-19; problem posed by Akhil Mathew; search run with Claude Fable 5, per the announcement). Nothing here is a claim on the map or its discovery.
- **The first statement of the Dixmier corollary.** That is Mayner's (2026-07-20, 22:08, SBS comment; GitHub note of 2026-07-21 with the explicit endomorphism, exact image, and cokernel results). Our Weyl-algebra section is an independent confirmation and adds only the quantization framing.
- **The cotangent lift Φ and its symplectic properties.** Also Mayner's, from the same repository and the same day (`REPORT.md` §8). We do not claim the object, only its identification as a PC_n witness and the moment-map identity attached to it.
- **The master equation, the anchor lemma, the parked square, the S₃/discriminant computation, the trace identity, and the exact image theorem.** All anticipated; see §2b for the precise sources and dates. We obtained them independently and retain them for self-containedness, with priority credited.
- **Any of the open problems.** JC₂ (planar), DC₁ (Zheglov's claimed proof is under review at the time of writing), and DC₂ remain open. Unconditional minimality of degree 7 among all counterexamples in ℂ³ remains open — our minimality theorem is relative to the stated equivariant class.
- **Anything beyond characteristic-zero algebra.** In particular, nothing here concerns quantum hardware or physical quantization, and nothing here has any bearing on markets, securities, or any financial instrument. The words "quantum" and "moment" above are mathematical terms of art (Weyl algebras, moment maps), nothing more.

---

## 5. Part B — the QEC certificate corpus (v0.2.0, 2026-08-04; brought to v0.2.1 in §5d)

Everything in this section concerns `qec-certificates/`, `qec-scripts/`, and
`paper/preprint-qec-distances.*`. It is a **verification contribution, not a
discovery**: the distance values are largely known and are credited below at
full strength. What did not exist is a standalone artifact anyone can replay
without a SAT solver and without a proof assistant.

The claim strengths below are the ones the adversarial sweep of 2026-08-04 left
standing. Two claims of an earlier draft did not survive it and were withdrawn;
`SWEEP-RECORD-QEC-2026-08-04.md` records both, with the sources that broke them.

**Read §§5a–5c as the dated v0.2.0 snapshot they are.** The v0.2.1 update of
2026-08-06 strengthened the [[288,12,18]] entry and added a code that §5a does
not list at all; **§5d below carries the current Part B strengths and supersedes
row 20 and the corresponding bullet of §5b.** Nothing in §§5a–5c was retracted
by that update — the v0.2.0 claims are all still true, and all still weaker than
what the repository now certifies.

### 5a. What is claimed, at its corrected strength (as of v0.2.0)

| # | Claim | Origin | Certificate / artifact | Re-run |
|---|-------|--------|------------------------|--------|
| 16 | A certificate format for quantum minimum distance in which **neither the solver nor the shipped CNF is in the trusted base**: the checker regenerates the CNF from the raw parity-check matrices and machine-checks the three algebraic side conditions that make the encoding exact | **ours** | `qec-scripts/check_lower.py` (490 lines since the D4 fix of 2026-11-17; 488 before), Theorem 3.1 of the paper | `python3 qec-scripts/check_lower.py qec-certificates/<code>/lower_*.json` |
| 17 | Certified `d = 3` (Steane, five-qubit, rotated surface d=3), `d = 5`, `d = 7` (rotated surface d=7, Golay) | values are textbook | witnesses + LRAT proofs, all shipped | as above |
| 18 | Certified `d = 6` for BB [[72,12,6]]; `d = 10` for [[90,8,10]] and [[108,8,10]] | **values are Bravyi et al.**, arXiv:2308.07915 Table 3, by the MIP method of arXiv:1108.5738; also computed exactly by SAT in arXiv:2606.12445. Replayable Lean artifacts exist for several of these in the LEAN-QEC repository | witnesses, LRAT proofs, duality certificates | as above |
| 19 | Certified `d = 12` for the IBM gross code [[144,12,12]], including a **symmetry-free** proof in each sector, so that no symmetry lemma enters the trusted base | **value is Bravyi et al.**; confirmed exactly at MIP gap 0 by Cruz-Benito, Cross, Kremer, Faro (IBM), arXiv:2606.02418; reproduced by SAT in arXiv:2606.12445. A **machine-checked** proof is **also not ours** — LEAN-QEC's repository reports a completed `bv_decide` verification incl. kernel replay at commit `c73827d`, 2026-07-10. **No priority claimed.** What is ours: the certificate format, the symmetry-free variant, and the trusted base | `bb144/witness_{X,Z}.json`, `lower_X_K11_sym.json` (shipped), `lower_{X,Z}_K11.json` (proofs regenerable, see `qec-certificates/REGENERATE.md`), `duality.json` | as above |
| 20 | *(v0.2.0 strength; superseded by §5d.)* Certified `d_X >= 14` for BB [[288,12,18]] by a 2.94 GB LRAT proof — as of 2026-08-04, **the only machine-checkable lower bound on record for this code at any strength** (note, 2026-11-25: the sweep behind these words did not name Lean-QEC's `BB288.lean`, public since 2026-06-04, which states the lower bound 18 in Lean with four rank lemmas left as `sorry`; see row 20a), improving on the strongest quantity previously published *as a lower bound* (`d >= 11`, Chen–Jafari–Lai, arXiv:2606.12445, solver-asserted, no proof files in their repository) | the **value `d = 18` is Bravyi et al.'s**, asserted exactly by ILP without a checkable artifact. That `[14,18]` was **not** new information about the value | `bb288/lower_X_K13_sym.json` (proof regenerable), `witness_X.json`, `duality.json` | as above |
| 21 | An explicit ZX-duality permutation for each BB code, packaged as a ~15 ms checkable certificate | **the fact `d_X = d_Z` for BB codes is Bravyi et al.'s supplemental lemma.** Only the explicit permutation certificate is ours | `<code>/duality.json` + `duality_perm.txt` | `python3 qec-scripts/check_duality.py qec-certificates/<code>/duality.json` |
| 22 | Independent audit: 47/47 certificate checks passed, 0 failed; 5,459,315,046 bytes (5.08 GiB) of LRAT replayed **in pure Python**, 79 MB peak RSS; all five BB parity-check matrices rebuilt **byte-identically** from the published construction; 182/182 manifest SHA-256 entries matching; 11/11 negative controls rejected; six codes cross-checked by brute force | **ours** (an auditing agent acting as an independent re-checker; until 2026-11-17 this cell said "a separate agent instance with no access to the pipeline", which the report does not record) | `INDEPENDENT-VERIFICATION.md` | re-run the checkers; the report lists every command |

### 5b. Explicitly **not** claimed

- **Any distance value.** Every value certified here was already published. The BB codes and their distances are Bravyi, Cross, Gambetta, Maslov, Rall and Yoder's (Nature **627** (2024) 778 / arXiv:2308.07915), computed there by the MIP method of Landahl, Anderson and Rice (arXiv:1108.5738).
- **Priority for machine-checked quantum distance proofs.** That is LEAN-QEC's (arXiv:2605.16523), and their repository reports the gross code completed at commit `c73827d`, 2026-07-10 — before this write-up was finished.
- **That `d < 18` for [[288,12,18]].** At v0.2.0 our `d_X >= 14` was a lower bound four short of the standing literature value, and the shortfall was a limitation of our encoding, not evidence against `d = 18`. (v0.2.1 closed the gap; see §5d.)
- **The `d_X = d_Z` duality fact for BB codes.** Bravyi et al.'s lemma.
- **`k`.** The code dimensions are recomputed, not certified (though side condition (c) pins the logical dimension implicitly, and the audit recomputed every `k` independently).
- **A defect-free corpus.** Four defects are reported verbatim in §8 of the paper — one of them, D2, fixed in this release; the other three, including a latent soundness hole in an unexercised checker branch, were not. That hole (D4) was fixed on 2026-11-17 (until then this bullet ended "are not").

### 5c. Known gaps in this snapshot

1. `bb288/duality.json` was generated **after** the audit closed. It passes `check_duality.py` and its permutation was independently re-verified, but it is not among the audit's 47 checks and not among `manifest.json`'s 182 hashes.
2. `manifest.json` covers the full 182-file audited corpus, including four proofs (79 MB–646 MB compressed) that are too large for git and are **not** in this repository. `qec-certificates/REGENERATE.md` gives the exact CaDiCaL invocation, expected byte count, and expected SHA-256 for each.
3. The shipped `check_lower.py` was 488 lines through v0.17.0, and is 490 since the D4 fix of 2026-11-17; the auditor read a 419-line version. The difference is an optional totalizer cardinality encoding that **no certificate in this release selects**. See Remark 4.1 of the paper.
4. `run_all.sh` still expects a `tools-drat-trim/lrat-check` binary that is not vendored (defect D3). The pure-Python path needs nothing but CPython and is the one every number in the paper reports.

### 5d. The v0.2.1 update (2026-08-06): current Part B strengths

v0.2.1 added a fourth checker, `qec-scripts/check_prof.py`, and the
profile-normalisation (`prof`) certificates it checks. The rows below supersede
row 20 of §5a and the `d < 18` bullet of §5b; every other §5a row stands.

| # | Claim | Origin | Certificate / artifact | Re-run |
|---|-------|--------|------------------------|--------|
| 20a | Certified `d([[288,12,18]]) = 18` **exactly**, with replayable artifacts and two lemmas proved on paper (Lemma P and Lemma S), with no admitted step (until 2026-11-17 this cell said "the first machine-checkable determination of this distance on record"; Lean-QEC's `BB288.lean`, public since 2026-06-04, states the lower bound in Lean with four rank lemmas left as `sorry`). Lower: the `prof` ladder (`K = 14` excludes weight `<= 14`; `K = 16` excludes weight exactly 16) with Lemma P and Lemma S. Upper: the weight-18 witness. `d = d_X`: the shipped duality certificate | the **value `d = 18` is Bravyi et al.'s**, asserted exactly by ILP without a checkable artifact. This **confirms** their value and does not correct it; **no distance value is claimed**, only a replayable determination of it. Lemma P is **Okada–Kasai's** (arXiv:2607.14091 §V-A); the `prof` symmetry break is an instance of lex-leader breaking (Crawford–Ginsberg–Luks–Roy, KR 1996) | `bb288/bb288_prof_K14.json` (48 MB proof ships), `bb288_prof_K16_exact.json` (310 MB proof regenerable, `REGENERATE.md` item 5), `witness_X.json`, `duality.json` | `python3 qec-scripts/check_prof.py qec-certificates/bb288/bb288_prof_K14.json` |
| 20b | Certified `d_X >= 16` for BB [[360,12,≤24]] — with the ZX-duality lemma for this code, `16 <= d <= 24`. **The only new distance information in the update** (since then d = 24 has been reported by others, see the paper, §1.4, noted 2026-11-17). Correction, 2026-11-25: through v0.17.0 this row said that no lower bound of any kind had been reported for this code; lower bounds of 11 (Chen, Jafari and Lai, solver-asserted at a timeout) and of 6 (a theorem of Symons, Rajput and Browne) were on record, see the paper, §6.4 | the upper bound `d <= 24` is **Bravyi et al.'s** Table 3 value, cited and not certified here; the lower bound is ours, by the same method as 20a | `bb360/bb360_prof_K14.json` (`d_X >= 16`), `bb360_prof_K12.json` (corroborates `d_X >= 14`) | `python3 qec-scripts/check_prof.py qec-certificates/bb360/bb360_prof_K14.json` |

**What the shipped artifacts alone replay**, on a fresh clone with nothing but
CPython: `16 <= d <= 18` at n = 288 (the `K = 16` proof is the one regenerable
step to `d = 18`), and `d_X >= 16` at n = 360.

**Not claimed, and specific to this update:**

- **That the shipped tree replays `d >= 16` at n = 360.** What a shipped `prof`
  certificate replays for that code is `d_X >= 16`. The passage to `d >= 16`
  rests on the ZX-duality lemma, verified for [[360,12,≤24]] in exact F₂
  arithmetic (both rowspace identities hold) but — unlike n = 288 — **not**
  shipped as a standalone `check_duality` certificate: `bb360/` carries no
  `duality.json`, no `duality_perm.txt` and no `HX.txt`/`HZ.txt`, and
  `check_prof.py` does not verify ZX-duality.
- **Independent-encoding corroboration at the decisive rung.** The weight-16
  exclusion that reaches 18 rather than 16 is proved only in the `prof`
  encoding; an independently structured encoding corroborates the ladder to
  `d_X >= 12`, and the retained symmetry-broken Sinz ladder reaches `d_X >= 14`.
- **Novelty of the `prof` encoding against automated symmetry-breaking tools.**
  It is characterised only against a lex-leader baseline over the same
  translation group; BreakID and satsuma were not installable here and no
  benchmark against them was run.
- **Audit coverage of these certificates.** The `prof` certificates and
  `bb288/duality.json` postdate the 2026-08-04 audit and `manifest.json`; they
  are not among the 47 audited checks or the 182 manifest entries. Each was
  replayed independently before release, and `check_prof.py` regenerates every
  CNF from the code's polynomial spec, so nothing rests on the shipped `.cnf`.

---

## 6. Parts C and D — release-boundary facts (added 2026-08-06)

Stated plainly, because an auditor of timestamps will notice it and the record should say it first:

- **Both Part C and Part D were committed together** in commit `7992c21` (2026-08-05), the commit tagged **v0.3.0**, whose commit message names only Part C. The entire Part D corpus (`qec1435-paper/`, the 43 pinned certificates, `qec1435-scripts/`, `SWEEP-RECORD-1435-2026-08-05.md`) is therefore already present in the v0.3.0 tag tree.
- Commit `229bf5e`, tagged **v0.4.0**, changed exactly one file: `.zenodo.json` (the deposit metadata for the Part D Zenodo record). The v0.3.0 and v0.4.0 tag trees are snapshots of the same night's tree and differ only in that file; the v0.4.0 commit message ("Part D … paper, 43 certificates, scripts") describes content that entered the history one commit earlier.
- Consequently the Zenodo archive of v0.3.0 (doi:10.5281/zenodo.21816010, the Part C record) also contains the Part D files, and **the external timestamp for Part D's claims begins at the v0.3.0 push/deposit of 2026-08-05**, not at v0.4.0. Nothing about either result changes; this section exists so that the mislabeled commit messages (which cannot be rewritten without rewriting public history) cannot be read as an attempt to blur dating.

---

## 7. Longevity of the record (added 2026-08-19)

A note on what this record's integrity does and does not depend on, for readers
auditing it years from now:

- **No signature dependence.** Nothing in any deposit relies on RSA, ECDSA, or any
  public-key construction for its integrity. Priority is carried by third-party
  timestamps (Zenodo/DataCite DOI metadata, public git history); content integrity is
  carried by SHA-256 digests recorded inside the certificates themselves. A future
  machine that breaks public-key cryptography breaks none of this: hash preimage
  resistance degrades only quadratically under known quantum attacks, leaving SHA-256
  far beyond reach.
- **Replayability is the deeper guarantee.** Every claim ships with a checker that
  recomputes it from the certificate alone, in exact integer or rational arithmetic,
  standard library only. Even if every hash algorithm were retired, the mathematical
  content re-verifies from scratch on any machine that can run the checker — the
  certificates are not attestations to be trusted but computations to be repeated.
- **Cross-platform replay is tested, not assumed.** As of 2026-08-19 the suite has
  been replayed on an operating system and CPU architecture never used by the
  authors (native Windows 11, x86-64), 7 of 10 parts on first contact and the
  remainder after two checker-portability fixes (commit fb02971) — the failures were
  in byte-level gates and a deliberately non-rigorous float comparison, never in the
  mathematics. The record of that replay, including verbatim failures, is preserved.

---

## 8. Part P: release-boundary facts (added 2026-12-02)

- Part P (v0.20.0) checks entries of another group's paper, arXiv:2607.04716. Its dated record is
  `nr-ldpc-paper/PROVENANCE.md`. The paper's submitting author was told of the first part of the results in
  private on 2026-11-10, before anything was public; that file gives the SHA-256 of the message body.
- The external timestamp of every value in Part P begins at the release of v0.20.0, not at the internal
  dates in that file.
- The table of 3GPP TS 38.212 that defines the codes is not stored in this repository. The part pins the
  SHA-256 of the 6 x 28 part it uses and ships the script that builds it from the standard's text.

---

## 9. Part Q: release-boundary facts (added 2026-12-02)

- Part Q (v0.21.0) checks one step of another group's document, the HQC specification, Version 5.1
  (2026/11/09). Its dated record is `hqc-dfr-paper/PROVENANCE.md`. The HQC team was told of the observation and of
  the messages in private on 2026-11-10, before anything was public; that file gives the SHA-256 of the message
  body.
- The external timestamp of every statement in Part Q begins at the release of v0.21.0, not at the internal
  dates in that file.
- v0.21.1 corrects Part Q after a review of the released files by Claude Mythos 5.2 (Anthropic) on 2026-12-03
  (UTC): the checks of `hqc-dfr-certificates/` are hardened and six statements are corrected; the certificates
  and the numbers are unchanged. The external timestamp of the corrected text begins at the release of v0.21.1.
- v0.23.0 revises Part Q: an upper bound for every message, three new certificates and runs on release v5.1.0
  of the HQC team's code, all made after the release of v0.21.1; the verifier, the two certificates of v0.21.1
  and their numbers are unchanged. The bracket and the text of the revision were drafted by Claude Mythos 5.2
  (Anthropic) and checked by Claude; `hqc-dfr-paper/PROVENANCE.md` dates each step. The HQC team was told of the
  results of the revision in private on 2026-12-09 (01:31 UTC), before its release; that file has the row, with
  the SHA-256 of the text and of its two attachments. The external timestamp of the revised text begins at the
  release of v0.23.0.
- The specification is not stored in this repository. The part cites it by its address and its SHA-256.

---

## 10. Part R: release-boundary facts (added 2026-12-04)

- Part R (v0.22.0) was built on 2026-11-27 as Part P, v0.20.0, and held. That label went to the 5G NR LDPC note
  (v0.20.0, 2026-12-02), so the package is released as Part R. Its certificates and scripts are byte-identical to
  the held build; section 4 of `ssm/note.md` gives the SHA-256 of the three certificates and of `check_ssm.py`,
  `checker2.py` and `tamper_test.py`.
- The external timestamp of every statement in Part R begins at the release of v0.22.0, not at the internal
  dates in the note.
- All reviews of the note were made by Claude (Anthropic), which also produced it: Claude Mythos 5.2 reviewed it in
  two rounds on 2026-12-03 (UTC), with the full reads of the literature listed in section 5.4 of the note, and checked the final text against the
  second round's findings on 2026-12-04. No independent mathematics review took place.
- The replay on GitHub-hosted runners (2026-12-03) ran on the held build; the certificates and scripts it checked
  are the ones released here.

---

## 11. Part S: release-boundary facts (added 2026-12-15)

- Part S was first published on 2026-12-09 at 10:00:28 UTC (the record's `created` time) as a stand-alone Zenodo
  record of type technical note, [doi:10.5281/zenodo.25005673](https://doi.org/10.5281/zenodo.25005673), version
  1.0, outside this repository's version line: the release of v0.23.0 was then staged against the state of this
  repository's main branch, and any other release before it would have broken that staging. The seven files of
  `k42/` are that record's files, byte for byte; the SHA-256 of `k42/SHA256SUMS` is
  7e7d89b2c1b706dc246e9170b57e1525079c50d2ac688eca6fe7219780a37a7e, as published in the record's description.
- The external timestamp of every statement in the seven files of `k42/` begins at that publication, not at the
  internal dates in the note or its README.
- The colouring was found in October 2026 by a SAT solver searching the colourings invariant under a group of order
  42 that acts regularly on the vertices; the search program is not part of the record. The colouring, the program
  and the note were produced with Claude (Anthropic), directed by the author.
- The checks after the build were made by Claude models (Anthropic) in separate sessions: two separate checks by
  Claude Opus instances that built none of the files they checked, both on 2026-12-09 (UTC), one of the record
  before it was published, which asked for eight corrections of text and suggested one more, and one of the patch
  that brought it into Certify, which asked for nine fixes; all were applied after each check. On 2026-12-10 (UTC)
  Claude Mythos 5.2 (claude-mythos-5-2, Anthropic) reviewed this integration once: it read the four text edits of
  the patch with their context, `k42/NOTE.md`, `k42/README.md`, `k42/SHA256SUMS`, `k42/check_k42.py`,
  `k42/K42_5col.txt`, the release instructions, the go record, the test log and the fixes of the second check, in
  copies with the author's name and contact replaced; it did not see `k42/NOTE.pdf`, `k42/SWEEP-RECORD.md` or the
  program that builds the patch, opened no source and ran nothing. Its verdict was FIX, with five points to
  correct, all in the Certify texts and the release instructions, none in the seven files of the record. A separate
  check by a Claude Opus instance on 2026-12-10 (UTC) confirmed the five points, by runs and at the sources, and
  refuted four of its doubts; the corrections that this check asked for were applied on 2026-12-10 (UTC) and were not
  checked again by a separate party. `k42/README.md` is a file of the record of 2026-12-09 and still says that no
  such review was made; that was true on that date. No human
  referee has read the note, and there is no formal proof.

---

## 12. Part T: release-boundary facts (added 2026-12-15)

- Part T was first published on 2026-12-10 as a stand-alone Zenodo record of type technical note,
  [doi:10.5281/zenodo.25034804](https://doi.org/10.5281/zenodo.25034804), version 1.0, outside this repository's version line. The files of
  `dcirc-certificates/` are that record's files, byte for byte, without 18 proofs, which stay in the record
  (217,465,357 bytes together), and with `dcirc-certificates/REGENERATE.md`, added here, which lists them; the SHA-256
  of `dcirc-certificates/SHA256SUMS` is 4fdcf5a4b4395a4abe8ef180dfb0ade918df62d6963ec1629a942e6d646889e8, as published in the record's description.
- The external timestamp of every statement in Part T begins at that publication, not at the internal dates of the
  note, its README or the staged version below.
- A staged version of this folder, never released, was prepared in October 2026; M. Kornstein's paper
  (doi:10.5281/zenodo.23762167) cites it. Its README said that a novelty audit had judged the [[108,8,10]] result new,
  that only upper bounds had been published for that code and that the X-basis file had no published distance
  computation. That wording is withdrawn: as of 2026-12-09 (UTC) F. Pan's tropidist states the values of all six
  files on the same bytes, and C. Crocker and M. Kornstein give 8 for [[108,8,10]]. Its checker (SHA-256
  986f700c255beea37593fd1c39c12327aabed1148953cb88331ca52ed1b16e15) accepted a forged manifest whose listed projected
  sets are not all projected logical sets; the released checker
  (8cef810318e06759deabd70023eaaf2df57d53a2c1fd63332e2c2e4fbab5f8e8) rejects it. The six manifests are unchanged.
- The witnesses were found by SAT searches over the detector error model, the listed projected sets by enumerating
  every model of each projected ladder step with pysat, and the proofs by CaDiCaL with LRAT output, trimmed and
  compressed; none of these programs is part of the record. 18 proofs were regenerated in November 2026 from the same
  formulas; 17 of them are byte-identical, as uncompressed LRAT, to the proofs first produced, and the checker replays
  every shipped proof.
- The checks after the build were made by Claude models (Anthropic) in separate sessions: on 2026-10-14, an
  independent check by a separate agent that had not read the search code, with its own detector error model,
  enumeration and proofs; the reviews of the staged checker that `dcirc-certificates/README.md` lists; on 2026-12-09,
  a re-run of every program in a fresh folder; on 2026-12-10 (UTC), one separate check by a Claude Opus
  instance that built none of the files, and, on the same day, a review by Claude Mythos 5.2 that read the record and
  ran nothing (verdict FIX, with three must-fix points, all in the texts), each of whose findings a separate Claude
  agent checked by runs and against the sources. The corrections were made after these checks and were not checked
  again by a separate party. Part T has no FIXLOG; its record of runs and checks is in `dcirc-certificates/README.md`.
  A replay on a second machine and a human review were not made: no human
  referee has read the note, and the reduction lemmas are pen-and-paper arguments, not formal proofs.

---

## 13. Part U: release-boundary facts (added 2026-12-15)

- Part U was first published on 2026-12-10 as a stand-alone Zenodo record of type technical note,
  [doi:10.5281/zenodo.25070833](https://doi.org/10.5281/zenodo.25070833), version 1.0, outside this repository's version line. The files of
  `ml-d3-certificates/` are that record's files, byte for byte; the SHA-256 of `ml-d3-certificates/SHA256SUMS`, as
  published in the record's description, is
  e4f22c73e84651703c52184126eba2769d57e64057d78a9d25f71882011c4510. The two files of `ml-d3-certificates/partK/` are byte-for-byte copies of the files of the same names in
  `wedge2-certificates/` (Part K, unchanged since v0.11.0).
- The external timestamp of every statement in Part U begins at that publication, not at the internal dates of the
  note or its README.
- The claim files were written by a program that is not part of the record; the checker recomputes every value field of
  them from the mechanism lists and compares every text field with a fixed text. Part U has no FIXLOG; its record of runs and checks is in
  `ml-d3-certificates/README.md`.
- The checks were made by Claude models (Anthropic) in separate sessions: a second program written apart, by an agent
  that did not open the first, with the same values under four Python versions; on 2026-12-10 (UTC), one
  separate check by a Claude Opus instance that built none of the files. The corrections that check asked for were made
  after it and were not checked again by a separate party. A review by Claude Mythos 5.2 (model claude-mythos-5-2,
  Anthropic) was made on 2026-12-10 (UTC) by reading, with nothing run, verdict FIX; a separate Claude agent
  checked each of its findings by runs and against the sources; the corrections, which include a stricter checker and
  32 more tamper cases, were made after these checks and were not checked again by a separate party. A replay on a
  second machine and a human review were not made.
