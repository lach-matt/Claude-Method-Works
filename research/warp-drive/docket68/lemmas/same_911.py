#!/usr/bin/env python3
"""same_911.py: two tied things carry one verdict (item 911, with 912 and 913).  Own code.
  python3 same_911.py            what comes out
  python3 same_911.py --selftest every check must hold
  python3 same_911.py --lean     Same911.lean must pass, and its broken copies be refused
  python3 same_911.py --mutants  every check has a broken copy; each broken copy must fail
Each check is a function f(bad): bad=False the right sum, bad=True the same with one thing wrong in it."""
import sys, math, random
from fractions import Fraction as Fr
import numpy as np

HB, G, C, KB, U = 1.054571817e-34, 6.67430e-11, 2.99792458e8, 1.380649e-23, 1.66053907e-27
CHECKS = []
def check(f): CHECKS.append(f); return f

# ---- a small algebra: places and pushes of two things, order counting -------------------------------------------------
# a term is (i, j, k, l, m, n): qa^i pa^j qb^k pb^l ha^m hb^n, the h being "i times the quantum"
class Al:
    def __init__(s, d=None): s.d = {k: v for k, v in (d or {}).items() if v != 0}
    def __add__(s, o):
        d = dict(s.d)
        for k, v in o.d.items(): d[k] = d.get(k, 0) + v
        return Al(d)
    def __neg__(s): return Al({k: -v for k, v in s.d.items()})
    def __sub__(s, o): return s + (-o)
    def __rmul__(s, c): return Al({k: c * v for k, v in s.d.items()})
    def __mul__(s, o):
        d = {}
        for (i, j, k, l, m, n), v in s.d.items():
            for (I, J, K, L, M, N), w in o.d.items():
                # p^j q^I = sum_r (-h)^r r! C(j,r) C(I,r) q^(I-r) p^(j-r)
                for r in range(min(j, I) + 1):
                    cr = (-1) ** r * math.factorial(r) * math.comb(j, r) * math.comb(I, r)
                    for t in range(min(l, K) + 1):
                        ct = (-1) ** t * math.factorial(t) * math.comb(l, t) * math.comb(K, t)
                        key = (i + I - r, j + J - r, k + K - t, l + L - t, m + M + r, n + N + t)
                        d[key] = d.get(key, 0) + v * w * cr * ct
        return Al(d)
    def zero(s): return not s.d
QA, PA, QB, PB = Al({(1,0,0,0,0,0): Fr(1)}), Al({(0,1,0,0,0,0): Fr(1)}), Al({(0,0,1,0,0,0):
    Fr(1)}), Al({(0,0,0,1,0,0): Fr(1)})
HA, HBq = Al({(0,0,0,0,1,0): Fr(1)}), Al({(0,0,0,0,0,1): Fr(1)})
def br(x, y): return x * y - y * x
def tie(co): return Al({(i, 0, k, 0, 0, 0): c for (i, k), c in co.items()})
def sl(co, a, b):
    d = {}
    for (i, k), c in co.items():
        if i >= a and k >= b: d[(i - a, k - b)] = c * math.perm(i, a) * math.perm(k, b)
    return tie(d)

@check
def c01_any_tie(bad):
    "d/dt [push B, push A] = (g1 hb - g2 ha) x mixed slope, for 40 random ties of places, order kept (exact)"
    rnd, ok = random.Random(1), True
    for _ in range(40):
        co = {(rnd.randint(0, 4), rnd.randint(0, 4)): Fr(rnd.randint(-5, 5), rnd.randint(1, 4)) for _ in range(5)}
        g1, g2 = Fr(rnd.randint(1, 5)), Fr(rnd.randint(1, 5))
        fa, fb = (QA * QA) + 3 * QA * PA, 2 * QB * PB * QB        # each thing's own pushes, anything of its own
        dpa, dpb = -(g1 * sl(co, 1, 0) + fa), -(g2 * sl(co, 0, 1) + fb)
        left = br(dpb, PA) + br(PB, dpa)
        mix = sl(co, 1, 1) if not bad else sl(co, 2, 0)
        ok &= (left - ((g1 * HBq) * mix - (g2 * HA) * mix)).zero()
    return ok, "holds for all 40"

@check
def c02_any_letters(bad):
    "any energy, pushes in the tie too, 3 ways each: what goes wrong is (hb - ha) x the mixed slopes, nothing " \
        "else (exact)"
    rnd, n = random.Random(2), 3
    def J(k): return [[Fr(1) if j == i + k else Fr(-1) if i == j + k else Fr(0) for j in range(2 * k)] for i in
        range(2 * k)]
    def mul(A, B): return [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]
    ok = True
    for ha, hb in [(Fr(2), Fr(2)), (Fr(2), Fr(0)), (Fr(0), Fr(3)), (Fr(2), Fr(3))]:
        S = [[Fr(0)] * (4 * n) for _ in range(4 * n)]
        for i in range(4 * n):
            for j in range(i + 1): S[i][j] = S[j][i] = Fr(rnd.randint(-4, 4))
        z, j0 = [Fr(0)] * (2 * n), J(n)
        Jt = [r + z for r in j0] + [z + r for r in j0]
        Om = [[ha * x for x in r] + z for r in j0] + [z + [hb * x for x in r] for r in j0]
        A, B = mul(mul(Jt, S), Om), mul(mul(Om, S), Jt)
        K = [[A[i][j] - B[i][j] for j in range(4 * n)] for i in range(4 * n)]
        T = mul(mul(j0, [r[2 * n:] for r in S[:2 * n]]), j0)
        f = (hb - ha) if not bad else (hb + ha)
        ok &= all(K[i][j] == 0 for i in range(2 * n) for j in range(2 * n))
        ok &= all(K[i][2 * n + j] == f * T[i][j] for i in range(2 * n) for j in range(2 * n))
    return ok, "own blocks nought, cross block (hb - ha) x slopes"

@check
def c03_net(bad):
    "a net of 7 swings in two pieces: no order breaks just when the quantum is one within each piece (exact)"
    ties = [(0, 1), (1, 2), (2, 3), (4, 5), (5, 6)]
    if bad: ties = ties[:1] + ties[2:]              # one tie cut, claim kept
    def fine(h): return all(h[a] == h[b] for a, b in ties)
    rnd, ok = random.Random(3), True
    for _ in range(4000):
        h = [rnd.randint(0, 1) for _ in range(7)]
        ok &= fine(h) == (len(set(h[:4])) == 1 and len(set(h[4:])) == 1)
    return ok, "one quantum for each piece that hangs together"

@check
def c04_plain_start(bad):
    "B plain at the start, A quantum, tie g qa qb, free otherwise: later orders of B, first terms (exact)"
    # letters as rows over (qa, pa, qb, pb), series in t; ma = mb = 1, g = 1, only A has a quantum
    M = [[0, 1, 0, 0], [0, 0, -1, 0], [0, 0, 0, 1], [-1, 0, 0, 0]]
    N, pw, S = 8, [[Fr(int(i == j)) for j in range(4)] for i in range(4)], []
    for k in range(N):
        S.append(pw); pw = [[sum(Fr(M[i][x]) * pw[x][j] for x in range(4)) / (k + 1) for j in range(4)] for i in
            range(4)]
    def order(r, s):                                  # coefficients in t of [r(t), s(t)] / (i ha)
        out = [Fr(0)] * N
        for a in range(N):
            for b in range(N - a): out[a + b] += S[a][r][0] * S[b][s][1] - S[a][r][1] * S[b][s][0]
        return out
    own, cross = order(2, 3), order(2, 1)
    want = Fr(1, 12) if not bad else Fr(1, 24)
    return own[:4] == [0] * 4 and own[4] == want and cross[2] == Fr(-1, 2), \
        f"B's place against A's push: -g t^2/2mb; B's own pair: g^2 t^4/(12 ma mb) of A's quantum"

@check
def c05_even_and_square(bad):
    "tie 1/2 xi R f^2: an even R gives no mixed slope; a swinging R gives xi f: nought only where the field is " \
        "nought (exact)"
    xi = Fr(3, 14)
    even = {(0, 2): xi / 2 * (-56)}                    # R a number: no letter of A in it
    swing = {(1, 2): xi / 2}                            # R = letter of A
    m0, m1 = sl(even, 1, 1), sl(swing, 1, 1)
    if bad: m0 = sl(even, 0, 1)
    return m0.zero() and m1.d == {(0, 0, 1, 0, 0, 0): xi}, "even bend: 0; swinging bend: (3/14) x field"

# ---- finite boxes ----------------------------------------------------------------------------------------------------
def rU(n, r):
    z = r.normal(size=(n, n)) + 1j * r.normal(size=(n, n)); q, t = np.linalg.qr(z)
    return q * (np.diag(t) / abs(np.diag(t)))
def rrho(n, r):
    z = r.normal(size=(n, n)) + 1j * r.normal(size=(n, n)); m = z @ z.conj().T; return m / np.trace(m).real

@check
def c06_boxes(bad):
    "finite boxes (A 3, B 5 plain values): a law without jitter that keeps B plain never lets A push B (computed)"
    r, worst = np.random.default_rng(6), 0.0
    for _ in range(50):
        perm, us, p = r.permutation(5), [rU(3, r) for _ in range(5)], r.dirichlet(np.ones(5))
        out = []
        for _ in range(2):                              # two different states of A, the same chances for B
            ra = rrho(3, r); q = np.zeros(5)
            for c in range(5):
                m = us[c] @ (p[c] * ra) @ us[c].conj().T
                q[perm[c]] += np.trace(m).real if not bad else m[0, 0].real * 3
            out.append(q)
        worst = max(worst, abs(out[0] - out[1]).max())
    # and a law that does let A push B takes B's numbers out of the plain ones
    cn = np.eye(4)[[0, 1, 3, 2]]; z = np.kron(np.eye(2), np.diag([1, -1]))
    x = np.kron(np.array([[0, 1], [1, 0]]), np.eye(2))
    z2 = cn.T @ z @ cn
    return worst < 1e-12 and np.linalg.norm(z2 @ x - x @
        z2) > 1, f"B's chances differ by {worst:.0e}; if A pushes B, B's number stops leaving A alone"

@check
def c07_fringe(bad):
    "B plain: fringes left in A <= likeness of what B shows, any law; and never more later (computed, 300 random laws)"
    r, w1, w2 = np.random.default_rng(7), -9, -9
    for _ in range(300):
        k = r.integers(2, 6); rho = [rrho(2, r) * x for x in r.dirichlet(np.ones(k))]
        fr = abs(sum(m[0, 1] for m in rho)); like = sum(math.sqrt(m[0, 0].real * m[1, 1].real) for m in rho)
        if bad: like = sum(min(m[0, 0].real, m[1, 1].real) for m in rho)
        w1 = max(w1, fr - like, sum(abs(m[0, 1]) for m in rho) - like)
        # a later law that leaves the two ways alone: B jumps by chances, A's fringe can only shrink
        size0 = sum(abs(m[0, 1]) for m in rho); P0, P1 = r.dirichlet(np.ones(k), k), r.dirichlet(np.ones(k), k)
        ov = np.sqrt(P0 * P1) * np.exp(1j * r.uniform(0, 7, (k, k)))
        size1 = sum(abs(sum(rho[a][0, 1] * ov[a, b] for a in range(k))) for b in range(k)); w2 = max(w2, size1 - size0)
    return w1 <= 1e-12 and w2 <= 1e-12, f"worst: {w1:.1e}, {w2:.1e} (must be under nought)"

# ---- two swings with jitter -------------------------------------------------------------------------------------------
Jm = np.array([[0, 1], [-1, 0]])
def expm(A):
    n = max(0, int(math.ceil(math.log2(max(1e-9, np.abs(A).sum(1).max()))))) + 3; B = A / 2 ** n; E = T = np.eye(len(A))
    for k in range(1, 14): T = T @ B / k; E = E + T
    for _ in range(n): E = E @ E
    return E
def low(kind, D, g=1.0):
    """lowest eigenvalue on the way of (spreads + i/2 x order), over starts from 1e-4 to 1e4 and times from 1e-4 to 3.
    kind 'plain': B has no order, and starts all but sharp; 'share': order of B turned over (nothing shared, ever)."""
    Om = np.zeros((4, 4)); Om[:2, :2] = Jm
    if kind == 'share': Om[2:, 2:] = -Jm
    M = np.array([[0, 1, 0, 0], [0, 0, -g, 0], [0, 0, 0, 1], [-g, 0, 0, 0]], float)
    N = np.diag([0, 2 * D, 0, 2 * D]); worst = 9
    for t in np.geomspace(1e-4, 3, 25):
        F = expm(np.block([[-M, N], [np.zeros((4, 4)), M.T]]) * t); E = F[4:, 4:].T; Q = E @ F[:4, 4:]
        for s in np.geomspace(1e-4, 1e4, 33):
            b = [1e-9, 1e-9] if kind == 'plain' else [s / 2, .5 / s]
            S = E @ np.diag([s / 2, .5 / s] + b) @ E.T + (Q + Q.T) / 2
            sc = np.diag(1 / np.sqrt(np.diag(S))); worst = min(worst, np.linalg.eigvalsh(sc @ (S + .5j * Om) @ sc)[0])
    return worst
def least(K):
    """least D (same on both pushes) with N + (i/2) K >= 0, exact for one 2x2 block: 2D >= |K|/2"""
    return abs(K) / 4

@check
def c08_plain_jitter(bad):
    "B plain, A quantum: least jitter sqrt(Da Db) = quantum x g/4; under it chances go below nought (exact; run " \
        "on starts)"
    D0 = least(1.0) if not bad else least(0.5)
    at, under = low('plain', D0 * 1.0001), low('plain', D0 * 0.6)
    return at > -1e-6 and under < -1e-6 and D0 == 0.25 , f"at the bound {at:.1e}, at 0.6 of it {under:.1e}"

@check
def c09_never_share(bad):
    "both quantum, a plain go-between: they never share only from quantum x g/2 up, twice as much (exact; run on starts)"
    D0 = least(2.0) if not bad else least(1.0)
    at, under = low('share', D0 * 1.0001), low('share', D0 * 0.6)
    return at > -1e-6 and under < -1e-6 and D0 == 0.5, f"at the bound {at:.1e}, at 0.6 of it {under:.1e}"

@check
def c10_a_quantum_a_trade(bad):
    "in the time two like swings need to trade all they have, a plain B costs pi/4 quanta each: whatever the " \
        "tie (exact; run)"
    out = []
    for g in (0.02, 0.005):                              # m = w = quantum = 1: trade rate g, whole trade at pi/g
        w1, w2 = math.sqrt(1 + g), math.sqrt(1 - g)
        ts = np.linspace(0.5 * math.pi / g, 1.5 * math.pi / g, 200001)
        qa = 0.5 * (np.cos(w1 * ts) + np.cos(w2 * ts)); pa = -0.5 * (w1 * np.sin(w1 * ts) + w2 * np.sin(w2 * ts))
        t = ts[np.argmin(qa ** 2 + pa ** 2)]; out.append(t * g / 4)
    want = math.pi / 4 if not bad else math.pi / 8
    return all(abs(x / want - 1) < .02 for x in out), f"{out[0]:.3f}, {out[1]:.3f} quanta (pi/4 = {math.pi/4:.3f})"

@check
def c11_colour(bad):
    "any colour, any memory: jitter of the reading >= (quantum^2/4) / jitter of the push, beat by beat (exact; run)"
    r, n = np.random.default_rng(11), 24; ok = True
    for _ in range(20):
        A = r.normal(size=(n, n)); Sf = A @ A.T + .1 * np.eye(n); Sn = np.linalg.inv(Sf) * (.25 if not bad else .2)
        e = np.linalg.eigvalsh(np.block([[Sn, .5j * np.eye(n)], [-.5j * np.eye(n), Sf]]))[0]
        e2 = np.linalg.eigvalsh(np.block([[Sn * .98, .5j * np.eye(n)], [-.5j * np.eye(n), Sf]]))[0]
        ok &= e > -1e-9 and e2 < -1e-9
    return ok, "just at the bound allowed, 2 % under it not"

@check
def c12_energy(bad):
    "energy kept on the mean for every start leaves no jitter, so one quantum; least heat = quantum x g/(2 " \
        "sqrt(ma mb)) (z3)"
    import z3
    Da, Db, ma, mb, g, h = z3.Reals('Da Db ma mb g h'); s = z3.Solver(); s.set('timeout', 30000)
    s.add(ma > 0, mb > 0, h > 0, Da >= 0, Db >= 0, 16 * Da * Db >= h * h * g * g)
    s.push(); s.add(Da / ma + Db / mb == 0, g != 0) if not bad else s.add(Da / ma - Db / mb == 0, g != 0)
    a = s.check(); s.pop()
    ht = z3.Real('ht'); s.push(); s.add(ht == Da * mb + Db * ma, 4 * ht * ht < h * h * g * g * ma * mb)
    b = s.check(); s.pop()
    s.push(); s.add(g > 0, ma == 2, mb == 3); c = s.check(); s.pop()   # not empty
    return a == z3.unsat and b == z3.unsat and c == z3.sat, f"heat nought with a tie: {a}; heat under the " \
        f"least: {b}; the case itself: {c}"

@check
def c13_mean_only(bad):
    "B feels the mean only: a far choice shows at once, in one pair, for sure; thing by thing it doesn't (exact)"
    up, dn = np.array([1, 0.]), np.array([0, 1.]); pl, mi = (up + dn) / 2 ** .5, (up - dn) / 2 ** .5
    pair = (np.kron(up, up) + np.kron(dn, dn)) / 2 ** .5
    def push(ask, mean):                                # chances for B's push, after the far one asked
        out = {}
        for f in ask:
            a = np.kron(np.eye(2), f) @ pair; p = a @ a; a = a / p ** .5; m = a[0] ** 2 - a[1] ** 2
            if mean: out[round(m, 9)] = out.get(round(m, 9), 0) + p
            else:
                for v, w in ((1., a[0] ** 2), (-1., a[1] ** 2)): out[v] = out.get(v, 0) + p * w
        return out
    def told(mean):
        x, y = push((up, dn), mean), push((pl, mi), mean)
        return .5 + .25 * sum(abs(x.get(k, 0) - y.get(k, 0)) for k in set(x) | set(y))
    a, b = told(not bad), told(False)
    return abs(a - 1) < 1e-12 and abs(b -
        .5) < 1e-12, f"guessing the far choice right: mean only {a:.3f}, thing by thing {b:.3f}"

@check
def c14_back_again(bad):
    "B a quantum swing, pushed two ways by A: fringes come back in full; no plain B could, its likeness was " \
        "e^(-2 x^2) (run)"
    n, x = 90, 1.2; a = np.diag(np.sqrt(np.arange(1, n)), 1); num = a.T @ a; q = a + a.T
    w, v = np.linalg.eigh(num + x / 2 * q); w2, v2 = np.linalg.eigh(num - x / 2 * q); s0 = np.eye(n)[0]
    def at(t): return v @ (np.exp(-1j * w * t) * (v.T @ s0)), v2 @ (np.exp(-1j * w2 * t) * (v2.T @ s0))
    f, g = at(math.pi); mid = abs(np.vdot(f, g)); f, g = at(2 * math.pi); end = abs(np.vdot(f, g))
    # likeness of what B's place shows, half way round
    qv, qe = np.linalg.eigh(q); f, g = at(math.pi); like = np.sum(abs(qe.T @ f) * abs(qe.T @ g))
    want = math.exp(-2 * x * x) if not bad else math.exp(-x * x)
    return abs(end - 1) < 1e-9 and abs(like - want) < 1e-3 and abs(mid -
        want) < 1e-3, f"half way: likeness {like:.4f}; at the end: fringes {end:.6f}"

@check
def c15_loss(bad):
    "a swing that only loses (to waves that are plain, no jitter) loses its own quantum: order x e^(-2 k t) (exact; run)"
    k, w, n, T = .05, 1.0, 40000, 10.0; M = np.array([[0, 1], [-w * w, -2 * k]]); O = Jm.astype(float); dt = T / n
    E = np.eye(2) + dt * M + dt * dt / 2 * M @ M
    for _ in range(n): O = E @ O @ E.T
    return abs(O[0, 1] / math.exp((-2 if not bad else -1) * k * T) - 1) < 1e-4, f"left after a time 10: {O[0,1]:.4f}"

# ---- ell and the field ------------------------------------------------------------------------------------------------
@check
def c16_bend(bad):
    "Einstein's law, trace: R = -56/L^2 - (k/3) T in eight; so where T = 0 the bend is one number in every " \
        "arrangement (exact)"
    D = 8 if not bad else 7
    lam = Fr(-(8 - 1) * (8 - 2), 2)                      # the constant, in 1/L^2: -21
    r0, slope = D * lam / Fr(D - 2, 2), -Fr(2, D - 2)      # R(1 - D/2) + D lam = k T
    light = Fr(4 - D, 4)                                 # trace of plain light's T, in units of F^2
    return r0 == -56 and slope == Fr(-1,
        3) and light == -1, f"R L^2 = {r0}, dR = {slope} k T; plain light's T in eight: {light} x F^2, not nought"

@check
def c17_lines(bad):
    "bend held by F lines, energy F^2 V(shape)/2: [partner, push] changes by F V' (hg - hF): one quantum; F " \
        "itself never moves"
    # thing A = shape (qa, pa), thing B = lines: place = partner th (qb), push = F (pb); [th, F] = hF
    ok = True
    for V in ({1: 1}, {2: 3, 1: -1}, {3: 1, 0: 5}):
        W = Al({(i, 0, 0, 0, 0, 0): Fr(c) for i, c in V.items()})
        dW = Al({(i - 1, 0, 0, 0, 0, 0): Fr(c * i) for i, c in V.items() if i})
        dth, dp = PB * W, -(Fr(1, 2) * (PB * PB * dW))
        left = br(dth, PA) + br(QB, dp); want = PB * dW * (HA - HBq) if not bad else PB * dW * (HA + HBq)
        ok &= (left - want).zero() and br(PB, PB * PB * W).zero()
    return ok, "nought only if the lines' quantum is the shape's; partner goes round once in 2 pi/e: F = N e x quantum"

@check
def c18_blind(bad):
    "field with tie xi in an even shape a^2 x flat, size a(t) any: law of a^3 f has no a in it just for xi = " \
        "3/14 (exact)"
    D, rnd = 8, random.Random(18)
    def left(xi, a, a1, a2):                             # what multiplies (a^3 f): xi a^2 R - (a^3)''/a^3
        R = Fr(2 * (D - 1)) * a2 / a ** 3 + Fr((D - 1) * (D - 4)) * a1 ** 2 / a ** 4
        return xi * a * a * R - (3 * a2 / a + 6 * (a1 / a) ** 2)
    xi = Fr(3, 14) if not bad else Fr(1, 6); ok = True
    for _ in range(50):
        v = [Fr(rnd.randint(1, 9), rnd.randint(1, 9)) for _ in range(3)]
        ok &= left(xi, *v) == 0 and left(xi + Fr(1, 100), *v) == Fr(14, 100) * (v[2] / v[0] + 2 * (v[1] / v[0]) ** 2)
    return ok, "a miss e of the tie leaves 14 e x (size's own rush): only that much is felt of the size"

@check
def c19_wave_bend(bad):
    "a wave of gravity (two kinds or twenty, no trace, square to its way) changes R by nought at first order (exact)"
    n, k = 8, [Fr(1)] + [Fr(0)] * 6 + [Fr(1)]; eta = [Fr(-1)] + [Fr(1)] * 7; rnd = random.Random(19); ok = True
    for _ in range(20):
        h = [[Fr(0)] * n for _ in range(n)]
        for i in range(1, 7):
            for j in range(1, i + 1): h[i][j] = h[j][i] = Fr(rnd.randint(-5, 5))
        tr = sum(h[i][i] for i in range(1, 7)); h[6][6] -= tr if not bad else 0
        kk = sum(eta[i] * k[i] ** 2 for i in range(n))
        khk = sum(eta[i] * eta[j] * k[i] * k[j] * h[i][j] for i in range(n) for j in range(n))
        trace = sum(eta[i] * h[i][i] for i in range(n))
        ok &= -khk + kk * trace == 0 and 7 * trace == 0   # flat part; bent part 7 h/L^2
    return ok, "so the 3/14 x bend doesn't feel it; h x slope x slope does"

def bits(k):
    v = math.sqrt(1 + 4 * k * k)
    return (v + 1) / 2 * math.log2((v + 1) / 2) - ((v - 1) / 2 * math.log2((v - 1) / 2) if v > 1 else 0)

@check
def c20_strength(bad):
    "gravity's least motion as the field feels it: k = pi x change of length, a swing (estimate)"
    lp = 1.616255e-35; rows = []
    for name, h in (("walls' reach a/sqrt3, smallest", .07), ("walls' reach, largest", .008),
                    ("one ell, 0.667 nm", lp / .667e-9), ("one ell, 10.607 um", lp / 10.607e-6), ("our sky, 1 "
                        "m", 1.8e-35)):
        k = math.pi * h * (1 if not bad else 10)
        rows.append((name, h, k, bits(k) if k > 1e-6 else k * k * (math.log2(1 / k / k) + 1.4427)))
    c20_strength.rows = rows
    return abs(rows[0][2] - .22) < .005 and abs(rows[2][1] / 2.42e-26 - 1) < .01, "; ".join(f"{n}: k {k:.2g}, {b:.1g} "
        f"bits" for n, h, k, b in rows)

@check
def c21_table(bad):
    "a plain gravity between two bodies d apart: least jitter of each, one-sided, sqrt(4 quantum G/d^3), no weight in it"
    f = lambda d: math.sqrt((4 if not bad else 8) * HB * G / d ** 3)
    lpf = 1.74e-15 / f(.376); th = HB * G * 2e4 * .52 / KB
    m = 172e3 * U; k = 2 * G * (1.62e-8) ** 2 * (2.1e-18) ** 2 / (HB * 1e-9)
    c21_table.v = (f(1e-3), f(.1), f(.376), lpf, th, 87e-6 / m, k)
    return abs(f(1e-3) / 5.31e-18 -
        1) < .01, f"1 mm {f(1e-3):.1e}, 10 cm {f(.1):.1e}, 0.376 m {f(.376):.1e} m/s^2/rtHz; best orbit (1.74e-15) " \
        "{lpf:.1e} times over; " \
        f"warmth x loss {th:.0e} K/s; 87 mg over 172,000 H {87e-6/m:.0e}; two 16 ug drums 1 mm apart, two ways " \
            f"2.1e-18 m: {k:.0e} of a turn a second"

@check
def c22_steps(bad):
    "ell held by lines, ell^n ~ N: step of ell = ell/(n N), and N is known to one step only if ell is to 1/(n N) (exact)"
    ok = True
    for n in (4, 6):
        for N in (10 ** 3, 10 ** 6):
            st = (1 + 1 / N) ** (1 / n) - 1; ok &= abs(st * n * N - (1 if not bad else 2)) < 2e-3
    return ok, "step/ell = 1/(nN)"

@check
def c23_pairs(bad):
    "the bend by pairs of ways (28 in eight): a wave of gravity changes single ones, their sum never (exact)"
    n, rnd = 8, random.Random(23); eta = [-1] + [1] * 7; k = [Fr(1)] + [Fr(0)] * 6 + [Fr(1)]; ok = True; most = 0
    for _ in range(20):
        h = [[Fr(0)] * n for _ in range(n)]
        for i in range(1, 7):
            for j in range(1, i + 1): h[i][j] = h[j][i] = Fr(rnd.randint(-5, 5))
        h[6][6] -= sum(h[i][i] for i in range(1, 7))
        s = {(a, b): eta[a] * eta[b] * Fr(1, 2) * (k[a] ** 2 * h[b][b] + k[b] ** 2 * h[a][a] - 2 * k[a] * k[b] *
            h[a][b]) for a in range(n) for b in range(a)}
        if bad: s = {p: v for p, v in s.items() if 0 not in p}
        ok &= len(s) == 28 and sum(s.values()) == 0 and any(s.values())
        most = max(most, sum(v != 0 for v in s.values()))
    return ok, f"28 pairs, up to {most} change, sum 0; -56/L^2 = 2 x 28 x (-1/L^2)"

@check
def c24_sheet(bad):
    "a sheet of seven directions, tension s and things with trace t on it: jump of its mean bending = k(7 s - " \
        "t)/6 up to sign"
    n, ok, rnd = 7, True, random.Random(24)
    for _ in range(20):
        s, t = Fr(rnd.randint(1, 9)), Fr(rnd.randint(-9, 9)); K = Fr(7 * s - t, 6 if not bad else 7)
        ok &= K - n * K == -(n * s - t)                  
            # trace of [K_ij - h_ij K] = -k S_ij, S = -s h + t_ij, sign turned
    return ok, "so at a sheet, too: a number of the law, plus what lies on it"

@check
def c25_value(bad):
    "a field whose value the bend follows, -K exp(2 nu f) x room: mixed slope 2 nu of the bend; at nu = 0 none (exact)"
    f = lambda nu, x, a: -21 * math.exp(2 * nu * x) * a ** 7
    e = 1e-4; ok = True
    for nu in (0.0, .5, 1.0):
        d = (f(nu, e, 1 + e) - f(nu, -e, 1 + e) - f(nu, e, 1 - e) + f(nu, -e, 1 - e)) / 4 / e / e
        ok &= abs(d - (-21) * 2 * (nu if not bad else nu + .1) * 7) < 1e-4
    return ok, "a tie as a product, as strong as the bend itself times 2 nu"

def lean():
    """the Lean file passes, without gaps; and six broken copies are refused"""
    import subprocess, os, tempfile
    here = os.path.dirname(os.path.abspath(__file__)); src = open(os.path.join(here, 'Same911.lean')).read()
    def run(t):
        with tempfile.TemporaryDirectory(dir=here) as d:
            p = os.path.join(d, 'X.lean'); open(p, 'w').write(t)
            r = subprocess.run(['/root/sci/bin/lean/lean', p], capture_output=True, text=True, timeout=50)
            o = r.stdout + r.stderr
            return r.returncode == 0 and 'error' not in o and 'sorryAx' not in o
    cuts = [("br Vb pa = br Va pb := by\n  have h := law_br", "br Vb pa = -br Va pb := by\n  have h := law_br"),
            ("    g2 * ha = g1 * hb := by\n  have h := one", "    g1 * ha = g2 * hb := by\n  have h := one"),
            ("(n1 : g1 ≠ 0) (n2 : g2 ≠ 0) (law", "(n2 : g2 ≠ 0) (law"),
            ("F * (hg * W') + F * (hg * W') = hF", "F * (hg * W') = hF"),
            ("(onto : ∀ y, ∃ x, f x = y) (z", "(z"),
            ("  mul : ∀ x y, D (x * y) = D x * y + x * D y", "  mul : ∀ x y, D (x * y) = D x * y")]
    good = run(src); print('Same911.lean:', 'passes, no gaps' if good else 'FAILS'); n = 0
    for a, b in cuts:
        assert src.count(a) == 1, a
        bad = run(src.replace(a, b)); n += not bad
    print(f'{n} of {len(cuts)} broken copies refused'); sys.exit(not (good and n == len(cuts)))

def main():
    a = sys.argv[1:]
    if '--lean' in a: lean()
    if '--mutants' in a:
        caught = 0
        for f in CHECKS:
            try: ok = f(True)[0]
            except Exception as e: ok = False
            caught += not ok; print(('caught  ' if not ok else 'MISSED  ') + f.__name__)
        print(f"{caught} of {len(CHECKS)} broken copies caught"); sys.exit(caught != len(CHECKS))
    good = 0
    for f in CHECKS:
        ok, txt = f(False); good += bool(ok)
        print(('ok   ' if ok else 'FAIL ') + f.__name__ + ': ' + (f.__doc__ if '--selftest' not in a else '') + '\n    '
            '   -> ' + txt)
    print(f"{good} of {len(CHECKS)} hold"); sys.exit(good != len(CHECKS))
if __name__ == '__main__': main()
