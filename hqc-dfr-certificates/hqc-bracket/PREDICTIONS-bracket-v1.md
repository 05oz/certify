# HQC worst-message bracket: predictions, version 1

Written 2026-12-03 before any bracket code exists and before any run. Commit this file, record its SHA-256 in
SWEEP-LOG.md, then build. A later change is version 2 with a logged reason; results are reported against this version.
Design: Claude Mythos 5.2, run 47180631238 (defense-lab/jobs/2026-12-03-hqc-bracket-design). Section 4 below is its text,
with the one step it asked for before hashing done:

- Mean low 7 bits of the released profiles, read from the certificates (and, for HQC-3, from the RS codeword of the
  7.3 message 7bf7fd7878fefaf87ff27270fef0f0f86c69e360eff3ebf7, built with the generator of roots alpha^1..alpha^32, which
  reproduces the printed HQC-1 and HQC-5 generators; syndromes zero): HQC-1 118.9565, HQC-3 119.8393, HQC-5 117.3778
  (Mythos assumed 117.5, 114 and 114).
- P4 recomputed with its formula, shift = (t1 + 1) log2((A + mean_new)/(A + mean_old)), A = 100 at multiplicity 3 and
  127 at multiplicity 5, mean_new the P2 central value; the range runs from the released value (the search keeps the
  released message, so L_best >= L_released) to the released value plus 1.25 times the shift at the top of P2's range.
  P2, P3 and P5 to P9 are unchanged (they do not depend on the released profiles).

## 4. Predictions file version 1

**Before hashing:** read the mean low 7 bits of the released profiles from the certificates. Then recompute the central values with shift = (t1+1) log2((A + mean_new)/(A + mean_old)), with A = 100 at multiplicity 3 and 127 at multiplicity 5, plus or minus 25%. I assumed old means of 117.5, 114 and 114 and have not seen the profiles.

The upper-side values are scaled from the width, 2.35 bits, of the 11-10 float bracket in 7.3. I assume its upper end was a union bound; I have not seen that program.

| # | Quantity (log2 where a probability) | HQC-1 | HQC-3 | HQC-5 |
|---|---|---|---|---|
| P1 | Rank, family size | 102, 2^26 | 168, 2^24 | 230, 2^26 |
| P2 | Mean low 7 bits of the best message | 120.0 (119.2 to 120.6) | 122.9 (122.3 to 123.4) | 120.1 (119.4 to 120.7) |
| P3 | Control: released message through the new driver | L_num identical; -126.3862 | 7.3 message: -193.57 +/- 0.02 | L_num identical; -255.5487 |
| P4 | L, best message | -126.28 (-126.39 to -126.17) | -193.27 (-193.57 to -193.13) | -255.07 (-255.55 to -254.82) |
| P5 | P_G_lo | -125.4 (-125.8 to -125.0) | -192.3 (-192.8 to -191.8) | -253.3 (-253.9 to -252.6) |
| P6 | U | -123.2 (-124.3 to -122.1) | -189.9 (-190.8 to -189.3) | -249.2 (-251.3 to -246.5) |
| P7 | Enclosure: same a = 127 Dawson-Sankoff table, complement value minus direct value | 0 to 0.01 bits | same | same |
| P8 | Against Table 8 | above, as released | not decided (85%) | above, as released |
| P9 | Stage 2 only: third-order U | not run | -191.8 (-192.4 to -191.3) | not run |

Also recorded:
- Order: L_best <= P_G_lo <= U, as integers.
- Whether the exact toy counts are monotone in a. This is unpredicted and nothing depends on it.

**Stop rules.**
1. P3 fails for HQC-1 or HQC-5: stop. The driver is wrong.
2. P7 is negative, or U < L for any set: stop. Nothing is written.
3. Any need to edit input 04: stop. v0.21.1 comes first.
4. A value misses its range by more than the range width: no text until a review session has explained it.
5. L for HQC-3 above 2^-192: no text until a replay on a second Python version and a private notice to the HQC team.
6. The slack target is not met after three widenings: that set's upper side is reported as not computed.
7. Cap: 16 AI hours (estimate) for the base bracket and 5 for stage 2.

**Void, not fail:** runner timeout; a missing 11-10 program (P3 for HQC-3 then compares to two decimals only).

**Frozen:** `bracket_check.py` is frozen by commit before the first run.

**Stage 2.** It runs only if P_G_lo < 2^-192 < U for HQC-3.
- The bound: for any integer i >= 1, Pr[G] <= S1 - (2(2i-1) S2 - 6 S3) / (i(i+1)).
- Proof: the excess over 1 is (nu-1)(nu-i)(nu-i-1) / (i(i+1)) >= 0.
- S3 is exact from two triple types: 2667 dependent triples (four cells) and 330708 independent triples (eight cells of size h/2).
- It needs new counting code with enumeration tests.
