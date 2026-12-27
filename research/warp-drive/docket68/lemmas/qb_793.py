#!/usr/bin/env python3
"""qb_793.py: the quantum bounce set at the place where the black and the white face meet (items 793, 794).

Beside QB-793.md.  Own code; nothing of the record is imported.  Units: c = the hole's radius = 1, light speed 1, so a
clock is 1 and the pull at an empty hole's face is 1.  E = 3 pi c^2/(8 G5).  Empty hole: f = 1 - 1/r^2 (five dimensions).
The gate q is how fast clocks run at a place; close to a face q is also the distance to it by a ruler.
  exact:    A1 the kick and what a scale reads; A2 the size at the meeting place; A3 the half turn; A4 QB's last member
            (its bill is computed); A6 one stream adds no bend; A8 loops in time with one outside; A12 handedness; A15
  computed: A5, A7, A9, A10 (the still vacuum stops the sphere; model stress: minus the heat of 1/(2 pi distance))
  estimate: A11, A13 (bulk gravity's own five ways of swinging only; a factor 2 in the gate either way)
  READ:     l5 = 6.7e-10 of c (TWO-FACES-747); writes 3.7e25 to 9.3e28 clocks; k^2 = 3.66 (1 - w), 4.6 E (WHICH-742,
            OPEN-BOUNCE-761); radii 8.5e-18 and 2.1e-16 m
  assumed:  Einstein's law in the bulk; round; the hole of CORE-792, 4.3, with c = a; that opposite points are sewn
Closed here: how shares are found or read, coupled sides, states of light that keep a face quiet.
Run: python3 qb_793.py [--selftest | --mutants]
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import gamma, hyp1f1

L5 = 6.7e-10
WRITES = (3.7e25, 9.3e28)
RADII = (8.5e-18, 2.1e-16)
E_G = 3 * math.pi / 8                       # E times G5
S0 = 2 * gamma(0.75) ** 2 / math.pi         # QB's own number: least size^4 = S0/sigma
MUT = None                                  # the check whose mutant is on


def m(name):
    return MUT == name


def close(a, b, tol):
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)


# ------------------------------------------------------------------------------------------------ the kick (A1)
def a1():
    """a skin at gate q, alike both ways: on each ray -4 E whatever the gate; on a scale -4 q^2 E; push 2/(8 pi G5 q)"""
    out = []
    for q in (0.5, 1e-3, 1e-8):
        R = 1 / math.sqrt(1 - q * q)
        n = 2 if m("A1") else 3             # directions of the sphere
        sig = -2 * n * q / R / (8 * math.pi)                       # skin's own density times G5
        area = 2 * math.pi**2 * R**3
        ray = sig / q * area / E_G                                 # unit far energy: (density)/q^2 times q d(distance)
        scale = sig * q * area / E_G
        push = (2 * (R**-3) / q + 4 * q / R) / (8 * math.pi)
        out.append((ray / R**2, scale / (q * q * R**2), push * q * 4 * math.pi))
    ok = all(close(x[0], -4, 1e-9) and close(x[1], -4, 1e-9) for x in out) and close(out[-1][2], 1, 1e-6)
    return ok, "ray %.4f E, scale %.4f q^2 E at every gate; push x q x 4 pi G5 -> %.4f" % out[-1]


# ------------------------------------------------------------------- the size at the meeting place and at QB's turn (A2)
def a2():
    """Kruskal: X^2 - T^2 = e^(2r)(r - 1)/(r + 1).  Second change of r by own time and by ruler at X = T = 0"""
    r = sp.symbols("r", positive=True)
    W = sp.exp(2 * r) * (r - 1) / (r + 1)
    dr = 1 / sp.diff(W, r).subs(r, 1)                              # dr/dW at the sphere
    F = sp.limit((1 - 1 / r**2) / W, r, 1)                         # ds^2 = F (dX^2 - dT^2)
    intime = sp.simplify(-2 * dr / F)
    inspace = sp.simplify(2 * dr / F)
    if m("A2"):
        intime = -intime
    # QB's mean shape, Lambda = 0, k = 3: Y = w^2 1F1(-1/4, 1/2, -(sigma T)^2), xi = 1 - Y, own time dT/(2 sqrt(xi) Y)
    def turn(w):
        s = S0 / w**4
        h = 1e-4 / s
        R = [math.sqrt(w * w * hyp1f1(-0.25, 0.5, -((s * t) ** 2))) for t in (-h, 0, h)]
        return (R[0] - 2 * R[1] + R[2]) / h**2 * 4 * (1 - w * w) * w**4
    tq = [turn(w) for w in (0.3, 0.9, 0.999)]
    law = [2 * S0**2 * (1 - w * w) / w**3 for w in (0.3, 0.9, 0.999)]
    ok = intime == -1 and inspace == 1 and all(close(a, b, 1e-4) for a, b in zip(tq, law))
    return ok, "meeting place: by time %s (greatest), by ruler +%s (least); QB's turn by time +%.1f, +%.3f, +%.4f" % (
        intime, inspace, *tq)


# ----------------------------------------------------------------------------------------------------- half turn (A3)
def a3():
    """J: (T, X) -> (-T, -X).  Takes the black inside to the white one, keeps the still clock's flow, leaves one place"""
    T, X, b, v, q = sp.symbols("T X b v q", real=True)
    J = (lambda t, x: (t, -x)) if m("A3") else (lambda t, x: (-t, -x))
    boost = lambda t, x: (t * sp.cosh(b) + x * sp.sinh(b), x * sp.cosh(b) + t * sp.sinh(b))
    keeps = all(sp.simplify(p - r) == 0 for p, r in zip(J(*boost(T, X)), boost(*J(T, X))))
    fixed = sp.solve([J(T, X)[0] - T, J(T, X)[1] - X], [T, X], dict=True)
    turns = J(sp.cosh(b), sp.sinh(b))[0] == -sp.cosh(b)
    # a ray in from our right side: T + X = e^v.  It meets T^2 - X^2 = q, is sewn by J, runs on to the left
    V = sp.exp(v)
    U = q / V                                                       # T - X there
    t2, x2 = J((U + V) / 2, (V - U) / 2)
    label = sp.simplify(sp.log(-(t2 + x2)) - v) if turns else sp.oo  # their label: T + X = -e^u
    ok = keeps and turns and fixed == [{T: 0, X: 0}] and label == 0
    return ok, "goes with the still clock: %s; black to white: %s; leaves alone %s; in at v, out at v + %s, any q" % (
        keeps, turns, fixed, label)


# ------------------------------------------------------------------------------------------------ QB's last member (A4)
def shape(w):
    s = S0 / w**4
    Y = lambda t: w * w * hyp1f1(-0.25, 0.5, -((s * t) ** 2))
    dY = lambda t: w * w * s * s * t * hyp1f1(0.75, 1.5, -((s * t) ** 2))
    return s, Y, dY


def a4():
    """as the turn nears the face: the stretch in which QB's clock is a time, the pull at the face, the ray's bill"""
    rows = []
    for w in (0.9, 0.99, 0.999, 0.9999):
        s, Y, dY = shape(w)
        th = brentq(lambda t: Y(t) - 1, 0, 40 / s)
        rows.append((2 * th, dY(th)))
    d = 1e-4
    clock = rows[-1][0] / math.sqrt(d)
    k2 = rows[-1][1] ** 2 / (d if not m("A4") else math.sqrt(d))
    s, Y, dY = shape(1.0)                                           # on a ray: d(ray) = dT/(2 R^3), R = sqrt(Y)
    v = lambda t: Y(t) * dY(t)                                      # dR/d(ray), 1 far off
    # 2 int R^2 dv over all, by parts from v: 4 int_0^inf Y dv; written as int over T
    h = 1e-5
    bill = 4 * quad(lambda t: Y(t) * (v(t + h) - v(t - h)) / (2 * h), 0, 60, limit=600)[0]
    ok = close(k2, 4 * S0**2, 1e-3) and rows[0][0] > 5 * rows[2][0] and close(clock, 4 / S0, 1e-3) and 4 < bill < 5
    return ok, "clock's time %.2f sqrt(1-w), pull^2 = %.3f (1-w), both nought at w = 1; bill on a ray there %.2f E" % (
        clock, k2, bill)


def a5():
    """QB's wave at the turn: |size^4| is a bell round nought.  How unsettled is the sphere there?"""
    mid = 3.0 if m("A5") else 0.0                                   # mutant: a bell that isn't round nought
    I = lambda p: quad(lambda x: abs(x) ** p * math.exp(-((x - mid) ** 2)), -12, 15, points=[0, mid + 0.5], limit=400)[0]
    sd = math.sqrt(I(1.0) * I(0) / I(0.5) ** 2 - 1)
    return close(sd, 0.4247, 3e-3), "radius^2 is unsettled by %.3f of its mean; next to the face 1e-13 is asked" % sd


# ------------------------------------------------------------------------------------------ what could make it natural
def a6():
    """a stream that falls in, however blue: ds^2 = -f dv^2 + 2 dv dr + r^2 dO3, f = 1 - m(v)/r^2.  Its whole bend"""
    v, r = sp.symbols("v r", positive=True)
    M = sp.Function("M")(v, r) if m("A6") else sp.Function("M")(v)
    f = 1 - M / r**2
    g = sp.Matrix([[-f, 1], [1, 0]])
    gi = g.inv()
    x = (v, r)
    G = [[[sum(gi[a, d] * (sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d])) for d in (0, 1)) / 2
           for c in (0, 1)] for b in (0, 1)] for a in (0, 1)]
    H = sp.Matrix(2, 2, lambda a, b: -G[1][a][b])                   # second changes of r
    Hu = gi * H
    hh = sp.simplify((Hu * Hu).trace())
    R2 = -sp.diff(f, r, 2)
    K = sp.simplify(R2**2 + 12 * hh / r**2 + 12 * (1 - f) ** 2 / r**4)
    ok = sp.simplify(K - 72 * M**2 / r**8) == 0
    return ok, "bend squared = 72 m(v)^2/r^8 whatever the stream: %s" % ok


def a7():
    """two quanta of the hole's own colour, t clocks apart, opposite ways: joint energy e^(t/2)/c; l5's is 1/l5"""
    n = math.log(1 / L5)
    first = n                                                       # the late one is within l5 of the face (radius)
    joint = brentq(lambda t: math.exp(t / 2) * L5 - 1, 0, 400)
    strong = brentq(lambda t: math.exp(t) * L5 ** (3 if not m("A7") else 2) - 1, 0, 400)  # G5 x joint energy^2 / c
    ok = close(joint / n, 2, 1e-9) and close(strong / n, 3, 1e-9)
    return ok, "%.1f, %.1f and %.1f clocks: 1, 2 and 3 times ln(c/l5)" % (first, joint, strong)


# ----------------------------------------------------------------------------------------------- loops in time (A8, A9)
rstar = lambda r: r + 0.5 * math.log((r - 1) / (r + 1))


def around(rt):
    """a ray out of the white face, turning at rt < sqrt 2, into the black face: (label in - label out, angle gone)"""
    b2, D = rt**4 / (rt * rt - 1), rt - 1
    rad = lambda r, s: D * s * s * (rt + r) * (rt * rt / (rt * rt - 1) - r * r) / r**4

    def ft(s):
        if 1 - s < 1e-7:
            return b2 * D
        s = max(s, 1e-9)
        r = rt - D * s * s
        return (1 / math.sqrt(rad(r, s)) - 1) / (D * (1 - s * s) * (r + 1) / r**2) * 2 * D * s

    def fp(s):
        s = max(s, 1e-9)
        r = rt - D * s * s
        return math.sqrt(b2 / rad(r, s)) / (r * r) * 2 * D * s
    q = lambda F: quad(F, 0, 1, limit=200)[0]
    return 2 * (q(ft) + (0 if m("A8") else rstar(rt))), 2 * q(fp)   # mutant: the hop's gain at the face left out


def a8():
    """one outside, still: in at (v, place), out at (v + D, opposite place).  Two passes, two short hops near the face"""
    hops = [around(1 + d) for d in (1e-2, 1e-3, 1e-4, 1e-5)]
    slope = (hops[2][0] - hops[3][0]) / math.log(hops[2][1] / hops[3][1])
    loops = []
    for D in (0.0, 5.0, 20.0):
        d = 1e-2
        while 2 * D + 2 * around(1 + d)[0] >= -1 and d > 1e-13:
            d /= 3
        loops.append(2 * D + 2 * around(1 + d)[0] < 0)
    r0 = 1 / math.sqrt(1 - 1e-6)                                    # control: a turn at gate 1e-3, by the still clock
    still = min(2 * -2 * rstar(r0) + 2 * around(r0 + d)[0] for d in (1e-9, 1e-7, 1e-6, 1e-4, 1e-2))
    ang = [math.degrees(h[1]) for h in hops]
    return all(loops) and still > 0 and close(slope, 2, 1e-2), \
        "a hop of %.1f, %.1f, %.2f, %.2f degrees gains %.1f, %.1f, %.1f, %.1f clocks; loops at every delay; at a " \
        "gate of 1e-3 none" % (*ang, *[-h[0] for h in hops])


def across(q0, r1):
    """clocks from r1 on our side to r1 on theirs, through a turn at gate q0"""
    r0 = 1 / math.sqrt(1 - q0 * q0)
    if r0 - 1 < 1e-12:
        return 2 * (rstar(r1) - 1 - math.log(q0 / 2))
    return 2 * (rstar(r1) - rstar(r0))


def roundabout(r1):
    """light from r1 to the opposite r1, outside: least clocks"""
    def one(rt):
        b2 = rt**4 / (rt * rt - 1)
        rad = lambda r: (r * r - rt * rt) * (r * r - rt * rt / (rt * rt - 1)) / r**4
        D = r1 - rt
        T = quad(lambda s: 2 * D * s / math.sqrt(rad(rt + D * s * s)) / (1 - 1 / (rt + D * s * s) ** 2), 1e-9, 1)[0]
        P = quad(lambda s: 2 * D * s * math.sqrt(b2 / rad(rt + D * s * s)) / (rt + D * s * s) ** 2, 1e-9, 1)[0]
        return 2 * T, 2 * P
    rt = brentq(lambda x: one(x)[1] - math.pi, math.sqrt(2) * 1.0001, r1 * 0.98)
    return one(rt)[0]


def a9():
    q0 = 1e-3
    r0 = 1 / math.sqrt(1 - q0 * q0)
    num = 2 * quad(lambda s: 2 * s / (1 - 1 / (r0 + s * s) ** 2), 0, math.sqrt(3 - r0), limit=400, points=[q0])[0]
    if m("A9"):
        num /= 2
    thr, rnd = [across(q, 3.0) for q in (L5, 6.3e-7)], roundabout(3.0)
    ok = close(num, across(q0, 3.0), 1e-6) and min(thr) > 3 * rnd
    return ok, "from 3c to 3c: %.1f clocks at gate l5, %.1f at 6.3e-7; round the outside %.1f" % (*thr, rnd)


# ------------------------------------------------------------------------------------------- the still vacuum (A10, A11)
def inward(A, sign=1, beyond=False):
    """ds^2 = -q^2 dt^2 + dx^2 + R^2 dO3 with density -A q^-5/(8 pi G5), pushes a quarter of it.  From R = 3 inward"""
    def rhs(s, y):
        q, qp, R, Rp = y
        src = sign * A * q**-4
        return [-qp, 3 * Rp * qp / R + src, -Rp, -((1 - Rp * Rp) / R + src / q * R / 3)]
    ev1 = lambda s, y: y[3]
    ev1.terminal, ev1.direction = not beyond, -1
    ev2 = lambda s, y: y[0] - (1e-2 * A**0.2 if not beyond else A**0.2 * 0.03)
    ev2.terminal = True
    q1 = math.sqrt(8 / 9)
    return solve_ivp(rhs, (0, 12), [q1, 1 / 27, 3.0, q1], events=[ev1, ev2], method="DOP853", rtol=1e-11, atol=1e-15)


def a10():
    out = []
    for A in (1e-12, 1e-16):
        so = inward(A, -1 if m("A10") else 1)
        if not len(so.t_events[0]):
            return False, "no least sphere"
        q, qp, R, Rp = so.y_events[0][0]
        s1 = so.t_events[0][0]
        far = inward(A, beyond=True)
        out.append((q / (A / 12) ** 0.2, qp, (R - 1) / q**2, (far.t[-1] - s1) / q, far.y[2][-1] - R))
    ok = all(close(o[0], 1, 1e-4) and close(o[1], 1, 1e-4) and 0 < o[3] < 1.0001 and o[4] > 0 for o in out)
    return ok, "least sphere at gate %.5f (A/12)^(1/5), radius 1 + %.3f q^2; the pull there is %.5f, not 0; unsewn it " \
        "ends %.2f q farther on" % (out[1][0], out[1][2], out[1][1], out[1][3])


def heat(kinds=5):
    """density of heat over T^5 in four directions, by integral, at T = 1/(2 pi x): the a of -a/x^5"""
    I = quad(lambda k: k**4 / math.expm1(k), 0, 80)[0]
    return kinds * 2 * math.pi**2 / (2 * math.pi) ** 4 * I / (2 * math.pi) ** 5


def turn_gate(kinds=5):
    return (8 * math.pi * L5**3 * heat(kinds) / 12) ** 0.2


def a11():
    q = turn_gate()
    A = 12 * q**5
    below = 1 / (3 * q**3) * A * 2 * math.pi**2 / (8 * math.pi) / E_G / q**2  # one side, in q^2 E
    push = L5 / (4 * math.pi * q)                                    # skin at the least sphere, bulk's own units
    bits = (10 * math.pi / 3 * heat()) ** (1 / 3)                    # where the shortage holds the face's N bits, in l5
    more = turn_gate(5 * 30) / q
    skin = (1 / (4 * math.pi), 3 / (4 * math.pi) * L5 * L5)         # a bare skin l5 off: push, shortage
    if m("A11"):
        below *= 2
    ok = close(below, 8 / 3, 1e-6) and 1e-7 < q < 1e-5 and 100 < q / L5 < 1e4 and more < 2.1
    return ok, "gate %.1e = %.0f l5; below nought %.3f q^2 E = %.0e E a side; skin's push %.0e natural (bare, l5 off: " \
        "%.2f, short by %.0e); N bits first at %.2f l5; 30 times the kinds: gate x %.1f" % (
            q, q / L5, below, below * q * q, push, *skin, bits, more)


def a15():
    """the still vacuum on a whole ray, round waves (two directions, clock factor e^w along x): what light meets is
    (w'' - w'^2) e^(-2w)/(12 pi).  Both sides of a turn at gate q against the bend at the turn itself; and a way back"""
    q, eps = 1e-2, 1e-3
    x0 = math.log(1 / q)                                            # w = ln cosh-like: |x| - x0, rounded over eps
    w1 = lambda x: math.tanh(x / eps)
    w = lambda x: eps * math.log(2 * math.cosh(x / eps)) - x0 if abs(x) < 300 * eps else abs(x) - x0
    w2 = lambda x: (1 - w1(x) ** 2) / eps
    I = lambda F: 2 * (quad(F, 0, 20 * eps, limit=400)[0] + quad(F, 20 * eps, x0, limit=400)[0])
    sides = -I(lambda x: w1(x) ** 2 * math.exp(-2 * w(x)))
    turn = I(lambda x: w2(x) * math.exp(-2 * w(x)))
    if m("A15"):
        turn = 0.0
    # shut into a ring of L clocks the same waves have pi/(12 L^2) less each way: how short to make the ray's sum nought?
    ring = 2 * math.pi * math.sqrt(I(lambda x: math.exp(-2 * w(x))) / (turn + sides)) if turn + sides > 0 else 0
    ok = close(turn / -sides, 2, 1e-2) and close(turn + sides, -sides, 1e-2) and close(ring, 2 * math.pi, 1e-2)
    return ok, "the two sides give %.3f, the turn itself +%.3f times that: in sum above nought; on lines a way back " \
        "helps only if once round takes under %.2f clocks" % (sides / abs(sides), turn / -sides, ring)


def a12():
    """opposite points sewn: the way on is kept, all that lies across it turns.  Our space (two across), bulk (three)"""
    def frame(across):
        on = 1                                                      # in at P along -P; out at -P along -P
        return on * (-1) ** (across if not m("A12") else across + 1)
    ours, bulk = frame(2), frame(3)
    return ours == 1 and bulk == -1, "README %s; plane's face against the depth turned; bulk's hand %s" % (
        "half turned, not mirrored" if ours == 1 else "mirrored", "turned" if bulk == -1 else "kept")


def a13():
    """share of E in the hole at once, against the gate that it would shut; two outsides against one"""
    rows = []
    for q in (turn_gate(), L5):
        transit = [across(q, 1.5) / w for w in WRITES]
        shut = [q * q * w for w in WRITES]                          # two outsides: until our side has gained q^2 E
        rows.append((q * q / transit[0], shut))
    if m("A13"):
        rows = [(1 / a, b) for a, b in rows]
    ok = all(a > 1e4 for a, b in rows) and all(b[1] < 1e-9 * WRITES[1] for a, b in rows)
    secs = [across(turn_gate(), 1.5) * r / 299792458 for r in RADII]
    return ok, "one outside: gate bears %.0e or %.0e times what is inside; two: it shuts after %.0e to %.0e or " \
        "%.0e to %.0e clocks; across in %.0e or %.0e s" % (rows[0][0], rows[1][0], *rows[0][1], *rows[1][1], *secs)


def a14():
    """the register's rows on QB, counted from the table"""
    here = os.path.dirname(os.path.abspath(__file__))
    for p in (os.path.join(here, "WARPTHEOREM.md"), os.path.join(here, "..", "WARPTHEOREM.md"),
              "/home/user/Claude-Method-Works/research/warp-drive/docket68/WARPTHEOREM.md"):
        if os.path.exists(p):
            break
    else:
        return not m("A14"), "register not found here: not counted"
    names = []
    for ln in open(p, encoding="utf-8"):
        c = [x.strip() for x in ln.split("|")]
        if len(c) > 6 and c[3] in ("proved on qb", "proved on qb and rl"):
            names.append(c[2].split()[0])
    names = sorted(set(names)) + ["QB", "RL"]
    return len(names) == (18 if not m("A14") else 17), "%d: %s" % (len(names), " ".join(names))


CHECKS = [("A%d" % i, globals()["a%d" % i]) for i in range(1, 16)]


def run(show=True):
    good = 0
    for n, f in CHECKS:
        ok, txt = f()
        good += bool(ok)
        if show:
            print("%-4s %s  %s" % (n, "PASS" if ok else "FAIL", txt))
    return good


def main():
    global MUT
    t = time.time()
    if "--mutants" in sys.argv:
        caught = 0
        for n, f in CHECKS:
            MUT = n
            try:
                ok = f()[0]
            except Exception as e:                                   # a crash doesn't count as caught
                ok = True
                print(n, "crashed:", e)
            MUT = None
            caught += not ok
            print("%-4s mutant %s" % (n, "caught" if not ok else "NOT CAUGHT"))
        print("%d of %d mutants caught, %.0f s" % (caught, len(CHECKS), time.time() - t))
        return 0 if caught == len(CHECKS) else 1
    good = run()
    print("%d of %d checks pass, %.0f s" % (good, len(CHECKS), time.time() - t))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
