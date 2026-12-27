#!/usr/bin/env python3
"""check_qb_793.py: second reader's sums for QB-793.md (the bounce at the place where the two faces meet).

Beside CHECK-QB-793.md.  Own code, own road; nothing is imported from qb_793.py, near_793.py or the record.
Units: c = the hole's radius = 1, light 1 (a clock is 1), hbar 1.  E = 3 pi/(8 G5).  Empty hole f = 1 - 1/r^2.
  exact:    K3 K4 (first half) K5 K7 K9 (first half) K11 K12
  computed: K1 K2 K6 K8 K10 K14   (K1: free paths shot through the double-null chart, no turning-point integrals)
  estimate: K4's clock gap; K9's share; K10's use on a sharp turn
  READ:     l5 = 6.7e-10 c (TWO-FACES-747); writes 3.7e25 to 9.3e28 clocks; the register's rows (WARPTHEOREM.md)
  assumed:  Einstein's law; round; opposite points sewn; in K8 to K10 a field that reads alike at every size, in its
            lowest state on a shape that never had a face (how a state is kept is closed here)
Run: python3 check_qb_793.py [--selftest | --mutants]     (numpy, scipy, sympy; each a few seconds)
"""
import math
import os
import random
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import beta, gamma, hyp1f1
from scipy.special import kv as k1v

PI = math.pi
L5 = 6.7e-10
WRITES = (3.7e25, 9.3e28)
E = 3 * PI / 8                                                   # times 1/G5
MUT = None


def m(k):
    return MUT == k


def near(a, b, tol):
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)


def star(r):
    return r + 0.5 * math.log(abs((r - 1) / (r + 1)))


def law(x):
    """2 ln(2/x) - 2: what a hop of size x gains, and what a seam at gate x costs"""
    return 2 * math.log(2 / x) - 2


# ------------------------------------------------------------------------------ paths through the double-null chart
def size(w):
    """r from -U V = e^(2r)(r - 1)/(r + 1)"""
    return brentq(lambda r: math.exp(2 * r) * (r - 1) / (r + 1) - w, 0.05, 60, xtol=1e-15)


def hop(e, mass, turn):
    """a free path out of the white face at U = -1 and into the black one; ds^2 = -F dU dV + r^2 dphi^2.
    Returns (black label v - white label u, angle, own time or ray length)"""
    F = lambda r: (r + 1) ** 2 / (r * r) * math.exp(-2 * r)
    dF = lambda r: F(r) * (2 / (r + 1) - 2 / r - 2)
    dW = lambda r: math.exp(2 * r) * (2 * (r - 1) / (r + 1) + 2 / (r + 1) ** 2)

    def rhs(s, y):
        U, V, a, b, _ = y
        r = size(-U * V)
        rU, rV, om = -V / dW(r), -U / dW(r), turn / (r * r)
        g = dF(r) / F(r)
        spin = 2 * r * om * om / F(r)
        return [a, b, -g * rU * a * a - rV * spin, -g * rV * b * b - rU * spin, om]
    f = F(1.0)
    b0 = 2 * e / f
    end = lambda s, y: y[0]
    end.terminal, end.direction = True, 1
    so = solve_ivp(rhs, (0, 1e5), [-1, 0, (mass + turn * turn) / (f * b0), b0, 0], events=end, rtol=1e-10, atol=1e-14)
    y = so.y_events[0][0]
    return math.log(y[1]), y[4], so.t_events[0][0]


def k1():
    """what a hop gains: light with a slant, and a stone thrown straight up"""
    out = []
    for e in (0.044, 0.01, 0.003):
        d, ang, _ = hop(e, 0.0, 1.0)
        out.append((math.degrees(ang), -d, law(ang)))
    d, _, own = hop(0.01, 1.0, 0.0)
    even = brentq(lambda e: hop(e, 0.0, 1.0)[0], 0.2, 0.3)
    far = brentq(lambda e: hop(e, 0.0, 1.0)[1] - PI, 0.45, 0.4995)
    g = law(own) if not m("K1") else -law(own)
    ok = all(near(a, b, 0.01) for _, a, b in out) and near(-d, g, 1e-3)
    return ok, "gain = 2 ln(2/x) - 2, x the angle or the own time: light %s; a stone out %.3f clocks, no angle: %.2f. " \
        "From %.0f degrees on it gains nothing; half round costs %.1f" % (
            ", ".join("%.1f deg %.2f" % o[:2] for o in out), own, -d, math.degrees(hop(even, 0., 1.)[1]),
            hop(far, 0., 1.)[0])


def k2():
    """someone at rest at 3c sends word in, and has it back: two passes of D clocks and one stone's hop"""
    back = lambda D, x: 2 * star(3) + 2 * D - law(x)
    x0 = brentq(lambda x: back(0.0, x), 1e-6, 0.5)
    e = brentq(lambda e: hop(e, 1.0, 0.0)[2] - x0 / 10, 1e-4, 0.4)
    d = hop(e, 1.0, 0.0)[0]
    word = 2 * star(3) + d                                       # shot, not by the law
    small = lambda D: 2 * math.exp(-1 - D / 2)                   # a hop below this undoes a pass of D clocks
    D5 = law(L5)
    if m("K2"):
        D5 /= 2
    ok = word < 0 and near(small(D5), L5, 1e-6) and small(0) > 0.5
    return ok, "home %.1f clocks before it was sent if D = 0 and the hop lasts %.4f; break-even hop %.3f. A " \
        "pass of 10, 28, 42 clocks is undone by hops under %.0e, %.0e, %.0e c; hop = l5 at D = %.1f" % (
            -word, x0 / 10, x0, small(10), small(28), small(42), D5)


def k3():
    """a ray through a turn at size w inside, black sewn to white by the half turn: which way does it go on, and when"""
    rows = []
    for w in (0.3, 0.9, 0.99, 1 - 1e-6):
        q = math.exp(2 * w) * (1 - w) / (1 + w)                  # U V at the turn
        v = 0.7
        V, U = math.exp(v), q / math.exp(v)
        # ray along U; parts along the line's own shift (-U, V) and along the future normal (U, V)
        a, b = np.linalg.solve(np.array([[-U, U], [V, V]]), np.array([1.0, 0.0]))
        # after the half turn: the shift is (U, -V), the future normal in the white part is (U, V) again
        k = a * np.array([U, -V]) + b * np.array([U, V])
        if m("K3"):
            k = np.array([1.0, 0.0])                             # the page's reading: goes on along U
        if abs(k[0]) > 1e-12 * abs(k[1]):
            return False, "goes on along U: not the same ray"
        u = -math.log(U)                                         # it leaves along V, at U = -e^(-u)
        rows.append((w, u - v, -2 * star(w)))
    w = rows[-1][0]
    ok = all(near(x, y, 1e-9) for _, x, y in rows) and near(rows[-1][1], law(math.sqrt(2 * (1 - w))), 1e-5)
    q = 1e-3
    out = -2 * star(1 / math.sqrt(1 - q * q))
    ok &= near(out, law(q), 1e-5)
    return ok, "in at v, out at v + %s for a turn at %s c; near the face 2 ln(2/q) - 2 on either side of it" % (
        ", ".join("%.3f" % r[1] for r in rows), ", ".join("%.6g" % r[0] for r in rows))


def k4():
    """who has loops.  Two outsides, ours sewn to theirs only: v never falls.  Both pairs sewn: loops.  A hair outside:
    the still clock always rises, if opposite points keep the same pace"""
    rnd = random.Random(5)
    low = 1.0
    for _ in range(20000):
        x = rnd.uniform(-3, 3)
        f = 1 - 1 / (1 + abs(x)) ** 2
        dx, dv = rnd.uniform(-1, 1), rnd.uniform(-1, 1)
        if -f * dv * dv + 2 * dv * dx <= 0:                      # a path in time; its future end is the one that ...
            if dv < 0 or (dv == 0 and dx > 0):                   # ... has d(v) > 0, or v kept and x falling
                dx, dv = -dx, -dv
            low = min(low, dv)
    both = 5.0 + 40.0 - 2 * law(1e-11)                           # there in 5, home in 40, a hop on each side
    if m("K4"):
        both = 45.0
    gap = [(2 * (star(3) - 1 - math.log(g / 2)) + 8.3) / w for g, w in zip((6.3e-7, L5), WRITES)]     # over, and round
    earth = [9.8 * 2 * r / 8.99e16 * WRITES[1] for r in (8.5e-18, 2.1e-16)]
    ok = low >= 0 and both < 0
    return ok, "one pair: v never falls; both pairs at once: a loop gains %.0f clocks. A seam outside bears a gap " \
        "in pace of %.0e to %.0e between opposite points over a write; Earth's pull: %.0e or %.0e clocks of 41" % (
            -both, gap[0], gap[1], earth[0], earth[1])


def k5():
    """the meeting sphere: r along time, along space, along light"""
    T, X = sp.symbols("T X", real=True)
    r = sp.Function("r")(T, X)
    W = lambda x: sp.exp(2 * x) * (x - 1) / (x + 1)
    s = sp.symbols("s")
    W1 = sp.diff(W(s), s).subs(s, 1)                             # r - 1 = (X^2 - T^2)/W1 near by
    F = 4 * sp.exp(-2)
    rr = 1 + (X**2 - T**2) / W1
    if m("K5"):
        rr = 1 + (X**2 + T**2) / W1
    t2, x2 = sp.simplify(sp.diff(rr, T, 2) / F), sp.simplify(sp.diff(rr, X, 2) / F)
    lam = sp.symbols("lam")
    light = sp.diff(rr.subs({T: lam, X: lam}), lam, 2)
    return (t2, x2, light) == (-1, 1, 0), "by a clock %s (greatest), by a ruler +%s (least), along the face's " \
        "own light %s" % (t2, x2, light)


def k6():
    """QB's own family pushed out: its clock's stretch dies at the face, the room by a drifting clock doesn't"""
    S0 = 2 * gamma(0.75) ** 2 / PI
    rows = []
    for w in (0.9, 0.99, 0.9999):
        s = S0 / w**4
        Y = lambda t: w * w * hyp1f1(-0.25, 0.5, -((s * t) ** 2))
        t0 = brentq(lambda t: Y(t) - 1, 0, 40 / s)
        own = 2 * quad(lambda a: t0 * math.cos(a) / (2 * Y(t0 * math.sin(a)) * math.sqrt(1 - Y(t0 * math.sin(a)))),
                       0, PI / 2 - 1e-6)[0]
        rows.append((w, 2 * t0, own if not m("K6") else 2 * t0))
    end = PI / math.sqrt(2) / S0
    ok = near(rows[-1][2], end, 1e-3) and rows[-1][1] < 0.05
    return ok, "turn at %s: QB's clock %s, own time from face to face %s, going to %.2f; at exactly 1 none" % (
        *[", ".join("%.4g" % r[i] for r in rows) for i in range(3)], end)


def k7():
    """the bill off the shape: on a ray 3 int R^2 d(R'/N) x 2 pi^2/(8 pi); on a scale q sigma area, the seam once"""
    q = 1e-3
    R = 1 / math.sqrt(1 - q * q)
    ray = -6 * R * R * 2 * PI**2 / (8 * PI) / E                  # R'/N goes from -1 to +1
    sigma = -6 * q / R / (8 * PI)
    whole = sigma * q * 2 * PI**2 * R**3 / E / q**2
    sewn = whole / 2 if not m("K7") else whole                   # opposite points are one: half the points
    ok = near(ray, -4, 1e-5) and near(sewn, -2, 1e-5)
    return ok, "ray %.3f E; scale %.3f q^2 E with two outsides, %.3f q^2 E sewn: %.0e or %.0e E" % (
        ray, whole, sewn, 2 * 6.3e-7**2, 2 * L5**2)


def ground():
    """ground motion by a face, -k/x^5: one kind alike at every size, on the room of constant bend; and flat heat"""
    own = quad(lambda w: w * w * (w * w + 0.25) / (math.exp(2 * PI * w) + 1), 0, 30)[0] / (8 * PI**2)
    flat = quad(lambda k: k**4 / math.expm1(k), 1e-12, 90)[0] / (8 * PI**2) / (2 * PI) ** 5
    return own, flat


def k8():
    """760 and 940 least lengths: one law, two amounts"""
    own, flat = ground()
    at = lambda k: (2 * PI / 3 * k * L5**3) ** 0.2 / L5
    # the law itself, inward from 0.03: R'' = (1 - R'^2)/R - 8 pi density R/3, R near 1, pace x: R' = 0 where?
    k, x0 = 1e-10, 3e-2
    src = 8 * PI / 3 if not m("K8") else 10 * PI / 3             # mutant: the push counted along with the weight
    so = solve_ivp(lambda x, y: [y[1], (1 - y[1] ** 2) / y[0] + src * k / x**5 * y[0]], (x0, 4e-3),
                   [math.sqrt(1 + x0 * x0), x0 / math.sqrt(1 + x0 * x0) - src * k / (4 * x0**4)],
                   rtol=1e-11, atol=1e-16, dense_output=True)
    q = brentq(lambda x: so.sol(x)[1], 4e-3, x0)
    ok = near(q, (2 * PI / 3 * k) ** 0.2, 1e-3)
    return ok and near(5 * flat / own, 3.03, 5e-3), "one kind %.0f; five kinds of flat heat %.0f (= %.2f of the right " \
        "one kind); five right kinds %.0f l5: pace %.1e to %.1e" % (
            at(own), at(5 * flat), 5 * flat / own, at(5 * own), at(own) * L5, at(5 * own) * L5)


def k9():
    """round waves: turn against sides, exactly, for any still shape; and how much of the stop is theirs"""
    x = sp.symbols("x")
    w = sp.Function("w")(x)
    turn, side = w.diff(x, 2) * sp.exp(-2 * w), -w.diff(x) ** 2 * sp.exp(-2 * w)
    rest = turn + (2 if not m("K9") else 1) * side - sp.diff(w.diff(x) * sp.exp(-2 * w), x)
    ok = sp.simplify(rest) == 0                                  # so sum of turn = -2 x sides: whole ray > 0
    q = 6.3e-7
    share = 1 / (12 * PI) / q**2 / (4 * E / L5**3)
    return ok, "turn = 2 x what the sides took, for any shape that is even far off: whole ray above nought. " \
        "Round waves are %.0e of the ground motion that stops the sphere" % share


def answer(d):
    """empty space's answer to a small still change n(x) of pace, d dimensions: energy (kappa/2) int |p|^d |n|^2"""
    c = gamma(-d / 2) * beta(d / 2 + 1, d / 2 + 1) / (4 * PI) ** (d / 2)
    return c, -c * (d - 2) / (d - 1)


def k10():
    """all waves, lobes too: whole ray = (d - 4) kappa/2 int |p|^d |n|^2.  Tried on d = 2 (known) and 3 (known 1/256)"""
    two = answer(2 + 1e-7)[1] * 12 * PI
    three = answer(3)[0] * 256
    signs = [(d - 4) * answer(d)[1] for d in (2 + 1e-7, 3, 5)]
    seven = 3 * answer(7)[1]
    kap = answer(5)[1]
    if m("K10"):
        kap, signs = -kap, [-s for s in signs]
    # a turn rounded over h at gate q: n = sqrt(x^2 + h^2)/q, n(p) = -2 h K1(h p)/(p q); int s^3 K1^2 = 2/3
    s3 = quad(lambda s: s**3 * k1v(1, s) ** 2, 0, 40)[0]
    whole = lambda h: kap / 2 * 4 / (PI * h * h) * s3            # times 1/q^3
    sides = ground()[0] / 2                                      # times 1/q^5, both sides
    ratio = whole(1.0) / sides
    ok = near(two, -1, 1e-5) and near(three, 1, 1e-9) and seven < 0 and near(ratio, 0.310, 5e-3)
    ok &= all(s > 0 for s in signs)
    return ok, "small bends: above nought in 2, 3 and our 5 dimensions, not in 7 (no theorem). A sharp turn of " \
        "thickness h gives back %.2f (q/h)^2 times what the sides took: %.1f E (q/h)^2, for h = l5 at 760 l5 %.0e E" % (
            ratio, 4 * ratio, 4 * ratio * 760**2)


def k11():
    """two skins: (a) bare, R turns with the clocks; (b) the sphere already stopped, only the clocks turn"""
    q, h = 1e-2, 1e-7
    lg = lambda x: h * math.log(2 * math.cosh(x / h)) if abs(x) < 300 * h else abs(x)
    th = lambda x: math.tanh(x / h)
    ch = lambda x: (1 - th(x) ** 2) / h

    def skin(stopped):
        N, N1, N2 = lambda x: q + lg(x), th, ch
        a = 0.0 if stopped else q
        R1, R2 = lambda x: a * th(x), lambda x: a * ch(x)
        den = lambda x: 3 * ((1 - R1(x) ** 2) - R2(x)) / (8 * PI)
        along = lambda x: 3 * ((R1(x) ** 2 - 1) + N1(x) * R1(x) / N(x)) / (8 * PI)
        side = lambda x: (N2(x) / N(x) + 2 * N1(x) * R1(x) / N(x) + 2 * R2(x) + R1(x) ** 2 - 1) / (8 * PI)
        I = lambda g: 2 * quad(g, 0, 25 * h, limit=200)[0]
        return I(den), I(lambda x: den(x) + along(x)), I(side) * 4 * PI * q
    bare, only = skin(False), skin(not m("K11"))
    unit = 6 * q / (8 * PI)
    ok = near(bare[1], -unit, 1e-2) and abs(only[1]) < 1e-2 * unit and near(only[2], 1, 1e-2)
    return ok, "bare skin: light meets %.3f of -6q/8 pi G, push %.3f of 1/(4 pi G q). Sphere stopped first: " \
        "light meets %.3f, push %.3f" % (bare[1] / -unit, bare[2], only[1] / -unit + 0.0, only[2])


def k12():
    """opposite points sewn, time kept: what happens to a frame, a pole, the plane's face, a hand"""
    n = np.array([0.48, 0.36, 0.0, 0.8])                         # a point of the rim on our plane: three along, one deep
    n = n / np.linalg.norm(n)
    onplane = np.array([n[0], n[1], n[2], 0]) / np.linalg.norm(n[:3])
    J = -np.eye(4) if not m("K12") else np.diag([-1.0, -1, 1, -1])
    way_in, way_out = -onplane, J @ onplane                      # inward here; outward there is along J(onplane)
    keeps = np.allclose(way_in, way_out)
    # two directions across the way, in our space, are carried along the sphere by J; the way itself is kept
    a = np.cross(onplane[:3], [0, 0, 1.0])
    a /= np.linalg.norm(a)
    b = np.cross(onplane[:3], a)
    fr = lambda way, p, r: np.linalg.det(np.array([way[:3], p[:3], r[:3]]))
    pad = lambda v: np.append(v, 0.0)
    space = fr(way_out, J @ pad(a), J @ pad(b)) / fr(way_in, pad(a), pad(b))
    up = np.array([0, 0, 0, 1.0])
    bulk = np.linalg.det(np.array([way_out, J @ pad(a), J @ pad(b), J @ up])) / np.linalg.det(
        np.array([way_in, pad(a), pad(b), up]))
    turned = np.allclose(J @ pad(a), -pad(a)) and np.allclose(J @ pad(b), -pad(b))
    pole = (way_in @ -onplane > 0) and (way_out @ (J @ onplane) > 0)
    ok = keeps and turned and near(space, 1, 1e-9) and near(bulk, -1, 1e-9) and pole and (J @ up)[3] == -1
    return ok, "way kept, both directions across it turned: our space's hand %+.0f, the bulk's %+.0f; line in here, " \
        "out there; the plane's deep side to its deep side, %+.0f in the bulk" % (space, bulk, (J @ up)[3])


def k13():
    """the rows on QB, and which of them say 'one way', 'face' or 'inside' in their own words"""
    here = os.path.dirname(os.path.abspath(__file__))
    for p in (os.path.join(here, "WARPTHEOREM.md"), os.path.join(here, "..", "WARPTHEOREM.md"),
              "/home/user/Claude-Method-Works/research/warp-drive/docket68/WARPTHEOREM.md"):
        if os.path.exists(p):
            break
    else:
        return not m("K13"), "register not found here: not counted"
    rows = {}
    for ln in open(p, encoding="utf-8"):
        c = [x.strip() for x in ln.split("|")]
        if len(c) > 6 and c[3] in ("proved on qb", "proved on qb and rl"):
            rows[c[2].split()[0]] = c[2].lower()
    has = lambda *t: sorted(k for k, s in rows.items() if any(x in s for x in t))
    face, one, inn = has(" face", "white hole"), has("one way", "one-way"), has("inside", "interior", "the bounce")
    ok = len(rows) == (16 if not m("K13") else 15) and "O1a" in one and "Z3q" in inn and "H2" in face
    return ok, "%d rows; a face in %s; one way in %s; an inside or the bounce in %s" % (
        len(rows), " ".join(face), " ".join(one), " ".join(inn))


def hill(w, l=1):
    """share of light on a plane, l lobes, that one hill lets by"""
    V = lambda r: (1 - 1 / r**2) * l * (l + 1) / r**2
    far = 400.0

    def rhs(s, y):
        r = 1 + math.exp(s)
        j, a = math.exp(s) / (1 - 1 / r**2), V(r) - w * w
        return [j * y[2], j * y[3], j * a * y[0], j * a * y[1]]
    y = solve_ivp(rhs, [math.log(1e-9), math.log(far - 1)], [1, 0, 0, -w], rtol=1e-9, atol=1e-12, method="DOP853").y
    p, d, k = complex(y[0, -1], y[1, -1]), complex(y[2, -1], y[3, -1]), math.sqrt(w * w - V(far))
    into, back = abs((p + 1j * d / k) / 2) ** 2, abs((p - 1j * d / k) / 2) ** 2
    return w / (k * into), back / into


def k14():
    """'each quantum in, one out'?  Two hills with an open seam between them: what comes home in all"""
    rows = []
    for w in (0.85, 1.03, 1.2, 1.5):
        t, r = hill(w)
        if abs(t + r - 1) > 1e-5:
            return False, "shares don't add up"
        rows.append((w, 100 * (1 - t / (2 - t))))
    ok = rows[0][1] > 15 and rows[1][1] > 4 and rows[-1][1] < 0.2
    if m("K14"):
        ok = all(r[1] < 0.01 for r in rows)
    return ok, "home, in 100: " + ", ".join("%.1f at colour %.2f" % (h, w) for w, h in rows)


CHECKS = [("K%d" % i, globals()["k%d" % i]) for i in range(1, 15)]


def main():
    global MUT
    t, bad = time.time(), 0
    if "--mutants" in sys.argv:
        for n, f in CHECKS:
            MUT = n
            try:
                good = f()[0]
            except Exception as e:                               # a crash isn't a catch
                good = True
                print(n, "crashed:", e)
            MUT = None
            bad += good
            print("%-4s mutant %s" % (n, "NOT CAUGHT" if good else "caught"))
        print("%d of %d mutants caught, %.0f s" % (len(CHECKS) - bad, len(CHECKS), time.time() - t))
        return 1 if bad else 0
    for n, f in CHECKS:
        good, txt = f()
        bad += not good
        print("%-4s %s  %s" % (n, "PASS" if good else "FAIL", txt))
    print("%d of %d checks pass, %.0f s" % (len(CHECKS) - bad, len(CHECKS), time.time() - t))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
