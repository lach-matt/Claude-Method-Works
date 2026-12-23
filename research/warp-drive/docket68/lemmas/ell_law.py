#!/usr/bin/env python3
"""ell_law.py -- item 665.  M: "Yes, work out the light field's law. That will help to explanation the weakness of the
field, and put us on a path for ell".  The law of the light field of 664.
Worked in the conversation (computed, stdlib + numpy + scipy + sympy; READ where marked; deduced where marked);
2026-12-23.  J2, J3, J4 and the witness's formula were checked by an agent in this session, by its own methods (J8).
Built on ell_light.py (664), ell_thick.py (657) and ell_step.py (662).
Sources, READ (abstracts): [H] Hook, 1802.10093; [DGQR] Di Luzio, Gavela, Quilez and Ringwald, 2102.00012v2.

  J0 (read) M's words 665, and 666 on agents.
  J1 (computed; deduced) What a law has to do.  Our plane has energy of its own, in powers of its thickness: t^-4, then
     t^-3/l and so on.  The leak enters it from t^-3/l on.  So a light field that moves one leak moves that energy too,
     and is driven (l/t)^3, some 1e43 times, harder than what we see.  It would not be light.  664 asked only that the
     leak and the mass move together, which cures the last of the four orders and not the first three.
  J2 (computed, exact) The law.  The separate field comes in N equal copies, and the light field is an angle theta they
     share, each copy one Nth of a turn from the next:
         m_k^2 = (b_k/(l t)) cos^2 u + (M^2/l^2) sin^2 u,   b_k = b + A cos(theta + 2 pi k/N).
     The four orders hold the leak up to its first, second, third and fourth power, and a sum of p-th powers over the
     copies does not feel theta when p is under N.  So N = 5 is the least that works, and then all four orders are
     unmoved: our plane's energy, and what a witness sees.  With four or fewer they are not.
  J3 (computed, exact) Its energy, in closed form.  With S = x K_(nu-1)(x)/K_nu(x) + nu - 2, X = (S + b)/A, T_N
     Chebyshev's polynomial and v = N theta counted from rest,
         V = (hbar c/16 pi^2 l^4) Int x^3 ln[(T_N(X) - cos v)/(T_N(X) - 1)] dx.
     It converges from N = 5 on.  It is zero at rest and above zero everywhere else, it does not depend on our plane's
     inside, and it is (1 - cos v)/2 of its height D to better than one percent.
  J4 (computed; READ) Why it is weak.  Each copy's leak may swing by order one, but the copies nearly cancel, and what is
     left falls by a steady factor with each copy more.  At most D is 0.099, 0.016, 0.0045 and 0.0017 for 5 to 8
     copies.  No small number is put in.  The mechanism is known: a symmetry "realized as a shift symmetry on the scalar
     and as an exchange symmetry on the particles" [H], with an "exponentially suppressed" mass [DGQR].
  J5 (computed) The balance.  The two demands of 654 are now met at rest: nothing is left over when the light field
     rests.  For each N and swing they fix the mean leak and M^2, on two branches.
  J6 (computed) The path to l.  l = (hbar c D (1 - cos v)/(32 pi^2 rho))^(1/4).  The swing ends where one copy would be
     as open as gravity, b_k = 2 - nu, past which it is unstable.  So each N has a longest l: 13.9 um for 5, 8.8 for 6,
     6.4 for 7, 5.0 for 8, 1.6 for 16.  An l above 8.8 um means exactly five copies [667: if each leak is carried once].
     And l goes as the fourth root, so D known to a factor of 2 gives l to 19 percent.
  J7 (computed) What it does.  It swings about its rest.  For a slope of 1 today, a quarter turn out: w = -0.87, it
     pushes for 16 Gyr more, pulls until 41, then pushes again.  Its energy is never below zero, so it always keeps WEC,
     and it breaks and keeps SEC in turn.  Our universe never stops growing.  Its mass is about 2e-33 eV.  [Corrects 664
     I3, I4 and I7: the mass, the lowest point below zero and the stop at 28 Gyr came from one leak carried past its
     balance.]
  J8 (computed, exact; AGENT; deduced) What it rests on.  The copies are exactly equal, by a true symmetry, or J1
     returns.  Each leak follows one single wave; with a second one, N has to be 9.  Nothing else moves the light field:
     a direct term in our plane's push would, the copies do not forbid it, and gravity is often expected to make one.
     And the leaks are of order one, which is gravity's own strength: b cos^2 u/(l t) = (b/3) k phi'^2.  What is left: N;
     the swing A; where the light field is now; and its reach, about one Planck unit or more a cycle unless it started
     close to the top.  Why there should be equal copies is not derived.  Five is the least; gravity has five parts.
  J9 (the record; deduced) No register row changes.  G does not move, since our plane's energy does not.  A small hole's
     life, 0.4 percent shorter for one separate field (654), would be up to 2 percent shorter for five.

python3 ell_law.py [--selftest | --mutants]
"""
import math
import os
import sys
import warnings
from multiprocessing import Pool

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq, fsolve
from scipy.special import kve

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_fourth as ef  # noqa: E402
import ell_heavy as eh  # noqa: E402
import ell_leak as el  # noqa: E402
import ell_step as es  # noqa: E402
import ell_thick as et  # noqa: E402

warnings.filterwarnings("ignore")
MUT, CACHE = {}, {}
WORDS = ("Yes, work out the light field's law.", "put us on a path for")
AGENTS = "you may utilize additional agents so long as they work within this session"
MASSLESS = 6                                                 # gravity's five parts and the light field's own
OM, AGE = 0.3153, 14.516
LONG = (ef.HC / ef.RHO) ** 0.25                              # m, the dark energy's length


def leaks(n, b, a, theta):
    return [b + a * math.cos(theta + 2 * math.pi * k / n) for k in range(n)]


def powers():
    """J2, exact: cos^p is a sum of cos(m x), m = p, p - 2, ..., and n equal steps leave cos(m x) only when n divides m.
    So the first power whose sum over n copies feels theta is the first p with such an m"""
    return {n: next(p for p in range(1, 40) if any(m % n == 0 for m in range(p, 0, -2))) for n in (3, 4, 5, 6, 8)}


def waves():
    """J8: copies needed when each leak carries a second wave: powers p of cos x and cos 2x reach the N-th wave at
    p = N/2 rounded up, and p has to be over 4; and the leak in gravity's own terms"""
    t, ell, k, b, y = sp.symbols("t ell k b y", positive=True)
    f2 = 3 * t / (k * ell)
    strength = sp.simplify(b / 3 * k * f2 / t ** 2 / sp.cosh(y / t) ** 2 - b / (ell * t) / sp.cosh(y / t) ** 2)
    return [next(n for n in range(1, 30) if math.ceil(n / h) >= 5) for h in (1, 2)], strength


def orders(n):
    """J1, J2: how far the four orders in t/l move with theta, summed over n copies"""
    x, got = np.array([1.3]), []
    for theta in (0.0, 0.7):
        tot = np.zeros(4)
        for b in leaks(n, 2.4, 0.8, theta):
            two, four = (es.order(x, b, -3.0, top=k, h=0.02) for k in (2, 4))
            tot += [float(q[0]) for q in (*two, *four)]
        got.append(tot)
    return n, [abs(float(q)) for q in got[1] - got[0]]


def cheb(n, x):
    return math.cosh(n * math.acosh(max(x, 1.0)))


def height(n, b, a, m2, v, far=1500.0):
    """J3: V in units of hbar c/16 pi^2 l^4, at the angle v from rest"""
    nu = math.sqrt(4 + m2)

    def f(x):
        t = cheb(n, (x * kve(abs(nu - 1), x) / kve(nu, x) + nu - 2 + b) / a)
        return x ** 3 * math.log1p((1 - math.cos(v)) / (t - 1)) if t > 1 else 0.0
    cut = (1e-9, 0.5, 3.0, 20.0, far)
    return sum(quad(f, p, q, limit=200)[0] for p, q in zip(cut, cut[1:]))


def direct(n, b, a, m2, v):
    """the same from 657's own sums, one copy at a time"""
    rest = 0.0 if n % 2 == 0 else math.pi / n
    side = [sum(ef.part(x, m2)[0] for x in leaks(n, b, a, rest + q / n)) for q in (v, 0.0)]
    return side[0] - side[1]


def balance(n, z, branch):
    """J5: mean leak and M^2 at swing z of the way to the edge: same for every witness, nothing left over at rest.
    Each branch is followed down from the edge, z = 1"""
    grav = MASSLESS * ef.part(0, 0.0)[0]
    rest = 0.0 if n % 2 == 0 else math.pi / n

    def meet(z1, start):
        def both(p):
            b, m2 = p
            if m2 <= -4 or b <= 2 - math.sqrt(4 + m2) + 1e-6:
                return [9.0, 9.0]
            two = leaks(n, b, z1 * (b - 2 + math.sqrt(4 + m2)) * (1 - 1e-9), rest)
            return [sum(et.run(x, m2) for x in two) + MASSLESS * 27 / 128, grav + sum(ef.part(x, m2)[0] for x in two)]
        s = fsolve(both, start, xtol=1e-9)
        return s if max(abs(q) for q in both(s)) < 1e-5 else None
    key, starts = (n, branch, MASSLESS), ((2.15, -3.0), (2.15, -3.05), (2.17, -3.15)) if branch else (
        (1.87, -3.27), (1.83, -3.4), (1.81, -3.44), (1.76, -3.55), (1.72, -3.6))
    walk = CACHE.setdefault(key, [])
    if not walk:
        walk.append((1.0, next(q for q in (meet(1.0, x) for x in starts) if q is not None
                               and (q[0] > 2.0) == branch)))
    while walk[-1][0] - z > 0.05:
        walk.append((walk[-1][0] - 0.05, meet(walk[-1][0] - 0.05, walk[-1][1])))
    b, m2 = meet(z, min(walk, key=lambda q: abs(q[0] - z))[1])
    return b, m2, z * (b - 2 + math.sqrt(4 + m2)) * (1 - 1e-9)


def longest(a):
    n, branch = a
    b, m2, swing = balance(n, 1.0, branch)
    top = height(n, b, swing, m2, math.pi)
    return n, branch, b, m2, swing, top, LONG * (top / 16 / math.pi ** 2) ** 0.25


def swing_for(a):
    """how far five copies must swing for a given l, the light field a quarter turn from rest"""
    n, ell = a
    want = 16 * math.pi ** 2 * (ell / LONG) ** 4 * 2

    def miss(z):
        b, m2, s = balance(n, z, True)
        return math.log(height(n, b, s, m2, math.pi) / want)
    z = brentq(miss, 0.4, 0.999, xtol=1e-4)
    return (ell, z, *balance(n, z, True))


def swinging(curve, reach, now):
    """J7: today at the angle `now`, rolling towards rest.  reach: Planck units of its own motion per cycle / 2 pi"""
    slope = curve.derivative()

    def past(z):
        k = z[1]

        def f(n, y):
            m = OM * math.exp(-3 * n)
            h2 = (m + k * curve(y[0])) / (1 - y[1] ** 2 / 6)
            return [y[1] / reach, -(3 - 1.5 * m / h2 - y[1] ** 2 / 2) * y[1] - 3 * k * slope(y[0]) / reach / h2]
        return solve_ivp(f, (-5, 0), [z[0], 0], rtol=1e-9, atol=1e-11, dense_output=True)

    def miss(z):
        x, p = past(z).y[:, -1]
        return [x - now, (OM + z[1] * curve(x)) / (1 - p * p / 6) - 1]
    z = fsolve(miss, [now + 0.2, (1 - OM) / curve(now)])
    r, k = past(z), z[1]

    def state(n):
        x, p = r.sol(n)
        u = k * curve(x)
        return p * p / 6 * (OM * math.exp(-3 * n) + u) / (1 - p * p / 6), u
    m, u = state(0.0)

    def total(y):
        return OM / y[0] ** 3 + y[2] ** 2 / 6 + k * curve(y[1])

    def later(_, y):
        h = math.sqrt(total(y))
        return [y[0] * h, y[2] / reach, -3 * h * y[2] - 3 * k * slope(y[1]) / reach]
    q = solve_ivp(later, (0, 6), [1, *r.y[:, -1]], events=lambda _, y: 4 * y[2] ** 2 / 6 - 2 * k * curve(y[1]),
                  rtol=1e-9, atol=1e-11, max_step=0.05)
    least = min(y[2] ** 2 / 6 + k * float(curve(y[1])) for y in q.y.T)
    return {"mass": math.sqrt(3 * k * float(curve.derivative(2)(0.0))) / reach * ef.EV / ef.HUBBLE,
            "slope": float(slope(now) / curve(now)) / reach, "w0": (m - u) / (m + u), "least": least,
            "turns": [float(x) * AGE for x in q.t_events[0][:3]], "slowest": min(math.sqrt(total(y)) for y in q.y.T)}


def motion(_):
    b, m2, s = balance(5, 0.6, True)
    v = np.linspace(0, 2 * math.pi, 49)
    h = [height(5, b, s, m2, x) for x in v]
    curve = CubicSpline(v, [*h[:-1], h[0]], bc_type="periodic")
    shape = max(abs(x / h[24] - (1 - math.cos(y)) / 2) for x, y in zip(h, v))
    return shape, min(h[1:-1]), swinging(curve, 1.0, math.pi / 2), swinging(curve, 2.0, math.pi / 2)


def job(a):
    if "poly" not in ef.CACHE:
        ef.setup()
    return a[0](a[1])


def compute():
    if "o" in CACHE and not MUT:
        return CACHE["o"]
    ef.setup()
    text = el._item(665)
    o = {"words": all(w in text for w in WORDS) and AGENTS in el._item(666), "powers": powers(), "waves": waves()}
    b, m2, s = balance(6, 0.8, True)
    o["closed"] = [(height(6, b, s, m2, v), direct(6, b, s, m2, v)) for v in (math.pi, 1.0)]
    o["drag"] = (eh.ELL / (eh.HC / (eh.push4(eh.ELL) * 0.5 ** 0.25))) ** 3
    n0 = 4 if MUT.get("four") else 5
    jobs = [(orders, k) for k in (1, 4, n0, 6)] + [(motion, 0)] + [(longest, (n, g)) for n in (5, 6, 7, 8, 16)
                                                                 for g in (True, False)]
    jobs += [(swing_for, (5, x)) for x in (6e-6, eh.ELL, eh.TOP)]
    with Pool(min(4, os.cpu_count() or 1)) as pool:
        r = pool.map(job, jobs, chunksize=1)
    o["orders"], o["motion"], o["long"], o["swing"] = r[:4], r[4], r[5:15], r[15:]
    if not MUT:
        CACHE["o"] = o
    return o


def checks(o):
    r = [("J0", "read", "M's words 665 and 666", o["words"])]
    q = o["orders"]
    r.append(("J1", "computed", "one copy moves the four orders by %s; the first is %.0e times the size of the last" % (
        ", ".join("%.1e" % x for x in q[0][1]), o["drag"]), min(q[0][1]) > 1e-3 and 1e43 < o["drag"] < 1e44))
    r.append(("J2", "computed", "the first power that feels theta: %s copies; four copies move the orders by %s; %d by "
              "at most %.0e, six by %.0e" % (", ".join("%d for %d" % (v, k) for k, v in o["powers"].items()), ", ".join(
                  "%.0e" % x for x in q[1][1]), q[2][0], max(q[2][1]), max(q[3][1])),
              all(k == v for k, v in o["powers"].items()) and max(q[1][1][:3]) < 1e-9 < 1e-3 < q[1][1][3]
              and max(q[2][1]) < 1e-9 and max(q[3][1]) < 1e-9))
    shape, least, one, two = o["motion"]
    r.append(("J3", "computed", "closed form against the sums: %s; its shape is (1 - cos v)/2 to %.4f; least height off "
              "rest %.1e" % (", ".join("%.6f %.6f" % x for x in o["closed"]), shape, least),
              all(abs(a / b - 1) < 5e-3 for a, b in o["closed"]) and shape < 1e-2 and least > 0))
    long = {(x[0], x[1]): x for x in o["long"]}
    r.append(("J4", "computed", "greatest height for 5, 6, 7, 8, 16 copies: " + ", ".join(
        "%.2g" % long[n, True][5] for n in (5, 6, 7, 8, 16)),
        all(long[a, True][5] > 2 * long[b, True][5] for a, b in ((5, 6), (6, 7), (7, 8), (8, 16)))
        and 0.095 < long[5, True][5] < 0.103))
    r.append(("J5", "computed", "five copies, a quarter turn from rest: " + "; ".join(
        "l = %.2f um, mean leak %.2f, swing %.2f, M^2 %.2f" % (x[0] * 1e6, x[2], x[4], x[3]) for x in o["swing"]),
        all(0.45 < x[1] < 1 for x in o["swing"])))
    r.append(("J6", "computed", "longest l in um, on the two branches: " + "; ".join(
        "%d copies %.2f and %.2f" % (n, long[n, True][6] * 1e6, long[n, False][6] * 1e6) for n in (5, 6, 7, 8, 16)),
        13.8e-6 < long[5, True][6] < 14.1e-6 and 8.7e-6 < long[6, True][6] < 8.9e-6
        and all(long[n, False][6] < long[n, True][6] for n in (5, 6, 7, 8, 16))))
    r.append(("J7", "computed", "reach 1: slope %.2f, w0 %.3f, its strong part changes sign in %s Gyr; reach 2: slope "
              "%.2f, w0 %.3f, %s; its energy never under %.1e, our growth never under %.3f of today's; "
              "mass %.1e and %.1e eV" % (
                  one["slope"], one["w0"], ", ".join("%.0f" % x for x in one["turns"]), two["slope"], two["w0"],
                  ", ".join("%.0f" % x for x in two["turns"]), min(one["least"], two["least"]),
                  min(one["slowest"], two["slowest"]), one["mass"], two["mass"]),
              abs(one["w0"] + 0.875) < 4e-3 and 15 < one["turns"][0] < 17.5 and 40 < one["turns"][1] < 43
              and min(one["least"], two["least"]) > 0 and one["slowest"] > 0.01))
    r.append(("J8", "computed, exact", "copies needed with one wave and with two: %d and %d; the leak less b/3 of "
              "gravity's strength: %s" % (*o["waves"][0], o["waves"][1]), o["waves"] == ([5, 9], 0)))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    global MASSLESS
    compute()
    caught = 0
    for name, tag in (("four", "J2"), ("parts", "J6")):
        MUT[name] = True
        keep = MASSLESS
        if name == "parts":
            MASSLESS = 5
        bad = [x[0] for x in checks(compute()) if not x[3]]
        MASSLESS = keep
        MUT.clear()
        caught += tag in bad
        print("  mutant %-6s %s" % (name, "caught by " + ", ".join(bad) if tag in bad else "MISSED " + str(bad)))
    print("%d/2 caught" % caught)
    return caught == 2


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
