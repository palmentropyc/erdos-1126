# Notes on 1126

## Route
- First idea: in the proof for finite groups the first step gives majorities > 1/2 for δ < 1/4, and only the additivity step needs > 2/3 (δ < 2/9). For measurable f with countably many values on a compact connected group the majority proportion tends to 1 for small translations, which gives additivity at once. This fails for arbitrary f and for densities on R (noise at ever finer scales), so it was replaced by the joint majority of three functions (Step 2), which needs only that the good set D is measurable.
- A first version of the bound in Theorem 2 used squares I×I and gave only 2ε-(3/2)ε² ≤ δ for real values. The attempt to show that this is sharp failed (long windows W contain translates of earlier windows in W-W). The long rectangle I×J gives 3ε-5ε², which is sharp.
- For E coming from a function with d(E) < 1/4 (ordinary density) no good bound for {f ≠ g} was found; a short argument works only for small δ. Left open and said so.

## Sources and how they were read
- Jurkat, de Bruijn (sections 2, 4, 5, 6 and Theorem 3): through the digests in github.com/plasma-ai/erdos (wiki page E1126 and library card debruijn_1966_almost_additive_functions). The value (7-√17)/32 is the supremum of β allowed by his inequalities (8) with total measure 1 (α → 1/2); it is our evaluation.
- Ben-Or, Coppersmith, Luby, Rubinfeld: PDF on the page of R. Rubinfeld (robots.txt read first), Theorem 1 and Examples 1, 2 read.
- J. Tabor, "Proper families and almost additive functions", Aequationes Math. 63 (2002), 18-25: NOT read in full (publisher not reachable, status 503). Its zbMATH review was read at portal.mardi4nfdi.de (robots.txt read first); it states the theorem: S left reversible semigroup, λ left translation invariant and 4-proper, f(x+y) = f(x)+f(y) for Ω(λ)-almost all pairs; then there is a unique additive F with f = F λ-almost everywhere. This confirms the sentence in PROOF.md. The definitions are also in Tabor's "k-Proper families and almost approximately polynomial functions", Glasnik Mat. 36 (2001), 177-191, which was opened (hrcak.srce.hr, robots.txt read first).
- Brzdęk, Bull. Austral. Math. Soc. 54 (1996), 281-290: abstract (Crossref). Ger, Aequationes Math. 17 (1978): through those papers.

## Searches (28 Dec 2026)
- ops/mm.py: open for partials, 0 counted. ops/status.py: solved, proved (Jurkat, de Bruijn).
- ops/ghprior.sh 1126, ops/ghtree.py 1126: Lean copies of de Bruijn's proof (plby/lean-proofs, Jayyhk/erdos-lean), statement files, an empty problem file on other functional equations (rjwalters/lean-genius), an editorial page (grandchallenge). No quantitative statement.
- ops/ghname.sh: homomorphism testing (threshold), almost additive (functions), cauchy functional equation, jurkat (bruijn), linearity testing reals, approximate homomorphism connected, cauchy equation density / exceptional, additive functions density, majority homomorphism, erdos 1126: nothing related.
- ops/ztitle.py 1126, ops/prior.py (7 queries; OpenAlex answered 429, so only DataCite counts), ops/dcs.py (15 queries on almost additive functions, homomorphism and linearity testing, approximate homomorphisms, Cauchy equation with density, 2/9, 3/4): nothing on densities in R or on the constant 1/4.
- Web, 8 queries: homomorphism testing on connected or compact groups, 1/4 against 2/9, torus, reals, Ger and density: at that time only Ben-Or et al., Tabor, Brzdęk and Ger were found. The referee found more, see below.

## Doubts
- The value 1/4 is in the property testing literature, as an obstruction: Aumann, Håstad, Rabin and Sudan (2001), section 3.1, write "for δ ≥ 1/4 the linearity tests can not guarantee any non-trivial proximity with a linear function. In the range δ = [2/9, 1/4] we do not seem to have tight bounds." The first version of these texts did not cite it. A positive theorem up to 1/4 on R was not found.
- attack.py: for f with f(x+1) = f(x)+1 and integer values no g as in Theorem 1 exists, because g would be additive with integer values, hence 0, while f(1+y)-f(y) = 1. So Theorem 1 predicts density ≥ 1/4 for all of them.
- Several Z/m cases of check.py contain few functions with density < 1/4 besides the zero function; the counts are printed.

## Submissions of others on the site, and Lean repositories (checked 28 Dec, after 04:55, before READY)
- ops/COUNTED.md (file of 28 Dec, 04:50): no entry for 1126. The page erdosproblemaday.com/problem/1126 says that nobody has sent an attempt. The working report address for 1126 answers 404 (there is none). So there is no submission in which the result could be contained.
- rjwalters/lean-genius, files Erdos1126OQ01*: other functional equations (Jensen, multiplicative) for almost all pairs, null exceptional sets only. plby/lean-proofs, Jayyhk/erdos-lean: de Bruijn's theorem, null sets only. lefttosolve2/open-math-agents (file names), dotcsv/ErdosProblems (file names), tokengr1nder (repository names): nothing on 1126 or Cauchy's equation.

## GitHub: surnames of the authors of the sources (rule of 28 Dec, 05:15; done at 05:18)
ops/ghname.sh with: jurkat bruijn; jurkat cauchy; bruijn additive; tabor additive; coppersmith rubinfeld; rubinfeld homomorphism; aumann hastad; diaconis soundararajan; carries additive combinatorics; christ iliopoulou; cauchy conjecture; additive question. No repository on this subject (the last two queries return other topics: Cauchy-Schwarz, Erdős 679, a question of Sahasrabudhe, a question of Khan, Hayat and Haidar). The index github.com/xiao-qiu-qiu/lean4-open-problems was searched for additive, Cauchy, homomorphism, carries, Riesz: nothing on this subject.

## Review before publication
A referee (another AI agent, separate context) rederived the proofs and reported: Theorems 1 and 2 and Proposition 3 correct; four earlier sources missing; two examples already published; one control failing partly for a wrong reason. What was changed, each source opened by us before the sentence was written:
- Aumann, Håstad, Rabin, Sudan 2001: PDF at csc.kth.se (robots.txt read), section 3.1 read; the two sentences quoted above are on p. 17 of that file. Journal data from Crossref.
- Diaconis, Shao, Soundararajan, arXiv 1309.0434: introduction, Theorem 1.3 (constant 7/9) and Proposition 2.1 read. Alon, arXiv 1209.1131: abstract only. Monopoli, arXiv 1511.02404: abstract and introduction. Journal data of the first two from Crossref; for the third none was found.
- Christ and Iliopoulou, arXiv 1808.08368: Theorems 1.1 and 1.2 read. With μ(A) = 1/k, k ≥ 2, on a circle of length k, (1.5) gives at most (3/4)μ(A)², which is the bound used in PROOF.md, section 0. For c of infinite order the classical inequality of Riesz on R gives 3/4 for |A| = 1.
- Ben-Or, Coppersmith, Luby, Rubinfeld: Example 2 read again; it is our example for values mod 2, now credited. Example 1 was credited before.
- Fleming and Yoshida, arXiv 1909.03391, and Arora, Kelman and Meir, arXiv 2411.14431: abstracts and the passages on the small ball read; neither 2/9 nor a threshold for the density of failing pairs was found by a text search.
- Texts: Proposition 3 is said to be known in substance; the short proof for measurable functions is stated, but only for countably many values (the report says "measurable f of period 1"; with uncountably many values the majority proportion for a small translation need not tend to 1); "outer" and "inner" measure separated; the number 0.0899 marked as our evaluation; three lemmas instead of two; (a,b) ≠ (0,0) added in Step 3.
- check.py: on Z/9 the functions are now compared with the nearest homomorphism, not with 0 (6 functions remain; 2 of the earlier 8 were homomorphisms). The control of the majority step is now a function for which g is defined everywhere and is not additive (before, some majority value was missing in every failing case).
- Not checked by anybody: full texts of Jurkat, de Bruijn (digest only), Tabor 2002, Ger. The referee also names J. Tabor and J. Tabor, Aequationes Math. 75 (2008), 308-313, from a review only; we did not open it.
