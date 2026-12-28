#!/usr/bin/env python3
"""axis_866.py -- item 866, 2: which rulers does the map of the bulk lack, and where in the bulk could they sit?

  a1   the free amounts of known law (AXIS-866.tsv): 26, of which 2 have a ruler, 1 a switch; 10 touch life or matter
  a2   exact: one filling of the least pole at rest, by its simplest law, holds 8 or 7 of the 12 force fields, never 10
  a3   computed: one such filling keeps 0.89 of light on our plane and lets the rest go into the depth
  a4   computed: which second filling holds what the first leaves out
  a5   exact: one thickness for all three forces leaves their ratios as they are, whatever the law of fading
  a6   computed: light at 0.31 or 0.20 by thickness alone: how far the strong force's scale falls (two loops)
  a7   computed: how closely the strong force's own leak has to be kept; the skin of a filling as a way out
  a8   exact: a plane made of several sheets in the depth: parting them changes no strength of light or strong force;
       computed: light's shares, and how thick light's own sheet has to be for y, e, b, a(n); for z(n) with no weak pair
  a9   computed: the weak pair parted: how far, for the weak force to be too weak to turn a neutron; what goes against it
  a10  computed: the Higgs's value alone can't do it on a plane as thick as ours
  a11  exact: each force on a wall of its own, 638's shape, M's one constant: strengths go as the walls' reaches
  a12  exact: the 81 regions, by which forces are there, in three readings
  a13  exact: which known kinds can live where a force is missing; atoms only in two of the eight sorts of place
  a14  exact: what counts neutrons here and there; what decay does to the count
  a15  computed: a field that counts neutrons, if it leaks as gravity does, against the limit
  a16  computed: of 120 elements, how many last with N, 1.5 N, 2 N neutrons, as the weak force's reach shrinks
  a17  computed: how many nuclei last in all: from a line to a plain
  a18  computed: the same with the weak force as ours and a neutrino that weighs more and more
  a19  computed: that neutrino as a leak: how far from our plane its missing hand may lie; will it stay (hep-th/0006046)?
  a20  exact by what each amount touches: no single amount serves z(n) and y, e, b(n)
Own code.  READ values are named where used.  python3 axis_866.py [--selftest | --mutants | --tables]
"""

import csv
import itertools
import math
import os
import sys
import time

import numpy as np
import sympy as sp
from scipy.optimize import brentq, least_squares, minimize

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get("REPO", "/home/user/Claude-Method-Works")
MUT = ""
MW, HBARC = 80.4, 1.97327e-16  # GeV; GeV m
ELL = {"small": 0.667e-9, "large": 10.607e-6}
HEAVY = {"small": (1.1e6, 5.8e6), "large": (8.9e3, 4.6e4)}  # GeV: strength one, highest (659, READ)
PUSH = {"small": 1.33e6, "large": 1.05e4}  # GeV: fourth root of the push (778, READ)


# ------------------------------------------------------------------------------------------------ the 12 force fields
def fields():
    s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
    z3, z2, g = np.zeros((3, 3), complex), np.zeros((2, 2), complex), []
    for i, j in ((0, 1), (0, 2), (1, 2)):
        for c in (1, -1j):
            m = z3.copy()
            m[i, j], m[j, i] = c, np.conj(c)
            g.append((m, z2, 0))
    g += [(np.diag(d).astype(complex), z2, 0) for d in ((1, -1, 0), (1, 1, -2))]
    return g + [(z3, m, 0) for m in s] + [(z3, z2, 1)]


def act(g, n, p):
    """what force field g does to a pole filling of n steps: colour as a quark (n mod 3), weak pair if n is odd"""
    a, b, y = g
    out = n * y * p
    if n % 3:
        out = out + (a @ p if n % 3 == 1 else -a.conj() @ p)
    return 1j * (out + (p @ b.T if n % 2 else 0))


def held(fill, tol=1e-6):
    rows = [np.concatenate([act(g, n, p).ravel() for n, p in fill]) for g in fields()]
    return int((np.linalg.svd(np.hstack([np.real(rows), np.imag(rows)]), compute_uv=False) > tol).sum())


def shape(n):
    return (3 if n % 3 else 1, 2 if n % 2 else 1)


EQUAL = np.array([[1, 0], [0, 1], [0, 0]], complex)
ONEARM = np.array([[1, 0], [0, 0], [0, 0]], complex)


# --------------------------------------------------------------------------------------------------------- strengths
def strengths(mu):
    """1/alpha of strong, weak and hypercharge at mu (GeV): two loops for the strong, one for the others"""
    x = math.log(mu / 91.1876)
    return 1 / astrong(mu), 29.58 + 19 / (12 * math.pi) * x, 98.36 - 41 / (12 * math.pi) * x


MASS = (172.6, 4.19, 1.27, 0.0929, 0.0047, 0.00216)  # the quarks, GeV (address26.py, READ)


def slope(a, mu):
    n = sum(mu > m for m in MASS)
    return -(11 - 2 * n / 3) / (2 * math.pi) * a * a - (51 - 19 * n / 3) / (4 * math.pi**2) * a**3


def astrong(mu, a=0.1187, steps=1500):
    x, h = math.log(91.1876), math.log(mu / 91.1876) / steps
    for _ in range(steps):
        m = a + h / 2 * slope(a, math.exp(x))
        a += h * slope(m, math.exp(x + h / 2))
        x += h
    return a


def scale(a, mu, top=0.6):
    """where the strong force gets strong, GeV, if it is a at mu; the quarks' masses as ours"""
    x = math.log(mu)
    while a < top:
        h = -0.01 * min(1, 0.1 / a)
        m = a + h / 2 * slope(a, math.exp(x))
        a += h * slope(m, math.exp(x + h / 2))
        x += h
    return math.exp(x)


# ------------------------------------------------------------------------------------------------------------- checks
def a1():
    with open(os.path.join(os.path.dirname(HERE), "AXIS-866.tsv"), encoding="utf-8") as f:
        r = [x for x in csv.DictReader((x for x in f if x[0] != "#"), delimiter="\t")]
    k = [x for x in r if x["of the 26"] == "yes"]
    tally = {v: sum(x["ruler now"].startswith(v) for x in k) for v in ("yes", "switch", "none")}
    use = {
        v: [x["amount"] for x in k if x["touches"] == v and not x["ruler now"].startswith("yes")]
        for v in ("matter", "matter, if over 1 MeV", "life", "neither")
    }
    if MUT:
        use["matter"] = use["matter"][:-1]
    ok = len(k) == 26 and tally == {"yes": 2, "switch": 1, "none": 23} and [len(use[v]) for v in use] == [5, 3, 2, 14]
    return (
        ok,
        "26 amounts: %s; without a ruler of their own: matter %s; if heavy %d neutrinos; the life of empty "
        "space %s; neither, %d"
        % (tally, use["matter"], len(use["matter, if over 1 MeV"]), use["life"], len(use["neither"])),
    )


def a2():
    x, y, m, l1, l2 = sp.symbols("x y m l1 l2", real=True)
    v = -m * (x + y) + l1 * (x + y) ** 2 + l2 * (x * x + y * y)  # the arms' sizes squared
    if MUT:
        v += l2 * x**2 / 2
    both = sp.simplify(sp.diff(v, x) - sp.diff(v, y)).subs(x, 3 * y)  # nought at rest only if the arms are alike
    alike = sp.factor(sp.simplify(sp.diff(v, x) - sp.diff(v, y)))
    n = [held([(1, p)]) for p in (EQUAL, ONEARM, np.diag([1.0, 0.6, 0])[:, :2].astype(complex))]
    ok = alike == 2 * l2 * (x - y) and both != 0 and n == [8, 7, 10]
    return (
        ok,
        "at rest with both arms the law asks %s = 0, so they are alike: holds %d; with one arm %d; ten would take "
        "arms unlike, which this law hasn't got (%d)" % (alike, *n),
    )


def a3():
    out = {}
    for k, mu in PUSH.items():
        i3, i2, iy = strengths(mu)  # canonical fields: a pole's pull is 1/g
        g3, g2, gy = (math.sqrt(v / (4 * math.pi)) for v in (i3, i2, iy))
        light = np.array([0, 0, g2, gy]) / math.hypot(g2, gy)
        c = 2 / math.sqrt(3) * g3
        up, down = np.array([c, 0, g2, gy]), np.array([-c / 2, c * math.sqrt(3) / 2, -g2, gy])
        span = np.linalg.qr(np.array([up, down]).T)[0]
        if MUT:
            span = np.linalg.qr(np.array([up, down, [1, 0, 0, 0], [0, 1, 0, 0]]).T)[0]
        out[k] = (float(((span.T @ light) ** 2).sum()), float((up @ light) ** 2 / (up @ up)))
    ok = all(0.80 < v[0] < 0.92 and v[1] < v[0] for v in out.values())
    return ok, "light kept by one filling, both arms; one arm: " + "; ".join(
        "%s l %.2f, %.2f" % (k, *v) for k, v in out.items()
    )


def a4():
    rng = np.random.default_rng(4)
    rnd = lambda n: rng.normal(size=shape(n)) + 1j * rng.normal(size=shape(n))
    second = {n: held([(1, EQUAL), (n, rnd(n))]) for n in range(1, 7)}
    alone = {n: held([(n, rnd(n))]) for n in range(2, 7) if n != 5}
    if MUT:
        second[3] = 12

    def law(x, c):
        p = (x[:12] + 1j * x[12:]).reshape(3, 2, 2)
        r = [np.einsum(e, p, p.conj()) for e in ("iaf,jaf->ij", "iaf,ibf->ab", "iaf,iag->fg")]
        n = np.trace(r[0]).real
        return -n + n * n + sum(k * np.trace(m @ m).real for k, m in zip(c, r))

    got = []
    for c in (
        (0.3, 0.3, 0.3),
        (0.5, 0.1, 0.2),
        (0.2, 0.5, 0.1),
        (0.1, 0.3, 0.5),
    ):  # two of the least pole, alike in kind
        best = min(
            (
                minimize(law, rng.normal(size=24) * 0.5, args=(c,), method="BFGS", options={"gtol": 1e-8})
                for _ in range(3)
            ),
            key=lambda r: r.fun,
        ).x
        p = (best[:12] + 1j * best[12:]).reshape(3, 2, 2)
        got.append(held([(1, p[:, :, 0]), (1, p[:, :, 1])], 1e-3))
    ok = second == {1: 12, 2: 11, 3: 11, 4: 12, 5: 12, 6: 9} and got == [12] * 4 and alone == {2: 5, 3: 3, 4: 5, 6: 1}
    return (
        ok,
        "the least pole at rest and a second filling of n steps hold %s; a second of the same kind, by the simplest "
        "law, turns away from the first: %s" % (second, got),
    )


def a5():
    y, t, x, p = sp.symbols("y t x p", positive=True)
    ratio = []
    for z in (sp.sech(y / t) ** 2, sp.sech(y / t) ** 4, sp.exp(-(y**2) / t**2)):
        i = (
            sp.integrate(z.subs(y, x * t).rewrite(sp.exp) * t, (x, 0, sp.oo))
            if not MUT
            else sp.integrate(z.subs(y, x * t).rewrite(sp.exp) * t, (x, 0, 1))
        )
        ratio.append(sp.simplify(i / t))
    ok = (
        all(t not in r.free_symbols for r in ratio)
        and sp.simplify(ratio[0] - 1) == 0
        and sp.simplify(ratio[1] - sp.Rational(2, 3)) == 0
    )
    return ok, "1/strength over thickness, for three laws of fading: %s: so all go as one over the thickness" % ratio


def a6():
    out = {}
    for k, mu in PUSH.items():
        a = astrong(mu)
        s0 = scale(a, mu)
        out[k] = [scale(a * q, mu) / s0 for q in ((0.5, 0.31, 0.25, 0.20) if not MUT else (0.9, 0.8, 0.7, 0.6))]
    ok = 1e-8 < out["large"][1] < 3e-8 and 1e-11 < out["small"][1] < 4e-11 and out["small"][3] < 1e-18
    return ok, "strong scale over ours if it thins as light does, light at 0.5, 0.31, 0.25, 0.20: " + "; ".join(
        "%s l %s" % (k, ["%.0e" % v for v in out[k]]) for k in out
    )


def a7():
    out = {}
    for k, mu in PUSH.items():
        a = astrong(mu)
        s0 = scale(a, mu)
        lev = math.log(scale(a * 1.01, mu) / s0) / math.log(1.01)  # scale moves lev times as much
        room = 0.10 / lev if not MUT else 0.10
        need = (1 / 0.31 - 1) / room  # skin over light's thickness
        out[k] = (lev, room, need, *(m / need / 1e3 for m in HEAVY[k]))
    ok = all(8 < v[0] < 14 and 0.007 < v[1] < 0.012 and 150 < v[2] < 320 for v in out.values())
    return ok, "; ".join(
        "%s l: scale moves %.0f times as much, so 10 in 100 of it is %.1f in 100 of the leak; a skin %.0f "
        "times light's thickness would do, its heavy waves from %.2g (strength one), %.2g TeV (highest)"
        % (k, v[0], 100 * v[1], *v[2:])
        for k, v in out.items()
    )


def shares(mu):
    """1/alpha of light at mu, by sheet: three strong, two weak, light's own; two ways to share the hypercharge out"""
    i3, i2, iy = strengths(mu)
    five = (2 / 3 * i3, 2 * i2, iy - 2 / 3 * i3 - i2)  # Y = -1/3 on the strong, 1/2 on the weak
    print6 = (i3 / 6, i2, iy - i3 / 6)  # 1/6 from the strong, READ hep-th/0105155 (8.9)
    return five, print6


def a8():
    y, r, t = sp.symbols("y r t", positive=True)
    q = sp.symbols("q1:6")
    z = [sp.sech(y - k * r) ** 2 for k in (0, 0, 0, 1, -1)]
    f = lambda pos: sum(
        c**2 * (2 if not MUT else 2 * sp.exp(-abs(p))) for c, p in zip(q, pos)
    )  # each sheet's own sum is 2
    exact = sp.simplify(f((0, 0, 0, 0, 0)) - f((0, 0, 0, r, -r))) == 0
    one = [float(sp.N(sp.Integral(z[k].subs(r, 3), (y, -40, 40)).evalf(8))) for k in (0, 3)]
    out, gone, far = {}, {}, {"y, e": 1 / 0.31 - 1, "a": 3.0, "b": 4.0}
    for k, mu in PUSH.items():
        for name, s in zip(("five", "print"), shares(mu)):
            tot = sum(strengths(mu)[1:])
            assert abs(sum(s) - tot) < 1e-9
            out[k, name] = (
                [round(100 * v / tot) for v in s],
                {p: round(1 + d * 137.036 / s[2], 1) for p, d in far.items()},
            )
            lost = s[1] - 7 / (2 * math.pi) * math.log(
                HEAVY[k][0] / MW
            )  # the pair's share, less the W's part of the way
            gone[k, name] = (round(137.036 / (137.036 - lost), 2), round(1 + lost / s[2], 1))
    ok = (
        exact
        and abs(one[0] - one[1]) < 1e-6
        and out["large", "five"][0] == [7, 51, 41]
        and all(4 < v[1]["y, e"] < 9 for v in out.values())
        and all(1.15 < v[0] < 1.8 for v in gone.values())
    )
    return (
        ok,
        "parting changes no sum of charge squared over sheets (exact: %s). Light's 1/strength in 100: strong, weak, "
        "own sheets, and how much thicker the own one: %s; with no weak pair light is %s "
        "times ours, or its own sheet so "
        "many "
        "times as thick" % (exact, out, gone),
    )


def parted(want, m):
    """thicknesses that the pair lies apart, for a weak force `want` times ours and a carrier as heavy as m"""
    left = want / (MW / m) ** 2  # (s/sinh s)^2: both overlaps
    if left >= 1:
        return 0.0
    return brentq(lambda s: (s / math.sinh(s)) ** 2 - left, 1e-6, 60)


def a9():
    x, s = sp.symbols("x s", positive=True)
    num = float(sp.N(sp.Integral(sp.sech(x) * sp.sech(x - 2.5), (x, -40, 40)).evalf(10))) / 2
    law = abs(num - 2.5 / math.sinh(2.5)) < 1e-7
    out = {k: [parted(g, HEAVY[k][0]) for g in ((1e-10, 3e-11) if not MUT else (1e-2, 1e-3))] for k in HEAVY}
    rho = {k: math.sqrt(5e-4) * MW / HEAVY[k][0] for k in HEAVY}  # 5e-4 of the W's weight squared, recalled
    far = {k: 7 / (2 * math.pi) * math.log(HEAVY[k][0] / MW) for k in HEAVY}  # the W's part in light's running
    hang = {
        k: f * out[k][0] * HBARC / HEAVY[k][0] / 1.602e-7 for k, f in (("small", 4e17), ("large", 3e13))
    }  # N: READ OPEN-COPY-761, 1
    proton = {
        k: HEAVY[k][1] ** 4 * 40**2 / 0.938**5 * 6.582e-25 for k in HEAVY
    }  # s: one field with five values, its go-betweens
    ok = law and 9 < out["large"][0] < 12 and 3 < out["small"][0] < 7 and rho["small"] < rho["large"] < 1e-3
    return (
        ok,
        "overlap of two sheets s apart = s/sinh s (%s). Apart by %s thicknesses for a weak force 1e-10, 3e-11 of ours; "
        "ours lie closer than %s; far off light then reads %s in 100 weaker; what feels both "
        "sheets hangs between: %s TeV; "
        "if one field makes all sheets a "
        "proton lasts %s s at best"
        % (
            law,
            {k: [round(v, 1) for v in out[k]] for k in out},
            {k: "%.0e" % v for k, v in rho.items()},
            {k: round(100 * v / 137) for k, v in far.items()},
            {k: "%.0f" % v for k, v in hang.items()},
            {k: "%.0e" % v for k, v in proton.items()},
        ),
    )


def a10():
    need = 1e-10 if not MUT else 1e-3
    short = {k: [(MW / m) ** 2 / need for m in HEAVY[k]] for k in HEAVY}
    v = 246.22 / math.sqrt(need)  # the Higgs's value it would take, GeV
    pull = {k: 0.129 / 4 * v**4 / PUSH[k] ** 4 for k in PUSH}
    ok = min(min(x) for x in short.values()) > 1.5 and pull["small"] > 1e3
    return (
        ok,
        "the weak carrier can't be heavier than one over our plane's thickness: too strong by %s (strength one, "
        "highest); the Higgs's own energy would be %s of our push"
        % ({k: ["%.1g" % x for x in short[k]] for k in short}, {k: "%.0e" % x for k, x in pull.items()}),
    )


def walls(r, g=1.0):
    """a force on its own wall, gathered by the others: 1/strength = 2 a_j a_k t; one constant; r: strengths wanted"""
    s = math.sqrt(sum(1 / v**2 for v in r) / 3)
    a = [s * v for v in r]
    p = math.prod(a)
    return a, s / p, 1 / (p * g)  # reaches, thickness, l over ours


def a11():
    s = sp.symbols("s", positive=True)
    got = []
    for k in (1, 2, 3):  # depth cut by the plane, k walls' directions
        w = 2**k * s ** (k - 1) / sp.factorial(k - 1) * (1 + s) ** -(k + 1 if not MUT else k + 2)
        got.append(sp.integrate(w, (s, 0, sp.oo)))
    own = {"y, e": 1 / (1 + (1 / 0.31 - 1) / 0.7687), "b": 1 / (1 + 4 / 0.7687), "a": 1 / (1 + 3 / 0.7687)}
    out = {k: walls((v, 1, 1)) for k, v in own.items()}
    ok = (
        got == [2, 2, sp.Rational(4, 3)]
        and all(abs(sum(1 / x**2 for x in v[0]) - 3) < 1e-12 for v in out.values())
        and all(abs(v[0][1] / math.prod(v[0]) / v[1] - 1) < 1e-12 for v in out.values())
        and min(v[0][0] for v in out.values()) > 3**-0.5
    )
    return (
        ok,
        "a force's room along 1, 2, 3 walls' directions: %s a, a^2, a^3. Light's wall, the other two, our plane's "
        "thickness, l, over ours: %s"
        % (got, {k: ["%.2f" % x for x in (v[0][0], v[0][1], *v[1:])] for k, v in out.items()}),
    )


def a12():
    three = list(itertools.product((-1, 0, 1), repeat=4))  # depth, then the three walls
    wall = {}
    for p in three:
        k = "".join(f for f, z in zip("SWL", p[1:]) if z == 0)
        wall[k] = wall.get(k, 0) + 1
    edge = {}
    for p in three:  # a force where two walls cross
        k = "".join(f for i, f in enumerate("SWL") if all(p[1 + j] == 0 for j in range(3) if j != i))
        edge[k] = edge.get(k, 0) + 1
    ours = sum(1 for p in three if p[0] == 0 and p[1] == 0 and p[3] == 0 and p[2] != 0)
    if MUT:
        wall["SL"] -= 1
    ok = (
        wall == {"SWL": 3, "SW": 6, "SL": 6, "WL": 6, "S": 12, "W": 12, "L": 12, "": 24}
        and ours == 2
        and "SL" not in edge
    )
    return (
        ok,
        "a wall each: %s, of the six without the weak force %d on our own plane; an edge each: %s; all in the whole "
        "bulk: 81 with all three" % (wall, ours, edge),
    )


KINDS = {
    "Q": ("SWL", (2 / 3, -1 / 3), 1 / 6),
    "u": ("SL", (2 / 3,), 2 / 3),
    "d": ("SL", (-1 / 3,), -1 / 3),
    "l": ("WL", (0, -1), -1 / 2),
    "e": ("L", (-1,), -1),
    "H": ("WL", (1, 0), 1 / 2),
    "n": ("", (0,), 0),
}


def a13():
    res = {}
    for k in range(4):
        for c in itertools.combinations("SWL", k):
            here = [n for n, v in KINDS.items() if set(v[0]) <= set(c)]
            res["".join(c)] = here
    atoms = [c for c, h in res.items() if {"S", "L"} <= set(c) and ({"u", "d"} <= set(h) or "Q" in h) and "e" in h]
    plain = all(abs(v[2] - v[1][0]) < 1e-12 for n, v in KINDS.items() if "W" not in v[0])
    turns = {
        c: len({(j, s) for j in range(3) for s in ((0, 1) if "W" in c else (0,))}) for c in atoms
    }  # the least line's ways
    if MUT:
        atoms.append("S")
    ok = (
        atoms == ["SL", "SWL"]
        and plain
        and res["SL"] == ["u", "d", "e", "n"]
        and res["S"] == ["n"]
        and turns == {"SL": 3, "SWL": 6}
    )
    return (
        ok,
        "kinds that can live there: %s; atoms: %s; without the weak force every kind's light charge is its "
        "hypercharge: %s; ways the least magnetic line can sit there: %s" % (res, atoms, plain, turns),
    )


def a14():
    # u, d, e, nu as (baryon, lepton, charge); a neutral thing: p protons, n neutrons, p electrons
    b, le = {"p": 1, "n": 1, "e": 0, "v": 0}, {"p": 0, "n": 0, "e": 1, "v": 1}
    count = lambda what: sum(k * (b[x] - le[x]) for x, k in what.items())
    ok = all(count({"p": z, "n": n, "e": z}) == n for z in range(1, 121) for n in range(0, 380, 19))
    decay = count({"n": 1}) - count({"p": 1, "e": 1, "v": -1 if not MUT else 1})
    anti = count({"p": -6, "n": -6, "e": -6})
    ion = count({"p": 26, "n": 30, "e": 24})
    u, d = sp.symbols("u d")
    n = sp.solve(
        [2 * sp.Symbol("P") + sp.Symbol("N") - u, sp.Symbol("P") + 2 * sp.Symbol("N") - d],
        [sp.Symbol("P"), sp.Symbol("N")],
    )[sp.Symbol("N")]
    ok = ok and decay == 0 and anti == -6 and ion == 32 and sp.simplify(n - (2 * d - u) / 3) == 0
    return (
        ok,
        "neutral atom: heavy less light = N, always; a decay changes it by %d; carbon's opposite %d; an ion lacking "
        "two electrons N + 2; with nothing that turns quarks N = %s is kept by itself" % (decay, anti, n),
    )


def a15():
    grav = 6.6743e-11 * 1.66054e-27**2 / (1.054572e-34 * 2.99792e8)
    lim = {q: g * g / (4 * math.pi) / grav for q, g in (("B-L", 1.1e-25), ("B", 7.7e-25))}  # READ 2507.02723, p. 7
    out = {}
    for k, l5, foot in (("small", 5.6e-27, 82), ("large", 1.4e-25, 73)):
        for m in (1.53, 6.0):
            a = m * l5
            l8 = (2 / 15 * a**3 * l5**3) ** (1 / 6)
            g2 = l8**4 / (4 / 3 * a**3 * 2 * foot * ELL[k]) * (1 if not MUT else 1e-30)  # own strength one grain's
            out[k, m] = g2 / (4 * math.pi) / grav
    ok = 1.5e-13 < lim["B-L"] < 1.8e-13 and 7e-12 < lim["B"] < 9e-12 and min(out.values()) / lim["B-L"] > 1e25
    return ok, "limits over gravity: %s; leaking as gravity does, with the grain's own strength: %s times gravity" % (
        {k: "%.1e" % v for k, v in lim.items()},
        {k: "%.0e" % v for k, v in out.items()},
    )


# ------------------------------------------------------------------------------------------------------------- nuclei
HYD, NEU, HE, ME = 7.28897106, 8.0713181, 2.42491561, 0.51099895
NUC = {}


def nuclei():
    if NUC:
        return NUC
    ex, meas = {}, []
    with open(
        os.path.join(ROOT, "extracted/archives/restore-point-2-13/captures/AME2020-TableI.tsv"), encoding="utf-8"
    ) as f:
        for x in f:
            if x[0] != "#":
                c = x.rstrip("\n").split("\t")
                k = (int(c[0]), int(c[1]))
                ex[k] = float(c[4]) / 1000
                if c[6].strip() == "M" and sum(k) >= 16:
                    meas.append(k)
    common = {}
    with open(os.path.join(ROOT, "tables/ciaaw/ISOTOPIC-COMPOSITIONS.tsv"), encoding="utf-8") as f:
        for x in [y.rstrip("\n").split("\t") for y in f if y[0] != "#"][1:]:
            common.setdefault(int(x[0]), []).append((float(x[3] or x[7] or 0), int(x[2])))
    z, n = np.array(meas, float).T
    b = np.array([k[0] * HYD + k[1] * NEU - ex[k] for k in meas])
    fit = least_squares(lambda p: bind(z, n, p) - b, [15.7, 17.8, 0.7, 25, 1.4, 11])
    NUC.update(ex=ex, p=fit.x, rms=float(np.sqrt((fit.fun**2).mean())), n=len(meas))
    n0 = {z: max(v)[1] - z for z, v in common.items()}
    for z in range(1, 121):
        if z not in n0:
            c = [
                n
                for n in range(int(0.8 * z), int(2.2 * z))
                if mass(z, n, 1, False) <= min(mass(z + 1, n - 1, 1, False), mass(z - 1, n + 1, 1, False))
            ]
            n0[z] = c[len(c) // 2]
    NUC["n0"] = n0
    return NUC


def bind(z, n, p, k=1.0):
    a = z + n
    return (
        p[0] * a
        - p[1] * a ** (2 / 3)
        - p[2] * z * (z - 1) / a ** (1 / 3)
        - k * p[3] * (n - z) ** 2 / a / (1 + p[4] * a ** (-1 / 3))
        + p[5] * ((np.mod(z, 2) == 0) * 1.0 + (np.mod(n, 2) == 0) - 1) / np.sqrt(a)
    )


def mass(z, n, k=1.0, table=True):
    """mass excess, MeV: the table's where it has one, else the drop's; k: what spare neutrons cost, over ours"""
    if z < 0 or n < 0:
        return 1e9
    if z + n == 0:
        return 0.0
    if table and (z, n) in NUC["ex"]:
        return NUC["ex"][z, n] + (0 if k == 1 else (bind(z, n, NUC["p"]) - bind(z, n, NUC["p"], k)))
    return z * HYD + n * NEU - float(bind(z, n, NUC["p"], k))


def alpha(z, n, k, t):
    if z < 3 or n < 2 or z + n < 6:
        return 999.0
    q, a = mass(z, n, k, t) - mass(z - 2, n - 2, k, t) - HE, z + n
    if q <= 0:
        return 999.0
    r, turn = 1.2 * ((a - 4) ** (1 / 3) + 4 ** (1 / 3)), 2.87993 * (z - 2) / q
    if turn <= r:
        return -22.0
    mu, x = 4 * (a - 4) / a * 931.494, r / turn
    g = math.sqrt(2 * mu * q) / 197.327 * turn * (math.acos(math.sqrt(x)) - math.sqrt(x * (1 - x)))
    return math.log10(math.log(2) * 2 * r / (math.sqrt(2 * q / mu) * 2.998e23)) + 2 * g / math.log(10)


def room(q, z, mv=0.0):
    w0 = (q - mv) / ME + 1
    v = mv / ME
    w = np.linspace(1, w0, 200)[1:]
    p = np.sqrt(w * w - 1)
    e = 2 * math.pi * z * w / p / 137.036
    k = w0 + v - w
    f = np.where(np.abs(e) > 1e-9, e / (1 - np.exp(-e)), 1) * p * w * k * np.sqrt(np.maximum(k * k - v * v, 0))
    return float(((f[1:] + f[:-1]) / 2).sum() * (w[1] - w[0])) + 1e-300


def beta(z, n, k, t, mv=0.0):
    """log10 of the life in seconds by our weak force, a neutrino of mv MeV; all turns quick, log ft = 5 (assumed)"""
    m, best = mass(z, n, k, t), 999.0
    q = m - mass(z + 1, n - 1, k, t) if n else -1
    if q > mv:
        best = 5 - math.log10(room(q, z + 1, mv))
    q = m - mass(z - 1, n + 1, k, t) if z > 1 else -1
    if q > 2 * ME + mv:
        best = min(best, 5 - math.log10(room(q - 2 * ME, 1 - z, mv)))
    if q > mv:
        best = min(best, 5 - math.log10(2 * math.pi * (z / 137.036) ** 3 * q * math.sqrt(q * q - mv * mv) / ME**2))
    return best


def stands(z, n, k=1.0, t=True):
    """held together, splits no easier than uranium 238, no alpha decay in ten billion years"""
    if z + n <= 1:
        return True
    m = mass(z, n, k, t)
    go = [mass(z, n - 1, k, t) + NEU, mass(z, n - 2, k, t) + 2 * NEU]
    if z > 1:
        go += [mass(z - 1, n, k, t) + HYD, mass(z - 2, n, k, t) + 2 * HYD]
    bar = 92**2 / 238 if not MUT else 92**2 / 400
    return min(go) > m and z * z / (z + n) <= bar and alpha(z, n, k, t) > 17.5


STEPS = (1.0, 1e-4, 1e-8, 1e-9, 1e-10, 0.0)


def lasting(z, n, k=1.0, t=True):
    """over STEPS: does it last ten billion years with the weak force so many times ours?"""
    if not stands(z, n, k, t):
        return [False] * len(STEPS)
    b = beta(z, n, k, t)
    return [g == 0 or b - 2 * math.log10(g) > 17.5 for g in STEPS]


def a16():
    d = nuclei()
    tab = {}
    for k in (1.0, 0.9, 0.77):
        for m in (1, 1.5, 2):
            c = np.array([lasting(z, int(round(m * d["n0"][z])), k if m > 1 else 1.0) for z in range(1, 121)])
            tab[k, m] = c.sum(0).tolist()
    ok = (
        2.7 < d["rms"] < 2.9
        and d["n"] == 2484
        and tab[1.0, 1][0] in range(78, 84)
        and tab[1.0, 2][0] <= 2
        and tab[1.0, 2][-1] in range(15, 24)
        and tab[0.77, 2][-1] > 100
    )
    return ok, "drop right to %.2f MeV on %d masses. Of 120, last by N, 1.5 N, 2 N at a weak force %s of ours: %s" % (
        d["rms"],
        d["n"],
        ["%g" % g for g in STEPS],
        {"cost %g, %g N" % k: v for k, v in tab.items() if k[0] == 1 or k[1] > 1},
    )


def a17():
    d = nuclei()
    c = {k: lasting(*k) for k in d["ex"] if 1 <= k[0] <= 120}
    seen = np.array(list(c.values())).sum(0).tolist()
    el = [len({k[0] for k, v in c.items() if v[i]}) for i in range(len(STEPS))]
    drop = None
    if not MUT:
        e = {(z, n): lasting(z, n, 1.0, False) for z in range(1, 121) for n in range(int(0.6 * z), int(2.75 * z) + 4)}
        drop = np.array(list(e.values())).sum(0).tolist()
        d["best"] = [len({k[0] for k, v in e.items() if v[i]}) for i in range(len(STEPS))]
        w = {}
        for (z, n), v in e.items():
            if v[-1]:
                w.setdefault(z, []).append(n)
        d["wide"] = max(len(v) for v in w.values())
        d["over"] = {z: max(w[z]) / d["n0"][z] for z in (8, 26, 50, 82) if z in w}
    ok = 250 < seen[0] < 300 and seen[-1] > 2000 and drop is not None and drop[-1] > 10 * drop[0]
    return (
        ok,
        "nuclei of the mass table that last: %s, of elements: %s; by the drop alone, all that can be: %s, of "
        "elements: %s; "
        "at most N over ours at 8, 26, 50, 82: %s"
        % (seen, el, drop, d.get("best"), {z: round(v, 2) for z, v in d.get("over", {}).items()}),
    )


WEIGHTS = (0.0, 1.0, 3.0, 5.0, 10.0, 20.0, 25.0, 33.0, 40.0)


def a18():
    d = nuclei()
    tab, fits = {}, {}
    bar = lambda z, n, k, t: [stands(z, n, k, t) and beta(z, n, k, t, v if not MUT else 0.0) > 17.5 for v in WEIGHTS]
    for k, m in ((1.0, 1), (1.0, 1.5), (1.0, 2), (0.77, 2)):
        tab[k, m] = np.array([bar(z, int(round(m * d["n0"][z])), k, True) for z in range(1, 121)]).sum(0).tolist()
    seen = np.array([bar(z, n, 1.0, True) for z, n in d["ex"] if 1 <= z <= 120]).sum(0).tolist()
    e = {(z, n): bar(z, n, 1.0, False) for z in range(1, 121) for n in range(int(0.6 * z), int(2.75 * z) + 4)}
    drop = np.array(list(e.values())).sum(0).tolist()
    ok = (
        tab[1.0, 1][0] in range(78, 84)
        and tab[0.77, 2][-1] > 105
        and seen[-1] > 2000
        and all(b >= a for a, b in zip(drop, drop[1:]))
        and drop[-1] > 12 * drop[0]
    )
    return ok, "neutrino of %s MeV: elements that last by cost, N: %s; nuclei of the table %s; by the drop %s" % (
        ["%g" % v for v in WEIGHTS],
        tab,
        seen,
        drop,
    )


def a19():
    """rest energy = 174 GeV x tie x root(own length of the coupling / spread); spread = 1/(2 x bulk rest energy)"""
    out = {}
    for k, l5 in (("small", 5.6e-27), ("large", 1.4e-25)):
        row = []
        for m in (0.033, 0.45e-9):  # GeV: z(n)'s least, ours at most
            w = l5 * (174.1 / m) ** 2
            mb = HBARC / (2 * w)
            row += [w, w / ELL[k], mb]
        b = math.acosh(row[2] / 0.033) if row[2] > 0.033 else 0  # its own rest energy over its weight on the plane
        stay = 2 * row[2] * ELL[k] / HBARC * (b - math.tanh(b))  # READ hep-th/0006046, p. 12
        out[k] = (row[0], row[2], stay, row[4], 174.1e9 * math.sqrt(l5 / ELL[k]))
    if MUT:
        out["small"] = (1e-9, *out["small"][1:])
    far = HBARC / (2 * 0.033)  # m: farther than this it runs off
    ok = all(v[0] < far and v[2] > 1e6 and v[3] > 82 and 10 < v[4] < 1000 for v in out.values())
    return (
        ok,
        "z(n)'s missing hand, tie one, reaches %s m from the plane, has to be under %.0e; leaves with e^-(%s); ours "
        "would have to reach %s l, more than there is (82; 73); spread over one l it would weigh %s eV"
        % (
            {k: "%.0e" % v[0] for k, v in out.items()},
            far,
            {k: "%.0e" % v[2] for k, v in out.items()},
            {k: "%.0e" % v[3] for k, v in out.items()},
            {k: "%.0f" % v[4] for k, v in out.items()},
        ),
    )


def a20():
    asks = {
        "z": {"decays stop"},
        "z's heavy atoms": {"strong pull a little up"},
        "y, e, b": {"light down", "strong pull kept"},
    }
    gives = {
        "neutrino's leak": {"decays stop", "strong pull kept"},
        "no weak pair": {"decays stop", "strong pull kept"},
        "strong force's leak": {"strong pull a little up", "strong pull kept"},
        "light's sheet": {"light down"},
        "our plane's thickness": {"light down"},
    }
    if MUT:
        gives["neutrino's leak"] |= {"light down", "strong pull a little up"}
    alone = [g for g, v in gives.items() if set().union(*asks.values()) <= v]
    pairs = [p for p in itertools.combinations(gives, 2) if set().union(*asks.values()) <= gives[p[0]] | gives[p[1]]]
    three = [
        p
        for p in itertools.combinations(gives, 3)
        if set().union(*asks.values()) <= set().union(*(gives[x] for x in p))
    ]
    need = [p for p in three if "strong force's leak" in p and ("neutrino's leak" in p or "no weak pair" in p)]
    ok = not alone and not pairs and three and need == three
    return ok, "one amount for all: %s; two: %s; with light's ruler, which the map has: %s" % (
        alone or "none",
        pairs or "none",
        three,
    )


CHECKS = [a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19, a20]


def main():
    global MUT
    t0, good = time.time(), True
    if "--mutants" in sys.argv:
        for c in CHECKS:
            MUT = c.__name__
            try:
                ok = c()[0]
            except Exception:  # a broken copy may fall over: caught too
                ok = False
            good &= not ok
            print("%-4s %s" % (c.__name__, "caught" if not ok else "NOT CAUGHT"))
    else:
        for c in CHECKS:
            ok, text = c()
            good &= bool(ok)
            print("%-4s %s  %s" % (c.__name__, "pass" if ok else "FAIL", text))
        if "--tables" in sys.argv:
            for g in STEPS:
                print(
                    "weak force %g: pair apart %s thicknesses"
                    % (g, {k: [round(parted(g, m), 1) if g else "-" for m in HEAVY[k]] for k in HEAVY})
                )
    print("%s, %.0f s" % ("all good" if good else "SOMETHING FAILS", time.time() - t0))
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
