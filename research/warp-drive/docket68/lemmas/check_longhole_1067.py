"""Second reader of LONGHOLE-1067: own code, k01 to k08.   python3.11 -B check_longhole_1067.py --selftest | --mutants
G5 = c = 1; r0: the long hole's own radius, across. Two numbers: l = 0.667 nm; 10.607 um. 1.4e28 bits."""
import math, sys
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
LP2, N, ELL, X, pi = 2.61228e-70, 1.4e28, (0.667e-9, 10.607e-6), math.sqrt(.5), math.pi; BAD = None
def bad(k): return BAD == k
def near(a, b, t): return abs(a - b) <= t * abs(b)
def two(v, f="%.2g"): return "; ".join(f % a for a in v)
R = [(2 * N * math.log(2) * LP2 * l / pi ** 2) ** (1 / 3) for l in ELL]; R0 = (4.1e-18, 1.0e-16); KC = .8762

def k01():
    "a loose end: push T t = (energy swept) x pace, T = r0/4, weight a length r0/2: pace 0.707"
    T, mu = .25, .5 * (1 if not bad("pace") else 2); return near(math.sqrt(T / mu), .7071, 1e-3), "%.4f" % math.sqrt(T / mu)
def k02():
    "the longest quiet wave, straight at the edge of stillness (the page's equation, solved by my own code from both ends): k r0 = 0.876, a swell every 7.17, from wall to wall 3.59"
    V = lambda r, k: (1 - 1 / r) * (k * k + 1 / r ** 3 + (12 * (.5 - r) * k * k + 6 * r ** 3 * (r - 2) * k ** 4) / (1 + r ** 3 * k * k) ** 2)
    def miss(k):
        g = lambda r, y: [y[1] / (1 - 1 / r), V(r, k) * y[0] / (1 - 1 / r)]
        a = solve_ivp(g, (1 + 1e-7, 2), [1, 0], rtol=1e-9, atol=1e-12).y[:, -1]; b = solve_ivp(g, (14, 2), [1, -k], rtol=1e-9, atol=1e-300).y[:, -1]; return a[1] / a[0] - b[1] / b[0]
    k = brentq(miss, .8, .95) * (1 if not bad("quiet") else 2); return near(k, KC, .004), "k r0 = %.4f, swell %.2f, half %.2f" % (k, 2 * pi / k, pi / k)
def k03():
    "ends that are held: a change that leaves both ends alone and keeps the weight lowers the balance from 7.2 r0 on (one side thin), with the neck in the middle from 10.3 on; 14.3 is two whole swells, safe and not the line"
    odd = 2 * pi / KC; u = brentq(lambda q: math.tan(q) - q, 4.3, 4.6); mid = 2 * u / KC * (1 if not bad("held") else 2); return near(odd, 7.17, .01) and near(mid, 10.26, .01) and mid < 14.34, "%.2f; %.2f; two swells %.2f" % (odd, mid, 2 * odd)
def k04():
    "room says the same: two round holes of the same weight have more of it than the long one from 10.6 r0 on, one from 5.3"
    S = lambda n, L: n * pi ** 2 / 2 * (4 * L / (3 * pi * n)) ** 1.5; line = lambda L: pi * L; o = [brentq(lambda L: S(n, L) - line(L), 1, 60) for n in (1, 2)]
    if bad("room"): o[1] *= 2
    return near(o[0], 5.30, .01) and near(o[1], 10.6, .01), two(o, "%.2f")
def k05():
    "the least pull that draws a thread out of a round hole, r/8: energy F dL, room never less, thread of radius a pulls a/4, weighs a/2; at the least it is half as wide and as warm as the hole"
    a = np.linspace(.01, .99, 9801); room = 2 * pi * (a / 4 - a / 2) + pi * a * a * (1 if not bad("draw") else 2); m = a[room >= 0].min(); return near(m / 4, .125, 1e-3) and near(1 / (4 * pi * m), 1 / (2 * pi), 1e-3), "F = %.4f r, thread %.3f r wide" % (m / 4, m)
def k06():
    "what draws n's piece off: the next piece, 18 r0 away, within 82 beats, with 2e5; 1e8 times its weight on the slope. The most that n's lines can hold is 5.1 weights. So 1068's hold can't keep it there"
    b = math.sqrt(4 * 17.9 / (3 * pi)); t = 17.9 ** 2 / (math.sqrt(2) * b); g = [b * b / 17.9 ** 3 / r0 * l for r0, l in zip(R0, ELL)]; most = 16 / pi
    if bad("bead"): g = [1, 1]
    return near(t, 82, .01) and min(g) / most > 1e4, "%.0f beats; %s weights against %.1f" % (t, two(g), most)
def k07():
    "but the pieces run into one, and then nothing but the slope is left. Planes so near ask no fall worth telling (1e-7; 2e-10 of its weight), so the whole comes back to n's plane with just over one weight of pull, from 30 r0 off within 1e5; 2e6 beats at twice that"
    price = [3.6 * r0 / l for r0, l in zip(R0, ELL)]; t = [math.sqrt(2 * 30 * l / r0) for r0, l in zip(R0, ELL)]
    if bad("back"): t = [q * 1e9 for q in t]
    return max(price) < 1e-7 and max(t) < 1e7, "price %s; %s beats" % (two(price), two(t))
def k08():
    "own radii on the way between two planes: thinner in step with the clocks, so N = (l/r0)(1/x - 1), by steps"
    n = 200000; y = np.linspace(0, -math.log(X), n); s = np.exp(y * (1 if not bad("way") else 2)); v = float(np.sum((s[1:] + s[:-1]) / 2) * (y[1] - y[0])); return near(v, 1 / X - 1, 1e-8), "%.6f" % v
ALL = [k01, k02, k03, k04, k05, k06, k07, k08]
MUTS = dict(pace=k01, quiet=k02, held=k03, room=k04, draw=k05, bead=k06, back=k07, way=k08)
if __name__ == "__main__":
    if "--mutants" in sys.argv:
        n = 0
        for BAD, f in MUTS.items():
            try: r = f()[0]
            except Exception: r = False
            n += not r; print("%-7s %s" % (BAD, "MISSED" if r else "caught"))
        print("%d of %d broken copies caught" % (n, len(MUTS))); sys.exit(n != len(MUTS))
    g = 0
    for f in ALL: r, s = f(); g += bool(r); print("ok  " if r else "FAIL", f.__name__, "|", f.__doc__, "|", s)
    print("%d of %d" % (g, len(ALL))); sys.exit(g != len(ALL))
