# Is the failure rate in Section 6.1 of the HQC specification a bound for every message? The tie rule of the inner decoder, and for two fixed messages a certified lower bound in Model 2 on the probability that more than t1 inner blocks fail

**Daniel Kirtchakov**
Independent researcher (`05oz`), Half Ounce Research; no institutional affiliation. daniel@halfounce.io, halfounce.io, ORCID [0009-0009-5213-4098](https://orcid.org/0009-0009-5213-4098)

*Part Q of Certify (v0.21.1, which corrects v0.21.0; the changes are listed before the references).*

> **Computation and authorship.** The computations, the programs, the checks and this note were
> produced by **Claude** (Anthropic), directed by the author, on one Apple laptop. The lower bounds
> of section 4 are certificates that a standard-library Python program recomputes in integer
> arithmetic from the parameters, the message and a configuration. The facts about the decoder in
> section 3 are checked by a second, separately written program, which ports the same pseudocode.
> The repository README states what each check proves, under which conditions, and what was not
> checked.

## Abstract

The HQC specification, version 5.1, derives its decryption failure rate in Section 6.1 for a
uniformly random message. The delta-correctness of Definition 6.2.1, used by Theorem 6.4, takes the
maximum over messages, and Section 6.2.2 joins the two by stating that the failure condition, which
it writes as a condition on the weight of the error, does not depend on the message. With the
specified decoder, which breaks inner-code ties by the smallest index, the failure of an inner block
does depend on the message: in the specification's error models, a block whose byte has low 7 bits a
loses an exact two-way tie with probability a/127. For two fixed messages, in the specification's
Model 2 and for its decoder pseudocode, we give certified lower bounds on the probability that more
than t1 inner blocks fail: about 2^-126.39 for HQC-1 and 2^-255.55 for HQC-5, above the Table 8
values 2^-127 and 2^-256. We give no lower bound on the probability of decryption failure itself, and
claim no attack.

## 1. The question

HQC is a code-based key encapsulation mechanism [HQC]. Its security proof for chosen-ciphertext
attacks, Theorem 6.4 of the specification, contains the term (qRO + qD) delta, where delta is the
correctness parameter of Definition 6.2.1: the expectation over key pairs of the maximum over
messages m of the probability that decryption returns a message other than m [HQC, Section 6.2.2,
Equation (11)]. The specification takes delta from its decoding failure rate. That rate is analysed
in Section 6.1 with care: a correlated model of the error (Model 2), a count over the inner blocks
that takes their dependence into account (Equation (9)), and a lemma that justifies the treatment of
ties in the inner decoder (Section 6.1.5, Lemma 6.2). The resulting values are listed in Table 16 and
claimed in Table 8: below 2^-127, 2^-192 and 2^-256 for HQC-1, HQC-3 and HQC-5.

The analysis of Section 6.1 is made for a uniformly random message. This note asks whether its
values also bound the maximum over messages that Definition 6.2.1 requires.

As written, the specification does not establish it. The step from Section 6.1 to Section 6.2.2 rests
on the failure condition being independent of the message. The condition that Section 6.2.2 writes
down, a condition on the weight of the error, is independent of the message; the event whose
probability Section 6.1 bounds is a different one (section 2). With the decoder that the
specification states, the failure of an inner block, and with it the event that Section 6.1 bounds,
depends on the message (section 3). For two parameter sets we give fixed messages for which the
probability of the event that Equation (9) counts, more than t1 wrong inner blocks, is provably above
the Table 8 value inside Model 2 (section 4). Section 5 states what this shows about delta and what
it does not.

## 2. The step in the specification

We follow the specification's own text [HQC]; equations, sections, tables and pages are its own.

1. Table 8 and Table 16 come from the Model 2 law of the weight of the truncated error, combined with
   Equation (9), "where the numbers A_j are given by Proposition 6.1.4" (Section 6.1.4, page 59).
   Equation (9) counts "the weight-u errors for which more than t1 inner blocks may fail".
2. Proposition 6.1.4 bounds the failure probability of one inner block. On the event A' that exactly
   two codewords are at minimal distance from the received word, its proof counts the block as
   failing with probability 1/2, "whatever its tie-breaking rule, by Lemma 6.2" (page 51).
3. Lemma 6.2 (Section 6.1.5, page 60) proves that factor for a deterministic tie rule under the
   hypothesis that the transmitted inner codeword c is uniformly distributed. Its proof ends: this
   uniformity holds "as the inner codeword encodes one coordinate of the Reed-Solomon encoding of the
   uniform message m".
4. Next to Equation (9) the specification also assumes that the decoder of the concatenated code is
   translation invariant (Section 6.1.4, paragraph "Fundamental decoding domain", page 59: "Assuming, as
   in [11], that the decoder of the concatenated code C is translation invariant"). Its reference [11]
   is [BDMPRW25], which states this as an assumption on the decoder [BDMPRW25, Section 2] and derives
   from it that correctness does not depend on the message [BDMPRW25, Section 3, Equations (1) and (2)].
5. Section 6.2.2 (pages 64 and 65) states that decryption fails exactly when the weight of the error
   x r2 - r1 y + e exceeds Delta, that this condition "does not depend on the message m", and that
   the probability in Equation (11) is therefore the probability analysed in Section 6.1 (Equations
   (13) and (14)). Theorem 6.4 then uses delta.

The weight condition of step 5 does not depend on m. It is not, however, the event whose probability
Section 6.1 computes: with Delta the number of errors that C always corrects (Section 3.6), a weight
of at most Delta is sufficient for correct decryption, but Tables 8 and 16 bound the event that
Equation (9) counts, which is not a condition on the weight of e' alone. Steps 1 to 3 make the values
of Tables 8 and 16 statements about a uniformly random message. Step 5 replaces the maximum over
messages by that value, on the ground that the failure condition does not depend on m. For the BIKE
scheme, Drucker, Gueron, Kostic and Persichetti made the general point that a decoding failure rate
gives delta-correctness when the probability of decryption failure is the same for every message, a
property they call message-agnostic [DGKP21, Definition 2.2, Proposition 2.3, Corollary 2.4]. Step 5
asserts this property for HQC-PKE. Section 3 shows that, with the decoder of Section 3.5, the event
that Section 6.1 bounds does not have it: it depends on the message. Whether the probability of a
wrong output of decryption also depends on the message is not settled here (section 5).

## 3. The tie rule makes the failure of an inner block depend on the message

**The decoder.** Each inner block carries one byte of the Reed-Solomon codeword, encoded by RM.Encode
into a word of the first-order Reed-Muller code RM(1,7) of length 128 and repeated mult times
(mult = 3 for HQC-1, 5 for HQC-3 and HQC-5); the block length is 2d with d = 64 mult [HQC, Section
3.5.3, Table 7]. Number the 128 positions of a copy by p = 0, ..., 127 in the order in which
ExpandAndSum reads them, and read p and the low 7 bits a of a byte as vectors of F2^7 through their
binary digits. A byte with top bit b7 and low 7 bits a is encoded to the word whose bit at position
p is b7 + <a, p> in every copy, where <a, p> is the parity of the common 1-bits. Write c_i for the
codeword of the byte i, 0 <= i <= 127, and dist(.,.) for the Hamming distance. The decoder dRM.Decode
sums the copies, applies a Hadamard transform, and calls FindPeaks. For every received block y the
transform satisfies

    Hadamard[i] = dist(y, c_i) - d,        i = 0, ..., 127,

so |Hadamard[i]| = d - min(dist(y, c_i), dist(y, complement of c_i)). FindPeaks scans i = 0, ..., 127 and
keeps a position only when its magnitude is strictly larger than the best so far [HQC, page 37]; the
text says "If the peak is not unique, the decoded_byte corresponding to the smallest position is
returned" (page 34). The sign of the peak sets the top bit. So among nearest codewords with
different low 7 bits, the decoder returns the one with the smallest low 7 bits.

The function find_peaks of the reference implementation [Ref] uses the same strict comparison, and
its comment says that the smaller position is taken among equal peaks. We read that file; we did not
compile or run it. The HQC decoder audit of pq-verify [Mai26] has run builds of the reference decoder on tied
blocks, one of them at a commit where this file is byte for byte the same; section 7.5 says what it
covers.

**Which ties a block loses.** Let the byte sent have low 7 bits a, and let the received block be at
equal minimal distance from the codeword sent and from exactly one other codeword, whose low 7 bits
are a xor k with k != 0. By the rule above the block is decoded wrongly exactly when (a xor k) < a.
As k runs over the 127 nonzero values, a xor k runs over the values other than a, and exactly a of
them are smaller than a. So a byte with low 7 bits 0 wins every such tie and a byte with low 7 bits
127 loses every one. The same error pattern can therefore be corrected for one message and not for
another: the repository gives a pattern e of weight d/2, inside the support of the codeword of 0x7F,
for which the block is decoded correctly when 0x00 is sent and to 0x00 when 0x7F is sent. In
particular dRM.Decode is not translation invariant: for c the codeword of 0x7F, a translation
invariant decoder would map c + e to 0x7F, since it maps e to 0x00, but dRM.Decode maps c + e to 0x00.
The source of pq-verify states this fact in general form (section 6).

**Lemma 1.** Let the error e of a block have a law that is invariant under every permutation
p -> A p of the 128 positions, A an invertible 7 x 7 matrix over F2, applied alike to every copy.
This holds when e is uniform given its weight, as in Model 1 and Model 2 of the specification
[HQC, Lemma 6.2 and Section 6.1.4]. Fix a weight j < d, and condition on w(e) = j and on the event T
that the codeword sent and exactly one other codeword are at minimal distance from the received
block (when this has positive probability). Then dRM.Decode returns a wrong byte with probability
exactly a/127, where a is the low 7 bits of the byte sent.

*Proof.* Let c be the codeword sent and y = c + e. The code is linear, so dist(y, c + c') = w(e + c') for
every codeword c', and the codewords nearest to y are c + c' for the codewords c' nearest to e. On T
these are c' = 0 and one more, c' = c_o. The all-ones word is at distance 2d - j > j from e, so
c_o is not that word, and the low 7 bits k of c_o are not 0; the two codewords nearest to y have
low 7 bits a and a xor k. For a word w write w_A for the word with w_A(p) = w(A p) in every copy. If w is the
codeword with top bit b and low 7 bits k, then w_A is the codeword with top bit b and low 7 bits
A^T k, because <k, A p> = <A^T k, p>. The map w -> w_A is a bijection that keeps weights and
distances and fixes the zero word. So the event "T holds and c_o has low 7 bits k" for e is the event
"T holds and c_o has low 7 bits A^T k" for e_A. By hypothesis e_A has the same law as e, so the two
events "T holds and c_o has low 7 bits k" and "T holds and c_o has low 7 bits A^T k" have the same
probability for e; since w(e_A) = w(e), this also holds given the weight. The invertible matrices act
transitively on the nonzero vectors of F2^7, so, given T and w(e) = j, the index k is uniform on the
127 nonzero values. By the paragraph above the decoder is wrong exactly for the a values of k with
(a xor k) < a. QED.

The average of a/127 over a uniform byte is exactly 1/2, the factor of Proposition 6.1.4 and
Lemma 6.2. For a uniform message that factor is right on average; for a fixed message, block i
contributes a_i/127 instead. Lemma 6.2 is correct as stated; its hypothesis is what fails for a fixed
message. The repository checks the analogue of Lemma 1 on four small codes RM(1,m) with repetition
(m = 2, 3, 4), by enumeration of every error pattern, for a decoder written in the check that keeps
the first strict maximum as FindPeaks does, with a control in which the opposite tie rule gives the
fraction (15-a)/15. On the decoder ported from the pseudocode it checks that each of the 16256 exact
two-way ties constructed between two codewords of RM(1,7) with multiplicity 3, one for every ordered
pair of distinct low 7 bits, is decoded to the smaller index.

**The event of Equation (9) depends on the message.** Take the two messages of section 4, whose code
symbols all have low 7 bits at least 97. Let E put the pattern e above into t1 + 1 of the n1 inner
blocks and leave the others without error. By linearity, in each of these blocks the codeword sent
and the codeword with low 7 bits a xor 127 are the two nearest, and the block is decoded wrongly
exactly when (a xor 127) < a, that is when a >= 64. So for both messages more than t1 inner
blocks are decoded wrongly. For the all-zero message the same E leaves every block correct. The
repository checks this example with `tie_rule_check.py`; the verifier checks the decoding of one such block
with another pattern of this kind, and both programs recompute the low 7 bits of every symbol.

## 4. Two fixed messages and a certified lower bound

**The messages.** As the k1 message bytes in hexadecimal, message[0] first:

    HQC-1  f570f07678ee76f77df3f66c7afd76f8
    HQC-5  79fffc707273f77878f7787476f6f0fdf4fc7577fae16a6367e76b78fee47ee3

Every one of the n1 symbols of RS.Encode(m) has low 7 bits at least 108 (HQC-1, n1 = 46) and at least
97 (HQC-5, n1 = 90). The parameters are those of Tables 6, 7 and 8: (n, n1, k1, t1, mult, w, wr = we) =
(17669, 46, 16, 15, 3, 67, 76) for HQC-1 and (57637, 90, 32, 29, 5, 132, 150) for HQC-5.

**The setting.** The error e' = x r2 - r1 y + e follows Model 2 [HQC, Definition 6.1.2 and the steps
"weight of t_i" (Equation (8)), "sums" and "truncation" of Section 6.1.4]. The word decoded is
C.Encode(m) + Truncate(e', l), which is what HQC-PKE.Decrypt passes to C.Decode [HQC, Section 3.6].
The decoder is the pseudocode of Section 3.5. The event F is that more than t1 of the n1 inner blocks
are decoded by dRM.Decode to a byte other than the Reed-Solomon symbol sent; it is the event that
Equation (9) counts.

**Theorem 1.** In this setting:

- for the HQC-1 message, Pr[F] >= L1 with L1 >= 8.9943 x 10^-39, and L1 > 2^-127; precisely,
  L1 / 2^-127 >= 1.5303, and log2 L1 = -126.3862 to four decimals;
- for the HQC-5 message, Pr[F] >= L5 with L5 >= 1.1808 x 10^-77, and L5 > 2^-256; precisely,
  L5 / 2^-256 >= 1.3672, and log2 L5 = -255.5487 to four decimals.

Here L1 and L5 are dyadic rationals with denominator 2^1152 given exactly in the certificates, and
the comparisons with 2^-127 and 2^-256 are comparisons of integers. The values 2^-127 and 2^-256 are
those of the DFR column of Table 8.

**Why L is a lower bound.** The argument has five steps; every step can only lower the value.

1. In Model 2 the vectors t_1 and t_2 of Definition 6.1.2 (not the capacity t1) and the vector e are
   independent, and their laws do not change when the coordinates are permuted, so the truncated
   error E is uniform given its weight u. As m is fixed, F is a function of E, and
   Pr[F] = sum over u of Pr[w(E) = u] D(u), where D(u) is the fraction of the patterns of weight u
   that lie in F. The law of w(E) is given by the specification's three steps: two applications of
   Equation (8), two hypergeometric sums, the truncation. All terms are non-negative, so restricting
   a sum and replacing a factor by a lower bound gives a lower bound.
2. Given the weights j_1, ..., j_n1 of E in the blocks, the blocks fail independently, block i with
   probability q_{a_i}(j_i), where a_i is the low 7 bits of symbol i. The probability that more than
   t1 of independent events occur does not decrease when one of their probabilities increases, so
   lower bounds on the q may be used. D(u) is then a coefficient of a product of n1 polynomials with
   non-negative coefficients, evaluated by a dynamic programme over the blocks.
3. For one block with h = d/2 <= j < d, the block is decoded wrongly exactly when one of 127 events
   F_k occurs: one of the two codewords whose low 7 bits are a xor k is strictly nearer than the
   codeword sent, or as near while (a xor k) < a. The sum S1 of their probabilities is exact,
   (127 B1(j) + a T1(j)) / C(2d, j), where B1(j) and T1(j) count the patterns of weight j for which a
   fixed word of weight d or its complement is strictly nearer than the zero word, or exactly as
   near. The sum S2 of the probabilities of their pairwise intersections is at most
   4 C(127, 2) Q2(j) / C(2d, j), where Q2(j) counts the patterns of weight j with at least h ones in
   each of two given sets of size d that meet in h positions. For every
   integer kappa >= 1, Pr[some F_k] >= 2 S1 / (kappa + 1) - 2 S2 / (kappa (kappa + 1)), the
   Dawson-Sankoff inequality. Proof: if nu events occur, the right side is the expectation of
   nu (2 kappa + 1 - nu) / (kappa (kappa + 1)), which is at most 1 for every integer nu >= 1 and 0
   for nu = 0. The right side decreases in S2, so the upper bound on S2 may be used. For j < h no
   event can occur, and for j >= d the bound 0 is used.
4. Equation (8) gives the probability of each weight of t_i as a ratio. Its numerator is bounded
   below; its denominator is bounded above by 1 minus lower bounds on all the other coefficients of
   the same power series, whose coefficients sum to 1.
5. Everything is computed with integers: fixed-point values with every rounding in the direction
   that lowers L, factorials enclosed between directed bounds, and windows that drop only
   non-negative terms.

**The certificate.** The repository directory `hqc-dfr-certificates/` holds one certificate per
parameter set and a verifier, `verify_hqc_lb.py`, that uses the Python standard library only. The
verifier recomputes every number from the parameter tuple, the message and the configuration
written in the certificate, compares it with the certificate, and decides L > 2^-127 or L > 2^-256 as
a comparison of integers. A self-test checks its building blocks against exact rationals and
exhaustive enumeration on small cases, and 31 certificates with one field changed are all rejected.
One command, `python3 -I check_all.py`, first checks the files against the list of their SHA-256
values shipped with them, whose own SHA-256 the README gives, and then replays the self-test, both
certificates and the separate check of section 3; on the author's laptop it takes about half a
minute. Before
this release a separate floating-point computation of the same quantity, written in a review session
that had not written the verifier, gave values 1.67 x 10^-7 bits (HQC-1) and 1.72 x 10^-7 bits (HQC-5)
above L; its results are recorded in `FIXLOG.md`, and its code is not part of the repository.
So far the verifier has run only on the
author's own machine, under CPython 3.9, 3.14 and 3.15.

## 5. What this shows, and what it does not

**What it shows.** Under three conditions, for each of the two messages, the probability of the
event that Equation (9) counts is above the Table 8 value, by a factor of at least 1.5303 (HQC-1) and
1.3672 (HQC-5). The conditions are: (i) the error follows Model 2; (ii) failure means the event F;
(iii) the decoder is the pseudocode of Section 3.5. Together with section 3, this answers the question
of section 1 for the text as written: Section 6.1 bounds the event of Equation (9) for a uniform
message, and for these two messages the Table 8 value is not an upper bound on it.

**What it does not show about delta.** Model 2 is a law of e' over the key pair and the encryption
coins together. For every fixed m, delta of Definition 6.2.1 is at least the probability, over keys
and coins, that decryption returns a message other than m, because the expectation of a maximum is
at least the maximum of the expectations. That probability is at most Pr[F], because the
Reed-Solomon decoder corrects up to t1 wrong inner blocks [HQC, proof of Theorem 6.1]. The note bounds
Pr[F] from below, not the probability of a wrong output. RS.Decode is a best-effort decoder that
corrects only the k1 message positions [HQC, Section 3.5.2], and on some outcomes in F it may still
return m. So we do not show that delta exceeds the Table 8 value.

**Not claimed.**

- No attack, no key recovery and no weakness of HQC in use. In HQC-KEM.Encaps the message is drawn
  uniformly [HQC, Section 3.7, page 42], so the uniform-message analysis of Section 6.1 is the one that
  applies to honest encapsulation. This note concerns the delta that Theorem 6.4 uses.
- Nothing about real HQC errors outside Model 2. The specification compares Model 2 with
  simulations, and Bombar, Resch and Wiedijk [BRW25] found cases in which the model of the error with
  independent coordinates, which the specification calls Model 1, fails; the bound inherits whatever
  Model 2 misses.
- Nothing about the reference or the optimized implementation, or about any deployed code. They were
  not compiled or run; whether the C code resolves ties as the pseudocode does is untested here.
  Section 7.5 says what the HQC decoder audit of pq-verify [Mai26] has tested on the reference decoder,
  and that the optimized (AVX2) decoder of release v5.1.0 has a reported defect in its peak search, so
  condition (iii) does not hold for it.
- Nothing about HQC-3 (section 7), and nothing about messages other than the two above.
- No statement that these observations are new; section 6 says what was read.

**What would overturn the values.** Each comparison with Table 8 survives any correction that lowers
L by less than the factors above. These would change the values or their meaning: a reference
decoder that resolves ties or orders the Hadamard coefficients differently from the pseudocode (on the
tied blocks of its suite the audit [Mai26] obtained the lowest-index answer from builds of v5.0.0 and
of commit 71090d4; section 7.5); a
reading of Definition 6.1.2 or of the three steps of Section 6.1.4 other than the one the verifier
implements; an error in the verifier that lets a rounding go up or a count be too large; a
transcription error in the generator polynomials, which the verifier checks against their roots, or
in the parameters, which the two programs transcribe separately and which the second program also
checks against the specification's rule for n and the values it prints in Tables 12 and 15; a
revised specification.

## 6. Credit and context

The scheme, its decoder, the tie-breaking lemma and the claims of Tables 8 and 16 are those of the
HQC team [HQC]. Section 6.1.5 of version 5.1 states the role of the deterministic tie rule and the
hypothesis on which the factor 1/2 rests; this note follows from reading that section next to
Definition 6.2.1. The specification credits Model 2 to its reference [11], which is [BDMPRW25], and
Equation (9) to its references [35] and [11], which are [MTV25] and [BDMPRW25]; we read both papers on
2 December 2026 (the sweep record says how fully) and use Model 2 and Equation (9) as the
specification states them. The general point that a failure rate gives delta-correctness for a message-agnostic
scheme is due to Drucker, Gueron, Kostic and Persichetti [DGKP21]. The tools of section 4 (a
second-moment lower bound, a dynamic programme, integer arithmetic with directed rounding) are
standard, and we claim none of them.

The step that this note examines also appears in the analyses that the specification cites and in two
others, each time through a premise about the decoder. Bitzer et al. take the factor 1/2 for two-way
ties from the specification [BDMPRW25, proof of Proposition 3], and the translation invariance of the
decoder as an assumption (section 2, step 4). Mesnard, Tillich and Vasseur [MTV25, Theorem 4.7 and its
proof] and Annechini, Barenghi and Pelosi [ABP26, Section III-B] treat the failure probability of an
inner block at a given error weight as the same for every transmitted codeword. Bitzer, Purtipli and
Wachter-Zeh carry out their analysis at the all-zero codeword, without loss of generality as they state
it, with ties "broken by a fixed deterministic rule" [BPW26, Sections 2.2 and 4]. Guan et al. state the
tie model explicitly: when several codewords are nearest, one of them "is randomly selected" [GLJ+26,
Appendix D.1, proof of Theorem 2]. These premises are exact for a decoder that is translation invariant
or that breaks ties at random. The decoder of Section 3.5 of the specification is neither (section 3),
and none of these works discusses its tie rule. The HQC decoder audit of pq-verify, by N. C. Maino
[Mai26], tests implementations rather than the failure rate: it compares the answers of the HQC team's
compiled decoders with those of an exact maximum-likelihood decoder that breaks ties to the lowest
index, as FindPeaks does (section 7.5). Its symmetry check, whose symmetries include adding a
codeword, skips blocks with more than one nearest codeword, and its source gives the reason: there "the
lowest-index rule then picks by numbering, which no symmetry respects" [Mai26, `pq_verify/hqc.py`,
function `tied`, committed on 19 October 2026]. This states in general form the fact that section 3 shows
by an example as the failure of translation invariance, and it was public before this note. The audit
draws from it no statement about the failure rate or about fixed messages.

We make no statement on whether these observations appear elsewhere. The repository holds a dated
record of what was searched, what was read in full and what was not
(`SWEEP-RECORD-HQC-DFR-2026-11-17.md`, brought up to date on 3 December 2026), and of the private
notice given to the HQC team before this note (`hqc-dfr-paper/PROVENANCE.md`). On 2 December 2026 the
specification still stood at the edition of 9 November 2026.

In a personal communication of 2 December 2026, P. Gaborit wrote:
"HQC team agreed on the fact that the choice procedure for tie-breaking has to be modified to fix a potential few bits loss in the DFR for HQC-1."

The weights of section 4 (w = 67 and wr = 76 for HQC-1, w = 132 and wr = 150 for HQC-5) are those of a
change of parameters that NIST has said it plans to adopt in the initial public draft of FIPS 207, the
planned standard for HQC; in the same message NIST asked to hear whether the change "has significant
drawbacks or weakens security" [Rob26]. NIST has also said that "the draft FIPS will encourage
implementations to make the RMRS decoder available for testing" [Per26]. No draft of FIPS 207 had been
published on 2 December 2026.

## 7. Questions

**7.1.** What is the largest probability of F over all messages in Model 2, and which message attains
it? The two messages here have every symbol with low 7 bits at least 108 and 97. The case in which
every block loses every tie bounds it from above.

**7.2.** How much of F leads to a wrong output of RS.Decode? A lower bound on that share would turn
Theorem 1 into a statement about delta. For orientation only: if the wrong blocks were spread
uniformly over the n1 positions, the share of outcomes with exactly t1 + 1 wrong blocks all in parity
positions would be C(30,16)/C(46,16), about 1.47 x 10^-4, for HQC-1 and C(58,30)/C(90,30), about
4.32 x 10^-8, for HQC-5. These are exact values of a heuristic model, not bounds.

**7.3.** HQC-3 is not decided. For the HQC-3 message 7bf7fd7878fefaf87ff27270fef0f0f86c69e360eff3ebf7
(message[0] first), given to the HQC team on 10 November 2026, a floating-point bracket computed on
that day by one program, without Monte Carlo and without certification, is [2^-193.57, 2^-191.22],
which contains 2^-192; a lower bound of the kind used here cannot decide it.

**7.4.** Two ways to close the step suggest themselves. One is to state delta for the worst message,
for example by counting every two-way tie as a failure in Proposition 6.1.4. The other is a tie rule
that depends on the received word only through its syndrome, for example taking among the tied
codewords c' the one for which y + c' comes first in a fixed order. Then, for every codeword c, the
codeword returned for c + e is c plus the codeword returned for e, the inner failure event is a
function of the error alone, and the factor 1/2 of Proposition 6.1.4 is exact for every message: the
tied patterns e and e + c_o of the proof of Lemma 1 have the same weight, and exactly one of the two
is decoded wrongly. A third way is in print. The distance-informed erasure decoder of HARE [WTW+26,
Algorithm 1] returns an erasure whenever the distances of the two nearest codewords differ by at most a
threshold alpha >= 0, so every exact tie becomes an erasure; the codeword it returns for c + e is c plus
the codeword it returns for e, and it returns an erasure for c + e exactly when it does for e. So the
probabilities of a wrong symbol and of an erasure, which HARE analyses at the zero codeword [WTW+26,
proof of Theorem 1], are the same for every message. That way changes the decoder, the outer decoding
and the parameters. Which of these ways, if any, suits a constant-time implementation is a question
for the designers.

**7.5.** Does the reference implementation agree with the pseudocode on ties? Others have tested the
tie rule of the compiled reference decoder on a sample. The HQC decoder audit of pq-verify [Mai26] runs
the HQC team's compiled decoders and compares each answer with that of an exact maximum-likelihood
decoder that breaks ties to the lowest index, the rule of FindPeaks. Its recorded runs of the team's
reference decoder, at release v5.0.0 (commit f46e542) and at commit 71090d4, which the audit places on
the team's next-release branch, agree with it on every block of its suite for HQC-1, HQC-3 and HQC-5
[Mai26, AUDITS.md, section "HQC decoder audit"]. Among the blocks of the suite are, for each
parameter set, 12 built at distance d/2 from two codewords (three for the pairs 0x00 and 0x7F, 0x80
and 0x01, and 0x7F and 0x80, and nine for pairs drawn from a seeded stream) and four at equal distance
from their 14 nearest codewords [Mai26, `pq_verify/hqc.py`, function `rm_cases`]. At commit 71090d4
the file `src/ref/reed_muller.c` is the file [Ref] of release v5.1.0 (same SHA-256). Of the headers
it includes, `reed_muller.h` and `data_structures.h` are the same and `parameters.h` differs, for each
parameter set, in two lines on the outer code; `hqc-kem.h`, which `parameters.h` includes, was not
compared (3 December 2026). Not tested by the audit, and not by us: a build of release v5.1.0 itself;
every constructed two-way tie rather than 12 per parameter set; constructed two-way ties at distances
other than d/2; and blocks of the two messages above. T. Ahmadieh [Ahm26] ran decoders of v5.1.0, the
reference decoder among them, on simulated decryption noise and on built blocks, and compared the
team's decoders with one another, not with a decoder written from the specification; those tests do
not single out tied blocks.

The same audit reports two defects in the team's optimized (AVX2) decoder, in release v5.0.0 and at
commit 71090d4, that the reference decoder does not have. First, when the absolute values of two or
more Hadamard coefficients exceed the width from which its peak search starts (64 at multiplicity 3,
128 at multiplicity 5), it returns the lowest index among them rather than the index of the largest
value, so that some blocks inside the unique-decoding radius decode to the farther codeword. The audit
states that 40 800 random and noisy blocks did not trigger it and that its effect on the decryption
failure rate was not estimated; in a comment of 6 November 2026 on issue 46 and a draft paper
[Ahm26], T. Ahmadieh estimates that effect, under honest noise, as negligible. Second, the sign lookup
breaks the strict aliasing rule: under GCC 13.3 at -O2 the top bit of every decoded byte is set, while
the code works at -O3, which the audit names as the team's CMake default, and with clang 18. N. C.
Maino reported both to the HQC team, with a patch, on 9 October 2026 [Mai26], and the team tracks the
report as issue 46 of its repository (https://gitlab.com/pqc-hqc/hqc/-/issues/46, opened on 13
October 2026). The second defect was already recorded in issue 39 of that repository, opened on 24
September 2026; according to [Ahm26], the same pattern had been fixed earlier in PQClean, a record we
have not read. Merge request 20, opened and last updated on 9 November 2026, makes the two changes
that the report describes; on 3 December 2026 it was open and not merged, in the milestone v5.1.1, with
a review requested. The file `src/x86_64/avx256/reed_muller.c` of release v5.1.0 is byte for byte
that of commit 71090d4 and contains both defective lines; we read it and did not compile or run it.
[Ahm26] reproduces both defects in builds of v5.1.0: the first on blocks built like the example of the
report, the second under GCC 13.3 at -O2 and -Os.

**7.6.** The specification compares Model 2 with simulations (Table 15; Figure 5, whose axes are cut
at probability 2^-24). How well does Model 2 describe real HQC errors at the weights that carry the
sum in Equation (9)?

## Acknowledgments

The specification checked here is the work of the HQC team. This note exists because Section 6.1.5
of version 5.1 writes out the tie-breaking argument and its hypothesis precisely enough to be checked
step by step.

The corrections of version 0.21.1 follow a review of the released note, checker README and programs
by Claude Mythos 5.2 (Anthropic), made on 3 December 2026 (UTC) on the files of version 0.21.0, and
further reviews by the same model, of the corrections and of the citations added after version
0.21.0, before their release. Each finding of the first review was checked
against the code before any change.

## Changes in version 0.21.1

Version 0.21.0 (2 December 2026, doi:10.5281/zenodo.24763552) is replaced by this version. The
argument, the certificates and the numbers are unchanged. Changed in this note: the box at the head
(the second program ports the same pseudocode); in section 3, the sentence on the check of Lemma 1 (it
checks the analogue of Lemma 1 for a decoder written in the check), with a check of the ported
decoder on every constructed two-way tie at multiplicity 3; in section 4, the number of changed
certificates (31) and the command; in section 5, the sentence on transcription errors (the parameters
are also checked against the specification's rule for n and its Tables 12 and 15). After v0.21.0 we
found that the HQC decoder audit of pq-verify [Mai26] had tested the HQC team's reference decoder on
tied blocks in October 2026, and that its source states in general form a fact of section 3; sections
3, 5, 6 and 7.5 and the references now cite it; section 7.5 also cites HQC issues 39 and 46, merge
request 20 and [Ahm26] on the optimized decoder, and says what is not yet tested. The programs
changed as section 9 of the README of
`hqc-dfr-certificates/` lists: the checks are tied to the files listed in `SHA256SUMS`, the tie rule is
checked at every offset at multiplicity 3, the parameters against values the specification derives from them, and a certificate
must have exactly the fields and the types that the builder writes.

## References

- **[HQC]** P. Gaborit, C. Aguilar-Melchor, N. Aragon, S. Bettaieb, L. Bidoux, O. Blazy, J.-C. Deneuville, E. Persichetti, G. Zémor, J. Bos, A. Dion, J. Lacan, J.-M. Robert, P. Véron, P. L. Barreto, S. Ghosh, S. Gueron, T. Güneysu, R. Misoczki, J. Richter-Brockmann, N. Sendrier, J.-P. Tillich and V. Vasseur, *Hamming Quasi-Cyclic (HQC)*, specification Version 5.1 (2026/11/09), https://pqc-hqc.org/doc/hqc_specifications_v5.1.pdf, 72 pages, SHA-256 45be0bc16b6a44836a5f6d9f7bafbaf39e368d0bceac6aa1fea64d1320471b2f. Sections 3.5 to 3.7, 4.1, 6.1 and 6.2 read in full.
- **[DGKP21]** N. Drucker, S. Gueron, D. Kostic and E. Persichetti, *On the applicability of the Fujisaki-Okamoto transformation to the BIKE KEM*, International Journal of Computer Mathematics: Computer Systems Theory 6(4) (2021) 364-374, doi:10.1080/23799927.2021.1930176. Read in full (the copy in the NSF Public Access Repository).
- **[Ref]** HQC reference implementation, file `src/ref/reed_muller.c`, repository gitlab.com/pqc-hqc/hqc, release v5.1.0, SHA-256 of the file 944cd1fcea047b1d0da32a02d63e15969d7546511925862ceec58c417a46bd24. Read; not compiled or run.
- **[ABP26]** A. Annechini, A. Barenghi and G. Pelosi, *On the Decoding Failure Rate of HQC*, IACR Cryptology ePrint Archive, Paper 2026/795 (ISIT 2026). Reference [2] of the specification. Read in full.
- **[Ahm26]** T. Ahmadieh, *Implementation Defects in HQC's Optimized Decoder: Reproduction, Downstream Exposure, and Decryption-Failure Impact*, draft of 15 November 2026, https://github.com/Tarekswd/PHOENIX-PQ (file `paper/main.tex` at commit bef6354ee1), and the author's comment of 6 November 2026 on issue 46 of gitlab.com/pqc-hqc/hqc. Both read in full on 3 December 2026.
- **[BDMPRW25]** S. Bitzer, J.-C. Deneuville, E. Munisamy, B. Purtipli, S. Ritterhoff and A. Wachter-Zeh, *HQC Beyond the Standard: Ciphertext Compression and Refined DFR Analysis*, IACR Cryptology ePrint Archive, Paper 2025/2259 (EUROCRYPT 2026). Reference [11] of the specification. Read in full.
- **[BPW26]** S. Bitzer, B. Purtipli and A. Wachter-Zeh, *Improved Codes and Decoders for HQC*, IACR Cryptology ePrint Archive, Paper 2026/656. Read in full.
- **[BRW25]** M. Bombar, N. Resch and E. Wiedijk, *On the Independence Assumption in Quasi-Cyclic Code-Based Cryptography*, arXiv:2501.02626v1 (2025). Read in full.
- **[GLJ+26]** C. Guan, L. Luo, H. Jiang, J. Hou, T. Yu, H. Wang, K. Li and L. Qu, *Compact HQC with new (un)balance*, IACR Cryptology ePrint Archive, Paper 2026/461. The parts on the inner decoder read in full (Sections 1, 2 and 3.4, Appendix D.1); the rest searched.
- **[Mai26]** N. C. Maino, *pq-verify: Independent verification for post-quantum cryptography implementations*, version 2.21.0 (28 November 2026), doi:10.5281/zenodo.24634847, https://github.com/bigDSanalyst/pq-verify. Its HQC decoder audit was added in version 2.12.0 (16 October 2026). Read on 3 December 2026 at commit d695f19872 of 1 December 2026, which is later than the archived version 2.21.0: `pq_verify/hqc.py` and `pq_verify/hqc_audit.py` (last changed on 19 October 2026), the section "HQC decoder audit" of AUDITS.md in full, and the HQC part of the entry of version 2.12.0 in CHANGELOG.md. Read the same day: issues 39, 46 and 56 and merge request 20 of gitlab.com/pqc-hqc/hqc, with their comments.
- **[MTV25]** A. Mesnard, J.-P. Tillich and V. Vasseur, *The Syndrome Weight Distribution in Quasi-Cyclic Codes, Applications to BIKE and HQC*, IACR Cryptology ePrint Archive, Paper 2025/2218 (PQCrypto 2026). Reference [35] of the specification. Prose and statements read in full.
- **[Per26]** R. Perlner (NIST), message of 29 September 2026 in the thread "New plan for FN-DSA", pqc-forum mailing list, https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/7z-y5qp-W2Y. The quoted passage read; the thread searched.
- **[Rob26]** A. Robinson for the FIPS 207 Project Team (NIST), message of 9 September 2026 in the thread "Small update regarding HQC parameters", pqc-forum mailing list, https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/9CFqM7dvf4g. The thread read in full.
- **[WTW+26]** T. Wang, Q. Teng, A. Wang, J. Zhang, B. Pang, C. Zhao, S. Hu and X. Wang, *HARE: Compact HQC via Distance-Informed Erasure Decoding*, IACR Cryptology ePrint Archive, Paper 2026/544. Read in full.
