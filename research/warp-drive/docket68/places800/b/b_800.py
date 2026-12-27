#!/usr/bin/env python3
"""b_800.py -- item 800, position b(n), elements 241 to 360, light at 0.20 of ours.  Pages: B-800.md, SHEET-b.tsv.

The positions' numbers are imported from the record (lemmas/eight_positions.py, three_tables.py); the rest is own code.
Pairs are for the smallest and the largest l.  q = their light's strength over ours.  Hole: radius c = a.  "al" is q in
the sums of a plane, "push" their plane's push over ours, P the lines (their field on a sphere of radius c, in 676's
measure).  Heights in c, draws in s c^2, s = half a push of ours.
  exact:    B2's scale rule, B4, B7's first part, B10's G5 count, B12's names
  computed: B1, B5, B6, B7, B8, B10, B11, B13
  estimate: B3, B9
  READ:     a, l, writes, pole's weight (CHECK-778), lines snap from b = 1.4 (CORE-792), light turned back 4, 15, 22 in
            100 at 0.5, 0.31, 0.25 (CHECK-BRIDGE-790), all bonds 1.2e10 J (ENERGY-785), 30 m of water (OPEN-COPY-761),
            deaths within 6,000 to 8,000 km (WHITE-756)
  recalled: light's part of neutron less proton, 1.0 MeV (0.6 to 1.1); light's length in water, 36.1 cm
  assumed:  Einstein's law in the bulk, thin round planes, 676's law, slow electrons, the strong force as ours
Closed here, not used: how anything is read, sorted or decoded there; coupled sides; quiet states at a face.
Run: python3 b_800.py [--selftest | --mutants]
"""
import glob
import math
import os
import sys
import time

sys.dont_write_bytecode = True
os.environ.setdefault("OMP_NUM_THREADS", "1")
HERE = os.path.dirname(os.path.abspath(__file__))
for _d in [os.environ.get("DOCKET68", ""), HERE, os.path.dirname(HERE)] + sorted(
        glob.glob("/home/*/*/research/warp-drive/docket68")):
    if _d and os.path.exists(os.path.join(_d, "lemmas", "eight_positions.py")):
        REC = os.path.join(_d, "lemmas")
        break
sys.path.insert(0, REC)
import json                                                                               # noqa: E402

import numpy as np                                                                        # noqa: E402
from scipy.integrate import solve_ivp                                                     # noqa: E402
from scipy.linalg import eigh_tridiagonal                                                 # noqa: E402
from scipy.optimize import brentq                                                         # noqa: E402
from scipy.special import kve                                                             # noqa: E402

import eight_positions as ep                                                              # noqa: E402
import three_tables as tt                                                                 # noqa: E402

PI, Q = math.pi, 0.2
C, HB, G, EV, KB = 299792458.0, 1.054571817e-34, 6.6743e-11, 1.602176634e-19, 1.380649e-23
A, ELL, WRITE = (8.5e-18, 2.13e-16), (0.667e-9, 10.607e-6), (2.2e28, 9.3e28)
SNAP = 1.4
BODY = {"H": (1, 4.2e27), "O": (8, 1.62e27), "C": (6, 8.0e26), "N": (7, 7.7e25), "Ca": (20, 1.5e25), "P": (15, 1.5e25),
        "K": (19, 2.2e24), "S": (16, 2.6e24), "Na": (11, 2.6e24), "Cl": (17, 1.6e24), "Mg": (12, 4.7e23),
        "Fe": (26, 4.5e22)}                                                              # number, atoms in 70 kg
MUT = None
_MEMO = {}


def mu(name):
    return MUT == name


def drops():
    """the record's drop, and the same with light's part of 'neutron less proton' given its right sign"""
    if "d" not in _MEMO:
        ex, iso = tt.table()
        d = tt.Drop(ex)

        class Mended(tt.Drop):
            def __init__(s, o):
                s.p = o.p

            def steady(s, z, q=1.0, k=1.0):
                n = np.arange(int(0.8 * z), int(2.5 * z) + 6, dtype=float)
                m = lambda j: j * (tt.HYD - tt.NEU - (1 - q)) - s.bind(z + j, n - j, q, k)
                return n[(m(0) <= m(1)) & (m(0) <= m(-1))]
        _MEMO["d"] = ex, iso, d, Mended(d)
    return _MEMO["d"]


# ------------------------------------------------------------------------------------------------ B1 what b(n) holds
def b1():
    _, _, d, m = drops()
    first, last = ep.EIGHT["b"][0] * 120 + 1, ep.EIGHT["b"][1] * 120
    own = range(first, last + 1)
    rec, mend = ep.whole_from(d, own, hi=0.4), ep.whole_from(m, own, hi=0.4)
    q = Q if not mu("B1") else 0.45
    low = [len(ep.lasting(v, range(3, 241), q)) for v in (d, m)]
    miss = [z for z in own if not m.lasts(z, q)]
    n = m.steady(300, Q)
    ok = (first, last) == (241, 360) and low == [238, 238] and rec == 0.2 and mend == 0.195 and miss == [357, 359]
    return ok, ("elements %d to %d all last from light %.3f down by the record's code, %.3f with a sign slip in it "
                "mended "
                "(at 0.2 then only %s miss, by a hair); of 3 to 240 at 0.2: %d and %d of 238; element 300 has some %d "
                "neutrons" % (first, last, rec, mend, miss, *low, int(n[len(n) // 2])))


# --------------------------------------------------------------------------- B2 the scale rule, and the body it gives
def ground(q, box, n):
    """two electrons round a charge 2 (round waves only, own push as 1/larger radius): lowest energy, mean radius"""
    h = box / (n + 1)
    r = h * np.arange(1, n + 1)
    dens = None
    e = 0.0
    for _ in range(200):
        if dens is None:
            pot = np.zeros(n)
        else:
            inner = np.cumsum(dens) * h
            outer = np.cumsum((dens / r)[::-1])[::-1] * h
            pot = q * (inner / r + outer - dens / r * h)
        w, v = eigh_tridiagonal(1 / h**2 - 2 * q / r + pot, -np.ones(n - 1) / (2 * h * h), select="i",
                                select_range=(0, 0))
        new = v[:, 0] ** 2 / (v[:, 0] @ v[:, 0] * h)
        dens = new if dens is None else 0.5 * dens + 0.5 * new
        if abs(w[0] - e) < 1e-10 * abs(w[0]):
            break
        e = w[0]
    return e, float((dens * r).sum() * h)


def b2():
    e1, r1 = ground(1.0, 20.0, 4000)
    e2, r2 = ground(Q, 90.0, 5200)                                                  # another box, another mesh
    p = 2 if not mu("B2") else 1
    size, bond, clock, press = 1 / Q, Q**p, 1 / Q**p, Q**3 * Q**p
    tall, warm = 1.7 * size, 310 * bond
    grip = (Q**3 * size) / press                                       # its own weight over its strength, against ours
    ok = abs(e2 / e1 / bond - 1) < 2e-3 and abs(r2 / r1 / size - 1) < 2e-3 and abs(grip - 125) < 1e-6
    return ok, ("energy %.5f of ours, size %.4f times (two unlike meshes); body %.1f m tall, works at %.1f K, "
                "water there is wet from %.1f to %.1f K; %.0f times slower; strength of its stuff 1 in %.0f, its own "
                "weight "
                "%.0f times too much on our ground; it bears %.3f m/s^2; density %.1f kg/m^3; element 120 is there as "
                "relativistic as our %.0f" % (e2 / e1, r2 / r1, tall, warm, 273.15 * bond, 373.15 * bond, clock,
                 1 / press,
                                              grip, 9.82 / grip, 985 * Q**3, 120 * Q))


# --------------------------------------------------------------------------------------- B3 the nuclei under our names
def b3():
    ex, iso, d, _ = drops()
    ac, em = d.p[2], 1.0 if not mu("B3") else -1.0

    def weight(z, n, q):
        return ex[z, n][0] - (1 - q) * (ac * z * (z - 1) / (z + n) ** (1 / 3) + em * z)

    def stands(z, n, q):
        return all((z + j, n - j) not in ex or weight(z + j, n - j, q) >= weight(z, n, q) for j in (-1, 1))
    here, there = {}, {}
    for s, (z, _) in BODY.items():
        n0 = max(iso[z])[1] - z
        here[s] = stands(z, n0, 1.0)
        there[s] = n0 + z if stands(z, n0, Q) else [z + n for n in range(2 * z) if (z, n) in ex and stands(z, n, Q)][-1]
    move = {s: v for s, v in there.items() if v != max(iso[BODY[s][0]])[1]}
    share = sum(BODY[s][1] for s in move) / sum(v[1] for v in BODY.values())
    be = [weight(4, 4, q) - 2 * weight(2, 2, q) for q in (1.0, Q)]
    ok = all(here.values()) and set(move) == {"Na", "P", "Cl", "K", "Fe"} and share < 0.004 and be[0] > 0 > be[1]
    return ok, ("neutron over proton 1.29 -> %.1f MeV; H-1, C-12, N-14, O-16, Mg-24, S-32, Ca-40 last there too; the "
                "steady one is another for %s, %.1f in 1000 of a body's atoms; beryllium-8 %.2f -> %.1f MeV" % (
                    1.293 + 0.8, ", ".join("%s-%d" % v for v in move.items()), 1e3 * share, *be))


# ------------------------------------------------------------------------------------------------------- B4 the lines
def b4():
    """light's field with whole-number charges: a line turns a charge of n units by 2 pi n, whatever light's strength.
    Its cost goes as 1/q.  A magnet made of spins: (e hbar/2m) x (h/e) has no e in it"""
    turn = lambda unit, lines: (unit * lines) % 1.0
    theirs = turn(1.0 if not mu("B4") else math.sqrt(Q), 1)
    wrong = turn(math.sqrt(Q), 1)                              # if their charges were weaker in one field
    cost = 1 / Q
    e, e2 = 1.0, math.sqrt(Q)
    spin = (e2 * 1 / e2) / (e * 1 / e)
    pole = [cost * v for v in (51700, 410)]                               # TeV, if only light's strength moves
    n = [flux(i) for i in (0, 1)]
    ok = theirs == 0.0 and 0.4 < wrong < 0.5 and spin == 1.0
    return ok, ("our one line turns their electron's wave by %.0f of a turn left over: a whole line for them, "
                "the count is the same (%.1e to %.1e, or %.1e to %.1e for P = 0.6 to 1.2); weaker charges in one field "
                "would leave %.3f "
                "and "
                "are barred; a line costs %.0f times as much; turns a spin just as hard (%.0f); grips against their "
                "bonds "
                "%.0f times as hard; a pole weighs %.0f, %.0f TeV" % (
                    theirs, 0.6 * n[0], 1.2 * n[0], 0.6 * n[1], 1.2 * n[1], wrong, cost, spin, 1 / Q**2, *pole))


def flux(i):
    """lines for P = 1: field^2/(2 mu0) = s/2 on a sphere of radius a"""
    s = 3 * C**4 / (8 * PI * G * ELL[i] ** 2)
    return math.sqrt(4e-7 * PI * s) * 4 * PI * A[i] ** 2 / (2 * PI * HB / EV)


# ------------------------------------------------------------------------------------- B5 what their plane can bear
WAYS = {"thick": (Q, Q), "value": (Q, 1.0), "ours": (1.0, 1.0)}          # light, push: one number for both; light alone


def load(al, push):
    """their field, in their plane's own measure, for one and the same number of lines: energy b^2/2 = lines^2/(al 2)"""
    return 1 / math.sqrt(al * push) if not mu("B5") else math.sqrt(al * push)


def b5():
    out = {k: load(*v) for k, v in WAYS.items()}
    top = {k: SNAP / v for k, v in out.items()}
    ok = abs(out["thick"] - 5) < 1e-9 and abs(out["value"] - 5**0.5) < 1e-9 and top["thick"] < 0.6 < top["value"] < 1.2
    return ok, ("the same lines count %.1f times on a plane five times as thick, %.2f times where light alone differs; "
                "it "
                "bears %.2f, %.2f of our lines; at the face P may be %.2f, %.2f at the most (ours %.1f; our hole wants "
                "0.6 "
                "to 1.2)" % (out["thick"], out["value"], 1 / out["thick"], 1 / out["value"], top["thick"], top["value"],
                 SNAP))


# ----------------------------------------------------------------------------- B6 one hole, two planes that push unlike
def law(s, P):
    """a plane's energy a length, over 4 pi: F = (1 - u) s ((1 + u)^4 r^4 + P^2)^(1/2), u = c^2/4 over distance^2"""
    def F(r, z):
        u = 0.25 / (r * r + z * z)
        return (1 - u) * s * math.sqrt((1 + u) ** 4 * r**4 + P * P)

    def go(t, y):
        r, z, f = y[:3]
        d = r * r + z * z
        u = 0.25 / d
        S = (1 + u) ** 4 * r**4 + P * P
        k = -1 / (1 - u) + 2 * (1 + u) ** 3 * r**4 / S
        gr, gz = -2 * r * u / d * k + 2 * (1 + u) ** 4 * r**3 / S, -2 * z * u / d * k
        co, si = math.cos(f), math.sin(f)
        return [co, si, co * gz - si * gr, F(r, z) - r * r * co]
    return F, go


FAR = 200.0


def plane(T, P, ring=None):
    """a plane that leaves the hole square to its face at latitude T.  ring = (al, r): out to r it is like ours, from
    there on light has strength al; the edge between pulls with what it takes.  Gives height far off, draw over 4 pi,
    the energy, the edge's pull"""
    F, go = law(1.0, P)
    x, lean = 2e-3, 0.0
    lean = -2 * math.sin(T) * math.cos(T) ** 3 / (math.cos(T) ** 4 + P * P)       # d ln W/dT on the face
    T1, h, dT = T + lean * x * x, 0.5 + x, 2 * lean * x
    co, si = math.cos(T1), math.sin(T1)
    y, edge = [h * co, h * si, math.atan2(si + h * dT * co, co - h * dT * si),
               -((h * co) ** 3) / 3], 0.0
    stop = lambda t, y: y[0] - FAR
    if ring:
        near = lambda t, y: (1 + 0.25 / (y[0] ** 2 + y[1] ** 2)) * y[0] - ring[1]
        near.terminal = True
        y = solve_ivp(go, (0, 60), y, rtol=1e-10, atol=1e-12, events=near).y[:, -1]
        r, z, f, _ = y
        F2, go = law(1.0, P / math.sqrt(ring[0]))
        U = lambda r, z: (1 - (0.25 / (r * r + z * z)) ** 2) * r * r                    # the edge's own energy, pull 1
        g = [(U(r + 1e-5, z) - U(r - 1e-5, z)) / 2e-5, (U(r, z + 1e-5) - U(r, z - 1e-5)) / 2e-5]
        t, W2 = [F(r, z) * math.cos(f), F(r, z) * math.sin(f)], F2(r, z)
        a2, b2, c2 = g[0] ** 2 + g[1] ** 2, 2 * (t[0] * g[0] + t[1] * g[1]), t[0] ** 2 + t[1] ** 2 - W2**2
        if b2 * b2 < 4 * a2 * c2:
            raise ValueError("no edge")
        edge = (-b2 + math.sqrt(b2 * b2 - 4 * a2 * c2)) / (2 * a2)
        y = [r, z, math.atan2(t[1] + edge * g[1], t[0] + edge * g[0]), y[3] + edge * U(r, z)]
    stop.terminal = True
    r, z, f, e = solve_ivp(go, (0, 30 * FAR), y, rtol=1e-10, atol=1e-12, events=stop).y[:, -1]
    q = r * r * math.tan(f)
    return z + q / r, q, e, edge, z


def widest(P, al, push):
    """hole at rest between our plane and theirs, no ring: the farthest they may lie apart, and the two heights"""
    P2 = P * load(al, push)
    if max(P, P2) > SNAP:
        return None
    rows = []
    for p in (P, P2):
        top = math.acos(math.sqrt(p / SNAP))
        r = np.array([plane(v * top, p)[:2] for v in np.linspace(0.02, 1, 13)])
        rows.append(r[:int(np.argmax(r[:, 1])) + 1])                                    # draws more the farther: held
    ours, theirs = rows
    best = None
    for h, q in ours:
        want = q / push
        if theirs[0, 1] <= want <= theirs[-1, 1]:
            h2 = float(np.interp(want, theirs[:, 1], theirs[:, 0]))
            if best is None or h + h2 > best[0]:
                best = (h + h2, h, h2, 4 * PI * q)
    return best


def b6():
    bare = [4 * PI * plane(math.radians(v), 0.0)[1] for v in (15, 80)]
    same = [widest(P, 1.0, 1.0 if not mu("B6") else 0.5) for P in (0.6, 0.8, 1.0, 1.2)]
    value = [(P, widest(P, *WAYS["value"])) for P in (0.4, 0.5, 0.6)]
    thick = [(P, widest(P, *WAYS["thick"])) for P in (0.15, 0.25)]
    got = [v[0] if v else 0 for v in same]
    ok = (max(abs(a - b) for a, b in zip(got, (2.00, 1.89, 1.65, 1.24))) < 0.02 and abs(bare[0] + 0.05) < 0.01
          and abs(bare[1] + 2.73) < 0.02 and 1.1 < value[2][1][0] < 1.2 and thick[1][1][0] < 0.3)
    w = [(4.2 / v[-1][1][0]) ** 2 for v in (value, thick)] if ok else (0, 0)
    return ok, ("alike: planes at most %s c apart (READ 2.0 to 1.2), a bare plane pushed off with %.2f to %.2f. Light "
                "alone "
                "0.2: %s. Five times as thick: %s. For planes 4.2 a apart the hole weighs %.0f, %.0f E at the "
                "least" % (
                    ", ".join("%.2f" % v for v in got), -bare[0], -bare[1],
                    "; ".join("P %.1f: %.2f, ours at %.2f, theirs at %.2f" % (p, *v[:3]) for p, v in value),
                    "; ".join("P %.2f: %.2f, %.2f and %.2f" % (p, *v[:3]) for p, v in thick), *w))


# ------------------------------------------------------------------------------------------------ B7 a ring of our kind
def b7():
    """light alone: a ring of our kind round the hole on their side.  Thick plane: no such ring, exactly: the outward
    pull (push^2 r^4 + push P^2/al)^(1/2) is under ours at every r when push = al"""
    r = np.linspace(0.01, 10, 2000)
    out = lambda al, push, P: np.sqrt(push**2 * r**4 + push * P * P / al) - np.sqrt(r**4 + P * P)
    none = all((out(*WAYS["thick"], P) < 0).all() for P in (0.3, 0.6, 1.2))
    some = all((out(*WAYS["value"], P) > 0).all() for P in (0.3, 0.6, 1.2))
    rows, P0 = [], (0.6, 0.8, 1.0, 1.2)
    for P in P0:
        top = math.acos(math.sqrt(P / SNAP))
        h1, q1 = plane(top, P)[:2]
        ring = (Q, max(1.001, math.sqrt(P / math.sqrt(Q) / SNAP)))
        f = lambda T: plane(T, P, ring)[1] - q1
        T2 = brentq(f, 1e-3, top, xtol=1e-5)
        h2, _, _, edge, _ = plane(T2, P, ring)
        rows.append((P, ring[1], edge, h1 + h2, h1 / h2, f(1.1 * T2) > 0))
    # own test: with one edge pull kept, energy gained for a height gained is the draw
    P, T, r0 = 1.0, 0.33, 1.264
    e0 = plane(T, P, (Q, r0))[3]
    pts = []
    for t in (T - 0.01, T + 0.01):
        rr = brentq(lambda v: plane(t, P, (Q, v))[3] - e0, 1.15, 1.4, xtol=1e-8)
        pts.append(plane(t, P, (Q, rr)))
    slope = (pts[1][2] - pts[0][2]) / (pts[1][4] - pts[0][4]) * (1 if not mu("B7") else 0.7)
    mean = (pts[0][1] + pts[1][1]) / 2
    ok = none and some and all(v[5] for v in rows) and abs(slope / mean - 1) < 0.01 and 1.0 < min(v[3] for v in rows)
    return ok, ("thick plane: a ring of ours always shrinks (exact); light alone: it stands. " + "; ".join(
        "P %.1f: ring to %.2f c, edge %.2f s c, planes to %.2f c, our gap %.1f times theirs" % v[:5] for v in rows)
        + ". Energy's slope against the draw: %.4f, %.4f" % (slope, mean))


# ------------------------------------------------------------------------ B8 light turned back where its strength steps
def back(al, b=1.25, edge=0.3, w=1.03, L=60.0):
    """tube of waist 1, light with its electric side along the lines, one lobe; past their edge light has strength al"""
    lines = lambda k: b * b / k
    W = lambda r, k: math.sqrt(r**4 + lines(k))
    Z = W(1.0, 1.0)
    f = lambda r: math.sqrt(W(r, al) ** 2 - Z * Z) - math.sqrt(W(r, 1.0) ** 2 - Z * Z) - 2 * edge * r
    rs = np.linspace(1, 4, 1501)
    v = np.array([f(r) for r in rs])
    i = np.where((v[:-1] > 0) & (v[1:] <= 0))[0]
    step = brentq(f, rs[i[-1]], rs[i[-1] + 1]) if len(i) else 1.0
    x = np.linspace(0, math.sqrt(L + 5), 20001)
    r = 1 + x * x
    way = []
    for k in (1.0, al):
        WW = np.sqrt(r**4 + np.where(r > step, lines(k), lines(1.0)))
        g = np.empty_like(x)
        g[1:] = 2 * x[1:] / np.sqrt(1 - Z * Z / WW[1:] ** 2)
        g[0] = g[1]
        way.append(np.r_[0, np.cumsum((g[1:] + g[:-1]) / 2 * np.diff(x))])

    def at(s):
        mine = s < 0
        rr = float(np.interp(abs(s), way[0 if mine else 1], r))
        k = 1.0 if mine or rr <= step else al
        stiff = k if not mu("B8") else 1 / k
        return stiff * math.sqrt(1 + lines(k) / rr**4), 2 * rr * rr / (rr**4 + lines(k))
    H = lambda y: (1 + 1j / y) * np.exp(1j * y)
    dH = lambda y: (1j - 1 / y - 1j / y**2) * np.exp(1j * y)
    go = lambda s, y: [y[1] / at(s)[0], at(s)[0] * (at(s)[1] - w * w) * y[0]]
    R, y = float(np.interp(L, way[1], r)), None
    y = np.array([H(w * R), at(L)[0] * w * dH(w * R)], complex)
    cut = float(np.interp(step, r, way[1]))
    for p, q in ((L, cut + 1e-9), (cut - 1e-9, 0.0), (0.0, -L)):
        if p > q:
            y = solve_ivp(go, (p, q), y, rtol=1e-6, atol=1e-8, max_step=0.2).y[:, -1]
    R = float(np.interp(L, way[0], r))
    M = np.array([[np.conj(H(w * R)), H(w * R)], [w * np.conj(dH(w * R)), w * dH(w * R)]])
    inn, home = np.linalg.solve(M, [y[0], -y[1] / at(-L)[0]])
    return step, 100 * abs(home / inn) ** 2


def b8():
    got = {k: back(k) for k in (0.5, 0.31, 0.25, Q)}
    ok = all(abs(got[k][1] - v) < 0.8 for k, v in ((0.5, 4), (0.31, 15), (0.25, 22))) and 28 < got[Q][1] < 33
    return ok, "turned back in the tube, in 100: " + ", ".join(
        "%.1f at light %.2f (step at %.2f a)" % (v[1], k, v[0]) for k, v in got.items()) + "; READ 4, 15, 22"


# ----------------------------------------------------------------------------------------------- B9 what light can grip
def b9():
    """pairs made by hard light: as q^3 Z^2 a nucleus, and its logarithm; atoms 1/q^3 as thinly spread"""
    log = lambda z, q: math.log(183 / q * z ** (-1 / 3))
    thick = 0.361 * 1 / (Q**3 * Q**3) * log(7.5, 1) / log(7.5, Q)                             # m, water of theirs
    goes = math.log(4e27) * 9 / 7
    metal = 0.0056 / (Q**3 * Q**3 * (300 * 301) / (82 * 83) * log(300, Q) / log(82, 1))
    column = Q**3 / Q if not mu("B9") else 1.0                                  # kg on a square metre, through a body
    pairs = Q**3 * log(7.5, Q) / log(7.5, 1) * column                                 # chance that a grain makes a pair
    heat = pairs * Q**2 * column / Q**2                                    # what the pair leaves, on 25 times the face
    harm = heat / Q**2                                                                  # bonds are 25 times weaker
    near = [v * math.sqrt(harm) for v in (6000, 8000)]
    ok = 25 < goes * 0.361 < 32 and 3e5 < goes * thick < 4e5 and 100 < near[0] < near[1] < 250
    return ok, ("to stop it to the last grain: %.0f m of our water, %.0f km of theirs, %.0f m of their element 300; a "
                "body "
                "of theirs takes up %.0e of what ours would a kilogram, and is hurt %.1e as much; deadly within %.0f "
                "to %.0f "
                "km, where ours is 6,000 to 8,000 (small mouth); share of E that kills a copy 8e-19, 2.4e-17" % (
                    goes * 0.361, goes * thick / 1e3, goes * metal, heat, harm, *near))


# --------------------------------------------------------------------------------- B10 how light could be so weak there
def b10():
    inv = 1 / 0.118 + 23 / (6 * PI) * math.log(173 / 91.19) + 7 / (2 * PI) * math.log(2000 / 173)
    strong = lambda k: (k * math.exp(-2 * PI / 7 * inv * (1 / k - 1))) ** (7 / 9)
    f = lambda p, l1, l2: sum(kve(1, p * v) / kve(2, p * v) for v in (l1, l2))                       # pull at colour p
    eff = math.sqrt((1 + 125) / 6) if not mu("B10") else 3.0
    p = 1e-3
    odd = lambda l1, l2: (l1 + l2) / 2 * (2 * p / f(2 * p, l1, l2) - 4 * p / f(p, l1, l2)) + 3
    test = odd(1, 5) / odd(eff, eff)
    ok = abs(strong(0.31) / 3e-9 - 1) < 0.4 and abs(test - 1) < 1e-3
    return ok, ("if the strong force thinned with light its scale would be %.0e of ours (READ 3e-9 at 0.31; here "
                "%.0e); "
                "beside a plane that pushes 0.2 our gravity bends as if l were %.2f times as long, so l < %.1f um and "
                "not "
                "10.6 (check %.5f)" % (strong(Q), strong(0.31), eff, 10.607 / eff, test))


# ----------------------------------------------------------------------------------------------------- B11 the amounts
def b11():
    out = []
    for i in (0, 1):
        a, g5 = A[i], G * ELL[i]
        E = 3 * PI * C**4 * a * a / (8 * g5)
        S = PI**2 * a**3 * C**3 / (2 * g5 * HB)
        T = HB * C / (2 * PI * a)
        t = WRITE[i] * a / C
        out.append((E, E / C**2, S / math.log(10), 1.03 * HB * C / a / EV / 1e9, t, t * Q * Q, E / (1.2e10 * Q * Q),
                    math.sqrt(E / t / (4 * PI * 1361)) / 1e3, G * E / C**2, S / math.log(2),
                    E / T / S if not mu("B11") else 2.0))
    ok = abs(out[0][1] - 172) < 1 and abs(out[1][1] - 6.8) < 0.1 and all(abs(v[10] - 1.5) < 1e-9 for v in out)
    names = ("E J|kg|odds, one in 10 to the|grain GeV|out for s|as they live it, s|E over all bonds of their copy|"
             "bright as sunlight at km|pull at 1 m").split("|")
    return ok, "; ".join("%s %.3g, %.3g" % (n, out[0][k], out[1][k]) for k, n in enumerate(names))


# ----------------------------------------------------------------------------------- B12 the names, and the other names
def b12():
    with open(os.path.join(REC, "data", "positions_691.json"), encoding="utf-8") as f:
        walk = dict(json.load(f)["b at 0.2"])
    move = 240 if not mu("B12") else 0
    orbit = {s: walk[z + move] if move else "1s" for s, (z, _) in BODY.items()}
    small = [s for s, o in orbit.items() if o[-1] in "sp"]
    m = drops()[3]
    kg = 0.0
    for z, n in BODY.values():
        N = m.steady(z + 240, Q)
        kg += n * (z + 240 + float(N[len(N) // 2])) * 1.6605e-27
    names = len(set(range(1, 361))) - len(set(range(1, 121)))
    kinds = {walk[z][-1] for z in range(241, 361)}
    ok = not small and 5000 < kg < 8000 and names == 240 and kinds == set("spdfgh")
    return ok, ("their table has our 120 names and %d more. If n became 240 + n: %s; none ends on an s or p orbit, so "
                "none "
                "does what our atoms do, and the body weighs %.0f kg" % (
                    names, ", ".join("%s %s" % v for v in orbit.items()), kg))


# ------------------------------------------------------------------------------------------ B13 what the flip can do
def b13():
    """a still smooth value depends on X^2 - T^2 alone (READ, exact: CORE-792 C2): alike at X and -X.  Solve one that is
    0.2 far off on their side and 1 far off on ours, with clocks nought at the face: does it get there?"""
    x = np.linspace(1e-4, 6, 4001)                                # distance from the face, radii
    h, m = x[1] - x[0], 3.0

    def settle(end, face):                                       # (x f')' = x m^2 (f - end)(...)  linear about its rest
        n = len(x)
        up = np.r_[(x[:-1] + x[1:]) / 2, 0]
        dn = np.r_[0, (x[:-1] + x[1:]) / 2]
        M = np.diag(up + dn + x * m * m * h * h) - np.diag(up[:-1], 1) - np.diag(dn[1:], -1)
        rhs = x * m * m * h * h * end
        M[-1] = 0
        M[-1, -1], rhs[-1] = 1, end
        if face is not None:
            M[0] = 0
            M[0, 0], rhs[0] = 1, face
        return np.linalg.solve(M[:: 1], rhs)
    x = x[::8]
    h = x[1] - x[0]
    ours, theirs = settle(1.0, None), settle(Q, None)
    gap = ours[0] - theirs[0]                                                    # each would take its own value there
    forced = settle(Q, 1.0)
    slope = [abs(x[k] * (forced[k + 1] - forced[k]) / h) for k in (1, 40)]          # a flow into the face: not smooth
    turned = [k for k, v in ep.EIGHT.items() if v[0] < 0]
    amount = "b" not in turned if not mu("B13") else "b" in turned
    ok = gap > 0.79 and slope[0] > 0.05 and amount
    return ok, ("a still value takes one worth on the face, alike on both sides; ours wants 1, theirs 0.2, and forced "
                "to 1 at the face theirs needs a source there (flow %.2f). So the step lies off the face, on their "
                "plane. Of "
                "the eight only %s is a turned sign; b(n) is an amount, and a flip leaves it" % (slope[0],
                 ", ".join(turned)))


# ------------------------------------------------------------------------------------------------- B14 the two files
KEYS = ("differs carried before lines light not_theirs chance must_be flip names body rest place stay bar"
        " story").split()
VERDICTS = {"by itself", "needs a change", "barred", "no difference", "not known"}
LABELS = {"exact", "computed", "estimate", "READ", "deduced", "assumed"}


def b14():
    p, s = os.path.join(HERE, "B-800.md"), os.path.join(HERE, "SHEET-b.tsv")
    if not (os.path.exists(p) and os.path.exists(s)):
        return False, "pages missing"
    page = open(p, encoding="utf-8").read().splitlines()
    rows = [v.split("\t") for v in open(s, encoding="utf-8").read().splitlines()]
    body = rows[1:]
    long_ = [r[1] for r in body if len(r[2].split()) > (40 if r[1] == "story" else 25 if not mu("B14") else 3)]
    bad = [r[1] for r in body if len(r) != 8 or r[5] not in VERDICTS or r[6] not in LABELS]
    last = page[max(i for i, v in enumerate(page) if "For M, in plain words" in v):]
    ok = [r[1] for r in body] == KEYS and not long_ and not bad and len(page) <= 90 and max(map(len, page)) <= 120
    ok = ok and len(last) <= 7
    return ok, "%d rows, too long: %s, bad words: %s; page %d lines, longest %d, last part %d" % (
        len(body), long_ or "none", bad or "none", len(page), max(map(len, page)), len(last))


CHECKS = [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14]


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
            print("%-4s mutant %s" % (MUT, "caught" if caught else "MISSED"), flush=True)
        MUT = None
        print("%d of %d mutants caught, %.0f s" % (len(CHECKS) - missed, len(CHECKS), time.time() - t0))
        return 1 if missed else 0
    bad = 0
    for f in CHECKS:
        ok, text = f()
        bad += not ok
        print("%-4s%s  %s" % (f.__name__.upper(), "ok " if ok else "BAD", text), flush=True)
    print("%d of %d checks pass, %.0f s" % (len(CHECKS) - bad, len(CHECKS), time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
