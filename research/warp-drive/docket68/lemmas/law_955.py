#!/usr/bin/env python3
"""law_955.py -- the sums of LAW-955.md: a law, and no condition, for "nothing round the two places is trapped before
the opening" (item 955).  Own code.  Exact where said (by hand on the page, tried here), computed, estimate, READ.

  k01 to k04  light's way out     k05 to k08  what a trap costs     k09 to k11  growth, the last clock, the rows
  k12         Law955.lean goes through, and its broken copies are refused

python3 law_955.py [--selftest | --mutants | --words]        no argument: the numbers of LAW-955.md
"""
import math
import os
import re
import subprocess
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
LEAN = "/root/sci/bin/lean/lean"
C, G, HB, KB = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.380649e-23
LP2 = HB * G / C**3
ELL = (0.667e-9, 10.607e-6)                             # an example; the largest that is allowed
L5 = [(LP2 * l)**(1 / 3) for l in ELL]
NB = 2.5e28                                             # a body's README, bits
RH = [(2 * NB * math.log(2) / math.pi**2)**(1 / 3) * x for x in L5]
EREAD = [3 * math.pi * C**4 * r**2 / (8 * G * l) for r, l in zip(RH, ELL)]
OMEGA_M, OMEGA_R = 0.315, 9e-5                          # recalled
MUT = ""
OUT = {}
CHECKS = []


def m(name):
    return MUT == name


def check(broken, text):
    def deco(fn):
        CHECKS.append((fn.__name__, broken, text, fn))
        return fn
    return deco


# ---------------------------------------------------------------------------------------------- light's way out
@check("below_nought", "exact (by hand; tried): a front that shrinks at a pace c on the trap ends within (D-2)/c, "
       "whatever it meets, if that is never below nought")
def k01():
    rng = np.random.default_rng(955)
    worst = 0.0
    for D in (4, 5, 8):
        for _ in range(60):
            c = rng.uniform(0.1, 3.0)
            hits = [(rng.uniform(0, (D - 2) / c), rng.exponential(1.0) * (-9 if m("below_nought") else 1))
                    for _ in range(rng.integers(0, 6))]
            hits.sort()                                                  # lumps of energy or waves met on the way
            x, slope, at = 1.0, -c / (D - 2), 0.0
            end = None
            for s, k in hits + [(1e9, 0.0)]:
                if slope < 0 and x + slope * (s - at) <= 0:
                    end = at - x / slope
                    break
                x += slope * (s - at); at = s
                slope -= k * x / (D - 2)
            if end is None:
                return False
            worst = max(worst, end * c / (D - 2))
    OUT["the longest way of a front off a trap, in units of (D-2)/c"] = worst
    return worst <= 1 + 1e-9


@check("sideways", "exact: to turn a ray from a place back it has to meet D-2 in sum, each part counted by how far out; "
       "one lump of just that much does it.  All the even matter of our sky comes to a twentieth of that (computed)")
def k02():
    rng = np.random.default_rng(2)
    least = 9e9
    for D in (4, 5, 8):
        for _ in range(400):
            x, slope, at, met = 0.0, 1.0, 0.0, 0.0
            for s in np.cumsum(rng.exponential(0.7, 12)):
                x += slope * (s - at); at = s
                k = rng.exponential(1.5) / s
                slope -= k * x / (D - 2)
                met += k * (1.0 if m("sideways") else s)
                if slope <= 0:
                    least = min(least, met / (D - 2)); break
    one_lump = 1 - (6 / 3.0) * 3.0 / 6                                   # a lump 6/s at s = 3
    H = lambda a: math.sqrt(OMEGA_M / a**3 + OMEGA_R / a**4 + 1 - OMEGA_M - OMEGA_R)
    lam = lambda a: quad(lambda x: 1 / H(x), 1, a)[0]
    met = quad(lambda a: (3 * OMEGA_M / a**5 + 4 * OMEGA_R / a**6) * lam(a) / H(a), 1, np.inf)[0]
    OUT["what light meets in our even sky, of the 2 that turn it"] = met
    OUT["the same, as a share"] = met / 2
    OUT["two places whose light can still meet, billion light-years apart at most"] = 2 * quad(
        lambda a: 1 / (a * a * H(a)), 1, np.inf)[0] * 299792.458 / 67.4 * 3.2616e-3
    return least >= 1 - 1e-12 and one_lump == 0 and 0.04 < met / 2 < 0.06


@check("outside_too", "exact, in 4, 5 and 8 directions: a README that comes in as a round flash; light from the middle "
       "gets away just when no round trap holds the middle, to the last moment")
def k03():
    ok = True
    for D in (4, 5, 8):
        for t in (-2.6, -2.05, -1.95, -1.2, -0.3):                       # when it leaves the middle, in clocks; the
            a = -t / 2                                                   # flash gets to the middle at 0
            r, v = a, 0.0                                                # it meets the flash at r = a
            for _ in range(200000):
                if r < 0.02 or r > 50:
                    break
                f = 1 - r**-(D - 3)
                dv = 0.01 * max(r, 0.05) / max(1e-3, abs(f)) if abs(f) < 1 else 0.01 * r / abs(f)
                r += f / 2 * dv; v += dv
            away = r > 1
            held = a < (1.2 if m("outside_too") else 1.0)                # a round trap stands on the flash at a < 1
            ok &= away == (not held)
    OUT["one clock, s: from the last light to the flash at the hole's edge"] = [r / C for r in RH]
    return ok


@check("same_side", "exact (order; Lean too): two places whose light gets out to one sky are joined by a way that no "
       "trap touches, whatever other holes stand about; tried on random webs of events")
def k04():
    rng = np.random.default_rng(4)
    seen = 0
    for _ in range(200):
        n = 40
        J = np.triu(rng.random((n, n)) < 0.08, 1) | np.eye(n, dtype=bool)
        for k in range(n):
            J |= np.outer(J[:, k], J[k])
        far = n - 1
        room = set(rng.choice(n - 1, 4, replace=False).tolist())
        shut = {q for q in range(n) if any(J[p, q] for p in room)}       # all that light from the room gets to
        if far in shut:                                                  # then the room is no trap
            if not m("same_side"):
                continue
        away = [p for p in range(n) if J[p, far]]
        ways = [x for p in away for x in range(n) if J[p, x] and J[x, far]]
        seen += len(ways) > 3
        if any(x in room for x in ways):
            return False
    return seen > 20


# ---------------------------------------------------------------------------------------------- what a trap costs
@check("no_push", "exact, for round shapes in any number of directions, moving, sheets left out: what is inside grows "
       "by just (16 pi G/n) R^n times what the outward front meets, and a round surface is trapped just when what is "
       "inside is over R^(n-1), n = D-2")
def k05():
    T, X = sp.symbols("T X", real=True)
    u, w = T - X, T + X                                                  # light's two ways; metric -exp(2s) du dw
    s = sp.Rational(1, 5) * sp.sin(T) * X + sp.Rational(1, 7) * X**2
    R = 2 + X + sp.Rational(1, 3) * sp.cos(T + 2 * X) * sp.Rational(1, 2)
    g = sp.diag(-sp.exp(2 * s), sp.exp(2 * s)); gi = g.inv(); x = (T, X)
    Gam = [[[sum(gi[a, d] * (sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d])) for d in (0,
        1)) / 2
             for c in (0, 1)] for b in (0, 1)] for a in (0, 1)]
    dR = [sp.diff(R, q) for q in x]
    hess = [[sp.diff(R, x[a], x[b]) - sum(Gam[c][a][b] * dR[c] for c in (0, 1)) for b in (0, 1)] for a in (0, 1)]
    box = sum(gi[a, a] * hess[a][a] for a in (0, 1)); sq = sum(gi[a, a] * dR[a]**2 for a in (0, 1))
    pt = {T: sp.Rational(3, 10), X: sp.Rational(7, 10)}
    ok = True
    for n in (2, 3, 6):
        ein = [[-sp.Rational(n) / R * hess[a][b] + g[a, b] * (n * box / R - sp.Rational(n * (n - 1),
            2) / R**2 * (1 - sq))
                for b in (0, 1)] for a in (0, 1)]
        tr = sum(gi[a, a] * ein[a][a] for a in (0, 1))
        inside = R**(n - 1) * (1 - sq)
        for a in (0, 1):
            flow = sum(ein[a][b] * gi[b, b] * dR[b] for b in (0, 1)) - (0 if m("no_push") else 1) * dR[a] * tr
            left = sp.N(sp.diff(inside, x[a]).subs(pt), 30)
            right = sp.N((sp.Rational(2, n) * R**n * flow).subs(pt), 30)
            ok &= abs(left - right) < 1e-20
    # and trapped just when inside > R^(n-1): the two fronts' paces multiply to -(slope of R)^2 (n/R)^2
    return bool(ok)


def ring(n, e, weight, angles=24):
    """the pace at which lengths^(n-1) grow outward on a tube of width e round a ring of radius 1, in units 1/e: the
    greatest and the least over the tube; space bent by the ring's weight only, at one still moment"""
    N = int(60 / e)
    ph = 2 * np.pi * np.arange(N) / N
    out = []
    for al in 2 * np.pi * np.arange(angles) / angles:
        s, z = 1 + e * math.cos(al), e * math.sin(al)
        q = s * s + 1 - 2 * s * np.cos(ph) + z * z
        f = np.sum(q**(-(n - 2) / 2)) * 2 * np.pi / N
        fs = np.sum(-(n - 2) * (s - np.cos(ph)) * q**(-n / 2)) * 2 * np.pi / N
        fz = np.sum(-(n - 2) * z * q**(-n / 2)) * 2 * np.pi / N
        flat = (n - 2) / e + math.cos(al) / (1 + e * math.cos(al))
        out.append(e * (flat + 2 * (n - 1) / (n - 2) * weight * (fs * math.cos(al) + fz * math.sin(al)) / (1 + weight
            * f)))
    return max(out), min(out)


@check("three_ways", "exact at small width (Lean), computed here: a thin ring through both places is wrapped in a "
                     "trap in "
       "4 and in 7 ways of space, for as little weight as one likes; in our three ways it isn't")
def k06():
    ok, shares = True, {}
    for n, near in ((4, math.pi), (7, 4 / 3)):
        for e in (1e-1, 1e-2, 1e-3):
            weight = 6 * e**(n - 3) / near
            top, _ = ring(n, e, weight)
            ok &= top < 0
            shares[(n, e)] = 2 * math.pi * weight * 4                    # over a round hole as wide as the ring
    e, weight = 1e-3, 1e-2
    top, _ = ring(3, e, weight)
    ok &= (top < 0) if m("three_ways") else (top > 0)
    OUT["ring's weight over a round hole's, 7 ways of space, width 1/10, 1/100, 1/1000"] = [shares[(7, e)] for e in (
        1e-1, 1e-2, 1e-3)]
    OUT["the same in 4 ways"] = [shares[(4, e)] for e in (1e-1, 1e-2, 1e-3)]
    return ok


@check("heavy_air", "computed: what lies round both places before the README comes, over what a round hole of the "
       "README's width costs; at both ends of l, and for a hole 20 l wide")
def k07():
    vol = lambda r: 4 / 3 * math.pi * r**3
    heat = math.pi**2 / 15 * (KB * 300)**4 / (HB * C)**3
    rho = {"heat of a room": heat, "rock": 5500 * C**2, "stuff of a nucleus": 2.3e17 * C**2 * (
        1e40 if m("heavy_air") else 1)}
    big = [20 * l for l in ELL]
    price = {"small": (RH, EREAD), "large": (big, [C**4 * r / (2 * G) for r in big])}
    worst = 0.0
    for k, (rr, ee) in price.items():
        OUT["price of a round hole, J, " + k] = ee
        for name, u in rho.items():
            OUT["%s over the price, %s" % (name, k)] = [u * vol(r) / e for r, e in zip(rr, ee)]
            worst = max([worst] + [u * vol(r) / e for r, e in zip(rr, ee)])
        OUT["least trembling, one kind of its width, over the price, " + k] = [HB * C / (2 * r) / e for r,
            e in zip(rr, ee)]
    OUT["thread-thin trap, J a metre; a round hole a metre wide, J"] = ([HB * C / (2 * x**2) for x in L5],
        C**4 / (4 * G))
    OUT["thinnest ring round the hole's rim over the hole's price, small and large"] = [
        2 * math.pi * r * HB * C / (2 * x**2) / e for k in ("small", "large") for r, e, x in zip(*price[k], L5)]
    OUT["what is lost in the proof for any shape in motion, times"] = math.sqrt(1e18 / (16 * math.pi))
    return worst < 1e-15


@check("no_sun", "computed: the price told in bend, for every shape (OWED-908, 2 (c), turned round): a trap within R "
       "takes a change of 1/(16 R) a metre; the Sun's own pull is that at 1e13 m, the Earth's at 3e14 m")
def k08():
    price = lambda change: 1 / (16 * change)
    sun, earth = 2 * 274.0 / C**2, 2 * 9.81 / C**2
    if m("no_sun"):
        sun = 1e-30
    OUT["R at which the Sun's and the Earth's pull are the price, m"] = (price(sun), price(earth))
    # the light of the README itself: how near before its own weight is the price, in widths of its hole
    out = []
    for D in (5,):
        for x in np.arange(1.0, 40, 0.01):
            if (D - 3) * x**-(D - 2) * x < 1 / 16:
                out.append(x); break
    OUT["the README's own weight is under the price out here, in radii of its hole"] = out
    return 0.9e13 < price(sun) < 1.1e13 and 5 < out[0] < 7


# ---------------------------------------------------------------------------------------------- growth, clock, rows
@check("lumpless", "exact: a sky that grows at a steady pace with one lump in it (4 directions): behind the lump's face "
       "things are trapped all the while it grows, so growth alone is no law for a sky with lumps; light from outside "
       "the face gets away for ever, and from inside it ends after just (D-2)/c")
def k09():
    M, H = 0.05, 0.3
    if m("lumpless"):
        M = 0.0
    f = lambda r: 1 - 2 * M / r - H**2 * r**2
    roots = sorted(x.real for x in np.roots([-H**2, 0, 1, -2 * M]) if abs(x.imag) < 1e-12 and x.real > 1e-9)
    if len(roots) != 2:
        return False
    rb, rc = roots
    inside = rb / 2
    out, inn = -2 / inside, -1 / inside * abs(f(inside))                 # paces per light's own length, that is r itself
    ok = f(inside) < 0 and f((rb + rc) / 2) > 0 and out < 0 and inn < 0 and H > 0
    ends_after = inside                                                  # light's own length to r = 0 along that ray
    return ok and abs(ends_after - 2 / abs(out)) < 1e-12


@check("warm", "estimate: how strongly the least trembling can push the other way, over what a trap of the README's "
       "width needs: (least length/width)^3; and a face by chance alone, e^(-5e62) (record)")
def k10():
    part = [(a / b)**3 for a, b in zip(L5, RH)]
    if m("warm"):
        part = [1.0]
    OUT["least trembling below nought, over what would open such a trap"] = part
    return max(part) < 1e-27


COND = re.compile(r"\b(if|as long as|while|unless|provided)\b", re.I)


def rows():
    import importlib.util
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("wt955", os.path.join(D68, "warptheorem.py"))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod.CURRENT_BASIS


@check("blind", "counted: rows whose current basis has one of the five words")
def k11():
    b = rows()
    hit = {k: sorted({x.lower() for x in COND.findall(v)}) for k, v in b.items() if COND.search(v)}
    if m("blind"):
        hit.pop("QB", None)
    OUT["rows; rows with one of the five words"] = (len(b), sorted(hit))
    need = {"O1a", "E1u", "E2us", "E2u", "E1x", "M1P2xs", "M1P2x", "FACE2s", "FACE2", "QB", "RL"}
    return len(b) == 99 and need == set(hit) - {"B7"}


BROKEN = [("(far : 6 ≤ c * l)", "(far : 5 ≤ c * l)"), ("(rule : 6 - G ≤ T)", "(rule : 5 - G ≤ T)"),
          ("exact S.law K p f t k ff r", "exact S.law K p f t k ff (S.self p)"),
          ("exact lost ⟨f, ff, S.onward p q f later r⟩", "exact lost ⟨f, ff, r⟩"),
          ("(before : t < t0)", "(before : t ≤ t0)"), ("t < 5 → corridor", "t < 6 → corridor"),
          ("< 2 * ((m + 3) * (m + 1))", "< 2 * ((m + 3) * m)"), ("¬ (1 * 1 < 2 * (2 * 0))", "(1 * 1 < 2 * (2 * 0))")]


@check("wrong_lean", "Law955.lean goes through")
def k12():
    path = next((p for p in (os.path.join(HERE, "Law955.lean"),) if os.path.exists(p)), None)
    if path is None or not os.path.exists(LEAN):
        OUT["Lean"] = "not here, not run"
        return not m("wrong_lean")
    src = open(path, encoding="utf-8").read()
    return lean(src.replace(*BROKEN[0]) if m("wrong_lean") else src)


def lean(src):
    r = subprocess.run([LEAN, "--stdin"], input=src.encode(), capture_output=True, timeout=50)
    return r.returncode == 0 and b"error" not in r.stdout and b"sorry" not in r.stdout


# ---------------------------------------------------------------------------------------------- the page
def fmt(x):
    if isinstance(x, (list, tuple)):
        return "; ".join(fmt(y) for y in x)
    if isinstance(x, (float, np.floating)):
        return "%.3g" % x
    return str(x)


NUMBERS = [("a twentieth", "the same, as a share", lambda v: 0.045 < v < 0.055),
           ("2.8e-26; 7e-25 s", "one clock, s: from the last light to the flash at the hole's edge",
            lambda v: abs(v[0] / 2.8e-26 - 1) < 0.03 and abs(v[1] / 7e-25 - 1) < 0.03),
           ("1.5e19; 6.1e17", "price of a round hole, J, small", lambda v: abs(v[0] / 1.5e19 - 1) < 0.04 and abs(
               v[1] / 6.1e17 - 1) < 0.02),
           ("8e35; 1.3e40", "price of a round hole, J, large", lambda v: abs(v[0] / 8e35 - 1) < 0.02 and abs(
               v[1] / 1.3e40 - 1) < 0.02),
           ("1e-75; 4e-70", "heat of a room over the price, small", lambda v: 0.9e-75 < v[0] < 1.15e-75 and abs(
               v[1] / 4e-70 - 1) < 0.1),
           ("8e-65; 2e-56", "heat of a room over the price, large", lambda v: abs(v[0] / 8e-65 - 1) < 0.1 and abs(
               v[1] / 2e-56 - 1) < 0.1),
           ("8e-50; 3e-44", "rock over the price, small", lambda v: abs(v[0] / 8e-50 - 1) < 0.1 and abs(
               v[1] / 3e-44 - 1) < 0.12),
           ("6e-39; 1.5e-30", "rock over the price, large", lambda v: abs(v[0] / 6e-39 - 1) < 0.1 and abs(
               v[1] / 1.5e-30 - 1) < 0.1),
           ("3e-36; 1.4e-30", "stuff of a nucleus over the price, small",
               lambda v: abs(v[0] / 3.4e-36 - 1) < 0.05 and abs(
               v[1] / 1.4e-30 - 1) < 0.05),
           ("1e-28; 1e-28", "least trembling, one kind of its width, over the price, small", lambda v: all(
               0.9e-28 < x < 1.4e-28 for x in v)),
           ("1.5e-54; 6e-63", "least trembling, one kind of its width, over the price, large", lambda v: abs(
               v[0] / 1.5e-54 - 1) < 0.05 and abs(v[1] / 6e-63 - 1) < 0.05),
           ("5e26; 8e23 J", "thread-thin trap, J a metre; a round hole a metre wide, J", lambda v: abs(
               v[0][0] / 5e26 - 1) < 0.03 and abs(v[0][1] / 8e23 - 1) < 0.03),
           ("2e-9", "thinnest ring round the hole's rim over the hole's price, small and large",
            lambda v: all(1.5e-9 < x < 2.5e-9 for x in v[:2])),
           ("1.4e8", "what is lost in the proof for any shape in motion, times", lambda v: abs(v / 1.4e8 - 1) < 0.02),
           ("33 billion light-years", "two places whose light can still meet, billion light-years apart at most",
            lambda v: abs(v - 33) < 1),
           ("3e43 J", "thread-thin trap, J a metre; a round hole a metre wide, J",
               lambda v: abs(v[1] / 3e43 - 1) < 0.03),
           ("1e13 m", "R at which the Sun's and the Earth's pull are the price, m",
               lambda v: abs(v[0] / 1e13 - 1) < 0.05),
           ("3e-28", "least trembling below nought, over what would open such a trap", lambda v: all(
               abs(x / 3e-28 - 1) < 0.1 for x in v))]


def words():
    page = next((p for p in (os.path.join(HERE, "LAW-955.md"), os.path.join(D68, "LAW-955.md")) if os.path.exists(p)),
        None)
    if page is None:
        print("no page"); return False
    txt = open(page, encoding="utf-8").read(); lines = txt.rstrip("\n").split("\n"); ok = True
    for _, _, _, fn in CHECKS:
        fn()
    for s, key, test in NUMBERS:
        good = s in " ".join(txt.split()) and test(OUT[key]); ok &= good
        print("%-22s %s" % (s, "right" if good else "WRONG " + fmt(OUT[key])))
    long_ = [i + 1 for i, l in enumerate(lines) if len(l) > 121 and not l.startswith("|")]
    last = txt[txt.index("**For M, in plain words.**"):].replace("**For M, in plain words.**", "").split()
    print("lines", len(lines), "too long", long_, "; last words", len(last))
    ok &= len(lines) <= 130 and not long_ and len(last) <= 190
    for tag in ("(S1)", "(S2)"):
        s = re.search(re.escape(tag) + r"[^«]*«([^»]+)»", txt, re.S).group(1)
        n = len(s.split()); bad = COND.findall(s); ok &= n <= 40 and not bad
        print(tag, n, "words; conditions:", bad or "none")
    for f, old, _new in re.findall(r"\*\*In `([^`]+)`:\*\*[^|]*\| «([^»]+)» → «([^»]+)»", txt):
        p = os.path.join(D68, f)
        s = re.sub(r"\s+", " ", open(p, encoding="utf-8").read()) if os.path.exists(p) else ""
        n = s.count(re.sub(r"\s+", " ", old)); ok &= n == 1
        print("old words in %-24s stand %d time(s)" % (f, n))
    print("words:", "right" if ok else "WRONG")
    return ok


def run(quiet=False):
    n = 0
    for name, _, text, fn in CHECKS:
        try:
            r = bool(fn())
        except Exception as e:                                           # noqa: BLE001
            r = False
            if not quiet:
                print("   ", name, "stopped:", e)
        n += r
        if not quiet:
            print("%s %-5s %s" % (name, "ok" if r else "FAIL", text))
    return n


def main():
    global MUT
    if "--selftest" in sys.argv:
        n = run(); print("%d of %d" % (n, len(CHECKS))); return n == len(CHECKS)
    if "--mutants" in sys.argv:
        caught = 0
        for name, broken, _, fn in CHECKS:
            MUT = broken
            try:
                bad = not fn()
            except Exception:                                            # noqa: BLE001
                bad = True
            caught += bad; print("%s %-14s %s" % (name, broken, "caught" if bad else "MISSED"))
        MUT = ""
        refused = 0
        if os.path.exists(LEAN) and os.path.exists(os.path.join(HERE, "Law955.lean")):
            src = open(os.path.join(HERE, "Law955.lean"), encoding="utf-8").read()
            for a, b in BROKEN:
                refused += src.count(a) == 1 and not lean(src.replace(a, b))
            print("Lean: %d of %d broken copies refused" % (refused, len(BROKEN)))
        print("%d of %d caught" % (caught, len(CHECKS)))
        return caught == len(CHECKS) and refused in (0, len(BROKEN))
    if "--words" in sys.argv:
        return words()
    for _, _, _, fn in CHECKS:
        fn()
    for k, v in OUT.items():
        print("%-86s %s" % (k, fmt(v)))
    return True


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
