#!/usr/bin/env python3
"""line_sums_751.py -- item 751: what runs ALONG something at position n's mouth. Has it a hill? Is it like light?

COMPUTED here, own sums: charged kinds in the lowest state on a mouth's magnetic lines, from Dirac's equation with the
bend of space worked out (K1); what the rest mass turns back, at three shapes, wave by wave, and what plain light and a
string's wiggle turn back (K2); tracks a line, the next state's wall, where the lines let go (K3); light's radial half
joined with the charge in the tracks: one joint wave with no hill at all, one with a higher hill (K4); a pattern of any
form running out along the lines in force-free fields, exact and not only for weak waves (K5); the same with the
electron's rest mass: the price it leaves, and how often a pair comes out in place of light (K6); wiggles of a string
(K7); light in lines so strong that our plane's own law weakens them (K8); room: what N bits cost on n tracks (K9); the
cost if not one quantum may be turned back (K10); the zone where the Higgs value is nought (K11), its lanes (K12), what
its edge turns back (K13); lags, and what the sky at n sends in along the lines (K14).
READ in the record: E = 4.14e27 units, the two l, the writes (COLD-SUMS-748, WHICH-742); 15,800 charges at the large
mouth, none at the small (SMALL-734, MOUTH-720); the barrier raised by 35 with 15,100 charges (mouth_lines.py); light's
0.12, 0.58, 0.97 (PASSAGE-SUMS-750); e^(-8w) at the one face (SIGNS-741); 1.4e17 and 3.6e18 lines and the lines' tension
over our plane's push, and where that law ends (TENSION-SUMS-750, T9); our plane's law for lines (FIELD-PROOF, P3).
RECALLED: masses; 2D charges as waves; the 2D polarisation with rest mass; Born and Infeld's Lagrangian; the W's and
the Higgs in a strong field (Ambjorn and Olesen; Maldacena 2004.06084); hypercharges; a string's action.
ASSUMED: a round still mouth; test waves; the lanes' density waves taken as free (good to about 1 in the number of
lines); W = E is what the README may spend; the shape of the Higgs value at the zone's edge (K13, estimate).
Closed here, not read: how anyone reads or tells apart what comes out; shares of a pair; coupling two sides; quiet faces.
Units: hbar = c = r_h = 1 (one unit is 23.2 or 0.92 GeV). Clocks are r_h/c.
Run: python3 line_sums_751.py  |  --selftest   (checks, then a mutant for each; under a minute)
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np  # noqa: E402
import sympy as sp  # noqa: E402
from scipy.integrate import quad, solve_ivp  # noqa: E402
from scipy.optimize import brentq  # noqa: E402

PI, ALPHA, LP2, HBC = math.pi, 1 / 137.035999, 2.612e-70, 1.97326980e-16      # m^2, GeV m
E0 = 4.14e27
S0 = 4 * PI * E0 / 3                                                          # nats the mouth holds; N ln 2
ELLS = {"small": 0.667e-9, "large": 10.607e-6}
RH = {k: (8 * E0 * LP2 * v / (3 * PI)) ** (1 / 3) for k, v in ELLS.items()}
GEV = {k: HBC / v for k, v in RH.items()}                                     # GeV in one unit
WRITES = {"small": (2.2e28,), "large": (3.7e25, 9.3e28)}
LINES, COLD = 15800, {"small": 1.418e17, "large": 3.565e18}
STRONG = {"small": (3.657e7, 3.163e4), "large": (2.313e10, 1.586e5)}         # READ: tension over push; where it ends
ME, MMU, MW, MH, VEV, SW2 = 5.10999e-4, 0.1056584, 80.369, 125.2, 246.22, 0.2312
HEAT = 2 * E0 / S0                                                            # heat of a README of just E: 3/(2 pi)
MUT, STORE = {}, {}


def m(key, default):
    return MUT.get(key, default)


# ------------------------------------------------------------------ shapes, and what comes back
def geo(name, e):
    """f, f', R, w^2 at x = x_f + e.  -f dt^2 + dx^2/f + R^2 dO, R^2 = x^2 + w^2"""
    if name == "empty":
        x = 1 + e
        return e * (2 + e) / x ** 2, 2 / x ** 3, x, 0.0
    if name == "held by strings":                                             # (1 - 1/x)^2, TENSION-SUMS-750 T4, cold
        return (e / (1 + e)) ** 2, 2 * e / (1 + e) ** 3, 1 + e, 0.0
    if name == "held by lines in the bulk":                                   # (1 - 1/x^2)^2
        x = 1 + e
        return (e * (2 + e) / x ** 2) ** 2, 4 * e * (2 + e) / x ** 5, x, 0.0
    w2, a = (1.0, 0.0) if name == "one face" else (.36, .8)
    x, y = a + e, e * (2 * a + e)
    if name == "one face":
        return y / (1 + y), 2 * x / (1 + y) ** 2, math.sqrt(1 + y), w2
    q = (1 + y) * (1 + y * y)
    return y ** 3 / q, 2 * x * (3 * y * y / q - y ** 3 * (1 + 2 * y + 3 * y * y) / q ** 2), math.sqrt(1 + y), w2


SHAPES = {"empty": 1.0, "one face": 0.0, "cold bounce": .8, "held by strings": 1.0, "held by lines in the bulk": 1.0}


def wall(kind, name, L2=2.):
    def light(e):
        f, _, R, _ = geo(name, e)
        return L2 * f / R ** 2

    def string(e):
        f, f1, R, w2 = geo(name, e)
        x = SHAPES[name] + e
        return f * (f1 * x / R + f * w2 / R ** 3) / R
    return light if kind == "light" else string


def back(w, name, V=None, M=None, far=400., tol=3e-11):
    """share turned back, wave by wave, of what comes OUT of the mouth.  V: a wall for a wave; M: a rest mass (Dirac)"""
    w = np.atleast_1d(np.asarray(w, float))
    n, e1 = len(w), far - SHAPES[name]
    if V:
        lam = V(e1) * far ** 2
        psi = 1 + 1j * lam / (2 * w * far)
        d = 1j * w * psi - 1j * lam / (2 * w * far ** 2)
        A, B = (psi + d / (1j * w)) / 2, (psi - d / (1j * w)) / 2 * np.exp(2j * w * far)
    else:
        mm = M(e1)
        A, B = np.ones(n, complex), mm / (w + np.sqrt(w * w - mm * mm)) * np.exp(2j * w * far)

    def rhs(t, y):
        e, ph = math.exp(y[0]), np.exp(2j * w * (far - t))
        f = geo(name, e)[0]
        A, B = y[1:1 + n] + 1j * y[1 + n:1 + 2 * n], y[1 + 2 * n:1 + 3 * n] + 1j * y[1 + 3 * n:]
        if V:
            c = V(e) / (2j * w)
            da, db = c * (A + B / ph), -c * (B + A * ph)
        else:
            c = M(e) * math.sqrt(f)
            da, db = -1j * c * B / ph, 1j * c * A * ph
        return np.concatenate([[-f / e], -da.real, -da.imag, -db.real, -db.imag])
    span = far + (18 if name == "empty" else far)
    y0 = np.concatenate([[math.log(e1)], A.real, A.imag, B.real, B.imag])
    y = solve_ivp(rhs, (0, span), y0, method="DOP853", rtol=tol, atol=1e-15).y[:, -1]
    A, B = y[1:1 + n] + 1j * y[1 + n:1 + 2 * n], y[1 + 2 * n:1 + 3 * n] + 1j * y[1 + 3 * n:]
    e = math.exp(y[0])
    tail = V(e) / (4 * w * w) if V else M(e) * math.sqrt(geo(name, e)[0]) / (2 * w)      # the cut end, first order
    return abs(B / A - tail * np.exp(2j * w * (far - span))) ** 2


W = np.array([.1, .2, .3, .431, .4775, .646, .8, 1., 1.5, 2., 2.5, 3., 3.5])
TINY = 1e-3


def slope(name):
    """how fast what is turned back dies: e^(-b w), b = 4 x the height above the real line of the nearest break in x*"""
    easy = {"empty": 2 * PI, "one face": 8., "held by strings": 8 * PI, "held by lines in the bulk": 3 * PI}
    if name in easy:
        return easy[name]                                                     # by hand from x*
    f = lambda x: (x * x - .64) ** 3 / ((x * x + .36) * (1 + (x * x - .64) ** 2))
    out = []
    for z in (.6j, np.sqrt(.64 + 1j), np.sqrt(.64 - 1j)):
        z = complex(z.real, abs(z.imag))
        a, mid = 3., complex(1.5, 1.5)
        tot = 0
        for p, q in ((a, mid), (mid, z)):
            s, wt = np.polynomial.legendre.leggauss(200)
            x = p + (q - p) * (s + 1) / 2
            tot += np.sum(wt / 2 * (q - p) / f(x))
        out.append(4 * abs(tot.imag))
    return min(out)


def table(kind, name):
    """ln(share turned back) at W; for 'mass' it is over (rest mass)^2, good while the rest mass is far under w"""
    key = (kind, name)
    if key not in STORE:
        r = back(W, name, M=lambda e: TINY) / TINY ** 2 if kind == "mass" else back(W, name, wall(kind, name))
        good = np.nonzero(r > 1e-17)[0][-1]                                   # below that the sums run out of figures
        STORE[key + ("last",)] = good
        STORE[key] = np.log(r)
        STORE[key][good + 1:] = STORE[key][good] - slope(name) * (W[good + 1:] - W[good])
    return STORE[key]


def share_back(kind, name, w, mass=1.):
    lr, b = table(kind, name), slope(name)
    w = np.asarray(w, float)
    top = W[-1]
    q = np.interp(w, W, lr) - b * np.maximum(w - top, 0)
    return np.minimum(np.exp(q) * (mass ** 2 if kind == "mass" else 1), 1.)


# ------------------------------------------------------------------ K1 to K3: charged kinds on the lines
def K1():
    """Dirac's equation on -f dt^2 + dx^2/f + R^2 dO with q whole charges, spin connection worked out: the lowest state
    is a wave along the lines with no wall, for any f and R.  A rest mass comes in as mass x sqrt(f), nowhere else"""
    t, x, th, ph = sp.symbols("t x theta phi", positive=True)
    q, k, mass = sp.symbols("q k mass", positive=True)
    f, R = sp.Function("f", positive=True)(x), sp.Function("R", positive=True)(x)
    X = (t, x, th, ph)
    e = [sp.sqrt(f), 1 / sp.sqrt(f), R, R * sp.sin(th)]                       # frame e^a = e[a] dx^a
    eta = [-1, 1, 1, 1]
    I2, s1 = sp.eye(2), sp.Matrix([[0, 1], [1, 0]])
    s2, s3 = sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])
    kr, half, F = sp.kronecker_product, sp.Rational(1, 2), sp.Function("F")
    g = [sp.I * kr(s1, I2), kr(s2, I2), kr(s3, s1), kr(s3, s2)]
    gam = [sp.zeros(4) for _ in range(4)]
    for a in range(4):
        for b in range(4):
            if a != b:
                # omega_ab = eta_a (d_b e_a) / e_b dx^a  -  eta_b (d_a e_b) / e_a dx^b
                gam[a] += sp.Rational(1, 4) * eta[a] * sp.diff(e[a], X[b]) / e[b] * g[a] * g[b]
                gam[b] -= sp.Rational(1, 4) * eta[b] * sp.diff(e[b], X[a]) / e[a] * g[a] * g[b]
    A = [0, 0, 0, q / 2 * (1 - sp.cos(th))]
    # angular shape of the lowest state, turning number k = 1/2 .. q - 1/2
    n = q + m("flux", 0)
    ang = sp.sin(th / 2) ** (k - half) * sp.cos(th / 2) ** (n - k - half) * sp.exp(sp.I * k * ph)
    u, v = sp.Function("u")(t, x), sp.Function("v")(t, x)
    psi = sp.Matrix([u, 0, v, 0]) * ang / (R * f ** sp.Rational(1, 4))
    D = sp.zeros(4, 1)
    for i in range(4):
        d = psi.diff(X[i]) + gam[i] * psi - sp.I * A[i] * psi
        D += g[i] * d / e[i]
    D = (D + mass * psi) * R * f ** sp.Rational(3, 4) / ang
    # what it must be: [i s1 d_t + s2 f d_x + mass sqrt f] (u, v), and nothing in the other two rows
    want = sp.Matrix([sp.I * v.diff(t) - sp.I * f * v.diff(x) + mass * sp.sqrt(f) * u, 0,
                      sp.I * u.diff(t) + sp.I * f * u.diff(x) + mass * sp.sqrt(f) * v, 0])
    bad, some = 0, {f: 2 + x ** 2 / 7, R: 3 + x ** 3 / 5}
    for a, b, c in ((.7, 5, 1.5), (2, 18, 17.5), (1.5, 7, .5)):
        d = (D - want).subs({th: sp.Rational(a), q: b, k: sp.Rational(c), ph: sp.Rational(1, 3)}).subs(some).doit()
        d = d.subs({u: F(x) * sp.exp(t), v: x * F(x) * sp.sin(t)}).doit()
        d = d.subs({F(x).diff(x): sp.Rational(11, 13), F(x): sp.Rational(17, 19)})
        d = d.subs({x: sp.Rational(6, 5), t: sp.Rational(3, 8), mass: sp.Rational(4, 5)})
        bad = max(bad, max(abs(complex(sp.N(c))) for c in d))
    return bad < 1e-10, "left over beside i s1 d_t + s2 f d_x + mass sqrt(f): %.0e, with f, R, q and the turning number \
picked at will.  So with no rest mass u(t - x*) and v(t + x*) run free at every shape" % bad


def K2():
    """what the walls turn back.  Checks: light's first wave as in the record; the fall at high colours by the shape"""
    L2 = m("L2", 2.)
    r = 1 - back([.431, .646, 1.0], "empty", wall("light", "empty", L2))
    ok = max(abs(a - b) for a, b in zip(r, (.12, .58, .97))) < .012
    out = {"light gets by at 10, 15, 23 GeV": tuple(r)}
    b = {s: slope(s) for s in SHAPES}
    meas = {}
    for s in SHAPES:
        y, g = table("string", s), STORE[("string", s, "last")]
        meas[s] = (y[g - 1] - y[g]) / (W[g] - W[g - 1])
    ok = ok and all(abs(meas[s] / b[s] - 1) < .1 for s in SHAPES)
    out["the fall as measured on the wiggle"] = meas
    w = np.linspace(.02, 14, 4000)
    n = lambda s, h=HEAT: 1 / (np.exp(w / h) + s)
    for s in SHAPES:
        light = np.trapezoid(w * n(-1) * share_back("light", s, w), w) / np.trapezoid(w * n(-1), w)
        wig = np.trapezoid(w * n(-1) * share_back("string", s, w), w) / np.trapezoid(w * n(-1), w)
        mass2 = np.trapezoid(np.where(w > .1, w * n(1) * share_back("mass", s, w), 0), w) / np.trapezoid(w * n(1), w)
        out[s] = {"light, first wave": light, "wiggle": wig, "rest mass, times mass^2": mass2, "e^-(b w), b": b[s]}
    for mouth in RH:
        out["share of E turned back, empty, " + mouth] = {
            k: out["empty"]["rest mass, times mass^2"] * (v / GEV[mouth]) ** 2 for k, v in
            (("electron", ME), ("muon", MMU))}
    n1, sh = n(1), share_back("mass", "empty", w, ME / GEV["large"])
    count = E0 * np.trapezoid(n1, w) / np.trapezoid(w * n1, w)
    out["quanta in a README of just E; electrons turned back, large mouth"] = (
        count, count * np.trapezoid(np.where(w > .1, n1 * sh, 0), w) / np.trapezoid(n1, w))
    big = .4
    w1 = np.array([.41, .45, .6, 1.])
    out["a rest mass of 0.4 units, turned back at 0.41, 0.45, 0.6, 1"] = tuple(back(w1, "empty", M=lambda e: big))
    return ok, out


def K3():
    """tracks a line, the next state's wall, where the lines let go, how well light's turning number fits the lanes"""
    q = 18
    th = np.linspace(1e-6, PI - 1e-6, 20001)
    dens = []
    for i in range(q):
        d = np.sin(th / 2) ** (2 * i) * np.cos(th / 2) ** (2 * (q - 1 - i))
        dens.append(d / (2 * PI * np.trapezoid(d * np.sin(th), th)))
    even = np.sum(dens, 0) * 4 * PI
    ok = abs(even - q).max() < 1e-3                                            # q lanes, spread evenly over the ball
    y1, y2 = math.sqrt(3 / 4 / PI) * np.cos(th), math.sqrt(5 / 16 / PI) * (3 * np.cos(th) ** 2 - 1)
    got = [sum((2 * PI * np.trapezoid(d * y * np.sin(th), th)) ** 2 for d in dens) * 4 * PI / q for y in (y1, y2)]
    want = [fit(q + m("off", 0), l) for l in (1, 2)]
    ok = ok and max(abs(a - b) for a, b in zip(got, want)) < 1e-5
    return ok, {"18 lines hold": float(even.mean()), "fit of l = 1, 2 at 18 lines": tuple(got),
                "at 15,800 lines, l = 5": fit(LINES, 5),
                "field at the large mouth, GeV": math.sqrt(LINES / 2) * GEV["large"],
                "next state's wall, units and GeV": (math.sqrt(LINES + 1) / 2, math.sqrt(LINES + 1) / 2 * GEV["large"]),
                "lines let go of a quantum of 2.7 heats at": math.sqrt(LINES) / (2.7 * HEAT),
                "a lane's half-angle, degrees": math.degrees(2 / math.sqrt(LINES))}


def fit(q, l):
    return q * math.exp(2 * math.lgamma(q) - math.lgamma(q - l) - math.lgamma(q + l + 1))


# ------------------------------------------------------------------ K4 to K6: light and charge together
def K4():
    """turning number l.  L = R^2 E^2/2 + l(l+1)(a_t^2/f - f a_x^2)/2 + (P_t^2/f - f P_x^2)/2 + g P E, E = a_t' - a_x.
    D = R^2 E + g P.  Joint wave D = g P has E = 0 and no wall, at any f, R.  The other has l(l+1) + g^2 for l(l+1)"""
    t, x = sp.symbols("t x")
    g, L2 = sp.symbols("g L2", positive=True)
    f, R, X = sp.Function("f")(x), sp.Function("R")(x), sp.Function("X")(x)
    if m("local", 0):
        g = g * R
    at, ax, P = (sp.Function(n)(t, x) for n in ("a", "b", "P"))
    E = at.diff(x) - ax.diff(t)
    L = R ** 2 * E ** 2 / 2 + L2 * (at ** 2 / f - f * ax ** 2) / 2 + g * P * E
    L += (P.diff(t) ** 2 / f - f * P.diff(x) ** 2) / 2
    eqs = [L.diff(q) - L.diff(q.diff(t)).diff(t) - L.diff(q.diff(x)).diff(x) for q in (at, ax, P)]
    F, G = sp.Function("F"), sp.Function("G")
    free = F(t - X) + G(t + X)

    def left(sol):
        out = []
        for q in eqs:
            r = q.subs(sol).doit()
            r = r.subs(X.diff(x, 2), -f.diff(x) / f ** 2).subs(X.diff(x), 1 / f).doit()
            r = r.subs({f: 2 + x ** 2 / 7, R: 3 + x ** 3 / 5}).doit()
            r = r.replace(lambda z: isinstance(z, sp.Subs), lambda z: sp.Symbol("s" + str(abs(hash(str(z))) % 10 ** 9)))
            out.append(sp.simplify(r.subs({g0: sp.Rational(7, 3), L2: 6})))
        return out
    g0 = sp.Symbol("g", positive=True)
    dfree = {"x": (free.diff(x)).subs(X.diff(x), 1 / f), "t": free.diff(t)}
    sol = {at: f * g * dfree["x"] / L2, ax: g * dfree["t"] / (f * L2), P: free}
    joint = all(q == 0 for q in left(sol))
    a, b = sp.symbols("L g", positive=True)                                    # the wall between the two
    M2 = sp.Matrix([[a ** 2, -a * b], [-a * b, b ** 2]])
    ev = M2.eigenvals()
    other = set(sp.simplify(k) for k in ev) == {0, a ** 2 + b ** 2}
    g2 = lambda q, kinds=1.: ALPHA * q * kinds / PI
    read = abs(g2(15100) / 35 - 1) < .02 and abs(g2(15100, 6) / 210 - 1) < .01
    s = {l: g2(LINES) / (g2(LINES) + l * (l + 1)) for l in range(1, 200)}
    worth = sum((2 * l + 1) * s[l] * fit(LINES, l) for l in s)
    half = lambda q, k=1.: (int((-1 + math.sqrt(1 + 4 * g2(q, k))) / 2) + 1) ** 2 - 1
    return joint and other and read, {
        "g^2 at 15,800 lines, electrons; all twelve kinds": (g2(LINES), g2(LINES, 6)),
        "the joint wave's share of light, l = 1 to 6": tuple(s[l] for l in range(1, 7)),
        "lanes more light than charge: electrons; all kinds": (half(LINES), half(LINES, 6)),
        "worth in lanes of pure light": worth,
        "the other wave's hill, l = 1, units": math.sqrt(2 + g2(LINES)) / 2,
        "lines for l = 1 to be half light": (2 * PI / ALPHA, 2 * PI / ALPHA / 6)}


def K5():
    """force-free fields, any strength: monopole P + d zeta ^ du, zeta(u, theta, phi) any function, u = t - x*. On
    -f du^2 - 2 du dx + R^2 dO, any f and R: closed, no force on the current, E.B = 0, F^2 the monopole's own, and the
    flow through every ball the same: nothing comes back"""
    u, x, th, ph = X = sp.symbols("u x theta phi")
    P = sp.Symbol("P")
    f, R = sp.Function("f")(x), sp.Function("R")(x)
    z = sp.Function("z")(u, th, ph) if not m("both", 0) else sp.Function("z")(u, th, ph) * (1 + x)
    s = sp.sin(th)
    g = sp.Matrix([[-f, -1, 0, 0], [-1, 0, 0, 0], [0, 0, R ** 2, 0], [0, 0, 0, R ** 2 * s ** 2]])
    gi, rt = g.inv(), R ** 2 * s
    F = sp.zeros(4)
    F[2, 3], F[3, 2] = P * s, -P * s
    for i in (2, 3):
        F[i, 0], F[0, i] = z.diff(X[i]), -z.diff(X[i])
    up = (gi * F * gi.T).applyfunc(sp.simplify)
    J = [sp.simplify(sum((rt * up[a, b]).diff(X[a]) for a in range(4)) / rt) for b in range(4)]
    force = [sp.simplify(sum(F[a, b] * J[b] for b in range(4))) for a in range(4)]
    closed = all(sp.simplify(F[a, b].diff(X[c]) + F[b, c].diff(X[a]) + F[c, a].diff(X[b])) == 0
                 for a in range(4) for b in range(a) for c in range(b))
    EB = sp.simplify(F[0, 1] * F[2, 3] - F[0, 2] * F[1, 3] + F[0, 3] * F[1, 2])
    F2 = sp.simplify(sum(F[a, b] * up[a, b] for a in range(4) for b in range(4)) - 2 * P ** 2 / R ** 4)
    mix = sum(F[0, b] * up[1, b] for b in range(4))                            # T_u^x, the flow of energy
    still = sp.simplify((mix * R ** 2).diff(x))
    lone = sp.simplify(sum(g[a, b] * J[a] * J[b] for a in range(4) for b in range(4)))
    ok = closed and all(q == 0 for q in force) and EB == 0 and F2 == 0 and still == 0 and lone == 0
    return ok, "closed %s, force %s, E.B %s, F^2 less the monopole's %s, flow changes outward by %s, the current itself \
runs at light's speed: J.J = %s" % (closed, force, EB, F2, still, lone)


def bubble(z):
    """charges of rest mass m in a lane: -s P(s), z = s/4m^2 (2D polarisation, recalled); -> 2z/3 at small z"""
    r = math.sqrt(z)
    return math.asin(r) / math.sqrt(z * (1 - z)) - 1


def pairs(k, eta, ny=40, steps=500):
    """k = l(l+1)/g^2, eta = colour/(g m): share that is light far out, sent as the joint wave (s = 4m^2/(1 - y^2))"""
    y, wt = np.polynomial.legendre.leggauss(ny)
    y, wt = (y + 1) / 2, wt / 2
    s = np.concatenate([[0.], m("gap", 4.) / (1 - y * y)])
    v = np.concatenate([[math.sqrt(k)], -np.sqrt(wt)])
    psi = np.concatenate([[1.], math.sqrt(k) * np.sqrt(wt)]).astype(complex)
    psi /= np.linalg.norm(psi)
    xs = np.geomspace(min(1e-3, 1e-2 * eta), max(60., 60 / eta * (k + 1)), steps + 1)
    for a, b in zip(xs[:-1], xs[1:]):
        e, U = np.linalg.eigh(np.diag(s * (b - a)) / (2 * eta) + np.outer(v, v) * (1 / a - 1 / b) / (2 * eta))
        psi = U @ (np.exp(-1j * e) * (U.T @ psi))
    rho = 2 * float(np.sum(wt / s[1:]))                                       # P(0) x 2 must be 2/(6 m^2)
    return abs(psi[0]) ** 2, rho


def K6():
    """with the electron's rest mass.  Slow waves: light all the way, at a price of sqrt(s) while among the lines.
    README colours: the rest mass is too small to matter there, and the joint wave comes apart into light or a pair"""
    g2 = ALPHA * LINES / PI
    ok = abs(bubble(1e-6) / (2e-6 / 3) - 1) < 1e-3
    price, light = {}, {}
    for l in (1, 3, 5, 20):
        z = brentq(lambda z: bubble(z) - l * (l + 1) / g2, 1e-12, 1 - 1e-12)
        price[l] = 2 * math.sqrt(z) * ME * 1e3
    e0 = g2 / 6 / (ME / GEV["large"]) ** 2
    eta = 2.7 * HEAT / (math.sqrt(g2) * ME / GEV["large"])
    for l in (1, 3, 5):
        k = l * (l + 1) / g2
        slow, rho = pairs(k, .05)
        fast, _ = pairs(k, eta)
        light[l] = (slow, fast, 1 / (1 + k))
        ok = ok and abs(fast * (1 + k) - 1) < .01 and slow > fast and abs(rho - 1 / 3) < 2e-3
    ok = ok and all(v < 2 * ME * 1e3 for v in price.values())
    w, mm = HEAT, (ME / GEV["large"]) ** 2
    mu2 = 2 * mm * 2 / (2 + g2) * math.log(w * w / mm)                          # second order in the rest mass
    return ok, {"price among the lines, MeV, l = 1, 3, 5, 20 (two electrons weigh 1.022)": price,
                "the vacuum there is easier along the lines by": e0, "out to, in r_h": math.sqrt(e0),
                "light far out: slow waves, README's colours, 1/(1+l(l+1)/g^2)": light, "colour over g m": eta,
                "joint wave, l = 1, turned back at 0.48 units, at most": (mu2 / (4 * w * w)) ** 2}


# ------------------------------------------------------------------ K7, K8: strings, and lines that act as strings
def K7():
    """a string along x at one place of the ball: S = - tension x area. The wiggle's wall is R''/R (in x*)"""
    t, x, eps, d = sp.symbols("t x epsilon d", positive=True)
    f, R = sp.Function("f", positive=True)(x), sp.Function("R", positive=True)(x)
    th = eps * sp.Function("h")(t, x)
    a, b, c = -f + R ** 2 * th.diff(t) ** 2, 1 / f + R ** 2 * th.diff(x) ** 2, R ** 2 * th.diff(t) * th.diff(x)
    L2 = sp.sqrt(-(a * b - c * c)).diff(eps, 2).subs(eps, 0).doit() / 2
    h = sp.Function("h")(t, x)
    pw = m("ball", 2)
    ok = sp.simplify(L2 + R ** pw * (h.diff(t) ** 2 / f - f * h.diff(x) ** 2) / 2) == 0
    # y = R h: y** - y_tt = (R**/R) y; heights of the hill
    hills = {}
    for s in SHAPES:
        e = np.geomspace(1e-4, 30, 40001)
        hills[s] = tuple(math.sqrt(max(wall(k, s)(q) for q in e)) for k in ("string", "light"))
    ok = ok and abs(hills["empty"][0] ** 2 - 8 / 27) < 1e-6 and abs(hills["one face"][0] ** 2 - 3 / 16) < 1e-6
    # low colours: share that gets by = 4 w^2, a ball's own size: as our plane's simplest wave
    low = 1 - back([.01, .02], "empty", wall("string", "empty"))
    ok = ok and abs(low[0] / 4e-4 - 1) < .05
    n, rl = 3.6e9, 1.5e9
    return ok, {"hill of the wiggle, of light (units)": hills, "at 0.01 units the share that gets by, over 4 w^2":
                low[0] / 4e-4, "3.6e9 strings: ways to run": 3 * n,
                "spacing at the face, r_h": (2 * PI ** 2 / n) ** (1 / 3),
                "the same in l5": (2 * PI ** 2 / n) ** (1 / 3) * rl, "most that fit, one an l5": 2 * PI ** 2 * rl ** 3,
                "wiggles that move with gravity (sideways number under 3)": 3 * sum((j + 1) ** 2 for j in range(3))}


def K8():
    """our plane's own law far up: lines B, light on them, L = -sqrt(1 + B^2 - E^2 - (E.B)^2) (push = 1). Weights of the
    small fields: across the lines light runs slower by 1/(1 + B^2), along them not, and its wall gets the string's"""
    B, e = sp.symbols("B epsilon", positive=True)
    E1, E2, b1, b2 = sp.symbols("E1 E2 b1 b2", real=True)
    EB = E1 * e * (B + b1 * e) + E2 * e * b2 * e
    L = -sp.sqrt(1 + (B + b1 * e) ** 2 + (b2 * e) ** 2 - (E1 * e) ** 2 - (E2 * e) ** 2 - EB ** 2 * m("born", 1))
    q = sp.expand(sp.simplify(L.diff(e, 2).subs(e, 0) / 2))
    c = lambda s: sp.simplify(2 * q.coeff(s, 2))
    root = sp.sqrt(1 + B ** 2)
    ok = all(sp.simplify(a) == 0 for a in (c(E2) - 1 / root, c(b2) + 1 / root, c(b1) + root ** -3, c(E1) - root))
    law = sp.simplify(sp.diff(root, B) * B - root)                             # push sideways of still lines: -1/root
    ok = ok and sp.simplify(law + 1 / root) == 0
    out = {}
    r = 1 + np.geomspace(1e-5, 1e7, 200001)
    f = 1 - 1 / r ** 2
    for k in RH:
        for tag, ten in zip(("as many as a cold mouth needs", "where the law ends"), STRONG[k]):
            X = ten ** 2                                                       # B^2 at the mouth
            g = 1 + X / r ** 4
            # sqrt(w) = g^(-1/4); d/dx* = f d/dr
            s = -.25 * np.log(g)
            s1 = f * (X / r ** 5) / g
            s2 = f * np.gradient(s1, r)
            for l in (1, 30):
                V = s2 + s1 ** 2 + l * (l + 1) * f / (r ** 2 * g)
                out[(k, tag, l)] = math.sqrt(V.max())
            out[(k, tag, "lines act so out to")] = X ** .25
            out[(k, tag, "light lanes at colour 1")] = 2 * (2 * X ** .5)
    ok = ok and all(abs(out[k] - math.sqrt(8 / 27)) < 2e-2 for k in out if k[2] == 1)
    x15 = (LINES ** 2 / (32 * PI * ALPHA)) / (3 / (4 * PI * LP2 * ELLS["large"] ** 2) * RH["large"] ** 4)
    return ok, dict({"with 15,800 lines, field over push": x15}, **{" / ".join(map(str, k)): v for k, v in out.items()})


# ------------------------------------------------------------------ K9, K10: room and price
def least(n, T):
    """least energy, in E, of N bits on n lanes in T clocks: (3/pi)(N ln2)^2/(n T)"""
    return m("front", 3 / PI) * S0 ** 2 / (n * T) / E0


def K9():
    b = quad(lambda w: w / math.expm1(w), 0, 60)[0] / (2 * PI)
    fe = 2 * quad(lambda w: w / (math.exp(w) + 1), 0, 60)[0] / (2 * PI)
    sb = quad(lambda w: w / math.expm1(w) - math.log(-math.expm1(-w)), 0, 60)[0] / (2 * PI)
    ok = abs(b - PI / 12) < 1e-6 and abs(fe - PI / 12) < 1e-6 and abs(sb - PI / 6) < 1e-6
    # energy = b n T h^2, room = sb n T h: least = b S^2/(sb^2 n T)
    ok = ok and abs(b * S0 ** 2 / sb ** 2 / E0 / 1e30 / least(1, 1e30) - 1) < 1e-6
    need = S0 ** 2 * 3 / PI / E0
    out = {"lanes x clocks for just E": need, "heat of the light when W = E": HEAT, "15,800 lanes, 3.7e25 clocks, W/E":
           least(LINES, 3.7e25), "the same, 9.3e28": least(LINES, 9.3e28),
           "35 mostly-light lanes: W/E at 3.7e25, 9.3e28": (least(35, 3.7e25), least(35, 9.3e28)),
           "35 lanes: clocks, seconds for W = E": (need / 35, need / 35 * RH["large"] / 299792458),
           "223 lanes (all kinds): clocks for W = E": need / 223,
           "small mouth, lanes for just E in 2.2e28": need / 2.2e28,
           "field of 4 lines there, GeV": math.sqrt(2) * GEV["small"],
           "weight of 4 lines there, E": 16 / (8 * ALPHA) / E0,
           "3.6e9 strings x 3, W/E if no hill, 3.7e25": least(1.08e10, 3.7e25)}
    # a lane of electrons that stay electrons: rest mass sets a floor
    def massive(n, T, mu):
        w = lambda h: mu + h * np.linspace(1e-6, 45, 9000)
        def tot(h):
            x = w(h)
            o = np.exp(-np.logaddexp(0, np.minimum(x / h, 600)))
            s = np.logaddexp(0, -np.minimum(x / h, 600)) + np.minimum(x / h, 600) * o
            return 2 * n * T / (2 * PI) * np.trapezoid(s, x), 2 * n * T / (2 * PI) * np.trapezoid(x * o, x)
        h = brentq(lambda h: math.log(tot(math.exp(h))[0] / S0), math.log(mu / 300), 8)
        return tot(math.exp(h))[1] / E0
    out["electrons with their rest mass, large, 3.7e25 and 9.3e28, W/E"] = tuple(
        massive(LINES, T, ME / GEV["large"]) for T in WRITES["large"])
    ok = ok and abs(out["15,800 lanes, 3.7e25 clocks, W/E"] - .12) < .005
    return ok, out


def spend(c, n, T):
    """N bits on n lanes in T clocks with colours above c only: colours, how full, energy in E"""
    pre, z = n * T / (2 * PI), np.linspace(0, 45, 1501)

    def bath(h):
        x = c + h * z
        o = 1 / np.expm1(np.maximum(x / h, 1e-9))
        return x, o, pre * np.trapezoid((1 + o) * np.log1p(o) - o * np.log(np.maximum(o, 1e-300)), x)
    h = math.exp(brentq(lambda h: math.log(max(bath(math.exp(h))[2], 1e-300) / S0), math.log(c / 600), 8))
    x, o, _ = bath(h)
    return x, pre * o, pre * np.trapezoid(x * o, x) / E0


def clean(kind, name, n, T, mass=1.):
    """least colour and W/E if, over the whole write, less than one quantum is turned back"""
    def lost(c):
        x, o, _ = spend(c, n, T)
        return math.log(max(np.trapezoid(o * share_back(kind, name, x, mass), x), 1e-300) / m("one", 1.))
    c = brentq(lost, .12, 60, xtol=1e-4)
    return c, spend(c, n, T)[2]


def K10():
    """one quantum turned back is enough to spoil a white face (READ: FAR-MOUTH-743). So: none"""
    out, ok = {}, True
    me = ME / GEV["large"]
    for s in SHAPES:
        out[s] = {"electrons, 15,800 lanes, 3.7e25; 9.3e28": (clean("mass", s, LINES, 3.7e25, me),
                                                             clean("mass", s, LINES, 9.3e28, me)),
                  "wiggles, 1.1e10 ways, 3.7e25; 2.2e28; 9.3e28": tuple(
                      clean("string", s, 1.08e10, T) for T in (3.7e25, 2.2e28, 9.3e28)),
                  "light, first wave, 6 ways, 9.3e28": clean("light", s, 6, 9.3e28)}
    out["wiggles, colours over 1 unit only, empty, 3.7e25, 9.3e28, W/E"] = tuple(
        spend(1., 1.08e10, T)[2] for T in (3.7e25, 9.3e28))
    a = out["empty"]["wiggles, 1.1e10 ways, 3.7e25; 2.2e28; 9.3e28"][2]
    ok = 9 < a[0] < 11.5 and 1.2 < a[1] < 2.2
    ok = ok and max(q[1] for q in out["held by strings"]["wiggles, 1.1e10 ways, 3.7e25; 2.2e28; 9.3e28"]) < .7
    ok = ok and abs(out["one face"]["light, first wave, 6 ways, 9.3e28"][0] / 7.4 - 1) < .12     # READ: 7.4 (741)
    return ok, out


# ------------------------------------------------------------------ K11 to K13: where the Higgs value is nought
def K11():
    """e B r^2 = q/2 (Dirac), so e B > mH^2 out to sqrt(q/2)/mH, and W's gather out to sqrt(q/2)/mW"""
    out, ok = {}, True
    top = m("edge", MH)
    v0 = MH ** 2 * VEV ** 2 / 8                                                # GeV^4, what a nought Higgs value weighs
    for k in RH:
        u = GEV[k]
        lines = lambda r, mm: 2 * (r * mm / u) ** 2
        r0 = lambda q: math.sqrt(q / 2) * u / top
        weigh = lambda q: 4 * PI / 3 * (r0(q) ** 3 - 1) * v0 / u ** 4 / E0
        # hypercharge lines weigh cos^2 of what light's do: what is saved from where our plane's law is plain to the edge
        rq = {"small": 8463., "large": 2.128e5}[k]
        saved = SW2 * COLD[k] ** 2 / (8 * ALPHA) * (1 / rq - 1 / r0(COLD[k])) / E0
        edge = MH ** 4 / (8 * PI * ALPHA) / (3 / (4 * PI * LP2 * ELLS[k] ** 2) * HBC ** 4)
        pole = 4.54e5 * math.sqrt(ELLS["large"] / ELLS[k])                     # GeV, READ (454 TeV, tension_sums T10)
        snap = lambda q: PI * pole ** 2 / (q / 2 * u * u / (2 * ALPHA))         # chance e^-this for a pair of poles
        safe = 2 * PI * pole ** 2 * 2 * ALPHA / 70 / u ** 2                     # lines at which it is 70
        out[k] = {"lines to reach 1.41, 3 radii": (lines(math.sqrt(2), top), lines(3, top)),
                  "W's from (lines at 1.41, 3)": (lines(math.sqrt(2), MW), lines(3, MW)),
                  "reach with the cold count, r_h; nm": (r0(COLD[k]), r0(COLD[k]) * RH[k] * 1e9),
                  "W's belt ends, over the zone's edge": MH / MW, "its weight, E": weigh(COLD[k]),
                  "what the lines save by it, E": saved, "weight at 3 radii, E": 4 * PI / 3 * 26 * v0 / u ** 4 / E0,
                  "field there over our plane's push": edge, "weight of the lines for 3 radii, E":
                  lines(3, MH) ** 2 / (8 * ALPHA) / E0, "field at the mouth for 3 radii, GeV": 3 * MH}
        out[k].update({"snapping, exponent at 3 radii' count": snap(lines(3, MH)), "most lines that don't snap": safe,
                       "the zone then, r_h": r0(safe), "field over push at the mouth then":
                       safe ** 2 / (32 * PI * ALPHA) / (3 / (4 * PI * LP2 * ELLS[k] ** 2) * RH[k] ** 4)})
        a, b = out[k]["lines to reach 1.41, 3 radii"]
        ok = ok and abs(a / {"small": 116, "large": 73400}[k] - 1) < .01 and abs(b / a - 4.5) < 1e-9 and edge < 1e-3
    out["large mouth now"] = {"sqrt(eB), GeV": math.sqrt(LINES / 2) * GEV["large"], "W's gather out to": math.sqrt(
        LINES / 2) * GEV["large"] / MW, "zone": math.sqrt(LINES / 2) * GEV["large"] / MH}
    return ok, out


def K12():
    """lanes a line: outside by electric charge, inside by hypercharge (recalled table), one family of 15 kinds.
    A right-handed kind runs out if its charge is above nought, a left-handed one if below"""
    F = sp.Rational
    #        name, count, handedness, T3 list, Y
    fam = (("L", 1, -1, (F(1, 2), -F(1, 2)), F(-1, 2)), ("e", 1, 1, (0,), F(-1)),
           ("Q", 3, -1, (F(1, 2), -F(1, 2)), m("Y", F(1, 6))), ("u", 3, 1, (0,), F(2, 3)), ("d", 3, 1, (0,), F(-1, 3)))
    inn = {1: 0, -1: 0}
    out = {1: 0, -1: 0}
    cubes, anomaly = 0, 0
    for _, c, h, t3, Y in fam:
        for t in t3:
            if Y != 0:
                inn[int(sp.sign(Y) * h)] += c * abs(Y)
            Qe = t + Y
            if Qe != 0:
                out[int(sp.sign(Qe) * h)] += c * abs(Qe)
            cubes += c * abs(Y) ** 3
            anomaly += h * c * Y ** 3
    ok = inn == {1: 3, -1: 3} and out == {1: 4, -1: 4} and anomaly == 0
    kinds = float(3 * cubes / 2)
    return ok, {"one family, lanes a line each way: in the zone, outside": (inn[1], out[1]), "three families": (9, 12),
                "sum of |Y|^3 a line, to set beside 6 outside": kinds,
                "light's part of the hypercharge wave outside": 1 - SW2,
                "lines in the zone for l = 1 to be half light": 2 * PI / (ALPHA / (1 - SW2)) / kinds}


def K13():
    """rest mass that comes back outside r0 (estimate of its shape: rises as the root, rounded over (r0/mH^2)^(1/3))"""
    belt, out = (MW / MH) ** 2, {}

    def zone(r0, rnd):
        d = 2 * rnd / r0 / (1 - belt)

        def M(e):
            z = (1 - r0 * r0 / (1 + e) ** 2) / (1 - belt)
            h2 = (z + math.sqrt(z * z + d * d)) / 2
            return TINY * math.sqrt(h2 / (1 + h2 ** 6) ** (1 / 6))
        return M
    w = np.array([.4775, 1., 2.])
    plain = np.exp(np.interp(w, W, table("mass", "empty")))
    out["no zone, over mass^2, at 0.48, 1, 2 units"] = tuple(plain)
    ok = True
    for r0 in (math.sqrt(2), 3., 30.):
        rnd = (r0 * (GEV["large"] / MH) ** 2) ** (1 / 3) * m("round", 1.)
        out["zone to %.3g, large mouth" % r0] = r = tuple(back(w, "empty", M=zone(r0, rnd)) / TINY ** 2)
        if r0 < 5:
            ok = ok and r[0] > 2 * plain[0] and r[2] > 100 * plain[2]
    for k, tag, q in (("small", "cold count", COLD["small"]), ("large", "cold count", COLD["large"]),
                      ("small", "7.9e9 lines", 7.9e9), ("small", "1e7 lines", 1e7), ("small", "1e6 lines", 1e6)):
        r0 = math.sqrt(q / 2) * GEV[k] / MH
        rnd = (r0 * (GEV[k] / MH) ** 2) ** (1 / 3)
        # far out: mass^2 (slope pi/4)(2w)^-3 e^(-4 w rnd); colours above which one quantum in 1e27 comes back
        lost = lambda c: 2 * math.log(MMU / GEV[k]) + math.log(1.7 / r0) - 3 * math.log(2 * c) - 4 * c * rnd + 62
        c = brentq(lost, 1e-4, 50)
        out["%s, %s: rounded over, r_h; none turned back above, units; W/E on electrons and muons" % (tag, k)] = (
            rnd, c, spend(c, 2 * q, WRITES[k][0])[2])
        out["rest mass over that colour, " + tag + ", " + k] = {a: b / GEV[k] / c for a, b in (
            ("tau", 1.777), ("bottom", 4.18), ("top", 172.6))}
        if tag == "7.9e9 lines":
            g2 = ALPHA * q / PI
            out["there: lanes with under 1 in 100 charge, W/E on them"] = (g2 / 100, spend(c, g2 / 100, WRITES[k][0])[2])
            ok = ok and out["%s, %s: rounded over, r_h; none turned back above, units; W/E on electrons and muons" % (
                tag, k)][2] < .4
    return ok, out


def K14():
    """lags; what a sky of 2.7 K sends in along the lines (light's radial half, eased by the electrons)"""
    out = {}
    w = 2.7 * HEAT
    e0 = ALPHA * LINES / PI / 6 / (ME / GEV["large"]) ** 2
    s = .5539 ** 2 * (ME / GEV["large"]) ** 2
    out["behind plain radial light, clocks: electrons, small, large"] = tuple(1.9 * (ME / GEV[k] / w) ** 2 for k in RH)
    out["joint wave, l = 1, out to 4,500 r_h, clocks"] = s / (2 * w * w) * math.sqrt(e0) * PI / 2
    out["plain light, l = 1"] = 2 / (2 * w * w)
    h = 2.725 * 8.617333e-14 / GEV["large"]
    # slow waves: psi'' = 2 psi/(x^2 + e0) has 1 + x^2/e0, so the share let in is 4 w^4 e0^2/9
    xs = sp.symbols("x")
    ps = 1 + xs ** 2
    ok = sp.simplify(ps.diff(xs, 2) - m("num", 2) * ps / (1 + xs ** 2)) == 0
    rate = 3 / (2 * PI) * 4 / 9 * e0 ** 2 * 24.886 * h ** 5
    out["hits of a 2.7 K sky in 9.3e28 clocks: with lines"] = rate * 9.3e28
    out["sky for one hit in that write, K"] = 2.725 * (rate * 9.3e28) ** -.2
    paired = 2 / (2 + ALPHA * LINES / PI)
    out["rest energy that goes out as pairs, l = 1, share of W"] = paired * 2 * ME / GEV["large"] / w
    P = E0 / 3.7e25                                                            # E in the short write, first wave
    a = math.sqrt(P)
    out["real charges, if they carry the current of l = 1: so many in 3.7e25 clocks, rest energy in E"] = tuple(
        a * 2 * math.sqrt(3 / 4 / PI) * 2 * PI * 2 / PI / math.sqrt(4 * PI * ALPHA) * 3.7e25 * k
        for k in (1, ME / GEV["large"] / E0))
    out["pairs among 1e27 quanta"] = 1e27 * paired
    return ok and out["hits of a 2.7 K sky in 9.3e28 clocks: with lines"] < 1e-3, out


CHECKS = (K1, K2, K3, K4, K5, K6, K7, K8, K9, K10, K11, K12, K13, K14)
MUTANTS = (
    ("the lowest state's shape taken for one line more", {"flux": 1}, K1),
    ("light's wall with l^2 for l(l + 1)", {"L2": 1.}, K2),
    ("the lanes' fit worked for one line more", {"off": 1}, K3),
    ("the pull between light and charge made to change with R", {"local": 1}, K4),
    ("a pattern that also changes along the ray", {"both": 1}, K5),
    ("pairs that begin at half their rest energy squared", {"gap": 2.}, K6),
    ("a wiggle that doesn't feel the ball's size as R^2", {"ball": 1}, K7),
    ("the (E.B)^2 term left out of our plane's law", {"born": 0}, K8),
    ("the bound with pi/3 for 3/pi", {"front": PI / 3}, K9),
    ("a million million quanta turned back taken as none", {"one": 1e12}, K10),
    ("the zone set by the W's mass", {"edge": MW}, K11),
    ("the quark pair's hypercharge taken as a third", {"Y": sp.Rational(1, 3)}, K12),
    ("rest mass that comes back gently, over many radii", {"round": 60.}, K13),
    ("slow light's wall twice as high", {"num": 6}, K14),
)


def show(v):
    if isinstance(v, dict):
        return "{" + "; ".join("%s: %s" % (a, show(b)) for a, b in v.items()) + "}"
    if isinstance(v, (list, tuple)):
        return "(" + ", ".join(show(q) for q in v) + ")"
    return "%.4g" % v if isinstance(v, (float, np.floating)) else str(v)


def main():
    good, t0, quiet = 0, time.time(), "--selftest" in sys.argv
    for c in CHECKS:
        MUT.clear()
        t1 = time.time()
        ok, text = c()
        good += bool(ok)
        tail = "" if quiet else ": " + show(text)
        print("[%s] %s (%.1f s)%s" % ("ok" if ok else "FAIL", c.__name__, time.time() - t1, tail))
    print("checks: %d/%d (%.1f s)" % (good, len(CHECKS), time.time() - t0))
    if not quiet:
        return good == len(CHECKS)
    caught = 0
    for name, change, c in MUTANTS:
        MUT.clear()
        MUT.update(change)
        try:
            hit = not c()[0]
            word = "caught" if hit else "MISSED"
        except Exception as x:                                                 # a crash is not a catch
            hit, word = False, "CRASHED, not caught (%s: %s)" % (type(x).__name__, x)
        caught += hit
        print("  mutant for %s, %s: %s" % (c.__name__, name, word))
    MUT.clear()
    print("mutants caught: %d/%d (%.1f s)" % (caught, len(MUTANTS), time.time() - t0))
    return good == len(CHECKS) and caught == len(MUTANTS)


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
