#!/usr/bin/env python3
"""check_time_918.py: second reader of TIME-917.md and ROUND-918.md.  Own code, other roads than theirs.
--selftest: every check must hold; --mutants: each check, broken once, must fail; --words: the page's table of changes
against the pages and the rulings; no word: selftest and mutants."""
import math, os, re, sys
os.environ.setdefault("OMP_NUM_THREADS", "2")
from fractions import Fraction as F
import numpy as np, scipy.linalg as sl
PI = math.pi; C = 299792458.0; LP = 1.616255e-35; HK = 7.638232e-12   # hbar/k, K s
LH = C / (67.4e3 / 3.0856776e22) / math.sqrt(.685); ELL = (0.667e-9, 10.607e-6)
MUT = None; CH = []
def chk(f): CH.append(f); return f
def m(n): return MUT == n
ETA = np.array([-1., -1.] + [1.] * 7)
def dot(a, b, e=ETA): return float((np.asarray(a) * e * np.asarray(b)).sum())

# ---------- TIME-917, T (a) to (c)
@chk
def c01():
    ("T(a), whole moves: a push about one cut, then back about the cut beside it, is a step ASLANT: in time "
     "sinh(s) d, aside (1 - cosh s) d; only the small move is time alone. T(b): two stretches give time alone, "
     "for every size")
    s, d = .7, 1.9; ch, sh = math.cosh(s), math.sinh(s)
    push = lambda t, x, x0, s: (math.cosh(s) * t + math.sinh(s) * (x - x0),
        x0 + math.sinh(s) * t + math.cosh(s) * (x - x0))
    out = []
    for t, x in ((0, 0), (1.3, -2.), (4., 5.)):
        a = push(*push(t, x, 0., s), d, -s); out.append((a[0] - t, a[1] - x))
    ok = np.allclose(out, [out[0]] * 3) and np.allclose(sorted(map(abs, out[0])), sorted([sh * d, (ch - 1) * d]))
    e = 1e-5; a = push(*push(1., 2., 0., e), d,
        -e); ok &= abs(abs(a[0] - 1) / (e * d) - 1) < 1e-4 and abs(a[1] - 2) < 1e-9
    st = lambda t, x, t0, k: (t0 + k * (t - t0), k * x); b = [st(*st(t, x, 0., 1 / 3.), d,
        3. if not m("c01") else 2.) for t, x in ((0, 0), (1., 2.))]
    return bool(ok and abs(b[1][1] - 2) < 1e-12 and abs((b[1][0] - 1) - b[0][0]) <
        1e-12), "at s = 0.7: time %.3f d, aside %.3f d" % (sh, 1 - ch)
@chk
def c02():
    ("T(c) by flows on our sky, not by tables: of light's 15 flows 7 stand still at two moments p, q; just one of "
     "them goes together with the other six")
    import sympy as sp
    X = sp.symbols("t x y z"); g = [-1, 1, 1, 1]; x2 = sum(g[i] * X[i]**2 for i in range(4)); fl = []
    for a in range(4): fl.append([sp.Integer(i == a) for i in range(4)])
    for a in range(4):
        for b in range(a): v = [sp.Integer(0)] * 4; v[a] = X[b] * g[b]; v[b] = -X[a] * g[a]; fl.append(v)
    fl.append(list(X)); fl += [[2 * g[a] * X[a] * X[i] - x2 * sp.Integer(i == a) for i in range(4)] for a in range(4)]
    p, q = [dict(zip(X, v)) for v in ((-1, 2, 0, 1), (3, 1, 1, 1))]; co = sp.symbols("c0:15")
    V = [sum(co[k] * fl[k][i] for k in range(15)) for i in range(4)]
    eq = [v.subs(s) for v in V for s in ((p, q) if not m("c02") else (p,))]; M = sp.Matrix([[sp.diff(e,
        c) for c in co] for e in eq]); ns = M.nullspace()
    fix = [[sp.expand(sum(n[k] * fl[k][i] for k in range(15))) for i in range(4)] for n in ns]
    br = lambda u, v: [sp.expand(sum(u[j] * sp.diff(v[i], X[j]) - v[j] * sp.diff(u[i],
        X[j]) for j in range(4))) for i in range(4)]
    rows = []; B = [[br(u, v) for v in fix] for u in fix]; pts = [dict(zip(X, w)) for w in ((1, 2, 3, 5), (0, 1, -1,
        2), (2, 0, 1, 1), (3, -1, 4, 1))]
    for v in range(len(fix)):
        for pt in pts:
            for i in range(4): rows.append([B[u][v][i].subs(pt) for u in range(len(fix))])
    cen = len(fix) - sp.Matrix(rows).rank(); return len(
        fix) == 7 and cen == 1, "%d keep both; %d goes with all of them" % (len(fix), cen)
@chk
def c03():
    ("T(a) in the bent bulk, by whole moves: ruler less ruler, run on by 2 pi, is nothing done if the cuts never "
     "meet, and never comes home if they touch or cross")
    T = np.eye(9)[0]; w = lambda u, v: np.outer(u, ETA * v) - np.outer(v, ETA * u); S = np.eye(9)[2]; r = []
    far = np.array([0, .75, 1.25] + [0] * 6); edge = np.array([0, 1., 1, 1] + [0] * 5); cross = np.array([0, 0, .6,
        .8] + [0] * 5)
    for S2 in (far, edge, cross):
        D = w(T, S) - w(T, S2); k = abs(dot(S - S2, S - S2)); k = math.sqrt(k) if k > 1e-12 else 1.
        r.append(min(np.abs(sl.expm(D / k * s) - np.eye(9)).max() for s in (2 * PI, 4 * PI, 6 * PI)))
    return r[0] < 1e-9 and min(r[1:]) > 1 and not m("c03"), "off by %.0e; %.0f; %.0e" % tuple(r)
# ---------- which waves have a before and an after
@chk
def c04():
    ("bent bulk of eight, by sums over beats: at one spot the later and the earlier don't touch for lowest beats "
     "4, 5, 6 (3/14; one more; light), leave a constant for 7 (gravity), and a changing rest for 7.4 (weight)")
    import mpmath as mp; mp.mp.dps = 40
    # sum of weights x sin(beat t), by Abel: 2F1 at e^(2it)
    def rest(D, t):
        z = mp.e**(2j * mp.mpf(t)) * mp.mpf(1); a0 = mp.gamma(3.5) * mp.gamma(D) / mp.gamma(D - 2.5)
        return mp.im(a0 * mp.e**(1j * mp.mpf(D) * t) * mp.hyp2f1(3.5, D, D - mp.mpf(5) / 2,
            z * (1 - mp.mpf(10)**-25))), abs(a0 * mp.hyp2f1(3.5, D, D - mp.mpf(5) / 2, z * (1 - mp.mpf(10)**-25)))
    v = {D: [rest(D, t) for t in (.4, 1., 2.2)] for D in (4, 5, 6, 7, 7.4)}; small = lambda D: max(abs(a / b) for a,
        b in v[D])
    ok = max(small(D) for D in ((4, 5, 6) if not m("c04") else (4, 5, 7))) < 1e-12; g = [abs(a) for a,
        _ in v[7]]; h = [abs(a) for a, _ in v[7.4]]
    return bool(ok and max(g) / min(g) - 1 < 1e-12 and g[0] > 1 and max(h) / min(h) >
        1.1), "gravity: the same %.2f at three times" % g[0]
@chk
def c05():
    ("gravity's held wave, by hand: the first term of its depth spectrum leaves nothing, the next gives 4 pi "
     "(l/ct)^4; in five a rest as large as the likeness")
    import mpmath as mp; I = lambda s: mp.mpf(2)**s * mp.gamma(1 + s / 2) * mp.rgamma(1 - s / 2)     # int x^s J1 dx
    first = I(mp.mpf(2)); second = mp.diff(I, 4); c = second / (16 * PI) * 4 * PI**2 * (1 if not m("c05") else 2)
    y = mp.mpf("1e-3"); dens = 1 / (PI**2 * (mp.besselj(1, y)**2 + mp.bessely(1,
        y)**2)) / y**2; nxt = (dens * 4 - 1) / (y * y * mp.log(y)); return abs(first) < 1e-12 and abs(c - 4
            * PI) < 1e-9 and abs(dens - .25) < 1e-4 and .7 < nxt < 1.3, "4 pi = %.4f" % c
@chk
def c06():
    ("a growing sky's leak, from exact skies: pi/4 (1 - q)(H t)^2 holds for dark energy alone (q = -1) and for "
     "matter alone (q = 1/2); today's q: 5.7e-36 at 1 s")
    # rest of a weightless wave: (1/8 pi) (sum 2/(x x')) in the clock of light: dark energy H^2/(8 pi); matter 1/(8 pi
    # (3t)^2), H = 2/(3t)
    f = lambda q: PI / 4 * (1 - q); de = (1 / (8 * PI)) * 4 * PI**2; ma = (1 / 4) / (8
        * PI) * 4 * PI**2; H0 = 67.4e3 / 3.0856776e22
    return abs(f(-1) - de) < 1e-12 and abs(f(.5 if not m("c06") else 0) - ma) < 1e-12 and abs(f(-.53) * H0**2
        - 5.7e-36) < 1e-37, "pi/2, pi/8"
@chk
def c07():
    ("weight: seen far on, a heavy wave shows every one of its pushes inside light's cone, so what misses the "
     "later cone altogether is nought; light's wave shows none there")
    k = np.linspace(1e-6, 12, 400001); g = k * np.exp(-(k - 2)**2 * 2); t = 2000.
    def u(v, mass): w = np.sqrt(k * k + mass * mass); return np.trapezoid(g * np.exp(1j * (k * v * t - w * t)), k)
    r = []
    for v in (.8, .894, .95):
        ks = v / math.sqrt(1 - v * v); w3 = (ks * ks + 1)**1.5; r.append(abs(u(v,
            1. if not m("c07") else 0.)) / (np.interp(ks, k, g) * math.sqrt(2 * PI * w3 / t)))
    return max(abs(x - 1) for x in r) < .03 and abs(u(.8,
        0.)) < 1e-4, "found over foretold: " + ", ".join("%.3f" % x for x in r)
def ent(v): v = np.maximum(v,
    1 + 1e-14); return ((v + 1) / 2 * np.log2((v + 1) / 2) - (v - 1) / 2 * np.log2((v - 1) / 2)).sum()
def lane(l, R, g, al=.06, n=6):
    """one lane of light round a spot.  A moment's two cones, T long and d apart, are by light's own moves a ball R
    and all beyond R + g, 2d/T = (g/(2R+g))^2"""
    h0 = g / n; out = []; x = g / 2
    while x < R * 1e3: h = max(h0, al * x); out.append((x + h / 2, h)); x += h
    inn = []; x = g / 2
    while x < R * (1 - 1e-9): h = min(max(h0, al * x), max(al * (R - x), R * 1e-3), R - x); inn.append((-(x + h / 2),
        h)); x += h
    c = inn[::-1] + [(-g / 2 + (i + .5) * h0, h0) for i in range(n)] + out; r = np.array([R + a for a,
        _ in c]); h = np.array([b for _, b in c]); N = len(r)
    d = np.diff(r); K = np.diag(h * l * (l + 1) / r**2); i = np.arange(N - 1); K[i, i] += 1 / d; K[i + 1,
        i + 1] += 1 / d; K[i, i + 1] -= 1 / d; K[i + 1, i] -= 1 / d
    K[0, 0] += 1 / r[0]; K[-1, -1] += 1 / h[-1]; s = 1 / np.sqrt(h); w, U = np.linalg.eigh(K * np.outer(s,
        s)); q = np.sqrt(w); X, P = (U / q) @ U.T / 2, (U * q) @ U.T / 2
    A = np.arange(len(inn)); B = np.arange(len(inn) + n, N); AB = np.r_[A, B]
    def S(I): L = np.linalg.cholesky(X[np.ix_(I,
        I)]); return ent(2 * np.sqrt(np.maximum(np.linalg.eigvalsh(L.T @ P[np.ix_(I, I)] @ L), .25)))
    sg = np.r_[np.ones(len(A)), -np.ones(len(B))]; L = np.linalg.cholesky(X[np.ix_(AB,
        AB)]); nu = 2 * np.sqrt(np.maximum(np.linalg.eigvalsh(L.T @ (P[np.ix_(AB, AB)] * np.outer(sg, sg)) @ L), 1e-30))
    return S(A) + S(B) - S(AB), np.maximum(0, -np.log2(nu)).sum()
@chk
def c08():
    ("how much, by another road and with a clean pause of 3.3 ns: 2.6 bits in common a lane (upper mark 1.7), 15 "
     "(10) for the six; two meshes agree; doubling the time adds under 1/6")
    hole = 6 * lane(1, math.sqrt(6.), 1.)[0]; x = C * 1.; R = math.sqrt(x / 8); a = lane(1 if not m("c08") else 0, R,
        1.); b = lane(1, R, 1., .1, 4); d = lane(1, R * math.sqrt(2), 1.)
    return abs(a[0] - b[0]) < .01 and abs(a[1] - b[1]) < .03 and abs(a[0] - 2.56) < .02 and abs(a[1]
        - 1.72) < .02 and .09 < d[0] - a[
            0] < 1 / 6 and .25 < hole < .4, (
        "%.2f; %.2f a lane, %.0f; %.0f for six; a doubling adds %.3f; "
        "48 clocks with one clock's pause: %.2f for six") % (a[0], a[1], 6 * a[0], 6 * a[1], d[0] - a[0], hole)
@chk
def c09():
    ("all of light's lanes, not six: what is in common grows as the time over the pause itself, 0.025 bits x T/d, "
     "so some 7 million bits for 1 s and 3.3 ns")
    out = []
    for R in (10, 20): out.append(sum(2 * (2 * l + 1) * lane(l, R, 1., .12, 4)[0] for l in range(1,
        14 * R if not m("c09") else 2)) / (8 * R * R))
    return .021 < out[0] < .026 and .023 < out[1] < .027, "%.4f, %.4f bits a pause: %.0e in all" % (out[0], out[1],
        out[1] * C)
@chk
def c10():
    ("our sky's warmth: 2.725 K hides from 4.5e-13 s and 0.13 mm; light's likeness at one spot over 3.3 ns is "
     "down by e^-15,000")
    t = HK / (2 * PI * 2.725); x = 4 * PI * 2.725 / HK / C * (1 if not m("c10") else .5)
    return abs(t - 4.46e-13) < 1e-15 and abs(t * C - 1.34e-4) < 1e-6 and abs(x
        - 1.5e4) < 100, "%.3g s, %.3g m, %.0f" % (t, t * C, x)
@chk
def c11():
    ("steps on, one after another, do make steps back in the bare bulk: the round clock on by 2 pi - s is s back; "
     "with our plane in no sum of steps on is one back (its clock grows)")
    J = np.zeros((9, 9)); J[0, 1], J[1, 0] = -1, 1; s = .3; ok = np.allclose(sl.expm(J * (2 * PI - s)),
        sl.expm(-J * s)); n = np.array([0, 1.] + [0] * 6 + [-1.]); T = np.eye(9)[0]
    P = np.outer(n, ETA * T) - np.outer(T, ETA * n); a = [np.abs(sl.expm(P * s) - np.eye(9)).max() for s in (1, 2, 4, 8)]
    return bool(ok and (all(y > 1.9 * x for x, y in zip(a,
        a[1:])) if not m("c11") else a[1] < a[0])), "flat clock: off by " + ", ".join("%.0f" % x for x in a)
# ---------- ROUND-918, 1
def tower(nu, sg, N=900):
    x = (np.arange(N) + .5) * PI / 2 / N; h = x[1] - x[0]; V = (nu * nu - .25) / np.sin(x)**2 + (sg * sg
        - .25) / np.cos(x)**2
    return np.sqrt(sl.eigh_tridiagonal(2 / h**2 + V, -np.ones(N - 1) / h**2, select="i", select_range=(0, 2))[0])
def tow(nu, sg): a, b = tower(nu, sg, 700), tower(nu, sg, 1400); return b + (b - a) / 3
@chk
def c12():
    ("the beats, by plain steps: whole for gravity (from 7), light (from 6), the one-number field (7); and after "
     "HALF a round all three stand at the far spot with their SIGN TURNED, which the page leaves out")
    kinds = {"gravity": [(l, l + 2.5, s, p) for l in (2, 3) for s, p in ((3.5, l), (2.5, l + 1), (1.5, l))],
        "light": [(l, l + 2.5, s, p) for l in (1, 2) for s, p in ((2.5, l + 1), (1.5, l))], "number": [(l, l + 2.5,
            3.5, l) for l in (0, 1)]}
    low, sign, off = {}, set(), 0
    for k, L in kinds.items():
        for l, nu, sg, par in L:
            b = tow(nu, sg); off = max(off, np.abs(b - np.round(b)).max()); low[k] = min(low.get(k, 99),
                round(b[0])); sign |= {(-1)**(round(x) + (par if not m("c12") else 0)) for x in b}
    return off < 2e-3 and (low["gravity"], low["light"], low["number"]) == (7, 6,
        7) and sign == {
            -1}, "first beats 7, 6, 7; off by %.0e; the sign at the far spot after half a round: -1 for every wave" % off
@chk
def c13():
    ("the same by letting a round bump of the one-number field run: at half a round it is its own opposite, after "
     "one itself; a half-turn thing: 3.5 and whole steps, so its sign is turned after one")
    N = 500; x = (np.arange(N) + .5) * PI / 2 / N; h = x[1] - x[0]; w, U = sl.eigh_tridiagonal(2 / h**2 + 6
        / np.sin(x)**2 + 12 / np.cos(x)**2, -np.ones(N - 1) / h**2); f = np.exp(-((x - .7) / .25)**2) * x**3; c = U.T @ f
    run = lambda T: U @ (c * np.cos(np.sqrt(np.abs(w)) * T)); a = np.abs(run(PI if not m("c13") else 2 * PI)
        + f).max() / f.max(); b = np.abs(run(2 * PI) - f).max() / f.max()
    return a < .02 and b < .03 and abs(np.exp(-2j * PI * 3.5) + 1) < 1e-12, "off by %.3f, %.3f" % (a, b)
def bend(l, f): a = f * (LP * LP * l)**(1 / 3); return 1 / math.sqrt(1 / l**2 + 3 / a**2)
@chk
def c14():
    ("a round: bare 1.0e-34 to 4.1e-34; 2.5e-33 to 1.0e-32 s (a = 1.5 to 6 l5); held where the walls cross "
     "1.4e-17; 2.2e-13 s. TIME-917 gives the upper ends only")
    T = [2 * PI * bend(l, f) / C for l in ELL for f in (1.5, 6)]; W = [2 * PI * l / C for l in ELL]; w = [1.0e-34,
        4.1e-34, 2.5e-33, 1.03e-32]
    return all(abs(a / b - 1) < .03 for a, b in zip(T,
        w if not m("c14") else W * 2)) and abs(W[0] / 1.4e-17 - 1) < .01 and abs(W[1] / 2.22e-13
            - 1) < .01, "%.1e, %.1e, %.1e, %.1e; %.2e, %.2e" % (*T, *W)
@chk
def c15():
    ("one of 638's walls in, by stepping the law itself: gravity's first beats 6.20, 7.54, 8.92, 10.32: no round "
     "for its waves; with a wall that doesn't push: 7, 9, 11")
    from scipy.integrate import solve_ivp; from scipy.optimize import brentq
    def slope(D, rw): M = D * (D - 6); s = solve_ivp(lambda r, y: [y[1],
        -7 * math.tanh(r) * y[1] - M / math.cosh(r)**2 * y[0]], (-9, rw), [1., 7.], rtol=1e-9,
            atol=1e-12); return s.y[1, -1] / abs(s.y[:, -1]).max()
    def roots(rw): x = np.arange(6.05, 11.4, .21); v = [slope(a, rw) for a in x]; return [brentq(slope, a, b,
        args=(rw,), xtol=1e-7) for a, b, p, q in zip(x, x[1:], v, v[1:]) if p * q < 0]
    a = roots(math.atanh(1 / math.sqrt(3)) if not m("c15") else 0.); b = roots(0.); return np.allclose(a, [6.203,
        7.535, 8.916, 10.320], atol=2e-3) and np.allclose(b, [7, 9, 11], atol=1e-4), ", ".join("%.3f" % q for q in a)
@chk
def c16():
    ("is the round gone with our plane in? A round turns two times into one another, so what it keeps lies across "
     "both. What is across a flat plane's arrow, or an evenly growing one's, holds one time only: no round. "
     "Across the walls, or a plane that falls back, two are left: a round")
    def times(keep):                                                       # how many times are left across what is kept
        K = np.array(keep,
            float); B = sl.null_space(K * ETA); return int((np.linalg.eigvalsh((B.T * ETA) @ B) < -1e-9).sum())
    k = np.array([1, 4, 4, 4]) / 7.; H = np.eye(4) - 2 * np.outer(k - np.eye(4)[0],
        k - np.eye(4)[0]) / ((k - np.eye(4)[0]) @ (k - np.eye(4)[0])); X = np.array([0, 1.] + [0] * 6 + [-1.])
    # 638's four sheets: arrows with a part along the light arrow
    N = [np.r_[0, 0, 0, 0, 0, H[i, 1:], 0] - k[i] * X * 1. for i in range(4)]; N = [v + 0. for v in N]
    r = [times([X]), times([np.eye(9)[0]]), times([np.eye(9)[8]]), times(N[1:]), times(N)]
    return r == ([1, 1, 2, 2, 1] if not m("c16") else [2, 1, 2, 2,
        1]), "times left: flat plane %d, growing %d, falling back %d; 638's walls %d, walls and plane %d" % tuple(r)
# ---------- ROUND-918, 3: the long way
@chk
def c17():
    ("every way home, let go or not, has to leave our side: there our clock rises on each step (any push); let go "
     "from REST the edge comes after a quarter round, else anywhere between 0 and a half")
    r = np.random.default_rng(4); ok = True; hit = []
    for i in range(4000):
        # t = 0
        z = r.exponential() + .1; X = np.r_[0, 0, r.normal(size=6) * 0,
            0]; y = r.normal(size=6); s = z * z + y @ y; X = np.r_[0, (1 + s) / 2 / z, y / z, (1 - s) / 2 / z]
        k = r.normal(size=7) * (0 if i < 50 else 1.5); dz, dy = k[0], k[1:]; dt = math.sqrt(1 + k @ k); V = np.r_[dt,
            0, dy, 0] ; V = np.r_[dt, (y @ dy + z * dz) - dz * (1 + s) / 2 / z, dy - y * dz / z,
                -(y @ dy + z * dz) - dz * (1 - s) / 2 / z]
        ok &= abs(dot(X, X) + 1) < 1e-6 * s * s / z**2 + 1e-6 and abs(dot(V,
            V) + 1) < 1e-6 * (1 + s)**2 * (1
                + k @ k) / z**2 + 1e-6; Xp, Vp = X[1] + X[8], V[1] + V[8]; a = math.atan2(Xp,
                    -Vp); hit.append(a % PI if a % PI > 0 else PI)
    h = np.array(hit); q = h[:50] if not m("c17") else h[50:]; return bool(ok and np.allclose(q, PI / 2,
        atol=1e-9) and h.min() < .3 and h.max() > PI - .3), "in rounds: from rest 0.25; else %.2f to %.2f" % (h.min()
            / 2 / PI, h.max() / 2 / PI)
@chk
def c18():
    ("'one spot equally far from all moments': one in FIVE directions; in the bulk of eight a whole room of them, "
     "three numbers, the nearest 6e-25 to 2e-24; 1e-23 to 6e-23 m off, not 5.5e-8; 7.7e-4")
    # spots C with X.C the same for all moments X of an evenly growing sky
    def left(extra):
        r = np.random.default_rng(5); e = np.array([-1.] + [1.] * 4 + [-1.] + [1.]
            * extra); rows = []; Z = np.r_[[2.], np.zeros(extra)]
        for _ in range(60): n = r.normal(size=4); n /= np.linalg.norm(n); s = r.normal(); rows.append(np.r_[math.sinh(
            s), math.cosh(s) * n, Z] * e)
        # one number goes to 'length one'
        D = np.array(rows[1:]) - rows[0]; return 5 + 1 + extra - np.linalg.matrix_rank(D) - 1
    five = [l * math.asinh(LH / l) for l in ELL]; eight = [bend(l, f) * math.asinh(LH / bend(l,
        f)) for l in ELL for f in (1.5, 6)]
    ok = left(0) == 0 and left(3 if not m("c18") else 0) == 3 and abs(five[0] / 5.5e-8 - 1) < .01 and abs(five[1]
        / 7.7e-4 - 1) < .01 and 5e-25 < eight[0] < 7e-25 and 5e-23 < eight[3] < 7e-23
    return ok, "five: %.1e, %.1e m; eight: %s m" % (*five, ", ".join("%.1e" % x for x in eight))
@chk
def c19():
    ("'by ruler the past is 1.1e-7 m from now' says nothing: bent ways that are place-like all along join any two "
     "moments, in plain flat space too, and are as short as you like")
    T = 1.; L = [2 * math.sqrt((T / 2 * (1 + e))**2 - (T / 2)**2) for e in (1e-2, 1e-6, 1e-12)]
    if m("c19"): L = L[:1] * 3
    return L[0] > L[1] > L[2] and L[2] < 1e-5, "one second apart, in light seconds: " + ", ".join("%.1e" % x for x in L)
# ---------- ROUND-918, 2: the rulings
@chk
def c20():
    ("97 to the letter on a ring: one beat shared by all places, every joint at one and the same beat, and still "
     "every track comes round")
    T, P = 12, 5; beat = lambda s: s[1] % T; step = lambda s: ((s[0] * 3 + 1) % P,
        (s[1] + 1) % T if not m("c20") else s[1] + 1); ok = True
    for a in range(P):
        for b in range(P): ok &= all(beat((a, t)) == beat((b, t)) for t in range(T))
        s = (a, 0); seen = 0
        for k in range(1, T * P + 1):
            s = step(s); seen |= s == (a, 0)
        ok &= bool(seen)
    return bool(ok), "so what 97 lacks is: a beat never comes again"
@chk
def c21():
    ("97 to the letter with a far side whose clock runs back, as in DIMS-767's throat (its light cones are turned "
     "over there): both joints at one and the same beat, and home before the start. What shuts it is that the "
     "beat rises on BOTH sides")
    turned = []
    for n in (2, 3): k = math.sqrt(2 * n / (n - 1)); g = lambda x: np.array([[-math.cos(k * x), -math.sin(k * x)],
        [-math.sin(k * x), math.cos(k * x)]]); u = np.array([math.cos(k * PI / 2),
            math.sin(k * PI / 2)]); turned.append(u @ g(PI) @ u < 0 and u[0] < -.9)
    def trip(pace): t = 0; joints = [(t, t)]; t += 5 * pace; joints.append((t, t)); return t, all(a == b for a,
        b in joints)
    a, b = trip(-1 if not m("c21")
        else 1), trip(1); return all(turned) and a[1] and a[0] < 0 and b[
            0] > 0, "out at 0, wait 5 there, home at %d" % a[0]
@chk
def c22():
    ("what is written: M's words at 97, 128, 169, 218 and 484 as quoted in my page; neither page names 169 or "
     "218; and 'equally far from every place and moment of ours' stood in the record two days before ROUND-918 "
     "calls it new")
    sq = lambda f: re.sub(r"\s+", " ", open(f).read()); r = sq(DK + "/M-RULINGS-2026-10-03.md")
    q = ['Clock synchronizing doesn\'t need the relative time to match at both positions', "A genuine loop would me "
        "creating a paradox of transition from position 1 to position 1", "Not the same timeline. Not another "
            "timeline. A separate spacetime.", "that that universe is 1 hour ahead of ours", "there are no chaucy "
                "horizons"]
    if m("c22"): q.append("no track meets its own past, by M")
    a, b = sq(WHERE["TIME-917.md"]), sq(WHERE["ROUND-918.md"]); old = [f for f in ("CHECK-805.md", "EDGE-806.md",
        "BULK-805.md") if "equally far from every place and moment of ours" in sq(DK + "/" + f)]
    unread = "No second reader yet." in a and "No second reader yet." in b     # once my words are in, both name them
    return all(r.count(x) == 1 for x in q) and not (unread and re.search(r"\b(169|218)\b",
        a + b)) and len(old) == 3, ", ".join(old)
# ---------- ROUND-918, 5
@chk
def c23():
    ("the share of a partner set aside, by five acts on the whole one after another and for an uneven share too: "
     "with the thing + with the rest = 2 S always; an act on the partner itself does change it")
    r = np.random.default_rng(6); out = []; p = np.array([.5, .3, .2]); psi = np.zeros((3, 3, 4), complex)
    for i in range(3): psi[i, i, 0] = math.sqrt(p[i])
    S = lambda q: float(-sum(x * math.log2(x) for x in np.linalg.eigvalsh(q) if x > 1e-14)); two = 2 * S(np.diag(p))
    for k in range(5):
        A = r.normal(size=(12, 12)) + 1j * r.normal(size=(12, 12)); psi = np.einsum("abcd,rcd->rab",
            np.linalg.qr(A)[0].reshape(3, 4, 3, 4), psi)
        s = lambda ax: S(np.tensordot(psi, psi.conj(), (ax,
            ax)).reshape(int(np.prod([psi.shape[i] for i in range(3) if i not in ax])), -1))
        out.append((s([1, 2]) + s([0, 2]) - s([2])) + (s([1, 2]) + s([0, 1]) - s([1])))
    # a look at the partner itself
    bell = np.eye(2).reshape(-1) / 2**.5; whole = np.outer(bell,
        bell); seen = np.diag(np.diag(whole)); ab = lambda q: 2 * S(np.eye(2) / 2) - S(q)
    return max(abs(x - (two if not m("c23") else 2 * math.log2(3))) for x in out) < 1e-9 and abs(ab(whole)
        - 2) < 1e-9 and abs(ab(seen)
            - 1) < 1e-9, "2 S = %.3f bits, five times (2 log2 d = %.3f only for an even share)" % (two, 2 * math.log2(3))
@chk
def c24():
    ("a bend under a steady pull, by two roads that aren't theirs: how much of a wave is turned back on its way "
     "(law for the two parts), and the way's own count 2 int sqrt(m^2 - F^2 x^2) dx: both exp(-pi m^2/F); "
     "strong-field mark 1.3e18 V/m")
    from scipy.integrate import solve_ivp; ok = True; o = []
    for lam in (.4, 1.1):
        w = lambda t: math.sqrt(lam + t * t); th = lambda t: .5 * (t * w(t) + lam * math.asinh(t / math.sqrt(lam)))
        s = solve_ivp(lambda t, y: [t / (2 * w(t)**2) * np.exp(2j * th(t)) * y[1],
            t / (2 * w(t)**2) * np.exp(-2j * th(t)) * y[0]], (-40, 40), [1 + 0j, 0j], rtol=1e-9,
                atol=1e-11); x = np.linspace(-1, 1, 200001) * math.sqrt(lam)
        way = 2 * np.trapezoid(np.sqrt(np.maximum(lam - x * x, 0)),
            x) * (1 if not m("c24") else .5); o.append(abs(s.y[1, -1])**2 * math.exp(way))
    E = (9.1093837e-31)**2 * C**3 / (1.602176634e-19 * 1.054571817e-34); return max(abs(x - 1) for x
        in o) < .02 and abs(E / 1.32e18 - 1) < .01, "ratio %.3f, %.3f; %.2e V/m" % (*o, E)
@chk
def c25():
    ("a chain of bends, by hand: make a pair, end one leg on a line that comes in; of all four ways to end it "
     "only one hands the line on as it was, 1 in 4; summed over all four the later leg holds nothing of the line")
    r = np.random.default_rng(7); v = r.normal(size=2) + 1j * r.normal(size=2); v /= np.linalg.norm(v); s = np.array([
        [0, 1], [-1, 0]]) / 2**.5
    P = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1,
        -1])]; st = np.einsum("a,bc->abc", v, s); pr, same, mix = [], 0, np.zeros((2, 2), complex)
    for p in P: b = s @ p; o = np.einsum("ab,abc->c", b.conj(),
        st); q = np.linalg.norm(o)**2; pr.append(q); same += abs(abs(np.vdot(v,
            o))**2 / q - 1) < 1e-9; mix += np.outer(o, o.conj())
    return np.allclose(pr, .25) and same == (1 if not m("c25") else 4) and np.allclose(mix, np.eye(2) / 2), "1 in 4"

HERE = os.path.dirname(os.path.abspath(__file__)); DK = os.path.join(HERE, "..")
WHERE = {n: os.path.join(DK, n) for n in ("TIME-917.md", "ROUND-918.md", "M-RULINGS-2026-10-03.md")}


def words():
    """the word changes: every old one is gone from its page, or stands once"""
    here = os.path.dirname(os.path.abspath(__file__)); bad = n = 0
    for line in open(os.path.join(here, "..", "CHECK-TIME-918.md"), encoding="utf-8"):
        m = re.match(r"\| (?:\*\*In )?`([^`]+)`(?::\*\*)?[^|]* \| (.*) \|$", line.rstrip("\n"))
        if not m or not os.path.exists(os.path.join(here, "..", m[1])): continue
        text = " ".join(open(os.path.join(here, "..", m[1]), encoding="utf-8").read().split())
        for old, new in re.findall(r"«([^«»]*)» → «([^«»]*)»", m[2]):
            old = " ".join(old.replace("¦", "|").replace("⏎", " ").split()); n += 1
            if text.count(old) > 1: bad += 1; print("  ", m[1], text.count(old), "times:", old[:90])
    print("%d changes, %d bad" % (n, bad)); return 1 if bad else 0


if __name__ == "__main__":
    a = sys.argv[1:]; rc = 0
    if not a or "--selftest" in a:
        k = 0
        for f in CH:
            try: ok, d = f()
            except Exception as x: ok, d = False, repr(x)[:200]
            k += bool(ok); print("%s %s  %s\n       %s" % (f.__name__, "pass" if ok else "FAIL", f.__doc__, d))
        print("selftest: %d of %d pass" % (k, len(CH))); rc |= k != len(CH)
    if not a or "--mutants" in a:
        live = []
        for f in CH:
            MUT = f.__name__
            try: ok = f()[0]
            except Exception: ok = False
            if ok: live.append(MUT)
        MUT = None; print("mutants: %d of %d caught" % (len(CH) - len(live), len(CH)), live); rc |= bool(live)
    if "--words" in a: rc |= not words()
    sys.exit(rc)
