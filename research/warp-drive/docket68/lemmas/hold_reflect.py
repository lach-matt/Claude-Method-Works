#!/usr/bin/env python3
"""hold_reflect.py -- item 672.  M: "Yes, keep 671 and search for what holds the hole, but consider that 214 may still be
true under 671. We would likely need to identify the 214 reflection phenomenon as something different with the same
appearance".  What holds a small hole on our plane when gravity is shared, and what 214's reflection is.
Worked in the conversation (computed, numpy + scipy + sympy; READ where marked; deduced where marked); 2026-12-23.  An
agent in this session derived K1 to K4, K6 and K11 on its own and found the same (AGENT).  Units c = 1.

[Item 673 (near_zero.py), a correction: K7's supply takes our plane to have no thickness. A plane made by the heavy
field has r_c = -kappa^2 sigma <y^2>, negative, and pushes the hole off. The r_c > 0 of K1 to K5 asks for negative
energy in the plane's skin and leaves empty space unstable. The mathematics below stands; the holder is withdrawn for
our plane.]

  K0 (read) M's words 672 and 214.
  K1 (computed, exact) A plane that answers gravity holds a hole.  Let our plane have a little gravity of its own, a
     term r_c R/(2 kappa^2), r_c > 0.  Then a small hole moved off by y is pulled back, (16 pi/5) r_c y/(kappa^2 r_h).
     671's plane, with r_c = 0, does nothing.  With r_c < 0 it pushes the hole away.
  K2 (computed) How much, at least.  To hold against 671's pull, r_c >= 2.36 r_h^2/l for any small hole.
  K3 (computed, exact; AGENT) And at most.  Beside the hole the plane's sideways tension is sigma (1 - lam (r_h/r)^4),
     lam = r_c/(kappa^2 sigma r_h^2).  Past lam = 1, that is r_c > 4.5 r_h^2/l, it is a push, and a sheet that is
     pushed together buckles: short ripples round the hole grow within a clock.  So one plane holds holes over a range
     of 1.38 in width only, 2.6 in bits.  Smaller holes make it buckle; what follows then is not worked out.
  K4 (computed; READ) It is a well with a wall round it.  Far off, the same term pushes the hole away, as 1/d^3.  That is
     the published result: Kolanovic, hep-th/0203136, "once the particle is removed from the brane it is "
              "repelled to the
     bulk".  The pull inside a hole's own radius is not in his paper.
  K5 (computed, numerical) The whole solution, 671's two-bulk solver with the term added: between bulks of 2 : 1 a hole
     0.48 l wide is held for r_c from 0.8 l down to 0.37 l at least (N = 18).  At 671 none under about 1.1 l was.
     With r_c < 0 the hole leans further.
  K6 (computed, exact) What the strength means.  The pull off the plane, M c^2/(4 l), is G M^2/(pi r_h^2): ordinary
     gravity between the hole and a copy of itself.  And r_c has to be 3.0 to 5.7 G M/c^2, 1.5 to 2.9 times the README's
     ordinary Schwarzschild radius.  So whatever holds a hole must act on it about as strongly as its own ordinary
     gravity, and must grow with it.
  K7 (computed; READ; estimate) What supplies r_c.  The particles of our plane do.  Their quantum loops give a plane such
     a term, r_c = n l5/(12 pi) counted down to the bulk's smallest length l5 (651's formula and count, n = 1 for the
     known particles, 4 with three more neutrinos).  At the new top that is 3.6e-27 m times n, and it holds READMEs of
     1.0e27 to 2.6e27 bits.  A 70 kg body, 1.1e29 bits, needs n = 12 to 23; the example README needs 5e7 times less than
     one.  The size is an estimate, and its sign rests on 49 against 48.
  K8 (computed; READ; deduced) The one light cone.  Ripples of the whole plane beside the hole move at light's speed
     outward and slower sideways.  653's kind, alike on both sides, can gain on light by at most (r_c/r_h)^2/6, 1 part in
     1e20 for a body, 1e-10 of l5 in passing the hole.  Electron loops do the same to light near any mass, and the front
     still keeps c: Hollowood and Shore, 0707.2302, "the wavefront velocity ... is indeed c".  de Rham and Tolley,
     2007.01847: "Only if there is a time advance, calculable within the EFT, larger than the wavelength of the
     scattering state, can we infer genuine causality violation."  654's zero is exact, so this is M's to rule on.
  K9 (computed) The six copies.  r_c/l is 7e-21 for a body, so gravity passes as at 671.  A wave as short as the body's
     hole is returned by 6e-11.  Such a trace is all it takes.
  K10 (computed; READ) Our plane's thickness.  By itself it pushes the hole away, as a term of -1.45 t^2/l (Carter and
     Gregory, hep-th/9410095), 3e-8 of one count's.  And the hole must be wider than the plane is thick, r_h > 1.1 t
     (estimate), or the pull is smeared out.  At the heavy field's strength one t = 2.0e-20 m: 3e16 bits.
  K11 (computed; estimate) The other holder.  Light is kept to our plane, so a charge on the hole holds it too, if it is
     0.92 to 2.16 times the charge whose repulsion equals the hole's own gravity: 0.9e10 to 2.2e10 electron charges for a
     body.  But the hole sheds that in less than one clock.  A charge of a kind too weak to be shed is not ruled out.
  K12 (computed) A test.  With r_c no longer than l5, a 70 kg body can be held only if l is above 1.1 um.
  So 214 can stand beside 671.  What our plane returns is a trace of gravity, answered by the plane's own particles, each
  side its own.  Published work calls such a plane a "gravity conductor" (Kolanovic's title), and a conductor is what
  makes an ordinary mirror reflect.  It holds a small hole, but one strength holds one size.

What this does not show: that the loops' term has this size or this sign (K7); what a buckled plane does (K3); a
hole's motion in time; what holds READMEs of every size.
python3 hold_reflect.py [--selftest | --mutants]
"""
import json
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_leak as el  # noqa: E402
import ell_leaksource as ls  # noqa: E402
import pair_hole as ph  # noqa: E402

cp, DT = ph.cp, ph.DT
MUT, CACHE = {}, {}
HB, C, G, EV = 1.054571817e-34, 2.99792458e8, 6.67430e-11, 1.602176634e-19
TOP, L_P = ph.TOP, ph.L_P
README, BODY = 2.7426e15, 1.088e29                                # bits: the example (H3), a 70 kg body (671)
WORDS = {672: "Yes, keep 671 and search for what holds the hole, but consider that 214 may still be true under 671.",
         214: "They see their own reflections but are not mirror images of each other"}
PULL = math.pi / 24                                               # 671 H2, for bulks of l and 2l


def sheet():
    """the plane through the hole, x = sqrt(r^2 - 1): (h^ab + lam G^ab) K_ab = 0, lam = r_c/(kappa^2 sigma r_h^2)"""
    if "sheet" not in CACHE:
        x, a, b, c, lam, e = sp.symbols("x a b c lam e")
        t = sp.Function("t")(x)
        rad = sp.sqrt(1 + x ** 2)
        lapse, line, ring = x / rad, sp.sqrt(1 + rad ** 2 * t.diff(x) ** 2), rad * sp.sin(t)

        def d(y):
            return y.diff(x) / line
        n1, q1 = d(lapse), d(ring)
        n2, q2 = d(n1), d(q1)
        gt = 2 * q2 / ring + (q1 ** 2 - 1) / ring ** 2
        gr = 2 * n1 * q1 / (lapse * ring) + (q1 ** 2 - 1) / ring ** 2
        gs = n2 / lapse + q2 / ring + n1 * q1 / (lapse * ring)
        nx, nt = -rad * t.diff(x) / line, 1 / (rad * line)
        ex, et = 1 / line, t.diff(x) / line
        kt = nx * lapse.diff(x) / lapse
        ks = nx * rad.diff(x) / rad + nt * sp.cos(t) / sp.sin(t)
        kr = -((d(ex) - rad * rad.diff(x) * et ** 2) * nx
               + (d(et) + 2 * rad.diff(x) / rad * ex * et) * nt * rad ** 2)
        own = kt + kr + 2 * ks + lam * (gt * kt + gr * kr + 2 * gs * ks)
        light = kt + kr + 2 * ks + e / ring ** 4 * (kt + kr - 2 * ks)     # K11: a field kept to the plane
        side = 1 + lam * gs                                            # K3: the plane's sideways tension, in sigma
        CACHE["sheet"] = [sp.lambdify((x, a, b, c, s), y.subs(t.diff(x, 2), c).subs(t.diff(x), b).subs(t, a), "numpy",
                                      cse=True) for y, s in ((own, lam), (light, e), (side, lam))]
    return CACHE["sheet"]


def pull_back(deg, lam, kind=0, far=150.0, tension=False):
    """the plane meets the hole deg degrees from its axis: (how hard it pulls the hole back, its height far away)"""
    f, a0, h = sheet()[kind], math.radians(deg), 1e-3
    if MUT.get("sign") and kind == 0:
        lam = -lam

    def start(s):
        return f(h, a0 + s * h * h / 2, s * h, s, lam)
    xs = np.linspace(-6, 6, 241)
    v = [start(s) for s in xs]
    roots = [brentq(start, p, q) for p, q, y, z in zip(xs, xs[1:], v, v[1:]) if y * z < 0 and abs(y) + abs(z) < 1e3]
    if not roots:
        return 9.0 if tension else (-1.0, 1.0)                      # no smooth plane meets the hole here
    s = min(roots, key=abs)

    def acc(x, a, b):
        e0, e1 = f(x, a, b, 0.0, lam), f(x, a, b, 1.0, lam)
        return -e0 / (e1 - e0)
    sol = solve_ivp(lambda x, y: [y[1], acc(x, *y)], (h, far), [a0 + s * h * h / 2, s * h], rtol=1e-8, atol=1e-11,
                    dense_output=True)
    if tension:                                                         # the least of it along the sheet
        x = np.geomspace(h, 20, 200)
        return min(sheet()[2](q, a, b, acc(q, a, b), lam) for q, a, b in zip(x, *sol.sol(x)))
    x = np.geomspace(20, far, 60)
    y, r = sol.sol(x)[0], np.sqrt(1 + x ** 2)
    rho, z = r * np.sin(y), r * np.cos(y)
    k = np.linalg.lstsq(np.array([rho ** -i for i in range(4)]).T, z, rcond=None)[0]
    return -k[1], k[0]


def least():
    """K2: the least lam whose hardest pull back is 671's pull, and the angle there"""
    def top(lam):
        d = np.array([58.0, 62.0, 66.0, 70.0])
        c = [pull_back(x, lam)[0] for x in d]
        p = np.polyfit(d, c, 3)
        r = [x.real for x in np.roots(np.polyder(p)) if abs(x.imag) < 1e-9 and 55 < x.real < 73]
        best = max(r, key=lambda q: np.polyval(p, q)) if r else d[int(np.argmax(c))]
        return float(np.polyval(p, best)), float(best)
    if top(0.8)[0] < PULL:
        return None
    lam = brentq(lambda q: top(q)[0] - PULL, 0.4, 0.8, xtol=2e-4)
    return lam, top(lam)[1]


def ripple(lam, n, cells=500, far=40.0):
    """K3: the slowest square rate, in clocks^-2, of a ripple of n waves about the hole's middle slice"""
    x = np.linspace(0, 1, cells + 1) ** 2 * far
    m, dx = (x[1:] + x[:-1]) / 2, np.diff(x)
    q = np.sqrt(1 + m ** 2)
    lapse = m / q
    a = lapse * q ** 2 * (1 + lam / q ** 4) / dx
    v = lapse * q ** 2 * ((1 - lam / q ** 4) * n * (n + 1) / q ** 2 + 4 * lam / q ** 8) * dx
    w = q ** 2 / lapse * (1 + lam / q ** 4) * dx
    k, h = np.zeros((cells + 1, cells + 1)), np.zeros((cells + 1, cells + 1))
    d = np.array([[1, -1], [-1, 1]])
    for i in range(cells):
        k[i:i + 2, i:i + 2] += a[i] * d + v[i] / 4
        h[i:i + 2, i:i + 2] += w[i] / 4 + w[i] / 12 * d
    return eigh(k[:-1, :-1], h[:-1, :-1], eigvals_only=True, subset_by_index=[0, 0])[0]


def same_as_gravity():
    """K6: the pull and the two limits of r_c in G, M and r_h alone (G5 = 3 G l/2, r_h^2 = 8 G5 M/(3 pi))"""
    g, m, l, lam, e = sp.symbols("G M l lam e", positive=True)
    g5 = g * l if MUT.get("one_way") else sp.Rational(3, 2) * g * l
    rh2 = 8 * g5 * m / (3 * sp.pi)
    push = sp.Rational(9, 2) / l / (8 * sp.pi * g5)                 # the plane's whole push
    pull = sp.simplify(m / (4 * l) / (g * m ** 2 / rh2))
    return pull, sp.simplify(lam * sp.Rational(9, 2) / l * rh2 / (g * m)), sp.simplify(
        e * push * 32 * sp.pi ** 2 * rh2 ** 2 / (4 * sp.pi * g * m ** 2))


def near_far():
    """K1, K4: the stiffness and the push far away, exactly, from the energy (r_c/2k^2) Int K_ab K^ab"""
    r, d, y, w = sp.symbols("r d y w", positive=True)
    ab = 4 / r ** 8 * y ** 2                                         # K_ab = -y G_ab on the hole's middle slice
    near = sp.integrate(4 * sp.pi * r ** 2 * ab, (r, 1, sp.oo)) / 2      # in r_c/k^2, r_h = 1
    tt, ij = 1 / w ** 2, 1 / (2 * w ** 2)
    k_t, k_i = [sp.diff(h.subs(w, sp.sqrt(r ** 2 + d ** 2)), d) / 2 for h in (tt, ij)]
    # K = -K_tt + 3 K_ij; R4 = K^2 - K_ab K^ab, by Gauss in an empty bulk
    r4 = (-k_t + 3 * k_i) ** 2 - (k_t ** 2 + 3 * k_i ** 2)
    away = sp.integrate(sp.simplify(-4 * sp.pi * r ** 2 * r4), (r, 0, sp.oo)) / 2
    return sp.simplify(sp.diff(near, y) / y), sp.simplify(away * d ** 3)


def ricci_rows():
    """K5: G^a_a - G/3 of the plane's own metric, from the solver's fields"""
    if "rows" not in CACHE:
        names = cp.FUNCS
        j = DT.jetsyms(names)
        g, d = cp.fw_metric(j), DT.make_D(names, j)
        n, p, q = sp.sqrt(-g[0, 0]), sp.sqrt(g[1, 1]), sp.sqrt(g[3, 3])

        def f(e):
            return d(e, 1) / p
        n1, q1 = f(n), f(q)
        n2, q2 = f(n1), f(q1)
        gt = 2 * q2 / q + (q1 ** 2 - 1) / q ** 2
        gr = 2 * n1 * q1 / (n * q) + (q1 ** 2 - 1) / q ** 2
        gs = n2 / n + q2 / q + n1 * q1 / (n * q)
        tr = gt + gr + 2 * gs
        none = {sp.Symbol("P" + k): 0 for k in DT.JETS}
        rows = [e.subs(cp.th, sp.pi / 3).subs({cp.mu: 0, cp.lam: 0}).subs(none) for e in (
            gt - tr / 3, gr - tr / 3, gs - tr / 3)]
        args = [cp.X, cp.u, cp.bt] + [sp.Symbol(a + k) for a in names[:5] for k in DT.JETS]
        CACHE["rows"] = (args, [sp.lambdify(args, e, "numpy", cse=True) for e in rows])
    return CACHE["rows"]


class Own(ph.Pair):
    """671's two bulks, the plane with a gravity term r_c of its own (l1 = 1)"""
    def __init__(self, n, ratio, rc):
        super().__init__(n, ratio)
        self.rc = -rc if MUT.get("rows") else rc

    def residual(self, u, bt, jacobian=True):
        r, jac = super().residual(u, bt, jacobian)
        n, b, m = self.n, self.b, 5 * self.n
        jets = [self.s.D[j] @ u[q * n:(q + 1) * n] for q in range(5) for j in DT.JETS]
        a = [self.s.rg[b], self.s.xg[b], bt] + [x[b] for x in jets]
        for k, fk in zip((0, 1, 4), ricci_rows()[1]):
            row = m + k * n + b
            r[row] += self.rc * np.real(np.broadcast_to(fk(*a), b.shape))
            if jacobian:
                for i in range(30):
                    c = list(a)
                    c[3 + i] = a[3 + i] + 1e-30j
                    c = np.broadcast_to(np.imag(fk(*c)) / 1e-30, b.shape)
                    q, j = divmod(i, 6)
                    jac[row, q * n:(q + 1) * n] += self.rc * c[:, None] * self.s.D[DT.JETS[j]][b]
        return r, jac


def rows_known():
    """K5: the added rows on two known planes: Schwarzschild's (all nought) and Tangherlini's middle slice, +-1/r^4"""
    args, fs = ricci_rows()
    x = sp.Symbol("X", positive=True)
    f = 1 - x ** 2
    out = []
    for t, a in ((sp.Integer(1), sp.Integer(1)), ((1 - f ** 2) / x ** 2, x ** 2 / (1 - f ** 2))):
        at = {"T": t, "A": a, "B": sp.Integer(1), "F": sp.Integer(0), "S": sp.Integer(1)}
        v = [0.6, 1.0, 1.7]
        for s in args[3:]:
            name, jet = str(s)[0], str(s)[1:]
            k = 2 if jet == "_XX" else 1 if jet == "_X" else 0
            v.append(0.0 if "u" in jet else float(sp.diff(at[name], x, k).subs(x, 0.6)) if k or not jet else 0.0)
        out.append([float(g(*v)) for g in fs])
    return out, 0.64 ** 4 / 1.7 ** 2


def length(n, ell):
    """a README of n bits: (l5, r_h), 671's numbers"""
    l5 = (1.5 * L_P ** 2 * ell) ** (1 / 3)
    return l5, (4 * math.log(2) * n / (2 * math.pi ** 2)) ** (1 / 3) * l5


def supply(k):
    """K7 to K12: k = the least r_c l/r_h^2"""
    o = {}
    l5 = length(README, TOP)[0]
    for name, n in (("readme", README), ("body", BODY)):
        rh = length(n, TOP)[1]
        o[name] = (rh, k * rh ** 2 / TOP)
    o["l5"], o["unit"] = l5, l5 / (12 * math.pi)
    o["holds"] = [2 * math.pi ** 2 * (o["unit"] * TOP / x) ** 1.5 / (4 * math.log(2) * l5 ** 3) for x in (4.5, k)]
    o["n"] = [x * o[y][0] ** 2 / TOP / o["unit"] for y in ("readme", "body") for x in (k, 4.5)]

    def fits(ell):
        a, b = length(BODY, ell)
        return k * b ** 2 / ell / a - 1
    o["least_ell"] = brentq(fits, 1e-8, TOP)
    push = 3 * C ** 4 / (8 * math.pi * G * TOP ** 2)              # J/m^3, the plane's whole push at 671
    mass = (push * (HB * C) ** 3 / 2) ** 0.25                      # the heavy field at strength one: M^4 = sigma/2
    o["thick"] = HB * C / mass
    o["mass"] = mass / EV / 1e12
    o["carter"] = 9 * (math.pi ** 2 - 6) / 24                      # r_c = -this t^2/l, from -sigma C_I R
    rh = o["body"][0]                                             # K11: the matching charge
    m = 3 * math.pi * C ** 2 * rh ** 2 / (8 * 1.5 * G * TOP)
    o["match"] = math.sqrt(4 * math.pi * 8.8541878128e-12 * G) * m / EV
    o["sheds"] = (o["match"] / 137.036) ** 2 / (3 * math.pi ** 2) / o["match"]    # Schwinger, share lost in a clock
    o["clocks"] = 2 * math.pi * math.sqrt(15 * math.pi * rh ** 3 / (16 * 2 * o["body"][1])) / rh
    o["mass_kg"], o["ripple"] = m, (4.5 * rh / TOP) ** 2 / 6
    return o


def log_term():
    """K9: gravity's own share of the running at first order in q = r_c/2l: x^-5 in K2/K1"""
    x = sp.Symbol("x", positive=True)

    def series(v):
        t, s = sp.Integer(1), sp.Integer(1)
        for i in range(1, 7):
            t = t * (4 * v ** 2 - (2 * i - 1) ** 2) / (i * 8 * x)
            s += t
        return s
    z = sp.Symbol("z")
    s = sp.series((series(2) / series(1)).subs(x, 1 / z), z, 0, 6).removeO()
    return sp.Poly(s, z).coeff_monomial(z ** 5)


def smear():
    """K10 (estimate): the thickest plane, in r_h, whose spread-out pull still holds; near and far joined by one "
              "curve"""
    y = np.linspace(-40, 40, 160001)
    u = 0.4 * y ** 2 / (1 + np.abs(y / (0.4 / (3 * math.pi / 128)) ** (-0.2)) ** 5)

    def curve(t):
        def e(z):
            return np.trapezoid(u / (2 * t * np.cosh(np.clip((y - z) / t, -300, 300)) ** 2), y)
        h = 0.02 * t
        return e(h) - 2 * e(0) + e(-h)
    return brentq(curve, 0.3, 2.0)


def compute(live=True):
    o = {"words": all(w in " ".join(el._item(n).split()) for n, w in WORDS.items()), "exact": near_far(),
         "small": pull_back(89.0, 0.05), "none": pull_back(85.0, 0.0), "least": least(), "log": log_term(),
         "smear": smear(), "count": ls.count()}
    lam = o["least"][0] if o["least"] else 0.5238
    o["k"] = 4.5 * lam
    o["tension"] = [pull_back(d, m, tension=True) for d, m in ((64.9, lam), (81.7, 1.0), (82.6, 1.1))]
    o["ripples"] = {m: [ripple(m, n) for n in (0, 1, 2, 3, 5, 10, 20, 40)] for m in (0.99, 2.0)}
    o["rest"] = brentq(lambda d: pull_back(d, 1.0)[0] - PULL, 76, 88, xtol=0.05) if o["least"] else None
    o["size"] = supply(o["k"])
    pts = [pull_back(d, 1.0) for d in (o["rest"], 78, 74, 70, 66, 62, 58)] if o["least"] else []
    o["wall"] = 6 / math.pi * abs(np.trapezoid([p[0] - PULL for p in pts], [p[1] for p in pts])) if pts else 0
    d = json.load(open(os.path.join(HERE, "data", "hold_reflect.json"), encoding="utf-8"))
    o["rows"], o["known"] = d["rows"], rows_known()
    lean = [brentq(lambda x: pull_back(x, math.sin(math.radians(x)) ** 4, 1, 60.0)[0] - PULL, a, b, xtol=0.1)
            for a, b in ((37, 44), (78, 86))]                        # K11: where the least sideways tension is nought
    o["charge"] = [math.sin(math.radians(x)) ** 4 for x in lean]
    o["same"] = same_as_gravity()
    if live:
        p = Own(10, 2.0, 0.5)
        u, size = p.solve(np.array(d["start"]), 0.35, maxit=6)
        p.rc *= 1.02
        v, size2 = p.solve(u, 0.35, maxit=8)
        o["live"] = size, p.read(u, 0.35), size2, p.read(v, 0.35)
    return o


def checks(o):
    s, r = o["size"], []
    r.append(("K0", "read", "M's words 672 and 214", o["words"]))
    c, y = o["small"]
    r.append(("K1", "computed", "exactly (%s) r_c y/(k^2 r_h); solved at 1 degree, r_c small: %.4f for 0.8 lam = "
              "0.04; "
              "with no term %.4f" % (o["exact"][0], c / y, o["none"][0] / o["none"][1]),
              o["exact"][0] == 16 * sp.pi / 5 and 0.036 < c / y < 0.041 and abs(o["none"][0] / o["none"][1]) < 3e-3))
    r.append(("K2", "computed", "the least term: lam %.4f at %.1f degrees, r_c = %.3f r_h^2/l" % (
        *(o["least"] or (0, 0)), o["k"]),
              bool(o["least"]) and abs(o["k"] - 2.357) < 0.01 and abs(o["least"][1] - 64.9) < 0.5))
    a, b, c = o["tension"]
    calm, wild = o["ripples"][0.99], o["ripples"][2.0]
    r.append(("K3", "computed", "sideways tension at rest: %.3f, %.3f, %.3f sigma at lam = %.3f, 1, 1.1; ripples "
              "of up to "
              "40 waves all settle at lam 0.99 and grow at lam 2 (%.1f per clock squared)" % (
                  a, b, c, (o["least"] or [0])[0], -min(wild)),
              0.5 < a < 0.6 and abs(b) < 2e-3 and c < -0.09 and min(calm) > 0 and min(wild) < -10 and wild[0] > 0))
    r.append(("K4", "computed", "far off it pushes: (%s) r_c r_h^4/(k^2 d^3); at lam = 1 the wall "
              "is over "
              "%.2f (r_h/l) of the hole's energy" % (o["exact"][1], o["wall"]),
              o["exact"][1] == 3 * sp.pi ** 2 / 32 and 0.1 < o["wall"] < 0.2))
    (flat, tang), want = o["known"]
    r.append(("K5", "computed", "the added rows vanish on Schwarzschild's plane (%.0e) and are +-1/r^4 on "
              "Tangherlini's"
    %
              max(map(abs, flat)), max(map(abs, flat)) < 1e-12 and all(
                  abs(a / b - 1) < 1e-9 for a, b in zip(tang, (want, want, -want)))))
    two = sorted((x for x in o["rows"] if x["ratio"] == 2 and x["bt"] == 0.35), key=lambda x: (x["N"], -x["rc"]))
    two = [x for x in two if x["rc"] <= 0.8]
    first, last = two[[x["N"] for x in two].index(14)], min((x for x in two if x["N"] == 18), key=lambda x: x["rc"])
    same = [x["share"] for x in two if x["rc"] == 0.6]
    neg = [x["share"] for x in sorted((x for x in o["rows"] if x["ratio"] == 1.05), key=lambda x: -x["rc"])]
    r.append(("K5", "computed, numerical", "2 : 1, %.2f l wide, held from r_c = %.1f to %.2f l (N = 18, xi^2 "
              "%.4f); our "
              "side's part grows from %.3f to %.3f; three grids agree to %.4f; r_c < 0 leans further: %s" % (
                  last["R4"], first["rc"], last["rc"], last["xi2"], first["share"], last["share"],
                  max(same) - min(same), ", ".join("%.4f" % x for x in neg)),
              last["rc"] == 0.37 and last["xi2"] < 0.01 and max(same) - min(same) < 5e-4 and len(neg) == 4
              and 2 * 0.8 / 9 / first["R4"] ** 2 < 1 and all(a < b for a, b in zip(neg, neg[1:]))
              and all(a["share"] < b["share"] for n in (10, 14, 18) for a, b in zip(
                  [x for x in two if x["N"] == n], [x for x in two if x["N"] == n][1:]))))
    if "live" in o:
        a, b, c, d = o["live"]
        r.append(("K5", "computed", "solved now at N = 10: our side's part %.4f at r_c = 0.50 l, %.4f at 0.51 l "
                  "(residuals %.0e, %.0e)" % (b[2], d[2], a, c),
                  a < 1e-7 and c < 1e-7 and abs(b[2] - 0.5609) < 3e-4 and abs(d[2] - 0.5596) < 4e-4))
    pull, long, charge = o["same"]
    low, high = (float(long.subs(sp.Symbol("lam", positive=True), x)) for x in (o["k"] / 4.5, 1))
    r.append(("K6", "computed, exact", "the pull is %s G M^2/r_h^2; r_c from %.2f to %.2f G M/c^2; a charge "
              "squared of (%s) "
              "of the matching one's" % (pull, low, high, charge),
              pull == 1 / sp.pi and abs(low - 3.0) < 0.02 and abs(high - 18 / math.pi) < 1e-9))
    r.append(("K7", "computed; estimate", "l5 %.3g m; one count gives %.2g m; needed, at least, %.2g m for the "
              "example and "
              "%.2g m (%.2f l5) for a body; one count holds %.2g to %.2g bits; the example needs a count of "
              "%.1g, a body " "%.0f to %.0f" % (
                  s["l5"], s["unit"], s["readme"][1], s["body"][1], s["body"][1] / s["l5"], *s["holds"],
                                s["n"][1], *s["n"][2:]),
              o["count"] == 1 and abs(s["body"][1] / s["l5"] - 0.317) < 0.005 and 11.5 < s["n"][2] < 12.5
              and 22 < s["n"][3] < 24 and abs(s["holds"][1] / 2.63e27 - 1) < 0.02 and 0.9e27 < s["holds"][0] < 1.1e27))
    r.append(("K8", "computed", "653's ripple gains at most %.1g of light's speed beside a body's hole, %.0e l5 "
              "in passing" % (
        s["ripple"], math.pi * s["body"][0] * s["ripple"] / s["l5"]), s["ripple"] < 2e-20))
    q = s["body"][1] / (2 * TOP)
    r.append(("K9", "computed", "q = r_c/2l = %.1e; the running moves by %s q; returned at the hole's own length "
              "%.0e" % (q, o["log"], s["body"][1] / (2 * s["body"][0])),
              q < 1e-20 and abs(o["log"]) < 10 and 5e-11 < s["body"][1] / (2 * s["body"][0]) < 8e-11))
    thin = s["carter"] * s["thick"] ** 2 / TOP
    bits = README * (o["smear"] * s["thick"] / s["readme"][0]) ** 3
    r.append(("K10", "computed; estimate", "strength one: %.1f TeV, t = %.2g m; its own push away %.1e m, %.0e of one "
              "count's pull; the hole must have r_h > %.2f t, so %.1g bits" % (
                  s["mass"], s["thick"], thin, thin / s["unit"], o["smear"], bits),
              abs(s["carter"] - 1.451) < 0.002 and thin < 1e-6 * s["unit"] and 0.9 < o["smear"] < 1.2
              and s["readme"][0] < s["thick"] and 1e16 < bits < 1e17))
    e = sp.Symbol("e", positive=True)
    lo, hi = (math.sqrt(float(charge.subs(e, x))) for x in o["charge"])
    r.append(("K11", "computed; estimate", "a charge holds from e = %.3f to %.3f, %.2f to %.2f of the matching charge: "
              "%.2g to %.2g electron charges for a body, and it sheds %.0e times that in a clock" % (
                  *o["charge"], lo, hi, lo * s["match"], hi * s["match"], s["sheds"]),
              abs(lo - 0.916) < 0.01 and abs(hi - 2.161) < 0.01 and s["sheds"] > 1))
    r.append(("K12", "computed", "a 70 kg body with r_c no longer than l5 asks for l above %.2f um; it bobs once "
              "in %.1g "
              "clocks" % (s["least_ell"] * 1e6, s["clocks"]), abs(s["least_ell"] * 1e6 - 1.09) < 0.02))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """each spoils one thing a check above stands on, and is tried on that check's own number"""
    d = json.load(open(os.path.join(HERE, "data", "hold_reflect.json"), encoding="utf-8"))
    tries = (("sign", "K2", lambda: least() is None),
             ("rows", "K5", lambda: np.abs(
                 Own(10, 2.0, 0.5).residual(np.array(d["start"]), 0.35, False)[0]).max() > 1e-3),
             ("one_way", "K6", lambda: same_as_gravity()[0] != 1 / sp.pi))
    caught = 0
    for name, tag, test in tries:
        sound = test()
        MUT[name] = True
        spoiled = test()
        MUT.clear()
        caught += spoiled and not sound
        print("  mutant %-8s %s" % (name, "caught by " + tag if spoiled and not sound else "MISSED"))
    print("%d/3 caught" % caught)
    return caught == 3


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
