"""Item 1068, G: what makes n's plane take hold of the README's hole, how hard, how long. Own code, numbered checks.
   python3.11 -B grip_1068.py --selftest | --mutants | --numbers
c = 1, l = 1, hole's weight M = 1 where nothing is said; x: pace of n's clocks beside ours; k: how much steeper the slope
is beyond n's plane than between us and it; F: pull in M c^2/l; q: push of n's plane over ours; g0 = 1/x: the hole's
whole energy over its weight as it goes by, by n's clocks; p0 = sqrt(g0^2 - 1). First number 0.667 nm, second 10.607 um."""
import math, random, sys
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq

C, G, HB, QE, EPS = 2.99792458e8, 6.6743e-11, 1.054571817e-34, 1.602176634e-19, 8.8541878128e-12
MU = 1 / (EPS * C * C); LP2 = HB * G / C ** 3; AL = QE ** 2 / (4 * math.pi * EPS * HB * C); ALB = 1 / 126.            # record: light's strength in such fields
ELL = (0.667e-9, 10.607e-6); N0 = 1.4e28; X = math.sqrt(.5); GEV = QE * 1e9
MUT = None; NOTE = {}; OUT = []
def mut(k): return MUT == k
def near(a, b, t=1e-9): return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)
def two(v, f="%.2g"): return "; ".join(f % q for q in v)
def put(k, what, v, unit, how): OUT.append((k, what, two(v) if isinstance(v, (tuple, list)) else "%.4g" % v, unit, how))

def hole(l, N=N0):
    r = (4 * math.log(2) * N * LP2 * l / (2 * math.pi ** 2)) ** (1 / 3); return r, 3 * math.pi * r * r * C * C / (8 * G * l)
def sigma(l): return 3 * C ** 4 / (4 * math.pi * G * l * l)
def one_line(l, q=1., al=ALB):
    "pull of one of n's lines that ends in the hole, N: least of push x area + lines' energy over every width; plain light"
    flux = 2 * math.pi * HB / QE * math.sqrt(AL / al); return flux * math.sqrt(2 * q * sigma(l) / MU)            # the charge's own strength runs, h/e shrinks with it
def lines(l, F, q=1.): r, M = hole(l); return F * M * C * C / l / one_line(l, q)

def g01():
    "the hole, its weight on the slope, and how many of n's lines have to end in it to bear that weight once: 3.9e8; 1.5e7 (C and the record have the same by r^2)"
    h = [hole(l) for l in ELL]; w = [M * C * C / l for l, (r, M) in zip(ELL, h)]; n = [lines(l, 1.) for l in ELL]; rec = [math.pi / (8 * math.sqrt(2)) * u for u in (1.4e9, 5.4e7)]
    if mut("flux"): n = [a * 2 for a in n]
    put("g01", "radius; radius over l", [a[0] for a in h] + [a[0] / l for a, l in zip(h, ELL)], "m; -", "computed"); put("g01", "weight on a slope of l, held still", w, "N", "computed")
    put("g01", "pull of one line of n's that ends in the hole", [one_line(l) for l in ELL], "N", "exact for plain light; push like ours"); put("g01", "such lines that bear the hole once", n, "-", "the same")
    NOTE["g01"] = "r %s m, %s N, a line %s N, lines %s" % (two([a[0] for a in h]), two(w), two([one_line(l) for l in ELL]), two(n)); return all(near(a, b, .05) for a, b in zip(n, rec))

def stop(F, x, k=1.):
    "depth past n's plane in l, and n's clocks in l/c, for an even pull F on a slope k times as steep as ours"
    g0 = 1 / x; f = F / k
    if f <= g0: return None
    return math.log((f - 1) / (f - g0)) / k, math.sqrt(g0 * g0 - 1) / (F - k * g0)
def run(F, x, k=1., T=400.):
    "the same by numbers: s'' = k (1 + s'^2) - F sqrt(1 + s'^2) by the hole's own clock; n's clock beside it"
    ev = lambda t, y: y[1]; ev.terminal = True; ev.direction = -1; deep = lambda t, y: y[0] - 30; deep.terminal = True; g = lambda u: math.sqrt(1 + u * u)
    a = solve_ivp(lambda t, y: [y[1], k * (1 + y[1] ** 2) - F * g(y[1]), g(y[1]) * math.exp(k * y[0])], (0, T), [0, math.sqrt(1 / x ** 2 - 1), 0], rtol=1e-11, atol=1e-13, events=(ev, deep)); return len(a.t_events[0]) > 0, a.y[0][-1], a.y[2][-1], a
def g02():
    "the law of the hold, even pull: it stops just if the pull over the slope's weight is over 1/x; how deep: ln[(f-1)/(f-1/x)]; when by n's clocks: p0/(F - k/x)"
    ok = True
    for x in (.95, X, .4, .1):
        for k in (1., 3.):
            for m in (1.05, 1.5, 2, 5):
                F = m * k / x; s = stop(F if not mut("law") else F * 1.1, x, k); r = run(F, x, k); ok &= r[0] and near(r[1], s[0], 1e-6) and near(r[2], s[1], 1e-6)
            ok &= not run(.98 * k / x, x, k)[0]
    t = [(m, stop(m / X, X)) for m in (1.05, 1.5, 2, 4)]; put("g02", "depth past n's plane at 1.05; 1.5; 2; 4 times the least pull, half our gravity", [a[1][0] for a in t], "l", "exact"); put("g02", "n's clocks till it stops, the same", [a[1][1] for a in t], "l/c", "exact")
    put("g02", "n's clocks till it stops, at twice the least pull", [stop(2 / X, X)[1] * l / C for l in ELL], "s", "exact"); put("g02", "the same in beats", [stop(2 / X, X)[1] * l / hole(l)[0] for l in ELL], "beats", "exact")
    NOTE["g02"] = ", ".join("%.3g: %.3f l, %.3f l/c" % (m, a[0], a[1]) for m, a in t); return ok

def g03():
    "why so simple: by n's clocks the hole's push falls evenly, by (F - k/x) a unit of time, whatever the depth; so it comes back to n's plane as fast as it went, and the swing out on our side is shorter"
    F, x = 2.5, X; a = run(F, x)[3]; p = a.y[1]; t = a.y[2]; slope = np.polyfit(t, p, 1); ok = np.max(abs(np.polyval(slope, t) - p)) < 1e-6 and near(slope[0], -(F - (1 / x if not mut("even") else 1.)), 1e-6)
    top = (1 + F * x) / (1 + F); ev = lambda u, y: y[1]; ev.terminal = True; ev.direction = -1
    b = solve_ivp(lambda u, y: [y[1], -(1 + y[1] ** 2) - F * math.sqrt(1 + y[1] ** 2)], (0, 99), [0, math.sqrt(1 / x ** 2 - 1)], rtol=1e-11, atol=1e-13, events=ev); up = b.y[0][-1]; ok &= near(x * math.exp(up), top, 1e-7)
    put("g03", "swing out on our side at twice the least pull", math.log((1 + 2) / (1 + 2 / X) / X), "l", "exact"); NOTE["g03"] = "slope %.6f; out on our side %.3f l, pace %.3f" % (slope[0], up, top); return ok and top < 1

def g04():
    "any slope, any pull: it stops where pace + pull gathered along the way (each step times its pace) comes to one; on an even slope the e-fold mean of the pull has to be over 1/x. Three slopes and pulls that grow, wane, or break off"
    ok = True; o = []
    for W, dl, F in ((lambda s: math.exp(-s), lambda s: 1., lambda s: 2.2 * s), (lambda s: math.exp(-s - .2 * s * s), lambda s: 1 + .4 * s, lambda s: 3 * math.exp(-s / 2)), (lambda s: 1 / (1 + s) ** 2, lambda s: 2 / (1 + s), lambda s: 2.5 if s < 3 else 0.)):
        H = lambda s: X * W(s) + X * quad(lambda u: F(u) * W(u), 0, s, limit=200)[0] - 1 if not mut("gather") else X * W(s) + X * quad(F, 0, s, limit=200)[0] - 1
        s1 = brentq(H, 1e-6, 3); ev = lambda t, y: y[1]; ev.terminal = True; ev.direction = -1
        a = solve_ivp(lambda t, y: [y[1], dl(y[0]) * (1 + y[1] ** 2) - F(y[0]) * math.sqrt(1 + y[1] ** 2)], (0, 50), [0, 1.], rtol=1e-11, atol=1e-13, events=ev); ok &= near(a.y[0][-1], s1, 1e-5); o.append(s1)
    late = [math.exp(d) / X for d in (.1, .5, 1, 2)]; put("g04", "least pull if n's lines take hold only 0.1; 0.5; 1; 2 l past its plane", late, "times the hole's weight there", "exact")
    spring = brentq(lambda a: quad(lambda s: a * s * math.exp(-s), 0, 60)[0] - 1 / X, .1, 5); ok &= near(spring, 1 / X, 1e-6)
    NOTE["g04"] = "stops at %s l; taking hold late: %s" % (two(o), two(late)); return ok

def g05():
    "what the hole swallows at n makes it harder, not easier: with something of weight m at rest there the least pull is 1/x + m: the whole energy that goes by. 2,000 drawings"
    rnd = random.Random(3); ok = True
    for _ in range(2000):
        x = rnd.uniform(.05, .99); m = rnd.random() * 3; E = 1 / x + m; p = math.sqrt(1 / x ** 2 - 1); M1 = math.sqrt(E * E - p * p); g1 = E / M1; need = M1 * g1 if not mut("swallow") else M1; ok &= near(need, 1 / x + m, 1e-9) and M1 > 1
    put("g05", "least pull with something of weight 0; 0.5; 1 swallowed there, half our gravity", [1 / X + m for m in (0, .5, 1)], "M c^2/l", "exact"); NOTE["g05"] = "pull x l > all the energy that goes by, by n's clocks"; return ok

def g06():
    "the tie: a tube of n's plane with lines that end in the hole. Any width, any shape across: weight a length >= lines x one line's pull (two things whose product is fixed). Its width 0.44 sqrt(F) r; held by shapes that stand, its pull is that to 1 in 1,000 from some 4 widths on"
    P = .2777; V = lambda R: R * R + P * P / (2 * R * R); V0 = math.sqrt(2) * P; rho = math.sqrt(P / math.sqrt(2)); ok = all(V(R) >= V0 - 1e-12 for R in np.linspace(.05, 4, 500)) and near(V(rho), V0, 1e-12)
    hold = 4 * math.pi * V0 / (math.pi ** 2 / 2); ok &= near(hold if not mut("tube") else hold / 2, 1, 1e-3) and near(rho, math.sqrt(math.pi / 16), 1e-3)
    def length(d): c = V0 * (1 - d); return quad(lambda u: math.exp(u) / math.sqrt((V(math.exp(u)) / c) ** 2 - 1), math.log(rho / 1.5), 8, limit=900, points=[math.log(rho)])[0] / rho
    L = [length(10 ** -j) for j in (1, 2, 3, 4)]; ok &= all(b > a for a, b in zip(L, L[1:])) and L[2] < 6
    put("g06", "width (radius) of the tie for a pull of 1; 1.41; 2.83 weights, push like ours", [math.sqrt(math.pi / 16 * f) for f in (1, 1 / X, 2 / X)], "r", "exact, plain light"); put("g06", "lengths at which the pull is within 1 in 10; 100; 1,000; 10,000 of its full", L, "widths of the tie", "computed")
    NOTE["g06"] = "width %.4f r, lengths %s widths" % (rho, two(L)); return ok

def g07():
    "n's plane alone: a tube as wide as the hole pulls 2.55 times its weight if n is a top, which would do down to gravity 0.15; on our slope 2.55 q/(1 + 2q), 0.85 for a push like ours and never over 1.27, too little at half our gravity. And it shuts after 1.311 beats of n's clocks however fast the hole goes, and takes off 3.3 r/l of c at the most, where 1 is asked"
    a = solve_ivp(lambda t, y: [-math.sqrt(max(1 - y[0] ** 4, 0))], (0, 2), [1 - 1e-9], rtol=1e-11, atol=1e-13, events=type("E", (), {"terminal": True, "__call__": lambda s, t, y: y[0] - 1e-6})()); shut = math.gamma(.25) ** 2 / (4 * math.sqrt(2 * math.pi))
    ok = near(a.t[-1], shut, 2e-4) and near(shut, quad(lambda u: 1 / math.sqrt(1 - u ** 4), 0, 1)[0], 1e-6); pull = 8 / math.pi
    if mut("shut"): shut = 1e9
    got = [pull * shut * hole(l)[0] / l for l in ELL]; put("g07", "pull of a bare tube as wide as the hole", pull, "M c^2/l", "exact; record FIELD-742 the same"); put("g07", "the same on our slope, push like ours; however strong the push", [pull / 3, pull / 2], "weights on the slope", "exact"); put("g07", "it shuts after", shut, "beats, n's clocks", "exact (thin plane, let go at rest)")
    put("g07", "most it takes off the hole's speed", [g * C for g in got], "m/s", "cap; record 16 to 27; 0.03 to 0.04"); put("g07", "so the hold is too short by", [1 / g for g in got], "times", "cap"); put("g07", "gravity at n down to which its pull alone would do, a top", (1 / pull) ** 2, "of ours", "exact, if it stayed open")
    ok &= pull / 2 < 1 / X < pull; e = [1 / (pull * shut), 1 / 7.]; lo = [math.sqrt(4 * math.log(2) * N0 * LP2 / (2 * math.pi ** 2) / b ** 3) for b in e]; put("g07", "depth of gravity l at which n's plane alone might catch it", lo, "m", "estimate; WORLD (in and out far wider than the hole) shuts it out")
    NOTE["g07"] = "pull %.3f, shuts at %.4f, takes %s m/s, short by %s; l under %s m" % (pull, shut, two([g * C for g in got]), two([1 / g for g in got]), two(lo)); return ok and all(g < 1e-6 for g in got)

def g08():
    "lines that only run through: along a tube a field with as many in as out fades as e^(-1.41 z/width), so past some widths nothing holds the tube open; only the net count is the same at every length"
    n = 400; th = (np.arange(n) + .5) * math.pi / n; c = np.cos(th); dth = math.pi / n; f = c.copy()                          # round the tube: -(1/sin) d(sin d) cos = 2 cos
    sp = np.sin(np.arange(1, n) * dth); d = np.zeros(n); d[:-1] += sp * (f[1:] - f[:-1]) / dth ** 2; d[1:] -= sp * (f[1:] - f[:-1]) / dth ** 2; lam = -np.sum(d * f) / np.sum(np.sin(th) * f * f)
    if mut("through"): lam = 0.
    put("g08", "a field with no net count fades along the tie in", 1 / math.sqrt(2), "widths of the tie", "exact"); NOTE["g08"] = "eigenvalue %.5f" % lam; return near(lam, 2, 1e-3)

def steep(q): return 1 + 2 * q
def g09():
    "the board's 5e8; 2e7 lines are for an n that is a top of its own, its two sides alike. On our own slope n's push q makes the way beyond it steeper, 1 + 2q times, and a thin push holds fewer lines' worth: (1 + 2q)/sqrt(q) times as many, 2.83 at the least"
    l = ELL[0]; G5 = G * l; jump = 8 * math.pi * G5 / (3 * C ** 4) * sigma(l) * l; ok = near(jump, 2, 1e-9); qs = np.linspace(.01, 5, 5000); fac = (1 + 2 * qs) / np.sqrt(qs); i = int(np.argmin(fac)); ok &= near(fac[i], 2 * math.sqrt(2), 1e-5) and abs(qs[i] - .5) < 2e-3
    if mut("steep"): ok &= steep(.5) == 1.5
    top = [lines(l, 1 / X) for l in ELL]; on = [lines(l, steep(1) / X) for l in ELL]; best = [lines(l, steep(.5) / X, .5) for l in ELL]; weak = [lines(l, steep(.01) / X, .01) for l in ELL]
    put("g09", "least lines that end in the hole, half our gravity, n a top of its own like ours", top, "-", "exact law, plain light"); put("g09", "the same, n on our slope, push like ours", on, "-", "exact law, plain light"); put("g09", "the same, the best push (half of ours)", best, "-", "exact law, plain light"); put("g09", "the same, push 1 in 100 of ours", weak, "-", "exact law, plain light")
    put("g09", "least pull, half our gravity: a top; on our slope, push like ours", [F * hole(l)[1] * C * C / l for F in (1 / X, 3 / X) for l in ELL], "N", "exact"); NOTE["g09"] = "top %s, slope %s, best %s, weak %s; factor %.4f at q %.3f" % (two(top), two(on), two(best), two(weak), fac[i], qs[i]); return ok

def g10():
    "places: gravity 0.9, 0.5, 0.1, 0.01 of ours: least pull over the slope's weight 1/x = 1.05, 1.41, 3.16, 10; and how dense the lines then sit on the hole's edge: over b = 1.41 the plane round it ripples"
    o = []
    for g in (.9, .5, .1, .01):
        x = math.sqrt(g); F1, F3 = 1 / x, 3 / x; b1 = math.pi / (8 * math.sqrt(2)) * F1; b3 = math.pi / (8 * math.sqrt(2)) * F3; w = math.sqrt(math.pi / 16); o.append((g, F1, [lines(l, F1) for l in ELL], [lines(l, F3) for l in ELL], b1, b3, w * math.sqrt(F1), w * math.sqrt(F3)))
        for what, v, u in (("least pull over the weight on the slope", 1 / x, "-"), ("least lines, n a top of its own", o[-1][2], "-"), ("least lines, on our slope, push like ours", o[-1][3], "-"), ("how dense on the edge, a top; on our slope", [b1, b3], "b, 1.41 the most a smooth plane bears"), ("width of the tie, a top; on our slope", [o[-1][6], o[-1][7]], "r")): put("g10", "gravity %.2g of ours: %s" % (g, what), v, u, "exact law, plain light")
    lim = [(math.pi / (8 * math.sqrt(2)) * k / math.sqrt(2)) ** 2 for k in (1, 3)]
    if mut("dense"): lim = [1, 1]
    put("g10", "gravity at n down to which the plane round the hole stays smooth, a top; on our slope", lim, "of ours", "exact on b = 1.41 (record)"); thr = [(g, math.sqrt(g), math.sqrt(g) - 1) for g in (1.1, 2., 10.)]; put("g10", "n stronger, 1.1; 2; 10 times: motion to be given to the hole as it leaves us", [a[2] for a in thr], "M c^2, by our clocks", "exact")
    NOTE["g10"] = "; ".join("%.2g: %s / %s, b %.2f / %.2f" % (a[0], two(a[2]), two(a[3]), a[4], a[5]) for a in o) + "; smooth down to %s" % two(lim); return near(lim[0], .0386, .01) and near(lim[1], .347, .01) and all(a[2][0] < b[2][0] for a, b in zip(o, o[1:]))

def g11():
    "a tie that is there from the first beat, while the hole still stands on our plane, asks more, not less: it speeds the fall up; least pull 1/(2x - 1) on like slopes, 2.41 at half, and none is enough under a quarter of our gravity; on our slope (push like ours) none under 0.56"
    def need(x, k): d = x / k - 1 + x; return 1 / d if d > 0 else None
    ok = True
    for x in (.9, X, .6):
        F = need(x, 1.); g = (1 + F * (1 - x)) / x; ok &= near(F, g if not mut("early") else 1 / x, 1e-9)
    ok &= need(.5, 1.) is None and need(.74, 3.) is None and need(.76, 3.) is not None; put("g11", "least pull of a tie that is there from the first beat, half our gravity, a top", need(X, 1.), "M c^2/l", "exact"); put("g11", "gravity at n under which no such tie stops it at the first go, a top; on our slope", [.25, .5625], "of ours", "exact, nothing lost on the way"); NOTE["g11"] = "%.3f against %.3f" % (need(X, 1.), 1 / X); return ok

def g12():
    "tied but not stopped isn't enough: with a pull under the least the hole's own watch runs out after 0.8 to some 2 l/c, 2e8; 1e11 beats at the most here, where the README takes 1e19; 5e20 and more"
    ow = []
    for F in (0., .7, 1.3):
        a = solve_ivp(lambda t, y: [y[1], (1 + y[1] ** 2) - F * math.sqrt(1 + y[1] ** 2)], (0, 60), [0, 1.], rtol=1e-10, atol=1e-12, events=type("E", (), {"terminal": True, "__call__": lambda s, t, y: y[0] - 25})()); ow.append(a.t[-1])
    ex = quad(lambda s: 1 / math.sqrt((1 / X) ** 2 * math.exp(2 * s) - 1), 0, 60)[0]; ok = near(ow[0], ex, 1e-5) and near(ex, math.pi / 4, 1e-9) and all(a < b < 9 for a, b in zip(ow, ow[1:]))
    if mut("watch"): ok &= ow[2] > 50
    b = [ow[2] * l / hole(l)[0] for l in ELL]; put("g12", "own watch past n's plane if tied too weakly: no pull; 0.5; 0.92 of the least", ow, "l/c", "computed, first exact"); put("g12", "the last in beats", b, "beats", "computed"); NOTE["g12"] = "%s l/c; %s beats" % (two(ow), two(b)); return ok

def leave(n, lanes): return 18 * math.log(2) * N0 / (lanes * n)
def g13():
    "how long the README takes along n's lines: 18 ln2 N/(lanes) beats, 8; 5 lanes a line (record): by the least lines 1 to 4e19; 5e20 to 2e21 beats. Till the hole is stopped 2e-12; 3e-11 of it has gone. All free waves together, those beside into the bulk among them, carry 1e-8; 4e-7 of it at the most"
    f = lambda y: y ** 3; t = quad(lambda y: 4 * y ** 3, 0, 1)[0]; ok = near(t, 1, 1e-12)
    o = [(lines(l, 1 / X), lines(l, 3 / X)) for l in ELL]; T = [[leave(n, a) for n in p] for p, a in zip(o, (8, 5))]; st = [stop(2 / X, X)[1] * l / hole(l)[0] for l in ELL]; share = [a / b[0] for a, b in zip(st, T)]; free = [max(b) / (.28 * N0) for b in T]
    if mut("leave"): share = [1, 1]
    for j in (0, 1): put("g13", "the README's leaving along the least lines, %s" % ("0.667 nm" if j == 0 else "10.607 um"), [max(T[j]), min(T[j])], "beats: n a top; on our slope", "estimate (lanes: record)")
    put("g13", "share of the README that is out when the hole is stopped", share, "-", "estimate"); put("g13", "most that goes as free waves of any kind, bulk or plane", free, "of the README", "estimate, cap (record: 0.28 N beats)")
    NOTE["g13"] = "leaving %s and %s beats; out at the stop %s; free waves %s" % (two(T[0]), two(T[1]), two(share), two(free)); return ok and max(share) < 1e-9 and max(free) < 1e-5

def waves(v=.5, a=1.):
    "second road to the loss: a push that turns from +1 to -1 in 2a/v, spread over a ball of radius a, on a plane of push 1; the energy that runs off, by steps"
    n, R0 = 2400, 30. * a; dr = R0 / n; r = (np.arange(n) + .5) * dr; dt = .5 * dr; u = np.zeros(n); w = u.copy(); rho = (r < a) * 3 / (4 * math.pi * a ** 3); D = 2 * a / v; E = 0.; i0 = int(20 * a / dr)
    S = lambda t: min(1., t / (4 * a)) if t < 60 * a else 1.                                                                      # brought up first, slowly enough, then left to settle
    def F(t): return 1. if t < 60 * a else (1 - 2 * (t - 60 * a) / D if t < 60 * a + D else -1.)
    t = 0.; E1 = 0.
    def lap(u): z = np.empty(n); z[1:-1] = u[2:] - 2 * u[1:-1] + u[:-2]; z[0] = u[1] - 3 * u[0]; z[-1] = 0; return z / dr ** 2
    while t < 60 * a + D + 30 * a:
        g = S(t) * F(t) if t < 60 * a else F(t); new = 2 * u - w + dt * dt * (lap(u) + r * rho * g); new[-1] = u[-1] - (dt / dr) * (u[-1] - u[-2]); ut = (new[i0] - w[i0]) / (2 * dt)
        if t > 60 * a + 15 * a: E += 4 * math.pi * ut * ut * dt
        w, u = u, new; t += dt
    return E, 4 / (4 * math.pi * D)
def g14():
    "what calms the swing: each time it goes through n's plane the pull turns round within two radii, and n's plane rings: (pi/4)(F^2/q)(r/l) v of its weight; and the hole swallows some push, (16/pi) q (r/l) v (record). So a tenth of l/r times and less, 2e13 to 4e14; 9e18 to 1e20 beats: sooner than the README is out"
    a = waves(); ok = .5 < a[0] / a[1] < 1.05; o = []
    for l in ELL:
        e = hole(l)[0] / l
        for k, F in ((1., 2 / X), (3., 6 / X)):
            co = (math.pi / 4 * F * F + 16 / math.pi) * e * (1 if not mut("calm") else 1e-9); E = 1 / X - 1; n = 0.; t = 0.; vs = np.linspace(1, 1e-3, 4000); g = 1 + E * vs ** 2                       # from the first crossing down to v = 1e-3
            for g1, g2 in zip(g, g[1:]):
                gm = (g1 + g2) / 2; p = math.sqrt(gm * gm - 1); v = p / gm; dn = (g1 - g2) / (co * v); n += dn; t += dn * p * (1 / (F - k * gm) + 1 / (F + gm))
            o.append((n, t / e))
    put("g14", "times through n's plane till it is calm: a top; on our slope, at twice the least pull", [o[0][0], o[1][0], o[2][0], o[3][0]], "-", "estimate"); put("g14", "how long that takes, the same order", [o[j][1] for j in range(4)], "beats", "estimate"); put("g14", "what has to be calmed", 1 / X - 1, "M c^2, n's clocks", "exact")
    NOTE["g14"] = "stepped waves %.2f of the short formula; crossings %s, beats %s" % (a[0] / a[1], two([q[0] for q in o]), two([q[1] for q in o])); return ok and 1e14 < o[0][1] < 1e17 and 1e19 < o[2][1] < 1e23

def g15():
    "electric lines: the same pull for 69 (63) times as many charges, 4e10; 1e9 electrons; but the field is 3e18; 2e14 times the one that tears pairs out of nothing, and the charge is gone in far less than a beat"
    o = []
    for l in ELL:
        r, M = hole(l); T = M * C * C / l / X; n = T / math.sqrt(2 * sigma(l) / EPS) / QE; E = math.sqrt(2 * sigma(l) / EPS); cr = (9.1093837e-31 * C * C) ** 2 / (QE * HB * C); w = math.sqrt(T / (8 * math.pi * sigma(l)))
        rate = (QE * E) ** 2 / (4 * math.pi ** 3 * HB * HB * C) * 4 * math.pi * w * w * w; t = n / rate * C / r; o.append((n, E / cr, t, n * QE))
    if mut("electric"): o = [(a[0], 1e-3, 1e30, a[3]) for a in o]
    put("g15", "electrons' worth of charge for the least pull, half our gravity, a top", [a[0] for a in o], "-", "exact law, plain light"); put("g15", "its field over the one that makes pairs", [a[1] for a in o], "-", "computed"); put("g15", "time for one width of the tie to make as many pairs", [a[2] for a in o], "beats", "estimate (print's law, far from weak fields)")
    NOTE["g15"] = "%s electrons, field %s, gone in %s beats" % (two([a[0] for a in o]), two([a[1] for a in o]), two([a[2] for a in o])); return all(a[2] < 1e-3 and a[1] > 1e10 for a in o)

def g16():
    "the README's own charge: it goes in even to a few tens (record); what chance leaves on a glowing hole is 1/sqrt(2 pi strength) = 4.7 charges. Short by 1e9 and 3e7 at the least, and it is ours and not n's: light's room is under 1.6e-19 m, 44; 1,100 times narrower than the hole"
    ch = 1 / math.sqrt(2 * math.pi * AL); n = [hole(l)[1] * C * C / l / X / math.sqrt(2 * sigma(l) / EPS) / QE for l in ELL]; room = [hole(l)[0] / 1.6e-19 for l in ELL]
    if mut("chance"): ch = 1e12
    put("g16", "charge that chance leaves on the hole", ch, "electrons", "computed"); put("g16", "how far 30 charges fall short", [a / 30 for a in n], "times", "computed"); put("g16", "hole's radius over light's room", room, "-", "record 1016"); NOTE["g16"] = "%.2f; short by %s; %s" % (ch, two([a / 30 for a in n]), two(room)); return ch < 10 and min(n) > 1e7 * 30 and min(room) > 40

def g17():
    "where the ends of n's lines come from: round the spot at n no end goes in with the hole, so its net count there is just what it swallows at n; it swallows what lies within r(1 + 1/v) of its way, 2.41 r at half our gravity (five directions, exact)"
    ok = True
    for v in (.3, X, .95):
        g = 1 / math.sqrt(1 - v * v); p = g * v
        def falls(b):
            L = b * p; u = np.linspace(0, 1, 20001); return np.all(g * g - (1 - u) * (1 + L * L * u) > 0)                        # u = r^2/R^2
        lo, hi = 1., 40.
        for _ in range(60):
            m = (lo + hi) / 2; lo, hi = (m, hi) if falls(m) else (lo, m)
        ok &= near(lo, 1 + 1 / v if not mut("aim") else 2., 1e-5)
    b = 1 + 1 / X; put("g17", "a thing at rest on n's plane is swallowed if it lies within, half our gravity", [b * hole(l)[0] for l in ELL], "m from the spot", "exact (flat room far off)"); put("g17", "the same in radii, gravity 0.9; 0.5; 0.1; 0.01", [1 + 1 / math.sqrt(1 - g) for g in (.9, .5, .1, .01)], "r", "exact"); NOTE["g17"] = "%.3f r" % b; return ok

def g18():
    "what carries the ends needn't weigh much. With the plane smooth round it (b up to 1.41) 0.35 of the hole's weight, 2.0 on our slope (C's hole that waits: 1,600; 21,000); what brings them together within reach 1e-9; 1e-12 of it; single ends of the record's least weight a ten-thousandth of a gram and less"
    a = math.pi / (8 * math.sqrt(2)); s2 = math.sqrt(2); top = a / X / (s2 - a); on = 3 * a / X / (s2 - 3 * a); ok = near(a * (1 / X + top), s2 * top, 1e-9) and near(3 * a * (1 / X + on), s2 * on, 1e-9); o = []
    for l, pole in zip(ELL, (3.2e4, 260.)):
        r, M = hole(l); n = lines(l, 1 / X); flux = n * 2 * math.pi * HB / QE * math.sqrt(AL / ALB); Ef = flux ** 2 / (8 * math.pi * MU * (1 + 1 / X) * r); o.append((Ef, Ef / (M * C * C), n * pole * 1e3 * GEV / C ** 2, 1.6e3 / top if l == ELL[0] else 2.1e4 / top, (flux ** 2 / (8 * math.pi * MU * r) / (M * C * C)) ** (2 / 3)))
    if mut("light"): top = 2e3
    put("g18", "least weight of a hole that waits with these lines in it, smooth plane: n a top; on our slope", [top, on], "M", "exact on b = 1.41"); put("g18", "energy that holds so many like ends within the reach", [q[0] for q in o], "J", "computed"); put("g18", "the same over the hole's", [q[1] for q in o], "-", "computed")
    put("g18", "so many single ends of the record's least weight (32,000; 260 TeV)", [q[2] for q in o], "kg", "computed"); put("g18", "lightest hole that bears them if the plane may crumple round it", [q[4] for q in o], "M", "estimate"); NOTE["g18"] = "waits %.2f / %.2f M; held together %s J, %s M; single ends %s kg; lightest %s M" % (top, on, two([q[0] for q in o]), two([q[1] for q in o]), two([q[2] for q in o]), two([q[4] for q in o])); return ok and top < .4 and 1.9 < on < 2.2

def g19():
    "M's whole universe takes part in time: when the hole is stopped light has gone 0.71 l along n's plane, and that much bare plane weighs 1e15; 3e20 times the hole; the plane gives way by 0.39 F r at the hole's rim and no more"
    o = []
    for l in ELL:
        r, M = hole(l); R = stop(2 / X, X)[1] * l; o.append((4 / 3 * math.pi * R ** 3 * sigma(l) / (M * C * C), (1 / X * M * C * C / l) / (4 * math.pi * sigma(l) * r) / r))
    if mut("part"): o = [(a[0] * 1e-16, a[1]) for a in o]
    put("g19", "bare plane within light's reach when the hole stops, over the hole's weight", [a[0] for a in o], "-", "exact, push like ours"); put("g19", "how far n's plane gives way at the rim, at the least pull", o[0][1], "r", "exact, small slopes"); NOTE["g19"] = "%s times; gives way %.2f r" % (two([a[0] for a in o]), o[0][1]); return all(a[0] > 1e10 for a in o) and near(o[0][1], math.pi / 8 / X, 1e-6)

def g20():
    "threads instead of lines: the pull asked is one thread of 1.7e11; 2.6e8 GeV, or of the bulk's own strength (1.2e10; 4.8e8 GeV) some 190 or one; a string that lies across in n's plane, pulled into a loop, half of that"
    o = []
    for l in ELL:
        r, M = hole(l); F = M * C * C / l / X; one = math.sqrt(F * HB * C) / GEV; mpl = math.sqrt(HB * C ** 5 / (8 * math.pi * G)) / GEV; m5 = (mpl ** 2 * (HB * C / l / GEV)) ** (1 / 3); o.append((one, m5, (one / m5) ** 2, F / 2))
    if mut("thread"): o = [(a[0], a[1], 0., a[3]) for a in o]
    put("g20", "scale of one thread that stops it, half our gravity, a top", [a[0] for a in o], "GeV", "computed"); put("g20", "the bulk's own scale in five directions", [a[1] for a in o], "GeV", "computed"); put("g20", "threads of that strength", [a[2] for a in o], "-", "estimate, to a factor of ten"); put("g20", "pull of a string that lies across under the hole", [a[3] for a in o], "N", "computed"); NOTE["g20"] = "; ".join("%.2g GeV, bulk %.2g, %.2g threads" % a[:3] for a in o); return 50 < o[0][2] < 500 and .05 < o[1][2] < 5

def g21():
    "how heavy a loose end of n's lines has to be so that none tears the tie in the whole leaving: the record's law with a tie some l long it is 16; 21 in 100 more than for the hole's own lines: 37,000; 310 TeV, where the record has 32,000; 260"
    o = []
    for l, rec in zip(ELL, (3.2e4, 260.)):
        r, M = hole(l); f = one_line(l); m = lambda ln: math.sqrt(f * HB * C * ln / math.pi) / GEV / 1e3; base = math.log(1e19); o.append((m(base + 10), m(base + 10 + math.log(l / r) * (1 if not mut("tear") else -1)), rec))
    put("g21", "least weight of a loose end of n's lines, so that the tie lasts the leaving", [a[1] / a[0] * a[2] for a in o], "TeV", "estimate (the record's number, scaled by print's law for points)"); NOTE["g21"] = "on the hole alone %s, with the tie %s, record %s TeV" % (two([a[0] for a in o], "%.0f"), two([a[1] for a in o], "%.0f"), two([a[2] for a in o], "%.0f")); return all(a[1] > a[0] and .5 < a[0] / a[2] < 2 for a in o)

def g22():
    "one sentence, two planes: who holds the hole, as a list over the steps (ours till the README is in, n's after), gives LOADED's span, LETSGO and GRIP at once; and only with both halves is all that leaves later at n. All lists of 6 steps"
    import itertools
    T = 2; cases = 0; ok = True
    for h in itertools.product("-on", repeat=6):                                                                                 # nobody, ours, n's
        loaded = all(a == "o" for a in h[:T]); lets = all(a != "o" for a in h[T:]); grip = all(a == "n" for a in h[T:]); lands = all(a == "n" for a in h[T:]); one = list(h) == ["o"] * T + ["n"] * 4
        ok &= one == (loaded and grip) and (not grip or lets) and lands == (lets and all(a != "-" for a in h[T:])); cases += one
        if mut("one"): ok &= lets == lands
    NOTE["g22"] = "%d of 729 lists" % cases; return ok and cases == 1

def g23():
    "second reader: room between the least lines and the most with the plane smooth round the hole, 3.6 times for a top, 1.20 on our slope; light that softens as in print's spike asks 1.41 times as many; nine times the energy to hold the ends together on our slope; what stays if no end is torn out, 7e-6; 1e-7 of the weight"
    a = math.pi / (8 * math.sqrt(2)); win = [math.sqrt(2) * X / (a * k) for k in (1, 3)]; B = np.geomspace(.01, 1e6, 100001); soft = np.min((1 + B * B / 2) / B) / np.min(np.sqrt(1 + B * B) / B); o = []
    for l in ELL:
        r, M = hole(l); n = [lines(l, k / X) for k in (1, 3)]; fl = [q * 2 * math.pi * HB / QE * math.sqrt(AL / ALB) for q in n]; Ef = [f * f / (8 * math.pi * MU * (1 + 1 / X) * r) for f in fl]; left = (fl[1] ** 2 * 8 * G * l / (24 * math.pi ** 2 * MU * C ** 4)) ** (1 / 3) / r; o.append((Ef[1], Ef[1] / (M * C * C), left ** 2))
    if mut("window"): win = [2 * q for q in win]
    put("g23", "most lines over the least with the plane smooth, half our gravity, a top; on our slope", win, "-", "exact on b = 1.41"); put("g23", "times as many lines if light softens as in print's spike", soft, "-", "exact for that light"); put("g23", "energy that holds so many like ends within the reach, on our slope", [q[0] for q in o], "J", "computed"); put("g23", "the same over the hole's", [q[1] for q in o], "-", "computed"); put("g23", "weight at which it stops glowing if no end is torn out, on our slope", [q[2] for q in o], "M", "estimate")
    NOTE["g23"] = "window %s; soft %.3f; %s J; left %s" % (two(win), soft, two([q[0] for q in o]), two([q[2] for q in o])); return near(win[1], 1.2, .01) and near(win[0], 3.6, .01) and near(soft, math.sqrt(2), 1e-4) and 5e-6 < o[0][2] < 1e-5

ALL = [g01, g02, g03, g04, g05, g06, g07, g08, g09, g10, g11, g12, g13, g14, g15, g16, g17, g18, g19, g20, g21, g22, g23]
MUTS = {"flux": g01, "law": g02, "even": g03, "gather": g04, "swallow": g05, "tube": g06, "shut": g07, "through": g08, "steep": g09, "dense": g10, "early": g11, "watch": g12, "leave": g13, "calm": g14, "electric": g15, "chance": g16, "aim": g17, "light": g18, "part": g19, "thread": g20, "tear": g21, "one": g22, "window": g23}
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
