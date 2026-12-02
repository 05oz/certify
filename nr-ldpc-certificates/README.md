# Minimum distances of 5G NR LDPC codes (base graph 1, set index 1): certificates and checkers

This directory holds the checkable files behind the note `nr-ldpc-paper/note.md`. The note checks
entries of arXiv:2607.04716v1 (V. R. Danilko, I. Yu. Mogilnykh, Ya. A. Tikhomolov, "Minimum distances
of LDPC codes in 5G standard", 6 July 2026) for the codes with 4, 5 and 6 layers. The method of that
paper, its tables and its notation are its authors'; we use their notation throughout.

All values are exact integers. Nothing here is floating point or sampled. There are three kinds of evidence:

- **explicit word**: a codeword given by its exponents. A script checks it from the code's definition in well under a second.
- **exhaustive search**: a complete enumeration of all codewords up to a weight. It is a finite search that a
  reader can repeat with the programs here. It is not a machine-checked proof object. Each such value was
  obtained by at least two programs that share no code.
- **proof**: a short argument written out in the note (section 3). `check_facts.py` checks the finite facts it uses.

## 1. Results and where each is checked

Notation as in the paper: q is the circulant size; blocks are numbered from 1; C(E[j],q) is the code of rows
1..j and columns 1..22+j of the table; C'(E[j],q) is C(E[j],q) with blocks 1 and 2 (the leftmost 2q bits)
deleted. The [9984, 8448] code of the paper's abstract is C'(E[6],384).

| # | quantity | paper v1 | here | upper bound | lower bound |
|---|---|---|---|---|---|
| 1 | d(C'(E[4],48)) | 6 | 5 | word W48 | no word of weight <= 4: search (fast) and `check_pairs.py` |
| 2 | d(C'(E[4],96)) | 6 | 6 | word W96 | no word of weight <= 5: search (fast) |
| 3 | d(C(E[4],192)) | 8 | 10 | word W192 | no word of weight <= 9: search (fast, 4 to 16 s) |
| 4 | d(C'(E[4],192)) | 7 to 8 | 9 | word W192p | no word of weight <= 8: search (recorded, 279 s) and lift from 96 |
| 5 | d(C(E[4],384)) | 8 to 14 | 11 | word W384 | no word of weight <= 10: search (`--more`, 21 to 56 s) |
| 6 | d(C'(E[4],384)) | 7 to 14 | 10 | word W384p | no word of weight <= 9: search (recorded, 2684 s) and lift from 192 |
| 7 | d(C'(E[6],384)), the [9984, 8448] code | 8 to 14 | 10 to 13 | word W13 | proof from row 6 (inequality (7) of the paper) |
| 8 | d(C(E[6],384)) | 8 to 14 | 13 | word W13 | no word of weight <= 12: search (recorded, 82 s) |
| 9 | d(C(E[5],384)) | 8 to 14 | 11 | word W384L5 | proof from row 5 |
| 10 | d(C'(E[5],384)) | 7 to 14 | 10 to 11 | word W384L5 | proof from row 6 |

| # | entry of the paper | paper v1 | here | checked by |
|---|---|---|---|---|
| 11 | Table 2, row q = 3 | printed for C(E[4],3) | it is the spectrum of C(E[6],3) | `check_spectra.py` (no search) |
| 12 | Table 2, row q = 6 | printed for C(E[4],6) | it is the spectrum of C(E[6],6) | `check_spectra.py` (no search) |
| 13 | block supports of the 240 words of weight 5 of C'(E[4],24) | 4 | 10 | list `punct4_q24_w5`; complete by search (fast) |
| 14 | lightest word inside blocks {5,8,9,15,18,25,26} | 8 at q = 192 | 8 at q = 48; 14 at q = 96 and 192 | words S48, S96, S192; search inside the blocks (fast) |
| 15 | 7-subsets of blocks with a word of weight <= 7 at q = 48 | 276 | 271 | list `core4_q48_w7`; complete by search (fast); its five block supports have sizes 5, 6, 6, 6, 7 and no 7-subset holds two of them, so the count is C(21,2) + 3 C(20,1) + 1 = 271 |

Rows 1, 3 and 4 contradict printed values. In row 2 the value stands and only its printed derivation is
affected. In rows 5 to 10 the printed bounds are valid and are narrowed. For 5 to 8 layers the paper's
Table 4 gives its bounds by ditto marks; section 4 of the note says how rows 8 to 10 read them. The note
gives the page of each printed value, the count of codewords of minimum weight, and what is not claimed.

Controls that agree with the paper and are checked here: every number of codewords in Table 3; Table 2, rows q = 12 and
q = 24 with the four block supports printed there; d(C(E[4],48)) = d(C(E[4],96)) = 6.

## 2. The table

The codes are defined by rows 0 to 5 and columns 0 to 27 of Table 5.3.2-2 (LDPC base graph 1) of 3GPP TS
38.212, set index 1 (87 entries). The table is the standard's text and is **not stored here**. Build the small
text file that the checkers read from any one of three sources:

    python3 bg1tab.py write etsi   <text of the ETSI PDF of TS 138 212, made with "pdftotext -layout">  bg1_ls1_rows0-5.txt
    python3 bg1tab.py write sionna <5G_bg1.csv of the Sionna library>                                    bg1_ls1_rows0-5.txt
    python3 bg1tab.py write srsran <base_graph.c of srsRAN 4G>                                           bg1_ls1_rows0-5.txt

Each prints the SHA-256 of the file it wrote. It must be

    188e5c37425d31eb88bf6bec71d3207a8ed43a662ccac96df0fc14b41239bdd2

and every checker refuses any other file. We obtained this hash from five sources: the ETSI texts of V15.2.0
(2018-07), V17.3.0 (2022-09, the version the paper cites) and V19.4.0 (2026-07), the Sionna file and the
srsRAN file. `python3 bg1tab.py compare <etsi text> <csv> <base_graph.c>` compares all 316 entries of all
eight set indices of three sources.

The standard writes each block as an identity matrix shifted to the right. The paper writes checks as
polynomials. The two give the same codes with every exponent t replaced by -t inside each block; distances
and counts do not depend on it. Words are given here in the paper's form, and `check_words.py` tests each
word in both forms.

## 3. Run it

Python 3.10 or later, standard library only. Not with `python -O` (the entry point refuses).

    sh check_all.sh bg1_ls1_rows0-5.txt              under a minute (14 to 42 s measured)
    sh check_all.sh bg1_ls1_rows0-5.txt --more       one to four minutes (62 to 228 s measured)

On Windows, or anywhere without a POSIX shell: `python check_all.py bg1_ls1_rows0-5.txt [--more]`. The shell
file only starts `check_all.py`. The last line must begin with `RESULT: ALL 19 STEPS PASSED (fast set)`, or
with `RESULT: ALL 28 STEPS PASSED` under `--more`; the exit status is 0 only then.

The steps can also be run one by one:

    python3 check_facts.py   bg1_ls1_rows0-5.txt       table facts T1 to T3, ranks, folding identities    under 1 s
    python3 check_words.py   bg1_ls1_rows0-5.txt       the 12 explicit words                               under 1 s
    python3 check_words.py   bg1_ls1_rows0-5.txt --show W13     one word, row by row, for a check by hand
    python3 check_lists.py   bg1_ls1_rows0-5.txt       11 lists: membership, distinct orbits, counts       under 1 s
    python3 check_pairs.py   bg1_ls1_rows0-5.txt       no word of weight <= 4 in C'(E[4],q), q = 24, 48, 96   1 to 3 s
    python3 check_spectra.py bg1_ls1_rows0-5.txt       rows 11, 12 and Table 3 without a search            4 to 13 s
    python3 check_logs.py                              the recorded logs are complete and as stated        under 1 s
    python3 lowweight_search.py bg1_ls1_rows0-5.txt punct4 48 5      row 1: exactly 5, 96 words            under 1 s
    python3 lowweight_search.py bg1_ls1_rows0-5.txt core4 192 10     row 3: exactly 10, 384 words          4 to 16 s
    python3 restricted_search.py bg1_ls1_rows0-5.txt 192 14 5,8,9,15,18,25,26     row 14                   2 s
    python3 lift_check.py bg1_ls1_rows0-5.txt certs/program-a-lists/words_punct4_Z192_w9.txt 192 9         under 1 s
    python3 ../nr-ldpc-scripts/tamper_demo.py bg1_ls1_rows0-5.txt    41 controls: each altered copy must be
                                                                     rejected, each unchanged copy accepted   1 s

Each script prints the claim it checks and ends with a RESULT line; it exits with status 0 only on success.

## 4. What a pass means, check by check

- `check_words.py`: each word of `certs/words.json` satisfies every check of its code, has the stated weight,
  the stated number of bits in blocks 1 and 2 and the stated weight on the transmitted blocks; solving blocks
  1 and 2 back from the transmitted part gives the same word. Every upper bound of section 1 is one of these words.
- `check_lists.py`: each orbit representative of `certs/lists.json` is a codeword; the orbits are distinct; the
  number of codewords of each weight is the sum of the orbit sizes; the block supports and the number of orbits
  with a bit in blocks 1 and 2 are as stated. **It does not show that a list is complete.**
- `lowweight_search.py` (program A): lists all codewords up to a weight. Its docstring gives the argument that
  nothing is missed: every nonzero codeword has a cyclic shift with a bit at exponent 0 of its lowest block,
  the search branches over a set of bits that any completion must meet, and a branch is closed only when no
  completion within the weight bound can exist. An empty list is therefore a lower bound on the minimum
  distance. For the punctured code it works on two derived checks and verifies by exact ranks, at every run,
  that their kernel is C'(E[4],q). `restricted_search.py` runs the same search inside a set of blocks.
- `lift_check.py`: from the complete list at size q it lists every codeword of the same weight bound at size
  2q (section 3 of the note: a word at 2q either folds to a nonzero word at q of no larger weight, or is a
  doubled word). It tests membership from the definition, not from the derived checks of program A.
- `check_pairs.py`: for the punctured 4-layer code, one pass over all pairs of transmitted bits shows that no
  word of weight 4 or less exists (q = 24, 48, 96). No tree search and no pruning rule is involved.
- `check_spectra.py`: the numbers of codewords of weight up to 8 (q = 3) and up to 6 (q = 6, 12) by the
  MacWilliams identity from all words of the dual code (every code except C(E[6],6), whose dual has 2^36
  words), and, for the four unpunctured codes at q = 3 and 6 up to weight 6, by a direct count of the sets
  of columns with zero sum. No tree search is involved.
- `check_facts.py`: the facts used by the two arguments of the note: the entry pattern of the table (T1 to T3),
  that blocks 1 and 2 are determined by the other blocks (exact ranks, every lifting size), and the two
  identities behind the folding argument, for every bit.
- `check_logs.py`: see section 5.

## 5. The searches that the entry point does not repeat

These runs take from a minute to an hour. Two rows of the first table are kept for their logs although the
entry point repeats them: C(E[4],192) to weight 10 (fast set) and C(E[4],384) to weight 11 (`--more`). Their
logs are stored under `logs/` and listed, with the numbers they must show, in `certs/recorded_runs.json`. `check_logs.py` confirms that each log is complete, names the
`lowweight_search.py` of this directory by its SHA-256 and the pinned table, covers every anchor block once,
and reports the stated numbers of codewords and of search nodes. **A log is a record of a run, not a proof.**
To repeat a run, use the command in the table; the numbers of codewords must come out the same.

Program A, run on 2026-11-11 on an Apple M4 laptop (10 cores, 16 GB) that was loaded by other jobs, every job
under `nice -n 15`, CPython 3.15.2. CPU seconds are the program's own.

| run | command after `python3 lowweight_search.py bg1_ls1_rows0-5.txt` | result | nodes | CPU s |
|---|---|---|---|---|
| C'(E[4],96), weight <= 8 | `punct4 96 8` | 96, 96, 768 words of weight 6, 7, 8 | 36,804,315 | 275 |
| C'(E[4],192), weight <= 8 | `punct4 192 8` | none | 18,708,464 | 279 |
| the same, standard's convention | `punct4 192 8 --conv std` | none | 18,396,005 | 259 |
| C'(E[4],192), weight <= 9 | `punct4 192 9`, in three parts: `--anchors 3:4`, `5:7`, `8:26` | 192 words of weight 9, none lighter | 210,807,920 | 3056 |
| C'(E[4],384), weight <= 9 | `punct4 384 9`, in the same three parts | none | 124,377,428 | 2684 |
| C(E[4],192), weight <= 10 | `core4 192 10` | 384 words of weight 10, none lighter | 1,239,977 | 12 |
| C(E[4],384), weight <= 11 | `core4 384 11` | 768 words of weight 11, none lighter | 4,255,945 | 56 |
| C(E[6],384), weight <= 12 | `core6 384 12` | none | 6,733,942 | 82 |
| C(E[6],384), weight <= 13 | `core6 384 13` | 384 words of weight 13, none lighter | 28,103,052 | 279 |
| C'(E[4],24), weight <= 7 (control) | `punct4 24 7` | 240, 4084, 57336 words of weight 5, 6, 7 | 15,107,573 | 103 |
| C'(E[4],48), weight <= 8 (control) | `punct4 48 8` | 96, 288, 2544, 27456 words of weight 5 to 8 | 116,350,876 | 632 |

The option `--anchors a:b` runs the anchor blocks a to b only, so that a long run can be split; the parts
together must cover blocks 3 to 26 for the punctured code. `--out file` writes the list of words found.

## 6. The second program

`../nr-ldpc-scripts/qcdfs.c` is a second program for the same enumerations, in C, written separately from
program A. It is not needed for any check above. Its header states its search rule and its counting rule.
It reads a matrix file, which the two small scripts beside it write from the table:

    cd ../nr-ldpc-scripts
    cc -O2 -o qcdfs qcdfs.c
    python3 mk_tri.py <table> 4 26 core4.tri          (also 5 27 core5.tri and 6 28 core6.tri)
    python3 mk_punct_tri.py <table> punct4.tri 3 6 12 24 48 96 192 384
    ./qcdfs core6.tri 384 13 -d -1                    (or: sh run_qcdfs.sh core6_Z384_w13.log core6.tri 384 13)

`mk_punct_tri.py` derives the two checks of the punctured code by elimination and confirms by exact ranks, for
every lifting size, that their kernel is C'(E[4],q). The option `-d -1` selects the paper's convention. The last
lines of the output, `COUNT w n`, give the number n of codewords of each weight w. The shell file and the
compiler are needed only for this program. It needs a C compiler with the type `unsigned __int128` (GCC or
Clang; MSVC does not have it), and `run_qcdfs.sh` calls `/usr/bin/time`, which some Linux systems install
separately; on Windows use WSL.

Its runs of 2026-11-17 (same laptop, loaded by other jobs, every job under `nice -n 15`) are stored under
`logs/second-program/` and listed in `certs/recorded_runs.json`: rows 1 to 6, 8, 9 and 11 to 15 of section 1,
the controls at q = 12, 24, 48 and 96, and the deeper control spectra of the punctured code that program A lists
in section 5. Wherever program A counted the same code, the two agree on every number of codewords. Examples:
C(E[6],384) to weight 13: 51,123,935 nodes, 30 CPU s, 384 words of weight 13 and none lighter; C(E[4],384) to
weight 11: 7,325,203 nodes, 4 CPU s, 768 words; C'(E[4],96) to weight 8: 386,772,980 nodes, 597 CPU s, 96, 96 and
768 words of weight 6, 7 and 8, the numbers of the list that `lift_check.py` lifts to q = 192.

The two longest runs were split into four parts with the option `-s k/4:3`: part k takes the nodes at depth 3
whose rank, counted in the order of the search within each anchor block, is k modulo 4, and only part 0 records
words of weight below 3. The search above depth 3 is the same in every part, so the parts are disjoint and
together complete. `check_logs.py` adds up the TALLY lines of the parts:

| run | command after `./qcdfs` (k = 0, 1, 2, 3) | result | nodes | CPU s |
|---|---|---|---|---|
| C'(E[4],192), weight <= 9 (row 4) | `punct4.tri 192 9 -d -1 -s k/4:3` | 192 words of weight 9, none lighter | 2,313,423,934 | 6721 |
| C'(E[4],384), weight <= 9 (row 6) | `punct4.tri 384 9 -d -1 -s k/4:3` | none | 1,178,884,335 | 3893 |
| C'(E[4],48), weight <= 7 (control of the split) | `punct4.tri 48 7 -d -1 -s k/4:3` | 96, 288, 2544 words of weight 5, 6, 7, the unsplit numbers | 63,361,529 | 87 |

## 7. Files

    README.md                 this file
    check_all.sh, check_all.py     the entry point
    nrcode.py                 the definition of the codes, used by the checkers
    check_facts.py, check_words.py, check_lists.py, check_pairs.py, check_spectra.py, check_logs.py
    lowweight_search.py       program A, the exhaustive search
    restricted_search.py      program A inside a set of blocks
    lift_check.py             from the list at size q to the list at size 2q
    bg1tab.py                 builds the table file from a copy of the standard or a transcription
    certs/words.json          12 explicit words
    certs/lists.json          11 lists of orbit representatives, with counts and block supports
    certs/recorded_runs.json  the recorded long runs and the numbers their logs must show
    certs/program-a-lists/    two lists as program A wrote them; input of lift_check.py
    logs/program-a/           logs of program A (2026-11-11)
    logs/second-program/      logs of qcdfs.c (2026-11-17)
    ../nr-ldpc-scripts/tamper_demo.py     the tamper battery (41 controls)
    ../nr-ldpc-scripts/qcdfs.c, mk_tri.py, mk_punct_tri.py, run_qcdfs.sh     the second program

## 8. What is trusted, and limits

- The table file with the pinned hash is the standard's table (section 2 says how we compared sources).
- The two short arguments of the note (section 3) and CPython.
- For the lower bounds by search: the argument in the docstring of `lowweight_search.py` that the search is
  complete, and its implementation. The safeguards are: the second program, which found the same numbers; the
  lift checks, which reach rows 4 and 6 from the lists one size below by another test of membership; controls
  against counts that need no search (`check_spectra.py`, `check_pairs.py`, and the program's own `--dp` count
  over all syndromes at q = 3 and 6); and every number of codewords in the paper's Table 3.
- The checkers written for this release (`nrcode.py` and the `check_*.py` files) share no routine with
  `lowweight_search.py` or `qcdfs.c`; they share the pinned hash constant and a few lines of boilerplate.
- No proof object (for example an LRAT proof) exists for the empty searches. They are replayable finite searches.
- Platforms: developed and run on macOS (Apple silicon), CPython 3.15.2. The checkers use only the standard
  library and no call that depends on the operating system. They have not yet been run on a second machine.
  Under Python 3.9 the entry point stops with a message; `lowweight_search.py` and `check_spectra.py` need 3.10.
