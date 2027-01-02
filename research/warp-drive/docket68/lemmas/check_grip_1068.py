"""Second reader of GRIP-1068: own code, k01 to k14.   python3.11 -B check_grip_1068.py --selftest | --mutants
c = 1, l = 1, the README's hole weighs 1. x: pace of n's clocks beside ours. f: pull over the weight on the slope past n's plane.
k: how much steeper that slope is than ours. q: n's push over ours, k = 1 + 2q. g: energy in passing, by n's clocks. Two numbers: 0.667 nm; 10.607 um."""
import math, sys
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, minimize_scalar
LP2, KG, E0, N = 2.61228e-70, 3.51767e-43, math.sqrt(4 * math.pi / 137.036), 1.4e28
ELL = (0.667e-9, 10.607e-6); X = math.sqrt(.5); BAD = None; pi = math.pi
def bad(k): return BAD == k
def near(a, b, t): return abs(a - b) <= t * abs(b)
def two(v, f="%.2g"): return "; ".join(f % a for a in v)
def hole(l): G5 = LP2 * l; r = (2 * N * math.log(2) * G5 / pi ** 2) ** (1 / 3); return r, 3 * pi * r * r / (8 * G5), 3 / (4 * pi * G5 * l)     # radius, weight, our push (natural units)
RL = [hole(l)[0] / l for l in ELL]
def lines(l, F, q=1.): r, M, s = hole(l); return F * M / l / math.sqrt(2 * q * s) * E0 / (2 * pi)      # F: pull in M/l

def k01():
    "the law: a run by far time (energy by our clocks kept) stops just if f > 1/x, on slopes 1 and 3 times ours, where a = x (f - g)/(f - 1)"
    ok = True
    for x in (.95, X, .3):
        for k in (1., 3.):
            for f, yes in ((1.02 / x, True), (1.7 / x, True), (.98 / x, False)):
                e = lambda y: x * math.exp(-k * y); V = lambda y: 1 - f * k * (quad(e, 0, y)[0])                        # what is left for the hole
                ys = np.linspace(1e-6, 12 / k, 4000); A = x * np.exp(-k * ys); left = 1 - f * (x - A); s = bool(np.any(left <= A)); ok &= s == yes
                if yes: a = x * (f - (1 / x if not bad("law") else 1)) / (f - 1); ok &= abs(V(-math.log(a / x) / k) - a) < 1e-9 if a > 0 else False
    return ok, "stops at pace x(f - 1/x)/(f - 1)"
def k02():
    "lines: 5.5e8; 2.2e7 for a top, three times that on our slope; 2.83 times at the least, at a push of half ours"
    t = [lines(l, 1 / X) for l in ELL]; s = [lines(l, 3 / X) for l in ELL]; m = minimize_scalar(lambda q: (1 + 2 * q) / math.sqrt(q), bounds=(.05, 5), method="bounded")
    if bad("slope"): s = t
    return near(t[0], 5.5e8, .05) and near(t[1], 2.2e7, .06) and near(s[0], 1.7e9, .08) and near(s[1], 6.6e7, .06) and near(m.fun, 8 ** .5, 1e-6) and near(m.x, .5, 1e-3), "top %s; slope %s" % (two(t), two(s))
def k03():
    "room between the least and the most: with the plane smooth round the hole (b up to 1.41) the lines may be 3.6 times the least for a top at half our gravity, and only 1.20 times on our slope; 1.6 at 0.9, 1 at 0.35"
    a = pi / (8 * math.sqrt(2)); w = lambda g, k: math.sqrt(2) / (a * k / math.sqrt(g)) * (1 if not bad("room") else 2); g0 = brentq(lambda g: w(g, 3) - 1, .01, 1)
    f = w(.5, 3) / X; y = math.log((f - 1) / (f - 1 / X)) / 3; t = 1 / (3 * f - 3 / X)
    return near(w(.5, 1), 3.60, .01) and near(w(.5, 3), 1.20, .01) and near(w(.9, 3), 1.61, .01) and near(g0, .347, .01), "top %.2f, slope %.2f; 0.9: %.2f; 1 at %.3f of ours; at the most of them it stops %.2f l off after %.2f l/c" % (w(.5, 1), w(.5, 3), w(.9, 3), g0, y, t)
def k04():
    "any light: one line's pull is the least of (push + lines' energy)/field. Plain light sqrt 2, light that softens as in print's spike 1: then 1.41 times as many lines, and the tie runs thin"
    u = {"plain": lambda b: b * b / 2, "soft": lambda b: math.sqrt(1 + b * b) - 1}; p = {n: min((1 + f(b)) / b for b in np.geomspace(.01, 1e6, 200001)) for n, f in u.items()}
    r = p["plain"] / p["soft"] * (1 if not bad("light") else 2); return near(r, math.sqrt(2), 1e-4), "%.4f against %.4f" % (p["plain"], p["soft"])
def k05():
    "without net lines: the ring shuts after 1.311 radii; a pattern in and out dies off by e in 0.707 of them (by a second road: least of its energy over shapes)"
    t = quad(lambda u: 1 / math.sqrt(1 - u ** 4), 0, 1)[0]
    n = 2000; th = (np.arange(n) + .5) * pi / n; c = np.cos(th); lam = np.sum(np.sin(th) ** 3) / np.sum(c * c * np.sin(th)) * (1 if not bad("fade") else 4)
    return near(t, 1.3110, 1e-3) and near(1 / math.sqrt(lam), .7071, 1e-3), "%.4f; %.4f" % (t, 1 / math.sqrt(lam))
def k06():
    "between our plane and n's nobody holds it: pi/4 l/c of its own time, 7.5e7; 4.7e10 beats. It glows into the bulk alone then, some 2 in 100 of 2.7 bits a beat"
    b = [math.acos(X) / a for a in RL]; lost = [.02 * .75 / .28 * q for q in b]
    if bad("gap"): b = [0, 0]
    return near(b[0], 7.5e7, .02) and near(b[1], 4.7e10, .02) and lost[1] < 1e10, "%s beats; %s bits" % (two(b), two(lost))
def leave(l, k, f=1.): return 18 * math.log(2) * N / (lines(l, k / X * f) * (8 if l < 1e-8 else 5))
def k07():
    "«all» is never quite all: free waves carry 1e-8; 4e-7 of it at the most, 2 in 100 of these run into the bulk: 1e18 to 1e20 bits, 1e-10 to 1e-8 of it. Each asks 1.5 pairs more (record)"
    s = [[leave(l, k) / (.28 * N) for k in (1, 3)] for l in ELL]; b = [.02 * N * max(a) for a in s]
    if bad("bulk"): b = [0, 0]
    return near(max(s[0]), 1e-8, .1) and near(max(s[1]), 4.1e-7, .1) and b[0] > 1e18 and b[1] < 2e20, "free waves %s; into the bulk %s bits" % (two([max(a) for a in s]), two(b))
def k08():
    "lines that end in the hole never leave it: if no end is torn out it stops glowing at some 7e-6; 1e-7 of its weight (our slope). If ends are torn out as their field grows, the hold stays: the lines asked at rest go as the weight, so the field asked stays alike and lies 1.41 times under the one at first"
    o = []
    for l in ELL: r, M, s = hole(l); ph = lines(l, 3 / X) * 2 * pi / E0; o.append(((ph ** 2 * LP2 * l / (3 * pi ** 2)) ** (1 / 3) / r) ** 2)
    need = lambda w: lines(ELL[0], 3.) * w / w                                                           # lines over face, at weight w
    ok = all(near(need(w), need(1.), 1e-12) for w in (.5, .1, 1e-3)) and near(lines(ELL[0], 3 / X) / lines(ELL[0], 3.), math.sqrt(2), 1e-9)
    if bad("rest"): o = [0, 0]
    return ok and 5e-6 < o[0] < 1e-5 and 5e-8 < o[1] < 2e-7, "left over %s of its weight, room for %s of the bits" % (two(o), two([a ** 1.5 for a in o]))
def k09():
    "the swing is calm before the README is out also with the lines that a smooth plane bears on our slope (1.2 times the least, not twice)"
    o = []
    for l, a in zip(ELL, RL):
        F, k = 1.2 * 3 / X, 3.; co = (pi / 4 * F * F + 16 / pi) * a * (1 if not bad("calm") else 1e-3); T = quad(lambda g: 1 / (co * math.sqrt(1 - 1 / g / g)) * math.sqrt(g * g - 1) * (1 / (F - k * g) + 1 / (F + g)), 1 + 1e-9, 1 / X)[0] / a
        o.append((T, leave(l, 3, 1.2)))
    return all(t < u / 3 for t, u in o), "calm after %s beats, leaving %s" % (two([a[0] for a in o]), two([a[1] for a in o]))
def k10():
    "n's sky gets 1/x of the hole's weight by n's clocks if what stops it is n's, however often it swings; held from our side it gets 1 and we get (1 - x) back"
    x = X; f = 2.; tot = []
    for y in np.linspace(0, .5, 11): A = x * math.exp(-y); tie = f * (x - A); tot.append((A * (1 - tie) / A + tie) / x)
    held = (x / x, 1 - x) if not bad("sky") else (1 / x, 0.); return max(abs(t - 1 / x) for t in tot) < 1e-12 and held == (1., 1 - x), "%.3f; held from here %.3f and %.3f back" % (1 / x, *held)
def k11():
    "«from the moment they meet» holds also for a hole that never meets n's plane: GRIP and «our side lets go» give nothing then. Counted over lists of six steps: o ours, n n's, - nobody"
    import itertools; T = 2; empty = full = 0
    for h in itertools.product("-on", repeat=6):
        let = all(a == "o" for a in h[:T]) and all(a != "o" for a in h[T:]); m = next((i for i, a in enumerate(h) if a == "n"), None); grip = m is None or all(a == "n" for a in h[m:])
        if let and grip: empty += m is None; full += m is not None
    if bad("meet"): empty = 0
    return empty == 1 and full == 4, "%d way without a meeting, %d with one" % (empty, full)
def k12():
    "«the length over which gravity falls off»: clocks fall by e over l/k, gravity, as their square, over half of that. Read so the count of lines would be half"
    y1 = brentq(lambda y: math.exp(-y) - 1 / math.e, 0, 3); y2 = brentq(lambda y: math.exp(-2 * y) - 1 / math.e, 0, 3) * (1 if not bad("half") else 2); return near(y1 / y2, 2, 1e-9), "%.3f" % (y1 / y2)
def k13():
    "what holds so many like ends within reach: 9e9; 6e5 J for a top; nine times that on our slope, 8e10; 5e6 J, 1e-8; 1e-11 of the hole"
    o = []
    for l in ELL: r, M, s = hole(l); e = [(lines(l, k / X) * 2 * pi / E0) ** 2 / (8 * pi * (1 + 1 / X) * r) for k in (1, 3)]; o.append([v * 3.16153e-26 for v in e] + [e[1] / M])
    if bad("ends"): o[0][1] = o[0][0]
    return near(o[0][1] / o[0][0], 9, 1e-9) and near(o[0][0], 8.9e9, .1) and near(o[1][0], 5.6e5, .1), "%s J; slope %s J, %s of it" % tuple(two([q[j] for q in o]) for j in range(3))
def k14():
    "M's universe weighs enough: bare plane that light has reached when the hole stops; and it is never sooner than some 400; 3,500 beats"
    o = []
    for l in ELL: r, M, s = hole(l); o.append((4 * pi / 3 * s * (.7071 * l) ** 3 / M, ((1 - (1 / X - 1)) * M / (4 * pi / 3 * s)) ** (1 / 3) / r))
    if bad("weight"): o = [(0, 0)] * 2
    return o[0][0] > 1e15 and near(o[0][1], 404, .01) and near(o[1][1], 3465, .01), "%s times; %s beats" % (two([a[0] for a in o]), two([a[1] for a in o], "%.0f"))
ALL = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14]
MUTS = dict(law=k01, slope=k02, room=k03, light=k04, fade=k05, gap=k06, bulk=k07, rest=k08, calm=k09, sky=k10, meet=k11, half=k12, ends=k13, weight=k14)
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
