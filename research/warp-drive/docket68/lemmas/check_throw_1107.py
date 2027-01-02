#!/usr/bin/env python3.11
"""check_throw_1107.py: the second reader's own code for THROW-1107.md (items 1107, 1109).
python3.11 -B check_throw_1107.py [--mutants]. Each check cNN has one broken copy (BAD = its name) that has to fail.
Units: E the hole's weight, l the bend, a clocks' pace at the hole's depth beside ours, 1 weight = E/l."""
import math, random, sys
import numpy as np
BAD, SAY = None, {}
X, PI = math.sqrt(.5), math.pi
RL = (1.0488e-8, 1.6589e-11)                                   # r/l at the two l; made again in c00
Z3, Z4, Z2 = 1.2020569031595942, PI**4 / 90, PI**2 / 6
def bad(n): return BAD == n
def near(a, b, e=1e-6): return abs(a - b) <= e * max(abs(a), abs(b), 1e-300)

def c00():
    "the two sizes r/l from 1.4e28 bits"
    G, C, HB = 6.6743e-11, 299792458., 1.054571817e-34; out = []
    for l in (.667e-9, 10.607e-6):
        g5 = G * l; r = (1.4e28 * math.log(2) * 4 * g5 * HB / (2 * PI**2 * C**3)) ** (1 / 3) * (1 if not bad("c00") else 1.1); out.append(r / l)
    SAY["c00"] = "%.4g; %.4g" % tuple(out); return all(near(a, b, 1e-3) for a, b in zip(out, RL))

def fall(N, w, stop, kb=lambda a: 1., h=2e-4, tmax=60.):
    """own motion, by the hole's own time tau: p = g v, d(ln a)/dtau = -k p, dp/dtau = g (k g - N), in a slope k and with a
    pull of N weights of slope 1. No kept sum is used. Midpoint steps. Gives (a, g, turned?)."""
    la, p = 0., math.sqrt((1 + w) ** 2 - 1); tau = 0.
    def acc(la, p):
        a = math.exp(la); k = kb(a); g = math.sqrt(1 + p * p); return -k * p, g * (k * g - N(a))
    while tau < tmax:
        d1 = acc(la, p); d2 = acc(la + h / 2 * d1[0], p + h / 2 * d1[1]); la2, p2 = la + h * d2[0], p + h * d2[1]; tau += h
        if p2 <= 0 and tau > 3 * h: return math.exp(la), 1., True
        if math.exp(la2) <= stop: return stop, math.sqrt(1 + p2 * p2), False
        la, p = la2, p2
    return math.exp(la), math.sqrt(1 + p * p), None
def runs(N, lo, hi, n=20000):
    a = np.linspace(hi, lo, n + 1); mid = (a[1:] + a[:-1]) / 2; v = np.array([N(z) for z in mid]) - 1; return np.concatenate([[0], np.cumsum(v)]) * (hi - lo) / n
def need(N, x=X): return max(0., runs(N, x, 1).max())

def c01():
    "a g = 1 + w - int N da, run in the hole's own time, against the sum; slopes that change and pulls that change"
    ok = True
    for N in (lambda a: .4, lambda a: 2.2 * a, lambda a: .5 / a**2):
        for kb in (lambda a: 1., lambda a: 2 - a):
            a, g, t = fall(N, .35, X, lambda a: kb(a)); I = runs(N, X, 1)[-1] + (1 - X)          # N here in units of slope 1
            # with slope k the sum runs over da/k
            m = np.linspace(1, X, 20001); mm = (m[1:] + m[:-1]) / 2; I = sum(N(z) / kb(z) for z in mm) * (1 - X) / 20000
            ok &= near(X * g, 1.35 - (I if not bad("c01") else I * X), 1e-3)
    return ok
def c02():
    "the least throw is the greatest running sum: found by trying throws, for drawn stairs of pulls"
    rnd = random.Random(11); ok = True
    for i in range(8):
        v = [rnd.uniform(0, 4) for _ in range(5)] if i else [3, 3, 0, 0, 0]; N = lambda a: v[min(4, int((1 - a) / (1 - X) * 5))]; w = need(N)
        if bad("c02"): w = max(0., runs(N, X, 1)[-1])
        if w < .01: continue
        ok &= fall(N, w * 1.02, X, h=5e-4)[2] is False and fall(N, w * .98, X, h=5e-4)[2] is True
    return ok
def c03():
    "even pulls of 1, 2, 3 weights: 0, 0.293, 0.586 E; the page's table is 2q(1 - x)"
    v = [need(lambda a, k=k: k) for k in (1, 2, 3)]; SAY["c03"] = "%.3f %.3f %.3f" % tuple(v)
    t = 2 * .1 * (1 - math.sqrt(.25)) if not bad("c03") else .2
    return near(v[1], .292893, 1e-4) and near(v[2], .585786, 1e-4) and v[0] < 1e-9 and near(t, .1) and near(2 * (1 - math.sqrt(.9)), .1026, 1e-3)
def c04():
    "past n: held just if the pull is over (1 + 2q) g; 1 + 2q holds only what comes at no speed. Where it turns"
    ok = True; out = []
    for up in (0., .5, .9):
        g = (1 - up * (1 - X)) / X; f = 3. if bad("c04") else 3 * g; out.append(3 * g)
        kb = lambda a: 1. if a > X else 3.
        r1 = fall(lambda a: up if a > X else f * 1.15, 0.001, .02, kb, h=4e-4); r2 = fall(lambda a: up if a > X else f * .97, 0.001, .02, kb, h=4e-4); r3 = fall(lambda a: up if a > X else 3.0, 0.001, .02, kb, h=4e-4)
        K, gg = f * 1.15 / 3, (1.001 - up * (1 - X)) / X; ok &= r1[2] is True and near(r1[0] / X, (K - gg) / (K - 1), .01) and r2[2] is False and r3[2] is False
    SAY["c04"] = "asked past n: %.2f %.2f %.2f weights" % tuple(out); return ok
def power(q=1.):
    lo, hi = 1.0000001, 60.
    for _ in range(200):
        p = (lo + hi) / 2; lo, hi = (p, hi) if (1 + 2 * q) * (X - X**p) / (p - 1) > 1 - X else (lo, p)
    return p
def c05():
    "the step: 3 at the least, 13.3 by one power; f/V down by 9 and 178"
    p = power(); R = X**-p * (1 if not bad("c05") else .5); SAY["c05"] = "p %.2f, %.1f; %.0f" % (p, R, R * R); return near(R, 13.34, 1e-2) and near(R * R, 178, 1e-2) and need(lambda a: 3 * (X / a) ** p) < 1e-4 < need(lambda a: 3 * (X / a) ** (p * .97))
def c06():
    "a field that turns: with s its slope over the bend, d ln(weights)/d(-ln a) = L s - s^2/3, at the most 3L^2/4"
    s = np.linspace(0, 20, 200001); ok = True
    for L in (.5, 1.1547, 2, 3.16): ok &= near((L * s - s * s / (3 if not bad("c06") else 4)).max(), .75 * L * L, 1e-4)
    L = math.sqrt(4 * power() / 3); left = 3 * X * math.log(1 / X) - (1 - X); SAY["c06"] = "L %.2f; print's string leaves %.2f E" % (L, left); return ok and near(L, 3.16, 2e-3) and near(left, .442, 2e-3)
def tube(V, f, Q=1.):
    A = np.exp(np.linspace(-12, 12, 480001)); return (Q * Q / (2 * f * A) + V * A).min()
def c07():
    """a law that does give the step: lines squeezed by the very stuff that bends the bulk. Pull = Q (2V/f)^(1/2), bend = (k5 V/6)^(1/2);
    a push q at n needs V (1 + 2q)^2 times as big past n, so the pull grows by 1 + 2q there, f the same. With f as V: not at all"""
    ok = True
    for q in (.1, .5, 1, 2):
        V1, V2 = 1., (1 + 2 * q) ** 2; bend = math.sqrt(V2 / V1); T = tube(V2, 1. if not bad("c07") else V2) / tube(V1, 1.); ok &= near(T, 1 + 2 * q, 1e-6) and near(bend, 1 + 2 * q); ok &= near(tube(V2, V2) / tube(V1, V1), 1, 1e-6)
    thr = [e * (1 - X) for e in (.01, .2)]; 
    for e, w in zip((.01, .2), thr): ok &= near(need(lambda a: 1 + e), w, 1e-6)
    r = fall(lambda a: 1.2 if a > X else 3.6, .2 * (1 - X) * 1.02, .3, lambda a: 1. if a > X else 3., h=4e-4); ok &= r[2] is True and r[0] > .6 * X
    SAY["c07"] = "step 1 + 2q; throw %.4f; %.3f E for 1 and 20 in 100 over" % tuple(thr); return ok

def walk(p, v, s):
    "straight way in the evenly bent room (upper half-space, height z = 1/pace): point after a length s from p toward v"
    x0, z0 = np.array(p[:-1]), p[-1]; vx, vz = np.array(v[:-1]), v[-1]; n = np.linalg.norm(vx)
    if n < 1e-14: return np.append(x0, z0 * math.exp(math.copysign(s, vz)))
    u = vx / n; t0 = math.atanh(vz)                          # half circle: z = R sech t, x = c + R tanh t, t falls as it rises
    R = z0 * math.cosh(t0); t = -t0 + s; return np.append(x0 + u * (R * math.tanh(t) + R * math.tanh(t0)), R / math.cosh(t))
def c08():
    "on an even slope a body held at its middle weighs the same however it's turned: any shape alike about its middle, any size"
    rnd = np.random.default_rng(2); ok = True; spread = 0
    for _ in range(40):
        D = 4; n = 5; dirs = rnd.normal(size=(n, D)); dirs /= np.linalg.norm(dirs, axis=1)[:, None]; L = rnd.uniform(.05, 1.5, n); m = rnd.random(n); w = []
        for _ in range(3):
            Q = np.linalg.qr(rnd.normal(size=(D, D)))[0]; W = 0
            for d, l, mm in zip(dirs @ Q, L, m):
                for sg in (1, -1):
                    z = walk(np.array([0, 0, 0, 1.]), sg * d, l)[-1]; W += mm / z if not bad("c08") else mm * math.exp(-sg * d[-1] * l)
            w.append(W)
        ok &= near(w[0], w[1], 1e-9) and near(w[0], w[2], 1e-9) and near(w[0], 2 * sum(m * np.cosh(L)), 1e-9)
    return ok
def c09():
    "near a hole in five directions the tide is 3 r^2/R^4 along and -r^2/R^4 across, and the three across even it out"
    r = 1.; f = lambda R: 1 - r * r / R**2; ok = True
    for R in (1.5, 2., 4.):
        h = 1e-4; along = -(f(R + h) - 2 * f(R) + f(R - h)) / h**2 / 2; across = -(f(R + h) - f(R - h)) / (2 * h) / (2 * R); ok &= near(along, (3 if not bad("c09") else 2) / R**4, 1e-4) and near(across, -1 / R**4, 1e-4) and abs(along + 3 * across) < 1e-4
    return ok
def c10():
    "the plane itself: across it the step acts in first order, and a flat magnet cut by it stands at a small slant, not at 0 or 90"
    q, b = 1., 2 * RL[0]; rnd = np.random.default_rng(0); xy = rnd.uniform(-1, 1, size=(400000, 2)); xy = xy[(xy**2).sum(1) < 1]; lev = np.clip(xy[:, 0], 0, None).mean() * b / 2   # even disc, half width b/2
    ok = near(lev, b / 3 / PI, .02)
    d = b; Mi = 3.33 * d                                      # 3 weights; one link of a row that weighs what its fields weigh
    t = np.exp(np.linspace(-26, math.log(PI / 2), 400001)); v = 4 * d * np.sin(t / 2) ** 2 - 2 * q * Mi * b / (3 * PI) * (np.sin(t) if not bad("c10") else np.sin(t) ** 2); best = t[v.argmin()]; SAY["c10"] = "slant %.1e of a right angle's 1.57" % best; return ok and near(best, q * Mi * b / (3 * PI * d), .01) and 1e-9 < best < 1e-7
def rings(th, D, s=.006, n=200):
    "two small rings of current alike, d = 1 apart along the first axis, each tilted by th from square to the row; D ways of space. Energy, by Neumann's sum"
    e1 = np.zeros(D); e1[0] = -math.sin(th); e1[1] = math.cos(th); e2 = np.zeros(D); e2[2] = 1; n_ = np.zeros(D); n_[0] = 1
    t = (np.arange(n) + .5) * 2 * PI / n; P = s * (np.outer(np.cos(t), e1) + np.outer(np.sin(t), e2)); T = s * (np.outer(-np.sin(t), e1) + np.outer(np.cos(t), e2)) * 2 * PI / n
    def U(d): R = P[:, None] - (P[None] + d * n_); return -((T @ T.T) / ((R**2).sum(-1)) ** ((D - 2) / 2)).sum()
    return U
def c11():
    "magnets are rings of current. In three ways of space the pull goes as (3cos^2 - 1)/2; in the bulk's four as cos 2t: a third at 35.3, nought at 45, at 90 a push as hard as the pull"
    ok = True; F = lambda th, D: (rings(th, D)(1.01) - rings(th, D)(.99)) / .02; out = []
    for D in (3, 4):
        F0 = F(0, D); ok &= F0 > 0
        for th in (.4, math.radians(35.264), PI / 4, 1.2, PI / 2):
            law = (3 * math.cos(th) ** 2 - 1) / 2 if D == 3 else (math.cos(2 * th) if not bad("c11") else (4 * math.cos(th) ** 2 - 1) / 3); ok &= abs(F(th, D) / F0 - law) < 3e-3
        out.append(F(PI / 2, D) / F0)
    SAY["c11"] = "at 90 degrees: %.3f; %.3f" % tuple(out); return ok
def c12():
    "rows: energy a length -T/3 (three ways), -T/4 (four); a joint of turned parts reaches 0.456; 0.278 of a link"
    j = np.arange(1, 400000.); ok = True; out = []
    for u, s in ((lambda d: -2 / d**3, 3), (lambda d: -4 / d**4, 4)):
        T = (j * s * -u(j) / j).sum(); en = u(j).sum(); W = (j * -u(j)).sum(); ok &= near(en / T, -1 / (s if not bad("c12") else 2), 1e-5); out.append(W / T)
    SAY["c12"] = "%.3f; %.3f link; let out in line gives back %.2f; %.2f E" % (*out, 3 / 3 * (1 - X), 3 / 4 * (1 - X)); return ok and near(out[0], .4561, 1e-3) and near(out[1], Z3 / 4 / Z4, 1e-4)
def c13():
    "a stretched row can't begin at no length, and it pulls hardest at first: 3 weights at n ask 3 (L1/L0)^4 at the start; its bill isn't 0.59"
    way = math.log(1 / X); out = []
    for L0 in (1., .35, .1):
        st = (L0 + way) / L0; start = 3 * st**4; bill = 3 * (L0 + way) / 3 * (st**3 - 1); num = 3 * sum(((L0 + way) / (L0 + way * (i + .5) / 4000)) ** (4 if not bad("c13") else 3) for i in range(4000)) * way / 4000; out += [start, bill]
        if not near(bill, num, 1e-3): return False
        aa = np.linspace(X, 1, 20001); out.append(np.mean(3 * ((L0 + way) / (L0 - np.log(aa))) ** 4) * (1 - X) - (1 - X))
    SAY["c13"] = "weights at the start, bill with no pace weighed, throw in E; for a row 1, 0.35, 0.1 l long at first: " + "; ".join("%.3g" % o for o in out); return min(out[::3]) > 3 and min(out[2::3]) > .5858
def c14():
    "the page's 0.23 (l/d)^2 E takes a tide of weight (d/l)^2. A real rod in a bend as uneven as 1/l^2 has 1/24 of it (1/8, weight at its ends); on the even slope nought"
    way = math.log(1 / X); M = 3 / 2 * 4 / 9 * way; one = M / way**2; rod = .5 / 12; ends = .5 / 4; v = (one, one / ends, one / rod if not bad("c14") else one); SAY["c14"] = "%.2f; %.0f; %.0f E with one magnet as long as the way" % v; return near(M, .231, 1e-3) and near(v[1], 15.4, .01) and near(v[2], 46.2, .01)
def c15():
    "beside the README's hole the tide is far stronger than 1/l^2: flat links as wide as the hole, two radii off, lie down if they weigh 32 E d/l; some ten times what their pull asks"
    b, R, r = 2., 2., 1.; gain = .5 * (3 + 1) * r * r / R**4 * b * b / 16; cost = 3 / 3                # last link of a row: T d/3 to lay it on its side, T = 3 E/l
    per = cost / gain if not bad("c15") else cost / gain * (1 / RL[0]); own = 3 * 8 / (6 * Z3); tot = [per * 2 * x for x in RL]; SAY["c15"] = "%.0f E d/l a link, %.1f times its own; over two radii %.1e; %.1e E" % (per, per / own, *tot); return near(per, 32) and max(tot) < 1e-5 and 5 < per / own < 20
def c16():
    "a row turned over half way: run as a file of magnets between us and the hole. The halves part, the hole gets a hair, and then nothing joins them"
    n = 12; m = np.ones(n + 1); m[-1] = 100.; x = np.arange(n + 1.) * 1.; v = np.zeros(n + 1); s = np.array([1.] * (n // 2) + ([-1.] if not bad("c16") else [1.]) * (n // 2 + 1)); dt = 2e-3
    def F(x):
        d = x[None] - x[:, None]; ad = np.abs(d) + np.eye(n + 1); f = (6 * np.outer(s, s) / ad**4 * np.sign(d)) * (1 - np.eye(n + 1)); f += -(np.sign(d) * 400 * np.clip(1 - ad, 0, None)) * (1 - np.eye(n + 1)); f = f.sum(1); f[0] = 0; return f
    a = F(x) / m
    for _ in range(14000):
        v += a * dt / 2; x = x + v * dt; x[0] = 0; a = F(x) / m; v += a * dt / 2; v[:-1] *= .999
    gap = x[n // 2] - x[n // 2 - 1]; left = abs(sum(6 * s[i] * s[j] / (x[j] - x[i]) ** 4 for i in range(n // 2) for j in range(n // 2, n + 1))); got = .5 * m[-1] * v[-1] ** 2; SAY["c16"] = "gap %.1f links, tie left %.1e of T, hole got %.2g of T d" % (gap, left / (6 * Z3), got / (6 * Z3)); return gap > 3 and left / (6 * Z3) < .05 and got / (6 * Z3) < .456
def c17():
    "a cord strong only in its last piece, between the hole and n, weighs K ln((K - 1)/(K - g)) E, down to (g - 1) = 0.41 E: under the throw, and not 1.04"
    g = 1 / X; f = lambda K: K * math.log((K - 1) / (K - g)); v = [f(K) for K in (1.5, 2, 4, 1e4)]; SAY["c17"] = " ".join("%.2f" % z for z in v); return all(b < a for a, b in zip(v, v[1:])) and near(v[-1], g - 1 if not bad("c17") else 1.04, 1e-3)
def c18():
    "the cap 2.7e-8; 4.2e-11 E is for a field as wide as the hole: a wide one holds 0.59 E from 280; 2,400 r on. It gets at the hole only over the hole's own width"
    c = [8 / PI * x for x in RL]; L = [(.5858 / z) ** (1 / 3 if not bad("c18") else 1 / 2) for z in c]; SAY["c18"] = "%.2g; %.2g E; %.0f; %.0f r" % (*c, *L); return near(c[0], 2.67e-8, .01) and near(L[0], 280, .01) and near(L[1], 2390, .01)
def c19():
    "a spinning hole's drag, c r^3/R^4 at fullest: 99; 490 r if nothing holds the magnets; held by neighbours with 3 weights, a link spinning at its most has to weigh R^4/(r^3 l) x 4 E d/b"
    reach = [(1 / x) ** .25 for x in RL]; R = 2.; w = [2 * 2 * R**4 * x for x in RL]                                # cost 2 E d/l to lay one link in a row on its side; gain M (b/2) r^3/R^4, d = b
    if bad("c19"): reach = [(1 / x) ** .5 for x in RL]
    SAY["c19"] = "%.0f; %.0f r; a link two radii off %.1e; %.1e E" % (*reach, *w); return near(reach[0], 98.8, .01) and near(reach[1], 493, .01) and max(w) < 1e-5
def c20():
    "the bill: with a pull that keeps step with the bend the threads keep 0.29 E a weight and not 0.88; the grown way's 2.07 E falls by its throw, 0.71"
    even, step = 3 * (1 - X), 1 * (1 - X); M = 1.21; SAY["c20"] = "%.2f -> %.2f E; grown %.2f -> %.2f; 2.07 -> %.2f" % (even, step, M * even, M * step, 2.07 - M * 2 * (1 - X)); return near(M * 2 * (1 - X), .709, 2e-3) and near(even - step, 2 * (1 - X) if not bad("c20") else 1)
def c21():
    "a throw can also be too hard: with an even pull of N it has to lie over (N - 1)(1 - x) and under N x/(1 + 2q) + N(1 - x) - 1. At N = 1 + 2q there is no room between"
    lo, hi = (lambda N: (N - 1) * (1 - X)), (lambda N: N * X / 3 + N * (1 - X) - 1); N = 3.3; kb = lambda a: 1. if a > X else 3.; d = .012
    if bad("c21"): hi = lambda N: 2 * lo(N)
    got = [fall(lambda a: N, w, .02, kb, h=4e-4) for w in (lo(N) - d, lo(N) + d, hi(N) - d, hi(N) + d)]; SAY["c21"] = "3 weights: %.3f to %.3f; 3.3 weights: %.3f to %.3f E; in step with the bend, 1 + e: (1 - x) e to e" % (lo(3), hi(3), lo(N), hi(N))
    e = .1; K = 1 + e; step = (lo(K), K * X + K * (1 - X) - 1); return near(lo(3), hi(3), 1e-9) and got[0][2] and got[0][0] > X and got[1][2] and got[1][0] < X and got[2][2] and not got[3][2] and near(step[0], e * (1 - X)) and near(step[1], e)
def c22():
    "why every drawn set of poles is drawn to a plane that lets lines in: what it weighs with its picture is a sum of squares"
    rnd = np.random.default_rng(7); ok = True
    for _ in range(300):
        D = 4; q = rnd.normal(size=6); p = rnd.normal(size=(6, D)); z = np.abs(p[:, -1]) + .02; d2 = ((p[:, None, :-1] - p[None, :, :-1]) ** 2).sum(-1); K = lambda h: (1 / (d2 + (z[:, None] + z[None] + 2 * h) ** 2) if not bad("c22") else 1 / (d2 + .1) - 1 / (d2 + (z[:, None] + z[None] + 2 * h) ** 2))
        u = [q @ K(h) @ q for h in (0, .1, .3)]; ok &= u[0] > u[1] > u[2] > 0
    return ok
ALL = [globals()["c%02d" % i] for i in range(23)]
def main():
    global BAD
    if "--mutants" in sys.argv:
        k = 0
        for f in ALL:
            BAD = f.__name__
            try: c = not f()
            except Exception: c = True
            k += c; print(BAD, "caught" if c else "NOT CAUGHT")
        print("%d of %d broken copies caught" % (k, len(ALL))); return k != len(ALL)
    k = 0
    for f in ALL:
        v = bool(f()); k += v; print(f.__name__, "ok  " if v else "FAIL", SAY.get(f.__name__, ""))
    print("%d of %d" % (k, len(ALL))); return k != len(ALL)
if __name__ == "__main__": sys.exit(main())
