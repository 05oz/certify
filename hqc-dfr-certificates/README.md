# hqc-dfr-certificates: for fixed messages of HQC v5.1, certified lower bounds in Model 2 on the probability that more than t1 inner blocks fail; upper bounds for every message; a check of the decoder's tie rule; and tests of the HQC team's code

This directory holds the files behind sections 3, 4, 5 and 8.5 of the note `../hqc-dfr-paper/note.md`. The programs
at its top level (`verify_hqc_lb.py`, `tie_rule_check.py`, `check_all.py`, `tamper/run_tamper_tests.py`) are Python 3.9
or later with the standard library only. The programs of `hqc-bracket/` use the standard library only and need Python
3.12 or later, and each refuses an earlier version, except `hqc3_params_check.py`, which `check_all.py` runs and
which needs Python 3.9 or later. Nothing at the top level or in `hqc-bracket/` downloads or compiles
anything. `team-code-runs/` holds the scripts, harnesses and workflows of two jobs that fetched and compiled the HQC
team's code on GitHub-hosted runners, and their logs (section 8); its Python scripts need Python 3.10 or later.

Version 0.23.0 adds two folders and three certificates, and extends `check_all.py` from five steps to nine.
`hqc-bracket/` holds the upper bounds of section 5 of the note, the message search, the three certificates of its
section 4, and their predictions, programs, records and logs. `team-code-runs/` holds the runs on the HQC team's code
that sections 4 and 8.5 of the note report. The verifier, `tie_rule_check.py`, the tamper battery, the two
certificates of version 0.21.1 and their configurations are unchanged, byte for byte. Section 11 lists the changes.

Specification throughout: HQC, Version 5.1 (2026/11/09), `https://pqc-hqc.org/doc/hqc_specifications_v5.1.pdf`,
SHA-256 45be0bc16b6a44836a5f6d9f7bafbaf39e368d0bceac6aa1fea64d1320471b2f. The specification is not copied here.

## 1. What is proven, and under which conditions

Setting, common to every sentence below: Model 2 of the specification for the error e' (Definition 6.1.2 and the
three steps "weight of t_i" (Equation (8)), "sums", "truncation" of Section 6.1.4); the encoder and decoder pseudocode
of Section 3.5 (RS.Encode, RM.Encode, dRM.Decode with ExpandAndSum, Hadamard and FindPeaks; FindPeaks returns the
smallest index among equal peaks). The word decoded is C.Encode(m) + Truncate(e', l). F is the event that more than t1
of the n1 inner blocks are decoded by dRM.Decode to a byte other than the Reed-Solomon symbol sent; it is the event
that Equation (9) counts.

**From below, for three messages of version 0.23.0.** Each message gives the largest L of nine: the top eight of a
stated family in a first-order ranking, and an earlier message (section 5). No claim is made that no message gives
a larger bound. The message m is fixed.

**HQC-1.** For m = `fbfe6674f976fbff706f7c68fdfff7fc` (message[0] first) and t1 = 15 of 46 blocks:
Pr[F] >= L = L_num / 2^1152, where L_num is `results.L.num_hex` of `hqc-bracket/HQC-1.best.cert.json`;
L >= 9.77451859730148772e-39 and L > 2^-127 (exact integer comparison; L / 2^-127 >= 1.6630). The SHA-256 of
`results.L.num_hex` is `9d9cc0f4a8e5326418f1c12066b5387f03d542bd5aac847e317521545b72e658`.

**HQC-3.** For m = `fffaf77c7b7df5f67f78fbf9f8fe7e7fef6aef6feef0697a` and t1 = 16 of 56 blocks:
Pr[F] >= L = L_num / 2^1280 (`hqc-bracket/HQC-3.best.cert.json`); L >= 6.05569400271897021e-59, and log2 L =
-193.395465 to six decimals. L is below 2^-192: the verifier's comparison L > 2^-192, of integers, is false, so it
rejects this certificate, and that comparison is the only check the certificate fails (section 2, step 6). The lower
side does not decide HQC-3. The SHA-256 of `results.L.num_hex` is
`bab7b97f0e8b380933a3cc4c63c6946ba52f8bd05e798354c5a34a6359ae0276`.

**HQC-5.** For m = `f16ee7f1fbfb78edf7ff78fb6bfb74776c75f4fe7fff777ffd7e6cfffdfeff7e` and t1 = 29 of 90
blocks: Pr[F] >= L = L_num / 2^1152 (`hqc-bracket/HQC-5.best.cert.json`); L >= 1.74501905675287569e-77 and
L > 2^-256 (L / 2^-256 >= 2.0205). The SHA-256 of `results.L.num_hex` is
`ba0b42524a006657187b8f1313e4bc9548aed71288fb94fce048727f0b589460`.

**From below, for the two messages of version 0.21.1.** These certificates and their bounds remain valid.

- HQC-1: for m = `f570f07678ee76f77df3f66c7afd76f8` and t1 = 15 of 46 blocks: Pr[F] >= L = L_num / 2^1152, where
  L_num is `results.L.num_hex` of `cert/HQC-1.cert.json`; L >= 8.99437948451110569e-39 and L > 2^-127 (exact integer
  comparison; L / 2^-127 >= 1.5303). The SHA-256 of `results.L.num_hex` is
  `a7a3c4cf4953f5a666fb9336d89361bad9d4e4864ad6cdbee6b4fe331651d352`.
- HQC-5: for m = `79fffc707273f77878f7787476f6f0fdf4fc7577fae16a6367e76b78fee47ee3` and t1 = 29 of 90 blocks:
  Pr[F] >= L = L_num / 2^1152 (`cert/HQC-5.cert.json`); L >= 1.18081902468345097e-77 and L > 2^-256
  (L / 2^-256 >= 1.3672). The SHA-256 of `results.L.num_hex` is
  `3fd79ab3747ee40754a5a8a409c76157d9b2d19b69c043e65b21c26eb8414afd`.

**From above, for every message.** In the same setting, for every message m, Pr[F] <= P_G <= U, where P_G is the
probability that more than t1 blocks are tied or worse (the codeword sent is not the unique nearest codeword to the
received block), and log2 U = -122.222065 (HQC-1), -192.245268 (HQC-3) and -247.997270 (HQC-5), to six decimals as
the records print them, rounded to nearest (as bounds: 2^-122.22, 2^-192.24 and 2^-247.99). The U are dyadic rationals given exactly in `hqc-bracket/upper-HQC-1.json`,
`hqc-bracket/stage2-HQC-3.json` and `hqc-bracket/upper-HQC-5.json`, and U < 2^-192 for HQC-3 is a comparison of
integers. `check_all.py` does not recompute U. Its step 0 checks that the records carry these values and, for each
set, P_G_lo, the enclosure value U_ds and the second-order U (log2 -125.464951, -125.464950 and -122.222065 for
HQC-1; -192.855075, -192.855075 and -190.638727 for HQC-3; -253.848752, -253.848752 and -247.997270 for HQC-5),
each with the SHA-256 of its numerator and its denominator, and that L <= P_G_lo <= U_ds and P_G_lo <= U and, for
HQC-3, P_G_lo <= U3 <= U (U the second-order bound) and U3 < 2^-192 hold as comparisons of integers.
`bracket_check.py` and `stage2_check.py` recompute these numbers, in longer runs (section 2). Section 5 of the note
derives from U an upper bound on delta of Definition 6.2.1, under a supposition on RS.Decode (condition 2), and
states its limits.

2^-127, 2^-192 and 2^-256 are the values in the DFR column of Table 8. Table 8 states them for decryption failure; the
sentences above compare them with Pr[F]. The sentences hold under three conditions:

1. **Model 2.** Every probability here is a probability in Model 2, a law of e' over the key pair and the
   encryption coins together. Whether real HQC errors follow it is not examined.
2. **Failure means F.** The proof of Theorem 6.1 of the specification states that "the bounded-distance
   decoder of the Reed-Solomon code fails if and only if more than t1 inner blocks fail". RS.Decode in the
   specification is a best-effort decoder that corrects only the k1 message positions. On some outcomes in F it
   may still return the right message. L is a lower bound on Pr[F], not on the probability that HQC-PKE.Decrypt
   returns a message other than m, which is not bounded from below here. That probability is at most Pr[F] if
   RS.Decode returns m whenever at most t1 inner blocks are wrong, as the proof of Theorem 6.1 states for the
   bounded-distance decoder; this is supposed here and not checked, and no program here implements RS.Decode. U
   bounds Pr[F] from above, and under that supposition also that probability.
3. **The decoder is the pseudocode.** Every bound here is for dRM.Decode as Section 3.5 writes it. The tests of the
   HQC team's compiled code in section 8 are tests on chosen inputs with one compiler; they do not prove that the
   code agrees with the pseudocode, on ties or otherwise. Section 8.5 of the note says what the HQC decoder audit of
   pq-verify (N. C. Maino) has tested.

For HQC-3 the lower certificate is below the Table 8 value and decides nothing; the upper bound is below 2^-192,
inside Model 2 and for the decoder of Section 3.5.

## 2. How to run the checks

```
python3 -I check_all.py
```

On Windows write `python -I check_all.py`. It runs, in one process: (0) the files: `SHA256SUMS` lists exactly the
fourteen files that are hashed and each has its listed SHA-256 value, the folder holds no other Python module or
package, and the five certificates carry the published messages, the SHA-256 of their numerators of L and the
decimals of section 1; every file that `hqc-bracket/SHA256SUMS` and `team-code-runs/SHA256SUMS` list has its listed
SHA-256 value, and neither folder holds a Python module or compiled file that its list does not name; and the
records of the upper side carry the values of section 1 in the order stated there, without recomputing them; (1)
`verify_hqc_lb.py --selftest`; (2) `verify_hqc_lb.py cert/HQC-1.cert.json`; (3)
`verify_hqc_lb.py cert/HQC-5.cert.json`; (4) `tie_rule_check.py`; (5) `verify_hqc_lb.py
hqc-bracket/HQC-1.best.cert.json`; (6) `verify_hqc_lb.py hqc-bracket/HQC-3.best.cert.json`; (7) `verify_hqc_lb.py
hqc-bracket/HQC-5.best.cert.json`; (8) `hqc-bracket/hqc3_params_check.py`, the parameters of HQC-3, transcribed a
second time, by a third program, against the specification's rule for n and the values of its Table 15. Step 6 passes when the verifier rejects the HQC-3 certificate and the only check it
fails is its last one, "L > 2^claim (exact integers)"; every other field is recomputed and must agree, as in the
other steps. When everything passes, the last line begins `RESULT: ALL 9 STEPS PASSED` and the exit code is 0. It
writes no files. It does not import the three programs: it takes this folder off the module path, reads each
program once, compares its SHA-256 with `SHA256SUMS` (for `hqc3_params_check.py`, with `hqc-bracket/SHA256SUMS`)
and runs those same bytes, so that no cached or same-named file can stand
in for them. It cannot check itself: compare the files with an independent tool (for example
`shasum -a 256 -c SHA256SUMS`), and `SHA256SUMS` with the release; in version 0.23.0 the SHA-256 of `SHA256SUMS` is
`484878f39733e03814c3edebbf5f3d7c467187f2e60454c16f93e5464e394007`.

Two of the fourteen hashed files are lists themselves: `hqc-bracket/SHA256SUMS` and `team-code-runs/SHA256SUMS`
give the SHA-256 of every other file of those folders. `check_all.py` checks the two lists and every file they list
(step 0). Check them also with an independent tool, from this directory:

```
(cd hqc-bracket && shasum -a 256 -c SHA256SUMS)
(cd team-code-runs && shasum -a 256 -c SHA256SUMS)
```

On Linux write `sha256sum -c SHA256SUMS`. Every line must end in `OK`.

Before its last line `check_all.py` lists the longer runs it does not repeat. All four programs of this directory
refuse to run without `-I` or under `-O`: without `-I`, `PYTHONPATH` and this folder can put other modules ahead of
the standard library, and `-O` drops the `assert` statements that guard the ranges of a configuration. The steps can
also be run one by one:

```
python3 -I verify_hqc_lb.py --selftest
python3 -I verify_hqc_lb.py cert/HQC-1.cert.json
python3 -I verify_hqc_lb.py cert/HQC-5.cert.json
python3 -I tie_rule_check.py
python3 -I verify_hqc_lb.py hqc-bracket/HQC-1.best.cert.json
python3 -I verify_hqc_lb.py hqc-bracket/HQC-3.best.cert.json
python3 -I verify_hqc_lb.py hqc-bracket/HQC-5.best.cert.json
python3 -I hqc-bracket/hqc3_params_check.py
```

Run alone, the sixth prints `CERTIFICATE REJECTED` and exits with a non-zero code; in its list of checks only
"L > 2^claim (exact integers)" fails. `sh check_all.sh` runs `check_all.py` from a POSIX shell, so the same nine
steps. For a certificate, exit code 0 and the last line `CERTIFICATE ACCEPTED` mean: the certificate has exactly the
fields the builder writes (the contents of `date` and `info`, a record of the build, are not checked); every field of
`results` was recomputed from the parameter tuple, the message and the configuration and equals the certificate's
(with the same JSON type; the seven floating-point fields to within max(1e-10, 1e-12 x |value|)); and L > 2^claim
holds as a comparison of integers. Anything else is a rejection. The verifier on its own accepts a valid certificate
for any message; `check_all.py` is what pins the five published messages.

Longer runs, not repeated by `check_all.py` (from this directory, or from `hqc-bracket/` where a `cd` is shown):

```
python3 -I tamper/run_tamper_tests.py --hqc5
python3 -I verify_hqc_lb.py --build HQC-1 build/config_HQC-1.json out_HQC-1.cert.json
python3 -I verify_hqc_lb.py --build HQC-5 build/config_HQC-5.json out_HQC-5.cert.json
cd hqc-bracket ; python3 -I ../verify_hqc_lb.py --build HQC-1 HQC-1.best.config.json out_HQC-1.best.cert.json
cd hqc-bracket ; python3 -I ../verify_hqc_lb.py --build HQC-3 HQC-3.best.config.json out_HQC-3.best.cert.json
cd hqc-bracket ; python3 -I ../verify_hqc_lb.py --build HQC-5 HQC-5.best.config.json out_HQC-5.best.cert.json
cd hqc-bracket ; python3 -I -B bracket_check.py HQC-1 HQC-1.best.cert.json upper-HQC-1.json
cd hqc-bracket ; python3 -I -B bracket_check.py HQC-3 HQC-3.best.cert.json upper-HQC-3.json
cd hqc-bracket ; python3 -I -B bracket_check.py HQC-5 HQC-5.best.cert.json upper-HQC-5.json
cd hqc-bracket ; python3 -I -B block_s3.py --selftest ; python3 -I -B stage2_check.py HQC-3 upper-HQC-3.json stage2-HQC-3.json
cd hqc-bracket ; python3 -I -B s3_recount.py ../verify_hqc_lb.py
```

The tamper script writes the changed certificates to `tamper/cases/` and its log to `tamper/tamper_tests.log`, and
starts the verifier as a separate process, with `-I`, for each case. The verifier is also the builder; a build gives
the shipped certificate again (in `cert/`, or in `hqc-bracket/` for the three of version 0.23.0), except the build
record under `info` (the build times, and the interpreter's version when another one is used). The build for
HQC-3 writes its certificate and exits with code 1, since its L is below 2^-192. `bracket_check.py` runs the
unchanged verifier in full on a certificate and accepts it when the verifier's only failed check, if any, is its
last one, "L > 2^claim (exact integers)", for any set: it reports L > 2^claim and does not require it. It then
recomputes P_G_lo, the enclosure value and U, compares their numerators and denominators with the record as
integers, and exits with code 0 iff they all agree, L <= P_G_lo <= U holds and the enclosure value is not below
P_G_lo, as integers; on GitHub-hosted runners it took 480 s (HQC-1), 2657 s (HQC-3) and 5648 s (HQC-5).
`stage2_check.py` recomputes the third-order table, P_G_lo, U and U3 for HQC-3 and exits with code 0 iff the two
records agree with each other and with the recomputation, P_G_lo < 2^-192 < U and P_G_lo <= U3 <= U, as integers
(1810 s on a runner); it reports U3 < 2^-192 and does not require it. That comparison, on the recorded U3, is made
by step 0 of `check_all.py`. The bracket programs import `bracket_lib.py` and one another. Run them with `-I`, as
written: `bracket_check.py`, `bracket_upper.py`, `msg_search.py`, `hqc3_config.py` and `forced_bit4.py` import
standard modules before they reach the test for `-I`, which is in `bracket_lib.py`, so without `-I` a module of
the same name placed in `hqc-bracket/` would run before the refusal; and `forced_bit4.py` puts the folder it is
given first on the module path, so a module there named like one that `bracket_lib.py` imports would run even
with `-I`. Step 0 of `check_all.py` reports any Python module in `hqc-bracket/` that the list does not name.
`-B` keeps Python from writing `__pycache__/` folders into `hqc-bracket/`, which step 0 of `check_all.py` would
then report as compiled files that the list does not name. `s3_recount.py` recounts the third-order sums with a second program (115 s
on the laptop). The judgements of the runs on the team's code can be recomputed anywhere from their stored logs
(section 8).

## 3. Recorded runs

Replay of version 0.23.0 on 2026-12-04, 20:57 to 21:06 EST (2026-12-05, 01:57 to 02:06 UTC), from a clean archive
of the candidate commit, whose fourteen hashed files are those of this release (`logs/run_header.txt` checks them
against `SHA256SUMS`, and the 76 files of `hqc-bracket/` and the 519 of `team-code-runs/` against their lists), on
an Apple M4 laptop (10 cores, macOS 26.2), with `python -I` (`python -I -B` for `block_s3.py` and `s3_recount.py`)
and, except for the rebuild, `nice -n 15`: the first four runs side by side, then the others one at a time; load
average 1.5 at the start and 1.5 at the end. After the last run the archive held no `__pycache__` folder and no
compiled file (the end of `logs/run_header.txt`). Logs: `logs/`.

| run | interpreter | result | wall clock |
|---|---|---|---|
| `check_all.py` | CPython 3.15.2 | all 9 steps passed: the files; self-test 30/30; the two certificates of version 0.21.1, 56/56 each; tie_rule_check 31/31; the three of version 0.23.0, 56/56 for HQC-1 and HQC-5, and 55/56 for HQC-3, whose one failed check is the expected one (section 1); the parameters of HQC-3, 13/13 | 141.2 s |
| `check_all.py` | CPython 3.14.7 | all 9 steps passed, with the same counts | 138.4 s |
| `check_all.py` | CPython 3.9.6 | all 9 steps passed, with the same counts | 154.6 s |
| `sh check_all.sh` | CPython 3.15.2 | all 9 steps passed, with the same counts | 141.3 s |
| tamper battery (`--hqc5`, on the two certificates of version 0.21.1) | CPython 3.15.2 | 31 changed certificates rejected, 2 unchanged accepted | 116.5 s |
| rebuild of the five certificates | CPython 3.15.2 | equal to the shipped ones except `info.build_seconds` and `info.timings`; the build for HQC-3 exits with code 1, as it must, since its L is below 2^-192 | 2.6 s and 17.2 s (version 0.21.1); 2.6 s, 70.3 s and 17.2 s (version 0.23.0) |
| `block_s3.py --selftest` | CPython 3.15.2 | 8 checks passed | 0.24 s |
| `s3_recount.py` | CPython 3.15.2 | 72 checks passed; the output equals `hqc-bracket/logs/s3_recount.HQC-3.log` line for line, except the times and that log's lines on when it started and how it ended | 114.7 s |

Peak memory (maximum resident set size) was about 75 MB, and 141 MB for `s3_recount.py`.

The bracket's own runs are recorded in `hqc-bracket/RESULTS-bracket.md`: on the author's laptop (Apple M4, macOS
26.2, CPython 3.15.2) on 3 and 4 December 2026, logs in `hqc-bracket/logs/`; and on GitHub-hosted runners
(CPython 3.12.16), where the verifier ran in full on the three certificates of version 0.23.0, logs in
`hqc-bracket/logs/runner/`. The runs on the HQC team's code are recorded in `team-code-runs/` (section 8).

The runs of version 0.21.1 (the replay of 2026-12-03, 04:20 to 04:27 UTC, under CPython 3.15.2, 3.14.7 and 3.9.6)
are kept in `logs/v0.21.1/`, and those of version 0.21.0 (the final replay of 2026-11-17, 12:32 to 12:35 EST) in
`logs/v0.21.0/`; each ran the programs of its version. Earlier runs: on 2026-11-11 the builder and four review
sessions ran the verifier on both certificates of version 0.21.1 under CPython 3.15.2 and 3.9.6 and it accepted every
time.

PROTOCOL Step 6 of the program counts a result as a conjecture until `check_all` passes from a clean copy on a
second machine. On 2026-12-05, 05:33 to 05:47 UTC, a GitHub-hosted runner (Linux x86_64, image ubuntu24
20261129.29.1, 2 CPUs, Intel Xeon 6975P-C) checked the SHA-256 of a `git archive` of this folder at a candidate of
version 0.23.0 whose fourteen hashed files are those of this release, and unpacked it: 654 files, no compiled file.
Every file matched its list (14, 76 and 519 OK, none failed). `python -I check_all.py` under CPython 3.9.25,
3.12.3, 3.14.10 and 3.15.2, and `sh check_all.sh` under CPython 3.15.2, all passed the nine steps (139.4 s to
178.7 s), and their logs equal the laptop's above line for line once the interpreter versions and the times are
masked. After the runs the copy held no compiled file. Logs: `logs/runner/`, as the runner wrote them.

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
   bits with probability 11/32 for HQC-1, 25823/65536 for HQC-3 and 3/8 for HQC-5), with every product rounded
   down and entries outside a window dropped. The reference measure enters only through the rounding.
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
   256-bit mantissas. The final L_num is an exact integer, L = L_num / 2^1152 (2^1280 for HQC-3), and the comparison
   with 2^claim is a comparison of integers. Every rounding goes in the direction that lowers L: most are floors,
   and the upper end of the enclosure of the denominator Dn is rounded up.

Precisions: the certificates of versions 0.21.1 and 0.23.0 for HQC-1 carry the same configuration, and so do those
for HQC-5; only the message differs. In these four, P_dp = 96, c = 7 (HQC-1) or 8 (HQC-5), Q = Q_hg = QF = 256 and
P_phi = 384. In the HQC-3 certificate, P_dp = 256, c = 8, Q = Q_hg = QF = 256 and P_phi = 512. The windows (total
weight u, block weights, states of the dynamic programme, the weight m of t_i, c, the degree of S_n) drop only
non-negative terms. For the two certificates of version 0.21.1, measured against the floating-point recomputations
of the review of 2026-11-11 (section 7; recorded in `../hqc-dfr-paper/FIXLOG.md`, not reproducible from this
directory), all windows and roundings together cost about 1.7e-7 bits for each set. For the three certificates of
version 0.23.0, widening every window by 25 percent raises log2 L by 1.670e-7 (HQC-1), by nothing at the precision
of the record (HQC-3) and by 1.714e-7 (HQC-5) (`hqc-bracket/logs/step7-widen-*.txt`). The configuration in a
certificate decides only how much is rounded away or dropped; any configuration gives a valid lower bound, and the
verifier accepts only the results that the configuration written in the certificate gives.

## 5. Why U is an upper bound, and the bracket (`hqc-bracket/`)

The argument is in section 5 of the note; in short:

1. FindPeaks returns a nearest codeword in every case, so a block decoded wrongly lies in G, whatever byte was sent.
   Hence, for every message, F implies that more than t1 blocks lie in G, and Pr[F] <= P_G.
2. Given the weights of E in the blocks, the events G of the blocks are independent, block i with probability
   g(j_i). P_G is 1 minus the probability that more than n1 - t1 - 1 blocks are not in G, which does not decrease
   when a probability 1 - g increases. With upper bounds on g, the chain of section 4, unchanged, bounds that
   probability from below by L', and U = 1 - L'. Every window and every rounding lowers L' and so raises U.
3. For j < h, g = 0, and for j >= d the bound 1 is used. For h <= j < d, G is the union of 127 events G_k (at least h
   of the errors lie in the support of the codeword c_k, or at least h lie outside it), and the sums S1, S2 and S3
   of the probabilities of single events, pairs and triples are exact counts. HQC-1 and HQC-5 use
   Pr[G] <= S1 - 2 S2 / 127. HQC-3 uses Pr[G] <= S1 - (2 (2i - 1) S2 - 6 S3) / (i (i + 1)) with the best integer
   i >= 1 at each weight; the first bound gives about 2^-190.64 for HQC-3, which is above 2^-192.

The messages of section 1 come from a search. For each set, the family is the messages whose code symbols all have
bits 6 and 5 set, with bit 4 also set on symbols 0 to 9 (HQC-1), 0 to 47 (HQC-3) and 0 to 49 (HQC-5), counted from
0. The search takes the symbols in index order and skips a symbol whose bit-4 condition is dependent on, or
inconsistent with, the conditions before it; within these ranges none was skipped (`system.bit_4_symbols` in
`search-HQC-*.json`). The conditions are linear,
of rank 102, 160 and 230, and the families have 2^26, 2^32 and 2^26 messages. Each family was enumerated in full and
ranked by the sum of the low 7 bits of the symbols. L was built for the top eight messages and for the earlier
message (the message of version 0.21.1, or for HQC-3 the message of question 7.3 of version 0.21.1), and the
largest L is the one reported. On two of three small codes the probability that a block fails is not monotone in
the integer order of a, so the ranking is a first-order criterion.

The predictions for every quantity were fixed by SHA-256 before any bracket program existed
(`PREDICTIONS-bracket-v1.md`, SHA-256 51f739c5e8811279456ea72eb226f169d9747ce0617b677930b7bb9c8c4c4eea, recorded at
19:19 UTC on 3 December 2026). `RESULTS-bracket.md` lists each with its outcome, where each run was made, and a
review of the results. Three predictions missed, all for HQC-3: the rank and size of the family, the mean low 7 bits
of the best message, and P_G_lo. Prediction P8, "not decided" for HQC-3 with 85 percent, was judged on the
second-order U; the third-order U then decided HQC-3 from above, an outcome to which the predictions gave at most 15
percent. A note written by the model that designed the bracket, after the second-order result and before any stage
2 program ran, whose SHA-256 was recorded at 22:41 UTC on 3 December 2026 (`NOTE-stage2-expectation.md`), says
that the design had given that outcome 25 percent and puts it at about two in three. The bracket programs load the verifier of version 0.21.1 unchanged, after checking
its SHA-256. For each set, L, P_G_lo, the enclosure value and U were recomputed on GitHub-hosted runners from the
archive of version 0.21.1 and the bracket programs, and the third-order table and U3 likewise; the recomputed
numerators and denominators equal the recorded ones. These are replays of the same programs on a second machine and
a second CPython version, not an independent implementation. Of the HQC-1 certificate of version 0.23.0, 12 copies
with one field changed were made, and all 12 were rejected (`hqc-bracket/logs/step9-tamper-HQC-1.txt`).

| file in `hqc-bracket/` | what it is |
|---|---|
| `PREDICTIONS-bracket-v1.md` | the predictions, byte for byte as hashed; `RESULTS-bracket.md` explains the working words it keeps |
| `RESULTS-bracket.md` | every prediction with its outcome, where the runs were made, the review of the results |
| `bracket_lib.py` | the loader of the unchanged verifier and the lower-side driver: self-test, controls, ranking, widening |
| `msg_search.py`, `search-HQC-*.json` | the message search and its records |
| `hqc3_config.py`, `HQC-3.config.json` | the configuration of the lower side for HQC-3 |
| `HQC-*.best.config.json`, `HQC-*.best.cert.json` | the configurations and certificates of the three messages, built by the unchanged verifier |
| `bracket_upper.py`, `tune_upper.py`, `HQC-*.upper.config.json`, `tune-HQC-*.json`, `upper-timing.json`, `upper-HQC-*.json` | the upper side, its tuning and its records |
| `block_s3.py`, `bracket_stage2.py`, `stage2-HQC-3.json`, `NOTE-stage2-expectation.md` | the third-order bound for HQC-3 (stage 2), its record, and a note written before its first run |
| `bracket_check.py`, `stage2_check.py` | the checks run on the second machine |
| `s3_recount.py`, `s3_recount.HQC-3.table` | a second program for the third-order counts of HQC-3, and its table |
| `forced_bit4.py` | the record of which bit-4 conditions are forced in the HQC-3 family |
| `hqc3_params_check.py` | the parameters of HQC-3, transcribed a second time, by a third program, and checked against the specification's rule for n and its Table 15; run by `check_all.py` as its step 8 |
| `logs/`, `logs/runner/` | the laptop's logs, and the logs of the runner jobs as the runners wrote them |
| `SHA256SUMS` | SHA-256 of every other file of this folder |

## 6. What the programs check

**`verify_hqc_lb.py`** (written 2026-11-11; changed for v0.21.1; unchanged since) recomputes, from the parameter
tuple (which must equal its transcription of Tables 6, 7, 8; `tie_rule_check.py` checks its own transcription
against values the specification derives from it, and that transcription must equal the certificates' parameters,
which this program compares with its own), the message and the configuration: the printed Reed-Solomon generator
polynomial against the product of (X + alpha^i), i = 1..2 t1 (alpha = 0x03, field polynomial 0x11B); the codeword of
the message and the low 7 bits of its symbols; the facts about the inner code and decoder used in step 3 of section 4
(linearity, weights, pairwise meets, the Hadamard coefficient as a distance on the unit vectors, 256 noiseless round
trips, the smallest-index rule on constructed exact two-way ties at offsets 0x7F, 0x01 (in both halves of the index
range) and 0x3F, each sent both ways, agreement of the decoder with the events F_k on 160 random blocks of which at
least one is decided by a tie); the counts T1, B1, Q2 and an identity that the same summation with thresholds 0
counts all C(2d,j) patterns; the block tables, the dynamic programme, the enclosure of Dn, the lower bounds PT, the
sums over the weights and L_num. It requires the certificate to have exactly the fields the builder writes, and
each of the 28 fields of `results` to equal the recomputation: the 21 exact fields with the same JSON type, the
seven floating-point fields to within max(1e-10, 1e-12 x |value|). It requires the configuration to have exactly
the builder's keys, with integers where integers are written, and it rejects a JSON object that repeats a key. It
decides L_num > 2^(den + claim) by integers, where L = L_num / 2^den. `--selftest` checks the building blocks against
exact rationals and exhaustive enumeration on small cases, including step 3 end to end on RM(1,3) x1, RM(1,3) x2
and RM(1,4) x1. It does not check the fields `date` and `info` of a certificate, which are a record of the build.

**`tie_rule_check.py`** (written 2026-11-17, separately; checks A and T added for v0.21.1; unchanged since) checks
with its own code: the field and the two generator polynomials; the parameters against the certificates of version
0.21.1; the parameters against values the specification derives from them (n is the smallest prime above
n1 x 128 x multiplicity for which 2 is primitive, as Sections 2 and 4.1 define it; p* of Proposition 6.1.2 gives the
Model 1 mean and variance printed in Table 15 for HQC-1 and HQC-5 and the p* = 0.3449 of Table 12, compared exactly
with the printed decimals; one unit more or less in w, wr or we, or in wr and we together, moves the Model 1 mean
enough to fail it); the codewords of the two messages of version 0.21.1 by polynomial division (equal to the
certificates'; smallest low 7 bits 108 and 97); a literal port of RM.Encode and dRM.Decode (the bit of the codeword
of b at position p is b7 + <a, p>; the Hadamard output equals distance minus d on random words; one error pattern
decoded correctly when 0x00 is sent and to 0x00 when 0x7F is sent); the tie rule at every offset (at multiplicity
3, for every ordered pair of distinct low 7 bits, 16256 constructed words, each an exact two-way tie decoded to the
smaller index; at multiplicity 5, ten designed pairs at offsets 0x7F, 0x40, 0x3F and 0x01, each sent both ways); the
count of k with (a xor k) < a; the analogue of Lemma 1 of the note by enumeration of every error pattern on
RM(1,2) x3, RM(1,2) x4, RM(1,3) x2 and RM(1,4) x1, for a decoder written in the check that keeps the first strict
maximum as FindPeaks does (the ported decoder runs on 128 positions only), with a control in which the opposite tie
rule must fail; and the example of the note in which one error pattern makes t1 + 1 blocks fail for each message of
version 0.21.1 and none for the all-zero message. It does not import `verify_hqc_lb.py`. Both port the same
pseudocode, so some lines read alike; its Reed-Solomon encoder works by division, not by the LFSR of RS.Encode. It
does not read the certificates of version 0.23.0: the verifier recomputes their codewords, and section 8 compares
them with the HQC team's encoder. Its checks of the parameters and the codewords cover HQC-1 and HQC-5 only; the
parameters of HQC-3 are checked by `hqc-bracket/hqc3_params_check.py` (step 8 of `check_all.py`) against the
specification's rule for n and the values of its Table 15.

**`tamper/run_tamper_tests.py`** changes one field of a valid certificate of version 0.21.1 per case and runs the
verifier on the changed file. HQC-1, 28 cases: a hex digit of the message; the numerator of L raised by 1 and
lowered by 1; one entry of low7; a hex digit of the codeword; one unit in a Q2, a T1 and a B1 count; the upper end of
the Dn enclosure lowered by one unit; a hex digit of the digest of the dynamic programme; the flag exceeds_claim; the
claim exponent; t1; w; the set name; the upper end of the u window; the precision P_dp; the reference measure, once
to another valid value and once to probability 1; the schema string; and, added for v0.21.1, a field added under
`results`, a field added at the top level, den_log2 and w written as floats of the same value, exceeds_claim written
as 1, L.log2 moved by 1e-7, a key added to the configuration's c_centre, and c_shift written as true. HQC-5, 3 cases:
a hex digit of the message; the numerator of L raised by 1; the upper end of the Dn enclosure lowered by one unit.
Every changed certificate must be rejected and every unchanged one accepted.

## 7. Second route and earlier checks (records; not in this directory)

- On 2026-11-11 a review session that did not write the verifier read it in full, recomputed both values of version
  0.21.1 with its own standard-library code in floating point (its own weight law, its own dynamic programme, its
  own counts, Reed-Solomon encoding by division), and obtained 2^-126.386171779 and 2^-255.548675264, which lie
  1.67e-7 and 1.72e-7 bits above L. It also compared the per-block lower bound with its own simulation of the
  pseudocode at 67 points (no inconsistency) and wrote five more tampered certificates, all rejected. That code is not
  part of this repository: it reads the specification text from a local path and is not packaged. Its numbers are
  recorded in `../hqc-dfr-paper/FIXLOG.md`.
- The builder of the certificates of version 0.21.1 compared each stage with floating-point computations (numpy),
  and with the floating-point pipeline of 2026-11-10 from which the windows were chosen. Those studies are not
  shipped.
- In the separate check of the review's findings for version 0.21.1 (section 12), the functions encode,
  expand_and_sum and find_peaks of the reference file `src/ref/reed_muller.c` (v5.1.0), read as text, were emulated
  in Python and agreed with both ports on all 256 bytes and on all 32512 constructed two-way ties at multiplicities
  3 and 5. The C code was not compiled for that check; the emulation is a record and is not in this directory. The
  team's code was compiled and run later, on GitHub-hosted runners (section 8).

## 8. Runs on the HQC team's code (`team-code-runs/`)

This folder is the record of two jobs that compiled and ran code of the HQC team's release v5.1.0
(`https://gitlab.com/pqc-hqc/hqc`, tag v5.1.0, commit 06567ccbad10580d78dd7863b15d23f41076d57f); the first job also
built and ran the AVX2 tree at the head of the team's merge request 20 (commit 85777a6). They are tests on chosen
inputs, not proofs, and they say nothing about decryption or decapsulation. No file of the team's code is in this
repository; the jobs fetched it. Two kinds of shipped record quote it. `d1/D1-PREDICTIONS-v1.md` quotes lines 44,
46 and 47 of `src/ref/hqc-1/parameters.h` and line 15 of `src/ref/gf.h` (field F4), short fragments of
`reed_muller.c` at v5.1.0 and at the head of merge request 20 (fields F2 and F8), and lines 160 to 232 of
`src/x86_64/avx256/reed_muller.c` at v5.1.0 (section 11; 73 lines, from the function find_peaks). The messages of
GCC in nine build logs quote lines 193 and 232 of that file. The team's code is in the public
domain (the file LICENSE of release v5.1.0). `check_all.py` checks the SHA-256 of `team-code-runs/SHA256SUMS`, which lists every
other file of this folder (section 2), and replays none of these runs: a run needs the team's code, GCC 13 and Linux
on x86_64. The stored logs can be judged again anywhere (below).

**The two jobs.**

- D1, 3 December 2026: the team's reed_muller_encode, code_encode, reed_muller_decode and code_decode, in the
  reference tree and in the AVX2 tree, on the example of section 3 of the note and on constructed words (note,
  section 8.5). Predictions: `d1/D1-PREDICTIONS-v1.md`, SHA-256
  e5396cf2256eb9506864971536318835adb4b89509d87a6a55628643385ad7f8. The job ran twice (`d1/run1/`, `d1/run2/`).
- Item 6, 4 December 2026: the team's reed_solomon_encode and code_encode, in the reference tree, on the messages of
  the note and on other messages (note, section 4). Predictions: `d1/item6/PREDICTIONS-item6-v1.md`, SHA-256
  03adbf887f1387eb577fc18e0165c8eb8de27ba60a5d0ba9ec1ddfedd2aa0ba3. Cases: `d1/item6/cases.json`, SHA-256
  536b2e08aa411fd951f556ac5db910cd19ca302cb9c7f32cd6ae1409820e4a33.

**Where the runs were made, and what a reader can check.** Both jobs ran on GitHub-hosted ubuntu-24.04 runners (image
20261129.29.1, x86_64, gcc-13 13.3.0), started by hand from a private repository of the author. Its run pages cannot
be read by others, so nothing here links to them; the logs that the harness wrote in each run are shipped instead.
The header logs (`d1/run*/logs/*-header.txt`, `d1/item6/item6-logs/prepare.txt`) name the runner image, the
compiler and the processor. The order of events is the
author's record (`d1/run1/NOTE.md`): the D1 predictions were committed at 09:16:24 UTC on 3 December 2026; the team's
sources were then compiled and linked on the author's laptop at 09:30:58 UTC (Apple clang 17.0.0, the AVX2 tree
cross-compiled for x86_64) and not run there; the team's code first ran on a runner at 09:32 UTC. Each workflow checks
the SHA-256 of its predictions (and item 6 also of its cases) before it fetches the team's code. A reader cannot check
these times. A reader can check that the shipped files have the stated hashes, judge the stored logs again, and rerun
the tests.

**Files.**

- `d1/D1-PREDICTIONS-v1.md`: the D1 predictions, controls and stop rules, with the model's results before the run
  (sections 10 and 10b). Its section 9 says what may be written from the results.
- `d1/scripts/model_checks.py`, `d1/scripts/emulate_and_assert.py`: the checks of the model alone, made before
  hashing; no code of the team is involved. Their outputs are `d1/harness/data/model-results.json` and
  `d1/harness/data/emulation-results.json`. The predictions name all four by SHA-256, under older paths
  (`d1-2026-12-03/scripts/`, `scripts/`, `model/`); the shipped files have those values.
- `d1/harness/gen_vectors.py`: writes the model's codeword table, the test words and the model's answers, after
  checking every count against the hashed results.
- `d1/harness/harness.c`: the C program linked with the team's object files; it calls the team's functions on the
  words and writes the logs.
- `d1/harness/mock_rm.c`: a stand-in for the team's reed_muller_encode and reed_muller_decode, written from the
  specification, for a local test of the harness before the runs. No job used it.
- `d1/harness/build.sh`: compiles the team's files for one configuration and links a harness.
  `d1/harness/run_config.sh`: builds and runs one configuration on the three parameter sets, every mode twice.
- `d1/harness/check_deps.py`: control C2. Every file the compiler read must have the SHA-256 listed in
  `d1/harness/data/SHA256-by-commit.json` (`gitlab/SHA256-by-commit.json` in the predictions, field F3), which lists
  every file of the team's tree at the two commits used.
- `d1/harness/data/HQC-1.cert.json`, `HQC-5.cert.json`: copies of the two certificates in `cert/`, byte for byte.
- `d1/harness/evaluate.py`: judges the logs against the predictions and writes the results table.
  `d1/harness/earlier/evaluate-run1.py` and `evaluate-run2.py`: the two earlier versions, which wrote
  `d1/run1/RESULTS.md` and `d1/run2/RESULTS.md`.
- `d1/run1/`, `d1/run2/`: for each run, `logs/` (the harness logs, 222 and 253 files), `RESULTS.md` (the first
  judgement) and `RESULTS-v2.md` (the judgement by `evaluate.py`). `d1/run1/NOTE.md` is the dated record of both runs
  and of the changes to the judging program.
- `d1/item6/make_cases.py`: writes `cases.json` from the verifier, `hqc-bracket/` and `cert/`. `item6_data.py`: turns
  `cases.json` into the harness's input files. `item6.c`: the harness of item 6. `item6_eval.py`: judges its logs.
  `item6-logs/`: the logs; `RESULT.txt` is the judgement.
- `workflows/d1-run.yml`, `workflows/item6-run.yml`: the workflows as they ran. They are kept outside
  `.github/workflows/` and do not run in this repository.
- `SHA256SUMS`: SHA-256 of every other file of this folder.

Not shipped: the runner's own logs of the two D1 runs, which name the private repository (SHA-256
4e32011dc2a29e599a63797b50a9f4796cd2dd216a49aae9b3e0eaeaef759473 and
cbe55a4460c5aa836ed4d45a7ac31e2e3a5dc691ea6b8d503836e51f4886f883); the files `gitlab/mr20-diff.patch` (the team's
code; its SHA-256 is in the predictions, field F2) and `gitlab/ls-remote-*.txt` that the predictions name; the copies
of the team's issue pages, which are public at their source and which the note cites with dates; and the record
file of the item 6 run, whose facts are restated here.

**The results and how they were judged.** D1 ran twice. Run 2 repeats run 1 and adds one configuration, V-O2nw,
outside the predictions. The program that judges the logs was written before run 1 (`earlier/evaluate-run1.py`,
which judged run 1) and changed twice after run 1 was seen: to judge V-O2nw (`earlier/evaluate-run2.py`, which
judged run 2), and, after a review, to report build failures, void predictions and observations that were not
predicted under their own labels (`evaluate.py`). No prediction was changed, and the team's code was not run again:
the stored logs of both runs were judged again by `evaluate.py`. `RESULTS-v2.md`: run 1 has 343 rows (337 PASS,
3 FAIL, 3 VOID); run 2 has 381 rows (357 PASS, 3 FAIL, 3 VOID, 18 RECORDED). The three FAIL rows are the configuration
V-O2, which GCC 13.3.0 refuses to build under the team's -Werror ("'tmp' is used uninitialized", line 232 of
`src/x86_64/avx256/reed_muller.c`). The three VOID rows are prediction 7.3, which could not be tested for that
reason. RECORDED rows are observations that were not predicted. Item 6: all four predictions hold, for 195, 258 and
323 cases (`d1/item6/item6-logs/RESULT.txt`).

The results on the AVX2 tree of v5.1.0 (configurations V) reproduce one of the two defects that pq-verify
(N. C. Maino) and T. Ahmadieh describe, are consistent with the other, and report no new defect. The defect in the
search width of the peak search appeared as predicted. The prediction on the other, the strict-aliasing defect at
-O2, could not be tested, because that build fails. The terms fixed with the predictions call any other result "not
reproduced under these flags" and do not list a refused build among the conditions that void a prediction, so in
those terms that defect was not reproduced; the judgement labels these rows VOID. The rows of V-O2nw, built without
-Werror, are consistent with the defect and are recorded observations, not tested predictions. The configurations P are the AVX2 tree at the head of the team's merge request 20, commit
85777a6933af6884a89e9dae318de55997d59784, built and run on the same words; their rows are in the results files.

**Words inside the shipped records.** The predictions, the logs, the scripts and the workflows ship byte for byte,
so they keep the working words of the author's private repository.

- "the lead": the author of the note. "Claude": Anthropic's model that wrote the predictions, the harnesses and the
  model, directed by the author. "Mythos run" followed by a number: a review by Claude Mythos 5.2 (Anthropic) in
  the private repository.
- "D1": the job of 3 December 2026. "version 1": the predictions as hashed.
- "item 6", "task 12, fix 6": the comparison of the encoders, item 6 of the review of the bracket's results
  (`../hqc-bracket/RESULTS-bracket.md`, "Review of the results"). "the revision": version 0.23.0 of the note, then
  in preparation. "the note", in the D1 files: the note at version 0.21.1.
- "the queued paper", "the submitted text": an edition of the note that was then under submission; "the editor":
  the editor handling it.
- "the lab": the author's private repository. "run" followed by an eleven-digit number: a run in that repository,
  either one of the jobs whose logs are here or a review. "commit" followed by seven hexadecimal characters, other
  than the team's commits 06567cc and 85777a6: a commit of that repository. None of these is public. The name of
  that repository also appears in the paths of the build logs, inside the runner's working folder.
- "this laptop", "the lead's Mac": the author's laptop. "sweep log": the author's dated log of this work, not
  shipped. "tracker": the team's issue pages, read on 3 December 2026.
- F1 to F11: the fields of section 0 of the D1 predictions. [D]: derived by hand, not run. [M]: from memory.
- R, V, P: the reference tree of v5.1.0, the AVX2 tree of v5.1.0, the AVX2 tree at commit 85777a6. The suffixes
  -O3, -O2 and -team are the flag settings of section 1 of the predictions. V-O2nw is V-O2 without -Werror.
- C0 to C6: controls. S1 to S9 (with S4a): stop rules. K, A1 to A4, T: the families of test words. M(y): the model's answer.
  D_W: the emulation of the AVX2 search with starting width W. "B51" in the logs: check 5.1 of D1.

**Judge the stored logs again.** On any machine with Python 3.10 or later and `cmp`, from `team-code-runs/`:

```
python3 -I d1/harness/evaluate.py d1/run1/logs | cmp - d1/run1/RESULTS-v2.md
python3 -I d1/harness/evaluate.py d1/run2/logs | cmp - d1/run2/RESULTS-v2.md
python3 -I d1/harness/earlier/evaluate-run1.py d1/run1/logs | cmp - d1/run1/RESULTS.md
python3 -I d1/harness/earlier/evaluate-run2.py d1/run2/logs | cmp - d1/run2/RESULTS.md
python3 -I d1/item6/item6_eval.py d1/item6/item6-logs d1/item6/cases.json | cmp - d1/item6/item6-logs/RESULT.txt
python3 -I d1/item6/make_cases.py ../verify_hqc_lb.py ../hqc-bracket ../cert | cmp - d1/item6/cases.json
```

`cmp` prints nothing when the two are identical. The checks of the model alone, with `M` a new, empty folder, need
Python 3.10 or later and a full git clone of this repository that holds tag v0.21.1 (not the Zenodo archive or a
shallow clone): `emulate_and_assert.py` compares the copied files with those of that tag in the clone:

```
mkdir -p "$M/note" "$M/model"
cp ../tie_rule_check.py ../cert/HQC-1.cert.json ../cert/HQC-5.cert.json "$M/note/"
python3 -I d1/scripts/model_checks.py "$M"
python3 -I d1/scripts/emulate_and_assert.py "$M" <path to a git clone of this repository>
cmp "$M/model/model-results.json" d1/harness/data/model-results.json
cmp "$M/model/emulation-results.json" d1/harness/data/emulation-results.json
```

**Rerun the jobs.** You need Linux on x86_64 with gcc-13, Python 3.10 or later, git and tar, and AVX2 for the V and
P configurations (`grep -c avx2 /proc/cpuinfo`). The V-O2 rows depend on GCC 13.3. The two workflow files are the
record of what ran; the commands below are theirs, for one shell in `team-code-runs/`, with `W`, `L` and `L6` new,
empty folders. Your logs will differ from ours in their dates, runner lines and paths.

D1:

```
mkdir -p "$W/tree-F1" "$W/tree-F2" "$W/data" "$W/harness" "$L"
git clone --bare https://gitlab.com/pqc-hqc/hqc.git "$W/hqc.git"
git -C "$W/hqc.git" fetch origin refs/merge-requests/20/head:refs/mr20
git -C "$W/hqc.git" rev-parse 'v5.1.0^{commit}'
git -C "$W/hqc.git" cat-file -e '85777a6933af6884a89e9dae318de55997d59784^{commit}'
git -C "$W/hqc.git" archive 06567ccbad10580d78dd7863b15d23f41076d57f | tar -x -C "$W/tree-F1"
git -C "$W/hqc.git" archive 85777a6933af6884a89e9dae318de55997d59784 | tar -x -C "$W/tree-F2"
cp d1/harness/*.c d1/harness/*.sh d1/harness/*.py "$W/harness/"
cp d1/harness/data/SHA256-by-commit.json "$W/data/"
python3 -I d1/harness/gen_vectors.py "$W/data" d1/harness/data > "$L/prepare.txt"
for CFG in R-O3 R-team V-O3 V-O2 V-team P-O3 P-O2 P-team V-O2nw; do sh "$W/harness/run_config.sh" "$CFG" "$W" "$L"; done
python3 -I d1/harness/evaluate.py "$L" > "$W/RESULTS-rerun.md"
```

The third command must print 06567ccbad10580d78dd7863b15d23f41076d57f. If the head of merge request 20 has moved and
commit 85777a6 can no longer be fetched, the fifth command fails, and the P configurations cannot be rerun as they
were. Expected: the rows of `d1/run2/RESULTS-v2.md`.

Item 6, after the clone of the D1 commands:

```
mkdir -p "$W/tree6" "$W/data6" "$L6"
git -C "$W/hqc.git" archive 06567ccbad10580d78dd7863b15d23f41076d57f | tar -x -C "$W/tree6"
python3 -I d1/item6/item6_data.py d1/item6/cases.json "$W/data6"
for SET in hqc-1 hqc-3 hqc-5; do
  B="$W/build6/$SET"
  sh d1/harness/build.sh "$W/tree6" ref "$SET" team "$B" "$PWD/d1/item6/item6.c" > "$L6/$SET-build.txt" 2>&1
  python3 -I d1/harness/check_deps.py "$B" "$W/tree6" d1/harness/data/SHA256-by-commit.json git-06567cc > "$L6/$SET-C2.txt" 2>&1
  "$B/harness" "$W/data6" "$SET" > "$L6/$SET-run1.txt" 2>&1
  "$B/harness" "$W/data6" "$SET" > "$L6/$SET-run2.txt" 2>&1
done
python3 -I d1/item6/item6_eval.py "$L6" d1/item6/cases.json
```

Expected last line: `ITEM 6: ALL PREDICTIONS HOLD`.

## 9. What was not checked

- The HQC team's code was run only in the jobs of section 8: on constructed words, on the example of section 3 of
  the note and on chosen messages, with one compiler (GCC 13.3.0), on x86_64. Not run: the decoder on blocks of the
  three messages of version 0.23.0; two-way ties built in other ways, among them all those at distances other than
  d/2; other compilers. Nothing was tested about decryption or decapsulation (condition 3).
- Whether Model 2 describes real HQC errors (condition 1).
- The share of F on which RS.Decode still returns the right message (condition 2).
- That RS.Decode returns m whenever at most t1 inner blocks are wrong (condition 2): the bound on delta supposes it,
  as the specification states it for the bounded-distance decoder; no program here implements RS.Decode.
- Where between L and U the largest probability of F over messages lies. No known message attains U.
- A third-order upper bound for HQC-1 and HQC-5.
- An independent implementation of the bracket: the runner jobs replay the same programs, and `s3_recount.py`
  recounts one quantity.
- Folders reached through symbolic links: step 0 of `check_all.py` does not search them for code that the lists
  do not name. `check_all.py` runs every program from its hashed bytes, so only the longer runs could be affected.
- A run of `check_all.py` on Windows, or on a second machine other than a GitHub-hosted Linux runner (sections 3
  and 5). The programs avoid platform-specific constructs; that is by inspection, not by a Windows run.

## 10. Files

| file | what it is |
|---|---|
| `verify_hqc_lb.py` | the verifier and builder (2026-11-11; changed for v0.21.1; unchanged since) |
| `cert/HQC-1.cert.json`, `cert/HQC-5.cert.json` | the certificates of version 0.21.1 (2026-11-11): parameters, message, configuration, exact counts, enclosure of Dn, digests of the long vectors, L_num |
| `build/config_HQC-1.json`, `build/config_HQC-5.json` | the configurations those certificates were built from |
| `tie_rule_check.py` | the separate check of the decoder facts, the tie rule at every offset and the parameters (2026-11-17; checks A and T added for v0.21.1; unchanged since) |
| `check_all.py` | the single entry point (2026-11-17; rewritten for v0.21.1; nine steps since v0.23.0) |
| `check_all.sh` | `check_all.py` from a POSIX shell (2026-11-11; changed for v0.21.1 and v0.23.0) |
| `tamper/run_tamper_tests.py` | the tamper battery (2026-11-11; eight cases added for v0.21.1; unchanged since) |
| `hqc-bracket/` | the bracket of section 5 of the note and the three certificates of its section 4 (section 5) |
| `team-code-runs/` | the runs on the HQC team's code (section 8) |
| `SHA256SUMS` | SHA-256 of the fourteen hashed files: the programs, configurations and certificates above, the three certificates of `hqc-bracket/`, and the lists `hqc-bracket/SHA256SUMS` and `team-code-runs/SHA256SUMS` |
| `logs/` | the runs of version 0.23.0 on the laptop (section 3) |
| `logs/runner/` | the runs of `check_all.py` on a GitHub-hosted runner, as the runner wrote them, and their exit codes (section 3) |
| `logs/v0.21.1/`, `logs/v0.21.0/` | the runs of versions 0.21.1 and 0.21.0 |

The fields `info` of the two certificates of version 0.21.1 are a record of the build and are not checked by the
verifier. They name files of the build folder that are not in this repository (the floating-point studies and the
2026-11-10 pipeline) and the private message of 2026-11-10 to the HQC team (see `../hqc-dfr-paper/PROVENANCE.md`).
Their `notes` text, copied from the `notes` field of the two configurations in `build/`, says that "every rounding
goes down"; precisely, every rounding goes in the direction that lowers L, and the upper end of the enclosure of Dn
is rounded up (section 4, step 5). The certificates and the configurations are left byte-identical to the files
that were verified and reviewed, so that a rebuild still gives the certificates of `cert/`.

## 11. Changes in version 0.23.0

New: `hqc-bracket/` (section 5) and `team-code-runs/` (section 8), with the three certificates of version 0.23.0.
In this directory:

- `check_all.py`: nine steps instead of five. Steps 5 to 7 run the unchanged verifier on the three new
  certificates; step 6 passes only when the one check that the HQC-3 certificate fails is L > 2^-192. Step 8 runs
  `hqc-bracket/hqc3_params_check.py`, read and hashed like the other programs. Step 0 requires fourteen hashed
  files instead of nine (the three new certificates and the lists `hqc-bracket/SHA256SUMS` and
  `team-code-runs/SHA256SUMS`), pins the messages, the SHA-256 of the numerators of L and the decimals of all five
  certificates, checks every file of the two lists and refuses Python modules or compiled files in those folders
  that the lists do not name, and checks the recorded values and order of the upper side (section 1). The list of
  longer runs that it does not repeat now names the bracket checks and the judgements of the runs on the team's
  code.
- `check_all.sh`: its comment says nine steps. `SHA256SUMS`: the fourteen files.
- `logs/`: the runs of version 0.23.0; those of version 0.21.1 moved to `logs/v0.21.1/`. New: `logs/runner/`, the
  runs of `check_all.py` on a second machine.
- This README: sections 1 to 3 and 9 to 11 rewritten for the new files; sections 5 and 8 new; precisions and window
  effects of the new certificates in section 4. Sections 5, 6, 7 and 8 of version 0.21.1 are sections 6, 7, 9 and
  10 here, and its section 9 is section 12.

Unchanged, byte for byte: `verify_hqc_lb.py` (SHA-256
6c74f80a02d4616fe3cdbd59d2a0e65952107c4bcac259048d511107311c7185), `tie_rule_check.py` (SHA-256
c40ae12c4bccd8b9332b8678138a2d91d10275598726bad5b37cb92ababde52a), `tamper/run_tamper_tests.py`, `cert/` and
`build/`.

Statements corrected. Version 0.21.1 of this README said that the reference and optimized implementations were not
compiled or run (condition 3 of its section 1, its section 7, and its section 9 under "Unchanged"). That was true
when version 0.21.1 was released, at 05:25 UTC on 3 December 2026; the first run of the team's code began at 09:32
UTC on the same day (section 8). Those sentences are replaced, except in section 12, the record of the changes
of version 0.21.1, which keeps its sentence with a dated note. "HQC-3 is not covered" is replaced by the statements
on HQC-3 in section 1. "All runs so far were made on one machine" is replaced in section 3. The statement that the
programs would run under Python 3.8, which rested on an inspection, is withdrawn: `check_all.py` changed and was not
inspected again.

## 12. Changes in version 0.21.1

Section numbers in this section are those of version 0.21.1 of this README: its sections 5, 6, 7, 8 and 9 are
sections 6, 7, 9, 10 and 12 here.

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
passes them); check T of `tie_rule_check.py` rejects such an order in its own port. The certificates and the
configurations are byte-identical to those of version 0.21.0, and so are the numbers.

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

Unchanged: the reference implementation was not compiled or run (section 7) [note of 2026-12-05: true when
version 0.21.1 was released; the team's code was compiled and run later on 3 December 2026, section 8]; the
floating-point second route of
section 6 is not in this directory; the programs contain no known-answer vector from the specification.
