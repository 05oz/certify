# Sweep record for R_5(K_{2,3}) >= 43

What was read and searched for prior work before release: on 2026-12-09 between 08:38 and 09:20. All times are
UTC. The reading and the searches were done by Claude models directed by the author; every source marked "read in
full" was read by the session that built the record.
The claim this record supports is the sentence of the note's section 5: none of the sources read states a lower
bound for R_5(K_{2,3}) above 34, or prints a colouring of K_n with five colours and no monochromatic K_{2,3} for any
n >= 34. It is a statement about the sources below, not about the literature.

Just before release, at 09:56, the sources that change fastest were asked again: the commits of the GitHub folder of
section 1, the list of the Zenodo author's records and of the versions of the record of section 1, four Zenodo and
four DataCite queries, three GitHub code searches and one repository search of section 3, and the two pages of
Erdős Problem a Day. Nothing had changed.

No search query carried the value of the bound together with what it bounds.

## 1. Read in full

| source | version or file | what it has on the question |
|---|---|---|
| Omar, "Improved Upper and Lower Bounds for Multicolor Ramsey Numbers of K_{2,t+1} and Complete r-Partite Hypergraphs H^(r)(2, t+1)", folder `multicolor-bipartite-hypergraph-ramsey` of the GitHub repository omar7550/math-open-problems | PAPER.pdf, 7 pages, SHA-256 `f79549930d02d0e262834568561e71d8cc0cbc3aecad3978cc8824fc367c6c59`; README.md; `src/verify_bipartite_hypergraph_ramsey.py` (read, not run); verify.sh. Folder commits a4ea722 (2026-12-07 19:51:15) and a42e226 (2026-12-07 20:29:08); none later on 2026-12-09 at 08:38. | Theorem 1: R_k(K_{2,t+1}) <= tk^2 + k + 1 for all k >= 2, t >= 1. Lower bounds only when t and k are powers of the same prime. Its program builds colourings for 12 parameter tuples on at most 32 vertices, none with five colours and K_{2,3}. No lower bound and no colouring for five colours and K_{2,3}. |
| Erdős Problem a Day, working report on problem 558, "wave 6b", erdosproblemaday.com/report/558 | the page as served on 2026-12-09 at 08:43, SHA-256 `23055ddd0eae346a8b4e8281d18e2a8cd774d5666492b6ed6eee29d3d04a386e`; its own date line is "2026-07-27 (UTC)"; the Wayback Machine holds a copy taken on 2026-07-28 with the same date line, bracket and colouring | 20 <= R_3(K_{2,3}) <= 22: the colouring of K_19 by the three cosets of the cubic residues modulo 19, and a count of paths of length two with A^2 = 5I + 2J at 22 vertices. Three colours only. Names A. C. H. Ling (2003) for a difference-packing framework. |
| Erdős Problem a Day, problem page 558 | the page as served on 2026-12-09 at 08:43 | Status open. Attempts listed: the site's report of 2026-07-27 and three submissions by R. R. Kawane of 2026-12-05 and 2026-12-07. Nothing on five colours. |
| R. Kawane, "Exact Determination of the Three-Color Ramsey Number R3(K2,3) = 20 and Extremal Number ex(20, K2,3) = 63 for Erdos Problem 558", Zenodo | record 24994441 (version of 2026-12-09 05:38; earlier versions 2026-12-05 and 2026-12-07, among them 10.5281/zenodo.24952477): the description and the PDF, 6 pages, SHA-256 `ea0dec17edafa27d2f69d13a9d90bc7e10a01d4252a3b111652aa0e86902b4d8`. The proof archives were not read. | Three colours only. It says that it does not close "higher multicolor cases". The titles of the author's 40 Zenodo records (2026-12-09, 08:46) were read: no other one is on K_{2,3}. |
| F. Lazebnik, D. Mubayi, New lower bounds for Ramsey numbers of graphs and hypergraphs, Adv. Appl. Math. 28 (2002) 544-559 | the second author's copy, dated June 11, 2005, 15 pages, SHA-256 `bf41bdd7fc072d1daec39f05e71811bc811bb0843f1e0a37c2bb2ba21996e139` | Theorem 1: tk^2 + 1 <= r_k(K_{2,t+1}) <= tk^2 + k + 2, the lower bound when t and k are powers of one prime. Corollary 11: k = q^(d-1) colours on q^d vertices, q odd. Nothing for five colours and K_{2,3} beyond 25 vertices. |
| M. Axenovich, Z. Füredi, D. Mubayi, On generalized Ramsey theory: the bipartite case, J. Combin. Theory Ser. B 79 (2000) 66-86 | the journal's pages, from the second author's page (users.renyi.hu/~furedi, entry 164), 21 pages, SHA-256 `4e8d816e55292ccf6ebb39ea5a9799853113903eb6b82862e4b8530e8d1b3441` | Theorem 2.3 is asymptotic; its proof gives, for q a prime power with t dividing q - 1, a colouring of K_n, n = (q-1)^2/t, with (q-1)/t colours and O(sqrt(q) log q) further colours for the remaining edges. No small case. |
| A. C. H. Ling, Some applications of combinatorial designs to extremal graph theory, Ars Combin. 67 (2003) 221-229 | the publisher's scan (combinatorialpress.com, file of 17 pages of which the last 9 are this paper), SHA-256 `56818fd68a92bfe50e55fcf0dcfeb67b03e0ae9e196233fcd06e75182f1d605b`; read as page images | Theorem 3.1: an abelian group of order n that is a union of k difference packings with index t gives r_k(K_{2,t+1}) >= n + 1 (the edge {x, y} is coloured by x + y). Corollaries for C_4 only. |
| L. Dong, Y. Li, A construction for Ramsey numbers for K_{m,n}, European J. Combin. 31 (2010) 1667-1670 | the article page on sciencedirect.com (open archive), in a browser | r_k(K_{m,n}) >= k^m (n - n^0.525) for fixed k, m and large n, by colouring the integers modulo a prime p = 1 (mod 2k) with the classes of log(x - y) modulo k. No small case. |
| F. R. K. Chung, R. L. Graham, On multicolor Ramsey numbers for complete bipartite graphs, J. Combin. Theory Ser. B 18 (1975) 164-169 | scan on the second author's publication page, 6 pages, SHA-256 `a95fe8113b2d3aba770d523c98149d555b6ffb1f8247ac6f9d134e36eb3dcde1`; read as the text of the scan, in which some displayed formulas are garbled | Theorem 2: r(K_{2,t}; k) <= (t-1)k^2 + k + 2, without proof. Theorem 3 for C_4. A general lower bound by counting. No small case for K_{2,3}. |
| T. F. Bloom, Erdős Problem #558, erdosproblems.com/558 | the page with its detail blocks, in a browser | Asks for R_k(K_{s,t}); quotes the general bounds of Chung and Graham and the results of Alon, Rónyai and Szabó. Last edited 8 February 2026. No comments, no proof claims. |
| S. P. Radziszowski, Small Ramsey Numbers, Electron. J. Combin. DS1, revision 18 (24 April 2026) | the journal's PDF, SHA-256 `9519a676ee381f02f03269c22e3f101162b2fdcc9d432e4103cb1192fdff91bc`. Read: sections 6.5 and 6.6 (pages 68 to 70) and the reference entries cited there. The whole text was searched for K_{2,3}. | Item 6.6(b), page 69: "tk^2 + 1 ≤ R_k(K_{2,t+1}) ≤ tk^2 + k + 2, where the upper bound is general, and the lower bound holds when both t and k are powers of the same prime p". Item 6.6(n) points to Chung and Graham, to Axenovich, Füredi and Mubayi, to Dong and Li, to Li, Tang and Zang and to Sun and Li. The only entries with K_{2,3} are two with two colours. Page 63: 27 ≤ R_5(C_4) ≤ 29. |
| plasma-ai/erdos (GitHub), `wiki/problems/ramsey_theory/E0558/_index.md` | the file, last changed 2026-12-04 | Open; one claim page, for K_{3,3}; for K_{2,t+1} the bracket of Lazebnik and Mubayi only. |

## 2. Read in part, or searched by program

- A second paper of the repository omar7550/math-open-problems, folder `theta-rational-multicolor-ramsey` (PAPER.pdf,
  11 pages, SHA-256 `8ee6f5c5dc1c2a57387a84e02b924c71111d16d4f9da857eeaa50f007ca7ca9a`): its introduction and the
  description of its program were read, the rest searched. The program has a colouring of K_25, on the field with
  25 elements, that is free of monochromatic K_{2,3}. The repository's index of 57 modules was searched for other
  papers on bipartite graphs.
- M. Liu, B. Du, Ramsey Numbers of Complete Bipartite Graphs, Graphs Combin. (2025), doi:10.1007/s00373-025-02892-y:
  the abstract. Two colours.
- GitHub, public repositories: vibemathing/problem-um-ep-558-erd-s-problem-558-1ebe8b1e (file list and four record
  files: one planned attempt, no result); rjwalters/lean-genius (`src/data/proofs/erdos-558/meta.json`: a formal
  statement, no small case); chrispbsmolen/ramsey-witnesses (file list, README, `table/cells.csv`,
  `survey/multicolor.csv`, the titles of its five issues: no K_{2,3} cell); teorth/erdosproblems
  (`data/problems.yaml`, entry 558: open, last update 2025-08-31); pw/erdosproblemaday-verification (file list: no
  folder for problem 558); arhancanli/quantavane-zarankiewicz-ramsey-cells and
  Crazykimwipe/target-ramsey-counterexamples (READMEs: two colours).

## 3. Keyword searches (2026-12-09)

- GitHub: 8 repository searches (K_{2,3} or K23 with Ramsey, problem 558, multicolor Ramsey with bipartite,
  witnesses) and 18 code searches ("R_5(K_{2,3})", "R_4(K_{2,3})", "R_3(K_{2,3})", "R_k(K_{2,3})", "R5(K2,3)",
  K_{2,3} with Ramsey and five colours, "K_{2,3}-free" with K_42, "K_{2,t+1}" with Ramsey, "monochromatic
  K_{2,3}", K_{2,3} with K_42 or K_{42}; three inside single repositories). The paths of all hits returned were read (one
  code search, "K_{2,3}" with Ramsey and five, had 113 hits, of which the first 100 were returned); the
  files of section 2 were opened.
- arXiv API: 20 queries, of which the service answered 18 and refused 2 at each of four tries, with "too many
  requests" or "service unavailable" (the phrase "edge-coloring" with K_{2,3}; Ramsey with "K_{2," for 2026). The 18: K_{2,3} with
  Ramsey, with multicolor or multicolour Ramsey; "multicolor Ramsey" with K_{2,t; Ramsey with K_{2,t+1} and with
  K_{2,t}; "multicolor Ramsey" with "complete bipartite" and with bipartite; "multicolour Ramsey" with bipartite;
  Ramsey with K_{2,3}-free; "Erdos problem" with Ramsey and bipartite; "edge-colouring" with K_{2,3}; Ramsey with
  Cayley and bipartite; Ramsey with "difference packing"; "multicolor Ramsey" and "multicolour Ramsey" from
  2026-09-01; Ramsey with bipartite and colors from 2026-09-01; Ramsey in the title with "lower bound" and
  "complete bipartite" from 2024. 17 distinct records, all titles read, 3 abstracts read. The only one on
  r_k(K_{2,t+1}) is arXiv:2411.14364, which is withdrawn.
- DataCite API: 19 queries, all answered: "R_5(K_{2,3})", "R5(K2,3)", K_{2,3} and K2,3 with Ramsey, "K_{2,t+1}",
  Erdős Problem 558, "multicolor Ramsey" and "multicolour Ramsey" with bipartite, "complete bipartite" with Ramsey
  and five colours, monochromatic K_{2,3}, K_{2,3}-free, K_{2,3} with Ramsey and colouring, K_42 with Ramsey,
  and five title searches (Ramsey with bipartite, multicolor with Ramsey and multicolour with Ramsey for records
  created from 2026-06-01; Ramsey with "lower bound" and with "lower bounds" from 2026-09-01). 435 distinct records in the answers. Three queries matched
  loosely (2,366, 69 and 799 records); the first 100, 69 and 100 records returned were screened by a filter on
  titles. Descriptions read for seven
  records. The records nearest to the question are the versions of the three-colour record of section 1.
- Zenodo API: 11 queries of the same kinds, all answered; the titles of the 72 records returned were read (two
  queries matched loosely, 820 and 57 records, and only the first 25 of each were returned).
- A web search engine: 4 queries (K_{2,3} with five colours; "R_5(K_{2,3})"; four colours; problem 558 with 2026).
- OEIS: 2 searches. No sequence for these numbers.

## 4. Not read

- Li Yusheng, Tang Xueqing, Zang Wenan, Ramsey functions involving K_{m,n} with n large, Discrete Math. 300 (2005)
  120-128. Dong and Li say that its lower bound is probabilistic and for large n.
- Sun Yuqin, Li Yusheng (2006), cited in the survey for upper bounds.
- F. Lazebnik, A. Woldar (2000; 2001), cited in the survey for decompositions of K_{q^d}.
- F. R. K. Chung, Ramsey Numbers in Multi-colors, dissertation, University of Pennsylvania (1974), to which Chung
  and Graham refer for constructions with K_{2,t}, t growing.
- Yang Yuansheng, On the third Ramsey numbers of graphs with six edges, JCMCC 17 (1995) 199-208: three colours.
- T. D. Parsons, Ramsey graphs and block designs, J. Combin. Theory Ser. A 20 (1976) 12-19.
- N. Alon, L. Rónyai, T. Szabó, Norm-graphs: variations and applications, J. Combin. Theory Ser. B 76 (1999)
  280-290.
- F. Lazebnik, Y. Wang, arXiv:2503.07915 (a survey), and V. Taranchuk, arXiv:2411.14364 (withdrawn): parts were
  read in earlier sessions, on 2026-12-08 and 2026-12-09, not for this record.
- The other papers of the repository omar7550/math-open-problems; the proof archives of the Zenodo record of
  section 1; the files behind the hits of the loosely matching searches.
- Not searched on the question: Google Scholar, MathSciNet, zbMATH (zbMATH Open was asked once, for its record of
  Dong and Li's paper, and gave no summary). Of lists of citing works, only the three entries shown on the page of
  Dong and Li's paper were seen.
- The searches of section 3 are keyword searches. A text that states the bound or prints such a colouring in
  other words would be missed.

## 5. What the sources read imply for five colours, by steps made for this record

- 34: Lazebnik and Mubayi give R_4(K_{2,3}) >= 33; one more vertex joined to all others in a fifth colour adds one.
- 32: the colouring of Dong and Li modulo 31 with five classes has no monochromatic K_{2,3} (step 8 of the
  program); modulo 41 it has one.
- 27: the survey's 27 <= R_5(C_4), since C_4 is a subgraph of K_{2,3}.
- 26: the colouring of K_25 of section 2.
- The colouring of Axenovich, Füredi and Mubayi with t = 2 and at most five colours in all needs q <= 9, hence at
  most 32 vertices.
