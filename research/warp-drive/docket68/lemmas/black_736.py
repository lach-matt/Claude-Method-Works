#!/usr/bin/env python3
"""The formulas of BLACK-736.tsv, checked (item 736, the catalogue of black holes).

COMPUTED here, from the f, h and R printed in the table (metric -f dt^2 + dx^2/h + R^2 dOmega, D = 2 + n dimensions):
  E   the field equation: Einstein's with a constant for the empty ones (symbolic, exact); Maxwell's, a scalar's or a
      zero trace where the row says so; the law's own polynomial for the Gauss-Bonnet kind. Rows made to order (the
      regular ones, most quantum ones) have no equation to check.
  H   the outer horizon is where the row says.
  K   the glow (surface gravity) is what the row says: the limit of sqrt(h/f) f'/2 at the horizon.
  W   the slice of one moment turns at a simple horizon: d2R/dl2 = h' R'/2 > 0 there. So the horizon sphere is a least
      sphere between two outsides: a bridge. At a double horizon it isn't at a finite distance. Where f = h and R = x
      the bridge bends by the glow itself: R = R_h + kappa l^2/2.
  I   what lies inside: S an end, I an inner horizon, B a bounce (R turns before any other horizon), E a double horizon,
      N no horizon to go through, G a glued edge, C all spheres alike, D no sphere.
  T   the least sphere is where the row says.
  N   null energy: the sign of G_ab k^a k^b, along x and along the sphere, outside and inside. Never past an inner
      horizon (ruling 484): there the check stops at it.
  F   the M in the formula is the mass seen from far away: R (1 - f)/2 goes to M.
  P   the dark patch in a picture depends on f as a function of R only (exact), so not on h and not on a throat.
  U   Taub-NUT is empty; and two of the laws give one and the same hole.
READ or recalled: every formula's origin, in the table's own columns. ASSUMED: G = c = 1 and the numbers in CASES.

Usage:  black_736.py             all checks
        black_736.py --selftest  all checks, then the mutants, which must all fail
        black_736.py --table     a line for each row: horizon, glow, inside, null energy
"""
import csv
import os
import sys

import mpmath as mp
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
mp.mp.dps = 40
NAMES = ("M Q L l m q a a1 a2 a3 b c c0 e g k r r0 rh rp rm s u w x0 xh z p A D").split()
SYM = {n: sp.Symbol(n, positive=True) for n in NAMES}
SYM["q"] = sp.Symbol("q", real=True)
X = sp.Symbol("x", positive=True)
F = {"sqrt": sp.sqrt, "exp": sp.exp, "log": sp.log, "atan": sp.atan, "pi": sp.pi, "Rational": sp.Rational,
     "lowergamma": sp.lowergamma, "hyper": sp.hyper}
R1 = sp.Rational


def parse(text, pos=True):
    d = dict(SYM)
    d.update(F)
    d["x"] = X
    return sp.sympify(text, locals=d)


# id: numbers, D, k (curvature of the sections), equation, Lambda, inside, lowest x, options
def case(num, D=4, k=1, eq=None, Lam=0, inside="S", lo=0, **kw):
    return dict(num=num, D=D, k=k, eq=eq, Lam=Lam, inside=inside, lo=lo, **kw)


W0 = 118 / (15 * sp.pi)
CASES = {
    "BH-T01": case({"M": 1}, eq="vac"),
    "BH-T02": case({"M": 1, "Q": R1(3, 5)}, eq="maxwell", inside="I"),
    "BH-T03": case({"M": 1}, eq="maxwell", inside="E"),
    "BH-T08": case({"M": 1, "L": R1(1, 100)}, eq="vac", Lam="L", root=(1.9, 2.5)),
    "BH-T09": case({"L": 1}, eq="vac", Lam="L", inside="C", lo=None),
    "BH-T10": case({"M": 1, "l": 5}, eq="vac", Lam="-3/l**2", root=(1.0, 3.0)),
    "BH-T11": case({"M": 1, "l": 5}, k=0, eq="vac", Lam="-3/l**2"),
    "BH-T12": case({"M": 1, "l": 5}, k=-1, eq="vac", Lam="-3/l**2", root=(4.0, 9.0)),
    "BH-T13": case({"M": 1, "Q": R1(3, 5), "L": R1(1, 100)}, eq="maxwell", Lam="L", inside="I", root=(1.5, 2.5)),
    "BH-T14": case({"M": 1, "l": 5}, D=3, k=0, eq="vac", Lam="-1/l**2"),
    "BH-T21": case({"rh": 1}, D=5, eq="vac"),
    "BH-T22": case({"rh": 1, "D": 7}, D=7, eq="tangherlini"),
    "BH-T23": case({"m": 1, "q": R1(3, 10)}, D=5, eq="maxwell", inside="I"),
    "BH-T24": case({"rh": 1}, D=5, eq="maxwell", inside="E"),
    "BH-T25": case({"m": 1, "l": 5}, D=5, eq="vac", Lam="-6/l**2"),
    "BH-T32": case({"r0": 1, "a1": R1(1, 2), "a2": 1, "a3": 2}, D=5, eq=None, inside="I"),
    "BH-T33": case({"M": 1, "q": R1(-3, 10)}, eq="maxwell"),
    "BH-T34": case({"M": 1, "r0": R1(9, 5)}, eq="trace0", inside="B", lo="r0"),
    "BH-T35": case({"M": 1, "g": R1(1, 2)}, eq="trace0", inside="N", lo="2*M/(2-g)"),
    "BH-T39": case({"m": 1, "l": 5, "b": 1}, D=3, k=0, root=(4.0, 7.0)),
    "BH-T41": case({"M": 1, "Q": 1}, eq="dilaton", lo="Q**2/M"),
    "BH-T42": case({"u": 1, "l": 5}, k=-1, eq="mtz"),
    "BH-T46": case({"M": 1, "Q": R1(3, 5)}, eq="maxwell", inside="I"),
    "BH-T47": case({"M": 1, "c": R1(1, 50), "w": R1(-2, 3)}, root=(1.9, 2.5)),
    "BH-T48": case({"M": 1, "e": R1(1, 10)}, eq="cone"),
    "BH-T49": case({"M": 1, "Q": R1(4, 5), "b": 2}, eq="borninfeld", inside="I", root=(1.3, 1.9)),
    "BH-T50": case({"M": 1, "Q": R1(3, 5), "a": R1(1, 10)}, root=(1.6, 1.95)),
    "BH-T51": case({"p": 3, "b": 1}, eq="phantom", inside="B", lo=-8, root=(1.0, 4.0)),
    "BH-T52": case({"M": 1, "g": R1(1, 2)}, inside="I", root=(1.3, 2.0)),
    "BH-T53": case({"M": 1, "L": R1(1, 2)}, inside="I", root=(1.3, 2.0)),
    "BH-T54": case({"M": 1, "s": R1(3, 5)}, inside="I", root=(1.3, 2.01)),
    "BH-T55": case({"M": 1, "Q": R1(1, 2)}, inside="I", root=(1.0, 2.0)),
    "BH-T56": case({"M": 1, "a": R1(3, 10)}, inside="I", root=(1.0, 2.0)),
    "BH-T57": case({"M": 1, "q": R1(1, 10)}, inside="I", root=(1.3, 2.01)),
    "BH-T58": case({"m": 1, "a": R1(1, 10)}, D=5, eq="tower", inside="I"),
    "BH-T59": case({"M": 1, "a": 1}, inside="B", lo=-12),
    "BH-T60": case({"M": 1}, inside="E", lo=-12),
    "BH-T61": case({"M": 1, "Q": R1(3, 5), "a": 1}, inside="B", lo=-12),
    "BH-T62": case({"rh": 1, "a": R1(1, 2)}, D=5, inside="B", lo=-12),
    "BH-T63": case({"M": 1, "r0": R1(1, 2)}, eq="abv", inside="B", lo="r0"),
    "BH-T64": case({"M": 1, "z": R1(1, 2)}, inside="B", lo="ROOT_h"),
    "BH-T65": case({"M": 1, "z": R1(1, 2)}, inside="I"),
    "BH-T66": case({"M": 1, "A": 1}, inside="I", lo="(A*M/2)**Rational(1,3)", root=(1.2, 2.0)),
    "BH-T68": case({"rp": 2, "rm": R1(1, 5), "A": R1(1, 100)}, inside="I"),
    "BH-T69": case({"M": 1, "k": R1(1, 2)}, inside="B", lo=-12),
    "BH-T70": case({"M": 1, "a": R1(1, 2)}, inside="G", lo="a"),
    "BH-T71": case({"M": 5, "w": W0, "g": R1(9, 2)}, inside="I", root=(6.0, 10.0)),
    "BH-T76": case({"u": 2, "k": 1}, D=2, eq="string2d", inside="D", lo=None),
    "BH-T77": case({"r": 1, "l": 1}, D=2, eq="jt", inside="D", lo=None),
    "BH-T78": case({"m": 1, "a": R1(1, 5)}, D=5, eq="gb5"),
    "BH-T80": case({"M": 1, "a": R1(1, 5)}, eq="gb4", inside="I"),
    "BH-T81": case({"M": 1, "w": R1(5, 2)}, eq="horava", inside="I"),
    "BH-T83": case({"b": 1, "g": R1(1, 100), "k": R1(1, 1000)}, eq="weyl", root=(1.5, 2.5)),
    "BH-T85": case({"M": 1, "e": R1(1, 10)}, inside="S"),
    "BH-T86": case({"x0": 1}, eq=None),
    "BH-L03": case({"e": R1(1, 100)}, eq="frozen", inside="N", nohor=True, lo=0),
    "BH-L09": case({"M": 1, "e": R1(1, 100)}, inside="N", nohor=True, lo="2*M"),
    "BH-L10": case({"M": 1, "a": 3}, eq="vac", inside="N", nohor=True, lo="a", shell=True),
    "BH-L11": case({"M": 1, "s": R1(1, 2)}, eq="scalar", inside="N", nohor=True, lo="2*M/s"),
}
FAR = {i: "M" for i in ("T01 T02 T03 T33 T34 T35 T41 T46 T49 T50 T52 T53 T54 T55 T56 T57 T59 T60 T61 T63 T64 T65 T66 T69"
                        " T70 T71 T80 T81 T85 L11").split()}      # rows whose M must be the mass seen from far away
FAR["T51"] = "p/3"
SHADOW = {  # rows whose f is 1-2M/R, so whose picture is Schwarzschild's (P)
    "BH-T01": "x", "BH-T34": "x", "BH-T59": "R", "BH-T60": "R", "BH-T63": "x", "BH-T64": "x", "BH-T85": "x"}


def einstein(f, h, R, D, k):
    """(G^t_t, G^x_x, G^s_s) for -f dt^2 + dx^2/h + R^2 dOmega_{n,k}, n = D-2 (exact)."""
    n = D - 2
    fx, hx, Rx = sp.diff(f, X), sp.diff(h, X), sp.diff(R, X)
    Rll = h * sp.diff(R, X, 2) + hx * Rx / 2
    Rl2 = h * Rx ** 2
    NR = h * fx * Rx / (2 * f)
    Nll = h * (sp.diff(f, X, 2) / (2 * f) - fx ** 2 / (4 * f ** 2)) + hx * fx / (4 * f)
    cur = (Rl2 - k) / R ** 2
    gt = n * Rll / R + R1(n * (n - 1), 2) * cur
    gx = n * NR / R + R1(n * (n - 1), 2) * cur
    gs = Nll + (n - 1) * (Rll / R + NR / R) + R1((n - 1) * (n - 2), 2) * cur
    return gt, gx, gs


def load(path=None):
    with open(path or os.path.join(os.path.dirname(HERE), "BLACK-736.tsv"), newline="") as fh:
        return {r["id"]: r for r in csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE)}


def zero(expr, num=None):
    """Exact zero by simplification; if that is slow to close, by 30 digits at three points."""
    e = sp.simplify(expr)
    if e == 0:
        return True
    subs = {SYM[n]: v for n, v in (num or {}).items()}
    return all(abs(sp.N(e.subs(subs).subs(X, p), 30)) < 1e-25 for p in (R1(37, 10), R1(51, 10), R1(83, 10)))


class Row:
    def __init__(self, r, c):
        self.r, self.c, self.id = r, c, r["id"]
        self.f, self.h = parse(r["f"]), parse(r["h"])
        self.R = parse(r["R"]) if r["R"] else None
        self.num = {SYM[n]: v for n, v in c["num"].items()}
        self.fn, self.hn = self.f.subs(self.num), self.h.subs(self.num)
        self.Rn = self.R.subs(self.num) if self.R is not None else None
        self.F = sp.lambdify(X, self.fn, "mpmath")
        self.H = sp.lambdify(X, self.hn, "mpmath")
        self.dF = sp.lambdify(X, sp.diff(self.fn, X), "mpmath")
        self.dH = sp.lambdify(X, sp.diff(self.hn, X), "mpmath")
        if self.Rn is not None:
            self.RR = sp.lambdify(X, self.Rn, "mpmath")
            self.dR = sp.lambdify(X, sp.diff(self.Rn, X), "mpmath")
        self.xh = None if c.get("nohor") else self.horizon()

    def horizon(self):
        text = [t.strip() for t in self.r["horizons"].split(";") if t.strip().startswith("x = ")][0][4:]
        if text.startswith("xh"):
            lo, hi = self.c["root"]
            return mp.findroot(self.F, (mp.mpf(lo), mp.mpf(hi)), solver="anderson")
        return mp.mpf(sp.N(parse(text).subs(self.num), 40))

    def low(self):
        lo = self.c["lo"]
        if lo == "ROOT_h":
            M, z = (mp.mpf(sp.N(self.num[SYM[s]], 40)) for s in "Mz")
            return mp.findroot(lambda y: y ** 3 - z ** 2 * (2 * M - y), M / 2)
        return mp.mpf(sp.N(parse(str(lo)).subs(self.num), 40)) if isinstance(lo, str) else lo

    # --- H, K, W ---
    def at_horizon(self):
        return abs(self.F(self.xh)) < mp.mpf(10) ** -28

    def glow(self):
        x, d = self.xh, mp.mpf(10) ** -12
        if self.c["inside"] == "E":
            return self.dF(x) / 2
        y = x + d
        return mp.sqrt(abs(self.H(y) / self.F(y))) * self.dF(y) / 2

    def glow_said(self):
        t = self.r["glow"].split(";")[0]
        s = dict(self.num)
        s[SYM["xh"]] = sp.Float(str(self.xh), 40) if self.xh is not None else 0
        return mp.mpf(sp.N(parse(t).subs(s), 40))

    def bridge(self):
        return self.dH(self.xh) * self.dR(self.xh) / 2

    # --- I ---
    def inside(self):
        c = self.c
        if c["inside"] in "CD":
            return c["inside"]
        lo = self.low()
        if self.xh is None or self.xh - lo < mp.mpf(10) ** -20:
            return "N"
        if abs(self.dF(self.xh)) < mp.mpf(10) ** -15:
            return "E"
        n, eps = 1500, mp.mpf(10) ** -9
        pts = [self.xh - (self.xh - lo) * (eps + (1 - 2 * eps) * mp.mpf(i) / n) for i in range(n + 1)]
        s0, dr0 = mp.sign(self.F(pts[0])), mp.sign(self.dR(pts[0]))
        for p in pts:
            if mp.sign(self.F(p)) != s0:
                self.stop = p                   # by ruling 484 nothing here looks past this place
                return "I"
            if mp.sign(self.dR(p)) != dr0:
                return "B"
        p = pts[-1]
        if self.RR(p) < 1e-3 * self.RR(self.xh):
            return "S"
        if abs(self.H(p)) < 1e-6 and abs(self.F(p)) > 1e-3:
            return "B"                      # h runs to zero with f and R finite: R turns there
        if abs(self.F(p)) < 1e-3:
            return "I"
        return "G"

    # --- N ---
    def nec(self):
        """zero, kept or broken: the signs of rho+p along x and along the sphere on both sides of the horizon."""
        if self.R is None:
            return None
        gt, gx, gs = einstein(self.fn, self.hn, self.Rn, self.c["D"], self.c["k"])
        A = sp.lambdify(X, gx - gt, "mpmath")
        B = sp.lambdify(X, gs - gt, "mpmath")
        base = self.xh if self.xh is not None else max(self.low(), mp.mpf(1))
        lo = self.low()
        if lo is None:
            return "zero" if max(abs(A(mp.mpf(1) / 3)), abs(B(mp.mpf(1) / 3))) < 1e-25 else "?"
        if self.c["inside"] == "I":
            self.inside()
            lo = getattr(self, "stop", lo) * mp.mpf("1.001")
        out = [base * t for t in (mp.mpf("1.01"), mp.mpf("1.2"), mp.mpf("1.7"), 3, 7)] if base > 0 else [0.5, 1, 2, 5, 9]
        ins = [lo + (base - lo) * t for t in (mp.mpf("0.02"), mp.mpf("0.2"), mp.mpf("0.5"), mp.mpf("0.8"),
                                              mp.mpf("0.98"))] if base > lo else []
        vals = []
        for p in out + ins:
            sg = 1 if self.F(p) > 0 else -1          # where f < 0 the roles of t and x are swapped
            rho_x = A(p) * sg
            if sg > 0:
                rho_s = B(p)
            else:                                    # energy is -G^x_x there
                rho_s = B(p) - A(p)
            vals += [rho_x, rho_s]
        tiny = mp.mpf(10) ** -20
        if all(abs(v) < tiny for v in vals):
            return "zero"
        return "broken" if any(v < -tiny for v in vals) else "kept"

    # --- E ---
    def equation(self):
        c, f, h, R, num = self.c, self.f, self.h, self.R, self.c["num"]
        eq = c["eq"]
        Lam = parse(str(c["Lam"]))
        if eq is None:
            return None
        if eq == "string2d":
            return zero(sp.diff(f, X, 2) + 2 * SYM["k"] * sp.diff(f, X), num)
        if eq == "jt":
            return zero(-sp.diff(f, X, 2) + 2 / SYM["l"] ** 2, num)
        if eq == "tangherlini":
            for D in range(4, 12):
                ff = f.subs(SYM["D"], D)
                if any(sp.simplify(g) != 0 for g in einstein(ff, ff, X, D, 1)):
                    return False
            return True
        psi = (1 - f) / X ** 2
        if eq in ("gb5", "gb4", "horava", "tower"):
            if eq == "gb5":
                e = psi + SYM["a"] * psi ** 2 - SYM["m"] / X ** 4
            elif eq == "gb4":
                e = psi + SYM["a"] * psi ** 2 - 2 * SYM["M"] / X ** 3
            elif eq == "horava":
                e = psi + psi ** 2 / (2 * SYM["w"]) - 2 * SYM["M"] / X ** 3
            else:
                e = psi / (1 - SYM["a"] * psi) - SYM["m"] / X ** 4
            return zero(e, num)
        if eq == "weyl":                         # Bach's equations for h = f, R = x: (x f)'''' = 0 and one constraint
            c0, c1, c2 = 1 - 3 * SYM["b"] * SYM["g"], -SYM["b"] * (2 - 3 * SYM["b"] * SYM["g"]), SYM["g"]
            return zero(sp.diff(X * f, X, 4), num) and zero(c0 ** 2 - 1 - 3 * c1 * c2, num)
        gt, gx, gs = einstein(f, h, R, c["D"], c["k"])
        if eq == "vac":
            return all(zero(g + Lam, num) for g in ((gt, gx, gs) if c["D"] > 2 else (gt,)))
        if eq == "maxwell":                      # T^t_t = T^x_x = -T^s_s, and it falls as 1/R^(2n)
            n = c["D"] - 2
            a, b, s = gt + Lam, gx + Lam, gs + Lam
            return zero(a - b, num) and zero(a + s, num) and zero(sp.diff(a * R ** (2 * n), X), num)
        if eq == "trace0":
            return zero(gt + gx + (c["D"] - 2) * gs, num)
        if eq == "borninfeld":                   # the energy of a stiffened electric field
            return zero(gt + 2 * SYM["b"] ** 2 * (sp.sqrt(1 + SYM["Q"] ** 2 / (SYM["b"] ** 2 * X ** 4)) - 1), num)
        if eq == "cone":
            return zero(gt - gx, num) and zero(gs, num) and zero(gt + SYM["e"] / X ** 2, num)
        if eq == "frozen":
            return zero(gt - gx, num) and zero(gs, num) and zero(gt + (1 - SYM["e"]) / X ** 2, num)
        if eq == "dilaton":                      # G^x_x - G^t_t = 2 h phi'^2, phi = -log(1-Q^2/(Mx))/2; magnetic field
            phi = -sp.log(1 - SYM["Q"] ** 2 / (SYM["M"] * X)) / 2
            fld = SYM["Q"] ** 2 * sp.exp(-2 * phi) / R ** 4          # e^(-2 phi) F^2/2 for F = Q sin(theta)
            kin = h * sp.diff(phi, X) ** 2
            return zero(gx - gt - 2 * kin, num) and zero(gt + kin + fld, num) and zero(gs + kin - fld, num)
        if eq == "mtz":                          # one scalar with a potential
            ph = sp.atanh(SYM["u"] / (X + SYM["u"]))
            return zero(gs - gt, num) and zero(gx - gt - 6 * h * sp.diff(ph, X) ** 2, num)
        if eq == "phantom":                      # the same with the sign of the scalar's motion turned
            ph = sp.sqrt(2) * sp.atan(X / SYM["b"])
            return zero(gs - gt, num) and zero(gx - gt + h * sp.diff(ph, X) ** 2, num)
        if eq == "scalar":
            return zero(gt - gs, num) and zero(gt + gx, num)
        if eq == "abv":                          # the source prints the scalar curvature 3 m r0/r^4 (trace G = -Ricci)
            return zero(-(gt + gx + 2 * gs) - 3 * SYM["M"] * SYM["r0"] / X ** 4, num)
        raise ValueError(eq)


# ----------------------------------------------------------------------------------------------------- the other checks
def taub_nut():
    """Ricci of the Taub-NUT metric at three points, 30 digits (built from the metric, not quoted)."""
    t, x, th, ph, M, N = sp.symbols("t x theta phi M N", real=True)
    f = (x ** 2 - 2 * M * x - N ** 2) / (x ** 2 + N ** 2)
    S = x ** 2 + N ** 2
    A = 2 * N * sp.cos(th)
    g = sp.Matrix([[-f, 0, 0, -f * A], [0, 1 / f, 0, 0], [0, 0, S, 0], [-f * A, 0, 0, S * sp.sin(th) ** 2 - f * A ** 2]])
    co = (t, x, th, ph)
    gi = sp.simplify(g.inv())
    Ga = [[[sp.simplify(sum(gi[i, m] * (sp.diff(g[m, j], co[k]) + sp.diff(g[m, k], co[j]) - sp.diff(g[j, k], co[m]))
                            for m in range(4)) / 2) for k in range(4)] for j in range(4)] for i in range(4)]
    big = 0
    vals = [{x: R1(37, 10), th: R1(9, 10)}, {x: R1(6, 5), th: R1(13, 10)}, {x: R1(-21, 10), th: R1(2, 5)}]
    for j in range(4):
        for k in range(j, 4):
            e = sum(sp.diff(Ga[i][j][k], co[i]) - sp.diff(Ga[i][j][i], co[k]) for i in range(4))
            e += sum(Ga[i][i][m] * Ga[m][j][k] - Ga[i][k][m] * Ga[m][j][i] for i in range(4) for m in range(4))
            for v in vals:
                big = max(big, abs(sp.N(e.subs({M: 1, N: R1(1, 2)}).subs(v), 30)))
    return big < 1e-25


def dark_patch(f_of_R):
    """R/sqrt(f) where x f' = 2 f, the outermost such place: the radius of the dark patch."""
    F0, G = sp.lambdify(X, f_of_R, "mpmath"), sp.lambdify(X, X * sp.diff(f_of_R, X) - 2 * f_of_R, "mpmath")
    a = mp.mpf(10)
    while G(a - mp.mpf("0.1")) < 0:
        a -= mp.mpf("0.1")
    b = a - mp.mpf("0.1")
    for _ in range(110):
        m = (a + b) / 2
        a, b = (m, b) if G(m) < 0 else (a, m)
    return a / mp.sqrt(F0(a))


def reach():
    """How far a picture of Sgr A* lets each formula go: least R/sqrt(f) must lie in the READ range (in units of M)."""
    out = []
    lab = {"Keck 4.5 to 5.5": (4.5, 5.5), "VLTI 4.3 to 5.3": (4.3, 5.3)}
    x = X
    fam = [("tidal or electric charge q/M^2", lambda q: 1 - 2 / x + sp.nsimplify(q) / x ** 2, -3.0, 1.0),
           ("Bardeen g/M", lambda g: 1 - 2 * x ** 2 / (x ** 2 + sp.nsimplify(g) ** 2) ** R1(3, 2), 0.0, 0.769),
           ("Hayward L/M", lambda L: 1 - 2 * x ** 2 / (x ** 3 + 2 * sp.nsimplify(L) ** 2), 0.0, 0.769),
           ("falling loop ball A/M^2", lambda A: 1 - 2 / x + sp.nsimplify(A) / x ** 4, 0.0, 1.6875)]
    for name, fun, lo, hi in fam:
        def b(v):
            return dark_patch(fun(round(v, 9)))
        ends = []
        for k, (bl, bh) in lab.items():
            got = []
            for target in (bh, bl):
                a, c = lo, hi
                ga, gc = b(a) - target, b(c) - target
                if ga * gc > 0:
                    got.append("the end of the family")
                    continue
                for _ in range(24):
                    m = (a + c) / 2
                    if (b(m) - target) * ga > 0:
                        a = m
                    else:
                        c = m
                got.append(f"{(a + c) / 2:.3f}")
            ends.append(f"{k}: {got[0]} to {got[1]}")
        out.append((name, f"patch at the ends {float(b(lo)):.3f}, {float(b(hi)):.3f}", *ends))
    return out


def run(rows, only=None, quiet=False):
    bad, count = [], {k: 0 for k in "EHKWIFTNPU"}

    def ok(kind, name, cond):
        count[kind] += 1
        if not cond:
            bad.append(f"{kind} {name}")

    with_f = [i for i, r in rows.items() if r["f"]]
    if only is None and sorted(with_f) != sorted(CASES):
        bad.append("rows with f and CASES differ: %s" % sorted(set(with_f) ^ set(CASES)))
    for i, c in CASES.items():
        if only and i not in only:
            continue
        r = Row(rows[i], c)
        e = r.equation()
        if e is not None:
            ok("E", i, e)
        if r.xh is not None:
            ok("H", i, r.at_horizon())
            k, s = r.glow(), r.glow_said()
            if c["inside"] == "C":              # Nariai: the horizon on the right, seen from the left
                k = -k
            ok("K", i, abs(k - s) < 1e-9 * max(1, abs(s)))
            if r.R is not None and c["inside"] not in "ECN":
                ok("W", i, r.bridge() > 0)
                if rows[i]["f"] == rows[i]["h"] and rows[i]["R"] == "x":
                    ok("W", i + " bridge = glow", abs(r.bridge() - k) < 1e-9)
        if i[3:] in FAR:
            y, said_m = mp.mpf(10) ** 9, mp.mpf(sp.N(parse(FAR[i[3:]]).subs(r.num), 40))
            ok("F", i, abs(r.RR(y) * (1 - r.F(y)) / 2 - said_m) < 1e-6)
        tag = rows[i]["note"].split("[inside: ")[1][0]
        ok("I", i, r.inside() == c["inside"] == tag)
        said = [t.split("]")[0] for t in rows[i]["note"].split("[NEC: ")[1:]]
        n = r.nec()
        if n is not None:
            ok("N", f"{i} ({n}, the row says {said})", said == [n])
        else:
            ok("N", i, not said)
        th = rows[i]["throat"]
        if "least R = " in th and " at x = " in th and "slice" not in th and not c.get("shell"):
            Rt = parse(th.split("least R = ")[1].split(" at x = ")[0]).subs(r.num)
            xt = parse(th.split(" at x = ")[1].split(",")[0].split(".")[0].split(";")[0]).subs(r.num)
            xt = mp.mpf(sp.N(xt, 40))
            y = xt + mp.mpf(10) ** -14 * (1 if r.id not in ("x",) else 0)
            turn = r.H(y) * r.dR(y) ** 2 if xt == r.low() else r.dR(xt) ** 2
            ok("T", i, abs(r.RR(y) - mp.mpf(sp.N(Rt, 40))) < 1e-9 and abs(turn) < 1e-10)
    if only is None:
        b0 = 3 * mp.sqrt(3)
        for i, how in SHADOW.items():
            f, R = parse(rows[i]["f"]), parse(rows[i]["R"])
            ok("P", i, zero(f - (1 - 2 * SYM["M"] / R), CASES[i]["num"]))
        M1 = 1 - 2 / X
        ok("P", "Schwarzschild 3 sqrt 3", abs(dark_patch(M1) - b0) < 1e-20)
        ok("P", "five dimensions, 2 rh", abs(dark_patch(1 - 1 / X ** 2) - 2) < 1e-20)
        ok("U", "Taub-NUT is empty", taub_nut())
        a, w = SYM["a"], SYM["w"]
        ok("U", "T80 is T81", zero((parse(rows["BH-T80"]["f"]).subs(a, 1 / (2 * w)) - parse(rows["BH-T81"]["f"])),
                                   {"M": 1, "w": R1(5, 2)}))
        ok("U", "T78 goes to T21", sp.limit(parse(rows["BH-T78"]["f"]).subs({SYM["m"]: 1, X: 3}), a, 0) == R1(8, 9))
        ok("U", "T34 at r0 = 2M, T59 at a = 2M and T62 at a = rh are cold",
           all(sp.simplify(e) == 0 for e in (
               parse(rows["BH-T34"]["glow"]).subs(SYM["r0"], 2 * SYM["M"]),
               parse(rows["BH-T59"]["glow"]).subs(SYM["a"], 2 * SYM["M"]),
               parse(rows["BH-T62"]["glow"]).subs(SYM["a"], SYM["rh"]))))
    if not quiet:
        print("  ".join(f"{k} {v}" for k, v in count.items() if v), "| failed:", len(bad))
        for b in bad:
            print("  FAIL", b)
    return bad


# ------------------------------------------------------------------------------------------------------------- mutants
def mutate(rows, i, col, old, new):
    out = {k: dict(v) for k, v in rows.items()}
    if old not in out[i][col]:
        raise SystemExit(f"mutant for {i}/{col}: '{old}' isn't in the row")
    out[i][col] = out[i][col].replace(old, new)
    return out


MUTANTS = [
    ("m1 Tangherlini with the four-dimensional fall-off", "BH-T21", "f", "rh**2/x**2", "rh/x", "E"),
    ("m2 the five-dimensional glow halved", "BH-T21", "glow", "1/rh", "1/(2*rh)", "K"),
    ("m3 Gauss-Bonnet horizon at m+a", "BH-T78", "horizons", "sqrt(m-a)", "sqrt(m+a)", "H"),
    ("m4 eq. 17 without its denominator", "BH-T34", "h", "/(1-3*M/(2*x))", "", "E"),
    ("m5 the black bounce called one with an inner horizon", "BH-T59", "note", "[inside: B]", "[inside: I]", "I"),
    ("m6 the bounce said to keep null energy", "BH-T63", "note", "[NEC: broken]", "[NEC: kept]", "N"),
    ("m7 the throat of the 5D bounce at rh", "BH-T62", "throat", "least R = a", "least R = rh", "T"),
    ("m8 de Sitter with the wrong constant", "BH-T08", "f", "L*x**2/3", "L*x**2/6", "E"),
    ("m9 the dilaton hole with a plain sphere", "BH-T41", "R", "sqrt(x*(x-Q**2/M))", "x", "E"),
    ("m10 the phantom hole's glow with the mass left out", "BH-T51", "glow", "(p-xh)", "(xh-p)", "K"),
    ("m11 a regular hole with a tenth less mass", "BH-T53", "f", "1-2*M*x**2", "1-19*M*x**2/10", "F"),
]


def main():
    rows = load()
    if "--table" in sys.argv:
        for i, c in CASES.items():
            r = Row(rows[i], c)
            print(i, "xh", mp.nstr(r.xh, 6) if r.xh is not None else "-", "glow",
                  mp.nstr(r.glow(), 6) if r.xh is not None else "-", "inside", r.inside(), "NEC", r.nec())
        for line in reach():
            print(" | ".join(line))
        return 0
    bad = run(rows)
    print(len(rows), "rows,", len(CASES), "with formulas")
    if "--selftest" in sys.argv:
        for name, i, col, old, new, kind in MUTANTS:
            try:
                b = run(mutate(rows, i, col, old, new), only=[i], quiet=True)
            except (ValueError, ZeroDivisionError) as err:
                b = [f"stopped: {err}"]
            caught = any(t.startswith(kind) for t in b)
            print("  caught" if caught else "  MISSED", name, "->", "; ".join(b)[:90])
            if not caught:
                bad.append(name)
    print("PASS" if not bad else "FAIL")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
