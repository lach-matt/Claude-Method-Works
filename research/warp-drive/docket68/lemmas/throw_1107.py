#!/usr/bin/env python3.11
"""throw_1107.py: own code for THROW-1107.md (items 1107 and 1109). python3.11 -B throw_1107.py [--mutants | --numbers]
Each check tNN has one deliberately broken copy (MUT = its name) that must fail. Pairs: l = 0.667 nm; 10.607 um."""
import math, random, sys
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import zeta
MUT, NOTE, OUT = None, {}, []
G, C, HB, MU0 = 6.6743e-11, 299792458., 1.054571817e-34, 4e-7 * math.pi
PI, HE, ELL, BITS = math.pi, 4.135667696e-15, (0.667e-9, 10.607e-6), 1.4e28
X, Q = math.sqrt(.5), 1.                                      # pace at half our gravity; a push like ours
def hole(l):
    g5 = G * l; r = (BITS * 4 * g5 * HB * math.log(2) / (2 * PI**2 * C**3)) ** (1 / 3); return r, 3 * PI * r * r * C**4 / (8 * g5)
H = [hole(l) for l in ELL]; PUSH = [3 * C**4 / (4 * PI * G * l * l) for l in ELL]
def put(c, v, lab, w): OUT.append((c, v, lab, w))
def f2(v, n=2): return "; ".join("%.*g" % (n, a) for a in v)
def near(a, b, e=1e-6): return abs(a - b) <= e * max(abs(a), abs(b), 1e-300)
def m(n): return MUT == n

def turn(N, k, w, stop):
    """run the hole's own law of motion (y by ruler, p = push over weight) in a bulk with slope k(y) and a pull of N(a)
    weights; gives the pace a at which it turns, or stop if it gets there. No use is made of a kept energy."""
    def rhs(t, s):
        y, p, la = s; a = math.exp(la); g = math.sqrt(1 + p * p); v = a * p / g; return [v, a * k(y) * (g - N(a)), -k(y) * v]
    e1 = lambda t, s: s[1]; e2 = lambda t, s: s[2] - math.log(stop); e1.terminal = e2.terminal = True; e1.direction = -1
    p0 = math.sqrt((1 + w) ** 2 - 1) or 1e-7
    s = solve_ivp(rhs, (0, 400), [0, p0, 0], rtol=1e-10, atol=1e-13, events=[e1, e2], max_step=.05); return math.exp(s.y[2, -1])

def t01():
    "the rule: with pace a as the mark, a g = 1 + w - (sum of N da from a to 1). Turning points of 12 runs, 3 slopes, 4 pulls"
    ok = True
    for k in (lambda y: 1., lambda y: 1 + 2 * y, lambda y: .3 + 5 * y * y):
        for N in (lambda a: 3., lambda a: 2 / a, lambda a: 4 * a, lambda a: 3 if a > .8 else 1.5):
            for w in (.25,):
                f = lambda a: 1 + w - quad(N, a, 1, points=[.8] if a < .8 else None)[0] * (1 if not m("t01") else a) - a
                aa = np.linspace(.999, .05, 400); z = [a for a in aa if f(a) < 0]; root = brentq(f, z[0], z[0] + (aa[0] - aa[1])) if z else .05
                ok &= near(turn(N, k, w, .05), root, 2e-4)
    NOTE["t01"] = "12 runs"; return ok
def need(N, x, n=4001):
    "least throw: the greatest running sum of (N - 1) da on the way, never under nought"
    a = np.linspace(1, x, n); v = np.array([N(z) for z in a]) - 1; c = np.concatenate([[0], np.cumsum((v[1:] + v[:-1]) / 2 * (a[:-1] - a[1:]))]); return max(0, c.max())
def t02():
    "it is the running mean: 2.5 weights in the first third and nought after has a mean under one, and still sticks"
    N = lambda a: 2.5 if a > 1 - (1 - X) / 3 else 0.; mean = 2.5 / 3; w = need(N, X) if not m("t02") else max(0, (mean - 1) * (1 - X))
    a1, a2 = turn(N, lambda y: 1., w * .97, X), turn(N, lambda y: 1., w * 1.03 + 1e-9, X); put("throw asked when 2.5 weights pull over the first third only, mean 0.83", "%.3f E" % w, "computed", "t02")
    NOTE["t02"] = "%.3f E; turns at %.3f; %.3f" % (w, a1, a2); return mean < 1 and a1 > X + .01 and near(a2, X, 1e-3)
GS, QS = (.99, .9, .75, .5, .25, .1, .01), (0, .01, .1, .25, .5, 1, 2)
def t03():
    "the table: an even pull of 1 + 2q weights asks 2q(1 - x) E"
    T = [[2 * q * (1 - math.sqrt(g)) for q in QS] for g in GS]; ok = True
    for g in GS:
        for q in QS:
            w = need(lambda a: 1 + (2 if not m("t03") else 1) * q, math.sqrt(g)); ok &= near(w, 2 * q * (1 - math.sqrt(g)), 1e-9) or w < 1e-12; put("least throw, even pull: gravity %g of ours, push %g of ours" % (g, q), "%.4f E" % (2 * q * (1 - math.sqrt(g))), "exact", "t03")
    for g, r in zip(T, GS): NOTE["t03"] = NOTE.get("t03", "") + "\n      %5g " % r + " ".join("%7.4f" % z for z in g)
    return ok and near(T[1][5], .1026, 1e-2) and near(T[3][2], .0586, 1e-2)
def pw(p, x): return (-x * math.log(x) if abs(p - 1) < 1e-12 else x**p * (1 - x ** (1 - p)) / (1 - p))   # sum of (x/a)^p da
def least_p(q, x): return brentq(lambda p: (1 + 2 * q) * pw(p, x) - (1 - x), 0, 400) if q > 0 else 0.
def t04():
    "how much the pull has to grow for no throw: a step 1 + 2q at n at the least; by one power all the way x^-p"
    ok = True
    for q in (.1, .5, 1, 2):
        p = least_p(q, X); R = X ** -p; ok &= need(lambda a: (1 + 2 * q) * (X / a) ** (p if not m("t04") else p / 2), X) < 1e-5 and R > 1 + 2 * q and need(lambda a: (1 + 2 * q) * (X / a) ** (p * .98), X) > 1e-5
        put("pull at n over pull here, no throw, half our gravity, push %g: step at n; one power" % q, "%.3g; %.3g" % (1 + 2 * q, R), "exact; computed", "t04"); put("  the same in light's strength over the hill, f/V, down by", "%.3g; %.3g" % ((1 + 2 * q) ** 2, R * R), "exact; computed", "t04"); NOTE["t04"] = NOTE.get("t04", "") + " q %g: p %.2f R %.3g f %.3g here %.2f;" % (q, p, R, R * R, (1 + 2 * q) / R)
    rnd = random.Random(5)                                    # any growing pull with no throw begins at one weight or less
    for _ in range(300):
        v = sorted(rnd.uniform(0, 3) for _ in range(12)); v[-1] = 3.; N = lambda a: v[min(11, int((1 - a) / (1 - X) * 12))]
        if need(N, X) < 1e-9: ok &= v[0] <= 1
    return ok
def t05():
    "what makes the pull grow bends the bulk as well: pull ~ exp(L sqrt(k5) F) gives weights that grow by no more than a^-(3 L^2/4)"
    rnd = np.random.default_rng(3); ok = True; c = 3 if not m("t05") else 30
    for L in (.5, 1, 2, 4):                                   # k (5D): (ln a)'' = -(k5/3) F'^2, run on random F(y)
        for _ in range(20):
            b = rnd.uniform(0, 2, 6); y = np.linspace(0, .6, 6001); dF = np.abs(sum(b[j] * np.sin((j + 1) * y * 3 + b[-1]) for j in range(5)))
            k = .2 + np.concatenate([[0], np.cumsum((dF[1:] ** 2 + dF[:-1] ** 2) / 2 * np.diff(y))]) / c; F = np.concatenate([[0], np.cumsum((dF[1:] + dF[:-1]) / 2 * np.diff(y))])
            la = -np.concatenate([[0], np.cumsum((k[1:] + k[:-1]) / 2 * np.diff(y))]); lnN = L * F - np.log(k); sl = np.diff(lnN) / -np.diff(la); ok &= sl.max() <= 3 * L * L / 4 * 1.001
    Ls = [math.sqrt(4 * least_p(q, X) / 3) for q in (.1, 1)]; w = [max(0, (1 + 2 * q) * pw(1, X) - (1 - X)) for q in (.1, 1)]
    put("least tie L of the thread's pull to a turning field for no throw, push 0.1; 1", f2(Ls, 3), "computed, bound exact", "t05"); put("throw left with print's string in five directions (power 1, L^2 = 4/3), push 0.1; 1", f2(w, 2) + " E", "computed; L recalled", "t05"); NOTE["t05"] = "L %s; string leaves %s E" % (f2(Ls, 3), f2(w)); return ok
def t06():
    "however threads to our plane are let out, one by one, at any depth: what they take in all is N(1 - x) E. A cord that can be slack weighs over (1 + 2q) ln(1/x) E"
    rnd = random.Random(2); ok = True
    for _ in range(50):
        at = [rnd.uniform(X, 1) for _ in range(30)]; n = 3 / 30; paid = sum(n * (1 - a) if not m("t06") else 0 for a in at) + sum(n * (a - X) for a in at); ok &= near(paid, 3 * (1 - X), 1e-12)
    cord = [(1 + 2 * q) * math.log(1 / X) for q in (.1, 1)]; late = (1 - X) / (1 + 2 * Q); put("threads to our plane, even, 3 weights at n: taken in all", "%.3f E" % (3 * (1 - X)), "exact", "t06"); put("rest weight of a cord that runs out slack, at the least, push 0.1; 1", f2(cord, 3) + " E", "exact, if no stuff pulls harder than it weighs", "t06"); NOTE["t06"] = "0.879 E; cord %s E; taut for the last %.3f of %.3f" % (f2(cord, 3), late, 1 - X); return ok and cord[1] > 2 * (1 - X)
def t07():
    "threads that branch: a joint where one becomes two runs down to the hole, for every step down saves one thread's length"
    U = lambda yb: quad(lambda y: math.exp(-y), 0, yb)[0] + (2 if not m("t07") else .5) * quad(lambda y: math.exp(-y), yb, .35)[0]; v = [U(b) for b in np.linspace(0, .35, 8)]; return all(b < a for a, b in zip(v, v[1:]))
def t08():
    "a pull that keeps step with the bulk's bend, T = (1 + e) x weight at every depth, n's steps and all: throw e(1 - x), held past every plane with e to spare"
    rnd = random.Random(8); ok = True; e = 1e-3
    for _ in range(30):
        st = [(rnd.uniform(.05, .6), rnd.uniform(0, 2)) for _ in range(3)]
        def k(y, s=st): return 1 + y + sum(2 * q for d, q in s if y > d)
        T = (lambda y: (1 + e) * k(y)) if not m("t08") else (lambda y: 1 + e)
        y = np.linspace(0, .8, 8001); ks = np.array([k(z) for z in y]); a = np.exp(-np.concatenate([[0], np.cumsum((ks[1:] + ks[:-1]) / 2 * np.diff(y))])); J = np.cumsum([T(z) for z in y] * a) * (y[1] - y[0]); w = np.max(J - (1 - a)); ok &= w < 3 * e and all(T(z) >= k(z) for z in y[::50])
    return ok
def t09():
    "still poles beside a plane, any arrangement: a plane that lets lines in draws, one that shuts them out drives off. Poles set on the plane beforehand can do either"
    rnd = np.random.default_rng(1); ok = True
    for D in (3, 4):
        for _ in range(300):
            n = 5; q = rnd.normal(size=n); q -= q.mean(); p = rnd.normal(size=(n, D)); p[:, -1] = np.abs(p[:, -1]) + .05; im = p.copy(); im[:, -1] *= -1
            def U(h): return .5 * sum(q[i] * q[j] / (np.sum((p[i] - im[j])[:-1] ** 2) + (p[i, -1] + p[j, -1] + 2 * h) ** 2) ** ((D - 2) / 2) for i in range(n) for j in range(n))
            d = (U(1e-4) - U(0)) / 1e-4; s_in, s_out = +d, -d     # lines let in: images of the other sign, U -> -U; force = -dU/dh
            if m("t09"): s_in = -s_in
            ok &= s_in < 0 < s_out
    near_like = lambda h: 1 / (1 + h * h) - 2 / (100 + h * h)     # on the plane: +1 one off, -2 ten off; hole +1: in all nought
    ok &= near_like(.0) > near_like(1.) ; NOTE["t09"] = "600 sets; like pole near, opposites far: pushes"; return ok
def t10():
    "all the field that our plane bears round the hole, and what the hold's field has, over E"
    B = [math.sqrt(2 * MU0 * s) for s in PUSH]; U = [4 * PI * h[0] ** 3 * s for h, s in zip(H, PUSH)]; sh = [u / h[1] for u, h in zip(U, H)]; cl = [8 / PI * h[0] / l for h, l in zip(H, ELL)]
    if m("t10"): sh = [a * 10 for a in sh]
    w = 2 * (1 - X); held = [1.5e3 / H[0][1], 2.5 / H[1][1]]; put("most field round the hole that our plane bears (x = 1, falling as distance^2), over E", f2(sh), "computed, plain light", "t10"); put("  short of 0.586 E by", f2([w / a for a in sh]), "computed", "t10"); put("field that holds the hole, 1 to 2 kJ; 2 to 3 J, over E; short by", f2(held) + "; " + f2([w / a for a in held]), "READ, computed", "t10"); put("most field, T", f2(B), "computed", "t10")
    ln = [b * 4 * PI * h[0] ** 2 / HE for b, h in zip(B, H)]; NOTE["t10"] = "B %s T, %s E, short %s; hold's %s, short %s; lines %s" % (f2(B), f2(sh), f2([w / a for a in sh]), f2(held), f2([w / a for a in held]), f2(ln)); return all(near(a, b, 1e-6) for a, b in zip(sh, cl)) and near(B[0], 1.28e28, .01) and near(B[1], 8.03e23, .01)
def t11():
    "a hole with charge: at one and the same room it weighs up to twice as much, so its own field can set free up to 1.0 E and not 0.41 E; by 22 charges next to nothing"
    wt = lambda rm: 1 + rm * rm; top = wt(1.) - 1 if not m("t11") else .41                 # f = (1 - r+^2/r^2)(1 - r-^2/r^2), weight ~ r+^2 + r-^2, room ~ r+^3
    F = lambda r, rp, rm: (1 - rp**2 / r**2) * (1 - rm**2 / r**2); r = 50.; w2 = (1 - F(r, 1, 1)) * r * r; e22 = (22 / 5.1e14) ** 2 * .414; put("most that a charged hole's own field can set free at one room", "1.0 E", "exact (five directions, light of the bulk)", "t11"); put("  with the 22 charges that stay", "%.0e E" % e22, "computed on a READ count", "t11"); NOTE["t11"] = "top %.2f E; 22 charges %.1e E" % (top, e22); return near(w2, 2, 1e-3) and near(top, 1)
def t12():
    "the hole's answer into the depth, light of the whole bulk: even electric field: not nought but -(3/16) ln r / r^3, as a ball of metal; even magnetic field: nought"
    a = {1: 1.}; a[-1] = a[1] * 1 * 3 / ((-1) * 1 - 3); log = a[-1] * (-1) * 1 / (2 * -3 + 2) * (-1 if m("t12") else 1)       # powers r^s: a_s [s(s+2) - 3] = a_(s+2) (s+2)(s+4)
    f = lambda r: 1 - 1 / r**2; e = 1e-6; s = solve_ivp(lambda r, y: [y[1] / r**3, 3 * r * y[0] / f(r)], (1 + e, 400), [2 * e, 2 * (1 + 3 * e)], rtol=1e-12, atol=1e-16, method="DOP853", dense_output=True)
    r = np.linspace(4, 30, 400); M = np.array([r, 1 / r, np.log(r) / r**3, r**-3, np.log(r) / r**5, r**-5, np.log(r) / r**7, r**-7]).T; c = np.linalg.lstsq(M * r[:, None] ** 3, s.sol(r)[0] * r**3, rcond=None)[0]; c = c / c[0]
    mag = lambda r: r * r; d = 1e-4; L = lambda r: ((r + d / 2) * f(r + d / 2) * (mag(r + d) - mag(r)) - (r - d / 2) * f(r - d / 2) * (mag(r) - mag(r - d))) / d**2 - 4 * mag(r) / r; put("answer of the hole to an even electric field of a light of the whole bulk", "-(3/16) ln r / r^3 (drawn to the stronger field)", "exact; by numbers %.4f" % c[2], "t12"); NOTE["t12"] = "powers: %.4f; numbers: %.4f, %.4f" % (log, c[1], c[2]); return near(c[1], -.75, 1e-3) and near(c[2], log, .02) and abs(L(3.)) < 1e-5
def t13():
    "a field on our plane weakens the slope beside it: 2 x across - along is never over one, for any way of holding light; plain: 1 - 3x"
    rnd = np.random.default_rng(4); ok = True
    for _ in range(500):
        h = rnd.exponential(size=30); dm = rnd.random(30); dm /= dm.sum(); S = rnd.exponential() * 3; al, ac = (dm * np.sqrt(1 + S * h)).sum(), (dm / np.sqrt(1 + S * h)).sum(); ok &= (2 * ac - al if not m("t13") else 2 * al - ac) <= 1
    put("slope beside our plane in a field of weight x", "1 - 3x of what it was (plain); never over 1 in any home", "exact", "t13"); return ok
def ray(p): return math.sqrt(1 + p * p) - 1
def t14():
    "glow off one side, the hole's weight kept up: w = sqrt(1 + p^2) - 1"
    p0 = math.sqrt((1 + 2 * (1 - X)) ** 2 - 1); half = (1 / 3) / (PI / 4); ball = half * ((PI / 16) / (1 / 3)); S3 = quad(lambda t: math.cos(t) * math.sin(t) ** 2, 0, PI / 2)[0] / quad(lambda t: math.sin(t) ** 2, 0, PI / 2)[0]
    rows = [(n, g, [M * ray(g / M * c) for c in (1, half, ball)]) for n, g, M in (("1.34", 1.34, 1), ("1.21 (grown hole, 0.71 E asked)", 1.21, 1.211), ("0.34 (what does glow out, own size)", .34, 1))]
    if m("t14"): p0 = 2 * (1 - X)
    for n, g, v in rows: put("glow %s E all to one side: throw in one line; over half of all ways; off half a ball's skin" % n, f2(v, 2) + " E", "computed", "t14")
    bulk = .02 * .34; put("push asked, all in one line", "%.2f E/c" % p0, "exact", "t14"); put("the 2 in 100 of it that runs into the bulk, all to one side", "%.1e E" % ray(bulk), "estimate", "t14"); NOTE["t14"] = "asked %.3f; " % p0 + "; ".join("%s: %s" % (n[:4], f2(v, 2)) for n, g, v in rows) + "; bulk %.1e" % ray(bulk); return near(S3, half, 1e-9) and near(ray(p0), .5858, 1e-3) and near(1.211 * 2 * (1 - X), .71, .01)
def t15():
    "motion along our plane doesn't turn into depth; it makes the fall pay less"
    fall = lambda p: math.sqrt(1 + p * p) - math.sqrt(X * X + p * p); v = [fall(p) for p in (0, .5, 1, 2)]; NOTE["t15"] = f2(v, 3); return near(v[0], 1 - X) and all((b < a) != m("t15") for a, b in zip(v, v[1:]))
def t16():
    "past n: held just if the pull there is over (1 + 2q) g weights, g = (1 + w - sum N da)/x. Less pull on the way asks more there"
    ok = True; out = []
    for up in (0., .5, 1.):
        g = (1 - up * (1 - X)) / X; out.append((1 + 2 * Q) * g); g = g if not m("t16") else 1.5 * g
        for f, held in ((1.03, True), (.97, False)):
            if up == 1.: continue                                # at one weight it only hangs, t01's law is enough
            a = turn(lambda z: up if z > X else f * g, lambda y: 1., 0, .02); ok &= (a > .021) == held
    put("pull asked past n, push like ours, if 0; 0.5; 1 weight pulls on the way", "%.2f; %.2f; %.2f weights" % tuple(out), "exact", "t16"); NOTE["t16"] = f2(out, 3); return ok and near(out[2], 3) and near(out[0], 3 / X)
def t17():
    "drawn off to the other side first and let go: gives back just what was put in. From depth x there it comes to rest at depth x here"
    V = lambda a, N: a + N * (1 - a); ok = True
    for N in (1.2, 3): ok &= near(V(X, N) - 1, (N - 1) * (1 - X) if not m("t17") else N * (1 - X))
    return ok
def t18():
    "the first radius: while our plane still cuts it the hole has less than its weight; leaving asks at most r/l"
    r = [h[0] / l for h, l in zip(H, ELL)]; b = [(4 / 15) * 8 / PI * d**3 for d in (.5, 1.14)]; put("what 'nought' means: the first radius asks at most, a weight of thread pulling", f2(r) + " E", "estimate", "t18"); NOTE["t18"] = f2(r) + "; push at 0.5; 1.14 r off %s weights" % f2(b); return b[0] < .1 and near(b[1], 1 if not m("t18") else 2, .02)

# ---- item 1109: rows of magnets ----
def pair(a, d, n=3): return (1 - n * math.cos(a) ** 2) / d**n
def row_u(a, d, n=3, K=4000): return sum(pair(a, j * d, n) for j in range(1, K))
def row_F(a, d, n=3, K=4000): return sum(j * -n * pair(a, j * d, n) / (j * d) for j in range(1, K)) * -1   # force across a cut, + pulls
def t19():
    # second reader, 1107: the law for four ways here is for pairs of charges; for magnets (rings of current) it is cos 2t:
    # 35.3, 45 degrees and a push as hard as the pull (check_throw_1107.py, c11)
    "a straight even row, all at one angle: stretched, its pull goes as (3cos^2 - 1)/2; paid out at one spacing its magnetism has the other sign"
    d = 1.3; F0, ok = -row_F(0, d), True
    law = lambda a, n=3: (n * math.cos(a) ** 2 - 1) / (n - 1)
    for n in (3, 4):
        for a in (0, .4, .73, 1.2, PI / 2): ok &= near(row_F(a, d, n) / row_F(0, d, n), law(a, n) if not m("t19") else math.cos(a) ** 2, 1e-9)
    st = lambda a: (row_u(a, d * 1.0001) * 1. - row_u(a, d)) / (d * .0001); ok &= st(0) > 0 and st(PI / 2) < 0 and row_u(0, d) < 0 < row_u(PI / 2, d)
    A = [math.degrees(math.acos(math.sqrt(c))) for c in (5 / 9, 1 / 3, 1 / 2, 1 / 4)]; put("angle at which a stretched row pulls a third; nought (three ways of space; four)", "%.1f; %.1f; %.1f; %.1f degrees" % tuple(A), "exact", "t19"); put("push at 90 degrees over the pull in line (three ways; four)", "1/2; 1/3", "exact", "t19")
    put("energy a length of a row let out at one spacing, its magnetism alone: in line; at 90", "%.2f; +%.2f K/d^4" % (-2 * zeta(3), zeta(3)), "exact", "t19"); NOTE["t19"] = "angles " + f2(A, 3); return ok and near(row_u(0, 1), -2 * zeta(3), 1e-3)
def t20():
    "a stretched row pulls least at the end: as 1/length^4. And its most pull over its weight, if it weighs no more than its fields"
    fall = (1 / 2) ** (4 if not m("t20") else 0); sh = 6 * zeta(3) / 8; put("pull of a stretched row at twice the length", "1/16", "exact", "t20"); put("pull of touching round magnets over their weight a length, weight from their fields alone", "%.2f" % sh, "computed", "t20"); NOTE["t20"] = "%.3f; %.2f, so 3 weights at n ask %.2f E of row" % (fall, sh, 3 * math.log(1 / X) / sh); return fall < .1 and sh < 1
def t21():
    "the even slope turns no rod: along straight lines in every direction the pace's even part is the same"
    def along(th, s1):
        s = solve_ivp(lambda s, v: [v[2], v[3], -math.exp(-2 * v[0]) * v[3] ** 2, 2 * v[2] * v[3]], (0, s1), [0, 0, math.cos(th), math.sin(th)], rtol=1e-11, atol=1e-13); return math.exp(-s.y[0, -1])
    ev = lambda th: (along(th, .4) + along(th + PI, .4)) / 2; v = [ev(t) if not m("t21") else math.exp(.4 * math.cos(t)) for t in (0, .5, 1, PI / 2)]; NOTE["t21"] = f2(v, 9); return all(near(a, math.cosh(.4), 1e-8) for a in v)
def t22():
    "where gravity would win over the neighbours, its tide taken as (weight)(length/l)^2: the row then weighs 0.23 (l/d)^2 E"
    cost = zeta(3) * 3 * (4 / 9); pull = 6 * zeta(3); per = 3 * cost / pull; M = per * math.log(1 / X)      # a third of the pull: sin^2 = 4/9; K/d^3 from 3 weights; then links on the way
    if m("t22"): M /= 10
    one = M / math.log(1 / X) ** 2; put("weight of a row that pulls 3 weights and that gravity can turn to 41.8 degrees", "%.2f (l/d)^2 E or more; %.1f E with one magnet as long as the whole way" % (M, one), "computed, tide at its most", "t22"); put("  with links as long as the hole is wide (2r)", f2([M * (l / (2 * h[0])) ** 2 for l, h in zip(ELL, H)]) + " E", "computed", "t22"); NOTE["t22"] = "%.3f (l/d)^2; one magnet %.2f E; d = 2r: %s E" % (M, one, f2([M * (l / (2 * h[0])) ** 2 for l, h in zip(ELL, H)])); return near(per, 2 / 3) and near(M, .2310, 1e-3)
def t23():
    "a joint of like ends: pushes as hard as it pulled, over 0.46 of a link"
    F = sum(j * 6 / j**4 for j in range(1, 20000)); W = sum(j * 2 / j**3 for j in range(1, 200000)); reach = W / F; W2 = quad(lambda g: sum(j * 6 / (j + g) ** 4 for j in range(1, 3000)), 0, 400, limit=200)[0]
    if m("t23"): reach = 1.
    put("reach of the push between a turned half row and an unturned one", "%.3f of a link" % reach, "exact", "t23"); put("throw it gives, 3 weights strong, links d long", "%.2f (d/l) E; enough only from d = %.2f l, the way is %.2f l" % (3 * reach, 2 * (1 - X) / 3 / reach, math.log(1 / X)), "exact", "t23"); w = [3 * reach * 2 * h[0] / l for h, l in zip(H, ELL)]; put("  links as long as the hole is wide", f2(w) + " E; short by " + f2([2 * (1 - X) / a for a in w]), "computed", "t23"); NOTE["t23"] = "%.3f link; %s E, short %s; d asked %.2f l" % (reach, f2(w), f2([2 * (1 - X) / a for a in w]), 2 * (1 - X) / 3 / reach); return near(reach, W2 / F, 2e-2) and near(reach, zeta(2) / (3 * zeta(3)), 1e-4)
def t24():
    "nothing for free: turn out, stretch, turn back costs what stretching in line costs (200 drawn ways)"
    rnd = random.Random(6); ok = True
    for _ in range(200):
        d0, d1, a = rnd.uniform(1, 2), rnd.uniform(2, 4), rnd.uniform(0, PI / 2); u = lambda a, d: pair(a, d); out, back = u(a, d0) - u(0, d0), u(0, d1) - u(a, d1); st = quad(lambda d: 3 * (3 * math.cos(a) ** 2 - 1) / d**4, d0, d1)[0]
        ok &= near(out + st + (back if not m("t24") else 0), u(0, d1) - u(0, d0), 1e-7)
    return ok
def t25():
    "turning back takes (d/c)/(9.3 sqrt e), e the neighbours' energy over a link's weight; where gravity wins that is l/c or longer"
    w = lambda e: math.sqrt(72 * zeta(3) * e); k = w(1.); e = lambda dl: dl**2 * 3 / (4 * zeta(3)); T = [1 / w(e(d)) * d for d in (.3, .01, 1e-4)]; put("time to turn back just where gravity holds its own, over l/c", "%.2f at every size" % T[0], "computed, tide at its most", "t25"); NOTE["t25"] = "%.2f; %s l/c" % (k, f2(T, 3)); s = solve_ivp(lambda t, z: [z[1], (1 - z[1] ** 2) / z[0]], (0, 1), [1, 0], rtol=1e-11, atol=1e-13); put("time of a free fall to n at half our gravity, over l/c, by our clocks", "%.3f" % 1, "exact", "t25")
    return all(near(t, T[0], 1e-9) for t in T) and near(s.y[0, -1], (1 / X if not m("t25") else 1.5), 1e-8) and T[0] < 1
def t26():
    "drag of a spinning hole: falls as distance^4; in one l/c it turns what lies within r (spin x l/r)^(1/4)"
    out = [[(s * l / h[0]) ** .25 for l, h in zip(ELL, H)] for s in (1, 7.6e-8)]; sh = [o * h[0] / l for o, h, l in zip(out[0], H, ELL)]; put("drag of the hole's spin turns magnets out to: fullest spin; chance spin of a flash", f2(out[0]) + "; " + f2(out[1]) + " r", "estimate", "t26"); put("  share of the way, fullest spin", f2(sh), "estimate", "t26"); NOTE["t26"] = "%s; %s r; share %s" % (f2(out[0]), f2(out[1]), f2(sh)); return max(sh) < 1e-5 * (1 if not m("t26") else 1e-6)
ALL = [globals()["t%02d" % i] for i in range(1, 27)]
def main():
    global MUT
    a = sys.argv[1] if len(sys.argv) > 1 else ""
    if a == "--mutants":
        got = 0
        for f in ALL:
            MUT = f.__name__
            try: bad = not f()
            except Exception: bad = True
            got += bad; print(MUT, "caught" if bad else "NOT CAUGHT")
        print("%d of %d broken copies caught" % (got, len(ALL))); return got != len(ALL)
    good = 0
    for f in ALL:
        NOTE.pop(f.__name__, None); v = bool(f()); good += v
        if a != "--numbers": print(f.__name__, "ok  " if v else "FAIL", NOTE.get(f.__name__, ""))
    if a == "--numbers":
        for o in OUT: print("\t".join(o[:3]) + "\tthrow_1107.py " + o[3])
    else: print("%d of %d" % (good, len(ALL)))
    return good != len(ALL)
if __name__ == "__main__": sys.exit(main())
