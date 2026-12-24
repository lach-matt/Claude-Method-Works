#!/usr/bin/env python3
"""gaps_8d.py -- item 727: which open points change when the corridor is looked at in all eight dimensions.

M, 727: "lets view/build the corridor in 8D instead of just the 5D and see if that closes any other gaps."  The page is
GAPS-8D-727.md, with one line for every open point.  This script has the sums that its answers rest on, and counts the
page's own answers.  The shape is M's 638.  GIVEN (corridor_exact8.py, not done again here): the exact 8D corridor
    g8 = Omega^-2 [ g5 + dw1^2 + dw2^2 + dw3^2 ],  Omega = 1 + (|w1| + |w2| + |w3|)/a,  G5 = G8/((2/15) a^3).
Units: c = hbar = 1, l5^3 = G5, l8^6 = G8.  l5 = (l_P^2 l)^(1/3).

  D0 (read) M's words 484, 612, 635, 676, 684 and 694, verbatim.
  D1 (computed, exact) Another cell in our still bulk: its gravity is G/Omega_n^2 and its clock runs at 1/Omega_n of
     ours.  Of the eight positions none with our G can stand there, and d(n) (half our G) only at Omega_n = sqrt2.
     (computed) Every such cell across the walls that is nearer than the corridor's own depth has our black face too.
  D2 (computed, exact) The still bulk's own horizon is a Cauchy horizon (484): a ray from beyond it goes back to the far
     edge without meeting any moment of ours.  A thing let go gets there in (pi/2)(a/sqrt3)/c of its own time.
     (computed) With the dark energy in, the first horizon is an ordinary one, some 70 a off, and more of our bulk.
  D3 (computed, exact) Our plane's push and the walls' are constant along themselves, and the bulk's constant is QB's
     own clock constant.  So what comes out beyond the bounce has our a, our l, our G5 and our G.  (estimate) Another l
     there costs 8 r_h/(3 pi l) of the energy at the most.  Another a without its own bulk constant is not possible.
  D4 (computed) What the corridor asks of a: nothing but that it be far under r_h.  The 6 l5 comes from SOURCE's waves.
  D5 (computed; estimate where the edge is) N = A/4 is exact but for the corridor's far edge: some 71 (a/l5)^3 bits for
     every README, 255 to 15,000.
  D6 (computed) The last hole (I3s's 176 bits) is 2.91 l5 wide, 0.5 to 1.9 times a.  By the same rule with the bulk's
     own smallest length it is 2.91 l8: 120 to 940 bits.
  D7 (computed) A wall made as our plane is, by a field at strength one: its thickness is 0.77 to 0.43 of a.  The
     formula gives our plane's own 10 TeV (659) in five dimensions.
  D8 (computed, exact) Light: the three walls gather it by their bend alone, weight (4/3) a^3, and the depth does not
     (it runs as a logarithm).  All four together are exactly on the edge.  Gravity's trace goes as (a/r)^3 and light's
     as a/r.  A magnetic charge is a sheet that fills the four outside directions; its lines run in our three only.
     (estimate) The field yields our plane beyond Omega = 180, where 2 percent of it is.  So the count moves by that.
  D9 (computed, exact) Mass that is motion along the walls: from our face to the middle it drifts r_h times m/E.  It
     stays at our place only above E/m = r_h/a.  (computed) And it is hardly ever here: (m a)^3.
  D10 (computed; estimate where the edge is) What the corridor gives off into the deep walls: 2e-6 of the glow if its
     edge is at r_h, 2e-3 if at 3 r_h (six times as much at the largest l).  It is not (a/r_h)^3 = 1e-27.
  D11 (estimate) The energy in the edge is 160 to 10,000 times one clock of the glow's debt.  So if it fell back on
     position n's face in its first 5 to 9 clocks it would turn it black.
  D12 (computed, exact) A thing and its mirror image attract in any mirror-symmetric shape, bent or not (one line of
     proof on the page; tried here on 400 random chains with the shape's own weight).
  D13 (computed, exact) The angle between two walls turns its sign in a mirror, so nothing at our place pulls on it to
     first order.  (computed, gravity's answer left out) One Planck unit of it is 1/sqrt2 of a radian, and our gravity
     goes as the cosine of the lean.
  D14 (computed, exact) No way round through any of the four outside directions is quicker than along our plane.
  D15 (counted) The page's own answers.

ASSUMED.  638's shape; thin walls in D4 to D6; that light is a field of all eight dimensions in D8's second half.
python3 gaps_8d.py [--selftest | --mutants]        about 15 s
"""
import math
import os
import re
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import CubicSpline
from scipy.special import jv

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
REC = os.path.join(HERE, "..")
MUT = {}
HB, C, G, EV = 1.054571817e-34, 299792458.0, 6.6743e-11, 1.602176634e-19
LP = math.sqrt(HB * G / C ** 3)
ELLS = (0.667e-9, 1.0607e-5)
A = (1.53, 6.0)                                                    # a in l5 (637)
BODY, EXAMPLE, LEAST = 2.5e28, 2742570311524972, 7.12e9            # bits
LAM = 6.4e-29                                                      # the vacuum's debt a clock, over E (FACE-END-726)
L_H = 1.65e26                                                      # m, our horizon when only the offset is left
WORDS = {484: "there are no chaucy horizons", 612: "do we need a swap if we are passing through the bulk",
         635: "Likely option 1", 676: "the bulk is filled with this field",
         684: "position n shouldn't have to share either",
         694: "Do you rule that a turned sign makes another cell? - yes"}


def l5(ell):
    return (LP ** 2 * ell) ** (1 / 3)


def rh(bits):
    """the hole's radius in l5"""
    return (2 * bits * math.log(2) / math.pi ** 2) ** (1 / 3)


def l8(a):
    """the 8D bulk's smallest length in l5, a in l5"""
    return (2 / 15 * a ** 3) ** (1 / 6)


# ------------------------------------------------------------------ D0
def words():
    with open(os.path.join(REC, "M-RULINGS-2026-10-03.md"), encoding="utf-8") as f:
        t = f.read()
    miss = []
    for n, w in WORDS.items():
        m = re.search(r"^%d\. .*?(?=^\d{3}\. |\Z)" % n, t, re.M | re.S)
        if not m or w not in re.sub(r"\s+", " ", m.group(0)):
            miss.append(n)
    return miss


# ------------------------------------------------------------------ D1
def cells():
    """a mass m at rest at Omega_n: energy m/Omega_n to us, at a flat distance Omega_n times the local one"""
    g, m, om, r = sp.symbols("G m Omega r", positive=True)
    pull = g * (m / om) / (om * r) if not MUT.get("share") else g * m / r
    ratio = sp.simplify(pull / (g * m / r))
    half = math.sqrt(2)
    where = {"in the depth": math.log(half), "along one wall": math.log(half),
             "across all three": math.log(half) / 3 ** .5}
    reach = [(a / 3 ** .5 * math.log(rh(BODY) / a), a * math.log(rh(BODY) / a)) for a in A]
    return ratio, om, where, reach


# ------------------------------------------------------------------ D2
def horizon():
    """empty AdS: 1/Z = (cos T + sin X cos(theta))/cos X; our stretch is where it is above nought; our moment t = 0 is
    T = 0.  A ray that left the edge at T = eps toward the middle, seen backward from (T, X) = (pi/2 + eps, 0)."""
    eps = 0.2 if not MUT.get("inside") else -0.2
    s = np.linspace(0, math.pi / 2, 2001)
    inside = np.cos(math.pi / 2 + eps - s) - np.sin(s)
    never = bool(np.all(inside < 1e-12)) and math.pi / 2 + eps - s[-1] > 0
    fall = quad(lambda u: 2 / math.sqrt(2 * u * u + u ** 4) * u / (1 + u * u), 1e-12, np.inf)[0]   # Omega = 1 + u^2
    own = [math.pi / 2 * a / 3 ** .5 * l5(e) / C for a, e in zip(A, ELLS)]
    depth = [math.pi / 2 * e / C for e in ELLS]
    far = [math.log(2 * L_H * 3 ** .5 / (a * l5(e))) / 3 ** .5 for a, e in zip(A, ELLS)]
    return never, fall, own, depth, far


# ------------------------------------------------------------------ D3
def carried():
    """a sheet with push s and nothing else on it: its own law D_a S^ab = 0 with S^ab = -s h^ab leaves d_b s = 0"""
    t, r = q = sp.symbols("t r", positive=True)
    s, f = sp.Function("s")(t, r), sp.Function("f")(t, r)
    h = sp.diag(-f, 1 / f) if not MUT.get("matter") else sp.diag(-f, 1 / f)
    S = -s * h.inv() + (sp.diag(sp.Function("u")(t, r), 0) if MUT.get("matter") else sp.zeros(2))
    hi = h.inv()
    gam = [[[sum(hi[i, d] * (sp.diff(h[d, j], q[k]) + sp.diff(h[d, k], q[j]) - sp.diff(h[j, k], q[d]))
                 for d in (0, 1)) / 2 for k in (0, 1)] for j in (0, 1)] for i in (0, 1)]
    div = [sum(sp.diff(S[a, b], q[a]) + sum(gam[a][a][c] * S[c, b] + gam[b][a][c] * S[a, c] for c in (0, 1))
               for a in (0, 1)) for b in (0, 1)]
    left = [sp.simplify(div[b] + sum(hi[b, c] * sp.diff(s, q[c]) for c in (0, 1))) for b in (0, 1)]
    push = left == [0, 0]
    price = [8 * rh(BODY) * l5(e) / (3 * math.pi * e) for e in ELLS]
    miss = [(a / rh(BODY)) ** 2 for a in A]                        # what an a off by this much leaves unbalanced
    bend = sorted((a * l5(e) / e) ** 2 for a in A for e in ELLS)   # l's part of the bulk's constant is a third of it
    same = [bend[0] / 2, bend[-1] / 2]
    even = [2e-12 * bend[0] / 3, 2e-12 * bend[-1] / 3]
    return push, price, miss, same, even


# ------------------------------------------------------------------ D4 to D6
def needs():
    """the shortest wave each part of the trip uses, in l5, beside a"""
    heat = 2 * math.pi                                             # lambda = 2 pi hbar c/E, k T = hbar c/(2 pi r_h)
    top = lambda bits, times: heat * 2 * math.pi * rh(bits) / (times * math.log(bits))   # the hottest single quantum
    out = {"the least README's hole": rh(LEAST), "the example's hole": rh(EXAMPLE), "a body's hole": rh(BODY),
           "the example's write, its hottest quantum": top(EXAMPLE, 2.68), "a body's write": top(BODY, 2.54),
           "a body's write with charges, 25 times the heat": top(BODY, 25.0)}
    core = [HB * C / (10.05e12 * EV) * math.sqrt(e / 8.24e-6) / l5(e) for e in ELLS]      # our plane's thickness (659)
    src = 5.949
    loose = 0.01 ** (1 / 3) * rh(LEAST)                            # a trace (a/r)^3 of 1 percent at the least hole
    return out, core, src, loose, loose / 3 ** .5 / l8(loose), 0.01 ** (1 / 3) * rh(EXAMPLE)


def tail(x):
    """the share of gravity's weight (and of the hole's area) beyond |w1| + |w2| + |w3| = x a"""
    return 30 * (1 / (3 * (1 + x) ** 3) - 1 / (2 * (1 + x) ** 4) + 1 / (5 * (1 + x) ** 5))


def edge(bits, a):
    q = rh(bits) / a
    return tail(q - 1) * bits if not MUT.get("edge") else tail(q - 1)


def last():
    """r_h where the bend at the horizon, sqrt72/r_h^2, is one over the smallest length squared"""
    r = 72 ** .25
    bits = lambda x: math.pi ** 2 * x ** 3 / (2 * math.log(2))
    return r, bits(r), [bits(r * l8(a)) for a in A], [r * l8(a) for a in A]


# ------------------------------------------------------------------ D7
def thick(g2=1.0, reach=None):
    """M^(D-1) = g^2 s/2 for a wall of one field with s = 2 F^2 M and F^2 = M^(D-2)/g^2.  Five: s = 3/(4 pi l5^3 l).
    Eight: s = 12/(8 pi l8^6 a)."""
    e = 8.24e-6
    five = (g2 * 3 / (8 * math.pi * l5(e) ** 3 * e)) ** .25 * HB * C / EV / 1e12
    power = 7 if not MUT.get("power") else 4
    wall = lambda a: 1 / (g2 * 6 / (8 * math.pi) * a ** 6 / l8(a) ** 6) ** (1 / power)
    return wall(reach) if reach else (five, [wall(a) for a in A])


# ------------------------------------------------------------------ D8
def light():
    s, z, X = sp.symbols("s z X", positive=True)
    p = 4 if not MUT.get("gravity") else 6
    walls = 8 * sp.integrate(s ** 2 / 2 * (1 + s) ** -p, (s, 0, sp.oo))
    depth = sp.integrate(1 / (1 + z), (z, 0, sp.oo))
    traces = []
    for q in (6, 4):                                               # the weight Omega^-q; the wave that dies away
        nu = sp.Rational(q - 1, 2)
        wave = sp.series(sp.simplify(sp.expand_func(sp.besselk(nu, X)).rewrite(sp.exp) * X ** nu), X, 0, 7).removeO()
        odd = [k for k in (1, 3, 5) if sp.simplify(sp.expand(wave).coeff(X, k)) != 0]
        traces.append(odd[0] - 2)
    # Maxwell for F = g sin(theta) d theta d phi, the same at every depth, weight Omega^-4 times any D(z)
    th, w, zz, r = sp.symbols("theta w z r", positive=True)
    Om, D = 1 + w + zz, sp.Function("D")(zz)
    F = sp.sin(th)
    flux = sp.diff(D * Om ** -8 * r ** 2 * sp.sin(th) * Om ** 4 * F / (r ** 4 * sp.sin(th) ** 2), th)
    sigma = lambda t, f: abs(math.sin(t)) * (abs(math.cos(f)) + abs(math.sin(f))) + abs(math.cos(t))
    n = 160
    x, wt = np.polynomial.legendre.leggauss(n)
    ang = (x + 1) * math.pi / 4
    i4 = 8 * sum(wt[i] * wt[j] * math.sin(ang[i]) * sigma(ang[i], ang[j]) ** -4 for i in range(n) for j in range(n)) * (
        math.pi / 4) ** 2
    return walls, depth, traces, sp.simplify(flux), 2 / math.pi * .75 * i4


def charges(count=15500, ell=ELLS[1]):
    """the field's strength at a body's hole over our plane's push; where along the walls it reaches one; its share"""
    r = rh(BODY) * l5(ell)
    b = count * 2 * math.pi * HB / EV / (4 * math.pi * r * r)
    e = b * b / (2 * 1.25663706e-6) / (3 * C ** 4 / (4 * math.pi * G * ell ** 2))
    x = (e / 20) ** -.25                                           # weights: light 4/3, our plane's push 1/15
    return e, x, 3 / x - 3 / x ** 2 + 1 / x ** 3


# ------------------------------------------------------------------ D9
def drift():
    """what falls with energy E and mass m = motion along a wall: how far it goes along the wall before the middle"""
    def way(e):                                                    # in r_h: the time it feels, horizon to middle
        return quad(lambda r: 1 / math.sqrt(e * e + 1 / r ** 2 - 1), 0, 1)[0]
    if MUT.get("massless"):
        return [0.0] * 3, [], []
    ways = [way(1), way(10), way(1000)]
    need = [rh(BODY) / a for a in A]
    here = [(a * l5(e) / (HB / (9.109e-31 * C))) ** 3 for a, e in zip(A, ELLS)]           # an electron's mass
    return ways, need, here


# ------------------------------------------------------------------ D10, D11
def through(w, m, l):
    """the share of a wave of energy w, mass m and turning l that gets from the hole's edge to far away (r_h = 1)"""
    f = lambda r: 1 - 1 / r ** 2
    v = lambda r: f(r) * (m * m + (l * (l + 2) + .75) / r ** 2 + 2.25 / r ** 4)
    far = max(30 / math.sqrt(w * w - m * m), 40)
    y = solve_ivp(lambda r, y: [y[1] / f(r), (v(r) - w * w) * y[0] / f(r)], (1 + 1e-4, far), [1 + 0j, -1j * w],
                  rtol=1e-7, atol=1e-9, method="DOP853").y[:, -1]
    k = math.sqrt(w * w - v(far))
    return w / k / abs((y[0] + 1j * y[1] / k) / 2) ** 2


def power(m, nodes=10):
    x, wt = np.polynomial.legendre.leggauss(nodes)
    ws, out = m + 1e-3 + (x + 1) * 1.55, 0.0
    for w, g in zip(ws, wt * 1.55):
        for l in range(4):
            t = through(w, m, l)
            out += g * (l + 1) ** 2 * w * t / math.expm1(2 * math.pi * w) / (2 * math.pi)
            if t < 1e-5:
                break
    return out


def deep():
    """waves along the walls: Phi = rho^(5/2) J_(5/2)(m rho); the share of them on the corridor out to rho = R r_h"""
    ms = [0, .3, .6, .9, 1.3]
    ps = [power(m) for m in ms]
    logp = CubicSpline(ms, np.log(ps))
    nu = 2.5 if not MUT.get("flat") else -0.5
    out = {}
    for R in (1.0, 3.0):
        out[R] = quad(lambda m: math.exp(logp(m)) * m * quad(lambda r: r * jv(nu, m * r) ** 2, 0, R)[0], 0, 1.3,
                      limit=60)[0]
    whole = LAM * 3 * math.pi / 8 * rh(BODY) ** 3                  # the glow, in hbar c^2/r_h^2
    five = 24 * 1.0369 / (8 * math.pi ** 2) * 4 * math.pi / 3 * 8 / (2 * math.pi) ** 5
    return ps[0] / five, {k: 20 * v / whole for k, v in out.items()}, whole


def fallback():
    share = [edge(BODY, a) / BODY for a in A]
    return [s / LAM for s in share], [math.log(1 + s / LAM) for s in share]


# ------------------------------------------------------------------ D12
def mirror(tries=400, n=9, seed=727):
    """chains with weight Omega^-6, even in the mirror, any mass, any lump on one side and its image on the other"""
    rng, worst = np.random.default_rng(seed), -1.0
    for _ in range(tries):
        slope = rng.uniform(0, 1.5)
        link = (1 + slope * np.abs(np.arange(-n, n) + .5)) ** -6.0                         # between i and i + 1
        K = np.diag(rng.uniform(.01, 1) * (1 + slope * np.abs(np.arange(-n, n + 1))) ** -6.0)
        for i, c in enumerate(link):
            K[i:i + 2, i:i + 2] += c * np.array([[1, -1], [-1, 1]])
        lump = np.zeros(2 * n + 1)
        lump[n + 1:] = rng.uniform(-.004 if slope > 1 else 0, 1, n) * (rng.random(n) < .5) * np.diag(K)[n + 1:]
        image = lump[::-1] * (1 if not MUT.get("turned") else -.003)
        ld = lambda v: 2 * np.log(np.diag(np.linalg.cholesky(K + np.diag(v)))).sum()       # fails if one runs away
        worst = max(worst, .5 * (ld(lump + image) + ld(0 * lump) - ld(lump) - ld(image)))
    return worst


# ------------------------------------------------------------------ D13, D14
def weight(tilt):
    """gravity's weight over two walls with one of them turned by an angle, the third summed: (1/30) times this"""
    f = lambda t: (abs(math.cos(t) * math.cos(tilt) + math.sin(t) * math.sin(tilt)) + abs(math.sin(t))) ** -2
    lean = (tilt + math.pi / 2) % math.pi
    kinks = sorted({k * math.pi / 2 for k in range(1, 4)} | {lean, lean + math.pi})
    return quad(f, 0, 2 * math.pi, points=kinks, limit=200, epsabs=1e-12)[0]


def angle():
    x, y, z = sp.symbols("x y z", positive=True)
    step = lambda f: sp.integrate(sp.integrate(sp.integrate(f, (x, 0, sp.oo)), (y, 0, sp.oo)), (z, 0, sp.oo))
    move = 8 * step(x ** 2 * (1 + x + y + z) ** -7) * 12           # times a^3 l/(8 pi G8)
    planck = 16 * sp.Rational(1, 120)                              # the four-direction weight Omega^-6
    rest, h = 0.0 if not MUT.get("leaning") else .17, 1e-3
    slope = (weight(rest + h) - weight(rest - h)) / (2 * h * weight(rest))
    return sp.nsimplify(move) / planck, slope, weight(.3) * math.cos(.3) / weight(0.0)


def round_way(tries=2000, seed=8):
    """light in a flat shape times Omega^-2 goes straight and at one speed in the flat coordinates"""
    rng, best = np.random.default_rng(seed), 9.0
    for _ in range(tries):
        turn = np.append(rng.uniform(0, 1), rng.normal(size=4) * rng.exponential())        # x, then z, w1, w2, w3
        best = min(best, math.hypot(turn[0], *turn[1:]) + math.hypot(1 - turn[0], *turn[1:]))
    return best


# ------------------------------------------------------------------ D15
def tally():
    path = os.path.join(REC, "GAPS-8D-727.md")
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as f:
        t = f.read()
    n = {k: len(re.findall(r"^- \*\*\d+\.\*\* .*?\*\*%s" % k, t.replace("\n  ", " "), re.M))
         for k in ("CLOSED", "MOVED", "UNTOUCHED", "NEW GAP", "closed question")}
    said = re.search(r"(\d+) open points: (\d+) closed, (\d+) moved, (\d+) untouched, (\d+) new, (\d+) in the closed", t)
    return n, [int(x) for x in said.groups()] if said else [], max(len(x) for x in t.splitlines())


def compute(full=True):
    o = {"D0": words(), "D1": cells(), "D2": horizon(), "D3": carried(), "D4": needs(), "D6": last(), "D7": thick(),
         "D5": [[edge(b, a) for a in A] for b in (BODY, EXAMPLE, LEAST)], "D8": light(), "D8b": charges(), "D9": drift(),
         "D11": fallback(), "D12": mirror(), "D13": angle(), "D14": round_way(), "D15": tally()}
    if full:
        o["D10"] = deep()
    return o


def rng_text(v, form="%.3g"):
    return " to ".join(form % x for x in v)


def checks(o):
    r = [("D0", "read", "M's words 484, 612, 635, 676, 684, 694: missing %s" % (o["D0"] or "none"), not o["D0"])]
    ratio, om, where, reach = o["D1"]
    r.append(("D1", "computed, exact", "a cell of our still bulk has G_n = G (%s); half our G at %s of l or a; our "
              "black face reaches %s l5 (straight across) and %s l5 (along one wall)" % (ratio, ", ".join(
                  "%.2f %s" % (v, k) for k, v in where.items()), rng_text([x[0] for x in reach], "%.0f"),
                  rng_text([x[1] for x in reach], "%.0f")), sp.simplify(ratio - om ** -2) == 0 and reach[0][1] > 30))
    never, fall, own, depth, far = o["D2"]
    r.append(("D2", "computed, exact", "a ray from beyond the still bulk's horizon never meets our moment: %s; falling "
              "there takes %.6f L = pi/2 L, %s s across the walls, %s s down the depth; with the offset the first "
              "horizon is %s a off" % (never, fall, rng_text(own, "%.1e"), rng_text(depth, "%.1e"),
                                       rng_text(far, "%.0f")),
              never and abs(fall - math.pi / 2) < 1e-6 and 60 < far[1] < 80))
    push, price, miss, same, even = o["D3"]
    r.append(("D3", "computed, exact; estimate", "a sheet's push is constant along it: %s; our plane made into another "
              "costs at most %s of E; an a off by %s would show at the hole; like walls leave G5 off by %s; like sides "
              "to 1 in 1e12 asks one bulk constant to %s" % (push, rng_text(price, "%.0e"), rng_text(miss, "%.0e"),
                                                     rng_text(same, "%.0e"), rng_text(even, "%.0e")),
              push and 1e-11 < price[1] < price[0] < 2e-8 and max(same) < 2e-33 and max(even) < 2e-45))
    waves, core, src, loose, bend, loose2 = o["D4"]
    r.append(("D4", "computed", "the shortest lengths, in l5: " + "; ".join("%s %.3g" % kv for kv in waves.items())
              + "; our plane's thickness, and a charge's core, %s; SOURCE's waves %.2f.  A trace under 1 percent asks a "
              "under %.0f l5 at the least README (the bulk's bend is then %.0f l8 and a wall %.2f a thick), %.1e for "
              "the example" % (rng_text(core, "%.0e"), src, loose, bend, thick(1.0, loose), loose2),
              min(waves.values()) > 900 and min(core) > 1e4 and abs(waves["the least README's hole"] - 1000) < 1))
    e = o["D5"]
    r.append(("D5", "computed; estimate", "bits on the corridor's far edge: a body %s, the example %s, the least README "
              "%s: the same for all" % tuple(rng_text(x, "%.0f") for x in e),
              abs(e[0][0] - 255) < 3 and abs(e[0][1] / e[1][1] - 1) < 1e-3 and abs(e[2][1] / e[0][1] - 1) < .02))
    r0, b5, b8, r8 = o["D6"]
    r.append(("D6", "computed", "the last hole: %.2f l5 and %.0f bits by l5; %s l5 and %s bits by l8" % (
        r0, b5, rng_text(r8), rng_text(b8, "%.0f")), abs(b5 - 176) < 1 and 115 < b8[0] < 125 and 900 < b8[1] < 1000))
    five, walls = o["D7"]
    r.append(("D7", "computed", "one field at strength one: our plane's is %.2f TeV at 8.24 um (659: 10); a wall is %s "
              "of its reach a thick" % (five, rng_text(walls, "%.2f")), abs(five - 10.05) < .1 and .7 < walls[0] < .8
              and .4 < walls[1] < .46))
    w, d, traces, flux, near = o["D8"]
    r.append(("D8", "computed, exact", "light's weight over the three walls %s a^3, down the depth %s; traces go as "
              "(a/r)^%d for gravity and (a/r)^%d for light (%.2f a/r); the field with lines in our three directions "
              "only: %s" % (
                  w, d, traces[0], traces[1], near, "a solution at every depth" if flux == 0 else flux),
              w == sp.Rational(4, 3) and d == sp.oo and traces == [3, 1] and flux == 0))
    s, x, part = o["D8b"]
    r.append(("D8b", "estimate", "a body's 15,500 charges: %.1e of our plane's push; it yields beyond Omega = %.0f, "
              "where %.1f percent of the field is" % (s, x, 100 * part), 1e-8 < s < 3e-8 and part < .02))
    ways, need, here = o["D9"]
    r.append(("D9", "computed, exact", "drift along a wall, horizon to middle, at E/m = 1, 10, 1000: %s r_h; to stay "
              "within a needs E/m over %s; an electron's mass made so is here with weight %s" % (
                  ", ".join("%.3g" % v for v in ways), rng_text(need, "%.1e"), rng_text(here, "%.0e")),
              abs(ways[0] - .5) < 1e-6 and 5e-4 < ways[2] < 1.1e-3))
    if "D10" in o:
        test, share, whole = o["D10"]
        r.append(("D10", "computed; estimate", "one wave of five dimensions over the smooth count: %.2f; into the deep "
                  "walls, over the whole glow (%.2f): %.0e with the edge at r_h, %.0e at 3 r_h" % (
                      test, whole, share[1.0], share[3.0]),
                  .9 < test < 1.1 and 1e-7 < share[1.0] < 1e-5 and 1e-4 < share[3.0] < 1e-2))
    big, when = o["D11"]
    r.append(("D11", "estimate", "the edge's energy is %s clocks of the debt; it would win for the first %s clocks" % (
        rng_text(big, "%.0f"), rng_text(when, "%.1f")), 100 < big[0] < 300 and 4 < when[0] < when[1] < 11))
    r.append(("D12", "computed, exact", "a lump and its image on 400 bent chains: the mutual energy is never above %.0e"
              % max(o["D12"], 0), o["D12"] < 1e-12))
    kin, slope, cos = o["D13"]
    r.append(("D13", "computed, exact", "the angle's own weight is %s of our gravity's; at the right angle our gravity "
              "leans on it by %.0e; it goes as the cosine: %.6f" % (kin, abs(slope), cos),
              kin == 2 and abs(slope) < 1e-6 and abs(cos - 1) < 1e-6))
    r.append(("D14", "computed, exact", "the quickest of 2000 ways round, over the way along our plane: %.6f" % o["D14"],
              o["D14"] >= 1 - 1e-12))
    t = o["D15"]
    if t:
        n, said, wide = t
        r.append(("D15", "counted", "the page has %s; it says %s; its longest line has %d characters" % (n, said, wide),
                  said[1:] == list(n.values()) and said[0] == sum(n.values()) and wide <= 121))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


MUTANTS = {"share": "D1", "inside": "D2", "matter": "D3", "edge": "D5", "power": "D7", "gravity": "D8", "massless": "D9",
           "turned": "D12", "leaning": "D13", "flat": "D10"}


def mutants():
    caught = 0
    for m, tag in MUTANTS.items():
        MUT.clear()
        MUT[m] = True
        try:
            bad = [x[0] for x in checks(compute(full=m == "flat")) if not x[3]]
        except Exception as exc:                                   # noqa: BLE001
            bad = [tag + " (%s)" % type(exc).__name__]
        MUT.clear()
        hit = any(b.startswith(tag) for b in bad)
        caught += hit
        print("  [%s] %s: %s" % ("caught" if hit else "MISSED", m, ", ".join(bad)))
    print("mutants: %d/%d" % (caught, len(MUTANTS)))
    return caught == len(MUTANTS)


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
