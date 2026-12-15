# A 5-colouring of $K_{42}$ with no monochromatic $K_{2,3}$: $R_5(K_{2,3}) \ge 43$

**Daniel Kirtchakov.** Independent researcher (`05oz`), no institutional affiliation. daniel@halfounce.io, halfounce.io, ORCID [0009-0009-5213-4098](https://orcid.org/0009-0009-5213-4098). Version 1.0, December 2026.

> **Computation, authorship and review.** The colouring, the program and this note were produced with Claude (Anthropic), directed by the author. How the colouring was found plays no part in its validity: the statement is a table with 41 entries and a file that the program accepts. No human referee has read this note. `README.md` describes the checks made before release and says which were not made.

**Question.** Let $R_k(G)$ be the least $N$ such that every colouring of the edges of the complete graph $K_N$ with $k$ colours contains a copy of $G$ whose edges have one colour. Erdős Problem #558 asks for the numbers $R_k(K_{s,t})$ of the complete bipartite graphs [Blo]. For $K_{2,t+1}$ the survey of Radziszowski prints $tk^2 + 1 \le R_k(K_{2,t+1}) \le tk^2 + k + 2$, the lower bound when $t$ and $k$ are powers of the same prime [Rad, item 6.6(b)]. Two and five are not, and the survey has no entry for $K_{2,3}$ with five colours. This note gives a colouring of $K_{42}$ which shows $R_5(K_{2,3}) \ge 43$. With the upper bound of [Om], $43 \le R_5(K_{2,3}) \le 56$.

## 1. Result

**Theorem.** $R_5(K_{2,3}) \ge 43$.

For comparison, no source read has a statement for $K_{2,3}$ with five colours. By steps made here, the best lower bound the sources read give is 34: from $R_4(K_{2,3}) \ge 33$ [LM] and one more vertex joined to all others in a fifth colour (a star contains no $K_{2,3}$). The colouring of [DL] gives 32 (modulo 31; modulo 41 it has a monochromatic $K_{2,3}$; step 8 of the program), and $R_5(C_4) \ge 27$ [Rad, p. 63] gives 27, since $C_4$ is a subgraph of $K_{2,3}$. For three colours the value 20 is claimed in [Kaw], after the bracket 20 to 22 of [EPD]; for four colours $33 \le R_4(K_{2,3}) \le 37$ by [LM] and [Om].

## 2. The colouring

The vertices are the 42 maps $x \mapsto ux + a$ of the integers modulo 7, with $u \in \{1, \dots, 6\}$ and $a \in \{0, \dots, 6\}$; write $[u, a]$. Under composition they form a group $G$ of order 42, which is not abelian: $[u, a][v, b] = [uv, ub + a]$, the identity is $e = [1, 0]$, and $[u, a]^{-1} = [u^{-1}, -u^{-1}a]$. Let $T$ be the following table of colours 0 to 4 on the maps other than $e$: the entry in row $u$ and column $a$ is $T([u, a])$.

$$\begin{array}{c|ccccccc}
 & a = 0 & 1 & 2 & 3 & 4 & 5 & 6\\ \hline
u = 1 & & 2 & 3 & 1 & 1 & 3 & 2\\
u = 2 & 0 & 3 & 2 & 2 & 3 & 4 & 1\\
u = 3 & 1 & 4 & 0 & 1 & 4 & 2 & 0\\
u = 4 & 0 & 4 & 2 & 3 & 1 & 3 & 2\\
u = 5 & 1 & 4 & 4 & 2 & 0 & 0 & 1\\
u = 6 & 0 & 3 & 3 & 3 & 4 & 4 & 0
\end{array}$$

The table satisfies $T(g^{-1}) = T(g)$. The edge $\{g, h\}$ gets the colour $T(g^{-1}h)$, which by that symmetry does not depend on the order of $g$ and $h$. Let $S_i$ be the set of maps with colour $i$; the five sets have 8, 8, 8, 9 and 8 elements.

**Lemma.** Let $G$ be a group and $S$ a subset of $G$ with $e \notin S$ and $S^{-1} = S$, and join $g$ and $h$ when $g^{-1}h \in S$. Then distinct vertices $g$ and $h$ have exactly $|S \cap dS|$ common neighbours, where $d = g^{-1}h$. So the graph contains $K_{2,t+1}$ if and only if $|S \cap dS| \ge t + 1$ for some $d \ne e$.

*Proof.* A vertex $w$ is joined to $g$ and to $h$ exactly when $s = g^{-1}w$ lies in $S$ and $h^{-1}w = d^{-1}s$ lies in $S$, that is, when $s \in S \cap dS$; and $w \mapsto g^{-1}w$ is a bijection. A graph contains $K_{2,t+1}$ exactly when some two of its vertices have $t + 1$ common neighbours. $\square$

For the table above, $|S_i \cap dS_i| \le 2$ for each of the five sets and each of the 41 maps $d \ne e$: the number is 0 for 33 of the 205 pairs $(i, d)$, 1 for 48 and 2 for 124 (step 6 of the program). By the lemma no colour contains $K_{2,3}$. This proves the theorem.

**The method is classical.** Colouring the edge $\{x, y\}$ of a group by a function of $x + y$ or of $x - y$ is a standard source of such bounds: [CG, Theorem 3] for $C_4$; [Li, Theorems 2.1 and 3.1], which have one direction of the lemma for sums in an abelian group; [DL]; and the residues modulo 19 in [EPD]. What this note adds, as far as the sources read show, is one table, on a group that is not abelian. It was found by a SAT solver, searching the colourings invariant under a group of order 42 that acts regularly on the vertices.

## 3. The check

The record holds the colouring as a $42 \times 42$ matrix, `K42_5col.txt`, in which vertex $7(u - 1) + a$ is the map $[u, a]$, and one program, `check_k42.py`, in standard-library Python, run as `python3 -I check_k42.py`. The SHA-256 of the matrix file is

`2583053ff095ce888428b2642fa81aad8de7b53470b8b0b529f9784df5ef4426`.

The program checks that the matrix is symmetric and equals the colouring of section 2, that $T(g^{-1}) = T(g)$, and the 205 numbers above. Without the lemma, it checks by two methods that no $K_{2,3}$ has one colour: in each colour any two vertices have at most two common neighbours, and none of the $\binom{42}{2}\binom{40}{3} = 8{,}506{,}680$ copies of $K_{2,3}$ in $K_{42}$ has its six edges in one colour. The colours have 168, 168, 168, 189 and 168 edges. As a control, the first method is run on the 3,444 colourings obtained by recolouring one edge. It rejects 3,423 of them, and the second method confirms that the other 21, which move one edge $\{g, g[6, 2]\}$ from colour 3 to colour 2, have no monochromatic $K_{2,3}$ either. Separately written programs that are not part of the record also checked the colouring. There is no replay on a second machine and no formal proof.

## 4. What is claimed and what is not

- *Claimed:* the colouring, and with it the lower bound. It is a bound, not a value.
- *The upper bound.* The 56 is Theorem 1 of [Om], $R_k(K_{2,t+1}) \le tk^2 + k + 1$; the survey's line gives 57. We read that proof and found no gap. For $k = 5$ and $t = 2$ it runs as follows. In a colouring of $K_{56}$ with five colours and no monochromatic $K_{2,3}$, the colour degrees $x_i$ of a vertex add up to 55, so $\sum \binom{x_i}{2} \ge 275$, with equality only when all are 11; and the paths of length two in one colour number at most $5 \cdot 2 \cdot \binom{56}{2} = 56 \cdot 275$, two for each colour and each pair of ends. So each colour class is regular of degree 11, and any two vertices have exactly two common neighbours in it. Its adjacency matrix $A$ then satisfies $A^2 = 9I + 2J$, its eigenvalues are 11, once, and $\pm 3$, and the trace gives $11 + 3m = 0$ for an integer $m$, which is impossible. For three colours the argument is in [EPD]. Step 8 of the program checks this arithmetic only.
- *Nothing about $K_{43}$.* Whether $K_{43}$ has such a colouring is the first open question; we do not know. Searches of the same kind on 43 to 48 vertices (October 2026; 68 group actions) ended without one, seven of them at a time limit. These solver answers were not certified and were not repeated for this note; they prove nothing.
- *No difficulty is claimed.* The solver run that found the colouring took about three seconds. The search program is not in the record.

## 5. Prior art, as of 2026-12-09 (UTC)

**Not found in the sources read.** None of the sources read states a lower bound for $R_5(K_{2,3})$ above 34, or prints a colouring of $K_n$ with five colours and no monochromatic $K_{2,3}$ for any $n \ge 34$. The reading and the searches were done by Claude models directed by the author; `SWEEP-RECORD.md` has dates, files and queries.

*Read in full:* [Om] with its program; [EPD] and its problem page; [Kaw], the paper of the version cited; [LM] in the author's copy; [AFM]; [Li]; [DL]; [CG] as the text of a scan; the page [Blo]; sections 6.5 and 6.6 of [Rad] with the reference entries cited there (the rest was searched for $K_{2,3}$); the wiki page on problem 558 of the GitHub repository plasma-ai/erdos. Our readings, not statements of the sources: the colouring of [AFM] on $(q - 1)^2/t$ vertices uses $(q - 1)/t$ colours and further colours for the remaining edges, so with $t = 2$ and five colours in all it has at most 32 vertices; Corollary 11 of [LM] gives five colours on 25 vertices.

*Read in part or searched:* a second paper of the repository of [Om], on theta graphs, whose program colours $K_{25}$ with no monochromatic $K_{2,3}$; the abstract of Liu and Du (2025); by keyword, arXiv (18 queries answered, 2 refused by the service), DataCite (19), Zenodo (11), GitHub (26, and files of the repositories they led to), a web search engine (4), the OEIS (2).

*Not read:* Li, Tang and Zang (2005), which [DL] quotes for a probabilistic bound for large $t$; Sun and Li (2006); Lazebnik and Woldar (2000, 2001); the dissertation of F. R. K. Chung (1974); Yang (1995), on three colours; Parsons (1976); Alon, Rónyai and Szabó (1999); arXiv:2503.07915 and the withdrawn arXiv:2411.14364, read only in part, in earlier sessions. Not searched on the question: Google Scholar, MathSciNet, zbMATH; of lists of citing works, only the three entries on the page of [DL] were seen. A text that states the bound or prints such a colouring in words that the keyword searches did not use would be missed.

## 6. What would falsify this

A copy of $K_{2,3}$ with six edges of one colour in `K42_5col.txt`, or a file with the SHA-256 above that fails any of steps 2 to 6 of the program. For priority, not for truth: a source earlier than this note that states $R_5(K_{2,3}) \ge 43$ or prints such a colouring of $K_{42}$ or of a larger complete graph.

## References

- [AFM] M. Axenovich, Z. Füredi, D. Mubayi, On generalized Ramsey theory: the bipartite case, J. Combin. Theory Ser. B 79 (2000) 66-86.
- [Blo] T. F. Bloom, Erdős Problem #558, www.erdosproblems.com/558, accessed 2026-12-09.
- [CG] F. R. K. Chung, R. L. Graham, On multicolor Ramsey numbers for complete bipartite graphs, J. Combin. Theory Ser. B 18 (1975) 164-169.
- [DL] L. Dong, Y. Li, A construction for Ramsey numbers for $K_{m,n}$, European J. Combin. 31 (2010) 1667-1670.
- [EPD] Erdős Problem a Day, working report on problem 558 (wave 6b), dated 2026-07-27, erdosproblemaday.com/report/558, accessed 2026-12-09.
- [Kaw] R. Kawane, Exact determination of the three-color Ramsey number $R_3(K_{2,3}) = 20$ and extremal number $\mathrm{ex}(20, K_{2,3}) = 63$ for Erdos Problem 558, Zenodo, version of 2026-12-09, doi:10.5281/zenodo.24994441.
- [Li] A. C. H. Ling, Some applications of combinatorial designs to extremal graph theory, Ars Combin. 67 (2003) 221-229.
- [LM] F. Lazebnik, D. Mubayi, New lower bounds for Ramsey numbers of graphs and hypergraphs, Adv. Appl. Math. 28 (2002) 544-559.
- [Om] Omar, Improved upper and lower bounds for multicolor Ramsey numbers of $K_{2,t+1}$ and complete $r$-partite hypergraphs $H^{(r)}(2, t+1)$, github.com/omar7550/math-open-problems, folder multicolor-bipartite-hypergraph-ramsey, commit a42e226 of 7 December 2026.
- [Rad] S. P. Radziszowski, Small Ramsey Numbers, Electron. J. Combin., Dynamic Survey DS1, revision 18 (24 April 2026).
