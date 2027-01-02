"""Item 1067, C: what could keep the hole and position n's plane together. Own code, numbered checks.
   python3.11 -B catch_1067.py --selftest | --mutants | --numbers
Units of a check are told in it. x: pace of n's clocks beside ours (gravity there, over ours, is x^2). r, M: radius and
weight of the README's hole, N bits, five directions. l: how deep gravity reaches. s: depth. c = 1 where nothing is said."""
import math, random, sys
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq, minimize_scalar

C, G, HB, LN2 = 2.99792458e8, 6.6743e-11, 1.054571817e-34, math.log(2)
LP2 = HB * G / C ** 3; ELL = (0.667e-9, 10.607e-6); N0 = 1.4e28; X = math.sqrt(.5)
MUT = None; NOTE = {}; OUT = []
def mut(k): return MUT == k
def near(a, b, t=1e-9): return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)
def two(v, f="%.2g"): return "; ".join(f % q for q in v)
def put(k, what, v, unit, how): OUT.append((k, what, two(v) if isinstance(v, (tuple, list)) else "%.4g" % v, unit, how))

def hole(N, l):
    r = (4 * LN2 * N * LP2 * l / (2 * math.pi ** 2)) ** (1 / 3)
    return r, 3 * math.pi * r * r * C * C / (8 * G * l)                       # m, kg
def sigma(l): return 3 * C ** 4 / (4 * math.pi * G * l * l)                   # J/m^3, the push that fits like sides
def gam(x): return 1 / x
def vel(x): return math.sqrt(1 - x * x)
def dop(x): v = vel(x); return math.sqrt((1 - v) / (1 + v))

def c01():
    "the hole: radius, weight, r/l; and M c^2 = (pi^2/2) r^2 l sigma, so its weight on an even slope M c^2/l is (pi^2/2) r^2 of our plane's push"
    ok = True
    for l in ELL:
        r, M = hole(N0, l); ok &= near(M * C * C, math.pi ** 2 / (2 if not mut("weight") else 4) * r * r * l * sigma(l), 1e-9)
    h = [hole(N0, l) for l in ELL]
    put("c01", "radius of the hole", [q[0] for q in h], "m", "computed"); put("c01", "weight of the hole", [q[1] for q in h], "kg", "computed")
    put("c01", "l over r", [l / q[0] for l, q in zip(ELL, h)], "-", "computed"); put("c01", "beat", [q[0] / C for q in h], "s", "computed")
    put("c01", "what it takes to hold it on an even slope", [q[1] * C * C / l for l, q in zip(ELL, h)], "N", "computed")
    NOTE["c01"] = "r %s m, M %s kg, l/r %s, pull %s N" % (two([q[0] for q in h]), two([q[1] for q in h]), two([l / q[0] for l, q in zip(ELL, h)]), two([q[1] * C * C / l for l, q in zip(ELL, h)]))
    return ok and near(h[0][0], 7.0e-18, .02) and near(h[1][0], 1.76e-16, .02)

def c02():
    "the price: a fall run by numbers on three slopes gives speed sqrt(1-x^2) and motion worth 1/x - 1 of its weight at n, whatever lies between"
    ok = True
    for W, dW in ((lambda s: math.exp(-s), lambda s: -math.exp(-s)), (lambda s: math.exp(-s - .3 * s * s), lambda s: -(1 + .6 * s) * math.exp(-s - .3 * s * s)), (lambda s: 1 / (1 + s * s), lambda s: -2 * s / (1 + s * s) ** 2)):
        # own time u: s'' = -(W'/W)(1 + s'^2) for a thing let go at no speed
        f = lambda u, y: [y[1], -(dW(y[0]) / W(y[0])) * (1 + y[1] ** 2)]
        ev = lambda u, y: W(y[0]) - X
        ev.terminal = True
        q = solve_ivp(f, (0, 50), [1e-3, 0], rtol=1e-11, atol=1e-13, events=ev); g = math.sqrt(1 + q.y[1][-1] ** 2); g0 = W(1e-3)
        ok &= near(g, g0 / X, 1e-7)
    p = (1 / X - 1, 1 - X) if not mut("price") else (1 - X, 1 - X)
    put("c02", "price at half our gravity, in its own weight by n's clocks; by ours", p, "M", "exact"); put("c02", "speed in passing", vel(X), "c", "exact")
    NOTE["c02"] = "1/x - 1 = %.3f by n's clocks, 1 - x = %.3f by ours, speed %.3f" % (p[0], p[1], vel(X)); return ok and near(p[0], .41421, 1e-4) and near(p[1], .29289, 1e-4)

def c03():
    "on an even slope the falling hole is a hole at rest seen in passing (its way lies in one plane through the centre of the flat space of six): it gives off no wave; own time to x is arccos x, to the end pi/2"
    u = np.linspace(0, 1.5, 200); z0 = 1.; t = z0 * np.tan(u); z = z0 / np.cos(u)                       # marks z = l e^(s/l); way z^2 - t^2 = z0^2
    if mut("slope"): z = z0 * (1 + .5 * t * t)
    X6 = np.stack([(z * z - t * t + 1) / (2 * z), t / z, (z * z - t * t - 1) / (2 * z)])                 # one cut of the flat space of six; signs (-,-,+)
    sv = np.linalg.svd(X6, compute_uv=False); q = -X6[0] ** 2 - X6[1] ** 2 + X6[2] ** 2
    own = [l / C * math.acos(X) for l in ELL]; end = [l / C * math.pi / 2 for l in ELL]; need = [4e18 * hole(N0, l)[0] / C for l in ELL]
    put("c03", "own time of the fall to x = 0.71; to the end", own + end, "s", "exact"); put("c03", "the quickest leaving, 4e18 beats", need, "s", "record")
    NOTE["c03"] = "third singular value %.0e; own time %s s, to the end %s s; quickest leaving %s s" % (sv[2] / sv[0], two(own), two(end), two(need))
    return sv[2] / sv[0] < 1e-10 and np.allclose(q, -1) and all(e < 1e-4 * n for e, n in zip(end, need))

def c04():
    "nothing that flies off free can stop it: 20,000 drawings of up to five things thrown off; at rest beside n at most D = sqrt((1-v)/(1+v)) of its weight is left, never all of it"
    rnd = random.Random(7); best = 0.; x = X; D = dop(x); g, p = gam(x), gam(x) * vel(x)
    for _ in range(20000):
        k = rnd.randint(1, 5); w = [rnd.random() ** 3 for _ in range(k)]; K = np.zeros(3)
        for a in w:
            m = rnd.choice((0, 0, rnd.random())) * a; th = math.acos(1 - 2 * rnd.random() ** rnd.choice((1, 4)) * 1); q = a
            K += np.array([math.sqrt(m * m + q * q) if not mut("tachyon") else .5 * q, q * math.cos(th), q * math.sin(th)])
        if K[1] <= 0: continue
        K *= p / K[1]; left = g - K[0]                                                                 # all the push handed over along the way
        best = max(best, left)
    put("c04", "most of its weight that is left at rest if it is stopped by throwing things off", D, "M", "exact")
    NOTE["c04"] = "most left in the drawings %.4f, the law's %.4f" % (best, D); return .9 * D < best <= D + 1e-12 and near(D, math.sqrt(2) - 1, 1e-12) and D < 1

def least(x): return 1 - dop(x)
def c05():
    "so something has to weigh there beforehand: at least 1 - D of the hole's own weight (0.59 at half our gravity), however it is used; drawings with such a thing never do with less"
    rnd = random.Random(8); lo = 9.
    for _ in range(40000):
        x = X; m = rnd.random() * 2; Mf = 1 + rnd.random() ** 3; K0 = gam(x) + m - Mf; Kp = gam(x) * vel(x)
        if K0 >= (Kp if not mut("causal") else .5 * Kp): lo = min(lo, m)
    t = [(x, least(x)) for x in (.999, .9, X, .5, .1, math.exp(-50))]
    put("c05", "least weight that has to lie there beforehand, at x = 0.9; 0.71; 0.5; 0.1", [least(q) for q in (.9, X, .5, .1)], "M", "exact")
    NOTE["c05"] = "least in the drawings %.3f; law %s" % (lo, ", ".join("%.2g: %.3f" % q for q in t)); return 0 <= lo - least(X) < .03 and all(a[1] < b[1] + 1e-15 for a, b in zip(t, t[1:])) and least(math.exp(-50)) <= 1

def c06():
    "n's bare plane, with a push like ours, weighs that much only within 400; 3,500 radii, so for that many beats it can't stop it; the hole is 210; 1,800 radii past the plane by then at the least"
    o = []
    for l in ELL:
        r, M = hole(N0, l); a = 3 * math.pi / 8 * l / r; R = (least(X) * a) ** (1 / 3)
        if mut("reach"): R = 1.
        chk = 4 / 3 * math.pi * (R * r) ** 3 * sigma(l) / (M * C * C)
        way = quad(lambda t: math.tanh(-math.log(dop(X) + t ** 3 / a)), 0, R)[0]; o.append((R, way, chk, (least(X)) ** .25 * math.sqrt(l / r), 4 / 3 * math.pi * r ** 3 * sigma(l) / (M * C * C)))
    put("c06", "reach within which n's bare plane weighs enough", [q[0] for q in o], "r", "exact (flat room, a push like ours)"); put("c06", "how far past the plane the hole is by then, at least", [q[1] for q in o], "r", "computed")
    put("c06", "the same reach for stuff as dense as what bends the bulk", [q[3] for q in o], "r", "computed"); put("c06", "what the plane's push within one radius weighs", [q[4] for q in o], "M", "computed")
    NOTE["c06"] = "reach %s r, way %s r, bulk's density %s r, within one r %s M" % (two([q[0] for q in o], "%.0f"), two([q[1] for q in o], "%.0f"), two([q[3] for q in o], "%.0f"), two([q[4] for q in o]))
    return all(near(q[2], least(X), 1e-9) and 100 < q[1] < q[0] for q in o)

def c07():
    "the energy is never the trouble: a hole that swallows its own fall stands at n with 1/x of its weight and room for N x^(-3/2) bits, 1.68 N; nothing is left over"
    M1 = 1 / X; room = M1 ** 1.5; out = 1 - X * M1                       # by our clocks: what has to go elsewhere
    if mut("swallow"): out = 1 - X
    put("c07", "room of a hole that swallowed its own fall", room, "N", "exact"); NOTE["c07"] = "room %.2f N, left over %.1e" % (room, out); return near(room, 2 ** .75, 1e-12) and abs(out) < 1e-12

def tube(P):
    "pull of a round tube of our plane with P lines in it (in r^2), plain light, in M/l; and its width"
    q = minimize_scalar(lambda R: R * R * (1 + P * P / (2 * R ** 4)), bounds=(1e-3, 5), method="bounded", options={"xatol": 1e-10}); return 4 * math.pi * q.fun / (math.pi ** 2 / 2), q.x
def c08():
    "the one rope known law has is our own plane, drawn out by the hole's net lines: it pulls with 3.60 P/r^2 of the hole's weight on the slope, at any length; it bears the hole from P = 0.278 r^2 on, 3.9e8; 1.5e7 lines"
    a = [tube(P) for P in (.05, .1, .278, .5)]; fit = math.pi / (8 * math.sqrt(2)) if not mut("tube") else math.pi / 8
    ok = all(near(t[0], 8 * math.sqrt(2) / math.pi * P, 1e-6) and near(t[1] ** 2, P / math.sqrt(2), 1e-4) for t, P in zip(a, (.05, .1, .278, .5))) and near(tube(fit)[0], 1, 1e-6)
    lines = [fit * u for u in (1.4e9, 5.4e7)]; put("c08", "net lines at which the tube of our plane bears the hole at every depth", lines, "-", "exact law; the unit of lines: record"); put("c08", "the same, in r^2", fit, "r^2", "exact"); put("c08", "width of that tube", tube(fit)[1], "r", "exact")
    NOTE["c08"] = "fit %.4f r^2 = %s lines, tube %.2f r wide (radius)" % (fit, two(lines), tube(fit)[1]); return ok

def c09():
    "a pull that is alike at every length has no steady place: on an even slope all places balance at once or none; where the slope steepens inward, as with nothing below nought, the one place is a hilltop; what it takes up at the fit is just the price"
    s = np.linspace(0, 2, 4001); W = np.exp(-s); ok = True
    for T in (.5, .9, 1.1):
        E = W + T * np.concatenate([[0], np.cumsum((W[1:] + W[:-1]) / 2 * np.diff(s))]); d = np.diff(E); ok &= bool(np.all(d < 0) if T < 1 else np.all(d > 0))
    E = W + np.concatenate([[0], np.cumsum((W[1:] + W[:-1]) / 2 * np.diff(s))]); ok &= bool(np.ptp(E) < 1e-6)
    sgn = 1 if not mut("steep") else -1
    k = 1 + sgn * .3 * s; W2 = np.exp(-(s + sgn * .15 * s * s)); T = 1.2 if sgn > 0 else .8
    E2 = W2 + T * np.concatenate([[0], np.cumsum((W2[1:] + W2[:-1]) / 2 * np.diff(s))]); i = int(np.argmin(abs(k - T))); hill = E2[i] > E2[i - 400] and E2[i] > E2[i + 400]
    stored = quad(lambda q: math.exp(-q), 0, -math.log(X))[0]; ok &= near(stored, 1 - X, 1e-9)
    put("c09", "energy in the stretched rope at the fit, by our clocks", stored, "M", "exact"); NOTE["c09"] = "even slope: none or all; steepening slope: hilltop %s; stored %.3f M" % (hill, stored); return ok and bool(hill)

def arrive(x, tau): return .5 * (6 * math.log(1 / x)) ** (2 / 3) * tau ** (-1 / 3)        # tau in l/c: time in which the hole would gain its own weight
def c10():
    "fed slowly the hole slips off by itself, just when its weight passes the rope's pull, and arrives slowly: v = (6 ln 1/x)^(2/3)/2 (l/c tau)^(1/3)"
    ok = True
    for tau in (1e4, 1e6):
        f = lambda t, y: [y[1], t / tau]; ev = lambda t, y: y[0] - math.log(1 / X); ev.terminal = True
        q = solve_ivp(f, (0, 1e6), [0, 0], events=ev, rtol=1e-10, atol=1e-14); ok &= near(q.y[1][-1], arrive(X, tau) * (1 if not mut("feed") else 2), 1e-5)
    o = []
    for l in ELL:
        r, M = hole(N0, l); vc = math.sqrt(r / l); t = brentq(lambda lg: arrive(X, 10 ** lg) - vc, 0, 30); o.append(10 ** t * l / C)
    v = [arrive(X, q * C / l) * C for q, l in zip((12e-3, 2.4), ELL)]
    put("c10", "slowest feeding time (own weight gained in) that n's lines can still catch", o, "s", "estimate"); put("c10", "speed in arriving if the last of it is fed at the pace of the charge write (12 ms; 2.4 s)", v, "m/s", "estimate")
    NOTE["c10"] = "least time %s s; at 12 ms; 2.4 s it arrives with %s m/s" % (two(o), two(v)); return ok

def c19():
    "the pull asked of a rope: 1.6e28; 3.9e22 N, one thread of scale 1.4e11; 2.2e8 GeV, or 2e14; 5e8 threads of 10 TeV; a rope that weighs w times its pull grows at its top by x^(1-w): no stuff we know (w over 1e9) can"
    o = []
    for l in ELL:
        r, M = hole(N0, l); F = M * C * C / l; one = math.sqrt(F * HB * C) / 1.602176634e-10; th = (1e13 * 1.602176634e-19) ** 2 / (HB * C); o.append((F, one, F / th))
    w = 1e9; top = (w - 1) * math.log(1 / X) / math.log(10) * (1 if not mut("rope") else 0)
    put("c19", "scale of one thread that bears it", [q[1] for q in o], "GeV", "computed"); put("c19", "threads of 10 TeV that bear it", [q[2] for q in o], "-", "computed")
    NOTE["c19"] = "%s N; %s GeV; %s threads; top pull 10^%.0e times" % (two([q[0] for q in o]), two([q[1] for q in o]), two([q[2] for q in o]), top); return near(o[0][1], 1.4e11, .05) and near(o[1][1], 2.2e8, .05) and top > 1e7

def c20():
    "second road to 4 and 5, in the frame of all together: hole and thing have a rest weight W^2 = 1 + m^2 + 2 g m; at rest beside n with weight 1 the rest carries W^2 + 1 - 2(g + m) >= 0, so m^2 >= 2 m(1 - g) + 2(g - 1), which for what is thrown straight ahead is m >= 1 - D"
    ok = True
    for x in (.95, X, .4, .1):
        g, p = 1 / x, math.sqrt(1 - x * x) / x; f = lambda m: (g + m - 1) ** 2 - p * p; m = brentq(f, 0, 2); ok &= near(m, least(x), 1e-9); W2 = 1 + m * m + 2 * g * m
        ok &= abs(W2 + 1 - 2 * (g + m) * (1 if not mut("frame") else 2)) < 1e-9 and f(0) < 0
    NOTE["c20"] = "agrees at four places; with nothing there the rest weight squared of what flies off would be 2(1 - 1/x), below nought"; return ok

def left(x, m):
    "least speed that is left, over c, if something of weight m (in M) takes part: e^-(rapidity) grows by m at the most"
    q = dop(x) + m; return (1 - q * q) / (1 + q * q) if q < 1 else 0.
def c21():
    "the law in one line: with something of weight m in reach the hole keeps at least v = (1 - (D+m)^2)/(1 + (D+m)^2). So whatever n's bare plane does while the hole is in it, it takes off at most 90; 0.14 m/s, and 0.71 c asks 2e6; 2e9 passes at the least"
    rnd = random.Random(9); ok = near(left(X, 0), vel(X), 1e-12) and left(X, least(X)) < 1e-12
    for _ in range(20000):                                                # drawings: hole may gain weight, the thing may fly off or not
        m = rnd.random(); g, p = gam(X), gam(X) * vel(X); Mh = 1 + rnd.random() ** 4; ph = rnd.random() * p; Eh = math.hypot(Mh, ph); K0, Kp = g + m - Eh, p - ph
        if K0 >= (Kp if not mut("keeps") else .3 * Kp): ok &= ph / Eh >= left(X, m) - 1e-12
    o = []
    for l in ELL:
        r, M = hole(N0, l); m = 4 / 3 * math.pi * (3 * r) ** 3 * sigma(l) / (M * C * C); d = (vel(X) - left(X, m)) * C; o.append((d, vel(X) * C / d))      # two beats of n's clocks from the first touch: light comes from within 3 r
    put("c21", "most that n's bare plane, with a push like ours, can take off while the hole is in it", [q[0] for q in o], "m/s", "exact cap (flat room); record's estimate 27; 0.04"); put("c21", "so the least number of passes", [q[1] for q in o], "-", "exact cap")
    NOTE["c21"] = "cap %s m/s; passes %s" % (two([q[0] for q in o]), two([q[1] for q in o])); return ok and 27 < o[0][0] < 100 and .04 < o[1][0] < .2

def c22():
    "nothing has to fall: if n's plane is a half plane beside the hole when our side lets go, it flies off with 2 c^2/l (record) and takes the hole along from 0.56 r^2 of net lines of its own on, 7.8e8; 3.0e7; it bears up to some 1.0 to 1.4 r^2"
    P = brentq(lambda q: tube(q)[0] - (2 if not mut("along") else .25), 1e-3, 3); n = [P * u for u in (1.4e9, 5.4e7)]
    put("c22", "net lines of n's own with which its half plane takes the hole along", n, "-", "estimate; 2 c^2/l and the unit: record"); NOTE["c22"] = "%.3f r^2, %s lines" % (P, two(n)); return .27 < P < 1. and near(P, math.pi / (4 * math.sqrt(2)), 1e-5)

def c11():
    "n's own lines, as long as they only run through: a hold that lets go within a radius catches what comes slower than about c sqrt(r/l); in free fall that is an n within half a radius of our plane in depth"
    o = []
    for l in ELL:
        r, M = hole(N0, l); vc = math.sqrt(r / l); x = math.sqrt(1 - vc * vc); y = -l * math.log1p(-(vc * vc) / 2) / r if not mut("catch") else 1e3; o.append((vc * C, 1 - (1 - vc * vc), vc * vc, y))
    put("c11", "fastest that n's lines can catch", [q[0] for q in o], "m/s", "estimate; record has 4e4; 2e3 for the fewest lines"); put("c11", "so n's gravity may differ from ours by at most", [q[2] for q in o], "-", "estimate"); put("c11", "which is a depth of", [q[3] for q in o], "r", "estimate")
    NOTE["c11"] = "%s m/s; gravity alike to %s; depth %s r; against 7e-11 m/s" % (two([q[0] for q in o]), two([q[2] for q in o]), two([q[3] for q in o])); return all(near(q[3], .5, .01) for q in o) and near(o[0][0], 4e4, .5) and near(o[1][0], 2e3, .5)

def c12():
    "many passes end at the lowest place, and a plane with a push of its own is never that: the hollows lie beside it, q l off for a push q of ours in a valley as bent as 1/l; within a radius only if q < r/l"
    ok = True
    for q in (.5, .1, .01):
        s = np.linspace(-1.5, 1.5, 300001); lnW = s * s / 2 - q * abs(s) * (1 if not mut("push") else -1); i = int(np.argmin(lnW)); ok &= near(abs(s[i]), q, 2e-3) and lnW[i] < lnW[len(s) // 2]
    qmax = [hole(N0, l)[0] / l for l in ELL]; put("c12", "most push n's plane may have, over ours, to be the lowest place itself", qmax, "-", "estimate"); NOTE["c12"] = "hollows at q l; push under %s of ours" % two(qmax); return ok

def c13():
    "and the friction: waves of gravity take some 2e-13; 5e-19 of its weight a fast crossing (the scalar stand-in of 1512.04607, eq. 5.11, with gravity's own strength put in); to end within a radius takes 8e-4 s; 5e6 s by waves, against a leaving of 9e-8; 2e-6 s by lines, 90; 2e3 s by free waves"
    o = []
    for l in ELL:
        r, M = hole(N0, l); e = r / l; loss = 144 * 6 * math.pi ** 2 * e * e * gam(X) ** 3 * math.log(1 / e) / (32 * math.pi ** 2)   # theirs: kappa^2 = 16 pi G5; kappa^2 x push = 12/l, kappa^2 M = 6 pi^2 r^2, energy gamma M
        if mut("friction"): loss = 1e-3
        slow = 16 / math.pi * e; t = math.pi * l / C * math.log(1 / e) / loss; free = .28 * N0 * r / C; o.append((loss, slow, t, free, 4e18 * r / C))
    for j, w, u in ((0, "weight lost to waves in a crossing", "M"), (1, "speed lost to a push like ours in a slow crossing", "c"), (2, "time to come to rest within a radius, by waves alone", "s"), (3, "leaving by free waves, 0.28 N beats", "s")): put("c13", w, [q[j] for q in o], u, "estimate" if j != 3 else "record's law")
    NOTE["c13"] = "; ".join("%.0e a pass, rest after %.0e s, leaving %.0e to %.0e s" % (q[0], q[2], q[4], q[3]) for q in o); return o[0][2] < o[0][3] and o[1][2] > 1e3 * o[1][3] and o[0][2] > 1e3 * o[0][4]

def wait(x, e, k=1.):
    "least weight (in M) of a hole that waits on n's plane, held there by lines, so that what falls into it stays: momentum kept, speed after under k sqrt(r'/l)"
    g, p = 1 / x, math.sqrt(1 - x * x) / x
    def f(lg):
        m = 10 ** lg; E = g + m; M1 = math.sqrt(E * E - p * p); return p / E - k * math.sqrt(math.sqrt(M1) * e)
    return 10 ** brentq(f, -6, 40)
def c14():
    "a hole that waits at n takes it all up: 1,600; 21,000 times as heavy as the README's is enough at half our gravity; (p^2 l/r)^(2/5); it is 39; 140 r wide, and by so much the fall may miss sideways"
    o = []
    for l in ELL:
        r, M = hole(N0, l); m = wait(X, r / l) if not mut("waiter") else 1.; o.append((m, m * M, math.sqrt(m), m * M * C * C, wait(.95, r / l), wait(.1, r / l), (l / r) ** .4, math.sqrt(m) * r))
    for j, w, u in ((0, "least weight of a hole that waits at n", "M"), (1, "the same", "kg"), (2, "its radius", "r"), (3, "its energy by n's clocks", "J"), (4, "least weight at gravity 0.9 of ours", "M"), (5, "least weight at gravity 0.01 of ours", "M")): put("c14", w, [q[j] for q in o], u, "estimate (the hold's strength); the book exact")
    put("c14", "its own life by free waves, 0.28 N beats of its own", [.28 * N0 * q[0] ** 2 * hole(N0, l)[0] / C for q, l in zip(o, ELL)], "s", "record's law")
    NOTE["c14"] = "%s M, %s kg, %s r wide, at 0.9: %s, at 0.01: %s" % tuple(two([q[j] for q in o]) for j in (0, 1, 2, 4, 5)); return all(near(q[0], q[6], .02) for q in o) and 1e3 < o[0][0] < 2e3 and 1e4 < o[1][0] < 3e4 and near(wait(X, 1e-9) / wait(X, 1e-8), 10 ** .4, .02)

def c15():
    "only passing: n's plane is in the hole for 2/v of its beats, 2.8 at half our gravity; of a body's README at most 6 in ten million gets out meanwhile. 1000's quick README is out in 2.1 to 6.6: there passing is enough from gravity 0.09; 0.91 of ours on"
    beats = 2 / vel(X); g, L = 106.75, 65; most = (.26 * g * L) ** .25 * N0 ** -.25; xs = [math.sqrt(1 - (2 / T) ** 2) for T in (2.1, 6.6)]
    if mut("pass"): xs = [1 - x for x in xs]
    gs = [x * x for x in xs]; r0 = [hole(N0, l)[0] * N0 ** (1 / 9) for l in ELL]; tim = [l * math.acos(X) / r for l, r in zip(ELL, r0)]
    put("c15", "own beats with n's plane in it, in passing", beats, "-", "exact"); put("c15", "most of a body's README that a white face lets out", most, "N", "record's law"); put("c15", "gravity at n from which 1000's quick README (2.1; 6.6 beats) is out in one pass", gs, "of ours", "exact, on the record's beats")
    put("c15", "beats of that wide hole's own till it is there: so finely the turn has to be timed", tim, "-", "exact"); NOTE["c15"] = "%.2f beats; %.1e; gravity %s; 1 in %s" % (beats, most, two(gs), two(tim)); return near(beats, 2.828, 1e-3) and most < 3e-6 and gs[0] < .1 and .9 < gs[1] < .92

def c16():
    "one sentence holds both halves: what leaves after the write leaves on n's plane. Counted: here + bulk + n = all, and n = all just if here = 0 and bulk = 0; staying alone, or letting go alone, isn't enough"
    ok = True; a = b = 0
    for h in range(5):
        for k in range(5):
            for n in range(5):
                al = h + k + n; one = (n == al) if not mut("halves") else (h == 0); ok &= one == (h == 0 and k == 0); a += h == 0 and k > 0; b += k == 0 and h > 0
    NOTE["c16"] = "%d ways let go and land elsewhere, %d stay and glow here" % (a, b); return ok and a > 0 and b > 0

def c17():
    "what n lacks if the hole leaves it with w of its weight left: w^(3/2) of the bits; 0.35 at a half, a third of them from 0.48 on, 1 in 1,000 at 1 in 100"
    f = lambda w: w ** (1.5 if not mut("lack") else 1.); put("c17", "share of the bits still inside at 0.9; 0.5; 0.1; 0.01 of its weight", [f(w) for w in (.9, .5, .1, .01)], "-", "exact (room)")
    NOTE["c17"] = two([f(w) for w in (.9, .5, .1, .01)]); return near(f(.5), .35355, 1e-4) and near(f(.01), 1e-3, 1e-6)

def c18():
    "after the rope has brought it: as the hole glows its weight falls and the rope wins; with a hold of h times its first weight on the slope it is pulled off n's plane at 1/(1+h) of its weight, with (1+h)^(-3/2) of the bits inside: 1 in 10 at the best hold (3.6)"
    h = 8 * math.sqrt(2) / math.pi; w = 1 / (1 + h); b = w ** 1.5
    if mut("lift"): b = 0
    put("c18", "bits still inside when a rope that isn't let go lifts it off n's plane, at the best hold", b, "N", "estimate"); NOTE["c18"] = "lifted at %.2f of its weight with %.2f of the bits" % (w, b); return near(h, 3.601, 1e-3) and .05 < b < .2

ALL = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13, c14, c15, c16, c17, c18, c19, c20, c21, c22]
MUTS = {"weight": c01, "price": c02, "slope": c03, "tachyon": c04, "causal": c05, "reach": c06, "swallow": c07, "tube": c08, "steep": c09, "feed": c10, "catch": c11, "push": c12, "friction": c13, "waiter": c14, "pass": c15, "halves": c16, "lack": c17, "lift": c18, "rope": c19, "frame": c20, "keeps": c21, "along": c22}
def main(a):
    global MUT
    if "--mutants" in a:
        bad = 0
        for k, f in MUTS.items():
            MUT = k
            try: r = f()
            except Exception: r = False
            bad += bool(r); print("%-9s %s" % (k, "MISSED" if r else "caught"))
        print("%d of %d broken copies caught" % (len(MUTS) - bad, len(MUTS))); return bad
    good = 0
    for f in ALL:
        r = f(); good += bool(r); print("%s %s | %s\n      %s" % ("ok  " if r else "FAIL", f.__name__, f.__doc__, NOTE.get(f.__name__, "")))
    print("%d of %d" % (good, len(ALL)))
    if "--numbers" in a:
        for q in OUT: print("\t".join(q))
    return good != len(ALL)
if __name__ == "__main__": sys.exit(1 if main(sys.argv[1:]) else 0)
