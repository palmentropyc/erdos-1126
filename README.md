# Erdős Problem 1126: the exact proportion of exceptional pairs in Cauchy's equation

The printed question (f(x+y) = f(x)+f(y) for almost all pairs of reals; is f almost everywhere equal to an additive g?) was answered, yes, by Jurkat (1965) and de Bruijn (1966). This folder answers how many exceptional pairs are allowed on the real line.

* If the exceptional set of pairs has upper density below 1/4, an additive g exists that gives f(x+y)-f(y) for more than half of the y, for every x. The constant 1/4 is best possible (nearest integer function; this obstruction is known from Aumann, Håstad, Rabin and Sudan (2001) and from the literature on carries). For finite groups the best constant is 2/9 (known), and on the integers it cannot be larger than 2/9.
* If the density is a uniform one, δ < 1/4, then f = g outside a set of uniform density at most (3-√(9-20δ))/10 < 1/10 for real-valued f, and this is best possible for every δ. For values in a group with elements of order 2 the bound is (3-√(9-24δ))/12.

Files: `PROOF.md` (statements and full proofs, by hand), `check.py` and `attack.py` (tests on step functions, with controls that must fail), `run_all.sh` (runs both, about 15 seconds, needs numpy), `logs/`, `body.md` (summary), `NOTES.md` (searches, doubts).

## Use of AI
Claude Opus 5.6 in Claude Code wrote the proof, the programs and the text at the request of Daniel Seijo. No human mathematician has checked them.
