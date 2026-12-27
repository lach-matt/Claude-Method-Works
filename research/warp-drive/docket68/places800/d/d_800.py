#!/usr/bin/env python3
"""d_800.py -- the sheet of d(n), half our gravity: a white hole has dumped the README there (item 800).

Beside D-800.md, SHEET-d.tsv (light ours) and SHEET-d-half.tsv (light half too).  Own code; the positions' own numbers
are imported from the record (eight_positions.py, three_tables.py, open_copy_761.py), nothing is written there.
Pairs: smallest and largest l.  c = a: the hole's radius.  s: half a plane's push.  Units in D5: c = s = 1.
  exact:    D1 (four ways to have half our gravity, in their own measures), D3, D4's far end, D7 (the flip on the index),
            D8's two numbers, D12, D13's sharp step, D14
  computed: D2 (pull at every distance: one plane, Einstein's law in the bulk, weak pull), D4, D5 (thin light sheets with
            676's law on one hole; own road: areal radius and latitude), D6, D8's table (the drop), D11, D13
  estimate: D8's strong force, D9, D10
  READ:     l; the hole's life and writes (WHITE-OURS-756); lines snap from b = 1.4 on with half a push (CHECK-769);
            bonds 1.19e10 J and 1.1e16 J (ENERGY-785); rest gap 4.2 a (CORE-792); the wall's least weight (728)
  recalled: air's and water's constants for hard light; 310 K for a body
  assumed:  what snaps the lines there snaps at the same b as here; a hole's own bend by a/l left out
Closed here, not used: how anything is read, sorted or decoded there; coupled sides; quiet states at a face.
Run: python3 d_800.py [--selftest | --mutants]
"""
import contextlib
import glob
import importlib
import io
import math
import os
import re
import sys
import time

sys.dont_write_bytecode = True
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np  # noqa: E402
from scipy.integrate import quad, solve_ivp  # noqa: E402
from scipy.interpolate import PchipInterpolator  # noqa: E402
from scipy.optimize import brentq  # noqa: E402
from scipy.special import j1, kv, y1  # noqa: E402

LEM = os.environ.get("LEMMAS68") or (glob.glob("/home/*/*/research/warp-drive/docket68/lemmas") or [""])[0]
sys.path.insert(0, LEM)
HERE = os.path.dirname(os.path.abspath(__file__))
C, HB, G, MU0, EV = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.25663706e-6, 1.602176634e-19
ELL, BITS = (0.667e-9, 10.607e-6), 2.5e28
WRITE = (2.2e28, 9.3e28)
QM = 4.135667696e-15                                       # one magnetic line, h/e, Wb
MUT = None
_M = {}


def mu(k):
    return MUT == k


def near(x, y, t):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


def rec(name):
    if name not in _M:
        with contextlib.redirect_stdout(io.StringIO()):
            _M[name] = importlib.import_module(name)
    return _M[name]


def hole(i):
    """radius, energy, clock, grain (J) of the hole that holds BITS; from eight_positions.corridor"""
    k = rec("eight_positions").corridor(BITS, ELL[i])
    a = k["rh"][0]
    return a, k["E"][0], a / C, 1.03 * HB * C / a, k


# ------------------------------------------------------------------------------- D1 what "half our gravity" can mean
def d1():
    """a plane's own metre, second and kilogram against ours: (L, T, M).  G in their numbers = G' x M T^2/L^3.
    own bend: units ours, G' = G/2.  deeper in one bulk: rulers and clocks shrink by p, G as felt: from the metric
    p^2(-dt^2 + dx^2) with one long gravity.  lighter matter: all masses p, so atoms and clocks 1/p, G' = G."""
    p = math.sqrt(0.5) if not mu("D1") else 0.5
    forms = {"own bend": (1, 1, 1, 0.5), "deeper": (1 / p, 1 / p, p, 1.0), "lighter matter": (1 / p, 1 / p, p, 1.0)}
    out, ok = {}, True
    for name, (L, T, M, g) in forms.items():
        J = M * L * L / T / T
        o = dict(G=g * M * T * T / L**3, E=1 / J, lasts=1 / T, bluer=1 / J, spot=1 / L, power=T / J, hbar=J * T, c=T / L)
        o["pull"] = o["G"] * o["E"]                        # at one metre of theirs
        o["E root G"] = o["E"] * math.sqrt(o["G"])
        o["our Earth"] = 9.82 * T * T / L if name != "own bend" else 0.0    # own bend: a bulk of its own, nothing felt
        ok &= near(o["G"], 0.5, 1e-12) and near(o["hbar"], 1, 1e-12) and near(o["c"], 1, 1e-12)
        out[name] = o
    a, b = out["own bend"], out["deeper"]
    ok &= near(b["E"], 2**0.5, 1e-12) and near(b["E root G"], 1, 1e-12) and near(a["E root G"], 0.5**0.5, 1e-12)
    ok &= near(b["pull"], 0.5**0.5, 1e-12) and a["pull"] == 0.5 and near(b["power"], 2, 1e-12)
    ok &= near(b["our Earth"], 13.89, 1e-3)
    return ok, "; ".join("%s: %s" % (n, ", ".join("%s %.3f" % (k, v) for k, v in o.items())) for n, o in out.items())


# ------------------------------------------------------------------------------ D2 the same weight, read by their pull
def pull(x):
    """pull of a weight on one plane over G M/r^2, at x = r/l: the bulk's waves on the plane added up"""
    f = lambda v: (1 + math.exp(v) * x) * math.exp(-math.exp(v) * x) / (j1(math.exp(v))**2 + y1(math.exp(v))**2)
    top = math.log(60 / x)
    return 1 + 8 / (3 * math.pi**2) * sum(quad(f, u, w, limit=400)[0] for u, w in (
        (-14, -3), (-3, 0), (0, max(0.1, min(3, top))), (max(0.1, min(3, top)), max(top, 3.1))))


def share(r_over_l):
    """their pull over ours, own bend: G/2 and 2 l"""
    k = 2.0 if not mu("D2") else 1.0
    return 0.5 * pull(r_over_l / k) / pull(r_over_l)


def d2():
    ok = near(pull(30.0), 1 + 2 / 30.0**2, 2e-4) and near(pull(0.01), 8 / (3 * math.pi * 0.01), 0.03)
    xs = (0.01, 0.3, 1, 3, 10, 100)
    s = [share(x) for x in xs]
    mid = brentq(lambda x: share(x) - 0.75, 0.05, 20)
    ok &= s[0] > 0.98 and abs(s[-1] - 0.5) < 1e-3 and all(np.diff(s) < 0)
    r = []
    for i in (0, 1):
        a, E, *_ = hole(i)
        gm = G * E / C**2
        beat = [brentq(lambda q: math.log(gm * f / 10**(2 * q) * pull(10**q / (ELL[i] * k)) / (9.82 * f)), -8, -3)
                for f, k in ((1, 1), (0.5, 2))]
        r.append((E / C**2, gm, gm / 2, gm / 2**0.5, 1e3 * 10**beat[0], 1e3 * 10**beat[1], mid * ELL[i]))
    return ok, ("their pull over ours at r = %s l: %s; three quarters at %.2f l, %.1e or %.1e m.  Weight %.0f, %.1f kg; "
                "pull at 1 m ours %.1e, %.1e, theirs %.1e, %.1e (own bend), %.1e, %.1e m/s^2 (else); it beats a planet "
                "like the Earth within %.4f, %.4f mm here, %.4f, %.4f mm there" % (
                    xs, ", ".join("%.2f" % v for v in s), mid, r[0][6], r[1][6], r[0][0], r[1][0], r[0][1], r[1][1],
                    r[0][2], r[1][2], r[0][3], r[1][3], r[0][4], r[1][4], r[0][5], r[1][5]))


# ------------------------------------------------------------------------------------ D3 the small and the large hole
def d3():
    """N bits: size and energy there over here, below and above l; where 'large' begins"""
    lp = math.sqrt(HB * G / C**3)
    out, ok = [], True
    for i in (0, 1):
        a, E, _, _, k = hole(i)
        big = math.pi * (ELL[i] / lp)**2 / math.log(2)      # ordinary law: bits of a hole as wide as l
        if mu("D3"):
            big *= 1e-30
        ok &= k["rh"][0] == k["rh"][1] and k["E"][0] == k["E"][1] and big > 1e20 * BITS
        out.append((a, E, big, a / ELL[i], big / BITS))
    lg = k["large"]
    ok &= near(lg[0], 0.5**0.5, 1e-12) and near(lg[1], 2**0.5, 1e-12)
    return ok, ("radius %.3g, %.3g m, E %.3g, %.3g J: the same there. Large holes begin at %.1e, %.1e bits, %.0e, %.0e "
                "persons; there %.2f of the size, %.2f of the energy; ours is %.1e, %.1e of l" % (
                    out[0][0], out[1][0], out[0][1], out[1][1], out[0][2], out[1][2], out[0][4], out[1][4], *lg,
                    out[0][3], out[1][3]))


# --------------------------------------------------------------------------- D4 side by side both read one strength
def two(p, l1, l2, D):
    """what a weight on plane 1 or 2 does to plane 1 or 2, at wave number p: bent bulk outside, unbent between"""
    out = [p * kv(1, p * x) / kv(2, p * x) for x in (l1, l2)]
    c, d = p / math.tanh(p * D), p / math.sinh(p * D)
    return np.linalg.inv(np.array([[out[0] + c, -d], [-d, out[1] + c]]))


def d4():
    """units l = 1; ours outside bends with 1, theirs with 2; a lone plane: 1/(l p^2)"""
    l2, D = 2.0, 1e-6
    far = two(1e-3, 1.0, l2, D) * 1e-6
    lone = 1e-6 / (2 * 1e-3 * kv(1, 1e-3) / kv(2, 1e-3))
    gap = [abs(two(p, 1.0, l2, D)[1, 1] / two(p, 1.0, l2, D)[0, 0] - 1) for p in (1e-3, 1, 100)]
    deep = math.log(2) / 2 if not mu("D4") else 1e-9       # e^(-2 y/l) = 1/2
    holes = [deep * ELL[i] / hole(i)[0] for i in (0, 1)]
    ok = near(far[0, 0], 2 / 3, 1e-4) and near(far[1, 1], far[0, 0], 1e-5) and near(lone, 1, 1e-4) and max(gap) < 1e-3
    ok &= near(far[0, 1], far[0, 0], 1e-5) and 2e7 < holes[0] < 3e7 and 1.6e10 < holes[1] < 1.8e10
    return ok, ("planes a hair apart, push 1 and 1/2: ours reads %.4f, theirs %.4f of what ours reads alone "
                "(theirs alone 0.5); one strength, off by %.0e at most; half of ours lies %.3f l down, %.1e, %.1e "
                "holes" % (
                    far[0, 0], far[1, 1], max(gap), deep, *holes))


# ------------------------------------------------------------------- D5 one hole between two planes that push unlike
def sheet(T0, P, R1=250.0):
    """a thin plane with lines P that ends on the hole's face at latitude T0.
    Weight 4 pi s int H sqrt(1 + f R^2 T'^2) dR, H^2 = R^4 cos^4 T + P^2, f = 1 - 1/R^2.
    Gives its height far off and the draw on it"""
    def rhs(R, y):
        T, m = y
        f, h2, k = 1 - 1 / R**2, R**4 * math.cos(T)**4 + P * P, -2 * R**4 * math.cos(T)**3 * math.sin(T)
        rt = math.sqrt(max(h2 * f * R * R - m * m, 1e-300))
        return [m / (math.sqrt(f) * R * rt), k * math.sqrt(f) * R / rt]
    x, h2 = 1e-6, math.cos(T0)**4 + P * P
    Tp = -math.cos(T0)**3 * math.sin(T0) / h2
    y = solve_ivp(rhs, (1 + x, R1), [T0 + Tp * x, math.sqrt(h2) * 2 * x * Tp], rtol=1e-8, atol=1e-11).y[:, -1]
    T, Tp = y[0], rhs(R1, y)[0]
    co, si = math.cos(T), math.sin(T)
    q = (R1 * co)**2 * (si + R1 * co * Tp) / (co - R1 * si * Tp)
    return R1 * si + q / (R1 * co), 4 * math.pi * q


class Plane:
    """height and draw against the ending latitude, up to where the lines at the face reach the snap"""

    def __init__(s, P, snap=1.4, n=14):
        s.ok = P < snap
        if s.ok:
            s.top = math.acos(math.sqrt(P / snap))
            u = np.linspace(0, 1, n + 1)
            q = np.array([(0.0, 0.0)] + [sheet(k * s.top, P) for k in u[1:]])
            s.h, s.F = PchipInterpolator(u, q[:, 0]), PchipInterpolator(u, q[:, 1])


def between(P, push, light, snap=1.4):
    """widest rest of the two planes with the hole drawn from both sides and held; P: our lines, our plane's measure"""
    a, b = Plane(P, snap), Plane(P / math.sqrt(push * light) if not mu("D5") else P, snap)
    if not (a.ok and b.ok):
        return None
    best = None
    for u in np.linspace(0.05, 1, 96):
        f = float(a.F(u))
        w = np.linspace(0, 1, 201)
        g = push * b.F(w) - f
        for k in np.nonzero(g[:-1] * g[1:] <= 0)[0]:
            v = brentq(lambda z: push * float(b.F(z)) - f, w[k], w[k + 1])
            da, db = float(a.h(u, 1)), float(b.h(v, 1))
            if f <= 0 or da <= 0 or db <= 0:
                continue
            hold = float(a.F(u, 1)) / da + push * float(b.F(v, 1)) / db
            D = float(a.h(u) + b.h(v))
            if hold > 0 and (best is None or D > best["D"]):
                best = dict(D=D, F=f, hold=hold, off=float(b.h(v) - a.h(u)) / 2, miss=abs(u * a.top - v * b.top))
    return best


GRID = (0.6, 0.63, 0.66, 0.68, 0.695, 0.73, 0.77, 0.8, 0.85, 0.9, 0.95, 0.985, 1.1, 1.2, 1.3, 1.39)   # from K9's 0.6 up
CASES = {"like": (1, 1), "push half": (0.5, 1), "push and light half": (0.5, 0.5)}


def d5():
    out, txt = {}, []
    for name, (s, l) in CASES.items():
        rows = {P: between(P, s, l) for P in GRID if P / math.sqrt(s * l) < 1.4}
        rows = {P: r for P, r in rows.items() if r}
        out[name] = rows
        top = max(rows, key=lambda P: rows[P]["D"])
        r = rows[top]
        txt.append("%s: lines %.2f to %.2f, widest rest %.2f c (at %.2f), draw %.1f to %.1f s c^2, hole off "
                   "the middle by %.2f to %.2f c (+: nearer theirs), opposite spot missed by %.2f to %.2f; at 4.2 a it "
                   "weighs %.1f E" % (
                       name, min(rows), max(rows), r["D"], top, min(x["F"] for x in rows.values()),
                       max(x["F"] for x in rows.values()), 0 - max(x["off"] for x in rows.values()),
                       0 - min(x["off"] for x in rows.values()), min(x["miss"] for x in rows.values()),
                       max(x["miss"] for x in rows.values()), (4.2 / r["D"])**2))
    W = {n: max(r["D"] for r in o.values()) for n, o in out.items()}
    alt = []
    for sn in (1.3, 1.5):
        alt.append([max((x["D"] for x in (between(P, 0.5, l, sn) for P in (0.6, 0.63, 0.66, 0.68, 0.7)) if x), default=0)
                    for l in (1, 0.5)])
    ok = 1.95 < W["like"] < 2.06 and 1.6 < W["push half"] < 1.9 and 1.2 < W["push and light half"] < 1.75
    ok &= max(out["push half"]) < 0.99 and max(out["push and light half"]) <= 0.70
    ok &= max(abs(r["off"]) for r in out["like"].values()) < 1e-6
    return ok, "; ".join(txt) + "; if lines snap at 1.3 or 1.5 the widest rests are %s" % (
        " or ".join("%.2f and %.2f" % tuple(a) for a in alt))


# ----------------------------------------------------------------------------------------------- D6 lines, one for one
def d6():
    """count: whole charges, kept through the hole.  Field over the plane's own scale: b^2 = line^2/(light x push)"""
    n = []
    for i in (0, 1):
        s = 3 * C**4 / (8 * math.pi * G * ELL[i]**2)
        n.append(math.sqrt(MU0 * s) * 4 * math.pi * hole(i)[0]**2 / QM)
    e = {k: math.sqrt(l) for k, l in (("light ours", 1), ("light half", 0.5))}      # their electric charge over ours
    whole = {k: (1 / v) * v for k, v in e.items()}          # a line of h/e_n and a charge e_n: one turn of the phase
    if mu("D6"):
        whole["light half"] = 1 / e["light half"]
    b = {k: 1 / math.sqrt(0.5 * v * v) for k, v in e.items()}
    ok = all(near(w, 1, 1e-12) for w in whole.values()) and near(b["light ours"], 2**0.5, 1e-9)
    ok &= near(b["light half"], 2, 1e-9) and 1.3e9 < n[0] < 1.5e9 and 5e7 < n[1] < 6.5e7
    return ok, ("one line is one whole line to them in both readings (%s); b there is %.2f or %.2f times ours; P = 1 is "
                "%.2e, %.2e lines; each line's energy %s of ours" % (
                    ", ".join("%.0f" % v for v in whole.values()), b["light ours"], b["light half"], *n,
                    ", ".join("%.0f" % (1 / v**2) for v in e.values())))


# ----------------------------------------------------------------------------------- D7 what the flip does to the index
def d7():
    """the flip turns signs: (first, last, neutrons, electrons, gravity) to (-last, -first, ...), amounts kept"""
    ep = rec("eight_positions")
    flip = lambda v: (-v[1], -v[0], *v[2:]) if not mu("D7") else (-v[1], -v[0], *v[2:4], -v[4])
    e = ep.EIGHT
    twice = all(flip(flip(v)) == v for v in e.values())
    far = flip(e["d"])
    asked = ep.index()[0][1]
    ok = twice and flip(e["x"]) == e["c"] and flip(e["c"]) == e["x"] and far not in e.values() and far in asked
    ok &= far[4] == e["d"][4] and all(flip(v)[4] == v[4] for v in e.values()) and 0.5 * 0.5 != 1
    return ok, ("x(n) goes to c(n) and back; d(n) goes to %s, no position of ours, one of the %d that the index asks "
                "for (antimatter with half our gravity); no flip changes gravity, light or a count; halved twice is a "
                "quarter, turned twice is nothing" % (far, len(asked)))


# ----------------------------------------------------------------------------------- D8 is their light ours, or half?
def d8():
    oc, tt, ep = rec("open_copy_761"), rec("three_tables"), rec("eight_positions")
    one, both = oc.plane(0.25, 1.0), oc.plane(0.25, 0.5 if not mu("D8") else 1.0)
    d = tt.Drop(tt.table()[0])
    q = 1 / one[1]
    whole = [len(ep.lasting(d, range(3, 121), v)) for v in (1.0, q)]
    old = [sum(d.lasts(z, v, lead=False) for z in range(3, 121)) for v in (1.0, q)]
    step = [2.2246 - 1.293 - (1 - q) * w - 0.511 for w in (1.0, 0.76)]
    st = oc.strong(q)
    ok = np.allclose(one, (2, 2)) and np.allclose(both, (2, 1)) and whole[1] == 118 and whole[0] < 90 and st < 1e-3
    ok &= step[0] < 0 < step[1]
    return ok, ("one number changed: l %.0f, plane %.0f times as thick, light %.2f; two changed: %.0f, %.0f, light "
                "ours. Of elements 3 to 120, %d are as firm as lead with our light, %d with half (%d, %d outlive ten "
                "billion years). Two protons joined pay %.2f to %.2f MeV there (0.42 here). If the strong force thins "
                "alike its scale falls to %.0e" % (*one, q, *both, *whole, *old, *step, st))


# ------------------------------------------------------------------------------------------------------- D9 the body
def d9():
    """atoms: size 1/q, bonds q^2, times 1/q^2, density q^3, strength q^5; planet like ours pulls g"""
    out, ok = {}, True
    for name, q in (("light ours", 1.0), ("light half", 0.5)):
        g = 0.5
        stress = q**3 * g / q                               # density x pull x height
        o = dict(size=1 / q, warmth=310 * q * q if not mu("D9") else 310 * q, bonds=q * q, slower=1 / q**2,
                 bears=q**5 / stress, scale=70 * g)
        out[name] = o
    ok = out["light ours"]["warmth"] == 310 and near(out["light half"]["warmth"], 77.5, 1e-9)
    ok &= near(out["light ours"]["bears"], 2, 1e-9) and near(out["light half"]["bears"], 0.25, 1e-9)
    return ok, "; ".join("%s: %s" % (n, ", ".join("%s %.3g" % v for v in o.items())) for n, o in out.items())


# ------------------------------------------------------------------------------------------- D10 what can take up E
def d10():
    """hard light in water: 1/length = n (28/9) r_e^2 alpha sum Z(Z+1) ln(184/Z^(1/3)); no grain of N by"""
    def stop(q, i):
        re, al, nn = 2.8179e-15 * q, q / 137.036, 3.3428e28 * q**3
        x = sum(k * z * (z + 1) * math.log(184.15 / q / z**(1 / 3)) for z, k in ((1, 2), (8, 1)))
        mean = 1 / (nn * 28 / 9 * al * re**2 * x)
        E, grain = hole(i)[1], hole(i)[3]
        return mean, mean * math.log(E / grain)
    a, b = stop(1, 0), stop(0.5 if not mu("D10") else 1, 0)
    bonds = [[1.1947e10 * q * q / hole(i)[1] for i in (0, 1)] for q in (1, 0.5)]
    nuc = [1.1e16 / hole(i)[1] for i in (0, 1)]
    ok = 0.4 < a[0] < 0.55 and 25 < a[1] < 35 and 45 < b[1] / a[1] < 64 and max(nuc) < 0.02
    return ok, ("light goes %.2f m in water, %.0f m stop all; at half light %.0f m, %.0f m, %.0f times as thick; all "
                "bonds of a body bind %.0e, %.0e of E, there %.0e, %.0e; building nuclei anew %.0e, %.2f" % (
                    a[0], a[1], b[0], b[1], b[1] / a[1], *bonds[0], *bonds[1], *nuc))


# --------------------------------------------------------------------------------------------------- D11 their rivals
def d11():
    """the bluest grain that two nucleons at rest can give, against the README's grain by their measures"""
    f = 2**0.5 if not mu("D11") else 1.0
    r = [hole(i)[3] / EV / 1e9 / 0.938272 for i in (0, 1)]
    ok = r[0] > 20 and 1.0 < r[1] < 1.05 and r[1] * f > 1.4
    return ok, "grain over the bluest of a pair: %.1f, %.3f (own bend); %.1f, %.2f (deeper or lighter)" % (
        *r, r[0] * f, r[1] * f)


# ---------------------------------------------------------------------------------------- D12 chance, and the mimicry
def d12():
    ep = rec("eight_positions")
    nats = []
    for i in (0, 1):
        for side in (0, 1):
            a = hole(i)[4]["rh"][side]
            g5 = G * ELL[i] * (1 if not (mu("D12") and side) else 0.5)
            nats.append(math.pi**2 * a**3 * C**3 / (2 * g5 * HB))
    mim = ep.share()[0]
    ok = all(near(n / math.log(2), BITS, 1e-3) for n in nats) and mim["d"] == 0
    return ok, "odds 10^-(%.2g) from both sides, both sizes; bits by trading what differs, an atom: d %.0f, c %.2f" % (
        nats[0] / math.log(10), mim["d"], mim["c"])


# ----------------------------------------------------------------- D13 the README's light goes over into weaker light
def d13():
    """light's strength steps by q along the way over a width w (in units of 1/k): share turned back"""
    def back(w, q=0.5):
        z = 1 / q if not mu("D13") else 1.0
        L = 12 * w + 8
        n = lambda x: 1 + (z - 1) * 0.5 * (1 + math.tanh(x / w))       # the field's weight 1/e^2
        s = solve_ivp(lambda x, y: [y[1] / n(x), -n(x) * y[0]], (L, -L), [1 + 0j, 1j * n(L)], rtol=1e-9, atol=1e-11)
        A, B = s.y[0, -1], s.y[1, -1] / n(-L)
        return abs(A + 1j * B)**2 / abs(A - 1j * B)**2
    v = [back(w) for w in (0.02, 0.3, 1.0, 2.0)]
    ok = near(v[0], 1 / 9, 0.02) and v[1] > v[2] > v[3]
    return ok, "turned back at a step to half our light: sharp %.3f (1/9), over 0.3, 1, 2 wave widths %.3f, %.1e, " \
        "%.1e; a step of the push alone: none" % tuple(v)


# -------------------------------------------------------------------------------------- D14 what lands, what bits ask
def d14():
    """what N bits ask for there over here, against how much E counts for there"""
    big, small = 2**0.5, 1.0
    rows = {"own bend, small hole": (1.0, small), "own bend, large hole": (1.0, big),
            "deeper, large hole": (2**0.5, big), "deeper, small hole": (2**0.5, small)}
    if mu("D14"):
        rows["deeper, large hole"] = (1.0, big)
    even = [k for k, (x, y) in rows.items() if near(x, y, 1e-12)]
    m = [hole(i)[1] / (70 * C * C) for i in (0, 1)]
    left = [1 - 1.1e16 / hole(i)[1] for i in (0, 1)]
    ok = even == ["own bend, small hole", "deeper, large hole"] and near(m[0], 2.45, 0.02) and near(m[1], 0.097, 0.02)
    return ok, ("comes out even in: %s; E over the body's m c^2 %.2f, %.3f, by their measures up to %.2f, %.3f; left "
                "over %.4f, %.3f of E at the least; %.0f, %.0f megatons" % (
                    ", ".join(even), *m, m[0] * 2**0.5, m[1] * 2**0.5, *left, *(hole(i)[1] / 4.184e15 for i in (0, 1))))


# ------------------------------------------------------------------------------------------- D15 their clocks and light
def d15():
    r = []
    for i in (0, 1):
        a, E, clock, grain, _ = hole(i)
        t = WRITE[i] * clock
        r.append((t, E / t, grain / EV / 1e9, 2 * a, t / 2**0.5, 2 * E / t if not mu("D15") else E / t,
                  2**0.5 * grain / EV / 1e9))
    ok = all(near(x[4] * x[5], 2**0.5 * x[0] * x[1], 1e-9) for x in r) and 600 < r[0][0] < 650
    return ok, ("own bend: %.0f s, %.1f h; %.1e, %.1e W; %.0f, %.2f GeV a grain; spot %.1e, %.1e m. Else: %.0f s, "
                "%.1f h; %.1e, %.1e W; %.0f, %.2f GeV; spot %.1e, %.1e m" % (
                    r[0][0], r[1][0] / 3600, r[0][1], r[1][1], r[0][2], r[1][2], r[0][3], r[1][3], r[0][4],
                    r[1][4] / 3600, r[0][5], r[1][5], r[0][6], r[1][6], r[0][3] / 2**0.5, r[1][3] / 2**0.5))


# ------------------------------------------------------------------------------------------------------ D16 the files
KEYS = ("differs carried before lines light not_theirs chance must_be flip names body rest place stay bar story").split()
VERD = {"by itself", "needs a change", "barred", "no difference", "not known"}
LAB = {"exact", "computed", "estimate", "READ", "deduced", "assumed"}


def d16():
    bad, n = [], 0
    for f in ("SHEET-d.tsv", "SHEET-d-half.tsv"):
        rows = [x.rstrip("\n").split("\t") for x in open(os.path.join(HERE, f), encoding="utf-8")]
        if [r[1] for r in rows[1:]] != KEYS or [r[0] for r in rows[1:]] != [str(k) for k in range(1, 17)]:
            bad.append(f + " lines")
        for r in rows[1:]:
            cap = 25 if r[1] != "story" else 40
            if len(r) != 8 or len(r[2].split()) > (cap if not mu("D16") else 5):
                bad.append("%s %s words %d cells %d" % (f, r[1], len(r[2].split()), len(r)))
            elif r[5] not in VERD or not set(re.split(r", |; ", r[6])) <= LAB:
                bad.append("%s %s verdict or label" % (f, r[1]))
            n += 1
    page = open(os.path.join(HERE, "D-800.md"), encoding="utf-8").read().split("\n")
    page = page[:-1] if page[-1] == "" else page
    if len(page) > 90 or max(map(len, page)) > 120:
        bad.append("page %d lines, %d wide" % (len(page), max(map(len, page))))
    return not bad, "%d sheet lines, page %d lines, widest %d%s" % (n, len(page), max(map(len, page)),
                                                                   "; " + "; ".join(bad[:6]) if bad else "")


CHECKS = [d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15, d16]


def main():
    global MUT
    t0 = time.time()
    if "--mutants" in sys.argv:
        missed = 0
        for f in CHECKS:
            MUT = f.__name__.upper()
            try:
                caught = not f()[0]
            except (ValueError, ZeroDivisionError, IndexError, TypeError):
                caught = True
            missed += not caught
            print("%-4s mutant %s" % (MUT, "caught" if caught else "MISSED"))
        MUT = None
        print("%d of %d mutants caught, %.0f s" % (len(CHECKS) - missed, len(CHECKS), time.time() - t0))
        return 1 if missed else 0
    bad = 0
    for f in CHECKS:
        ok, text = f()
        bad += not ok
        print("%-4s%s  %s" % (f.__name__.upper(), "ok " if ok else "BAD", text))
    print("%d of %d checks pass, %.0f s" % (len(CHECKS) - bad, len(CHECKS), time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
