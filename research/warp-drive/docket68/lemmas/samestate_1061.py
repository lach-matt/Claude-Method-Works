#!/usr/bin/env python3
"""samestate_1061.py: the sums of SAMESTATE-1061.md (item 1061): a plane that leads the bulk from one state back to the same state. Own code; amounts only.
Units in the plane sums: k5 = 1, lengths in one over the field's weight. l: the bend's length; r: the hole's radius; s: our plane's push.
exact: a01 a02 a06 a07 a08 a10 a11 a12 a13 a14 a16 a19   computed: a03 a04 a05 a09 a15   estimate: a17 a18 a20 a21   words: a22
python3.11 -B samestate_1061.py --selftest | --mutants | --lean | --words
Second reader: CHECK-HOME-1061.md; no sum of this file had to change."""
import functools, itertools, math, os, re, subprocess, sys, tempfile, time
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np, sympy as sp
from scipy.sparse import csc_matrix
from scipy.sparse.linalg import spsolve
from scipy.integrate import quad
HERE = os.path.dirname(os.path.abspath(__file__)); LEAN = "/root/sci/bin/lean/lean"; PI = math.pi
D68 = os.environ.get("DOCKET68", "/home/user/Claude-Method-Works/research/warp-drive/docket68")
G4, C, HB, MU0, EV = 6.6743e-11, 299792458.0, 1.054571817e-34, 4e-7 * PI, 1.602176634e-19
LP2, ELLS, BODY = HB * G4 / C**3, (0.667e-9, 10.607e-6), 2.5e28
near = lambda a, b, t=.02: abs(a - b) <= t * max(abs(a), abs(b), 1e-300)

# ---- the law along one way with gravity in full: everything may hang on the angle and on two more fields
th, x1, x2, p0, p1, p2, H, c, b = sp.symbols("theta x1 x2 p0 p1 p2 H c b"); Q, P = [th, x1, x2], [p0, p1, p2]
def reduced(n, V, F, al, Z):
    """the law's density over e^(nA), by own count: n ways lie flat in the plane, H = A'. F: gravity's strength (1 over), al: its longer term (Gauss and Bonnet's), Z: stiffness"""
    d = lambda f: sum(sp.diff(f, q) * p for q, p in zip(Q, P)); R = sp.Rational
    return R(n * (n - 1), 2) * F * H**2 + n * d(F) * H - al * R(n * (n - 1) * (n - 2) * (n - 3), 6) * H**4 - d(al) * R(2 * n * (n - 1) * (n - 2), 3) * H**3 \
        - sum(Z[i][j] * P[i] * P[j] for i in range(3) for j in range(3)) / 2 - V
def law(n, V, F, al, Z):
    l = reduced(n, V, F, al, Z); u = [H] + P; lu = [sp.diff(l, a) for a in u]; M = [sp.diff(lu[i], u[j]) for i in range(4) for j in range(4)]
    adv = [sum(sp.diff(f, q) * p for q, p in zip(Q, P)) for f in lu]
    rhs = [n * l - n * H * lu[0] - adv[0]] + [sp.diff(l, Q[i]) - n * H * lu[i + 1] - adv[i + 1] for i in range(3)]
    con = sum(a * f for a, f in zip(u, lu)) - l; args = Q + P + [H, c, b]
    return tuple(sp.lambdify(args, e, "numpy", cse=True) for e in (M, rhs, con))
def wide(vals, y): return np.array([np.broadcast_to(v, y[0].shape) for v in vals], dtype=y.dtype)
def slopes(fs, y, c_, b_):
    a = list(y) + [c_, b_]; m = wide(fs[0](*a), y).reshape(4, 4, -1).transpose(2, 0, 1); s = np.linalg.solve(m, wide(fs[1](*a), y).T[..., None])[..., 0].T
    return np.array([y[3], y[4], y[5], s[1], s[2], s[3], s[0]])
def rest(fs, g, c_, b_, sign):
    """a place of rest and its bend, from the fields' law and gravity's rule with nothing moving"""
    z = np.array(g, float)
    def res(z):
        y = np.array([z[0], z[1], z[2], 0 * z[0], 0 * z[0], 0 * z[0], sign * z[3]])[:, None]; a = list(y) + [c_, b_]; r = wide(fs[1](*a), y)[:, 0]
        return np.array([r[1], r[2], r[3], wide([fs[2](*a)], y)[0, 0]])
    for _ in range(80):
        J = np.array([res(z + 1e-30j * np.eye(4)[k]).imag / 1e-30 for k in range(4)]).T; dz = np.linalg.solve(J, res(z.astype(complex)).real); z = z - dz
        if abs(dz).max() < 2e-15: break
    return z
def cheb(N):
    x = np.cos(PI * np.arange(N + 1) / N); w = np.r_[2, np.ones(N - 1), 2] * (-1.)**np.arange(N + 1); X = np.tile(x, (N + 1, 1)).T; D = np.outer(w, 1 / w) / (X - X.T + np.eye(N + 1))
    D -= np.diag(D.sum(1)); return D[::-1, ::-1], x[::-1]
def nodes(L, E, N):
    D, x = cheb(N); e = L * np.linspace(0, 1, E + 1)**1.3; return D, np.concatenate([e[i] + (e[i + 1] - e[i]) * (x + 1) / 2 for i in range(E)]), np.repeat(2 / np.diff(e), N + 1)
def plane(fs, c_, b_, g, L=36., E=24, N=16, turns=1, most=12):
    """one full turn, flat and still: both halves laid on one another, all pieces at once by Newton's road. c (the hill's floor) is found, for a flat plane needs it. The two halves'
    bends at the middle are NOT joined by hand: that they fit is the check (None if it fails)"""
    D, s, sc = nodes(L, E, N); n1, nn = N + 1, len(s); RL = rest(fs, g, c_, b_, 1)
    f = lambda w: np.array([RL[0] + 4 * turns * np.arctan(np.exp(w)), RL[1] + 0 * w, RL[2] + 0 * w, 2 * turns / np.cosh(w), 0 * w, 0 * w, -RL[3] * np.tanh(w)]); Y = np.vstack([f(-s), f(s)])
    idx = lambda v, i: v * nn + i; M = 14 * nn + 1
    for it in range(most):
        both = lambda cc: (rest(fs, RL, cc, b_, 1), rest(fs, [RL[0] + 2 * PI * turns, RL[1], RL[2], RL[3]], cc, b_, -1)); h = 1e-6; R0 = both(c_); up, dn = both(c_ + h), both(c_ - h); RL = R0[0]
        rows, cols, vals, res = [], [], [], np.zeros(M)
        def put(r, k, v): rows.append(np.ravel(r)); cols.append(np.ravel(k)); vals.append(np.ravel(np.asarray(v, float)))
        for side, sg in ((0, -1.), (1, 1.)):
            y = Y[7 * side:7 * side + 7]; fy = slopes(fs, y, c_, b_); J = np.array([slopes(fs, y + 1e-30j * np.eye(7)[k][:, None], c_, b_).imag / 1e-30 for k in range(7)]).transpose(1, 0, 2)
            dc = slopes(fs, y.astype(complex), c_ + 1e-30j, b_).imag / 1e-30
            for e in range(E):
                I = np.arange(e * n1, (e + 1) * n1); dy = (y[:, I] @ D.T) * sc[I]
                for v in range(7):
                    rr = idx(7 * side + v, I[1:]); res[rr] = (dy[v] - sg * fy[v, I])[1:]; A, B = np.meshgrid(rr, idx(7 * side + v, I), indexing="ij"); put(A, B, (D * sc[I][:, None])[1:])
                    for k in range(7): put(rr, idx(7 * side + k, I[1:]), -sg * J[v, k, I[1:]])
                    put(rr, np.full(N, M - 1), -sg * dc[v, I[1:]])
                    if e: r0 = idx(7 * side + v, I[0]); res[r0] = y[v, I[0]] - y[v, I[0] - 1]; put([r0, r0], [idx(7 * side + v, I[0]), idx(7 * side + v, I[0] - 1)], [1, -1])
        free = [idx(v, 0) for v in range(14)] + [M - 1]; k = 0
        for v in range(6): res[free[k]] = Y[v, 0] - Y[7 + v, 0]; put([free[k]] * 2, [idx(v, 0), idx(7 + v, 0)], [1, -1]); k += 1
        res[free[k]] = Y[0, 0] - (RL[0] + PI * turns); put([free[k]] * 2, [idx(0, 0), M - 1], [1, -(up[0][0] - dn[0][0]) / (2 * h)]); k += 1
        for side, sg in ((0, 1.), (1, -1.)):
            dR = (up[side] - dn[side]) / (2 * h)
            for v, t, q in ((0, R0[side][0], dR[0]), (1, R0[side][1], dR[1]), (2, R0[side][2], dR[2]), (6, sg * R0[side][3], sg * dR[3])):
                res[free[k]] = Y[7 * side + v, -1] - t; put([free[k]] * 2, [idx(7 * side + v, nn - 1), M - 1], [1, -q]); k += 1
        dz = spsolve(csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(M, M)), -res); size = abs(dz).max(); lam = min(1, 1.5 / size)
        Y = Y + lam * dz[:-1].reshape(14, nn); c_ = c_ + lam * dz[-1]
        if size < 1e-11: break
        if not (.1 < c_ < .9) or not np.isfinite(size) or (it > 5 and size > .5): break                          # lost its way: counted as not found
    return dict(s=s, sc=sc, D=D, n1=n1, L=Y[:7], R=Y[7:], c=c_, restL=R0[0], restR=R0[1], fit=abs(Y[6, 0] - Y[13, 0]), done=size < 1e-9, k=(Y[6, -1], -Y[13, -1]))
def summed(r, f):
    """whole sum over one half, piece by piece"""
    N = r["n1"] - 1; x = np.cos(PI * np.arange(N + 1) / N)[::-1]; w = np.linalg.solve(np.vander(x, N + 1, increasing=True).T, np.array([(1 - (-1.)**(j + 1)) / (j + 1) for j in range(N + 1)]))
    return float(sum((f[i:i + N + 1] * w).sum() / r["sc"][i] for i in range(0, len(f), N + 1)))
cs, sn, R_ = sp.cos, sp.sin, sp.Rational
def uneven(seed=None):
    """a law in which every amount hangs unevenly on the angle and on two more fields; with a seed: all its numbers thrown"""
    g = np.random.default_rng(seed); t = (lambda a: a) if seed is None else (lambda a: a * sp.Float(round(float(g.uniform(-1, 1)), 3))); ph = (lambda a: a) if seed is None else (lambda a: sp.Float(round(float(g.uniform(0, 6.28)), 3)))
    f2 = R_(3, 10)
    V = f2 * (1 - cs(th) + t(R_(1, 5)) * sn(2 * th) + t(R_(1, 20)) * cs(3 * th)) + (x1 - t(R_(1, 5)) * sn(th + ph(R_(1, 2))))**2 * (1 + t(R_(1, 4)) * sn(th)) + R_(3, 4) * (x2 - t(R_(1, 10)) * cs(2 * th + ph(0)) - t(R_(1, 5)) * x1)**2 + x1**4 / 10 - c
    F = 1 + t(R_(1, 20)) * cs(th + ph(R_(3, 10))) + t(R_(1, 40)) * sn(2 * th) + t(R_(1, 20)) * x1; al = R_(1, 50) + t(R_(1, 100)) * sn(th) + t(R_(1, 200)) * cs(3 * th) + t(R_(1, 100)) * x2
    Z = [[f2 * (1 + t(R_(1, 6)) * cs(th - ph(R_(2, 5))) + t(R_(1, 10)) * sn(2 * th)), t(R_(1, 40)) * sn(th), 0], [t(R_(1, 40)) * sn(th), 1 + t(R_(1, 5)) * sn(th), t(R_(1, 20)) * cs(th)], [0, t(R_(1, 20)) * cs(th), 1 + x1**2 / 5]]
    return V, F, al, Z
plain = lambda: (R_(3, 10) * (1 - cs(th) + sn(2 * th) / 5) + (x1**2 + x2**2) / 2 - c, sp.Integer(1), sp.Integer(0), [[R_(3, 10), 0, 0], [0, 1, 0], [0, 0, 1]])
@functools.lru_cache(None)
def solved(which, n=4, add=0, b_=0.):
    """add 1: a term that counts the turns, b * theta; 2: a filling tied to the angle, (b theta)^2/2"""
    V, F, al, Z = plain() if which == "plain" else uneven(None if which == "all" else which); V = V + (0, b * th, (b * th)**2 / 2)[add]; fs = law(n, V, F, al, Z); k0 = 2.4 / (2 * (n - 1))
    g = [-.35, 0, 0, k0]; small = isinstance(which, int)
    if small:                                                                                # where the lowest valley lies, by looking
        v = sp.lambdify(Q, V.subs({c: 0, b: b_}), "numpy"); T, X, Y = np.meshgrid(np.linspace(-2, 2, 81), np.linspace(-.5, .5, 41), np.linspace(-.5, .5, 41), indexing="ij"); i = np.unravel_index(np.argmin(v(T, X, Y)), T.shape); g = [T[i], X[i], Y[i], k0]
    r = plane(fs, .36 if n == 4 else .35, b_, g, *((30., 14, 14, 1, 14) if small else ()))
    far = [(float(sp.N(F.subs(dict(zip(Q, map(float, r[q][:3]))))) if F != 1 else 1), float(sp.N(sp.sympify(al).subs(dict(zip(Q, map(float, r[q][:3]))))))) for q in ("restL", "restR")]; r["far"] = far
    return r

# ---- 1, 2: the law, and one state on both sides
def a01(m=0):
    """gravity with its longer term, both hanging on fields, told along one way: from the shape's own bends by pairs of ways, own road. n = 4 (five directions) and n = 7 (all eight)"""
    w = sp.Symbol("w"); A = sp.Function("A")(w); F, al = sp.Function("F")(w), sp.Function("a")(w); h = sp.diff(A, w); ok = True
    for n in (4, 7):
        flat, deep = -h**2, -(sp.diff(h, w) + h**2); ch = math.comb; RR = 2 * (ch(n, 2) * flat + n * deep); GB = 8 * (3 * ch(n, 4) * flat**2 + 3 * ch(n, 3) * deep * flat)
        full = sp.exp(n * A) * (F * RR + al * GB) / 2; edge = sp.exp(n * A) * (-n * F * h + al * sp.Rational(2 * n * (n - 1) * (n - 2), 3) * h**3)
        mine = reduced(n, 0, sp.Symbol("F_"), sp.Symbol("a_"), [[0] * 3] * 3).subs({H: h, sp.Symbol("F_"): F, sp.Symbol("a_"): al})
        mine = sp.exp(n * A) * (mine + n * sp.diff(F, w) * h - sp.Rational((2 + m) * n * (n - 1) * (n - 2), 3) * sp.diff(al, w) * h**3); ok &= sp.simplify(sp.expand(full - mine - sp.diff(edge, w))) == 0
    k, F0, a0, V0 = sp.symbols("k F0 a0 V0"); l = reduced(4, V0, F0, a0, [[0] * 3] * 3); rule = H * sp.diff(l, H) - l
    return ok and sp.expand(rule.subs(H, k) - (6 * F0 * k**2 - 12 * a0 * k**4 + V0)) == 0, "at rest 6 F k^2 - 12 a k^4 = -V, the record's rule"
def a02(m=0):
    """any law on a circle has one value at theta and theta + 2 pi n, whatever its numbers: thirty thrown functions of four angles and a field, all sixteen rooms of four planes that cross"""
    g = np.random.default_rng(1); ok = True; worst = 0
    for _ in range(30):
        ks = g.integers(-4, 5, (40, 4)); ps = g.uniform(0, 6, 40); cf = g.normal(size=40); f = lambda t, x: float((cf * np.cos(ks @ t + ps) * (1 + x * ps / 9 + x * x)).sum()) + (m * .01 * t[0]); t0 = g.uniform(0, 6, 4); x = g.normal()
        v = [f(t0 + 2 * PI * np.array(z), x) for z in itertools.product((0, 1), repeat=4)]; worst = max(worst, max(v) - min(v)); ok &= max(v) - min(v) < 1e-11
    return ok, "sixteen rooms alike to %.0e" % worst
def a03(m=0):
    """solved with gravity in full, uneven in every amount, in five and in all eight directions: the two bends, strengths and longer terms far off agree; the bend fits at the middle though it wasn't joined"""
    out = []; ok = True
    for n in (4, 7):
        r = solved("all", n, 1, .02 * m); gap = abs(r["k"][0] - r["k"][1]); far = max(abs(x - y) for x, y in zip(*r["far"])); ok &= r["done"] and r["fit"] < 1e-9 and gap < 1e-12 and far < 1e-12; out.append("n=%d k=%.12f gap %.0e fit %.0e strength %.6f longer %.6f" % (n, r["k"][0], gap, r["fit"], *r["far"][0]))
    return ok, "; ".join(out)
def a04(m=0):
    """not one law but any: twelve laws with all their numbers thrown. Wherever the plane is found the two bends agree, and it fits at the middle"""
    gaps, ks, fits = [], [], []
    for s in range(1, 13):
        try: r = solved(s)
        except Exception: continue
        if r["done"] and r["fit"] < 1e-7: gaps.append(abs(r["k"][0] - r["k"][1])); ks.append(r["k"][0]); fits.append(r["fit"])
    return len(gaps) >= 6 + 9 * m and max(gaps) < 1e-12 and max(ks) - min(ks) > .002, "%d of 12 laws solved (the others: Newton lost its way, no verdict), bends %.4f to %.4f, worst gap %.0e" % (len(gaps), min(ks), max(ks), max(gaps))
def a05(m=0):
    """the same hill with a term that counts turns: the plane is still there, flat, and its sides are unlike; the gap goes as the term. So too with a filling tied to the angle"""
    r1, r2, f = solved("plain", 4, 1, .02), solved("plain", 4, 1, .01 + .01 * m), solved("plain", 4, 2, .1); g = [(r["k"][1] - r["k"][0]) / (r["k"][0] + r["k"][1]) for r in (r1, r2, f)]
    rule = lambda r: (r["k"][0]**2 - r["k"][1]**2) * 6
    return all(r["done"] and r["fit"] < 1e-9 for r in (r1, r2, f)) and near(g[0] / g[1], 2, .03) and near(rule(r1), 2 * PI * .02, 1e-9) and abs(g[2]) > .05, "lean a = %.4f, %.4f for b = 0.02, 0.01; filling tied on: %.4f" % tuple(abs(x) for x in g)
def a06(m=0):
    """a filling tied to the angle, energy (q + u theta)^2/2: theta -> theta + 2 pi with q -> q - 2 pi u changes nothing; with q kept it does. If the layer carries a sheet that takes the step, the sides are alike"""
    q, u, t = sp.symbols("q u t"); E = lambda q, t: (q + u * t)**2 / 2; step = 2 * sp.pi * u * (1 + m)
    return sp.expand(E(q - step, t + 2 * sp.pi) - E(q, t)) == 0 and sp.expand(E(q, t + 2 * sp.pi) - E(q, t)) != 0, "home with the filling a step off: unlike by %s" % sp.factor(E(q, t + 2 * sp.pi) - E(q, t))
def a07(m=0):
    """the angle comes home and another field doesn't: hill |z^2 - e^(i theta)|^2 + e Re z is one on the circle, its valley is z = e^(i theta/2), and a full turn leads from z = 1 to z = -1, where the hill is 2 e lower"""
    t, e = sp.symbols("t e", real=True); z = sp.exp(sp.I * t / (2 - m)); hill = lambda z, t: sp.Abs(z**2 - sp.exp(sp.I * t))**2 + e * sp.re(z); a, b_ = hill(z.subs(t, 0), 0), hill(z.subs(t, 2 * sp.pi), 2 * sp.pi)
    return sp.simplify(hill(z, t) - e * sp.cos(t / 2)) == 0 and sp.simplify(a - b_ - 2 * e) == 0, "another sheet: unlike by 2e"

# ---- 3: the layer
def a08(m=0):
    """outside any layer, its halves as unlike as you like, the clocks' slope is a mirror image about one place: A = a + b w - 1/2 sum push(s)|w - s|; like bends make b = 0, and both straight parts cross at the push's middle"""
    w, a, k = sp.symbols("w a k"); s1, s2, s3, u1, u2, u3 = sp.symbols("s1 s2 s3 u1 u2 u3"); mid = (u1 * s1 + u2 * s2 + u3 * s3) / (u1 + u2 + u3) + m
    right = a - sum(u * (w - s) for u, s in ((u1, s1), (u2, s2), (u3, s3))) / 2; left = a + sum(u * (w - s) for u, s in ((u1, s1), (u2, s2), (u3, s3))) / 2; d = sp.Symbol("d")
    return sp.simplify(right.subs(w, mid + d) - left.subs(w, mid - d)) == 0, "exact, gravity in full: push is - A'' there"
def a09(m=0):
    """the far bend by adding up, not by the rule: k on the other side = a third of all the push less k on this side. Like bends with the plain angle; with a turn counted the sum gives the other bend that the rule gives.
    Where the straight parts cross against the middle of the push, found apart; and the halves are unlike"""
    r = solved("plain"); k = r["k"][0]; push = lambda y: .3 * y[3]**2 + y[4]**2 + y[5]**2; tot = [summed(r, push(r[x])) for x in "LR"]; first = [summed(r, r["s"] * push(r[x])) for x in "LR"]; mid = (first[1] - first[0]) / sum(tot)
    bad = solved("plain", 4, 1, .02); other = lambda r: sum(summed(r, push(r[x])) for x in "LR") / 3 - r["k"][0]; gap, gap2, lean_ = other(r) - k, other(bad) - bad["k"][1], other(bad) - bad["k"][0]
    cR = summed(r, r["R"][6] + k); cL = -summed(r, r["L"][6] - k); cross = (cR - cL) / (2 * k); far = lambda x: abs(r[x][0] - r["rest" + x][0]); i = np.argmin(abs(r["s"] - 9.)); j = np.argmin(abs(r["s"] - 12.))
    rate = [math.log(far(x)[i] / far(x)[j]) / (r["s"][j] - r["s"][i]) for x in "LR"]; x = [r["s"][i] + (mid if q == "L" else -mid) for q in "LR"]; amp = far("L")[i] * math.exp(rate[0] * x[0]) / (far("R")[i] * math.exp(rate[1] * x[1]))
    return abs(gap) < 1e-11 and abs(gap2) < 1e-10 and abs(lean_ + m * 9) > .03 and near(cross, mid, 1e-7 if not m else 1e-16) and near(rate[0], rate[1], 2e-3) and abs(math.log(amp)) > .1, \
        "other bend added up: off by %.0e; counted: %.4f against %.4f, as the rule to %.0e. Cross %.9f, middle %.9f; fall-off %.3f, %.3f; tails %.2f to 1" % (gap, other(bad), bad["k"][0], gap2, cross, mid, *rate, amp)
def a10(m=0):
    """the hole minds a shift d of a thin sheet by -(1/15) d^4: a closed road. Energy along the sheet R^2 cos^2(u) sqrt(1 + f R^2 u'^2), f = 1 - 1/R^2; u = d/R solves the small-shift law outright; put in, second order gives nought, fourth -1/15; lines +(2/5)(b^2/2) d^2"""
    R, d, u = sp.symbols("R d u", positive=True); f = 1 - 1 / R**2; U = d / R; law_ = sp.diff(f * R**4 * sp.diff(U, R), R) + 2 * R**2 * U; s = f * R**2 * sp.diff(U, R)**2
    L2 = R**2 * (s / 2 - U**2); two = sp.integrate(sp.expand(L2), (R, 1, sp.Symbol("X", positive=True))) + sp.Symbol("X", positive=True) * d**2 / 2        # a flat sheet cut at the far ball gives -X d^2/2
    L4 = R**2 * (U**4 / 3 - s * U**2 / 2 - s**2 / 8); four = sp.integrate(sp.expand(L4), (R, 1, sp.oo)); lines = sp.integrate(sp.expand((U**2 + s / 2) / R**2), (R, 1, sp.oo))
    return sp.simplify(law_) == 0 and sp.limit(two, sp.Symbol("X", positive=True), sp.oo) == 0 and four == -sp.Rational(1 + m, 15) * d**4 and lines == sp.Rational(2, 5) * d**2, "0, %s, lines %s" % (four, lines)
def radius(N, ell): return (4 * N * math.log(2) * LP2 * ell / (2 * PI**2))**(1 / 3)
def push(ell): return 3 * C**4 / (4 * PI * G4 * ell**2)
def lines_e(n, r, ell): return (n * 2 * PI * HB / EV / (4 * PI * r * r))**2 / (2 * MU0) / push(ell)
def a11(m=0):
    """a layer of depths z, its middle at nought, pulls as (4/15)<(x + z)^3> - S x. With w^2 = <z^2> and lopsidedness g = <z^3>/w^3 the hole finds a place of rest just if w^2 (4/5 + (1/2.795)^(2/3) g^(2/3)) < S: lopsided costs a layer thinner by sqrt(1 + 0.63 g^(2/3)), and no mirror"""
    K = lambda g: 1 / (.8 + (1 / (2 / 3 * math.sqrt(1.25) * 15 / 4))**(2 / 3) * g**(2 / 3) * (1 + m))
    ok = True
    for g in (0., .3, 1., 2.):
        S = 1e-8; lo, hi = 0., 2 * S                                                                                                        # by own search: is there a falling nought of the pull?
        def held(v):
            x = np.linspace(-4e-4, 4e-4, 160001); F = 4 / 15 * (x**3 + 3 * x * v + g * v**1.5) - S * x; i = np.where((F[:-1] > 0) & (F[1:] <= 0))[0]; return len(i) > 0
        for _ in range(40): mid = (lo + hi) / 2; lo, hi = (mid, hi) if held(mid) else (lo, mid)
        ok &= near(lo, S * K(g), 2e-3)
    return ok and near((1 / (2 / 3 * math.sqrt(1.25) * 15 / 4))**(2 / 3) / .8, .63, .01), "factors %s for g = 0.3, 1, 2" % ", ".join("%.2f" % math.sqrt(K(0) / K(g)) for g in (.3, 1, 2))
def a12(m=0):
    """ours. Hold S = (pi/8)(r/l) bare, + (4/5) b^2/2 with lines. Widest depth w and thickness t = w/0.907 (a plain turn); at strength one t is 1.8e-22; 2.2e-20 m. With lines the fewest grow by the same factor"""
    w0 = PI / math.sqrt(12); r = [radius(BODY, e) for e in ELLS]; S = [PI / 8 * r[0] / ELLS[0], PI / 8 * r[1] / ELLS[1] + .8 * lines_e(10500, r[1], ELLS[1]), PI / 8 * r[1] / ELLS[1]]
    t = lambda i, g: math.sqrt(S[i] / (.8 + .504 * g**(2 / 3))) * r[min(i, 1)] / w0; one = [HB * C / (x * 1e12 * EV) for x in (1100, 8.9)]; g0 = ((S[0] * r[0]**2 / (w0 * one[0])**2 - .8) / .504)**1.5
    grow = [math.sqrt(1 + .63 * g**(2 / 3)) for g in (.41, 1)]
    ok = near(t(0, 0), 7.4e-22, .02) and near(t(0, .41), 6.35e-22, .02) and near(one[0], 1.8e-22, .02) and near(one[1], 2.2e-20, .02) and near(g0, 128 * (1 + m), .03) and near(t(1, 0), one[1], .03) and t(2, 0) < one[1] / 25
    return ok, "0.667 nm, bare: t under %.1e even, %.1e at 0.41, %.1e at 1; strength one has %.1e, lopsided up to %.0f. 10.607 um: bare %.1e; with 10,500 lines %.1e for %.1e, no room: %.0f lines at 0.41, %.0f at 1" % (t(0, 0), t(0, .41), t(0, 1), one[0], g0, t(2, 0), t(1, 0), one[1], 10500 * grow[0], 10500 * grow[1])
def lop(f, n=200001):
    """lopsidedness of a turn's push in the hill f(theta), one valley, no gravity: depth runs as sum d theta/sqrt(2 f), push as sqrt(2 f) d theta"""
    t = np.linspace(0, 2 * PI, 20001); v = f(t); i = np.argmin(v); t0 = t[i]
    for _ in range(40):
        h = 1e-5; g1 = (f(t0 + h) - f(t0 - h)) / (2 * h); g2 = (f(t0 + h) - 2 * f(t0) + f(t0 - h)) / h**2; t0 -= g1 / g2
    y = np.linspace(-16, 16, n); q = t0 + PI + 2 * np.arctan(np.sinh(y)); e = np.sqrt(np.maximum(2 * (f(q) - f(t0)), 1e-300)); dq = 2 / np.cosh(y); ok = (y > -13) & (y < 13); y, e, dq = y[ok], e[ok], dq[ok]
    z = np.concatenate([[0], np.cumsum((dq / e)[1:] + (dq / e)[:-1]) * (y[1] - y[0]) / 2]); u = e * dq; u /= u.sum(); z = z - (u * z).sum(); w = math.sqrt((u * z * z).sum()); return (u * z**3).sum() / w**3, w
def a13(m=0):
    """how unlike may the halves be? Even hill: nought. 1 - cos + a sin 2 theta: numbers; a second hollow drives it up, so no law in general holds it small"""
    g = [lop(lambda t, a=a: 1 - np.cos(t) + a * np.sin(2 * t)) for a in (0., .1, .2, .3, .45)]; two = [lop(lambda t, e=e: (1 - np.cos(t)) * (1 - np.cos(t - 5.3) + e)) for e in (1e-2, 1e-4)]
    v = [abs(x[0]) for x in g]; return v[0] < 1e-6 + m * -1 and all(x < y for x, y in zip(v, v[1:4])) and max(v) < 1 and abs(two[1][0]) > abs(two[0][0]) > 1, "lopsidedness %s at a = 0, 0.1, 0.2, 0.3, 0.45; with a second hollow nearly as deep: %.1f, %.1f" % (", ".join("%.2f" % x for x in v), abs(two[0][0]), abs(two[1][0]))

# ---- 2: what may not be in the law, and what known things force in
def cliff(k):
    s = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)]; I = np.eye(2); kr = lambda l: functools.reduce(np.kron, l)
    return [kr([s[2]] * j + [a] + [I] * (k - j - 1)) for j in range(k) for a in s[:2]] + [kr([s[2]] * k)]
def renames(G, sg, conj):
    d = len(G[0]); g = np.random.default_rng(3); X = g.normal(size=(d, d)) + 1j * g.normal(size=(d, d))
    for M, s in zip(G, sg): X = (X + s * (M @ X @ (M.conj() if conj else M))) / 2
    return abs(X).max() > 1e-9
def a14(m=0):
    """matter of 8 directions tied to fields by matrices of its own. One field: its sign is a mere name. Four fields (32 parts: matter with a hand where four planes cross): one field's sign turns only with a mirror of space, or with charge turned over. Two (16 parts): a mirror"""
    G = cliff(4); H_ = cliff(5); one = renames(G[:8], [1] * 7 + [-1], 0); two = renames(G, [1] * 7 + [-1, 1], 0), renames(G, [-1] + [1] * 6 + [-1, 1], 0), renames(G, [1] * 7 + [1, -1], 1)
    four = renames(H_, [1] * 7 + [-1, 1, 1, 1], 0), renames(H_, [-1] + [1] * 6 + [-1, 1, 1, 1], 0), renames(H_, [1] * 7 + [1, -1, -1, -1], 1); pair = renames(H_, [1] * 7 + [-1, -1, 1, 1], 0)
    U, W = H_[7] @ H_[0], H_[8] @ H_[0]; turn = np.allclose(U @ W, -W @ U) and np.allclose(U @ U, -np.eye(32))                    # two such homecomings in either order differ by the sign of one whole turn of space
    return turn and one and two == (False, True, False) and four == (bool(m), True, True) and pair, "one field: name; two: mirror; four: mirror or charge; two turns at once: name"
def a15(m=0):
    """the quanta's own count: half-turn matter tied by cos(theta/2). The sum over its quanta, det(M + D), turns its sign with theta's full turn just if D's two hands have unlike odd numbers; a term (theta/2) x number makes it whole again; an even number of kinds needs none"""
    g = np.random.default_rng(5); ok = True
    for a_, b_ in ((3, 2), (4, 1), (5, 2), (4, 4), (6, 4), (5, 5), (7, 3)):
        A = g.normal(size=(a_, b_)) + 1j * g.normal(size=(a_, b_)); D = np.block([[np.zeros((a_, a_)), A], [-A.conj().T, np.zeros((b_, b_))]]); idx = a_ - b_
        Z = lambda t, kinds=1, k=0.: np.linalg.det(1.3 * math.cos(t / 2) * np.eye(a_ + b_) + D)**kinds * np.exp(1j * k * t * idx); t0 = .7; ratio = [Z(t0 + 2 * PI, *x) / Z(t0, *x) for x in ((1, 0.), (1, .5), (2, 0.))]
        ok &= np.allclose(ratio, [(-1.)**(idx + m), 1, 1], atol=1e-9)
    return ok, "sign (-1)^(number); whole with half the number x theta, or with kinds in twos"
def a16(m=0):
    """light's own term in eight, theta F^F^F^F: nought for lines along our own four directions alone, for any E and B; with the four hidden ways filled it is (E.B) x filling x 2 in Pf. And the term theta F^F at a full turn: poles' charge moves by whole steps, (n, m) -> (n + k m, m): one-to-one, so the set of things is the same"""
    E, B, h = sp.symbols("E1:4"), sp.symbols("B1:4"), sp.symbols("h12 h13 h14 h23 h24 h34"); F = sp.zeros(8, 8); ep = lambda i, j: (B[2], -B[1], B[0])[[(1, 2), (1, 3), (2, 3)].index((i, j))]
    for i in range(3): F[0, i + 1] = E[i]
    for i, j in ((1, 2), (1, 3), (2, 3)): F[i, j] = ep(i, j)
    pf4 = lambda M, o: M[o, o + 1] * M[o + 2, o + 3] - M[o, o + 2] * M[o + 1, o + 3] + M[o, o + 3] * M[o + 1, o + 2]; hid = list(itertools.combinations(range(4, 8), 2))
    for (i, j), v in zip(hid, h): F[i, j] = v
    F = F - F.T
    def pf(M):
        if M.rows == 0: return sp.Integer(1)
        return sp.expand(sum((-1)**(j - 1) * M[0, j] * pf(M.extract([x for x in range(1, M.rows) if x != j], [x for x in range(1, M.rows) if x != j])) for j in range(1, M.rows) if M[0, j] != 0))
    whole = pf(F); EB = sum(x * y for x, y in zip(E, B)); S = {(n, k) for n in range(-30, 31) for k in range(-3, 4)}; T = {(n + 2 * k, k) for n, k in S}; inner = {x for x in S if abs(x[0]) <= 20}
    return sp.expand(whole - EB * pf4(F, 4) * (1 + m)) == 0 and whole.subs({v: 0 for v in h}) == 0 and inner <= T, "E.B x the hidden filling; nought without it"
def a17(m=0):
    """how weak must a counter be? Hill of 659: its top over its rest 3/(2 k5 t l), the bulk's weight 6/(k5 l^2). Bare hold: whole difference of bends 1 in 7.5e11"""
    r = radius(BODY, ELLS[0]); K = PI / 8 * r / ELLS[0]; whole = 16 / PI * 2 / 3 * K * math.sqrt(1.25 * K); t = HB * C / (1100e12 * EV); share = 2 * whole * 4 * t / ELLS[0]
    return near(1 / whole, 7.5e11, .02) and near(share, 2.9e-24 * (1 + m), .05), "under %.1e of the hill's height a turn" % share

# ---- 4: from the depth
def a18(m=0):
    """even weight in the depth shows in our sky's growth as more light: within 0.2 of a kind of neutrino it lies deeper than some 44 l (0.667 nm), 39 l (10.607 um); a slant fades as size^-4 in weight, ^-8 in the growth"""
    H0, rad = 67.4e3 / 3.0857e22 / C, 9.2e-5; dr = .2 * .227 / 1.69 * rad * .59 * H0**2; d = [.25 * math.log(1 / (dr * e * e)) for e in ELLS]
    return near(d[0], 44 + 9 * m, .02) and near(d[1], 39, .02), "%.1f l, %.1f l" % tuple(d)
def a19(m=0):
    """a law that reads alike in the mirror doesn't keep a one-sided wave out: small gravity waves of weight q beside a plane, clocks e^(-k|z|): an even and an odd one both solve the same law; their sum comes from one side alone"""
    z, k, q = sp.symbols("z k q", positive=True); y = q * sp.exp(k * z) / k; u = sp.exp(2 * k * z) * sp.besselj(2, y); eq = lambda u: sp.diff(u, z, 2) - 4 * k * sp.diff(u, z) + q**2 * sp.exp(2 * k * z) * (1 + m) * u
    val = [abs(complex(sp.N(eq(u).subs({z: a, k: 1, q: 2}), 20))) for a in (sp.Rational(1, 3), sp.Rational(5, 4))]; return max(val) < 1e-12, "both solve it; the law fixes constants, not what comes up"

# ---- 6: does it stay?
def ball(d): return PI**(d / 2) / math.gamma(d / 2 + 1)
def bounce(p, mu, sig): R = (p - 1) * mu / sig; return p * ball(p) * mu * R**(p - 1) - sig * ball(p) * R**p
def a20(m=0):
    """a hole in a sheet with p directions, its rim a thread: B = mu S R^(p-1) - push V R^p at its top. p = 3 is print's 16 pi mu^3/3 push^2; p = 4 (five directions): 27 pi^2 mu^4/2 push^3; p = 7 (eight)"""
    sky = math.log((C / (67.4e3 / 3.0857e22) / 1.8e-22)**4); M = [(push(e) / (1e9 * EV)**4 * (HB * C)**3)**.25 / 1e3 for e in ELLS]; need4 = (sky / (13.5 * PI**2))**(1 / 12); need7 = (sky / bounce(7, 1, 1))**(1 / 42); g1 = (sky * 8**3 * 4 / (13.5 * PI**2 * PI**4))**.25
    return near(bounce(3, 2, 5), 16 * PI * 8 / 75, 1e-12) and near(bounce(4, 2, 5), 13.5 * PI**2 * 16 / 125, 1e-12) and near(sky, 441, .01) and near(need4, 1.105 + m, .01) and near(need7, .863, .01) and near(M[0], 1330, .03), \
        "sky's whole past holds e^%.0f tries; rim's scale over push's: %.2f in five, %.2f in eight; push %.0f; %.1f TeV, so a thread of %.0f; %.1f TeV. Field's own thread at strength one: ln(t/core) over %.1f, core 1 in %.0f of t" % (sky, need4, need7, *M, need4 * M[0], need4 * M[1], g1, math.exp(g1))
def a21(m=0):
    """the law in eleven directions on three small ways, radius a (in its own length L): angle = the three-form through them; stiffness 1/((2 pi)^4 L^3 V), thread = its five-fold sheet 1/((2 pi)^5 L^6), push 8 f^2/t: B = 3.2e5 (t/L)^6 (a/L)^18"""
    f2 = lambda a: 1 / ((2 * PI)**4 * (2 * PI * a)**3); T5 = 1 / (2 * PI)**(5 + m); T2, two_kap = 1 / (2 * PI)**2, (2 * PI)**8; B = lambda t, a: bounce(7, T5, 8 * f2(a) / t); sky = 441
    return near(T2 * T5 * two_kap, 2 * PI, 1e-12) and near(f2(1), 1 / (two_kap * T2**2 * (2 * PI)**3), 1e-12) and near(B(1, 1), 3.25e5, .02) and near(B(2, 1) / B(1, 1), 64, 1e-9), "B = %.2e at t = a = L; 441 needs t over %.2f L" % (B(1, 1), (sky / B(1, 1))**(1 / 6))
def a22(m=0):
    """the words to change stand once in their files; the page keeps its form"""
    p = os.path.join(HERE, "..", "SAMESTATE-1061.md"); t = open(p, encoding="utf8").read(); ls = t.split("\n"); bad = []
    own = [x for x in ls[:-1] if not x.startswith("|") and not x.startswith("    ")]                                      # tables and equations aren't counted
    if len(own) > 120 - 100 * m: bad.append("lines %d" % len(own))
    bad += ["long %d" % i for i, x in enumerate(ls, 1) if len(x) > 121 and not x.startswith("|") and not x.startswith("    ")]
    tsv = os.path.join(HERE, "..", "SAMESTATE-1061.tsv")
    for row in open(tsv, encoding="utf8").read().split("\n"):
        f = row.split("\t")
        if f[0] == "WORD":
            q = os.path.join(D68, f[1]); n = open(q, encoding="utf8").read().count(f[2]) if os.path.exists(q) else -1
            if n == 0 and "*[1061" in open(q, encoding="utf8").read(): continue                       # carried since, with a starred note
            if n != 1: bad.append("%s: %d x %s" % (f[1], n, f[2][:40]))
    return not bad, "; ".join(bad) or "%d lines and %d of tables and equations; words found" % (len(own), len(ls) - 1 - len(own))

CHECKS = [v for n, v in sorted(globals().items()) if re.fullmatch(r"a\d\d", n)]
FALSE = [("(h : ∀ s, amount (turn s) = amount s)", "(h : ∀ s, amount (turn s) = amount (turn s))"), ("q - u + u * (t + 1)", "q + u * (t + 1)"), ("one_turned_is_odd : odd [true, false, false, false] = true", "one_turned_is_odd : odd [true, false, false, false] = false"),
         ("(uneven : hill 0 ≠ hill 1)", "(uneven : hill 0 = hill 1)"), ("walls % 2 = 0", "walls % 2 = 1"), ("∃ a b : World, a.rest = b.rest ∧ alike a ∧ ¬ alike b", "∃ a b : World, a = b ∧ alike a ∧ ¬ alike b")]
def lean(text=None):
    p = os.path.join(HERE, "SameState1061.lean"); t = open(p, encoding="utf8").read() if text is None else text
    if text is not None: p = os.path.join(tempfile.gettempdir(), "broken_%d.lean" % os.getpid()); open(p, "w", encoding="utf8").write(t)
    r = subprocess.run([LEAN, p], capture_output=True, text=True, timeout=55); ok = r.returncode == 0 and "error" not in r.stdout and not re.search(r"\bsorry\b|\baxiom\b", t)
    if text is None and not ok: print(r.stdout[:1500], r.stderr[:500])
    if text is not None: os.remove(p)
    return ok
def main(a):
    rc = 0; part = [x for x in a if re.fullmatch(r"a\d\d", x)]; run = [f for f in CHECKS if not part or f.__name__ in part]
    if "--selftest" in a or "--words" in a or not a:
        for f in run if "--words" not in a else (a22,):
            t = time.time()
            try: ok, msg = f()
            except Exception as e: ok, msg = False, "%s: %s" % (type(e).__name__, e)
            rc += not ok; print("%s %s %4.1f s  %s" % (f.__name__, "ok  " if ok else "FAIL", time.time() - t, msg))
    if "--mutants" in a:
        n = 0
        for f in run:
            try: ok = f(1)[0]
            except Exception: ok = False
            n += not ok; rc += ok; print("%s %s" % (f.__name__, "NOT caught" if ok else "caught"))
        print("%d broken copies caught of %d" % (n, len(run)))
    if "--lean" in a:
        ok = lean(); rc += not ok; print("Lean", "clean" if ok else "FAILS"); t = open(os.path.join(HERE, "SameState1061.lean"), encoding="utf8").read()
        for x, y in FALSE:
            if x not in t: rc += 1; print("not found:", x); continue
            ok = lean(t.replace(x, y)); rc += ok; print("NOT refused" if ok else "refused", y[:70])
    return rc
if __name__ == "__main__": sys.exit(1 if main(sys.argv[1:]) else 0)
