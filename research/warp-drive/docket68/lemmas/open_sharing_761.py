#!/usr/bin/env python3
"""Item 761, lot "sharing": which way things face on the coin's far side, light fields, bits, whole steps, clocks.

COMPUTED here: S1 to S11.
READ: the coin's books and gates (COIN-SUMS-758, CHECK-758), 15,800 charges and their rule (684, 734, 758), r_h and the
  two l (HOLD-736), the six leaks and the light field's reach (LIGHTLAW-665, INSIDE-702), the wall's least push
  (LAW-729); arXiv:2409.01406 p. 12 eq. 4.18 and p. 20 (bits two regions of empty space share); 1011.5120 p. 23.
ASSUMED: a thin round throat; the heavy field is continuous along the corridor; its law reads the same in a mirror only
  if the field's sign turns (659's hold on matter asks that); the light field has a reach of one (reduced) Planck unit
  for each cycle, and fills the bulk (LIGHT-664, 3; INSIDE-702, 7); ours and theirs are alike but for what is named.
CLOSED and not touched: how a share is found, sorted or read; protocols on two shared sides; reading at position n.

python3.11 open_sharing_761.py [--selftest | --mutants]
"""
import itertools
import math
import os
import subprocess
import sys

import numpy as np
from scipy import integrate, special

MUT = os.environ.get("SHARING_MUT", "")
OUT = {}
HB, C, G = 1.054571817e-34, 2.99792458e8, 6.67430e-11
ELL = {"small": 0.667e-9, "large": 10.607e-6}
RH = {"small": 8.5e-18, "large": 2.1e-16}
N = 2.5e28


def energy(k):
    """E of an empty five-dimensional mouth of radius r_h, with G5 = G l"""
    return 3 * math.pi * RH[k] ** 2 * C ** 4 / (8 * G * ELL[k])


def s1():
    """the heavy field at rest on a coin: one plane, the same facing at every place, throat and far side alike"""
    a, t, nr, ny = 1.0, 0.15, 81, 61
    rho = np.linspace(-2, 2, nr)
    y = np.linspace(0, math.pi / 2, ny)                  # angle off our plane, 0 to the pole of one half
    hr, hy = rho[1] - rho[0], y[1] - y[0]
    r = np.sqrt(a * a + rho ** 2)                        # a smooth stand-in for the throat
    far = -1.0 if MUT == "s1" else 1.0                   # mutant: theirs is made to face the other way

    def kink(rr):
        return 2 * np.arctan(np.tanh(rr * y / (2 * t)))
    u = np.array([kink(rr) for rr in r])
    u[-1] *= far
    u[rho > 0] *= far
    w = (rho / r)
    # relax: u_rr + 3 r'/r u_r + (u_yy - 2 tan y u_y)/r^2 = -sin 2u/(2 t^2)
    for _ in range(4000):
        lap = np.zeros_like(u)
        lap[1:-1, 1:-1] = ((u[2:, 1:-1] - 2 * u[1:-1, 1:-1] + u[:-2, 1:-1]) / hr ** 2
                           + (3 * w / r)[1:-1, None] * (u[2:, 1:-1] - u[:-2, 1:-1]) / (2 * hr)
                           + ((u[1:-1, 2:] - 2 * u[1:-1, 1:-1] + u[1:-1, :-2]) / hy ** 2
                              - 2 * np.tan(y[1:-1]) * (u[1:-1, 2:] - u[1:-1, :-2]) / (2 * hy)) / r[1:-1, None] ** 2)
        d = lap + np.sin(2 * u) / (2 * t * t)
        u[1:-1, 1:-1] += 0.2 * min(hr, hy * a) ** 2 * d[1:-1, 1:-1]
        u[1:-1, -1] = u[1:-1, -2]
    slope = u[:, 1] / hy / r                             # across our plane, in lengths
    count = 2 * u[:, -1] / math.pi                       # turns between the two halves, in half turns
    OUT["slope across the plane x t: ours, throat, theirs"] = [round(float(slope[i] * t), 3) for i in (2, nr // 2, -3)]
    OUT["turns counted on each sphere: least, most"] = [round(float(count.min()), 3), round(float(count.max()), 3)]
    return bool(slope.min() > 0 and count.min() > 0.98 and abs(slope[2] - slope[-3]) < 1e-6 * slope[2])


def s2():
    """joining two places of our own plane: every join the heavy field allows brings a README out with its own hand"""
    ok, seen = True, 0
    for s in itertools.product((1, -1), repeat=4):       # g on the three directions of our plane, and on the depth
        det3, sz = s[0] * s[1] * s[2], s[3]
        full = -det3 * sz                                # going through turns "in" into "out": one more sign
        eta = full if MUT != "s2" else 1                 # the field's own sign in a mirror (mutant: it has none)
        if eta * sz != 1:                                # the plane carried through must lie as the plane that is there
            continue
        seen += 1
        hand = -det3                                     # +1: the README's three directions keep their hand
        ok = ok and hand == 1
    OUT["joins allowed of 16; all keep the hand; of them that turn the depth"] = [seen, ok, seen // 2]
    wall = {k: f"{p * 2 * math.pi ** 2 * (math.sqrt(2) * RH[k]) ** 3 / energy(k):.0e}"
            for k, p in (("small", 6.5e61), ("large", 2.6e53))}    # READ, LAW-729: the plane's push, J/m^3
    OUT["a wall across the whole throat (a = 1.41), which a turned plane would need, in E"] = wall
    return ok and seen == 8


def s3():
    """what has an arrow along the corridor reads opposite; what has none reads alike; all amounts are the same"""
    # lines through (T): ours reads +1, theirs -1.  Charges at rest in the throat (R): both read outward.
    arrange = {"T": (1.0, -1.0), "R": (1.0, 1.0)}
    square = (lambda v: v * v) if MUT != "s3" else (lambda v: v * abs(v))
    f = {k: [1 - 0.7 + square(x) for x in v] for k, v in arrange.items()}     # the gates: 1 - M/a^2 + F^2/a^4
    rest = {k: sum(v) for k, v in arrange.items()}                            # Gauss: what has to rest in the throat
    OUT["charges resting in the throat, per line on ours: lines through; at rest"] = [rest["T"], rest["R"]]
    return np.allclose(f["T"], f["R"]) and f["T"][0] == f["T"][1] and rest == {"T": 0.0, "R": 2.0}


def s4():
    """lanes: in strong lines a massless charge of one hand runs one way.  Through if plane and lines both carry on"""
    sig = np.array([[1, 0], [0, -1]], float)
    through = []
    for facing, lines in itertools.product((1, -1), repeat=2):    # +1: carried straight on
        v = []
        for side in (0, 1):
            chi = 1 if side == 0 else facing                      # the hand that the plane holds
            b = 1 if side == 0 else lines                         # lines' arrow along the corridor
            spin = np.array([1.0, 0]) if b > 0 else np.array([0, 1.0])
            v.append(chi * (1 if MUT == "s4" else spin @ sig @ spin))
        if v[0] == v[1]:
            through.append((facing, lines))
    OUT["(plane, lines) with lanes that run through; 1 = straight on"] = through
    return through == [(1, 1), (-1, -1)]


def s5():
    """charges or lines that keep both sides on their planes: READ rule, need^2 goes as the planes held and as a^2"""
    n1 = 15800.0
    need = {}
    for a in (1.0, math.sqrt(2), 2.0):
        both = 2 * (n1 * a) ** 2                                  # two planes' push; each side's lines give F_i^2
        one = math.sqrt(both)                                     # all lines come out here
        half = 2 * math.sqrt(both / 2)                            # charges at rest, half of the lines to each side
        thread = math.sqrt(both / 2)                              # the same lines on both sides
        if MUT == "s5":
            thread = one
        need[round(a, 2)] = [round(one), round(half), round(thread)]
    OUT["charges by width: all lines ours; half and half; lines through"] = need
    return all(abs(v[0] / v[2] - math.sqrt(2)) < 1e-3 and abs(v[1] / v[2] - 2) < 1e-3 for v in need.values())


def s6():
    """unlike light fields at the two ends: what its slope through the throat weighs, in the bulk or on our plane"""
    ok, rows = True, {}
    for name, dim in (("the bulk (the record's case)", 5), ("our plane alone", 4)):
        for k in ELL:
            rh, e = RH[k], energy(k)
            F2 = C ** 4 / (8 * math.pi * G)                       # one reduced Planck unit for each cycle, J/m
            if dim == 5:                                          # its resting wave falls off as gravity's: l of depth
                F2 /= ELL[k]
            area, n = (2 * math.pi ** 2, 3) if dim == 5 else (4 * math.pi, 2)
            got = {}
            for a in (1.05, math.sqrt(2), 2.0):
                def side(m):                                      # integral of dr / (r^n f), f = 1 - m/r^2, from a
                    return integrate.quad(lambda x: x ** (n - 2) / (1 - m * x * x), 0, 1 / a)[0]
                worst = []
                for m1, m2 in ((0, 1), (0.5, 0.5), (1, 0)):       # r^n f v' = q_i, q_i as the gate at the throat
                    g1, g2 = math.sqrt(1 - m1 / a ** 2), math.sqrt(1 - m2 / a ** 2)
                    s = 1 / (g1 * side(m1) + g2 * side(m2))
                    w = area * F2 * rh ** (n - 1) * ((s * g1) ** 2 * side(m1) + (s * g2) ** 2 * side(m2)) / 2
                    worst.append((-w if MUT == "s6" else w) / e)
                got[round(a, 2)] = max(worst)
            w = got[1.41]
            flat = 2 / 3 if dim == 5 else math.pi * F2 * math.sqrt(2) * rh / e       # by hand, for f = 1: a^2/3
            ok = ok and 0.5 < w / flat < 2 and all(v > 0 for v in got.values())
            rows[name + ", " + k] = {
                "weight / E for 1 rad, by width": {x: f"{v:.2g}" for x, v in got.items()},
                "by hand, 1.41": f"{flat:.2g}",
                "null energy on the rays, E (the need is 8)": f"{2 * w:.2g}",
                "a quarter, a half cycle": [f"{w * q * q:.2g}" for q in (math.pi / 2, math.pi)],
                "leaks turned there, 1 cycle or 3": [f"{w * (2 * math.pi * q) ** 2:.2g}" for q in (1, 3)],
                "step for 1% of E, rad": {x: f"{math.sqrt(0.01 / abs(v)):.2g}" for x, v in got.items()}}
    OUT["light field unlike at the two ends"] = rows
    return ok


def s7():
    """the turned sign at every moment: six leaks, one way free, four shut, one left; even waves break it"""
    A, b = 1.2, 2.46
    th0 = 0.37
    ang = lambda th: th + 2 * np.pi * np.arange(6) / 6
    leak = lambda th, B=0.0: b + A * np.cos(ang(th)) + B * np.cos(2 * ang(th))
    B = 0.0 if MUT != "s7" else 0.01
    pair = max(abs(leak(t, B)[:3] + leak(t, B)[3:] - 2 * b).max() for t in np.linspace(0, 6.3, 200))
    x = leak(th0) - b
    grad = np.array([(p + 1) * x ** p for p in range(4)])         # slopes of the first four sums
    rank = np.linalg.matrix_rank(grad)
    free = np.linalg.svd(grad)[2][rank:]                          # the two ways left
    ring = -A * np.sin(ang(th0))
    ring_in = np.linalg.norm(ring - free.T @ (free @ ring)) / np.linalg.norm(ring)
    turned = np.vstack([np.eye(6)[k] + np.eye(6)[k + 3] for k in range(3)])
    left = 2 - np.linalg.matrix_rank(turned @ free.T, tol=1e-9)   # of the two, how many keep the pairs' sum
    even = abs(leak(0.0, 0.01)[:3] + leak(0.0, 0.01)[3:] - 2 * b).max()
    OUT["leaks: ways left by the four sums; of them that keep the turned sign; break by an even wave of 0.01"] = [
        6 - int(rank), int(left), round(float(even), 4)]
    return pair < 1e-12 and rank == 4 and ring_in < 1e-9 and left == 1 and abs(even - 0.02) < 1e-9


def s8():
    """bits: what quiet empty space shares; how it falls quiet; what the 'area plus bits' rule would ask of a coin"""
    coef = lambda D: math.sqrt(math.pi) * math.gamma(2 * D + 1) / (4 * math.gamma(2 * D + 1.5))      # READ eq. 4.18
    c4, c5 = coef(1.0), coef(1.5)
    far = {d: c4 / d ** 4 / math.log(2) for d in (10, 1e3, 1e6)}
    skin, k4 = 1.9, 0.00553516                                   # m^2 of a body; READ p. 20
    gap = math.sqrt(k4 * skin / (N * math.log(2)))
    # a stirred bulk near our plane: waves of every depth, near the plane weighted by m dm; five directions in all
    late = [abs(integrate.quad(lambda p: p ** 3 * math.exp(-p) * math.cos(p * t), 0, 80, limit=800)[0]
                - 1j * integrate.quad(lambda p: p ** 3 * math.exp(-p) * math.sin(p * t), 0, 80, limit=800)[0])
            for t in (20.0, 40.0)]
    power = math.log(late[0] / late[1]) / math.log(2)
    if MUT == "s8":
        power, gap = 0.0, 1.0
    a3 = 2 ** 1.5
    rule = {R: round(R ** 3 - a3, 1) for R in (1.5, 2, 3, 10)}
    OUT["bits shared by two balls at 10, 1e3, 1e6 radii (one field)"] = {k: f"{v:.1e}" for k, v in far.items()}
    OUT["gap at which a body's skin and a like one share N bits, m (one field)"] = f"{gap:.1e}"
    OUT["a stir near our plane dies as t to the minus"] = round(power, 2)
    OUT["quiet after 1 s, against the stir at l/c"] = {k: f"{(ELL[k] / C) ** 4:.0e}" for k in ELL}
    OUT["bits the area rule asks, in N, for light from R mouths, a = 1.41"] = rule
    return abs(c4 - 4 / 15) < 1e-9 and abs(c5 - 8 / 35) < 1e-9 and 3.9 < power < 4.1 and 1e-16 < gap < 1e-14


def s9():
    """whole steps: one phase for a wall's closed history gives a ladder; two unlike kinds of wall fill the line"""
    K, th = 400, 0.5
    q = np.linspace(-2, 2, 4001)
    comb = np.real(np.exp(2j * np.pi * np.outer(np.arange(-K, K + 1), q - th)).sum(0)) / (2 * K + 1)
    peaks = q[comb > 0.5]
    centre = np.unique(np.round(peaks - th, 1))
    spread = np.abs(peaks - th - np.round(peaks - th)).max()
    second = 1.0 if MUT == "s9" else math.sqrt(2)
    n = np.arange(-60, 61)
    vals = np.unique(np.round((n[:, None] + second * n[None, :]).ravel(), 9))
    vals = vals[(vals >= 0) & (vals < 1)]
    OUT["pushes allowed with one kind of wall and start 1/2"] = [float(c + th) for c in centre]
    OUT["pushes between 0 and 1 with two unlike kinds, up to 60 of each"] = len(vals)
    mirror = [t for t in np.arange(0, 1, 0.05) if min((2 * t) % 1, 1 - (2 * t) % 1) < 1e-9]
    OUT["starts that the mirror allows"] = [round(float(m), 2) for m in mirror]
    return spread < 2e-3 and len(vals) > 50 and len(mirror) == 2


def s10():
    """a step peeling off our plane: energy of plane n-1 with one wall at depth z on each side, against plane n"""
    lo, hi = 1 / 7, 1 / 8                                         # l goes as 1/number: 7 between, 8 beyond; k = 1
    least = 3 * (1 / hi - 1 / lo)                                 # LAW-729 L4, L6
    z = np.linspace(0, 6 * lo, 400)

    def V(eps):                                                   # squares completed: only what is over the least counts
        tau = least * (1 + eps)
        over = 2 * np.exp(-4 * z / lo) * (tau - least)   # the plane's own part, 6/l against 6/l, is nought
        return over if MUT != "s10" else -over
    up, down, flat = V(0.01), V(-0.01), V(0.0)
    OUT["cost to peel, in least pushes, wall 1% over: at the plane, one l away"] = [
        round(float(up[0] / least), 4), f"{np.interp(lo, z, up) / least:.1e}"]
    return up.min() > 0 and down.max() < 0 and abs(flat).max() < 1e-12


def s11():
    """clocks and books on the thin coin: one rising rule between the far clocks; what has to be there beforehand"""
    rows = {}
    for a2 in (1.25 ** 2, 2.0, 4.0):
        g = lambda m: math.sqrt(1 - m / a2)
        rate = lambda s: g(s) / g(1 - s)                          # theirs per ours: equal time at the throat
        if MUT == "s11":
            rate = lambda s: 1 - 2 * s
        total = integrate.quad(rate, 0, 1)[0]
        rows[round(math.sqrt(a2), 2)] = [round(rate(0), 3), round(rate(1), 3), round(total - 1, 4)]
        if min(rate(s) for s in np.linspace(0, 1, 50)) <= 0:
            return False
    OUT["theirs per ours at first, at last; shift over a write"] = rows
    need = {}
    for a2 in (1.5, 2.0, 4.0):                                    # CHECK-758's rule, ours nothing, W = E
        need[a2] = a2 * (1 - (1 + math.sqrt(1 - 1 / a2) - 1) ** 2)
    k = 1000                                                    # the breath: as much light back for each part that goes
    m1, m2, low = 0.0, 1 / k, 1.0
    for _ in range(k):
        m1, m2 = m1 + 1 / k, m2 - 1 / k                           # a part goes over
        low = min(low, m1, m2)
        m1, m2 = m1 - 1 / k, m2 + 1 / k                           # an equal part comes back
    OUT["theirs before, in E: alone at three widths; with the breath in 1000 parts"] = [
        {k_: round(v, 6) for k_, v in need.items()}, 1 / k]
    return all(abs(v - 1) < 1e-12 for v in need.values()) and low > -1e-12 and abs(m2 - 1 / k) < 1e-12


CHECKS = (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11)


def main():
    res = []
    for f in CHECKS:
        try:
            r = bool(f())
        except Exception as x:                                    # a check that can't run has failed
            r = False
            OUT[f.__name__ + " error"] = repr(x)
        res.append(r)
        if "--quiet" not in sys.argv:
            print(("PASS " if r else "FAIL ") + f.__name__ + "  " + f.__doc__.split("\n")[0])
    if "--quiet" not in sys.argv and "--selftest" not in sys.argv:
        for k, v in OUT.items():
            print("   ", k, ":", v)
    if "--mutants" in sys.argv:
        caught = 0
        for i, f in enumerate(CHECKS):
            env = dict(os.environ, SHARING_MUT=f.__name__)
            p = subprocess.run([sys.executable, os.path.abspath(__file__), "--quiet", "--codes"], env=env,
                               capture_output=True, text=True)
            bad = p.stdout.split()
            caught += f.__name__ in bad
            print("mutant", f.__name__, "caught" if f.__name__ in bad else "MISSED", bad)
        print(f"{caught}/{len(CHECKS)} mutants caught")
    if "--codes" in sys.argv:
        print(" ".join(f.__name__ for f, r in zip(CHECKS, res) if not r))
    print(f"{sum(res)}/{len(CHECKS)} checks pass") if "--quiet" not in sys.argv else None
    sys.exit(0 if all(res) else 1)


if __name__ == "__main__":
    main()
