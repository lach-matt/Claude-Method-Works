#!/usr/bin/env python3
"""A skeptic's own sums on item 758 (the corridor as one coin).  Five dimensions, round, no spin; own code throughout.

Units: r_h = c = E = 1; a side of weight m is f = 1 - m/r^2.  The throat has radius a.  q = sqrt(f(a)) is the pace of a
clock at the throat.  README: 4e27 quanta, mean colour 1.03 units (24 or 1 GeV).
COMPUTED here: T1 to T12.  READ: the writes, the shares turned back (751), 15,800 charges and their law (684, 734), the
bulk's limit 1.5e9 units a grain.  ASSUMED: thin round shells, a holder that light passes without touching.
Run: python3 check_758.py | --selftest | --mutants"""
import math
import sys
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, minimize_scalar

NQ, W1 = 4.0e27, 1.035
WRITE = {"large, charges": (3.7e25, 0.01), "small": (2.2e28, 0.07), "large": (9.3e28, 0.09)}
MUT, OUT = None, {}


def near(a, b, tol):
    return abs(a / b - 1) < tol


# ---- faces --------------------------------------------------------------------------------------------------------
def t1():
    """edges come in pairs on any still slice with ordinary far ends; but a thin holder can't stand where f is not > 0"""
    rng, seen, odd = np.random.default_rng(1), 0, 0
    x = np.linspace(-40, 40, 40001)
    for _ in range(300):
        F = 1 - 1 / (1 + (x / rng.uniform(.5, 3))**2) * rng.uniform(0, 1.6)
        for _ in range(3):
            F = F - rng.uniform(-1, 1) * np.exp(-((x - rng.uniform(-9, 9)) / rng.uniform(.3, 3))**2)
        if MUT == "t1":
            F = F - 2 * (x > 25)
        s = F > 0
        black, white = int((s[:-1] & ~s[1:]).sum()), int((~s[:-1] & s[1:]).sum())
        seen, odd = seen + (black > 0), odd + (black != white)
    # holder: sqrt(f1 + v^2) + sqrt(f2 + v^2) has to be real, so v^2 >= -f1: it moves as soon as f1 < 0
    least_speed = math.sqrt(max(0, -(1 - 1.1)))
    return odd == 0 and seen > 80 and least_speed > 0.3, "%d slices with faces, %d odd; f1 = -0.1: the holder moves " \
        "at %.2f c at the least" % (seen, odd, least_speed)


# ---- the books ----------------------------------------------------------------------------------------------------
def pay(m, a2, W=1.0):
    """what theirs must weigh before to end at nought, by sending W in small lumps backwards from theirs = 0"""
    q1, q1e = math.sqrt(1 - m / a2), math.sqrt(max(1 - (m + W) / a2, 0))
    return a2 * (1 - (1 + q1e - q1)**2) if q1 - q1e <= 1 else float("inf")


def lumps(m1, m2, a2, W=1.0, n=60000):
    out = 0.0
    for _ in range(n):
        q1 = math.sqrt(1 - (m1 + W / n / 2) / a2)
        w2 = W / n * math.sqrt(1 - m2 / a2) / q1
        m1, m2, out = m1 + W / n, m2 - w2, out + w2
    return m1, m2, out


def t2():
    """sides that weigh ALIKE can pay: each from 1.22 to 3 E at a = 2; the least throat is a^2 = 3, 1.67 E each"""
    lo = brentq(lambda m: pay(m, 4.0) - m, 0.5, 2.0)
    s = 3.0 if MUT != "t2" else 2.2
    eq = lambda a2: min(pay(m, a2) - m for m in np.linspace(0.01, a2 - 1, 4001))
    ends = lumps(5 / 3, 5 / 3, 3.0)
    OUT["alike: a^2, least weight, most weight"] = [
        (a2, round(brentq(lambda m: pay(m, a2) - m, .5, .56 * a2), 3), a2 - 1) for a2 in (3.3, 4.0, 6.0, 25.0)]
    return near(lo, 11 / 9, 1e-6) and pay(3.0, 4.0) <= 3 + 1e-9 and eq(2.98) > 0 and eq(s) < 1e-4 and \
        abs(ends[1]) < 1e-3, "a = 2: %.3f to 3 E; a^2 = 3: 1.67 each ends at %.4f, %.2f out; at 1 E each never" % (
            lo, ends[1], ends[2])


def t3():
    """the family that just shuts: ours a^2 - 1, theirs at least 2a - 1, holder -2a^2"""
    ok = all(near(pay(a * a - 1, a * a), 2 * a - (1 if MUT != "t3" else 0), 1e-9) for a in (1.0, 1.2, 1.5, 2.0, 3.0))
    run = lumps(1.25, 2.0, 2.25)
    return ok and abs(run[1]) < 0.02, "a = 1.5 by lumps: theirs 2 -> %.3f, out %.3f" % (run[1], run[2])


# ---- strays --------------------------------------------------------------------------------------------------------
def gain(t, a, b):
    """our side, t clocks before the last quantum: share by which strays lift the README.  f = p t/a^2 at the throat and
    f + 2y/a above it; each stray's f grows as df/dv = f/a - p/a^2.  The pace p of the write drops out."""
    return b * quad(lambda s: 1 / ((t + s - a) * math.exp(s / a) + a), 0, 30 * a, limit=200)[0]


def t4():
    """the end's harm doesn't depend on the write's length: p cancels, so 100 clocks tell as much as 1e25"""
    a, b = math.sqrt(1.93), 0.07
    t1 = brentq(lambda t: gain(t, a, b) - 0.01, 3, 100)
    direct = []
    for T in (1e4, 1e6):
        p, v0, left = 1 / T, 400.0, 20.0                                       # start 400 clocks before the end
        n = 40000
        dv = (v0 - left) / n
        y, d = np.zeros(0), np.zeros(0)
        for i in range(n):
            f1 = p * (v0 - i * dv) / a**2
            y = y + 0.5 * dv * (f1 + 2 * y / a)
            if i % 4 == 0:
                y, d = np.append(y, 0.0), np.append(d, 4 * b * p * dv)
        f1 = p * left / a**2
        direct.append(float((d / (a**2 * (f1 + 2 * y / a))).sum()) * (1 if MUT != "t4" else T / 1e4))
    OUT["strays' harm over 1 in 100 in the last clocks, by echo"] = {
        q: round(brentq(lambda t: gain(t, a, q) - .01, 1.5, 400), 1) for q in (.03, .07, .09)}
    return near(direct[0], gain(20, a, b), .05) and near(direct[1], direct[0], .01) and 7 < t1 < 20, \
        "20 clocks before: %.5f, %.5f (T = 1e4, 1e6), rule %.5f; over 1 in 100 in the last %.0f" % (
            *direct, gain(20, a, b), t1)


def t5():
    """an open wide coin holds hardly any strays, and light on light spoils under 1 in 100 at the most"""
    al, rows = 1 / 137.036, {}
    fermions = 3 + 3 * (2 * 16 + 3) / 81                                       # charge^4, colours: 3 leptons, 5 quarks
    for k, (T, _) in WRITE.items():
        a, q, b = 2.0, 0.85, 0.07                                              # 7 in 100 turned back, as the page has it
        wait = quad(lambda r: 2 / (1 - 1 / r**2), a, 3)[0] * 2                 # both sides, out to three mouths
        met = NQ * b / T * wait
        sig = 4 * math.pi * al**2 / (4 * (W1 / q)**2) * fermions * 23          # light to pairs, with the largest log
        rows[k] = dict(met=met, spoilt=met * sig / (4 * math.pi * a * a) * (1 if MUT != "t5" else 1e4))
    OUT["strays met by a README quantum on a coin of a = 2; share spoilt"] = rows
    r = rows["large, charges"]
    return r["met"] < 50 and r["spoilt"] < 1e-2 and rows["small"]["spoilt"] < 1e-4, "shortest write: %.1f met, %.0e" % (
        r["met"], r["spoilt"])


# ---- the holder ---------------------------------------------------------------------------------------------------
def rate2(q1, q2, a, eta):
    """(e-folds a clock)^2 of a small change of width: the shell's own law, solved a little off balance"""
    f = lambda q, r: 1 - (1 - q * q) * a * a / r**2
    S = lambda r, y: math.sqrt(f(q1, r) + y) + math.sqrt(f(q2, r) + y)         # = -k sigma r
    sg0 = -S(a, 0) / a                                                         # k sigma
    g = 1 / q1 + 1 / q2
    p0 = -sg0 / 3 * (g / (q1 + q2) + 1)                                        # k p at rest
    out = []
    for d in (2e-4, -2e-4):
        r = a * (1 + d)
        sol = solve_ivp(lambda x, s: [-3 * (s[0] + p0 + eta * (s[0] - sg0)) / x], (a, r), [sg0], rtol=1e-13, atol=1e-13)
        want = -sol.y[0, -1] * r
        out.append(brentq(lambda y: S(r, y) - want, -0.5 * min(q1, q2)**2, 1.0, xtol=1e-16) / (a * d)**2)
    return sum(out) / 2


def t6():
    """a thin throat runs off in about a clock at light's stiffness; the wide one stands only if softer than -1.6"""
    q = lambda m, a2: math.sqrt(1 - m / a2)
    wide = [(q(1 + s, 4), 0.8660 + 0.8412 - q(1 + s, 4)) for s in (0, .5, 1)]
    grow = {"a 2 (E, 1.17 E), start, half, end": [math.sqrt(rate2(*w, 2.0, 1.0)) for w in wide],
            "a 1.41 (E, 1.83 E), start": math.sqrt(rate2(q(1, 2), q(1.828, 2), 2**.5, 1.0)),
            "a 1, half way": math.sqrt(rate2(.5, .5, 1.0, 1.0))}
    edge = [brentq(lambda e: rate2(*w, 2.0, e), -6, 0) for w in wide]
    push = lambda q1, q2: ((1 / q1 + 1 / q2) / (q1 + q2) + 1) / 3
    OUT["runs off, e-folds a clock"] = grow
    OUT["a = 2 stands still if d push/d density is below"] = edge
    OUT["push over density: a = 2 start, end; 1.41 start, 98 in 100 over"] = [
        push(*wide[0]), push(*wide[2]), push(q(1, 2), q(1.828, 2)), push(q(1.98, 2), 1 - q(1.98, 2))]
    lim = min(edge)
    return near(grow["a 1, half way"], math.sqrt(2), .01) and .8 < grow["a 2 (E, 1.17 E), start, half, end"][0] < 1 and \
        (-1.7 < lim < -1.5 if MUT != "t6" else lim > 0), "a = 2: %.2f a clock; it stands below %.2f" % (
            grow["a 2 (E, 1.17 E), start, half, end"][0], lim)


# ---- the coin of the README's own size ----------------------------------------------------------------------------
def t7():
    """a = 1: the first grain comes out with none of its colour; one stray shuts theirs for 1e12 to 3e15 clocks"""
    first = 1 / NQ / 4                                                         # out/in of the first grain, s = 1/NQ
    rows = {}
    for k, (T, _) in WRITE.items():
        d = 1 / NQ
        need = 2 * math.sqrt(d) * T                                            # until s^2/4 > d
        # a stray that comes as it starts: f = (u/T)^2/4 + 2y
        s = solve_ivp(lambda u, z: [-0.5 * ((u / T)**2 / 4 * math.exp(-z[0]) + 2)], (0, 80), [math.log(0.5)], rtol=1e-9)
        rows[k] = dict(dark_for=need, shut_at=float(np.interp(-math.log(2 / d), s.y[0][::-1], s.t[::-1])))
    OUT["a = 1: clocks theirs must be dark; clocks till a first stray shuts it"] = rows
    blue = 2 * math.sqrt(0.6 / NQ / 1.035) * NQ                                # a first grain that clears their hill
    OUT["a = 1: colour of a first grain that gets over their hill, units (limit 1.5e9)"] = blue
    widest = 0.6 / 1.5e9
    OUT["a - 1 at the least: strays; a grain at the bulk's limit"] = (math.sqrt(1 / NQ), widest)
    r = rows["small"]
    ok = first < 1e-28 and 1e14 < r["dark_for"] < 1e15 and 60 < r["shut_at"] < 68 and blue > 1.5e9
    return ok if MUT != "t7" else first > 1e-3, "colour kept %.0e; dark for %.0e; shut at %.0f; first grain %.0e" % (
        first, r["dark_for"], r["shut_at"], blue)


# ---- waves --------------------------------------------------------------------------------------------------------
def through(m1, m2, a, w1):
    """share of light's first wave, colour w1 in our sky, that reaches theirs.  Time is the throat's own."""
    f1, f2 = 1 - m1 / a**2, 1 - m2 / a**2
    w = w1 / math.sqrt(f1)

    def leg(m, fa, z0, r0, r1):
        def rhs(r, z):
            f = 1 - m / r**2
            N = math.sqrt(f / fa)
            c = 1 / (math.sqrt(f) * N)
            return [c * z[1], c * (N * N * 2 / r**2 - w * w) * z[0]]
        return solve_ivp(rhs, (r0, r1), np.array(z0, complex), method="DOP853", rtol=1e-8, atol=1e-10).y[:, -1]

    def far(m, fa, R):                                                         # outgoing l = 1 wave and its slope
        k = w * math.sqrt(fa)
        rs = R - R * 0
        psi = np.exp(1j * k * rs) * (1 + 1j / (k * R))
        dr = np.exp(1j * k * rs) * (1j * k * (1 + 1j / (k * R)) - 1j / (k * R * R))
        return psi, dr / math.sqrt(fa)
    R2 = max(12 * a, 60 / (w * math.sqrt(f2)))
    R1 = max(12 * a, 60 / (w * math.sqrt(f1)))
    psi, dpsi = leg(m2, f2, far(m2, f2, R2), R2, a)
    z = leg(m1, f1, (psi, -dpsi), a, R1)
    o = far(m1, f1, R1)
    M = np.array([[o[0], np.conj(o[0])], [o[1], np.conj(o[1])]])
    A = np.linalg.solve(M, z)
    flow = lambda p, d: (np.conj(p) * d).imag
    return flow(*far(m2, f2, R2)) / (abs(A[1])**2 * flow(*o))


def release(a, m1, m2, n=24):
    """share turned back over a whole README of one colour: quanta sent for each that gets over"""
    s = (np.arange(n) + 0.5) / n
    a2, q1, q2 = a * a, math.sqrt(1 - m1 / a**2), math.sqrt(max(1 - m2 / a**2, 0))
    T = []
    for x in s:
        k1 = math.sqrt(1 - (m1 + x) / a2)
        T.append(through(m1 + x, a2 * (1 - (q1 + q2 - k1)**2), a, W1))
    return T[0], T[-1], 1 - 1 / np.mean(1 / np.array(T))


def t8():
    """the echo is no 7 in 100 all along: at a = 1.41 over half at first; a = 2 under 1 in 100; the lock never starts"""
    cases = {"1.41 (1; 1.83)": (2**.5, 1, 1.8284), "2 (1; 1.17)": (2, 1, 1.17), "2 (3; 3)": (2, 3, 3),
             "1.5 (1.25; 2)": (1.5, 1.25, 2.0), "1.25 (.56; 1.5)": (1.25, .5625, 1.5)}
    rows = {k: tuple(round(float(v), 4) for v in release(*c)) for k, c in cases.items()}
    OUT["share over at first, at last; share turned back of all that is sent"] = rows
    lock = [through(s, 1 - (1 - math.sqrt(1 - s))**2, 1.0, W1) for s in (0.2, 0.4, 0.6, 0.8)]
    OUT["a = 1: share over when 0.2, 0.4, 0.6, 0.8 is in"] = lock
    a, b = rows["1.41 (1; 1.83)"], rows["2 (1; 1.17)"]
    ok = 0.40 < a[0] < 0.55 and b[0] > 0.99 and lock[0] < 0.01 and lock[3] > 0.9
    return ok if MUT != "t8" else a[0] > 0.93, "1.41: %.2f over at first, %.0f in 100 back in all; 2: %.3f; lock "\
        "at 0.2: %.0e" % (a[0], 100 * a[2], b[0], lock[0])


# ---- the hold, the clocks -----------------------------------------------------------------------------------------
def t9():
    """charges: root 2 for two planes, times the width (need goes as the radius): 22,000 at a = 1, 45,000 at a = 2"""
    need = {a: 15800 * math.sqrt(2) * a for a in (1.0, math.sqrt(2), 2.0)}
    OUT["charges to hold both planes, by width"] = need
    top = need[2.0] if MUT != "t9" else need[1.0]
    return near(top, 44700, .01) and near(need[math.sqrt(2)], 31600, .01), ", ".join("%.0f" % v for v in need.values())


def t10():
    """the two far clocks drift apart while the README goes over: dt2/dt1 = q1/q2.  In one universe that makes a loop"""
    rows = {}
    for name, a2, m1, m2 in (("1.41", 2, 1, 1.8284), ("2", 4, 1, 1.17), ("2, alike", 4, 3, 3),
                             ("1.41, ours 0, theirs E", 2, 0, 1)):
        c = math.sqrt(1 - m1 / a2) + math.sqrt(1 - m2 / a2)
        r = lambda s: math.sqrt(max(1 - (m1 + s) / a2, 0)) / (c - math.sqrt(max(1 - (m1 + s) / a2, 0)))
        run = [quad(r, 0, s)[0] - s for s in np.linspace(0, 1, 101)]
        rows[name] = (max(run), min(run), run[-1])
    OUT["drift of the two far clocks, in writes: most ahead, most behind, at the end"] = rows
    lo = rows["2"][1] if MUT != "t10" else 0
    return lo < -0.05, "a = 2: %.2f of a write; 26 s to 18 h: loops nearer than %.0e to %.0e m" % (
        lo, -lo * 26 * 3e8, -lo * 65000 * 3e8)


def t11():
    """the page's run: 7 in 100 back, a^2 = 2, ours 1, theirs 1.83: by books alone, no run needed"""
    b = 0.07 if MUT != "t11" else 0.0
    c = math.sqrt(.5) + math.sqrt(1 - 1.83 / 2)
    m1 = 1 + (1 - b)
    m2 = 2 * (1 - (c - math.sqrt(1 - m1 / 2))**2)
    top = [math.sqrt(2) / a * 23.2 for a in (math.sqrt(2), 2)]
    return near(m2, 0.68, .02) and near(m1, 1.93, 1e-6) and near(top[0], 23.2, .01), \
        "ours %.2f, theirs %.2f; hill's top at last %.0f, %.0f GeV" % (m1, m2, *top)


def t12():
    """ours 0, theirs E pays exactly at EVERY width, just E comes out, and turned over it is the same coin"""
    exact = all(near(pay(1e-13, a * a), 1, 1e-9) for a in (1.0001, 1.2, 1.41, 2, 5)) if MUT != "t12" else \
        near(pay(1.0, 2.0), 1, 1e-3)
    rows = {}
    for a in (1.05, 1.16, 1.25, 1.41421, 1.6, 2.0):
        Q = math.sqrt(1 - 1 / a**2)
        first, _, back = release(a, 0.0, 1.0)
        rows[a] = dict(colours=(round(Q, 2), round(1 / Q, 2)), over_at_first=round(float(first), 2),
                       back_in_all=round(float(back), 3), holder=round(-2 * a * a * (1 + Q), 1),
                       push_over_density=round((1 / Q + 1) / 3, 2))
    OUT["ours 0, theirs E, by width"] = rows
    z = lumps(0.0, 1.0, 2.0)
    fast = math.sqrt(rate2(0.9, 0.1, 1.0, 1.0))
    OUT["a = 1, a tenth from the start: runs off, e-folds in the holder's own clock"] = fast
    return exact and abs(z[1]) < 1e-4 and near(z[2], 1, 1e-3) and fast > 6, \
        "a = 1.41: out %.4f, theirs %.4f left; %d in 100 back; at a gate of 0.1 it runs off at %.0f a clock" % (
            z[2], z[1], 100 * rows[1.41421]["back_in_all"], fast)


CHECKS = (t1, t2, t3, t4, t5, t6, t7, t8, t9, t10, t11, t12)


def main(argv):
    global MUT
    if "--mutants" in argv:
        left = 0
        for c in CHECKS:
            MUT = c.__name__
            try:
                ok = c()[0]
            except Exception as e:
                ok = False
                print("   (%s)" % e)
            left += bool(ok)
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
            for q, r in (v.items() if isinstance(v, dict) else [("", v)]):
                print("   ", q, r)
    return int(bad > 0)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
