#!/usr/bin/env python3
"""ye_800.py: a white hole has dumped the README on them. Them: y(n), elements 121 to 240, and e(n), 1 to 240 (item 800).

Beside YE-800.md, SHEET-y.tsv and SHEET-e.tsv.  The positions' numbers come from the record's own lemmas/three_tables.py
(the drop, the walk), eight_positions.py and measure.py, imported and not retyped; all else is own code.
q = light's strength there over ours, 0.31.  Pairs: smallest and largest l.  A clock = the hole's radius/light speed.
  exact:    Y1 (how atoms scale with light), Y4 (whole lines), Y5's sharp step, Y7 (amounts of the arrival)
  computed: Y3 and Y8 (the drop, which has no shells), Y5's soft step, Y6 (one hole between unlike planes), Y9, Y12
  estimate: Y2 (their ground), Y10 (what the blast does), Y11 (their stars), Y13 (strong force, one loop)
  READ:     a = 8.5e-18, 2.13e-16 m; writes 2.2e28, 9.3e28 clocks; lines snap at 1.4 of the plane's own scale; P = 1 is
            1.4e9 or 5.4e7 lines (CORE-792, case_795); a pole 51,700 and 410 TeV (CHECK-778); bonds hold 1e-6 of E
            (OPEN-COPY-761); stars burn by three bodies (OPEN-COPY-761, from 1703.07161)
  recalled: numbers of nature; the rate of the three-body burning beside ours; the Sun's middle; a pair's length
  assumed:  slow electrons (Y1); 692's e(n): only light differs; life takes as many beats there as here (Y11)
Closed here, not used: how anything is read, decoded or sorted there; coupled sides; quiet states at a face.
Run: python3 ye_800.py [--selftest | --mutants]
"""
import csv
import math
import os
import sys
import time
import warnings

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
REC = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.dont_write_bytecode = True
sys.path[:0] = [os.path.join(REC, "lemmas"), REC]
import measure  # noqa: E402
import three_tables as tt  # noqa: E402

warnings.filterwarnings("ignore", category=RuntimeWarning)
Q = 0.31
C, HB, G, EV, KB = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.602176634e-19, 1.380649e-23
A, ELL, WRITE = (8.5e-18, 2.13e-16), (0.667e-9, 10.607e-6), (2.2e28, 9.3e28)
LINES, POLE = (1.4e9, 5.4e7), (51700e12, 410e12)                        # P = 1; eV
U = 931.494e6 * EV / C**2
SYM = {"H": 1, "Li": 3, "C": 6, "N": 7, "O": 8, "Na": 11, "Mg": 12, "P": 15, "S": 16, "Cl": 17, "K": 19, "Ca": 20,
       "Fe": 26, "Zn": 30}
MUT, KEEP = None, {}


def mu(name):
    return MUT == name


def near(x, y, tol):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


def stock():
    """the record's drop, masses and body, loaded once"""
    if not KEEP:
        ex, iso = tt.table()
        d = tt.Drop(ex)
        atoms, _ = measure.atom_counts()
        KEEP.update(ex=ex, iso=iso, d=d, n0=tt.ours(iso, d, ex), atoms={SYM[k]: v for k, v in atoms.items()})
    return KEEP


# ------------------------------------------------------------------------------------------ Y1 light sets the size only
def levels(q, kind):
    """three levels and a mean width, on one fixed grid in our own units (electron mass 1): an electron round a proton,
    or a nucleus shaking in a bond whose depth and width are the electrons' own (depth q^2, width 1/q)"""
    n = 6000
    if kind == "atom":
        L, m = 60 / Q, 1.0
        x = np.linspace(L / n, L, n)
        V = -(q if not mu("Y1") else math.sqrt(q)) / x
    else:
        L, m = 14 / Q, 1836.0 / 2
        x = np.linspace(L / n, L, n)
        V = 0.17 * q**2 * (1 - np.exp(-1.0 * q * (x - 1.4 / q))) ** 2
    h = x[1] - x[0]
    e, v = eigh_tridiagonal(1 / (m * h * h) + V, np.full(n - 1, -1 / (2 * m * h * h)), select="i", select_range=(0, 2))
    return e, float((v[:, 0] ** 2) @ x)


def y1():
    ok = True
    for kind in ("atom", "bond"):
        (e1, w1), (e2, w2) = levels(1.0, kind), levels(Q, kind)
        ok &= np.allclose(e2 / e1, Q**2, rtol=6e-3) and near(w2 / w1, 1 / Q, 6e-3)
    # the count of arrangements: ln Z of the shaking and of free flight, (m T)^(3/2) x volume, at T and at q^2 T
    def shaking(q, T):
        e = levels(q, "bond")[0]
        w = np.exp(-(e - e[0]) / T)
        return math.log(w.sum()) + float(((e - e[0]) / T) @ w / w.sum())
    ok &= near((Q**2) ** 1.5 * Q**-3, 1.0, 1e-12) and near(shaking(1, 0.01), shaking(Q, 0.01 * Q**2), 6e-3)
    out = (1 / Q, Q**2, 1 / Q**2, 310 * Q**2, 273.15 * Q**2, 373.15 * Q**2, 1 / Q**3, 1 / Q**5)
    return ok and near(out[3], 29.8, 0.01), (
        "sizes x %.2f, bonds x %.4f, every beat x %.1f longer; a body's 310 degrees are %.1f there, water is wet from "
        "%.1f to %.1f; as thin as 1/%.1f, as firm as 1/%.0f; bits alike" % out)


# ---------------------------------------------------------------------------------------------- Y2 the ground they need
def y2():
    """a world whose pull holds its air and whose stuff is theirs: G M/R goes as warmth, q^2, density as q^3"""
    R = math.sqrt(Q**2 / Q**3)
    g = Q**3 * R * (1 if not mu("Y2") else 1 / Q**2)
    load = lambda pull: Q**3 * pull / Q / Q**5                            # weight on a foot's area over firmness
    mm = [math.sqrt(G * amounts(i)[0] / C**2 / (g * 9.82)) * 1e3 for i in (0, 1)]
    ok = near(load(1.0), Q**-3, 1e-12) and near(load(g), Q**-0.5, 1e-9) and near(g, Q**2.5, 1e-9)
    return ok, ("their Earth: %.2f radii, %.2f of the weight, pull %.2f m/s^2; there a body bears %.1f times our "
                "burden, on our Earth %.0f times; the hole's pull beats their ground within %.2f, %.3f mm" % (
                    R, Q**3 * R**3, g * 9.82, load(g), load(1.0), *mm))


# ---------------------------------------------------------------------------------------------- Y3 the tables' nuclei
def firm(z, q):
    """the steady nucleus of element z that is bound best, among those as hard to split as lead"""
    d = stock()["d"]
    n = d.steady(z, q)
    n = n[[d.split(z, m, q) <= d.split(82, 126) for m in n]] if len(n) else n
    b = d.bind(z, n, q) / (z + n)
    return int(n[int(np.argmax(b))]), float(b.max())


def y3():
    d, q = stock()["d"], Q if not mu("Y3") else 1.0
    y = [z for z in range(121, 241) if d.lasts(z, q)]
    ours = [z for z in range(3, 121) if d.lasts(z, q)]
    if len(y) < 120:
        return False, "only %d of y's 120 last" % len(y)
    b = {z: firm(z, q)[1] for z in range(20, 241)}
    top = max(b, key=b.get)
    alpha = [float(d.alpha(z, firm(z, q)[0], q)) for z in range(121, 241)]
    KEEP["slope"] = b[top] - b[240]
    KEEP["mean"] = b[top] - np.mean([b[z] for z in y])
    ok = len(ours) == 118 and 75 <= top <= 95 and max(alpha) < -5 and all(d.lasts(z, 25 / 81) for z in range(3, 241))
    return ok, ("%d of 121 to 240 and %d of 3 to 120 last; burning pays up to element %d, %.2f MeV a nucleon; 240 is "
                "%.2f dearer; y(n)'s 120 would have to be given %.0f MeV or more to throw off helium, so none turns "
                "into 1 to 120 by itself" % (len(y), len(ours), top, b[top], KEEP["slope"], -max(alpha)))


# ------------------------------------------------------------------------------------------------------ Y4 whole lines
def y4():
    """one field with one unit of charge, its strength different from plane to plane: a line stays a whole line.
    A smaller electron in that same field: the turn round one of our lines must be whole for it too"""
    turn = lambda charge, n: abs(np.exp(2j * math.pi * charge * n) - 1)
    same = turn(1, 1)                                                    # the strength isn't in it
    root = math.sqrt(Q)
    odd = turn(root if not mu("Y4") else 1.0, 1)
    near_ones = [(n, m, (m / n) ** 2) for n in range(1, 10) for m in range(1, n) if 0.2 < (m / n) ** 2 <= Q
                 and math.gcd(n, m) == 1]
    best = max(near_ones, key=lambda v: v[2])
    weigh, bears, pole = 1 / Q, math.sqrt(Q), Q**-0.75
    s = np.linspace(0, 400, 400001)                                      # a pole: the law of 676 summed over all space
    m = [np.trapezoid(np.sqrt(s**4 + p * p) - s * s, s) + p * p / 800 for p in (1.0, 1 / math.sqrt(Q))]
    ok = same < 1e-12 and odd > 0.5 and best[:2] == (9, 5) and near(m[1] / m[0], pole, 2e-3)
    return ok, ("one line is one whole line for them, whatever light's strength; it weighs %.2f times as much, their "
                "plane bears %.2f of our lines, a pole %.2f times ours: %.0f, %.0f TeV; were their electron %.3f of "
                "ours in one field: no whole step; nearest %d of our lines for %d of theirs, light %.4f" % (
                    weigh, bears, pole, POLE[0] * pole / 1e12, POLE[1] * pole / 1e12, root, *best))


# ----------------------------------------------------------------------------------- Y5 the step in light's strength
def back(width):
    """share turned back where light's strength goes from 1 to q over `width` waves/(2 pi): (Z A')' + Z A = 0"""
    e = lambda x: math.exp(0.5 * math.log(Q) * (1 + math.tanh(x / width)))  # light's strength
    Z = lambda x: 1 / e(x) if not mu("Y5") else 1.0
    far = 12 * width + 6
    f = lambda x, y: [y[2] / Z(x), y[3] / Z(x), -Z(x) * y[0], -Z(x) * y[1]]
    zf = Z(far)
    so = solve_ivp(f, (far, -far), [1, 0, 0, zf], rtol=1e-9, atol=1e-11, max_step=min(width, 0.3))
    a, p = so.y[0, -1] + 1j * so.y[1, -1], (so.y[2, -1] + 1j * so.y[3, -1]) / Z(-far)
    go, home = (a + p / 1j) / 2, (a - p / 1j) / 2
    return abs(home / go) ** 2


def y5():
    sharp = ((1 - Q) / (1 + Q)) ** 2
    r = [back(w) for w in (0.02, 0.5, 1.0, 2.0)]
    return near(r[0], sharp, 0.02) and r[1] > r[2] > r[3], (
        "a sharp step from ours to 0.31 turns back %.1f in 100; one spread over 0.5, 1, 2 (wave over 2 pi): %.1f, "
        "%.1f, %.2f" % (100 * sharp, *(100 * v for v in r[1:])))


# ------------------------------------------------------------------------------ Y6 one hole between two unlike planes
def pace(r, z, p):
    k = 0.25 / (r * r + z * z)
    return math.log((1 - k) * 1.0) + 0.5 * math.log((1 + k) ** 4 * r**4 + p * p)


def sheet(T, p, R=200.0):
    """a plane that ends square on a hole of radius 1, T up from its middle, p lines (own scale): height far off, draw"""
    w = lambda t: 0.5 * math.log(math.cos(t) ** 4 + p * p)
    bend, x = (w(T + 1e-5) - w(T - 1e-5)) / 2e-5, 2e-3
    t, h, tp = T + bend * x * x, 0.5 + x, 2 * bend * x
    c, s = math.cos(t), math.sin(t)

    def f(_, y):
        r, z, a = y
        d = 1e-6 * max(1.0, r)
        gr, gz = (pace(r + d, z, p) - pace(r - d, z, p)) / 2 / d, (pace(r, z + d, p) - pace(r, z - d, p)) / 2 / d
        return [math.cos(a), math.sin(a), math.cos(a) * gz - math.sin(a) * gr]
    far = lambda _, y: y[0] - R
    far.terminal = True
    y = solve_ivp(f, (0, 9 * R), [h * c, h * s, math.atan2(s + h * c * tp, c - h * s * tp)], rtol=1e-8, atol=1e-10,
                  events=far).y[:, -1]
    q = y[0] ** 2 * math.tan(y[2])
    return y[1] + q / y[0], 4 * math.pi * q


def stands(P, push):
    """the farthest apart the planes may lie, and where the hole sits: draws alike, each growing with distance"""
    own = 1 / math.sqrt(Q * push) if not mu("Y6") else 1.0
    if P * own > 1.4:
        return None
    rows = []
    for p, s in ((P, 1.0), (P * own, push)):
        top = math.acos(math.sqrt(p / 1.4))
        t = np.linspace(0.04, 1, 13) * top
        h, F = np.array([sheet(v, p) for v in t]).T
        end = int(np.argmax(F)) + 1                                      # past it the farther the weaker: not held
        rows.append((h[:end], s * F[:end]))
    F = min(rows[0][1][-1], rows[1][1][-1])
    if F <= 0:
        return None
    h1, h2 = (float(np.interp(F, r[1], r[0])) for r in rows)
    return h1 + h2, h1 / h2, F


def y6():
    alike = max(2 * sheet(math.acos(math.sqrt(p / 1.4)), p)[0] for p in (0.6, 0.8, 1.0))
    out = {}
    for name, push, Ps in (("push alike", 1.0, (0.6, 0.66, 0.7, 0.74, 0.77)), ("push 0.31 too", Q, (0.3, 0.36, 0.42))):
        got = [(P, *s) for P in Ps if (s := stands(P, push))]
        out[name] = max(got, key=lambda v: v[1]) if got else (0, 0, 1, 0)
    a, b = out["push alike"], out["push 0.31 too"]
    ok = near(alike, 2.0, 0.02) and 1.0 < a[1] < 1.6 and a[2] > 2 and b[1] < 0.8 and b[2] > 1.3
    return ok, ("between two like planes: at most %.2f radii apart; to theirs %.2f (lines %.2f of the unit, at most "
                "%.2f), the hole %.1f times nearer their plane, draw %.2f; if their push is 0.31 as well: %.2f, "
                "lines at most %.2f, %.1f times nearer, draw %.2f" % (
                    alike, a[1], a[0], 1.4 * math.sqrt(Q), a[2], a[3], b[1], 1.4 * Q, b[2], b[3]))


# -------------------------------------------------------------------------------------------- Y7 amounts of the arrival
def amounts(i):
    a, l5 = A[i], G * ELL[i]
    E = 3 * math.pi * C**4 * a * a / (8 * l5)
    return E, math.pi**2 * a**3 * C**3 / (2 * l5 * HB), 1.03 * HB * C / a, WRITE[i] * a / C


def y7():
    r = [amounts(i) for i in (0, 1)]
    ok = near(r[0][1] / math.log(2), 2.5e28, 0.03) and near(r[1][1], r[0][1], 0.05)
    t = [v[3] * (Q**2 if not mu("Y7") else 1.0) for v in r]
    ok &= near(t[0], 60, 0.05) and near(r[0][0] / C**2, 172, 0.02)
    KEEP["amounts"] = r
    return ok, ("E %.3g, %.2g J, %.0f, %.1f kg; %.2g bits; grains %.1f, %.2f GeV, %.1e; %.0f s, %.1f h, felt as %.0f "
                "s, %.1f h; %.1e, %.1e W; against their atoms %.1f times as blue as to us; odds 1 in 10^%.2g" % (
                    r[0][0], r[1][0], r[0][0] / C**2, r[1][0] / C**2, r[0][1] / math.log(2), r[0][2] / EV / 1e9,
                    r[1][2] / EV / 1e9, r[0][0] / r[0][2], r[0][3], r[1][3] / 3600, t[0], t[1] / 3600, r[0][0] / r[0][3],
                    r[1][0] / r[1][3], Q**-2, r[0][1] / math.log(10)))


# --------------------------------------------------------------------------------------------------- Y8 a body in e(n)
def y8():
    """the same nuclei with weaker light: tighter by the pushes left out, protons lighter by their own light"""
    k = stock()
    d, lost, whole, one = k["d"], [], [], 0.0
    for w in (0.76, 1.0):                                                # MeV of light in proton less neutron, READ
        lost.append(0.0)
        for z, v in k["atoms"].items():
            n = k["n0"][z]
            push = d.p[2] * z * (z - 1) / (z + n) ** (1 / 3)
            lost[-1] += v * (1 - (Q if not mu("Y8") else 1.0)) * (push + w * z) * 1e6 * EV / C**2
            one += v * (z + n) * U / 2
    E = [amounts(i)[0] / C**2 for i in (0, 1)]
    ok = 0.03 < lost[0] < lost[1] < 0.12 and near(one, 70, 0.03)
    return ok, ("a 70 kg body weighs %.0f to %.0f g less there; E over its rest energy %.2f, %.3f; 1.7 m become %.1f m, "
                "%.0f kg in a cubic metre; one beat of the heart in %.0f s" % (
                    1e3 * lost[0], 1e3 * lost[1], E[0] / 70, E[1] / 70, 1.7 / Q, 1000 * Q**3, 60 / 70 / Q**2))


# ------------------------------------------------------------------------------------- Y9 what y(n) alone could build
def y9():
    """121 to 240 alone.  By number: n goes to 120 + n.  By likeness: the same outer shell in the record's own walk"""
    k = stock()
    seat = dict((z, e) for z, e in k["d"] and tt_walk())
    p = {n: [z for z in range(121, 241) if seat[z] == "%dp" % n] for n in (8, 9)}
    s1 = [z for z in range(121, 241) if seat[z] in ("9s", "10s")]
    if mu("Y9"):
        p[8] = p[8][1:]
    like = {6: [v[1] for v in p.values()], 7: [v[2] for v in p.values()], 8: [v[3] for v in p.values()]}
    tot = sum(k["atoms"].values())
    H = k["atoms"][1] / tot
    kg = sum(v * (120 + z + firm(120 + z, Q)[0]) * U for z, v in k["atoms"].items())
    KEEP["heap"] = kg
    ok = like == {6: [164, 214], 7: [165, 215], 8: [166, 216]} and 0.61 < H < 0.63 and 1 not in seat and kg > 1500
    return ok, ("by likeness carbon %s, nitrogen %s, oxygen %s; single outer electrons at %s, metals all; nothing like "
                "hydrogen, %.0f in 100 of a body's atoms; by number alone 70 kg become %.2f t of other bonds" % (
                    *("%d or %d" % tuple(like[z]) for z in (6, 7, 8)), s1, 100 * H, kg / 1000))


def tt_walk():
    import json
    with open(os.path.join(REC, "lemmas", "data", "tables_689.json"), encoding="utf-8") as f:
        return json.load(f)["y at 0.3"]


# ----------------------------------------------------------------------------------------------------- Y10 the blast
def y10():
    """a blue grain makes a pair (q^3 an atom), the pair tears electrons loose (q^2 a gram), on a way 1/q as long at
    q^3 the density; a body dies by broken bonds, q^2 as firm.  And: what a grain can knock out of y(n)'s atoms"""
    dose = Q**3 * Q**2 * (Q**3 / Q)
    if mu("Y10"):
        dose = Q**2
    more = Q**2 / dose
    water = 30 * Q**-3 * Q**-3 / 1e3
    d = stock()["d"]
    loose = [float(d.bind(z, firm(z, Q)[0], Q) - d.bind(z - 1, firm(z, Q)[0], Q)) for z in range(122, 241)]
    g = [amounts(i)[2] / EV / 1e6 for i in (0, 1)]
    n = amounts(0)[0] / amounts(0)[2]
    H = stock()["atoms"][1]
    ok = near(more, Q**-5, 1e-9) and near(math.sqrt(more), 18.7, 0.01) and g[1] > 40 * max(loose) and near(n, H, 0.15)
    return ok, ("their matter lets it by: %.0f times as many grains to kill, so %.0f times nearer (800 km become %.0f); "
                "to catch all, %.0f km of their water, not 30 m; a proton sits in y(n)'s atoms with %.0f to %.0f MeV, a "
                "grain has %.0f, %.0f times the most; one proton a grain is %.1e, a body's hydrogen %.1e" % (
                    more, math.sqrt(more), 800 / math.sqrt(more), water, min(loose), max(loose), g[0] / max(loose),
                    g[1] / max(loose), n, H))


# ------------------------------------------------------------------------------------------------ Y11 stars and ages
def star(M, q):
    """one middle, one opacity (Sun: two parts matter's own, one part loose electrons), tied to the Sun at q = 1"""
    three = 1.1e-4 * (0.6 if q < 1 else 1.0) * ((0.83 / 1.442) ** 2 if q < 1 else 1.0)
    lone = 1.0 if (q == 1 or mu("Y11")) else 0.0                         # two protons alone don't pay there (READ)

    def both(lr):
        R = math.exp(lr)
        T, rho = 15.0 * M / R, 150 * M / R**3
        tau, tau0 = 33.8 * (q * q / T) ** (1 / 3), 33.8 / 15 ** (1 / 3)
        burn = M * (rho / 150) * q ** (1 / 3) * (T / 15) ** (-2 / 3) * math.exp(tau0 - tau) * (
            lone + three * rho / math.sqrt(T))
        shine = M**3 * 3 / (q**2 + 2 * q**3 * (rho / 150) * (T / 15) ** -3.5)
        return math.log(burn / shine), T, shine, R
    root = brentq(lambda v: both(v)[0], -4, 5)
    _, T, L, R = both(root)
    return T, L, R, 5772 * (L / R**2) ** 0.25, 10 * M / L


def age(z):
    a, r = 1 / (1 + z), 0.69 / 0.31
    return 14.45 * 2 / 3 / math.sqrt(0.69) * math.asinh(math.sqrt(r * a**3))


def y11():
    sun, big = star(1, 1), star(1, Q)
    beats = 4.57 / Q**2
    M = brentq(lambda m: star(m, Q)[4] - beats, 0.02, 1.0)
    warm = [age(T * Q**2 / 2.725 - 1) for T in (373.15, 273.15)]
    small = 0.08 * Q**1.5
    soft = brentq(lambda m: star(m, Q)[3] - 5772 * Q**2, 0.03, 0.3)
    ok = near(sun[1], 1, 0.02) and near(sun[2], 1, 0.02) and 8 < big[1] < 40 and near(age(0), 13.8, 0.01) and beats > 45
    return ok and big[0] > 15, (
        "a star of one Sun: middle %.0f million degrees, %.1f Suns wide, shines %.0f times, face %.0f, lasts %.1f"
        " billion years; 4.57 billion years of our beats are %.0f of theirs, so only stars under %.2f Suns last, "
        "and those under %.2f shine as softly on their atoms as our Sun on ours, %.0f degrees; the smallest near "
        "%.3f; coolest faces near %.0f degrees; the whole sky is as warm as wet water at %.2f to %.2f billion "
        "years" % (big[0], big[2], big[1], big[3], big[4], beats, M, soft, 5772 * Q**2, small, 2800 * Q**2, *warm))


# --------------------------------------------------------------------------------------- Y12 what could take up E there
def y12():
    y3()
    per = KEEP["slope"] * 1e6 * EV / U                                    # J a kg, from the best bound up to 240
    t = [amounts(i)[0] / per / 1e3 for i in (0, 1)]
    bonds = 1e-6 * Q**2 * (1 if not mu("Y12") else 1e6)
    lines = [(0.6 * LINES[i], 1.4 * math.sqrt(Q) * LINES[i]) for i in (0, 1)]
    rest = [lines[i][1] * POLE[i] * Q**-0.75 * EV for i in (0, 1)]
    cp = [6.7e27 * 3 * KB * 9 * Q**2 / amounts(i)[0] for i in (0, 1)]
    ok = bonds < 1e-6 and 100 < t[0] < 1000 and 4 < t[1] < 40
    return ok, ("bonds hold %.1e of E; heavier atoms could take it all in %.0f, %.0f t of stock, if it were fused up to "
                "240; loose poles left %.1e to %.1e, %.1e to %.1e, at rest %.0e, %.0e J, %.0e, %.0e of E; nine of our "
                "degrees, %.2f there, take %.0e, %.0e of E" % (
                    bonds, *t, *lines[0], *lines[1], *rest, *(rest[i] / amounts(i)[0] for i in (0, 1)), 9 * Q**2, *cp))


# ------------------------------------------------------------------------------------------- Y13 what would make it 0.31
def y13():
    """thickness thins every field held on the plane.  The strong force's scale then, one loop; and one share alone"""
    inv = 1 / 0.118 + 23 / 3 / 2 / math.pi * math.log(173 / 91.19) + 7 / 2 / math.pi * math.log(2000 / 173)
    strong = (Q * math.exp(-2 * math.pi / 7 * inv * (1 / Q - 1))) ** (7 / 9)
    if mu("Y13"):
        strong = 1.0
    weak, other = 0.231, 0.769                                           # shares of 1/light's strength, recalled
    down = (1 / Q - weak) / other
    # 659's law: thickness f2/root(B), reach 1/root(B), push root(B): (thickness, reach) for f2 alone, and for steps
    f2, steps = (1 / Q, 1.0), (1 / Q, 1 / Q)
    ok = strong < 1e-6 and 3.5 < down < 4.2
    return ok, ("a plane %.2f times as thick thins the strong force too, if it is held so: its scale falls to %.0e; by "
                "729's steps gravity falls to %.2f with it, by a bigger heavy field it stays at %.0f; the electric "
                "share alone, %.1f times weaker, would do" % (f2[0], strong, 1 / steps[1], 1 / f2[1], down))


# ------------------------------------------------------------------------------------------------ Y14 the two sheets
KEYS = ["differs", "carried", "before", "lines", "light", "not_theirs", "chance", "must_be", "flip", "names", "body",
        "rest", "place", "stay", "bar", "story"]
VERDICT = {"by itself", "needs a change", "barred", "no difference", "not known"}
LABEL = {"exact", "computed", "estimate", "READ", "deduced", "assumed"}


def y14():
    got, bad = {}, []
    for who in "ye":
        with open(os.path.join(HERE, "SHEET-%s.tsv" % who), encoding="utf-8") as f:
            rows = list(csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE))[1:]
        if [r[1] for r in rows] != KEYS or [r[0] for r in rows] != [str(i) for i in range(1, 17)]:
            bad.append(who + ": lines")
        for r in rows:
            most = 40 if r[1] == "story" else 25 if not mu("Y14") else 5
            if len(r) != 8 or len(r[2].split()) > most or r[5] not in VERDICT or not set(r[6].split(", ")) <= LABEL:
                bad.append("%s %s (%d words)" % (who, r[1], len(r[2].split())))
        got[who] = {r[1]: tuple(r[2:7]) for r in rows}
    differ = [k for k in KEYS if got["y"][k] != got["e"][k]]
    return not bad and differ == ["differs", "carried", "names", "body", "rest", "stay", "bar", "story"], (
        "sheets differ at: %s%s" % (", ".join(differ), "; wrong: " + "; ".join(bad) if bad else ""))


CHECKS = [y1, y2, y3, y4, y5, y6, y7, y8, y9, y10, y11, y12, y13, y14]


def main():
    global MUT
    t0, bad = time.time(), 0
    if "--mutants" in sys.argv:
        for f in CHECKS:
            MUT = f.__name__.upper()
            try:
                caught = not f()[0]
            except (ValueError, IndexError, ZeroDivisionError) as err:
                caught = True
                print("   (%s stops: %s)" % (MUT, err))
            bad += not caught
            print("[%s] %s" % ("caught" if caught else "MISSED", MUT))
        MUT = None
        print("%d mutants, %d missed, %.0f s" % (len(CHECKS), bad, time.time() - t0))
    else:
        for f in CHECKS:
            ok, text = f()
            bad += not ok
            print("[%s] %s %s" % ("ok" if ok else "FAIL", f.__name__.upper(), text))
        print("%d checks, %d failed, %.0f s" % (len(CHECKS), bad, time.time() - t0))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
