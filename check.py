"""Exact checks for the two theorems of PROOF.md (integer arithmetic, no floating point in any decision).

A 1-periodic step function with q cells: f = v[i] on [i/q, (i+1)/q).  In the square cell (i, j) the point x+y lies in
cell i+j (lower triangle) or i+j+1 (upper triangle), so the density of E = {f(x+y) != f(x)+f(y)} is
  count / (2 q^2),  count = #{(i,j): v[i]+v[j] != v[i+j]} + #{(i,j): v[i]+v[j] != v[i+j+1]}.
For such f with values in a finite group the additive function g of the theorems is 0.
"""
import itertools, random, signal, sys, time
from fractions import Fraction as Fr
import numpy as np

signal.alarm(900)          # time limit: the default action of SIGALRM ends the program with a non-zero status
T0 = time.time()
BAD = []

def need(cond, text):
    print(('ok    ' if cond else 'FAIL  ') + text, flush=True)
    if not cond: BAD.append(text)

def counts(V, m, upper=True):
    """V: array (functions, q) with values in Z/m (m = 0: integers). Returns the number of failing triangles."""
    q = V.shape[1]; c = np.zeros(V.shape[0], dtype=np.int64)
    for i in range(q):
        for j in range(q):
            s = V[:, i] + V[:, j]
            for k in ((i + j) % q, (i + j + 1) % q)[:2 if upper else 1]:
                d = s - V[:, k]
                c += (d % m != 0) if m else (d != 0)
    return c

def density(v, m):
    q = len(v)
    return Fr(int(counts(np.array([v], dtype=np.int64), m)[0]), 2 * q * q)

# 1. The two model functions.
for q in (2, 6, 10, 24):
    v = [0 if i < q // 2 else 1 for i in range(q)]
    # round(x) on [-1/2, 1/2) read through residues: failure iff r+s leaves [-1/2, 1/2)
    fail = 0
    for i in range(q):
        for j in range(q):
            a, b = i - q // 2, j - q // 2
            for t in (a + b, a + b + 1):          # x+y in [t/q, (t+1)/q)
                fail += not (-q // 2 <= t < q // 2)
    need(Fr(fail, 2 * q * q) == Fr(1, 4), f'nearest integer: density of E is 1/4 (grid {q})')
for q, w in ((30, 1), (30, 2), (30, 3), (60, 5), (60, 7), (90, 9)):
    v = [1 if q // 3 <= i < q // 3 + w else 0 for i in range(q)]; e = Fr(w, q)
    need(density(v, 0) == 3 * e - 5 * e * e, f'indicator, integer values, eps={e}: density of E is 3e-5e^2')
    need(density(v, 2) == 3 * e - 6 * e * e, f'indicator, values mod 2, eps={e}: density of E is 3e-6e^2')

# 2. All step functions with q cells and values in Z/m: density of E < 1/4 implies the bound of Theorem 2.
def exhaustive(m, q, upper=True, limit=Fr(1, 4), strict=True):
    K = 6 if m % 2 == 0 else 5
    viol = eq = small = 0; total = m ** q; step = 1 << 16
    pw = np.array([m ** i for i in range(q)], dtype=np.int64)
    den = 2 * q * q if upper else q * q
    for a in range(0, total, step):
        idx = np.arange(a, min(total, a + step), dtype=np.int64)
        V = (idx[:, None] // pw[None, :]) % m
        c = counts(V, m, upper); w = (V != 0).sum(axis=1)
        lhs = c * limit.denominator; rhs = limit.numerator * den
        s = lhs < rhs if strict else lhs <= rhs
        # wanted: w/q <= 1/4 and 3e-Ke^2 <= c/den with e = w/q
        ok = (4 * w <= q) & ((3 * w * q - K * w * w) * den <= c * q * q)
        small += int(s.sum()); viol += int((s & ~ok).sum())
        eq += int((s & ok & (w > 0) & ((3 * w * q - K * w * w) * den == c * q * q)).sum())
    return total, small, viol, eq

for m, q in ((2, 12), (2, 20), (3, 11), (3, 13), (4, 11)):
    t, s, v, e = exhaustive(m, q)
    need(v == 0 and s > 1, f'Z/{m}, {q} cells: {t} functions, {s} with density < 1/4, {v} violations, {e} non-zero equality cases')

# 3. Controls that must be rejected.
t, s, v, e = exhaustive(2, 12, strict=False)
need(v > 0, f'control: with "<= 1/4" instead of "< 1/4" the statement is false ({v} violations, Z/2, 12 cells)')
# On the discrete group Z/9 the statement is false. Z/9 has non-zero homomorphisms to Z/3, so f is compared with the
# nearest of the homomorphisms x -> jx. Wanted by the statement: distance <= 1/4 as soon as the density is < 1/4.
V = np.array(list(itertools.product(range(3), repeat=9)), dtype=np.int64); c = counts(V, 3, upper=False)
dist = np.min([(V != (j * np.arange(9)) % 3).sum(axis=1) for j in range(3)], axis=0)
hit = (4 * c < 81) & (4 * dist > 9)
need(int(hit.sum()) == 6 and set(c[hit].tolist()) == {18} and set(dist[hit].tolist()) == {6},
     f'control: on Z/9 (not connected), values in Z/3, the statement is false: {int(hit.sum())} functions with density 2/9 '
     'that differ from every homomorphism in 6 of 9 points')

# 4. The joint majority step, in a cyclic group Z/n (finite form of Step 2 of Theorem 1): if the set C has more than
#    n^2/2 elements then g(x+h) = g(x)+g(h). f = nearest-integer type function plus noise, integer values.
def majority(vals):
    d = {}
    for a in vals: d[a] = d.get(a, 0) + 1
    c = max(d, key=d.get); return c, d[c]
rng = random.Random(1126); used = near = wrong = 0
for trial in range(400):
    n = rng.choice((24, 30, 36, 45)); per = rng.choice((n, n // 3)); m = 1 << 20
    width = rng.randrange(0, per // 2 + 1); f = [0] * n
    for i in range(n):
        r = i % per; f[i] = 1 if r < width else 0
        if rng.random() < rng.choice((0, 0, .01, .03)): f[i] = rng.randrange(-3, 4)
    f = np.array(f); ix = np.arange(n)
    S = f[(ix[:, None] + ix[None, :]) % n]; D = S == f[:, None] + f[None, :]
    delta = 1 - D.mean()
    g = {}
    for x in range(n):
        c, k = majority((f[(ix + x) % n] - f).tolist()); g[x] = c if 2 * k > n else None
    for h in (1, 2, per % n):
        Dh = D & np.roll(D, -h, axis=0) & np.roll(D, -h, axis=1)
        for x in range(n):
            y, z = np.meshgrid(ix, ix, indexing='ij')
            C = Dh[(x + y) % n, z] & Dh[y, (x + z) % n]
            good = None not in (g[x], g[h % n], g[(x + h) % n]) and g[(x + h) % n] == g[x] + g[h % n]
            if 2 * int(C.sum()) > n * n:
                used += 1; near += delta > 2 / 9; wrong += not good
need(wrong == 0 and used > 1000, f'joint majority step: {used} cases with |C| > n^2/2 ({near} of them with density of E above 2/9), {wrong} wrong')
# Control: without the condition on C the conclusion fails although every majority value exists.
# f(3l+d) = l mod 3 for d in {-1,0,1} on Z/9, h = 1: g is defined everywhere, but g(x+1) = g(x)+g(1) fails for some x.
f = np.array([0, 0, 1, 1, 1, 2, 2, 2, 0]); n = 9; ix = np.arange(n); h = 1
D = (f[(ix[:, None] + ix[None, :]) % n] - f[:, None] - f[None, :]) % 3 == 0
Dh = D & np.roll(D, -h, axis=0) & np.roll(D, -h, axis=1)
g = []; size = []
for x in range(n):
    c, k = majority(((f[(ix + x) % n] - f) % 3).tolist()); g.append(c if 2 * k > n else None)
    y, z = np.meshgrid(ix, ix, indexing='ij'); size.append(int((Dh[(x + y) % n, z] & Dh[y, (x + z) % n]).sum()))
fails = [x for x in range(n) if None not in g and (g[(x + h) % n] - g[x] - g[h]) % 3 != 0]
need(None not in g and len(fails) > 0 and all(2 * size[x] < n * n for x in fails),
     f'control: without the condition on C the conclusion fails: on Z/9 g = {g} is defined everywhere, '
     f'g(x+1) = g(x)+g(1) fails for x in {fails}, where |C| = {[size[x] for x in fails]} < 81/2')
print(f'{len(BAD)} failures, {time.time() - T0:.0f} s')
sys.exit(1 if BAD else 0)
