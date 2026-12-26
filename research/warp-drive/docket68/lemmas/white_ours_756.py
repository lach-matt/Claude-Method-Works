"""Position n's own white mouth, from birth to end (item 756). A round mouth in five dimensions.

Units: a clock is r_h/c, energies in E (the README's), sizes in r_h, unless a line says otherwise. f = 1 - m/r^2.
COMPUTED here: P1 to P15 and LAW. READ in the record: r_h, E, N, the writes, the turn's place (4.3e-5 r_h), the shares
that the hill turns back (HILL-751.md), the holding charges, l5. ASSUMED: round shells of light, one cone, an empty sky
unless said, Einstein's law outside the turn; a charged cold mouth as a stand-in for "cold" (P7, P8).
CLOSED, not used: how anything is read at position n; the state of light that keeps a face quiet.
Run: python3 white_ours_756.py            prints the figures
     python3 white_ours_756.py --selftest runs the checks
     python3 white_ours_756.py --mutants  breaks each check once and asks that it fails"""
import math
import sys
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq

C, HB, G, YR = 2.998e8, 1.0546e-34, 6.674e-11, 3.156e7
E_UNITS, N_BITS, LSTEP = 4.14e27, 2.5e28, 1.5e9       # E in hbar c/r_h; bits; r_h over l5 (READ)
MOUTH = {"small": dict(rh=8.5e-18, E=1.54e19, ell=0.667e-9), "large": dict(rh=2.1e-16, E=6.1e17, ell=10.607e-6)}
WRITES = {"small": 2.2e28, "large": 9.3e28, "large, charges": 3.7e25}                                # clocks (READ)
TURN = 4.3e-5                                                                                       # r_h (READ, 734)
QUANTA = 4.0e27                                                                                     # README's (READ)
MUT = None


def mut(name):
    return MUT == name


# ---- the race -------------------------------------------------------------------------------------------------------
def edge_run(p_of_u, u_end, r0=1.0, n=20000):
    """The last ray that nothing from outside can overtake: starts on the still face, m falls by p a clock."""
    h, r, m, out = u_end / n, r0, 1.0, []
    for i in range(n):
        p = p_of_u(i * h)
        rm = r - 0.25 * h * (1 - m / r**2)
        mm = m - 0.5 * h * p
        r -= 0.5 * h * (1 - mm / rm**2)
        m -= h * p
        if m < 1e-4:
            break
        out.append((i * h, r, m, p))
    return np.array(out)


def crossing(y, d, D):
    """One finite lump of outgoing light, energy D, crosses a waiting lump d that sits y = r^2 - m off the face.
    Exact (Dray-'t Hooft-Redmount): f_before f_after = f_inside f_outside. Returns the new y, d, and what gets off."""
    if mut("P2"):
        return y + D, d, D
    share = (y - d) / y                       # what the light keeps
    return y + D, d + D * (1 - share), D * share


def lump_run(T, d0=1e-9, r0=1.5, lumps=2000, law=lambda x: 1 - x, dim_rate=1.0):
    """A waiting lump, and a mouth that leaves in many finite lumps over T clocks. Between lumps: still space."""
    r, d, m, K = r0, d0, 1.0, 0.0
    first = math.log((r * r - m) / d)
    for i in range(lumps):
        h, s = T / lumps, 0.0
        while s < h * (1 - 1e-12):
            dt = min(h - s, 0.004 * r)
            k = r - 0.25 * dt * (1 - m / r**2)
            r2 = r - 0.5 * dt * (1 - m / k**2)
            K += dt / k * dim_rate
            r, s = r2, s + dt
        D = m - law((i + 1) / lumps)
        y, d, _ = crossing(r * r - m, d, D)
        m = r * r - y
        if d >= y:
            return dict(end="black", u=(i + 1) * h, out=1 - m, K=K, fall=None)
        if m < 1e-6:
            break
    return dict(end="white", u=T, out=1 - m, K=K, fall=first - math.log((r * r - m) / d))


def folds(T, law=None, r0=math.sqrt(2)):
    """e-folds gained by what waits, from the start of the release to its end: the sum of du/r on the ray. It starts at
    the hill's top, sqrt(2) r_h, where r^2 - m is just 1; law(x) = mass left."""
    law = law or (lambda x: 1 - x)

    def rhs(t, z):
        m = max(law(t / T), 0.0)
        r = max(z[0], 1e-9)
        return [-0.5 * (1 - m / r**2), 1 / r]

    def gone(t, z):
        return z[0] - 2e-4
    gone.terminal = True
    s = solve_ivp(rhs, (0, T), [r0, 0.0], method="LSODA", rtol=1e-8, atol=1e-10, events=gone)
    return s.y[1, -1]


def selfsimilar(beta, c0):
    """Radius shrinking at an even speed sqrt(beta) (in c): where does an inward ray, r = c x (time left), go?"""
    s = solve_ivp(lambda t, c: (2 * c**3 - c**2 + beta) / (2 * c**2), (0, 400), [c0], rtol=1e-9,
                  events=[_far], method="LSODA")
    return "free" if s.t_events[0].size else "glued"


def _far(t, c):
    return c[0] - 5.0


_far.terminal = True


def flow(T, b, every=20, n=3000):
    """A whole release at an even pace over T clocks. The hill, at sqrt(2) mouth radii, turns the share b back in."""
    m0, u, k, acc, out = 1.0, 0.0, 0, 0.0, 0.0
    r, d = np.empty(0), np.empty(0)
    while m0 > 1e-3:
        dt = min(T / n, 0.02 * math.sqrt(m0), 0.02 * m0 * T)
        L = dt / T
        if len(r):
            mi = m0 + np.concatenate(([0.0], np.cumsum(d)[:-1]))
            fi, fo = 1 - mi / r**2, 1 - (mi + d) / r**2
            if (fo <= 1e-3 * fi).any():
                return dict(end="black", u=u, left=1 - m0, out=out, books=m0 + out + d.sum() + acc)
            q = fo / fi
            clock = np.concatenate(([1.0], np.cumprod(1 / q)[:-1]))
            inn = L * np.concatenate(([1.0], np.cumprod(q)[:-1]))
            r = r - 0.5 * fi * clock * dt
            d = d + inn * (1 - q)
            L = inn[-1] * q[-1]
        m0 -= dt / T
        u, k, acc, out = u + dt, k + 1, acc + b * L, out + (1 - b) * L
        if k % every == 0 and b > 0:
            hill = math.sqrt(2 * (m0 + d.sum()))
            r = np.append(r, max(hill, r[-1] * 1.0005) if len(r) else hill)
            d, acc = np.append(d, acc), 0.0
    return dict(end="white", u=u, left=1 - m0, out=out, books=m0 + out + d.sum() + acc)


def longest_white(b):
    lo, hi = 0.5, 30.0
    for _ in range(9):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if flow(mid, b, n=1500)["end"] == "white" else (lo, mid)
    return math.sqrt(lo * hi)


# ---- a cold mouth: F = (1 - a^2/r^2)^2, a charged stand-in ----------------------------------------------------------
def cold_run(T, d0, u_end):
    """A cold mouth that shrinks and stays cold (what keeps it cold leaves in step), a^2 = 1 - u/T; a waiting lump d0.
    Follows the ray and the share phi = d/(r^2 F) that the light loses in crossing, by the law phi'/phi = F'/2 + F/r."""
    def rhs(t, z):
        a2 = 1 - t / T
        q = 1 - a2 / z[0]**2
        return [-0.5 * q * q, 2 * q * a2 / z[0]**3 + q * q / z[0]]

    def hit(t, z):
        return z[1]
    hit.terminal, hit.direction = True, 1
    r0 = 1.5
    phi0 = math.log(d0 / (r0**2 * (1 - 1 / r0**2)**2))
    s = solve_ivp(rhs, (0, u_end), [r0, phi0], method="LSODA", rtol=1e-10, atol=1e-13, events=hit)
    return s.t_events[0][0] if s.t_events[0].size else None


def cold_life(T, d0):
    """Clocks until a cold mouth that shrinks in step is shut by a lump d0 (near the face, exact)."""
    if mut("P7"):
        return 1 / math.sqrt(d0)
    return math.sqrt(T) * math.asinh(1 / math.sqrt(T * d0))


def law_check(kind):
    """phi'/phi = F'/2 + F/r, against finite lumps by the crossing rule, for a pull (0) and a cold stand-in (1)."""
    a2, r, d, m, K = 1.0, 1.4, 1e-6, 1.0, 0.0

    def F(r, a2):
        return (1 - a2 / r**2)**(2 if kind else 1)

    def rate(r, a2):
        dF = (4 * a2 / r**3) * (1 - a2 / r**2) if kind else 2 * a2 / r**3
        return dF / 2 + F(r, a2) / r * (0.0 if mut("LAW") else 1.0)
    phi0 = d / (r * r * F(r, a2))
    steps, T, h = 40000, 12.0, 12.0 / 40000
    for i in range(steps):
        k = r - 0.25 * h * F(r, a2)
        K += h * rate(k, a2)
        r -= 0.5 * h * F(k, a2)
        phi = d / (r * r * F(r, a2))
        a2 = 1 - 0.8 * (i + 1) / steps                     # the lump leaves: F inside jumps, 1 - phi is kept
        d = phi * r * r * F(r, a2)
    return math.log(d / (r * r * F(r, a2)) / phi0), K


def open_cold(eps, d):
    """A cold mouth that has lost eps of weight and not its holder: F = (1 - 1/r^2)^2 + eps/r^2. Is a lump d caught?"""
    y = np.linspace(-0.5, 2, 400001)
    r2 = 1 + y
    F = (1 - 1 / r2)**2 + (eps - (0 if mut("P8") else d)) / r2
    return bool((F <= 0).any())


# ---- the hill -------------------------------------------------------------------------------------------------------
def back(w, l=1):
    """Share of light's wave l, colour w (hbar c/r_h), that the hill of an empty mouth turns back. V = f l(l+1)/r^2."""
    def rs(r):
        return r + 0.5 * math.log((r - 1) / (r + 1))
    x0, x1 = rs(1 + 1e-7), 60 / w + 40

    def rhs(x, z):
        r, u, v = z
        f = 1 - 1 / r**2
        return [f, v, (f * l * (l + 1) / r**2 - w * w) * u]
    a = solve_ivp(rhs, (x0, x1), [1 + 1e-7, 1.0, 0.0], method="DOP853", rtol=1e-8, atol=1e-10)
    b = solve_ivp(rhs, (x0, x1), [1 + 1e-7, 0.0, w], method="DOP853", rtol=1e-8, atol=1e-10)
    r = a.y[0, -1]
    k = math.sqrt(max(w * w - (1 - 1 / r**2) * l * (l + 1) / r**2, 1e-12))
    psi, dpsi = a.y[1, -1] - 1j * b.y[1, -1], a.y[2, -1] - 1j * b.y[2, -1]
    A, B = 0.5 * (psi + 1j * dpsi / k), 0.5 * (psi - 1j * dpsi / k)
    lo, hi = sorted((abs(A)**2, abs(B)**2))
    return lo / hi


def shrinking_back(w0, table, weight=1.0):
    """Light of one colour w0 all through a release in which the mouth's weight falls by E from weight x E: share of
    the first wave turned back."""
    w, R = table
    x = np.linspace(0, 1, 4001)
    size = np.ones_like(x) if mut("P10") else np.sqrt(weight - x)
    return float(np.trapezoid(np.interp(w0 * size, w, R), x))


# ---- the checks -----------------------------------------------------------------------------------------------------
def P1():
    """The edge never grows, and lies outside the place where the spheres turn, by p r."""
    rng = np.random.default_rng(3)
    ok, amp = True, -0.02 if mut("P1") else 0.02
    for _ in range(4):
        a = rng.uniform(0, amp, 40) if amp > 0 else rng.uniform(amp, 0, 40)
        run = edge_run(lambda u: a[min(int(u), 39)], 30.0, n=6000)
        ok &= bool((np.diff(run[:, 1]) <= 1e-13).all() and (run[:, 1]**2 >= run[:, 2] - 1e-12).all())
    run = edge_run(lambda u: 1e-3, 40.0)
    y = run[-1, 1]**2 - run[-1, 2]
    return ok and abs(y / (1e-3 * run[-1, 1]) - 1) < 0.01, "gap over p r: %.4f" % (y / (1e-3 * run[-1, 1]))


def P2():
    """What waits against how far it stands off: only du/r moves it, however large the lumps that leave."""
    bad = 0.0
    for T, lumps in ((6, 7), (6, 3000), (3, 2), (10, 50)):
        z = lump_run(T, d0=1e-12, lumps=lumps, law=lambda x: 1 - 0.9 * x)
        bad = max(bad, abs(z["fall"] / z["K"] - 1))
    return bad < 1e-3, "worst miss %.1e" % bad


def P3():
    """A mouth that shrinks is shut sooner than one that keeps its size, for every way of shrinking tried."""
    rng, worst = np.random.default_rng(5), 9.0
    for T in (3, 10, 40):
        still = folds(T, law=lambda x: 1.0)
        for _ in range(4):
            cuts = np.concatenate(([0], np.sort(rng.uniform(0, 1, 5)), [1]))
            left = np.concatenate(([1], np.sort(rng.uniform(0.02, 1, 5))[::-1], [0.02]))
            worst = min(worst, folds(T, law=lambda x: float(np.interp(x, cuts, left))) / still)
    if mut("P3"):
        worst = folds(10, law=lambda x: 1 + x) / folds(10, law=lambda x: 1.0)
    r = folds(200) / 200
    return worst > 1 and 1.9 < r < 2.05, "least ratio %.3f; steady release: %.3f e-folds a clock" % (worst, r)


def P4():
    """The speed at which what waits comes loose: radius shrinking faster than c/sqrt(27)."""
    v = 1 / math.sqrt(27) if not mut("P4") else 0.25
    lo, hi = selfsimilar((v * 0.99)**2, v * 1.2), selfsimilar((v * 1.01)**2, v * 1.2)
    return lo == "glued" and hi == "free", "%.4f c: below %s, above %s" % (v, lo, hi)


def P5():
    """A whole release with the echo of its own light. Energy is kept; slow ones go black, only very fast ones don't."""
    b = 0.0 if mut("P5") else 0.07
    a, z = flow(2, b), flow(50, b)
    ok = a["end"] == "white" and z["end"] == "black" and abs(z["books"] - 1) < 2e-3 and abs(a["books"] - 1) < 2e-3
    return ok, "2 clocks: %s; 50 clocks: %s at %.2f with %.3f out" % (a["end"], z["end"], z["u"], z["out"])


def P6():
    """One quantum waiting: the longest release that stays white, if steady, late, early, or at a still size."""
    fall = math.log(QUANTA * (1 if not mut("P6") else 1e9))
    t = {k: brentq(lambda T: folds(T, law) - fall, 5, 300)
         for k, law in (("steady", lambda x: 1 - x), ("late", lambda x: min(1.0, 20 * (1 - x))),
                        ("early", lambda x: max(1 - 10 * x, 0.1 * (1 - x) / 0.9) if x < 1 else 0.0))}
    still = brentq(lambda T: folds(T, lambda x: 1.0) - fall, 5, 300)
    ok = 33 < t["steady"] < 36 and 58 < t["late"] < still < 65 and t["early"] < t["steady"]
    return ok, "steady %.1f, late %.1f, early %.1f clocks; still size %.1f" % (t["steady"], t["late"], t["early"], still)


def LAW():
    """The rate law phi'/phi = F'/2 + F/r against finite lumps, for a pull and for a cold mouth."""
    miss = max(abs(a / b - 1) for a, b in (law_check(0), law_check(1)))
    return miss < 2e-3, "miss %.1e" % miss


def P7():
    """A cold mouth that shrinks in step has a pull at its edge, and is shut sooner than one of fixed size."""
    miss = 0.0
    for T, d in ((1e4, 1e-5), (1e4, 1e-7), (1e5, 1e-8)):
        miss = max(miss, abs(cold_run(T, d, 0.3 * T) / cold_life(T, d) - 1))
    return miss < 0.06, "miss %.3f" % miss


def P8():
    """Cold, and its weight falls but not its holder: a lump is caught only if it outweighs what has left."""
    ok = not open_cold(1e-3, 0.0) and not open_cold(1e-3, 0.07e-3) and not open_cold(1e-3, 0.99e-3)
    return ok and open_cold(1e-3, 1.02e-3), "0.07, 0.99 of it: open; 1.02: shut"


def P9():
    """The white inside: light 1 - ln 2 clocks from middle to face, a free riser 1/2, nothing longer than 1; stretch."""
    v = (lambda r: 1 / r) if not mut("P9") else (lambda r: 1 / math.sqrt(r))
    light = quad(lambda r: 1 / (1 + v(r)), 0, 1)[0]
    free = quad(lambda r: 1 / v(r), 0, 1)[0]
    most = quad(lambda r: 1 / math.sqrt(v(r)**2 - 1), 0, 1)[0]

    def seen(R):                                # own time of a free riser, over far time, between two rays of light
        h = 1e-5
        far = quad(lambda r: 1 / v(r) - 1 / (1 + v(r)), R, R + h)[0]
        return (h / v(R)) / far
    miss = max(abs(seen(R) / (1 + 1 / R) - 1) for R in (0.1, 1.0, 3.0))
    ok = abs(light - (1 - math.log(2))) < 1e-9 and abs(free - 0.5) < 1e-9 and abs(most - 1) < 1e-6 and miss < 1e-3
    return ok, "light %.4f, free %.3f, most %.3f, stretch miss %.0e" % (light, free, most, miss)


_TAB = None


def table():
    global _TAB
    if _TAB is None:
        w = np.concatenate(([0.0], np.linspace(0.08, 1.6, 24), [2.0, 2.6, 3.4]))
        _TAB = (w, np.array([1.0] + [back(x) for x in w[1:]]))
    return _TAB


def P10():
    """The hill rises as the mouth shrinks: light of one colour is turned back far more than at a mouth of one size."""
    t = table()
    R = [float(np.interp(g / 23.2, *t)) for g in (10, 15, 23)]
    read = abs(R[0] - 0.88) < 0.02 and abs(R[1] - 0.42) < 0.02 and abs(R[2] - 0.031) < 0.005
    s = shrinking_back(1.0, t)
    return read and s > 5 * np.interp(1.0, *t), "at one size %.3f, shrinking %.3f" % (np.interp(1.0, *t), s)


def P11():
    """Bits and size: a mouth's room goes as its weight to the 3/2. Even light leaves it overfull by 4/27 N at most."""
    x = np.linspace(0, 1, 100001)
    over = (1 - x) - (1 - x)**(1.5 if not mut("P11") else 1.0)
    i = int(np.argmax(over))
    half = 1 - 0.5**1.5
    return abs(over[i] - 4 / 27) < 1e-6 and abs(x[i] - 5 / 9) < 1e-3 and abs(half - 0.6464) < 1e-3, \
        "over by %.4f N at %.3f out; first half of the weight takes %.3f of the bits" % (over[i], x[i], half)


def P12():
    """Recoil by chance: n quanta each its own way out. Speed at half c/sqrt(n), shift over the release cT/sqrt(n)."""
    rng, n, runs = np.random.default_rng(1), 4000, 1500
    push = rng.uniform(-1, 1, (runs, n)) * math.sqrt(3)                         # one direction, mean square 1/3 of c^2
    push *= 1 / math.sqrt(3) if not mut("P12") else 2.0
    left = 1 - np.arange(n) / n
    v = np.cumsum(push / n / left, axis=1)
    half = math.sqrt(3 * np.mean(v[:, n // 2]**2)) * math.sqrt(n)
    shift = math.sqrt(3 * np.mean((v.sum(axis=1) / n)**2)) * math.sqrt(n)
    return abs(half - 1) < 0.08 and abs(shift - 1) < 0.08, "speed %.3f, shift %.3f (want 1)" % (half, shift)


def surroundings(k):
    m = MOUTH[k]
    M = m["E"] / C**2
    clock, T = m["rh"] / C, WRITES[k] * m["rh"] / C
    a5 = 9.81
    r5, r4 = (C**2 * m["rh"]**2 / a5)**(1 / 3), math.sqrt(G * M / a5)
    v, n = 470.0, 2.5e25
    b = m["rh"] * C / v * (1 if not mut("P13") else v / C)
    hits = math.pi * b * b * n * v
    power = m["E"] / T
    edd = 4 * math.pi * G * M * 1.67e-27 * C / (0.01 * 6.65e-29)
    return dict(M=M, clock=clock, T=T, oneg=r5 if r5 < m["ell"] else r4, one_m=G * M, b=b, hits=hits,
                first=1 / hits, first_clocks=1 / hits / clock, power=power, over=power / edd,
                sun=math.sqrt(power / (4 * math.pi * 1361)), tnt=m["E"] / 4.184e15)


def P13():
    """In a room of air the first molecule comes long after the way out is shut by other things."""
    s, g = surroundings("small"), surroundings("large")
    ok = s["b"] < MOUTH["small"]["ell"] and g["b"] < MOUTH["large"]["ell"] and 5e5 < s["hits"] < 2e6
    ok = ok and s["first_clocks"] > 1e15 and g["first_clocks"] > 1e12
    return ok, "hits a second %.1e, %.1e" % (s["hits"], g["hits"])


def P14():
    """The last part: at the bulk's smallest length the mouth has some 7 bits and joules left, at either size."""
    p = 3 if not mut("P14") else 2
    bits = N_BITS / LSTEP**p
    e = [MOUTH[k]["E"] / LSTEP**2 for k in MOUTH]
    return 5 < bits < 10 and abs(e[0] - 6.8) < 0.2 and abs(e[1] - 0.27) < 0.02, "%.1f bits; %.2f, %.2f J" % (bits, *e)


CARRIERS = (("light", "small", 0.07, 1.51), ("light", "large", 0.09, 1.05), ("light", "large, charges", 0.012, 11.1),
            ("gravity's waves", "small", 0.05, 1.39), ("gravity's waves", "large", 0.06, 1.08),
            ("electrons on lines", "large, charges", 6e-7, 1.0))                              # shares back: READ, 751


def shut(name, where, b, W):
    """Clocks till the first quantum is turned back, and till the face is shut; then the share of the README out."""
    T = WRITES[where]
    first = T / QUANTA / b
    q = W / QUANTA
    black = first + math.log(1.572 / q)                         # turned back at the hill's top, 1.41 r_h
    debt = 64.3                                                  # an empty sky's debt alone (READ, 743)
    end = min(black, debt) if not mut("P15") else black * 1e20
    return first, black, end, end / T, "black" if black < debt else "colours off"


def P15():
    """Whoever carries it, next to nothing of the README is out when the face is shut or its colours are off."""
    rows = [shut(*c) for c in CARRIERS]
    return all(r[3] < 1e-23 for r in rows), "most out: %.1e" % max(r[3] for r in rows)


CHECKS = dict(P1=P1, P2=P2, P3=P3, P4=P4, P5=P5, P6=P6, LAW=LAW, P7=P7, P8=P8, P9=P9, P10=P10, P11=P11, P12=P12,
              P13=P13, P14=P14, P15=P15)


def selftest():
    good = 0
    for k, fn in CHECKS.items():
        ok, what = fn()
        good += ok
        print("%-4s %s  %s  [%s]" % (k, "ok  " if ok else "FAIL", fn.__doc__.split("\n")[0].strip(), what))
    print("%d of %d checks pass" % (good, len(CHECKS)))
    return good == len(CHECKS)


def mutants():
    global MUT
    caught = 0
    for k, fn in CHECKS.items():
        MUT = k
        try:
            ok = fn()[0]
        except Exception:
            ok = False
        caught += not ok
        print("%-4s mutant %s" % (k, "caught" if not ok else "SURVIVES"))
    MUT = None
    print("%d of %d mutants caught" % (caught, len(CHECKS)))
    return caught == len(CHECKS)


def report():
    print("Release at an even pace, echo b: the longest that stays white, clocks")
    for b in (0.09, 0.07, 0.012, 1e-3, 1e-6):
        print("  b = %-7g %.2f" % (b, longest_white(b)))
    print("One quantum waiting:", P6()[1])
    print("Folds in a steady release of T clocks:", ["%g: %.1f" % (T, folds(T)) for T in (2, 4, 8, 16, 32, 64)])
    d = 1 / QUANTA
    for k, T in WRITES.items():
        print("  cold, %-15s one size %.1e, shrinking in step %.1e clocks; e-folds in it %.1e; pull %.1e; out %.1e"
              % (k, 1 / math.sqrt(d), cold_life(T, d), 2 * math.sqrt(T), 2 / math.sqrt(T), cold_life(T, d) / T))
    for c in CARRIERS:
        print("  %-19s %-15s first back %.2g, black at %.0f, end %.0f (%s), out %.1e" % (c[0], c[1], *shut(*c)[:3],
              shut(*c)[4], shut(*c)[3]))
    for k in MOUTH:
        s = surroundings(k)
        print(k, {a: float("%.3g" % b) for a, b in s.items()})
        T = s["T"]
        print("   README's length outside %.2e m, at the turn %.2e m = %.2g ly; chance shift %.2g m; 64 clocks %.1e s"
              % (C * T, C * T / TURN, C * T / TURN / (C * YR), C * T / math.sqrt(QUANTA), 64 * s["clock"]))
    print("   chance speed at half: %.1e m/s" % (C / math.sqrt(QUANTA)))
    t = table()
    for g in (0.6, 0.8, 1.0, 1.25, 1.5, 2.0, 3.0):
        x = 1 - (brentq(lambda w: np.interp(w, *t) - 0.5, 0.3, 1.2) / g)**2
        print("   colour %.2f units (%.0f GeV; %.2f): one size %.4f, shrinking %.3f, half comes back from %.2f out"
              % (g, g * 23.2, g * 0.94, np.interp(g, *t), shrinking_back(g, t), x))
    g = E_UNITS / QUANTA
    print("   mean colour at W = E %.2f units: one size %.3f; shrinking, one colour %.3f; shrinking, colour in step "
          "(starts at 2/3 of the mean) %.3f; a mouth of 2 E %.4f" % (g, np.interp(g, *t), shrinking_back(g, t),
          np.interp(2 * g / 3, *t), shrinking_back(g, t, 2.0)))
    for R in (TURN, 0.1, 0.5, 1.0, 2.0):
        print("   sphere %.2g: stream %.3g c, waves stretched %.3g, light from the middle %.3g clocks"
              % (R, 1 / R, 1 + 1 / R, R - math.log(1 + R)))
    for T in (1.0, 2.0, 3.0):
        z = flow(T, 0.07)
        print("   out in %g clocks, echo 7 in 100: %s, %.2f out, %.2f falls in behind" % (T, z["end"], z["out"],
                                                                                         1 - z["out"]))
    for k, T in WRITES.items():
        rh = MOUTH[k.split(",")[0]]["rh"]
        print("  to stay white a write by size alone, %s: %.1e r_h = %.1e m wide" % (k, T / 63.6, T / 63.6 * rh))
    lanes = 3 * (N_BITS * math.log(2))**2 / (math.pi * E_UNITS * 5)
    print("Lanes that would let N bits out in 5 clocks: %.1e" % lanes)
    for w in ("small", "large"):
        print("  bits: heat per bit %.2f GeV" % ({"small": 3.70, "large": 0.147}[w] * math.log(2)))


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    report()
