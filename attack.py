"""Second test, written separately from check.py: a search for a counterexample to the constant 1/4 of Theorem 1.
Functions f: R -> Z with f(x+1) = f(x)+1, constant on the cells [i/q, (i+1)/q).  No additive g can satisfy Theorem 1 (a)
for such f (g would be integer valued, hence 0, while f(1+y)-f(y) = 1), so Theorem 1 says: the density of E is >= 1/4.
For this class the bound 1/4 was already known (carries of a digit set; Riesz's rearrangement inequality), so this is a
consistency test of the program and of Theorem 1, not a search in unknown territory.
The density is recomputed from the definition at the centroids of the 2q^2 triangles of the cell grid."""
import itertools, math, random, signal, sys, time
from fractions import Fraction as Fr
signal.alarm(900)
T0 = time.time(); rng = random.Random(20261228); bad = []

def value(v, x):                       # f at the rational point x
    q = len(v); n = math.floor(x); return n + v[math.floor((x - n) * q)]

def slow(v, discrete=False):           # from the definition
    q = len(v); n = 0
    pts = ((Fr(0), Fr(0)),) if discrete else ((Fr(1, 3), Fr(1, 3)), (Fr(2, 3), Fr(2, 3)))
    for i in range(q):
        for j in range(q):
            for a, b in pts:
                x, y = (i + a) / q, (j + b) / q
                n += value(v, x) + value(v, y) != value(v, x + y)
    return Fr(n, len(pts) * q * q)

def fast(v, discrete=False):
    q = len(v); ext = v + [a + 1 for a in v]; n = 0
    for i in range(q):
        vi = v[i]
        for j in range(q):
            s = vi + v[j]; n += s != ext[i + j]
            if not discrete: n += s != (ext[i + j + 1] if i + j + 1 < 2 * q else v[0] + 2)
    return Fr(n, (1 if discrete else 2) * q * q)

for _ in range(30):
    v = [rng.randrange(-1, 3) for _ in range(rng.randrange(3, 9))]
    if slow(v) != fast(v) or slow(v, True) != fast(v, True): bad.append('two counts disagree')
for q, vals in ((4, (-1, 0, 1, 2)), (6, (-1, 0, 1, 2)), (8, (-1, 0, 1)), (11, (0, 1)), (12, (0, 1))):
    m = min(fast(list(v)) for v in itertools.product(vals, repeat=q))
    print(f'all functions with {q} cells, values {vals} on [0,1): smallest density {m} = {float(m):.4f}', flush=True)
    if m < Fr(1, 4) or (q % 2 == 0 and m != Fr(1, 4)): bad.append(f'q={q}')
for q in (18, 24, 30):
    top = Fr(1)
    for run in range(4):
        v = [0 if 2 * i < q else 1 for i in range(q)] if run == 0 else [rng.randrange(0, 2) for _ in range(q)]
        cur = fast(v); top = min(top, cur)
        for s in range(1500):
            w = v[:]
            for _ in range(rng.choice((1, 1, 2, 3))): w[rng.randrange(q)] = rng.choice((0, 0, 1, 1, -1, 2))
            n = fast(w); T = 0.02 * (1 - s / 1500) + 1e-5
            if n <= cur or rng.random() < math.exp(float(cur - n) / T): v, cur = w, n
            top = min(top, cur)
    print(f'annealing, {q} cells: smallest density found {top}', flush=True)
    if top != Fr(1, 4): bad.append(f'annealing q={q}')
# control: the same family on the discrete group (1/q)Z, q = 3: the known example with 2/9 < 1/4 must appear
m = min(fast(list(v), True) for v in itertools.product((-1, 0, 1), repeat=3))
print(f'control: on the discrete group (1/3)Z the smallest density is {m} (must be 2/9)')
if m != Fr(2, 9): bad.append('control')
print(f'{len(bad)} failures {bad}, {time.time() - T0:.0f} s'); sys.exit(1 if bad else 0)
