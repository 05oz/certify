# Build-and-verification log: the HQC note, 2026-11-10 to 2026-12-02

Target: the note `hqc-dfr-paper/note.md` (and `note.pdf`), the certificates and programs of
`hqc-dfr-certificates/`, the dated records `hqc-dfr-paper/PROVENANCE.md` and
`SWEEP-RECORD-HQC-DFR-2026-11-17.md`, and the patches to the shared files of the repository.

The note claims: (A1) the step from Section 6.1 to Section 6.2.2 of the HQC specification, Version 5.1
(2026/11/09), does not, as written, establish the delta that Theorem 6.4 uses; (A2) the tie rule of FindPeaks;
(A3) Lemma 1, the loss probability a/127 of an exact two-way tie; (A4) the two messages and their code symbols;
(A5) an exact example in which the event of Equation (9) depends on the message; (A6) the certified lower bounds
for HQC-1 and HQC-5 with their three conditions; (A7) why this does not bound delta; (A8) honest use. Nothing
else. No novelty, no attack, nothing about implementations. Kinds of evidence and second routes: builder's
ledger, kept with the release candidate (`CLAIMS.md` in the build folder).

Every entry below that corrected a claim ends with its propagation check (PROTOCOL 14.1): the superseded phrasing
was searched for in this directory, in `hqc-dfr-certificates/`, in `SWEEP-RECORD-HQC-DFR-2026-11-17.md` and in the
four patches to the shared files; the hit count is recorded. A quotation of the superseded phrasing inside this
file is not counted.

## Primary-source fidelity

- The specification: `hqc_specifications_v5.1.pdf`, 2,027,078 bytes, 72 pages, SHA-256
  45be0bc16b6a44836a5f6d9f7bafbaf39e368d0bceac6aa1fea64d1320471b2f, the edition of 2026-11-09 (Last-Modified
  Mon 09 Nov 2026 14:39:03 GMT, unchanged on 2026-11-17). Its `pdftotext -layout` text (poppler 26.10.0) is
  byte-identical to the text the certificates and the 11-11 reviews used (SHA-256 0c0497c7...ce6a74). Read in
  full on 2026-11-17: Sections 3.5 to 3.7, 4.1, 6.1 and 6.2, the changelog and the reference list.
- Parameters and generator polynomials: transcribed twice (in `verify_hqc_lb.py` on 2026-11-11, in
  `tie_rule_check.py` on 2026-11-17); both compare the polynomials with the product of (X + alpha^i), and the
  second compares its transcription of the parameters with the certificates.
- The reference implementation: `src/ref/reed_muller.c` of release v5.1.0 (local copy of 2026-11-10, SHA-256
  944cd1fc...bd24), read in full; not compiled, not run.
- Drucker, Gueron, Kostic and Persichetti (2021): the copy in the NSF Public Access Repository,
  saved on 2026-11-10, read in full on 2026-11-17 (Definition 2.1, Definition 2.2, Proposition 2.3, Corollary 2.4
  are cited).

## Verification (this build, 2026-11-17)

- The certificates, the verifier, `check_all.sh` and the tamper script are byte-identical to the files of
  2026-11-11 (SHA-256 recorded in `hqc-dfr-certificates/SHA256SUMS`).
- From a clean copy, three times (11:49, 12:16 and 12:32 EST; the last with the final files): `check_all.sh` under
  CPython 3.15.2; the self-test and both verifications under CPython 3.14.7 and 3.9.6; `check_all.py` under all
  three; the tamper battery (23 changed certificates rejected, 2 unchanged accepted; the 23 changed files
  byte-identical to those of 2026-11-11); the rebuild of both certificates from `build/config_*.json` (equal except
  the build times under `info`). Logs of the third replay: `hqc-dfr-certificates/logs/`.
- `tie_rule_check.py`, new: 24 checks, all PASS under the three interpreters.
- Second program for the example of A5: the builder's anchor, using the ports inside `verify_hqc_lb.py` with
  another error pattern and another set of blocks, gives the same outcome (16 and 30 wrong blocks; none for the
  all-zero message). Not shipped.
- IP boundary: every shipped program was compared with the private method tree (Mac copy, 58 source files; the
  SSD copy was not mounted during the build, and Engine 2 found its 58 source files byte-identical to the Mac
  copy later the same day): only boilerplate is shared, the longest common run is two lines.
  The Engine 2 referee repeated the comparison on 2026-11-17 with the SSD mounted, against the SSD copy of the
  method (58 source files) and against the program's unreleased HQC work of 2026-08-05 on the SSD: boilerplate
  only, longest common run two lines. `tie_rule_check.py` against `verify_hqc_lb.py`: 26 of 298 counted lines
  alike (the final file; the builder's scan of an earlier draft counted 290), the longest run four lines (the
  rows of the generator matrix and FindPeaks with the specification's own variable names); it does not import the
  verifier.

## The second route for the bound (record; not in this repository)

On 2026-11-11, 17:43 to 18:45 EST, a review session that did not write the verifier read it in full and
recomputed both values with its own standard-library code, in floating point: the Model 2 law forward (Equation
(8), then t_1 + t_2, then + e, then truncation), D(u) by its own dynamic programme under BSC(69/200) with adaptive
windows, Dn by normalising the numerators of Equation (8), the Reed-Solomon codewords by polynomial division with
the generator parsed from the specification's text, and T1, B1, Q2 by other sums checked by enumeration for
h = 1 to 4. Results: 8.994380525917e-39 = 2^-126.386171779 (HQC-1) and 1.180819165060e-77 = 2^-255.548675264
(HQC-5), 1.670e-7 and 1.715e-7 bits above the certified L; a second configuration per set agreed to 5e-12
relative. Its Model 2 law of the truncated weight for HQC-1 has mean 6093.112 and variance 2980.866 (Table 15 of
the specification: 6093.1 and 2980.9). It also compared the per-block lower bound with its own simulation of the
pseudocode at 67 points (none inconsistent) and wrote five tampered certificates (all rejected). Verdict: accept
with wording fixes; no defect touches the bound. The code is `ref_indep.py` of the review folder of that day
(SHA-256 970f70fb...a001); it reads the specification text from a local path and is not packaged, so it is not
shipped. Run times 337 s (HQC-1) and 165 s (HQC-5).

## Decisions

### Before the certified computation (2026-11-10)

**H-1. The fixed-message figures of 2026-11-10 are estimates, not bounds.** The first draft of the private message
gave values for fixed messages as if they were bounds. The referee of the second round (11-10) required the label
"model-based estimates, not proofs" (Model 2 with Monte Carlo inner failure rates). The sent text carries it. The
note gives none of these estimates.
Propagation: "simulation-based estimate of the true" 0 hits. The word "estimate" does not occur in the note;
`PROVENANCE.md` uses it three times, for the values of 2026-11-10 labelled as estimates, and the sweep record
three times, quoting other people's words.

**H-2. Repairs that do not repair.** The first draft offered three repairs: state delta for the worst message;
rest the proof on a correctness notion that needs only the average; mask the Reed-Solomon symbols. The referee
of the second round found that every published correctness notion read keeps a maximum over messages; the second
and third were dropped. The note poses the two remaining ways as a question (7.4), without numbers.
Propagation: "correctness notion that needs only" 0 hits; "mask the Reed-Solomon" 0 hits.

**H-3. "Since you are revising this part now".** The outbound gate of 2026-11-10 found no public sign that the HQC
team was revising Sections 6.1 or 6.2.2; the clause was removed from the message.
Propagation: "revising this part" 0 hits.

**H-4. "about two bits above" and "Three independent implementations".** The gate of 2026-11-10: the values were
for example messages, not the worst message ("at least about two bits above"), and the three programs were all
the sender's ("Three separately written programs of mine"). The note states neither the estimates nor the claim
about the worst message.
Propagation: "about two bits above" 0 hits; "independent implementations" 0 hits.

**H-5. The repair by the tie rule.** "a rule that depends only on the error pattern" is not implementable as
written, because the decoder sees only y = c + e; the gate of 2026-11-10 replaced it by "a rule that depends on the
received word only through its syndrome". The note, question 7.4, uses that form and gives the one-line reason
that the factor 1/2 then holds for every message.
Propagation: "depends only on the error pattern" 0 hits.

**H-6. The subject line.** "the failure rate of Tables 8 and 16 is an average over messages" became "Section 6.1
bounds a uniform message": Table 16 is a bound for a uniform message, not an average.
Propagation: "average over messages" 0 hits. ("on average" occurs once in the note, for the factor 1/2 averaged
over a uniform byte, which is exact.)

**H-7. "run as your bound".** Replaced in the message by "with the bound of Proposition 6.1.4 in place of the
measured rates". The note does not state the reproduction of Table 16.
Propagation: "run as your bound" 0 hits.

### The certified computation and its reviews (2026-11-11)

**H-8. Scope narrowed before the build (phase-2 referee).** Certifying Table 16, or the bound with every tie
counted as a failure, would have decided nothing: floating-point values already settle them with margins far
above any rounding error, and an upper bound above a claim never shows that the claim is false. The certified
object became a lower bound, inside Model 2, on the probability of the event of Equation (9) for the two messages
already sent. HQC-3 cannot be decided by such a bound (its floating-point bracket contains 2^-192).
Propagation: no superseded sentence exists in this directory.

**H-9. F is not decryption failure (review D1, fix F1).** The first README placed Pr[F] next to Table 8's "DFR"
without saying in the same place that F is not decryption failure. Now every statement of the bound names F, the
event of Equation (9), and says that the probability of a wrong output of HQC-PKE.Decrypt is at most Pr[F] and is
not bounded from below. In the note: section 4 (the setting), section 5 ("What it does not show about delta"),
the abstract ("We do not bound decryption failure").
Propagation: "are the bounds printed in Table 8" 0 hits; "DFR(m)" 0 hits. "DFR" occurs only as the name of the
column of Table 8.
2026-11-17, fix stage: the abstract no longer says "We do not bound decryption failure"; see H-36.
2026-12-02, fix pass: "DFR" also occurs in the file name of the sweep record (advisory A-8), and now in the
title of [BDMPRW25] and in the statement quoted in section 6 of the note; see H-45.

**H-10. The quotation of the proof of Theorem 6.1, and the parity-block example (review D2, fix F3; outbound gate
fix R2).** The quotation is now exact ("the bounded-distance decoder of the Reed-Solomon code fails if and only if
more than t1 inner blocks fail"), and the case in which RS.Decode still returns the right message inside F is a
possibility ("may"), not an example that always holds. The docstring of the verifier was corrected on 2026-11-11
(line 30).
Propagation: "wrong blocks are all parity blocks" 0 hits; "Reed-Solomon decoder fails if and only if" 0 hits.

**H-11. Pairwise meets (review D3, fix F4).** "any two of x_k, ~x_k, x_l, ~x_l meet in d/2 positions" is false for
x_k and its complement, which are disjoint. Corrected to "each of x_k and its complement meets each of x_l and its
complement (k != l) in h positions" in the README and in the detail string printed by the verifier (line 291;
printed only, not part of any decision).
Propagation: "any two of x_k" 0 hits.

**H-12. What the verifier checks on the Hadamard transform (review D4, fix F5).** The claim that the verifier
checks by computation that every Hadamard coefficient equals the distance minus d was too strong: it checks the
linear stages on the 128 unit vectors, and the rest follows by linearity and the correction of index 0. The
README says so; `tie_rule_check.py` now also checks the identity directly on 200 random words per multiplicity.
Propagation: "the 128 unit vectors suffice" 0 hits.

**H-13. The cost of the windows (review D5, fix F6).** "about 1.3e-7 bits (HQC-1)" became "about 1.7e-7 bits for
each set" (realized: 1.67e-7 and 1.72e-7 bits against the review's floating-point values).
Propagation: "1.3e-7" 0 hits.

**H-14. Status (review D6, fix F2; outbound gate D7, fix N5; final gate).** "proven" without qualifier became
"verifier run on the build machine only; PROTOCOL Step 6 second-machine replay open". The follow-up drafted for
2026-11-20 says "So far the verifier has run only on my own machine." The note says "So far the verifier has run
only on the author's own machine, under CPython 3.9, 3.14 and 3.15"; the certificate README and the README patch
say the same; the release checklist keeps the replay open.
Propagation: "Status: DRAFT" 0 hits. "second machine" occurs twice in the certificate README (section 7), as
open; the README patch says "So far the verifier has run on one machine only".

**H-15. A rounding statement (outbound gate D1, fix N1).** A draft said that the 10 November message rounded the
HQC-5 estimate -253.651 to 2^-253.6; -253.651 rounds to -253.7, and the message's 2^-253.6 is the rounding of
-253.627, the value of another 11-10 program. The note gives no estimate.
Propagation: "rounded as about 2^-125.3" 0 hits; "253.6" 0 hits.

**H-16. Which decoder the bound covers (outbound gate D2, fix FU1).** "The one further condition is that the
reference decoder breaks ties as the pseudocode states" made the bound read as covering the reference decoder
whenever its ties match; any other difference (for example the order of the Hadamard coefficients) would not be
covered. Now: the computation uses the decoder of the pseudocode of Section 3.5; the reference implementation
was not run. The note's condition (iii) and "What would overturn the values" name both differences.
Propagation: "one further condition" 0 hits.

**H-17. "not a lower bound on the probability that decryption returns" (outbound gate D3, fixes FU2 and N2).** Read
literally it says that L exceeds that probability, which is not shown. Now: no lower bound on that probability is
given, and it is at most Pr[F].
Propagation: "not a lower bound on the probability" 0 hits; "is not a bound on" 0 hits.

**H-18. Run time (outbound gate D4, fix FU3).** "under a minute for both sets on a laptop" claimed more than was
measured. The note now says "on the author's laptop it takes about half a minute when the machine is idle" (final
replay of 2026-11-17: 29.7 s to 34.5 s for `check_all.py`); the certificate README gives the measured times and the
range of 2026-11-11 (HQC-5 alone from 17.2 s to 71 s with the machine busy).
Propagation: "under a minute" 0 hits.
2026-11-17, fix stage: the note no longer says "when the machine is idle"; see H-32.

**H-19. "as it must" (outbound gate D5, fix N3).** A Monte Carlo estimate is not forced to lie above a lower
bound. The note does not compare estimates with L.
Propagation: "as it must:" 0 hits. "as it must" occurs in `tie_rule_check.py` and in the three `check_all.py` logs
that print its control line, where an enumeration with the opposite tie rule must give (15 - a)/15; that outcome is
forced, so the phrase is right there.

**H-20. "every rounding downward" (outbound gate D6, fix N4).** The upper end of the enclosure of the denominator
Dn is rounded up; every rounding lowers L, but not every rounding is downward. The note and the README say "every
rounding in the direction that lowers L". The certificates' `info.notes` text, written on 2026-11-11 and not
checked by the verifier, still says "every rounding goes down"; it is left unchanged so that the certificates stay
byte-identical to the files that were verified and reviewed, and the certificate README (section 8) discloses it.
Propagation: "every rounding downward" 0 hits; "rounding goes down" 4 hits: the `info.notes` field of the two
certificates and the `notes` field of the two configurations they were built from (left unchanged, so that a
rebuild still gives the shipped certificates). Section 8 of the certificate README discloses them.

**H-21. The README bullet on the review (outbound gate D8, fix R1).** "A referee pass ... has not been done" was
corrected on 2026-11-11 after the pass. The certificate README of this directory was rewritten for the release and
describes the review in section 6.
Propagation: "(PROTOCOL 17) has not been done" 0 hits.

### This build (2026-11-17)

**H-22. Lemma 1 states its conditioning event and its hypothesis.** The message of 2026-11-10 said that a block
"whose byte has low 7 bits equal to u loses a two-way tie with probability u/127 in your error models". The note
states the event (the codeword sent and exactly one other codeword at minimal distance), the weight range (j < d,
where the all-ones word cannot be the partner), and the hypothesis on the error law (invariance under the
permutations p -> A p, which holds when the error is uniform given its weight, as in Models 1 and 2), and proves
the lemma. `tie_rule_check.py` checks it by enumeration on four small codes, with a control.
Propagation: "in your error models" 0 hits; "loses a two-way tie with probability" 0 hits (the note says "loses an
exact two-way tie with probability a/127" in its abstract, with the hypothesis "in the specification's error
models", and states the lemma in full in section 3).

**H-23. Translation invariance: what is shown.** The message of 2026-11-10 said that Section 6.1.4 assumes a
translation-invariant decoder "and with this tie rule it is not". What the files show: the inner decoder
dRM.Decode is not translation invariant (one error pattern, two bytes), and the event F of Equation (9), as a set
of errors, depends on the message (one error pattern, two messages and the all-zero message). Whether C.Decode as a
whole is translation invariant depends on RS.Decode beyond t1 errors, which was not computed. The note claims the
first two only.
Propagation: "with this tie rule it is not" 0 hits; "translation invariant" occurs in the note for dRM.Decode
(section 3, twice) and for the specification's assumption (section 2); in the Zenodo description for "the
inner decoder". Question 7.4 describes the property without naming it.
2026-12-02, fix pass: "translation invariant" now also occurs in section 2, step 4 (the specification's own
sentence, quoted) and in section 6 (the premises of other analyses); question 7.4 still describes the
property without naming it, also for the decoder of HARE; see H-41 and H-44.

**H-24. Values kept out of the note.** The Monte Carlo estimates of 2026-11-10 (for the fixed and for a uniform
message), the reproduction of Table 16, and the values with every tie counted as a failure are estimates from
programs that are not in this repository, so the note does not state them. The HQC-3 bracket (one program,
floating point) and the heuristic share of question 7.2 appear only in the Questions, with their labels.
Propagation: "2^-125.3", "2^-130.8", "2^-122.1", "2^-127.9", "193.0" and "253.6": counts in the table at the end
of this file.

**H-25. A truncation, not a rounding.** L1 = 8.99437...e-39 rounds to 8.9944e-39, which is larger than L1. Every
decimal lower bound in the note, the README and the patches is truncated: L1 >= 8.9943 x 10^-39, L5 >= 1.1808 x
10^-77, L1/2^-127 >= 1.5303, L5/2^-256 >= 1.3672; log2 L is given "to four decimals" (rounded to nearest), never
as an inequality. `build/NOTE-NUMBERS.txt` of the build folder recomputes each from L_num.
Propagation: "8.9944" 0 hits.

**H-26. Drafting corrections in this build.** Three sentences of the first draft of the note were wrong or not
traceable and were changed before any review: "new in version 5.1" for Section 6.1.5 (true, by the text of
Version 5.0, but that text is not cited by the note; removed); "written by a reviewer" for the separate
floating-point computation of 2026-11-11 (it was a review session; now "written in a review session that had not
written the verifier"); "d(.,.)" for the distance next to the scalar d (now "dist(.,.)"). Two more came from
building the PDF: the other nearest codeword in the proof of Lemma 1 was written "c*", and two asterisks made
the text between them italic in pandoc (GitHub would do the same); it is now c_o. And a minus at the end of a
line of the PDF was taken by pdftotext as a hyphen, so the text comparison failed; "(15 - a)/15" is now written
"(15-a)/15". After both, the text of `note.pdf` equals `note.md` token by token.
Last, the docstrings of `tie_rule_check.py` and `check_all.py` opened with a double hyphen used as a dash; they now
use a colon, `SHA256SUMS` was regenerated, and the final replay (12:32 EST) ran on the edited files.
Propagation: "new in version 5.1" 0 hits; "written by a reviewer" 0 hits; "c*" 0 hits in `note.md`; " -- " 0 hits
in the two new programs (the verifier's docstring keeps its double hyphen; the verifier is not edited).

**H-27. A check that could not fail is not a check.** The first run of `tie_rule_check.py` reported a failure of
the Lemma 1 enumeration on RM(1,3) x1. The cause: that code has no exact two-way tie below weight d (every pair of
positions lies in three words of weight 4), so the check had no case. RM(1,3) x1 was replaced by RM(1,2) x3 and
RM(1,2) x4, and a control was added in which the opposite tie rule must make the statement fail. Not a claim
correction; no propagation needed.

### Engine 2, first round, and its fixes (2026-11-17)

The candidate as staged at 12:37 EST was reviewed by two sessions that wrote none of it: a verifier (stages V1 to
V5; verdict FIX, required changes R1 to R9) and an adversarial referee (stage V6; verdict ACCEPT-WITH-FIXES,
defects D1 to D17). Neither found an error in a number, a certificate, a program, Lemma 1 or the reading of the
specification. A separate fix stage applied their text changes from their two proposed diffs on 2026-11-17; where
both rewrote the same sentence, the stricter form was taken and is named below. Every count below is over the same
files as the table at the end of this log.

**H-28. Engine 2 corrections (verifier R1 to R9).** Six sentences were false as written (R1 to R4, R7, R8), and two
propagation lines of this log and one line of the README patch did not match the files (R5, R6, R9).
- R1. Section 3 said that the repository checks the example of Equation (9) "with two programs and two choices of e
  and of the blocks"; the second program, the builder's anchor, is not shipped (Verification, above). Now:
  `tie_rule_check.py` checks the example, the verifier checks the decoding of one such block with another pattern
  of the same kind, and both recompute the low 7 bits of every symbol.
- R2. Section 4: "agreed with L to 1.7 x 10^-7 bits for both sets; that code is a record in `FIXLOG.md`". The HQC-5
  difference is 1.715e-7 bits, and this log holds the results, not the code. Now: "agreed with L to within 2 x
  10^-7 bits for both sets (1.67 x 10^-7 and 1.72 x 10^-7 bits); its results are recorded in `FIXLOG.md`, and its
  code is not part of the repository" (H-32).
- R3. The box at the head of the note: "what is trusted" became "under which conditions, and what was not
  checked"; the certificate README states no trusted base (its sections 1, 5 and 7 state the rest).
- R4. The SHA-256 of the review session's code ends in a001, not a9c7 (measured; the manifest of 2026-11-11 gives
  the same value).
- R5, R6. The propagation lines of H-1 and H-14 now give the measured occurrences; for H-1 the sweep record was
  counted after this round's additions to it (three occurrences, not the two of the proposed text).
- R7. "The SSD archive ... was not mounted on 2026-11-17" and "not reachable on 2026-11-17" were true only during
  the build. The SSD was mounted later the same day; Engine 2 compared its copy of the method with the Mac copy and
  read the folder of the unreleased HQC work of 2026-08-05 (sweep record, section 0; Verification, above).
- R8. PROVENANCE said that Drucker, Gueron, Kostic and Persichetti give delta-correctness "only when" failure does
  not depend on the message; their Proposition 2.3 and Corollary 2.4 give the "if" direction. Now "when ... (a
  message-agnostic scheme)", as in the note.
- R9. The README section stated the a/127 law without its hypothesis; it now says "in the specification's error
  models", as the note does (H-22).
Propagation: "two programs and two choices" 0 hits; "agreed with L to 1.7" 0 hits; "agrees to 1.7e-7" 0 hits (the
row of Nov 11 in PROVENANCE said "agrees to 1.7e-7 bits" and was changed as in R2); "that code is a" 0 hits; "what is
trusted" 0 hits; "970f70fb...a9c7" 0 hits, here too; "was not mounted on 2026-11-17" 0 hits; "not reachable on
2026-11-17" 0 hits, here too; "only when decryption failure" 0 hits; "a/127, so the failure" 0 hits.

**H-29. The titles name the event (referee D1 and D16).** The titles read as a certified lower bound on the failure
rate, which section 5 disclaims: the note's, the certificate README's, PROVENANCE's, the Zenodo title (the permanent
record of the DOI), the README heading and layout label, and the CITATION.cff message, title list and version
comment. Each now names the event: a certified lower bound in Model 2 on the probability that more than t1 inner
blocks fail. In the PROVENANCE title the referee's diff kept "the failure rate of HQC v5.1 for fixed messages",
which the referee's own list of superseded phrases names for that title; it was removed as in the other titles.
`note.pdf` was rebuilt with the new title, which is now also its Title metadata (D16). The ePrint title, in notes
outside this directory, was not changed here.
Propagation: "a certified lower bound for two fixed messages" 0 hits; "the failure rate of HQC v5.1 for fixed
messages" 1 hit, the title of the sweep record, where it names the subject of the search (kept, as the referee
allowed); "a failure probability of the HQC specification" 0 hits; "failure rate for fixed messages in Model 2" 0
hits.

**H-30. Section 6.2.2 is right about the condition it writes (referee D4).** The note reported that Section 6.2.2
calls the failure condition independent of the message, and then showed a dependence, without saying that the
condition written there, a weight of the error above Delta, does not depend on m. The abstract, section 1 and
section 2 now say so, and say that Tables 8 and 16 bound another event, the one Equation (9) counts, which is not a
condition on the weight alone; with Delta as in Section 3.6, a weight of at most Delta is sufficient for correct
decryption. The abstract now has 168 words.
Propagation: no sentence was false. The shorter form "stating that the failure condition does not depend on the
message" remains in the README section and the Zenodo description (2 hits), where it reports the specification's
sentence.
2026-12-02, fix pass: advisory A-3 taken; both now carry the clause "which it writes as a condition on the
weight of the error", so the shorter form has 0 hits; see H-45.

**H-31. "by an assertion" (referee D5).** "Step 5 removes the maximum over messages by an assertion" became "Step 5
replaces the maximum over messages by that value, on the ground that the failure condition does not depend on m".
Propagation: "by an assertion" 0 hits.

**H-32. The second route and the run time (referee D6 and D7; verifier R2).** For the sentence on the second route
the referee proposed "lay 1.7 x 10^-7 bits above L for both sets; its results are recorded in `FIXLOG.md`, and the
code is not part of the repository". The verifier's form (H-28, R2) was applied instead, because it gives both
measured values; both remove "is a record in". "about half a minute when the machine is idle" became "about half a
minute": no recorded run was idle (29.7 s to 34.5 s at a load average of 4.2 to 5.4; certificate README, section 3).
This supersedes the wording that H-18 quotes as the note's.
Propagation: "when the machine is idle" 0 hits; "is a record in" 0 hits.

**H-33. Question 7.1 (referee D8).** "we do not know whether a codeword whose symbols all have low 7 bits 127
exists": both Engine 2 sessions decided this with their own programs (no such codeword for HQC-1 or HQC-5), so the
clause was deleted, and the note states nothing about it. "would bound it from above" became "bounds it from
above", which holds whether or not such a codeword exists.
Propagation: "we do not know whether a codeword" 0 hits; "would bound it from above" 0 hits.

**H-34. Question 7.3 names the HQC-3 message (referee D9).** "its message of the private notice" pointed at a text
that readers cannot see. The message is now printed (message[0] first), as it was sent on 2026-11-10; no property
of it is stated.
Propagation: "its message of the private notice" 0 hits.

**H-35. Question 7.4 (referee D12).** "dRM.Decode(c + e) = c + dRM.Decode(e)" added a codeword to a byte. Now: "the
codeword returned for c + e is c plus the codeword returned for e".
Propagation: "c + dRM.Decode(e)" 0 hits.

**H-36. The last sentence of the abstract (referee D13).** "We do not bound decryption failure" was loose, since
section 5 gives an upper relation. Now: "We give no lower bound on the probability of decryption failure itself".
This supersedes the quotation of the abstract in H-9.
Propagation: "We do not bound decryption failure" 0 hits.

**H-37. Dated records (referee D14 and D15).** The sweep record no longer says that no query contained the
mechanism of the note (one query was "HQC tie-breaking"); its row for [35] says that the abstract page was read and
the PDF was not; its list of what to read in full before release now has all eight items of the referee's gate
D2; a dated section 7 records the referee's reads. "26 of 290 counted lines" had been measured on a draft of
`tie_rule_check.py`; the final file has 298 counted lines, 26 of them shared and the longest run four (measured
again in the fix stage), and the comparison with the SSD copies is recorded under Verification.
Propagation: "No query contained a message, a value or the mechanism" 0 hits; "reference [35] | not reachable" 0
hits; "26 of 290" 0 hits.

**H-38. Names and register (referee D10 and D11).** The names Zémor, Véron and Güneysu are spelled as in the
specification (reference [HQC] of the note; Zémor also twice in the sweep record). The acknowledgments no longer
describe the program's own form of a note. Not claim corrections.
Propagation: "Zemor", "Veron", "Gueneysu" 0 hits; "the program's standing form" 0 hits.

**H-39. Not done in this round.** Two gates stay open. D2: the full reading of ePrint 2025/2259 (the specification's
[11]), 2025/2218 ([35]), 2026/656, 2026/461, 2025/648 and 2026/071, arXiv 2501.02626, and the posts of 2026 in the
pqc-forum thread "Update of HQC". D3: the replay of `check_all` from a clean copy on a second machine (PROTOCOL Step
6); after it, the sentences that say the verifier has run on one machine change. D17: the count of parts in the
PROVENANCE patch depends on the order of release and is set then. Not applied: the verifier's advisory items and
the referee's optional O1 to O4.

### Engine 2, final gate, and its fixes (2026-11-17)

The candidate with the first round's fixes was gated by a session that wrote none of it (13:46 to 14:24 EST;
verdict RED, two items). The gate found no error in a number, a certificate, a program, Lemma 1 or the reading of
the specification. It stopped the candidate on two text defects and gave the exact replacement for each, and it
recommended two of its advisory items for the same round (A-4, A-7). A separate session applied all four on
2026-11-17. None of them touches `note.md`, `note.pdf` or a file listed in `hqc-dfr-certificates/SHA256SUMS`.
Every count below is over the same files as the table at the end of this log.

**H-40. A false propagation line and a private path (final gate RED-1 and RED-2; advisory items A-4 and A-7).**
- RED-1. The propagation line of H-23 said that "translation invariant" occurs in the note "for the repair of
  question 7.4". It does not, and it did not before the first round's fixes either: the phrase occurs twice in
  section 3 (dRM.Decode) and once in section 2 (the specification's assumption), and question 7.4 describes the
  property without naming it. The line now says so.
- RED-2. Section 7 of the sweep record named the unreleased work of 2026-08-05 by its path in the program's
  private archive. It now calls it the program's unreleased note of 2026-08-05. The path is not repeated here.
- A-4 (verifier A4). Section 2 of the certificate README said that the last line `check_all.py` prints is the
  RESULT line, and also that the program "ends with the list of the longer runs it does not repeat". The three
  `check_all.py` logs in `logs/` show that list, a blank line, then the RESULT line. The sentence now reads
  "Before that last line it lists the longer runs it does not repeat." The docstring of `check_all.py` ("At the
  end this program lists the longer runs") is right as it stands: only a blank line and the RESULT line follow.
- A-7. The heading of section 1 of the sweep record ended with the name of an internal process in parentheses;
  it now ends at "verification of the reading".
Propagation: "for the repair of question 7.4" 0 hits; "ends with the list of the longer runs" 0 hits. The private
path, the name of the private folder at its start and the name of the internal process: 0 hits each, and none of
them occurs in this log. Counted on the raw text and with white space collapsed.

### Fix pass before the release (2026-12-02)

The candidate as delta-gated on 2026-11-17 (30 files, unchanged by hash on 2026-12-02) received the changes H-41 to
H-46 below in one round, made on 2026-12-02 by the session that prepares the release, from the reads of 2026-12-01
and 2026-12-02 (sweep record, section 8), from advisory items of the two gates of 2026-11-17, from the statement
quoted in section 6 of the note (H-42) and from the order of release (H-46). A session that made none of them ran
the delta gate (H-47). None of them touches a number, a certificate, a program or a file listed in
`hqc-dfr-certificates/SHA256SUMS`; `note.pdf` was rebuilt from the new `note.md`, and its text equals it.

**H-41. The sources that gate D2 asked for, read.** Section 6 of the note said of the specification's references
[11] and [35] that the note uses them as the specification states them and had not read them in full. Both were
read on 2026-12-02, with ePrint 2026/795, 2026/656, 2026/461, 2026/071, 2025/648 and 2026/544, arXiv:2501.02626
(on 2026-12-01) and arXiv:2603.20156, and the pqc-forum threads on HQC and FIPS 207; the sweep record, section 8,
says how fully each was read. None states the message dependence through the tie rule. The note now names [11] and
[35] as [BDMPRW25] and [MTV25] and says that both were read (section 6); quotes the specification's sentence that
attributes the assumption of a translation-invariant decoder to [11], and traces it there (section 2, step 4);
gives, in one paragraph of section 6, the premise on which the step rests in five analyses ([BDMPRW25], [MTV25],
[ABP26], [BPW26], [GLJ+26]), each with the place where it is stated; cites [BRW25] in the bullet of section 5 on
real errors; and adds the references.
Propagation: "have not read those papers in full" 0 hits; "cites neither paper" 1 hit, in the table of section 6
of the sweep record, which records the state of 2026-11-17 and now says that section 8 supersedes its first three
rows.

**H-42. A statement of the HQC team, quoted.** Section 6 of the note quotes one sentence, a personal communication
of 2 December 2026 from P. Gaborit, exactly as written, after a lead-in that names only the writer and the date.
No other words from the team's messages appear anywhere in this directory or in the patches. Source: the
author's mailbox; the message is not part of this repository.
Propagation: no sentence was false. The quoted sentence occurs once, in `note.md`, on a line of its own.

**H-43. NIST's stated plans.** A paragraph of section 6 gives the weights of section 4, NIST's statement that it
plans to adopt that change of parameters in the initial public draft of FIPS 207 and its question on the change
[Rob26], NIST's statement on testing the RMRS decoder [Per26], and that no draft had been published on
2 December 2026 (NIST CSRC, checked that day). The NIST messages are quoted where they are cited, and nothing is
concluded from them.
Propagation: no sentence was false.

**H-44. Question 7.4: a third way, in print.** The inner decoder of HARE [WTW+26, Algorithm 1] returns an erasure
whenever the two smallest distances differ by at most its threshold alpha >= 0, so every exact tie is erased, and
the decoder commutes with translation by a codeword; its analysis at the zero codeword [WTW+26, proof of Theorem 1]
then holds for every message. The note states this property and credits the decoder to HARE; it does not say that
HARE addressed the tie rule of the specification, which HARE does not discuss. "Which of the two ways, if either,"
became "Which of these ways, if any,".
Propagation: "Which of the two ways, if either" 0 hits.

**H-45. Advisory items of the gates of 2026-11-17, taken (final gate A-1, A-2, A-3, A-5, A-6, A-8; delta gate DG-1,
DG-2).**
- A-1. Section 2, step 5: "(page 64)" became "(pages 64 and 65)": Equation (14) and the sentence that the
  probability is the one analysed in Section 6.1 are on page 65. With that change the minus sign of
  "x r2 - r1 y + e" ended a line of the PDF, where pdftotext reads it as a hyphen (as in H-26), so "the weight of"
  became "the weight of the error"; the PDF text then equals the note again.
- A-2. Section 4 now gives the direction of the second route: its values lay 1.67 x 10^-7 bits (HQC-1) and
  1.72 x 10^-7 bits (HQC-5) above L (1.670e-7 and 1.715e-7, "The second route for the bound", above).
- A-3. The README section and the Zenodo description report the sentence of Section 6.2.2 with the clause of the
  abstract: the failure condition, which the specification writes as a condition on the weight of the error, does
  not depend on the message.
- A-5. The README layout block: "(23 controls)" became "(23 one-field tampers)".
- A-6. The copy of Drucker, Gueron, Kostic and Persichetti carries the journal's typeset header, so "accepted
  manuscript" became "the copy in the NSF Public Access Repository" in the note's reference list, in this log and
  in the sweep record.
- A-8. H-9 says that "DFR" occurs only as the name of the column of Table 8; it also occurred in the file name of
  the sweep record, and it now occurs in the title of [BDMPRW25] and in the statement quoted in section 6. H-9
  carries a dated line.
- DG-1 and DG-2. "Rows H-28 to H-38" became "Rows H-28 to H-40"; H-14 no longer ends with a label from the
  author's own list of decisions, which a reader cannot look up.
Propagation: "(page 64)", "agreed with L to within", "(23 controls)", "accepted manuscript", the decision label
that H-14 ended with, and "Rows H-28 to H-38": counts in the table at the end of this log.

**H-46. The labels (D17).** The 5G note was released first, as Part P (v0.20.0), on 2026-12-02. This note is
released as Part Q (v0.21.0); the patches to the shared files were rebuilt on the commit of v0.20.0, and the count
of parts in the PROVENANCE patch is seventeen.
Propagation: no sentence was false.

**H-47. The delta gate of the fix pass (2026-12-02).** A session that made none of the fix pass's edits gated it
and found no error in a number, a quotation, or a section or page cited; it stopped the release on four record
defects in shipped files and gave the replacement for each. The table at the end of this log still gave 2 hits
for H-30's superseded phrase, which has had 0 since advisory A-3 (H-45); the row now says 0, the heading of the
table dates the rows recounted on 2026-12-02, and the note on white space covers every row from H-28 on. The row
of Dec 1 and 2 in `PROVENANCE.md` said that the reads covered the sources that the sweep record of Nov 17 listed
as not read in full; three of those (Hofheinz, Hoevelmanns and Kiltz; Dawson and Sankoff; the comments on the
repository's issues) were not read, so the row now names the sources of the paragraph "Before release". The
reference [Per26] said that the message was read; the records hold the quoted passage and a search of the
thread, so it now says "The quoted passage read". Section 8 of the sweep record said that each source was saved
with its SHA-256; the forum threads were read as pages and not saved, so it now says "Each paper". `note.pdf`
was rebuilt from the new `note.md`, and its text equals it. Four of the gate's advisory items were taken in the
same round: the introduction of the fix pass now names all its sources, the statement of H-42 and the order of
release of H-46 included; H-45 describes the decision label of H-14 instead of quoting it; section 8 of the sweep
record says that some of the performance work, not all, was shared with the HQC team privately (issue 58 also
lists public items); and in the release tree the row of Dec 1 and 2 of `PROVENANCE.md` stands in its place in
time, above the release-day row. The gate also found no record of a release-day search of ePrint and arXiv; it
was made the same day, and section 8 of the sweep record and the release-day row of `PROVENANCE.md` now give it,
with the full text of ePrint 2026/2914 listed as not read.
Propagation: "listed as not read in full, and others" 0 hits; "The message read" 0 hits; "Each source was
saved" 0 hits; "on performance work that the issues say" 0 hits.

**H-48. The second delta gate (2026-12-02).** A session that made none of the edits of H-47 gated them. It found
the fixes and advisory items of H-47 applied as stated and its propagation counts right, and stopped the release on
two record defects in text of that round. Section 8 of the sweep record said that each paper was saved with its
SHA-256; the three papers of the release-day search were read at the abstract and not saved, so it now says that
each paper read in full or in part was saved, and that the ePrint PDFs of those papers were saved by the author.
The release-day row of `PROVENANCE.md` said that ePrint and arXiv had no paper since Nov 17 whose abstract concerns
ties, delta or the failure probability of a fixed message; the ePrint search covered the papers submitted from
Nov 16 on, not those submitted earlier and posted after the search of Nov 17, so the row now says what the searches
of Dec 2 found. Section 8 of the sweep record now dates that search "from 2026-11-16 on", as ePrint 2026/2914 was
received on 2026-11-16. The introduction of the fix pass now says that its one round made H-41 to H-46. None of
these changes touches `note.md`; the text of `note.pdf` is unchanged.
Propagation: "Each paper was saved" 0 hits; "no paper since Nov 17" 0 hits; "submitted after 2026-11-16" 0 hits.

## IP boundary

Public (staged): the certificates, `verify_hqc_lb.py`, `tie_rule_check.py`, `check_all.py`, `check_all.sh`,
`tamper/run_tamper_tests.py`, the two configurations, the logs, the note, this log, the dated records. All were
written for this finding (2026-11-11 and 2026-11-17); none derives from the private method (comparison above).
Not staged: the builder's floating-point studies of 2026-11-11 (numpy), the floating-point and Monte Carlo
programs of 2026-11-10, the review session's code, the builder's tools of 2026-11-17. The note does not describe
how the messages were found.

## Propagation counts (script output, 2026-11-17; the H-30 row and the rows from H-41 on, 2026-12-02)

Every text file of this candidate except this log, and the added lines of the four patches, 32 files in all
(the PDF is left out; its text equals `note.md`).

| decision | superseded phrase | hits | where |
|---|---|---|---|
| H-1 | "simulation-based estimate of the true" | 0 | none |
| H-2 | "correctness notion that needs only" | 0 | none |
| H-2 | "mask the Reed-Solomon" | 0 | none |
| H-3 | "revising this part" | 0 | none |
| H-4 | "about two bits above" | 0 | none |
| H-4 | "independent implementations" | 0 | none |
| H-5 | "depends only on the error pattern" | 0 | none |
| H-6 | "average over messages" | 0 | none |
| H-7 | "run as your bound" | 0 | none |
| H-9 | "are the bounds printed in Table 8" | 0 | none |
| H-9 | "DFR(m)" | 0 | none |
| H-10 | "wrong blocks are all parity blocks" | 0 | none |
| H-10 | "Reed-Solomon decoder fails if and only if" | 0 | none |
| H-11 | "any two of x_k" | 0 | none |
| H-12 | "the 128 unit vectors suffice" | 0 | none |
| H-13 | "1.3e-7" | 0 | none |
| H-14 | "Status: DRAFT" | 0 | none |
| H-15 | "rounded as about 2^-125.3" | 0 | none |
| H-16 | "one further condition" | 0 | none |
| H-17 | "not a lower bound on the probability" | 0 | none |
| H-17 | "is not a bound on" | 0 | none |
| H-18 | "under a minute" | 0 | none |
| H-19 | "as it must" | 4 | `tie_rule_check.py` (1) and the three `check_all.py` logs (1 each): the control, where it is right |
| H-20 | "every rounding downward" | 0 | none |
| H-20 | "rounding goes down" | 4 | the two certificates and the two configurations (`notes`, kept; disclosed in the certificate README) |
| H-21 | "(PROTOCOL 17) has not been done" | 0 | none |
| H-22 | "in your error models" | 0 | none |
| H-22 | "loses a two-way tie with probability" | 0 | none |
| H-23 | "with this tie rule it is not" | 0 | none |
| H-24 | "2^-125.3", "2^-130.8", "2^-122.1", "2^-127.9", "193.0", "253.6" | 0 each | none |
| H-25 | "8.9944" | 0 | none |
| H-26 | "new in version 5.1", "written by a reviewer" | 0 each | none |

Rows H-28 and after were counted on text whose white space is collapsed, so that a phrase broken across a line end
is also found. Counted that way, H-20's "rounding goes down" has a fifth hit: the quotation in section 8 of the
certificate README that discloses the other four.

| decision | superseded phrase | hits | where |
|---|---|---|---|
| H-28 | "two programs and two choices", "agreed with L to 1.7", "agrees to 1.7e-7", "that code is a", "what is trusted" | 0 each | none |
| H-28 | "970f70fb...a9c7", "was not mounted on 2026-11-17", "not reachable on 2026-11-17" | 0 each | none |
| H-28 | "only when decryption failure", "a/127, so the failure" | 0 each | none |
| H-29 | "a certified lower bound for two fixed messages" | 0 | none |
| H-29 | "the failure rate of HQC v5.1 for fixed messages" | 1 | the title of `SWEEP-RECORD-HQC-DFR-2026-11-17.md` (the subject of the search; kept) |
| H-29 | "a failure probability of the HQC specification", "failure rate for fixed messages in Model 2" | 0 each | none |
| H-30 | "stating that the failure condition does not depend on the message" | 0 | none (2 on 2026-11-17, in the README patch and the Zenodo patch; both carry the clause of advisory A-3 since 2026-12-02, H-45) |
| H-31 | "by an assertion" | 0 | none |
| H-32 | "when the machine is idle", "is a record in" | 0 each | none |
| H-33 | "we do not know whether a codeword", "would bound it from above" | 0 each | none |
| H-34 | "its message of the private notice" | 0 | none |
| H-35 | "c + dRM.Decode(e)" | 0 | none |
| H-36 | "We do not bound decryption failure" | 0 | none |
| H-37 | "No query contained a message, a value or the mechanism", "reference [35] \| not reachable", "26 of 290" | 0 each | none |
| H-38 | "Zemor", "Veron", "Gueneysu", "the program's standing form" | 0 each | none |
| H-40 | "for the repair of question 7.4", "ends with the list of the longer runs" | 0 each | none |
| H-40 | the private path removed from section 7 of the sweep record, the private folder name at its start, the internal process name removed from the heading of its section 1 (none of them occurs in this log) | 0 each | none |
| H-41 | "have not read those papers in full" | 0 | none |
| H-41 | "cites neither paper" | 1 | the table of section 6 of the sweep record (the state of 2026-11-17; superseded by its section 8, which says so) |
| H-44 | "Which of the two ways, if either" | 0 | none |
| H-45 | "(page 64)", "agreed with L to within", "(23 controls)", "accepted manuscript", the decision label of H-14, "Rows H-28 to H-38" | 0 each | none |
| H-47 | "listed as not read in full, and others", "The message read", "Each source was saved", "on performance work that the issues say" | 0 each | none |
| H-48 | "Each paper was saved", "no paper since Nov 17", "submitted after 2026-11-16" | 0 each | none |
