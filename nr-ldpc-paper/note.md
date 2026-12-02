# What are the minimum distances of the high-rate 5G NR LDPC codes of base graph 1, set index 1? A check of arXiv:2607.04716 for 4, 5 and 6 layers

**Daniel Kirtchakov**
Independent researcher (`05oz`), Half Ounce Research; no institutional affiliation. daniel@halfounce.io, halfounce.io, ORCID [0009-0009-5213-4098](https://orcid.org/0009-0009-5213-4098)

*Part P of Certify (v0.20.0).*

> **Computation and authorship.** The computations, the programs, the checks and this note were
> produced by **Claude** (Anthropic), directed by the author, on one Apple laptop. Every value below
> is an exact integer and is carried by standard-library Python scripts in the repository. An upper
> bound is an explicit codeword, which a script checks from the definition of the code. A lower
> bound is an exhaustive search that a reader can repeat; it is not a machine-checked proof object.
> Each search was made by two programs that share no code. The repository README states what each
> check proves and what is trusted.

## 1. The question

Danilko, Mogilnykh and Tikhomolov [DMT] study the minimum distances of the quasi-cyclic LDPC codes
of the 5G NR standard. Their paper gives two methods. For upper bounds it applies a determinant
construction of codewords to the first four parity layers, which needs only 4 x 4 determinants, and
extends each word to more layers [DMT, Section 3.3, Table 1]. For lower bounds it reduces a code
with circulant size q to the codes with circulant sizes q/2, q/4, ..., and tests the block supports
that survive [DMT, Section 4, Theorems 2 and 3, Algorithms 3 and 4]. With these it obtains exact
values up to length 4992 and brackets beyond, in its Tables 2, 3 and 4. Its abstract states that
the high-rate [9984, 8448] code of base graph 1 has minimum distance in the range 8 to 14. That
code is the punctured 6-layer code with circulant size 384, C'(E[6],384) in the paper's notation.
The paper notes that this code was also adopted as part of a communication standard outside 5G
[DMT, Section 1].

The codes with four layers decide these numbers: the brackets that the paper gives for five to
eight layers are derived from them. This note asks:

**Question.** What are the minimum distances of the 4-layer codes C(E[4],q) and C'(E[4],q) of base
graph 1, set index 1, for q = 48, 96, 192 and 384, and what do they imply for the [9984, 8448] code?

**Answer.** Every number of codewords in the paper's Table 3 is reproduced, as are rows q = 12 and
q = 24 of its Table 2 and the value 6 of Table 4 for C(E[4],48) and C(E[4],96). Three printed distances are not:
d(C'(E[4],48)) is 5, not 6; d(C(E[4],192)) is 10, not 8; and d(C'(E[4],192)) is 9, above the printed
range 7 to 8. At q = 384 the printed bounds are valid and can be narrowed: d(C(E[4],384)) = 11 and
d(C'(E[4],384)) = 10. With the paper's own inequality (7) this gives 10 <= d(C'(E[6],384)), and an
explicit codeword of weight 13 gives d(C'(E[6],384)) <= 13. So the [9984, 8448] code has minimum
distance between 10 and 13. Its exact value is open. Rows q = 3 and q = 6 of Table 2, the second
footnote of Table 3 and two statements of Section 4.2 also differ; Table 2 of section 4 lists them.

## 2. The object

**The table.** The codes are defined by Table 5.3.2-2 (LDPC base graph 1) of 3GPP TS 38.212 [TS],
set index 1, whose lifting sizes are 3, 6, 12, 24, 48, 96, 192 and 384. Only rows 0 to 5 and columns
0 to 27 are used (numbered from 0, as in the standard), 87 entries. Written as a small text file,
this part of the table has the same SHA-256 when it is built from the ETSI text of versions 15.2.0,
17.3.0 (the version cited in [DMT]) and 19.4.0, and from two public transcriptions [Sionna, srsRAN].
The table is not copied into the repository; a script there builds the file from any of these
sources and every checker tests its hash.

**The codes.** We use the notation of [DMT, Sections 2.2, 2.3 and 3.1]. Let q be a lifting size
(the paper's circulant size) and R_q = F2[x]/(x^q + 1). Blocks and rows are numbered from 1. A word
is a block vector (c_1, ..., c_n) with c_j in R_q, and row i of the table gives the check

    sum over the blocks j with an entry E_ij of   x^(E_ij mod q) c_j(x)  =  0.

E[j] is the upper left part of the table with j rows and 22 + j columns. C(E[j],q) is the code of
all block vectors that satisfy the j checks. C'(E[j],q) is C(E[j],q) with blocks 1 and 2 deleted:
the standard does not transmit the first 2q bits [TS, clause 5.3.2]. For q = 384 the codes
C(E[4],384), C'(E[4],384), C(E[6],384) and C'(E[6],384) have lengths 9984, 9216, 10752 and 9984 and
dimension 8448.

**Convention.** The standard defines each block of the binary matrix as an identity matrix shifted
to the right. This gives the same codes with every exponent t replaced by -t inside each block.
Distances and numbers of codewords do not depend on it. Explicit words do; they are given here in
the polynomial form above, and the checker tests them in both forms.

## 3. How the files establish the values

**Upper bounds.** Every upper bound is an explicit codeword. The checker expands the checks from
the definition above, counts the weight, and counts the bits in blocks 1 and 2. For a word of a
punctured code it also solves blocks 1 and 2 back from the transmitted blocks and finds the same word.

**Lower bounds by search.** A statement "the code has no nonzero word of weight w or less" is
established here by a complete enumeration of the words of weight w or less. It is a finite search
and can be repeated with the program in the repository, whose header gives the argument that it
misses no word. It is not a proof object. Each search was repeated by a second program, written
separately in another language, and the two agree on every number of codewords. The repository
README gives the programs, their logs and their times.

**Two short arguments.** They use three facts that can be read off the table:
(T1) block 2 has no entry in row 2, block 1 has entries in rows 1 and 2, and block 2 has an entry in
row 1; (T2) rows 1 to 4 have no entry in columns 27 and 28; (T3) inside rows 1 to 6, column 27 has a
single entry, exponent 0 in row 5, and column 28 a single entry, exponent 0 in row 6.

*Fact P.* For every q, a word of C(E[4],q) that is zero on blocks 3 to 26 is zero. By T1, row 2 reads
x^a c_1 = 0 and x^a is a unit, so c_1 = 0; then row 1 reads x^b c_2 = 0, so c_2 = 0. The same holds for
C(E[5],q) and C(E[6],q): their words restrict to words of C(E[4],q) on blocks 1 to 26 by T2, so blocks
1 and 2 vanish, and then rows 5 and 6 force blocks 27 and 28 to vanish by T3. So every word of a
punctured code has exactly one preimage.

*(A) Projection: d(C'(E[4],q)) <= d(C'(E[j],q)) for j = 5, 6 and every q.* Let w' be a nonzero word
of C'(E[j],q) of least weight and w its preimage. By T2, u = (w_1, ..., w_26) is a word of C(E[4],q),
and u' = (w_3, ..., w_26) is a part of w', so wt(u') <= wt(w'). If u' were zero, u would be zero by
Fact P, and rows 5 and 6 would then give w_27 = 0 and w_28 = 0 by T3, so w would be zero. Hence u' is a
nonzero word of C'(E[4],q). This is inequality (7) of [DMT]. The same argument without puncturing
gives d(C(E[4],q)) <= d(C(E[j],q)).

*(B) Folding: d(C'(E[4],q)) <= d(C'(E[4],2q)) for every q.* Over F2, x^(2q) + 1 = (x^q + 1)^2, so
reduction modulo x^q + 1 is a ring map from R_2q to R_q that sends x^(E mod 2q) to x^(E mod q). Applied
to each block it maps C(E[4],2q) into C(E[4],q). On coefficients it adds positions t and t + q, so it
does not increase the weight, and it commutes with deleting blocks 1 and 2. Let v' be a nonzero
word of C'(E[4],2q) of least weight and v its preimage. If the image of v' is not zero, it is a
nonzero word of C'(E[4],q) of weight at most wt(v'). If it is zero, the image of v is zero by Fact P,
so every block of v is a multiple (x^q + 1) a_j, the two halves of each block are equal, the a_j form
a word of C(E[4],q), and wt(v') is twice the weight of a nonzero word of C'(E[4],q). This is part 3 of
Theorem 3 of [DMT] for one doubling. The theorem as printed says that the reduced word is always
nonzero; for doubled words it is zero, and the second case above covers them, as Case A of the
paper's own proof of Theorem 2 does. The inequality is not affected.

Argument (B) is not needed for the range 10 to 13, which rests on a search at q = 384 itself. It
gives a second route to the punctured values: the complete list of words up to a weight at size q
determines the list at size 2q by a short computation, and the repository runs it from 96 to 192
and from 192 to 384.

**Small codes without a search.** For q = 3 and 6, and for the punctured code also for q = 12, the
numbers of codewords of each small weight are also obtained from the MacWilliams identity over all
words of the dual code, or by a direct count of the sets of columns with zero sum. For the
punctured code with q = 24, 48 and 96, a count over all pairs of transmitted bits shows that no word
of weight 4 or less exists.

## 4. Results

**Table 1.** Minimum distances. "Printed" is the entry of [DMT], version 1. Pages are those of its PDF.

| # | code | printed in [DMT] | value here | words of that weight | upper bound | lower bound |
|---|---|---|---|---|---|---|
| 1 | C'(E[4],48) | 6 (Table 4 and Section 4.2, pages 18 and 16) | **5** | 96, two shift orbits | word | search; pair count |
| 2 | C'(E[4],96) | 6 (same places) | 6 | 96, one orbit | word | search |
| 3 | C(E[4],192) | 8 (Table 4, lower and upper bound; page 18) | **10** | 384, two orbits | word | search |
| 4 | C'(E[4],192) | 7 to 8 (Table 4; Section 4.2, page 17) | **9** | 192, one orbit | word | search; lift from q = 96 |
| 5 | C(E[4],384) | 8 to 14 (Table 4) | **11** | 768, two orbits | word | search |
| 6 | C'(E[4],384) | 7 to 14 (Table 4) | **10** | not counted | word | search; lift from q = 192 |
| 7 | C'(E[6],384), the [9984, 8448] code | 8 to 14 (abstract, page 1; Section 1, page 3) | **10 to 13** | | word | argument (A) from row 6 |
| 8 | C(E[6],384) | 8 to 14 (Table 4, rows for 5 to 8 layers, by ditto marks; see below) | **13** | 384, one orbit | word | search |
| 9 | C(E[5],384) | 8 to 14 (same rows) | **11** | 384, one orbit | word | argument (A) from row 5 |
| 10 | C'(E[5],384) | 7 to 14 (same rows) | **10 to 11** | | word | argument (A) from row 6 |

Rows 1, 3 and 4 contradict printed values. In row 2 the printed value is right. In rows 5 to 10 the
printed bounds are valid; the lower ends 8 and 7 and the upper end 14 are not attained. For 5 to 8
layers, Table 4 gives both bounds by ditto marks, which its caption defines as the same as above.
Rows 8 to 10 read them as the entries of the 4-layer code of the same kind, C(E[4],384) or
C'(E[4],384). Read row by row, both lower ditto marks for 5 to 8 layers go back to the entry 7 of
C'(E[4],384), the row directly above them. For the [9984, 8448] code the abstract and Section 1
give 8. Every reading is below the values of rows 7 to 10.

**Table 2.** Other entries.

| # | entry of [DMT] | printed | found here |
|---|---|---|---|
| 11 | Table 2, row q = 3, given as the spectrum of C(E[4],3) (page 14) | 0 9 6 297 1317 21895 102864 1181970 for weights 1 to 8 | these are the numbers of C(E[6],3). C(E[4],3) has 0 9 24 738 5673 74909 634113 5966145 |
| 12 | Table 2, row q = 6, given as the spectrum of C(E[4],6) (page 14) | 0 6 0 87 288 5122 for weights 1 to 6 | these are the numbers of C(E[6],6). C(E[4],6) has 0 6 0 219 1518 20252 |
| 13 | Table 3, second footnote (page 14, written there for C'(E,24)): block supports of the 240 words of weight 5 of the punctured code at q = 24 | 4 | 10: the paper's four and {3,5,10,25}, {4,10,21,24}, {4,15,19,24,25}, {5,7,8,12,17}, {7,17,18,24,25}, {10,11,16,24,26} |
| 14 | Section 4.2 (page 16): on the blocks S = {5,8,9,15,18,25,26}, a word of weight 8 at q = 192 | d(C(E[4]^S,192)) = 8 | the lightest word inside S has weight 8 at q = 48 (48 words) and weight 14 at q = 96 (960 words) and at q = 192 (1920 words) |
| 15 | Section 4.2 (page 16): 7-subsets of blocks that carry a word of weight 7 or less at q = 48 | 276 of 657800 | 271 |

Row 15 affects no bound. We do not know the cause of the difference of 5.

**Entries that agree and serve as controls.** Every number of codewords in Table 3 (q = 3, 6, 12,
24); Table 2, rows q = 12 and q = 24, with the four block supports printed for q = 24; d(C(E[4],48)) =
d(C(E[4],96)) = 6, with the block support {4,7,13,14,17,23} at q = 96.

**The explicit words.** Blocks are numbered from 1 and all blocks not named are zero.

- Row 1, q = 48: c_1 = 1, c_3 = x^17 + x^21, c_5 = x, c_10 = x^42, c_25 = x^45. It has weight 6 in
  C(E[4],48) and one bit in block 1, so weight 5 after puncturing. The four checks are

      row 1:  x^19 + (x^19 + x^23) + x^23 = 0
              E = 307, 50, 317 in columns 1, 3, 10
      row 2:  x^28 + (x^45 + x) + x + x^28 + x^45 = 0
              E = 76, 76, 288, 178, 0 in columns 1, 3, 5, 10, 25
      row 3:  x^13 + (x^9 + x^13) + x^45 + x^9 + x^45 = 0
              E = 205, 328, 332, 63, 0 in columns 1, 3, 5, 10, 25
      row 4:  x^36 + x^36 = 0
              E = 276, 275 in columns 1, 5

  with exponents reduced modulo 48 and the terms in the order of the columns.

- Row 3, q = 192: c_6 = 1, c_9 = x^5, c_14 = x^16, c_16 = x^163, c_18 = x^148, c_21 = x^48,
  c_26 = x^61 + x^64 + x^87 + x^165. Weight 10.
- Row 4, q = 192: c_2 = 1, c_8 = x^111, c_21 = x^48, c_22 = x^99, c_24 = x^19 + x^61 + x^186,
  c_25 = x^58 + x^61 + x^186. Weight 10, one bit in block 2, weight 9 after puncturing.
- Rows 5 and 9, q = 384: c_6 = 1, c_7 = x^196, c_9 = x^197, c_11 = x^124, c_13 = x^164, c_23 = x^122,
  c_24 = x^123, c_25 = x^123, c_26 = x^123 + x^253 + x^256. Weight 11, no bit in blocks 1 and 2. Row 5 of
  the table has entries only in columns 1, 2 and 27, so block 27 is zero and the same word lies in C(E[5],384).
- Row 6, q = 384: c_2 = 1, c_5 = x^139, c_10 = x^187, c_12 = x^11, c_13 = x^85 + x^348, c_21 = x^156,
  c_22 = x^57, c_24 = x^365, c_25 = x^169, c_26 = x^87. Weight 11, one bit in block 2, weight 10 after puncturing.
- Rows 7 and 8, q = 384: the word of row 5 together with c_28 = x^279 + x^330. Weight 13, no bit in
  blocks 1 and 2, so it has weight 13 in C(E[6],384) and in C'(E[6],384). Its checks are

      row 1:  x^181 + x^28 + x^28 + x^181 + x^123 + x^123 = 0
              E = 181, 216, 288, 17, 1, 0 in columns 6, 7, 11, 13, 23, 24
      row 2:  x^144 + x^144 + x^122 + x^122 + x^123 + x^123 = 0
              E = 144, 331, 342, 0, 0, 0 in columns 6, 9, 13, 23, 24, 25
      row 3:  x^256 + x^357 + x^357 + x^253 + x^123 + (x^123 + x^253 + x^256) = 0
              E = 256, 161, 160, 129, 0, 0 in columns 6, 7, 9, 11, 25, 26
      row 4:  x^11 + x^253 + x^256 + x^11 + x^123 + (x^123 + x^253 + x^256) = 0
              E = 199, 56, 132, 231, 1, 0 in columns 7, 9, 11, 13, 23, 26
      row 6:  x^330 + x^279 + (x^279 + x^330) = 0
              E = 166, 157, 0 in columns 13, 23, 28

  with exponents reduced modulo 384, and row 5 has no entry in any block of the word.

## 5. Where each difference comes from

The methods of [DMT] are sound where we could follow them. The differences come from single steps.

1. **C'(E[4],48), 6 becomes 5.** Section 4.2 runs Algorithm 3 for the punctured code on the four
   block supports of the weight-5 words of the unpunctured code C(E[4],24). The algorithm's own
   rule asks for the supports of the punctured code C'(E[4],24), and there are ten (row 13). Two of
   the six others, {3,5,10,25} and {5,7,8,12,17}, carry the weight-5 words at q = 48. Each of these
   words comes from a word of weight 6 of C(E[4],48) with one bit in block 1 or in block 2.
2. **C'(E[4],96).** The value 6 stands. Its printed derivation uses 6 <= d(C'(E[4],48)).
3. **C(E[4],192), 8 becomes 10.** The lower bound 8 of the paper is valid and is not attained. The
   upper bound 8 rests on the block set S of row 14, on which the lightest word has weight 8 at q = 48
   and 14 at q = 96 and 192. We could not establish why the value 8 is reported at q = 192.
4. **C'(E[4],192), 7 to 8 becomes 9.** The lower bound 7 is valid. The upper end 8 was taken from the
   unpunctured value.
5. **q = 384.** The lower ends follow in the paper from the values at q = 192 by its Theorems 2 and 3,
   and the upper end 14 is that of its Table 1. All are valid bounds. The words of rows 5 to 9 are
   lighter than 14.
6. **Table 2, rows q = 3 and q = 6.** The printed numbers are exactly the spectra of the 6-layer
   code. We do not know why these two rows were computed for that code. Rows q = 12 and q = 24 are
   the 4-layer code, as labelled.

A remark on Section 2.4 of [DMT]. There the leftmost 2q bits are called highly protected, because
the first two columns of the all-layer matrix have large weight; small-weight codewords of C(E,q) are
expected to avoid them for large q, and the 4-layer data of Tables 2 to 4 are cited as consistent
with this. The all-layer code is not checked here. For the 4-layer codes the lists in the repository
show that two of the three shift orbits of weight-6 words of C(E[4],48), one of the two orbits of
weight-10 words of C(E[4],192) and one of the two orbits of weight-11 words of C(E[4],384) have one
bit in block 1 or block 2. Deleting that bit gives a punctured word of weight 5, 9 and 10, which is
the punctured distance at these sizes (Table 1), one less than the unpunctured distance 6, 10 and
11. At q = 24 and q = 96 the two distances agree.

## 6. What is checked, what is trusted, what is not claimed

**Checked by the scripts in the repository.**

- Every explicit word of section 4, in the polynomial form and in the standard's matrix form.
- The table facts T1 to T3; Fact P by exact ranks for every lifting size; the two identities behind
  argument (B) for every bit.
- Rows 11 and 12 and every number of codewords in Table 3 for q = 3, 6 and 12, without any search.
- Every lower bound by search, by a program that a reader can run. The runs that take seconds are
  repeated by the single entry point of the repository; the longer ones (rows 4, 6 and 8) are
  recorded with their logs, and the entry point checks that the logs are complete.

**Trusted.**

1. That the table file with the stated hash is the table of the standard.
2. The arguments of section 3, and CPython.
3. For the lower bounds: that the search program misses no word. The guards are the second program,
   the route by folding for rows 4 and 6, the controls that use no search, and the agreement with
   every number of codewords in Table 3 of [DMT]. No proof object exists for these searches.

**Not claimed.**

- Any statement about codes with more than six layers, about Table 1 beyond its first row, or about
  the bounds 13 (24 layers) and 22 to 57 (all layers) of [DMT].
- The exact minimum distance of the [9984, 8448] code, or of C'(E[5],384).
- The number of words of weight 10 of C'(E[4],384).
- Base graph 2, and the other seven set indices of base graph 1.
- The Magma computations, the decoder simulations and the early-termination results of [DMT].
- That these values were unknown before. Section 7 says what was read.

**What would overturn a value.** A codeword of weight 4 or less in C'(E[4],48), 9 or less in
C(E[4],192), 8 or less in C'(E[4],192), 10 or less in C(E[4],384), 9 or less in C'(E[4],384) or 12 or
less in C(E[6],384), found by anyone, would show that the corresponding search missed a word. A
reading of the standard under which the printed values hold (another set index, another
puncturing) would change the object; the exact agreement with the numbers of codewords in Table 3 speaks against it. The
upper bounds can fail only if the table is wrong, since the words are explicit.

## 7. Credit and context

The problem, the two methods, the notation and the tables are those of Danilko, Mogilnykh and
Tikhomolov [DMT]. Inequality (7) and Theorem 3 of their paper are what turns the 4-layer values
into statements about the transmitted codes with more layers and larger sizes, and the lower end of
the range 10 to 13 is their inequality (7) applied to row 6. The codes and the table are those of
3GPP [TS]. [DMT] credit the determinant construction and the reduction theorem to earlier authors,
whom they cite; we have not read those works and cite none of them here.

The programs behind the lower bounds use no idea that we claim. Exhaustive searches for
low-weight codewords of LDPC codes have a literature of their own, which we have not read in full
and therefore do not cite. We make no statement on whether the values of section 4 appear
elsewhere. The repository holds a dated record of what was searched, what was read in full and what
was not (`SWEEP-RECORD-NR-LDPC-2026-11-17.md`), and of the private notice given to the paper's
submitting author before this note (`nr-ldpc-paper/PROVENANCE.md`). On the day of that record the
paper stood at version 1.

## 8. Questions

**8.1.** What is the minimum distance of the [9984, 8448] code: 10, 11, 12 or 13? By Fact P and T3 a
word of C'(E[6],384) is a word u' of C'(E[4],384) together with the two blocks 27 and 28 that rows 5
and 6 force, so the answer is the least value of wt(u') + wt(c_27) + wt(c_28) over the nonzero words
u'. Deciding it needs the complete list of the words of C'(E[4],384) of weights 10, 11 and 12. In
the recorded runs on the punctured code at q = 192, the search to weight 9 cost about 11 times the
search to weight 8. The same list at weight 10 alone would decide whether d(C'(E[5],384)) is 10 or 11.

**8.2.** At q = 48, 192 and 384 a minimum-weight word of C(E[4],q) has exactly one bit in the
punctured blocks; at q = 24 and 96 none has. Is there a structural reason, in the table or in the
folding of argument (B), that predicts for which lifting sizes the puncturing costs one unit of distance?

**8.3.** The folding argument turns the complete list at size q into the complete list at size 2q.
Can it be made into a proof object of moderate size for the empty searches, so that only the list
at a small base size needs an exhaustive check?

**8.4.** The block set S of row 14 carries a word of weight 8 at q = 48 and nothing lighter than 14
at q = 96 and 192. Which block supports of light words at small sizes survive every doubling? The
lists in the repository are the data such a description would have to explain.

**8.5.** What do the same checks give for the codes with 7 and more layers, for the other set
indices and for base graph 2? The bounds 13 and 22 to 57 of [DMT] for 24 and for all layers concern
weights far above those reached by the searches used here.

## Acknowledgments

The paper checked here is the work of V. R. Danilko, I. Yu. Mogilnykh and Ya. A. Tikhomolov; this
note exists because their paper states its codes, its conventions and its intermediate numbers
precisely enough to be checked entry by entry.

## References

- **[DMT]** V. R. Danilko, I. Yu. Mogilnykh and Ya. A. Tikhomolov, *Minimum distances of LDPC codes in 5G standard*, arXiv:2607.04716v1 (6 July 2026). Read in full.
- **[TS]** 3GPP TS 38.212, *NR; Multiplexing and channel coding*. Clause 5.3.2 and Table 5.3.2-1 were read in the ETSI edition TS 138 212 V17.3.0 (2022-09); Table 5.3.2-2 was read in V15.2.0 (2018-07), V17.3.0 and V19.4.0 (2026-07). Nothing else of the specification was read.

*Data sources.* The following are cited only as transcriptions of Table 5.3.2-2 that were compared with the ETSI text entry by entry.

- **[Sionna]** NVlabs/sionna, file `src/sionna/phy/fec/ldpc/codes/5G_bg1.csv`.
- **[srsRAN]** srsran/srsRAN_4G, file `lib/src/phy/fec/ldpc/base_graph.c`.
