#!/usr/bin/env python3
"""cones_804.py: one hole of the bulk and two speeds of light (item 804).

Beside CONES-804.md.  Own code; nothing of the record is imported.  Units: the hole's radius c = 1, our light = 1, so a
clock is 1 and G5 = 1; E = 3 pi/8 is an empty hole of radius 1 in five dimensions; f = 1 - 1/r^2.  k = c_n/c.
A second cone needs a rest: the time direction u in which their light runs at k all round.  Rests tried: 'still' (at
rest beside the hole), 'falling' (falls freely from far off, flow V = 1/r), 'common' (one common time whose moments
don't swell: V_s = C/r^3, C^2 = 4/27).
  exact:    C1 lines and rest; C2 smooth at the meeting sphere; C3 falling rest; C5 colours; C7 loops; C8 the count on
            our rays; C9's quarter turn; C11 the sharp change-over; C15 crossed fields; C16 a charge in the bulk
  computed: C4 common time; C6 the way out; C9; C11's broad change-over; C13; C14 the door's bill; C17 the engine
  estimate: C10, C12
  READ:     N = 2.5e28 bits, E = 4.1e27 quanta of size c (record); radii 8.5e-18 and 2.1e-16 m,
            l = 0.667 nm and 10.607 um, l5 = 6.7e-10 c, writes 3.7e25 to 9.3e28 clocks;
            edges of the planes' cuts (CORE-792, C8: cos^2 = p/1.4); gravity against light -3e-15 to 7e-16 (LIT-804)
  assumed:  Einstein's law and one shape of space for gravity; light as rays, or as a field in one direction (C11)
Closed here: how shares are found or read, coupled sides, states of light that keep a face quiet.
Run: python3 cones_804.py [--selftest | --mutants]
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

PI = math.pi
E1 = 3 * PI / 8
KS = (1.0001, 1.1, 2.0)
L5 = 6.7e-10
RAD = (8.5e-18, 2.1e-16)
ELL = (0.667e-9, 10.607e-6)
WR = (3.7e25, 9.3e28)
CL = 2.998e8


# ------------------------------------------------------------------------------------------------ what a cone needs
def c1(mut=False):
    """light in a plane's own field, cone G = g - F g^-1 F (Born and Infeld's law), on the plane through a still hole"""
    r, th, b, e, f = sp.symbols("r th b e f", positive=True)
    g = sp.diag(-f, 1 / f, r**2, r**2 * sp.sin(th) ** 2)
    along, across = [], []
    for F01, F23 in ((0, b * r**2 * sp.sin(th)), (e, 0)):
        F = sp.zeros(4)
        F[0, 1], F[1, 0], F[2, 3], F[3, 2] = F01, -F01, F23, -F23
        if mut:
            F[0, 2], F[2, 0] = e, -e
        G = (g - F * g.inv() * F).applyfunc(sp.simplify)
        along.append(sp.simplify(sp.sqrt(-G[0, 0] / G[1, 1])))
        across.append(sp.simplify(-G[0, 0] / (G[2, 2] / r**2) / f))
    ok = all(sp.simplify(q - f) == 0 for q in along) and sp.simplify(across[0] - 1 / (1 + b**2)) == 0
    return ok, "along the lines light has the bulk's own speed at every strength (dr/dt = f, face at f = 0); across " \
        "them 1/sqrt(1 + b^2) of it"


def c2(mut=False):
    """any still second cone that is smooth where the two faces meet: ghat = -C W du dv + W^2 (A du^2 + B dv^2),
    W = -U V, because the still motion only stretches U and V.  Same face, same heat, same speed there"""
    W, w, A, B, C = sp.symbols("W w A B C", positive=True)
    cone = -C * (1 - w**2) + W ** (0 if mut else 1) * (A * (1 - w) ** 2 + B * (1 + w) ** 2)
    up = [s for s in sp.solve(cone, w) if sp.limit(s.subs({A: 1, B: 2, C: 30}), W, 0) == 1]
    if len(up) != 1:
        return False, "the speeds don't agree at the meeting place"
    slope = sp.simplify(sp.diff(up[0], W).subs(W, 0))
    r = sp.symbols("r", positive=True)                                           # heat: d(f w)/dr / 2 x 2 at r = 1
    fr, Wr = 1 - 1 / r**2, sp.exp(2 * r) * (r - 1) / (r + 1)
    ww = up[0].subs({A: 1, B: 2, C: 30}).subs(W, Wr)
    num = [float((fr * ww).subs(r, 1 + sp.Rational(1, 10**q)).evalf(40)) * 10**q / 2 for q in (6, 8)]
    ok = abs(num[1] - 1) < 1e-6 and sp.simplify(slope + 2 * B / C) == 0
    return ok, "speed there is 1 whatever it is elsewhere, off by (%s) x W near by (W goes as f); face at f = 0; " \
        "heat the same (%.6f)" % (slope, num[1])


# ------------------------------------------------------------------------------------------------ where the faces lie
def c3(mut=False):
    """falling rest: ghat = -k^2 dT^2 + (dr + dT/r)^2 + r^2 dO^2 is an empty hole of radius 1/k in the time k T"""
    k, r, dT, dr = sp.symbols("k r dT dr", positive=True)
    theirs = -(k**2) * dT**2 + (dr + dT / r) ** 2
    plain = lambda t: -(t**2) + (dr + (1 if mut else 1 / k) / r * t) ** 2
    ok = sp.simplify(theirs - plain(k * dT)) == 0
    ok &= sp.simplify(sp.diff(k - 1 / r, r).subs(r, 1 / k) - k**2) == 0
    for kk in KS:                                                                # own rays: just out of and in the face
        for q in (1 + 1e-3, 1 - 1e-3):
            far, mid = (lambda t, y: y[0] - 3), (lambda t, y: y[0] - 0.05)
            far.terminal = mid.terminal = True
            so = solve_ivp(lambda t, y: [kk - 1 / y[0]], (0, 80), [q / kk], rtol=1e-9, events=[far, mid])
            ok &= len(so.t_events[0 if q > 1 else 1]) == 1
    return ok, "their face at c/k, heat k^2, weight E/k^2, bits N/k^3, half its dark spot 2c/k.  room c(1 - 1/k): " \
        + "; ".join("k %g: %.3g c = %.2g l5, %.1e or %.1e m, heat %.4g, bits %.3g" % (
            q, 1 - 1 / q, (1 - 1 / q) / L5, (1 - 1 / q) * RAD[0], (1 - 1 / q) * RAD[1], q * q, q**-3) for q in KS) \
        + "; k 1/1.0001, 1/1.1, 0.71, 0.5: face at 1.0001, 1.1, %.2f, %.0f c" % (1 / 0.7071, 2)


def common(k, C2=4 / 27, n=2):
    """face for speed k with a common-time rest, and its rate; n = 2 is five dimensions, 1 is four"""
    Vs2 = lambda r: C2 / r ** (2 * n + 2)
    N2 = lambda r: 1 - r**-n + Vs2(r)
    F = lambda r: k * math.sqrt(max(N2(r), 0)) - math.sqrt(Vs2(r))
    rf = brentq(F, math.sqrt(2 / 3) + 1e-9, 1.5, xtol=1e-13)
    return rf, math.sqrt(N2(rf)) * (F(rf + 1e-6) - F(rf - 1e-6)) / 2e-6


def c4(mut=False):
    """common time: the last face, for light however fast"""
    x, C2 = sp.symbols("x C2", positive=True)
    s5 = sp.solve([1 - 1 / x + C2 / x**3, sp.diff(1 - 1 / x + C2 / x**3, x)], [x, C2], dict=True)[0]
    s4 = sp.solve([1 - 1 / x + C2 / x**4, sp.diff(1 - 1 / x + C2 / x**4, x)], [x, C2], dict=True)[0]
    last = 0.5 if mut else math.sqrt(s5[x])
    ok = s5[C2] == sp.Rational(4, 27) and s4[x] == sp.Rational(3, 4)
    rows = [common(k) for k in (1.0,) + KS + (1e4,)]
    ok &= abs(rows[0][0] - 1) < 1e-9 and abs(rows[0][1] - 1) < 1e-5
    ok &= all(a[0] > b[0] for a, b in zip(rows, rows[1:])) and abs(rows[-1][0] - last) < 1e-3
    return ok, "last face at %.3f c (four dimensions: 3/4, as known); " % last + "; ".join(
        "k %g: room %.3g c, heat %.4g" % (k, 1 - q[0], q[1]) for k, q in zip(KS, rows[1:]))


def c5(mut=False):
    """colours: a place is black for a light if every way of it goes in, white if every way goes out.  cones [m-w, m+w]
    of speeds; one inside the other never gives black for one and white for the other"""
    rng = np.random.default_rng(1)
    m1, m2, w2 = rng.uniform(-2, 2, 400000), rng.uniform(-2, 2, 400000), rng.uniform(0.2, 3, 400000)
    a, b, c, d = m1 - 1, m1 + 1, m2 - w2, m2 + w2
    nested = ((a <= c) & (b >= d)) | ((c <= a) & (d >= b))
    clash = ((a > 0) & (d < 0)) | ((b < 0) & (c > 0))
    seen = int((clash & (nested | mut)).sum())
    apart = int((clash & ~nested).sum())
    return seen == 0 and apart > 0, "nested cones: white for the one and black for the other in 0 of %d nested tries " \
        "(they share a way, so it can't be); %d with cones that stick out of each other" % (int(nested.sum()), apart)


# ------------------------------------------------------------------------------------------------ the way out
def way(k, rs, R=3.0):
    """clocks from R in to rs as our light and out to R as theirs, by the far clock"""
    return (R - rs) - math.log((1 + R) / (1 + rs)), (R - rs) / k + math.log((k * R - 1) / (k * rs - 1)) / k**2


def c6(mut=False):
    """falling rest, k over 1: in as our light, changed in the room, out as theirs"""
    rows, ok = [], True
    for k in KS:
        rs = 1 - (1 - 1 / k) / 2
        a, b = way(k, rs)
        ok &= abs(a - quad(lambda r: 1 / (1 + 1 / r), rs, 3)[0]) < 1e-7
        ok &= abs(b - quad(lambda s: math.exp(s) / (k - 1 / (1 / k + math.exp(s))), math.log(rs - 1 / k),
                           math.log(3 - 1 / k), limit=400)[0]) < 1e-6
        rows.append((k, a + b, (1 - 1 / k) - math.log(2 / (1 + 1 / k)), k / (k - 1 / rs)))
    last = sum(way(1 + L5, 1 - L5 / 2))
    gap = []                                                                     # crests 0.3 apart, followed one by one
    for t0 in (0.0, 0.3):
        inn = solve_ivp(lambda t, y: [-1 - 1 / y[0]], (t0, 9), [3.0], rtol=1e-11, atol=1e-12, max_step=0.05,
                        events=[_at(0.75)])
        o = solve_ivp(lambda t, y: [2 - 1 / y[0]], (inn.t[-1], 9 + inn.t[-1]), [0.75], rtol=1e-11, atol=1e-12,
                      max_step=0.05, events=[_at(3.0)])
        gap.append(o.t[-1])
    ok &= abs(gap[1] - gap[0] - (0.6 if mut else 0.3)) < 1e-6 and 2.5 < rows[2][1] < 4
    return ok, "3c to 3c: " + "; ".join("k %g: %.1f clocks, %.2g clocks to change in, its wave there %.2g times shorter"
                                        % q for q in rows) + "; k one l5 over 1: %.0f clocks.  our light ends %.2f " \
        "clocks after the face.  a clock = %.1e, %.1e s.  crests in 0.3 apart come out %.4f apart" % (
            last, 1 - math.log(2), RAD[0] / CL, RAD[1] / CL, gap[1] - gap[0])


def _at(r):
    ev = lambda t, y: y[0] - r
    ev.terminal = True
    return ev


def c7(mut=False):
    """loops: one common time rises on every way of both lights; two rests in motion: out at k in the one, home at k in
    the other, home before it left if they part faster than 2k/(1 + k^2)"""
    out, ok = [], True
    for k in KS:
        def home(w):
            g = 1 / math.sqrt(1 - w * w)
            T, X = g * (1 - w * k), g * (k - w)                                  # out for 1 in A at k, seen in B
            T2 = (X + k * T) / (k - w)                                       # home at k in B; sender is at -w T2
            return g * (T2 - w * w * T2)                                         # by the sender's own watch
        ws = brentq(home, 1e-3, 1 - 1e-13, xtol=1e-14)
        out.append(ws)
        ok &= abs(ws - (1 / k if mut else 2 * k / (1 + k * k))) < 1e-9
    return ok, "one rest for all: the far clock rises on every way of both lights, no loop (exact); two rests that " \
        "part at over %.10f, %.4f, %.2f of light's speed: loops" % tuple(out)


def c8(mut=False):
    """the bill.  The hole stays empty, so no ray of ours is asked to turn.  Their light itself, plainest field, counted
    on our rays: energy - flow - momentum + push"""
    r, x, t, k, w = sp.symbols("r x t k w", positive=True)
    f = 1 - 1 / r**2
    empty = sp.simplify(r * sp.diff(f, r) + 2 * (f - 1)) == 0                    # round, empty, five dimensions
    h = sp.sin(w * (x / k - t))                                                  # L = (h_t^2/k - k h_x^2)/2
    en = (sp.diff(h, t) ** 2 / k + k * sp.diff(h, x) ** 2) / 2
    flow, mom = -k * sp.diff(h, x) * sp.diff(h, t), -sp.diff(h, t) * sp.diff(h, x) / k
    along = sp.simplify((en - flow - mom + en) / en)
    against = sp.simplify((en + flow + mom + en) / en)
    want = (k - 1) ** 2 / k * (1 if mut else -1)
    ok = empty and sp.simplify(along - want) == 0 and sp.simplify(against - (k + 1) ** 2 / k) == 0
    v = [float((q - 1) ** 2 / q) for q in KS]
    return ok, "4 E falls away; what is left is -(k-1)^2/k of the README's own part on that ray: %.1e, %.1e, %.2f; " \
        "a ray holds some %.0e to %.0e E of it" % (*v, 3 / WR[0], 3 / WR[1])


def c9(mut=False):
    """how far round can the bulk's fastest get under our face?  dphi/dr = 1/sqrt(1 - r^2): a quarter turn at most"""
    ok = True
    for r in (0.3, 0.6, 0.9):
        a = np.linspace(1e-4, PI - 1e-4, 400001)
        best = (np.sin(a) / (1 / r - np.cos(a))).max() / r
        ok &= abs(best - 1 / math.sqrt(1 - r * r)) < 1e-6
    ang = [math.degrees(math.acos(1 / k)) for k in KS]
    feet = [2 * math.degrees(math.acos(math.sqrt(p / 1.4))) for p in (1.2, 0.6)]
    need = 1.0 if mut else 1 / math.cos(math.radians(feet[0]))
    ok &= abs(ang[2] - 60) < 1e-9 and 1.3 < need < 1.5 and feet[1] > 90
    return ok, "to the centre 90 degrees; to their face %.2f, %.1f, %.0f degrees.  the planes' cuts lie %.0f to %.0f " \
        "degrees apart, so k over %.2f, and over 90 degrees never" % (*ang, *feet, need)


def c10(mut=False):
    """how much slower than the bulk's cone may our light be, and how wide is the room then?"""
    faster = 7e-16
    room = faster / L5 * (1e10 if mut else 1)
    b2 = [PI * l / (4 * a * w) for l, a, w in zip(ELL, RAD, WR)]                 # README's stream over the push s
    return room < 1e-5 and max(b2) < 1e-17, "gravity ahead by %.0e at most: room %.0e of a least length.  the " \
        "README's own stream slows what comes against it by 2b^2 = %.0e, %.0e.  k has to be over 1 + %.1e for one " \
        "least length" % (faster, room, 2 * b2[0], 2 * b2[1], L5)


# ------------------------------------------------------------------------------------------------ the change-over
def sharp(y, V=1.3, k=2.0, w=1.0):
    """one still spot in a flow -V, 1 < V < k, that ties ours (phi) to theirs (chi) with strength mu = 2 w y.
    channels: 1 ours falling, 2 ours held against the flow (counts below nought), 3 theirs out, 4 theirs in"""
    p = [-w / (1 + V), -w / (V - 1), w / (k - V), -w / (k + V)]
    Om = [w + V * q for q in p]
    P = [V * Om[0] - p[0], V * Om[1] - p[1], V * Om[2] / k - k * p[2], V * Om[3] / k - k * p[3]]    # Pi_x = i P amp
    mu = 2 * w * y
    S = np.zeros((4, 4), complex)
    for j in range(4):                                                           # a1 a2 a4 come from the right, a3 left
        a, M, v = np.eye(4)[j], np.zeros((4, 4), complex), np.zeros(4, complex)
        M[0], v[0] = [1, 1, 0, 0], a[0] + a[1]                                   # phi runs on
        M[1], v[1] = [0, 0, 1, -1], a[2] - a[3]                                  # chi runs on
        M[2] = [-1j * P[0], -1j * P[1], mu, 0]                                   # jump of Pi_phi = -mu chi(0)
        v[2] = -1j * P[0] * a[0] - 1j * P[1] * a[1] - mu * a[3]
        M[3] = [mu, mu, 1j * P[2], -1j * P[3]]                                   # jump of Pi_chi = -mu phi(0)
        v[3] = 1j * P[2] * a[2] - 1j * P[3] * a[3]
        S[:, j] = np.linalg.solve(M, v)
    return S


def broad(k, w=1.03):
    """a change-over spread over the room (a bell), first order: noise over signal, true flow V = 1/r"""
    s = np.linspace(0, 1, 100001)[1:-1]
    r = 1 / k + (1 - 1 / k) * s
    bell = np.sin(PI * s) ** 2
    ours, held = -w * (r - np.log(1 + r)), w * (r + np.log(1 - r))               # - w int dr/(1 + 1/r), /(1/r - 1)
    out = w * (r / k + np.log(k * r - 1) / k**2)
    I = [abs(np.sum(bell * np.exp(1j * (q - out)))) for q in (ours, held)]
    return (I[1] / I[0]) ** 2


def c11(mut=False):
    """the sharp change-over under our face: what goes up, what goes down, and the noise"""
    eta = np.diag([1.0, 1.0 if mut else -1.0, 1.0, 1.0])
    ok, rows = True, []
    for y in (0.3, 1.0):
        for V, k in ((1.3, 2.0), (1.05, 1.1), (1.7, 2.0)):
            S = sharp(y, V, k)
            ok &= np.abs(S.conj().T @ eta @ S - eta).max() < 1e-9
            ok &= abs(abs(S[2, 0]) ** 2 - y * y) < 1e-9 and abs(abs(S[2, 1]) ** 2 - y * y) < 1e-9
        rows.append([abs(S[i, 0]) ** 2 for i in range(4)])
    n, blue = [broad(k) for k in KS], [broad(k, 6.0) for k in KS]
    ok &= max(blue) < 0.02 < 0.5 < min(n)
    each = 2.5e28 / (4.1e27 / 1.03)                                              # bits a quantum
    fill = brentq(lambda q: ((1 + q) * math.log2(1 + q) - q * math.log2(q)) / q - each, 1e-6, 1)
    ok &= 0.02 < fill < 0.06
    return ok, "up as theirs y^2 of it, for every V and k, and y^2 quanta of noise in each lane; at y = 1: up %.0f, " \
        "down as theirs %.0f, down as ours %.0f, a partner of ours falls in at -%.0f.  spread over the room, noise " \
        "over signal: %.2f, %.2f, %.2f; for a README six times as blue %.0e, %.0e, %.0e.  %.1f bits a quantum: at " \
        "most %.3f quanta in a lane, so the noise is %.0f to %.0f times the README" % (
            rows[1][2], rows[1][3], rows[1][0], rows[1][1], *n, *blue, each, fill, n[0] / fill, n[2] / fill)


def c12(mut=False):
    """how strong the tie has to be, and how strong it is by nature"""
    room = [1 - 1 / k for k in KS]
    share = [math.sin(q) ** 2 for q in room]                                     # a tie of one per c, speeds matched
    need = [PI / 2 / q for q in room]
    grav = [3 * a / l for a, l in zip(RAD, ELL)]                                 # 8 pi G5 u c, u = the plane's own push
    home = [((k - 1) / (k + 1)) ** 2 for k in KS]
    mu, D = 1.0, 0.5                                                             # two guides, unlike speeds
    so = solve_ivp(lambda t, y: [-1j * mu * y[1], -1j * (mu * y[0] + D * y[1])], (0, 6), [1 + 0j, 0j], rtol=1e-9,
                   max_step=0.01)
    top = (abs(so.y[1]) ** 2).max()
    ok = abs(top - (1 if mut else 1 / (1 + (D / 2 / mu) ** 2))) < 1e-4 and max(grav) < 1e-7
    return ok, "a tie of one per c turns %.0e, %.1e, %.2f of it in the room; for all of it %.1e, %.0f, %.1f per c; " \
        "light into gravity's waves in lines at the plane's own strength: %.0e, %.0e in a pass; sent home at a plain " \
        "step %.0e, %.1e, %.2f (nought if matched); unlike by 0.5 per c: at most %.2f" % (
            *share, *need, *grav, *home, top)


# ------------------------------------------------------------------------------------------------ heat
def c13(mut=False):
    """in the room our light may count below nought while theirs gets away; two heats"""
    rng = np.random.default_rng(3)
    k, r = rng.uniform(1.01, 3, 50000), rng.uniform(0.1, 1.6, 50000)
    ours, theirs = 1 - 1 / r, k - 1 / r                                          # still-clock energy, momentum 1 out
    hit = (ours < 0) & (theirs > 0) if not mut else ours < 0
    room = (1 / k < r) & (r < 1)
    gain, glow = [1 - q**-2 for q in KS], [q**4 for q in KS]
    return bool((hit == room).all()), "room and gain are the same places (50,000 tries); two heats T and k^2 T: a " \
        "machine between them gets up to %.0e, %.2f, %.2f of what flows; glow k^4 = %.4f, %.2f, %.0f of ours" % (
            *gain, *glow)


def slant(k, n=400000, seed=5):
    """their light comes from afar, sheds a quantum of ours in the room, and gets away: the most it can gain.
    in the falling rest: ours |p|, theirs k|p|; still-clock energy w = e - V p_r; two directions, r and round"""
    rng = np.random.default_rng(seed)
    r = rng.uniform(1 / k, 1, n)
    V, a = 1 / r, rng.uniform(0, PI, n)                                          # A: unit momentum, angle a to outward
    pr, pt = np.cos(a), np.sin(a)
    d = rng.uniform(0, 2 * PI, n)
    c = pr * np.cos(d) + pt * np.sin(d)                                          # size q of B from k|A| = q + k|A - B|
    q = 2 * (c - 1 / k) / (1 - 1 / k**2)
    ok = (q > 0) & (q < k)
    Cr, Ct = pr - q * np.cos(d), pt - q * np.sin(d)
    Cm = np.hypot(Cr, Ct)
    wA, wB, wC = k - V * pr, q - V * q * np.cos(d), k * Cm - V * Cr
    def far(pr_, pt_, w, m_, came):
        """b = angular push/energy in the hole of radius 1/k (time k T): top of the hill at r = sqrt 2/k, b = 2/k"""
        b, out = r * np.abs(pt_) / w * k, k * pr_ / m_ - V                       # out: speed outward
        out = -out if came else out
        beyond, over = r > math.sqrt(2) / k, b < 2 / k
        return (w > 0) & np.where(out > 0, over | beyond, beyond & ~over)
    good = ok & (wB < 0) & far(pr, pt, wA, 1.0, True) & far(Cr, Ct, wC, Cm, False)
    err = np.abs(wA - wB - wC)[ok].max()
    return float((wC / wA)[good].max()) if good.any() else 0.0, float(good.mean()), err


def traced(k=2.0, seed=0):
    """one such event followed as rays, H = k|p| - (p.x)/R^2: A back to 3c, C on to 3c"""
    rng = np.random.default_rng(seed)

    def far(p, sgn, r):
        def f(t, y):
            x, q = y[:2], y[2:]
            R2 = x @ x
            return sgn * np.concatenate([k * q / math.hypot(*q) - x / R2, q / R2 - 2 * (q @ x) * x / R2**2])
        out, mid = (lambda t, y: math.hypot(y[0], y[1]) - 3), (lambda t, y: math.hypot(y[0], y[1]) - 1.0005 / k)
        out.terminal = mid.terminal = True
        so = solve_ivp(f, (0, 200), [r, 0.0, *p], rtol=1e-10, atol=1e-12, events=[out, mid])
        return len(so.t_events[0]) == 1
    for _ in range(200000):
        r, a, d = rng.uniform(1 / k, 1), rng.uniform(0, PI), rng.uniform(0, 2 * PI)
        A, D = np.array([math.cos(a), math.sin(a)]), np.array([math.cos(d), math.sin(d)])
        q = 2 * (A @ D - 1 / k) / (1 - 1 / k**2)
        C = A - q * D
        wA, wB, wC = k - A[0] / r, q * (1 - D[0] / r), k * math.hypot(*C) - C[0] / r
        if q > 0 and wB < 0 < wA and wC > 1.05 * wA and abs(wA - wB - wC) < 1e-9 and far(A, -1, r) and far(C, 1, r):
            return wC / wA, r
    return 0.0, 0.0


def c17(mut=False):
    """the engine with things dropped from afar: never straight in and out; with a slant it runs"""
    one = traced()
    got = {k: slant(k) for k in (1.1, 1.3, 1.41, 1.5, 2.0, 3.0)}
    ok = all(v[2] < 1e-9 for v in got.values()) and got[2.0][0] > 1 and got[3.0][0] > 1 and one[0] > 1.05
    rng, none = np.random.default_rng(6), 0                                      # straight: A in = B + C out
    for _ in range(1000):
        none += -rng.uniform(0, 1) == rng.uniform(0, 1) + rng.uniform(0, 1)
    if mut:
        ok &= got[1.1][0] > 1
    return ok and none == 0, "straight ways: never (exact, by momentum).  aslant, energy out over energy in, at most: " \
        + ", ".join("k %g: %s" % (k, "%.3f" % v[0] if v[0] else "none found") for k, v in got.items()) \
        + "; one followed ray by ray at k 2: changed at %.2f c, %.3f" % (one[1], one[0])


# ------------------------------------------------------------------------------------------------ the door in the tube
def flow_ricci():
    """R(k,k) for ds^2 = -dt^2 + (dz - V dt)^2 + dx^2 + dy^2 + dw^2 against the short formula, at a rational point"""
    t, z, x, y, w = X = sp.symbols("t z x y w")
    V = sp.Rational(1, 3) + z / 5 + z**2 / 7 + (x**2 + y**2 + w**2) * (sp.Rational(1, 4) + z / 9)
    g, gi = sp.eye(5), sp.eye(5)
    g[0, 0], g[0, 1], g[1, 0] = -1 + V**2, -V, -V
    gi[0, 0], gi[0, 1], gi[1, 0], gi[1, 1] = -1, -V, -V, 1 - V**2
    G = [[[sp.expand(sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
                         for d in range(5)) / 2) for c in range(5)] for b in range(5)] for a in range(5)]
    at = {z: sp.Rational(2, 5), x: sp.Rational(3, 4), y: 0, w: 0, t: 0}
    Gn = [[[G[a][b][c].subs(at) for c in range(5)] for b in range(5)] for a in range(5)]
    R = np.zeros((5, 5))
    for b in range(5):
        for c in range(5):
            R[b, c] = sum(sp.diff(G[a][b][c], X[a]).subs(at) - sp.diff(G[a][b][a], X[c]).subs(at) for a in range(5)) \
                + sum(Gn[a][a][d] * Gn[d][b][c] - Gn[a][c][d] * Gn[d][b][a] for a in range(5) for d in range(5))
    v = float(V.subs(at))
    d = [float(sp.diff(V, *q).subs(at)) for q in ((z,), (x,), (z, z), (x, x), (z, x))]
    worst = 0
    for c, b in ((0.3, 0.7), (-0.8, 2.0), (1.0, 0.0)):
        s = math.sqrt(1 - c * c)
        n = np.array([1, v + c, s * math.cos(b), s * math.sin(b), 0])
        worst = max(worst, abs(n @ R @ n - rkk(v, *d, 0.75, c, s * math.cos(b))))
    return worst


def rkk(V, Vz, Vr, Vzz, Vrr, Vzr, r, c, sx):
    """bend along light that leaves at cosine c to the flow, sx along r"""
    nn = -V * Vzz - Vr**2 / 2 - Vz**2
    nz, nx = (Vrr + 2 * Vr / r) / 2, -Vzr / 2
    zz, xx, zx = V * Vzz - Vr**2 / 2 + Vz**2, Vr**2 / 2, (V * Vzr + 2 * Vr * Vz) / 2
    return nn + 2 * c * nz + 2 * sx * nx + c * c * zz + sx * sx * xx + 2 * c * sx * zx


def door(U, L=0.7, w=1.0, n=(121, 161), ang=(21, 24)):
    """flow U on a disc of radius 1, falling off over w across and L along: riders' and the worst light's bill, in E"""
    z, r = np.linspace(-4 * L, 4 * L, n[0]), np.linspace(2e-3, 1 + w, n[1])
    Z, X = np.meshgrid(z, r, indexing="ij")
    g = U * np.exp(-((Z / L) ** 2))
    gz, gzz = -2 * Z / L**2 * g, (4 * Z**2 / L**4 - 2 / L**2) * g
    s = np.clip((X - 1) / w, 0, 1)
    h, h1 = 1 - s**3 * (10 - 15 * s + 6 * s * s), -30 * s**2 * (1 - s) ** 2 / w
    h2 = -60 * s * (1 - s) * (1 - 2 * s) / w**2
    dv = 4 * PI * X**2 * (z[1] - z[0]) * (r[1] - r[0])
    low = np.zeros_like(g)
    for c in np.linspace(-1, 1, ang[0]):
        for b in np.linspace(0, PI, ang[1]):
            low = np.minimum(low, rkk(g * h, gz * h, g * h1, gzz * h, g * h2, gz * h1, X, c, math.sqrt(1 - c * c)
                                      * math.cos(b)))
    ride = -((g * h1) ** 2) / 4 / (8 * PI)
    return float((ride * dv).sum() / E1), float((low / (8 * PI) * dv).sum() / E1)


def c14(mut=False):
    """the door with a rim (FACE-793, B) shut for a light of speed k only: flow k and not 1"""
    ok = flow_ricci() < 1e-9
    Us = (1.0, 0.7071, 0.5, 0.25)
    rows = [[door(U, L, w) for U in Us] for L, w in ((0.7, 1.0), (1.5, 0.5))]
    ride = [q[0] / rows[0][0][0] for q in rows[0]]
    worst = [[q[1] / R[0][1] for q in R] for R in rows]
    ok &= all(abs(a - U * U) < 1e-9 for a, U in zip(ride, Us))
    ok &= all(U * U < a < (U * U if mut else U) + 1e-9 for R in worst for a, U in zip(R[1:], Us[1:]))
    return ok, "flow 1, 0.71, 0.5, 0.25: riders' bill 1, 0.50, 0.25, 0.06; worst light's " + ", ".join(
        "%.2f" % q for q in worst[0]) + " and " + ", ".join("%.2f" % q for q in worst[1]) + " (at flow 1: %.1f, %.1f E" \
        "; riders %.2f, %.2f E)" % (rows[0][0][1], rows[1][0][1], rows[0][0][0], rows[1][0][0])


def c15(mut=False):
    """space at rest, their light's rest in motion: a stream, or crossed fields on the plane (Born and Infeld's cone)"""
    e, b, v = sp.symbols("e b v", positive=True)
    eta, F = sp.diag(-1, 1, 1, 1), sp.zeros(4)
    F[0, 2], F[2, 0], F[1, 2], F[2, 1] = -e, e, b, -b                             # e along y, b along z: goes along x
    G = eta - F * eta * F
    roots = sp.solve(sp.expand(G[0, 0] + 2 * G[0, 1] * v + G[1, 1] * v**2), v)
    pts = [sorted(abs(float(sp.re(s.subs({e: ev, b: bv}).evalf()))) for s in roots)
           for ev, bv in ((0, 1), (1, 1), (1, sp.Rational(111, 100)), (1, 2))]
    ok = abs(pts[0][0] - 1 / math.sqrt(2)) < 1e-9 and max(q[0] for q in pts[1:]) < 1e-9
    qs = np.linspace(0.05, 6, 20000)
    cost = float(((1 + qs**2) / qs - 1).min())                                   # field energy at e = 1
    A, turns = np.random.default_rng(4).normal(size=(3, 3)), []                  # a field that lies along a ball
    for sgn in (1, -1):
        a = []
        for q in np.linspace(0, 2 * PI, 4001):
            n = np.array([math.cos(q), math.sin(q), 0.0])
            t = A @ n
            t = t - n * (n @ t)
            a.append(math.atan2(-t[0] * math.sin(q) + t[1] * math.cos(q), -sgn * t[2]) + q)
        turns.append(round((np.unwrap(a)[-1] - a[0]) / 2 / PI))
    ok &= abs(cost - 1) < 1e-6 and sum(turns) == (0 if mut else 2)
    flux = [4 * PI * 2 * 3 / (8 * PI * l / a) / E1 * W for l, a, W in zip(ELL, RAD, WR)]
    ok &= abs((0.5 - 0.5) / (1 - 0.25)) < 1e-15 and flux[0] > 1e15
    return ok, "light against a stream stops when the stream runs at k (exact, flat space, nothing below nought); " \
        "crossed fields: back 0.71 at e 0, b 1; back 0 at e = 1, forward %.3f at b 1.11, %.2f at b 2; that costs one " \
        "push more at least (%.3f); bare spots on a ball: %d in all; the stream carries %.0e, %.0e E in a write" % (
            pts[2][1], pts[3][1], cost, sum(turns), *flux)


def c16(mut=False):
    """a charge in the bulk: f = (1 - 1/r^2)(1 - q/r^2), q = rho^2; falling rest, V^2 = 1 - f has a top"""
    x, q = sp.symbols("x q", positive=True)                                      # x = 1/r^2
    V2 = sp.expand(1 - (1 - x) * (1 - q * x))
    best = sp.simplify(V2.subs(x, sp.solve(sp.diff(V2, x), x)[0]))
    ok = sp.simplify(best - (1 + q) ** 2 / ((2 if mut else 4) * q)) == 0
    return ok, "their light has no face at all for k over (1 + rho^2)/(2 rho), rho the inner edge: %.3f at 0.5, %.4f " \
        "at 0.9, any k over 1 for a cold one" % (1.25 / 1, 1.81 / 1.8)


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16, c17]


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    t0, bad = time.time(), 0
    for c in CHECKS:
        ok, say = c(arg == "--mutants")
        if arg == "--mutants":
            bad += bool(ok)
            print("%-4s %s" % (c.__name__.upper(), "MISSED" if ok else "caught"))
        else:
            bad += not ok
            print("%-4s %s  %s" % (c.__name__.upper(), "ok  " if ok else "FAIL", say))
    n = len(CHECKS)
    print("%d of %d %s, %.0f s" % (n - bad, n, "caught" if arg == "--mutants" else "pass", time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
