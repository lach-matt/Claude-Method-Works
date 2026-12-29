#!/usr/bin/env python3
"""Item 968, F: the fields of the bulk and light on our plane. Own code (numpy, scipy).
  --selftest   every check, one line each       --mutants   a broken copy of each must fail
  --words      the numbers the page uses        --lean      Find968F.lean, and broken copies of it refused
Units in the plane sums: the heavy field's mass M = 1, its size f = 1, so the bare push is 2."""
import sys, os, re, subprocess, tempfile, warnings
import numpy as np
from scipy.integrate import solve_bvp, solve_ivp, quad
from scipy.optimize import brentq, fsolve, minimize
from scipy.special import kve
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
BAD = None                                   # name of the broken copy, if one is asked for
def bad(n): return BAD == n
C, G, HBAR, E0, MU0 = 2.99792458e8, 6.6743e-11, 1.054571817e-34, 1.602176634e-19, 1.25663706212e-6
ELLS = (0.667e-9, 10.607e-6)
HP = np.pi / 2
def push(ell): return 3 * C**4 / (4 * np.pi * G * ell**2)

# ---------- L003: strength that goes with the field's value ("local" fadings) ----------
def T_local(x, D):
    """our plane's pull along the lines over its bare push; x: the lines' energy over the push; D(u) any fading"""
    n = quad(lambda u: D(u) / np.cos(u), -HP, HP, limit=200)[0]
    return 0.5 * quad(lambda u: np.sqrt(np.cos(u)**2 + 2 * x * 2 / n * D(u)), -HP, HP, limit=200)[0]
def fam(c): return lambda u: np.cos(u)**2 * (1 + c * np.sin(u)**2)
def BI(x): return np.sqrt(1 + 2 * x)
def weak(c):                                  # twice the coefficient of x^2: light on light, cos^2 = 1
    n = 2 + 2 * c / 3
    return 0.5 * quad(lambda u: (2 / n * (1 + c * np.sin(u)**2))**2 * np.cos(u), -HP, HP)[0]
def strong(c):                                # pull at the greatest fields, cos^2 = 1
    n = 2 + 2 * c / 3
    return 0.5 * quad(lambda u: np.cos(u) * np.sqrt(2 / n * (1 + c * np.sin(u)**2)), -HP, HP)[0]
def pole(c):                                  # what a pole's lines weigh on a thin plane, in plain units
    D = fam(c)
    return (quad(lambda r: r * r * (T_local(r**-4, D) - 1), 0.02, 1, limit=100, epsrel=1e-6)[0]
            + quad(lambda q: (T_local(q**4, D) - 1) / q**4, 5e-3, 1, limit=100, epsrel=1e-6)[0])
def c01():
    """charge: light by a law that keeps its own freedom is alike at every depth, so all kinds have one charge;
    light held by a rest mass and a push isn't, and kinds held 1 and 1.2 differ far over 1e-21"""
    y = np.linspace(-40, 40, 400001)
    def g(hold, wave): p = np.cosh(y)**(-2 * hold); return np.trapezoid(p * wave, y) / np.trapezoid(p, y)
    flat = np.ones_like(y)
    if bad("c01"): flat = np.exp(-0.1 * abs(y))
    same = abs(g(1, flat) / g(1.2, flat) - 1)
    b = 1e-3; d = abs(g(1, np.exp(-b * abs(y))) / g(1.2, np.exp(-b * abs(y))) - 1) / b
    reach = d / 1e-21                          # thicknesses that light must reach out for 1e-21
    return same < 1e-14 and 0.05 < d < 0.1, dict(slope=d, reach=reach, metres=reach * HBAR * C / (8.86e12 * E0))
def c02():
    """a smooth fading, never below nought, nought at the rest places: no first-order part there, so cos^2 times a
    rest"""
    rng = np.random.default_rng(968); ok = 0; k = np.arange(5)
    for _ in range(300):                       # mirror-even sums of waves on the circle, shut at +-pi/2
        a = rng.normal(size=5); a[0] = a[2] - a[4]
        if bad("c02"): a[1] = a[3] = 0; a[2] = -abs(a[2]) - 9 * abs(a[4])
        slope = -a[1] + 3 * a[3]; e = 1e-3 * min(1, abs(slope)) + 1e-9
        d = [sum(a[i] * np.cos(k[i] * (HP + q)) for i in k) for q in (-e, e)]
        ok += min(d) < 0 < max(d)              # with a slope there it goes below nought on one side
    v = np.linspace(-np.pi, np.pi, 2001)       # and one without a slope: even waves only
    whole = .75 + np.cos(2 * v) + .25 * np.cos(4 * v)
    return ok == 300 and np.allclose(whole, np.cos(v)**2 * (1 + np.cos(2 * v))), dict(tried=300)
def c03():
    """of all fadings with one and the same charge cos^2 gives our plane the greatest pull, at every field"""
    worst, tried = -9, 0
    for D in [fam(c) for c in (-1, -.5, .5, 2, 20)] + [lambda u: np.cos(u)**4,
        lambda u: np.cos(u)**2 * (1.2 + np.sin(u)),
              lambda u: np.cos(u)**2 * np.exp(np.sin(3 * u))]:
        for x in (.01, .3, 1, 5, 50):
            top = BI(x) if not bad("c03") else 1 + .9 * x / (1 + x)
            worst = max(worst, T_local(x, D) - top); tried += 1
    return worst < 1e-9, dict(tried=tried, worst=worst)
def c04():
    """how far the amounts move: one further wave of any size; light on light is never under cos^2's"""
    cs = (-1, -.5, .12, .5, 1, 2, 5, 20, 1e6); w = [weak(c) for c in cs]; s = [strong(c) for c in cs]
    p0 = pole(0); p = [pole(c) / p0 for c in cs]
    lo = 1 if not bad("c04") else 1.1
    return min(w) >= lo - 1e-9 and max(s) <= 1 + 1e-9 and max(p) <= 1 + 1e-6 and min(p) > .89, dict(weak=(min(w),
        max(w)),
            strong=(min(s), max(s)), pole=(min(p), max(p)), small=(strong(.12), pole(.12) / p0))

# ---------- L003: print's bulk filled with magnetic charge, the filling nought in the middle ----------
def fill(s, beta, guess=None):
    """angle u and light's wave: u'' = -sin u cos u (1 + beta s^2 chi^2), chi'' = s^2 sin^2 u chi, chi'(0) = 1.
    s: light's weight in the filling over the heavy field's; beta: the field squared (over f^2 times charge)."""
    L = max(12.0, 12 / min(1, s))
    def f(z, y):
        S, c = np.sin(y[0]), np.cos(y[0])
        return np.array([y[1], -S * c * (1 + beta * s * s * y[2]**2), y[3], s * s * S * S * y[2]])
    def bc(a, b): return np.array([a[0], a[3] - 1, b[1] - (HP - b[0]), b[3] + s * b[2]])
    if guess is None:
        z = np.linspace(0, L, 400)
        y = np.array([2 * np.arctan(np.tanh(z / 2)), 1 / np.cosh(z), -np.exp(-s * z) / s, np.exp(-s * z)])
    else: z, y = guess
    r = solve_bvp(f, bc, z, y, tol=1e-8, max_nodes=100000); assert r.success, r.message
    zz = np.linspace(0, L, 20001); u, v, c, p = r.sol(zz); t = lambda q: 2 * np.trapezoid(q, zz)
    K, P = t(v * v / 2), t(np.cos(u)**2 / 2)
    Gs, H = .5 * beta * t(s * s * np.sin(u)**2 * c * c), .5 * beta * t(p * p)
    return dict(K=K, P=P, G=Gs, H=H, N=2 * abs(c[0]), guess=(r.x, r.y), z=zz, psi=p)
def pulls(s, x, r0=None):
    r0 = r0 or fill(s, 0.0); beta = 4 * x / r0["N"]; g = r0["guess"]
    for b in np.linspace(0, beta, 1 + max(1, int(beta // 3 + 1)))[1:]: r = fill(s, b, g); g = r["guess"]
    r["To"] = (r["K"] + r["P"] + r["G"] + r["H"]) / 2; r["Ts"] = (r["K"] + r["P"] - r["G"] - r["H"]) / 2
    return r
def c05():
    """in every law: the pull across the lines is twice the angle's own law less twice light's own slope"""
    worst = 0
    for s in (1, 2, 5):
        for x in (.3, 1, 3):
            r = pulls(s, x); rhs = (2 * r["P"] - 2 * r["G"]) / 2
            if bad("c05"): rhs = r["P"]
            worst = max(worst, abs(r["Ts"] - rhs), abs(r["N"] * 2 * x / fill(s, 0.)["N"] - (r["G"] + r["H"])))
    return worst < 2e-5, dict(worst=worst)
def most(s):
    r0 = fill(s, 0.0); return brentq(lambda x: pulls(s, x, r0)["Ts"], .9, 3, xtol=1e-5)
def light_on_light(s):
    r0 = fill(s, 0.0); e = 2e-3; n1, n2 = (pulls(s, q, r0)["N"] / r0["N"] for q in (e, 2 * e))
    return -(4 * n1 - n2 - 3) / (2 * e)
def c06():
    """with print's filling there is a most again, and light on light is weaker than cos^2's (s up to some 20)"""
    out = {s: (most(s), light_on_light(s)) for s in (.1, 1, 2, 5, 20)}
    if bad("c06"): out[2] = (9, .2)
    a = [v[0] for v in out.values()]
    return 1 < min(a) and max(a) < 2.01 and out[5][1] < 1 and out[1][1] < .2, out
def c17():
    """the most stays between 1 and 2 if the filling follows the angle in other ways (its square goes as sin^4, sin^6)"""
    def run(s, beta, q, guess=None):
        def f(z, y):
            S, c = np.sin(y[0]), np.cos(y[0]); A = S * S
            return np.array([y[1], -S * c * (1 + beta * s * s * y[2]**2 * q * A**(q - 1)), y[3], s * s * A**q * y[2]])
        def bc(a, b): return np.array([a[0], a[3] - 1, b[1] - (HP - b[0]), b[3] + s * b[2]])
        z = np.linspace(0, 12, 400)
        g = guess or (z, np.array([2 * np.arctan(np.tanh(z / 2)), 1 / np.cosh(z), -np.exp(-s * z) / s - .5,
            np.exp(-s * z)]))
        r = solve_bvp(f, bc, *g, tol=1e-7, max_nodes=50000); assert r.success
        z = np.linspace(0, 12, 8001); u, _, c, _ = r.sol(z)
        return np.trapezoid(np.cos(u)**2 - beta * s * s * np.sin(u)**(2 * q) * c * c, z) , 2 * abs(c[0]), (r.x, r.y)
    out = []
    for q, s in ((2, 1), (2, 5), (3, 1), (3, 5)):
        _, N, g0 = run(s, 0, q)
        def across(x):
            g = g0
            for b in np.linspace(0, 4 * x / N, 4 + int(2 * x / N))[1:]: v, _, g = run(s, b, q, g)
            return v
        out.append(brentq(across, 1, 3, xtol=1e-3))
    if bad("c17"): out.append(4)
    return 1 < min(out) and max(out) < 2.01, dict(most=out)
def c07():
    """weak fields: both laws are one; a body's 15,800 charges sit there; the most is 1e8 charges"""
    def count(x, ell, r): return 4 * np.pi * r * r * np.sqrt(2 * MU0 * x * push(ell)) / (2 * np.pi * HBAR / E0)
    r = 2.1e-16; e = (15800 / count(1, ELLS[1], r))**2
    if bad("c07"): e *= 1e8
    d = abs(pulls(2, 1e-3)["To"] - BI(1e-3))
    return e < 1e-7 and d < 1e-6, dict(e=e, most=(count(1.01, ELLS[1], r), count(2.0, ELLS[1], r)),
        bundle=(1.3e8 / count(1, 8.24e-6, r * (8.24 / 10.607)**(1 / 3)))**2)
def c08():
    """the flux a filling makes is no cos^2: nearest when light weighs twice the heavy field in it"""
    r = fill(2, 0.0); z = r["z"]; w = r["psi"] / np.trapezoid(r["psi"], z); k = 1 / np.cosh(z)**2
    gap = np.trapezoid(abs(w - k), z)
    far = -np.log(np.interp(5, z, w) / np.interp(4, z, w)); farc = -np.log(np.cosh(4)**2 / np.cosh(5)**2)
    if bad("c08"): gap = 0
    return .02 < gap < .12 and abs(far - farc) < .02, dict(unlike=gap / 2, N=r["N"])
def c09():
    """a depth without end: a bulk strength of eps adds eps times the depth, so it has to be next to nought"""
    M = 8.86e12 * E0 / (HBAR * C); out = 2 / (M * 73 * ELLS[1])
    if bad("c09"): out = 1
    return out < 1e-16, dict(eps=out)

# ---------- L004 ----------
def c10():
    """one constant on both sides: a slant left over from the start fades as 1/size^4 against the bend; today under"""
    # print's eq. 17, 18: slant d/a = 2F/(rho a^4); at 1 MeV its share of the growth is under a tenth
    H = 1.66 * np.sqrt(10.75) * (1e-3)**2 / 1.2209e19 / 6.582e-25 * np.sqrt(.1)      # 1/s
    shrink = (2.35e-4 / 1e6)**(4 if not bad("c10") else 0)
    s = [H * l / C * shrink for l in ELLS]
    return max(s) < 1e-50, dict(then=[H * l / C for l in ELLS], now=s)
def c11():
    """the test: far and near gravity together tell unlike sides: (far number)^2 over (near number)^2 = 1 + 3 a^2"""
    a = np.linspace(0, .9, 10); l1, l2 = 1 + a, 1 - a
    far = (l1**3 + l2**3) / (l1 + l2); near = ((l1 + l2) / 2)**2
    k = 3 if not bad("c11") else 2
    return np.allclose(far / near, 1 + k * a * a), dict(at10=far[1] / near[1] - 1)

# ---------- L006 ----------
def roll(f, start, Om=.305, Or=9e-5):
    def go(V0):
        def rhs(x, y):
            V = V0 * (1 - np.cos(y[0] / f)) / 2; m, r = Om * np.exp(-3 * x), Or * np.exp(-4 * x)
            H2 = (m + r + V) / (1 - y[1]**2 / 6)
            return [y[1],
                -(3 - (3 * m + 4 * r) / (2 * H2) - y[1]**2 / 2) * y[1] - 3 * V0 * np.sin(y[0] / f) / (2 * f) / H2]
        return solve_ivp(rhs, (np.log(1e-3), 0), [start * f, 0], rtol=1e-8, atol=1e-10, dense_output=True)
    def miss(V0):
        p, q = go(V0).y[:, -1]; return (Om + Or + V0 * (1 - np.cos(p / f)) / 2) / (1 - q * q / 6) - 1
    V0 = brentq(miss, .3, 40); s = go(V0)
    def H2w(a):
        p, q = s.sol(np.log(a)); V = V0 * (1 - np.cos(p / f)) / 2
        h = (Om * a**-3 + Or * a**-4 + V) / (1 - q * q / 6); k = h * q * q / 6; return h, (k - V) / (k + V)
    return H2w
ZS = np.array([.1, .2, .3, .51, .71, .93, 1.32, 1.48, 2.33])
def two_numbers(H2w):
    def dist(h): return np.array([quad(lambda z: h(1 / (1 + z)), 0, z)[0] for z in ZS] + [h(1 / (1 + z)) for z in ZS])
    d = dist(lambda a: H2w(a)[0]**-.5)
    def cost(q):
        w0, wa, Om = q
        return np.sum(np.log(dist(lambda a: (Om * a**-3 + 9e-5 * a**-4 + (1 - Om - 9e-5) * a**(-3 * (1 + w0 + wa))
                      * np.exp(-3 * wa * (1 - a)))**-.5) / d)**2)
    return minimize(cost, [-.86, -.2, .305], method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-13)).x
def c12():
    """the light field never goes under -1, and read as print reads the sky it changes by -0.23 to -0.32"""
    out = {}; floor = 0
    for f, a, b in ((.3, 2.92, 3.0), (1, 1.6, 2.0), (2, .95, 1.2)):
        th = brentq(lambda t: roll(f, t)(1.)[1] + .861, a, b, xtol=1e-4); h = roll(f, th)
        floor = min(floor, min(h(1 / (1 + z))[1] for z in np.linspace(0, 5, 26))); q = two_numbers(h); out[f] = (q[0],
            q[1])
    if bad("c12"): floor = -1.1
    wa = [v[1] for v in out.values()]
    return floor >= -1 and -.40 < min(wa) and max(wa) < -.2, dict(wa=(max(wa), min(wa)),
        errors=((.60 + max(wa)) / .18, (.60 + min(wa)) / .18), floor=floor)

# ---------- L029, L077, L078 ----------
def c13():
    """how the separate field feels the heavy one: three ties with the same leak are one from outside, to t/l"""
    def out(tie, t, b=2.58, e=2.0):            # l = 1; slope over value just outside, the far side fading as exp(-e y)
        y1 = 12 * t; n = quad(lambda y: tie(y / t), -y1, y1, points=[0])[0] / b
        r = solve_ivp(lambda y, s: tie(y / t) / n + e * e - s * s, (-y1, y1), [e], rtol=1e-11, atol=1e-12,
            max_step=t / 5)
        return r.y[0, -1]
    ties = [lambda q: np.cosh(q)**-2, lambda q: np.cosh(q)**-4, lambda q: np.cosh(q)**-2 * (1 + 3 * np.tanh(q)**2)]
    if bad("c13"): ties[1] = lambda q: 1.3 * np.cosh(q)**-2; n0 = None
    sp = []
    for t in (1e-3, 1e-4):
        v = [out(k, t) for k in ties]
        if bad("c13"): v[1] += .5
        sp.append(max(v) - min(v))
    return sp[1] < 1e-3 and 7 < sp[0] / sp[1] < 13, dict(spread=sp, real=sp[1] / 1e-4 * 2.2e-20 / ELLS[1])
def series(nu, c):
    n, s = 2 * nu, [1.0, (1 - 2 * nu) / 2]
    for k in range(2, 6): s.append(((2 - k) * s[k-1] - n * s[k-1] - sum(s[i] * s[k-i] for i in range(1, k))) / 2)
    h, m = [1.0], 4 * nu * nu
    for k in range(1, 5): h.append(h[-1] * (m - (2 * k - 1)**2) / (8 * k))
    def ln(u):
        P = np.polynomial.polynomial.polymul; w = [u]
        for _ in range(3): w.append(P(w[-1], u)[:5])
        return w[0] - w[1] / 2 + w[2] / 3 - w[3] / 4
    return ln(np.array([0, s[1] + c, s[2], s[3], s[4]])) + ln(np.array([0] + h[1:]))
GX, GW = np.polynomial.legendre.leggauss(300)
def two(nu, c):
    a = series(nu, c)
    def I(X):
        t = (GX + 1) / 2; x = X * t * t; w = GW * X * t
        L = np.log((x * kve(nu - 1, x) / kve(nu, x) + c) * kve(nu, x) * np.sqrt(2 * x / np.pi))
        return np.sum(w * x**3 * L) - (X**4 * (np.log(X) / 4 - 1 / 16) + a[1] * X**3 / 3 + a[2] * X * X / 2 + a[3]
            * X + a[4] * np.log(X))
    return np.array([a[4], 2 * I(80.) - I(40.)])
def balance(n, start):
    g = 5 * two(2.0, 0.0)
    def F(q): return n * two(abs(q[0]), abs(q[1])) + g
    q, i, ok, _ = fsolve(F, start, full_output=True); return abs(q[0]), abs(q[1]), ok == 1 and max(abs(F(q))) < 1e-7
def c14():
    """654's two demands don't pick a field without direction: six copies of a field with four like parts meet them"""
    r = series(np.sqrt(4 - 2.6948), np.sqrt(4 - 2.6948) - 2 + 2.4882)[4]                # the record's own point
    one, four, many = balance(1, (1.1, 1.6)), balance(4, (.8, .8)), balance(24, (1.4, .2))
    # a direction: rest mass^2 = nu^2 - 1
    leak = one[1] - one[0] + 2; m2 = [q[0]**2 - 1 for q in (four, many)]
    if bad("c14"): m2[1] = -1
    return abs(r - 135 / 128) < 1e-3 and all(q[2] for q in (one, four,
        many)) and abs(leak - 2.45) < .01 and m2[0] < 0 < m2[1], dict(leak=leak, single=m2[0], copies=m2[1])
def c15():
    """one wave and a flat plane: 659's law is then the only one, and light by the field's own law gives MB's pull
    whatever the shape of that law"""
    k = .1; u = np.linspace(-HP, HP, 2001); w = 1.0
    V = (w * np.cos(u))**2 / 2 - 2 * k / 3 * (w * np.sin(u))**2; A = np.column_stack([np.ones_like(u), np.cos(2 * u)])
    fit, res, *_ = np.linalg.lstsq(A, V, rcond=None); one_wave = np.max(abs(A @ fit - V))
    shapes = [lambda q: np.cos(q)**2, lambda q: np.cos(q)**2 * (1 + 2 * np.sin(q)**2), lambda q: (1 - (q / HP)**2)**2]
    worst = 0
    for sh in shapes:
        s0 = quad(lambda q: np.sqrt(sh(q)), -HP, HP)[0]
        for x in (.3, 2): 
            D = (lambda q: 2 * x * sh(q)) if not bad("c15") else (lambda q: 2 * x * np.cos(q)**2)
            worst = max(worst, abs(quad(lambda q: np.sqrt(sh(q) + D(q)), -HP, HP)[0] / s0 - BI(x)))
    return one_wave < 1e-12 and worst < 1e-9, dict(one_wave=one_wave, worst=worst)
def c16():
    """the heavy field's mass by its strength: a fourth root, so ten times the strength is 1.8 times the mass"""
    def TeV(g, ell): return (g * push(ell) / 2 * (HBAR * C)**3)**.25 / E0 / 1e12
    p = .25 if not bad("c16") else .5
    v = [TeV(1, l) for l in ELLS]
    return abs(TeV(10, ELLS[1]) / v[1] - 10**p) < 1e-9 and abs(v[1] - 8.86) < .1, dict(one=v, low=TeV(.0013, ELLS[1]),
        high=TeV(3, ELLS[1]))

ALL = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13, c14, c15, c16, c17]
def selftest(show=True):
    good = 0
    for f in ALL:
        try: ok, d = f()
        except Exception as e: ok, d = False, repr(e)[:80]
        good += ok
        if show: print(f.__name__, "ok  " if ok else "FAIL", " ".join(f.__doc__.split())[:100])
    print(f"{good}/{len(ALL)} checks pass"); return good == len(ALL)
def mutants():
    global BAD; caught = 0
    for f in ALL:
        BAD = f.__name__
        try: ok, _ = f()
        except Exception: ok = False
        caught += not ok; print(BAD, "caught" if not ok else "MISSED")
    BAD = None; print(f"{caught}/{len(ALL)} broken copies caught"); return caught == len(ALL)
def words():
    for f in ALL:
        _, d = f(); print(f.__name__, " ".join(f.__doc__.split()), "\n     ", d)
LEAN = "/root/sci/bin/lean/lean"
BREAK = [("(push : a ≠ b) : a = -b", "(push : a ≠ b) : a = b"), ("V right = V left := by", "V right = V left + 1 := by"),
         ("    (dn : ∀ n : Int, 0 < n → 0 ≤ -(p * (n * n)) + q * n - r) : p = 0", "    (dn : ∀ n : Int, 0 < n → 0 ≤ 0 "
             "* (n * n) + 0 * n + 0 * r) : p = 0"),
         ("(v * a + w * b) * (v * a + w * b) ≤ (v + w)", "(v + w) * (v * a + w * b) * (v * a + w * b) ≤ (v + w)"),
         ("= 2 * P - 2 * G := by omega", "= 2 * P := by omega"), ("(strong : P < G) : K + P - G - H < 0",
             "(strong : G < P) : K + P - G - H < 0"),
         ("(rest : K + 0 = P + H) (hP : 0 ≤ P)", "(rest : K + 0 = P + H) (hP : P ≤ 0)"),
         ("(goes_on : D right = 1)", "(goes_on : D right = 0)"),
             ("(turns : t ≠ 0) (value_everywhere : t + t + 0 = 0)",
                 "(turns : t ≠ 0) (value_everywhere : t + -t + 0 = 0)"),
         ("t + -t + 0 = 0", "t + t + 0 = 0"), ("(hs : 0 < s) (empty_keeps : -s = s)", "(hs : 0 ≤ s) (empty_keeps : -s "
             "= s)"), ("∃ k, k ≤ n ∧ f k = 0", "∃ k, k < n ∧ f k = 1")]
def lean():
    src = open(os.path.join(HERE, "Find968F.lean")).read()
    def runs(t):
        with tempfile.NamedTemporaryFile("w", suffix=".lean", delete=False) as h: h.write(t)
        r = subprocess.run([LEAN, h.name], capture_output=True, text=True).returncode == 0; os.unlink(h.name); return r
    ok = runs(src); refused = 0
    for a, b in BREAK:
        assert src.count(a) == 1, a
        refused += not runs(src.replace(a, b))
    print("Lean passes:", ok, "| theorems:", len(re.findall(r"^theorem", src, re.M)), f"| broken copies refused: "
        f"{refused}/{len(BREAK)}")
    return ok and refused == len(BREAK)
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    r = {"--selftest": selftest, "--mutants": mutants, "--words": words, "--lean": lean}[a]()
    sys.exit(0 if r in (True, None) else 1)
