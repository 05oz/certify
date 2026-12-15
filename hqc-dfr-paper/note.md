# Is the failure rate in Section 6.1 of the HQC specification a bound for every message? The tie rule of the inner decoder, and certified bounds from both sides in Model 2 on the probability that more than t1 inner blocks fail

**Daniel Kirtchakov**
Independent researcher (`05oz`), Half Ounce Research; no institutional affiliation. daniel@halfounce.io, halfounce.io, ORCID [0009-0009-5213-4098](https://orcid.org/0009-0009-5213-4098)

*Part Q of Certify (v0.23.0, which revises v0.21.1; the changes are listed before the references).*

> **Computation and authorship.** The computations, the programs, the checks and this note were
> produced by **Claude** (Anthropic), directed by the author. The bracket of section 5 was designed,
> and its programs and the text of this revision were written, by Claude Mythos 5.2 (Anthropic); its
> runs and checks were made by Claude (Anthropic) on one Apple laptop, and replayed on GitHub-hosted
> runners. The lower bounds
> of section 4 are certificates that a standard-library Python program recomputes in integer
> arithmetic from the parameters, the message and a configuration. The upper bounds of section 5 are
> certified the same way, by recomputation: the bracket programs, which load that program unchanged,
> recompute each recorded bound in integer arithmetic, with every rounding in the direction that keeps
> it a bound, in runs of 8 to 94 minutes on a runner; `check_all.py` checks the records' hashes,
> published values and order without recomputing them. The facts about the decoder in
> section 3 are checked by a second, separately written program, which ports the same pseudocode.
> Two tests ran code of the HQC team's release v5.1.0, on GitHub-hosted runners only: its encoders
> on the messages of section 4, its reference decoder on the example of section 3, and its
> reference and AVX2 decoders on constructed words (section 8.5); the job of 3 December 2026 also
> built and ran the AVX2 tree at the head of merge request 20 of the team's repository (commit
> 85777a6). They are tests on chosen inputs, not proofs.
> The repository README states what each check proves, under which conditions, and what was not
> checked.

## Abstract

The HQC specification, version 5.1, derives its decryption failure rate in Section 6.1 for a
uniformly random message. The delta-correctness of Definition 6.2.1, used by Theorem 6.4, takes the
maximum over messages, and Section 6.2.2 joins the two by stating that the failure condition, which
it writes as a condition on the weight of the error, does not depend on the message. With the
specified decoder, which breaks inner-code ties by the smallest index, the failure of an inner block
does depend on the message: in the specification's error models, a block whose byte has low 7 bits a
loses an exact two-way tie with probability a/127. In the specification's Model 2 and for its
decoder pseudocode, we bound the probability that more than t1 inner blocks fail from both sides,
in integer arithmetic that a reader can replay. From below, for one fixed message per parameter
set, the best found among the top-ranked messages of a stated family: at least 2^-126.27 for HQC-1
and 2^-254.99 for HQC-5, above the Table 8 values 2^-127 and
2^-256 by at least 0.73 and 1.01 bits. From above, for every message: at most 2^-122.22 for HQC-1
and 2^-247.99 for HQC-5, at most 4.78 and 8.01 bits above Table 8, and below the Table 8 value
2^-192 for HQC-3. The upper bounds do not depend on the message, so inside Model 2 they also bound
the delta of Definition 6.2.1, under a supposition on the outer decoder that we take from the
specification and did not check (section 5). We give no lower bound on the probability of decryption failure
itself, do not show that delta exceeds a Table 8 value, and claim no attack.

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
the Table 8 value, inside Model 2 and for the decoder of Section 3.5 (section 4). For every message we
bound the same probability from above, inside Model 2 and for the decoder of Section 3.5 (section 5):
it is at most 4.78 bits above the Table 8 value for HQC-1 and at most 8.01 bits for HQC-5, and for
HQC-3 it is below 2^-192. Section 6 states what this shows about delta and what it does not.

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
wrong output of decryption also depends on the message is not settled here (section 6).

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
its comment says that the smaller position is taken among equal peaks. We read that file, and on 3
December 2026 we ran it: in builds of release v5.1.0, reed_muller_decode
returned the nearest codeword of smallest index in each of 260 096 constructed tied cases per
parameter set, a sample of tied words. The HQC decoder audit of pq-verify [Mai26] had earlier run
builds of the reference decoder on tied blocks, one of them at a commit where this file is byte for
byte the same. Section 8.5 says what each covers.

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
The source of pq-verify states this fact in general form (section 7).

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

**The event of Equation (9) depends on the message.** Take the two messages of version 0.21.1,
listed in section 4, whose code symbols all have low 7 bits at least 97. Let E put the pattern e
above into t1 + 1 of the n1 inner
blocks and leave the others without error. By linearity, in each of these blocks the codeword sent
and the codeword with low 7 bits a xor 127 are the two nearest, and the block is decoded wrongly
exactly when (a xor 127) < a, that is when a >= 64. So for both messages more than t1 inner
blocks are decoded wrongly. For the all-zero message the same E leaves every block correct. The
repository checks this example with `tie_rule_check.py`; the verifier checks the decoding of one such block
with another pattern of this kind, and both programs recompute the low 7 bits of every symbol.
The same argument applies to the three messages of this version (section 4), one for each
parameter set, because all their symbols have low 7 bits at least 100; `tie_rule_check.py` checks
the example for the two messages of version 0.21.1. For these two messages the reference
implementation of release v5.1.0 gave the same on 3 December 2026: with E in the last t1 + 1
blocks, its decoder returned a wrong byte in exactly those blocks, and in none for the all-zero
message (section 8.5).

## 4. Fixed messages and a certified lower bound

**The messages.** As the k1 message bytes in hexadecimal, message[0] first:

    HQC-1  fbfe6674f976fbff706f7c68fdfff7fc
    HQC-3  fffaf77c7b7df5f67f78fbf9f8fe7e7fef6aef6feef0697a
    HQC-5  f16ee7f1fbfb78edf7ff78fb6bfb74776c75f4fe7fff777ffd7e6cfffdfeff7e

Every one of the n1 symbols of RS.Encode(m) has low 7 bits at least 102 (HQC-1, n1 = 46), at least
105 (HQC-3, n1 = 56) and at least 100 (HQC-5, n1 = 90). Each message gives the largest L of nine
computed, the top eight of a stated family and an earlier message (section 5); we do not claim that no message gives a larger bound. The parameters are those
of Tables 6, 7 and 8: (n, n1, k1, t1, mult, w, wr = we) =
(17669, 46, 16, 15, 3, 67, 76) for HQC-1, (35851, 56, 24, 16, 5, 101, 114) for HQC-3 and
(57637, 90, 32, 29, 5, 132, 150) for HQC-5.

The symbols are those of our encoder, and on these messages the HQC team's encoder gives the same.
On 4 December 2026, on a GitHub-hosted runner, the functions reed_solomon_encode and code_encode of
the reference build of release v5.1.0 (commit 06567cc; `src/ref` with `src/common`), compiled with
GCC 13.3.0 at -O3 with the team's warning flags, returned for each of the three messages the
Reed-Solomon codeword of its certificate and, block for block, our model's inner codewords of that
codeword. For the two messages of version 0.21.1 they returned the codewords of the certificates of
that version, and the model's inner codewords of them. For the all-zero message, for every message
with a single bit set (8 k1 messages per parameter set) and for 64 pseudorandom messages per
parameter set, they returned the codeword of our encoder and the model's inner codewords of it.
These are 195, 258 and 323 cases for HQC-1, HQC-3 and HQC-5, with no mismatch. The cases, with
their expected Reed-Solomon codewords, and the predictions were fixed by SHA-256, and the job
checked both values before it fetched the team's code. This is a test on these messages with one
compiler; it does not prove that the two encoders agree on every message. The programs, the hashed
cases and predictions, and the logs of the run are in
`hqc-dfr-certificates/team-code-runs/d1/item6/`.

**The messages of version 0.21.1.** Version 0.21.1 used two other messages:

    HQC-1  f570f07678ee76f77df3f66c7afd76f8
    HQC-5  79fffc707273f77878f7787476f6f0fdf4fc7577fae16a6367e76b78fee47ee3

Every one of the n1 symbols of RS.Encode(m) has low 7 bits at least 108 (HQC-1, n1 = 46) and at least
97 (HQC-5, n1 = 90). Their certificates and their bounds remain valid; they are restated after
Theorem 1.

**The setting.** The error e' = x r2 - r1 y + e follows Model 2 [HQC, Definition 6.1.2 and the steps
"weight of t_i" (Equation (8)), "sums" and "truncation" of Section 6.1.4]. The word decoded is
C.Encode(m) + Truncate(e', l), which is what HQC-PKE.Decrypt passes to C.Decode [HQC, Section 3.6].
The decoder is the pseudocode of Section 3.5. The event F is that more than t1 of the n1 inner blocks
are decoded by dRM.Decode to a byte other than the Reed-Solomon symbol sent; it is the event that
Equation (9) counts.

**Theorem 1.** In this setting, for the three messages at the head of this section:

- for the HQC-1 message, Pr[F] >= L1 with
  L1 >= 9.7745 x 10^-39, and L1 > 2^-127; precisely, L1 / 2^-127 >= 1.6630, and log2 L1 = -126.266170 to six
  decimals, 0.733830 bits above -127;
- for the HQC-3 message, Pr[F] >= L3 with log2 L3 = -193.395465 to six decimals. L3 is below 2^-192,
  by 1.395465 bits, so the lower side does not decide HQC-3;
- for the HQC-5 message, Pr[F] >= L5 with
  L5 >= 1.7450 x 10^-77, and L5 > 2^-256; precisely, L5 / 2^-256 >= 2.0205, and log2 L5 = -254.985221 to six
  decimals, 1.014779 bits above -256.

Here L1, L3 and L5 are dyadic rationals given exactly in the certificates, with denominator 2^1152
for HQC-1 and HQC-5 and 2^1280 for HQC-3, and the comparisons with 2^-127, 2^-192 and 2^-256 are
comparisons of integers. The values 2^-127, 2^-192 and 2^-256 are
those of the DFR column of Table 8.

For the two messages of version 0.21.1 the bounds are those of that version: for the HQC-1 message,
Pr[F] >= 8.9943 x 10^-39, with ratio to 2^-127 at least 1.5303 and log2 of the bound -126.3862 to
four decimals; for the HQC-5 message, Pr[F] >= 1.1808 x 10^-77, with ratio to 2^-256 at least 1.3672
and log2 of the bound -255.5487 to four decimals. These two bounds are dyadic rationals with
denominator 2^1152. The programs of section 5 reproduce both; for both, the record states that the
numerator is identical to the certificate's.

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

**The certificate.** The repository directory `hqc-dfr-certificates/` holds the certificates and a
verifier, `verify_hqc_lb.py`, that uses the Python standard library only. The two certificates of
version 0.21.1 are in `cert/`; the three of this version are in `hqc-bracket/`
(`HQC-1.best.cert.json`, `HQC-3.best.cert.json`, `HQC-5.best.cert.json`). The verifier is the file
of version 0.21.1, unchanged. The
verifier recomputes every number from the parameter tuple, the message and the configuration
written in the certificate, compares it with the certificate, and decides L > 2^-127 or L > 2^-256 as
a comparison of integers. For the HQC-3 certificate it decides L > 2^-192 the same way and finds it
false: that certificate records a bound below the Table 8 value, and the only check it fails is this
comparison. A self-test checks its building blocks against exact rationals and
exhaustive enumeration on small cases, and 31 certificates with one field changed are all rejected;
of the new HQC-1 certificate, 12 copies with one field changed were made, and all 12 were rejected.
One command, `python3 -I check_all.py`, first checks the files against the list of their SHA-256
values shipped with them, whose own SHA-256 the README gives, and then replays the self-test, the
certificates and the separate check of section 3; on the author's laptop it took 138 to 155 seconds
in the recorded replay (four runs side by side; section 3 of the README). It also passed from a
clean copy on a GitHub-hosted Linux runner, under CPython 3.9, 3.12, 3.14 and 3.15 and through
`check_all.sh`, with the same output apart from the times and the interpreter versions.
Before version 0.21.0 a separate floating-point computation of the same quantity for the two
messages of that version, written in a review session
that had not written the verifier, gave values 1.67 x 10^-7 bits (HQC-1) and 1.72 x 10^-7 bits (HQC-5)
above L; its results are recorded in `FIXLOG.md`, and its code is not part of the repository.
For the three messages of this version, widening every window by 25 percent raises log2 L by
1.670 x 10^-7 (HQC-1), by nothing at the precision of the record (HQC-3) and by 1.714 x 10^-7
(HQC-5).
The verifier has run on the
author's own machine, under CPython 3.9, 3.14 and 3.15, and on GitHub-hosted runners: inside
`check_all.py`, as said above, and, on the three certificates of this version, inside the bracket
checks under CPython 3.12.16, where it accepted the HQC-1 and HQC-5 certificates and rejected the
HQC-3 certificate on the comparison L > 2^-192 only. All are the author's runs.

## 5. An upper bound for every message, and the bracket

**The event G.** For one block, let G be the event that the codeword sent is not the unique nearest
codeword to the received block: some other codeword is at least as near. By linearity G depends on
the error of the block alone. FindPeaks returns a nearest codeword in every case, so a block that
is decoded wrongly lies in G, whatever byte was sent. Hence, for every message, F implies that more
than t1 blocks lie in G. Write P_G for the probability of that event, the probability that more
than t1 blocks are tied or worse.

**Theorem 2.** In the setting of section 4 (Model 2 and the decoder of Section 3.5), for every
message, Pr[F] <= P_G <= U, where

- HQC-1: log2 U1 = -122.222065;
- HQC-3: log2 U3 = -192.245268, and U3 < 2^-192;
- HQC-5: log2 U5 = -247.997270.

The logarithms are given to six decimals as the record prints them, rounded to nearest; as bounds,
use the two-decimal values of the next paragraph. The U are dyadic rationals
given exactly in the records (`hqc-bracket/upper-*.json` and `hqc-bracket/stage2-HQC-3.json`), and
the comparison with 2^-192 is a comparison of integers.

So in Model 2 and with the decoder of Section 3.5, the probability of the event of Equation (9) is,
for every message, at most 2^-122.22 for HQC-1 and at most 2^-247.99 for HQC-5, which is at most
4.78 and 8.01 bits above the Table 8 values, and below 2^-192 for HQC-3 (at most 2^-192.24).

**Corollary.** Let the law of e' over keys and coins be Model 2, let the inner decoder be the
pseudocode of Section 3.5, and suppose that RS.Decode returns m whenever at most t1 of the n1 inner
blocks are decoded wrongly. The specification's proof of Theorem 6.1 states this for the
bounded-distance decoder of the Reed-Solomon code [HQC]; we did not check it for the pseudocode of
RS.Decode, and no program of the repository implements RS.Decode. Neither G nor the coins of the
encryption depend on m. So for each key the maximum over m of
the probability of a wrong output is at most the probability, given the key, that more than t1
blocks lie in G. Averaging over keys, the delta of Definition 6.2.1 is at most P_G, hence at most
U: at most 2^-122.22 for HQC-1, below 2^-192 for HQC-3, at most 2^-247.99 for HQC-5.

**Why U is an upper bound.**

1. Given the weights of E in the blocks, the events G of the blocks are independent, block i with
   probability g(j_i). P_G is 1 minus the probability that more than n1 - t1 - 1 blocks are not in
   G. That probability does not decrease when a probability 1 - g increases, so upper bounds on g
   may be used. The chain of section 4, unchanged, then bounds it from below by a value L', and
   U = 1 - L'. Every window and every rounding lowers L' and so raises U.
2. For j < h, g = 0. For j >= d the bound 1 is used. For h <= j < d, G is the union of 127 events
   G_k: at least h of the errors lie in the support of the codeword c_k, or at least h lie outside
   it. The two alternatives are disjoint, so the sums S1, S2 and S3 of the probabilities of single
   events, of pairs and of triples are exact counts: S1 = 127 (B1(j) + T1(j)) / C(2d, j),
   S2 = 4 C(127, 2) Q2(j) / C(2d, j), and S3 from the 2667 triples with k xor l xor m = 0 and the
   330708 others.
3. If nu >= 1 of the 127 events occur, then nu - nu (nu - 1) / 127 >= 1, so
   Pr[G] <= S1 - 2 S2 / 127. For every integer i >= 1,
   Pr[G] <= S1 - (2 (2i - 1) S2 - 6 S3) / (i (i + 1)), because the right side is the expectation of
   f(nu), where f(0) = 0 and, for every integer nu >= 1, f(nu) - 1 = (nu - 1)(nu - i)(nu - i - 1) /
   (i (i + 1)) >= 0. HQC-1 and
   HQC-5 use the first bound. HQC-3 uses the second, with the best i at each weight; the first
   gives about 2^-190.64 for HQC-3, which is above 2^-192.

**The numbers (log2, six decimals as recorded).**

| | HQC-1 | HQC-3 | HQC-5 |
|---|---|---|---|
| L, message of section 4 | -126.266170 | -193.395465 | -254.985221 |
| P_G_lo | -125.464951 | -192.855075 | -253.848752 |
| U, third order | not computed | -192.245268 | not computed |
| U, second order | -122.222065 | -190.638727 | -247.997270 |
| Table 8 | -127 | -192 | -256 |

P_G_lo is the chain of section 4 with a = 127 in every block. A byte with low 7 bits 127 is decoded
wrongly exactly on G when h <= j < d, so P_G_lo is a lower bound on P_G. It is not shown to be a
lower bound on Pr[F] for any message. In each column the computed values above the Table 8 row are
in increasing order as integers. So the probability that more than t1 blocks are tied or worse is, in Model 2, between
2^-125.47 and 2^-122.22 for HQC-1, between 2^-192.86 and 2^-192.24 for HQC-3, and between 2^-253.85
and 2^-247.99 for HQC-5: at least 1.53 bits above the Table 8 value for HQC-1, at least 2.15 bits
for HQC-5, and below 2^-192 for HQC-3.

**The messages.** For each parameter set we solved the linear conditions "bits 6 and 5 of every
code symbol are set", with bit 4 also set on symbols 0 to 9 (HQC-1), 0 to 47 (HQC-3) and 0 to 49
(HQC-5), counted from 0. The search takes the symbols in index order and skips a symbol whose bit-4
condition is dependent on, or inconsistent with, the conditions before it; within these ranges no
symbol was skipped (field `system.bit_4_symbols` of `hqc-bracket/search-HQC-*.json`). The
conditions have rank 102, 160 and 230, and the families have 2^26, 2^32 and 2^26
messages. Each family was enumerated in full and ranked by the sum of the low 7 bits of the symbols.
L was built for the top eight messages and for the earlier message (the message of version 0.21.1,
or for HQC-3 the message of section 8.3), and the largest L is the one reported. The best messages
have mean low 7 bits 120.0000, 121.5357 and 120.5333. The search computes the symbols by evaluation
at powers of the specification's primitive element alpha = 0x03 [HQC, Section 2.1 and Table 1]. For
HQC-3, the conditions of the family force bit 4 to 0 on six of the eight remaining symbols
(symbols 48, 49, 50, 51, 52 and 54, counted from 0) and to 1 on the other two (53 and 55), so no
HQC-3 message has every symbol with low 7 bits at least 112.

**Checks.** On three small codes, by enumeration of every error pattern: a wrong byte implies G for
every byte; the byte whose low bits are all ones fails exactly on G; the exact count of G lies between the
Dawson-Sankoff count and each upper count. The counts behind S1, S2 and both parts of S3 are checked
by enumeration at h = 2 and h = 4. On two of the three small codes the probability that a block
fails is not monotone in the integer order of a, so a larger a is not always worse, and the ranking
above is a first-order criterion. The complement programme, fed the Dawson-Sankoff table with
a = 127, gives the enclosure value U_ds, which is above the direct chain P_G_lo as integers, by
about 1.67 x 10^-7 bits (HQC-1), 1.06 x 10^-15 bits (HQC-3) and 1.72 x 10^-7 bits (HQC-5). The third-order path, fed the second-order table, reproduces the second-order U of HQC-3 as
identical integers. The third-order count for HQC-3 at full size was recomputed by a second program,
`s3_recount.py`, written in a separate session of the same model without sight of `block_s3.py`: its
72 checks pass, and its digest of the counts over j = 160, ..., 319 is identical to that of
`block_s3.py`. The message search agrees with brute force on a subfamily of 2^10 messages for each
set. The windows can only raise U. The tuner `tune_upper.py` measured the mass they drop, in exact
integers, by running the computation of U with g = 0 in every block, where nothing should be lost:
2^-189.02 (HQC-1), 2^-272.12 (HQC-3) and 2^-305.40 (HQC-5). These values enter no bound.

**Limits.**

- Everything is inside Model 2, for the event F, with the pseudocode decoder of Section 3.5.
- No known message attains U. Nothing here says where between L and U the largest probability over
  messages lies.
- Each L is the largest among nine messages: the top eight of the stated family in the ranking by
  the sum of the low 7 bits, and the earlier message. L was not computed for the other members of
  the family, and the ranking is a first-order criterion.
- For HQC-3 the bound concerns the threshold 2^-192 of Table 8, not the value of Table 16. The event
  still depends on the message (section 3), and the step of Section 6.2.2 is not repaired by this.
- The Corollary bounds delta from above only, and supposes that RS.Decode returns m whenever at
  most t1 blocks are decoded wrongly; this is cited from the specification, not checked.
- Whether the bound of Proposition 6.1.4, with every two-way tie counted as a failure, stays below
  2^-192 for HQC-3 was not computed. Our second-order bound, about 2^-190.64, does not.
- A third-order upper bound for HQC-1 and HQC-5 was not computed.

**Where the numbers were computed and checked.** All values were computed on the author's laptop
under CPython 3.15.2 on 3 and 4 December 2026. The predictions for every quantity were fixed by
SHA-256 before any bracket program existed (`hqc-bracket/PREDICTIONS-bracket-v1.md`);
`hqc-bracket/RESULTS-bracket.md` lists each with its outcome. Three predictions missed, all for
HQC-3: the rank and size of the family (predicted 168 and 2^24, found 160 and 2^32), the mean low 7
bits of the best message (below its range by 0.76), and P_G_lo (below its range by 0.055 bits).
Prediction P8 gave HQC-3 "not decided" with 85 percent; it was judged on the second-order U, which
leaves HQC-3 undecided. The third-order U then decided HQC-3 from above, an outcome to which the
predictions gave at most 15 percent. A note written by the model that designed the bracket, after the
second-order result and before any stage 2 program ran, whose SHA-256 was recorded at 22:41 UTC on
3 December 2026 (`hqc-bracket/NOTE-stage2-expectation.md`), says that the design had given that
outcome 25 percent and puts it at about two in three. P9, the third-order U, was in its predicted range, -192.4 to
-191.3, whose central value, -191.8, is above -192. The
bracket programs load the verifier of version 0.21.1 unchanged, after checking its SHA-256. For each
parameter set, L, P_G_lo, the enclosure value and the second-order U were recomputed on
GitHub-hosted runners (AMD EPYC and Intel Xeon processors, CPython 3.12.16) from the archive of
version 0.21.1 and the bracket programs, and the recomputed numerators and denominators equal the
recorded ones (480 s, 2657 s and 5648 s). The third-order table and U3 were recomputed the same way
(1810 s). The logs of these runs are in `hqc-bracket/logs/runner/`. These are replays of the same
programs on a second machine and a second CPython version.
They are not an independent implementation. The README of `hqc-dfr-certificates/` gives the
commands.

## 6. What this shows, and what it does not

**What it shows.** Under three conditions, for the HQC-1 and HQC-5 messages of section 4, the
probability of the
event that Equation (9) counts is above the Table 8 value, by at least 0.73 bits (HQC-1) and
1.01 bits (HQC-5); for the two messages of version 0.21.1 the factors are at least 1.5303 and
1.3672. The conditions are: (i) the error follows Model 2; (ii) failure means the event F;
(iii) the decoder is the pseudocode of Section 3.5. Together with section 3, this answers the question
of section 1 for the text as written: Section 6.1 bounds the event of Equation (9) for a uniform
message, and for these messages the Table 8 value is not an upper bound on it. Under the same
conditions, for every message, the probability of that event is at most 2^-122.22 for HQC-1 and at
most 2^-247.99 for HQC-5. For HQC-3 it is below 2^-192 for every message; the event still depends on
the message, and the step of Section 6.2.2 is not repaired by this.

**What it shows about delta, and what it does not.** Model 2 is a law of e' over the key pair and
the encryption
coins together. For every fixed m, delta of Definition 6.2.1 is at least the probability, over keys
and coins, that decryption returns a message other than m, because the expectation of a maximum is
at least the maximum of the expectations. That probability is at most Pr[F] if RS.Decode returns m
whenever at most t1 inner blocks are wrong, which the proof of Theorem 6.1 states for the
bounded-distance decoder [HQC] and which we did not check for the pseudocode of RS.Decode. The lower
bounds of section 4 are on Pr[F], not on the probability of a wrong output. RS.Decode is a
best-effort decoder that
corrects only the k1 message positions [HQC, Section 3.5.2], and on some outcomes in F it may still
return m. So we do not show that delta exceeds the Table 8 value. From above the situation is
different, because the event G of section 5 does not depend on the message. Under conditions (i)
and (iii), and with the supposition on RS.Decode stated there, the Corollary of section 5 gives
delta <= U: inside Model 2, delta is at most 2^-122.22 for HQC-1, at most 2^-247.99 for HQC-5, and
below 2^-192 for HQC-3. Whether delta is above the Table 8 value at all, for HQC-1 or for HQC-5, is open.

**In a hybrid.** A KEM such as HQC can be one part of a hybrid KEM, which combines two components.
The CFRG draft on hybrid KEMs says that such a construction "guards against the failure of either
component regardless of the cause" [CBG26, introduction]; failure there means a broken component,
that is security. For correctness the direction is the opposite one, and a search of the draft's
text found no statement on how the correctness errors of the two parts combine. The elementary
statement is this. If the shared secret of the hybrid is computed from the shared secrets of its
parts and from public values, decapsulation returns the right secret whenever both parts do, so the
probability that it does not is at most the sum of the two parts' probabilities. A correctness
bound of the HQC part therefore enters the bound of the hybrid as one term. For the correctness of
honest decapsulation the message is uniform, and the analysis of Section 6.1 is the one that
applies. Where an argument about
a hybrid needs the delta of Definition 6.2.1 for its HQC part, as Theorem 6.4 needs it for HQC
alone, the values that this note supports are the upper bounds of the Corollary, inside Model 2,
for the decoder of Section 3.5 and with the supposition on RS.Decode stated there: at most 2^-122.22 for HQC-1, below 2^-192 for HQC-3, at most
2^-247.99 for HQC-5. The lower bounds of section 4 do not carry into a hybrid in this way: the note
gives no lower bound on decryption failure of HQC, and so none for a hybrid. This paragraph is
framing, not a result, and the observation is not new.

**Not claimed.**

- No attack, no key recovery and no weakness of HQC in use. In HQC-KEM.Encaps the message is drawn
  uniformly [HQC, Section 3.7, page 42], so the uniform-message analysis of Section 6.1 is the one that
  applies to honest encapsulation. This note concerns the delta that Theorem 6.4 uses.
- Nothing about real HQC errors outside Model 2. The specification compares Model 2 with
  simulations, and Bombar, Resch and Wiedijk [BRW25] found cases in which the model of the error with
  independent coordinates, which the specification calls Model 1, fails; every bound here, from
  below and from above, inherits whatever
  Model 2 misses.
- No bound for the decoders of the reference or the optimized implementation, or for any deployed
  code: every probability in this note is for the pseudocode of Section 3.5. We ran functions of
  the reference implementation of release v5.1.0 on constructed inputs: its encoders on the
  messages of section 4, and its decoder on the example of section 3 and on a sample of tied words
  (section 8.5). On those inputs its outputs equalled those of our model of the specification.
  These are tests on chosen inputs, with one compiler. They do not show that the reference decoder
  equals the pseudocode on every word, and they say nothing about decryption or decapsulation.
  Section 8.5 also says what the HQC decoder audit of pq-verify [Mai26] has tested on the reference
  decoder, and that the optimized (AVX2) decoder of release v5.1.0 has a defect in its peak search,
  reported by pq-verify (N. C. Maino) [Mai26] and T. Ahmadieh [Ahm26], which our run reproduced, so
  condition (iii) does not hold for it.
- No message that attains an upper bound, and nothing on where between the bounds the largest
  probability over messages lies. The lower bounds are for the messages of section 4; each is the
  largest of nine that were computed, for the top eight messages of the family that section 5 states
  and for an earlier message.
- Nothing about the HQC-3 value of Table 16. For HQC-3 only the threshold 2^-192 of Table 8 is
  compared, and only from above.
- No statement that these observations are new; section 7 says what was read.

**What would overturn the values.** Each comparison of a lower bound with Table 8 survives any
correction that lowers
L by less than the margins above. The comparison for HQC-3 survives any correction that raises U3
by less than 0.24 bits. These would change the values or their meaning: a reference
decoder that resolves ties or orders the Hadamard coefficients differently from the pseudocode (on the
tied blocks of its suite the audit [Mai26] obtained the lowest-index answer from builds of v5.0.0 and
of commit 71090d4, and on a sample of constructed tied words we obtained it from builds of v5.1.0;
section 8.5); a
reading of Definition 6.1.2 or of the three steps of Section 6.1.4 other than the one the verifier
implements; an error in the verifier that lets a rounding go up or a count be too large; an error
in the bracket programs that lets U be too small, in particular an undercount of the triples behind
S3, which `s3_recount.py` recounts at full size; a
transcription error in the generator polynomials, which the verifier checks against their roots, or
in the parameters, which for HQC-1 and HQC-5 the two programs transcribe separately and the second
program also checks against the specification's rule for n and the values it prints in Tables 12
and 15, and which for HQC-3 the verifier transcribes and a third program, `hqc3_params_check.py`,
transcribes again and checks against the rule for n and the values of Table 15 (a change of one unit
in w, in wr or in we fails that check); a revised specification.

## 7. Credit and context

The scheme, its decoder, the tie-breaking lemma and the claims of Tables 8 and 16 are those of the
HQC team [HQC]. Section 6.1.5 of version 5.1 states the role of the deterministic tie rule and the
hypothesis on which the factor 1/2 rests; this note follows from reading that section next to
Definition 6.2.1. The specification credits Model 2 to its reference [11], which is [BDMPRW25], and
Equation (9) to its references [35] and [11], which are [MTV25] and [BDMPRW25]; we read both papers on
2 December 2026 (the sweep record says how fully) and use Model 2 and Equation (9) as the
specification states them. The general point that a failure rate gives delta-correctness for a
message-agnostic
scheme is due to Drucker, Gueron, Kostic and Persichetti [DGKP21]. For ML-KEM, the abstract of
[Ste26] states proofs, in the (quantum) random oracle model, of bounds on the failure probability of
every message chosen independently of the key pair and on delta, formally verified in Lean 4; we read
the abstract only. The bounds of section 5 are for HQC and hold only inside Model 2. The tools of section 4 (a
second-moment lower bound, a dynamic programme, integer arithmetic with directed rounding) are
standard, and we claim none of them. The two upper bounds of section 5 are inequalities of
Bonferroni type, proved there in a line each, and we claim neither. Slides by E. Boros [Bor] credit
the first, S1 - 2 S2 / N for N events, to Kwerel (1975), to Sathe, Pradhan and Shah (1980) and to
Platz (1985), and the third-order form of the second to Kwerel (1975) and to Boros and Prékopa
(1989); we have not read those papers. The statement on hybrids in section 6 is elementary.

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
index, as FindPeaks does (section 8.5). Its symmetry check, whose symmetries include adding a
codeword, skips blocks with more than one nearest codeword, and its source gives the reason: there "the
lowest-index rule then picks by numbering, which no symmetry respects" [Mai26, `pq_verify/hqc.py`,
function `tied`, committed on 19 October 2026]. This states in general form the fact that section 3 shows
by an example as the failure of translation invariance, and it was public before this note. The audit
draws from it no statement about the failure rate or about fixed messages. Earlier still, a paper on
HQC decoding on devices with a neural processing unit [VNP+26, Sections 3.1 and 3.2.3] states the
rule (the transform coefficient of largest absolute value, the smallest index on ties), says that
another choice among coefficients of equal absolute value may change the decoded output, and keeps
the rule in its vectorised decoder; it says nothing about the failure rate or about the message.

We make no statement on whether these observations appear elsewhere. The repository holds a dated
record of what was searched, what was read in full and what was not
(`SWEEP-RECORD-HQC-DFR-2026-11-17.md`, brought up to date on 5 December 2026), and of the private
notice given to the HQC team before this note (`hqc-dfr-paper/PROVENANCE.md`). On 5 December 2026 the
specification still stood at the edition of 9 November 2026. On that date the record was extended to
bounds for every message on the failure probability of HQC and on its delta (section 10 of the
record). None of the sources found states such a bound for the decoder of Section 3.5 with its tie
rule; the specification and [BDMPRW25] state theirs under the premise that failure does not depend
on the message (section 2).
The HQC team was given private notice of the results of this revision on 9 December 2026 (01:31 UTC), before
its release.

In a personal communication of 2 December 2026, P. Gaborit wrote:
"HQC team agreed on the fact that the choice procedure for tie-breaking has to be modified to fix a
potential few bits loss in the DFR for HQC-1."

The weights of section 4 (w = 67 and wr = 76 for HQC-1, w = 132 and wr = 150 for HQC-5) are those of a
change of parameters that NIST has said it plans to adopt in the initial public draft of FIPS 207, the
planned standard for HQC; in the same message NIST asked to hear whether the change "has significant
drawbacks or weakens security" [Rob26].
For HQC-3 they are w = 101 and wr = 114; the changelog of version 5.1 of the specification raises w
by 1 for HQC-1, HQC-3 and HQC-5, and wr by 1 for HQC-1 and HQC-5 [HQC, Changelog].
NIST has also said that "the draft FIPS will encourage
implementations to make the RMRS decoder available for testing" [Per26]. No draft of FIPS 207 had been
published on 2 December 2026.

## 8. Questions

**8.1.** What is the largest probability of F over all messages in Model 2, for the decoder of
Section 3.5, and which message attains it? Sections 4 and 5 bracket it: between 2^-126.27 and 2^-122.22 for HQC-1, between 2^-193.40 and
2^-192.24 for HQC-3, and between 2^-254.99 and 2^-247.99 for HQC-5. The lower ends are, for each
parameter set, the largest of the nine lower bounds that were computed (for the top eight messages
of the family of section 5 and for an earlier message); the upper ends bound P_G, the probability
that more
than t1 blocks are tied or worse, which bounds Pr[F] for every message. Which message attains the
largest probability, and where in the bracket it lies, are open. A third-order upper bound for
HQC-1 and HQC-5, of the kind used for HQC-3, was not computed.

**8.2.** How much of F leads to a wrong output of RS.Decode? A lower bound on that share would turn
Theorem 1 into a statement about delta. For orientation only: if the wrong blocks were spread
uniformly over the n1 positions, the share of outcomes with exactly t1 + 1 wrong blocks all in parity
positions would be C(30,16)/C(46,16), about 1.47 x 10^-4, for HQC-1 and C(58,30)/C(90,30), about
4.32 x 10^-8, for HQC-5. These are exact values of a heuristic model, not bounds.

**8.3.** HQC-3 is decided from above at the threshold of Table 8, inside Model 2 and for the
decoder of Section 3.5: by Theorem 2 the probability of the event of Equation (9) is below 2^-192
for every message, by at least 0.24 bits. It is not decided from below: the largest of the nine
lower bounds that were computed (for the top eight messages of the family of section 5 and for an
earlier message) is 2^-193.40. Version 0.21.1 reported, for the HQC-3 message
7bf7fd7878fefaf87ff27270fef0f0f86c69e360eff3ebf7
(message[0] first), given to the HQC team on 10 November 2026, a floating-point bracket computed on
that day by one program, without Monte Carlo and without certification, of [2^-193.57, 2^-191.22].
The chain of section 4 gives log2 L = -193.566070 for that message, and section 5 replaces the upper
end. Open for HQC-3: where between 2^-193.40 and 2^-192.24 the largest probability of that event
over all messages lies.

**8.4.** Two ways to close the step suggest themselves. One is to state delta for every message,
for example by counting every two-way tie as a failure in Proposition 6.1.4. Section 5 measures
that way inside Model 2: counting every tie as a failure gives a probability between 2^-125.47 and
2^-122.22 for HQC-1 and between 2^-253.85 and 2^-247.99 for HQC-5, so for these two sets it cannot
keep the values 2^-127 and 2^-256. For HQC-3 the probability that more than t1 blocks are tied or
worse is between 2^-192.86 and 2^-192.24, below 2^-192; whether the bound of Proposition 6.1.4
itself stays below 2^-192 with every two-way tie counted was not computed. The other is a tie rule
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

**8.5.** Does the reference implementation agree with the pseudocode on ties? Others have tested the
tie rule of the compiled reference decoder on a sample, and on 3 December 2026 we tested it on
another, in builds of release v5.1.0. On every tied word of both samples the answer was the lowest
index. The HQC decoder audit of pq-verify [Mai26] runs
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
compared (3 December 2026). Not tested by the audit: the decoder of a build of release v5.1.0
itself; more than 12 constructed
two-way ties per parameter set; constructed two-way ties at distances other than d/2; and blocks of
the messages of section 4. The next two paragraphs say which of these we have since run. T. Ahmadieh
[Ahm26] ran decoders of v5.1.0, the
reference decoder among them, on simulated decryption noise and on built blocks, and compared the
team's decoders with one another, not with a decoder written from the specification; those tests do
not single out tied blocks.

On 3 December 2026, after version 0.21.1 of this note was released, we ran the reference tree
(`src/ref`) of the HQC team's release v5.1.0 (gitlab.com/pqc-hqc/hqc, commit 06567cc), compiled with
GCC 13.3.0 at -O3, with and without the team's warning flags, on a GitHub-hosted x86_64 runner. The
predictions, among them the decoded bytes expected in the example, were fixed by SHA-256 before the
team's code was run. Each output was compared with that of a model of the specification's decoder
that shares no code with the team's files: the model returns the nearest codeword and, when several
are nearest, the one with the smallest low 7 bits. This way of testing a compiled decoder is that of
the audit [Mai26]. The first test was the example of section 3, for the HQC-1 and HQC-5 messages of
version 0.21.1. The team's code_encode produced, block for block, the model's inner codewords of the
Reed-Solomon symbols in the certificates of version 0.21.1 (46 of 46 and 90 of 90 blocks). With the
pattern e of section 3 in the last t1 + 1 blocks, the team's reed_muller_decode returned a wrong
byte in exactly those blocks (16 for HQC-1, 30 for HQC-5) and in no other. The same pattern in the
same blocks left every block of the all-zero message correct. With e in any single block, that block
was decoded wrongly (46 of 46, 90 of 90). Each of these outputs equalled the model's. With e in the
last t1 + 1 blocks, the team's code_decode returned a message different from the one encoded, and
returned the all-zero message when that was the one encoded. This is the output of code_decode for
this one choice of blocks; the logs hold the bytes.

The second test was on ties. For each of the 65 024 ordered pairs of bytes with different low 7
bits, the harness builds four words at distance d/2 from both codewords of the pair: three have
exactly two nearest codewords, and one has four. That is 260 096 cases per parameter set, a sample
of tied words and not all of them; two of the three two-way families hold the same words, with the
two codewords of the pair exchanged. In every case, in the builds for HQC-1, HQC-3 and HQC-5, the
reference decoder returned the nearest codeword of smallest index. Its reed_muller_encode gave the
model's codeword for each of the 256 bytes, and its decoder returned the model's answer on these 256
codewords and on a path family: for each ordered pair, the words obtained by changing, one at a time
and in ascending order, the positions where the two codewords differ (12 549 632 cases at
multiplicity 3, 20 872 704 at multiplicity 5). Two altered models were run as controls. One with the
tie order reversed disagreed with the reference decoder on all 65 024 cases of the first family, and
one that orders by the whole byte disagreed on 16 256 of them, so the comparison can see another tie
rule. The limits are these. Only reed_muller_encode, code_encode, reed_muller_decode and code_decode
were called, on constructed words, with one compiler. The predictions on the example concern the
reference tree only, and nothing is reported here on the example for the AVX2 tree. No statement is
made about decryption or decapsulation. Still not run, by the audit or by us: two-way ties built in
other ways, among them all those at distances other than d/2, and the decoder on blocks of the three
messages at the head of section 4 (section 4 reports the encoders on them). After the first run was
seen, the program that judges the logs was changed twice: to judge a configuration added for the
second run (next paragraph), and, after a review, to report build failures, void predictions and
unpredicted observations under their own labels. The stored logs of both runs were then judged
again; no prediction was changed, and both judgements are in the release. These are the author's
runs. The predictions, the harness and the logs are in `hqc-dfr-certificates/team-code-runs/`.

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
that of commit 71090d4 and contains both defective lines; we read it. [Ahm26] reproduces both
defects in builds of v5.1.0: the first on blocks built like the
example of the report, the second under GCC 13.3 at -O2 and -Os. In the job of 3 December 2026
described above, we also built the AVX2 tree of release v5.1.0 with GCC 13.3.0 and ran its
reed_muller_decode on the same words. What follows reproduces one of the two defects that pq-verify
(N. C. Maino) [Mai26] and T. Ahmadieh [Ahm26] report, and observes behaviour consistent with the
other; it reports no new defect. At -O3, with the team's flags and
without its warning flags, the builds for the three parameter sets showed the first defect as
predicted. On the path family 2 015 744 outputs per build differed from the model, and on one of
the four tie families 32 512 did. On the 256 codewords and on the other three tie families none
did. Every output equalled that of an emulation of the file's search, fixed with the predictions.
By that emulation the differing outputs on the path family lie at 31 steps of each path, inside
the unique-decoding radius of the nearer codeword of the pair, and are the farther one. The second
defect could not be tested as predicted. The predicted build, the team's flags with -O2 in place of
-O3, was refused by GCC, which under the team's -Werror stops at line 232 of the file (`'tmp' is used uninitialized`),
so that prediction was not tested. The terms fixed with the predictions call any other result "not
reproduced under these flags" (at release v5.1.0) and do not list a refused build among the
conditions that void a prediction; in those terms the second defect was not reproduced. After this
failure, and outside the
predictions, the same line without -Werror was built and run: on the 256 codewords it returned
every byte with its top bit set (128 of 256 wrong). This is consistent with the second defect as
[Mai26] and [Ahm26] describe it. It is a recorded observation, not a tested prediction.
The same job also built and ran the AVX2 tree at the head of merge request 20 (commit 85777a6); its
rows are in the results files of `hqc-dfr-certificates/team-code-runs/` and are not reported here.

**8.6.** The specification compares Model 2 with simulations (Table 15; Figure 5, whose axes are cut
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

The tests on the HQC team's code (sections 4 and 8.5) compare the outputs of its compiled functions
with those of our model of the specification; for the decoder the model is an exact decoder that
breaks ties to the lowest index, which is the way of testing of N. C. Maino's pq-verify. Their
results on the AVX2 decoder reproduce one of the two defects reported by N. C. Maino and by
T. Ahmadieh, and are consistent with the other. The predictions,
the harnesses and the model were written by Claude (Anthropic), directed by the author. Claude
Mythos 5.2 (Anthropic) reviewed the predictions of the decoder tests before they were hashed and
their results after the runs, and wrote the passages of this version that report both tests. The
runs were made on GitHub-hosted runners.

The bracket of version 0.23.0 was designed by Claude Mythos 5.2 (Anthropic) on 3 December 2026. The
same model wrote the bracket programs, the third-order argument, the tuner and `s3_recount.py`, and
reviewed the results; that review was a second reading by the designer, not an independent review.
It also drafted the text of this version, from the records and the note of version 0.21.1.
`forced_bit4.py`, `hqc3_params_check.py`, step 0 of `check_all.py`, the runs, the checks, and the
check of every number of that draft against the certificates and the records before any edit were
made by Claude (Anthropic), directed by the author.
Every review so far was made by Claude.
This revision was reviewed three times before its release by Claude Mythos 5.2 (Anthropic): twice on
5 December 2026 (00:43 to 00:56 UTC and 05:07 to 05:20 UTC) and once on 8 December 2026 (22:20 to
22:32 UTC), the third time with the release notes, the commit message, the release script and the
two texts that give notice of the results (to the HQC team, and a comment for public posting), each
time reading files and running nothing. A separate check by Claude tested each finding against the
files, or by experiment on copies, before any change (first review: 22 confirmed, two confirmed in
part, three answered, one refuted; second review: 13 confirmed, three refuted; third review: 16
findings confirmed and, of seven doubts, three taken, one confirmed, two refuted, one left
unchanged). After the second review `check_all.py` passed from a clean copy on a GitHub-hosted
runner. On 8 December 2026 a session of Claude Fable 5.2 (Anthropic) that had made none of the
changes gated the fourth candidate, running the checks, the longer runs and every earlier test case
of the checker; of the five defects it reported, all in texts, a separate check confirmed four,
which were fixed, and refuted one. A second such session then gated the fifth candidate and the
staged release, with trial runs of the release script on copies; it found one defect, in that
script, which was fixed, and it checked the two texts of notice against this note (nine findings,
fixed or answered). The changes that followed the third review were made by a session of Claude
Fable 5.2 and are the sixth candidate. A fresh agent of Claude Fable 5.2 that had made none of the
changes, started and briefed by that session, then checked the sixth candidate, the staged release
and the two texts of notice (8 December 2026, 23:35 UTC, to 9 December 2026, 00:24 UTC): it ran
`check_all.py` from a clean copy, obtained the changed texts byte for byte from the edit script,
read the texts of notice against this note, and ran the release script on copies. It found no
defect in the candidate or in the texts of notice, and two in a working description of the staged
release, which were corrected. The notice of section 7 had first been planned for 10 December 2026;
the one date that names its day, in the comment, was changed to 9 December 2026 before the send,
and a fresh agent of Claude Fable 5.2 that had not made the change found it to be the only
difference from the checked texts (9 December 2026, 01:16 to 01:29 UTC). The notice was sent with
the sixth candidate attached. The date of the notice in section 7, its row in `PROVENANCE.md` and
this record of the last checks were entered afterwards and are outside those checks; they change
no file of `hqc-dfr-certificates/`. Record: `FIXLOG.md`, H-63 to H-71.

## Changes in version 0.23.0

This version revises version 0.21.1 (3 December 2026, doi:10.5281/zenodo.24770244). Version 0.21.1
had corrected the
description of the checks in version 0.21.0 (2 December 2026, doi:10.5281/zenodo.24763552), cited
the HQC decoder audit of pq-verify [Mai26], HQC issues 39 and 46, merge request 20 and [Ahm26], and
tied the checks to a list of file hashes, without changing the argument, the certificates or the
numbers. The argument of sections 2 and 3 is unchanged, and the two certificates of version 0.21.1
and their numbers remain valid. New in this version: section 5, with an upper bound for every
message on the probability of the event of Equation (9) inside Model 2 and for the decoder of
Section 3.5 (Theorem 2), the bound on
delta that follows from it under a supposition on RS.Decode taken from the specification
(Corollary), and the record of the predictions and replays; in section 4,
three messages found by a search of stated families, one of them for HQC-3, with larger lower bounds
for HQC-1 and HQC-5 (Theorem 1), and a comparison of our encoder with the team's, run on 4 December
2026; in section
6, the paragraph on hybrids; in section 8.5, our runs of 3 December 2026 on release v5.1.0 of the
team's code: the example of section 3 and a sample of tied words on the reference decoder, and a
reproduction on the AVX2 decoder of one of the two defects that pq-verify (N. C. Maino) [Mai26] and
T. Ahmadieh [Ahm26] report. Version 0.21.1 said, in its
sections 3, 5 and 7.5 and under [Ref], that we had not compiled or run the team's implementation.
That was true when it was released, at 05:25 UTC on 3 December 2026; the first of these runs began
at 09:32 UTC on the same day. Those sentences are replaced here. Changed to agree with these: the
title, the box at the head, the
abstract, the last paragraph of section 1, the example at the end of section 3 (now said of the two
messages of version 0.21.1, and extended to the new ones), the certificate paragraph of section 4,
the paragraphs of section 6 on what is shown, on delta, on what is not claimed and on what would
overturn the values, sections 8.1, 8.3 and 8.4 (HQC-3 is decided from above; the option of counting
every tie is measured), the sentence of section 3 on [Ref], section 7 (the credit for the tools of
section 5 and the sources of its two upper bounds, the paper [Ste26] on ML-KEM, the paper [VNP+26]
on the tie rule, the weights of HQC-3, the notice of this revision, the date of the sweep record), section 8.5 (its opening and the list
of what was not tested), the acknowledgments, and the references ([Bor], [CBG26], [Ste26] and
[VNP+26] added; [HQC] and [Ref] amended). The sections after the new section 5 are renumbered: sections 5, 6
and 7 of version 0.21.1 are sections 6, 7 and 8. The verifier is unchanged. The bracket programs,
their records and the three new certificates are in `hqc-dfr-certificates/hqc-bracket/`. The
predictions, the programs and the logs of the runs on the team's code are in
`hqc-dfr-certificates/team-code-runs/`. The README of `hqc-dfr-certificates/` says what each check
proves and gives the commands.

## References

- **[HQC]** P. Gaborit, C. Aguilar-Melchor, N. Aragon, S. Bettaieb, L. Bidoux, O. Blazy, J.-C. Deneuville, E. Persichetti, G. Zémor, J. Bos, A. Dion, J. Lacan, J.-M. Robert, P. Véron, P. L. Barreto, S. Ghosh, S. Gueron, T. Güneysu, R. Misoczki, J. Richter-Brockmann, N. Sendrier, J.-P. Tillich and V. Vasseur, *Hamming Quasi-Cyclic (HQC)*, specification Version 5.1 (2026/11/09), https://pqc-hqc.org/doc/hqc_specifications_v5.1.pdf, 72 pages, SHA-256 45be0bc16b6a44836a5f6d9f7bafbaf39e368d0bceac6aa1fea64d1320471b2f. Sections 3.5 to 3.7, 4.1, 6.1 and 6.2 read in full; Section 2.1 and Table 1 read for the field and its primitive element, and the changelog for the change of parameters.
- **[DGKP21]** N. Drucker, S. Gueron, D. Kostic and E. Persichetti, *On the applicability of the Fujisaki-Okamoto transformation to the BIKE KEM*, International Journal of Computer Mathematics: Computer Systems Theory 6(4) (2021) 364-374, doi:10.1080/23799927.2021.1930176. Read in full (the copy in the NSF Public Access Repository).
- **[Ref]** HQC reference implementation, file `src/ref/reed_muller.c`, repository gitlab.com/pqc-hqc/hqc, release v5.1.0, SHA-256 of the file 944cd1fcea047b1d0da32a02d63e15969d7546511925862ceec58c417a46bd24. Read. Its encoding and decoding functions were run by us on 3 December 2026, in builds of the reference tree at commit 06567cc of this release, on constructed words (section 8.5). The comparison of section 4 ran reed_solomon_encode and code_encode of the reference build (`src/ref` with `src/common`) at this release on 4 December 2026.
- **[ABP26]** A. Annechini, A. Barenghi and G. Pelosi, *On the Decoding Failure Rate of HQC*, IACR Cryptology ePrint Archive, Paper 2026/795 (ISIT 2026). Reference [2] of the specification. Read in full.
- **[Ahm26]** T. Ahmadieh, *Implementation Defects in HQC's Optimized Decoder: Reproduction, Downstream Exposure, and Decryption-Failure Impact*, draft of 15 November 2026, https://github.com/Tarekswd/PHOENIX-PQ (file `paper/main.tex` at commit bef6354ee1), and the author's comment of 6 November 2026 on issue 46 of gitlab.com/pqc-hqc/hqc. Both read in full on 3 December 2026.
- **[BDMPRW25]** S. Bitzer, J.-C. Deneuville, E. Munisamy, B. Purtipli, S. Ritterhoff and A. Wachter-Zeh, *HQC Beyond the Standard: Ciphertext Compression and Refined DFR Analysis*, IACR Cryptology ePrint Archive, Paper 2025/2259 (EUROCRYPT 2026). Reference [11] of the specification. Read in full.
- **[Bor]** E. Boros, *Polynomially computable sharp probability bounds*, slides, RUTCOR, Rutgers University, undated, https://rutcor.rutgers.edu/Boros.pdf. Read on 5 December 2026 for the credit of the two upper bounds of section 5.
- **[BPW26]** S. Bitzer, B. Purtipli and A. Wachter-Zeh, *Improved Codes and Decoders for HQC*, IACR Cryptology ePrint Archive, Paper 2026/656. Read in full.
- **[BRW25]** M. Bombar, N. Resch and E. Wiedijk, *On the Independence Assumption in Quasi-Cyclic Code-Based Cryptography*, arXiv:2501.02626v1 (2025). Read in full.
- **[CBG26]** D. Connolly, R. Barnes and P. Grubbs, *Hybrid PQ/T Key Encapsulation Mechanisms*, Internet-Draft draft-irtf-cfrg-hybrid-kems-12, IRTF Crypto Forum Research Group, Informational, 6 July 2026. Read at source on 4 December 2026: the introduction and Section 4.1; the whole text searched for "correct", "failure", "probability" and "delta".
- **[GLJ+26]** C. Guan, L. Luo, H. Jiang, J. Hou, T. Yu, H. Wang, K. Li and L. Qu, *Compact HQC with new (un)balance*, IACR Cryptology ePrint Archive, Paper 2026/461. The parts on the inner decoder read in full (Sections 1, 2 and 3.4, Appendix D.1); the rest searched.
- **[Mai26]** N. C. Maino, *pq-verify: Independent verification for post-quantum cryptography implementations*, version 2.21.0 (28 November 2026), doi:10.5281/zenodo.24634847, https://github.com/bigDSanalyst/pq-verify. Its HQC decoder audit was added in version 2.12.0 (16 October 2026). Read on 3 December 2026 at commit d695f19872 of 1 December 2026, which is later than the archived version 2.21.0: `pq_verify/hqc.py` and `pq_verify/hqc_audit.py` (last changed on 19 October 2026), the section "HQC decoder audit" of AUDITS.md in full, and the HQC part of the entry of version 2.12.0 in CHANGELOG.md. Read the same day: issues 39, 46 and 56 and merge request 20 of gitlab.com/pqc-hqc/hqc, with their comments.
- **[MTV25]** A. Mesnard, J.-P. Tillich and V. Vasseur, *The Syndrome Weight Distribution in Quasi-Cyclic Codes, Applications to BIKE and HQC*, IACR Cryptology ePrint Archive, Paper 2025/2218 (PQCrypto 2026). Reference [35] of the specification. Prose and statements read in full.
- **[Per26]** R. Perlner (NIST), message of 29 September 2026 in the thread "New plan for FN-DSA", pqc-forum mailing list, https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/7z-y5qp-W2Y. The quoted passage read; the thread searched.
- **[Rob26]** A. Robinson for the FIPS 207 Project Team (NIST), message of 9 September 2026 in the thread "Small update regarding HQC parameters", pqc-forum mailing list, https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/9CFqM7dvf4g. The thread read in full.
- **[Ste26]** D. Stehlé, *ML-KEM's Failure Probability is Tiny, Provably*, IACR Cryptology ePrint Archive, Paper 2026/3104 (received 28 November 2026, approved 1 December 2026). The abstract read on 5 December 2026.
- **[VNP+26]** Vu Minh Chau, Nguyen Ngoc Kiet, Pham Quang Minh, Mai Xuan Ngoc, Nguyen Duc Anh and Hoang Ta, *Implementation and Optimization of HQC Decoding on NPU-Integrated Devices*, arXiv:2606.01968 (1 June 2026), doi:10.48550/arXiv.2606.01968. Read in full (HTML of version 1) on 5 December 2026.
- **[WTW+26]** T. Wang, Q. Teng, A. Wang, J. Zhang, B. Pang, C. Zhao, S. Hu and X. Wang, *HARE: Compact HQC via Distance-Informed Erasure Decoding*, IACR Cryptology ePrint Archive, Paper 2026/544. Read in full.
