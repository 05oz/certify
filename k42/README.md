# R_5(K_{2,3}) >= 43: a 5-colouring of K_42 with no monochromatic K_{2,3}

Version 1.0, December 2026. One certificate and one checker. Not peer reviewed.

## The result

`K42_5col.txt` is a colouring of the 861 edges of the complete graph K_42 with five colours in which no copy of
the complete bipartite graph K_{2,3} has its six edges in one colour. So R_5(K_{2,3}) >= 43, where R_k(G) is the
least N such that every colouring of the edges of K_N with k colours has a monochromatic copy of G. This is one
case of Erdős Problem #558. The survey Small Ramsey Numbers (S. P. Radziszowski, revision 18, 24 April 2026) has no
entry for K_{2,3} with five colours; its general line for K_{2,t+1} (item 6.6(b), page 69) has a lower bound only
when t and the number of colours are powers of one prime, and the upper bound 57 here. A paper posted on GitHub on
2026-12-07 proves the upper bound 56, so 43 <= R_5(K_{2,3}) <= 56. The vertices are the 42 maps x -> u*x + a of the
integers modulo 7, and the colour of the edge {g, h} is read from a table at the map g^-1 h. The note (`NOTE.pdf`,
two pages) has the table, the proof, what is and is not claimed, and the sources read and not read.

## Files

| file | what it is |
|---|---|
| `NOTE.pdf`, `NOTE.md` | the note; the PDF is built from the Markdown file (pandoc 3.10.2, Tectonic 0.17.0) |
| `K42_5col.txt` | the colouring: two comment lines, the line `42 5`, then 42 rows of 42 entries; entry (i, j) is the colour 0 to 4 of the edge {i, j}, and `-` stands on the diagonal; vertex 7(u-1)+a is the map x -> u*x + a |
| `check_k42.py` | the checker, one program, Python standard library only |
| `SWEEP-RECORD.md` | the sources read and searched for prior work, with dates |
| `SHA256SUMS` | the SHA-256 of every other file of the record |
| `README.md` | this file |

The SHA-256 of `SHA256SUMS` itself is published in the description of the record, outside these files. The checker
prints the value it finds, so that it can be compared. Compute the SHA-256 of `SHA256SUMS` and of `check_k42.py`
with a separate tool as well (`sha256sum`, `shasum -a 256`): a changed program could print any value.

## How to check

Put the seven files of the record in one folder, with nothing else in it, and run

```
python3 -I check_k42.py
```

On Windows: `py -I check_k42.py`. Any working directory will do. The program needs Python 3 and nothing else. It
reads the files of its folder, writes nothing and opens no network connection. It takes about ten seconds.
It prints PASS on its last line and exits with status 0 only if every step holds. The elapsed time goes to
the standard error stream, so the standard output is the same on every run:

<!-- expected-output:start -->
```
check_k42.py: checking that K42_5col.txt is a colouring of the edges of K_42 with 5 colours
and no K_{2,3} in one colour, which shows R_5(K_{2,3}) >= 43
pinned: sha256 of K42_5col.txt = 2583053ff095ce888428b2642fa81aad8de7b53470b8b0b529f9784df5ef4426
pinned: table T, rows u = 1..6, columns a = 0..6 (the map x -> u*x + a modulo 7)
pinned:   u = 1:  - 2 3 1 1 3 2
pinned:   u = 2:  0 3 2 2 3 4 1
pinned:   u = 3:  1 4 0 1 4 2 0
pinned:   u = 4:  0 4 2 3 1 3 2
pinned:   u = 5:  1 4 4 2 0 0 1
pinned:   u = 6:  0 3 3 3 4 4 0
pinned: edges per colour = 168 168 168 189 168; copies of K_{2,3} in K_42 = 8506680
step 0  isolated mode, no -O: ok
step 1  SHA256SUMS lists 6 files; the folder holds exactly these and SHA256SUMS; every SHA-256 matches: ok
        (compare this value with the one published with the release)
step 2  K42_5col.txt: SHA-256 equal to the pinned value; strict parse: ok
step 3  symmetric; colours 0 to 4; edges per colour 168 168 168 189 168, total 861: ok
step 4  method A: pairs with three or more common neighbours in one colour: 0; largest count: 2: ok
        (pairs with 0, 1, 2 common neighbours: 693, 1008, 2604 of 4305)
step 5  method B: copies of K_{2,3} examined: 8506680; in one colour: 0: ok
step 6  matrix equal to the colouring T(g^-1 h) of the pinned table; T(g^-1) = T(g); classes of 8, 8, 8, 9, 8 maps;
        maps in both S and dS, over the 205 pairs of a class S and a map d: at most 2 (0, 1, 2 for 33, 48, 124 pairs): ok
step 7  controls: ok
  7a  recolourings of one edge: 3444 tried; method A rejects 3423, each with a monochromatic K_{2,3} checked edge by edge;
      it accepts 21 (an edge {g, g d}, d the map x -> 6*x + 2, moved from colour 3 to colour 2), and method B finds
      no monochromatic K_{2,3} in any of them
  7b  planted K_{2,3} on {0,1} and {2,3,4}: found by method A (48 pairs) and by method B (84 copies)
  7c  small graphs: K_5 10 of 10 copies; one K_{2,3} on 5 vertices found once by each method; K_4 none, with counts exactly 2
  7d  parser: asymmetric entry found; 20 of 20 damaged copies of the file rejected
  7e  group: 42 maps, closed, with inverses, associative on 74088 triples, not commutative; a changed table and the rule T(g h^-1) told apart
  7f  file list: 10 of 10 bad lists refused; an extra file, a missing file and a missing list reported
step 8  largest number of common neighbours in a colour, colourings by power-residue classes: modulo 19 with 3 classes: 2; modulo 31 with 5 classes: 2; modulo 41 with 5 classes: 3: ok
        upper bound 56: least sum of C(x,2) over five degrees adding to 55: 275, only at 11,11,11,11,11; 56 * 275 = 5 * 2 * C(56,2) = 15400; 11 - 2 = 9 = 3 * 3; 3 does not divide 11: ok
PASS: K42_5col.txt is a colouring of the edges of K_42 with 5 colours and no K_{2,3} in one colour. R_5(K_{2,3}) >= 43.
```
<!-- expected-output:end -->

The line with the SHA-256 of `SHA256SUMS` is left out above, because this file is itself listed in `SHA256SUMS`.

## What the program does

- Step 0. It refuses to run without `-I` (isolated mode) or under `-O`, before it imports anything but `sys`.
  Without `-I` a file placed in the folder could replace a standard module. `-I` does not guard against a Python
  installation that has itself been changed. `python3 -I -S check_k42.py` also works and leaves out the
  installation's site-packages.
- Step 1. It reads `SHA256SUMS`, requires that the folder holds exactly the listed files and `SHA256SUMS` (names
  that begin with a dot are ignored), and compares the SHA-256 of each file.
- Step 2. It compares the SHA-256 of `K42_5col.txt` with the value written in the program, and parses the same
  bytes strictly: comment lines, the header `42 5`, 42 rows of 42 entries separated by single spaces, nothing else.
- Step 3. Symmetry, colours 0 to 4, and the number of edges of each colour (168, 168, 168, 189, 168).
- Step 4, method A. In each colour, any two vertices have at most two common neighbours. A graph contains K_{2,3}
  exactly when two of its vertices have three common neighbours. Of the 4,305 pairs of vertices taken with a
  colour, 693 have no common neighbour, 1,008 have one and 2,604 have two.
- Step 5, method B. A copy of K_{2,3} in K_42 is a set of two vertices and a set of three other vertices. All
  C(42,2) x C(40,3) = 8,506,680 of them are examined, six edges each, and none has its six edges in one colour.
- Step 6. The matrix equals the colouring built from the table pinned in the program, which is the table printed
  in the note (the program does not read the note): entry (g, h) is T(g^-1 h) on the group of the 42 maps
  x -> u*x + a modulo 7. The table gives a map and its inverse the same colour. For each
  of the five colour classes S and each of the 41 maps d other than the identity, at most two maps lie in both S
  and dS (none for 33 of the 205 pairs, one for 48, two for 124). By the lemma of the note that number is the
  number of common neighbours of the vertices g and gd in that colour.
- Step 7, controls, run at every start.
  - 7a. Each of the 3,444 colourings obtained by recolouring one edge goes through method A. It rejects 3,423 of
    them; for each of these the program takes a monochromatic K_{2,3} from method A and checks its six edges one
    by one. Method A accepts the other 21, and for each of these method B examines all 8,506,680 copies and finds
    none in one colour. So the colouring of the record is not the only one near it: one edge {g, gd}, where d is
    the map x -> 6x + 2, can be moved from colour 3 to colour 2.
  - 7b, 7c. Both methods must find a planted K_{2,3}, and give the known numbers on K_4, on K_5 and on a K_5 that
    holds exactly one monochromatic K_{2,3}.
  - 7d. The parser must reject 20 damaged copies of the file, and the symmetry test must find a changed entry.
  - 7e. The 42 maps must form a group under the formulas of the program (closure, identity, inverses,
    associativity on all 74,088 triples, agreement with the composition of the maps at every point). A table
    changed on one map and its inverse must give another matrix, with a monochromatic K_{2,3}; a table changed on
    one map only must be refused; the rule T(g h^-1) must give another matrix.
  - 7f. The reader of the hash list must refuse 10 malformed lists.
  The hash comparisons and the edge counts have no control of this kind.
- Step 8, side facts used in the note. The colouring of the integers modulo a prime p by the classes of x - y
  among the cosets of the k-th powers has, in one colour, at most 2 common neighbours for p = 19 with three
  classes and for p = 31 with five classes, and 3 for p = 41 with five classes. For the upper bound 56 quoted in
  the note the program checks the arithmetic only: the least value of the sum of C(x, 2) over five degrees that
  add up to 55 is 275, taken only at 11, 11, 11, 11, 11; 56 x 275 = 5 x 2 x C(56,2) = 15,400; 11 - 2 = 9 = 3 x 3;
  3 does not divide 11.

## What the program does not do

- It does not prove the lemma of the note. Steps 4 and 5 test the colouring directly, without the lemma.
- Methods A and B are two methods inside one program by one author. They are not two independent programs.
- It says nothing about K_43. Of the upper bound 56 it checks the arithmetic, not the argument.
- It checks this one file. The file's SHA-256 is written in the program, so any other file is refused.

## Record of runs and checks

- All dates in this record are UTC.
- Runs of the shipped program on 2026-12-09, on one machine (Apple M4, macOS 26.2): PASS under Python 3.9.6,
  3.12.14, 3.14.7 and 3.15.2, in 7 to 13 seconds each.
- The shipped program was written on 2026-12-09 by the Claude session that built this record, on the plan of the
  checker of the record doi:10.5281/zenodo.24992468 (R_6(C_4) >= 37). That session had first written the two
  programs of 2026-12-09 named below. It did not read the programs of October 2026 named below, only the
  description of them. An internal test that is not part of the record ran the shipped program in 44 situations
  (ways of starting it, changed folders, and 23 copies of the program with one rule weakened in each); it behaved
  as required in all of them.
- The order of the vertices. The colouring was found in October 2026, with the vertices in the order the search
  produced. On 2026-12-09 a program found every permutation of the 42 vertices that keeps the colour of every
  edge. There are 42 of them; they act regularly and form the group of the maps x -> u*x + a modulo 7 (the product
  rule was checked on all 1,764 pairs). The vertices were then renamed to the order of this record, and the two
  matrices agree in all 1,764 entries through that renaming. The file as found is not part of the record.
- Checks by separately written programs that are not part of this record:
  - 2026-10-14, on the file as found, as the record of that date says (the programs were not run again for this
    release): the checker of the search session, by common neighbours, and a checker by a Claude model acting as
    referee in a separate session, written from the definition, with three methods (paths of length two counted
    from the middle vertex; common neighbours by bit masks; a search over every placement of K_{2,3}).
  - 2026-12-09, on the file as found and on the file of this record: a program written from the definition by
    the session that built the record, before it had opened any earlier checker. Both files: symmetric, five
    colours, 168, 168, 168, 189 and 168 edges, no two vertices with three common neighbours in a colour, 0 of
    8,506,680 copies of K_{2,3} in one colour, 3,423 of 3,444 one-edge recolourings rejected.
- Separate check, 2026-12-09, by a Claude Opus instance that wrote none of the files. Its own program, written
  from the definition before it read the shipped one, found the matrix symmetric with 168, 168, 168, 189 and 168
  edges, no two vertices with three common neighbours in a colour (0, 1 and 2 common neighbours for 693, 1,008 and
  2,604 of the 4,305 pairs with a colour) and 0 of 8,506,680 copies of K_{2,3} in one colour. It rebuilt the matrix
  from the table printed in `NOTE.md` (0 of 1,764 entries differ), counted again the 205 numbers of step 6, the
  one-edge recolourings and the numbers of step 8, and went through the lemma and the argument for the upper
  bound 56 line by line. It ran the shipped program on changed copies of the folder and got no false PASS. It
  compared 87 statements about sources with the saved files: 76 confirmed, 6 wrong, 5 not checkable from the
  saved files. It asked for 8 corrections of text and suggested one more. All nine were applied after its check
  and have not been checked again by a separate party.
- No review of the kind the earlier record on R_6(C_4) had (a critical reading of the note and the program by
  Claude Mythos 5.2) was made before release. The separate check above is the only examination by a model that did
  not build the record.
- Not done: no replay on a second machine; no human referee; no such review; no formal proof.

All programs, the note and the search for the colouring were produced with Claude (Anthropic), directed by the
author. The checks named above were made by Claude models in separate sessions.

## Credit and sources

The upper bound 56 is Theorem 1 of a paper by Omar in the GitHub repository omar7550/math-open-problems
(2026-12-07). For three colours, the bracket 20 to 22, with the colouring of K_19 by cubic residues and the same
kind of upper-bound argument, is in the Erdős Problem a Day report on problem 558 (dated 2026-07-27), and the
value 20 is claimed by R. Kawane (Zenodo, first version 2026-12-05). The bound R_4(K_{2,3}) >= 33 is due to
F. Lazebnik and D. Mubayi (2002). Colouring the edge {x, y} by a function of x + y or of x - y in a group is
classical (Chung and Graham 1975; Ling 2003, Theorems 2.1 and 3.1; Dong and Li 2010). What this record adds, as far as the
sources read by 2026-12-09 show, is the table on the group of order 42. Section 5 of the note lists what was read
in full, what was read in part, and what was not read; `SWEEP-RECORD.md` gives dates, files and queries.

## Corrections

If you find an error, or a source that has the bound or such a colouring, write to daniel@halfounce.io. A corrected
version will keep this version visible and say what changed.

## License and citation

Apache License 2.0 for every file of the record (SPDX identifier Apache-2.0; the text of the license is at
https://www.apache.org/licenses/LICENSE-2.0). Cite the record by its DOI, shown on the record's page:
D. Kirtchakov, A 5-colouring of K_42 with no monochromatic K_{2,3}: R_5(K_{2,3}) >= 43, version 1.0, 2026.
