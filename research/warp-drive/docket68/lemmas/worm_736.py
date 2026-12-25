#!/usr/bin/env python3
"""worm_736.py -- item 736, the wormholes of WORM-736.tsv: their throats, their null energy, their black-hole relatives.

Words.  Metric: -f dt^2 + dx^2/h + R^2 dOmega_n, n = 2 in four dimensions, 3 in five.  A straight ray has k = (1/f) d_t
+ sqrt(h/f) d_x, so its affine length has dlam = sqrt(f/h) dx, and its clock is the one that shows t.
N ("null energy on the way through") = (throat's area) x integral of T_kk dlam, with G = 1, T_kk = R_kk/8pi (Einstein's
equations).  Its unit is a/G in four dimensions and a^2/G5 in five, a the throat's radius.
  E   (exact, sympy) R_kk of that metric is -n R''/R, a dash being d/dlam: from the curvature itself, n = 2 and 3.
  T   (computed, each row of the table with f, h, R) least radius, flare-out, N; N twice: from R_kk, and from the ends
      and the square.  The table's own N column is held against it.
  S   (exact by algebra, tried on 300 random shapes) light that goes in converging and comes out spreading has met a
      negative total.  Control: light that comes out converging need not.
  B   (exact by algebra, tried on every row) bounds: if R'' is nowhere negative and the clocks agree far off, |N| <= 2
      (4D), 3pi/2 = 4 E (5D).  If all is empty beyond R1, then |N| >= 2 a/R1, or 4 E a/R1 in five.
  L   (exact, sympy) which wormhole's formula is a black hole's with one number changed.
  K   (exact, sympy) which wormholes have a black hole's own space (h, R) and only another clock (f).
  Q   (exact, sympy) the sources named in the table are what Einstein's equations give (Casimir, phantom, Chaplygin,
      trace-free ones), and the 5D string-cloud "wormhole" of 2608.15049 is a black hole.
READ: the forms f, h, R (sources in the table).  By us: every number here.  ASSUMED: nothing about what holds them.
Run: python3 worm_736.py | --selftest | --mutants     (about 7 s, mutants 40 s; sympy, scipy)
"""
import csv
import math
import os
import random
import sys

import sympy as sp
from scipy.integrate import quad

HERE = os.path.dirname(os.path.abspath(__file__))
TSV = os.path.join(os.path.dirname(HERE), "WORM-736.tsv")
x = sp.Symbol("x", real=True)
N_COL = "null energy on the way through, in units of throat radius over G"
AREA = {2: 4 * math.pi, 3: 2 * math.pi ** 2}
FUNCS = {"x": x, "Abs": sp.Abs, "sqrt": sp.sqrt, "exp": sp.exp, "atan": sp.atan, "cosh": sp.cosh, "asin": sp.asin,
         "pi": sp.pi}

# Per row: numbers for its parameters, the chart (full: x runs through the throat; half: x >= x0, used twice; right:
# x > 0 is the whole object), the throat's x, the throat's radius, a thin shell's place if any, and the table's cut.
P = {
    "ER-1935": dict(p=dict(M=0.5), c="full", x0=0, a=1, shell=0),
    "ER-NULL": dict(p=dict(M=0.5), c="full", x0=0, a=1, shell=0),
    "ER-CHARGED": dict(p=dict(q=1), c="full", x0=0, a=1, shell=0),
    "ELLIS": dict(p=dict(a=1), c="full", x0=0, a=1),
    "ELLIS-MASS": dict(p=dict(M=0.5, n=1), c="full", x0=0.5, a=None),
    "MT-ZERO-TIDE": dict(p=dict(a=1), c="half", x0=1, a=1),
    "SHELL": dict(p=dict(M=0.3, a=1), c="full", x0=0, a=1, shell=0),
    "SHELL-LAMBDA": dict(p=dict(M=0.3, a=1, L=-0.1), c="full", x0=0, a=1, shell=0),
    "PHANTOM-FLUID": dict(p=dict(a=1, w=-2), c="half", x0=1, a=1),
    "CHAPLYGIN": dict(p=dict(a=1, K=0.01), c="half", x0=1, a=1, cut=1.5),
    "CASIMIR": dict(p=dict(a=1), c="half", x0=1, a=1),
    "LONG-THROAT": dict(p=dict(a=1, L=100), c="full", x0=0, a=1),
    "EDM-EXACT": dict(p=dict(Q=0.5, a=1), c="half", x0=1, a=1),
    "EDM-COLD": dict(p=dict(Q=0.999, a=1), c="half", x0=1, a=1),
    "EGB-VACUUM": dict(p=dict(s=0), c="full", x0=0, a=1, n=3, far=15.0),
    "R2-VACUUM": dict(p=dict(a=1), c="full", x0=0, a=1, g=[1 + x ** 2 / (1 + x ** 2) ** 2, 2 - 1 / (1 + x ** 2)]),
    "T-DUAL": dict(p=dict(a=1), c="full", x0=0, a=1, g=[1 - sp.Rational(1, 2) / sp.sqrt(x ** 2 + 1)]),
    "TRAPPED-GHOST": dict(p=dict(a=1 / math.sqrt(3)), c="full", x0=0, a=None, g=[1 + 0 * x]),
    "CONFORMAL": dict(p=dict(a=1), c="half", x0=1, a=1),
    "TELEPARALLEL": dict(p=dict(a=1), c="full", x0=0, a=1),
    "BEYOND-HORNDESKI": dict(p=dict(M=0.4, al=0.05, la=0.7), c="half", x0=None, a=None),
    "BRANE-BK": dict(p=dict(M=0.4, a=1), c="half", x0=1, a=1),
    "BRANE-BK-NULL": dict(p=dict(M=0.5), c="half", x0=1, a=1, null=True),
    "SELF-DUAL": dict(p=dict(M=0.5, k=0.7, l=0.3), c="full", x0=0, a=1),
    "SELF-DUAL-5D": dict(p=dict(a=1, k=0.7, l=0.3), c="full", x0=0, a=1, n=3),
    "BB-5D": dict(p=dict(a=1.25, b=1), c="full", x0=0, a=1.25, n=3),
    "BB-5D-NULL": dict(p=dict(a=1), c="full", x0=0, a=1, n=3, null=True),
    "TF-5D-NULL": dict(p=dict(a=1), c="half", x0=1, a=1, n=3, null=True),
    "BOUNCE-SV": dict(p=dict(M=0.4, a=1), c="full", x0=0, a=1),
    "BOUNCE-SV-NULL": dict(p=dict(a=1), c="full", x0=0, a=1, null=True),
    "FOIL": dict(p=dict(M=0.5, la=0.1), c="half", x0=1, a=1),
    "DEFECT": dict(p=dict(b=1), c="full", x0=0, a=1, shell=0),
    "CONF-SCALAR": dict(p=dict(m=6 - 4 * math.sqrt(2), b=-0.5), c="right", x0=(6 - 4 * math.sqrt(2)) * math.sqrt(0.5),
                        a=1, far=1e5),
    "EFF-QUANTUM": dict(p=dict(M=0.5, z=2.2), c="half", x0=2.2 ** (2 / 3) * (1 + 1e-13), a=2.2 ** (2 / 3)),
}
SPACE_ONLY = {"FLAMM", "GIDDINGS"}                                       # h and R only: no clock, or no time at all


def parse(s, p):
    e = sp.sympify(s, locals=dict(FUNCS, **{k: sp.Symbol(k) for k in p}))
    return e.subs({sp.Symbol(k): v for k, v in p.items()})


def rows():
    with open(TSV, newline="", encoding="utf-8") as fh:
        return {r["id"]: r for r in csv.DictReader(fh, delimiter="\t")}


def forms(row, spec):
    """f, h, R with the numbers put in (a list, since a free function G(x) is tried with each sample)."""
    out = []
    for g in spec.get("g", [None]):
        t = [parse(row[c].replace("G(x)", "(%s)" % g) if g is not None else row[c], spec["p"]) for c in "fhR"]
        out.append(t)
    return out


def throat_x(spec, fhR):
    if spec["x0"] is not None:
        return float(spec["x0"])
    h = sp.lambdify(x, fhR[1])
    lo, hi = spec.get("br", (0.2, 40.0))
    from scipy.optimize import brentq
    xs = [hi * (lo / hi) ** (i / 4000) for i in range(4001)]
    for u, v in zip(xs, xs[1:]):                                       # come in from far off: the first zero of h
        hv = h(v)
        if isinstance(hv, complex) or hv != hv or hv < 0:
            return brentq(lambda q: h(q), v, u) if hv == hv and not isinstance(hv, complex) else v
    raise ValueError("no throat found")


def measure(row, spec, sign=1, drop_shell=False):
    """least radius, flare-out, N from R_kk, N from the ends and the square, max and min of R'' sign, R1-free data."""
    n = spec.get("n", 2)
    res = []
    for fhR in forms(row, spec):
        f, h, R = fhR
        x0 = throat_x(spec, fhR)
        q = sp.together(h / f) if spec["c"] != "full" or not (f.has(sp.Abs)) else h / f
        if sp.simplify(f - h) == 0:
            q = sp.Integer(1)
        else:
            q = sp.simplify(q) if not q.has(sp.Abs) else q
        rd2 = q * sp.diff(R, x) ** 2                                                   # (R')^2
        rdd = q * sp.diff(R, x, 2) + sp.diff(q, x) / 2 * sp.diff(R, x)                 # R''
        rdd = rdd.replace(lambda e: isinstance(e, sp.DiracDelta), lambda e: sp.Integer(0))
        F = [sp.lambdify(x, sp.sympify(e), "math") for e in (R, sp.sqrt(q), rd2, rdd, sp.diff(R, x))]
        fR, fq, frd2, frdd, fdR = F
        shell = spec.get("shell")
        a = fR(x0 + (1e-12 if spec["c"] == "half" or shell is not None else 0))
        # sides: list of (sign, function s -> x), s from 0 (throat) to infinity or the cut
        end = spec.get("cut")
        if spec["c"] == "half":
            sides = [(1, lambda s: x0 + s * s, lambda s: 2 * s)] * 2
        elif spec["c"] == "right":                                                  # x > 0 is all: out, and in to 0
            sides = [(1, lambda s: x0 + s, lambda s: 1.0), (-1, lambda s: x0 / (1 + s), lambda s: x0 / (1 + s) ** 2)]
        else:
            sides = [(1, lambda s: x0 + s, lambda s: 1.0), (-1, lambda s: x0 - s, lambda s: 1.0)]
        I1 = I2 = ends = 0.0
        least = a
        rmin_dd = 1e9
        smax = math.sqrt(end - x0) if end else spec.get("far", math.inf)
        for sg, X, dX in sides:
            def g1(s, X=X, dX=dX):
                s = max(s, 1e-9)
                return frdd(X(s)) / fR(X(s)) * dX(s) / fq(X(s))

            def g2(s, X=X, dX=dX):
                s = max(s, 1e-9)
                return frd2(X(s)) / fR(X(s)) ** 2 * dX(s) / fq(X(s))
            for lo, hi in ((0, 1), (1, 20), (20, 2000), (2000, math.inf)):
                if lo >= smax:
                    break
                hi = min(hi, smax)
                if spec["c"] == "half" and lo >= 2000:
                    break
                I1 += quad(g1, lo, hi, limit=400)[0]
                I2 += quad(g2, lo, hi, limit=400)[0]
            for s in [10 ** (-4 + 0.05 * i) for i in range(140)]:
                if s < smax:
                    least = min(least, fR(X(s)))
                    rmin_dd = min(rmin_dd, frdd(X(s)) * fR(X(s)) ** 3)
            if end:
                ends += math.sqrt(frd2(X(smax))) / fR(X(smax))
        jump = 0.0
        if shell is not None:
            e = 1e-7
            jump = (math.sqrt(frd2(shell + e)) + math.sqrt(frd2(shell - e))) / a          # -1 to +1, times 1/a
            I1 += 0.0 if drop_shell else jump
        scale = AREA[n] * a ** n * n / (8 * math.pi) / a ** (n - 1)
        near = frdd(x0 + 1e-6) if spec["c"] != "half" else frdd(x0 + 1e-9)
        res.append(dict(a=a, least=least, flare=(jump if shell is not None else near), nA=-sign * scale * I1,
                        nB=-scale * (ends + I2), ddmin=rmin_dd, n=n))
    return res


def generic_curvature(n):
    """R_kk of -f dt^2 + dx^2/h + R^2 dOmega_n from the Christoffel symbols, against -n R''/R.  Zero if they agree."""
    t = sp.Symbol("t")
    f, h, R = [sp.Function(s, positive=True)(x) for s in ("f", "h", "R")]
    th = sp.symbols("th1:%d" % (n + 1), positive=True)
    X = [t, x] + list(th)
    g = [-f, 1 / h]
    fac = R ** 2
    for i in range(n):
        g.append(fac)
        fac = fac * sp.sin(th[i]) ** 2
    d = len(X)
    G = [[[0] * d for _ in range(d)] for _ in range(d)]
    for i in range(d):
        for j in range(d):
            for k in range(d):
                s = 0
                if i == k:
                    s += sp.diff(g[i], X[j])
                if i == j:
                    s += sp.diff(g[i], X[k])
                if j == k:
                    s -= sp.diff(g[j], X[i])
                G[i][j][k] = s / (2 * g[i])

    def ric(b, c):
        s = 0
        for i in range(d):
            s += sp.diff(G[i][b][c], X[i]) - sp.diff(G[i][b][i], X[c])
            for m in range(d):
                s += G[i][i][m] * G[m][b][c] - G[i][c][m] * G[m][b][i]
        return sp.simplify(s)
    rkk = ric(0, 0) / f ** 2 + ric(1, 1) * h / f + 0
    want = -n * (h / f * sp.diff(R, x, 2) + sp.diff(h / f, x) / 2 * sp.diff(R, x)) / R
    return sp.simplify(rkk - want)


def einstein(f, h, r, n=2):
    """8 pi rho, 8 pi p_r, 8 pi p_t for R = r (n = 2), and the Ricci scalar's trace -rho + p_r + n p_t."""
    rho = n * (n - 1) / sp.Integer(2) * (1 - h) / r ** 2 - n * sp.diff(h, r) / (2 * r)
    pr = -n * (n - 1) / sp.Integer(2) * (1 - h) / r ** 2 + n * h * sp.diff(f, r) / (2 * f * r)
    ph = sp.log(f) / 2
    # conservation gives the sideways pressure
    pt = pr + r / n * (sp.diff(pr, r) + (rho + pr) * sp.diff(ph, r))
    return [sp.simplify(e) for e in (rho, pr, pt)]


def links():
    """Each entry: (name, expressions that must vanish)."""
    r, M, a, Q, k, l, q, m, b, z = sp.symbols("r M a Q k l q m b z", positive=True)
    s = 1 - 2 * M / r
    bk = lambda r0: s * (1 - r0 / r) / (1 - 3 * M / (2 * r))
    out = [("BK at r0 = 3M/2 is Schwarzschild", [sp.simplify(bk(3 * M / 2) - s)])]
    # Ellis-Bronnikov with mass: put n = i c.  Then (atan(x/n) - pi/2)/n becomes log((x-c)/(x+c))/(2c); c = M.
    X, c, n2 = sp.symbols("X c n2", positive=True)
    lhs = sp.diff((sp.atan(X / c) - sp.pi / 2) / c, X)                  # 1/(X^2 + c^2); both logs' ends are 0 far off
    rhs = sp.diff(sp.log((X - c) / (X + c)) / (2 * c), X)               # 1/(X^2 - c^2): the same with c^2 -> -c^2
    f12 = sp.exp(2 * M * sp.log((X - M) / (X + M)) / (2 * M))
    out.append(("massive Ellis-Bronnikov with n^2 = -M^2 is Schwarzschild",
                [sp.simplify(lhs - 1 / (X ** 2 + n2).subs(n2, c ** 2)),
                 sp.simplify(rhs - 1 / (X ** 2 + n2).subs(n2, -c ** 2)),
                 sp.simplify(f12 - s.subs(r, X + M)), sp.simplify((X ** 2 - M ** 2) / f12 - (X + M) ** 2)]))
    f35 = (1 - 2 * Q ** 2 * a / ((Q ** 2 + a ** 2) * r)) ** 2
    h35 = (1 - Q ** 2 / (a * r)) * (1 - a / r)
    out.append(("the Dirac-Maxwell exact one at Q = a is the cold charged hole",
                [sp.simplify(f35.subs(Q, a) - (1 - a / r) ** 2), sp.simplify(h35.subs(Q, a) - (1 - a / r) ** 2)]))
    out.append(("self-dual at k = 0, l = 1 is Schwarzschild", [sp.simplify((l * sp.sqrt(s)).subs(l, 1) ** 2 - s)]))
    out.append(("black bounce at a = 0 is Schwarzschild",
                [sp.simplify((1 - 2 * M / sp.sqrt(r ** 2 + a ** 2)).subs(a, 0) - s)]))
    out.append(("Einstein-Rosen's charged one is the charged hole with M = 0 and Q^2 turned to -Q^2",
                [sp.simplify((X ** 2 / (X ** 2 + q ** 2)).subs(X, sp.sqrt(r ** 2 - q ** 2)) - (1 - q ** 2 / r ** 2))]))
    fc = (1 - b * m / r) ** 2 / (1 + m / r) ** 2
    out.append(("conformal scalar at b = 0 is the cold charged hole",
                [sp.simplify(fc.subs(b, 0) - (1 - m / (r + m)) ** 2)]))
    S = sp.Symbol("S", positive=True)                                   # sigma of 0706.1830, eqs. 8 to 10
    fw = (sp.sqrt(S) * r + a * sp.sqrt(S * r ** 2 - 1)) ** 2
    out.append(("vacuum Gauss-Bonnet: a -> infinity is the black hole of the same theory",
                [sp.simplify(sp.limit(fw / a ** 2, a, sp.oo) - (S * r ** 2 - 1))]))
    fq = 1 - r ** 2 / z ** 2 * sp.asin(2 * M * z ** 2 / r ** 3)
    out.append(("effective quantum one at z = 0 is Schwarzschild; least sphere = horizon at r = pi M",
                [sp.simplify(sp.series(sp.asin(q) / q, q, 0, 2).removeO() - 1),
                 sp.simplify(fq.subs(z, sp.pi ** sp.Rational(3, 2) / sp.sqrt(2) * M).subs(r, sp.pi * M))]))
    mu = 1 - 4 * M ** 2 * z ** 4 / r ** 6
    slope = 2 * M / r ** 2 * (3 - 2 * sp.asin(2 * M * z ** 2 / r ** 3) / (2 * M * z ** 2 / r ** 3) * sp.sqrt(mu))
    out.append(("effective quantum one: df/d(length) is 'slope', and where the two meet it still glows, at 3/(pi^2 M)",
                [sp.simplify(sp.diff(fq, r) * sp.sqrt(mu) - slope).subs({r: 3, M: 1, z: 2}).evalf(chop=True),
                 sp.simplify(slope.subs(z, sp.pi ** sp.Rational(3, 2) / sp.sqrt(2) * M).subs(r, sp.pi * M) / 2
                             - 3 / (sp.pi ** 2 * M))]))
    F = 1 - 2 * M / r
    rth = 2 * M / (l * (2 - l))
    out.append(("beyond Horndeski (al -> 0): throat where sqrt(f) = 1 - l; at l = 1 it is the horizon",
                [sp.simplify(F.subs(r, rth) - (1 - l) ** 2), sp.simplify(rth.subs(l, 1) - 2 * M)]))
    return out


def sources():
    r, M, a, Q, k, l, w, K = sp.symbols("r M a Q k l w K", positive=True)
    out = []
    f, h = (3 * r / (3 * r + a)) ** 2, 1 - 2 * a / (3 * r) - a ** 2 / (3 * r ** 2)
    rho, pr, pt = einstein(f, h, r)
    out.append(("Casimir wormhole has p_r = 3 rho", [sp.simplify(pr - 3 * rho)]))
    h = 1 - (a / r) ** (1 - 1 / w)                                                      # w written as -w, w > 1
    rho, pr, pt = einstein(sp.Integer(1), h, r)
    out.append(("phantom fluid has p_r = w rho", [sp.simplify(pr + w * rho)]))
    h = 1 - sp.sqrt(a ** 2 + K * (r ** 6 - a ** 6)) / r
    rho, pr, pt = einstein(sp.Integer(1), h, r)
    out.append(("Chaplygin gas has p_r rho = constant = -3K", [sp.simplify(pr * rho + 3 * K)]))
    s = 1 - 2 * M / r
    for nm, ff, hh in (("Bronnikov-Kim", s, s * (1 - a / r) / (1 - 3 * M / (2 * r))),
                       ("Dirac-Maxwell exact", (1 - 2 * Q ** 2 * a / ((Q ** 2 + a ** 2) * r)) ** 2,
                        (1 - Q ** 2 / (a * r)) * (1 - a / r)),
                       ("self-dual", (k + l * sp.sqrt(s)) ** 2, s)):
        rho, pr, pt = einstein(ff, hh, r)
        out.append((nm + " is trace-free", [sp.simplify(-rho + pr + 2 * pt)]))
    s5 = 1 - a ** 2 / r ** 2
    rho, pr, pt = einstein((k + l * sp.sqrt(s5)) ** 2, s5, r, 3)
    out.append(("the five-dimensional self-dual one has no density and no trace", [rho, sp.simplify(pr + 3 * pt)]))
    # 0706.1830: the constraint of the Gauss-Bonnet theory, eqs. 14 to 16, on g^2 = S r^2 + y, base scalar 6 y
    a0, a1, y = sp.symbols("a0 a1 y", nonzero=True)
    a2 = sp.Rational(9, 20) * a1 ** 2 / a0
    g2 = sp.Rational(10, 3) * a0 / a1 * r ** 2 + y
    A0 = 20 * a0 * r ** 4 - 3 * a1 * r * sp.diff(g2 * r ** 2, r) + a2 * r * sp.diff(g2 ** 2, r)
    B0 = 2 * r * (3 * a1 * r - a2 * sp.diff(g2, r))
    out.append(("the vacuum Gauss-Bonnet one obeys its constraint", [sp.simplify(A0), sp.simplify(B0)]))
    # 2608.15049, eqs. 9 and 10
    al, p0 = sp.symbols("al p0", positive=True)
    g = sp.Function("g")(r)
    gp = sp.solve(6 * al * (1 - g) * K + 3 * r / 2 * (r * K - 2 * (1 - g)) + p0, K)[0]
    fpf = (3 * r * (1 - g) - p0) / (sp.Rational(3, 2) * g * (4 * al * (1 - g) + r ** 2))
    out.append(("the string-cloud 'wormhole' has f = g: its throat is a black hole's horizon",
                [sp.simplify(fpf - gp / g)]))
    return out


def random_shapes(trials=300, both=True, seed=736):
    """total of R_kk (over n) along random rays; both = in converging and out spreading, else out converging."""
    rnd = random.Random(seed)
    worst, neg = -1e9, 0
    for _ in range(trials):
        cs = [(rnd.uniform(-1, 1), rnd.uniform(0.3, 3), rnd.uniform(-6, 6)) for _ in range(5)]

        def u(s):
            return sum(c * math.exp(-((s - q) / w) ** 2) for c, w, q in cs)

        def du(s):
            return sum(-2 * c * (s - q) / w ** 2 * math.exp(-((s - q) / w) ** 2) for c, w, q in cs)
        k = rnd.uniform(0.01, 0.3)
        L = 14.0 if both else 2.0

        def e(s):                                                                       # R'/R along the ray
            return du(s) + k * s if both else 0.02 * du(s) - k * (1 + s / L) / 2
        lo, hi = e(-L), e(L)
        if both and not (lo < 0 < hi):
            continue
        tot = -((hi - lo) + quad(lambda s: e(s) ** 2, -L, L, limit=300)[0])
        worst = max(worst, tot)
        neg += tot < 0
    return worst, neg


def run(mut=None, quiet=False):
    fails, lines = [], []

    def check(tag, ok, txt):
        lines.append("%-4s %-5s %s" % ("ok" if ok else "FAIL", tag, txt))
        if not ok:
            fails.append(tag)
    if mut in (None, "curv"):
        for n in (2, 3):
            d = generic_curvature(n)
            if mut == "curv":
                d = d + 1 / x
            check("E%d" % n, d == 0, "R_kk = -n R''/R from the curvature, n = %d" % n)
    T = rows()
    if mut == "tsv":
        T["ELLIS"] = dict(T["ELLIS"], R="1/sqrt(x**2 + a**2)")                           # a bulge and no throat
    if mut == "least":
        T["ER-1935"] = dict(T["ER-1935"], R="x**2 + M")
    filled = {i for i, r in T.items() if r["f"].strip()}
    check("T0", filled == set(P), "the rows with f, h, R are the ones measured (%d); odd ones: %s"
          % (len(P), sorted(filled ^ set(P))))
    data = {}
    for i, spec in P.items():
        if i not in filled:
            continue
        try:
            ms = measure(T[i], spec, sign=(-1 if mut == "sign" else 1), drop_shell=(mut == "shell"))
        except (ValueError, ZeroDivisionError, OverflowError) as e:
            check("T:" + i, False, "%s: %s" % (i, e))
            continue
        d = ms[0]
        data[i] = d
        ok = all(abs(m["nA"] - ms[0]["nA"]) < 2e-3 for m in ms)
        want_a = spec["a"] if spec["a"] is not None else d["a"]
        ok &= abs(d["a"] - want_a) < 1e-5 and d["least"] > d["a"] * (1 - 1e-6)
        ok &= d["flare"] > 0
        ok &= abs(d["nA"] - d["nB"]) < 4e-3 * max(1, abs(d["nB"])) and d["nA"] < 0 and d["nB"] < 0
        said = T[i][N_COL].split()[0].replace("\u2212", "-")
        ok &= abs(float(said) - d["nA"]) < 6e-3 * max(1, abs(d["nA"]))
        check("T:" + i, ok, "%-17s a = %.4f  R'' > 0 %s  N = %.4f (R_kk) %.4f (square); the table says %s"
              % (i, d["a"], d["flare"] > 0, d["nA"], d["nB"], said))
    w, neg = random_shapes(both=(mut != "claim"))
    check("S1", w < 0, "in converging, out spreading: every random ray met a negative total (nearest to 0: %.4f)" % w)
    w2, neg2 = random_shapes(both=False)
    check("S2", w2 > 0, "control: out converging, a total can be positive (highest %.3f)" % w2)
    top = {2: 2.0, 3: 1.5 * math.pi}
    for i, d in data.items():
        if d["ddmin"] >= -1e-6 and i not in ("SHELL-LAMBDA", "CHAPLYGIN", "SELF-DUAL", "SELF-DUAL-5D", "ELLIS-MASS",
                                             "CONF-SCALAR", "FOIL", "EDM-EXACT", "EDM-COLD"):
            if abs(d["nA"]) > top[d["n"]] * 1.004:
                check("B1:" + i, False, "%s costs more than a shell: %.4f" % (i, d["nA"]))
    check("B1", True, "no row whose light is only ever spread costs more than the shell's 2 (4D) or 3pi/2 (5D)")
    # B2: outside empty beyond R1, unit clock: |N| = a (2/R1 + square) >= 2 a/R1.  A shell at a has R1 = a: 2.
    sh = data.get("SHELL")
    check("B2", sh is not None and abs(abs(sh["nA"]) - 2) < 1e-6, "a shell at the throat meets the least price: 2 a/R1")
    rnd, least = random.Random(7), 9.0
    for _ in range(200):                                                                # R' rises from 0 to 1 over 0..T
        T1, p1, w1 = rnd.uniform(0.1, 30), rnd.uniform(0.3, 4), rnd.uniform(-0.9, 0.9)

        def rp(s):
            y = s / T1
            return y ** p1 * (1 + w1 * math.sin(math.pi * y))
        m, R1, sq = 400, 1.0, 0.0
        for j in range(m):
            v = rp((j + 0.5) * T1 / m)
            R1 += v * T1 / m
            sq += (v / (R1 - v * T1 / m / 2)) ** 2 * T1 / m
        least = min(least, (2 / R1 + 2 * sq) / (2 / R1))
    check("B2r", least > 1, "200 random insides, empty beyond R1: |N| over 2 a/R1 is never under 1 (least %.3f)" % least)
    E5 = 3 * math.pi / 8                                                                # E of a hole of radius 1, G5 = 1
    check("B3", abs(1.5 * math.pi / E5 - 4) < 1e-12 and "BB-5D-NULL" in data and
          abs(data["BB-5D-NULL"]["nA"] + math.pi * E5) < 1e-3 and abs(data["TF-5D-NULL"]["nA"] + 3.51 * E5) < 0.01,
          "in units of the README's E: shell -4, BB -pi, TF -3.51 (the record's figures come out)")
    for nm, es in links():
        if mut == "link" and nm.startswith("BK"):
            es = [es[0] + 1 / x]
        check("L", all(sp.simplify(e) == 0 for e in es), nm)
    for nm, es in sources():
        check("Q", all(sp.simplify(e) == 0 for e in es), nm)
    # K: the wormholes whose space (h and R) is a black hole's own, and whose clock alone differs; throat = horizon size
    M, k, l, la = sp.symbols("M k l la", positive=True)
    hole = 1 / (4 * (x ** 2 + 2 * M))
    same = [("SELF-DUAL", hole, x ** 2 + 2 * M), ("ER-NULL", hole, x ** 2 + 2 * M), ("FOIL", 1 - 2 * M / x, x),
            ("SELF-DUAL-5D", 1, sp.sqrt(x ** 2 + sp.Symbol("a") ** 2))]
    for i, hh, rr in same:
        sy = {q: sp.Symbol(q) for q in ("a", "k", "l", "la")}
        got = [sp.sympify(T[i][c], locals=dict(FUNCS, M=M, **sy)) for c in "hR"]
        check("K:" + i, sp.simplify(got[0] - hh) == 0 and sp.simplify(got[1] - rr) == 0,
              i + ": its h and R are the black hole's own")
    for i in SPACE_ONLY:
        r = T.get(i)
        ok = r is not None and not r["f"].strip()
        if ok:
            h = parse(r["h"], dict(a=1, M=0.5))
            ok = abs(h.subs(x, 1)) < 1e-12 and sp.diff(h, x).subs(x, 1) > 0
        check("T:" + i, bool(ok), "%s: space only, least radius 1, flares" % i)
    if not quiet:
        print("\n".join(lines))
        print("%d checks, %d failed" % (len(lines), len(fails)))
    return fails


def main():
    if "--mutants" in sys.argv or "--selftest" in sys.argv:
        bad = run(quiet="--mutants" in sys.argv)
        if bad:
            print("the plain run fails:", bad)
            return 1
        caught = 0
        muts = {"sign": "R_kk with its sign turned", "shell": "the shells' share left out",
                "tsv": "Ellis with a bulge for a throat", "least": "a wrong radius for Einstein and Rosen",
                "claim": "the ray claim without 'comes out spreading'", "link": "a false link to Schwarzschild"}
        for m, txt in muts.items():
            f = run(mut=m, quiet=True)
            print("mutant %-6s %-45s %s (%s)" % (m, txt, "caught" if f else "NOT CAUGHT", ", ".join(f[:3])))
            caught += bool(f)
        print("%d of %d mutants caught" % (caught, len(muts)))
        return 0 if caught == len(muts) else 1
    return 1 if run() else 0


if __name__ == "__main__":
    sys.exit(main())
