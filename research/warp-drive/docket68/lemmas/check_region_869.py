#!/usr/bin/env python3
"""check_region_869.py -- second reader of REGION-869 (can a region of the bulk make z(n)'s neutrinos heavy?).  Own code.
  k1  exact+num one hand held at n leaves ours at nought, whichever way n's plane faces; two hands do not
  k2  computed  how much of n's neutrino our light one holds, by distance: n's face as ours, and turned
  k3  computed  23.6 lengths found again from k2's law; how much the tie, or the bulk's scale, may move the 65
  k4  computed  the edge's sense: the wrong one leaves n's neutrino light
  k5  computed  "one too many" (our hand reaches n's plane): what it really does to n
  k6  computed  our own hand if loose: n's neutrons send their neutrino into its tower, down the depth
  k7  computed  one hand for both, a tie of each plane's own: at a distance, and at none
  k8  exact     the heavy field as holder: turned back, wound on, and with a hand that turns at half its pace
  k9  estimate  hands' unrest over the bulk's bend; the heavy field's own beside it; how it hangs on the tie
  k10 estimate  the edge's weight against n's own dark energy; the same with a tie alone
  k11 estimate  a hand made in a Z decay: it leaves down the depth before it can fall apart
  k12 exact     facing: half a turn of a plane in the depth exchanges the two hands, as seen from here
Method: every field is carried across the depth by its own first-order law; the planes' neutrinos are put in as jumps.
From the record: l, radii 1.515e9 l5, 33 MeV, 0.0503 eV, 1.257 keV, 1 ms with 22.9 MeV, pushes, the heavy field's mass.
python3.11, numpy, scipy, mpmath.  [--selftest | --mutants]   Pairs: smallest, largest l.
"""
import math
import random
import sys

import mpmath as mp
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

mp.mp.dps = 140
HC = mp.mpf("1.973269804e-16")                                  # GeV m
V = mp.mpf("174.1")                                             # GeV
L5 = [mp.cbrt(mp.mpf("2.61228e-70") * x) / HC for x in (mp.mpf("0.667e-9"), mp.mpf("10.607e-6"))]      # 1/GeV
ELL = [mp.mpf("0.667e-9") / HC, mp.mpf("10.607e-6") / HC]
RH = [mp.mpf("1.515e9") * x for x in L5]
OURS, THEIRS = mp.mpf("0.0503e-9"), mp.mpf("0.033")             # GeV
LOOSE = mp.mpf("1.257e-6")
AGE, QUICK, YEAR = 1e10 * 3.156e7, 1e-3, 3.156e7
BEAR = QUICK / AGE                                              # share of a light state that n's quickest decay bears
QMAX = 22.9                                                     # MeV
JM3 = 1.602176634e-10 / 1.973269804e-16 ** 3                    # J/m^3 in one GeV^4
MH = (1.1e6, 8.9e3)                                             # GeV, heavy field at strength one
PUSH = (6.5e61, 2.6e53)                                         # J/m^3
MUT = None


def mut(n):
    return MUT == n


def p2(f, a, b):
    return (f % a) + "; " + (f % b)


def n_(x, d=3):
    return mp.nstr(x, d)


# --------------------------------------------------------------------------------- one field across the depth
class Field:
    """rest energies ms between the places ed;  R' = -m R + mu L,  L' = m L - mu R"""

    def __init__(self, ed, ms):
        self.e, self.m = [mp.mpf(x) for x in ed], [mp.mpf(x) for x in ms]

    def across(self, v, m, d, mu):
        k = mp.sqrt(m * m - mu * mu)
        c, h = mp.cosh(k * d), mp.sinh(k * d) / k
        return v[0] * (c - m * h) + v[1] * mu * h, v[1] * (c + m * h) - v[0] * mu * h

    def dying(self, ys, mu, down):
        pts = sorted(set(list(ys) + self.e))
        if down:
            pts.reverse()
        m = self.m[-1] if down else self.m[0]
        k = mp.sqrt(m * m - mu * mu)
        v = (mp.mpf(1), ((m - k) if down else (m + k)) / mu)
        out, p = {pts[0]: v}, pts[0]
        for q in pts[1:]:
            mid = (p + q) / 2
            v = self.across(v, self.m[sum(1 for e in self.e if e < mid)], q - p, mu)
            out[q], p = v, q
        return out


def net(fields, planes, ties, mu):
    """mu minus what the fields give back; planes: (place, +1 our kind of face, -1 turned)"""
    n = len(planes)
    ys = [mp.mpf(p[0]) for p in planes]
    a = mu * mp.eye(n)
    for f, t in zip(fields, ties):
        u, w = f.dying(ys, mu, False), f.dying(ys, mu, True)
        for j in range(n):
            jr, jl = (0, t[j]) if planes[j][1] > 0 else (-t[j], 0)
            U, W = u[ys[j]], w[ys[j]]
            det = U[0] * W[1] - W[0] * U[1]
            be, al = (U[0] * jl - U[1] * jr) / det, (W[0] * jl - W[1] * jr) / det
            for i in range(n):
                c = 0 if planes[i][1] > 0 else 1
                a[i, j] -= t[i] * (al * u[ys[i]][c] if ys[i] <= ys[j] else be * w[ys[i]][c])
    return a


def weight(sys_, lo, hi):
    f = lambda m: mp.sign(mp.det(net(*sys_, m)))                                                     # noqa: E731
    lo, hi = mp.log(lo), mp.log(hi)
    s = f(mp.exp(lo))
    if s == f(mp.exp(hi)):
        return None
    for _ in range(110):
        mid = (lo + hi) / 2
        if f(mp.exp(mid)) == s:
            lo = mid
        else:
            hi = mid
    return mp.exp(lo)


def share(sys_, mu, i=1):
    """how much of plane i's neutrino the state of weight mu holds"""
    if len(sys_[1]) != 2:
        raise ValueError
    h = mu * mp.mpf(10) ** -40
    d = (mp.det(net(*sys_, mu + h)) - mp.det(net(*sys_, mu - h))) / (2 * h)
    return 2 * net(*sys_, mu)[1 - i, 1 - i] / d


def full(i):
    return V * mp.sqrt(L5[i])                                   # a tie of one


def heavy(i, tie=1):
    return (THEIRS / (tie * full(i))) ** 2


def pair(i, r, face, mb=None, tie=1, sense=None, ours=True):
    """A held at n's plane, B at ours; one tie each for both planes"""
    ma = heavy(i, tie)
    mb = mb or ma
    d = mp.mpf(r) * RH[i]
    s = face if sense is None else sense
    f, t = [Field([d], [-s * ma, s * ma])], [(tie * full(i),) * 2]
    if ours:
        f.append(Field([0], [-mb, mb]))
        t.append((OURS / mp.sqrt(mb),) * 2)
    return f, [(mp.mpf(0), 1), (d, face)], t


# ------------------------------------------------------------------------------------------------------ checks
def k1():
    ok, got = True, []
    for face in (1, -1):
        for i in (0, 1):
            one = pair(i, 0.31, face, ours=mut("k1"))           # 17 lengths: a tail would show
            light, big = weight(one, mp.mpf(10) ** -32, THEIRS / 9), weight(one, THEIRS / 3, THEIRS * 3)
            two = weight(pair(i, 1.2, face), OURS / 99, OURS * 99)
            ok = ok and light is None and big and abs(big / THEIRS - 1) < 1e-3 and two and abs(two / OURS - 1) < 1e-3
            got.append(n_(two * 1e9, 4))
    return ok, "one hand held at n, 17 lengths off, either face: theirs 33 MeV, ours nought (no weight from 1e-23 eV " \
        "up); with a hand of its own ours is %s eV" % sorted(set(got))


def k2():
    rs = ("1.2", "0.4", "0.1", "0.001")
    tab = {}
    for face in (1, -1):
        for i in (0, 1):
            row = []
            for r in rs:
                s = pair(i, r, face if not mut("k2") else 1)
                row.append((lambda m: (m, share(s, m)))(weight(s, OURS / 1000, OURS * 9)))
            tab[face, i] = row
    like, turned = tab[1, 0], tab[-1, 0] + tab[-1, 1]
    ok = like[3][1] > 0.4 and like[1][1] > BEAR and like[0][1] < BEAR and all(abs(x[1]) < 1e-4 * BEAR for x in turned)
    ok = ok and all(abs(x[0] / OURS - 1) < 1e-6 for x in turned)
    return ok, "share of n's neutrino in our light one at %s radii.  Faces alike: %s.  Face turned: %s (largest l " \
        "%s).  Borne: %.0e.  Turned, ours keeps 0.0503 eV to 1 in 1e6 at every distance" % (
            ", ".join(rs), ", ".join(n_(x[1], 2) for x in like), ", ".join(n_(x[1], 2) for x in tab[-1, 0]),
            n_(tab[-1, 1][3][1], 2), BEAR)


def k3():
    r = brentq(lambda x: float(mp.log(share(pair(0, x, 1), weight(pair(0, x, 1), OURS / 99, OURS * 9)) / BEAR)),
               0.35, 0.6, xtol=1e-4)
    asks = float(r * RH[0] * heavy(0))
    off = [float(x * RH[0] * heavy(0)) for x in (1.2, 2.0, 3.7)]
    if mut("k3"):
        off = [o * 3 for o in off]
    most = [math.sqrt(o / asks) for o in off]
    scale = (8 * math.pi) ** (1 / 3)
    ok = abs(asks - 23.6) < 0.3 and [round(o) for o in off] == [65, 109, 201] and off[0] / scale < asks < off[1] / scale
    return ok, "asked %.1f lengths (%.2f radii); held %.0f, %.0f, %.0f at a tie of one; they go as 1/tie^2: enough up " \
        "to a tie of %.2f, %.1f, %.1f; by the bulk's other common scale (%.1f less) %.0f, %.0f, %.0f" % (
            asks, r, *off, *most, scale, *[o / scale for o in off])


def k4():
    out = []
    for i in (0, 1):
        right, wrong = pair(i, 1.2, -1), pair(i, 1.2, -1, sense=-1 if mut("k4") else 1)
        out.append((weight(right, THEIRS / 9, THEIRS * 9), weight(wrong, THEIRS / 1000, THEIRS * 9)))
    ok = all(a and abs(a / THEIRS - 1) < 1e-3 and b is None for a, b in out)
    return ok, "n's face turned: the edge that steps from + to - gives 33 MeV; from - to + (the page's) it holds the " \
        "wrong hand, and n's neutrino has no weight above 33 keV"


def k5():
    out = []
    for i in (0, 1):
        s = pair(i, 1.2, 1, mb=mp.mpf("0.2"))                   # 0.2 GeV reaches 1e-15 m, so it lies on n's plane too
        x = share(s, weight(s, OURS / 99, OURS * 9))
        out.append(float(x) if not mut("k5") else float((OURS / THEIRS) ** 2))
    ok = all(1e-37 < x < 1e-35 for x in out)
    return ok, "our hand reaching n's plane as well: our light one holds %s of theirs = (ours/theirs)^4, not ^2; n's " \
        "quickest then lasts %.0e years, not 1e7" % (p2("%.1e", *out), QUICK / max(out) / YEAR)


def room(m):
    """phase space left to an electron and a neutrino of m MeV, out of QMAX"""
    if m >= QMAX:
        return 0.0
    return quad(lambda t: (t + .511) * math.sqrt(t * t + 1.022 * t) * (QMAX - t) * math.sqrt(
        max((QMAX - t) ** 2 - m * m, 0)), 0, QMAX - m, limit=200)[0]


def tower(i, mb, face, r=1.2):
    keep, mp.mp.dps = mp.mp.dps, 50
    s = pair(i, r, face, mb=mp.mpf(mb))
    f0 = room(0.0)

    def rho(m):
        z = mp.mpf(m) / 1000 * mp.mpc(1, "1e-20")
        a = net(*s, z)
        return float(-(a[0, 0] / mp.det(a)).imag / mp.pi) * 2 / 1000 * room(m) / f0
    val = quad(rho, float(mb) * 1000 * 1.0001, QMAX, limit=40, epsrel=3e-3)[0]
    mp.mp.dps = keep
    return val


def k6():
    s = [tower(i, LOOSE, f) for i, f in ((0, 1), (1, -1))]
    if mut("k6"):
        s = [x * 1e-6 for x in s]
    # closed form at m << Q, unweighted: g^2 Q^3 / 3 pi H^4 = 2.2e-15; the weight and the pole's nearness move it
    shut = brentq(lambda x: math.log(tower(0, x / 1000, -1) / BEAR), 8, 20, xtol=0.05)
    life = [QUICK / x / YEAR for x in s]
    ok = all(5e4 < x < 2e5 for x in life) and 10 < shut < 17
    return ok, "our own hand at 1.3 keV, tied to n's plane as to ours: a share of %s of n's decays goes into its " \
        "tower, so n's quickest lasts %.0e years, at any distance, either face; shut from %.0f MeV on, or by a tie " \
        "there under 1/%.0f of ours" % (p2("%.1e", *s), life[0], shut, math.sqrt(s[0] / BEAR))


def k7():
    out = {}
    for i in (0, 1):
        m, g = heavy(i) / 1, full(i)
        for r in ("1.2", "0.001"):
            d = mp.mpf(r) * RH[i]
            f = Field([0, d], [-m, m, -m])
            t = (OURS / mp.sqrt(m), g if not mut("k7") else OURS / mp.sqrt(m))
            s = ([f], [(mp.mpf(0), 1), (d, -1)], [t])
            out[i, r] = (weight(s, OURS / 10 ** 9, OURS * 9), weight(s, THEIRS / 9, THEIRS * 9))
    far, near = [out[i, "1.2"] for i in (0, 1)], [out[i, "0.001"] for i in (0, 1)]
    ok = all(a and b and abs(a / OURS - 1) < 1e-3 and abs(b / THEIRS - 1) < 1e-3 for a, b in far) \
        and all(a and a < OURS / 1000 and b is None for a, b in near)
    return ok, "one hand of 1270; 50 GeV for both planes, held at each, ties 1.5e-9 and 1: 0.0503 eV and 33 MeV at " \
        "1.2 radii; at 0.001 radii both let go, and what is left weighs %s eV" % "; ".join(
            n_(x[0] * 1e9, 2) if x[0] else "none" for x in near)


def held(ms):
    """sense of the hand held at each plane, from its rest energy in the rooms between"""
    return [0 if a * b > 0 else (1 if b > 0 else -1) for a, b in zip(ms, ms[1:])]


def k8():
    rnd = random.Random(8690)
    back, on = [-.5, .5, -.5], [-.5, .5, 1.5]                   # the angle's rest places, in units of pi
    bad = one = 0
    for _ in range(4000):
        c = [rnd.gauss(0, 1) for _ in range(8)]
        def any_(x):                                            # noqa: E306   any function of the angle at all
            return sum(c[j] * math.sin((j + 1) * .37 * x * math.pi + c[j + 4]) for j in range(4))
        def whole(x):                                           # noqa: E306   one value at each angle, period 2 pi
            return sum(c[j] * math.sin((j + 1) * x * math.pi + c[j + 4]) for j in range(4))
        for f, seq in ((any_, back), (whole, on if not mut("k8") else [-.5, .5, 1.2])):
            h = held([f(x) for x in seq])
            bad += h[0] != -h[1]
        one += sum(1 for x in held([any_(x) for x in on]) if x) == 1
    a = held([math.cos(x * math.pi / 2) for x in on + [2.5, 3.5]])
    b = held([math.sin(x * math.pi / 2) for x in on + [2.5, 3.5]])
    size = {round(abs(math.cos(x * math.pi / 2)), 12) for x in on} | {
        round(abs(math.sin(x * math.pi / 2)), 12) for x in on}
    tie = [float(heavy(i)) * math.sqrt(2) / MH[i] for i in (0, 1)]
    ok = bad == 0 and one > 500 and a == [0, -1, 0, 1] and b == [1, 0, -1, 0] and len(size) == 1
    return ok, "turned back, or wound on with one value at each angle: held at both planes or at none, 8000 tries; " \
        "wound on at half pace: cos(u/2) is held at planes 1 to 4 as %s, sin(u/2) as %s, one weight in every room; " \
        "strength asked %s of the heavy field's" % (a, b, p2("%.1e", *tie))


def k9():
    # -1/2 of the sum over 4 of ln, by an integral cut to its third slope, against M^5/30 pi^2
    num = quad(lambda q: q ** 4 / (q * q + 1) ** 3, 0, math.inf)[0] * 4 * (8 * math.pi ** 2 / 3) / (2 * math.pi) ** 5
    law = (5 / 2) * (3 / 2) * (1 / 2) / (30 * math.pi ** 2)
    if mut("k9"):
        num *= 2
    out = []
    for i in (0, 1):
        bend = 6 / (8 * math.pi * float(L5[i]) ** 3 * float(ELL[i]) ** 2)                            # GeV^5
        three = 3 * float(heavy(i)) ** 5 / (30 * math.pi ** 2) / bend
        out.append((three, MH[i] ** 5 / (120 * math.pi ** 2) / bend))
    tie = out[1][0] ** 0.1
    ok = abs(num / law - 1) < 1e-6 and 2e-5 < out[0][0] < 5e-5 and 12 < out[1][0] < 17 and out[1][1] > 1e10 * out[1][0]
    return ok, "three hands' unrest over the bulk's bend %s; it goes as 1/tie^10, so a tie of %.2f brings the 14 to " \
        "one; the heavy field's own, that the record has, is %s times the bend" % (
            p2("%.1e", *[o[0] for o in out]), tie, p2("%.0e", *[o[1] for o in out]))


def k10():
    dark = 5.25e-10
    out = []
    for i in (0, 1):
        edge = float(heavy(i)) ** 4 / (16 * math.pi ** 2) * JM3 * (1 if not mut("k10") else 1e-60)
        tie = 3 * 4 * float(THEIRS) ** 4 / (64 * math.pi ** 2) * JM3
        rate = [math.sqrt(8 * math.pi * 6.674e-11 * x / (3 * 2.998e8 ** 2)) for x in (edge, tie)]
        out.append((edge / PUSH[i], edge / dark, 1 / rate[0], tie / dark, 1 / rate[1]))
    ok = all(o[1] > 1e40 and o[2] < 1e-6 and 1e36 < o[3] < 1e40 for o in out)
    return ok, "the edge at the least, %s of the push, is %s times the dark energy; unmatched it doubles or ends n's " \
        "sky in some %s s; 33 MeV by itself, with no edge, %.0e times and %.0e s" % (
            p2("%.0e", *[o[0] for o in out]), p2("%.0e", *[o[1] for o in out]), p2("%.0e", *[o[2] for o in out]),
            out[0][3], out[0][4])


def k11():
    m, u2 = float(heavy(1)), float(THEIRS ** 2 / heavy(1) ** 2 / 2)
    width = 12 * (1.166e-5) ** 2 * m ** 5 * u2 / (192 * math.pi ** 3)                                # GeV, generous
    stay, leave = float(HC) / width, float(HC) / m * (1 if not mut("k11") else 1e20)
    ok = stay / leave > 1e10
    return ok, "made in a Z decay at the largest l it would need some %.0e m to fall apart and is off our plane after " \
        "%.0e m: nothing holds it here, so no trace is left in the detector" % (stay, leave)


def k12():
    one = np.eye(2)
    sx, sy, sz = np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1])
    g0 = np.kron(sx, one)
    g = [np.kron(1j * sy, s) for s in (sx, sy, sz)]
    g5 = 1j * g0 @ g[0] @ g[1] @ g[2]
    gy = 1j * g5                                                # the fifth: its square is -1
    turn = gy @ g[0] if not mut("k12") else g[1] @ g[0]         # half a turn in depth and x
    law = all(np.allclose(turn @ x @ np.linalg.inv(turn), s * x) for x, s in ((g0, 1), (g[0], -1), (g[1], 1),
                                                                                (g[2], 1), (gy, -1)))
    swap = np.allclose(turn @ g5 @ np.linalg.inv(turn), -g5)
    # half a turn leaves the rest energy's sign: psi-bar psi goes to itself
    keeps = np.allclose(np.linalg.inv(turn) @ np.eye(4) @ turn, np.eye(4)) and np.allclose(
        g0 @ turn.conj().T @ g0, np.linalg.inv(turn))
    return law and swap and keeps, "half a turn of a plane in the depth exchanges left and right as seen from here " \
        "and " \
        "leaves a rest energy's sign: so the next plane's left-turning neutrino is a right-turning one by our frame"


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12]


def main():
    global MUT
    if "--mutants" in sys.argv:
        caught = 0
        for c in CHECKS:
            MUT = c.__name__
            try:
                ok = bool(c()[0])
            except Exception:                                   # noqa: BLE001
                ok = False
            mp.mp.dps = 140
            caught += not ok
            print(MUT, "MISSED" if ok else "caught")
        print("%d of %d broken copies caught" % (caught, len(CHECKS)))
        return 0 if caught == len(CHECKS) else 1
    good = 0
    for c in CHECKS:
        ok, text = c()
        good += bool(ok)
        print(("ok   " if ok else "FAIL ") + c.__name__ + "  " + text)
    print("%d of %d" % (good, len(CHECKS)))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
