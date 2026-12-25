#!/usr/bin/env python3
"""check_736.py -- items 736 to 740: a second reader's own count of the figures in the brief.

Own route throughout; nothing is imported from the record.  Units: G = c = hbar = 1, the hole's radius 1, clock r_h/c.
Shapes: ds2 = -f dt2 + dx2/h + R2 (round d-sphere), d = 3 in five dimensions.  Empty hole f = h = 1 - 1/R2.  The family
with a throat: f = h = 1 - 1/R2, R2 = x2 + a2.  E = 3 pi/8, N = pi2/2 nats, kappa = 1.
  C1  (exact, computed) the empty hole's whole form; bridges; the middle's life; the slices of most room
  C2  (exact) which face comes first along light
  C3  (exact) the null energy for light straight through
  C4  (exact) the river: closing-in, its peak, the share of the turn, the time across
  C5  (exact) the pull along the corridor, from the full curvature in five dimensions; other dimensions by formula
  C6  (exact) the plane's own tension against that pull (tension of the plane READ: 3/(4 pi G l))
  C7  (exact) shares per bit
  C8  (exact) Page's mean and the spare bits (that the throat's area counts the sharing is ASSUMED)
  C9  (computed from 735's table, READ) how often E is lost while the sharing grows evenly
  C10 (exact, on an ASSUMED law) how much sharing light needs that turns
  C11 (computed) 12 rows at random of each table: faces, glow, least sphere; and the bill of the wormhole rows
  C12 (exact) two places
  C13 (computed) the same rows at the board's numbers, against what its table prints (its numbers copied in, READ)
Run: python3 -B check_736.py [--selftest | --mutants]     (about 25 s; numpy, scipy, sympy, mpmath)
"""
import csv
import math
import os
import random
import sys

import mpmath as mpm
import numpy as np
import sympy as sp
from mpmath import mpf
from scipy.integrate import quad
from scipy.optimize import brentq

PI, LN2, MUT = math.pi, math.log(2), {}
E, NN = 3 * PI / 8, PI ** 2 / 2
REC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "")
near = lambda a, b, t=1e-6: abs(a - b) <= t * max(1, abs(b))


# ------------------------------------------------------------------ C1: the empty hole whole
def c1():
    r, V = sp.symbols("r V", positive=True); n = 3 if not MUT.get("four-sphere") else 4
    g = -sp.exp(2 * r) * (r - 1) / (r + 1)                          # U V as a function of R: nought at R = 1, one at 0
    ru, rv = V / sp.diff(g, r), (g / V) / sp.diff(g, r)             # dR/dU at fixed V; dR/dV at fixed U = g/V
    dU = lambda q: sp.diff(q, r) * ru
    dV = lambda q: sp.diff(q, r) * rv + sp.diff(q, V)
    F = (r + 1) ** 2 * sp.exp(-2 * r) / r ** 2                      # ds2 = - F dU dV + R2 dOmega
    ruv, lf = dV(ru), sp.log(F)
    ric = [dU(ru) - dU(lf) * ru, dV(rv) - dV(lf) * rv, -dV(dU(lf)) - n * ruv / r,
           (n - 1) + (4 * r * ruv + (n - 1) * 4 * ru * rv) / F]
    empty = max(abs(float(q.subs({r: a, V: b}))) for q in ric for a, b in ((.4, .7), (1, 1.3), (1.9, 2.2)))
    ends = (float(g.subs(r, 0)), float(g.subs(r, 1)), float(F.subs(r, 1)))
    # a moment of the outside's clock: dl = dR/sqrt f, so R2 = 1 + l2 on both sides
    l = 1.7; R = brentq(lambda q: quad(lambda u: 2 * (1 + u * u) / math.sqrt((1 + u * u) + 1), 0, math.sqrt(q - 1))[0]
                        - l, 1 + 1e-12, 9)
    life5 = 2 * quad(lambda q: q / math.sqrt(1 - q * q), 0, 1)[0]
    life4 = 2 * quad(lambda q: math.sqrt(q / (1 - q)), 0, 1)[0]
    # slices of most room: p = R3 sqrt(-f) at the least sphere R0; both clocks run on
    s = math.sqrt(2 / 3); rows = []
    for d in (1e-2, 1e-3, 1e-4):
        R0 = s + d; p2 = R0 ** 4 * (1 - R0 ** 2); p = math.sqrt(p2); y = math.sqrt(1 - R0)
        rad = lambda q: math.sqrt((1 - 1 / q ** 2) * q ** 6 + p2)
        reg = lambda u: (p / ((1 - 1 / (R0 + u * u) ** 2) * rad(R0 + u * u)) - .5 / (R0 + u * u - 1)) * 2 * u
        t = -(quad(reg, 1e-7, y - 1e-7, limit=300)[0] + quad(reg, y + 1e-7, math.sqrt(6 - R0), limit=300)[0]
              + quad(lambda q: p / ((1 - 1 / q ** 2) * rad(q)), 6, np.inf)[0] + .5 * math.log(5 / (1 - R0)))
        L = 2 * quad(lambda u: 2 * u * (R0 + u * u) ** 3 / rad(R0 + u * u), 1e-7, math.sqrt(6 - R0), limit=300)[0]
        rows.append((abs(t), L))
    grow = (rows[2][1] - rows[1][1]) / (rows[2][0] - rows[1][0])
    # least radius 1 for any two clock times: T = m X + n (sqrt(X2 + e2) - e), slopes tanh t on each side
    bad = 0
    for tl in (-9, -2, 0, 1.5, 8):
        for tr in (-8, -1, 0, 3, 9):
            a, b = -math.tanh(tl), math.tanh(tr); X = np.linspace(-6, 6, 4001); m, k = (a + b) / 2, (b - a) / 2
            T = m * X + k * (np.sqrt(X * X + .01) - .1); dT = m + k * X / np.sqrt(X * X + .01)
            bad += bool(abs(dT).max() >= 1 or (T * T - X * X).max() > 1e-15)  # T2 - X2 = U V <= 0 is R >= 1
    ok = empty < 1e-9 and ends[0] == 1 and ends[1] == 0 and ends[2] > 0 and near(R * R, 1 + l * l) and bad == 0
    ok = ok and near(life5, 2) and near(life4, PI) and near(grow, math.sqrt(2), 2e-3)
    return ok, "empty to %.0e, smooth at R = 1, end at UV = 1; R2 = 1 + l2; life %.4f and %.4f; late slice: least R " \
        "%.4f, longer by %.4f a clock (both clocks run on; half that if one does; kept at R = .5 it would be %.2f: " \
        "this is the slice of most room, not the longest); slices of least R 1: %d of 25 pairs of times fail" % (
            empty, life5, life4, s, grow, 2 * math.sqrt(3), bad)


def c2():
    """signs only.  Empty hole on U = 0: out on the far side V < 0, on ours V > 0.  dR/dU = V/g', g' < 0 at R = 1.
    A sphere on a white face lets light of both kinds grow going out: dR/dU > 0 and dR/dV > 0 near it, black: both < 0"""
    r = sp.Symbol("r"); gp = float(sp.diff(-sp.exp(2 * r) * (r - 1) / (r + 1), r).subs(r, 1))
    kind = lambda V: "white" if V / gp > 0 else "black"
    first = (kind(-1), kind(1))
    # the family: along light going in (v fixed, x falls) R falls to a and grows again; the other light: dR/d.. = f R'/2
    a = 1.3 if MUT.get("wide") else .6
    b2 = 1 - a * a
    if b2 <= 0:
        return False, "no faces"
    f = lambda x: 1 - 1 / (x * x + a * a)
    b = math.sqrt(b2); seen = []
    for x0 in (b, -b):
        before, after = f(x0 + 1e-6), f(x0 - 1e-6)
        seen.append("black" if before > 0 > after else "white" if before < 0 < after else "?")
    return first == ("white", "black") and seen == ["black", "white"], \
        "empty, along U = 0: %s then %s; family, a = .6, along light going in: %s then %s" % (*first, *seen)


# ------------------------------------------------------------------ C3, C5: light through, the pull
def bill(a, d=3):
    """integral of T_kk along x (unit energy), and that times the throat's room"""
    om = 2 * PI ** ((d + 1) / 2) / math.gamma((d + 1) / 2)
    v = quad(lambda x: -d * a * a / (x * x + a * a) ** 2, -np.inf, np.inf)[0] / (8 * PI)
    return v, v * om * a ** (d if not MUT.get("wrong room") else 0) * (1 if not MUT.get("wrong room") else 2)


def c3():
    v, m = bill(1.0); w = bill(.5)[1]
    return near(m, -PI * E) and near(w, -PI * E / 4), \
        "%.4f a unit of room, %.4f = %.4f E over the throat's room at a = 1; at a = .5 %.4f E (goes as a2)" % (
            v, m, m / E, w / E)


def c4():
    x, a = sp.symbols("x a", positive=True); R = sp.sqrt(x ** 2 + a ** 2); v = 1 / R
    if MUT.get("slow river"):
        v = 1 / R ** 2
    close = sp.simplify(sp.diff(R ** 3 * v, x) / R ** 3 - 2 * x / R ** 3)
    peak = sp.solve(sp.diff(2 * x / R ** 3, x), x)
    share = float((sp.diff(R, x)).subs(x, a).subs(a, 1))            # dR/dx goes from -1 to 1
    share2 = quad(lambda q: 1 / (1 + q * q) ** 2, 0, 1)[0] / (PI / 4)
    T = 2 * quad(lambda q: 1 / float(v.subs({x: q, a: 1})), 0, math.sqrt(3))[0]
    ahead = -float((2 * x / R ** 3).subs({x: .1, a: 1})), float((2 * x / R ** 3).subs({x: .1, a: 1}))
    ok = close == 0 and len(peak) == 1 and sp.simplify(peak[0] ** 2 - a ** 2 / 2) == 0 and near(share, .7071, 1e-4)
    return ok and near(T, 4.7811, 1e-4), "closing-in 2x/R3; peak x2 = a2/2; %.3f of the turn of dR/dx within |x| < a " \
        "(%.3f of the null energy); %.4f clocks; growth behind %.3f, ahead %.3f, at the throat itself 0" % (
            share, share2, T, *ahead)


def curvature():
    """Einstein's tensor of the family in five dimensions, in the river's own coordinates, by brute force"""
    T, x, a, p, q, s = sp.symbols("T x a p q s", positive=True); X = (T, x, p, q, s); R2 = x ** 2 + a ** 2
    v = 1 / sp.sqrt(R2)
    g = sp.zeros(5); g[0, 0], g[0, 1], g[1, 0], g[1, 1] = v ** 2 - 1, v, v, 1
    g[2, 2], g[3, 3], g[4, 4] = R2, R2 * sp.sin(p) ** 2, R2 * sp.sin(p) ** 2 * sp.sin(q) ** 2
    gi = sp.zeros(5); gi[0, 0], gi[0, 1], gi[1, 0], gi[1, 1] = -1, v, v, 1 - v ** 2
    for i in (2, 3, 4):
        gi[i, i] = 1 / g[i, i]
    n = range(5)
    G = [[[sp.simplify(sum(gi[i, m] * (sp.diff(g[m, j], X[k]) + sp.diff(g[m, k], X[j]) - sp.diff(g[j, k], X[m]))
                           for m in n) / 2) for k in n] for j in n] for i in n]
    ric = lambda j, k: sum(sp.diff(G[i][j][k], X[i]) - sp.diff(G[i][j][i], X[k]) for i in n) + sum(
        G[i][i][m] * G[m][j][k] - G[i][k][m] * G[m][j][i] for i in n for m in n)
    at = {p: 1.1, q: .7}
    Rc = {(j, k): sp.simplify(ric(j, k)) for j in n for k in n if gi[j, k] != 0}
    S = sum(gi[j, k] * Rc[j, k] for j, k in Rc)
    ein = lambda j, k: sp.lambdify((x, a), (Rc[j, k] - g[j, k] * S / 2).subs(at), "math")
    return ein(0, 0), ein(0, 1), ein(1, 1)


def c5():
    g00, g01, g11 = curvature(); out = []; pull2 = 6 if MUT.get("no kappa") else 2
    for a in (1.0, .6, 1.7):
        x = 1e-9; v = 1 / a; e = lambda F: F(x, a) / (8 * PI)
        ride = (e(g00) - 2 * v * e(g01) + v * v * e(g11), e(g11))    # rider moves with dx/dT = -v
        # at rest: x is the same and d/dt = d/dT, so G^x_x = g^xT G_Tx + g^xx G_xx, and G^t_t = G^T_T as G^x_T = 0
        gxx = v * e(g01) + (1 - v * v) * e(g11)
        gtt = -e(g00) + v * e(g01)
        gxt = v * e(g00) + (1 - v * v) * e(g01)                     # G^x_T, nought when nothing flows
        out.append((a, -gxx, -gtt, ride, gxt))
    room = 2 * PI ** 2; one, thin, wide = out
    ok = near(one[1] * room, pull2 * E) and near(-one[3][1] * room, 4 * E) and all(abs(o[3][0]) < 1e-7 for o in out)
    ok = ok and all(near(-o[3][1], 3 * (1 + o[0] ** 2) / (o[0] ** 4 * 8 * PI)) and abs(o[4]) < 1e-7 for o in out)
    ok = ok and near(wide[1] / wide[2], wide[0] ** 2) and near(thin[2] / thin[1], 1 / thin[0] ** 2)
    # d round directions, a = 1, over 8 pi: still d(d-1)/2, riding d(d+1)/2, density for the rider d(d-3)/2
    more = []
    for d in range(2, 9):
        om = 2 * PI ** ((d + 1) / 2) / math.gamma((d + 1) / 2); M, k = d * om / (16 * PI), (d - 1) / 2
        more.append((d + 2, d * (d - 1) / 2 / (8 * PI) * om / (k * M), d * (d + 1) / 2 / (8 * PI) * om / (k * M),
                     d * (d - 3) / 2))
    ok = ok and all(near(m[1], 2) for m in more)
    return ok, "a = 1: still %.4f E, riding %.4f E; tension over density %.4f (a = 1.7, a2 = 2.89), %.4f (a = .6, " \
        "1/a2 = 2.778); rider's density %.0e; riding in 4, 5, 6 dimensions: %.2f, %.2f, %.2f kappa E, and only in 5 " \
        "is the density nought" % (
            one[1] * room / E, -one[3][1] * room / E, wide[1] / wide[2], thin[2] / thin[1], one[3][0],
            more[0][2], more[1][2], more[2][2])


# ------------------------------------------------------------------ C6 to C10
def c6():
    c, out = 299792458.0, []
    for t, l in ((3.0e-26, .667e-9), (7.0e-25, 10.607e-6)):
        r, G = c * t, 1.0; sig = 3 / (4 * PI * G * l); e = 3 * PI * r * r / (8 * G)
        pull, own, freed = 2 * e / r, sig * 4 * PI * r * r, sig * 4 * PI / 3 * r ** 3 * (3 if MUT.get("freed") else 1)
        out.append((r, own / pull, freed / e, 4 / PI * r / l, 8 * r / (3 * PI * l)))
    lp2 = 2.61228e-70                                               # and the radius that 2.5e28 bits ask, G5 = l G4
    fit = [(2 * 2.5e28 * LN2 * l * lp2 / PI ** 2) ** (1 / 3) / c for l in (.667e-9, 10.607e-6)]
    ok = all(near(o[1] / o[3], 1) and near(o[2] / o[4], 1) for o in out)
    return ok, "own tension over the pull %.2e and %.2e (for one riding along half that); freed %.2e and %.2e E; r " \
        "for 2.5e28 bits: %.2e and %.2e light-seconds" % (out[0][1], out[1][1], out[0][2], out[1][2], *fit)


def c7():
    bits = NN / (LN2 if not MUT.get("nats") else 1)
    turn, pull = PI * E / bits, 2 * E / bits
    return near(turn, .52, .002) and near(pull, .33, .002), "turn %.4f hbar c/r of energy (times r/c: %.4f hbar), " \
        "pull %.4f hbar c/r2, a bit" % (turn, turn, pull)


def page(n, k):
    m, M = 2 ** n, 2 ** (n + k)
    return mpm.digamma(m * M + 1) - mpm.digamma(M + 1) - mpf(m - 1) / (2 * M)


def c8():
    mpm.mp.dps = 90; gap = max(abs(float((n * mpm.log(2) - page(n, k)) * 2 ** (k + 1) / (1 - mpf(4) ** -n)) - 1)
                               for n in (4, 8, 12) for k in (3, 8, 20))
    nats = 2.5e28 * (LN2 if not MUT.get("base") else 1e6)
    k = next(k for k in range(200) if 1 - (1 - mpf(2) ** -(k + 1) / nats) ** (mpf(1) / 3) < mpf("1e-48"))
    last = float(mpf(2) ** -(k + 1) / nats / 3)
    room = near(2 * PI ** 2 * .7 ** 3 / 4 / NN, .7 ** 3)
    return gap < .02 and k == 64 and room, "short of full by 2^-(k+1) nats (within %.0e, a factor 1 - 4^-n); " \
        "a3 = S/N; %d spare bits (then 1 - a = %.1e; 63 give %.1e)" % (gap, k, last, 2 * last)


A735 = np.array([4.3e-5, .2, .5, .75, .9, .99]); L735 = np.array([5e7, 3e23, 8e26, 9e28, 1e31, 3e37])


def c9():
    out = []; power = 1 if MUT.get("a not cubed") else 3
    for how in ("log-log", "log-linear"):
        life = (lambda a: np.exp(np.interp(np.log(a), np.log(A735), np.log(L735)))) if how == "log-log" else \
            (lambda a: np.exp(np.interp(a, A735, np.log(L735))))
        a = np.concatenate([np.geomspace(4.3e-5, .02, 60000), np.linspace(.02, 1, 60000)[1:]]); s = a ** power
        y = 1 / life(a); tail = np.concatenate([np.cumsum(((y[1:] + y[:-1]) / 2 * np.diff(s))[::-1])[::-1], [0]])
        for T in (4e25, 9e28):
            out.append((T * tail[0], T * tail[np.searchsorted(a, .2)], s[np.argmax(T * tail < .1)]))
    ok = near(out[0][2], .020, .1) and .3 < out[1][2] < .45 and 1e5 < out[0][0] < 1e6
    return ok, "table joined by powers: E lost %.1e and %.1e times in all (from a = 4.3e-5 on; %.2g and %.2g times " \
        "from a = .2 on); under a tenth of E from share %.3f and %.2f on.  Joined by straight lines in a: %.0e and " \
        "%.0e times" % (
            out[0][0], out[1][0], out[0][1], out[1][1], out[0][2], out[1][2], out[2][0], out[3][0])


def c10():
    """A = 2 pi2 R3 along the family's light, a = 1; Theta = theta + 4 S'/A.  So S' = A (Theta - theta)/4"""
    lim = brentq(lambda R: R ** 3 - 1 - (1 if not MUT.get("two N") else 2), 1, 3)
    way = np.linspace(-math.sqrt(lim ** 2 - 1), 0, 4001); R = np.sqrt(way ** 2 + 1); theta = 3 * way / R ** 2
    gain = lambda Theta: np.trapezoid(2 * PI ** 2 * R ** 3 / 4 * (Theta - theta), way) / NN
    build = [gain(0 * way), gain(-.3 * way), gain(-2 * way)]        # Theta falls, and is nought at the throat
    alone = gain(-3 + 0 * way)                                      # Theta never grows here either: S' < 0 at the throat
    ok = near(lim, 2 ** (1 / 3)) and near(build[0], 1, 1e-4) and build[2] > build[1] > 1 and alone < 0
    # light that then gets out far, S kept within 0 and N.  On the way out theta = 3x/R2 stands above Theta = q between
    # x2 and x1, and S falls by F(q) there: F(q) <= 1.  In units of N, S' = q R3 - 3 x R.  The mirror image: light from
    # far off can be turned, and gets out no further than this
    R3 = lambda x: (1 + x * x) ** 1.5
    ends = lambda q: ((3 - math.sqrt(9 - 4 * q * q)) / (2 * q), (3 + math.sqrt(9 - 4 * q * q)) / (2 * q))
    grow = lambda q, u, v: quad(lambda x: q * R3(x) - 3 * x * math.sqrt(1 + x * x), u, v)[0]
    q = brentq(lambda q: -grow(q, *ends(q)) - 1, .3, 1.4999); x2 = ends(q)[0]
    far = brentq(lambda X: grow(q, 0, x2) - grow(q, 0, -X) - 1, 1e-9, 1); far = math.sqrt(1 + far * far)
    ok = ok and near(far, 1.0689, 1e-4)
    return ok, "R3 = 1 + 1: R = %.4f; S builds by %.4f, %.3f, %.3f N from there to the throat if S isn't falling at " \
        "the throat; with Theta = -3 all along (the law holds) it falls by %.2f N.  To get out far " \
        "it must start within %.4f" % (lim, *build, -alone, far)


# ------------------------------------------------------------------ C11: rows at random
# my own numbers for each row drawn: name, constants, where I look (x from, to), then what the row says: the number of
# faces and the least sphere (- for none).  The glow is read from the row and worked out in c11
ROWS = """BH-T08 M=0.1,L=0.3 0.01 20 2 - | BH-L03 e=0.001 0.001 1 0 - | BH-T83 b=0.4,g=0.05,k=0.01 0.01 40 2 -
BH-T65 M=1.0,z=1.3 0.01 40 2 - | BH-T41 M=1.0,Q=1.1 1.21 40 1 - | BH-T33 M=1.0,q=-0.6 0.01 40 1 -
BH-T55 M=1.0,Q=0.5 0.001 40 2 - | BH-T10 M=1.0,l=3.0 0.01 40 1 - | BH-T34 M=1.0,r0=1.7 1.7 40 1 1.7
BH-L09 M=1.0,e=0.01 2 40 0 2.0 | BH-L10 M=1.0,a=2.5 2.5 40 0 2.5 | BH-T14 M=1.7,l=2.0 0.01 40 1 -
WH-T5 M=0.4,L=5.0 0.01 40 2 - | WH-T7 r0=1.3,D=7 0.1 40 1 - | WH-T2 M=1.0,q=0.8 0.01 40 2 -
WH-T38 A=1.2,L=2.0 0.01 40 1 - | WH-T12 M=1.0 0.01 40 1 - | WH-T18 M=1.0 0.01 40 1 - | WH-T9 m=3.0,q=1.1 0.1 40 2 -
WH-T40 rh=1.3 0.01 40 1 - | WH-T3 M=1.0 0.01 40 1 - | WH-T30 m=1.0,a=1.2 -40 40 2 1.2 | WH-T31 m=1.0 -40 40 1 2.0
WH-T36 M=1.0 0.01 40 1 - | BB-5D-NULL a=1.3 -40 40 1 1.3 | SHELL-LAMBDA M=0.1,a=0.5,L=0.3 -2.9 2.9 2 0.5
DEFECT b=0.7 -40 40 0 0.7 | SELF-DUAL-5D a=1.0,k=0.7,l=0.3 -40 40 0 1.0 | PHANTOM-FLUID a=1.0,w=-1.5 1 40 0 1.0
CASIMIR a=1.2 1.2 40 0 1.2 | TF-5D-NULL a=1.0 1 40 1 1.0 | SHELL M=1.0,a=2.5 -40 40 0 2.5
BOUNCE-SV M=1.0,a=2.5 -40 40 0 2.5 | BEYOND-HORNDESKI M=1.0,al=0.1,la=0.9 1.95 40 0 1.96995
EGB-VACUUM s=0.6 -5 5 0 1.0 | BRANE-BK M=1.0,a=2.5 2.5 40 0 2.5"""
PAR, SAYS = {}, {}
for name, con, lo, hi, faces, least in (t.split() for q in ROWS.splitlines() for t in q.split(" | ")):
    PAR[name] = ({k: float(v) if "." in v else int(v) for k, v in (c.split("=") for c in con.split(","))},
                 float(lo), float(hi))
    SAYS[name] = int(faces), None if least == "-" else float(least)
NS = dict(sqrt=mpm.sqrt, exp=mpm.exp, atan=mpm.atan, asin=mpm.asin, cosh=mpm.cosh, Abs=abs, pi=mpm.pi,
          Rational=lambda a, b: mpf(a) / b)


def drawn(i, kind):
    rs = [r for r in csv.DictReader(open(REC + kind + "-736.tsv"), delimiter="\t", quoting=csv.QUOTE_NONE)
          if r["f"].strip() and r["h"].strip() and r["R"].strip()]
    return random.Random(736000 + i).sample(rs, 12)


def fn(text, par):
    c = compile(text, "row", "eval"); ns = dict(NS, **{k: mpf(str(v)) if isinstance(v, float) else v for k, v in
                                                       par.items()})
    return lambda x: eval(c, {"__builtins__": {}}, dict(ns, x=mpf(x)))


def look(r, par, lo, hi):
    """faces: places where f is nought (single or double), with the glow sqrt|f' h'|/2 there; and the least sphere"""
    f, h, R = (fn(r[c], par) for c in "fhR"); mpm.mp.dps = 30
    m = 3000; xs = np.linspace(lo, hi, m) + 1e-3 if lo < 0 else np.geomspace(lo * (1 + 1e-9), hi, m)
    xs = [float(q) for q in xs]
    v = [mpm.re(f(x)) for x in xs]; z = []
    for i in range(1, len(xs) - 1):
        if v[i] * v[i + 1] < 0:
            z.append(mpm.findroot(f, (xs[i], xs[i + 1]), solver="anderson"))
        elif abs(v[i]) < 1e-3 and abs(v[i]) < abs(v[i - 1]) and abs(v[i]) <= abs(v[i + 1]):
            q = mpm.findroot(lambda t: mpm.diff(f, t), xs[i], tol=1e-12, verify=False)
            if abs(f(q)) < 1e-20:                                   # a double one
                z.append(q)
    if lo > 0 and abs(f(mpf(str(lo)))) < 1e-20:
        z.insert(0, mpf(str(lo)))                                   # the place where the two halves are joined
    glow = []
    for q in z:
        e = mpf(10) ** -9; glow.append(abs(float(mpm.sqrt(abs(h(q + e) / f(q + e))) * mpm.diff(f, q + 2 * e) / 2)))
    i = min(range(len(xs)), key=lambda i: float(mpm.re(R(xs[i])))); least = None
    if lo < 0 and 0 < i < len(xs) - 1:
        edge = r["R"].find("Abs") >= 0                              # a kink: the least is at the kink
        least = float(R(0 if edge else brentq(lambda t: float(mpm.diff(R, t)), xs[i - 1], xs[i + 1])))
    elif r["id"] == "BH-L10":                                       # two copies glued where I start
        least = float(R(mpf(str(lo))))
    elif lo > .1:                                                   # h nought where the way starts: a fold there
        g = lambda t: float(mpm.re(h(t)))
        if abs(g(lo)) < 1e-6:
            least = float(R(lo))
        elif g(lo) * g(1.02 * lo) < 0:
            least = float(R(brentq(g, lo, 1.02 * lo, xtol=1e-14)))
    return [float(q) for q in z], glow, least


def bills():
    """light straight through, unit energy: - d/(8 pi) integral (d2R/dl2)/R dl, dx/dl = sqrt(h/f), times the throat's
    room"""
    x = sp.Symbol("x", real=True); S = sp.sqrt; out = {}

    def one(f, h, R, d, a, twice):
        s = S(sp.simplify(h / f)); F = sp.lambdify(x, -d / R * sp.diff(s * sp.diff(R, x), x), "numpy")
        v = quad(F, -30, 30, limit=400)[0] if not twice else \
            2 * quad(lambda u: F(a + u * u) * 2 * u, 1e-6, np.inf, limit=400)[0]
        return 2 * PI ** ((d + 1) / 2) / math.gamma((d + 1) / 2) * a ** d * v / (8 * PI) / a ** (d - 1)
    R, q = S(x ** 2 + 1), sp.Rational
    out["BB-5D-NULL"] = one(x / x, x / x, R, 3, 1, 0), -3.701
    out["SELF-DUAL-5D"] = one((q(7, 10) + q(3, 10) * x / R) ** 2, x / x, R, 3, 1, 0), -6.149
    out["PHANTOM-FLUID"] = one(x / x, 1 - S(1 / x), x, 2, 1, 1), -1.067
    out["CASIMIR"] = one((3 * x / (3 * x + 1)) ** 2, 1 - 2 / (3 * x) - 1 / (3 * x ** 2), x, 2, 1, 1), -1.612
    f = 1 - 1 / x ** 2; out["TF-5D-NULL"] = one(f, f ** 2 / (1 - 2 / (3 * x ** 2)), x, 3, 1, 1), -4.134
    out["BOUNCE-SV"] = one(x / x, x / x, R, 2, 1, 0), -1.571
    f = 1 - q(4, 5) / x; out["BRANE-BK"] = one(f, f * (1 - 1 / x) / (1 - q(3, 5) / x), x, 2, 1, 1), -1.557
    out["EGB-VACUUM"] = one(sp.cosh(x) ** 2, x / x, sp.cosh(x), 3, 1, 0), -3.701
    m, al, la = .4, .05, .7; w = (m + math.sqrt(m * m - al * (la * (2 - la)) ** 3)) / (la * (2 - la))
    f = 1 + x ** 2 / (2 * al) * (1 - S(1 + 8 * al * m / x ** 3)); s = S(1 - w / (la * x) * (1 - S(f)))
    F = sp.lambdify(x, -2 / x * s * sp.diff(s, x) / s, "numpy")      # R = x, dx/dl = sqrt(h/f) = s
    out["BEYOND-HORNDESKI"] = w * quad(lambda u: F(w + u * u) * 2 * u, 1e-6, np.inf, limit=400)[0], -1.626
    for k in ("SHELL", "SHELL-LAMBDA", "DEFECT"):                   # dR/dl jumps from -1 to 1 at R = a: - a2 (2/a)
        out[k] = -2.0, -2.0
    return out


def c11():
    bad, n = [], 0
    for i, kind in enumerate(("BLACK", "WHITE", "WORM")):
        for r in drawn(i, kind):
            n += 1; z, glow, least = look(r, *PAR[r["id"]]); faces, says = SAYS[r["id"]]
            par, text = PAR[r["id"]][0], r["glow"]
            if MUT.get("glow twice"):
                glow = [2 * g for g in glow]
            if len(z) != faces:
                bad.append((r["id"], "faces", len(z), faces))
            if (least is None) != (says is None) or (says and not near(least, says, 1e-5)):
                bad.append((r["id"], "least sphere", least, says))
            if text.startswith("none") or text == "0":
                mine = [0.0]
                got = 0.0 if r["id"] == "SHELL-LAMBDA" else max(glow, default=0.0)  # its faces are the universe's own
            elif text.startswith("f'/2"):
                got, mine = glow[-1], [abs(float(mpm.diff(fn(r["f"], par), z[-1])) / 2)]
            else:
                j = {"BH-T08": 0, "BH-T83": 0}.get(r["id"], len(z) - 1)
                got, mine = glow[j], [abs(float(fn(text, dict(par, xh=float(z[j])))(1)))]
            if abs(got - mine[0]) > 2e-4 * (1 + mine[0]):
                bad.append((r["id"], "glow", got, mine[0]))
    b = bills(); off = [(k, round(float(v[0]), 3), v[1]) for k, v in b.items() if abs(v[0] - v[1]) > 3e-3]
    return not bad and not off and n == 36, "%d rows: faces, glow, least sphere%s; %d bills of the wormhole rows%s" % (
        n, " all as mine" if not bad else " NOT as mine: %s" % bad, len(b), " as mine" if not off else " NOT: %s" % off)


def c12():
    q = sp.Symbol("q"); flow = sp.simplify(sp.diff(sp.sin(q) ** 2, q) - sp.sin(2 * q)); out = []
    for n in (1, 2, 10, 100, 1000):
        s, p = np.array([1.0, 0.0]), 1.0
        for _ in range(n):                                          # turn by pi/2n, look, found here
            t = PI / 2 / n * (2 if MUT.get("double turn") else 1)
            s = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]]) @ s
            p *= s[0] ** 2; s = np.array([1.0, 0.0])
        out.append((n, p, math.cos(PI / 2 / n) ** (2 * n), (1 - math.cos(PI / n) ** n) / 2))
    return flow == 0 and all(abs(o[1] - o[2]) < 1e-9 for o in out), "flow sin 2q; found here every time: " + ", ".join(
        "n %d: %.4f" % (o[0], o[1]) for o in out) + "; there at the last look, whatever before: " + ", ".join(
        "%.4f" % o[3] for o in out)


# the board's own numbers for the same rows (from its script, read after mine were done), and what its table prints
THEIRS = """BH-T08 L=0.12,M=0.5 0.02 9 1.0457 0.41538 - all | BH-L03 e=0.1 0.02 9 - - - neither
BH-T83 b=0.5,g=0.01,k=0.001 0.02 9 0.9985 0.50174 - all | BH-T65 M=0.5,z=0.3 0.02 9 1 0.5 - all
BH-T41 M=0.5,Q=0.3 0.18 9 1 0.5 - all | BH-T33 M=0.5,q=-0.1 0.02 9 1.0916 0.49648 - all
BH-T55 M=0.5,Q=0.2 0.02 9 0.88759 0.45701 - all | BH-T10 M=0.5,l=5 0.02 9 0.96415 0.57644 - all
BH-T34 M=0.5,r0=0.8 0.8 9 1 0.44721 0.8 all | BH-L09 M=0.5,e=0.1 1 9 - - 1 open
BH-L10 M=0.5 1.5 6 - - 1.5 open | BH-T14 M=0.5,l=5 0.02 9 3.5355 0.14142 - all
WH-T5 L=5,M=0.5 0.02 9 1.0457 0.41538 - all | WH-T7 D=5,r0=1 0.02 9 1 1 - all
WH-T2 M=0.5,q=0.3 0.02 9 0.9 0.49383 - all | WH-T38 A=1,L=5 0.02 9 5.4402 0.2345 - all
WH-T12 M=0.5 0.02 9 1 0.5 - all | WH-T18 M=0.5 0.02 9 1 0.5 - all
WH-T9 m=1,q=0.3 0.02 9 0.94868 0.93697 - all | WH-T40 rh=1 0.02 9 1 1 - all | WH-T3 M=0.5 0.02 9 0.5 0 - cold
WH-T30 a=0.5,m=0.5 -6.01 6 0.86603 0.43301 0.5 all | WH-T31 m=0.5 -6.01 6 0 0 1 one
WH-T36 M=0.5 0.02 9 1 0.5 - all | BB-5D-NULL a=1 -6.01 6 0 0 1 one
SHELL-LAMBDA L=-0.12,M=0.5,a=1.5 -6.01 6 - - 1.5 open | DEFECT b=1 -6.01 6 - - 1 open
SELF-DUAL-5D a=1,k=1,l=0.4 -6.01 6 - - 1 open | PHANTOM-FLUID a=1,w=-2 1 9 - - 1 open
CASIMIR a=1 1 9 - - 1 open | TF-5D-NULL a=1 1 9 1 0 1 one | SHELL M=0.5,a=1.5 -6.01 6 - - 1.5 open
BOUNCE-SV M=0.5,a=1.5 -6.01 6 - - 1.5 open
BEYOND-HORNDESKI M=0.5,al=0.05,la=0.9 0.95845542 9 - - 0.95846 open | EGB-VACUUM s=0.3 -6.01 6 - - 1 open
BRANE-BK M=0.5,a=1.5 1.5 9 - - 1.5 open"""


def c13():
    bad, n, rows = [], 0, {r["id"]: r for i, k in enumerate(("BLACK", "WHITE", "WORM")) for r in drawn(i, k)}
    for name, con, lo, hi, edge, warm, least, what in (t.split() for q in THEIRS.splitlines() for t in q.split(" | ")):
        par = {k: float(v) if k != "D" else int(v) for k, v in (c.split("=") for c in con.split(","))}; n += 1
        z, glow, mine = look(rows[name], par, float(lo), float(hi)); f = fn(rows[name]["f"], par)
        up = [i for i, q in enumerate(z) if glow[i] > 1e-3 and f(q + 1e-6) > 0]  # the hole's edge before the sky's
        i = up[-1] if up else 0
        kind = "all" if up or (z and glow[i] > 1e-3) else "one" if z and mine else "cold" if z else \
            "open" if mine else "neither"
        want = lambda a, b: (a is None) == (b == "-") and (a is None or abs(a - float(b)) < 1e-4 * (1 + abs(a)))
        if MUT.get("other edge") and z:
            i = 0; z = [q + .01 for q in z]
        if kind != what or not want(z[i] if z else None, edge) or not want(glow[i] if z else None, warm) or not (
                want(mine, least)):
            bad.append((name, kind, z, glow, mine))
    # rows that the table calls one surface, with a glow: a hole's formula with x written for R (h R'2 = f = f(R))
    x, M, q = sp.symbols("x M q", positive=True); same = []
    p, w = x ** 2 + 2 * M, x ** 2 + q ** 2
    for f, h, R, hole in ((x ** 2 / p, 1 / (4 * p), p, lambda R: 1 - 2 * M / R),
                          (x ** 2 / w, 1, sp.sqrt(w), lambda R: 1 - q ** 2 / R ** 2)):
        same.append(sp.simplify(h * sp.diff(R, x) ** 2 - f) == 0 and sp.simplify(f - hole(R)) == 0)
    return not bad and all(same) and n == 36, "%d rows against the board's table: %s.  ER-1935, ER-NULL, WH-T32 are " \
        "BH-T01 and ER-CHARGED a charged hole's formula with M = 0, x written for R: %s" % (
            n, "edge, glow, least sphere, kind the same" if not bad else bad, same)


ALL = [("C%d" % i, g) for i, g in enumerate((c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13), 1)]
MUTANTS = dict(C1="four-sphere", C2="wide", C3="wrong room", C4="slow river", C5="no kappa", C6="freed", C7="nats",
               C8="base", C9="a not cubed", C10="two N", C11="glow twice", C12="double turn", C13="other edge")


def main(argv):
    if "--mutants" in argv:
        live = 0
        for name, g in ALL:
            MUT.clear(); MUT[MUTANTS[name]] = True
            ok = g()[0]; live += bool(ok)
            print("%-4s %-14s %s" % (name, MUTANTS[name], "NOT CAUGHT" if ok else "caught"), flush=True)
        return live
    fails = 0
    for name, g in ALL:
        ok, said = g(); fails += not ok; print("%-4s %s  %s" % (name, "ok  " if ok else "FAIL", said), flush=True)
    print("%d of %d hold" % (len(ALL) - fails, len(ALL)))
    return fails


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1:]) else 0)
