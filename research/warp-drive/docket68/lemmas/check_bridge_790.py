#!/usr/bin/env python3
"""check_bridge_790.py -- a second hand on BRIDGE-790 and TURN-788.  The page is CHECK-BRIDGE-790.md.

Own derivations and own code; nothing of the two scripts under check is imported.  Units: a = 1 the tube's radius, s = 1
a half push, clock a/c, E = pi^2 s a^2 l.  b: the lines' field at the waist; chi: a value, +-1 at rest; ka its
stiffness, m its mass; D the gap.  Pairs: smallest and largest l.
  exact:    V1 (pull of a value against 676's lines), C1 (no hold of its own; a value pinned near by), R1 (ring),
            W1 (what depth costs), F1 (a still face, with and without a skin), T3 (the tilt 4qD).
  computed: S1, S2 (round shakes of a chain of nodes, plain sum of energy, brute Hessian), H1 (the hold), L1 (light
            over a step in its strength), T1, T2 (the dark energy's height near a second plane).
  estimate: M1 (what a turn of the Higgs's value does to an atom's weight).
  read:     l, r_h; weights and wanted holds (CENTER-784, 3); swing 1: 2.64, -2.98 (INSIDE-702); the wall's reach (638);
            9 in 100 of a proton from the quarks' own mass (CONDITIONS-686, 6).
  recalled: the strong force's scale goes as the 2/9 power of the Higgs's value (three heavy quarks).
  assumed:  as on the pages: thin sheets, a flat strip, one law for the leaks (TURN 3), the sheet held stiff in H1.
Run: python3 check_bridge_790.py [--selftest | --mutants]      (numpy, scipy, sympy; under a minute each)
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import solve_bvp, solve_ivp
from scipy.optimize import brentq
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh, spsolve
from scipy.special import kve

PI = math.pi
A0, ELL = (8.5e-18, 2.1e-16), (0.667e-9, 10.607e-6)
UNIT = [PI ** 2 * l / a for a, l in zip(A0, ELL)]                                 # E in s a^3
GAPL = [3.71 * a / l for a, l in zip(A0, ELL)]
two = lambda v, f="%.0e": " / ".join(f % q for q in v)


# ------------------------------------------------------------------------------- 1. does a gap in values shut the tube?
def v1(mut=False):
    """pull on the radius at the waist, per unit area, for one and the same energy u: a value, plain lines, 676's"""
    r, n, q, w = sp.symbols("r n q w", positive=True)
    value = sp.diff(r ** 2 * w ** 2 / 2, r).subs(w, q / r ** 2) / r               # slope kept fixed, then r^2 w = q
    u_v = q ** 2 / r ** 4 / 2
    plain = sp.diff(n ** 2 / 2 / r ** 2, r) / r; u_p = n ** 2 / r ** 4 / 2
    born = sp.diff(sp.sqrt(r ** 4 + n ** 2) - r ** 2, r) / r; u_b = sp.sqrt(1 + n ** 2 / r ** 4) - 1
    pull = [sp.simplify(x / y) for x, y in ((value, u_v), (plain, u_p), (born, u_b))]
    ratio = [float((-pull[2] / 2).subs({r: 1, n: b})) for b in (1., 1.25, 1.5)]
    want = [1 / math.sqrt(1 + b * b) if not mut else 1. for b in (1., 1.25, 1.5)]
    ok = pull[0] == 2 and pull[1] == -2 and max(abs(x - y) for x, y in zip(ratio, want)) < 1e-12
    return ok, ("for one energy a value pulls in as hard as lines of the plain law push out; 676's lines push "
                "1/sqrt(1 + b^2) of that: %.2f, %.2f, %.2f at b = 1, 1.25, 1.5" % tuple(ratio))


def symbols():
    v = r1, z1, c1, r2, z2, c2 = sp.symbols("r1 z1 c1 r2 z2 c2"); par = sg, be, ka, m = sp.symbols("sg be ka m")
    L = sp.sqrt((r2 - r1) ** 2 + (z2 - z1) ** 2); r, c = (r1 + r2) / 2, (c1 + c2) / 2
    e = L * sp.sqrt(sg ** 2 * r ** 4 + sg * be) + ka * r ** 2 * (
        (c2 - c1) ** 2 / 2 / L + L * m ** 2 / 8 * (c ** 2 - 1) ** 2)
    f = lambda x: sp.lambdify(v + par, x, "numpy", cse=True)
    return f([sp.diff(e, p) for p in v]), f([sp.diff(e, p, q) for p in v for q in v])


GRAD, HESS = symbols()


def meet(b, light=1., push=1., mu=0., tau=0.):
    """a still tube of least radius 1: pushes, lines' weights, the pull c along the axis, the edge's radius, slopes"""
    sg, be = (1., push), (b * b + 1e-9, b * b / light + 1e-9); W2 = lambda i, r: sg[i] ** 2 * r ** 4 + sg[i] * be[i]
    if abs(W2(0, 1.) - W2(1, 1.)) < 1e-12:
        return sg, be, math.sqrt(W2(0, 1.) - (mu + tau / 2) ** 2), 1., (1, 1)
    i = 0 if W2(0, 1.) < W2(1, 1.) else 1; o = 1 - i; c2 = W2(i, 1.); up = lambda j, r: math.sqrt(max(W2(j, r) - c2, 0))
    f = lambda r: up(o, r) - up(i, r) - 2 * mu * r - tau * r * r; rs = np.geomspace(1.0001, 40, 3000)
    k = next(k for k in range(2999) if f(rs[k]) * f(rs[k + 1]) < 0)
    return sg, be, math.sqrt(c2), brentq(f, rs[k], rs[k + 1]), tuple(-1 if j == i else 1 for j in (0, 1))


def chain(T, mu=0., tau=0., ka=0., m=1., N=240, S=22.):
    """nodes from far on ours to far on theirs, far ends held; settle, then the slowest round shake.
    returns gap, rate^2, least radius"""
    sg, be, cc, re, sn = T; s = S * np.sinh(3 * np.linspace(0, 1, N + 1)) / math.sinh(3); half = []
    for i in (0, 1):
        g, h = sg[i], be[i]
        f = lambda t, y: [y[1], 2 * cc * cc * g * g * y[0] ** 3 / (g * g * y[0] ** 4 + g * h) ** 2,
                          cc / math.sqrt(g * g * y[0] ** 4 + g * h)]
        p = sn[i] * math.sqrt(max(1 - cc * cc / (g * g * re ** 4 + g * h), 0))
        half.append(solve_ivp(f, (0, S), [re, p, 0], t_eval=s, rtol=1e-10, atol=1e-12).y)
    R = np.r_[half[0][0][::-1], half[1][0][1:]]; Z = np.r_[half[0][2][::-1], -half[1][2][1:]]; n = 2 * N + 1
    side = np.r_[np.zeros(N, int), np.ones(N, int)]; sg, be = np.array(sg)[side], np.array(be)[side]
    C = np.tanh(m / 2 * np.r_[s[::-1], -s[1:]]) if ka else np.zeros(n); k = ka or 1e-6
    i, ins, edge = np.arange(n - 1), np.arange(1, n - 1), bool(mu or tau); nc = 2 * (n - 2) + edge
    for _ in range(40):
        a = (R[:-1], Z[:-1], C[:-1], R[1:], Z[1:], C[1:], sg, be, k, m); g = np.zeros(3 * n); H = HESS(*a); G = GRAD(*a)
        for q in range(6):
            np.add.at(g, 3 * (i + q // 3) + q % 3, G[q])
        I = [3 * (i + p // 3) + p % 3 for p in range(6) for q in range(6)] + [[3 * N]]
        J = [3 * (i + q // 3) + q % 3 for p in range(6) for q in range(6)] + [[3 * N]]
        V = [h * np.ones(n - 1) for h in H] + [[2 * mu + 2 * tau * R[N]]]; g[3 * N] += 2 * mu * R[N] + tau * R[N] ** 2
        K = coo_matrix((np.concatenate(V), (np.concatenate(I), np.concatenate(J))), shape=(3 * n, 3 * n)).tocsr()
        tr, tz = np.gradient(R), np.gradient(Z); l = np.hypot(tr, tz); tr, tz = tr / l, tz / l
        I = np.r_[3 * ins, 3 * ins + 1, 3 * ins + 2]; J = np.r_[ins - 1, ins - 1, n - 3 + ins]
        V = np.r_[-tz[ins], tr[ins], np.ones(n - 2)]
        if edge:                                                                  # the edge may move both ways
            I, J, V = np.r_[I, 3 * N, 3 * N + 1], np.r_[J, nc - 1, nc - 1], np.r_[V, tr[N], tz[N]]
        P = coo_matrix((V, (I, J)), shape=(3 * n, nc)).tocsr(); gg, KK = P.T @ g, (P.T @ K @ P).tocsc()
        if not ka:
            x = np.zeros(nc); x[n - 2:2 * (n - 2)] = 1; gg = gg * (1 - x); KK = KK + diags(x)
        d = spsolve(KK, -gg); d = P @ (min(1, .3 / max(abs(d).max(), 1e-30)) * d)
        R, Z, C = R + d[::3], Z + d[1::3], C + d[2::3]
        if abs(d).max() < 1e-9:
            break
    else:
        raise ValueError("did not settle")
    l, rm, cm = np.hypot(np.diff(R), np.diff(Z)), (R[1:] + R[:-1]) / 2, (C[1:] + C[:-1]) / 2
    w = l * np.sqrt(sg ** 2 * rm ** 4 + sg * be) + ka * rm ** 2 * (np.diff(C) ** 2 / 2 / l + l * m * m / 8 * (
        cm ** 2 - 1) ** 2)
    node = lambda w: np.r_[w / 2, 0] + np.r_[0, w / 2]; mx = node(w); mx[N] += mu * R[N] ** 2
    M = np.r_[mx[ins], node(l * rm ** 2 * k)[ins], [mx[N]] * edge]
    if not ka:
        x = np.zeros(nc); x[n - 2:2 * (n - 2)] = 1e3 * M[n - 2:2 * (n - 2)]; KK = KK + diags(x)
    Q = diags(1 / np.sqrt(M)); rate = eigsh((Q @ KK @ Q).tocsc(), k=1, sigma=-15, return_eigenvectors=False)[0]
    tail = [abs((Z[p] - Z[q]) / (R[p] - R[q])) * R[p] for p, q in ((0, 1), (-1, -2))]
    return abs(Z[0] - Z[N]) + abs(Z[-1] - Z[N]) + sum(tail), float(rate), R.min()


def s1(mut=False):
    """no lines: a tube with a step runs off"""
    b = 0. if not mut else 1.25; edge = [chain(meet(b, mu=q), mu=q)[1] for q in (0., .3, .8, .95)]
    wide = [chain(meet(b), ka=k, m=m) for k, m in ((.2, 1.), (.5, .5))]; wide = [q[1] * q[2] ** 2 for q in wide]
    e = [1 / math.sqrt(-q) if q < 0 else 99. for q in edge + wide]
    ok = abs(e[0] - .875) < .005 and max(e) < .9 and e[3] < .74
    return ok, ("without lines: bare e-fold %.3f clocks; thin edges of 0.3, 0.8, 0.95 (torn at 1): %.2f, %.2f, %.2f; "
                "two wide steps %.2f, %.2f. So 0.87 is the slowest" % tuple(e))


def s2(mut=False):
    """with 676's lines"""
    b = 1.25 if not mut else .8; out = []; rows = (dict(), dict(mu=.3), dict(mu=.8), dict(mu=1.5), dict(
        mu=.3, light=.5), dict(mu=.3, light=.31), dict(tau=.75, push=.5))
    for kw in rows if not mut else rows[:2]:                                      # the mutant: too few lines
        T = meet(b if "push" not in kw else .76 * b, **kw); out.append(chain(T, kw.get("mu", 0), kw.get("tau", 0))[:2])
    g, r = zip(*out); want = (4.20, 3.73, 2.89, 1.02, 4.03, 4.10, 3.51)
    return max(abs(x - y) for x, y in zip(g, want)) < .02 and min(r) > .005, (
        "with lines (b = 1.25; 0.95 for the push): gaps %s a, slowest rate^2 %.3f to %.3f: all stand in the round" % (
            ", ".join("%.2f" % q for q in g), min(r), max(r)))


# --------------------------------------------------------------------------------------------- 2. what keeps it centred
def c1(mut=False):
    """a value without mass, nought on the waist, pinned to v on a ball of radius R: images against a closed form"""
    def cap(d, R, a=1.):
        if d == 0:
            return a * R / (R - a)
        q, x, tot = a, d, a
        for _ in range(400):
            q, x = -q * R / x, R * R / x                                          # in the outer ball, then in the waist
            q, x = -q * a / (x - d), d + a * a / (x - d); tot += q
            if abs(q) < 1e-15:
                break
        return tot
    K = lambda R: 2 * PI * (cap(.01, R) - cap(0, R)) * 2 / .01 ** 2               # one plane, in ka v^2
    law = lambda R: 4 * PI / ((1 - 1 / R) ** 2 * (R ** 3 - 1)) * (1 if not mut else R)
    ok = all(abs(K(R) / law(R) - 1) < 2e-3 for R in (3.2, 4.2, 6., 12.)); far = [2 * law(R) for R in (4.2, 40., 4e8)]
    return ok, ("pinned to +-v on the weights' own ball it does hold: both planes %.2f ka v^2 at 4.2 a, %.0e at 40, "
                "falling as 1/R^3; pinned alike all over the two planes nought, exactly" % tuple(far[:2]))


def value_tube(b, ka, m, S=30.):
    """sheet and value settled together, as one boundary problem"""
    def F(s, y):
        r, p, c, w = y; W = np.sqrt(r ** 4 + b * b); U = m * m / 8 * (c * c - 1) ** 2
        up = 2 * r ** 3 / W + 2 * r * ka * (U + w * w / 2); T = W + ka * r * r * (U - w * w / 2)
        return np.array([p, (1 - p * p) * up / T, w, m * m / 2 * c * (c * c - 1) - 2 * p / r * w])
    s = np.linspace(0, S, 1000); r = np.sqrt(1 + s * s); th = np.tanh(m * s / 2)
    q = solve_bvp(F, lambda x, y: np.array([x[0] - 1, x[1], x[2], y[3] + (m + 1 / y[0]) * (y[2] - 1)]), s,
                  np.array([r, s / r, th, m / 2 * (1 - th ** 2)]), tol=1e-8, max_nodes=50000)
    if q.status:
        raise ValueError(q.message)
    return q.sol


def hold(R0, j, sign=1., b=1.25, ka=.5, m=1., S=30.):
    """a ball of weight, heavier by j(r)(1 - chi^2), shifted: hold on both planes, first-order hold, what it costs"""
    q = value_tube(b, ka, m); g = R0 / 4; s = np.linspace(0, S, 1200); r, p = (lambda s: q(s)[0]), (lambda s: q(s)[1])
    Jf = lambda r: sign * j * ka * np.exp(-(r - R0) ** 2 / 2 / g ** 2); dJ = lambda r: -(r - R0) / g ** 2 * Jf(r)
    F = lambda s, y: np.array([y[1], m * m / 2 * y[0] * (y[0] ** 2 - 1) - 2 * Jf(r(s)) / ka * y[0]
                               - 2 * p(s) / r(s) * y[1]])
    A = solve_bvp(F, lambda x, y: np.array([x[0], y[1] + (m + 1 / r(S)) * (y[0] - 1)]), s, q(s)[2:4], tol=1e-8,
                  max_nodes=50000); c = lambda s: A.sol(s)[0]
    G = lambda s, y: np.array([y[1], (m * m / 2 * (3 * c(s) ** 2 - 1) - 2 * Jf(r(s)) / ka + 2 / r(s) ** 2) * y[0]
                               + 2 * dJ(r(s)) * c(s) / ka - 2 * p(s) / r(s) * y[1]])
    U = solve_bvp(G, lambda x, y: np.array([x[0], y[1] + m * y[0]]), s, np.zeros((2, len(s))), tol=1e-8,
                  max_nodes=50000)
    t = np.linspace(0, S, 20001); rr, cc, c0, u = r(t), c(t), q(t)[2], U.sol(t)[0]
    I = lambda f: 8 * PI / 3 * np.trapezoid(f * rr * rr, t)
    lap = ((rr - R0) ** 2 / g ** 4 - 1 / g ** 2 - 2 * (rr - R0) / g ** 2 / rr) * Jf(rr)
    return I(lap * (1 - cc ** 2)) + I(2 * dJ(rr) * cc * u), I(lap * (1 - c0 ** 2)), 1.5 * I(abs(Jf(rr)))


def h1(mut=False):
    row = [(R0, hold(R0, j, -1. if mut else 1.), want, w) for R0, j, want, w in (
        (3.2, .4, 1.20, (1.9e-3, 7.5e-5)), (4.2, .2, .40, (3.5e-3, 1.4e-4)), (6., .1, .08, (7.5e-3, 2.9e-4)))]
    ok = all(abs(h[0] - x) < .02 for (_, h, _, _), x in zip(row, (2.07, .61, .14)))
    sh = [[h[2] / h[0] * want / w * 1 / e for w, e in zip(ws, UNIT)] for _, h, want, ws in row]
    frozen = [row[1][1][2] / row[1][1][1] * .40 / w / e for w, e in zip((3.5e-3, 1.4e-4), UNIT)]
    return ok, ("BRIDGE's hold again: %.2f, %.2f, %.2f. For just what the weights want (1.20, 0.40, 0.08) the share is "
                "%s; %s; %s. TURN's road (the value doesn't answer) on the ball at 4.2 a: %s" % (
                    *[q[1][0] for q in row], *[two(q, "%.1e") for q in sh], two(frozen, "%.1e")))


def r1(mut=False):
    """in which directions?  q(r) = e^(-mr)/r summed over a ball, or over a flat ring, moved along each axis"""
    m, R, h = 1., 4.2, 1e-3; q = lambda x: np.exp(-m * np.linalg.norm(x, axis=-1)) / np.linalg.norm(x, axis=-1)
    f = np.linspace(0, 2 * PI, 2000, endpoint=False); ring = R * np.stack([np.cos(f), np.sin(f), 0 * f], -1)
    x, w = np.polynomial.legendre.leggauss(60); t = np.linspace(0, 2 * PI, 60, endpoint=False)
    X, T = np.meshgrid(x, t); Y = np.sqrt(1 - X * X); ball = R * np.stack([Y * np.cos(T), Y * np.sin(T), X], -1)
    wb = np.repeat(w[None], 60, 0) / 120

    def K(pts, wt):
        E = lambda d: (wt * q(pts + d)).sum(); e0 = E(np.zeros(3))
        return [(E(h * v) + E(-h * v) - 2 * e0) / h ** 2 / e0 for v in np.eye(3)]
    kb, kr = K(ball, wb), K(ring if not mut else ball, np.ones(2000) / 2000 if not mut else wb)
    ok = max(abs(k - m * m / 3) for k in kb) < 1e-4 and kr[0] > 0 > kr[2]
    return ok, ("a ball: %.3f, %.3f, %.3f (m^2/3 each way). A flat ring: %.3f, %.3f in its plane, %.3f along its axis: "
                "there it always pushes off" % (*kb, *kr))


# ------------------------------------------------------------------------------------------------ 3. gravity's strength
def w1(mut=False):
    q, D, l1, y = sp.symbols("q D l1 y", positive=True); push = 1 / l1 + q                      # x 3/kappa^2
    E = 3 * sp.pi / 8                                                           # G5 = a = 1; the wall: 8 pi a^2 pushes
    price = sp.integrate(8 * sp.pi * 3 * push / (8 * sp.pi) * sp.exp(-q * y), (y, 0, D)) / E
    half = price.subs(D, sp.log(2) / 2 / q); own = [float(half.subs({l1: 1, q: x})) for x in (1, 10, 1e6)]
    want = 8 / PI * (1 - math.sqrt(.5)) * (1 if mut else 2)
    deep, wall = [[math.log(2) / 2 * l / a for a, l in zip(A0, x)] for x in (ELL, (9e-27, 8e-25))]
    return abs(own[0] - want) < 1e-9 and abs(own[2] - .7459) < 1e-3, (
        "one push all along, half our G: %.2f E where the strip bends as our bulk does (the %s a long one), %.2f where "
        "it bends ten times as sharply, never under %.2f. Along a wall of 638 a half lies %s a off" % (
            own[0], two(deep, "%.1e"), own[1], own[2], two(wall)))


def m1(mut=False):
    """a turn of the Higgs's value to 0.71: electrons 0.71, but a proton?  its own share, and the strong scale's"""
    v = math.sqrt(.5); share = .09 if not mut else 1.; low = (1 - share) + share * v
    high = ((1 - share) * v ** (2 / 9) + share * v); G = [100 * low ** 2, 100 * high ** 2]
    return min(G) > 75, ("all of a proton's weight but some 9 in 100 isn't the Higgs's: at 0.71 of its value a proton "
                         "weighs %.2f to %.2f, and gravity would read %.0f to %.0f in 100 of ours, not 50" % (
                             high, low, G[1], G[0]))


# ------------------------------------------------------------------------------------------------------------- 4. light
def over(b, light, mu, om=1.03, push=1., tau=0., wrong=False, S=60.):
    """share of the first kind of light (electric side along the lines) that gets over, by Maxwell's two swirls:
    normal D and both along-sheet fields go on over the step, so (al p psi')' = al (2/(r^2 p) - om^2 p) psi"""
    sg, be, cc, re, sn = meet(b, light, push, mu, tau); al = [1., light if not wrong else 1 / light]; M = []
    for j in (0, 1):
        W2 = lambda r: sg[j] ** 2 * r ** 4 + sg[j] * be[j]

        def rhs(s, y):
            r = y[0]; p = math.sqrt(1 + be[j] / sg[j] / r ** 4)
            return [y[1], 2 * cc * cc * sg[j] ** 2 * r ** 3 / W2(r) ** 2, y[3] / al[j] / p,
                    al[j] * (2 / r ** 2 / p - om * om * p) * y[2]]
        p0 = sn[j] * math.sqrt(max(1 - cc * cc / W2(re), 0))
        c = [solve_ivp(rhs, (0, S), [re, p0, *q], rtol=1e-9, atol=1e-11, method="DOP853").y[:, -1]
             for q in ((1, 0), (0, 1))]
        r = c[0][0]; e = np.exp(1j * om * r); h = e * (1 + 1j / om / r); d = 1j * om * h - 1j * e / om / r ** 2
        F = np.array([[h.conjugate(), h], [al[j] * d.conjugate(), al[j] * d]])
        M.append(np.linalg.solve(F, np.array([[c[0][2], c[1][2]], [c[0][3], c[1][3]]])))
    x = np.array([1., M[1][0, 0] / M[1][0, 1]]); (inn, back), out = M[0] @ x, (M[1] @ (x * [1, -1]))[1]
    return al[1] * abs(out / inn) ** 2, abs(back / inn) ** 2


def l1(mut=False):
    al = (1., .8, .5, .31, .25); T, X = [[over(1.25, q, .3, wrong=w) for q in al] for w in (mut, True)]
    rev = over(2.5, 4., .3, wrong=mut)[1]; same = abs(over(.95, 1., 0., push=.5, tau=.75)[0] - .993) < 2e-3
    ok = same and all(abs(sum(q) - 1) < 1e-6 for q in T) and abs(T[2][1] - .042) < .002 and abs(T[3][1] - .151) < .002
    return ok and abs(X[2][1] - .22) < .006 and abs(X[3][1] - .42) < .006, (
        "turned back in 100, light at 1, 0.8, 0.5, 0.31, 0.25 of ours: %s; four times ours %.0f. With the step's "
        "strength put in upside down: %s, the page's 2, 22, 42" % (
            ", ".join("%.1f" % (100 * q[1]) for q in T), 100 * rev, ", ".join("%.0f" % (100 * q[1]) for q in X)))


# ----------------------------------------------------------------------------------------------- 5. the tie of the leaks
SWING, MEAN, MM = 1., 2.64 - 1.5, -2.98


def grid(lo, top, n=160):
    c = np.r_[0, np.geomspace(lo, top, n)]; g, w = np.polynomial.legendre.leggauss(12); h = np.diff(c)[:, None] / 2
    return (h * g + (c[1:] + c[:-1])[:, None] / 2).ravel(), (h * w).ravel()


def outer(p, m=MEAN):
    nu = math.sqrt(4 + MM); y = np.minimum(p, 300.); v = y * kve(abs(nu - 1), y) / kve(nu, y) + nu - .5
    return np.where(p > 300, p + (MM + 3.75) / (2 * p), v) + m


zed = lambda a: np.where(abs(a) < 1e-4, a / 2 + a ** 3 / 8, (1 - np.sqrt(1 - a * a + 0j)) / np.where(a == 0, 1, a))


def strip(D):
    p, w = grid(1e-3, 300 / D); q = np.sqrt((p * p + MM).astype(complex))
    return p, w, q, q / np.tanh(np.where(abs(q * D) > 200, 200, q * D))


def near(D, m1_, s1_, m2_, s2_):
    """Fourier's own form: ln(1 + a cos t) has 2 z^3/3 of cos 3t, z = (1 - sqrt(1 - a^2))/a; three copies give 2 z^3.
    three copies in the strip (leaks m1 + s1 cos, m2 + s2 cos), three outside on each outer face"""
    p, w, q, co = strip(D)
    F = q * q + m1_ * m2_ + (m1_ + m2_) * co; al = (s1_ * m2_ + s2_ * m1_ + (s1_ + s2_) * co) / F; be = s1_ * s2_ / F
    d = np.sqrt(al * al / 4 - be); f = zed(al / 2 + d) ** 3 + zed(al / 2 - d) ** 3
    f = f + zed(-s1_ / outer(p, m1_) + 0j) ** 3 + zed(-s2_ / outer(p, m2_) + 0j) ** 3
    return 2 * 2 * float((w * p ** 3 * f.real).sum())                             # the whole swing, cos 3t from -1 to 1


def lone():
    p, w = grid(1e-3, 3e3); b = SWING / outer(p)
    return -float((w * p ** 3 * np.log1p(-(b ** 3 / 4) ** 2 / (1 - .75 * b * b) ** 2)).sum())


def rest(D):
    """turned: what the strip's own three leave over, in cos 6t: z^6 a family"""
    p, w, q, co = strip(D); a = SWING / np.sqrt(q * q + MEAN ** 2 + 2 * MEAN * co)
    return 4 * float((w * p ** 3 * (zed(a) ** 6).real).sum())

def slope(D):
    """how the height answers to the swing on theirs, exactly in the limit"""
    p, w, q, co = strip(D)
    F = q * q + MEAN ** 2 + 2 * MEAN * co; a = SWING / np.sqrt(F); b = SWING / outer(p) + 0j
    f = -6 * zed(a) ** 3 / a / np.sqrt(1 - a * a) * SWING * (MEAN + co) / F + 6 * zed(b) ** 3 / np.sqrt(1 - b * b)
    return 2 * float((w * p ** 3 * f.real).sum())


def match():
    s = [slope(D) * D for D in (1e-5, 1e-6)]                                      # and its log, drawn on
    return [lone() * g / abs(s[1] + (s[1] - s[0]) * (-6 - math.log10(g))) for g in GAPL]


def t1(mut=False):
    L, D, S = lone(), 1e-4, SWING; al = abs(near(D, MEAN, S, MEAN, S)) * D * D / L
    tu = near(D, MEAN, S, MEAN, S if mut else -S); ma = match(); over_ = [rest(D) / L * g / D for g in GAPL]
    ok = abs(L / .00214 - 1) < .01 and abs(tu) < 1e-9 and .8 < ma[0] / 1e-11 < 1.2 and .8 < ma[1] / 1e-14 < 1.3
    return ok, ("a lone plane %.5f. A near one, alike: %s times that; the swing turned by the holder's sign: a lone "
                "plane's, to %s. The two swings must match to %s" % (
                    L, two([al / g ** 2 for g in GAPL]), two(over_), two(ma, "%.1e")))


def t2(mut=False):
    L, D, S = lone(), 1e-5, SWING; x = .5 if not mut else 1.
    swing = abs(near(D, MEAN, S, x * MEAN, -x * S)) * D * D / L
    left = [swing / g ** 2 for g in GAPL]
    mean = [abs(near(q, MEAN, S, 1.01 * MEAN, -S)) / L / .01 for q in (1e-3, 1e-4)]
    mean = [mean[1] + (mean[1] - mean[0]) * (-4 - math.log10(g)) for g in GAPL]
    return left[0] > 1e14 and 1e2 < mean[0] < 1e5, (
        "a plane with half our push, its leaks going with it (650, 656, LAW-729): %s times the dark energy left over. "
        "The mean leaks have to match too, to %s" % (two(left), two([1 / q for q in mean])))


def t3(mut=False):
    """two planes with unlike gravity: the strip is bent by q.  The least shut-in mode, by shooting, leaks unchanged"""
    m, D, pw = MEAN, 1e-3, 4 if not mut else 0

    def mode(c, q):
        def f(x):
            z = solve_ivp(lambda y, u: [u[1], 4 * q * u[1] + (MM - x * math.exp(2 * q * y)) * u[0]], (0, D), [1, m + c],
                          rtol=1e-12, atol=1e-14).y[:, -1]
            return z[1] + (m - c) * z[0]
        return brentq(f, 1.6 * m / D, 2.4 * m / D, xtol=1e-10)
    tilt = (mode(1., 1.) - mode(-1., 1.)) / 2; flat = (mode(1., 0.) - mode(-1., 0.)) / 2
    left = [4 * g / x for g, x in zip(GAPL, match())]                              # dG/G = 2qD, the tilt 4qD
    return abs(tilt - pw * D / D) < .02 and abs(flat) < 1e-6, (
        "the stretch alone unties the match: 4qD = twice the difference in gravity (%.3f, exact 4). At %s it leaves %s "
        "times the dark energy, with the swing itself unchanged" % (tilt, two([2 * g for g in GAPL]), two(left)))


# ----------------------------------------------------------------------------------------------------- 6. a still face
def f1(mut=False):
    """(N chi')' = N U'(chi), N = s: series for any law, and a still skin that sits at s = e"""
    s, e, J, c0 = sp.symbols("s e J c0", positive=True); N = s if not mut else sp.Integer(1)
    c = sp.symbols("c1:7"); U1 = lambda x: x * (x ** 2 - 1); chi = c0 + sum(q * s ** (k + 1) for k, q in enumerate(c))
    eq = sp.expand(sp.diff(N * sp.diff(chi, s), s) - N * U1(chi)); sub = {}       # s in healing lengths
    for k in range(5 if not mut else 4):
        x = sp.solve(eq.coeff(s, k).subs(sub), c[k] if not mut else c[k + 1])
        sub[c[k] if not mut else c[k + 1]] = sp.simplify(x[0].subs(sub))
    odd = [sub.get(c[0], c[0]), sub.get(c[2], c[2]), sub.get(c[4], 0)]
    none = [sp.simplify(q.subs(c0, 0)) for q in sub.values()]
    gain = sp.limit(sp.integrate(N.subs(s, e) * J / N if not mut else J, (s, e, 1)), e, 0)
    return odd == [0, 0, 0] and all(q == 0 for q in none) and gain == 0, (
        "on a still face the value runs in even powers only, for any height of the hill, so no wall stands there "
        "however thin; nought there is nought near it. A still skin put on the face turns nothing: what it gives goes "
        "as e ln(1/e), nought in the end")


CHECKS = [("V1", v1), ("S1", s1), ("S2", s2), ("C1", c1), ("H1", h1), ("R1", r1), ("W1", w1), ("M1", m1), ("L1", l1),
          ("T1", t1), ("T2", t2), ("T3", t3), ("F1", f1)]


def main(arg):
    bad, t0 = 0, time.time()
    for name, f in CHECKS:
        if arg == "--mutants":
            try:
                caught, why = not f(True)[0], ""
            except (ValueError, StopIteration, IndexError) as x:
                caught, why = True, " (no such tube: %s)" % (str(x) or type(x).__name__)
            bad += not caught; print("%s mutant %s%s" % (name, "caught" if caught else "MISSED", why), flush=True)
        else:
            ok, say = f(); bad += not ok; print("%s %s %s" % (name, "ok  " if ok else "FAIL", say), flush=True)
    print("%d of %d, %.0f s" % (len(CHECKS) - bad, len(CHECKS), time.time() - t0)); return int(bad > 0)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "--selftest"))
