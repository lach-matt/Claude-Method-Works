#!/usr/bin/env python3
"""pair_hole.py -- item 671.  M: "Yes, 276 is about the README's passage only, recheck the rows."  With one gravity
shared by our bulk (radius l) and position 2's (radius 2 l, B6), our plane has no mirror.  Does a hole stay on it?
Worked in the conversation (computed, numpy + scipy + sympy; READ where marked; deduced where marked); 2026-12-23.
Three agents in this session found the smallest hole's fall, each by its own route (AGENT).  Units c = 1.

  H0 (read) M's words 671.
  H1 (computed, exact) The pull.  A hole on our plane is pulled into each bulk by that bulk's own bend, 1/l and 1/(2
     l). With a mirror the two cancel.  Here half their difference is left, c^2/(4 l), toward our own bulk.
  H2 (computed) The smallest holes, r_h << l.  Our plane passes through Tangherlini's hole with no mean bend, and its
     far part must carry the pull: a slope c = (pi/8)(1/l - 1/2l)/(1/l + 1/2l) r_h^2 = (pi/24) r_h^2, whatever l is.
     Moved a little off centre, the plane does not pull the hole back at all in first order, and in third order it
     pushes it on. So the one place where the forces balance is one the hole leaves: 95% of it on position 2's side,
     the plane cutting it 53 degrees off its equator, where the hole reads 0.60 r_h wide on our plane.
  H3 (estimate) How soon.  A hole that starts centred falls its own radius in sqrt(8 l/r_h) clocks of r_h/c: 7.1e7 at
     the example README and the new top, against 8.63e14 for the write; for a 70 kg body 3.8e5 against 3.4e28.
  H4 (computed) The solver.  corridor_p2's (Figueras and Wiseman's chart), on two bulks at once: one metric on the
     plane, the two bends weighted 1 and l1/l2 adding to the plane's push, and one gauge across it.  With like sides
     it gives their hole back, 1.13 l wide at bt = 1.
  H5 (computed, numerical) The larger holes, 2 : 1, from 20 l wide down to 1.22 l at N = 16 and 20, all solved here.
     They are one family, and the first law holds along it to 1 part in 1,000.  At 10 l the area's departure from a
     flat-space hole's is 3.0 times the mirrored plane's (gmid), as (l1^3 + l2^3)/(l1 + l2) = 3 l^2 asks.
  H6 (computed, numerical; deduced) They are held.  Between bulks almost alike a hole 0.48 l wide leans toward the one
     that pulls harder, and stops: our side holds 0.504 of it at 1 : 1.02, 0.545 at 1 : 1.2.  A hole that leans the
     way it is pulled is one that is held.  No static mode appears along either family, so the 2 : 1 holes are held
     too.  [Item 698: that was read off the families having no turn.  For like sides it is computed, odd_motion.py.]
  H7 (computed, numerical; extrapolated) The least hole that stays.  The more unlike the bulks, the more it gives, and
     then it gives way: near 1 : 1.3 for a hole 0.48 l wide, 1 : 1.5 for 0.64 l, and 1 : 2 for about 1.1 l.  At 1.22 l
     the README is 6.8e59 bits and the energy 4e38 J at the new top, 3.6e51 bits and 3e34 J at the floor.  A 70 kg
     body is 1.1e29 bits.
  H8 (READ) The published answer is the same.  Flachi, Pujolas, Sasaki and Tanaka, hep-th/0604139: "the force between
     a black hole and a co-dimension one brane is repulsive"; "warped models have additional Z2-symmetry [4], which
     makes the brane behave as if the tension were infinite, resulting in the impossibility for mini black holes to
     leave the brane. This is, however, not the case in models when the Z2-symmetry is relaxed".  Their hep-th/0601174
     has walls up to as thick as the hole is wide, and the hole still leaves.
  So 660's "The hole stays put" holds for a plane with a mirror.  It read that the plane passes through a hole
  (Emparan, Gregory and Santos), which it does; it did not ask whether the hole stays.

What this does not show: the fall itself in time, beyond H3's estimate; anything that could hold a small hole.
python3 pair_hole.py [--selftest | --mutants]     (the live solve in H4 takes most of a minute)

"""
import json
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import corridor_p2 as cp  # noqa: E402
import ell_leak as el  # noqa: E402

DT, MUT, CACHE = cp.DT, {}, {}
WORDS = ("Yes, 276 is about the README's passage only, recheck the rows.",)
L_P = math.sqrt(1.054571817e-34 * 6.67430e-11 / 2.99792458e8 ** 3)
TOP, FLOOR, C4G = 6.124e-6, 0.4447e-9, 2.99792458e8 ** 4 / 6.67430e-11
RH = 9.741e-21                                               # the example README's hole at the new top (ell_shared S3)


def edge_rows():
    """what the plane needs from one side: the bend of each direction less 1, the shift, and the gauge vector"""
    if "edge" not in CACHE:
        names = cp.FUNCS
        j = DT.jetsyms(names)
        g, gb = cp.fw_metric(j), cp.fw_metric(j, ref=True)
        _, xi, j = DT.operator(g, gb, names, cp.COMPS, Lam=4)
        d = DT.make_D(names, j)
        shift = g[1, 2]
        up, lapse = shift / g[1, 1], sp.sqrt(g[2, 2] - shift ** 2 / g[1, 1])
        k0, k3 = ((d(g[i, i], 2) - up * d(g[i, i], 1)) / (2 * lapse) for i in (0, 3))
        k1 = (d(g[1, 1], 2) - 2 * (d(shift, 1) - d(g[1, 1], 1) / (2 * g[1, 1]) * shift)) / (2 * lapse)
        rows = [k0 / g[0, 0] - 1, k1 / g[1, 1] - 1, xi[2] * sp.sqrt(g[2, 2]), j["F"] / sp.sqrt(j["B"]),
                k3 / g[3, 3] - 1, xi[1] * sp.sqrt(g[1, 1])]
        none = {sp.Symbol("P" + q): 0 for q in DT.JETS}
        rows = [e.subs(cp.th, sp.pi / 3).subs({cp.mu: 0, cp.lam: 0}).subs(none) for e in rows]
        args = [cp.X, cp.u, cp.bt] + [sp.Symbol(a + q) for a in names[:5] for q in DT.JETS]
        CACHE["edge"] = [sp.lambdify(args, e, "numpy", cse=True) for e in rows]
    return CACHE["edge"]


class Pair:
    """a hole on the plane between a bulk of radius 1 and one of radius ratio, each in its own units"""
    def __init__(self, n, ratio):
        self.s, self.ratio, self.f = cp.Solver(n), ratio, edge_rows()
        self.n, self.b = self.s.n, np.where(self.s.mask["brane"])[0]
        self.s.mask = dict(self.s.mask, brane=np.zeros(self.n, bool))

    def edge(self, v, bt, jacobian=True):
        n, b = self.n, self.b
        jets = [self.s.D[j] @ v[m * n:(m + 1) * n] for m in range(5) for j in DT.JETS]
        a, r, q = [self.s.rg[b], self.s.xg[b], bt] + [x[b] for x in jets], [], []
        for fk in self.f:
            r.append(np.real(np.broadcast_to(fk(*a), b.shape)))
            if not jacobian:
                q.append(0)
                continue
            jac = np.zeros((len(b), 5 * n))
            for k in range(30):
                c = list(a)
                c[3 + k] = a[3 + k] + 1e-30j
                c = np.broadcast_to(np.imag(fk(*c)) / 1e-30, b.shape)
                m, j = divmod(k, 6)
                jac[:, m * n:(m + 1) * n] += c[:, None] * self.s.D[DT.JETS[j]][b]
            q.append(jac)
        return r, q

    def residual(self, u, bt, jacobian=True):
        n, m, ell = self.n, 5 * self.n, self.ratio
        r, jac, e = np.zeros(2 * m), np.zeros((2 * m, 2 * m)) if jacobian else None, []
        for i, b in ((0, bt), (1, bt / ell)):
            v = u[i * m:(i + 1) * m]
            ri, ji = self.s.residual(np.concatenate([v, np.zeros(n)]), dict(bt=b, mu=0.0, lam=0.0), jacobian)
            c = np.where(self.s.mask["c_hb"])[0]
            ri[3 * n + c] = self.s.D["_X"][c] @ v[3 * n:4 * n]
            r[i * m:(i + 1) * m] = ri[:m]
            if jacobian:
                ji[3 * n + c] = 0
                ji[3 * n + c, 3 * n:4 * n] = self.s.D["_X"][c]
                jac[i * m:(i + 1) * m, i * m:(i + 1) * m] = ji[:m, :m]
            e.append(self.edge(v, b, jacobian))
        (r1, q1), (r2, q2) = e
        w = 1 if MUT.get("unweighted") else 1 / ell

        def put(row, val, a, b):
            r[row] = val
            if jacobian:
                jac[row, :m], jac[row, m:] = a, b
        for k in (0, 1, 4):                                         # one metric; the bends add to the plane's push
            i, j = k * n + self.b, m + k * n + self.b
            put(j, r1[k] + w * r2[k], q1[k], w * q2[k])
            r[i] = u[i] - u[j]
            if jacobian:
                jac[i] = 0
                jac[i, i], jac[i, j] = 1, -1
        put(2 * n + self.b, r1[2], q1[2], 0)
        put(m + 2 * n + self.b, r2[2], 0, q2[2])
        put(3 * n + self.b, r1[3] + r2[3], q1[3], q2[3])            # one gauge across the plane
        put(m + 3 * n + self.b, r1[5] - r2[5] / ell, q1[5], -q2[5] / ell)
        return r, jac

    def solve(self, u, bt, tol=1e-8, maxit=30):
        for _ in range(maxit):
            r, jac = self.residual(u, bt)
            size = np.abs(r).max()
            if size < tol:
                break
            sc = np.abs(jac).max(axis=1)
            d, a = np.linalg.solve(jac / sc[:, None], -r / sc), 1.0
            for _ in range(10):
                if np.abs(self.residual(u + a * d, bt, False)[0]).max() < (1 - 1e-4 * a) * size or a < 2e-3:
                    break
                a /= 2
            u = u + a * d
        return u, size

    def guess(self):
        return np.concatenate([np.full(self.n, v, float) for v in (1, 1, 1, 0, 1)] * 2)

    def read(self, u, bt):
        m = 5 * self.n
        d = [self.s.diag(np.concatenate([u[i * m:(i + 1) * m], np.zeros(self.n)]), dict(bt=b, mu=0.0, lam=0.0))
             for i, b in ((0, bt), (1, bt / self.ratio))]
        area = [d[0]["AH"] / 2, self.ratio ** 3 * d[1]["AH"] / 2]
        return d[0]["R4"], sum(area), area[0] / sum(area)


def slope(deg):
    """H2: the static plane of no mean bend that meets Tangherlini's hole (r_h = 1) deg degrees from its axis: its far
    part's coefficient of 1/rho.  Positive means that it slopes down away from the hole, and pushes the hole back"""
    if "acc" not in CACHE:
        r, a, b, c = sp.symbols("r a b c")
        t = sp.Function("t")(r)
        f = 1 - 1 / r ** 2
        lag = sp.sqrt(f) * sp.sqrt(1 / f + r ** 2 * t.diff(r) ** 2) * r ** 2 * sp.sin(t) ** 2
        e = sp.diff(lag, t) - sp.diff(sp.diff(lag, t.diff(r)), r)
        e = e.subs(t.diff(r, 2), c).subs(t.diff(r), b).subs(t, a)
        CACHE["acc"] = sp.lambdify((r, a, b), sp.simplify(sp.solve(e, c)[0]))
    acc, a0, h = CACHE["acc"], math.radians(deg), 1e-5

    def smooth(s):
        return h * acc(1 + h, a0 + s * h, s)
    xs = np.linspace(-4, 4, 161)
    v = [smooth(x) for x in xs]
    s = next(brentq(smooth, p, q) for p, q, x, y in zip(xs, xs[1:], v, v[1:]) if x * y < 0)
    sol = solve_ivp(lambda x, y: [y[1], acc(x, *y)], (1 + h, 200), [a0 + s * h, s], rtol=1e-8, atol=1e-11,
                    dense_output=True)
    x = np.geomspace(20, 200, 40)
    y = sol.sol(x)[0]
    rho = x * np.sin(y)
    return np.linalg.lstsq(np.array([rho ** -k for k in range(4)]).T, x * np.cos(y), rcond=None)[0][1]


def family():
    rows = json.load(open(os.path.join(HERE, "data", "pair_hole.json"), encoding="utf-8"))
    out = {n: sorted((r for r in rows if r["N"] == n and r["ratio"] == 2), key=lambda r: r["bt"]) for n in (16, 20)}
    best = {}
    for x in sorted((x for x in rows if x["ratio"] == 2), key=lambda x: x["N"]):
        best[x["bt"]] = x                                           # each hole at its finest grid
    out["all"] = [best[b] for b in sorted(best) if b >= 1]
    out["lean"] = {b: [(r["ratio"], r["share"], r["xi2"]) for r in rows if r["bt"] == b and r["ratio"] < 2]
                   for b in (0.35, 0.5)}
    return out


def thermo(rows):
    """H5, H6: dE = T dS along the family (G5 = 1, l = 1), from the large end's E = 3 R4/4 back down"""
    b, s = np.array([r["bt"] for r in rows]), np.array([r["AH"] for r in rows]) / 4
    x = np.linspace(math.log(b[0]), math.log(b[-1]), 20001)
    sx = PchipInterpolator(np.log(b), s)(x)
    t = 1 / (4 * math.pi * np.exp(x))
    e = np.concatenate([[0], np.cumsum(0.5 * (t[1:] + t[:-1]) * np.diff(sx))])
    return lambda q: float(np.interp(math.log(q), x, e)) - e[-1] + 0.75 * rows[-1]["R4"]


def compute(live=True):
    text = " ".join(el._item(671).split())
    pull = math.pi / 8 * (1 - 0.5) / (1 + 0.5) * (2 if MUT.get("double") else 1)
    held = slope(25) > pull > slope(60)                             # beyond the plane's largest slope no balance exists
    deg = brentq(lambda d: slope(d) - pull, 25, 60, xtol=1e-3) if held else 90.0
    a = math.radians(deg)
    fam = family()
    big = fam[16]
    e = thermo(fam["all"])
    last = next(x for x in fam[20] if x["bt"] == 1.0)               # the smallest well solved: xi^2 0.016, then 0.34
    e_last = e(last["bt"])
    n = last["AH"] / (4 * 1.5 * math.log(2))
    o = {"words": all(w in text for w in WORDS), "pull": pull, "near": slope(85), "deg": deg, "wide": math.sin(a),
         "part": 1 - (a - math.sin(2 * a) / 2) / math.pi, "fam": fam, "last": last,
         "first": (e(20.0) - e(6.5), 0.75 * (big[-1]["R4"] - next(r["R4"] for r in big if r["bt"] == 6.5))),
         "ends": (e_last, e_last / (0.75 * last["R4"])),
         "least": [(n * (x / L_P) ** 2, e_last * C4G * x / 1.5) for x in (TOP, FLOOR)]}
    if live:
        p = Pair(10, 1.0)
        u, size = p.solve(p.guess(), 1.0)
        one = p.read(u, 1.0)
        p.ratio = 1.2
        v, size2 = p.solve(u, 1.0, maxit=12)
        o["live"] = (size, one, size2, p.read(v, 1.0))
    return o


def checks(o):
    r = [("H0", "read", "M's words 671", o["words"]),
         ("H2", "computed", "the pull asks for a slope of %.4f r_h^2; 5 degrees off centre the plane gives %.5f; the "
          "balance is %.1f degrees from the axis, %.3f r_h wide on our plane, %.0f%% on the far side" % (
              o["pull"], o["near"], o["deg"], o["wide"], 100 * o["part"]),
          abs(o["pull"] - math.pi / 24) < 1e-9 and 0 < o["near"] < 1e-3 and 36 < o["deg"] < 38.5
          and abs(o["wide"] - 0.60) < 0.01 and 0.94 < o["part"] < 0.96)]
    fall = [math.sqrt(8 * TOP / x) for x in (RH, RH * (1.088e29 / 2.7426e15) ** (1 / 3))]
    r.append(("H3", "estimate", "clocks to fall its own radius: %.2g for the example README, %.2g for a 70 kg body" % (
        *fall,),
              6.5e7 < fall[0] < 7.5e7 and 3e5 < fall[1] < 5e5))
    if "live" in o:
        size, one, size2, two = o["live"]
        r.append(("H4", "computed", "like sides, solved now: %.4f l wide (residual %.0e); at 1 : 1.2 %.4f l, our side "
                  "holding %.4f of it (residual %.0e)" % (one[0], size, two[0], two[2], size2),
                  size < 1e-7 and size2 < 1e-7 and abs(one[0] - 1.13) < 0.005 and abs(one[2] - 0.5) < 1e-9
                  and abs(two[0] - 1.1463) < 3e-4 and abs(two[2] - 0.4782) < 3e-4))
    f16, f20 = o["fam"][16], o["fam"][20]
    pairs = [(a, b) for a in f16 for b in f20 if a["bt"] == b["bt"]]
    gap = max(abs(a["R4"] / b["R4"] - 1) for a, b in pairs)
    ten = next(x for x in f16 if x["bt"] == 10)
    gm = json.load(open(os.path.join(HERE, "data", "gmid_N24.json"), encoding="utf-8"))["10.0"]
    three = (1 - ten["AH"] / (6 * math.pi * ten["R4"] ** 2)) / (1 - gm["AH"] / (4 * math.pi * gm["R4"] ** 2))
    law = o["first"]
    r.append(("H5", "computed, numerical", "%d holes at N = 16, %.2f to %.2f l wide, the widths at N = 20 within "
              "%.1f%%; from 6.6 l to 20 l the energy grows by %.3f, %.3f by the large end's law; the area's "
              "departure %.2f times the "
              "mirrored plane's" % (len(f16), f16[0]["R4"], f16[-1]["R4"], 100 * gap, *law, three),
              gap < 0.006 and abs(law[0] / law[1] - 1) < 1.5e-3 and 2.8 < three < 3.2))
    small, wider = o["fam"]["lean"][0.35], o["fam"]["lean"][0.5]
    good = [x for x in small if x[2] < 0.01]
    r.append(("H6", "computed, numerical", "0.48 l wide, the bulks' ratio and our side's part of the hole: %s" % (
        ", ").join(
        "%.2f %.4f" % x[:2] for x in good), len(good) >= 5 and abs(good[0][1] - 0.5) < 1e-6
        and all(a[1] < b[1] for a, b in zip(good, good[1:]))))
    r.append(("H7", "computed, numerical", "the last ratio reached: %.1f at 0.48 l, %.1f at 0.64 l, 2 at %.2f l" % (
        small[-1][0], wider[-1][0], f20[0]["R4"]), small[-1][0] < wider[-1][0] < 2 and f20[0]["R4"] < 1.2))
    (n1, e1), (n2, e2) = o["least"]
    r.append(("H7", "computed", "the smallest well solved, %.3f l: energy %.3f by the first law, %.2f of the large "
              "end's law (the mirrored family's 0.88 at 1.13 l); %.2g bits and %.2g J at the top, "
              "%.2g bits and %.2g J at the floor" % (
                  o["last"]["R4"], *o["ends"], n1, e1, n2, e2),
              1.2 < o["last"]["R4"] < 1.25 and n2 > 1e51 and 0.85 < o["ends"][1] < 0.95))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    caught = 0
    for name, tag in (("double", "H2"), ("unweighted", "H4")):
        MUT[name] = True
        bad = [x[0] for x in checks(compute(live=name == "unweighted")) if not x[3]]
        MUT.clear()
        caught += tag in bad
        print("  mutant %-10s %s" % (name, "caught by " + ", ".join(bad) if tag in bad else "MISSED " + str(bad)))
    print("%d/2 caught" % caught)
    return caught == 2


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
