# D1, run 47076965092 (2026-12-03 09:32 to 09:34 UTC): results against the predictions file version 1

RESULTS.md: 340 rows, 337 PASS, 3 FAIL, 0 VOID; no stop rule triggered. The three FAIL rows are the configuration
V-O2 (the -team line with -O2), which did not build for any parameter set: GCC 13.3 at -O2 with the team's warning
flags stops on src/x86_64/avx256/reed_muller.c line 232, column 37, "'tmp' is used uninitialized
[-Werror=uninitialized]", the line that reads the __m256i through a uint16_t pointer (section 11 of the predictions,
line 73 of the extract). 7.3 was not tested: the V-O2 line of version 1 does not compile. It is reported as void, apart from the three build failures. This void cause was not written in version 1. P-O2 (merge request 20) builds and passes.
An extra configuration outside version 1, V-O2nw (the same line without -Werror), is recorded in a second run.

## Log (2026-12-03, after the review of run 47078364155)

- The evaluator changed twice after run 1 was seen. Commit 2fa835a judged run 1. Commit 57aa64d added the extra
  configuration V-O2nw before run 2. The reporting fix of Mythos run 47078364155 then gave build failures their own
  rows, 7.3 three VOID rows, and recorded rows their own label (RECORDED). No prediction changed and the team's code was
  not rerun: the stored logs of both runs were judged again. RESULTS-v2.md: run 1, 343 rows (337 PASS, 3 FAIL, 3 VOID);
  run 2, 381 rows (357 PASS, 3 FAIL, 3 VOID, 18 RECORDED); no stop rule. The first RESULTS.md files are kept.
- Checks of the review: the decoded bytes of the blocks of B equal the hashed M(y_i) column of 5.2 for HQC-1 and HQC-5
  (1.4); all nine P dependency lists contain src/common/ct_opaque.h (1.6); slist holds storage bit indices in ascending q
  (1.9).
- The team's sources were compiled and linked on the lead's Mac at 09:30:58 to 09:30:59 UTC with Apple clang 17.0.0 (the
  AVX2 tree cross-compiled for x86_64), after the hash commit 3b76982 at 09:16:24 UTC, and were not run. Their code first
  ran on the GitHub runner at 09:32 UTC.
- The Actions logs of both runs are in d1/actions-logs/ (SHA-256 4e32011d... and cbe55a44...). The repository is private.
- Tracker read at about 09:52 UTC: merge request 20 open, head 85777a6, 0 notes, closes #56; #46 names Nicholas Clifford
  Maino as the reporter (d1/tracker-2026-12-03/).
