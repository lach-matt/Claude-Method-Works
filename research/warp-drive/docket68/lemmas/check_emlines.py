#!/usr/bin/env python3
"""check_emlines.py -- second reader of EMLINES-1020 (item 1020).  Own sums, m01 to m15, nothing taken from the page's program.
python3 check_emlines.py [--selftest | --mutants]   numpy and sympy; seconds.  Units: the hole's radius 1, light's speed 1, unless told."""
import math, random, sys
import numpy as np
import sympy as sp

PI, LN2 = math.pi, math.log(2)
C, G, HB, QE, MU0, AL = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19, 4e-7 * math.pi, 1 / 137.035999
LP2, LINE = HB * G / C ** 3, 2 * PI * HB / QE
ELL, BITS, OUT = (0.667e-9, 10.607e-6), (1.4e28, 2.5e28), {}


def near(a, b, t): return abs(a - b) <= t * abs(b)


def hole(n, l, thick=15.0, bend=True):
    """radius, weight, heat; what holds and what pushes, per radian in 4 pi sigma r^2 (READ: 887's pi/8 r/l, 823's 15 Planck lengths)"""
    r = (2 * n * LN2 * LP2 * l / PI ** 2) ** (1 / 3); s = 3 * C ** 4 / (4 * PI * G * l * l); kT = HB * C / (2 * PI * r)
    u = s * r ** 3; need = math.sqrt(math.log(.15 * .28 * n) * kT / (15 * PI / 4 * u)); one = LINE ** 2 / (8 * PI * MU0 * r)
    own = 2 / 15 * thick * math.sqrt(LP2) * l / r ** 2; back = PI / 8 * r / l if bend else 0.0
    return dict(r=r, E=3 * PI * r * r * C ** 4 / (8 * G * l), s=s, kT=kT, u=u, need=need, own=own, back=back, one=one, l=l, n=n)


def lines(h, hold): return math.sqrt(max(hold, 0) * 5 * PI * h["u"] / h["one"])                # (2/5) U0 x^2 is half of 4 pi u hold x^2
def tesla(h, q): return q * LINE / (4 * PI * h["r"] ** 2)


def m01(m=False):
    """a plane shifted evenly rests (e = d/R), and two sums of light's energy on it: net lines hold with 2/5 of their weight, lines that only run
    through with 224 pi/45, far ends put in by hand; so b = 1.764 b0 (exact to first order)"""
    R, u = sp.symbols("R u", positive=True); d = sp.symbols("d"); f = 1 - 1 / R ** 2; e = d / R
    rest = sp.simplify(sp.diff(R ** 4 * f * sp.diff(e, R), R) + 2 * R ** 2 * e)
    X = f * R ** 2 * sp.diff(e, R) ** 2; net = sp.integrate(sp.expand((X / 2 + e ** 2) / R ** 2), (R, 1, sp.oo)) / d ** 2
    psi = R ** 2 + 1; law = sp.simplify(sp.diff(f * sp.diff(psi, R), R) - 2 * psi / R ** 2)
    dens = sp.expand(sp.Rational(4, 3) * (psi ** 2 / R ** 4 * (f / 2 + 1) - f ** 2)); flat = sp.limit(dens, R, sp.oo)
    run = sp.integrate(sp.expand(dens - flat), (R, 1, sp.oo)) - flat * 1                        # the far end's own terms cancel flat R
    k = sp.sqrt(run / 2 / (sp.Rational(4, 1) * net / 2)); OUT["holds"] = str(net), str(run), float(k)
    return rest == 0 and law == 0 and net == sp.Rational(2, 5) and run == sp.Rational(224, 45) and near(float(k), 1.7638 if not m else 2, 1e-4)


def m02(m=False):
    """the least lines on one plane, by the hole's warmth alone and with our plane's thickness at strength one: 43,400 to 75,600; 8,700 to 15,100;
    at the heavy field's far end (400 Planck lengths) 2.8e5; 5.7e4"""
    a = [[lines(h, h["need"]), lines(h, h["need"] + h["own"])] for l in ELL for n in BITS for h in [hole(n, l)]]
    b = [lines(h, h["need"] + h["own"]) for l in ELL for h in [hole(BITS[1], l, 400.0)]]; OUT["least"] = [["%.3g" % x for x in y] for y in a], ["%.3g" % x for x in b]
    w = (43400, 62200, 52800, 75600, 8660, 12400, 10530, 15100) if not m else (43400, 62200, 52800, 75600, 8660, 12400, 10530, 30000)
    return all(near(x, y, .01) for x, y in zip([x for y in a for x in y], w)) and near(b[0], 2.85e5, .02) and near(b[1], 5.68e4, .02)


def m03(m=False):
    """no line at 0.667 nm: the bulk's bend makes a hollow of 4,900; 17,400 quanta of the hole's heat where the write asks 64; its rim is 1.3e-4 r off;
    at 10.607 um there is none"""
    w = [[15 * PI / 4 * h["u"] * max(h["back"] - h["own"], 0) ** 2 / h["kT"] for n in BITS for h in [hole(n, l)]] for l in ELL]
    h = hole(BITS[1], ELL[0]); rim = math.sqrt(15 / 4 * (h["back"] - h["own"])); ask = math.log(.15 * .28 * BITS[1]); OUT["hollow"] = w, rim, ask
    return near(w[0][0], 4940, .01) and near(w[0][1], 17430, .01) and max(w[1]) == 0 and near(rim, 1.33e-4, .01) and w[0][0] > (50 if not m else 500) * ask


def m04(m=False):
    """up to which l a body's hole needs no line, and how thick our plane may be for it: 5.7 nm (2.5e28 bits), 3.2 nm (1.4e28); at 0.667 nm under 4; 2.9
    times the thickness at strength one, 8e-22; 6e-22 m; at the heavy field's far end it needs lines there, too, and if
    our plane is 4e-20 m thick (the most colliders leave) some 1e7; at 10.607 um then 1.9e4"""
    ok = lambda n, l, t=15.0: (lambda h: h["back"] - h["own"] > h["need"])(hole(n, l, t))
    def edge(f, a, b):
        for _ in range(60): c = math.sqrt(a * b); a, b = (c, b) if f(c) else (a, c)
        return a
    l = [edge(lambda x: ok(n, x), 1e-10, 1e-6) for n in BITS]; t = [edge(lambda x: ok(n, ELL[0], x), 1, 1e5) for n in BITS]
    far = [lines(h, h["need"] + h["own"]) for x in ELL for h in [hole(BITS[1], x, 3.7 * 4e-20 ** 2 / x / math.sqrt(LP2))]]
    wide = [math.sqrt(x * math.sqrt(LP2) * ELL[0] / 3.7) for x in [15] + t]; OUT["bare up to"] = l, t, wide, far
    return near(l[1], 5.7e-9, .02) and near(l[0], 3.23e-9, .02) and near(t[1], 237, .02) and near(wide[2], 8.3e-22, .03) and near(far[0], 1.03e7, .03) and near(far[1], 1.94e4, .03) and not ok(BITS[1], ELL[0], 400 if not m else 40)


def m05(m=False):
    """which count is for what: one plane 15,100 (with the known particles' part 15,200 to 16,400, READ 734); midway between two planes
    0.178 P E/E_Planck, 1.2 times for light's strength there: 1.9e7 to 2.4e9, a thousand to 30,000 times as many"""
    mid = [[8 / (3 * PI) * math.sqrt(6 * AL) * P * k * h["E"] / math.sqrt(HB * C ** 5 / G) for P in (.29, 1.39)] for k, l in zip((1.23, 1.20), ELL) for h in [hole(BITS[1], l)]]
    one = [lines(h, h["need"] + h["own"]) for l in ELL for h in [hole(BITS[1], l)]]; OUT["midway"] = mid
    return near(mid[1][0], 1.9e7, .03) and near(mid[0][1], 2.4e9, .02) and 1000 < mid[1][0] / one[1] < mid[0][1] / one[0] < (33000 if not m else 3300)


def wave(pot, tend, x0=-60.0, n=3000, r_of=None):
    """light's wave on the edge in time: psi_tt = psi_xx - V psi, read at x = 5"""
    x = np.linspace(x0, 90, n); dx = x[1] - x[0]; dt = .5 * dx; V = pot(x); p = np.exp(-(x - 3) ** 2); q = p.copy(); out = []
    i = np.argmin(abs(x - 5))
    for k in range(int(tend / dt)):
        new = np.zeros_like(p); new[1:-1] = 2 * p[1:-1] - q[1:-1] + .25 * (p[2:] - 2 * p[1:-1] + p[:-2]) - dt * dt * V[1:-1] * p[1:-1]; q, p = p, new; out.append(p[i])
    return np.arange(len(out)) * dt, np.array(out)


def m06(m=False):
    """let go, lines that only run through fade by e in 3.15 beats (run in time, one lobe; the page has a grid in 1/r)"""
    def pot(x):
        R = np.full_like(x, 1.0)
        R = 1 + np.exp(np.clip(2 * (x - 1), None, 3)) if False else R
        lo, hi = np.full_like(x, 1 + 1e-15), np.full_like(x, 200.0)     # x = R + ln((R-1)/(R+1))/2
        for _ in range(70): c = np.sqrt((lo - 1) * (hi - 1)) + 1; t = c + .5 * np.log((c - 1) / (c + 1)) < x; lo, hi = np.where(t, c, lo), np.where(t, hi, c)
        return (1 - 1 / lo ** 2) * 2 / lo ** 2
    t, y = wave(pot, 30); s = np.where((y[1:-1] * np.sign(y[1:-1]) > abs(y[:-2])) & (abs(y[1:-1]) >= abs(y[2:])))[0] + 1; s = [i for i in s if 9 < t[i] < 24]
    k = -np.polyfit(t[s], np.log(abs(y[s])), 1)[0]; w = PI * (len(s) - 1) / (t[s[-1]] - t[s[0]]); OUT["fade"] = k, w, 1 / k
    return near(k, .3175 if not m else .2, .02) and near(w, .5767, .02)


def m07(m=False):
    """a long hole in a field along it drinks 2 pi r0 b0 a beat (run in time on a string; the page has it in closed form): 0.96 of that after 50 of its own
    radii, 0.99 after 110.  The flow through a neck goes as its width, so it stops by itself as the neck closes"""
    x = np.linspace(-180, 180, 3601); dx = x[1] - x[0]; dt = .5 * dx; lo, hi = np.full_like(x, 1 + 1e-15), np.full_like(x, 400.0)
    for _ in range(80): c = np.sqrt((lo - 1) * (hi - 1)) + 1; t = c + np.log(c - 1) < x; lo, hi = np.where(t, c, lo), np.where(t, hi, c)
    R = lo; A = R ** 2 / 2; B = A.copy(); Rm = (R[1:] + R[:-1]) / 2; got = []; i = np.argmin(abs(x + 15))
    for k in range(int(112 / dt)):                                      # A_tt = R d/dx (1/R dA/dx)
        fl = np.diff(A) / Rm; new = A.copy(); new[1:-1] = 2 * A[1:-1] - B[1:-1] + .25 * R[1:-1] * np.diff(fl); B, A = A, new; got.append(A[i])
    a = [(got[int(s / dt)] - got[int((s - 5) / dt)]) / 5 for s in (50, 110)]; OUT["drinks"] = a
    return near(a[0], .962, .01) and near(a[1], .988 if not m else .5, .01)


def m08(m=False):
    """for the lines to slip back at the parting they'd have to pass the neck's last width; through one least length that costs some 1e9; 1e9 times what
    they weigh on the holes, 2e-8; 1e-8 E: not forbidden, and dear (estimate).  As the neck closes nothing else lets them out"""
    a = []
    for l in ELL:
        h = hole(BITS[1], l); q = lines(h, h["need"] + h["own"]); l5 = (l * LP2) ** (1 / 3); a += [h["r"] / l5, q * q * h["one"] * h["r"] / l5 / h["E"]]
    OUT["slip"] = a; return near(a[0], 1.5e9, .03) and near(a[2], 1.5e9, .03) and max(a[1], a[3]) < (1e-6 if not m else 1e-9) and a[3] > 1e-10


def m09(m=False):
    """two halves of a round hole have 0.29 less edge; an even string's halves have more from 5.0 r on, but such a string is only 5 times as long as it is
    wide across, so its ends count: an estimate and not exact"""
    half = 1 - 2 * .5 ** 1.5; L = 9 * PI / 8 / (2 * .5 ** 1.5); r0 = 3 * PI / 4 / L; OUT["long"] = half, L, L / (2 * r0)
    return near(half, .2929, 1e-3) and near(L, 5.0, .01) and near(L / (2 * r0), 5.3 if not m else 50, .02)


def m10(m=False):
    """the flash: lines across from all of E in one even field, 0.0347 root N, by a ball instead of a tube 1.22 times that; 2,300 times the most asked,
    7e7 times the least; but the flash's own field is 7e3; 1.7e5 times what our plane bears, so plain light's law isn't good there"""
    a = []
    for l in ELL:
        h = hole(BITS[1], l); ball = math.sqrt(1.5 * PI * MU0 * h["E"] * h["r"]) / LINE; a.append(ball / math.sqrt(1.5))
        a.append(math.sqrt(MU0 * h["E"] / (4 / 3 * PI * h["r"] ** 3)) / (1.418 * math.sqrt(MU0 * h["s"])))
    OUT["flash"] = a; h = hole(BITS[1], ELL[0]); q = lines(h, h["need"] + h["own"])
    return near(a[0], .0347 * math.sqrt(BITS[1]), .01) and near(a[0], a[2], 1e-6) and near(a[0] / 2.4e9, 2290, .02) and near(a[0] / q, 7.3e7, .03) and near(a[1], 6.9e3, .05) and near(a[3], 1.75e5 if not m else 1, .05)


def m11(m=False):
    """against the strongest field known, 4.5e16 T between lead nuclei (READ, record): kept up 3e6 to 4e6; 1,000 to 1,400 times, for a parting (the page's
    3.27 to 6.89 r^2 b0) up to 3e7; 9,000 times"""
    a = []
    for l in ELL:
        h = hole(BITS[1], l); q = [lines(h, x) for x in (h["need"], h["need"] + h["own"])]
        a += [tesla(h, q[0]) / 1.7638 / 4.5e16, tesla(h, q[1]) / 1.7638 / 4.5e16, q[0] * LINE / h["r"] ** 2 / 6.89 / 4.5e16, q[1] * LINE / h["r"] ** 2 / 3.27 / 4.5e16]
    OUT["over the strongest"] = ["%.2g" % x for x in a]
    return near(a[0], 3.04e6, .02) and near(a[4], 957, .02) and near(a[3], 2.95e7, .02) and near(a[7], 9300 if not m else 930, .03)


def m12(m=False):
    """charge in place of lines: 7e5 to 5e6 asked; the heat's own flicker leaves 4.7: short by 1e5 to 1e6"""
    z = [lines(h, x) / (2 * AL) for l in ELL for h in [hole(BITS[1], l)] for x in (h["need"], h["need"] + h["own"])]; keep = math.sqrt(1 / (2 * PI * AL)); OUT["charge"] = z, keep
    return near(keep, 4.67, .01) and near(min(z), 7.2e5, .01) and near(max(z), 5.2e6, .01) and 1e5 < min(z) / keep < (1e6 if not m else 1e5)


def m13(m=False):
    """LOADED «while the write lasts» is too short for E1us and E1u: these count the glow to the hole's end, and after the write a hole of that size lives
    at least as long again (198; 4,985 s); bare at 0.667 nm the last 26 of its 171 kg, 6 in 100 of its bits, slip off our plane"""
    a = [.28 * BITS[1] * hole(BITS[1], l)["r"] / C for l in ELL]; h = hole(BITS[1], ELL[0]); r = (2 / 15 * 15 * math.sqrt(LP2) * ELL[0] ** 2 * 8 / PI) ** (1 / 3)
    kg = h["E"] / C ** 2 * (r / h["r"]) ** 2; OUT["after the write"] = a, r, kg
    return near(a[0], 198, .01) and near(a[1], 4985, .01) and near(kg, 26.2 if not m else 2.6, .02) and near((r / h["r"]) ** 3, .06, .02)


def m14(m=False):
    """MB's sentence needs no added clause: call whatever has net lines a pole by its look; then a parting is a pole that goes out and a meeting one that
    comes in, and one hole's count changes by just these (2,000 drawn histories)"""
    rnd = random.Random(3)
    for _ in range(2000):
        q, rest, book = 0, [rnd.choice((-1, 1)) for _ in range(4)], 0; total = q + sum(rest)
        for _ in range(12):
            if rest and rnd.random() < .5: k = rest.pop(rnd.randrange(len(rest))); q += k; book += k
            else: k = rnd.randint(-5, 5); q -= k; book -= k; rest.append(k)
            if q != (book if not m else 0) or q + sum(rest) != total: return False
    return True


def m15(m=False):
    """to part for good from 10 r: like parts need 0.14 of light's speed between them (0.07 each), a tiny one 0.10"""
    pull = .5 / 100; like = 2 * math.sqrt(pull); tiny = math.sqrt(2 * pull); OUT["apart"] = like, tiny     # M v^2 = M pull; m v^2/2 = m pull
    return near(like, .1414 if not m else .1, 1e-3) and near(tiny, .1, 1e-3)


ALL = [m01, m02, m03, m04, m05, m06, m07, m08, m09, m10, m11, m12, m13, m14, m15]
if __name__ == "__main__":
    mut = "--mutants" in sys.argv; bad = 0
    for f in ALL:
        k = bool(f(True)) if mut else bool(f()); good = k != mut; bad += not good
        print(f.__name__, ("caught" if good else "MISSED") if mut else ("ok " if good else "BAD"), " ".join(f.__doc__.split())[:170])
    if not mut: print(OUT)
    print("%d of %d" % (len(ALL) - bad, len(ALL))); sys.exit(bad > 0)
