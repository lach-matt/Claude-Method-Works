#!/usr/bin/env python3
"""ROUND-918 (items 918, 919): forward until one comes round; the long way; the thread that is always there.  Own code.
The bare evenly bent bulk of eight is one arrangement, held fixed for the sum: spots X of nine numbers, X.X = -1 with
signs (-,-,+,+,+,+,+,+,+), L = 1.  --selftest: every check; --mutants: each check broken once must fail; no word:
both."""
import itertools, math, os, sys
os.environ.setdefault("OMP_NUM_THREADS", "1")
from fractions import Fraction as F
import numpy as np, scipy.linalg as sl
MUT = None
ETA = [-1, -1] + [1] * 7
c_, hbar, lP, yr = 299792458.0, 1.054571817e-34, 1.616255e-35, 3.15576e7
ELL = (0.667e-9, 10.607e-6)
def m(n): return MUT == n
def dot(a, b): return sum(e * x * y for e, x, y in zip(ETA, a, b))
def Ent(p): p = np.asarray(p); p = p[p > 1e-15]; return float(-(p * np.log2(p)).sum())
def S(r): return Ent(np.linalg.eigvalsh(r))
def ptr(r, dims, keep):
    n = len(dims); r = r.reshape(dims * 2)
    for i in sorted(set(range(n)) - set(keep), reverse=True): r = np.trace(r, axis1=i, axis2=i + r.ndim // 2)
    d = int(np.prod([dims[i] for i in keep])); return r.reshape(d, d)
rng = lambda s=0: np.random.default_rng(s)
CHECKS = []
def chk(f): CHECKS.append(f); return f

@chk
def a01():
    "exact: half a round with all seven ways turned over is X -> -X, and turning seven ways over is a mirror"
    R = np.diag([-1, -1] + [1] * 7); P = np.diag([1, 1] + [-1] * (6 if m("a01") else 7) + ([1] if m("a01") else []))
    return bool((R @ P == -np.eye(9, dtype=int)).all() and round(np.linalg.det(P)) == -1), "one round = nothing changed"
@chk
def a02():
    "exact: two moments lie on a ring (two arcs), two places on a line without end (one way), and some pairs on neither"
    e = lambda *v: [F(x) for x in v] + [F(0)] * (9 - len(v)); X = e(1); ok = True
    for u in [F(k, 7) for k in range(-40, 41)]:
        cs, sn = (1 - u * u) / (1 + u * u), 2 * u / (1 + u * u); ok &= dot(e(cs, sn), e(cs, sn)) == -1        # the ring
        if abs(u) != 1:
            ch, sh = (1 + u * u) / (1 - u * u), 2 * u / (1 - u * u)
            Y = e(ch, 0, sh) if not m("a02") else e(cs, sn)
            ok &= dot(Y, Y) == -1 and (abs(Y[0]) >= 1) and (abs(Y[0]) > 1 or u == 0)       # never back at X but at u = 0
    N = e(0, 1, 1); ok &= dot(N, N) == 0 == dot(X, N)                                      # light: X + sN, no way back
    # X.A = 5/4 > 1: no straight way
    A = e(F(-5, 4), 0, F(3, 4)); Z = e(0, 1)
    ok &= dot(X, A) == F(5, 4) and abs(dot(X, Z)) < 1 and abs(dot(Z, A)) < 1               # but two straight ways do it
    return bool(ok), "short + long = one round"
@chk
def a03():
    "exact: two places at one moment always have a straight way, and just one (one line of algebra)"
    import sympy as sp
    p = sp.symbols("p1:4"); q = sp.symbols("q1:4"); d = sum(a * b for a, b in zip(p, q))
    w = sum((p[i] * q[j] - p[j] * q[i]) ** 2 for i in range(3) for j in range(i))
    r = (1 + sum(a * a for a in p)) * (1 + sum(b * b for b in q)) - (1 + d) ** 2 - sum((a - b) ** 2 for a, b in zip(p,
        q))
    return sp.expand(r - (0 if m("a03") else w)) == 0, "so -X.Y >= 1, with 1 only for one and the same place"
def shape(l, f):
    l5 = (lP * lP * l) ** (1 / 3); a = f * l5; L = 1 / math.sqrt(1 / l**2 + 3 / a**2)
    return l5, a, L, (2 / 15 * a**3 * l * lP**2) ** (1 / 6)
@chk
def a04():
    "computed: how long a round takes: by the bare bulk's own bend, and held where the three walls cross"
    T = [2 * math.pi * shape(l, f)[2] / c_ for l in ELL for f in (1.5, 6)]; W = [2 * math.pi * l / c_ for l in ELL]
    if m("a04"): T = W
    ok = 1e-34 < T[0] < 1.2e-34 and 0.9e-32 < T[3] < 4.2e-32 and abs(W[0] - 1.4e-17) < 1e-18 and abs(W[1]
        - 2.22e-13) < 1e-15
    return ok, "bare: " + ", ".join("%.1e" % t for t
        in T) + " s (l5 x 1.5, 6 at each end); at the crossing %.2e; %.2e s" % tuple(W)
@chk
def a05():
    "exact: whatever is let go from X, however fast, is at -X after half a round and home after one; own time 2 pi L"
    r = rng(5); ok = True
    for _ in range(200):
        v = r.normal(size=7) * 3; V = np.r_[0, math.sqrt(1 + v @ v), v]; X = np.r_[1, np.zeros(8)]
        g = lambda s: X * math.cos(s) + V * math.sin(s)
        ok &= np.allclose(g(math.pi if not m("a05") else 3.0), -X, atol=1e-9) and np.allclose(g(2 * math.pi), X,
            atol=1e-9)
    return bool(ok), "200 speeds"
def beats(nu, sg, n=16):
    """own solution of -w'' + ((nu^2-1/4)/sin^2 + (sg^2-1/4)/cos^2) w = b^2 w, shut at the edge, by points on z =
    sin^2"""
    z = (1 - np.cos(np.pi * (np.arange(n) + .5) / n)) / 2; V = np.vander(z, n, increasing=True)
    D1 = np.zeros((n, n)); D2 = np.zeros((n, n))
    for k in range(1, n): D1[:, k] = k * z ** (k - 1)
    for k in range(2, n): D2[:, k] = k * (k - 1) * z ** (k - 2)
    A = 4 * z[:, None] * (1 - z[:, None]) * D2 + (4 * (nu + 1) * (1 - z) - 4 * (sg + 1) * z)[:, None] * D1
    ev = np.sort(sl.eigvals(-np.linalg.solve(V, A)).real)[:4]; return np.sqrt(ev + (nu + sg + 1) ** 2)
@chk
def a06():
    "computed: the beats of free waves in the bare bulk: gravity's from 7, light's from 6, all whole; with weight broken"
    n = 6; h = (n - 1) / 2; G = [beats(l + h, s) for l in (2, 3) for s in ((n + 1) / 2, (n - 1) / 2, (n - 3) / 2)]
    Li = [beats(l + h, s) for l in (1, 2) for s in ((n - 1) / 2, (n - 3) / 2)]; s0 = [beats(l + 2.5, 3.5) for l in (0,
        1)]
    whole = lambda B: max(abs(x - round(x)) for b in B for x in b) < 1e-6
    W = [beats(2.5, math.sqrt(49 / 4 + mm))[0] for mm in ((0, 0) if m("a06") else (1, 3))]
    ok = whole(G) and whole(Li) and whole(s0) and round(min(b[0] for b in G)) == 7 and round(min(b[0] for b
        in Li)) == 6 \
        and all(abs(w - round(w)) > .05 for w in W)
    return ok, "weight^2 L^2 = 1, 3: first beat %.3f, %.3f; half-turn things 3.5 (by hand)" % tuple(W)
@chk
def a07():
    ("computed, another road: a pulse let run on the bare bulk's own law is itself again after one round, one "
     "with weight isn't")
    # w = tan^3(x) f:  w_tt = w_xx - (6/sin^2 + (12 + mm)/cos^2) w
    def run(mm, N=700):
        dx = np.pi / 2 / N; x = (np.arange(N) + .5) * dx; V = 6 / np.sin(x) ** 2 + (12 + mm) / np.cos(x) ** 2
        f0 = np.exp(-((x - .5) / .16) ** 2) * np.tan(x) ** 3; f0 /= abs(f0).max(); f = f0.copy()
        def acc(f): g = np.r_[0, f, 0]; return (g[2:] - 2 * f + g[:-2]) / dx**2 - V * f
        n = int(round(2 * np.pi / (dx / 5))); dt = 2 * np.pi / n; p = acc(f) * dt / 2
        for _ in range(n): f = f + p * dt; p = p + acc(f) * dt
        return float(np.abs(f - f0).max())
    a, b = run(0.0), run(0.0 if m("a07")
        else 3.0); return a < .03 and b > .3, "off by %.3f without weight, %.2f with" % (a, b)
@chk
def a08():
    "exact: one thing alone comes back whatever its weight (a phase, no more); none-or-one, or two that pull, do not"
    r = rng(8); D = 7.3; n = np.arange(40); a = r.normal(size=40) + 1j * r.normal(size=40); a /= np.linalg.norm(a)
    ov = lambda E, a: abs((abs(a) ** 2 * np.exp(-2j * np.pi * E)).sum())
    one = ov(D + n, a); mix = ov(np.r_[0, D if not m("a08") else 7], np.array([1, 1]) / 2**.5)
    pull = ov(2 * D + n + .1 / (1 + n),
        a); return abs(one - 1) < 1e-12 and mix < .8 and pull < .9999, "%.3f, %.3f, %.4f" % (one, mix, pull)
@chk
def a09():
    ("estimate: the pull of one lowest gravity wave against the bend that makes the round: no small thing between "
     "the walls")
    out = []
    for f in (1.5, 6):
        l5, a, L, l8 = shape(ELL[0], f); out.append((L / l8,
            16 * math.pi * 7 / (6 * 16 * math.pi**3 / 15) * (l8 / L) ** (6 if not m("a09") else 1)))
    return .9 < out[0][0] < 1.05 and 1.5 < out[0][1] < 2.2 and .02 < out[1][
        1] < .04, "L/l8 %.2f, %.2f: pull %.2f, %.3f" % (out[0][0], out[1][0], out[0][1], out[1][1])
def sheets():
    k = [F(1, 7), F(4, 7), F(4, 7), F(4, 7)]
    # three arrows at right angles to k and to one another
    e = [[F(0)] * 4 for _ in range(3)]
    B = [[4, 0, 0, -1], None, None]; import sympy as sp
    K = sp.Matrix([1, 4, 4, 4]) / 7; H = sp.eye(4) - 2 * (K - sp.eye(4)[:, 0]) * (K - sp.eye(4)[:,
        0]).T / ((K - sp.eye(4)[:, 0]).dot(K - sp.eye(4)[:, 0]))
    # whole-number turn that carries (1,0,0,0) to k
    cols = [H[:, j] for j in range(1, 4)]
    # y_i/s = k_i - k_i X+ + sum e_ji X_j ; letters: t, x1..3, p1..3, X+, X-
    Ns = []
    for i in range(4): Ns.append(([sp.Integer(0)] * 4 + [c[i] for c in cols], -K[i]))
    return K, Ns
@chk
def a10():
    ("exact on 638's own sheets: the round is among the 15 moves that three walls leave, and not among the 10 "
     "with our plane")
    import sympy as sp
    K, Ns = sheets(); G = sp.Matrix(4, 4, lambda i, j: sum(a * b for a, b in zip(Ns[i][0], Ns[j][0])))
    # walls: span is all place, so 2 times are left
    ok = G == sp.eye(4) - K * K.T; W = G[1:, 1:]; ok &= W.is_positive_definite and W.det() == K[0] ** 2
    # with our plane the span holds a light arrow: 1 time left
    nul = G * K if not m("a10") else G * sp.Matrix([1, 0, 0, 0]); ok &= nul == sp.zeros(4, 1)
    # held at the crossing: ring of radius l
    kw = K[1:, 0]; r2 = 1 + (kw.T * W.inv() * kw)[0]; ok &= r2 == 1 / K[0] ** 2
    return bool(ok), "at the crossing the ring has the radius ell (7 = 1/k)"
def wallnumbers(k, n=40):
    """(1-y^2) f'' + 5 y f' + M f = 0, f = (1+y)^(7/2) u on -1 < y < k, slope nought at the wall y = k; D(D-6) = M"""
    t = np.cos(np.pi * np.arange(n) / (n - 1)); D = np.zeros((n, n)); c = np.r_[2, np.ones(n - 2),
        2] * (-1) ** np.arange(n)
    X = np.tile(t, (n, 1)).T; D = np.outer(c, 1 / c) / (X - X.T + np.eye(n)); D -= np.diag(D.sum(1))
    y = (t + 1) / 2 * (k + 1) - 1; D = D * 2 / (k + 1); D2 = D @ D; al = 3.5; q = 1 + y
    # (1-y)/(1+y) and 5y/(1+y) terms cancel by al = 7/2
    A = np.diag((1 - y) * q) @ D2 + np.diag(2 * al * (1 - y) + 5 * y) @ D + np.diag(np.full(n, 5 * al - al * (al - 1)))
    B = -np.eye(n); A[0] = D[0] + al / q[0] * np.eye(n)[0]; B[0] = 0
    w = sl.eig(A, B, right=False); w = np.sort(w[np.isfinite(w) & (abs(w.imag) < 1e-6)].real); w = w[w > -9][:5]
    return 3 + np.sqrt(9 + w)
@chk
def a11():
    "computed: with just one of 638's walls in, the shape still comes round and gravity's waves don't: broken numbers"
    a = wallnumbers(0.0)[:3]; b = wallnumbers(1 / math.sqrt(3) if not m("a11") else 0.0)[:4]
    ok = np.allclose(a, [7, 9, 11], atol=1e-5) and max(abs(x - round(x)) for x in b) > .1
    return bool(ok), "no push: 7, 9, 11; one wall: " + ", ".join("%.3f" % x for x in b)
@chk
def a12():
    ("exact: a flat plane's endless time fills one round of the bulk's clock, an evenly growing one's half, a "
     "falling-back one goes round with it")
    T = lambda t, z=1.: math.atan2(t / z, (1 + z * z - t * t) / (2 * z)); flat = T(1e9) - T(-1e9)
    # growing: X0 = cosh(r)cos(tau) = c > 0; falling back: a place-arrow, X8 = c for every tau
    c = 3.; grow = [math.acos(c / math.cosh(r)) for r in (2., 5., 20.)]; half = 2 * grow[-1]
    if m("a12"): half = flat
    # any flat sky: its half of the bulk never holds tau = pi
    r = rng(3); ok = True
    for _ in range(500): rho, nd = r.exponential(3), r.uniform(-1, 1); ok &= -math.cosh(rho) + math.sinh(rho) * nd < 0
    return bool(ok and abs(flat - 2 * math.pi) < 1e-6 and abs(half - math.pi) < 1e-6), "%.6f, %.6f" % (flat, half)
@chk
def a13():
    ("exact: from our plane the depth's far end is a quarter round off by the faller's own clock, and till there "
     "our plane's clock only rises")
    f = lambda s: math.cos(s); q = [s for s in np.linspace(0, 2 * np.pi,
        100001) if f(s) <= 0]; ok = abs(q[0] - np.pi / 2) < 1e-3 and abs(q[-1] - 1.5 * np.pi) < 1e-3
    # X = (cos, sin): t = X1/X+
    t = lambda s: math.tan(s); ts = [t(s) for s in np.linspace(0, 1.57, 500)]; ok &= all(b > a for a, b in zip(ts,
        ts[1:]))
    r = rng(1); bad = 0
    # any step inside the cone of Omega^-2 (flat): dt never nought, one sign along a track
    for _ in range(3000):
        d = r.normal(size=7); dt = np.linalg.norm(d) * (1 + r.random()); bad += (-dt * dt + d @ d * (1
            if not m("a13") else 9) >= 0)
    own = [math.pi / 2 * x / c_ for x in (shape(ELL[0], 1.5)[2], ELL[0], shape(ELL[1], 6)[2], ELL[1])]
    return bool(ok and not bad), "own time: into a room %.1e; %.1e s, where the walls cross %.1e; %.1e s" % (own[0],
        own[2], own[1], own[3])
@chk
def a14():
    ("exact form, one built: DIMS-767's throat has a closed track through a spot far out on our side, so through "
     "every spot")
    k = 2.0; g = lambda x: np.array([[-math.cos(k * x), -math.sin(k * x)], [-math.sin(k * x), math.cos(k * x)]])
    # the middle of the cone, turning with x: U.g.U = -1 at every x
    U = lambda x: np.array([math.cos(k * x / 2), math.sin(k * x / 2)])
    gx = lambda x: math.sin(x) ** -4.0; x0 = .02                             # n = 2: dx^2/(sin^4 x), 1/(n-1)^2 = 1
    if m("a14"): U = lambda x: np.array([1., 0.])
    xs = np.linspace(x0, 3.1, 20000); dx = xs[1] - xs[0]; go = np.zeros(2); worst = -9
    for x in xs[:-1]:
        y = x + dx / 2; T = 1.2 * math.sqrt(gx(y)) * dx; go += 2 * T * U(y); worst = max(worst,
            gx(y) - 1.44 * gx(y) * (-(U(y) @ g(y) @ U(y))))
    # waits: at a depth, aslant inside its own cone (under pi/4), till the sum is nought
    at = [(x0, -.7), (x0, .7), (1.5, 0), (3.1, -.7), (3.1, .7)]
    V = lambda x, d: np.array([math.cos(k * x / 2 + d), math.sin(k * x / 2 + d)]) if not m("a14") else np.array([1.,
        .5 * d])
    from scipy.optimize import nnls
    w, res = nnls(np.array([V(*q) for q in at]).T, -go); lens = [float(V(*q) @ g(q[0]) @ V(*q)) for q in at]
    return bool(res < 1e-6 and worst < 0 and max(lens) <
        -.1), "x = 0.02: waits %s, misses home by %.0e" % (np.round(w, 1), res)
@chk
def a15():
    ("exact mean: of K histories of a law that runs both ways, those that fit a ring of T beats number, on "
     "average, T's divisors")
    r = rng(15); out = []
    for T, want in ((6, 4), (7, 2), (12, 6)):
        got = []
        for _ in range(6000):
            p = r.permutation(60); q = np.arange(60)
            for _ in range(T if not m("a15") else 1): q = p[q]
            got.append((q == np.arange(60)).sum())
        out.append((np.mean(got), want))
    return all(abs(a - b) < .35 for a, b in out), "; ".join("%.2f for %d" % o for o in out) + " of 60"
@chk
def a16():
    ("exact: 685's whole with a clock that comes round: the rest at one reading is the same however many rounds, "
     "and a law with broken beats leaves nothing")
    K = 8; ph = np.array([0, 1, 3,
        3.4 if not m("a16") else 4]) * 2 * np.pi / K; U = np.diag(np.exp(-1j * ph)); C = np.roll(np.eye(K), 1, 0)
    M = np.kron(C, U); w, v = np.linalg.eig(M); good = abs(w - 1) < 1e-9; W = v[:,
        good] @ np.ones(good.sum()); W = W.reshape(K, 4)
    ok = good.sum() == 3 and np.allclose(W[1], U @ W[0]) and np.allclose(np.linalg.matrix_power(U, K) @ W[0],
        W[0]); return bool(ok), "3 of 4 beats fit"
@chk
def a17():
    ("computed: the return of all states: the wait for a full one grows e-fold with the count of states; a rough "
     "one only with the bits; and the numbers")
    r = rng(17); med = []
    for D in (1, 2, 3, 4, 5):
        ts = []
        for _ in range(60):
            E = r.uniform(.5, 2.5, D); t = np.arange(1, 400000) * .25; ok = np.ones(len(t), bool)
            for e in E: ok &= abs((e * t + np.pi) % (2 * np.pi) - np.pi) < .35
            i = np.argmax(ok) if ok.any() else len(t) - 1; ts.append(t[i])
        med.append(np.mean(ts))
    rat = [b / a for a, b in zip(med,
        med[1:])]; Sds = math.pi * (c_ / (67.4e3 / 3.0857e22) / math.sqrt(.685)) ** 2 / lP**2; lg = Sds / math.log(10)
    if m("a17"): rat = [1.0]
    return min(
        rat) > 4 and 1.3e122 < lg < 1.6e122, (
        "each further state x %s; rough: 10^(%.1e) of any unit, full: 10^(10^(%.1e))") % (["%.0f" % x for x in rat], lg, lg)
@chk
def a18():
    "computed: a room with an edge brings a wave home again and again, a line without end never"
    N = 60; n = np.arange(N); E = lambda k: 2 - 2 * np.cos(k); k1 = np.pi * (n + 1) / (N + 1); psi = np.sqrt(2 / (N
        + 1)) * np.sin(k1)
    A1 = lambda t: abs((psi**2 * np.exp(-1j * E(k1) * t)).sum()); q = (np.arange(200000) + .5) * np.pi / 200000
    A2 = lambda t: abs((2 / np.pi * np.sin(q) ** 2 * np.exp(-1j * E(q) * t)).sum() * np.pi / 200000)
    late = np.arange(60, 3000,
        .7); a = max(A1(t) for t in late); b = max((A1 if m("a18") else A2)(t) for t in np.arange(60, 3000,
            97.)); return a > .15 and b < .01, "%.2f; %.4f" % (a, b)
@chk
def a19():
    ("computed: our sky's growth can stop only when its whole weight is nought: with today's numbers, steady or "
     "changing as read, it never is")
    lo = []
    for w0, wa in ((-1, 0), (-.838, -.62), (-.752, -.86)):
        a = np.logspace(-3, 6,
            4000); de = .69 * a ** (-3 * (1 + w0 + wa)) * np.exp(-3 * wa * (1 - a)); lo.append((.31 * a**-3 + (de
                if not m("a19") else -de)).min())
    return min(lo) >= 0 and lo[0] > .6, "a turn asks for dark energy below nought by as much as matter weighs then"
@chk
def a20():
    ("exact: what an earlier moment's partner shares with a thing and with the rest of the whole adds up, always, "
     "to 2 log2 d; acts on one side alone can end it")
    r = rng(20); ok = True; lo = 9
    for _ in range(40):
        A = r.normal(size=(16, 16)) + 1j * r.normal(size=(16, 16)); U = np.linalg.qr(A)[0]; psi = np.zeros((4, 4, 4),
            complex)
        for i in range(4): psi[i, i, 0] = .5
        psi = np.einsum("abcd,rcd->rab", U.reshape(4, 4, 4, 4), psi).reshape(-1); rho = np.outer(psi,
            psi.conj()); d = [4, 4, 4]
        I = lambda x, y: S(ptr(rho, d, [x])) + S(ptr(rho, d, [y])) - S(ptr(rho, d, [x, y])); ok &= abs(I(0, 1) + I(0,
            2) - 4) < 1e-9; lo = min(lo, I(0, 1))
    b = np.eye(2).reshape(-1) / 2**.5; r0 = np.outer(b, b); P = [np.kron(np.eye(2), np.diag(x)) for x in ([1, 0], [0,
        1])]
    r1 = sum(p @ r0 @ p for p in P) if not m("a20") else r0; I2 = lambda q: S(ptr(q, [2, 2], [0])) + S(ptr(q, [2, 2],
        [1])) - S(q)
    return bool(ok and lo < 2.2 and abs(I2(r0) - 2) < 1e-9 and abs(I2(r1) - 1) <
        1e-9), "one look at one side: 2 bits in common -> 1, sharing 1 -> 0"
@chk
def a21():
    ("exact: on a line what is chosen later changes nothing found earlier; on a ring it does, and some choices "
     "fit no history")
    r = rng(21); q = lambda: np.linalg.qr(r.normal(size=(3, 3)))[0]; U, H, I = q(), q(), np.eye(3); sh = np.roll(I, 1,
        0); P = [np.diag(I[i]) for i in range(3)]
    v = np.array([.6, .8, 0]); acts = [I, sh, H]
    line = [[np.linalg.norm(A @ U @ p @ v) ** 2 for p in P] for A
        in acts]; ring = [np.array([abs(np.trace(A @ U @ p)) ** 2 for p in P]) for A in acts]
    ring = [x / x.sum() for x in ring]; none = abs(np.trace(sh)) ** 2
    if m("a21"): ring = line
    return bool(np.allclose(line[0], line[1]) and np.allclose(line[0], line[2]) and not np.allclose(ring[0], ring[2],
        atol=.05) and none ==
            0), "ring: %s against %s; a step on to the next of three, on a ring: weight 0" % (np.round(ring[0], 2),
                np.round(ring[2], 2))
@chk
def a22():
    "computed: a line bent by a steady pull: pairs in a wave exp(-pi m^2c^3/(hbar q E)), and what the two legs share"
    from scipy.integrate import solve_ivp
    out = []
    for lam in (.3, .6, 1.):
        w = lambda t: math.sqrt(lam + t * t); T = 60.; s = solve_ivp(lambda t, y: [y[1], -(lam + t * t) * y[0]], (-T,
            T), [1 / math.sqrt(2 * w(-T)) + 0j, -1j * math.sqrt(w(-T) / 2)], rtol=1e-10, atol=1e-12)
        f, g = s.y[:,
            -1]; beta = abs(math.sqrt(w(T) / 2) * f - 1j * g / math.sqrt(2 * w(T))) ** 2; out.append(beta / math.exp(
                -math.pi * lam * (1 if not m("a22") else .5)))
    n = 1e-3; b = -(n * math.log2(n)) + (1 + n) * math.log2(1 + n); f = lambda p: Ent([p, 1 - p])
    return max(abs(x - 1) for x in out) < .02 and abs(f(.5)
        - 1) < 1e-12 and f(
            1) == 0, "ratio %s; one pair in 1000 waves: %.4f bits a wave; a filled electron wave: 0" % (np.round(out,
                3), b)
@chk
def a23():
    ("exact: the legs of a pair made without turning share log2(2s+1) bits of turning; a bend where two lines END "
     "passes a share on once in d^2")
    ok = True
    for tw in (1, 2, 3, 4):
        d = tw + 1; J = np.zeros((d, d))
        for i in range(d): J[i, d - 1 - i] = (-1) ** i / math.sqrt(d)
        ok &= abs(S(J @ J.T) - math.log2(d)) < 1e-12
    d = 2; sg = np.array([[0, 1], [-1, 0]]) / 2**.5; psi = np.array([.6, .8j]); st = np.einsum("a,bc->abc", psi,
        sg); hit = np.einsum("ab,abc->c", sg, st)
    pr = np.linalg.norm(hit) ** 2; ok &= abs(pr - (1 / d**2 if not m("a23") else 1)) < 1e-12 and abs(abs(np.vdot(psi,
        hit)) ** 2 / pr - 1) < 1e-12; return bool(ok), "electron and positron: 1 bit; upper bend: %.2f" % pr
@chk
def a24():
    ("exact: the two legs of a bent line are one way of one push of the 36, half a round of imaginary size apart; "
     "no real move turns a leg over")
    import sympy as sp
    e = sp.symbols("e", real=True); r = sp.symbols("r", positive=True); X = sp.Matrix([r * sp.sinh(e), r * sp.cosh(e)])
    ok = sp.simplify(X.subs(e, e + sp.I * sp.pi * (1 if not m("a24") else 2)) + X) == sp.zeros(2, 1)
    M, q, R = sp.symbols("M q R",
        positive=True); act = 2 * sp.pi * R * M - q * sp.pi * R**2; s = sp.solve(sp.diff(act, R),
            R)[0]; ok &= s == M / q and sp.simplify(act.subs(R, s) - sp.pi * M**2 / q) == 0
    r_ = rng(24); g = np.diag([-1.] + [1.] * 7); bad = 0
    for _ in range(300):
        L = np.eye(8)
        for _ in range(6): a = r_.normal(size=(8, 8)) * .5; L = L @ sl.expm(g @ (a - a.T))
        bad += L[0, 0] < 1
    return bool(ok and not bad), "weight of the bend: pi M^2/q, as in a22"
@chk
def a25():
    ("exact: a joint that lands earlier by T, a way D off in our sky, makes a loop just if cT > D; there and back "
     "by the same joint cancels")
    ok = True; r = rng(25)
    for _ in range(4000):
        D, T = r.uniform(0, 5), r.uniform(-5,
            5); home = -T + D; ok &= (home < 0) == (T > D if not m("a25") else T > 0); ok &= (-T + T) == 0
    return bool(ok), "c = 1"
@chk
def a26():
    "exact: on a ball's surface a short and a long way are one ring; from the first hair to the last all ways are alike"
    r = rng(26); ok = True
    for _ in range(300):
        a, b = r.normal(size=(2,
            8)); a /= np.linalg.norm(a); b /= np.linalg.norm(b); s = math.acos(a @ b); u = b - (
                a @ b) * a; u /= np.linalg.norm(u)
        l = 2 * math.pi - s; ok &= np.allclose(a * math.cos(l) - u * math.sin(l),
            b) and np.allclose(a * math.cos(math.pi) + u * math.sin(math.pi if not m("a26") else 2.), -a)
    return bool(ok), "a ball-like stretch of eight has total 2, a ring of time times anything 0 (known)"
@chk
def a27():
    "estimate: how fast a body's own glow carries a record of it off"
    P, T = 2.0 * .98 * 5.670374e-8 * 305**4, 305.; rate = 4 / 3 * P / T / (1.380649e-23 * math.log(2)) * (1
        if not m("a27") else 1e6); h = 2.5e28 / rate / 3600
    return 5 < h < 40, "%.1e bits a second, N = 2.5e28 in %.0f h" % (rate, h)

@chk
def a28():
    "exact: an evenly growing sky has one spot in the bulk that lies equally far from each of its moments, past ones too"
    LH = c_ / (67.4e3 / 3.0857e22) / math.sqrt(.685); d = [l * math.asinh(LH / l) for l in ELL]; C = np.r_[1,
        np.zeros(8)]; ok = True; r = rng(28)
    # the plane: X.C = -cosh(r0) for all its places and moments
    for _ in range(200):
        n = r.normal(size=7); n /= np.linalg.norm(n); s = r.uniform(-4, 4); r0 = 1.3; X = np.r_[math.cosh(r0),
            math.sinh(r0) * math.sinh(s), math.sinh(r0) * math.cosh(s) * n]
        ok &= abs(dot(X, X) + 1) < 1e-9 * math.cosh(4)**2 * 10 and abs(math.acosh(-dot(X,
            C if not m("a28") else np.r_[0, 1, np.zeros(7)]) if not m("a28") else 1 + abs(X[1])) - r0) < 1e-9
    return bool(ok), "%.1e; %.1e m off; now to then by way of it: %.1e; %.1e m" % (d[0], d[1], 2 * d[0], 2 * d[1])

def run(quiet=False):
    good = True
    for f in CHECKS:
        try: ok, d = f()
        except Exception as x: ok, d = False, repr(x)[:80]
        good &= bool(ok)
        if not quiet: print("%s %s  %s\n     %s" % (f.__name__, "ok  " if ok else "FAIL", f.__doc__, d))
    return good
if __name__ == "__main__":
    a = sys.argv[1:]; rc = 0
    if not a or "--selftest" in a: g = run(); print("selftest:", "all good" if g else "FAILED", len(CHECKS)); rc |= not g
    if not a or "--mutants" in a:
        live = []
        for f in CHECKS:
            MUT = f.__name__
            try: ok = f()[0]
            except Exception: ok = False
            if ok: live.append(MUT)
        MUT = None; print("mutants: %d of %d caught" % (len(CHECKS) - len(live), len(CHECKS)), live); rc |= bool(live)
    sys.exit(rc)
