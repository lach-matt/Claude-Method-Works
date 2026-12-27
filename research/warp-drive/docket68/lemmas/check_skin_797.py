#!/usr/bin/env python3
"""CHECK-SKIN-797: second reader of SKIN-797.md (item 797).  Own code, own road; nothing of skin_797.py is imported.

Units: the hole's radius c = 1, light speed 1; a clock is 1.  f = 1 - 1/r^2; the seam at r = a, pace q = sqrt f(a),
z = a^2 - 1; k = l(l+2) for l lobes, m = k - 3; s = growth by far clocks; w = push gained for weight gained.
Road: the linear vacuum law is taken from the Ricci tensor itself, in the gauge that leaves nothing free for l > 1;
one gauge-free field Phi (Phi'' = (s^2 + V) Phi, ' by the light's own distance) carries all; each seam becomes one
condition on Phi and Phi' at the seam, in closed form.  So gauge ghosts can't enter.
exact:    c1 to c4, c6, c8 to c12, c16 (c5: exact as q goes to 0)        computed: c5, c7, c14, c15 (round waves)
estimate: c13 (how small the first ripple is), the scaling in c15
READ:     c = 1.52e9 least lengths; writes; E = 4.1e27 quanta; 1.2 E (height/thickness)^2 at 760 (CHECK-QB-793)
Closed here: how shares are found or read; coupled sides; states of light that keep a face quiet.
Run: --selftest (one line a check), --mutants (each check with one thing broken must fail), or nothing (both).
"""
import cmath
import functools
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

PI, CL5 = math.pi, 1.52e9
G5 = CL5 ** -3
E1 = 3 * PI / 8 / G5                            # the hole's weight, in quanta of 1/c
WR = (3.7e25, 9.3e28)


# ---------- the law, from the Ricci tensor ----------
@functools.lru_cache(None)
def ricci():
    t, r, th, ph, ps, s, k = sp.symbols("t r th ph ps s k")
    f = 1 - 1 / r**2
    H0, H1, H2, K = [sp.Function(n)(r) for n in ("H0", "H1", "H2", "K")]
    Y, T, X = sp.Function("Y")(th), sp.exp(s * t), [t, r, th, ph, ps]
    g = sp.diag(-f, 1 / f, r**2, r**2 * sp.sin(th)**2, r**2 * sp.sin(th)**2 * sp.sin(ph)**2)
    h, gi, N = sp.zeros(5), g.inv(), range(5)
    h[0, 0], h[1, 1], h[0, 1], h[1, 0] = f * H0 * Y * T, H2 * Y * T / f, H1 * Y * T, H1 * Y * T
    for i in (2, 3, 4):
        h[i, i] = g[i, i] * K * Y * T
    G = [[[gi[a, a] * (sp.diff(g[a, b], X[c]) + sp.diff(g[a, c], X[b]) - sp.diff(g[b, c], X[a])) / 2 for c in N]
          for b in N] for a in N]
    C = [[[sp.diff(h[b, c], X[d]) - sum(G[e][d][b] * h[e, c] + G[e][d][c] * h[b, e] for e in N) for d in N]
          for c in N] for b in N]
    dG = [[[gi[a, a] * (C[a][c][b] + C[a][b][c] - C[b][c][a]) / 2 for c in N] for b in N] for a in N]

    def cov(a, b, c, d):
        return sp.diff(dG[a][b][c], X[d]) + sum(G[a][d][e] * dG[e][b][c] - G[e][d][b] * dG[a][e][c]
                                                - G[e][d][c] * dG[a][b][e] for e in N)
    y2 = -2 * sp.cos(th) / sp.sin(th) * sp.diff(Y, th) - k * Y

    def ric(b, c):
        e = sum(cov(a, b, c, a) - cov(a, a, b, c) for a in N)
        return sp.simplify(sp.expand(e.subs(sp.diff(Y, th, 3), sp.diff(y2, th)).doit()
                                     .subs(sp.diff(Y, th, 2), y2).doit() / T))
    F = (H1, H2, K)
    v, dv = sp.symbols("h1 h2 h3"), sp.symbols("d1 d2 d3")
    low = lambda e: e.subs(H0, H2 + K).doit()                                    # traceless part of the angles
    eqs = [low(ric(0, 1) / Y), low(ric(0, 2) / sp.diff(Y, th)), low(ric(1, 2) / sp.diff(Y, th))]
    to = {**{sp.diff(q, r): d for q, d in zip(F, dv)}}
    sol = sp.solve([sp.numer(sp.together(e.subs(to).subs(dict(zip(F, v))))) for e in eqs], dv, dict=True)[0]
    back = dict(zip(v, F))
    one = {sp.diff(q, r): sol[d].subs(back) for q, d in zip(F, dv)}
    two = {sp.diff(q, r, 2): sp.diff(sol[d].subs(back), r) for q, d in zip(F, dv)}
    con = low(ric(1, 1) / Y).subs(two).subs(one).doit().subs(dict(zip(F, v)))
    con = sp.numer(sp.together(con))
    h2 = sp.cancel(sp.solve(con, v[1])[0])
    return r, s, k, v, [sol[d] for d in dv], h2


@functools.lru_cache(None)
def field():
    """K, H1, H2, K' by Phi and Phi' (each a pair), times r^(3/2)"""
    r, s, k, v, d, h2 = ricci()
    f, m = 1 - 1 / r**2, k - 3
    d1, d3 = [sp.cancel(e.subs(v[1], h2)) for e in (d[0], d[2])]
    H = m + 6 / r**2
    D = lambda e: sp.diff(e, r) + sp.diff(e, v[0]) * d1 + sp.diff(e, v[2]) * d3
    ph = r**sp.Rational(3, 2) * (v[2] - f * v[0] / (r * s)) / H
    return r, s, k, v, d, h2, ph, D


def pot(r, m, bad=0):
    x = 1 / r**2
    return (1 - x) * (1296 * x**3 + (624 * m - 144 + bad) * x**2 + (36 * m * m - 432 * m) * x + 16 * m**3
                      + 60 * m * m) / (16 * r**2 * (m + 6 * x)**2)


def c1(mut=False):
    """one gauge-free field carries every lump"""
    r, s, k, v, d, h2, ph, D = field()
    f = 1 - 1 / r**2
    res = f * D(f * D(ph)) - (s**2 + pot(r, k - 3, 1 if mut else 0)) * ph
    ok = all(sp.cancel(sp.together(sp.diff(res, u) / sp.sqrt(r))) == 0 for u in (v[0], v[2]))
    low = min(pot(x, l * (l + 2) - 3) for l in range(2, 60) for x in np.linspace(1.0001, 6, 300))
    return ok and low > 0, "from the Ricci tensor, exactly; its hill V is above nought outside for 2 to 59 lobes"


def lean_poly(r, k, s, bad=1):
    m = k - 3
    g = (2 * k**3 * r**6 - k**3 * r**4 - 9 * k**2 * r**6 + 12 * k**2 * r**4 + 3 * k**2 * r**2 - 63 * k * r**4
         + 90 * k * r**2 - 18 * k + 27 * r**6 + 108 * r**4 - 297 * r**2 + 162)
    a = m * r**2 + 6
    return 3 * r**4 * a**2 * s**2 + g, bad * 6 * m * r**3 * (r**2 - 1) * a


def h2_poly(r, k, s):
    """H2 = 0 at the seam: the pack with the bend term"""
    m, a = k - 3, (k - 3) * r**2 + 6
    g = (2 * k**3 * (r**6 - r**4) - 9 * k**2 * r**6 + 3 * k**2 * r**4 + 6 * k**2 * r**2 - 36 * k * r**4 + 72 * k * r**2
         - 36 * k + 27 * r**6 + 135 * r**4 - 162 * r**2)
    return 6 * r**4 * a**2 * s**2 + g, -6 * r**3 * (2 * k + 3 * r**2 - k * r**2) * a


def c2(mut=False):
    """the seams' conditions in closed form"""
    r, s, k, v, d, h2, ph, D = field()
    f, m = 1 - 1 / r**2, k - 3
    P, R = ph, f * D(ph)
    K, H2, dK = v[2], h2, sp.cancel(d[2].subs(v[1], h2))
    nought = lambda e: all(sp.cancel(sp.together(sp.diff(e, u) / r**sp.Rational(3, 2))) == 0 for u in (v[0], v[2]))
    a, b = lean_poly(r, k, s, 1 if not mut else -1)
    one = nought((a * P + b * R) / (m * r**2 + 6)**2 - r**sp.Rational(3, 2) * (K + (r**2 - 1) * (H2 + K)))
    b2 = f * (m * r**2 - 18) / (2 * r * (m * r**2 + 6))
    two = nought((R + b2 * P) * (m * r**2 + 6) / (r**2 - 1) - r**sp.Rational(3, 2) * (dK - H2 / r))
    a3, b3 = h2_poly(r, k, s)
    three = nought((a3 * P + b3 * R) / (2 * (r**2 - 1) * (m * r**2 + 6)**2) - r**sp.Rational(3, 2) * H2)
    return one and two and three, "lean: the seam's own shape stays; full pack: Phi' = -f(m r^2 - 18)/(2r(m r^2 + 6)" \
        ") Phi, no s in it; pack + bend term: H2 = 0"


def c3(mut=False):
    """the pushes and bends used in c2, from the metric itself"""
    t, r, th, ph, ps, ep, s, k, a, x, h0, h1, h2, K, dK, dh0 = sp.symbols("t r th ph ps ep s k a x h0 h1 h2 K dK dh0")
    f, Y, T, X, N = 1 - 1 / r**2, sp.Function("Y")(th), sp.exp(s * t), [t, r, th, ph, ps], range(5)
    g0 = sp.diag(-f, 1 / f, r**2, r**2 * sp.sin(th)**2, r**2 * sp.sin(th)**2 * sp.sin(ph)**2)
    h = sp.zeros(5)
    h[0, 0], h[1, 1], h[0, 1] = f * (h0 + dh0 * (r - a)) * Y * T, h2 * Y * T / f, h1 * Y * T
    h[1, 0] = h[0, 1]
    for i in (2, 3, 4):
        h[i, i] = g0[i, i] * (K + dK * (r - a)) * Y * T
    g, gi = g0 + ep * h, g0.inv() - ep * g0.inv() * h * g0.inv()
    dF = [sp.diff(r - a - ep * x * Y * T, c) for c in X]
    nn = sp.expand(sum(gi[i, j] * dF[i] * dF[j] for i in N for j in N))
    n0, n1 = nn.subs(ep, 0), sp.diff(nn, ep).subs(ep, 0)
    n = [d * (1 - ep * n1 / (2 * n0)) / sp.sqrt(n0) for d in dF]
    nu = [sum(gi[i, j] * n[j] for j in N) for i in N]
    ext = lambda i, j: (sum(nu[c] * sp.diff(g[i, j], X[c]) for c in N) + sum(
        g[c, j] * sp.diff(nu[c], X[i]) + g[i, c] * sp.diff(nu[c], X[j]) for c in N)) / 2

    def both(A, i, j):
        e = A(i, j) + ep * x * T * (sp.diff(Y, X[i]) * A(1, j) + sp.diff(Y, X[j]) * A(i, 1)) if i else A(i, j)
        e = e.subs(r, a + ep * x * Y * T)
        return e.subs(ep, 0), sp.diff(e, ep).subs(ep, 0) / T

    def mixed(i):
        (A0, A1), (B0, B1) = both(ext, i, i), both(lambda p, q: g[p, q], i, i)
        return A1 / B0 - B1 * A0 / B0**2
    y2 = {sp.diff(Y, th, 2): -2 * sp.cos(th) / sp.sin(th) * sp.diff(Y, th) - k * Y}
    q = sp.sqrt(1 - 1 / a**2)
    kt = mixed(0) / Y
    m2, m3 = [e.doit() for e in (mixed(2), mixed(3))]
    ki = (m2 + 2 * m3).subs(y2) / Y
    want_t = -q / 2 * dh0 + s * h1 / q - h2 / (2 * a**3 * q)
    want_t += x * (s**2 / q**2 - (3 * a**2 - 2) / (a**4 * (a**2 - 1))) / q
    want_i = sp.Rational(3, 2) * q * (dK - h2 / a) + x * (k - 3 + 6 / a**2) / (a**2 * q) * (1 if not mut else -1)
    tf = m2 - m3 + x / (a**2 * q) * (sp.diff(Y, th, 2) - sp.cos(th) / sp.sin(th) * sp.diff(Y, th))
    left = [sp.simplify(e.subs(sp.sqrt(1 - 1 / a**2), 1 / b).subs(a, b / sp.sqrt(b**2 - 1))) for b in [sp.Symbol(
        "b", positive=True)] for e in (sp.simplify(kt) - want_t, sp.simplify(ki) - want_i, sp.simplify(tf))]
    ok = left == [0, 0, 0]
    # bend term, L = 2 q a: 2 dK_ij = L dG_ij; the seam's shift drops out of the uneven part, which leaves H2 = 0
    x_left = sp.simplify(1 - (a**2 - 1) / (2 * a) * (2 / (a * (a**2 - 1)) + 2 / a))
    return ok and x_left == 0, "clocks' pull, sideways bend and uneven bend of a shaken seam; with L = 2 q a the " \
        "seam's own shift drops out of the uneven part"


# ---------- the field, by numbers ----------
def wave(s, l, z, rtol=1e-11):
    """Phi, Phi' at r^2 = 1 + z of the wave that leaves or dies off far away; far part on a turned path"""
    s, m, r0 = complex(s), l * (l + 2) - 3, 4.0
    d, far = s.conjugate() / abs(s), 60 / abs(s) + 10
    F = lambda r, v: np.array([v[1], (s * s + pot(r, m)) * v[0]]) / (1 - 1 / r**2)
    v = solve_ivp(lambda t, v: d * (F(r0 + d * t, v) + s * v), [far, 0], np.array([1, -s], complex), rtol=rtol,
                  atol=1e-30, method="DOP853").y[:, -1]
    v = v / abs(v).max()

    def g(u, v):
        y = math.exp(u)
        r = 1 + y
        return y * r * r / (y * (2 + y)) * np.array([v[1], (s * s + pot(r, m)) * v[0]])
    return solve_ivp(g, [math.log(3.0), math.log(z / (1 + math.sqrt(1 + z)))], v, rtol=rtol, atol=1e-30,
                     method="DOP853").y[:, -1]


def lean(l, q, bad=1):
    k, z = l * (l + 2), q * q / (1 - q * q)

    def F(s):
        P, R = wave(s, l, z)
        a, b = lean_poly(math.sqrt(1 + z), k, s, bad)
        return a + b * R / P
    s0 = 1j * math.sqrt(k / 3) * (1 - 0.8 * z) + z * (k - 3) / (k + 3)
    s1, f0 = s0 * (1 + 1e-5), F(s0)
    for _ in range(30):
        f1 = F(s1)
        if f1 == f0 or abs(s1 - s0) < 1e-13:
            break
        s0, s1, f0 = s1, s1 - f1 * (s1 - s0) / (f1 - f0), f1
    return s1


def far(l, q):
    """the lean at any pace, however small: growth/q^2, and the share that the hill turns back"""
    k = l * (l + 2)
    s, z = 1j * math.sqrt(k / 3), 1e-9
    P, R = wave(s, l, z)
    rs = lambda z: math.sqrt(1 + z) + 0.5 * math.log(z / (1 + math.sqrt(1 + z))**2)
    a, b = (P - R / s) / 2 * cmath.exp(s * rs(z)), (P + R / s) / 2 * cmath.exp(-s * rs(z))
    A, B = a * cmath.exp(-s * rs(q * q)), b * cmath.exp(s * rs(q * q))
    return ((k - 3) / (k + 3) * (A - B) / (A + B)).real, abs(b / a)


def c4(mut=False):
    """is the lean real?  its law"""
    ok, rows = True, []
    r, k, s = sp.symbols("r k s")
    a, b = lean_poly(r, k, s)
    at = sp.factor(a.subs(r, 1))
    one = sp.solve(a.subs(k, 3), s**2)                                                 # one lobe: the hole swings
    ok = sp.simplify(at - (k + 3)**2 * (3 * s**2 + k)) == 0 and sp.simplify(one[0] + 1 / r**4) == 0 \
        and sp.simplify(b.subs(k, 3)) == 0
    for l, q in ((2, 0.1), (2, 0.01), (3, 0.01), (3, 0.005), (9, 0.01)):
        g = lean(l, q, -1 if mut else 1).real / q**2
        c, rho = (l * (l + 2) - 3) / (l * (l + 2) + 3), far(l, q)[1]
        ok = ok and c * (1 - rho) / (1 + rho) * 0.97 < g < c * (1 + rho) / (1 - rho) * 1.03
        rows.append("%d: %.2f" % (l, g))
    here = [(l, far(l, 1 / CL5)[0]) for l in (2, 3, 5, 7)]
    ok = ok and all(0.4 < g < 1 for _, g in here)
    return ok, "growth = q^2 (l^2 + 2l - 3)/(l^2 + 2l + 3), wobbling by the hill's echo (6 in 100 at most): %s; " \
        "at one least length itself %s; one lobe swings for ever, never grows (exact)" \
        % (", ".join(rows), ", ".join("%d: %.2f" % h for h in here))


def dying(l, q):
    """slope Phi'/Phi at the seam of the wave that neither grows nor swings"""
    m, z = l * (l + 2) - 3, q * q / (1 - q * q)

    def h(t, u):
        y = math.exp(t)
        r = 1 + y
        return y * r * r / (y * (2 + y)) * (pot(r, m) - u * u)
    return solve_ivp(h, [math.log(199.0), math.log(z / (1 + math.sqrt(1 + z)))], [-(l + 0.5) / 200], rtol=1e-9,
                     atol=1e-13).y[0, -1]


def c5(mut=False):
    """the pack, alike from both sides: no lump grows; a softer skin: the law"""
    worst = 9
    for l in (2, 3, 4, 6, 9, 20, 60):
        for q in (0.5, 0.1, 1e-3):
            m, r2 = l * (l + 2) - 3, 1 / (1 - q * q)
            b = q * q * (m * r2 - 18) / (2 * math.sqrt(r2) * (m * r2 + 6)) + (0 if not mut else 2 * l)
            worst = min(worst, -b - dying(l, q))
    l, q, out = 3, 0.01, []
    k, z = 15, 1e-4 / (1 - 1e-4)
    m, r = 12, math.sqrt(1 + z)

    def cond(s, w):                                                       # clocks' pull + (w + 2/3) sideways bend
        P, R = (v.real for v in wave(s, l, z))
        A = (3 * m**3 * r**8 * w - 4 * m**3 * r**8 - 3 * m**3 * r**6 * w + 8 * m**3 * r**6 + 3 * m**2 * r**10 * s * s
             - 18 * m**2 * r**8 - 18 * m**2 * r**6 * w + 21 * m**2 * r**6 + 18 * m**2 * r**4 * w + 30 * m**2 * r**4
             - 36 * m * r**8 * s * s + 36 * m * r**6 - 540 * m * r**4 * w - 216 * m * r**4 + 540 * m * r**2 * w
             + 288 * m * r**2 - 324 * r**6 * s * s - 1944 * r**2 * w - 324 * r**2 + 1944 * w + 648) \
            / (4 * r**5 * (m * r**2 + 6)**2)
        B = 3 * (m**2 * (r**6 - r**4) * w + m * r**8 * s * s - 2 * m * r**6 + 12 * m * (r**4 - r**2) * w + 7 * m * r**4
                 - 6 * m * r**2 + 6 * r**6 * s * s + 36 * (r**2 - 1) * w + 6 * r**2 - 12) \
            / (2 * r**2 * (r * r - 1) * (m * r**2 + 6))
        return A * P + B * R
    for W in (0.0, 0.02, 0.04):
        s = brentq(lambda s: cond(s, W / q**2), 0.3, 1.3, xtol=1e-7)
        out.append((s * s, 1 - W * (k + 3)))
    ok = worst > 0 and all(abs(a - b) < 3e-3 for a, b in out)
    return ok, "the pack's condition has no s in it, so s^2 is a real number, and it is below nought for every lump " \
        "tried (2 to 60 lobes, paces 0.5 to 0.001; least margin %.2f): it stands.  Softer: growth^2 %s" \
        % (worst, ", ".join("%.4f/%.4f" % o for o in out))


def c6(mut=False):
    """pack with the bend term: the seam gets a weight of the right sign, no lump grows"""
    worst = 9
    for l in (2, 3, 4, 6, 9, 20, 60):
        for q in (0.3, 0.1, 1e-3):
            k, r = l * (l + 2), 1 / math.sqrt(1 - q * q)
            a, b = h2_poly(r, k, 0.0)
            a1 = h2_poly(r, k, 1.0)[0] - a
            mu, nu = -a1 / b * (1 if not mut else -1), -a / b                 # Phi' = (mu s^2 + nu) Phi
            worst = min(worst, mu, nu - dying(l, q))
    return worst > 0, ("Phi' = (mu s^2 + nu) Phi with mu > 0: a thing of plain, right-signed weight at the end of a "
        "string; s^2 real and below nought (least margin %.2f).  760's ripples below nought are gone "
        "for even lumps") % worst


def c7(mut=False):
    """round: potential of the seam, and which way it falls"""
    q, res = 1e-2, []
    a0 = 1 / math.sqrt(1 - q * q)
    e0, p0 = -3 * q / a0, 1 / (a0**3 * q) + 2 * q / a0                           # each side, times 8 pi G5
    for w in (0.0, 0.5 / (3 * q * q), 2 / (3 * q * q)):
        def pull(a, w=w):                                                        # weight followed by the books
            sol = solve_ivp(lambda x, e: -3 * (e + p0 + w * (e - e0)) / x, [a0, a], [e0], rtol=1e-12, atol=1e-15)
            return 1 - 1 / a**2 - (sol.y[0, -1] * a / 3)**2
        h = 1e-6
        second = (pull(a0 + h) - 2 * pull(a0) + pull(a0 - h)) / h**2
        res.append((-second / 2 * q * q * (1 if not mut else 2), 1 - 3 * w * q * q))
    speed = lambda p: q * (2 * e0 / 3 + p) - 1 / a0**3                           # how its size speeds up, push p
    ok = all(abs(x - y) < 0.02 for x, y in res) and abs(speed(p0)) < 1e-9 and speed(0.99 * p0) < 0
    return ok, "growth^2 %s (by the seam's potential); without the push it falls inward, so a floor is enough: " \
        "'never fewer', not 'never changes'" % ", ".join("%.3f/%.3f" % r for r in res)


def c8(mut=False):
    """a size that can't change makes the weight fixed, not nought"""
    a, t, e0 = sp.symbols("a t e0")
    A, p = sp.Function("A")(t), sp.Function("p")(t)
    e = sp.Function("e")(t)
    books = sp.diff(e * A, t) + p * sp.diff(A, t)
    fixed = sp.simplify(books.subs(sp.diff(A, t), 0).doit().subs(sp.diff(A, t), 0) / A)
    free = fixed == sp.diff(e, t)                                                # says e' = 0 and no more
    back = sp.simplify(books.subs(e, 0).doit() - p * sp.diff(A, t)) == 0          # weight 0, push > 0: size fixed
    any_e0 = sp.simplify(books.subs(e, e0 if not mut else a * t).doit().subs(sp.diff(A, t), 0)) == 0
    return free and back and any_e0, "weight 0 and a push => fixed size; but fixed size => fixed weight, any amount"


def c9(mut=False):
    """can a count of bits give the bend term?"""
    N, a, T0, c0, c1_, L = sp.symbols("N a T0 c0 c1 L", positive=True)
    size, bend = 2 * sp.pi**2 * a**3, 6 / a**2
    count = size * (c0 + c1_ * bend)                                            # bits: size, next term, any shape
    act = T0 * count * (1 if not mut else N)                                    # - free energy by far clocks
    weight = -sp.diff(act, N) / size
    push = sp.diff(act, a) * a / (3 * N * size)
    act2 = N * L / (16 * sp.pi) * bend * size                                   # the bend term has the clocks in it
    w2 = sp.simplify(-sp.diff(act2, N) / size + 3 * L / (8 * sp.pi * a**2))
    p2 = sp.simplify(sp.diff(act2, a) * a / (3 * N * size) - L / (8 * sp.pi * a**2))
    return weight == 0 and push != 0 and w2 == 0 and p2 == 0, "heat x bits by far clocks is T0 x count, with no pace " \
        "in it, whatever next term the count has: weight nought, exactly.  The bend term is an energy at no heat"


def c10(mut=False):
    """one or two bits to 4 G5?"""
    q = 1 / CL5
    push = 1 / (4 * PI * G5 * q)
    face = 1 / (2 * PI * q)                                                     # heat for one who hovers there
    heat = [push / (n / (4 * G5)) / face for n in (1, 2)]
    ground = PI**2                                                              # sewn: half the sphere
    bits = [n * ground / (4 * G5) / (2 * PI**2 / (4 * G5)) for n in (1, 2)]
    ok = abs(heat[1 if not mut else 0] - 1) < 1e-12 and abs(bits[1 if not mut else 0] - 1) < 1e-12
    return ok, "one to 4 G5: heat %.0f x the face's and %.1f N sewn; two to 4 G5: %.0f x and %.0f N.  The page's " \
        "numbers need two" % (heat[0], bits[0], heat[1], bits[1])


def c11(mut=False):
    """edge or kink: the law's own line sum for still shapes, clocks N(x), size a(x)"""
    N, a, dN, da, q, k = sp.symbols("N a dN da q k", positive=True)
    lag = (6 * N * a * da**2 + 6 * a**2 * dN * da + 6 * N * a) / (16 * sp.pi)   # Einstein's law, ends taken off
    jump = lambda v: sp.diff(lag, v).subs({dN: k, da: q}) - sp.diff(lag, v).subs({dN: -k, da: -q})
    weight = -jump(dN) / a**3 * (1 if not mut else 2)                           # what must be added there, for each N
    push = jump(da) / (3 * N * a**2)
    ok = sp.simplify(weight + 6 * q / (8 * sp.pi * a)) == 0 and \
        sp.simplify(push - (2 * k / N + 4 * q / a) / (8 * sp.pi)) == 0
    return ok, "at a kink with no edge at all the same two asks come out: by the clocks the weight, by the size the " \
        "push.  So sewn nothing changes: 'the size is given' has to be a law of the seam, not a choice at an edge"


def c12(mut=False):
    """the still books, and how natural"""
    bad = 0
    for q in (0.3, 0.02, 1e-3):
        a = 1 / math.sqrt(1 - q * q)
        e, p = -6 * q / a / (8 * PI), (2 / (a**3 * q) + 4 * q / a) / (8 * PI)
        L = 2 * q * a
        eb, pb = -3 * L / (8 * PI * a * a), L / (8 * PI * a * a)
        ray = eb / q * 2 * PI**2 * a**3 / (3 * PI / 8) / a**2
        slant = (eb + pb) / eb                                                  # a ray along the seam: 2/3 of it
        bad = max(bad, abs(eb / e - 1), abs((p - pb) * 2 * PI * L - 1), abs(ray + 4), abs(slant - 2 / 3))
    q = 1 / CL5
    need = 3 * q / (4 * PI * G5)                                                # weight for each volume, c = 1
    natural = CL5**4 if not mut else CL5**3                                     # 1/l5^4
    ok = bad < 1e-9 and abs(need / natural / 1.03e-19 - 1) < 0.01
    return ok, "bend term L = 2 q a: -4 E straight, -8/3 E of it along the seam, never above nought; the rest of " \
        "the push is 1/(2 pi G5 L): exact at every size.  The weight wanted at one l5 is %.1e of a natural one " \
        "(page: 1.6e-10)" % (need / natural)


def c13(mut=False):
    """the lean in a write"""
    rows, ok = [], True
    for T in WR:
        e = 1e-9
        for _ in range(80):
            e = math.sqrt(2 * math.log(2 / e) / T)
        rows.append((e, e * CL5, far(3, e)[0] * e * e * T))
    # first ripple: waves carry (k m/2 pi^2) E Phi'^2; the lean weighs -(m + 6)/(2 m q^2) of that by its end alone
    k, m, om = 15, 12, math.sqrt(5)
    seed = math.sqrt(2 * PI**2 / (k * (m + 6) * om) / E1)                        # Phi = seed x q, three lobes
    top = 1 / (abs(k - 3j * om) * 0.9)                                          # H2 = 1 at Phi = top x q^2
    bear = [math.log(top * q / seed) for q in (rows[0][0], rows[1][0], 1 / CL5, 5e-7)]
    makes = far(3, 1 / CL5)[0] / CL5**2 * WR[0]
    ok = all(r[1] < (0.01 if not mut else 1e-9) for r in rows) and rows[0][2] > 5 * bear[0] and makes > 1e6
    return ok, "least pace for the stream %.1e, %.1e = %.0e, %.0e least lengths up; there it makes %.0f, %.0f " \
        "e-folds and bears %.0f, %.0f; at one l5 makes %.0e, bears %.0f; at 760 l5 bears %.0f" \
        % (rows[0][0], rows[1][0], rows[0][1], rows[1][1], rows[0][2], rows[1][2], bear[0], max(bear[1], 0), makes,
           bear[2], bear[3])


def around(ro):
    """light round the hole from a place to the one across"""
    xo, sg = 1 / ro, 1 if ro >= math.sqrt(2) else -1

    def I(x1, time):
        def g(u):
            x = x1 - sg * u * u
            w = 4 / math.sqrt((x1 + x) * sg * (1 - x1 * x1 - x * x))
            return w * math.sqrt(x1 * x1 - x1**4) / (x * x * (1 - x * x)) if time else w
        return quad(g, 0, math.sqrt(sg * (x1 - xo)), limit=200, epsabs=1e-9)[0]
    c = 1 / math.sqrt(2)
    lo, hi = (xo * (1 + 1e-12), c * (1 - 1e-7)) if sg > 0 else (c * (1 + 1e-7), xo * (1 - 1e-14))
    return I(brentq(lambda x: I(x, 0) - PI, lo, hi, xtol=1e-15), 1)


def c14(mut=False):
    """a knock that crosses the skin at once: faster than light, for whom?  loops?"""
    rs = lambda y: 1 + y + 0.5 * math.log(y / (2 + y))
    ys = 0.5 / CL5**2
    way = lambda y: 2 * (rs(y) - rs(ys)) * (1 if not mut else 0.1)                # down, over at once, up
    y = brentq(lambda u: around(1 + math.exp(u)) - 2 * (rs(math.exp(u)) - rs(ys)), math.log(1e-10), math.log(1e-3))
    gate = math.sqrt(2 * math.exp(y))
    ok = way(2.0) > around(3.0) and way(1e-6) > around(1 + 1e-6) and 5e-5 < gate < 2e-4
    return ok, "from 3c: %.0f clocks by the skin, %.1f round by light; the skin wins only below a pace of %.0e, %.0e " \
        "least lengths up.  The still clock never runs back on any step: no loop at one still seam (exact)" \
        % (way(2.0), around(3.0), gate, gate * CL5)


def c15(mut=False):
    """empty space's answer to the turn in a warm hole"""
    q, out = 1e-3, []
    for hq in (1.0, 0.3, 0.1):                                                  # thickness over height, by ruler
        # the clocks' pace n(x) by ruler: least q at the seam, slope 1 on both sides, the kink rounded within h
        h = hq * q
        n = lambda x: math.hypot(x, h) + q - h
        d1 = lambda x: x / math.hypot(x, h)
        d2 = lambda x: h * h / math.hypot(x, h)**3
        # round waves on a ray: n n'' - n'^2, and + 1 with the hole's own heat, each over n^3
        cold = lambda x: (n(x) * d2(x) - d1(x)**2) / n(x)**3
        warm = lambda x: (n(x) * d2(x) - d1(x)**2 + (1 if not mut else 0)) / n(x)**3
        I = lambda F: 2 * sum(quad(F, u, v, limit=300)[0] for u, v in ((0, h), (h, 10 * q), (10 * q, 1.0)))
        unit = 1 / q**2
        out.append((I(cold) / unit, I(warm) / unit))
    scale = 760.0**5
    ok = all(c > 0 and w > 1 for c, w in out) and out[-1][1] > 1.5 and out[-1][0] < 1.3 and scale > 2e14
    return ok, "round waves, in units of what the two cold sides take: cold %.2f, %.2f, %.2f, warm %.2f, %.2f, %.2f " \
        "(as thick as high, 0.3, 0.1): above nought, warm too.  One such unit is 4 E at 760 l5 and %.0e E at one l5" \
        % (*(c for c, _ in out), *(w for _, w in out), 4 * scale)


def c16(mut=False):
    """a face that takes something in"""
    dE = 1e-6
    a1 = math.sqrt(1 + dE)                                                       # the face of a hole of weight 1 + dE
    bits = 2 * PI**2 * (a1**3 - 1) / 4
    heat = dE * 3 * PI / 8 * 2 * PI
    q = 1 / CL5
    ok = abs(bits / heat - 1) < 1e-5 and abs((q * q if not mut else q) / 4.33e-19 - 1) < 0.01
    return ok, "its bits must grow by weight/heat (exact); with the count fixed and two outsides our end takes " \
        "%.1e E and is shut" % (q * q)


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16]


def main():
    arg, bad = sys.argv[1:] or ["--selftest", "--mutants"], 0
    if "--selftest" in arg:
        for i, c in enumerate(CHECKS, 1):
            ok, txt = c()
            bad += not ok
            print("c%-2d %s  %s: %s" % (i, "ok  " if ok else "FAIL", c.__doc__, txt), flush=True)
    if "--mutants" in arg:
        for i, c in enumerate(CHECKS, 1):
            try:
                caught = not c(True)[0]
            except (ValueError, ZeroDivisionError, OverflowError):
                caught = True
            bad += not caught
            print("m%-2d %s" % (i, "caught" if caught else "NOT CAUGHT"), flush=True)
    print("all good" if not bad else "%d bad" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
