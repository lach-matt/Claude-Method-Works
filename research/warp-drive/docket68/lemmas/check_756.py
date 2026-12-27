#!/usr/bin/env python3
"""A skeptic's own sums on item 756 (white holes).  Written from first principles, no code shared with the lemmas.

Units: r_h = c = 1, a clock is r_h/c, a hole of size 1 weighs E = 1 (five dimensions, f = 1 - m/r^2).
COMPUTED here: S1 to S12.  READ: E = 4e27 quanta, the writes, the shares turned back (751), r_h = 1.5e9 l5, the
electric rate of WHITE-KINDS W18.  ASSUMED: round thin shells, the crossing rule f_left f_right = f_past f_future.
Run: python3 check_756.py | --selftest | --mutants"""
import csv
import math
import os
import sys
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

D68 = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "")
NQ, RL5 = 4.0e27, 1.5e9
WRITE = {"large, charges": (3.7e25, 0.01), "small": (2.2e28, 0.06), "large": (9.3e28, 0.075)}       # clocks, share back
MUT, OUT = None, {}


def close(a, b, tol):
    return abs(a / b - 1) < tol


# ---- the crossing law ---------------------------------------------------------------------------------------------
def cross(r, m_in, mu, dm):
    """Light dm on its way out meets a shell mu falling in at r.  Regions: left m_in-dm, past m_in, right m_in+mu."""
    f = lambda m: 1 - m / r**2
    f_future = f(m_in - dm) * f(m_in + mu) / f(m_in)
    m_future = r**2 * (1 - f_future)
    return m_future - (m_in - dm), m_in + mu - m_future                     # the shell after, the light after


def s1():
    """share = mu/(r^2 f) is untouched by a crossing, and grows by e for each unit of the sum of du/r between them"""
    rng, worst, own = np.random.default_rng(7), 0.0, 0.0
    for _ in range(12):
        n, T = int(rng.integers(3, 60)), rng.uniform(2, 7)
        parts = rng.dirichlet(np.ones(n)) * rng.uniform(0.2, 0.9)            # any pattern of finite lumps
        gaps = rng.dirichlet(np.ones(n)) * T
        r, m, mu, K = 1.5, 1.0, 1e-7, 0.0
        s0 = mu / (r * r - m)
        for dm, gap in zip(parts, gaps):
            sol = solve_ivp(lambda u, y: [-0.5 * (1 - m / y[0]**2), 1 / y[0]], (0, gap), [r, K], rtol=1e-10, atol=1e-12)
            r, K = sol.y[0, -1], sol.y[1, -1]
            before = mu / (r * r - m)
            mu2, dm2 = cross(r, m, mu, dm)
            lost = 1 - dm2 / dm
            if MUT == "s1":
                mu2 = mu
            m, mu = m - dm, mu2
            own = max(own, abs(lost / before - 1))
            s = mu / (r * r - m)
            worst = max(worst, abs(math.log(s / before)))
        worst = max(worst, abs(math.log(mu / (r * r - m) / s0) - K))
    return worst < 1e-5 and own < 1e-3, "worst miss %.0e over 12 patterns; the light loses just that share" % worst


def folds(T, law, r0=math.sqrt(2), until=None):
    ev = lambda t, y: y[1] - (until or 1e9)
    ev.terminal = True
    end = lambda t, y: y[0] - 1e-3
    end.terminal = True
    s = solve_ivp(lambda t, y: [-0.5 * (1 - max(law(t / T), 0) / y[0]**2), 1 / y[0]], (0, T * (1 - 1e-9)), [r0, 0.0],
                  method="LSODA", rtol=1e-9, atol=1e-11, events=(ev, end))
    return s.y[1, -1], s.t[-1]


def s2():
    """one quantum waiting: a whole release in 34 clocks if steady, 64 at one size; in a real write still 64"""
    need = math.log(NQ)
    law = (lambda x: 1 - x) if MUT != "s2" else (lambda x: 1.0)
    steady = brentq(lambda T: folds(T, law)[0] - need, 5, 200)
    still = brentq(lambda T: folds(T, lambda x: 1.0)[0] - need, 5, 200)
    slow = folds(1e8, lambda x: 1 - x, until=need)[1]
    OUT["34 against 64; and in a write"] = (steady, still, slow)
    return 33 < steady < 36 and close(still, 64, .01) and close(slow, still, .01), \
        "%.1f; %.1f; in a slow release shut at %.1f" % (steady, still, slow)


def s3():
    """radius falling at an even speed b: rays stick for b < 1/sqrt 27 = 0.1925; 5.2 clocks; 0.385 E a clock at first"""
    top = max((x * x - 2 * x**3, x) for x in np.linspace(1e-3, 0.5, 200001))
    b = math.sqrt(top[0]) * (1.1 if MUT == "s3" else 1)
    gone = {}
    for k in (0.98, 1.02):                                                   # x = way off over the time left
        v = b * k
        far = lambda t, x: x[0] - 9
        far.terminal = True
        s = solve_ivp(lambda t, x: [x[0] - 0.5 + v * v / (2 * x[0]**2)], (0, 400), [1.4 * v], rtol=1e-9, events=far)
        gone[k] = s.y[0, -1]
    return close(b, 1 / math.sqrt(27), 1e-4) and gone[0.98] < 1 < gone[1.02], \
        "b %.4f, life %.2f clocks, %.3f E a clock at first" % (b, 1 / b, 2 * b)


def release(T, b, n=1500, every=15):
    """steady release in T clocks, share b of what gets off thrown back at sqrt 2 sizes: my own many-shell run"""
    m, u, wait, shells, got = 1.0, 0.0, 0.0, [], 0.0
    k = 0
    while m > 2e-3:
        dt = min(T / n, 0.02 * m * T, 0.02 * math.sqrt(m))
        dm, step, inside = dt / T, dt, m
        for s in shells:                                                     # from the inmost outward
            r, mu = s
            y = r * r - inside
            lose = mu / y
            if lose > 0.999:
                return "black", u, 1 - m
            s[0] = r - 0.5 * (y / r**2) * step
            mu2 = mu + dm * lose
            inside += mu
            s[1], dm, step = mu2, dm * (1 - lose), step / (1 - lose)
        m -= dt / T
        wait += b * dm
        got += (1 - b) * dm
        u += dt
        k += 1
        if k % every == 0 and b:
            at = math.sqrt(2 * (m + sum(q[1] for q in shells)))
            if shells:
                at = max(at, shells[-1][0] * 1.0005)
            shells.append([at, wait])
            wait = 0.0
    return "white", u, got


def s4():
    """with 1, 7, 9 in 100 thrown back a steady release stays white if it is over in some 3 to 5 clocks"""
    res = {}
    for b in (0.09, 0.07, 0.012):
        lo, hi = 1.0, 20.0
        for _ in range(8):
            mid = math.sqrt(lo * hi)
            lo, hi = (mid, hi) if release(mid, b)[0] == "white" else (lo, mid)
        res[b] = lo
    OUT["longest white release by echo"] = res
    want = 3.31 if MUT != "s4" else 5.2
    return close(res[0.07], want, 0.06) and 2.9 < res[0.09] < res[0.07] < res[0.012] < 5, str(res)


# ---- the roof -----------------------------------------------------------------------------------------------------
def K(r0):
    return 2 / 3 * (r0**3 - 1)


def s5():
    """the roof K = (2/3)(r0^3-1) clocks a quantum holds for any shape, but hangs on how far out the shape is flat"""
    rng, ok = np.random.default_rng(2), True
    for _ in range(40):
        p, a, c, eps = rng.uniform(1, 9), rng.uniform(0, 3), rng.uniform(.05, 1), 10**rng.uniform(-6, -2)
        # ln of f times any slowed clock near the face, at r = 1 + e^q
        lh = lambda q: math.log(c) + p * math.log((2 + math.exp(q)) / (1 + math.exp(q))**2) + p * q \
            - a / (1 + math.exp(q))**4
        miss = lambda q: math.log(eps) - 2 * math.log(1 + math.exp(q)) - lh(q)
        if miss(0) > 0:
            continue
        T = quad(lambda q: 2 * math.exp(q - lh(q)), brentq(miss, -60, 0), 0, limit=400)[0]
        ok &= T <= K(2.0) / eps * (1 if MUT != "s5" else 0.02)
    hill, one = K(math.sqrt(2)), quad(lambda x: 2 * (x * x + 1), 0, 1)[0]
    need = {k: (1 + 1.5 * t / NQ)**(1 / 3) for k, (t, _) in WRITE.items()}
    OUT["roof, clocks a quantum: hill's top; one face"] = (hill, one, hill * NQ, one * NQ)
    OUT["flat out to r0 mouths covers the write; such a mouth weighs r0^2 E"] = {k: (v, v * v) for k, v in need.items()}
    return ok and close(hill, 1.219, 1e-3) and close(one, 8 / 3, 1e-6) and 2 < need["small"] < 2.2 and \
        3.2 < need["large"] < 3.4, "K %.3f, %.3f; flat to %.2f or %.2f mouths covers the two longer writes" % (
            hill, one, need["small"], need["large"])


def s6():
    """with the share b turned back all the time: the best shape's time as a part of the write"""
    part = {}
    for k, (T, b) in WRITE.items():
        part[k] = tuple(math.sqrt(q * T / b) / T for q in (K(math.sqrt(2)), 8 / 3))
    OUT["the best shape's time, as a part of the write"] = part
    a, s, g = (part[k][0] for k in ("large, charges", "small", "large"))
    if MUT == "s6":
        s = s * 100
    return 1e-12 < a < 3e-12 and s < 5e-14 and g < 3e-14, "%.1e; %.1e; %.1e: only the first is over 1e-12" % (a, s, g)


# ---- open by a hair -----------------------------------------------------------------------------------------------
def hair(d):
    """f = (x^2+d)/(x^2+1+d): clocks to pass the narrow part, and the sum of dx 2/(R^2 f^2) = colour shift per b p"""
    g = lambda q: math.sqrt(d) * math.tan(q)
    L = math.atan(3 / math.sqrt(d))
    f = lambda x: (x * x + d) / (x * x + 1 + d)
    w = lambda q: math.sqrt(d) / math.cos(q)**2
    t = quad(lambda q: 2 * w(q) / f(g(q)), -L, L, limit=600)[0] - 12
    s = quad(lambda q: 2 * w(q) / ((g(q)**2 + 1 + d) * f(g(q))**2), -L, L, limit=600)[0]
    return t, s


def s7():
    """passing time 2 pi/sqrt d, shift pi b p/d^1.5; so d must be AT LEAST 2e-17 .. 4e-19: a narrower gap is worse"""
    ok = True
    for d in (1e-3, 1e-4, 1e-5):
        t, s = hair(d)
        ok &= close(t, 2 * math.pi / math.sqrt(d), 0.03) and close(s, math.pi / d**1.5, 0.03)
    e = 1.5 if MUT != "s7" else 1.0
    rows = {}
    for k, (T, b) in WRITE.items():
        d = (math.pi * b / T / 0.01)**(1 / e)
        shift = lambda q: math.pi * b / T / q**1.5
        rows[k] = dict(d=d, through=2 * math.pi / math.sqrt(d), ten_times_less=shift(d / 10),
                       ten_times_more=shift(d * 10))
    OUT["hair"] = rows
    s = rows["small"]
    return ok and close(rows["large, charges"]["d"], 1.9e-17, .05) and close(s["d"], 9e-19, .03) and \
        s["ten_times_less"] > 0.3 > 0.001 > s["ten_times_more"], "a tenth of the gap: colours off by %.2f, not 0.01" % (
            s["ten_times_less"])


def s8():
    """light against light in the hair: by the lemma's own late electric rate, meetings and hits in one passage"""
    al = 1 / 137.036
    p = al**4 / math.pi * 4.787 / (4 * math.pi) * (1 if MUT != "s8" else 1e-6)       # a meeting's chance (W18)
    rows = {}
    for k, (T, b) in WRITE.items():
        d = (math.pi * b / T / 0.01)**(2 / 3)
        meets = NQ * b / T * 2 * math.pi / math.sqrt(d)                       # strays that one README quantum meets
        rows[k] = dict(meets=meets, hit=meets * p, energy_over_l5=2 / math.sqrt(d) / RL5)
    OUT["hair: strays met by one README quantum; hits (electric, at the most); energy of two over the l5 limit"] = rows
    r = rows["large, charges"]
    return 0.2 < r["hit"] < 1 and rows["small"]["hit"] > 0.01, "shortest write: %.1e met, %.2f hit; small %.3f" % (
        r["meets"], r["hit"], rows["small"]["hit"])


def s9():
    """our end: the README's weight W takes a throat of sqrt(1+W) mouths; at the start that is no hair"""
    rows = {W: (math.sqrt(1 + W), 1 - 1 / (1 + W)) for W in (0.8, 1.05, 1.5)}
    OUT["throat needed for W; how far open at the start"] = rows
    lo = rows[0.8][1] if MUT != "s9" else 1e-17
    return close(rows[0.8][0], 1.34, .01) and close(rows[1.5][0], 1.58, .01) and lo > 0.4, \
        "%.2f to %.2f mouths: open by %.2f to %.2f" % (rows[0.8][0], rows[1.5][0], rows[0.8][1], rows[1.5][1])


# ---- a cold mouth that gets lighter --------------------------------------------------------------------------------
def s10():
    """cold and square-flat: opens as it gets lighter.  Cold bounce (flat to third order, trapped inside): it doesn't"""
    e = 1e-6
    y = np.linspace(-0.4, 2, 2400001)
    square = (y / (1 + y))**2 + e / (1 + y)
    cube = y**3 / ((1 + y) * (1 + y**2)) + e / (1 + y)
    i = np.nonzero(np.diff(np.sign(cube)))[0]
    root = y[i[0]] if len(i) else float("nan")
    slope = (cube[i[0] + 1] - cube[i[0]]) / (y[1] - y[0]) if len(i) else 0
    if MUT == "s10":
        slope = 0.0
    ok = square.min() > 0 and len(i) == 1 and close(root, -e**(1 / 3), .02) and close(slope, 3 * e**(2 / 3), .05)
    # that pull, summed over the release: clocks till one quantum has been crowded by the rest of 64 folds
    rows = {}
    for k, (T, _) in WRITE.items():
        g = lambda t: 1.8 * t**(5 / 3) / T**(2 / 3) + 1.5 * math.log(t) - math.log(NQ)
        rows[k] = brentq(g, 1, T)
    OUT["cold bounce that gets lighter: shut by one quantum after (estimate)"] = rows
    return ok, "square: least %.0e, open; bounce: face at %.4f with pull %.1e" % (square.min(), root, slope)


# ---- the hill -----------------------------------------------------------------------------------------------------
def back(w):
    """share of light's first wave turned back by 1 - 1/r^2: Riccati-free, plain wave run from the face outward"""
    f = lambda r: 1 - 1 / r**2
    r0 = 1 + 1e-6
    rs = lambda r: r + 0.5 * math.log((r - 1) / (r + 1))
    def rhs(r, y):                                                           # in r, y = psi, dpsi/dr*
        return [y[1] / f(r), (2 / r**2 - w * w / f(r)) * y[0]]
    R = 400 / w
    a = np.exp(-1j * w * rs(r0))
    s = solve_ivp(rhs, (r0, R), [a, -1j * w * a], method="DOP853", rtol=1e-9, atol=1e-11)
    psi, dpsi = s.y[:, -1]
    x = w * rs(R)
    c = 1 + 1j / x - 0 / x                                                   # the l = 1 wave far off, out and in
    out = c * np.exp(1j * x)
    dout = 1j * w * out - 1j * w / x**2 * np.exp(1j * x)
    M = np.array([[out, np.conj(out)], [dout, np.conj(dout)]])
    A, B = np.linalg.solve(M, [psi, dpsi])
    return abs(A / B)**2


_T = None


def table():
    global _T
    if _T is None:
        w = np.concatenate((np.linspace(0.15, 1.5, 19), [2.0]))
        _T = (np.concatenate(([0], w, [9])), np.concatenate(([1], [back(q) for q in w], [0])))
    return _T


def s11():
    """light's first wave at a mouth that weighs E and pays E: 3 in 100 at one size, a third or more shrinking"""
    w, R = table()
    x = np.linspace(0, 1, 20001)
    size = np.sqrt(1 - x) if MUT != "s11" else 1 + 0 * x
    avg = lambda w0, m0=1.0: float(np.trapezoid(np.interp(w0 * np.sqrt(np.maximum(m0 - 1 + size**2, 0)), w, R), x))
    one, step = float(np.interp(1.0, w, R)), float(np.interp(1.035 * 2 / 3, w, R))
    res = dict(one=one, one_mean=float(np.interp(1.035, w, R)), same_light=avg(1.0), at_mean=avg(1.035), in_step=step,
               two_E=avg(1.035, 2.0))
    OUT["hill"] = res
    return 0.025 < one < 0.035 and 0.38 < res["same_light"] < 0.45 and 0.30 < step < 0.35 and res["two_E"] < 0.01, \
        "one size %.3f; same light %.3f; in step %.3f; theirs weighing 2 E %.4f" % (one, res["same_light"], step,
                                                                                    res["two_E"])


# ---- the coin; the books ------------------------------------------------------------------------------------------
def s12():
    """one throat of size 1, x of the README through: ours f = -x (shut), theirs f = +x (open); areas added go up"""
    ok = True
    for x in (1e-6, 0.3, 1.0):
        ours, theirs = 1 - (1 + x), 1 - (1 - x)
        ok &= ours < 0 < theirs
        both = (1 + x)**1.5 + ((1 - x)**1.5 if MUT != "s12" else -1.0)
        ok &= both > 2
    OUT["areas of both mouths together, before and after a whole README"] = (2.0, 2**1.5)
    rows = list(csv.DictReader(open(D68 + "WHITE-LEDGER-756.tsv", encoding="utf-8"), delimiter="\t"))
    n = [sum(r["white_status"] == s for r in rows) for s in ("answered", "asked, not settled", "never asked")]
    return ok and n == [30, 15, 22] and len(rows) == 67, "2 -> 2.83; ledger %s of %d" % (n, len(rows))


CHECKS = (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12)


def main(argv):
    global MUT
    if "--mutants" in argv:
        left = 0
        for c in CHECKS:
            MUT = c.__name__
            try:
                ok = c()[0]
            except Exception:
                ok = False
            left += ok
            print(c.__name__, "SURVIVES" if ok else "caught")
        return int(left > 0)
    bad = 0
    for c in CHECKS:
        ok, what = c()
        bad += not ok
        print("%-4s %-4s %s [%s]" % (c.__name__, "ok" if ok else "FAIL", c.__doc__, what))
    print("%d of %d pass" % (len(CHECKS) - bad, len(CHECKS)))
    if "--selftest" not in argv:
        for k, v in OUT.items():
            print("\n" + k)
            for a, b in (v.items() if isinstance(v, dict) else [("", v)]):
                print("   ", a, b)
    return int(bad > 0)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
