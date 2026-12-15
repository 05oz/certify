# D1 predictions, version 1 (fields filled and the review's edits applied, 2026-12-03)

Written before any run of the HQC team's compiled code by this harness.
Commit this file, record its SHA-256 in the sweep log, then run.
A later change is a new version with a logged reason. Results are reported
against the version hashed before their run.
[D] = derived by hand by Claude, not run. [M] = from memory, replace by a source read.

## 0. Fields to fill before hashing (model and public text only)

F1  https://gitlab.com/pqc-hqc/hqc ; tag v5.1.0 (tag object bd3ed177e883aa04ba2db6b029599d662f88ca6f) is commit
    06567ccbad10580d78dd7863b15d23f41076d57f ("Release v5.1.0", L. Bidoux, 2026-10-26). main is at the same
    commit. Source: git ls-remote, 2026-12-03 about 08:05 UTC (gitlab/ls-remote-*.txt).
F2  Merge request 20 (https://gitlab.com/pqc-hqc/hqc/-/merge_requests/20), "Fix defects in RM find_peaks",
    L. Bidoux: head 85777a6933af6884a89e9dae318de55997d59784 (2026-11-09), from refs/merge-requests/20/head;
    the same head as the API copy made 2026-12-03 04:07 UTC, which gives state "opened", target branch
    next-release, source branch 56-fix-defects-in-rm-find_peaks, updated 2026-11-09 16:44 UTC; not
    re-verified (API 429 from about 07:45 UTC on). Not in main as of 08:05 UTC: 85777a6 is an ancestor of its
    source branch only, not of main, next-release or any other branch head of the clone. The state is read
    live again before any comment is drafted. It changes six files:
    src/common/ct_opaque.h (new), src/ref/reed_solomon.c, src/x86_64/avx256/hqc-1/, hqc-3/ and hqc-5/
    reed_solomon.c, src/x86_64/avx256/reed_muller.c. The reference reed_muller.c is unchanged. In the AVX2
    find_peaks it sets width = 1 << (6 + MULTIPLICITY / 2), reads the sign lanes through
    _mm256_storeu_si256 into uint16_t lanes[16] instead of a uint16_t pointer to the __m256i, and passes
    message_mask through CT_OPAQUE (gitlab/mr20-diff.patch, SHA-256
    89559947882ebcac47037255f015266edf249583c90818bf9e2c02998d880609).
F3  SHA-256 of every file at F1 (133) and at F2 (134), from git archive of each commit:
    gitlab/SHA256-by-commit.json (SHA-256 4ea0266bc836fd04ae8b3d16db9c57754b578f4f88adfba329fc2e1649be8a27).
    Key files (first 16 hex at F1 / at F2): src/ref/reed_muller.c 944cd1fcea047b1d / same;
    src/x86_64/avx256/reed_muller.c 15332a0ac37adfea / 955983fdc69201bc; src/common/reed_muller.h
    05a4f24eee801f55 / same; src/ref/data_structures.h 6e1deef25f3954ff / same;
    src/x86_64/common/data_structures.h e85a3e9a20ee016f / same; src/common/code.c c207b7708c2e7b89 / same;
    src/ref/reed_solomon.c 3f3acc8c1df4f45e / 468092aecacefce5; src/common/ct_opaque.h absent / 0af2d6f81560803d.
    The harness's compile list per configuration is fixed when it is written; every file in it must match
    this JSON (C2).
F4  CONFIRMED, from parameters.h at F1, identical values in src/ref and src/x86_64/common: HQC-1 n1 46, k 16,
    t1 (PARAM_T) 15, n2 384 (multiplicity 3); HQC-3 56, 24, 16, n2 640 (5); HQC-5 90, 32, 29, n2 640 (5).
    Verbatim, src/ref/hqc-1/parameters.h line 44 "#define PARAM_T 15", line 46 "#define
    PARAM_GF_POLY 0x11B", line 47 "#define PARAM_GF_MUL_ORDER 255" (PARAM_T is 16 and 29 in hqc-3 and hqc-5).
    The primitive element is not x: src/ref/gf.h line 15, "static const uint16_t gf_alpha = 0x03;", of order
    255 under 0x11B, so the roots alpha^1 .. alpha^(2 t1) of the generator are distinct.
    MULTIPLICITY = CEIL_DIVIDE(PARAM_N2, 128) (reed_muller.c line 18, both trees).
F5  Note at tag v0.21.1, hqc-dfr-paper/note.md (blob 63309c42b131be3ff51a687c6b4e8bf5982e03b7, SHA-256
    d6547fbe8a3d9c6505470c241361da8b9eb5f96a64459c9f1faa22e6c919893a). Parameter sets: HQC-1 and HQC-5
    (HQC-3 is not in part (b)). Messages, section 4 lines 177-178: HQC-1 f570f07678ee76f77df3f66c7afd76f8;
    HQC-5 79fffc707273f77878f7787476f6f0fdf4fc7577fae16a6367e76b78fee47ee3 (equal to message_hex of the two
    certificates). E: in each block of B the pattern e of weight d/2, "the last d/2 positions, in block order,
    of the support of the codeword of 0x7F" (tie_rule_check.py at the tag, lines 259-263, SHA-256
    c40ae12c4bccd8b9332b8678138a2d91d10275598726bad5b37cb92ababde52a; note section 3 lines 125-126 and 164-169), no error elsewhere. B: the note says
    "t1 + 1 of the n1 inner blocks"; the repository's check F takes the last t1 + 1: HQC-1 blocks 30 to 45,
    HQC-5 blocks 60 to 89. Every symbol's low 7 bits are at least 108 (HQC-1) and 97 (HQC-5). B is the repository's
    instance, not the note's definition; under the certificate's layout every block of B is a message
    position (HQC-1 blocks 30 to 45 are message[0..15]; HQC-5 blocks 60 to 89 are message[2..31]). The note's
    [Ref] (line 461) is release v5.1.0's src/ref/reed_muller.c with SHA-256
    944cd1fcea047b1d0da32a02d63e15969d7546511925862ceec58c417a46bd24, the F3 hash at F1.
F6  HQC v5.1 (2026/11/09), PDF SHA-256
    45be0bc16b6a44836a5f6d9f7bafbaf39e368d0bceac6aa1fea64d1320471b2f. Page 34: "If the peak is not unique, the
    decoded_byte corresponding to the smallest position is returned." Page 37, dRM.Decode.FindPeaks, lines
    4 to 8: "for ( i <- 0 ; i < n3 ; i ++ ) do ... if ( current_magnitude > peak_magnitude ) then
    peak_magnitude <- current_magnitude ; decoded_byte <- i"; lines 11 and 12: "if ( hadamard_coeffs
    [decoded_byte] > 0 ) then decoded_byte <- decoded_byte OR 0x80". Strict comparison, ascending index:
    the assumption holds.
F7  pq-verify AUDITS.md (copy of 2026-12-03, lines 1229-1255; disclosed to the team 9 October 2026, HQC
    issue 46, acknowledged 13 October): find_peaks "binary-searches for the largest |transform value| from a
    width of 1 << (5 + MULTIPLICITY / 2)", which is 64 and 128 for multiplicities 3 and 5; "With two above the
    width the decoder returns the lower index of the two, not the larger value." Observed: 6 of 414 blocks
    (HQC-1), 4 of 448 and 4 of 540 (HQC-3, HQC-5). Builds at -O3, the submitters' default; commits f46e542
    (v5.0.0) and 71090d4 (next, 2026-08-05); compiler for these rows not named in this passage. No list of
    weights is given. Observed at f46e542 and 71090d4, not at F1; the defective line is present at F1 (a
    minus line of mr20-diff.patch; section 11, line 8).
    F7-31: pq-verify does not state 31 weights per pair. By hand [D]: in T only a and b can lie above the
    width when W < w < d - W (W = 64, d = 192; W = 128, d = 320), and the lower index wins, so the output is
    wrong at exactly the 31 weights on the far side of d/2 (65..95 or 97..127 at m = 3; 129..159 or 161..191
    at m = 5). No third value exceeds the width in T [D]: a complete copy inside F contributes 0 to any other
    index and the partial copy at most 32, so |transform| <= 32 < W. The search of find_peaks at F1 (quoted in
    section 11) ends at L = min(max - 1, W) and returns the lowest index with |t| > L; the emulation of
    section 10 gives 31 weights per ordered pair, 2,015,744 per multiplicity.
F8  pq-verify AUDITS.md lines 1256-1266: "GCC 13.3 at -O2 then sets the sign bit of every block it
    decodes, so every block whose answer has it clear comes back wrong: half of the 256 codewords, 0x00 as
    0x80." The top bit is stuck at 1. "At -O3, the submitters' CMake default, at -O2 -fno-strict-aliasing,
    and with clang 18 it works." Cause: uint16_t *ptr = (uint16_t *)&tmp on an __m256i.
    Observed at f46e542 and 71090d4, not at F1; the line is present at F1 (section 11, line 71).
F9  CMakeLists.txt at F1, lines 28-92: C standard 99, C extensions off; HQC_C_FLAGS -Wall -Werror -Wextra
    -Wmissing-prototypes -Wpedantic -Wredundant-decls; on x86_64 with GCC also -funroll-all-loops -mavx
    -mavx2 -mbmi -mpclmul (with Clang -funroll-loops in place of -funroll-all-loops); -O3 unless the build
    type is Debug (-O0); sanitizer builds -O1 -g. So R-team = -std=c99 -O3 and the warnings; V-team and
    P-team add -funroll-all-loops -mavx -mavx2 -mbmi -mpclmul.
F10 One shared decoder source per tree (src/ref/reed_muller.c, src/x86_64/avx256/reed_muller.c). It uses
    MULTIPLICITY, PARAM_N2, VEC_N1_SIZE_BYTES, VEC_N1_SIZE_64 and VEC_N1N2_SIZE_64. HQC-3 and HQC-5 share
    n2 = 640 (multiplicity 5) and differ only in n1 (56, 90), which sets the number of blocks and buffer
    sizes, not the decoding of one block. Sources identical; the compiled objects may still differ, so both
    are built and both are run (section 4).
F11 None found in AUDITS.md (copy of 2026-12-03): pq-verify's recorded HQC rows are at f46e542 and 71090d4
    (lines 1222-1226). It tested its
    own patch ("Starting the search at 1 << (6 + MULTIPLICITY / 2) fixes it (no differences on the same
    vectors)"), not the file at F2. The merge request's pipelines and discussion were not read (API 429).

## 1. Definitions

m = multiplicity: 3 (HQC-1), 5 (HQC-3, HQC-5). d = 64 m (192, 320). Word length 2d.
C(x), x a byte: the duplicated codeword of x, built by the model from the
specification's generator matrix. Assumed layout [M]: m consecutive copies of
128 bits; low 7 bits of x are the linear part, the top bit is the constant.
Positions: q = 128 copy + p, with p = 0..127 in the specification's block order (the order in which
dRM.Decode.ExpandAndSum reads a copy). In bytes, position 128c + 8j + k is bit 7 - k of byte 16c + j of the
block. The v5.1.0 C encoder writes exactly these bytes (src/ref/reed_muller.c lines 59-76: 0x55555555 for
message bit 0, 0x33333333, 0x0f0f0f0f, 0xff00ff00, 0xffff0000 for bits 1 to 4, words u32[1], u32[3], u32[2]
for bits 5 and 6, BIT0MASK(message >> 7) for the top bit), so the layout of one copy is CONFIRMED by
reading, for the reference tree on a little-endian host; the copy loop and the AVX2 encoder were not read.
C1 confirms them by running. Ranks in S(a, b) ascend in q.
Ordered pair (a, b): low 7 bits differ. 256 x 254 = 65024 pairs per multiplicity.
S(a, b): the d positions where C(a) and C(b) differ, ascending; 64 per copy.
Model decoder M(y): the byte x minimising the pair
(Hamming distance from y to C(x), x AND 0x7F), in that order. It shares no code
with the team's files. N(y) is the set of nearest codewords.
No family below contains a word at distance d from every codeword.

Families (y = C(a) XOR F):
A1  F = ranks 0 .. d/2 - 1 of S(a, b).
A2  F = ranks d/2 .. d - 1 of S(a, b).
A3  F = in every copy, within-copy ranks 0 .. 31.
A4  F = in every copy, within-copy ranks 0 .. 30 and 32.
T   F = ranks 0 .. w - 1 of S(a, b), for every w from 0 to d.
    Cases: 65024 x 193 = 12,549,632 (m = 3); 65024 x 321 = 20,872,704 (m = 5).
K   y = C(a), 256 cases.
Larger-distance ties are not run.

Configurations:
R-O3, R-team         reference tree of F1.
V-O3, V-O2, V-team   AVX2 tree of F1.
P-O3, P-O2, P-team   AVX2 tree of F2, every file from 85777a6.
Flags: -team is the full F9 line for the tree. -O3 is -std=c99 -O3, plus -mavx -mavx2 -mbmi -mpclmul on V
and P. -O2 is the -team line with -O2 for -O3 and no -fno-strict-aliasing (F8 does not give pq-verify's
other flags).

## 2. Checks on the model alone (before hashing)

2.1 Tie sizes [D]: A1, A2, A4 give |N(y)| = 2 in all 65024 cases, N = {a, b}.
    A3 gives |N(y)| = 4 in all 65024 cases,
    N = {a, b, a XOR 0x80 XOR 2^t, b XOR 2^t}, with t = 6, except t = 5
    when (a XOR b) AND 0x7F = 0x40.
    Reason: a tie at d/2 is two-way unless F is the same 32 positions in every
    copy and those positions form a 5-dimensional flat; then it is four-way.
2.2 Model outputs [D], per multiplicity:
    A1, A2, A4: M(y) = a in 32512 cases, b in 32512, anything else in 0.
    A3: M(y) = a in 16256, b in 16256, each of the other two in 16256.
2.3 Fill the table of section 5.
If the model disagrees with 2.1 or 2.2, resolve it before hashing and log which
was wrong.

## 3. Controls

C0  The runner reports AVX2. If not, section 7 is void, not failed.
C1  For each tree and commit used (reference F1, AVX2 F1, AVX2 F2), the team's encoder output equals C(x)
    for all 256 bytes, per multiplicity. K is run with distinct bytes in the n1 blocks of one call, so the
    packing of the blocks is checked too.
C2  Every file the compiler reads for a team translation unit (the gcc -MD list, headers included) matches
    F3: the F1 column for R and V, the F2 column for P. The P list contains src/common/ct_opaque.h. No
    configuration mixes commits.
C3  gcc --version is logged. If it is not GCC 13.3.x, invoked as gcc-13, the V-O2
    prediction is void, not failed.
C4  Harness sensitivity. A model with the tie order reversed must mismatch
    R-O3 on all 65024 cases of A1. A model that orders by full byte value must
    mismatch on exactly 16256 cases of A1 [D].
C5  Positive control: V-O3 and V-team show the known width defect in T (section 7).
C6  Each configuration is run twice; the two logs have the same hash.

## 4. Scope

(b) covers exactly the parameter sets named in F5.
(a) and (c) run on the HQC-1 build and on both the HQC-3 and HQC-5 builds. Each prediction holds per
build. The two m = 5 builds are two rows; they count as one confirmation only if their logs agree case by
case.

## 5. Predictions, part (b): section 3 of the note on the reference code

For each parameter set in F5 and each of: the message of the note for that
set, the all-zero message.
5.1 The team's encoder and the model (the repository's Reed-Solomon codeword: the certificate's,
    recomputed by tie_rule_check.py; then the model's inner code) give the same n1 blocks.
5.2 Table, filled by the model before hashing: block index in B, block byte c_i,
    N(y_i), M(y_i), wrong or not.
5.3 Note message: M(y_i) differs from c_i in every block of B. Wrong blocks:
    exactly t1 + 1, exactly the blocks of B. All other blocks correct.
5.3a Model and R: with e in any single block i, i = 0..n1 - 1, the block is decoded wrongly for the note
    message. This covers every choice of B. [Model: 46 of 46 (HQC-1), 90 of 90 (HQC-5), section 10.]
5.4 All-zero message, same E, same B: 0 wrong blocks.
5.5 reed_muller_decode at R-O3 and R-team returns M(y_i) in every block.
5.6 code_decode, all-zero message: returns the message.
5.7 code_decode, note message [D]: the output differs from the message, given 5.1, 5.5 and that
    reed_solomon_decode changes at most t1 symbols (read at F1: the error locator sigma has PARAM_T + 1
    coefficients, src/ref/reed_solomon.c line 191, and Berlekamp-Massey updates only coefficients 1 to
    PARAM_T, line 213, so sigma has at most t1 roots). Record the output. The result is specific to this B.

## 6. Predictions, part (a): ties on the reference decoder

R-O3 and R-team, per multiplicity, families A1 to A4 (260,096 cases):
6.1 Output equals M(y) in every case. Mismatches: 0.
6.2 Output counts as in 2.2.
This is exhaustive over ordered pairs for four patterns. It is a sample of
tied words.

## 7. Predictions, part (c)

7.1 R-O3, R-team on K and T: output equals M(y) in every case.
    In T, M(y) = a for w < d/2, b for w > d/2, and the A1 answer at w = d/2 [D].
7.2 V-O3 and V-team on T (known defect, credited to pq-verify, F7) [D, emulated in section 10]: mismatches
    at exactly the weights with W < w < d - W, w != d/2, where the codeword with the smaller low 7 bits is the
    farther of a and b (65..95 or 97..127 at m = 3; 129..159 or 161..191 at m = 5). The output there is that
    farther codeword. 31 weights per ordered pair, 2,015,744 per multiplicity, 0 elsewhere. Void if 7.2a
    fails.
7.2a V-O3 and V-team on K: 0 of 256 wrong (F8). If this fails, the aliasing defect is active at -O3 under
    this compiler; 7.2 and C5 are void and outputs are recorded.
7.3 V-O2 on K under the GCC of F8 (known defect): 128 of 256 wrong if F8 says
    the top bit is stuck, 256 of 256 if F8 says it is inverted. State here
    which, before hashing: stuck at 1 (F8): every output is x OR 0x80, so 128 of 256
    wrong, per build. A different result is "not reproduced under these flags at F1".
7.4 V-O3 and V-team [D, emulated in section 10]: A1, A2, A3: 0 mismatches. A4: 32,512 per multiplicity;
    indices a XOR 2^t and b XOR 2^t have |transform| 30 m (90, 150) > W and the lowest of four indices wins.
    V-O2 on A1 to A4 and T: NOT PREDICTED.
7.5 P-O3, P-O2, P-team on K, A1 to A4 and T: output equals M(y) in every
    case. Mismatches: 0. A mismatch here would be new. [D, emulated in section 10: 0 everywhere.] P is
    pinned to 85777a6. If merge request 20 is merged, closed or gets a new head before the run, P still runs
    at 85777a6 and the new main or head is logged. A run at any other commit needs version 2.

## 8. Stop rules

S1  Six hours of work in total. Cut order: (a), then (c), never (b).
S2  C2 fails: stop.
S3  C1 fails: the layout was misread. All predictions are void. Fix the model,
    hash version 2, log it. One time only.
S4  5.3 or 5.4 fails in the model, before hashing: stop. This concerns the
    queued paper. Tell the lead that hour.
S4a 5.1 fails: stop (b). The note's Reed-Solomon symbols are not the team's. Nothing public. Tell the
    lead that hour. 5.6 fails while 5.1 and 5.5 hold: treat as a harness error, fix under a logged reason,
    edit no prediction.
S5  5.5 fails: stop all families. Nothing public. To the lab the same day.
S6  6.1 or 7.1 fails: stop. Check the model against F6 first. Nothing public.
S7  C4 or C5 fails: report no agreement of any configuration with the model.
S8  7.5 fails: rerun once. Record y, expected and observed. Nothing public.
    Draft a private message to the team for the lead's yes.
S9  No prediction is edited after a run. Void and failed are reported apart.

## 9. What may be written afterwards

If 5.1 to 5.5 hold: "on the reference implementation v5.1.0 (commit F1)", for
the parameter sets of F5 only, with the count t1 + 1 of wrong inner blocks.
No statement about decryption or decapsulation: D1 calls the encoder, reed_muller_decode and code_decode
on constructed words only. 5.7 is reported as the output of code_decode for this B. Results of (b) go to
the lead first; the submitted text is not changed without the lead and the editor.
V results: as reproductions, credited to pq-verify and Ahmadieh.
P results: a comment for merge request 20 that names commit 85777a6, the compiler and flags, and says
that only reed_muller_decode was exercised, not the changes to reed_solomon.c. Drafted for the lead's yes;
not posted if the request is no longer open.

## 10. Model run before hashing (model only; no code of the HQC team was compiled or run)

Script d1-2026-12-03/scripts/model_checks.py (SHA-256 4df77456a4b08e177f7de96718c8f83a46c96d94a75544d29ebd2b3de9214bdb),
results model/model-results.json (SHA-256 3b85a38f5981e31705ab90b04480e7724cd2652adf20bfa4c5661d904b675a92),
CPython 3.15.2, 2026-12-03. Every [D] of sections 2, C4 and 7.1 agrees:

- m=3 encoder equals the repository's port of RM.Encode, all 256 bytes: true
- m=3 A1 tie sizes |N| over 254 differences: {"2": 254}
- m=3 A1 outputs over 65024 ordered pairs: {"a": 32512, "b": 32512}
- m=3 C4 on A1: reversed tie order mismatches / full-byte order mismatches: [65024, 16256]
- m=3 A1 ported pseudocode decoder agrees with M (sampled a = 0, 37, ..., 222 for every difference): 1778
- m=3 A2 tie sizes |N| over 254 differences: {"2": 254}
- m=3 A2 outputs over 65024 ordered pairs: {"a": 32512, "b": 32512}
- m=3 A2 ported pseudocode decoder agrees with M (sampled a = 0, 37, ..., 222 for every difference): 1778
- m=3 A3 tie sizes |N| over 254 differences: {"4": 254}
- m=3 A3 outputs over 65024 ordered pairs: {"a": 16256, "b": 16256, "a^0x80^2^t": 16256, "other": 16256}
- m=3 A3 N = {a, b, a^0x80^2^t, b^2^t}, t = 6 except 5 when (a^b)&0x7F = 0x40: "254 of 254 differences"
- m=3 A3 ported pseudocode decoder agrees with M (sampled a = 0, 37, ..., 222 for every difference): 1778
- m=3 A4 tie sizes |N| over 254 differences: {"2": 254}
- m=3 A4 outputs over 65024 ordered pairs: {"a": 32512, "b": 32512}
- m=3 A4 ported pseudocode decoder agrees with M (sampled a = 0, 37, ..., 222 for every difference): 1778
- m=3 T: N(y) = {a} for w < d/2, {b} for w > d/2, {a, b} at w = d/2; differences x weights that fail: 0
- m=5 encoder equals the repository's port of RM.Encode, all 256 bytes: true
- m=5 A1 tie sizes |N| over 254 differences: {"2": 254}
- m=5 A1 outputs over 65024 ordered pairs: {"a": 32512, "b": 32512}
- m=5 C4 on A1: reversed tie order mismatches / full-byte order mismatches: [65024, 16256]
- m=5 A1 ported pseudocode decoder agrees with M (sampled a = 0, 37, ..., 222 for every difference): 1778
- m=5 A2 tie sizes |N| over 254 differences: {"2": 254}
- m=5 A2 outputs over 65024 ordered pairs: {"a": 32512, "b": 32512}
- m=5 A2 ported pseudocode decoder agrees with M (sampled a = 0, 37, ..., 222 for every difference): 1778
- m=5 A3 tie sizes |N| over 254 differences: {"4": 254}
- m=5 A3 outputs over 65024 ordered pairs: {"a": 16256, "b": 16256, "a^0x80^2^t": 16256, "other": 16256}
- m=5 A3 N = {a, b, a^0x80^2^t, b^2^t}, t = 6 except 5 when (a^b)&0x7F = 0x40: "254 of 254 differences"
- m=5 A3 ported pseudocode decoder agrees with M (sampled a = 0, 37, ..., 222 for every difference): 1778
- m=5 A4 tie sizes |N| over 254 differences: {"2": 254}
- m=5 A4 outputs over 65024 ordered pairs: {"a": 32512, "b": 32512}
- m=5 A4 ported pseudocode decoder agrees with M (sampled a = 0, 37, ..., 222 for every difference): 1778
- m=5 T: N(y) = {a} for w < d/2, {b} for w > d/2, {a, b} at w = d/2; differences x weights that fail: 0

### 5.2 table, HQC-1 (B = blocks 30 to 45; min low 7 bits 108; 5.3 holds: True, 16 wrong; 5.4: 0 wrong; ported decoder agrees 16 of 16)

| block | c_i | low 7 | N(y_i) | M(y_i) | wrong |
|---|---|---|---|---|---|
| 30 | f5 | 117 | 8a, f5 | 8a | yes |
| 31 | 70 | 112 | 0f, 70 | 0f | yes |
| 32 | f0 | 112 | 8f, f0 | 8f | yes |
| 33 | 76 | 118 | 09, 76 | 09 | yes |
| 34 | 78 | 120 | 07, 78 | 07 | yes |
| 35 | ee | 110 | 91, ee | 91 | yes |
| 36 | 76 | 118 | 09, 76 | 09 | yes |
| 37 | f7 | 119 | 88, f7 | 88 | yes |
| 38 | 7d | 125 | 02, 7d | 02 | yes |
| 39 | f3 | 115 | 8c, f3 | 8c | yes |
| 40 | f6 | 118 | 89, f6 | 89 | yes |
| 41 | 6c | 108 | 13, 6c | 13 | yes |
| 42 | 7a | 122 | 05, 7a | 05 | yes |
| 43 | fd | 125 | 82, fd | 82 | yes |
| 44 | 76 | 118 | 09, 76 | 09 | yes |
| 45 | f8 | 120 | 87, f8 | 87 | yes |

### 5.2 table, HQC-5 (B = blocks 60 to 89; min low 7 bits 97; 5.3 holds: True, 30 wrong; 5.4: 0 wrong; ported decoder agrees 30 of 30)

| block | c_i | low 7 | N(y_i) | M(y_i) | wrong |
|---|---|---|---|---|---|
| 60 | fc | 124 | 83, fc | 83 | yes |
| 61 | 70 | 112 | 0f, 70 | 0f | yes |
| 62 | 72 | 114 | 0d, 72 | 0d | yes |
| 63 | 73 | 115 | 0c, 73 | 0c | yes |
| 64 | f7 | 119 | 88, f7 | 88 | yes |
| 65 | 78 | 120 | 07, 78 | 07 | yes |
| 66 | 78 | 120 | 07, 78 | 07 | yes |
| 67 | f7 | 119 | 88, f7 | 88 | yes |
| 68 | 78 | 120 | 07, 78 | 07 | yes |
| 69 | 74 | 116 | 0b, 74 | 0b | yes |
| 70 | 76 | 118 | 09, 76 | 09 | yes |
| 71 | f6 | 118 | 89, f6 | 89 | yes |
| 72 | f0 | 112 | 8f, f0 | 8f | yes |
| 73 | fd | 125 | 82, fd | 82 | yes |
| 74 | f4 | 116 | 8b, f4 | 8b | yes |
| 75 | fc | 124 | 83, fc | 83 | yes |
| 76 | 75 | 117 | 0a, 75 | 0a | yes |
| 77 | 77 | 119 | 08, 77 | 08 | yes |
| 78 | fa | 122 | 85, fa | 85 | yes |
| 79 | e1 | 97 | 9e, e1 | 9e | yes |
| 80 | 6a | 106 | 15, 6a | 15 | yes |
| 81 | 63 | 99 | 1c, 63 | 1c | yes |
| 82 | 67 | 103 | 18, 67 | 18 | yes |
| 83 | e7 | 103 | 98, e7 | 98 | yes |
| 84 | 6b | 107 | 14, 6b | 14 | yes |
| 85 | 78 | 120 | 07, 78 | 07 | yes |
| 86 | fe | 126 | 81, fe | 81 | yes |
| 87 | e4 | 100 | 9b, e4 | 9b | yes |
| 88 | 7e | 126 | 01, 7e | 01 | yes |
| 89 | e3 | 99 | 9c, e3 | 9c | yes |

S4 is not triggered: 5.3 and 5.4 hold in the model for both messages.

### 10b. Assertions, 5.3a and the emulated AVX2 find_peaks (review edits 9 and 12)

Script scripts/emulate_and_assert.py (SHA-256 a8b7f71f1b9ba601b724dad471a408aba1c46076e579a07202b2582930cf46eb),
results model/emulation-results.json (SHA-256 85495139face78e0bfed1886d468267401bb6bb737010185b2f731946da10855).
Assertions passed: the SHA-256 of the imported tie_rule_check.py and of both certificates equal the tag's;
CW[x] XOR CW[z] = CW[x XOR z] for all bytes; E is the last d/2 positions of the support of CW[0x7F]; the
shortcut used for the counts equals the literal emulation on sampled words of every family. D_W: t[i] =
dist(y, C(i)) - d, L = min(max|t| - 1, W), output the lowest i with |t[i]| > L, top bit set when t[i] > 0.

- m=3 V (W = 64) mismatches of D_W against M: {"K": 0, "A1": 0, "A2": 0, "A3": 0, "A4": 32512, "T": 2015744}
- m=3 P (W = 128) mismatches of D_W against M: {"K": 0, "A1": 0, "A2": 0, "A3": 0, "A4": 0, "T": 0}
- m=5 V (W = 128) mismatches of D_W against M: {"K": 0, "A1": 0, "A2": 0, "A3": 0, "A4": 32512, "T": 2015744}
- m=5 P (W = 256) mismatches of D_W against M: {"K": 0, "A1": 0, "A2": 0, "A3": 0, "A4": 0, "T": 0}
- HQC-1 5.3a: e in one block, every block i = 0..n1-1, note message: blocks decoded wrongly: "46 of 46"
- HQC-5 5.3a: e in one block, every block i = 0..n1-1, note message: blocks decoded wrongly: "90 of 90"

## 11. find_peaks at F1, src/x86_64/avx256/reed_muller.c lines 160 to 232 (verbatim; line n here is line 159 + n)

```c
    for (size_t i = 1; i < 8; i++) {
        max_abs_rows = _mm256_max_epi16(max_abs_rows, abs_rows[i]);
    }

    // do binary search for the highest value that is lower than the maximum
    int32_t lower = 1;
    // this gives 64, 128 or 256 for MULTIPLICITY = 2, 4, 6
    int32_t width = 1 << (5 + MULTIPLICITY / 2);

    while (width > 1) {
        width >>= 1;
        // compare with lower + width; put result in bitmap
        // make vector from value of new bound
        bound = _mm256_broadcastw_epi16(_mm_cvtsi32_si128(lower + width));
        bitmap = _mm256_cmpgt_epi16(max_abs_rows, bound);
        // step up if there are any matches
        int32_t step_mask = _mm256_testz_si256(bitmap, bitmap) - 1;
        lower += step_mask & width;
    }
    // now lower+width contains the maximum value of the vector
    // construct vector filled with bound-1
    bound = _mm256_broadcastw_epi16(_mm_cvtsi32_si128(lower + width - 1));

    // find in which of the 8 groups a maximum occurs to compute bits 4, 5, 6 of message
    size_t message = 0x70;
    for (int32_t i = 7; i >= 0; i--) {
        bitmap = _mm256_cmpgt_epi16(abs_rows[i], bound);
        int message_mask = (-(int16_t)(_mm256_testz_si256(bitmap, bitmap) == 0)) >> 15;
        message ^= message_mask & (message ^ (unsigned)i << 4);
    }
    // build 'active_row' = abs_rows[index], using constant-time row selection.
    int8_t index = message >> 4;
    __m256i res;
    __m256i tmp = (__m256i){0ULL, 0ULL, 0ULL, 0ULL};

    for (int8_t i = 0; i < 8; i++) {
        int8_t abs_value = (int8_t)(index - i);
        int8_t mask1 = abs_value >> 7;
        abs_value ^= mask1;
        abs_value -= mask1;
        int8_t mask2 = ((uint8_t)-abs_value >> 7);
        int64_t mask3 = (-1ULL) + mask2;
        __m256i vect_mask = (__m256i){mask3, mask3, mask3, mask3};
        res = _mm256_and_si256(abs_rows[i], vect_mask);
        tmp = _mm256_or_si256(tmp, res);
    }

    active_row = tmp;

    // get the column number of the vector element
    peak_mask.mm = _mm256_cmpgt_epi16(active_row, bound);
    for (size_t i = 0; i < 16; ++i) {
        peak_mask.u16[i] &= 1 << i;
    }

    for (int32_t i = 0; i < 3; i++) {
        peak_mask.mm = _mm256_hadd_epi16(peak_mask.mm, peak_mask.mm);
    }
    // add low 4 bits of message
    message |= _bit_scan_forward(peak_mask.u16[0] + peak_mask.u16[8]);

    // set bit 7 if sign of biggest value is positive
    tmp = (__m256i){0ULL, 0ULL, 0ULL, 0ULL};
    for (uint32_t i = 0; i < 8; i++) {
        int64_t message_mask = (-(int64_t)(i == message / 16)) >> 63;
        __m256i vect_mask = (__m256i){message_mask, message_mask, message_mask, message_mask};
        tmp = _mm256_or_si256(tmp, _mm256_and_si256(vect_mask, transform->mm[i]));
    }
    uint16_t result = 0;
    for (uint32_t i = 0; i < 16; i++) {
        uint16_t *ptr = (uint16_t *)&tmp;
        int32_t message_mask = (-(int32_t)(i == message % 16)) >> (sizeof(int32_t) * 8 - 1);
        result |= message_mask & ptr[i];
```
