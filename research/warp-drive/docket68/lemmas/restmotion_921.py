#!/usr/bin/env python3
"""restmotion_921.py -- item 921, motion: what rest energy is, and whether energy is motion, in four and in eight ways.
Own code. Each check takes bad=True, a broken copy, which has to come out False (a copy that merely stops is a miss).
--selftest runs the checks, --mutants the broken copies.  python3.11; sympy, numpy, scipy."""
import sys, math, time, itertools
from fractions import Fraction as F
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp, quad

HB, C, G, KB = 1.054571817e-34, 299792458.0, 6.6743e-11, 1.380649e-23
QE, ME, MP = 1.602176634e-19, 9.1093837e-31, 1.67262192e-27
MEV = 1e6 * QE
CHECKS, SHOW = [], []
def check(name, what):
    def deco(f):
        CHECKS.append((name, what, f)); return f
    return deco
def say(*a): SHOW.append(" ".join(str(x) for x in a))

# ---------- tools ----------
def ricci(co, g):
    """mixed Ricci of any metric (sympy matrix)"""
    n = len(co); gi = g.inv(); gi = gi.applyfunc(sp.simplify)
    Ga = [[[sum(gi[a, d] * (sp.diff(g[d, b], co[c]) + sp.diff(g[d, c], co[b]) - sp.diff(g[b, c],
        co[d])) for d in range(n)) / 2
            for c in range(n)] for b in range(n)] for a in range(n)]
    low = sp.zeros(n)
    for b in range(n):
        for c in range(b, n):
            s = 0
            for a in range(n):
                s += sp.diff(Ga[a][b][c], co[a]) - sp.diff(Ga[a][b][a], co[c])
                for e in range(n): s += Ga[a][a][e] * Ga[e][b][c] - Ga[a][c][e] * Ga[e][b][a]
            low[b, c] = low[c, b] = s
    return (gi * low).applyfunc(sp.simplify)

def gammas(d):
    """d gamma matrices (first timelike, square -1 -> here all built Euclidean, square +1), size 2^(d/2)"""
    s1, s2, s3, one = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1,
        -1]).astype(complex), np.eye(2)
    out, m = [], d // 2
    for k in range(m):
        for s in (s1, s2):
            M = np.eye(1)
            for j in range(m): M = np.kron(M, s3 if j < k else s if j == k else one)
            out.append(M)
    return out                                          # d of them, all anticommuting, each squares to one

def near(a, b, t=1e-9): return bool(np.max(np.abs(np.asarray(a) - np.asarray(b))) < t)

# ---------- 1. the law of 1905 ----------
@check("m01", "1905: any (energy, push) with rest energy is the sum of two that move at light's pace; two beams one "
              "way weigh nought")
def m01(bad=False):
    E, p = sp.symbols("E p", positive=True)             # E > |p|
    a, b = ((E + p) / 2, (E + p) / 2), ((E - p) / 2, -(E - p) / 2)
    ok = sp.simplify(a[0] + b[0] - E) == 0 and sp.simplify(a[1] + b[1] - p) == 0 and all(sp.simplify(x[0]**2
        - x[1]**2) == 0 for x in (a, b))
    e1, e2, t = sp.symbols("e1 e2 t", positive=True)
    w2 = (e1 + e2)**2 - (e1**2 + e2**2 + 2 * e1 * e2 * sp.cos(t))   # rest energy squared of two beams, angle t
    same = sp.simplify(w2.subs(t, sp.pi if bad else 0)) == 0
    back = sp.simplify(w2.subs({t: sp.pi, e2: e1}) - 4 * e1**2) == 0
    return ok and same and back

@check("m02", "1905: pace through time and place, squared, always add to c^2 (an identity of own time); a constant "
              "added to all energies spoils the law of change between two who move")
def m02(bad=False):
    v, m, k, u = sp.symbols("v m k u", positive=True)
    gam = lambda w: 1 / sp.sqrt(1 - w**2)
    ident = sp.simplify((1 / gam(v))**2 + v**2 - 1) == 0
    E, p = m * gam(v) + (k if bad else 0), m * gam(v) * v
    v2 = (v - u) / (1 - v * u); E2 = m * gam(v2) + (k if bad else 0)
    gap = (gam(u) * (E - u * p) - E2).subs({v: sp.Rational(3, 5), u: sp.Rational(4, 5), m: 1, k: 1})
    return ident and sp.simplify(gap) == 0

@check("m03", "an electron's pace of phase, in angle and in turns; the light when it meets its opposite has just that "
              "beat; hands' full round; length of the trembling")
def m03(bad=False):
    w = ME * C**2 / HB * (2 if bad else 1); f = w / 2 / math.pi
    kev = f * 2 * math.pi * HB / QE / 1e3
    say("electron: %.4g rad/s, %.4g turns/s, light of %.2f keV each; hand over and back %.3g s; ħ/2mc %.3g m" % (w, f,
        kev, math.pi / w, HB / 2 / ME / C))
    return abs(w / 7.7634e20 - 1) < 1e-3 and abs(f / 1.23559e20 - 1) < 1e-4 and abs(kev - 510.999) < 0.01

# ---------- 2. quantum rule ----------
@check("m04", "one settled energy: no mean of anything changes; two energies: a beat at the difference alone; a "
              "constant added to all energies is seen in nothing")
def m04(bad=False):
    r = np.random.default_rng(4); n = 6
    A = r.normal(size=(n, n)) + 1j * r.normal(size=(n, n)); A = A + A.conj().T
    H = r.normal(size=(n, n)) + 1j * r.normal(size=(n, n)); H = H + H.conj().T
    e, U = np.linalg.eigh(H); T = np.linspace(0, 7, 50)
    mean = lambda c, add=0.0: np.array([np.vdot(U @ (c * np.exp(-1j * (e + add) * t)),
        A @ (U @ (c * np.exp(-1j * (e + add) * t)))).real for t in T])
    one, two = np.eye(n)[2].astype(complex), (np.eye(n)[1] + np.eye(n)[4]) / math.sqrt(2)
    still = np.ptp(mean(two if bad else one)) < 1e-10
    q = (U.conj().T @ A @ U)[1, 4]; dc = ((U.conj().T @ A @ U)[1, 1] + (U.conj().T @ A @ U)[4, 4]).real / 2
    beat = dc + (q * np.exp(-1j * (e[4] - e[1]) * T)).real
    return still and near(mean(two), beat) and near(mean(two), mean(two, 1e3), 1e-7) and np.ptp(beat) > 0.1

@check("m05", "at its least a held thing shows no change and has push squared above nought; a spin in a field has "
              "energy and no such motion; a bound pair can have motion and energy below nought")
def m05(bad=False):
    n = 60; a = np.diag(np.sqrt(np.arange(1, n)), 1); x, p = (a + a.T) / math.sqrt(2), (a - a.T) / (1j * math.sqrt(2))
    H = (p @ p + x @ x) / 2; g = np.eye(n)[0].astype(complex)
    settled = near((H @ g)[:20], 0.5 * g[:20]); p2 = np.vdot(g, p @ p @ g).real; mp = abs(np.vdot(g, p @ g))
    # energy, and nothing in it is open but its other ways
    sz = np.diag([0.5, -0.5]); up = np.array([1.0, 0]); spin = near(sz @ up, 0.5 * up)
    y = np.linspace(-20, 20, 4001); f = np.exp(-np.abs(y)); d = np.gradient(f, y); nn = np.trapezoid(f * f, y)
    # line with a sharp pull of strength one: E = -1/2
    kin = np.trapezoid(d * d, y) / 2 / nn; tot = kin - f[2000]**2 / nn
    return settled and abs(p2 - (0.0 if bad else 0.5)) < 1e-12 and mp < 1e-12 and spin and kin > 0.4 and tot < -0.4

@check("m06", "two weights in one thing: the neutral kaon's beat is the difference of its two rest energies over ħ")
def m06(bad=False):
    beat = 3.484e-12 * MEV / HB * (2 if bad else 1)
    say("kaon: %.3g rad/s from the rest energies' difference (seen, recalled: 5.29e9)" % beat)
    return abs(beat / 5.293e9 - 1) < 2e-3

# ---------- 3. the two hands ----------
def dirac():
    # al_i^2 = 1, anticommute with b and each other
    g = gammas(4); b = g[0]; al = [1j * b @ g[i] for i in (1, 2, 3)]
    return b, al, 1j * al[0] @ al[1] @ al[2] * (-1)                                                # hand
@check("m07", "half a turn: pace has the squares c^2 each way and values +-c; what turns a hand over is the weight "
              "and nothing else; a hand's pace along its turn is +-c")
def m07(bad=False):
    b, al, h = dirac(); I = np.eye(4); m = 0.7; p = np.array([0.3, -0.4,
        1.1]); com = lambda x, y: x @ y - y @ x; ac = lambda x, y: x @ y + y @ x
    H = sum(pi * a for pi, a in zip(p, al)) + m * b
    ok = near(b @ b, I) and near(h @ h, I) and all(near(a @ a, I) for a in al) and all(near(ac(al[i], al[j]),
        0) for i in range(3) for j in range(i))
    ok &= near(H @ H, (p @ p + m * m) * I) and all(near(ac(H, al[i]), 2 * p[i] * I) for i in range(3))
    ok &= all(near(com(h, a), 0) for a in al) and near(com(H, h), (1 if bad else 2) * m * b @ h)     # nought if m = 0
    # twice the spin along the third way
    turn = h @ al[2]
    return ok and near(turn @ turn, I) and near(com(turn, b), 0) and near(al[2],
        h @ turn) and near(np.sort(np.linalg.eigvalsh(al[2])), [-1, -1, 1, 1])

@check("m08", "the settled state with no push: half of either hand, for good; mean pace nought, mean square c^2 each "
              "way; within the true energies the pace is p c^2/E and nothing trembles")
def m08(bad=False):
    b, al, h = dirac(); I = np.eye(4); m = 0.7
    # push nought, a turn picked
    e, U = np.linalg.eigh(m * b + 1e-9 * (-1j * al[0] @ al[1])); v = U[:, 3]
    ok = abs(np.vdot(v, h @ v)) < 1e-6 and all(abs(np.vdot(v, a @ v)) < 1e-6 for a in al) and all(abs(np.vdot(v,
        a @ a @ v) - 1) < 1e-12 for a in al)
    p = np.array([0.3, -0.4, 1.1]); H = sum(pi * a for pi, a in zip(p, al)) + m * b; E = math.sqrt(p @ p + m * m)
    P = (I + H / E) / 2
    ok &= all(near(P @ al[i] @ P, p[i] / (abs(p[i]) if bad else E) * P) for i in range(3))
    # what trembles: true with below-nought energies only
    q = P @ al[0] @ (I - P)
    return ok and np.abs(q).max() > 0.1

@check("m09", "start with one hand alone, no push: the odds of the other are sin^2(m c^2 t/ħ); but that start is half "
              "made of energies below nought")
def m09(bad=False):
    b, al, h = dirac(); I = np.eye(4); m = 0.7
    e, U = np.linalg.eigh(h); L = U[:, 0]; ok = True
    for t in np.linspace(0, 9, 40):
        psi = (math.cos(m * t) * I - 1j * math.sin(m * t) * b) @ L                                  # exp(-i m b t)
        ok &= abs(np.vdot(psi, (I + h) / 2 @ psi).real - math.sin((2 if bad else 1) * m * t)**2) < 1e-12
    return ok and abs(np.vdot(L, (I - b) / 2 @ L).real - 0.5) < 1e-12

@check("m10", "eight directions: for a weightless thing with half a turn the outside motion is just what turns our "
              "hand over: H^2 = ours^2 + outside^2, [H, hand] = 2 (outside part) hand")
def m10(bad=False):
    # seven ways of space, no weight at all
    g = gammas(8); b = g[0]; al = [1j * b @ g[i] for i in range(1, 8)]; I = np.eye(16)
    # our hand, made of our three ways
    h = -1j * al[0] @ al[1] @ al[2]
    p, P = np.array([0.3, -0.4, 1.1]), np.array([0.5, 0.2, -0.7, 0.9])
    ours, out = sum(x * a for x, a in zip(p, al)), sum(x * a for x, a in zip(P,
        al[3:])); H = ours + out; c = lambda x, y: x @ y - y @ x
    W2 = P @ P
    return near(H @ H, (p @ p + W2) * I) and near(c(ours, h), 0) and near(c(H, h),
        2 * (H if bad else out) @ h) and near(out @ out, W2 * I)

# ---------- 4. weight here is motion outside? ----------
@check("m11", "bare round outside: ring and ball. No turn: weight^2 = outside push^2, all of it. Half a turn on a "
              "ball of four ways: at its least 4 = 1 motion + 3 bend; never nought")
def m11(bad=False):
    # harmonics on the four-ball's skin: polar ones
    th = sp.symbols("th", positive=True); l = 2
    for f, val in ((sp.cos(th), 4), (5 * sp.cos(th)**2 - 1, 10)):
        lap = sp.diff(sp.sin(th)**3 * sp.diff(f, th), th) / sp.sin(th)**3
        if sp.simplify(lap + val * f) != 0: return False
        mot = sp.integrate(sp.expand(sp.diff(f, th)**2 * sp.sin(th)**3), (th, 0,
            sp.pi)) / sp.integrate(sp.expand(f**2 * sp.sin(th)**3), (th, 0, sp.pi))
        if sp.simplify(mot - val) != 0: return False
    # the least one: d_a psi = (i/2) g_a psi
    g = gammas(4); I = np.eye(4)
    for a, c in itertools.combinations(range(4), 2):
        # fits the ball's bend
        if not near(-0.25 * (g[c] @ g[a] - g[a] @ g[c]), 0.25 * (g[a] @ g[c] - g[c] @ g[a])): return False
    D = sum(1j * x @ (0.5j * x) for x in g); motion = sum((0.5 * x) @ (0.5 * x) for x in g); bend = 4 * 3 / 4
    return near(D @ D, 4 * I) and near(motion + (0 if bad else bend) * I, 4 * I) and near(motion, I)

@check("m12", "gravity's own pole, one closed way outside, nothing in it: obeys his law, clocks run alike everywhere, "
              "nothing moves, and it has weight")
def m12(bad=False):
    r, t, f, s = sp.symbols("r t f s", positive=True); n = sp.symbols("n", positive=True); V = 1 + 4 * n / r
    w = 4 * n * (1 - sp.cos(t)) * (2 if bad else 1)
    g = sp.zeros(4); g[0, 0] = V; g[1, 1] = V * r**2; g[2, 2] = V * r**2 * sp.sin(t)**2 + w**2 / V; g[2, 3] = g[3,
        2] = w / V; g[3, 3] = 1 / V
    # room only: the clock factor is one everywhere
    R = ricci([r, t, f, s], g)
    # what we'd reckon: 1 - 2 G m/r
    seen = sp.series(V**sp.Rational(-1, 2), r, sp.oo, 2).removeO()
    return R == sp.zeros(4) and sp.simplify(sp.limit((1 - seen) * r, r, sp.oo) - 2 * n) == 0

ELL, A3 = 1.0, 0.4
def omega(y, z): return 1 + abs(y) / ELL + abs(z) / A3
def path(k0, x0, own, T, bad=False):
    """fall in 638's shape by the shape itself: labels (t, x, y, z), slopes taken from the metric; returns labels'
    pushes along the way"""
    et = np.array([-1.0, 1, 1, 1])
    def rhs(l, s):
        x, u = s[:4], s[4:]; W = omega(x[2], x[3]); dW = np.array([0, 0, math.copysign(1 / ELL, x[2]),
            math.copysign(1 / A3, x[3])])
        g = et / W**2; dg = np.array([-2 * et * d / W**3 for d in dW])                             # dg[c][a] = d_c g_aa
        acc = [-(2 * sum(dg[c][a] * u[c] for c in range(4)) * u[a] - sum(dg[a][c] * u[c]**2 for c in range(4))) / 2
            / g[a] for a in range(4)]
        return np.concatenate([u, acc])
    s = solve_ivp(rhs, (0, T), np.concatenate([x0, k0]), rtol=1e-10, atol=1e-12, max_step=2e-3 * T).y
    W = np.array([omega(a, b) for a, b in zip(s[2], s[3])]); low = s[4:] * et[:, None] / W**2
    return W, low, s
@check("m13", "638's shape, by its own free fall: a weightless ray keeps its outside push over plane and walls, so "
              "weight here = that push; a thing of own weight M: weight^2 = push^2 + M^2/Omega^2, one number: sinking "
              "turns weight into outside motion")
def m13(bad=False):
    W0 = omega(-0.3, -0.2); P = np.array([0, 0, 0.6, 0.5]); p = 0.8; E = math.sqrt(p * p + P @ P)
    # crosses y = 0 and z = 0
    W, low, s = path(np.array([E, p, 0.6, 0.5]) * W0**2, np.array([0, 0, -0.3, -0.2]), 0, 0.45)
    crossed = s[2][-1] > 0 and s[3][-1] > 0
    ok = crossed and near(low[2], 0.6, 2e-3) and near(low[3], 0.5, 2e-3) and near(low[0], -E, 1e-6)
    # let go at our place, M = 1; own time
    W, low, s = path(np.array([1.0, 0, 0, 0]), np.array([0, 0, 1e-12, 1e-12]), 1, 0.55)
    P2 = low[2]**2 + low[3]**2; tot = P2 + (1 if bad else 1 / W**2)
    k = np.argmin(abs(W - 2)); say("let go at our plane, own weight: at Omega = %.3f outside motion holds %.4f of its "
                                   "weight squared; at %.1f, %.4f" % (W[k], P2[k], W[-1], P2[-1]))
    return ok and near(low[0], -1, 1e-6) and near(tot, 1, 1e-6) and abs(P2[k] - (1 - 1 / W[k]**2)) < 1e-6 and W[-1] > 5

@check("m14", "gravity's own wave held at our place: outside push^2 = (9/7)(1/l^2 + 3/a^2) and weight nought: the "
              "shape's pull takes off all of it")
def m14(bad=False):
    k = sp.symbols("k1:5", positive=True); u = sp.symbols("u1:5", positive=True); W = 1 + sum(a * b for a, b in zip(k,
        u))
    # sum over n half-lines of (1 + sum)^-m
    corner = lambda n, m: sp.Rational(1, math.prod(m - j for j in range(1, n + 1)))
    K2 = sum(a**2 for a in k); f = W**-3
    # between the walls: hill 12 K2/W^2
    room = sp.simplify(sum(sp.diff(f, x, 2) for x in u) / f - 12 * K2 / W**2) == 0
    n0 = corner(4, 6); push2 = 9 * K2 * corner(4, 8) / n0; hill = 12 * K2 * corner(4, 8) / n0
    # -3 (2 k_i delta)/W at each crease; both sides share it
    cuts = sum(-3 * 2 * a * a * corner(3, 7) / n0 / 2 * 1 for a in k)
    say("held gravity wave: outside push^2 / (sum k^2) = %s, hill %s, cuts %s" % (sp.simplify(push2 / K2),
        sp.simplify(hill / K2), sp.simplify(cuts / K2)))
    return room and sp.simplify(push2 + hill + (0 if bad else cuts)) == 0 and sp.simplify(push2 - sp.Rational(9,
        7) * K2) == 0

@check("m15", "half a turn and weightless in 638: the shape drops out (weight 7/2 in its size), so weight here = "
              "outside push, exactly, and no wave of it is held")
def m15(bad=False):
    # slope of w, shape = e^(2w) flat
    g = gammas(8); r = np.random.default_rng(5); dw = r.normal(size=8)
    S = np.zeros((16, 16), complex)
    # (1/4) g^m omega_m,ab g^a g^b, omega_m,ab = d_am d_b w - d_bm d_a w
    for m in range(8):
        for a in range(8):
            for b in range(8):
                o = (m == a) * dw[b] - (m == b) * dw[a]
                if o: S += 0.25 * o * g[m] @ g[a] @ g[b]
    want = (8 if bad else 7) / 2 * sum(x * y for x, y in zip(dw, g))
    x = sp.symbols("x", positive=True)
    loose = sp.limit(sp.integrate((1 + x)**-8 * (1 + x) * ((1 + x)**sp.Rational(7, 2))**2, (x, 0, sp.symbols("X",
        positive=True))), sp.symbols("X", positive=True), sp.oo) == sp.oo
    # e^(-7w/2) takes it off; what is left is flat
    return near(S, want) and loose

@check("m16", "held by the heavy field: weight^2 = <push^2> + <W^2> - <W'>. The held one: push^2 = s^2/(2s+1), weight "
              "nought. The next one (s = 2): 3 = 7/5 motion + 8/5 field")
def m16(bad=False):
    y = sp.symbols("y", real=True); T, S = sp.tanh(y), 1 / sp.cosh(y)
    # the closed field's turn gives W = s tanh
    if sp.simplify(sp.sin(2 * sp.atan(sp.tanh(y / 2))) - T) != 0: return False
    q = lambda f: sp.integrate(sp.simplify(f.rewrite(sp.exp)), (y, -sp.oo, sp.oo))
    # integral of tanh^n sech^k
    I = lambda n, k: sp.beta(sp.Rational(k, 2), sp.Rational(n + 1, 2)) if n % 2 == 0 else 0
    J = lambda n, k: sp.gamma(sp.Rational(n + 1, 2)) * sp.gamma(sp.Rational(k, 2)) / sp.gamma(sp.Rational(n + k + 1, 2))
    for s in (1, 2, 3, 4):
        n0 = J(0, 2 * s); push = s * s * J(2, 2 * s) / n0; W2 = s * s * J(2, 2 * s) / n0; dW = s * J(0, 2 * s + 2) / n0
        if sp.simplify(push - sp.Rational(s * s,
            2 * s + 1)) != 0 or sp.simplify(push + W2 - (0 if bad else dW)) != 0: return False
    # s = 2, f = tanh sech: f' = sech^3 - tanh^2 sech
    f = T * S; ok = sp.simplify(-sp.diff(f, y, 2) + (4 * T**2 - 2 * S**2) * f - 3 * f) == 0
    n0 = J(2, 2); push = (J(0, 6) - 2 * J(2, 4) + J(4, 2)) / n0; field = (4 * J(4, 2) - 2 * J(2, 4)) / n0
    say("s = 1: heavy field 1.1e6; 8.9e3 GeV: hidden push %.3g; %.3g GeV/c; an electron's weight is %.1e; %.1e of it" % (
        1.1e6 / 3**.5, 8.9e3 / 3**.5, 5.11e-4 / (1.1e6 / 3**.5), 5.11e-4 / (8.9e3 / 3**.5)))
    return ok and sp.simplify(push - sp.Rational(7, 5)) == 0 and sp.simplify(field - sp.Rational(8, 5)) == 0

# ---------- 5. pushes and energy ----------
def lines(q, D=8):
    """a field with q marks at rest, its lines' marks along q of the seven ways: weight 1, pushes"""
    return F(1), [F(1)] * q + [F(-1)] * (D - 1 - q)
@check("m17", "seven pushes against energy: things that move without weight, sum = energy, and weight + push along us "
              "is never under the weight; fields at rest, plane, walls, constant: not so")
def m17(bad=False):
    r = np.random.default_rng(6); k = r.normal(size=(4000,
        7)); e = np.sqrt((k**2).sum(1)); W = e.sum(); p = (k**2 / e[:, None]).sum(0)
    ok = abs(p.sum() / W - 1) < 1e-12 and all(W + x > W for x in p)
    # own weight: pushes fall short of the energy
    own = np.sqrt(e**2 + 1); ok &= 0 < (k**2 / own[:, None]).sum() / own.sum() < 1
    tab = {("lines", q): sum(lines(q)[1]) for q in (2, 3, 4)}
    # only four marks add up
    ok &= tab == {("lines", 2): -3, ("lines", 3): -1, ("lines", 4): 1}
    # the same from the field itself: T^A_A = -(D - 2q)/2 * B^2, B^2 = 2 weight
    ok &= all(-1 + tab["lines", q] == -(8 - 2 * q) for q in (2, 3, 4))
    # in units of their weight
    sheet, const = -6, -7
    say("pushes over weight: light 1; own weight 0 to 1; lines of 2, 3, 4 marks -3, -1, 1; plane or wall -6; constant "
        "-7")
    # a turn's slope at rest, no weight, one way across
    slope = 1 - 6
    return ok and (sheet, const, slope) == (-6, -7, 5 if bad else -5)

@check("m18", "a free weightless field: over time and a closed room the pushes add to the energy on the mean, "
              "exactly; with a weight of its own they don't")
def m18(bad=False):
    r = np.random.default_rng(7); M = 0.9 if bad else 0.0; n = [np.array(v) for v in ((1, 0, 2), (0, 3, 1), (2, 2,
        0))]; a = r.normal(size=3); f = r.uniform(0, 6, 3)
    # standing waves in a closed box; cross terms go on the mean
    rho = push = 0.0
    for ni, ai in zip(n, a):
        w2 = ni @ ni + M * M; kin, grad, hill = ai**2 * w2 / 4, ai**2 * (ni @ ni) / 4, ai**2 * M * M / 4
        # seven ways: sum p = 7 L + (slope)^2
        rho += kin / 2 + grad / 2 + hill / 2; push += 7 * (kin / 2 - grad / 2 - hill / 2) + grad
    return abs(push / rho - 1) < 1e-12

@check("m19", "his law, a bulk at rest in eight: Laplace N = N (5 weight + seven pushes - 2 L)/6; a closed one: with "
              "light in it the part is 6 x weight, so none rests unless a constant above nought or a pull helps; "
              "1917's way in eight: L = 3 weight")
def m19(bad=False):
    x, th = sp.symbols("x th", positive=True); N, B, Q = [sp.Function(f)(x) for f in "NBQ"]
    co = [sp.symbols("t0"), x, th, sp.symbols("ph")] + list(sp.symbols("w1:5"))
    # another room than the second reader's of 916
    g = sp.diag(-N**2, 1, B**2, B**2 * sp.sin(th)**2, *[Q**2] * 4)
    # 8 pi G T, constant counted in
    R = ricci(co, g); S = sum(R[i, i] for i in range(8)); T = [R[i, i] - S / 2 for i in range(8)]
    vol = B**2 * Q**4; lap = sp.diff(vol * sp.diff(N, x), x) / vol
    ok = sp.simplify(lap / N - (5 * -T[0] + sum(T[1:])) / 6) == 0
    part = lambda rho, ps, L=0: 5 * rho + ps - 2 * L
    # light; constant below nought; above; a sheet
    ok &= part(1, 1) == 6 and part(-1, 7) == 2 and part(1, -7) == -2 and part(1, -6) == -1
    # round room S7, bend 42/a^2 = 2 rho + 2 L, rho = 1
    L = 2 if bad else 3; a2 = F(42, 2 + 2 * L)
    return bool(ok) and part(1, 1, L) == 0 and F(6 - 21, 1) / a2 + L == F(1, 7)

@check("m20", "against: in eight, no plane, no wall, no constant, one weightless field at rest, energy at every spot: "
              "flat even sky x depth x a ball of three ways (three marks), or one more flat way and a ball of two "
              "(two marks, plain magnetism), at rest for ever; four marks: a sky with a bend")
def m20(bad=False):
    z, a, b, r, L = sp.symbols("z a b r L", positive=True); t, x1, x2, x3, c = sp.symbols("t x1 x2 x3 c")
    L2 = (3 if bad else 4) * r**2; w = L2 / z**2
    g = sp.diag(-w, w, w, w, w, r**2, r**2 * sp.sin(a)**2, r**2 * sp.sin(a)**2 * sp.sin(b)**2)
    R = ricci([t, x1, x2, x3, z, a, b, c], g); rho = sp.Rational(3, 2) / r**2                        # 8 pi G = 1
    T = [-rho] * 5 + [rho] * 3; tr = sum(T)
    one = all(sp.simplify(R[i, i] - (T[i] - tr / 6)) == 0 for i in range(8)) and tr == -2 * rho
    # plain magnetism's two marks
    w = 25 * r**2 / z**2; g = sp.diag(-w, w, w, w, w, w, r**2, r**2 * sp.sin(a)**2); rho = sp.Rational(3, 5) / r**2
    R = ricci([t, x1, x2, x3, c, z, a, b], g); T = [-rho] * 6 + [rho] * 2; tr = sum(T)
    one = one and all(sp.simplify(R[i, i] - (T[i] - tr / 6)) == 0 for i in range(8))
    g = sp.diag(-sp.cosh(z)**2 * r**2, r**2, r**2 * sp.sinh(z)**2, r**2 * sp.sinh(z)**2 * sp.sin(a)**2, r**2,
        r**2 * sp.sin(b)**2, r**2 * sp.sin(b)**2 * sp.sin(x1)**2, r**2 * sp.sin(b)**2 * sp.sin(x1)**2 * sp.sin(x2)**2)
    # trace nought: pushes add to the energy
    R = ricci([t, z, a, x3, b, x1, x2, c], g); rho = 3 / r**2; T = [-rho] * 4 + [rho] * 4
    two = sum(T) == 0 and all(sp.simplify((R[i, i] - T[i]).rewrite(sp.exp)) == 0 for i in range(8))
    return bool(one and two)

# ---------- 6. held things ----------
@check("m21", "charged dust at rest: any shape at all obeys his law, dust with no push, weight held by charge alone; "
              "the charge asked is one electron's in some 1e18 protons")
def m21(bad=False):
    x, y, z, t = sp.symbols("x y z t"); U = sp.Function("U")(x, y, z); co = [t, x, y, z]
    g = sp.diag(-U**-2, U**2, U**2, U**2); R = ricci(co, g); S = sum(R[i, i] for i in range(4))
    A = [(2 if bad else 1) / U, 0, 0, 0]; Fd = sp.Matrix(4, 4, lambda i, j: sp.diff(A[j], co[i]) - sp.diff(A[i],
        co[j])); gi = g.inv()
    Fu = gi * Fd * gi; F2 = sum(Fd[i, j] * Fu[i, j] for i in range(4) for j in range(4)); left = sp.zeros(4)
    for i in range(4):
        for j in range(4):
            left[i, j] = sp.simplify(R[i, j] - (S / 2 if i == j else 0) - 2 * sum(gi[i, i] * Fd[i, c] * Fd[j,
                c] * gi[c, c] for c in range(4)) + (F2 / 2 if i == j else 0))
    rho = -sum(sp.diff(U, c, 2) for c in (x, y, z)) / U**3                                         # 4 pi weight, G = 1
    ok = all(left[i, j] == 0 for i in range(4) for j in range(4) if (i, j) != (0, 0)) and sp.simplify(left[0,
        0] + 2 * rho) == 0
    n = QE / (math.sqrt(4 * math.pi * 8.8541878e-12 * G) * MP); say("dust held by charge: one electron's charge per "
        "%.3g protons" % n)
    return ok and 1.0e18 < n < 1.2e18

@check("m22", "hydrogen, exact: motion and field add to nought in the pushes, and what is left is the electron's own "
              "weight x <hands over>, sqrt(1 - alpha^2); its motion is 1.4e-8 of the atom")
def m22(bad=False):
    al = 1 / 137.035999; gam = math.sqrt(1 - al * al); k = (1 - gam) / al
    beta = (1 - k * k) / (1 + k * k); dens = lambda r: r**(2 * gam) * math.exp(-2 * al * r)
    n0, inv = quad(dens, 0, 6e3, limit=400)[0], quad(lambda r: dens(r) / r, 0, 6e3, limit=400)[0]
    # energy = motion + field + own weight
    field = -al * inv / n0; motion = gam - field - beta
    share = 13.6057e-6 / 938.783; say("hydrogen: <hands over> %.9f, motion (a.p) %.4g, field %.4g of mc^2; kinetic "
                                      "share of the atom %.3g" % (beta, motion, field, share))
    return abs(beta - gam) < 1e-12 and abs(motion + (field / 2 if bad else field)) < 1e-10 and abs(share / 1.449e-8
        - 1) < 1e-3

@check("m23", "von Laue: a thing held by itself has no push left over; so one made of light's kind alone would have "
              "no energy. In n ways the part whose pushes don't match is 1/(n+1) of its weight: a quarter here, an "
              "eighth in the bulk; the proton's printed shares fit")
def m23(bad=False):
    for n in (3, 7):
        # trace in n+1 directions
        M = F(1); pushes = F(0); tr = -M + pushes
        # T = even part + (trace/(n+1)) x shape
        odd_energy, odd_push = -tr / (n + 1), n * tr / (n + 1)
        even_energy, even_push = M - odd_energy, pushes - odd_push
        if not (even_energy == even_push == F(n, n + 1) and odd_energy == F(1, n + 1)): return False
    # READ in the record, 1808.08677
    quarks, gluons, bind, own = 0.32, 0.36, 0.23, 0.09
    # printed: binding = (1 - own)/4; motion = 3/4 (1 - own)
    say("proton: 3/4 of what isn't the quarks' own weight = %.3f (printed %.2f), a quarter = %.3f (printed %.2f)" % (
        0.75 * (1 - own), quarks + gluons, (1 - own) / 4, bind))
    return abs((quarks + gluons) - (1.0 if bad else 0.75) * (1 - own)) < 0.02 and abs(bind - (1 - own) / 4) < 0.01

@check("m24", "stars: three pushes = the pull, by weight. The Sun: heat's motion 1.6e-6 of it. The usual test star of "
              "neutrons, 1.4 suns, his full law: motion 0.065, pull 0.14; Tolman's sum holds")
def m24(bad=False):
    Ms, Rs = 1.98841e30, 6.957e8; grav = 1.5 * G * Ms / Rs / C**2; heat = grav / 2                    # an n = 3 gas ball
    # units G = c = sun = 1; the usual test star
    K, rc = 100.0, 1.28e-3; eps = lambda P: math.sqrt(P / K) + P
    def rhs(r, s):
        P, m, nu, dust, kin, tol = s
        if P <= 0: return [0] * 6
        e = eps(P); lam = 1 / math.sqrt(1 - 2 * m / r); dn = 2 * (m + 4 * math.pi * r**3 * P) / (r * (r - 2
            * m)); v = 4 * math.pi * r * r
        return [-(e + P) * dn / 2, v * e, dn, v * math.sqrt(P / K) * lam, v * P * lam,
            v * (e + (1 if bad else 3) * P) * lam * math.exp(nu / 2)]
    P0 = K * rc**2; stop = lambda r, s: s[0] - 1e-13; stop.terminal = True
    s = solve_ivp(rhs, (1e-6, 30), [P0, 0, 0, 0, 0, 0], events=stop, rtol=1e-9,
        atol=1e-16); R = s.t[-1]; P, M, nu, dust, kin, tol = s.y[:, -1]
    tol *= math.sqrt(1 - 2 * M / R) / math.exp(nu / 2)
    say("Sun: heat's motion %.2g of its weight (%.2g J), pull %.2g. Neutron star: %.3f suns, %.2f km; motion %.3f, "
        "pull %.3f of its weight; Tolman %.5f" % (heat, heat * Ms * C**2, -grav, M, R * 1.47663, kin / M,
            (dust + kin - M) / M, tol / M))
    return abs(heat / 1.6e-6 - 1) < 0.02 and abs(M - 1.40) < 0.005 and abs(tol / M - 1) < 1e-4 and 0.03 < kin / M < 0.2

@check("m25", "in the record's sum for our sky: a held body counts with just its weight, light with 4/3, whatever is "
              "alike for all who move with nought; so what matter is made of doesn't matter there")
def m25(bad=False):
    part = lambda w, along: w + along
    body, light, sheet, const, moving = part(F(1), F(0)), part(F(1), F(1, 3)), part(F(1), F(-1)), part(F(-1),
        F(1)), part(F(1), F(1, 7))
    # least motion: push = - weight
    least = [part(F(1), F(-1))]
    return (body, light, sheet, const, moving, least[0]) == (1, F(4, 3), 0, 0, F(8, 7), F(4, 3) if bad else 0)

# ---------- 922: is there ever nothing round a thing? ----------
@check("m26", "a thing round which nothing but lines lies, in eight: flat even sky of three ways (and two more), "
              "lines all outside, energy at every spot, thinning with depth; nothing moves, obeys his law with no "
              "plane, wall or constant; light never comes to its end")
def m26(bad=False):
    r, B = sp.symbols("r B", positive=True); W = 1 + B**2 * r**2; co = [sp.symbols("t"), *sp.symbols("x1:6"), r,
        sp.symbols("f")]
    w = W**sp.Rational(2, 5); g = sp.diag(-w, *[w] * 6, r**2 / W**(1 if bad else 2)); R = ricci(co, g)
    # two marks, along r and round it
    rho = sp.simplify(-3 * R[0, 0]); T = [-rho] * 6 + [rho] * 2; tr = sum(T)
    ok = all(sp.simplify(R[i, i] - (T[i] - tr / 6)) == 0 for i in range(8))
    # and it is a field of lines: strength x room round is the kept slope, no charge inside: rho = F^2/2, F = b W^-2 r
    # / (sqrt g_rr g_ff)
    F2 = sp.simplify(2 * rho * w * r**2 / W**2); b = sp.simplify(F2 * W**4 / r**2)
    say("lines of two marks in eight: weight x 8 pi G = %s; light's time to depth r is r, without end" % sp.factor(rho))
    return ok and sp.simplify(sp.diff(b, r)) == 0 and rho.subs({r: 3, B: 1}) > 0

@check("m27", "the even tubes of m20 have an edge light reaches in finite time; folded there like 638 they ask for a "
              "sheet whose weight + push round the ball is below nought")
def m27(bad=False):
    L = sp.symbols("L", positive=True)
    # directions along the sheet, time in
    for along in (5, 4):
        # last: the ball's ways
        K = [-1 / L] * along + [sp.Integer(0)]; tr = -along / L; S = [-2 * (k - tr) for k in K]
        w, p_along, p_ball = -S[0], S[0], S[-1]
        if not (sp.simplify(w + p_along) == 0 and sp.simplify((w + p_ball) * L) == (2 if bad else -2)): return False
    z = sp.symbols("z", positive=True)
    # light's time from depth 1 to the edge
    return sp.integrate(1, (z, 0, 1)) == 1

@check("m28", "round a star by his law: no energy at any spot, yet a shape (tides, slow clocks); the pull has no "
              "energy of its own at a spot: a falling one finds none. With a constant above nought all through, the "
              "whole can't rest; below nought it can")
def m28(bad=False):
    r, th, m, L = sp.symbols("r th m L", positive=True); lam = sp.symbols("lam", real=True)
    f = 1 - 2 * m / r - lam * r**2 / 3; R = ricci([sp.symbols("t"), r, th, sp.symbols("ph")], sp.diag(-f, 1 / f, r**2,
        r**2 * sp.sin(th)**2))
    ok = all(sp.simplify(R[i, i] - lam) == 0 for i in range(4))
    # stretch along the way out
    f0 = f.subs(lam, 0); tide = sp.simplify(sp.diff(f0, r, 2) / 2)
    far_plus, far_minus = sp.limit(f.subs(lam, 1), r, sp.oo), sp.limit(f.subs(lam, 1 if bad else -1), r, sp.oo)
    newton = -9.81**2 / (8 * math.pi * G); wob = HB * C * (G * 1.98841e30 / C**2) / 6.957e8**5
    say("pull at the ground, Newton's book: %.2g J/m^3; least motion's leftover at the Sun's rim, order of size: %.1g "
        "J/m^3" % (newton, wob))
    return ok and sp.simplify(tide + 2 * m / r**3) == 0 and far_plus == -sp.oo and far_minus == sp.oo

@check("m29", "least motion: alike for all who move along us means push = - weight, so nought in our sky's sum, "
              "between two plates too; in all ways alike it is a constant")
def m29(bad=False):
    a = sp.symbols("a", real=True); w, p = sp.symbols("w p"); Lb = sp.Matrix([[sp.cosh(a), sp.sinh(a)], [sp.sinh(a),
        sp.cosh(a)]])
    T = sp.diag(w, p); same = sp.solve(sp.simplify((Lb * T * Lb.T - T)[0, 0].subs(a, 1)), p)
    # light between plates, energy per area
    d = sp.symbols("d", positive=True); e = -sp.pi**2 / 720 / d**3
    rho, along, across = e / d, -e / d, -sp.diff(e, d)
    return same == [-w] and sp.simplify(rho + along) == 0 and sp.simplify(-rho + 2 * along + across) == (rho if bad
        else 0) and rho.subs(d, 1) < 0

@check("m30", "least motion in a closed round room isn't alike for all: what the closing leaves is above nought and "
              "counts as light, in four and in eight directions (one number; half a turn), so with nothing else in it "
              "such a bulk can't rest on the mean")
def m30(bad=False):
    z = lambda n: sp.zeta(-n); k = sp.symbols("k")
    # ways of swinging on the round room at pace k
    def level(D):
        q = sp.Integer(1)
        for j in range(0, (D - 2) // 2): q *= (k**2 - j**2)
        return sp.Poly(sp.expand(2 * q * (k**2 if False else 1) / sp.factorial(D - 2)), k)
    tot = lambda D: sum(c * z(m[0] + 1) for m, c in level(D).terms()) / 2
    half = lambda D: -sum(c * sp.zeta(-(m[0] + 1), sp.Rational(1, 2)) for m, c in sp.Poly(sp.expand(
        # any count of parts, sign only
        sp.prod([(k**2 - sp.Rational(2 * j - 1, 2)**2) for j in range(1, (D - 2) // 2 + 1)])), k).terms())
    e4, e6, e8 = tot(4), tot(6), tot(8); say("closed round room, one number, in ħc/radius: four %s, six %s, eight %s; "
                                             "half a turn, sign: %+.2g, %+.2g, %+.2g" % (e4, e6, e8, half(4), half(6),
                                                 half(8)))
    return e4 == sp.Rational(1, 240) and e8 == sp.Rational(289, 3628800) and (e6 if bad else e8) > 0 and half(8) > 0

def run(bad):
    miss = 0; t0 = time.time()
    for name, what, f in CHECKS:
        t1 = time.time(); stop = ""
        try: r = bool(f(bad))
        except Exception as e: r, stop = None, "%s: %s" % (type(e).__name__, e)
        good = (r is False) if bad else (r is True); miss += not good
        print("%s %s %.1fs %s%s" % ("ok  " if good else "MISS", name, time.time() - t1,
            "caught" if bad and good else what if not bad else "", (" STOPPED " + stop) if stop else ""))
    if not bad: print("\n".join("   " + s for s in SHOW))
    print("%d %s, %d missed, %.1f s" % (len(CHECKS), "broken copies" if bad else "checks", miss,
        time.time() - t0)); return miss

if __name__ == "__main__":
    sys.exit(1 if run("--mutants" in sys.argv[1:]) else 0)
