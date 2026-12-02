# FIXLOG: minimum distances of 5G NR LDPC codes (base graph 1, set index 1)

Decision log of this part. It lists every decision that corrected a claim, from the first
computation on 2026-11-10 to the staging of the release candidate on 2026-11-17. Each entry ends with
its propagation grep: the superseded wording was searched in every text file of the part
(`nr-ldpc-paper/`, `nr-ldpc-certificates/`, `nr-ldpc-scripts/`, the sweep record) other than this log,
and in the patches to the shared files; the number of matching lines is recorded. Entries of
2026-11-10 and 2026-11-11 are taken from the internal build records of those days.

No certified value changed in any entry. The corrections concern wording, labels, scope and the
status of evidence.

## 2026-11-10: before the private message to the paper's author

**F-1. The first word at q = 48 was written with wrong block labels.** The word of weight 6 behind
d(C'(E[4],48)) <= 5 was first recorded with blocks "counted from 0" and labels 1, 3, 3, 5, 10, 25, in
the offsets of the standard's matrix form. Read that way it is not a codeword (17 unsatisfied
checks). The labels were the paper's labels, which count from 1. Decision: every word is stated in the
paper's notation (blocks from 1, exponents of x, check sum_j x^(E_ij) c_j = 0), and the checker tests
each word in that form and in the standard's matrix form.
Propagation grep (`3:27`, `3:31`, `5:47`, `2:27`, `4:47`, `counted from 0`): 1 line, in
`nr-ldpc-scripts/mk_tri.py`, where it says that rows and blocks of a matrix file are counted from 0
(accurate; not the word). Patches: 0.

**F-2. "One value does not" became false.** A draft of the message said that nearly everything in the
paper reproduces and one value does not. The same day two replications confirmed a second
difference, d(C(E[4],192)) = 10 against the printed 8. The sent message said "Most entries reproduce
exactly, including every number in Table 3. Some do not". The note lists what is reproduced.
Propagation grep (`Nearly everything`, `One value does not`): 0. Patches: 0.

**F-3. Block support of the second orbit at q = 48.** A draft gave it as {2, 5, 7, 8, 12, 17}. That is
the support of the weight-6 word of the unpunctured code; the punctured words lie on {5, 7, 8, 12, 17}.
Propagation grep (`{2, 5, 7, 8, 12, 17}` with or without spaces): 0. (The list `core4_q48_w7` holds the
support [2, 5, 7, 8, 12, 17] of the unpunctured word, which is right.) Patches: 0.

**F-4. "By the same search" for the punctured code.** The search for a punctured code runs on two
derived checks, not on the matrix of the unpunctured code. The sent message says so, and the README
states that the program confirms by exact ranks that the derived checks define C'(E[4],q).
Propagation grep (`By the same search`): 0. Patches: 0.

**F-5. Scope.** The gate added the sentence that only the 4-layer codes had been checked. Since
2026-11-11 the work also covers 5 and 6 layers at q = 384; the note states the scope under "Not claimed".
Propagation grep (`only checked the 4-layer`): 0. Patches: 0.

## 2026-11-11: follow-up draft and draft note

**F-6. Range for the [9984, 8448] code: 9 to 13 became 10 to 13.** The first draft had the lower bound
9, from d(C'(E[4],192)) = 9 by folding and projection. The bound 10 was adopted after the search at
q = 384 (no word of weight 9 or less in C'(E[4],384)) had been made by a second program that shares no
code with the first.
Propagation grep (`9 to 13`): 0. Patches: 0.

**F-7. A control that was not independent.** A column of the draft note was headed "earlier C programs
(2026-11-10)". Its counts came from an earlier run of the same second program. The draft was
relabelled. In this part the controls are the paper's Table 3, the checks that use no search
(`check_spectra.py`, `check_pairs.py`) and the second program in the repository.
Propagation grep (`earlier C programs`): 0. Patches: 0.

**F-8. "d = 10 (exhaustive search)".** The follow-up draft gave d(C'(E[4],384)) = 10 with the words
"exhaustive search" only. The upper bound is an explicit word; only the lower bound is a search. The
draft was changed, and Table 1 of the note names both for every row.
Propagation: Table 1 of the note has the columns "upper bound" and "lower bound" (checked by reading).

**F-9. Number of words of weight 6 at q = 48.** A reviewer's expected value 288 for C(E[4],48) was
wrong; C(E[4],48) has 144 words of weight 6 (three orbits). 288 is the number of words of weight 6 of
the punctured code. The note states 144 only through the list `core4_q48_w7`; the control log of the
punctured code states 288.
Propagation: `lists.json` gives 144 for `core4_q48_w7`; `recorded_runs.json` gives 288 for weight 6 of
C'(E[4],48) (both checked by `check_lists.py` and `check_logs.py`).

**F-10. d(C(E[6],384)) = 13 was a one-program value.** On 2026-11-11 it rested on program A alone and
was recorded as computed, not certified. On 2026-11-17 the second program repeated it: no word of
weight 12 or less (11,133,066 nodes), and exactly 384 words of weight 13 in one orbit, the orbit of
the word of row 7 (51,123,935 nodes). It is now stated as a value obtained by two programs.
Propagation grep (`one program only`, `program A only`, `not repeated by a second`): 0. Patches: 0.

## 2026-11-17: release candidate

**F-11. Version of the standard.** The draft note said that the paper cites V17.3.0 "which we did not
open". A copy of the ETSI text of V17.3.0 was at hand; it gives the same table hash as the other four
sources. The note and the README say so.
Propagation grep (`did not open`): 0. Patches: 0.

**F-12. Printed range for C'(E[5],384).** First written as 8 to 14. Table 4 gives the punctured codes
with 5 to 8 layers by ditto marks under the row of C'(E[4],384), whose lower bound is 7; the 8 of the
abstract is stated for the 6-layer code only. Row 10 now reads 7 to 14.
Propagation grep (`C'(E[5],384) | 8 to 14`): 0. Patches: 0.

**F-13. "Most entries of Tables 2 and 4 are reproduced."** Table 4 was checked for 4, 5 and 6 layers
only. Replaced by the list of what is reproduced.
Propagation grep (`most entries`): 0. Patches: 0.

**F-14. "The brackets for five and more layers are derived from them."** True for five to eight
layers; the paper's bounds for 24 layers and for all layers come from its Approach 1. Now "five to
eight layers".
Propagation grep (`five and more layers`): 0. Patches: 0.

**F-15. Which small codes have which check without a search.** First written as MacWilliams and a
direct count for q = 3, 6 and 12. In fact: MacWilliams for C(E[4],3), C(E[6],3), C(E[4],6) and for the
punctured code at q = 3, 6, 12; the direct count for the four unpunctured codes at q = 3 and 6;
C(E[6],6) has the direct count only. The note and the README say this.
Propagation grep (`For q = 3, 6 and 12 the numbers`): 0. Patches: 0.

**F-16. A time that no shipped log shows.** The README gave 10 CPU seconds for the second program's
run on C(E[6],384) to weight 13. That figure is from a run whose log is not shipped; the shipped log
shows 30 CPU seconds on the loaded machine. The README gives 30.
Propagation grep (`idle`): 0. Patches: 0.

**F-17. Growth of the search cost.** Question 8.1 said that the cost grew by a factor of "about 11 to
13" per weight. The 13 came from a program that is not shipped. Now: about 11 times, from the shipped
logs of program A at q = 192 (18,708,464 and 210,807,920 nodes; 279 and 3056 CPU seconds).
Propagation grep (`11 to 13`): 0. Patches: 0.

**F-18. "From q = 96 on."** Question 8.4 said that the block set S carries nothing lighter than 14
from q = 96 on. The shipped files cover q = 96 and 192. Now "at q = 96 and 192".
Propagation grep (`from q = 96 on`): 0. Patches: 0.

**F-19. Statements of the draft note that are not carried over.** (a) That the words of weight 11 are
not of the form of the paper's determinant construction, and that 14 is the lightest weight which
that construction gives: computed on 2026-11-10, no file here. The note says only that the upper end
14 is the paper's and that our words are lighter. (b) The partial searches on the 6-layer code to
weight 14, 15 and 16 over two anchor blocks, and the sentence on where a lighter word of the
[9984, 8448] code would have to come from: one program, not repeated. (c) A sentence on earlier SAT runs.
Propagation grep (`not of that form`, `determinant construction of Section`, `SAT runs`): 0. Patches: 0.

**F-20. The count 271.** The draft said it had been counted in two earlier sessions and was "not
replayed here". It is now the list `core4_q48_w7` (five orbits, five block supports), found by both
programs, and the arithmetic 210 + 20 + 20 + 20 + 1.
Propagation grep (`not replayed`): 0. Patches: 0.

**F-21. Which second program.** The draft note named a lifting program as its second program. This
part ships another second program, `qcdfs.c`, and its logs. The lifting program is not in the
repository; the README mentions its runs as a record that cannot be replayed from here.
Propagation grep (`tower`, `Program B`): 0. Patches: 0.

**F-22. References.** The draft planned to cite the literature on exhaustive searches and four other
works once they were read. None was read in full. The note cites only the paper, the standard and
two data sources, and says so; the sweep record lists the works that were not read.
Propagation grep (`Rosnes`, `Butler`, `Ytrehus`, `Asvadi`, `Smarandache`, `Vontobel`, `Cho`): 0 in the
note, the README and the scripts; 5 lines in the sweep record, in its list of works not read. Patches: 0.

**F-23. A proof that was cited and did not exist.** The header of `qcdfs.c` referred to a file
REPORT.md for the proof of its counting rule. That file was never written. The proof (five lines) is
now in the header. The change is a comment; the old and the new source compile to the same binary.
Propagation grep (`REPORT.md`): 0. Patches: 0.

**F-24. A reference to a file that is not shipped.** The docstring of `lift_check.py` pointed to
`chain_check.py`. It now points to section 3 of the note and to `check_facts.py`.
Propagation grep (`chain_check`): 0. Patches: 0.

**F-25. What was read of the standard.** The reference first said that the clause and both tables
were read in three editions. Clause 5.3.2 and Table 5.3.2-1 were read in V17.3.0; Table 5.3.2-2 was
read in all three.
Propagation grep (`Only the clause and the two tables were read`): 0. Patches: 0.

**F-26. Row 1 written out.** The four check lines of the word of row 1 list the same terms as the
message of 2026-11-10 in another order: here in the order of the columns, with the two terms of
block 3 in brackets. No term changed (`check_words.py --show W48`).

**F-27. Which end of the range is the paper's inequality.** Section 7 said that "the range 10 to 13 is
their inequality (7) applied to row 6" and named Algorithms 3 and 4 among the results that carry the
4-layer values to the transmitted codes. Inequality (7) gives the lower end only; the upper end is the
explicit word of row 7. The steps used here are inequality (7) (more layers) and Theorem 3 (larger
sizes); the algorithms are not used. The sentence now says so.
Propagation grep (`and the range 10 to 13 is their`, `Theorem 3 and Algorithms 3 and 4 of their paper`): 0.
Patches: 0.

**F-28. How Table 4 of the paper gives the bounds for 5 to 8 layers.** Row 8 of Table 1 said
"8 to 14 (Table 4, rows for 5 to 8 layers, by its ditto marks)", and the paragraph under Table 1 said
that the punctured codes take their lower bound from the entry 7. Table 4 was read again in the
text of the PDF of version 1 (page 18): its caption defines the mark as the same as above, and the
lower marks of both rows for 5 to 8 layers stand directly below the row of C'(E[4],384), whose lower
bound is 7. Read row by row, the unpunctured codes with 5 to 8 layers also get 7. Rows 8 to 10 now say
that they read the marks as the entries of the 4-layer code of the same kind, and the paragraph gives
the other reading. No value of ours changed; under every reading the printed bounds are valid and
are not attained.
Propagation grep (`by its ditto marks`, `below the entry 7`): 0. Patches: 0 (they print no bound of the
paper for rows 8 to 10).

**F-29. The size of the tamper battery.** The certificates README (sections 3 and 7), the layout block
of the README patch and the `.zenodo.json` patch said 37 controls. Since four controls on the split
logs of the second program were added on 2026-11-17, the battery has 41: three unchanged copies that
must be accepted, 37 altered copies that must be rejected, and one count over all table entries used
by the words. All three places now say 41.
Propagation grep (`37 controls`, `37 negative`, `37 of 37`): 0. Patches: 0.

**F-30. Which rows the second program covers.** Section 6 of the certificates README listed the second
program's runs as rows 1, 2, 3, 5, 8, 9 and 11 to 15, and said that rows 4 and 6 had been searched by
two further programs that are not in the repository. The second program's run for row 6 had been in
`logs/second-program/` and in `certs/recorded_runs.json` since that morning, and its run for row 4
finished the same day (192 words of weight 9, none lighter, 2,313,423,934 nodes). Section 6 now lists
rows 1 to 6, 8, 9 and 11 to 15, gives the two long runs and the control of their split, and keeps the
two further programs as a record.
Propagation grep (`rows 1, 2, 3, 5, 8, 9`): 0. Patches: 0.

**F-31. How long the recorded searches take.** The README patch, the `.zenodo.json` patch and the closing lines
of `check_all.py` called the runs that the entry point does not repeat searches of "minutes to an hour". The
second program's run for row 4 took 6721 CPU seconds in four parts, almost two hours of CPU time. All three now say
minutes to hours. Section 5 of the certificates README keeps "from a minute to an hour", because it lists the runs
of program A only, the longest of which took 3056 CPU seconds.
Propagation grep (`minutes to an hour`): 0. Patches: 0.

## 2026-11-17: pre-release check and referee

The staged candidate was checked by a reviewer who re-ran and re-counted every value of the note, and
refereed by another reviewer; neither wrote any of it. No value changed. The entries below are the changes
they asked for, and one more place found by the propagation grep of F-32.

**F-32. "Every entry of Table 3 is reproduced."** The note (four places), the certificates README (two),
`check_spectra.py` (its docstring and its printed claim) and the README and `.zenodo.json` patches said
that every entry of Table 3 of the paper is reproduced. Row 13 of the note corrects the second footnote
of that table, and no file checks its first footnote (13,485 block supports). What is reproduced is
every number of codewords in Table 3, and these places now say so; `check_spectra.py` adds that it
checks those numbers by MacWilliams only. The grep found one more place: section 6 of the note said that
the exact agreement with Table 3 speaks against another reading of the standard. It now says the exact
agreement with the numbers of codewords in Table 3.
Propagation grep (`every entry of` or `every printed entry` before Table 3, in any case; `exact agreement
with Table 3`): 0. Patches: 0.

**F-33. The remark on Section 2.4 of the paper.** Section 5 of the note answered the expectation of
Section 2.4 of the paper that small-weight codewords avoid the punctured positions when q is large, and
said that this is why the punctured distance is one less than the unpunctured one at q = 48, 192 and
384. The paper gives as its reason the large weight of the first two columns of the matrix, which
concerns the all-layer code C(E,q); the note does not check that code, and the paper cites its 4-layer
tables only as consistent with the expectation. The remark now states this scope, says that the
all-layer code is not checked, and gives only the facts on the 4-layer codes from the lists in the
repository.
Propagation grep (`which expects small-weight`, `This is why the punctured`): 0. Patches: 0.

**F-34. The answer named three differences only.** The answer in section 1 said that three printed
values are not reproduced, while Table 2 of the note lists five more entries of the paper that differ
(rows 11 to 15). It now says "Three printed distances are not" and adds that rows q = 3 and q = 6 of
Table 2 of the paper, the second footnote of its Table 3 and two statements of its Section 4.2 also
differ, as Table 2 of the note lists.
Propagation grep (`Three printed values are not`): 0. Patches: 0.

**F-35. Which small codes have which check, second pass.** F-15 corrected the note, but section 4 of
the certificates README and step 5 in the header of `check_all.py` still said that the small spectra
are checked by MacWilliams and by a direct count for every code. The direct count covers the four
unpunctured codes at q = 3 and 6, up to weight 6; MacWilliams covers every code except C(E[6],6),
whose dual has 2^36 words. Both places now say so.
Propagation grep (`and by a direct count of the sets of columns`, `Table 3 rows q = 3, 6, 12 by
MacWilliams and a direct count`): 0. Patches: 0.

**F-36. Two runs that the entry point does repeat.** Section 5 of the certificates README is titled
"The searches that the entry point does not repeat", but its table of program A's runs also lists
C(E[4],192) to weight 10 and C(E[4],384) to weight 11, which the entry point repeats (the fast set and
`--more`). A sentence now says that these two rows are kept for their logs.
Propagation: `check_all.py` does not list the run on C(E[4],192) among the runs it does not repeat, and
lists the run on C(E[4],384) there only when it runs without `--more` (checked by reading). Patches: 0
(they name no single run).

**F-37. A record that cannot be replayed.** The last paragraph of section 6 of the certificates README
said that two further C programs, which are not in the repository, one of them by a different method,
had found the same lists for rows 4 and 6. A reader cannot replay that statement, and it described a
program that does not ship. The paragraph is deleted. This supersedes the last clause of F-21 (the
README no longer mentions the runs of the lifting program) and of F-30 (the README no longer keeps the
two programs as a record); both entries stay as history.
Propagation grep (`further C programs`, `by linear algebra, without any pruning rule`, `cannot be
replayed from here`): 0. Patches: 0.

**F-38. Two headings that said more than the files do.** The headings of sections 3 and 6 of the note
said that the files prove the values and named what is certified. A lower bound by search is a
replayable finite search and not a proof object, as the note itself says. The headings are now "How the
files establish the values" and "What is checked, what is trusted, what is not claimed".
Propagation grep (`prove the values`, `What is certified`): 0. Patches: 0.

**F-39. Fact P for five and six layers.** The proof of Fact P said that the words of C(E[5],q) and
C(E[6],q) restrict to words of C(E[4],q) on blocks 1 to 26 by T2. That gives blocks 1 and 2 only;
blocks 27 and 28 then vanish by rows 5 and 6 and T3. The sentence now says so. Fact P itself is
unchanged.
Propagation grep (`by T2. So every`): 0. Patches: 0.

**F-40. What the second program needs.** Section 6 of the certificates README said that on Windows any
C compiler would do. `qcdfs.c` uses the type `unsigned __int128`, which MSVC does not have, and
`run_qcdfs.sh` calls `/usr/bin/time`, which some Linux systems install separately. The sentence now
says both and keeps WSL for Windows.
Propagation grep (`any C compiler`): 0. Patches: 0 (the platforms paragraph of the README patch says
only that the second program is C and is not needed for any check).

**F-41. What the private notice did not contain.** The part's `PROVENANCE.md` listed the rows of the
note that were not in the message of 10 November 2026. The note's remarks on the statement of part 3 of
Theorems 2 and 3 of the paper (section 3) and on its Section 2.4 (section 5) were not in it either. The
file now says so.
Propagation grep (`15 were not in that message` at the end of a sentence): 0. Patches: 0 (they
mention the private notice and, in `.zenodo.json` and the root `PROVENANCE.md`, that it gave the first
part of the results).

**F-42. Later reads in the sweep record.** The sweep record now adds the reads of the afternoon of
2026-11-17: the arXiv abstract page at about 17:05 UTC, the GitHub account named in the paper at 17:01
UTC, and the publisher's page of Cho et al. at about 17:04 UTC. It also names two pages on the paper
found by web search, which state no value of the note, and an open-access copy of Cho et al. hosted by
ETRI, which was not read. It no longer says that no other copy was sought.
Propagation grep (`no other copy was sought`): 0. Patches: 0.

**F-43. Set index 1 in the title.** The title asked for the minimum distances of the high-rate codes of
base graph 1, while the note checks set index 1 only, as its question says. The title now names set
index 1.
Propagation grep (`LDPC codes of base graph 1? A check`): 0. Patches: 0.

**F-44. Two attributions made exact.** Section 2 of the note now says that the rows 0 to 5 and the
columns 0 to 27 of the standard's table are numbered from 0, as in the standard; the note numbers
blocks and rows from 1. Row 13 of Table 2 of the note now says that the paper writes the second footnote
of its Table 3 for C'(E,24).
Propagation grep (`0 to 27 are used, 87 entries`, `second footnote (page 14):`): 0. Patches: 0.

**F-45. The arithmetic behind 271.** F-20 gave the sum 210 + 20 + 20 + 20 + 1 as part of the evidence
for the count 271, but no file of the part other than this log stated it. Row 15 of the certificates
README now does: the five block supports of the list `core4_q48_w7` have sizes 5, 6, 6, 6 and 7, no
7-subset holds two of them, so the count is C(21,2) + 3 C(20,1) + 1 = 271.
Propagation: an addition; no wording is superseded.

**F-46. The standing check on dashes in the patches.** The standing check below said that each of the
four added lines of the patches that contain a dash is an existing line of a shared file with a single
token changed. The line of the root `PROVENANCE.md` changed in more than one place: the number of
bodies of work, the range of parts with its versions, and a parenthesis on where the later parts keep
a `PROVENANCE.md`. The check now says that each dash was already in its line.
Propagation grep (`one token changed`): 0, and in this log only in this line. Patches: 0.

**F-47. A sentence about the note itself.** The acknowledgments ended with a sentence saying that the
note follows the program's standing form: the question first, the computation cited once, the open
questions at the end. It described the note rather than giving credit, and it is deleted.
Propagation grep (`program's standing form`): 0. Patches: 0.

## Standing checks at staging (2026-11-17)

- No em dash or en dash and no non-ASCII character in any file of the part. In the patches, four
  added lines contain a dash: each is an existing line of a shared file, and each dash was already in it.
- The words new, first, novel and discover occur in the part only in ordinary senses ("the first
  2q bits", "a new row starts"); none is a claim about a result.
- No private path, mailbox address or internal session name in any file of the part.
- Tokens left for the release: the part letter and version in the header of the note, and the last
  row of the timeline in `PROVENANCE.md`.
