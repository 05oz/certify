# SWEEP RECORD: the failure rate of HQC v5.1 for fixed messages, the tie rule of FindPeaks, and delta (2026-11-10 to 2026-12-02)

This is the dated record of what was searched and read before the note `hqc-dfr-paper/note.md`, and of what was
not read. The note makes no statement of novelty. This record supports only its statement that the observations
were not found in the sources read, as of 2026-12-02.

**Exact objects.** (1) The step from Section 6.1 to Section 6.2.2 of the HQC specification, Version 5.1
(2026/11/09): Tables 8 and 16, Proposition 6.1.4, Lemma 6.2, Definition 6.2.1, the sentence that the failure
condition "does not depend on the message m", Theorem 6.4. (2) The tie rule of dRM.Decode.FindPeaks (smallest
index wins) and its effect on the failure probability of a fixed message. (3) The probability, in Model 2, that
more than t1 inner blocks fail for a fixed message, compared with Table 8.

All web reads were GET requests to public pages and public interfaces. No query contained a message or a value of
the note; some queries named the topic (for example "HQC tie-breaking").

## 0. Local corpus (PROTOCOL 18), read on 2026-11-17

- The program's own unreleased work of 2026-08-05 on Version 5.0 of the specification (a copy kept in the work
  archive of 2026-11-10): an exact re-evaluation of the failure-rate bound under Model 1, which already noted that a
  deterministic tie rule resolves a two-way tie with probability 1/2 only on average over the encoded message, and
  that Version 5.0 did not write that argument down. Version 5.1 writes it down (Section 6.1.5, Lemma 6.2). That
  work made no statement about fixed messages and computed nothing in Model 2. Recorded in
  `hqc-dfr-paper/PROVENANCE.md`.
- NIST IR 8545 (March 2025), the status report on the fourth round, from the same archive (SHA-256 d802f484...):
  its HQC section calls the failure-rate analysis a heuristic upper bound and notes the independence assumption
  (footnote 2); footnote 3, in the BIKE section, defines the delta-correctness of a KEM as an average over keys and
  messages. It does not mention ties, worst-case messages or a maximum over messages (word search, 2026-11-17).
- The live folder of the program: the records of 2026-11-10 and 2026-11-11 named in sections 1 to 4 below.
- The SSD archive of the program was not mounted during the build (2026-11-17, 11:37 to 12:37 EST). It was
  mounted later that day; Engine 2 listed its files whose names contain "hqc" and read the folder of the
  unreleased work of 2026-08-05 described above. Nothing else on it was searched.

## 1. 2026-11-10: verification of the reading

- The specification, Version 5.1, edition of 2026-11-09, from pqc-hqc.org (2,027,078 bytes, SHA-256
  45be0bc1...71b2f); Sections 3.5, 6.1 and 6.2 read in full; Version 5.0 (2025-08-22) read at the passages on
  ties, failure rate and correctness. In Version 5.0 the proof of the inner bound says that the decoder chooses at
  random between the two closest codewords; Section 6.1.5 is not there. The sentence of Section 6.2.2 on message
  independence is the same in both versions. (Re-checked on 2026-11-17 in the local text of Version 5.0, file
  `hqc_specifications_2025_08_22.pdf` of 876,126 bytes, SHA-256 174186cb...406d: no Section 6.1.5 and no mention of tie-breaking; the
  proof of the inner bound says the decoder "chooses at random between the two closest codewords"; the sentence
  "does not depend on the message m" is in its Section 6.2.2.)
- The public repository gitlab.com/pqc-hqc/hqc (project 73349269): tags, branches, commits, issues and merge
  requests through the public interface; the reference files src/ref/reed_muller.c, reed_solomon.c, hqc.c, the
  parameter headers, src/common/hqc-kem.c and code.c, and the AVX2 reed_muller.c, read (not compiled or run).
  Mirrors read: PQClean and liboqs copies of the reference Reed-Muller decoder (same strict comparison).
- NIST CSRC: no draft of FIPS 207 (the draft and final addresses return "Page Not Found").
- Papers read as text: Hoevelmanns, Huelsing and Majenz, arXiv:2203.10182; Aragon, Gaborit and Zémor (HQC-RMRS),
  arXiv:2005.10741, at the tie passage; the journal version of Glabush, Hoevelmanns and Stebila (ePrint
  2025/343, IACR Communications in Cryptology 3(1)); Annechini, Barenghi and Pelosi, ePrint 2026/795, from an
  open repository copy. The pqc-forum thread "Update of HQC" (2025). The public audit notes of
  github.com/bigDSanalyst/pq-verify (AUDITS.md, which names the lowest-index tie rule).
- Blocked, and left alone: the PDF pages of eprint.iacr.org (bot challenge), mediatum.ub.tum.de (bot check),
  web.archive.org (rate limit).
- Found: the general principle (a failure rate equals delta when failure does not depend on the message) and
  average-case notions in the literature; no source that states the message dependence of the HQC decoder's
  failure through its tie rule.

## 2. 2026-11-10: the referee of the second round

- Read: Drucker, Gueron, Kostic and Persichetti, IJCM:CST 6(4) 2021 (NSF Public Access Repository copy),
  sections 1 and 2; the doctoral thesis of K. Hoevelmanns (Bochum, 2020), section 1.1.3; Glabush, Hoevelmanns and
  Stebila, first version (February 2025, author's site) and the published version; Hoevelmanns, Huelsing and
  Majenz (arXiv:2203.10182); Aragon, Gaborit and Zémor (tie passage); Annechini, Barenghi and Pelosi (ePrint
  2026/795, keyword search); the full public issue list (49) and merge request list (18) of the HQC repository;
  pqc-forum search result lists for HQC, HQC DFR, HQC decryption failure rate and HQC tie-breaking (no result for
  the last), and eight threads dated 2025-04-02 to 2026-11-08; arXiv listings and four abstracts; a HAL listing.
- Not opened: the original paper of Hofheinz, Hoevelmanns and Kiltz (ePrint 2017/604, TCC 2017); ePrint
  2025/2259, 2026/461 and 2026/656 (bot challenges at eprint.iacr.org, www.iacr.org and link.springer.com;
  rate limit at web.archive.org). Two long forum threads were read only in part. Comments on the repository's
  issues need a login and were not read; eight issue numbers are absent from the public list.
- Found: the principle is public (Drucker, Gueron, Kostic and Persichetti 2021, "message-agnostic"; Hoevelmanns
  2020). The HQC-specific point was not found in any source read.

## 3. 2026-11-10: the outbound gate of the private message

- The specification downloaded again: byte-identical. The repository through its public interface (49 issues, 18
  merge requests; project last active 2026-11-10 09:57 UTC). Items opened or updated since 2026-11-09: issue 56
  and merge request 20 (the search width of the AVX2 find_peaks, an aliasing fix, a constant-time mask; the tie
  rule and the reference decoder are not touched), issue 57 (build support), issues 55 and 11 (compiler-induced
  constant-time issues), issue 51 (XOF domain separation, and a check against the FIPS 207 draft "once it is
  public"). Issue 46 (2026-10-13) and issue 39 report defects of the AVX2 find_peaks; issue 46 quotes a report
  that says "The reference decoder (src/ref) has neither" and "I have not estimated the effect on the decryption
  failure rate". None of these concerns ties in the reference decoder, message dependence or delta.
- NIST CSRC: no FIPS 207 draft and no open comment period for HQC.

## 4. 2026-11-11: the referee of the second phase (before the certified computation)

- Searched as possible earlier holders of the result: the specification itself; the abstract of Bitzer et al.
  (ePrint 2025/2259, EUROCRYPT 2026; the specification's reference [11]); the abstract of Annechini et al. (ePrint
  2026/795); the repository's issues 51, 55, 56, 57 and 11 and merge request 20; pq-verify pull request 48 (ports
  the lowest-index rule and says it did not estimate the effect on the failure rate); the pqc-forum thread of
  April 2025 on the salt and implicit rejection (a different issue).
- Not read in full: ePrint 2025/2259, 2026/461, 2026/656, and the PQCrypto 2026 paper of Mesnard, Tillich and
  Vasseur (the specification's reference [35]).

## 5. 2026-11-17: recency check (09:14 to 09:30 UTC) and this build

- pqc-hqc.org index, resources and team pages: byte-identical to the copies of 2026-11-10; one specification
  file, dated 2026-11-09. Headers of the specification: content-length 2027078, the same entity tag and
  Last-Modified as on 2026-11-10.
- The repository: last activity 2026-11-10T09:57:39Z; tags v5.1.0 and v5.0.0 only; 49 issues, none created or
  updated after 2026-11-10 09:57 UTC; merge request 20 open and not merged; main and next-release at 06567ccb.
- pqc-forum (30 newest threads): the thread "Update of HQC" last active on 2026-10-15; no HQC thread since.
- IACR ePrint search: HQC papers submitted after 2026-11-01 are 2026/2782 and 2026/2767 (implementation);
  "decryption failure" after 2026-11-01: 2026/2751 and 2026/2730 (lattice schemes). Abstracts only.
- arXiv: nothing on the HQC failure rate since 2026-11-04.
- pq-verify releases 2.17.3 to 2.19.0: HQC only in housekeeping lines.
- NIST: no FIPS 207 draft (CSRC addresses return 404; no Federal Register notice).
- Read in full for the note: the specification, Sections 3.5 to 3.7, 4.1, 6.1 and 6.2; Drucker, Gueron, Kostic
  and Persichetti (2021), the copy in the NSF Public Access Repository saved on 2026-11-10; the reference file src/ref/reed_muller.c of
  release v5.1.0 (copy of 2026-11-10, SHA-256 944cd1fc...bd24).
- Result: nothing found in the sources read, as of 2026-11-17. No edition of the specification after 9 November,
  no changelog entry, no issue or post on ties, delta or message dependence, and no public statement by the HQC
  team or by NIST on worst-case messages or on the tie rule, other than Section 6.1.5 of the specification itself.

## 6. Not read, and what the note does about it

| source | why not read | what the note does |
|---|---|---|
| Bitzer et al., ePrint 2025/2259 (EUROCRYPT 2026), reference [11] of the specification: Model 2, the fundamental decoding domain, the assumption of a translation-invariant decoder | bot challenge at eprint.iacr.org; abstract only | uses Model 2 and Equation (9) as the specification states them; cites neither paper; says so in section 6 |
| Mesnard, Tillich and Vasseur, PQCrypto 2026, reference [35] (ePrint 2025/2218) | the PDF not reachable without a bot check; the ePrint abstract page was read on 2026-11-17 (no mention of ties, fixed messages or delta) | the same |
| ePrint 2026/461 and 2026/656 | bot challenge; search summaries only | not cited |
| Hofheinz, Hoevelmanns and Kiltz (TCC 2017), the source of Definition 6.2.1 | bot challenges | the note uses Definition 6.2.1 as the specification states it |
| Dawson and Sankoff (1967), the inequality of step 3 of section 4 | not looked up | the note proves the inequality in one line |
| comments on the HQC repository's issues; eight issue numbers absent from the public list | need a login or are not public | none |

On 2026-12-02 the first three rows were superseded by section 8: those papers were read, and the note
now cites them.

Before release: read ePrint 2025/2259, 2025/2218 (the PQCrypto 2026 paper), 2026/461, 2026/656, 2025/648 and
2026/071, arXiv 2501.02626, and the posts of 2026 in the pqc-forum thread "Update of HQC" in full (a browser
save by the author would pass the bot checks), check the specification's site, the repository and pqc-forum
again, and add a dated line here.

## 7. 2026-11-17: the Engine 2 referee (V6), 12:38 to 13:20 EST

- Local corpus on the SSD, mounted this time: the program's unreleased note of 2026-08-05 (Version 5.0, Model 1)
  read; it is the work of PROVENANCE's first row and says that the averaging over a uniform message is
  available in HQC-KEM; it makes no statement about fixed messages.
- Read in full from local copies: Annechini, Barenghi and Pelosi (ePrint 2026/795, open repository text). Its
  model of the inner code takes the failure probability of a block as independent of the transmitted codeword
  ("Since the error pattern is independent from the codewords of the DRM code") and says nothing on ties or
  messages. Drucker, Gueron, Kostic and Persichetti (2021), the abstract and section 2: Definition 2.2,
  Proposition 2.3 and Corollary 2.4 as the note cites them.
- Web (read-only): the ePrint page of 2025/2259 (abstract; the PDF answered HTTP 403) and its TUM repository
  copy (bot check; stopped); the ePrint abstract pages of 2025/2218, 2026/656, 2026/461, 2025/648 and 2026/071;
  arXiv 2501.02626 (Bombar, Resch and Wiedijk, abstract) and 2603.20156 (text, keyword search); pq-verify pull
  request 48 (states the lowest-index rule; did not estimate the effect on the failure rate); pqc-forum: no HQC
  thread after 2026-10-15, and the thread "Update of HQC" shows only its posts of 2025 to an automated reader;
  the HQC repository: last activity 2026-11-10 09:57 UTC; the specification file: same length, entity tag and
  Last-Modified at 17:48 UTC.
- Result: nothing found that states the message dependence of the HQC inner decoder's failure through its tie
  rule, or a failure rate for a fixed or worst message. Not read in full: the items named above under "Before
  release".

## 8. 2026-12-01 and 2026-12-02: the reads before release

This section answers the paragraph "Before release" of section 6. Each paper read in full or in part was saved with
its SHA-256, and the program's records give, for each source, what was read and how fully. The ePrint PDFs of those
papers were saved by the author in his browser on 2026-12-02; the arXiv files were fetched directly.

- Read in full: Bitzer, Deneuville, Munisamy, Purtipli, Ritterhoff and Wachter-Zeh, ePrint 2025/2259 (the
  specification's [11]); Annechini, Barenghi and Pelosi, ePrint 2026/795 (the specification's [2]); Bitzer,
  Purtipli and Wachter-Zeh, ePrint 2026/656; Wang, Teng, Wang, Zhang, Pang, Zhao, Hu and Wang, ePrint 2026/544
  (HARE); Bombar, Resch and Wiedijk, arXiv:2501.02626 (on 2026-12-01); Cai and Zhang, arXiv:2603.20156.
- Read in full as prose and statements (formula lines that the text extraction broke were read as statements):
  Mesnard, Tillich and Vasseur, ePrint 2025/2218 (the specification's [35]).
- Read in part, the rest searched: Guan et al., ePrint 2026/461 (Sections 1, 2 and 3.4 and Appendix D.1 in
  full); Jeon et al., ePrint 2026/071 (background and discussion in full); Baldi, Bitzer, Lilla and Santini,
  ePrint 2025/648 (Sections 1 and 2 in full).
- pqc-forum, read in full: "Small update regarding HQC parameters" (August and September 2026), "Update of HQC"
  (October 2026), "Upcoming FIPS 207 - Key format" (August 2026), "HQC decryption with soft-decision RS decoder"
  (March 2026), "Update of HQC" (August and September 2025), "HQC updates" (2020). Searched, not read in full:
  "New plan for FN-DSA", "Same vs different modulus at different security levels", "How is HQC substantially
  different from RLWE?". Searches of the forum: "tie HQC" and "find_peaks" (no result), "tie-breaking" (one
  thread, of 2021, on lattices), "Reed-Muller", "DFR HQC", "FIPS 207".
- NIST CSRC on 2026-12-02: no draft of FIPS 207 (its address returns "Page Not Found"; the list of FIPS
  publications, drafts and finals, ends at FIPS 205).
- The specification and the repository on 2026-12-02, 17:32 UTC: the specification file has the same length and
  Last-Modified as on 2026-11-10, and the resources page lists one specification, Version 5.1. The repository has
  the tags v5.1.0 and v5.0.0 only, main and next-release at 06567ccb, no merge request updated after 2026-11-17,
  and three issues opened on 2026-11-27 under the label "performance" (58, 59 and 60), on performance work, some
  of which, the issues say, was shared with the team privately; none of them mentions ties, delta or the message.
- The release-day search, 2026-12-02 at 18:39 UTC: ePrint, papers on HQC submitted from 2026-11-16 on: 2026/2914
  (Salom, Lopez, Vasseur and Zaid, a side-channel attack on the Reed-Muller decoder of HQC), 2026/2994 (Wang,
  Wang, Li, Teng and Pang, cost estimates of decoding attacks) and 2026/3001 (Das et al., kleptographic backdoors
  in key generation); abstracts read, full texts not read at the time of the search; the abstracts say nothing on
  ties, on delta or on the failure probability of a fixed message. arXiv: no paper on HQC announced after 2026-11-17 (a search for
  "Hamming Quasi-Cyclic", newest first).
- Result: no source read states that the failure of an inner block, or the decryption failure, depends on the
  message through the tie rule of the specified decoder, or gives a failure probability for a fixed or a worst
  message. Several make the premise that section 6 of the note names: translation invariance as an assumption
  (2025/2259, Section 2), the inner failure at a given weight as the same for every transmitted codeword
  (2025/2218, Theorem 4.7; 2026/795, Section III-B), the analysis at the all-zero codeword with an unnamed
  deterministic tie rule (2026/656, Sections 2.2 and 4), random tie-breaking (2026/461, Appendix D.1). The inner
  decoder of HARE erases every tie, which makes it commute with translation by a codeword (2026/544, Algorithm 1).
- Read after the release-day search, on 2026-12-02 before the release of v0.21.0, and recorded here in v0.21.1:
  the full text of ePrint 2026/2914 (Salom, Lopez, Vasseur and Zaid). It shows FindPeaks with its strict
  comparison and does not discuss ties; its Proposition 1 works below d/2, where no tie can occur; its Section 6.2
  models the failure of an inner block by the block's weight only, another instance of the premise named above.
  It does not state that a failure depends on the message through the tie rule. The result above stands.
- Still not read: Hofheinz, Hoevelmanns and Kiltz (TCC 2017); the find_peaks
  side-channel papers of Paiva et al.
  and of Dong and Guo, named in 2026/071; Maillet, Nugier and Migliore (CRYPTO 2025), named in 2026/656; the
  comments on the repository's issues.

## 9. 2026-12-03: prior work on the implementations, found after the release of v0.21.0

While preparing the test of question 7.5 on 2026-12-03, from about 04:00 UTC, the public interface of
gitlab.com/pqc-hqc/hqc was read again: the titles of the issues (50) and merge requests (18) that it lists (issue
numbers reach at least 60 and merge request numbers at least 20, so some items are not listed), and the texts of
issues 39, 46, 51 and 56 and of merge request 20 with its diff (issue 51, opened 2026-11-06, lists mismatches
between the code and the specification, such as the domain separation of the XOF and the names of functions, and
says nothing of the decoder). Their comments, which the public API does not
serve without a login, were read the same day in a browser signed in to GitLab. Issue 46 (opened 2026-10-13)
tracks two defects in the AVX2 find_peaks, reported by N. C. Maino, who found them with pq-verify; the second of them, a strict aliasing
violation, was already recorded in issue 39 (opened 2026-09-24). Merge request 20 (opened and last updated
2026-11-09, open and not merged) changes the width at which the peak search starts and the sign lookup. The
check of 2026-12-02 had looked at what was new after 2026-11-17, so issues 39, 46, 51 and 56 and merge request
20, all present on 2026-12-02, had not been read.

- pq-verify (N. C. Maino, github.com/bigDSanalyst/pq-verify, MIT; version 2.21.0 of 2026-11-28,
  doi:10.5281/zenodo.24634847, checked on Zenodo), read at commit d695f19872 of 2026-12-01: `pq_verify/hqc.py`
  and `pq_verify/hqc_audit.py` in full (both last changed on 2026-10-19), the section "HQC decoder audit" of
  AUDITS.md in full, the HQC entry of version 2.12.0 (2026-10-16) in CHANGELOG.md, the HQC passages of LIMITS.md,
  the lines of README.md that name HQC, and the sources pinned in `pq_verify/vectors/HQC_MANIFEST.json`. Its HQC
  audit runs the HQC team's compiled decoders against an exact maximum-likelihood decoder that breaks ties to the
  lowest index. For each parameter set its suite holds, among other blocks, 12 built at distance d/2 from two
  codewords and four at equal distance from their 14 nearest codewords; the team's reference decoder agrees on
  every block at v5.0.0 (f46e542) and at next-release 71090d4. Of the first AVX2 defect it says that its effect
  on the decryption failure rate was not estimated.
- The comments: issue 46 has one, by T. Ahmadieh (2026-11-06), which estimates the effect of the first AVX2 defect
  on the decryption failure rate under honest noise as negligible and points to code and a draft paper
  (github.com/Tarekswd/PHOENIX-PQ; the draft of 2026-11-15, `paper/main.tex` at commit bef6354ee1, read in full).
  The draft treats implementations; its model of the defect weights ties 1/2, and it does not discuss the tie rule
  or whether a failure depends on the message. Issues 39, 51 and 56 and merge request 20 have no comments.
- The files `src/ref/reed_muller.c` and `src/x86_64/avx256/reed_muller.c` at commit 71090d4, fetched through the
  public API on 2026-12-03, have the SHA-256 of the files of v5.1.0 (944cd1fc...bd24 and 15332a0a...f374); the
  headers that the reference file includes are those of v5.1.0 apart from two lines of each `parameters.h` on the
  outer code (PARAM_DELTA renamed PARAM_T; PARAM_FFT removed); `hqc-kem.h`, which `parameters.h` includes, was
  not compared.
- Not read: the HQC mailing list on which issue 46 says the report was made (not searched); the patch and
  REPORT.md that the report names; the rest of pq-verify's README.md; pq-verify at its archived version 2.21.0;
  the code of PHOENIX-PQ that the comment names (`experiments/hqc-dfr/`) and the works its draft cites; its report
  `reports/hqc-findpeaks-dfr.md` was searched, not read in full; `hqc-kem.h`.
- Result: the question of section 7.5 of the note had been tested in part, publicly, before v0.21.0. One passage
  of pq-verify states part of section 3 of the note: on blocks with more than one nearest codeword, "the
  lowest-index rule then picks by numbering, which no symmetry respects" (`pq_verify/hqc.py`, function `tied`, a
  commit of 2026-10-19), and adding a codeword is one of its symmetries. The passages read do not state that the
  failure of an inner block or the decryption failure depends on the message, and give no failure probability
  for a fixed message; in that form the result of section 8 stands. The note now cites the audit (FIXLOG H-52 to
  H-54).

## 10. 2026-12-05: recency sweep for v0.23.0 (00:09 to 00:27 UTC), and the local corpus

Made for the revision v0.23.0 (bounds for every message; the runs on the HQC team's code) by a separate session,
read-only: public pages and public APIs, no login, no file downloaded. The question was extended to bounds for
every message (worst case, delta) on the failure probability of HQC or of its inner blocks, besides the earlier
ones (the tie rule; the failure probability of a fixed message).

- The specification: pqc-hqc.org lists Version 5.1 of 2026-11-09 only; `doc/hqc_specifications_v5.1.pdf`
  answers a HEAD request with the length (2,027,078 bytes), entity tag and Last-Modified (Mon 09 Nov 2026 14:39:03
  GMT) of 2026-11-10 and 2026-12-02; the addresses of a Version 5.1.1 or 5.2 return 404.
- The repository of the HQC team (gitlab.com/pqc-hqc/hqc, public API): tags v5.1.0 and v5.0.0 only; main and
  next-release at 06567cc. Merge request 20 is open and not merged, its head 85777a6 one commit on 06567cc, in the
  milestone v5.1.1, last updated on 2026-11-09; it does not touch `src/ref/reed_muller.c`. A commit d426240,
  titled as a merge of its branch into next-release (2026-11-09), is on no branch or tag. Since 2026-11-16 the only
  activity is four new issues: 58, 59 and 60 (2026-11-27: a meta issue, decoding performance, AVX-512) and 61
  (2026-12-04, "CT issues detected in the liboqs integration": constant-time findings of the liboqs tests in the
  AVX2 find_peaks, in gf_carryless_mul and in the reference support sampler). None concerns ties, the failure rate
  or the message. Comments not read (the API asks for a login).
- pq-verify (N. C. Maino): four commits after d695f19872, to 8468684f (2026-12-04), none touching HQC;
  `pq_verify/hqc.py` and `pq_verify/hqc_audit.py` unchanged; the latest release is 2.21.0 (2026-11-28), on Zenodo
  too; its HQC vendor audits are still pinned at v5.0.0 (f46e542) and next-release 71090d4, with no run at v5.1.0.
- PHOENIX-PQ (T. Ahmadieh): two commits after bef6354ee1 (2026-12-04), which add `reports/hqc-work-summary.md`
  (dated 18 November 2026 inside) and reword a figure; `paper/` unchanged. The summary, read in full: builds of
  v5.0.0 and v5.1.0 (36 of 40 builds per version pass the known-answer tests; the AVX2 builds with GCC at -O2 and
  -Os fail through the strict aliasing defect, issues 39 and 46), and an estimate of the effect of the width
  defect on the failure rate, judged negligible. Nothing on ties, on the message or on a bound for every message.
- The literature. ePrint: the listing of the last 31 days (649 entries) scanned, and about 20 searches (HQC with
  tie, tie-breaking, FindPeaks, inner decoder, DFR, failure rate, worst-case message, every message,
  message-dependent, delta-correct); the HQC papers of the window (2026/3001, 2026/946 as revised, 2026/739,
  2026/1906; 2026/2994 is on another scheme) read at the abstract, none on ties or on a bound for every message.
  One adjacent paper, on ML-KEM: 2026/3104 (D. Stehlé, received 2026-11-28, approved 2026-12-01) proves, in the
  (quantum) random oracle model, bounds on the failure probability of every message chosen independently of the
  key pair and on delta, formally verified in Lean 4. Its abstract was read again from the ePrint page at about
  00:32 UTC by the session that prepares the release, and section 7 of the note cites it as [Ste26] (FIXLOG H-62).
  arXiv: the newest HQC entry is 2610.36808 (2026-10-27); the cs.CR and cs.IT listings of 30 November to 4 December
  hold no HQC title. Zenodo: four HQC records in the window (24576927, 24836717, 24405914, 24405462), none on the
  failure probability or on ties.
- Older items met on the way and not recorded before: arXiv 2606.01968 (2026-06-01) states the decoder's tie rule
  (largest magnitude, the smallest index on ties) and that another tie choice can change the decoded output, with
  nothing on the failure rate or the message; arXiv 2610.11107v2 (2026-10-20) rewrites the AVX2 and AVX-512
  find_peaks, with nothing on ties, the defects or the failure rate.
- liboqs (met through issue 61): it updated HQC to v5.1.0 on 2026-11-24 (pull request 2692), with a patch that
  fixes the aliasing of the AVX2 find_peaks and not the width; its main branch of 2026-12-04 still starts the
  search at the old width. Its issue 2727 lists two constant-time advisories that are not public.
- NIST and the pqc-forum: the 15 threads with activity since 2026-11-17 were opened and searched; none discusses
  the failure rate of HQC, HQC-3 or its decoder. HQC is named in a thread of 2026-12-04 on a hybrid of X25519,
  ML-KEM and HQC (combiners), in a thread on syndrome-decoding records and in a thread on an attack that compares
  sizes with HQC. csrc.nist.gov answered HTTP 503 with a challenge page and was not read; a web search restricted
  to nist.gov found no announcement of a draft of FIPS 207 (not checked at the source).
- Not read: the comments on GitLab (login); csrc.nist.gov (blocked); Google Scholar (blocked); the full texts of
  the papers named above (abstracts only, except where said); the Internet-Draft
  draft-preussmattsson-tls-hqckem-03.
- Local corpus (PROTOCOL 18), 2026-12-05 00:33 UTC: the files added since 2026-12-03 to the live folder and to the
  SSD archive (mounted) are the program's own (the bracket, the runs on the team's code, reviews, drafts and
  mirrors); no external source on HQC was added.
- Result: nothing found states a bound for every message on the failure probability of HQC or on its delta, or
  ties the failure of an inner block of HQC to the message through the tie rule. No claim of the note changes; it
  cites [Ste26] as context.

## 11. 2026-12-05: reads for the first review of v0.23.0

Made by the session that checked the first review of the revision (FIXLOG H-63), read-only: public pages, no login.

- arXiv 2606.01968 (Vu Minh Chau, Nguyen Ngoc Kiet, Pham Quang Minh, Mai Xuan Ngoc, Nguyen Duc Anh and Hoang Ta,
  *Implementation and Optimization of HQC Decoding on NPU-Integrated Devices*, 2026-06-01), read in full (HTML of
  version 1): it states the tie rule of the inner decoder (the transform coefficient of largest absolute value, the
  smallest index on ties; its Sections 3.1 and 3.2.3), says that another choice among coefficients of equal absolute
  value may change the decoded output, keeps the rule in its vectorised decoder, and tests on 256 random fixtures per
  parameter set. It follows the specification of 2025-08-22 and says nothing on the failure rate, on the message or on
  translation invariance. Section 7 of the note cites it as [VNP+26].
- The sources of the two upper bounds of section 5 of the note. E. Boros, *Polynomially computable sharp probability
  bounds*, slides, RUTCOR, Rutgers University, undated (https://rutcor.rutgers.edu/Boros.pdf), read in full through
  a text extraction: it credits S1 - (2/n) S2 to Kwerel (1975), Sathe, Pradhan and Shah (1980) and Platz (1985), and
  the upper bound in S1, S2 and S3 to Kwerel (1975) and Boros and Prékopa (1989), with the index printed as
  1 + floor(3 S3 / S2). For the bound as the note writes it, the algebra gives the best index as 1 + ceil(3 S3 / S2)
  (the two agree when 3 S3 / S2 is an integer), and every index i >= 1 gives a valid bound; the programs of the
  bracket check their index against enumeration on small cases. Section 7 of the note cites the slides as [Bor]. The
  original papers were not read. J. Yang, F. Alajaji and G. Takahara, *A short survey on bounding the union
  probability using partial information*, arXiv:1710.07576v1 (2017-10-20), read in full: it derives S1 - 2 S2 / N
  from a linear programme (its equation (40)) and gives no source for it.
- Result: no claim of the note changes; it cites [VNP+26] and [Bor].
