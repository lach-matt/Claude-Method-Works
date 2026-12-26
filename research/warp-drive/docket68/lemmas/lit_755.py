#!/usr/bin/env python3
"""lit_755.py (item 755, literature): checks of the formulas and numbers quoted in LITERATURE-755.md.

COMPUTED here: every number printed by a check.
READ: the formulas under test, with the source in each check's text.
BY US: A2 (scan), B2, B3 (two unlike hills, the band), C1, C2 (the ln N price),
       D1 (magnetic walls in 4 and 7 directions), F1.
ASSUMED: classical gravity where gravity is meant; thin shells; one wave direction; free quanta or free two-level parts.
RECORD figures used: quanta in the README 4e27 and k 2.6e-25 (LITERATURE-752.md); a write 4e25 to 9e28 clocks
(LITERATURE-735.md); colour x = 1 at 23.2 GeV, small mouth (LITERATURE-751.md); plain gravity to 38.6 um (752).

Use:  python3 lit_755.py              run and print
      python3 lit_755.py --selftest   run every check, exit 1 if one fails
      python3 lit_755.py --mutants    switch on each wrong formula in turn; each must be caught by its own check
Needs numpy and scipy.  No file is read or written.
"""
import sys
import time
from math import pi, sqrt, exp, log, log10
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
from scipy.special import iv

MUT = None
HBAR, C, GN = 1.054571817e-34, 2.99792458e8, 6.67430e-11
QE, MPC, YEAR = 1.602176634e-19, 3.0857e22, 3.156e7
NQ = 4e27                                   # quanta in the README (record, 752)
WRITE = (4e25, 9e28)                        # a write, in clocks (record, 735)
CLOCK = HBAR / (23.2e9 * QE)                # small mouth: r/c from x = 1 at 23.2 GeV (record, 751)


def mut(name):
    return MUT == name


# ------------------------------------------------------------------ A: shape alone, and fronts off light's cone
def bd(a, al, lam, m, xi):
    """Boulware-Deser f(a) in the form of 0711.2992 eq. 37 (k = 1); None where the root isn't real."""
    root = 1 + 4 * al * lam / 3 + 16 * al * m / a ** 4
    return None if root < 0 else 1 + a * a / (4 * al) * (1 + xi * sqrt(root))


def a1():
    """Still vacuum shells.  Law of the shell, u = eta sqrt(f): u^2 + uv + v^2 = 3 + 3a^2/4al, and its slope in a is
    nought at fixed weights.  Both are solved here on their own; the outcome is set against print (0711.2992 eqs 38, 39):
    u^2 + v^2 = 3a^2/4al + y + 2 and uv = 1 - y, y = Lam a^2/3.  Open ones (uv < 0) then need Lam > 0."""
    rng = np.random.default_rng(755)
    found = n_open = n_neg = 0
    worst = 0.0
    for _ in range(700):
        al, lam, a = rng.uniform(0.05, 2), rng.uniform(-3, 3), rng.uniform(0.3, 4)
        big = 3 + 3 * a * a / (4 * al)
        w, y = 1 + 4 * al * lam / 3, lam * a * a / 3

        def slope(u, v):
            """Slope of the law times 2 al/a; each side: df/da = (a/2al)(1 + w/s) at fixed weight."""
            d = [1 + w / ((q * q - 1) * 4 * al / a ** 2 - 1) for q in (u, v)]
            return d[0] + d[1] + u * v / 2 * (d[0] / u ** 2 + d[1] / v ** 2) - 3
        for root in (-1, 1):
            def other(u, r=root):
                return (-u + r * sqrt(4 * big - 3 * u * u)) / 2
            us = np.linspace(1e-3, sqrt(4 * big / 3) * 0.9999, 500)
            vals = [slope(u, other(u)) if abs(other(u)) > 1e-6 else np.nan for u in us]
            for k in range(len(us) - 1):
                if not vals[k] * vals[k + 1] < 0:
                    continue
                u = brentq(lambda q: slope(q, other(q)), us[k], us[k + 1])
                v = other(u)
                if abs(slope(u, v)) > 1e-6 or abs(u - v) < 1e-3:   # a pole, or no shell at all
                    continue
                found += 1
                uv = 1 - y if not mut('shell_sign') else 1 + y
                worst = max(worst, abs(u * v - uv) / big, abs(u * u + v * v - big + uv) / big)
                n_open += v < 0
                n_neg += v < 0 and lam <= 0
    ok = worst < 1e-6 and n_open > 50 and n_neg == 0
    return ok, f"{found} still shells, print met to {worst:.0e}; {n_open} open, {n_neg} of them with Lam <= 0"


def a2():
    """Two ordinary sides (minus branch): only for al < 0, and then the shell is always pushed outward
    (0711.2992 remark 5, proposition 13).  Moving shell: U = (da/dt)^2 >= 0."""
    def speed2(a, al, lam, ml, mr):
        fl, fr = bd(a, al, lam, ml, -1), bd(a, al, lam, mr, -1)
        if fl is None or fr is None:
            return None
        def g(u):
            sgn = -1 if not mut('shell_side') else 1
            return fl + fr - 3 - 3 * a * a / (4 * al) - u + sgn * sqrt((fl + u) * (fr + u))
        lo = max(0.0, -fl, -fr)
        us = np.linspace(lo, lo + 400, 1200)
        v = [g(u) for u in us]
        for i in range(len(us) - 1):
            if v[i] == 0 or v[i] * v[i + 1] < 0:
                return brentq(g, us[i], us[i + 1])
        return None
    plus = minus = out = 0
    for al in (-0.4, -0.15, 0.15, 0.4):
        for lam in (-0.6, 0.0):
            for ml, mr in ((0.0, 0.0), (0.3, 0.1), (1.0, 0.5), (0.2, -0.1)):
                for a in (1.6, 2.2, 3.0):
                    u, w = speed2(a, al, lam, ml, mr), speed2(a * 1.001, al, lam, ml, mr)
                    if u is None or w is None:
                        continue
                    if al > 0:
                        plus += 1
                    else:
                        minus += 1
                        out += w > u
    ok = plus == 0 and minus > 20 and out == minus
    return ok, f"al > 0: {plus} found; al < 0: {minus} found, pushed outward in {out}"


def a3():
    """The smooth way through (0706.1830, eqs 15-18, gamma = -1): a2 = 9 a1^2/(20 a0), throat^2 = 1/sigma = 4 alpha."""
    a0, a1_, g = 1.0, 1.7, -1.0
    a2_ = 9 * a1_ ** 2 / (20 * a0) * (1.0 if not mut('tuning') else 1.2)
    s = 10 * a0 / (3 * a1_)
    bad = 0.0
    for r in (0.9, 1.5, 4.0):
        b0 = 2 * r * (3 * a1_ * r - a2_ * 2 * s * r)
        aa = 20 * a0 * r ** 4 - 3 * a1_ * r * (4 * s * r ** 3 + 2 * g * r)
        aa += a2_ * r * 2 * (s * r * r + g) * 2 * s * r
        bad = max(bad, abs(b0) / r ** 2, abs(aa + g * b0) / r ** 4)
    alpha = a2_ / (6 * a1_)
    ratio = (1 / s) / alpha
    return bad < 1e-12 and abs(ratio - 4) < 1e-12, f"field equations off by {bad:.0e}; throat^2 = {ratio:.3f} alpha"


def a4():
    """Lead of a front through the bulk, gr-qc/0103070 eq. 19: to leading order (T/2) l^2 Var(H).  40 Mpc."""
    h0, om = 70e3 / MPC, 0.3
    t = 40 * MPC / C
    slope = 1.5 * om * h0 ** 2

    def lead(ell):
        ts = np.linspace(0, t, 20001)
        x = ell / C * (h0 + slope * ts)
        if mut('no_minus'):
            return t * np.mean(x ** 2) / 2
        return t * (np.mean(x ** 2) - np.mean(x) ** 2) / 2
    big, small = lead(0.535 * MPC), lead(38.6e-6)
    return 5 < big < 100 and small < 1e-50, f"l = 0.535 Mpc: {big:.0f} s; l = 38.6 um: {small:.0e} s"


def a5():
    """Faster fronts out of a hole, hep-th/0604075 eq. 15: trapped only below r = r_g/c^2; c^2 = 5/4 gives 4/5."""
    c2 = 1.25
    x = brentq(lambda s: c2 - 1 / s, 0.1, 2) if not mut('sound') else 1 / sqrt(c2)
    return abs(x - 0.8) < 1e-9, f"their inner face at {x:.3f} of light's"


# ------------------------------------------------------------------ B: resonance
def b1():
    """Two like hills with a gap, 2606.12528 eq. 30: 2 pi r^2 e/(e^2 + sin^2 pi z).  Mean = half a hole's 4 pi r^2."""
    out = []
    for e in (0.2, 0.05, 0.01):
        val = quad(lambda z: e / (e * e + np.sin(pi * z) ** 2), 0, 1, points=[0.0, 0.5, 1.0], limit=400)[0]
        out.append(2 * pi * val * (1.0 if not mut('extra_pi') else pi) / (4 * pi))
    return abs(out[-1] - 0.5) < 1e-3, f"mean over a hole's: {out[0]:.4f}, {out[1]:.4f}, {out[2]:.4f}"


def two_hills(t1, t2, n=4001):
    """Most that gets through two hills in a row, over the phase of the gap."""
    r1, r2 = sqrt(1 - t1), sqrt(1 - t2)
    ph = np.exp(2j * np.linspace(0, pi, n))
    amp = sqrt(t1 * t2) / (1 - r1 * r2 * ph)
    return float(np.max(np.abs(amp) ** 2))


def b2():
    """Unlike hills never pass all: thin limit 4 T1 T2/(T1 + T2)^2 (0910.1088 eq. 19, our letters); exact by the sum."""
    like = two_hills(0.3, 0.3)
    pairs = [(1e-3, 3e-4), (2e-3, 2e-4), (1e-4, 9e-5)]
    f = (lambda a, b: 4 * a * b / (a + b) ** 2) if not mut('unlike') else (lambda a, b: 1.0)
    off = max(abs(two_hills(a, b, 400001) / f(a, b) - 1) for a, b in pairs)
    show = [two_hills(0.6, 0.6), two_hills(0.6, 0.5), two_hills(0.6, 0.3), two_hills(0.95, 0.6)]
    ok = abs(like - 1) < 1e-9 and off < 2e-3
    return ok, "most over: alike {:.4f}; 0.6 with 0.5 {:.4f}; 0.6 with 0.3 {:.3f}; 0.95 with 0.6 {:.3f}".format(*show)


def b3():
    """By us: like hills, share 0.6 each, a gap one radius long.  Lost off the exact colour: F s^2/(1 + F s^2), s the
    sine of the offset in c/r, F = 4R/(1 - R)^2.  Bits a clock: a body's 2.5e28, the example README's 2.7e15 (record).
    Order: a tone of many quanta carries log2(1 + n) bits for each mode, so its band is bits a clock over that."""
    t1 = 0.6
    big = 4 * (1 - t1) / t1 ** 2

    def lost(d):
        x = big * np.sin(d) ** 2 if not mut('band') else big * abs(np.sin(d))
        return x / (1 + x)
    r = 1 - t1
    d = 0.044
    direct = 1 - t1 ** 2 / abs(1 - r * np.exp(2j * d)) ** 2
    per = [NQ / w for w in WRITE]
    need = sqrt(1 / NQ / big)
    ok = abs(direct / lost(d) - 1) < 1e-9 and 90 < per[0] < 110 and 0.03 < per[1] < 0.06 and need < 1e-13
    body, small = 2.5e28 / WRITE[1], 2.7e15 / WRITE[1] / 40
    ok = ok and body > 0.1 and small < need
    return ok, f"off by {d} c/r loses {100 * lost(d):.1f} %; to lose none of 4e27: {need:.0e} c/r; longest write: " \
               f"{small:.0e} (example README), {body:.1f} bits a clock (a body)"


# ------------------------------------------------------------------ C: many at one stroke
def c1():
    """Least error shown: 1.5e-7 for a stroke on one ion (2025), 4e-4 on a gas of 3He (2009.05149); on 4e27 quanta."""
    e1, e2 = 1.5e-7, 4e-4
    left1, left2 = NQ * e1, NQ * e2
    allover = -NQ * np.log1p(-e1) / log(10) if not mut('allover') else e1 * 100
    need = 1 / NQ
    ok = 5e20 < left1 < 7e20 and 2e20 < allover < 3e20 and 2e-28 < need < 3e-28
    return ok, f"left behind {left1:.0e} and {left2:.0e}; all over: 1 in 10^({allover:.1e}); needs {need:.1e} each"


def c2():
    """Landau-Zener failure exp(-pi W^2/(2 rate)), run as a Schroedinger equation; and the price of N at one sweep."""
    def fail(w, rate, t=60.0):
        def rhs(s, y):
            d = rate * s / 2
            return [-1j * (d * y[0] + w / 2 * y[1]), -1j * (w / 2 * y[0] - d * y[1])]
        y = solve_ivp(rhs, (-t, t), [1 + 0j, 0j], rtol=1e-8, atol=1e-10, method='DOP853').y[:, -1]
        return abs(y[0]) ** 2
    got, want = [], []
    for w in (0.6, 1.0, 1.3):
        got.append(fail(w, 1.0))
        want.append(exp(-pi * w * w / (2 if not mut('lz') else 4)))
    price = log(NQ)
    sweep = 2 * price / pi
    ok = all(abs(g - v) < 0.02 for g, v in zip(got, want)) and 60 < price < 67
    return ok, f"run {got[0]:.3f}, {got[1]:.3f}, {got[2]:.3f}; law {want[0]:.3f}, {want[1]:.3f}, {want[2]:.3f}; " \
               f"ln N = {price:.1f}, W^2/rate = {sweep:.0f}"


def c3():
    """1802.07100: 1.5e16 spins, 8e-10 Hz for one, 17 MHz together.  A crowd's rate is N times one's."""
    n, one = 1.5e16, 8e-10
    rate = n * one if not mut('crowd') else n ** 2 * one
    return 0.4 < rate / 17e6 < 1.6, f"N x one = {rate / 1e6:.0f} MHz against 17 MHz seen; growth seen N^1.52, not N^2"


# ------------------------------------------------------------------ D: what sets off a bounce
def reflect(v, f):
    """Bounce of the rates off a wall f, 0710.1818 eq. 2.45, with the metric (sum v^2) - (sum v)^2."""
    d = len(v)
    s = f.sum() / (d - 1) if not mut('metric') else 0.0
    up = f - s
    norm = f @ up
    return v - 2 * (v @ f) / norm * up


def d1():
    """Magnetic wall of light's field (eq. 2.23, p = 1): the sum of the other d - 2 rates.  In 4 and 7 directions."""
    rng = np.random.default_rng(7)
    worst, turned, n = 0.0, 0, 0
    for d in (4, 7):
        f = np.zeros(d)
        f[:d - 2] = 1
        for _ in range(400):
            z = rng.normal(size=d)
            z -= z.mean()
            p = 1 / d + z / np.linalg.norm(z) * sqrt(1 - 1 / d)     # sum p = sum p^2 = 1
            if p @ f >= 0:
                continue
            q = reflect(p, f)
            n += 1
            turned += q.sum() <= 0
            q = q / q.sum()
            worst = max(worst, abs((q ** 2).sum() - 1))
    return worst < 1e-9 and turned == 0 and n > 50, f"{n} bounces off the wall: size still falls in {n - turned}, " \
                                                    f"rates again a Kasner set to {worst:.0e}"


def d2():
    """gr-qc/0610043 eqs 26, 27: rho = H^2(1 - 8aH^2)/2, p = H^2(1 - 40aH^2)/6.  Turn: rho = 0 and rho + 3p < 0."""
    a = 0.3 if not mut('plain_light') else 0.0
    if a == 0:
        return False, "plain light: rho never falls to nought, no turn"
    h2 = 1 / (8 * a)
    rho = h2 * (1 - 8 * a * h2) / 2
    pr = h2 * (1 - 40 * a * h2) / 6
    plain = 1.0 / 2 + 3 / 6
    return abs(rho) < 1e-12 and rho + 3 * pr < 0 < plain, f"at the turn (rho + 3p)/H^2 = {(rho + 3 * pr) / h2:.1f}; " \
                                                          f"plain light {plain:+.1f}, no turn"


def d3():
    """hep-th/0308088: V = k + a^2 - mu/a^2 + q^2/a^4, plane U = V - a^2.  Its small turn lies inside the inner face."""
    n = worst = 0
    for mu in (1.0, 2.0, 5.0):
        for frac in (0.3, 0.6, 0.9):
            for k in (0, 1):
                def v(a, m=mu, q2=0.0):
                    return k + a * a - m / a ** 2 + q2 / a ** 4
                grid = np.linspace(0.02, 4, 60000)
                lo, hi = 0.0, 50.0
                for _ in range(60):                               # q^2 at which the two faces meet
                    mid = (lo + hi) / 2
                    lo, hi = (mid, hi) if np.min(v(grid, mu, mid)) < 0 else (lo, mid)
                q2 = frac * lo
                vals = v(grid, mu, q2)
                inner = grid[np.where(vals < 0)[0][0]]
                turn = grid[np.where(vals - grid ** 2 < 0)[0][0]]
                if mut('turn'):
                    turn = grid[np.where(vals < 0)[0][-1]]
                n += 1
                worst = max(worst, turn / inner)
    return worst < 1.0, f"{n} cases: turn at no more than {worst:.3f} of the inner face"


def d4():
    """2611.14022: a shaken state tunnels faster by I0(x), about e^x/sqrt(2 pi x), averaged over a beat."""
    x = 10.0
    mean = quad(lambda t: exp(x * np.cos(t)), 0, 2 * pi)[0] / (2 * pi)
    law = exp(x) / sqrt(2 * pi * x) if not mut('shake') else exp(x)
    return abs(mean / iv(0, x) - 1) < 1e-9 and abs(mean / law - 1) < 0.03, f"x = 10: {mean:.0f} times; the law {law:.0f}"


# ------------------------------------------------------------------ E: magnetic sound
def e1():
    """2508.04771 eq. 9: energy out goes as OF (OH - OF).  Nought without spin, most at half the hole's turning."""
    def out(of, oh):
        return of * (oh - of) if not mut('spin') else of * of
    grid = np.linspace(0, 1, 2001)
    best = grid[np.argmax([out(g, 1.0) for g in grid])]
    still = max(out(g, 0.0) for g in grid)
    ok = abs(best - 0.5) < 1e-3 and still <= 0
    return ok, f"best at {best:.2f} of the hole's turning; still hole: {still:.0f}"


def e2():
    """1512.02247 eq. 7: slow modes fade at about the pull, kappa r = (r+ - r-)/(2 r+).  The record's k = 2.6e-25."""
    k = 2.6e-25
    gap = 2 * k
    kap = gap / 2 if not mut('fade') else sqrt(gap)
    clocks = 1 / kap
    return 3e24 < clocks < 5e24 and clocks < WRITE[0], f"lasts {clocks:.1e} clocks = {clocks * CLOCK:.2f} s; " \
                                                      f"the shortest write is {WRITE[0] / clocks:.0f} times longer"


# ------------------------------------------------------------------ F: two mouths, two gravities
def f1():
    """Light through a still throat at r0 = 1 between weights m_in, m_out (5D, f = 1 - m/r^2): E_out/E_in =
    sqrt(f_out/f_in).  By us, from Frolov and Novikov 1990 eqs 2.7, 3.33: the same rate of clocks at the throat."""
    def gain(m_in, m_out):
        f_in, f_out = 1 - m_in, 1 - m_out
        return sqrt(f_out / f_in) if not mut('pull') else sqrt(f_in / f_out)
    same, heavy_out, heavy_in = gain(0.5, 0.5), gain(0.5, 0.9), gain(0.9, 0.5)
    ok = abs(same - 1) < 1e-12 and heavy_out < 1 < heavy_in
    return ok, f"alike {same:.2f}; far mouth pulls harder {heavy_out:.2f}; ours pulls harder {heavy_in:.2f}"


def f2():
    """Loops in time after RLc/(GM) (2305.03887 eq. 107) = light time over potential step (1990 eq. 3.32).
    Earth's surface, L = 1 m."""
    r, m, ell = 6.371e6, 5.972e24, 1.0
    new = r * ell * C / (GN * m)
    phi = GN * m / (r * C * C)
    old = (ell / C) / (phi if not mut('gap') else phi ** 2)
    return abs(new / old - 1) < 1e-9 and 4 < new < 6, f"{new:.1f} s by both"


CHECKS = [('A1', a1, 'shell_sign'), ('A2', a2, 'shell_side'), ('A3', a3, 'tuning'), ('A4', a4, 'no_minus'),
          ('A5', a5, 'sound'), ('B1', b1, 'extra_pi'), ('B2', b2, 'unlike'), ('B3', b3, 'band'),
          ('C1', c1, 'allover'), ('C2', c2, 'lz'),
          ('C3', c3, 'crowd'), ('D1', d1, 'metric'), ('D2', d2, 'plain_light'), ('D3', d3, 'turn'),
          ('D4', d4, 'shake'), ('E1', e1, 'spin'), ('E2', e2, 'fade'), ('F1', f1, 'pull'), ('F2', f2, 'gap')]


def run():
    bad = 0
    for tag, fn, _ in CHECKS:
        ok, text = fn()
        bad += not ok
        print(f"{'PASS' if ok else 'FAIL'} {tag}: {text}")
    print(f"{len(CHECKS)} checks, {bad} failed")
    return 1 if bad else 0


def mutants():
    global MUT
    missed = 0
    for tag, fn, name in CHECKS:
        MUT = name
        try:
            ok, _ = fn()
        except Exception as err:                                   # a crash is reported as such, not as a catch
            print(f"CRASH {tag} {name}: {err}")
            ok = True
        MUT = None
        missed += bool(ok)
        print(f"{'MISSED' if ok else 'caught'} {tag} {name}")
    print(f"{len(CHECKS)} wrong formulas, {missed} missed")
    return 1 if missed else 0


if __name__ == '__main__':
    t0 = time.time()
    code = mutants() if '--mutants' in sys.argv else run()
    print(f"{time.time() - t0:.1f} s")
    sys.exit(code)
