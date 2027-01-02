"""Second reader of CATCH-1067: own code, k01 to k07.   python3.11 -B check_catch_1067.py --selftest | --mutants
c = 1, the README's hole weighs 1. x: pace of n's clocks beside ours. Two numbers: l = 0.667 nm; 10.607 um. 1.4e28 bits."""
import math, random, sys
from scipy.integrate import quad
from scipy.optimize import brentq
LP2, N, ELL, X, pi = 2.61228e-70, 1.4e28, (0.667e-9, 10.607e-6), math.sqrt(.5), math.pi; BAD = None
def bad(k): return BAD == k
def near(a, b, t): return abs(a - b) <= t * abs(b)
def two(v, f="%.2g"): return "; ".join(f % a for a in v)
def hole(l): G5 = LP2 * l; r = (2 * N * math.log(2) * G5 / pi ** 2) ** (1 / 3); return r, 3 * pi * r * r / (8 * G5), 3 / (4 * pi * G5 * l)
RL = [hole(l)[0] / l for l in ELL]
def D(x): return (1 - math.sqrt(1 - x * x)) / x

def k01():
    "the catch, by energy less push (never under nought for anything known): what takes part must weigh 1 - D. 60,000 drawings, a third of them with the catcher bound to a piece of n's plane that runs off as a wave"
    rnd = random.Random(1); lo = 9.
    for i in range(60000):
        x = X; m = rnd.random() * 1.5; E, P = 1 / x + m, math.sqrt(1 / x ** 2 - 1); Mh = 1 + rnd.random() ** 4 * .5; e = E - Mh
        if i % 3 == 0:                                                     # the plane's piece: weight w left, sway with push s, energy >= hypot(w, s)
            w = rnd.random() * m; s = P; ok = e >= (math.hypot(w, s) if not bad("stress") else .5 * s)
        else: ok = e >= P
        if ok: lo = min(lo, m)
    return 0 <= lo - (1 - D(X)) < .02, "least drawn %.3f, law %.3f" % (lo, 1 - D(X))
def k02():
    "bound to n's plane the plane's own weight counts as far as light has run: enough from 404; 3,465 radii on. So no stop is sooner than that many beats, and M's universe is the heavy thing"
    o = []
    for l in ELL: r, M, s = hole(l); o.append(((1 - D(X)) * M / (4 * pi / 3 * s)) ** (1 / 3) / r * (1 if not bad("plane") else .1))
    return near(o[0], 404, .01) and near(o[1], 3465, .01), two(o, "%.0f")
def k03():
    "the glow changes no speed: even for who goes along; by chance it kicks by one in the root of its quanta; if it runs out along n's tie it pushes 7e-12; 9e-11 of what the tie pulls"
    kick = 1 / math.sqrt(N * math.log(2) / 4) * (1 if not bad("kick") else 1e9); push = [1 / (t * a * 1.41) for t, a in zip((1e19, 5e20), RL)]
    return kick < 1e-13 and max(push) < 1e-10, "kick %.0e of light's pace; push over pull %s" % (kick, two(push))
def k04():
    "WAITS by another road: after the swallow the hole must not climb out of the plane by itself, c (4 pi/3) R^3 of the plane's push, c from 1/2 to 1: 1,260 to 1,660; 16,600 to 21,900. The page's 1,600; 21,000 by n's lines"
    o = [(3 * pi / 16 / c / a) ** .4 for a in RL for c in (1., .5)]
    if bad("waits"): o = [q * 3 for q in o]
    return o[0] < 1600 < o[1] and o[2] < 21000 < o[3], two(o, "%.0f")
def k05():
    "prices and caps: 0.41 and 0.29; 0.37, 0.59, 0.95 at gravity 0.81, 0.5, 0.01; the plane within one radius weighs 9e-9; 1e-11"
    w = [8 / (3 * pi) * a for a in RL]; c = [1 - D(x) for x in (.9, X, .1)]
    if bad("price"): c[0] = .5
    return near(c[0], .373, .01) and near(c[1], .586, .01) and near(c[2], .95, .01) and near(w[0], 8.9e-9, .02) and near(w[1], 1.41e-11, .02), "%s; %s" % (two(c, "%.3f"), two(w))
def k06():
    "1068's hold does what the page calls a rope's: with an even pull over 1/x weights the fall ends, so «nothing comes back» (many passes) holds only for a hole that nothing holds"
    f = 2.; a = (f * X - 1) / (f - 1) * (1 if not bad("hold") else -1); return 0 < a < X, "stops at pace %.3f, comes back" % a
def k07():
    "c(n), 2.4 radii off: let go it passes at 2.2 sqrt(r/l) of light's pace, 6.7e4; 2.7e3 m/s. The fewest lines that run through catch under 4e4; 2e3 (record): short by 1.3 to 1.7. Lines that end in it need over 1 + 2.4 r/l weights, so just over one"
    v = [math.sqrt(2 * 2.4 * a) * 2.998e8 * (1 if not bad("near") else .1) for a in RL]; s = [v[0] / 4e4, v[1] / 2e3]; return 1.2 < s[1] < s[0] < 1.8, "%s m/s; short by %s" % (two(v), two(s))
ALL = [k01, k02, k03, k04, k05, k06, k07]
MUTS = dict(stress=k01, plane=k02, kick=k03, waits=k04, price=k05, hold=k06, near=k07)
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
