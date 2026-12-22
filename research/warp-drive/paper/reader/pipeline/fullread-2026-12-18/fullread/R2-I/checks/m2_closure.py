"""Second reader, batch I, RR02-m2: what eq:stage-estimates without forcing gives for the difference of two stage
solutions (Ch 9, the convergence as n -> oo), by exact power bookkeeping.

The homogeneous lines, every integral over (t, t_n), 1 <= t <= t_n:
    e <= e_n + C int (s^-2 e + s^-3/2 z + s^-3 f)
    t^-3/2 f <= t_n^-3/2 f_n + C int s^-3/2 e
    t^1/2 p <= t_n^1/2 p_n + C int s^1/2 (s^-1 e + s^-2 f + s^-3/2 (z + p))
    z <= z_n + C int (s^-3/2 (z + e + p) + s^-5/2 f)
with data e_n, z_n, p_n <= t_n^-1 and f_n <= 1.

Part 1 (exact, sympy): the z-line's right side is at least C int s^-3/2 p, and p is at least its data part
(t_n/t)^(1/2) p_n; with p_n = 1/t_n this is C t_n^-1/2 (1/t - 1/t_n), which is not O(1/t_n) at fixed t.
So the stated "e and z of size C t_n^-1" does not follow, and e (fed by z) and f (fed by e) inherit t_n^-1/2.

Part 2 (exact rationals): every component is a sum of monomials t_n^a t^b. Integrals are bounded by
int_t^tn s^-q ds <= t^(1-q)/(q-1) (q > 1), <= 2 t_n^(1/2) (q = 1/2), <= 4 (t_n/t)^(1/4) (q = 1, as log x <= 4 x^(1/4)).
A monomial t_n^a t^b is at most t_n^A t^B on 1 <= t <= t_n iff (b >= B and a + b <= A + B) or (b < B and a <= A);
it is small (a negative power of T0 for t >= T0) iff the relevant inequality is strict.
The claimed sizes close if every coupling is O(1) or small and the O(1) couplings form no cycle: then the
estimates, taken in the order of the acyclic graph, give the sizes for t >= T0, T0 large, and Gronwall on [1, T0].
Negative control: the text's sizes (e, z ~ 1/t_n) must fail to close (a source not dominated by any target term).
Run: python3 m2_closure.py
"""
from fractions import Fraction as Fr
import sympy as sp

ok = True


def report(name, good):
    global ok
    ok &= bool(good)
    print(('ok      ' if good else 'FAIL    ') + name)


# ---------------- Part 1
t, tn, s, C = sp.symbols('t t_n s C', positive=True)
p_data = (tn / s)**sp.Rational(1, 2) / tn
z_from_p = C * sp.integrate(s**sp.Rational(-3, 2) * p_data, (s, t, tn))
report('z-line: C int s^-3/2 (t_n/s)^(1/2) t_n^-1 ds = C t_n^-1/2 (1/t - 1/t_n)',
       sp.simplify(z_from_p - C * tn**sp.Rational(-1, 2) * (1 / t - 1 / tn)) == 0)
report('... and t_n * that is unbounded as t_n -> oo at fixed t (so z is not O(1/t_n))',
       sp.limit(tn * z_from_p, tn, sp.oo) == sp.oo)
report('... while sqrt(t_n) * that stays bounded (z is O(t_n^-1/2 / t))',
       sp.limit(sp.sqrt(tn) * z_from_p, tn, sp.oo) == C / t)

# ---------------- Part 2
H = Fr(1, 2)
# line kernels: target -> list of (weight power w applied outside, [(source, kernel power k)])
# the line reads  t^w X <= data + C int s^k Y ds  summed over sources, i.e. X <= t^-w (...)
LINES = {
    'e': (Fr(0), [('e', Fr(-2)), ('z', -3 * H), ('f', Fr(-3))]),
    'f': (-3 * H, [('e', -3 * H)]),
    'p': (H, [('e', H - 1), ('f', H - 2), ('z', H - 3 * H), ('p', H - 3 * H)]),
    'z': (Fr(0), [('z', -3 * H), ('e', -3 * H), ('p', -3 * H), ('f', -5 * H)]),
}
DATA = {'e': [(Fr(-1), Fr(0))], 'z': [(Fr(-1), Fr(0))], 'f': [(Fr(0), Fr(0))], 'p': [(Fr(-1), Fr(0))]}


def integral_bound(a, b):
    """int_t^tn t_n^a s^b ds <= list of monomials (a', b'), constants dropped."""
    q = -b
    if q > 1:
        return [(a, 1 - q)]
    if q == 1:
        return [(a + Fr(1, 4), Fr(-1, 4))]
    if q < 1:
        return [(a + 1 - q, Fr(0))]


def dominated(m, M):
    (a, b), (A, B) = m, M
    if b >= B:
        return a + b <= A + B, a + b < A + B
    return a <= A, True        # b < B: small for t >= T0 whenever a <= A


def check_sizes(sizes, label):
    edges, bad = [], []
    for X, (w, srcs) in LINES.items():
        monos = []
        for (a, b) in DATA[X]:                        # data: t^-w * t_n^w * (data monomial in t_n)
            monos.append(('data', (a + w, -w)))
        for Y, k in srcs:
            for (a, b) in sizes[Y]:
                for (a2, b2) in integral_bound(a, b + k):
                    monos.append((Y, (a2, b2 - w)))
        for Y, m in monos:
            hit = None
            for M in sizes[X]:
                dom, small = dominated(m, M)
                if dom:
                    hit = small if hit is None else (hit or small)
            if hit is None:
                bad.append((X, Y, m))
            elif not hit and Y != 'data':
                edges.append((Y, X))
    # cycle test on the O(1) couplings
    nodes = set(LINES)
    graph = {n: {b for (a, b) in edges if a == n} for n in nodes}
    seen, stack, cyc = set(), set(), False

    def dfs(n):
        nonlocal cyc
        seen.add(n); stack.add(n)
        for m in graph[n]:
            if m in stack:
                cyc = True
            elif m not in seen:
                dfs(m)
        stack.discard(n)
    for n in nodes:
        if n not in seen:
            dfs(n)
    print('   %s: O(1) couplings %s; undominated %s; cycle %s' % (label, sorted(set(edges)), bad, cyc))
    return not bad and not cyc


corrected = {
    'e': [(Fr(-1), Fr(0)), (-H, Fr(-1))],          # C (t_n^-1 + t_n^-1/2 t^-1)
    'z': [(Fr(-1), Fr(0)), (-H, Fr(-1))],
    'f': [(Fr(-1), Fr(1)), (-H, Fr(0))],           # C (t/t_n + t_n^-1/2)
    'p': [(-H, -H)],                               # C t^-1/2 t_n^-1/2
}
report('corrected sizes close (no undominated term, O(1) couplings acyclic)', check_sizes(corrected, 'corrected'))

text = {
    'e': [(Fr(-1), Fr(0))], 'z': [(Fr(-1), Fr(0))],
    'f': [(Fr(-3, 2), Fr(3, 2))], 'p': [(-H, -H)],
}
report('control: the sizes as printed do not close (must fail to close)', not check_sizes(text, 'as printed'))

referee = {
    'e': [(Fr(-1), Fr(0))], 'z': [(Fr(-1), Fr(0))],
    'f': [(Fr(-1), Fr(1))], 'p': [(-H, -H)],
}
report('the sizes of the referee\'s patch (f ~ t/t_n, e and z ~ 1/t_n) do not close either',
       not check_sizes(referee, 'referee patch'))

# every corrected size tends to zero at fixed t
report('each corrected size -> 0 as t_n -> oo at fixed t',
       all(sp.limit(tn**sp.Rational(a.numerator, a.denominator) * t**sp.Rational(b.numerator, b.denominator),
                    tn, sp.oo) == 0 for v in corrected.values() for (a, b) in v))
print('PASS' if ok else 'FAIL')
