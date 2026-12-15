# The bracket of version 0.23.0: results against the predictions

The predictions are in `PREDICTIONS-bracket-v1.md`, SHA-256
51f739c5e8811279456ea72eb226f169d9747ce0617b677930b7bb9c8c4c4eea. Its hash was recorded on 3 December 2026 at
19:19 UTC, before any bracket program existed and before any run, and the file was not edited afterwards. Every result
below is judged against it. This file is the public copy of the working record of the runs: the steps, values,
outcomes and logs are the record's. It leaves out the name, commit identifiers and run numbers of the author's private
lab repository, in which the bracket was designed and from which the runner jobs were started.

## Two files that ship as they were hashed

`PREDICTIONS-bracket-v1.md` and `NOTE-stage2-expectation.md` ship byte for byte, so they keep words of the working
record:

- "Mythos", "Claude Mythos 5.2": the model (Anthropic) that designed the bracket and wrote its programs. Line 5 of the
  predictions file gives the run number and the path of the design job in the private repository; neither is public.
- "Section 4 below is its text": section 4 of the predictions file is the design's own text, after the one step it
  asked for before hashing (the mean low 7 bits of the released messages, read from the certificates).
- "SWEEP-LOG.md": the private log of the runs, in which the hash was recorded. Its entries are summarized here.
- "input 04": the fourth input of the design, the verifier `verify_hqc_lb.py` of version 0.21.1. Stop rule 3 says that
  a needed change to it would have stopped the bracket until a corrected version 0.21.1 was out. None was needed.
- "7.3", "the 7.3 message" and "the 11-10 float bracket": question 7.3 of version 0.21.1, which gives the HQC-3 message
  7bf7fd7878fefaf87ff27270fef0f0f86c69e360eff3ebf7 of 10 November 2026 and the floating-point bracket
  [2^-193.57, 2^-191.22] computed for it that day.
- "task N", "design section 5", "the design": the numbered tasks and sections of the design, which is not shipped.
- "AI hours" (stop rule 7): the time the models spent on the bracket.
- `NOTE-stage2-expectation.md` was written by Claude Mythos 5.2 together with the stage 2 programs, after step 10 for
  HQC-3 and before any stage 2 program had run. Its SHA-256,
  e4fe359d2aab399137884e77b8a10a5a8dd4009f946a8a28376694c09b4e2bfc, was recorded at 22:41 UTC on 3 December 2026.
  Its "I" is that model.

## Where the runs were made

- Laptop: Apple M4, macOS 26.2, CPython 3.15.2, 3 and 4 December 2026 (UTC). Steps 1 to 10, the tuning, stage 2, the
  recount of S3 and the forced bits. Logs in `logs/`.
- Second machine: GitHub-hosted runners (image ubuntu24 20261129.29.1, two cores, CPython 3.12.16), started from the
  private repository. Each job downloaded the archive of version 0.21.1 from its Zenodo record
  (doi:10.5281/zenodo.24770244, file 05oz/certify-v0.21.1.zip), compared its MD5 with the one the record lists
  (3cb0ac14fc1225caa9925720b96dabce), checked its SHA256SUMS, added the bracket programs and the records under test,
  and printed their SHA-256 before the run. Step 11 for each set and the stage 2 check. Logs in `logs/runner/`. Their
  headers name the private run and commit; they ship as the runners wrote them.

`bracket_check.py`, `bracket_lib.py` and `bracket_upper.py` were frozen before step 1. The headers of all four runner
jobs print the same SHA-256 for them as the shipped files (8712d1b43d1e..., 56fba2351086..., 027fadf03216...).

## Results

Commands run in `hqc-bracket/` as `python3 -I`. HQC-x stands for each of HQC-1, HQC-3 and HQC-5. "In range" and "as
predicted" are against the predictions file.

- Step 1, `bracket_lib.py selftest`: 30 checks passed, 0 failed. `logs/step1-selftest.txt`.
- Step 2, `bracket_upper.py --selftest`: 7 checks passed, 0 failed. Recorded, not predicted: the exact block failure is
  monotone in the integer order of a for RM(1,3) x1 no, RM(1,3) x2 no, RM(1,4) x1 yes. `logs/step2-selftest.txt`.
- Step 3, P3, controls (`bracket_lib.py control HQC-1 ../cert/HQC-1.cert.json`, the same for HQC-5): for both messages
  of version 0.21.1 the numerator of L is identical to the certificate's; log2 L = -126.386172 and -255.548675. Stop
  rule 1 not triggered. `logs/step3-control-HQC-1.txt`, `logs/step3-control-HQC-5.txt`.
- Step 4, message search (`msg_search.py HQC-x`; each run first passes a brute-force test on a subfamily of 2^10
  messages). `search-HQC-x.json`, `logs/step4-search-HQC-x.txt`.
  - P1, rank and family size: HQC-1 102 and 2^26, as predicted. HQC-3 160 and 2^32: MISS (predicted 168 and 2^24); see
    review item 1. HQC-5 230 and 2^26, as predicted.
  - P2, mean low 7 bits of the best message: HQC-1 120.0000 (minimum 102), in range (120.0, 119.2 to 120.6). HQC-3
    121.5357 (minimum 105): MISS, below the range (122.9, 122.3 to 123.4) by 0.76, less than the range width 1.1, so
    stop rule 4 does not apply. HQC-5 120.5333 (minimum 100), in range (120.1, 119.4 to 120.7).
- Step 5, P3 for HQC-3 (`hqc3_config.py`): log2 L = -193.566070 for the message of question 7.3 of version 0.21.1, in
  range (-193.57 +/- 0.02); widening every window by 25% moves it by 0 bits. `HQC-3.config.json`,
  `logs/step5-hqc3-config.txt`.
- Step 6, ranked lower bounds, nine messages per set (the message of version 0.21.1, or of question 7.3, and the top
  eight of the search; `bracket_lib.py rank`). A first attempt did not run: a word-splitting error in the shell loop
  (zsh) passed wrong arguments and `bracket_lib.py` printed its usage text; the loop was rerun under bash. P4, L for the
  best message:
  - HQC-1 fbfe6674f976fbff706f7c68fdfff7fc: log2 L = -126.266170 (version 0.21.1: -126.386172), in range (-126.28,
    -126.39 to -126.17).
  - HQC-3 fffaf77c7b7df5f67f78fbf9f8fe7e7fef6aef6feef0697a: log2 L = -193.395465 (question 7.3: -193.566070), in range
    (-193.27, -193.57 to -193.13). This is below 2^-192, so the lower side does not decide HQC-3.
  - HQC-5 f16ee7f1fbfb78edf7ff78fb6bfb74776c75f4fe7fff777ffd7e6cfffdfeff7e: log2 L = -254.985221 (version 0.21.1:
    -255.548675), in range (-255.07, -255.55 to -254.82).
  `HQC-x.best.config.json`, `logs/step6-rank-HQC-x.txt`.
- Step 7, every window widened by 25% (`bracket_lib.py widen`): log2 L moves by +1.670e-07 (HQC-1), 0 (HQC-3) and
  +1.714e-07 bits (HQC-5), under the 1e-4 bits the design asks for. `logs/step7-widen-HQC-x.txt`.
- Step 8, certificates of the best messages (`../verify_hqc_lb.py --build HQC-x HQC-x.best.config.json
  HQC-x.best.cert.json`), 0 internal checks failed in each: HQC-1 log2 L = -126.266170, 0.733830 bits above 2^-127.
  HQC-3 log2 L = -193.395465, 1.395465 bits below 2^-192: exit 1 and the certificate written, as expected; stop rule 5
  not triggered. HQC-5 log2 L = -254.985221, 1.014779 bits above 2^-256. `logs/step8-build-HQC-x.txt`.
- Step 9, tamper test (`bracket_check.py --tamper HQC-1.best.cert.json`): the unchanged certificate passes; 12 of 12
  changed fields rejected. `logs/step9-tamper-HQC-1.txt`.
- Tuning of the upper side (`tune_upper.py`; its timing checks passed in 24 s): every set met its slack target with no
  widening: 2^-189.02 against 2^-139 (HQC-1), 2^-272.12 against 2^-204 (HQC-3), 2^-305.40 against 2^-268 (HQC-5). Stop
  rule 6 not triggered. `HQC-x.upper.config.json`, `tune-HQC-x.json`, `upper-timing.json`, `logs/task8-*.txt`.
- Step 10, the upper side on the laptop (`bracket_upper.py HQC-x HQC-x.best.cert.json HQC-x.upper.config.json
  upper-HQC-x.json`; the three tables took 216, 1023 and 4050 s): log2 P_G_lo, U_ds and U are -125.464951,
  -125.464950 and -122.222065 (HQC-1); -192.855075, -192.855075 and -190.638727 (HQC-3); -253.848752, -253.848752
  and -247.997270 (HQC-5). `upper-HQC-x.json`, `logs/step10-HQC-x.txt`. These are the laptop's values; the judged
  lines are those of step 11.
- Step 11, the check on a second machine (`bracket_check.py HQC-x HQC-x.best.cert.json upper-HQC-x.json`): the unchanged
  verifier in full on the certificate, then P_G_lo, the enclosure value and U recomputed and compared with the record
  as integers.
  - HQC-1 (AMD EPYC 9V74, 480 s): verifier CERTIFICATE ACCEPTED; record equals recomputation (three numerators, three
    denominators): True; BRACKET CHECKED, exit 0. P4 as in step 6. P5 log2 P_G_lo = -125.464951, in range (-125.4,
    -125.8 to -125.0). P6 log2 U = -122.222065, in range (-123.2, -124.3 to -122.1), 0.12 bits inside its top. P7, the
    enclosure, +0.000000 bits to six places and not negative as integers, in range (0 to 0.01 bits). Order
    L <= P_G_lo <= U as integers: True. P8, against Table 8: above (L > 2^-127), as predicted. `logs/runner/HQC-1/`.
  - HQC-3 (AMD EPYC 7763, 2657 s): verifier CERTIFICATE REJECTED on its last check only, "L > 2^claim (exact
    integers)", the one failure the wrapper allows; record equals recomputation: True; BRACKET CHECKED, exit 0. P4 as
    in step 6; L > 2^-192: False. P5 log2 P_G_lo = -192.855075: MISS, below the range (-192.3, -192.8 to -191.8) by
    0.055 bits, less than the range width 1.0, so stop rule 4 does not apply. P6 log2 U = -190.638727, in range
    (-189.9, -190.8 to -189.3). P7 in range. Order: True. P8: not decided, as predicted. The gate of stage 2,
    P_G_lo < 2^-192 < U as integers: open. `logs/runner/HQC-3/`.
  - HQC-5 (Intel Xeon Platinum 8573C, 5648 s): verifier CERTIFICATE ACCEPTED; record equals recomputation: True;
    BRACKET CHECKED, exit 0. P4 as in step 6; L > 2^-256: True. P5 log2 P_G_lo = -253.848752, in range (-253.3,
    -253.9 to -252.6), near its lower edge. P6 log2 U = -247.997270, in range (-249.2, -251.3 to -246.5). P7 in range.
    Order: True. P8: above (L > 2^-256), as predicted. `logs/runner/HQC-5/`.
  Stop rules 2 and 4 were not triggered for any set.
- Stage 2 for HQC-3 on the laptop: `block_s3.py --selftest`, 8 checks passed, 0 failed. `block_s3.py HQC-3`: 2667
  dependent and 330708 independent triples, 76 s; S3 SHA-256 204d3bc0461aaaf4..., table SHA-256 e58c41a613eb5cc2....
  `bracket_stage2.py`: control PASS (the stage 2 path with the frozen second-order table gives the record's U, the same
  numerator and denominator); log2 U_stage2 = -192.245268, U_stage2 < 2^-192: True. `stage2-HQC-3.json`,
  `logs/stage2-L1-selftest.txt`, `logs/stage2-L2-block-HQC-3.txt`, `logs/stage2-L3-HQC-3.txt`.
- Stage 2 check for HQC-3 on a second machine (AMD EPYC 9V45, 1810 s; `block_s3.py --selftest`, then
  `stage2_check.py HQC-3 upper-HQC-3.json stage2-HQC-3.json`): self-test 8 of 8; record equals recomputation (block
  table, P_G_lo, U, U_stage2): True; gate as integers: True; STAGE 2 CHECKED, exit 0. P9 log2 U_stage2 = -192.245268,
  in range (-191.8, -192.4 to -191.3); U_stage2 < 2^-192: True. Order P_G_lo <= U_stage2 <= U as integers: True.
  `logs/runner/stage2-HQC-3/`.

So for HQC-3, in Model 2 and with the decoder of Section 3.5, the probability of the event that Equation (9) counts
is below 2^-192 for every message, by at least 0.24 bits.

Three predictions missed, all for HQC-3: P1 (the rank and size of the family), P2 (the mean low 7 bits of the best
message, by 0.76) and P5 (P_G_lo, by 0.055 bits). Every other prediction held. P8 for HQC-3 held as judged at step
11, on the second-order U; stage 2 then decided HQC-3 from above, an outcome to which P8 gave at most 15 percent.

## Review of the results

Claude Mythos 5.2 reviewed these results at 23:44 UTC on 3 December 2026, before the runner check of step 11 for
HQC-5 had ended (01:17 UTC on 4 December). That review was a second reading by the designer, not an
independent review. Its verdict: the results stand, with seven items to close. All seven are closed.

1. The HQC-3 rank. `search-HQC-3.json` records rank 160: the bit-4 rows are new for symbols 0 to 47 and dependent for
   symbols 48 to 55, and the search skips dependent rows, as the design says. The review traced the rank to the six
   conjugate zeros of the HQC-3 code, which force GF(2) relations among the rows. P1 has no range, so its miss is
   explained here and is not a failure of the results. `forced_bit4.py`, written by Claude (Anthropic), repeats the
   search's linear system up to the bit-4 rows and records for each row whether it is new: rank 160, new for symbols
   0 to 47. On the family, bit 4 is forced to 0 on symbols 48, 49, 50, 51, 52 and 54 (the row contradicts the system)
   and to 1 on symbols 53 and 55 (the row follows from it). On the 64 recorded top messages of `search-HQC-3.json`,
   bits 6 and 5 are set on all 56 symbols and the eight bit-4 values are as forced. `logs/forced_bit4.HQC-3.log`.
2. Coverage of the family. The search walks c0 + span(D) in Gray-code order, over every g from 1 to 2^|D| - 1, so the
   family of 2^32 messages of HQC-3 (2^26 for HQC-1 and HQC-5) was enumerated in full.
3. The freeze. `bracket_check.py`, `bracket_lib.py` and `bracket_upper.py` have the same SHA-256 at the freeze and in
   every run (see "Where the runs were made"). `stage2_check.py` was written with the stage 2 programs before any stage
   2 run, and frozen before the laptop's stage 2 run; the stage 2 check job printed the SHA-256 of the files it used
   (`logs/runner/stage2-HQC-3/header-stage2.txt`), equal to those of the shipped files.
4. A separate count of S3 at full size. `s3_recount.py`, written by Claude Mythos 5.2 without seeing `block_s3.py`,
   ran on the laptop (`s3_recount.py ../verify_hqc_lb.py`): self-tests and full-size checks, 72 of 72 passed, 115 s.
   Its digest of N3 over j = 160 to 319 is 204d3bc0461aaaf4a4914f25634f826deaf3409a3f78a26f5e149f3576875c32, identical
   to the S3 digest in `stage2-HQC-3.json`. `logs/s3_recount.HQC-3.log`, `s3_recount.HQC-3.table`.
5. The lower certificates on the second machine. Step 11 runs the unchanged verifier in full on each certificate:
   HQC-1 and HQC-5 accepted; HQC-3 rejected on "L > 2^claim (exact integers)" only.
6. The encoders. On 4 December 2026, on a GitHub-hosted runner, the functions reed_solomon_encode and code_encode of
   the HQC team's reference implementation at release v5.1.0 (`src/ref`, the team's flags, GCC 13.3) returned, for
   each of the three messages of step 6, the Reed-Solomon codeword of its certificate and, block for block, the inner
   codewords of our model; also for the two messages of version 0.21.1, the all-zero message, every message with a
   single bit set and 64 pseudorandom messages per set (195, 258 and 323 cases). The expected outputs were fixed by
   SHA-256 before the team's code was run. Its predictions, cases, harness, logs and judgement
   (`item6-logs/RESULT.txt`) are in `../team-code-runs/d1/item6/`.
7. Small points. (a) `symbols()` evaluates at powers of 0x03 because that is the specification's primitive element
   (HQC v5.1, Section 2.1, field polynomial X^8 + X^4 + X^3 + X + 1, and Table 1; the team's `src/ref/gf.h` sets
   gf_alpha = 0x03). The review had taken it to be 2; nothing changes. (b) The cache key of `_E8` already holds every
   field that `eq8` reads; no change. (c) Stop rule 7 was kept: Claude Mythos 5.2 spent 57 minutes on the base bracket
   (design, programs, tuning), 18 minutes on stage 2 and 24 minutes on the review and the recount. The runs and checks
   of steps 1 to 11 and of stage 2, made by Claude, fell between the design (19:02 UTC on 3 December 2026) and the end
   of the last step 11 job (01:17 UTC on 4 December), shared with other work. Items 1 and 6 were closed later on
   4 December.
