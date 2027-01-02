#!/usr/bin/env python3
"""Second reader of STRONG-1098.md. Own code (numpy, scipy, sympy); nothing taken from strong_1098.py.
  (no flag)  every check, one line each        --mutants  a broken copy of each has to fail
  --tsv      writes CHECK-STRONG-1098.tsv      x = (B^2/2mu0)/(a lone plane's push, 3c^4/(4 pi G l^2)); mu0 = 1, push 1, S = 2x."""
import math, os, sys, time
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[k] = "1"
import numpy as np, sympy as sp, scipy.sparse as ss
from scipy.integrate import quad, solve_bvp
from scipy.optimize import brentq, minimize
from scipy.sparse.linalg import splu
HERE = os.path.dirname(os.path.abspath(__file__)); BAD = None; T = []
c, G, hb, q = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19; mu0 = 1.25663706212e-6
ELL = (0.667e-9, 10.607e-6); HOLD = ((2.9e23, 4.2e23), (0.9e20, 1.3e20)); ROOM = (7.0e-18, 1.77e-16)
PUSH = [3 * c**4 / (4 * math.pi * G * l * l) for l in ELL]
def bad(n): return BAD == n
def near(a, b, t): return abs(a - b) <= t * max(abs(b), 1e-300)
def X(B, k): return B * B / 2 / mu0 / PUSH[k]
def F(x, k): return math.sqrt(2 * mu0 * PUSH[k] * x)
def put(what, a, b, page): T.append((what, a, b, page, sys._getframe(1).f_code.co_name))
def g3(v): return "%.3g" % v
def fade(h, x, w=None):
    """push along and across for a fading; h: light over twice the hill at each bit of push, w: the bits"""
    w = np.full(len(h), 1 / len(h)) if w is None else w; h = h / (w * h).sum(); r = np.sqrt(1 + 2 * x * h)
    return (w * r).sum(), (w / r).sum(), (w * h / r).sum()

def c01():
    """scales: x at the hold, the field for 1 in 100, how far over the hold; by plain light and a lone push, and by the record's b"""
    f = [F(.01, k) * (1 if not bad("c01") else 2) for k in (0, 1)]; far = [(f[k] / HOLD[k][1], f[k] / HOLD[k][0]) for k in (0, 1)]
    b1 = (7.9e27, 4.8e23); g = [b * math.sqrt(.02) for b in b1]; own = [(g[k] / HOLD[k][1], g[k] / HOLD[k][0]) for k in (0, 1)]
    x = [[X(B, k) for B in HOLD[k]] for k in (0, 1)]
    put("x at the hold, lone push", "%s to %s" % tuple(map(g3, x[0])), "%s to %s" % tuple(map(g3, x[1])), "5.2e-10 to 1.1e-9; 1.3e-8 to 2.6e-8")
    put("1 in 100 over the hold, lone push, far light", "%.0f to %.0f" % far[0], "%.0f to %.0f" % far[1], "3,000 to 4,400; 620 to 900")
    put("the same at the hole: half push, light as it is there (b = 0.141)", "%.0f to %.0f" % own[0], "%.0f to %.0f" % own[1], "not told")
    put("plain light, x = 1 of half a push, far light, T", F(.5, 0), F(.5, 1), "not told"); put("b = 1.418, T", 1.418 * b1[0], 1.418 * b1[1], "1.1e28; 6.8e23 (its table)")
    ok = near(far[0][0], 3043, .01) and near(far[0][1], 4407, .01) and near(far[1][0], 618, .01) and near(far[1][1], 893, .01) and near(x[0][1], 1.08e-9, .01) and near(x[1][1], 2.62e-8, .01)
    return ok, "1 in 100 at %s; %s T; over the hold %.0f to %.0f; %.0f to %.0f; at the hole %.0f to %.0f; %.0f to %.0f" % (g3(f[0]), g3(f[1]), *far[0], *far[1], *own[0], *own[1])

def c02():
    """the turning field's own equation, solved for f ~ V^2 and f ~ V, gives the same pushes as the first step"""
    o = []
    for n in (4, 2):
        x = 2.0; R = quad(lambda p: (1 - p * p)**(n - 1), -1, 1)[0]; S = 2 * x * (4 / 3) / R; k = 1 if not bad("c02") else .9
        y = np.linspace(0, 9, 400)
        s = solve_bvp(lambda t, u: np.vstack([u[1], -2 * u[0] * (1 - u[0]**2) - k * S * n * u[0] * (1 - u[0]**2)**(n - 1)]), lambda a, b: np.array([a[0], b[0] - 1]),
                      y, np.vstack([np.tanh(y), 1 / np.cosh(y)**2]), tol=1e-8, max_nodes=40000)
        t = np.linspace(0, 9, 20001); u = s.sol(t); v = .5 * (1 - u[0]**2)**2; l = .5 * S * (1 - u[0]**2)**n
        got = [2 * np.trapezoid(.5 * u[1]**2 + v + e * l, t) / (4 / 3) for e in (1, -1)]
        m = np.linspace(-1, 1, 400001); m = (m[1:] + m[:-1]) / 2; w = (1 - m * m); w /= w.sum(); want = fade((1 - m * m)**(n - 2), x, w)[:2]; o.append((got, want))
    return all(near(a, b, 1e-5) for g_, w_ in o for a, b in zip(g_, w_)), ["%.5f %.5f against %.5f %.5f" % (*g_, *w_) for g_, w_ in o]

def c03():
    """one way: along x across >= 1 and across >= 1/sqrt(1+2x) for 2,000 drawn fadings; plain stiff light breaks it"""
    rng = np.random.default_rng(7); low = [9, 9]
    for _ in range(2000):
        h = rng.uniform(0, 1, 40)**rng.uniform(.2, 12); w = rng.uniform(0, 1, 40)**3; w /= w.sum(); x = 10**rng.uniform(-3, 4); a, p, _s = fade(h, x, w)
        if bad("c03"): a, p = 1 + x, 1 - x
        low = [min(low[0], a * p - 1), min(low[1], p * math.sqrt(1 + 2 * x) - 1)]
    return min(low) > -1e-12, "least room %s" % ["%.1e" % v for v in low]

def c04():
    """new: the floor holds as well when several fields turn along the one way and the road through their values moves with B"""
    n = 60; V = lambda a, b: .5 * (1 - a * a)**2 + .15 * b * b + .05 * b**4; f = lambda a, b: np.exp(-4 * b * b) * np.clip(1 - a * a, 0, None)**2 * (1 + .5 * a)
    def road(S, v0):
        def go(v):
            a = np.concatenate([[-1], v[:n], [1]]); b = np.concatenate([[0], v[n:], [0]]); am, bm = (a[1:] + a[:-1]) / 2, (b[1:] + b[:-1]) / 2
            d = np.sqrt(np.diff(a)**2 + np.diff(b)**2 + 1e-18); return am, bm, d
        en = lambda v: (lambda am, bm, d: (np.sqrt(2 * V(am, bm) + S * f(am, bm)) * d).sum() + 2 * (np.diff(d)**2).sum())(*go(v))
        z = minimize(en, v0, method="L-BFGS-B", options=dict(maxiter=400, maxfun=200000)); am, bm, d = go(z.x); r = np.sqrt(2 * V(am, bm) + S * f(am, bm))
        return z.x, (r * d).sum(), (2 * V(am, bm) / r * d).sum(), (f(am, bm) / r * d).sum(), abs(bm).max()
    v = np.concatenate([np.linspace(-1, 1, n + 2)[1:-1], .02 * np.sin(np.linspace(0, math.pi, n))]); v, E0, _p, R0, _b = road(0, v); v[n:] = .05 * np.sin(np.linspace(0, math.pi, n)); o = []
    for x in (.5, 2, 8):
        v, E, P, _r, off = road(2 * x * E0 / R0, v); o.append((x, E / E0, P / E0 * (1 if not bad("c04") else .6), 1 / math.sqrt(1 + 2 * x), off))
    return all(p >= fl - 2e-3 and a * p >= 1 - 2e-3 for _, a, p, fl, _o in o) and o[-1][4] > .2, ["x %g: along %.3f across %.3f floor %.3f, road off by %.2f" % r for r in o]

def fill(s, Zs, N=1600, Y=14.0):
    """a stiff filling, light weighs s in it: own finite differences and Newton on the half line; per Z: along, across, room, half width"""
    y = Y * np.sinh(3 * np.linspace(0, 1, N + 1)) / np.sinh(3); h = np.diff(y); w = np.zeros(N + 1); w[:-1] += h / 2; w[1:] += h / 2; a = 1 / h
    t = 2 * np.arctan(np.tanh(y / 2)); t[-1] = math.pi / 2; k = max(1, min(s, 8)**.5); D = -np.exp(-k * y) / k; out = {}
    mid = np.zeros(N + 1); mid[1:-1] = -(a[1:] + a[:-1])
    for Z in Zs:
        for _ in range(60):
            sn, cs = np.sin(t), np.cos(t); dt, dD = np.diff(t) * a, np.diff(D) * a; m = (s * sn)**2; p = 1 + Z * s * s * D * D
            A = np.r_[t[0], (np.diff(dt) + (w * sn * cs * p)[1:-1]), t[-1] - math.pi / 2]; C = np.r_[dD[0] - 1 - w[0] * m[0] * D[0], np.diff(dD) - (w * m * D)[1:-1], D[-1]]
            if max(abs(A).max(), abs(C).max()) < 1e-11: break
            J11 = ss.diags([np.r_[a[:-1], 0], mid + np.r_[1, (w * (cs**2 - sn**2) * p)[1:-1], 1], np.r_[0, a[1:]]], [-1, 0, 1]); J12 = ss.diags(np.r_[0, (w * sn * cs * 2 * Z * s * s * D)[1:-1], 0])
            J21 = ss.diags(np.r_[0, (-w * s * s * 2 * sn * cs * D)[1:-1], 0]); J22 = ss.diags([np.r_[a[:-1], 0], mid + np.r_[-a[0] - w[0] * m[0], -(w * m)[1:-1], 1], a], [-1, 0, 1])
            d = splu(ss.bmat([[J11, J12], [J21, J22]], format="csc")).solve(-np.r_[A, C]); g = min(1, .5 / max(1e-9, abs(d[:N + 1]).max())); t = t + g * d[:N + 1]; D = D + g * d[N + 1:]
        E = .5 * (np.diff(t)**2 * a).sum() + .5 * (w * np.cos(t)**2).sum(); out[Z] = (E - .5 * Z * D[0], E + .5 * Z * D[0], -D[0], np.interp(math.pi / 4, t, y))
    return out
def c05():
    """the four fillings again by another method: where the plane ripples, the values at b = 1, and the first bend of light"""
    o, ok = {}, True; page = {1: (1.18, 1.48, .54, .94, .84, .15), 2: (1.31, None, None, None, None, .26), 5: (1.54, None, None, None, None, .47), 20: (2.00, 1.43, .65, .78, .85, 1.0)}
    for s in page:
        R = fill(s, [0.])[0.]; Z = lambda x: 2 * x / R[2]; z = [Z(v) for v in (.002, .004, .05, .5, 1.0, page[s][0] - .03, page[s][0] + .03)]; r = fill(s, z)
        rip = page[s][0] - .03 + .06 * r[z[5]][1] / (r[z[5]][1] - r[z[6]][1]); bend = 2 * (1 - r[z[0]][2] / R[2]) / .002 - (1 - r[z[1]][2] / R[2]) / .004
        if bad("c05"): rip *= 1.03
        got = (rip, r[z[3]][0], r[z[3]][1], r[z[3]][2] / R[2], r[z[3]][3] / R[3], bend); o[s] = [round(float(v), 3) for v in got]
        ok &= all(p is None or abs(g_ - p) < .0085 for g_, p in zip(got, page[s])) and r[z[2]][1] < 1 / math.sqrt(1.1)
        put("filling, light weighs %d: ripple x; b there by half a push" % s, rip, math.sqrt(2 * rip), "%.2f" % page[s][0])
    return ok, o

def c06():
    """for M's 1099: in every home the push moves by x at the most, along and across (its lowest state is a least of straight lines in B^2)"""
    rng = np.random.default_rng(5); worst = -9
    for _ in range(500):
        x = 10**rng.uniform(-9, 2); a, p, _s = fade(rng.uniform(0, 1, 30)**rng.uniform(.2, 12), x); worst = max(worst, (a - 1) / x - 1, (1 - p) / x - 1)
    for s in (1, 5, 20):
        R = fill(s, [0.])[0.]; z = [2 * x / R[2] for x in (.05, .5, 1.)]; r = fill(s, z); worst = max(worst, *((r[k][0] - R[0]) / x - 1 for k, x in zip(z, (.05, .5, 1.))), *((R[1] - r[k][1]) / x - 1 for k, x in zip(z, (.05, .5, 1.))))
    top = [2 * X(HOLD[k][1], k) for k in (0, 1)]; put("most the push can move at the hold, any home, half a push each", *top, "twice 1.1e-9; 2.6e-8")
    return worst < (1e-6 if not bad("c06") else -.9), "largest (change/x - 1) %.1e; at the hold at most %s; %s" % (worst, g3(top[0]), g3(top[1]))

def c07():
    """«in every home 1 in 100 at x = 0.01» is too wide: light that sits in 1/100 of the push never takes 1 in 100 off the push across"""
    w = np.array([.01, .99]); h = np.array([100., 0.]) if not bad("c07") else np.array([1., 1.]); a = brentq(lambda x: fade(h, x, w)[0] - 1.01, 1e-4, 1); p = fade(h, 1e6, w)[1]
    put("light in 1/100 of the push: along 1 in 100 at x; across never under", a, p, "0.01 in every home")
    return near(a, .015, 1e-6) and p > .99, "along at x = %.4f, across never under %.4f" % (a, p)

def c08():
    """a reshuffle is a twin at every field; another spread isn't; f one-way outward and alike on both sides leaves two"""
    rng = np.random.default_rng(1); h = 1 + np.linspace(-1, 1, 5000)**2; g = rng.permutation(h) if not bad("c08") else h**1.05; xs = np.geomspace(1e-4, 1e5, 30)
    off = max(abs(fade(g, x)[0] / fade(h, x)[0] - 1) for x in xs); other = max(abs(fade(np.where(np.arange(5000) < 2500, 1., 5 / 3), x)[0] / fade(h, x)[0] - 1) for x in xs)
    return off < 1e-12 and other > 1e-4, "reshuffled %.0e, another spread %.1e" % (off, other)

def c09():
    """clocks beside the plane: by the step of the bend, in 5 and in 8 directions, 2(across) - (along); nought at 1/3, 1/2, and for no fading before 1/2"""
    def slope(e, p, D):                                                   # S^t_t = -e; along the lines and along the other hidden ways -e; two ways across -p
        S = -e - 2 * p - (D - 4) * e; return -(-e - S / (D - 2)) * (D - 2)
    z = [brentq(lambda x: slope(1 + x, 1 - x, D), 0, 1) for D in (5, 8)] + [brentq(lambda x: slope(math.sqrt(1 + 2 * x), 1 / math.sqrt(1 + 2 * x), D), 0, 3) for D in (5, 8)]
    rng = np.random.default_rng(2); first = 9
    for _ in range(200):
        h = rng.uniform(0, 1, 30)**rng.uniform(.1, 6); G_ = lambda x: 2 * fade(h, x)[1] - fade(h, x)[0]; first = min(first, brentq(G_, .01, 1e6))
    full = []
    for s in (1, 20): R = fill(s, [0.])[0.]; full.append(brentq(lambda x: (lambda v: 2 * v[1] - v[0])(fill(s, [0., x / R[2], 2 * x / R[2]])[2 * x / R[2]]), .3, .5, xtol=1e-5))
    put("fillings 1; 20: clocks turn at x", *full, ".35 to .44")
    if bad("c09"): first = .4
    put("first x at which a fading's clocks turn", .5, first, "1/2 for (b) only")
    return near(z[0], 1 / 3, 1e-9) and near(z[1], 1 / 3, 1e-9) and near(z[2], .5, 1e-9) and near(z[3], .5, 1e-9) and first >= .5 - 1e-9 and near(full[0], .351, .003) and near(full[1], .435, .003), "%s; fadings from %.4f; fillings %.4f, %.4f" % ([round(v, 4) for v in z], first, *full)

def c10():
    """the log law by a second road: the action beyond Einstein's, put on Einstein's own answer for a mass beside the lines"""
    s2, x, ph = sp.symbols("s2 x phi")                                    # s2 = sin^2(angle to the lines); phi = GM/rc^2; everything per ln(r/l)
    R, B = sp.symbols("R B", positive=True); z, r_ = sp.symbols("z r", positive=True); rr = sp.sqrt(z**2 + r_**2)
    chi = -B * z / rr; bz = 2 * B / rr + sp.diff(chi, z); br = sp.diff(chi, r_)                # lines beside a mass: H = (1 - 2 phi) B has no curl, B no ends
    ends = sp.simplify(sp.diff(r_ * br, r_) / r_ + sp.diff(bz, z)); curl = sp.simplify(sp.diff(br, z) - sp.diff(bz - 2 * B / rr, r_)); c2 = 1 - s2
    dB = sp.simplify(bz.subs({z: R * sp.sqrt(c2), r_: R * sp.sqrt(s2)}) * R / B); weight = sp.expand(2 * dB - 4)           # the lines' weight for who stands still, over phi
    pair = -3 * x * 2 * (-(1 - weight)); ratio = -pair                    # U = -3x m (clock) (weight), both masses; over V0 = -G m M/r
    clock, ruler = -3 * x, -3 * x * (1 - 2 * s2); law = sp.expand(ratio - clock + ruler)
    rod = -3 * x * (1 - 2 * s2); law2 = sp.expand(ratio + rod - clock)    # or: count the rod that holds them apart, no ruler then
    if bad("c10"): law = law.subs(s2, 1 - s2)
    return ends == 0 and curl == 0 and sp.simplify(law + 6 * x * (1 + s2)) == 0 and sp.simplify(law - law2) == 0, "pull times 1 + (%s) ln(r/l): along %s, across %s" % (sp.factor(law), law.subs(s2, 0), law.subs(s2, 1))

def c11():
    """the law itself against the whole bulk: for our sky bent as two rounds it gives -2x ln for strings, as the page's bulk run has (-2.009)"""
    A, C_, k, lam, N, mu, l, x, s = sp.symbols("A C kappa lam N mu l x s", positive=True); a = l**2 / (4 * k)
    L = A * C_ * ((1 / C_ - 1 / A) / k - N / (2 * C_**2) - mu / C_ + lam * a * (2 / A**2 + 2 / C_**2 - sp.Rational(4, 3) * (1 / C_ - 1 / A)**2))
    k1, k2 = sp.symbols("k1 k2"); rho = 6 * x / (k * l**2); eq = [sp.simplify(sp.diff(L, v).subs({N: 2 * rho * C_**2, mu: s * C_}).subs({A: 1 / k1, C_: 1 / k2})) for v in (A, C_)]
    one = {k1: k * rho, k2: k * (rho + s)}; d1, d2 = sp.symbols("d1 d2"); lin = [sp.series(e.subs({k1: one[k1] + lam * d1, k2: one[k2] + lam * d2}), lam, 0, 2).removeO().coeff(lam, 1) for e in eq]
    sol = sp.solve(lin, [d1, d2], dict=True)[0]; share = sp.simplify(sp.diff(sol[d2], s).subs(s, 0) / k); want = -2 * x if not bad("c11") else -4 * x
    return sp.simplify(share - want) == 0 and all(sp.simplify(e.subs(lam, 0).subs(one)) == 0 for e in eq), "a string's share of G: 1 + (%s) ln(r/l)" % share

def c12():
    """Einstein's own law does more to the pair: in the sky that holds an even field alone (Melvin's, a mass in its middle) + 2x (r/l)^2 across, 0 along"""
    t, r, th, ph, M, b = sp.symbols("t r theta phi M b", positive=True); L = 1 + b * r**2 * sp.sin(th)**2 / 4; f = 1 - 2 * M / r; Xs = [t, r, th, ph]
    g = sp.diag(-L**2 * f, L**2 / f, L**2 * r**2, r**2 * sp.sin(th)**2 / L**2); gi = g.inv(); v = {M: sp.Rational(3, 10), b: sp.Rational(7, 10), r: sp.Rational(19, 10), th: sp.Rational(11, 10)}
    Ga = [[[sum(gi[i, d] * (sp.diff(g[d, j], Xs[k]) + sp.diff(g[d, k], Xs[j]) - sp.diff(g[j, k], Xs[d])) for d in range(4)) / 2 for k in range(4)] for j in range(4)] for i in range(4)]
    ric = lambda j, k: sum(sp.diff(Ga[i][j][k], Xs[i]) - sp.diff(Ga[i][j][i], Xs[k]) for i in range(4)) + sum(Ga[i][i][d] * Ga[d][j][k] - Ga[i][k][d] * Ga[d][j][i] for i in range(4) for d in range(4))
    mix = gi.subs(v).evalf(25) * sp.Matrix(4, 4, lambda i, j: ric(i, j).subs(v).evalf(25)); light = max(abs(mix.trace()), abs(mix[0, 0] + mix[3, 3]), abs(mix[1, 1] + mix[2, 2])) < 1e-18 and abs(mix[0, 0]) > .01
    lin = lambda e, *z: sp.simplify(sp.diff(e, *z).subs({M: 0, b: 0})); u = sp.sqrt(-g[0, 0]); s2 = sp.sin(th)**2
    clock = sp.simplify(lin(u, M, b) / lin(u, M)) / r**2; ruler = sp.Rational(1, 12) * s2     # own length r (1 + b r^2 sin^2/12)
    tot = sp.simplify((clock + ruler) * 6); want = 2 * s2 if not bad("c12") else -2 * s2      # b = kappa rho = 6x/l^2
    big = [2 * X(3, k) * (.5 / ELL[k])**2 for k in (0, 1)]; log = [12 * X(3, k) * math.log(.5 / ELL[k]) for k in (0, 1)]; cross = brentq(lambda y: y * y - 6 * math.log(y), 2, 3)
    put("3 T, half a metre: Einstein's own part", *big, "not told"); put("3 T, half a metre: the bulk's part", *log, "1.4e-53; 1.8e-45"); put("Einstein's own over the bulk's, 3 T", big[0] / log[0], big[1] / log[1], "not told")
    return light and sp.simplify(tot - want) == 0, "pair's energy times 1 + (%s) x (r/l)^2; 3 T: %s; %s against the log's %s; %s; larger from r = %.1f l on" % (tot, *map(g3, big), *map(g3, log), cross)

def c13():
    """gravity's waves against light: clocks and rulers on our plane shift by 6x ln as (1, 1, 1, -1); across + 6x ln, along nought"""
    e = sp.symbols("e"); T_ = (1, 1, 1, -1); ht, ha, _h, hl = [6 * e * v * (1 if not bad("c13") else 2) for v in T_]
    sp_ = lambda h: sp.series(1 / sp.sqrt((1 - ht) / (1 + h)), e, 0, 2).removeO().coeff(e, 1); return sp_(ha) == 6 and sp_(hl) == 0, "across %s, along %s per x ln" % (sp_(ha), sp_(hl))

def c14():
    """at the hole the field is no wider than the hole: clocks in its middle shift by (6/pi) x r/l, flat five directions; next to nothing"""
    k5s = 6.0; shift = .5 * 2 * k5s * quad(lambda r: 4 * math.pi * r * r / (4 * math.pi**2 * r * r), 0, 1)[0]; v = [6 * X(HOLD[k][1], k) * ROOM[k] / ELL[k] for k in (0, 1)]
    if bad("c14"): v[0] *= 10
    put("gravity at the hold, 6x r/l (estimate)", *v, "7e-17; 3e-18"); return near(shift, 6 / math.pi, 1e-9) and near(v[0], 6.8e-17, .02) and near(v[1], 2.6e-18, .02), "%.4f x r/l; %s; %s" % (shift, *map(g3, v))

def c15():
    """lead on lead: eB = 15 m_pi^2 is 4.9e15 T, not 1.5e15 (the print leaves the charge in); the same rule gives the electron's 4.41e9 T"""
    f = lambda m: (m * q)**2 / (c * c * q * hb); B = 15 * f(139.57e6) if not bad("c15") else 1.5e15; x = [X(B, k) for k in (0, 1)]
    put("lead on lead: field, T", B, B, "1.5e15"); put("lead on lead: x", *x, "1.4e-26; 3.5e-18"); return near(f(510998.95), 4.414e9, .001) and near(B, 4.94e15, .01), "%s T; x = %s; %s" % (g3(B), *map(g3, x))

def c16():
    """light on light: zeta1 = a/(32 push); 0.073 TeV^-4 gives a under 2.9e4 at 10.607 um and 7.5e-4 at the hold, for a fading"""
    tev4 = (1e12 * q)**4 / (hb * c)**3; p = [v / tev4 for v in PUSH]; a = [32 * .073 * v for v in p]; most = a[1] * X(1.3e20, 1) * (1 if not bad("c16") else 3)
    S = sp.symbols("S", positive=True); four = sp.series(sp.sqrt(1 + S), S, 0, 3).removeO().coeff(S, 2)           # push sqrt(1 + B^2/push); F^2 = 2B^2: -L4 = -(1/8) B^4 = -(1/32)(F^2)^2
    return near(-four / 4, 1 / 32, 1e-12) and near(a[1], 2.88e4, .01) and near(most, 7.5e-4, .01), "a under %s; %s; light's strength at the hold under %s" % (g3(a[0]), g3(a[1]), g3(most))

def c17():
    """the two words of the record: at b = 1 no home gives way; b = 1.418 is where plain light's push across is nought, and nobody else's"""
    step = .00585 if not bad("c17") else .2; rip = brentq(lambda b: 1 - (1 - step) * b * b / 2, 1, 3); b = {"(a)": (1 - .5, 1 - rip**2 / 2), "(b)": (1 / math.sqrt(2), 1 / math.sqrt(1 + rip**2))}
    R = {s: fill(s, [0.])[0.][2] for s in (1, 20)}
    for s in R: z = [b_ * b_ / R[s] for b_ in (1., rip)]; r = fill(s, z); b["filling %d" % s] = tuple(float(r[v][1]) for v in z)
    return near(rip, 1.418, 1e-3) and min(v[0] for v in b.values()) > .49 and abs(b["(a)"][1]) < .01 and min(b[n][1] for n in b if n != "(a)") > .1, "nought at b = %.4f; push across at b = 1; there: %s" % (rip, {n: "%.2f; %.2f" % v for n, v in b.items()})

CHECKS = [v for k, v in sorted(globals().items()) if k[0] == "c" and k[1:].isdigit()]
def main():
    global BAD
    t = time.time(); arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "--mutants":
        left = []
        for f in CHECKS:
            BAD = f.__name__
            try: ok = bool(f()[0])
            except Exception as e: ok = False; print("   ", BAD, "stopped:", type(e).__name__, e)
            if ok: left.append(BAD)
        print("broken copies caught: %d of %d" % (len(CHECKS) - len(left), len(CHECKS)), left, "%.0f s" % (time.time() - t)); return 1 if left else 0
    no = 0
    for f in CHECKS:
        t0 = time.time(); ok, out = f(); no += not ok; print("%s %s %.1fs %s\n      %s" % (f.__name__, "ok  " if ok else "FAIL", time.time() - t0, " ".join(f.__doc__.split()), out))
    print("%d of %d, %.0f s" % (len(CHECKS) - no, len(CHECKS), time.time() - t))
    if arg == "--tsv":
        f = lambda v: v if isinstance(v, str) else "%.4g" % v
        with open(os.path.join(HERE, "..", "CHECK-STRONG-1098.tsv"), "w") as h:
            h.write("what\tell = 0.667 nm, or first value\tell = 10.607 um, or second value\tthe page\tcheck\n")
            for r in T: h.write("\t".join((r[0], f(r[1]), f(r[2]), r[3], r[4])) + "\n")
    return 1 if no else 0
if __name__ == "__main__": sys.exit(main())
