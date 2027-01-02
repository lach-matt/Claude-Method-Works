"""Second reader's own sums for SIDE-1110 (two roads from eight directions to our four).  python3.11 -B check_side_1110.py
Own code; c = kappa = 1 unless said.  Each check c.. has a broken copy (bad=True) that must fail.  One process, one thread.
Shapes of the bulk used here are ours (a squashed round valley, flat slopes); nothing of anybody's draft is needed to run it."""
import os
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ[v] = '1'
import sys, math, time
import numpy as np, mpmath as mp
mp.mp.dps = 40
M = mp.mpf


# ---------- bend of any shape by plain differences at 40 digits: metric(x) -> matrix
def bend(metric, x, full=False, e=M(10)**-9):
    D = len(x); x = [M(a) for a in x]
    def g(s): return metric([a + e * b for a, b in zip(x, s)])
    z = [0] * D; g0 = g(z); rg = range(D)
    def at(*p):
        s = list(z)
        for i, k in p: s[i] += k
        return g(s)
    P = [at((i, 1)) for i in rg]; N = [at((i, -1)) for i in rg]
    d = [[[(P[c][a, b] - N[c][a, b]) / (2 * e) for c in rg] for b in rg] for a in rg]
    dd = {}
    for c in rg:
        for f in range(c, D):
            if c == f: m = [[(P[c][a, b] - 2 * g0[a, b] + N[c][a, b]) / e**2 for b in rg] for a in rg]
            else:
                A, B, C, E = at((c, 1), (f, 1)), at((c, 1), (f, -1)), at((c, -1), (f, 1)), at((c, -1), (f, -1))
                m = [[(A[a, b] - B[a, b] - C[a, b] + E[a, b]) / (4 * e**2) for b in rg] for a in rg]
            dd[c, f] = dd[f, c] = m
    f = lambda A: np.array(A, dtype=object)
    gi = f((g0**-1).tolist()); G0 = f(g0.tolist()); d = f(d); h = np.empty((D,) * 4, dtype=object)
    for (c, k), m in dd.items():
        for a in rg:
            for b in rg: h[a, b, c, k] = m[a][b]
    Gl = (d + d.transpose(0, 2, 1) - d.transpose(2, 0, 1)) / 2                            # Gl[a,b,c] = Gamma_a,bc
    Gu = np.tensordot(gi, Gl, (1, 0))
    R = (h.transpose(0, 2, 3, 1) + h.transpose(2, 0, 1, 3) - h.transpose(0, 2, 1, 3) - h.transpose(2, 0, 3, 1)) / 2
    q = np.tensordot(Gl, Gu, (0, 0))                                                      # q[b,c,a,d] = Gl_e,bc Gu^e_ad
    R = R + q.transpose(2, 0, 1, 3) - q.transpose(2, 0, 3, 1)
    Ric = np.tensordot(gi, R, ((0, 1), (0, 2))); S = (gi * Ric).sum()
    if not full: return G0, gi, Ric, S
    U = R
    for _ in range(4): U = np.tensordot(U, gi, (0, 0))
    return G0, gi, Ric, S, (U * R).sum()


def K4(y, k=(1, M(1) / 10, M(3) / 10, M(1) / 5)): return k
KK = (M(1), M(1) / 10, M(3) / 10, M(1) / 5)
def valley(y): return mp.sqrt(1 + sum(k * a * a for k, a in zip(KK, y)))                  # our own example, bends up everywhere
def slopes(y):
    F = valley(y); g = [k * a / F for k, a in zip(KK, y)]
    return F, g, [[(KK[i] if i == j else 0) / F - g[i] * g[j] / F for j in range(4)] for i in range(4)]


def c01(bad=False):
    """The balance: for g = W(y)^2 q(x) + h(y), any W, h, q and n = 1, 2, 4 hidden ways:
    W^2 R[q] - Lap(W^4) = W^4 [(n-2) T4 - 4 Th]/(n+2).  So Einstein in our four asks mean Th = (n/2) mean T4."""
    w = 0
    for n in (1, 2, 4):
        W = lambda y: 1 + M('.2') * mp.sin(y[0]) + M('.1') * y[-1]**2
        hh = lambda y: [1 + M('.1') * (i + 1) * mp.cos(y[-1]) + M('.05') * y[0]**2 for i in range(n)]
        a = lambda t: 1 + M('.6') * t + M('.3') * t * t
        sky = lambda x: mp.diag([-1] + [a(x[0])**2] * 3)
        full = lambda x: mp.diag([W(x[4:])**2 * sky(x)[i, i] for i in range(4)] + hh(x[4:]))
        x = [M('.2'), 0, 0, 0, M('.4'), M('-.3'), M('.6'), M('.5')][:4 + n]; y = x[4:]
        g, gi, Ri, S = bend(full, x); G = Ri - S * g / 2
        T4 = sum(gi[i, i] * G[i, i] for i in range(4)); Th = sum(gi[i, i] * G[i, i] for i in range(4, 4 + n))
        Rq = bend(sky, x[:4])[3]; e = M(10)**-9; lap = 0
        f = lambda z: W(z)**(4 if not bad else 2); rt = lambda z: mp.sqrt(mp.fprod(hh(z)))
        for i in range(n):
            up = [v + (e if k == i else 0) for k, v in enumerate(y)]; dn = [v - (e if k == i else 0) for k, v in enumerate(y)]
            mu = [(p + v) / 2 for p, v in zip(up, y)]; md = [(p + v) / 2 for p, v in zip(dn, y)]
            lap += (rt(mu) / hh(mu)[i] * (f(up) - f(y)) - rt(md) / hh(md)[i] * (f(y) - f(dn))) / e**2
        lap /= rt(y); w = max(w, abs(W(y)**2 * Rq - lap - W(y)**4 * ((n - 2) * T4 - 4 * Th) / (n + 2)))
    return w < 1e-12, f'{float(w):.0e}'


def spring(k, q, m, held=None, rho=1.0):
    """still dust rho at one wave q along us, k flat hidden ways; each held way is answered by a spring T_ii = -s (stretch), s set so
    that alone its wave weighs m.  First-order law in 4 + k.  Returns clocks' pull and space's bend over Einstein's, push/trace."""
    D = 4 + k; held = k if held is None else held; eta = np.diag([-1.0] + [1.0] * (D - 1))                # unknowns: h_00, our three alike, h_ii
    N = 2 + k
    def ric(v):
        h = np.zeros((D, D)); h[0, 0] = v[0]; h[1, 1] = h[2, 2] = h[3, 3] = v[1]
        for i in range(k): h[4 + i, 4 + i] = v[2 + i]
        tr = np.trace(eta @ h); qv = np.zeros(D); qv[1] = q; qh = qv @ h
        return 0.5 * (q * q * h + np.outer(qv, qv) * tr - np.outer(qv, qh) - np.outer(qh, qv))                      # d -> i q
    def src(v, s):
        T = np.zeros((D, D))
        for i in range(held): T[4 + i, 4 + i] = -s * v[2 + i]
        return T
    s = m * m * (k + 2) / 4                                                               # then the sizes' common wave weighs m
    T0 = np.zeros((D, D)); T0[0, 0] = rho; out = lambda T: T - eta * np.trace(eta @ T) / (D - 2)
    rows = [(0, 0), (2, 2), (1, 1)] + [(4 + i, 4 + i) for i in range(k)]
    A = np.array([[(ric(e) - out(src(e, s)))[r] for e in np.eye(N)] for r in rows]); b = np.array([out(T0)[r] for r in rows])
    v, res, *_ = np.linalg.lstsq(A, b, rcond=None); miss = np.max(np.abs(A @ v - b))
    return v[0] / (rho / q**2), v[1] / (rho / q**2), (-s * v[2] / -rho if held else 0.0), miss, -0.5 * v[2:].sum() * q**2 / rho


def c02(bad=False):
    """Who pays: a spring.  Free sizes: dust pulls 2(k+1)/(k+2), space over clocks 1/(k+1).  Held: each spring bears half the trace by
    itself once q is far under m; the strain is tiny.  And light's strength, if the sizes were free, would follow the Sun's pull by
    about one, where (14 +- 11)e-9 is measured (READ: 2010.06620, abstract)."""
    w = 0
    for k in (1, 3, 4):
        N, P, p, miss, al = spring(k, 1.0, 0.0, held=0); w = max(w, miss, abs(P / N - 1 / (k + 1)), abs(N - 2 * (k + 1) / (k + 2)))
        N, P, p, miss, al2 = spring(k, 1.0, 3e3); w = max(w, miss, abs(p - (.5 if not bad else 1 / 3)), abs(N - 1), abs(P - 1))
    share = [spring(3, 1.0, m)[2] / .5 for m in (.1, 1, 10, 100)]
    al = abs(spring(4, 1.0, 0.0, held=0)[4]) * 2                                          # change of ln(room) over dU/c2, U'' = rho/2
    G, c = 6.674e-11, 2.998e8; st = [8 * math.pi * G * r / (3 * c * c) * 52e-6**2 for r in (1e4, 1e18)]
    ok = w < 1e-6 and .9 < share[3] <= 1.0001 and share[0] < .05 and al / 14e-9 > 1e7
    return ok, f'{w:.0e}; springs bear of half the trace at m/q = .1, 1, 10, 100: ' + ', '.join(f'{x:.3f}' for x in share) + \
        f'; strain at 1/m = 52 um, 1e4 and 1e18 kg/m3: {st[0]:.0e}, {st[1]:.0e}; light would follow by {al:.2f}'


def c03(bad=False):
    """No size runs free where four endless ways cross.  A weightless size-wave is a rescaling c = 1 of our marks with a shift z of the hidden
    places, div_w z = -1, w = F^-6 (F = 1/pace).  Round valley F = root(1+r^2), exact: z = -r(1+r^2)/4, so N = 1 + r^2/2, S = -1/2 - r^2 along r and
    -1/2 across; its weight int w (S^2 + 2N^2) grows as R^2 without end, so it isn't there.  Any F that grows as the distance: the same power
    (z goes as r^3, and no shift of third degree leaves every length alone)."""
    def weight(R):
        x, g = np.polynomial.legendre.leggauss(400); r = .5 * R * (x + 1); g = .5 * R * g; F2 = 1 + r * r
        z, dz = -r * F2 / 4, -(1 + 3 * r * r) / 4; al = z * r / F2; N, Sr, St = 1 - 2 * al, 2 * dz - 2 * al, 2 * z / r - 2 * al
        div = dz + 3 * z / r - 6 * al; w = F2**(-3.0 if not bad else -5.0)
        return np.sum(g * w * (Sr**2 + 3 * St**2 + 2 * N**2) * r**3), max(np.max(np.abs(div + 1)), np.max(np.abs(2 * N + Sr + 3 * St)) / R**2)
    a = [weight(R) for R in (50., 100., 200.)]; p = [math.log2(a[i + 1][0] / a[i][0]) for i in (0, 1)]
    return abs(p[0] - 2) < .01 and abs(p[1] - 2) < .01 and max(x[1] for x in a) < 1e-9, f'growth with R: {p[0]:.3f}, {p[1]:.3f}; the two conditions to {max(x[1] for x in a):.0e}'


def c04(bad=False):
    """Coarea: root(-G) root(det B) f(Phi) is f times each leaf's own room, so a term with root(det B) to the power n and any L made of parts
    along the leaf presses (1 - n) L across: nought at n = 1, for bodies and for light alike.  What moves with the walls: + weight at n = 1,
    less at n = -1.  Checked on random shapes and random slopes of the fields."""
    rng = np.random.default_rng(5); w = 0; kin = {}
    for n in (1, 0, -1):
        A = rng.normal(size=(8, 8)) * .1; g = np.diag([-1.] + [1.] * 7) + A + A.T; dP = rng.normal(size=(4, 8)) * .1; dP[:, 4:] += np.eye(4)
        psi = rng.normal(size=8)
        gi0 = np.linalg.inv(g); B0 = dP @ gi0 @ dP.T; psi = psi - (psi @ gi0 @ dP.T) @ np.linalg.inv(B0) @ dP              # psi runs along the leaf
        def act(gi): B = dP @ gi @ dP.T; return np.sqrt(-1 / np.linalg.det(gi)) * np.linalg.det(B)**(n / 2) * (-.5 * psi @ gi @ psi - .3)
        L = act(gi0); rt = np.sqrt(-np.linalg.det(g)) ; T = np.zeros((8, 8)); e = 1e-6
        for a in range(8):
            for b in range(8):
                d = np.zeros((8, 8)); d[a, b] += e / 2; d[b, a] += e / 2; T[a, b] = -2 / rt * (act(gi0 + d) - act(gi0 - d)) / (2 * e)
        V = np.linalg.inv(np.linalg.cholesky(B0)) @ dP @ gi0                               # unit ways across the leaf
        w = max(w, np.max(np.abs(V @ T @ V.T - (1 - (n if not bad else 0)) * L / rt * np.eye(4))))
        s = 1e-3; kin[n] = (-(1 - s * s)**(n / 2) + 1) / (s * s / 2)                       # L = -weight x root(det B)^n, walls at speed s
    return w < 1e-7 and abs(kin[1] - 1) < 1e-5 and abs(kin[-1] + 1) < 1e-5, f'{w:.0e}; moves with the walls: n=1 {kin[1]:+.2f}, n=-1 {kin[-1]:+.2f} x weight'


def c05(bad=False):
    """(B1) in all 36 parts and (B2), on our own valley F = root(1 + y K y): stiffness 6 F_ij/F, hill 3(F lapF - 7 dF^2), flat sky.  Any F that
    bends up would do.  Deep in, the hill has no one value: along way i it goes to 3(sum of k - 8 k_i), by the direction alone."""
    w = 0
    def hill(y): F, g, H = slopes(y); return 3 * (F * sum(H[i][i] for i in range(4)) - 7 * sum(a * a for a in g))
    for y in ([M('.3'), M('-.2'), M('.5'), M('.1')], [M(3), M(-2), M(1), M(4)]):
        met = lambda x: mp.diag([-1, 1, 1, 1, 1, 1, 1, 1]) / valley(x[4:])**2
        g, gi, Ri, S = bend(met, [0, 0, 0, 0] + y); F, d, H = slopes(y); V = hill(y)
        for a in range(8):
            for b in range(8):
                r = V * g[a, b] / (3 if not bad else 6) + (6 * H[a - 4][b - 4] / F if a > 3 and b > 3 else 0); w = max(w, abs(Ri[a, b] - r))
        e = M(10)**-10                                                                    # (B2): div(st grad Phi) - half d(st) = dV, Phi = y
        for l in range(4):
            sh = lambda i, s: [v + (s * e if k == i else 0) for k, v in enumerate(y)]
            def st(z, i, j): F, d, H = slopes(z); return 6 * H[i][j] / F
            lhs = sum((valley(sh(i, 1))**-6 * st(sh(i, 1), l, i) - valley(sh(i, -1))**-6 * st(sh(i, -1), l, i)) / (2 * e) for i in range(4)) * F**8
            lhs -= F**2 * sum((st(sh(l, 1), i, i) - st(sh(l, -1), i, i)) / (2 * e) for i in range(4)) / 2
            w = max(w, abs(lhs - (hill(sh(l, 1)) - hill(sh(l, -1))) / (2 * e)))
    far = [float(hill([M(10)**6 if j == i else M(0) for j in range(4)])) for i in range(4)]; want = [float(3 * (sum(KK) - 8 * k)) for k in KK]
    return w < 1e-12 and max(abs(a - b) for a, b in zip(far, want)) < 1e-6, f'{float(w):.0e}; hill {float(hill([M(0)] * 4)):.1f} at the middle, deep in ' + ', '.join(f'{x:+.1f}' for x in far)


def c06(bad=False):
    """A plane with one wide way, our sky filled with dust: 3H^2 = L4 + k4 rho + k5^2 rho^2/12 from the step alone, the bulk even.  Only if the bulk
    holds no heat U: with it the bulk's bend squared is 40/l^4 + 72 U^2/r^8, and grows inward."""
    w = 0; out = []
    for U in (M(0), M(1)):
        f = lambda r: r * r - U / r**2; met = lambda x: mp.diag([-f(x[4]), x[4]**2, x[4]**2, x[4]**2, 1 / f(x[4])])
        for r in (M(2), M(3)):
            b = bend(met, [0, 0, 0, 0, r], full=True); w = max(w, abs(b[4] - 40 - 72 * (U if not bad else 0)**2 / r**8)); out.append(float(b[4]))
            w = max(w, max(abs(b[2][i, i] + 4 * b[0][i, i]) for i in range(5)))
    for sg in (6.0, 6.4):
        for rho in (.1, 1., 7.): H2 = ((sg + rho) / 6)**2 - 1; w = max(w, abs(3 * H2 - (sg * sg / 12 - 3) - sg / 6 * rho - rho**2 / 12))
    return w < 1e-10, f'{float(w):.0e}; bend squared without heat {out[0]:.4f}, {out[1]:.4f}; with heat at r = 2, 3: {out[2]:.3f}, {out[3]:.4f}'


def c07(bad=False):
    """A still weight on that plane: its field at depth z (marks, l = 1) is z^2 K2(qz)/(q K1(q)) for each wave q; its tide by a ruler there, over
    the weight, falls as 1/z.  A hole drawn through the whole depth instead: bend squared on top 48 F^4 M^2/r^6, here on our own valley."""
    def tide(z):
        f = lambda q: q**4 / 3 * z**2 * mp.besselk(2, q * z) / (q * mp.besselk(1, q)) / (2 * mp.pi**2)
        return z**2 * mp.quad(f, [0, 1 / M(z), 4 / M(z), 12 / M(z), 50 / M(z)], maxdegree=5)
    with mp.workdps(15): t = [float(tide(z)) for z in (100, 1000, 10000)]
    w = max(abs(t[1] / t[0] * 10 - 1), abs(t[2] / t[1] * 10 - 1)); g = []
    def met(m):
        def f(x):
            A = mp.zeros(8); F = valley(x[4:]); r = x[1]; A[0, 0] = -(1 - 2 * m / r); A[0, 1] = A[1, 0] = 1; A[2, 2] = r * r; A[3, 3] = (r * mp.sin(x[2]))**2
            for i in range(4, 8): A[i, i] = 1
            return A / F**2
        return f
    for y in ([M(0)] * 4, [M(5), M(1), M(0), M(2)]):
        x = [M(0), M('1.5'), M(1), M(0)] + y; d = bend(met(M('.4')), x, True)[4] - bend(met(M(0)), x, True)[4]
        g.append(float(d / (48 * valley(y)**(4 if not bad else 2) * M('.16') / M('1.5')**6) - 1))
    return w < .005 and max(map(abs, g)) < 1e-10, f'tide at z = 1e2, 1e3, 1e4: ' + ', '.join(f'{x:.2e}' for x in t) + f'; drawn through, off by {max(map(abs, g)):.0e}'


def c08(bad=False):
    """A plane pays by its bend: from the step of its bend alone (push sg, weight t on it, nothing pressing across) the sky's R is -k4 t to first
    order, k4 = k5^2 sg/6: half of the trace, without a holder."""
    rng = np.random.default_rng(2); eta = np.diag([-1., 1, 1, 1]); w = 0
    for _ in range(20):
        A = rng.normal(size=(4, 4)); t = A + A.T; sg = 6.0; r = []
        for e in (1e-5, -1e-5):
            S = -sg * eta + e * t; K = -.5 * (S - eta * np.trace(eta @ S) / (3 if not bad else 2)); tr = np.trace(eta @ K)
            r.append(tr**2 - np.trace(eta @ K @ eta @ K) - 12)                            # Gauss, an even bulk of bend 1/l^2 = 1
        w = max(w, abs((r[0] - r[1]) / 2e-5 + sg / 6 * np.trace(eta @ t)))
    return w < 1e-7, f'{w:.0e}'


def c09(bad=False):
    """961's count, the record's own proof that one field can't make the crossing: the sum of det F_ij over the hidden ways hangs on the far slopes
    alone, whatever the rounding.  Two ways, slopes 1 and 1/2, a rounding that doesn't split: 2 x 1 = 2.  Four ways: 16/(l a^3)."""
    def s(eps, bump, n=900, R=30.):
        u = np.linspace(-1, 1, n); x = R * np.sinh(5 * u) / math.sinh(5); X, Y = np.meshgrid(x, x, indexing='ij'); jac = np.gradient(x)
        g = np.exp(-(X + .5 * Y)**2 - Y * Y) * bump                                       # a bump that mixes the two ways
        q = X + .5 * Y; gx = -2 * q * g; gy = (-q - 2 * Y) * g
        fxx = eps**2 / (X * X + eps**2)**1.5 + (-2 + 4 * q * q) * g; fyy = .5 * eps**2 / (Y * Y + eps**2)**1.5 + (-.5 - 2 + (q + 2 * Y)**2) * g
        fxy = (-1 + 2 * q * (q + 2 * Y)) * g; return np.sum((fxx * fyy - (fxy**2 if not bad else 0)) * jac[:, None] * jac[None, :])
    a = [s(.5, 0), s(.5, .3), s(1., .6)]; return max(abs(x - 2) for x in a) < .01, ', '.join(f'{x:.4f}' for x in a) + ' (2 wanted)'


def c10(bad=False):
    """The shorter proof of the rank bound: F bends up and grows at least as fast as the distance; take e small, then F - e|y|^2/2 is least inside a
    big ball and there every second slope of F is e or more.  On our valley with a tilt, slopes of the fields 6 F_ij/F: four independent."""
    t = np.array([.35, .05, -.1, .1]); k = np.array([float(a) for a in KK]); e, R = (.02, 9.) if not bad else (.4, 9.); y = np.array([.5, 1, -1, .5])
    F = lambda y: math.sqrt(1 + k @ (y * y)) + t @ y - e * y @ y / 2
    for _ in range(40000):
        f = math.sqrt(1 + k @ (y * y)); y = y - .2 * (k * y / f + t - e * y); r = np.linalg.norm(y); y = y * min(1, R / r)
    f = math.sqrt(1 + k @ (y * y)); H = np.diag(k) / f - np.outer(k * y, k * y) / f**3; ev = np.linalg.eigvalsh(H)
    return np.linalg.norm(y) < R - 1e-6 and ev[0] >= e - 1e-9, f'|y| = {np.linalg.norm(y):.2f} of {R:g}; least second slope {ev[0]:.3f} >= {e}'


def c11(bad=False):
    """A source held up by its own push across, in an even corner of the bulk (F = 1 + sum k_i y_i): T_ab = g tau_ab, T_ij = p tr(tau) d_ij keeps its books
    just if F p' = 2p - g.  So p = F^2 int g/t^3: even stuff p -> 1/2; kept stuff p -> 0.  Stuff led by its hill (push = -weight) is safe along
    light while p/g <= 1/4: out to 4^(1/3) for g ~ 1/F, to root 2 for even g."""
    k = [M('.5'), M('.2'), M('.1'), M('.4')]; y = [M('.3'), M('.2'), M('.5'), M('.1')]; U = M(3); w = 0
    for g_, p_ in ((lambda f: 1 / f, lambda f: f**2 * (f**-3 - U**-3) / 3), (lambda f: M(1), lambda f: f**2 * (f**-2 - U**-2) / (2 if not bad else 3))):
        F = lambda z: 1 + sum(a * b for a, b in zip(k, z)); e = M(10)**-12
        for i in range(4):
            up = [v + (e if j == i else 0) for j, v in enumerate(y)]; dn = [v - (e if j == i else 0) for j, v in enumerate(y)]
            f = F(y); tr = -1                                                            # dust: tau_00 = 1, trace -1
            mix = lambda z: F(z)**-8 * p_(F(z)) * tr * F(z)**2                            # root(-G) T^i_i
            dT = (mix(up) - mix(dn)) / (2 * e) * f**8; dg = -2 * k[i] / f**3              # d_i of F^-2
            w = max(w, abs(dT - ((g_(f) * f**4) * (-dg) + 4 * p_(f) * tr * f**4 * dg) / 2))
    lim = []
    for pg in (lambda u: (1 - u**-3) / 3, lambda u: (1 - u**-2) / 2): lim.append(mp.findroot(lambda u: pg(u) - M(1) / 4, M('1.5')))
    ok = w < 1e-15 and abs(lim[0] - M(4)**(M(1) / 3)) < 1e-15 and abs(lim[1] - mp.sqrt(2)) < 1e-15
    kept = [1e-19 / l for l in (.667e-9, 10.607e-6)]
    return ok, f'{float(w):.0e}; safe to {float(lim[0]):.4f}, {float(lim[1]):.4f}; kept within 1e-19 m of the wide way: p/g some {kept[0]:.0e}, {kept[1]:.0e}'


def c12(bad=False):
    """Nothing measured tells kept matter in a wide way from smeared matter in a bulk whose four reaches are all under 1e-19 m: its grain,
    l8^6 = lP^2 x room, room 2 L^4/15, lies far under the colliders' 5.5e-20 m, and its reaches under light's 1.6e-19 m."""
    lP = 1.616255e-35; L = 1e-19 if not bad else 1e-3; l8 = (lP**2 * 2 * L**4 / 15)**(1 / 6)
    return lP < l8 < 5.5e-20 and L < 1.6e-19, f'grain {l8:.1e} m at reaches {L:g} m'


CH = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12]
if __name__ == '__main__':
    t0 = time.time(); bad = 0
    for f in CH:
        t1 = time.time(); ok, s = f(); br = f(True)[0]; bad += (not ok) + bool(br)
        print(f"{f.__name__} {'ok  ' if ok else 'FAIL'} broken copy {'caught' if not br else 'PASSES'} | {s} [{time.time() - t1:.1f} s]")
    print(f'{len(CH)} checks, {bad} trouble, {time.time() - t0:.1f} s'); sys.exit(1 if bad else 0)
