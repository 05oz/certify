# hqc-dfr-certificates: for two fixed messages of HQC v5.1, a certified lower bound in Model 2 on the probability that more than t1 inner blocks fail, and a check of the decoder's tie rule

This directory holds the files behind sections 3 and 4 of the note `../hqc-dfr-paper/note.md`. Everything here
is Python 3.9 or later with the standard library only (3.8 by inspection only: the programs parse under the 3.8
grammar and call nothing newer, but no run under 3.8 is recorded). Nothing is downloaded and nothing is compiled.

Version 0.21.1 changes the programs, `SHA256SUMS`, the logs and this README, not the certificates or the numbers.
Section 9 lists the changes; they follow a review by Claude Mythos 5.2 (Anthropic) of the note and of four files of
this directory, a separate check of each of its findings against the code, a second review by the same model of
the changes, and a delta gate.

Specification throughout: HQC, Version 5.1 (2026/11/09), `https://pqc-hqc.org/doc/hqc_specifications_v5.1.pdf`,
SHA-256 45be0bc16b6a44836a5f6d9f7bafbaf39e368d0bceac6aa1fea64d1320471b2f. The specification is not copied here.

## 1. What is proven, and under which conditions

Setting, common to both sentences: Model 2 of the specification for the error e' (Definition 6.1.2 and the three
steps "weight of t_i" (Equation (8)), "sums", "truncation" of Section 6.1.4); the encoder and decoder pseudocode
of Section 3.5 (RS.Encode, RM.Encode, dRM.Decode with ExpandAndSum, Hadamard and FindPeaks; FindPeaks returns the
smallest index among equal peaks). The message m is fixed. The word decoded is C.Encode(m) + Truncate(e', l). F is
the event that more than t1 of the n1 inner blocks are decoded by dRM.Decode to a byte other than the
Reed-Solomon symbol sent; it is the event that Equation (9) counts.

**HQC-1.** For m = `f570f07678ee76f77df3f66c7afd76f8` (message[0] first) and t1 = 15 of 46 blocks:
Pr[F] >= L = L_num / 2^1152, where L_num is `results.L.num_hex` of `cert/HQC-1.cert.json`;
L >= 8.99437948451110569e-39 and L > 2^-127 (exact integer comparison; L / 2^-127 >= 1.5303). The SHA-256 of
`results.L.num_hex` is `a7a3c4cf4953f5a666fb9336d89361bad9d4e4864ad6cdbee6b4fe331651d352`.

**HQC-5.** For m = `79fffc707273f77878f7787476f6f0fdf4fc7577fae16a6367e76b78fee47ee3` and t1 = 29 of 90
blocks: Pr[F] >= L = L_num / 2^1152 (`cert/HQC-5.cert.json`); L >= 1.18081902468345097e-77 and L > 2^-256
(L / 2^-256 >= 1.3672). The SHA-256 of `results.L.num_hex` is
`3fd79ab3747ee40754a5a8a409c76157d9b2d19b69c043e65b21c26eb8414afd`.

2^-127 and 2^-256 are the values in the DFR column of Table 8. Table 8 states them for decryption failure; the
sentences above compare them with Pr[F]. The sentences hold under three conditions:

1. **Model 2.** Every probability here is a probability in Model 2, a law of e' over the key pair and the
   encryption coins together. Whether real HQC errors follow it is not examined.
2. **Failure means F.** The proof of Theorem 6.1 of the specification states that "the bounded-distance
   decoder of the Reed-Solomon code fails if and only if more than t1 inner blocks fail". RS.Decode in the
   specification is a best-effort decoder that corrects only the k1 message positions. On some outcomes in F it
   may still return the right message. L is a lower bound on Pr[F], not on the probability that HQC-PKE.Decrypt
   returns a message other than m, which is at most Pr[F] and is not bounded from below here.
3. **The decoder is the pseudocode.** The reference and optimized implementations were not compiled or run, so
   the agreement of the C code with the pseudocode on ties is untested here. Section 7.5 of the note says what
   the HQC decoder audit of pq-verify (N. C. Maino) has tested.

HQC-3 is not covered.

## 2. How to run the checks

```
python3 -I check_all.py
```

On Windows write `python -I check_all.py`. It runs, in one process: (0) the files: `SHA256SUMS` lists exactly the
nine files that are hashed and each has its listed SHA-256 value, the folder holds no other Python module or
package, and the two certificates carry the published messages, the SHA-256 of their numerators of L and the
decimals of section 1; (1) `verify_hqc_lb.py
--selftest`; (2) `verify_hqc_lb.py cert/HQC-1.cert.json`; (3) `verify_hqc_lb.py cert/HQC-5.cert.json`; (4)
`tie_rule_check.py`. The last line is `RESULT: ALL 5 STEPS PASSED` and the exit code 0 when everything passes.
It writes no files. It does not import the two programs: it takes this folder off the module path, reads each
program once, compares its SHA-256 with `SHA256SUMS` and runs those same bytes, so that no cached or same-named
file can stand in for them. It cannot check itself: compare the files with an independent tool (for example
`shasum -a 256 -c SHA256SUMS`), and `SHA256SUMS` with the release; in version 0.21.1 the SHA-256 of `SHA256SUMS`
is `e6971528ba98f3dd1f5e9cc257ebda13ef50abe4e5690f448f8528597edc124c`. Before its last line it lists the longer runs it does not repeat. All four
programs refuse to run without `-I` or under `-O`: without `-I`, `PYTHONPATH` and this folder can put other modules
ahead of the standard library, and `-O` drops the `assert` statements that guard the ranges of a configuration.
The steps can also be run one by one:

```
python3 -I verify_hqc_lb.py --selftest
python3 -I verify_hqc_lb.py cert/HQC-1.cert.json
python3 -I verify_hqc_lb.py cert/HQC-5.cert.json
python3 -I tie_rule_check.py
```

`sh check_all.sh` runs `check_all.py` from a POSIX shell, so the same five steps. For a certificate, exit code 0
and the last line
`CERTIFICATE ACCEPTED` mean: the certificate has exactly the fields the builder writes (the contents of `date` and
`info`, a record of the build, are not checked); every field of `results`
was recomputed from the parameter tuple, the message and the configuration and equals the certificate's (with the
same JSON type; the seven floating-point fields to within max(1e-10, 1e-12 x |value|)); and L > 2^claim holds as a
comparison of integers. Anything else is a rejection. The verifier on its own accepts a valid certificate for any
message; `check_all.py` is what pins the two published messages.

Longer runs, not repeated by `check_all.py`:

```
python3 -I tamper/run_tamper_tests.py --hqc5
python3 -I verify_hqc_lb.py --build HQC-1 build/config_HQC-1.json out_HQC-1.cert.json
python3 -I verify_hqc_lb.py --build HQC-5 build/config_HQC-5.json out_HQC-5.cert.json
```

The tamper script writes the changed certificates to `tamper/cases/` and its log to `tamper/tamper_tests.log`,
and starts the verifier as a separate process, with `-I`, for each case. The verifier is also the builder; a build gives
the certificate of `cert/` again, except the build record under `info` (the build times, and the interpreter's
version when another one is used).

## 3. Recorded runs

Replay of version 0.21.1 on 2026-12-02, 23:20 to 23:27 EST (2026-12-03, 04:20 to 04:27 UTC), from a clean archive of
the candidate commit, whose nine hashed files are those of this release (`logs/run_header.txt` checks them against
`SHA256SUMS`), on an Apple M4 laptop (10 cores, macOS 26.2), with `nice -n 15` and `python -I`: the first four runs
side by side, then the tamper battery and the rebuild alone; load average 2.2 to 17.3. Logs: `logs/`.

| run | interpreter | result | wall clock |
|---|---|---|---|
| `check_all.py` | CPython 3.15.2 | all 5 steps passed: the files, self-test 30/30, HQC-1 56/56, HQC-5 56/56, tie_rule_check 31/31 | 28.1 s |
| `check_all.py` | CPython 3.14.7 | all 5 steps passed, with the same counts | 27.6 s |
| `check_all.py` | CPython 3.9.6 | all 5 steps passed, with the same counts | 33.0 s |
| `sh check_all.sh` | CPython 3.15.2 | all 5 steps passed, with the same counts | 28.2 s |
| tamper battery (`--hqc5`) | CPython 3.15.2 | 31 changed certificates rejected, 2 unchanged accepted | 300.4 s |
| rebuild of both certificates | CPython 3.15.2 | equal to `cert/` except `info.build_seconds` and `info.timings` | 11.1 s and 91.2 s |

Peak memory was about 57 MB. The runs of version 0.21.0 (the final replay of 2026-11-17, 12:32 to 12:35 EST, under
CPython 3.15.2, 3.14.7 and 3.9.6) are kept in `logs/v0.21.0/`; they ran the programs of version 0.21.0. Earlier runs:
on 2026-11-11 the builder and four review sessions ran the verifier on both certificates under CPython 3.15.2 and
3.9.6 and it accepted every time. All runs so far were made on one machine.

## 4. Why L is a lower bound

Notation: d = 64 x multiplicity, h = d/2, block length 2d (384 or 640 bits), N = n1 x 2d, l = n - N,
s = w x wr, C(a,b) a binomial coefficient, HG(i; n, a, b) = C(a,i) C(n-a,b-i) / C(n,b).

1. **From Model 2 to weights.** In Model 2 the vectors t_1, t_2 of Definition 6.1.2 and e are independent and
   their laws do not change when the coordinates are permuted. So the truncated error E is uniform given its
   weight u, F is a function of E (the message is fixed), and with PT(m) = Pr[weight of t_i = m] (Equation (8))

   ```
   Pr[F]     = sum over a, b of  PT(a) PT(b) Psi(a,b)
   Psi(a,b)  = sum over i  of  HG(i ; n,a,b)   Phi_c(a+b-2i)
   Phi_c(c)  = sum over i' of  HG(i'; n,c,we)  Phi_W(c+we-2i')
   Phi_W(W)  = sum over r  of  C(N,W-r) C(l,r) / C(n,W)  D(W-r)
   D(u)      = (number of patterns of weight u in F) / C(N,u)
   ```

   Every term is non-negative; restricting a sum to a window and replacing a factor by a lower bound can only
   lower the result.
2. **D(u).** Given the weights j_1, ..., j_n1 of E in the blocks, block i is decoded wrongly with probability
   q_{a_i}(j_i), independently of the other blocks, where a_i is the low 7 bits of the i-th Reed-Solomon symbol.
   The probability that more than t1 of independent events occur does not decrease when a probability is
   raised, so each q may be replaced by a lower bound l_a(j) / C(2d,j). The count is then a coefficient of a
   product of polynomials with non-negative coefficients, computed by a dynamic programme over the blocks
   (states 0..t1 and one absorbing state "more than t1") in fixed point under a reference measure (independent
   bits with probability 11/32 for HQC-1 and 3/8 for HQC-5), with every product rounded down and entries outside
   a window dropped. The reference measure enters only through the rounding.
3. **One block.** For h <= j < d the block is decoded wrongly exactly when one of the events F_k, k = 1..127,
   holds: one of the two codewords with low 7 bits a xor k is strictly nearer than the codeword sent, or as near
   while (a xor k) < a. Exactly a of the 127 values k satisfy (a xor k) < a. With S1 and S2 the first two binomial
   moments of the number of events,

   ```
   S1 = (127 B1(j) + a T1(j)) / C(2d,j)                    exact
   S2 <= 4 C(127,2) Q2(j) / C(2d,j)
   Pr[some F_k] >= 2 S1/(kappa+1) - 2 S2/(kappa (kappa+1))  for every integer kappa >= 1
   ```

   The last line is the Dawson-Sankoff inequality: if nu events hold, its right side is the expectation of
   nu (2 kappa + 1 - nu) / (kappa (kappa+1)), and nu (2 kappa + 1 - nu) <= kappa (kappa+1) for every integer
   nu >= 1, with value 0 at nu = 0. The right side decreases in S2, so the upper bound on S2 keeps it a lower
   bound. The verifier takes the best of three values of kappa. For j < h no F_k can hold; for j >= d the bound
   0 is used. T1, B1 and Q2 are exact integers listed in the certificate. The bound on S2 uses that each of x_k
   and its complement meets each of x_l and its complement (k != l) in exactly h positions, which the verifier
   checks.
4. **Equation (8).** PT(m) = C(n,m) [z^s] O(z)^m E(z)^(n-m) / [z^s] H(z)^n, with H the generating function of
   h_j = C(w,j) C(n-w,wr-j) / C(n,wr) and O, E its odd and even parts. The numerator is rounded down. The
   denominator Dn = Pr[S_n = s] is enclosed: since the h_j sum to 1, Dn <= 1 - (sum over k != s of lower bounds on
   Pr[S_n = k]), computed by repeated squaring of H in fixed point.
5. **Arithmetic.** All quantities are non-negative integers in fixed point. Products of polynomials are exact
   integer products followed by a floor. Hypergeometric factors come from tables lo(k!) <= k! <= hi(k!) with
   256-bit mantissas. The final L_num is an exact integer, L = L_num / 2^1152, and the comparison with 2^claim is a
   comparison of integers. Every rounding goes in the direction that lowers L: most are floors, and the upper end
   of the enclosure of the denominator Dn is rounded up.

Precisions in both certificates: P_dp = 96, c = 7 (HQC-1) or 8 (HQC-5), Q = Q_hg = QF = 256, P_phi = 384. The
windows (total weight u, block weights, states of the dynamic programme, the weight m of t_i, c, the degree of
S_n) drop only non-negative terms. Measured against the floating-point recomputations of the review of
2026-11-11 (section 6; recorded in `../hqc-dfr-paper/FIXLOG.md`, not reproducible from this directory), all windows
and roundings together cost about 1.7e-7 bits for each set. The configuration in a certificate decides only how
much is rounded away or dropped; any configuration gives a valid lower bound, and the verifier accepts only the
results that the configuration written in the certificate gives.

## 5. What the programs check

**`verify_hqc_lb.py`** (written 2026-11-11; changed for v0.21.1) recomputes, from the parameter tuple (which must
equal its transcription of Tables 6, 7, 8; `tie_rule_check.py` checks its own transcription against values the
specification derives from it, and that transcription must equal the certificates' parameters, which this
program compares with its own), the message and the configuration: the printed Reed-Solomon generator polynomial against the product of
(X + alpha^i), i = 1..2 t1 (alpha = 0x03, field polynomial 0x11B); the codeword of the message and the low 7 bits
of its symbols; the facts about the inner code and decoder used in step 3 (linearity, weights, pairwise meets,
the Hadamard coefficient as a distance on the unit vectors, 256 noiseless round trips, the smallest-index rule on
constructed exact two-way ties at offsets 0x7F, 0x01 (in both halves of the index range) and 0x3F, each sent both
ways, agreement of the decoder with the events F_k on 160 random blocks of which at least one is decided by a
tie); the counts T1, B1, Q2 and an identity that the same summation with thresholds 0 counts all C(2d,j)
patterns; the block tables, the dynamic programme, the enclosure of Dn, the lower bounds PT, the sums over the
weights and L_num. It requires the certificate to have exactly the fields the builder writes, and each of the 28
fields of `results` to equal the recomputation: the 21 exact fields with the same JSON type, the seven
floating-point fields to within max(1e-10, 1e-12 x |value|). It requires the configuration to have exactly the
builder's keys, with integers where integers are written, and it rejects a JSON object that repeats a key. It
decides L_num > 2^(1152 + claim) by integers. `--selftest` checks the building blocks against exact
rationals and exhaustive enumeration on small cases, including step 3 end to end on RM(1,3) x1, RM(1,3) x2 and
RM(1,4) x1. It does not check the fields `date` and `info` of a certificate, which are a record of the build.

**`tie_rule_check.py`** (written 2026-11-17, separately; checks A and T added for v0.21.1) checks with its own
code: the field and the two generator polynomials; the parameters against the certificates; the parameters
against values the specification derives from them (n is the smallest prime above n1 x 128 x multiplicity for
which 2 is primitive, as Sections 2 and 4.1 define it; p* of Proposition 6.1.2 gives the Model 1 mean and
variance printed in Table 15 for HQC-1 and HQC-5 and the p* = 0.3449 of Table 12, compared exactly with the printed
decimals; one unit more or less in w, wr or we, or in wr and we together, moves the Model 1 mean enough to fail
it); the codewords of both messages by polynomial division (equal to the certificates';
smallest low 7 bits 108 and 97); a literal port of RM.Encode and dRM.Decode (the bit of the codeword of b at
position p is b7 + <a, p>; the Hadamard output equals distance minus d on random words; one error pattern decoded
correctly when 0x00 is sent and to 0x00 when 0x7F is sent); the tie rule at every offset (at multiplicity 3, for
every ordered pair of distinct low 7 bits, 16256 constructed words, each an exact two-way tie decoded to the
smaller index; at multiplicity 5, ten designed pairs at offsets 0x7F, 0x40, 0x3F and 0x01, each sent both ways);
the count of k with (a xor k) < a; the analogue of Lemma 1 of the note by enumeration of every error pattern on
RM(1,2) x3, RM(1,2) x4, RM(1,3) x2 and RM(1,4) x1, for a decoder written in the check that keeps the first strict
maximum as FindPeaks does (the ported decoder runs on 128 positions only), with a control in which the opposite
tie rule must fail; and the example of the note in which one error pattern makes t1 + 1 blocks fail for each
message and none for the all-zero message. It does not import `verify_hqc_lb.py`.
Both port the same pseudocode, so some lines read alike; its Reed-Solomon encoder works by division, not by the
LFSR of RS.Encode.

**`tamper/run_tamper_tests.py`** changes one field of a valid certificate per case and runs the verifier on the
changed file. HQC-1, 28 cases: a hex digit of the message; the numerator of L raised by 1 and lowered by 1; one
entry of low7; a hex digit of the codeword; one unit in a Q2, a T1 and a B1 count; the upper end of the Dn
enclosure lowered by one unit; a hex digit of the digest of the dynamic programme; the flag exceeds_claim; the
claim exponent; t1; w; the set name; the upper end of the u window; the precision P_dp; the reference measure,
once to another valid value and once to probability 1; the schema string; and, added for v0.21.1, a field added
under `results`, a field added at the top level, den_log2 and w written as floats of the same value,
exceeds_claim written as 1, L.log2 moved by 1e-7, a key added to the configuration's c_centre, and c_shift
written as true. HQC-5, 3 cases: a hex digit of the
message; the numerator of L raised by 1; the upper end of the Dn enclosure lowered by one unit. Every changed
certificate must be rejected and every unchanged one accepted.

## 6. Second route and earlier checks (records; not in this directory)

- On 2026-11-11 a review session that did not write the verifier read it in full, recomputed both values with its
  own standard-library code in floating point (its own weight law, its own dynamic programme, its own counts,
  Reed-Solomon encoding by division), and obtained 2^-126.386171779 and 2^-255.548675264, which lie 1.67e-7 and
  1.72e-7 bits above L. It also compared the per-block lower bound with its own simulation of the pseudocode at
  67 points (no inconsistency) and wrote five more tampered certificates, all rejected. That code is not part of
  this repository: it reads the specification text from a local path and is not packaged. Its numbers are
  recorded in `../hqc-dfr-paper/FIXLOG.md`.
- The builder of the certificates compared each stage with floating-point computations (numpy), and with the
  floating-point pipeline of 2026-11-10 from which the windows were chosen. Those studies are not shipped.
- In the separate check of the review's findings (section 9), the functions encode, expand_and_sum and
  find_peaks of the reference file `src/ref/reed_muller.c` (v5.1.0), read as text, were emulated in Python and
  agreed with both ports on all 256 bytes and on all 32512 constructed two-way ties at multiplicities 3 and 5.
  The C code was not compiled; the emulation is a record and is not in this directory.

## 7. What was not checked

- The reference and optimized implementations were not compiled or run (condition 3).
- Whether Model 2 describes real HQC errors (condition 1).
- The share of F on which RS.Decode still returns the right message (condition 2).
- HQC-3.
- A replay on a second machine and on Windows. PROTOCOL Step 6 of the program counts the result as a conjecture
  until `check_all` passes from a clean copy on a second machine. The programs avoid platform-specific
  constructs; that is by inspection, not by a Windows run.

## 8. Files

| file | what it is |
|---|---|
| `verify_hqc_lb.py` | the verifier and builder (2026-11-11; changed for v0.21.1) |
| `cert/HQC-1.cert.json`, `cert/HQC-5.cert.json` | the certificates (2026-11-11): parameters, message, configuration, exact counts, enclosure of Dn, digests of the long vectors, L_num |
| `build/config_HQC-1.json`, `build/config_HQC-5.json` | the configurations the certificates were built from |
| `tie_rule_check.py` | the separate check of the decoder facts, the tie rule at every offset and the parameters (2026-11-17; checks A and T added for v0.21.1) |
| `check_all.py` | the single entry point (2026-11-17; rewritten for v0.21.1) |
| `check_all.sh` | `check_all.py` from a POSIX shell (2026-11-11; changed for v0.21.1) |
| `tamper/run_tamper_tests.py` | the tamper battery (2026-11-11; eight cases added for v0.21.1) |
| `SHA256SUMS` | SHA-256 of the files above except this README and the logs |
| `logs/` | the runs of version 0.21.1 (section 3) |
| `logs/v0.21.0/` | the runs of version 0.21.0 (2026-11-17) |

The fields `info` of the two certificates are a record of the build and are not checked by the verifier. They name
files of the build folder that are not in this repository (the floating-point studies and the 2026-11-10
pipeline) and the private message of 2026-11-10 to the HQC team (see `../hqc-dfr-paper/PROVENANCE.md`). Their
`notes` text, copied from the `notes` field of the two configurations in `build/`, says that "every rounding goes
down"; precisely, every rounding goes in the direction that lowers L, and the upper end of the enclosure of Dn is
rounded up (step 5). The certificates and the configurations are left byte-identical to the files that were
verified and reviewed, so that a rebuild still gives the certificates of `cert/`.

## 9. Changes in version 0.21.1

On 2026-12-03 (UTC) Claude Mythos 5.2 (Anthropic) reviewed the files of version 0.21.0 that hold the result: the
note, this README and the three programs. It ran nothing and did not have the certificates or the specification. It
found nothing that moves the published numbers. It found that the checks anchored less than they appeared to, and
that six statements said more than the code did. A separate check tested each finding against the code, with
experiments on copies, before any change: it confirmed the eight defects (two of them with corrections), confirmed
two limits that were already disclosed, answered one question and refuted three doubts. The same model then reviewed
the corrections before their release; its further findings (the shell path, isolated mode, the record of the runs,
the form of the configuration, and wording) were fixed as well. Every experiment that defeated a check of version
0.21.0, and the cases of the second review that the changes address, were then run against version 0.21.1: each is
now rejected or refused, or its planted code no longer runs. One remainder that the second review named stays: the
verifier's own constructed ties do not fix the order of every pair of indices (a scan that swaps indices 2 and 3
passes them); check T of `tie_rule_check.py` rejects such an order in its own port. The certificates and the configurations are byte-identical to those of
version 0.21.0, and so are the numbers.

Programs:

- `check_all.py`: step 0 requires `SHA256SUMS` to list exactly the nine files that are hashed (in 0.21.0 it passed
  with any non-empty list), refuses any other importable Python module or package in this folder, and checks that
  the certificates carry the published messages, the SHA-256 of their numerators of L and the decimals of section 1.
  The two programs are no longer imported: each is read once, its SHA-256 compared with `SHA256SUMS`, and those
  bytes run. In 0.21.0 a module or a cached file placed here could run in place of the shipped code while step 0
  passed. It no longer prints the times of an earlier replay; the times are in `logs/`.
- All four programs refuse to run without `python -I` or under `-O`. Without `-I`, `PYTHONPATH` could put another
  module ahead of the standard library while every step passed; `-O` drops the `assert` statements that guard the
  ranges of a configuration.
- `check_all.sh` runs `check_all.py`. In 0.21.0 it ran only steps 1 to 3, without the checks of steps 0 and 4.
- `verify_hqc_lb.py`: a certificate must have exactly the fields the builder writes, the 21 exact fields of
  `results` with the same JSON type (0.21.0 accepted 1152.0 for 1152 and 1 for true, and ignored extra fields), and a
  configuration with exactly the builder's keys and integers where integers are written; a JSON object that repeats
  a key is rejected. The seven floating-point fields must agree to within max(1e-10, 1e-12 x |value|); in 0.21.0 the
  tolerance was a relative 1e-9, which let a log2 value move by about 2.6e-7. The constructed ties now include
  offsets below 64 (0x01 in both halves of the index range, and 0x3F), where some decoders that scan the indices in
  another order answer differently; in 0.21.0 they were all at offset 0x7F. The random-block comparison must see at
  least one block decided by a tie. The docstring no longer says that every decision uses integers only; the
  decision L > 2^claim does.
- `tie_rule_check.py`: check A ties its transcription of the parameters to values the specification derives from
  them (the rule for n; Tables 12 and 15, compared exactly), where 0.21.0 only compared two transcriptions; the
  verifier's transcription is tied to it through the certificates. Check T tests the tie rule of the ported decoder
  on a constructed two-way tie for every ordered pair of distinct low 7 bits at multiplicity 3.
- `tamper/run_tamper_tests.py`: eight more cases (31 in all).

Statements corrected: this README's "Python 3.8 or later" (no run under 3.8 is recorded); its sentence that every
field of `results` must equal the recomputation, with floating-point renderings to 1e-9; its "smallest-index rule on
constructed ties", for ties that were all at offset 0x7F (the check that the verifier prints as `decoder: smallest
index wins a tie` keeps its name and now covers offsets below 64); the verifier's docstring on integer decisions;
and in the note, the sentence that the repository checks Lemma 1 (it checks the analogue of Lemma 1 for a decoder
written in the check) and the sentence that the verifier checks the parameters against their roots (it checks the
generator polynomials so; the parameters are now checked as above). The decision log `../hqc-dfr-paper/FIXLOG.md`
gives each change (H-49 to H-54).

Unchanged: the reference implementation was not compiled or run (section 7); the floating-point second route of
section 6 is not in this directory; the programs contain no known-answer vector from the specification.
