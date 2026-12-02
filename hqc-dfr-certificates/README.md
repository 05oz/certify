# hqc-dfr-certificates: for two fixed messages of HQC v5.1, a certified lower bound in Model 2 on the probability that more than t1 inner blocks fail, and a check of the decoder's tie rule

This directory holds the files behind sections 3 and 4 of the note `../hqc-dfr-paper/note.md`. Everything here
is Python 3.8 or later with the standard library only. Nothing is downloaded and nothing is compiled.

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
L >= 8.99437948451110569e-39 and L > 2^-127 (exact integer comparison; L / 2^-127 >= 1.5303).

**HQC-5.** For m = `79fffc707273f77878f7787476f6f0fdf4fc7577fae16a6367e76b78fee47ee3` and t1 = 29 of 90
blocks: Pr[F] >= L = L_num / 2^1152 (`cert/HQC-5.cert.json`); L >= 1.18081902468345097e-77 and L > 2^-256
(L / 2^-256 >= 1.3672).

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
   the agreement of the C code with the pseudocode on ties is untested here.

HQC-3 is not covered.

## 2. How to run the checks

```
python3 check_all.py
```

On Windows write `python check_all.py`. It runs, in one process: (0) the SHA-256 values of `SHA256SUMS`;
(1) `verify_hqc_lb.py --selftest`; (2) `verify_hqc_lb.py cert/HQC-1.cert.json`; (3)
`verify_hqc_lb.py cert/HQC-5.cert.json`; (4) `tie_rule_check.py`. The last line is `RESULT: ALL 5 STEPS PASSED`
and the exit code 0 when everything passes. It writes no files. Before that last line it lists the longer runs it
does not repeat. The steps can also be run one by one:

```
python3 verify_hqc_lb.py --selftest
python3 verify_hqc_lb.py cert/HQC-1.cert.json
python3 verify_hqc_lb.py cert/HQC-5.cert.json
python3 tie_rule_check.py
```

`check_all.sh` runs the first three in a POSIX shell. For a certificate, exit code 0 and the last line
`CERTIFICATE ACCEPTED` mean: every number was recomputed from the parameter tuple, the message and the
configuration, it equals the certificate, and L > 2^claim holds as a comparison of integers. Anything else is a
rejection.

Longer runs, not repeated by `check_all.py`:

```
python3 tamper/run_tamper_tests.py --hqc5
python3 verify_hqc_lb.py --build HQC-1 build/config_HQC-1.json out_HQC-1.cert.json
python3 verify_hqc_lb.py --build HQC-5 build/config_HQC-5.json out_HQC-5.cert.json
```

The tamper script writes the changed certificates to `tamper/cases/` and its log to `tamper/tamper_tests.log`,
and starts the verifier as a separate process for each case. The verifier is also the builder; a build gives
the certificate of `cert/` again, except the build times under `info`.

## 3. Recorded runs

Final replay of 2026-11-17, 12:32 to 12:35 EST, from a clean copy of this directory, on an Apple M4 laptop (10
cores, macOS 26.2), with `nice -n 15` and `python -I`: the first four runs side by side, then the tamper battery
and the rebuild alone; load average 4.2 to 5.4. Logs: `logs/`.

| run | interpreter | result | wall clock |
|---|---|---|---|
| `check_all.py` | CPython 3.15.2 | all 5 steps passed: SHA256SUMS, self-test 30/30, HQC-1 54/54, HQC-5 54/54, tie_rule_check 24/24 | 30.4 s |
| `check_all.py` | CPython 3.14.7 | all 5 steps passed | 29.7 s |
| `check_all.py` | CPython 3.9.6 | all 5 steps passed | 34.5 s |
| `check_all.sh` | CPython 3.15.2 | self-test passed, both certificates accepted | 28.4 s |
| tamper battery (`--hqc5`) | CPython 3.15.2 | 23 changed certificates rejected, 2 unchanged accepted | 113.8 s |
| rebuild of both certificates | CPython 3.15.2 | equal to `cert/` except `info.build_seconds` and `info.timings` | 2.6 s and 17.5 s |

Peak memory was about 58 MB. Earlier runs: on 2026-11-11 the builder and four review sessions ran the verifier on
both certificates under CPython 3.15.2 and 3.9.6 and it accepted every time (HQC-5 took 17.2 s to 71 s with the
machine busy); on 2026-11-17 two earlier clean-copy replays gave the same results (tamper battery 112.3 s and
115.7 s). All runs so far were made on one machine.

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
S_n) drop only non-negative terms. Measured against floating-point recomputations, all windows and roundings
together cost about 1.7e-7 bits for each set. The configuration in a certificate decides only how much is
rounded away or dropped; any configuration gives a valid lower bound, and the verifier accepts only the numbers
that belong to the configuration written in the certificate.

## 5. What the programs check

**`verify_hqc_lb.py`** (written 2026-11-11) recomputes, from the parameter tuple (which must equal Tables 6, 7,
8), the message and the configuration: the printed Reed-Solomon generator polynomial against the product of
(X + alpha^i), i = 1..2 t1 (alpha = 0x03, field polynomial 0x11B); the codeword of the message and the low 7 bits
of its symbols; the facts about the inner code and decoder used in step 3 (linearity, weights, pairwise meets,
the Hadamard coefficient as a distance on the unit vectors, 256 noiseless round trips, the smallest-index rule on
constructed ties, agreement of the decoder with the events F_k on 160 random blocks); the counts T1, B1, Q2 and an
identity that the same summation with thresholds 0 counts all C(2d,j) patterns; the block tables, the dynamic
programme, the enclosure of Dn, the lower bounds PT, the sums over the weights and L_num. It requires every field
of `results` to equal the recomputation (exactly for integers, lists and SHA-256 digests; floating-point
renderings to 1e-9) and decides L_num > 2^(1152 + claim). `--selftest` checks the building blocks against exact
rationals and exhaustive enumeration on small cases, including step 3 end to end on RM(1,3) x1, RM(1,3) x2 and
RM(1,4) x1. It does not check the fields `date` and `info` of a certificate, which are a record of the build.

**`tie_rule_check.py`** (written 2026-11-17, separately) checks with its own code: the field and the two
generator polynomials; the parameters against the certificates; the codewords of both messages by polynomial
division (equal to the certificates'; smallest low 7 bits 108 and 97); a literal port of RM.Encode and dRM.Decode
(the bit of the codeword of b at position p is b7 + <a, p>; the Hadamard output equals distance minus d on random
words; one error pattern decoded correctly when 0x00 is sent and to 0x00 when 0x7F is sent); the count of k with
(a xor k) < a; Lemma 1 of the note by enumeration on RM(1,2) x3, RM(1,2) x4, RM(1,3) x2 and RM(1,4) x1, with a
control in which the opposite tie rule must fail; and the example of the note in which one error pattern makes
t1 + 1 blocks fail for each message and none for the all-zero message. It does not import `verify_hqc_lb.py`.
Both port the same pseudocode, so some lines read alike; its Reed-Solomon encoder works by division, not by the
LFSR of RS.Encode.

**`tamper/run_tamper_tests.py`** changes one field of a valid certificate per case and runs the verifier on the
changed file. HQC-1, 20 cases: a hex digit of the message; the numerator of L raised by 1 and lowered by 1; one
entry of low7; a hex digit of the codeword; one unit in a Q2, a T1 and a B1 count; the upper end of the Dn
enclosure lowered by one unit; a hex digit of the digest of the dynamic programme; the flag exceeds_claim; the
claim exponent; t1; w; the set name; the upper end of the u window; the precision P_dp; the reference measure,
once to another valid value and once to probability 1; the schema string. HQC-5, 3 cases: a hex digit of the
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
| `verify_hqc_lb.py` | the verifier and builder (2026-11-11) |
| `cert/HQC-1.cert.json`, `cert/HQC-5.cert.json` | the certificates (2026-11-11): parameters, message, configuration, exact counts, enclosure of Dn, digests of the long vectors, L_num |
| `build/config_HQC-1.json`, `build/config_HQC-5.json` | the configurations the certificates were built from |
| `tie_rule_check.py` | the separate check of the decoder facts (2026-11-17) |
| `check_all.py` | the single entry point (2026-11-17) |
| `check_all.sh` | the three verifier commands in a POSIX shell (2026-11-11) |
| `tamper/run_tamper_tests.py` | the tamper battery (2026-11-11) |
| `SHA256SUMS` | SHA-256 of the files above except this README and the logs |
| `logs/` | the runs of 2026-11-17 |

The fields `info` of the two certificates are a record of the build and are not checked by the verifier. They name
files of the build folder that are not in this repository (the floating-point studies and the 2026-11-10
pipeline) and the private message of 2026-11-10 to the HQC team (see `../hqc-dfr-paper/PROVENANCE.md`). Their
`notes` text, copied from the `notes` field of the two configurations in `build/`, says that "every rounding goes
down"; precisely, every rounding goes in the direction that lowers L, and the upper end of the enclosure of Dn is
rounded up (step 5). The certificates and the configurations are left byte-identical to the files that were
verified and reviewed, so that a rebuild still gives the certificates of `cert/`.
