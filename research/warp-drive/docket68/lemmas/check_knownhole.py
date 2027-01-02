#!/usr/bin/env python3
"""check_knownhole.py -- second reader of KNOWNHOLE-1017 (item 1017).  Own sums, h01 to h14, nothing taken from the page's program.
python3 check_knownhole.py [--selftest | --mutants]   numpy, scipy and sympy; seconds"""
import csv, math, os, sys
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp

PI, LN2 = math.pi, math.log(2)
C, G, HB, QE = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19
LP2, ELL, BODY, LESS, OUT = HB * G / C ** 3, (0.667e-9, 10.607e-6), 2.5e28, 1.4e28, {}
D68 = "/home/user/Claude-Method-Works/research/warp-drive/docket68/"


def near(a, b, t): return abs(a - b) <= t * abs(b)
def rad(n, l): return (2 * n * LN2 * LP2 * l / PI ** 2) ** (1 / 3)
def sig(l): return 3 * C ** 4 / (4 * PI * G * l * l)
def kilo(n, l): return 3 * PI * rad(n, l) ** 2 * C ** 2 / (8 * G * l)
def heat(n, l): return HB * C / (2 * PI * rad(n, l))


def h01(m=False):
    """the hole's weight by heat's law, bit by bit, and not by its formula: 171; 6.8 kg, 116; 4.6 kg"""
    a = [quad(lambda x: heat(x, l) * LN2, 0, n, limit=200)[0] / C ** 2 for n in (BODY, LESS) for l in ELL]; OUT["kg"] = a
    return all(near(x, y, .01) for x, y in zip(a, (171.4, 6.82, 116.4, 4.63 if not m else 9)))


def h02(m=False):
    """the share that parts ours from the bare round hole, by its parts: the bulk's bend r/l, our plane's kink, the lines.  5.6e-8; 9e-11 is with the MOST
    lines our plane bears; with the least lines asked it is 2.4e-8; 3.7e-11.  Sizes and not solved: an estimate"""
    a = [(rad(BODY, l) / l, 4 * PI * sig(l) * rad(BODY, l) ** 3 / (kilo(BODY, l) * C ** 2)) for l in ELL]; most = [b + k / 3 + k for b, k in a]; least = [b + k / 3 for b, k in a]
    OUT["share"] = most, least; return near(most[0], 5.6e-8, .02) and near(most[1], 8.9e-11, .02) and near(least[0], 2.35e-8, .02) and near(least[1], 3.7e-11 if not m else 9e-11, .02)


def h03(m=False):
    """the narrowest in print: 3 to 500 for l over the radius (READ 0812.0465 on hep-th/0306067), so 0.002; ours is 1.6e5; 1e8 times narrower; what a
    second group has is 0.07, 5.5e6; 3.5e9 times"""
    a = [1 / 500 * l / rad(BODY, l) for l in ELL]; b = [.07 * l / rad(BODY, l) for l in ELL]; OUT["narrower"] = a, b
    return near(a[0], 1.57e5, .01) and near(a[1], 9.95e7, .01) and near(b[0], 5.5e6, .01) and near(b[1], 3.5e9 if not m else 3.5e7, .01)


def h04(m=False):
    """like sides, any bulk, round or not, moving or not: a metric that reads the same at y and -y has no bend at y = 0 (exact).  So a plane without
    weight there is free; one with weight has like kinks on both sides"""
    t, x, y = sp.symbols("t x y"); ok = True
    for name in ("a", "b", "c", "N"):
        g = sp.Function(name)(t, x, y ** 2 if not m else y); ok &= sp.diff(g, y).subs(y, 0).doit() == 0
    return bool(ok)


def inside(x, end):
    """a plane that is off the middle by x radii at the face: its angle off the middle at radius `end`, by its own law in the hole (push only)"""
    def go(R, v):
        e, p = v; c, g = R * R * math.cos(e) ** 2, R * R - 1; e2 = p * p / (c * c * g * g - p * p * g); S = math.sqrt(max(1 + g * e2, 1e-300))
        return [math.copysign(math.sqrt(max(e2, 0)), p * g), -R * R * math.sin(2 * e) * S]
    R0 = 1 - 1e-6; g = R0 ** 2 - 1; p0 = -(R0 * math.cos(x)) ** 2 * g * x / math.sqrt(1 + g * x * x)
    return solve_ivp(go, (R0, end), [x, p0], rtol=1e-9, atol=1e-16, method="LSODA").y[0][-1]


def h05(m=False):
    """does our plane get through if it isn't quite in the middle?  Shifted evenly it would miss a middle narrower than its shift; but nothing outruns
    light, and its angle ends at 1.8 to 1.9 times the root of the shift, however late the turn (computed)"""
    a = [(x, inside(x, 1e-3), inside(x, 1e-4)) for x in (1e-3, 1e-5, 5e-7)]; lin = inside(1e-5, .1); OUT["angle"] = [(x, u / math.sqrt(x), v / math.sqrt(x)) for x, u, v in a]
    return all(u <= v and 1.7 < v / math.sqrt(x) < 1.9 for x, u, v in a) and near(lin, 1e-4 if not m else 1e-5, .01)


def h06(m=False):
    """how far off the middle the hole's own heat shakes it: 5e-7; 1e-5 radii; so our plane comes to the turn 0.0012; 0.006 off the middle at the most"""
    a = []
    for l, hold in zip(ELL, (4.7e-9, 7.16e-9)):                             # bare at 0.667 nm; the least lines at 10.607 um
        a.append(math.sqrt(heat(BODY, l) / (4 * PI * sig(l) * rad(BODY, l) ** 3 * hold)))
    b = [1.85 * math.sqrt(x) for x in a]; OUT["shaken"] = a, b
    return near(a[0], 5e-7, .03) and near(a[1], 1.02e-5, .03) and max(b) < (.01 if not m else .001)


def h07(m=False):
    """two worlds: the same plane, the same push, the same bulk's law, and another gravity at n.  Gravity's strength there is the bulk's over the sum of the
    wave's square through n's whole bulk; the push settles only its slope at the plane.  If n's bulk ends 0.35 l off, its gravity is twice ours"""
    a = sp.symbols("z L", positive=True); z, L = a; wave = sp.exp(-2 * z); whole = sp.integrate(wave, (z, 0, sp.oo)); cut = sp.integrate(wave, (z, 0, L))
    Lx = sp.solve(whole / cut - 2, L)[0]; slope = sp.diff(sp.exp(-z), z).subs(z, 0); OUT["twice at"] = str(Lx)
    return sp.simplify(Lx - sp.log(2) / 2) == 0 and slope == -1 and sp.limit(whole / cut, L, sp.oo) == (1 if not m else 2)


def h08(m=False):
    """which way n's own bulk can turn it: an end, or a plain wall at z = L past which the bulk bends harder, makes it stronger and never weaker; only past a
    wall that pushes the other way (softer bend) is it weaker: with bend 1/k past it the sum is (1 - e^-2L) + k e^-2L"""
    s = lambda k, L: 1 / ((1 - math.exp(-2 * L)) + k * math.exp(-2 * L)); a = [s(k, L) for k in (0, .2, .9) for L in (.1, 1, 5)]; b = [s(k, L) for k in (1.1, 3) for L in (.1, 1)]; OUT["gravity at n"] = a, b
    return min(a) > 1 and max(b) < (1 if not m else .1)


def h09(m=False):
    """near the hole that can't be told: there it is the bulk's own strength that counts, and what lies at l is felt by a share of r/l, 1.3e-8; 2e-11 (so
    gravity by the white face is ours whatever n's bulk does, as 1001 has it, and far off it needn't be)"""
    a = [rad(BODY, l) / l for l in ELL]; return near(a[0], 1.27e-8, .01) and near(a[1], 2.01e-11 if not m else 2e-9, .01)


def h10(m=False):
    """the lightest seen, 2.5 Suns, over four READMEs' holes: 2.9e28, 4.3e28, 7.3e29, 1.1e30"""
    a = [2.5 * 1.98847e30 / kilo(n, l) for l in ELL for n in (BODY, LESS)]; OUT["seen over ours"] = a
    return near(a[0], 2.9e28, .01) and near(a[1], 4.27e28, .01) and near(a[2], 7.29e29, .01) and near(a[3], 1.07e30 if not m else 1e28, .01)


def h11(m=False):
    """looked for, old and bare: 2.5e9; 1.8e7 kg at the least, so 1.5e7; 2.6e6 times ours, 3.2e-14; 3.5e-13 m wide; old ones with our weight are in their last
    minutes.  Looked for, cold and full of lines: how wide must it be to be cold, and ours isn't"""
    a = [w / kilo(BODY, l) for w, l in zip((2.5e9, 1.8e7), ELL)]; w = [rad(BODY, l) * math.sqrt(x) for x, l in zip(a, ELL)]; OUT["old"] = a, w
    return near(a[0], 1.46e7, .01) and near(a[1], 2.64e6, .01) and near(w[0], 3.24e-14, .01) and near(w[1], 3.46e-13 if not m else 3e-12, .01)


def h12(m=False):
    """on a mirror plane: a hole that leaves falls in two, and with as much edge these weigh 1.26 times as much; the same by drawing the energy from heat"""
    w = lambda s: s ** (2 / 3); return near(2 * w(.5), 2 ** (1 / 3), 1e-12) and near(2 * w(.5) - 1, .26 if not m else .5, .01)


def h13(m=False):
    """the table as mended: 23 kinds and holes; none has all seven marks; the one added (black to white on a plane whose depth is a second time, 2610.04353)
    has the turning, the white end and half a plane"""
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "KNOWNHOLE-1017.tsv")
    t = list(csv.DictReader(open(p, encoding="utf8"), delimiter="\t", quoting=csv.QUOTE_NONE)); keys = ["made", "plane", "room", "stays", "turns", "white", "glow"]
    got = {r["id"]: [int(r[k]) for k in keys] for r in t}; return len(t) == 23 and not any(min(v) == 2 for v in got.values()) and got["K18"] == ([0, 1, 2, 0, 2, 2, 2] if not m else [2] * 7)


def h14(m=False):
    """where NPLANE stands: in OURS, B1 and B7; OURS has ten: the eleven that the page tells, without SIDES since item 1066"""
    t = [x.rstrip("\n").split("\t") for x in open(D68 + "ROWS-998.tsv", encoding="utf8")]; i = t[0].index("premises"); has = [x[0] for x in t[1:] if "NPLANE" in x[i].split()]
    ours = [x for x in t if x[0] == "OURS"][0][i].split(); return has == ["OURS", "B1", "B7"] and len(ours) == (10 if not m else 11)


ALL = [h01, h02, h03, h04, h05, h06, h07, h08, h09, h10, h11, h12, h13, h14]
if __name__ == "__main__":
    mut = "--mutants" in sys.argv; bad = 0
    for f in ALL:
        try: k = bool(f(True)) if mut else bool(f())
        except Exception as e: k = False; print(f.__name__, "stopped:", e)
        good = k != mut; bad += not good
        print(f.__name__, ("caught" if good else "MISSED") if mut else ("ok " if good else "BAD"), " ".join(f.__doc__.split())[:170])
    if not mut: print(OUT)
    print("%d of %d" % (len(ALL) - bad, len(ALL))); sys.exit(bad > 0)
