# PROVENANCE: minimum distances of 5G NR LDPC codes (base graph 1, set index 1)

This file is the dated record behind the note's credit paragraph. Dates of other people's work
are public timestamps that they control. Dates of our own work are internal build-log times. The
external timestamp of everything stated in the note begins only at the public release of this
directory.

## Timeline

| Date (2026) | Event | Who | Evidence |
|---|---|---|---|
| Jul 6 | "Minimum distances of LDPC codes in 5G standard": the determinant construction through the 4-layer code, the reduction method, Tables 1 to 4, and the range 8 to 14 for the [9984, 8448] code. | V. R. Danilko, I. Yu. Mogilnykh, Ya. A. Tikhomolov | arXiv:2607.04716v1, submitted 2026-07-06 06:40:50 UTC |
| Nov 10 | **Our computation (unreleased).** Rows 1 to 5 and 11 to 14 of the note, with the explicit words of rows 1, 3, 4 and 5. | this program | internal build logs; the searches of rows 1 to 5 were repeated on Nov 11 with the program in this repository (`nr-ldpc-certificates/logs/program-a/`) |
| Nov 10, 19:26 UTC | **Private notice.** Email to the paper's submitting author with rows 1 to 5 and 11 to 14, the explicit words of rows 1 and 3, the reading of where the value at q = 48 comes from (section 5, item 1, of the note), the scope (4-layer codes only), an offer of the files, a request to pass the message to the co-authors, and the plan to post a note in about two weeks, or later on request. | the author of the note | the sent text is kept by the author; SHA-256 of its body: 7ffd485771f32ddf2b82e5e8e558391d19b6d07da4012b9b13bae31531de6763 |
| Nov 11 | **Our computation (unreleased).** Rows 6 and 7: d(C'(E[4],384)) = 10 by two programs, the word of weight 13, and the range 10 to 13 for the [9984, 8448] code. Row 8 by one program. | this program | `nr-ldpc-certificates/logs/program-a/` |
| Nov 17 | **Our computation (unreleased).** Every search behind a row of the note repeated by the second program of this directory, among them row 8, which had rested on one program; rows 9, 10 and 15; the checkers of this directory. Recency check: the arXiv record of the paper shows version 1 only, with no comment and no journal reference (arXiv API, 10:46 UTC); no citing record at Semantic Scholar or OpenAlex (09:14 to 09:28 UTC); the repository named as reference [10] of the paper is not public (GitHub API: the account has no public repository, 10:46 UTC). | this program | `SWEEP-RECORD-NR-LDPC-2026-11-17.md` |
| Nov 25, 09:00 UTC | **Second private message.** Email to the same author, in the same thread: a question whether the first message had arrived, a word of weight 13 of the [9984, 8448] code, the value d(C'(E[4],384)) = 10 and the range 10 to 13 that follows from it (rows 6 and 7 of the note), an offer of the scripts and of help with a revised version of the paper, and the plan to post the note on or after 1 December, or later on request. | the author of the note | the sent text is kept by the author; SHA-256 of its body: c83c42527e1af7a823db136f4feb609450c950f9d66fce9772f1bd355ecfcb0d |
| Dec 2 | **Release-day check.** No reply to either message (mailbox read at 02:58 UTC). The arXiv record of the paper shows version 1 only, with no comment and no journal reference (abstract page, 02:57 UTC; the arXiv API answered HTTP 403). OpenAlex: cited 0 times; Semantic Scholar did not answer (HTTP 429, two requests). The repository named as reference [10] of the paper is not public (GitHub API: the account has no public repository). The arXiv listings of the three authors show no later paper on these codes. Cho, Yoon, Chang and Ko (ETRI Journal 45(1), 2023), which the sweep record lists as read at the abstract only, was read on Dec 1 from the publisher's page (text and tables; the reference list was not read): among 5G NR codes it treats base graph 2 at lifting sizes 32 and 64 and base graph 1 at lifting size 176, and it states no value of the note. | the author of the note | mailbox of the author of the note; arxiv.org/abs/2607.04716; OpenAlex and GitHub APIs; the publisher's page of the ETRI Journal paper |

## Consequences for credit

- The methods, the tables and the notation are those of Danilko, Mogilnykh and Tikhomolov. The lower
  bound 10 for the [9984, 8448] code is their inequality (7) applied to our value for the punctured
  4-layer code.
- Rows 1 to 5 and 11 to 14 were given to the paper's submitting author in private on 10 November
  2026, before this note. Rows 6 to 10 and 15 were not in that message, nor were the remarks of the
  note on the statement of part 3 of Theorems 2 and 3 of the paper (section 3) and on its Section 2.4
  (section 5).
- The note makes no statement on whether its values appear elsewhere. They were not found in the
  sources read, as of 2026-11-17; the sweep record lists what was searched, what was read in full,
  and the adjacent works that were not read.
- If the authors revise their paper, the revision is the reference for the corrected tables. This
  directory then remains the replayable record of the checks.
