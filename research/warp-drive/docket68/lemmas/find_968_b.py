#!/usr/bin/env python3
"""find_968_B.py -- item 968, part B: the bounce, the hole's middle, and what goes over. Own code, standard library only.

  b01  exact     inside a round empty hole of five directions, by the own time t of somebody at rest along the line:
                 u = sqrt(-Y f), Y = R^2, H = -(1/3) p_u p_Y - u (6 - 2 Lam Y); u = t, Y = r_h^2 - t^2 for Lam = 0
  b02  exact/computed  H is of first degree in u and in p_Y: the wave is carried along the classical paths. The
                 falling part alone loses all in that time; with any joint that loses nothing all of it turns
  b03  exact     bend 1 in the bulk's units = 1.4565 least times before the end, for a hole of any size
  b04  exact     a thing squeezed into half a width h is inside its own hole for h < 0.7515 l5 (round, five directions)
  b05  computed  what the clock has to weigh beside the README
  b06  computed  rivals that lose nothing and don't turn: size as time; a fixed last state at the end (seen from outside)
  b07  exact     a turned inside that obeys Einstein's law again (Lam <= 0) ends at a white face; Lam > 0 needn't
  b08  exact     equal mass by counting: enough states over there, and alike run backward => one mass comes back itself
  b09  computed  without 'sharp stays sharp': on the mean over all holes up to a size the far side is never lighter
  b10  exact     the sum of both masses is fixed by the same count: twice ours
  b11  computed  loops need hops under 2 exp(-1-D/2); what a factor of three does to D
  b12  computed  the passage 2 ln(2/pace) - 2 at a height; what a factor of three does to it
  b13  exact     what commutes with all turns of a round face: itself and the opposite point, nothing else
  b14  exact     far-off weight of what stands at a height: pace x own weight, nought on the face
  b15  computed  the lines' strength at which a pair costs what a write asks
  b16  exact/computed  the room between two cold faces: pi R / sqrt(1 + 8 pi G p R^2), p the sideways push at the face
  b17  exact     shakes on a stretched line run at sqrt(pull/weight)
  b18  exact     nobody inside a round hole has more own time left than r_h/c
  b19  exact     quanta in a README of N bits: 3 ln 2 N / (4 pi colour)
  b20  READ, recomputed  what a straight-on crash of two beams may lose at most in five directions
  b21  exact     steps that lose nothing at each place carry a shared state over whole
  b23  computed  light stirred up at the turn goes as 1/(least size)^2: what a factor of three in the bend does to it
  b22  exact     a law whose round empty shape has one function, smooth at the centre, has faces in pairs: no turn
--selftest, --mutants, --words [page], --lean (the Lean file and eight false copies); each well under a minute.
"""
import cmath, itertools, math, random, sys
from fractions import Fraction as Fr

N, RH = 2.5e28, 1.52e9                       # bits of a body's README; its hole in least lengths (record)
PI = math.pi


def b01(m=False):
    lam_list = [Fr(0), Fr(-6), Fr(-1, 7)]
    ok = True
    for lam in lam_list:
        for Y in (Fr(1, 3), Fr(2), Fr(5, 7)):
            mu = Fr(11, 2)
            # Schwarzschild inside: (dR/dt)^2 = mu/Y - 1 + lam Y/6, Y = R^2, xi = -Y f = mu - Y + lam Y^2/6 = u^2
            xi = mu - Y + lam * Y * Y / 6
            Yp2 = 4 * xi                                             # (dY/dt)^2 = 4 Y (dR/dt)^2
            # equations from H: Y' = -p_u/3, u' = -p_Y/3, p_u' = 6 - 2 lam Y, p_Y' = -2 lam u
            Ypp = -(6 - 2 * lam * Y) / 3
            # d/dt of Yp2 = 4 xi must equal 2 Y' Y'': 4 xi_Y = 2 Y''
            xi_Y = -1 + lam * Y / 3
            ok &= 4 * xi_Y == 2 * Ypp * (Fr(3, 2) if m else 1)
            # u'^2: u = sqrt(xi), u' = xi_Y Y'/(2u); constraint H = -3 u' Y' - u (6 - 2 lam Y) = 0
            # multiply by u: -3 xi_Y Y'^2/2 - xi (6 - 2 lam Y) = 0
            ok &= -3 * xi_Y * Yp2 / 2 - xi * (6 - 2 * lam * Y) == 0
    # Lam = 0: u = t, Y = mu - t^2
    for t in (Fr(1, 3), Fr(2)):
        mu = Fr(11, 2); Y = mu - t * t
        ok &= mu - Y == t * t
    return ok, "u = t and Y = r_h^2 - t^2 for an empty bulk without bend"


def paths(sp, sy, n=61):
    g = [-4 + 8 * i / (n - 1) for i in range(n)]
    w = [math.exp(-x * x / 2) for x in g]; s = sum(w)
    return [(sp * a, 1 + sy * b, wa * wb / s / s) for a, wa in zip(g, w) for b, wb in zip(g, w)]


def b02(m=False):
    """r_h = 1: p starts round 0, Y round 1 at t = 0 (the face); p = p0 + 6t, Y = Y0 - p0 t/3 - t^2"""
    P = paths(0.15, 0.03)
    def state(t):
        fall = rise = meanY = 0.0
        for p0, Y0, w in P:
            tc = -p0 / 6 + math.sqrt(p0 * p0 / 36 + Y0)              # when Y reaches nought
            if t < tc:
                fall += w; meanY += w * (Y0 - p0 * t / 3 - t * t)
            else:
                pc, d = p0 + 6 * tc, t - tc                          # turned: p -> -p
                rise += 0 if m else w; meanY += w * (pc * d / 3 - d * d)
        return fall, rise, meanY
    f0, f1, f2 = state(0.6), state(1.0), state(1.3)
    lost = f0[0] > 0.9999 and 0.3 < f1[0] < 0.7 and f2[0] < 1e-4
    whole = all(abs(a + b - 1) < 1e-9 for a, b, _ in (f0, f1, f2))
    least = min(state(0.8 + 0.01 * k)[2] for k in range(41))
    # any joint: a one-to-one map on the flux |p| dp loses nothing -- random unitary on 24 bins
    rnd = random.Random(968); k = 24
    ps = [(i + .5) / k for i in range(k)]
    v = [cmath.exp(1j * rnd.random() * 6) * math.exp(-(p - .5)**2 / .02) for p in ps]
    flux = sum(p * abs(a)**2 for p, a in zip(ps, v))
    A = [math.sqrt(p) * a for p, a in zip(ps, v)]
    for _ in range(200):                                             # random two-place turns
        i, j = rnd.sample(range(k), 2); th = rnd.random() * 6; ph = cmath.exp(1j * rnd.random() * 6)
        A[i], A[j] = math.cos(th) * A[i] + ph * math.sin(th) * A[j], -math.sin(th) * ph.conjugate() * A[i] + math.cos(
            th) * A[j]
    same = abs(sum(abs(a)**2 for a in A) - flux) < 1e-9
    return lost and whole and least > 0.01 and same, \
        "falling part alone 1, %.2f, %.0e at 0.6, 1.0, 1.3 r_h/c; least mean size^2 %.3f r_h^2" % (f1[0], f2[0], least)


def tleft(x, r):                                                     # own time left where the bend is x (record's x)
    Y = math.sqrt(math.sqrt(72) * r * r / x)
    return Y / (r + math.sqrt(r * r - Y))


def b03(m=False):
    a, b, c = tleft(1, RH), tleft(1, 1e12), tleft(1 if not m else 3, 1e6)
    return all(abs(q - 1.4565) < 2e-4 for q in (a, b, c)), "bend 1 is %.4f l5/c before the end" % a


# e = 1/(2h), r_s^2 = 8 G e/(3 pi), r_s = h, l5^3 = G
def hoop(m=False):
    return (4 / (3 * PI)) ** (1 / 3) if not m else (8 / (3 * PI)) ** (1 / 3)


def b04(m=False):
    h = hoop(m)
    e = 1 / (2 * h); rs = math.sqrt(8 * e / (3 * PI))
    # the turn of a clock that tells h: mean Y at the turn = 2 r_h h sqrt(2/pi); its bend
    ymin = 2 * h * math.sqrt(2 / PI); x = math.sqrt(72) / ymin**2
    return abs(rs - h) < 1e-12 and abs(h
        - 0.7515) < 1e-4, "own hole as wide as the squeeze at %.4f l5; bend at the turn at most %.1f" % (h, x)


def EN():                                                            # E r_h/(hbar c) = (3/4 pi) ln2 N
    return 3 * math.log(2) / (4 * PI) * N


def b05(m=False):
    eclock = 1 / (2 * hoop())                                        # in hbar c/l5
    r = eclock * RH / EN()
    if m: r *= 10
    r3 = 2 * N * math.log(2) / PI**2
    return 2e-19 < r < 3e-19 and abs(r3 ** (1 / 3) / RH - 1) < 0.01, "clock over README %.1e" % r


def b06(m=False):
    # (A) size as time: each k only turns its phase: norm kept up to size nought, nothing comes back
    ks = [1 + .1 * i for i in range(20)]; a = [math.exp(-(k - 2)**2 / .1) for k in ks]
    n0 = sum(x * x for x in a); n1 = sum(abs(x * cmath.exp(-1j * (3 / k) * 3 * (0 - 1.7)))**2 for x, k in zip(a, ks))
    # (B) a fixed last state at the end: matter (d) x pair (in, out); final state <Phi|(S x 1): what is outside is S^T
    # psi
    d = 5; rnd = random.Random(5)
    S = [[(1 if i == j else 0) + 0j for j in range(d)] for i in range(d)]
    for _ in range(60):
        i, j = rnd.sample(range(d), 2); th, ph = rnd.random() * 6, cmath.exp(1j * rnd.random() * 6)
        for c in range(d):
            x, y = S[i][c], S[j][c]
            S[i][c], S[j][c] = math.cos(th) * x + ph * math.sin(th) * y, -math.sin(th) * ph.conjugate(
                ) * x + math.cos(th) * y
    if m: S[0] = [2 * z for z in S[0]]                               # a last state that isn't evenly shared
    # sum over matter i and inside a: S[i][a] psi_i delta(a,out)/sqrt d
    def out(psi):
        return [sum(S[i][o] * psi[i] for i in range(d)) for o in range(d)]
    psi1 = [rnd.gauss(0, 1) + 1j * rnd.gauss(0, 1) for _ in range(d)]; psi2 = [rnd.gauss(0, 1) + 0j for _ in range(d)]
    ip = lambda x, y: sum(p.conjugate() * q for p, q in zip(x, y))
    ok = abs(n0 - n1) < 1e-12 and abs(ip(out(psi1), out(psi2)) - ip(psi1, psi2)) < 1e-9
    return ok, "size as time keeps the whole and has no turn; a fixed last state keeps the whole outside"


def b07(m=False):
    rnd = random.Random(7); ok = True; free = 0
    for _ in range(3000):
        lam = -10 ** rnd.uniform(-3, 1) if not m else 10 ** rnd.uniform(-3, 1)
        mu = rnd.uniform(-5, 5); Y = 10 ** rnd.uniform(-2, 1.5)
        f = lambda y: 1 - mu / y - lam * y / 6
        if f(Y) >= 0: continue                                       # not an inside
        if mu <= 0: ok = False
        y = Y
        while f(y) < 0 and y < 1e9: y *= 1.05
        if y >= 1e9: ok = False; free += 1
    return ok, "every rising inside meets a face, and its mass is above nought"


def b08(m=False):
    """levels with strictly rising numbers of states; a rule F from level to level, one-to-one on states"""
    d = [1, 2, 4, 7, 11]; k = len(d); found = []
    if m: d = [3, 3, 4, 4, 5]                                        # a count that doesn't rise with mass
    for F in itertools.product(range(k), repeat=k):
        if all(d[i] <= d[F[i]] for i in range(k)) and all(F[F[i]] == i for i in range(k)): found.append(F)
    onlyid = found == [tuple(range(k))]
    n = lambda M: M ** 1.5                                           # S in five directions
    rules = {"sum": lambda M: 2 - M, "inverse": lambda M: 1 / M, "cube": lambda M: M ** 3, "same": lambda M: M}
    good = {q: all(n(max(F(M), 0)) >= n(M) - 1e-12 and abs(F(F(M)) - M) < 1e-9 for M in (.3, .7, 1, 1.4, 1.9)) for q,
        F in rules.items()}
    return onlyid and good == {"sum": False, "inverse": False, "cube": False, "same": True}, \
        "one bit of the count is %.1e of the mass" % ((2 / 3) / N)


def b09(m=False):
    rnd = random.Random(9); lev = [0, 1, 1, 2, 2, 2, 3, 3, 3, 3]; k = len(lev); worst = 9
    for _ in range(30):
        U = [[(1 if i == j else 0) + 0j for j in range(k)] for i in range(k)]
        for _ in range(40):
            i, j = rnd.sample(range(k), 2); th, ph = rnd.random() * 6, cmath.exp(1j * rnd.random() * 6)
            for c in range(k):
                x, y = U[i][c], U[j][c]
                U[i][c], U[j][c] = math.cos(th) * x + ph * math.sin(th) * y, -math.sin(th) * ph.conjugate(
                    ) * x + math.cos(th) * y
        if m: U = [[.8 * z for z in r] for r in U]                   # something is lost
        ex = [sum(lev[o] * abs(U[o][i])**2 for o in range(k)) for i in range(k)]
        for q in (1, 3, 6, 10): worst = min(worst, sum(ex[:q]) - sum(lev[:q]))
    return worst > -1e-9, "never lighter on the mean"


def b10(m=False):
    ok = True
    for M0, E in ((0.0, 1.0), (0.4, 1.0), (2.0, 0.3)):
        n = lambda M: M ** 1.5
        lo, hi = 0.0, 50.0                                           # find M1 with n(M1 + E) = n(M0 + E)
        for _ in range(200):
            mid = (lo + hi) / 2
            if n(mid + E) < n(M0 + E) * (1.2 if m else 1): lo = mid
            else: hi = mid
        s = M0 + lo + E
        ok &= abs(s - (2 * M0 + E)) < 1e-9
    return ok, "sum = twice our first mass and the README"


# least pass (clocks) whose loops need hops under h l5
def D(h):
    return 2 * (math.log(2 * RH / h) - 1)


def b11(m=False):
    a, b = D(1), D(hoop())
    sh = D(1 / 3) - D(1) if not m else D(1 / 30) - D(1)
    return 41 < a < 43 and abs(sh - 2
        * math.log(3)) < 1e-9, "D = %.1f for one l5, %.1f for %.2f l5; a factor of three: %.1f" % (a, b, hoop(), sh)


def T(h): return 2 * math.log(2 * RH / h) - 2                        # beyond the bare way, for a turn h l5 up


def T0(h): return 2 * math.log(2 * RH / h)


def b12(m=False):
    v = [T0(q) for q in (1050, 760, 1, 2e-5)]
    sh = T0(1 / 3) - T0(1) if not m else T0(1 / 9) - T0(1)
    return 29 < v[0] < 31 and abs(v[2] - 43.7) < .1 and abs(sh - 2.197) < 1e-3, \
        "%.1f, %.1f, %.1f, %.1f clocks; a factor of three: %.1f" % (*v, sh)


def nulldim(rows, n):
    rows = [r[:] for r in rows]; rank = 0
    for c in range(n):
        p = next((i for i in range(rank, len(rows)) if rows[i][c] != 0), None)
        if p is None: continue
        rows[rank], rows[p] = rows[p], rows[rank]; q = rows[rank][c]
        rows[rank] = [x / q for x in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][c] != 0:
                f = rows[i][c]; rows[i] = [x - f * y for x, y in zip(rows[i], rows[rank])]
        rank += 1
    return n - rank


def commutant(dim, planes):
    rows = []
    for a, b in planes:
        J = [[0] * dim for _ in range(dim)]; J[a][b], J[b][a] = 1, -1
        for i in range(dim):
            for j in range(dim):                                     # (XJ - JX)_ij = 0
                r = [Fr(0)] * (dim * dim)
                for k in range(dim):
                    r[i * dim + k] += J[k][j]; r[k * dim + j] -= J[i][k]
                rows.append(r)
    return nulldim(rows, dim * dim)


def b13(m=False):
    full4 = commutant(4, [(0, 1), (1, 2), (2, 3)] if not m else [(0, 1), (2, 3)])
    full3 = commutant(3, [(0, 1), (1, 2)])
    plane = commutant(4, [(0, 1), (1, 2)])                           # turns that keep our plane's direction off it
    return full4 == 1 and full3 == 1 and plane == 2, ("one number, so +1 or -1; with our plane marked two "
        "numbers, four ways")


def b14(m=False):
    p = lambda h: (h / RH) / math.sqrt(1 + (h / RH)**2)
    v = [p(h) for h in (1, 1e-3, 0)]
    return v[2] == (0 if not m
        else 1) and v[0] > v[1] > 0, "at one l5 a thing weighs %.1e of itself far off; on the face nought" % v[0]


def b15(m=False):
    tab = [(1, 151), (2, 57), (5, 16), (10, 7)]                      # record's own solver (OPEN-CHARGES-761)
    def at(e):
        for (a, x), (b, y) in zip(tab, tab[1:]):
            if y <= e <= x or (a == 1 and e > x) or (b == 10 and e < y):
                s = math.log(y / x) / math.log(b / a); return a * (e / x) ** (1 / s)
    lo, hi = at(88), at(79)
    if m: lo, hi = at(29), at(26)
    return 1.35 < lo < hi < 1.65, "b from %.1f to %.1f; with a cost three times off %.1f to %.1f" % (lo, hi,
        at(88 * 3), at(79 / 3))


def room(f, a, n=4000):                                              # depth between the zeros of f in R (R = 1 and a)
    s = 0.0
    for i in range(n):
        t = (i + .5) * PI / n; R = (1 + a) / 2 - (1 - a) / 2 * math.cos(t)
        s += (1 - a) / 2 * math.sin(t) / math.sqrt(-f(R)) * PI / n
    return s


def b16(m=False):
    # charged hole of five directions: sideways push = its weight, 3/R^2 -> pi/2; near-cold
    a = 0.9999
    rn = room(lambda r: (1 - 1 / r**2) * (1 - a * a / r**2), a)
    # s = sideways push over weight at the face (weight 3/R^2)
    law = lambda s: PI / math.sqrt(1 + 3 * s)
    # the plain family: 2E(b), b -> 0: weight 3/R^2, no sideways push
    b2 = 1 - 0.99999**2; n = 4000
    plain = 2 * sum(math.sqrt(1 - b2 * math.sin((i + .5) * PI / 2 / n)**2) for i in range(n)) * PI / 2 / n
    thin = 2 * sum(math.sqrt(1 - (1 - 1e-6) * math.sin((i + .5) * PI / 2 / n)**2) for i in range(n)) * PI / 2 / n
    # G^th_th = f''/2 + 2(f'R'/R + f R''/R) + (f R'^2 - 1)/R^2 at a cold face: f''/2 - 1/R^2
    g_rn, g_plain = 8 / 2 - 1, 2 / 2 - 1
    ok = abs(rn - law(1 if not m else 0)) < 1e-3 and abs(plain
        - law(0)) < 1e-3 and g_rn == 3 and g_plain == 0 and abs(thin - 2) < 1e-3
    return ok and abs(law(2 / 3) - 1.814) < 1e-3 and abs(law(1 / 3) - 2.221) < 1e-3, \
        "%.2f with no sideways push, %.2f for lines through the sphere; narrow %.2f" % (plain, rn, thin)


def b17(m=False):
    # T^ab = U u u - P v v, first order in slopes a = y_t, b = y_x: T^ty = U a, T^xy = -P b; kept: U y_tt = P y_xx
    ok = True
    for U, P in ((Fr(3), Fr(1)), (Fr(2), Fr(2)), (Fr(1), Fr(5, 4))):
        eps = Fr(1, 10**6)
        u, v = (1, 0, eps), (0, 1, eps * 7)                          # a = eps, b = 7 eps
        Tty = U * u[0] * u[2] - P * v[0] * v[2]; Txy = U * u[1] * u[2] - P * v[1] * v[2]
        ok &= Tty == U * eps and Txy == -P * 7 * eps
        v2 = P / U
        slower = v2 <= 1
        ok &= slower == ((P <= U) if not m else (P <= U / 2))
    return ok, "speed^2 = pull/weight, so no faster than light means pull no more than weight"


def b18(m=False):
    # from the face to the middle, r_h = 1; k = 1/ell^2 of bend
    def own(e, k=0.0, n=20000):
        s = 0.0; mu = 1 + k
        for i in range(n):
            t = (i + .5) * PI / 2 / n; R = math.sin(t)
            s += R * math.cos(t) / math.sqrt(mu - R * R - k * R**4 + e * e * R * R) * PI / 2 / n
        return s
    v = [own(0), own(1), own(3), own(0, .7)]
    if m: v[1] = own(0) * 1.2
    return abs(v[0] - 1) < 1e-4 and all(x <= v[0] + 1e-9 for x in v) and abs(own(1) - .5) < 1e-4, \
        "at most 1.00 r_h/c; %.2f for one let go far off" % own(1)


def b19(m=False):
    q = EN() / 1.035
    if m: q *= 1.2
    return abs(q / 4.0e27 - 1) < 0.01, "%.2e quanta, %.2f bits each" % (q, N / q)


def b20(m=False):
    A = 0.54270 if not m else 0.5                                    # READ gr-qc/0201034, table I, D = 5
    f = A ** (2 / 3)
    return abs(f - 0.66533) < 2e-4, "at least %.3f stays, at most %.3f is lost" % (f, 1 - f)


def b21(m=False):
    rnd = random.Random(21); th, ph = 1.1, 0.7
    U = [[math.cos(th), math.sin(th)], [-math.sin(th), math.cos(th)]]; V = [[math.cos(ph), math.sin(ph)],
        [-math.sin(ph), math.cos(ph)]]
    if m: V = [[1, 0], [0, 0.5]]
    psi = [[1 / math.sqrt(2), 0], [0, 1 / math.sqrt(2)]]             # two places share one bit
    out = [[sum(U[i][a] * V[j][b] * psi[a][b] for a in range(2) for b in range(2)) for j in range(2)] for i in range(2)]
    norm = sum(x * x for r in out for x in r); det = abs(out[0][0] * out[1][1] - out[0][1] * out[1][0])
    return abs(norm - 1) < 1e-12 and abs(det - .5) < 1e-12, "whole, and as much shared as before"


def b22(m=False):
    rnd = random.Random(22); ok = True; seen = set()
    for _ in range(400):
        mu, al = 10 ** rnd.uniform(-1, 2), 10 ** rnd.uniform(-3, 1)
        f = (lambda r: 1 - mu * r**2 / (r**4 + mu * al)) if not m else (lambda r: 1 - mu / r**2)
        s, c, r = f(1e-6) > 0, 0, 1e-6
        while r < 1e4:
            r *= 1.01; t = f(r) > 0
            if t != s: c += 1; s = t
        seen.add(c); ok &= c % 2 == 0
    return ok and 2 in seen, "faces: %s" % sorted(seen)


def b23(m=False):
    # record (STIRRED-734): least size 0.0083 -> 12,000 for one in; 0.000043 -> 440,000,000; size goes as bend^(-1/4)
    law = 12000 * (0.0083 / 0.000043) ** (2 if not m else 1)
    f = math.sqrt(3)
    return abs(law / 4.4e8 - 1) < 0.03 and abs(f
        - 1.732) < 1e-3, "times or over %.1f: %.0f to %.0f million for one" % (f, 440 / f, 440 * f)


ALL = [b01, b02, b03, b04, b05, b06, b07, b08, b09, b10, b11, b12, b13, b14, b15, b16, b17, b18, b19, b20, b21, b22, b23]

WORDS = [("0.7515", lambda: "%.4f" % hoop()), ("1.4565", lambda: "%.4f" % tleft(1, RH)),
         ("2.4e-19", lambda: "%.1e" % (RH / (2 * hoop()) / EN())), ("2.7e-29", lambda: "%.1e" % ((2 / 3) / N)),
         ("42.2", lambda: "%.1f" % D(hoop())), ("43.7", lambda: "%.1f" % T0(1)),
         ("2.2 clocks", lambda: "%.1f clocks" % (2 * math.log(3))), ("30 to 65", lambda: "%.0f to %.0f" % (T0(1050),
             T0(2e-5))),
         ("0.665", lambda: "%.3f" % (0.5427 ** (2 / 3))), ("4.0e27", lambda: ("%.1e" % (EN() / 1.035)).replace("+", "")),
         ("3.14", lambda: "%.2f" % PI), ("1.57", lambda: "%.2f" % (PI / 2)),
         ("1.81", lambda: "%.2f" % (PI / 3**.5)), ("2.22", lambda: "%.2f" % (PI / 2**.5)),
         ("5.9 at most", lambda: "%.1f at most" % (math.sqrt(72) / (2 * hoop() * math.sqrt(2 / PI))**2)),
         ("6.6e-10", lambda: "%.1e" % (1 / RH))]


FALSE = [("rise t = whole := by", "rise t = 0 := by"), ("∀ m, m ≤ F m := by", "∀ m, F m ≤ m := by"),
         ("∀ m, F m = m := by", "∀ m, F m = m + 1 := by"), ("(h : d a = d b) : a = b", "(h : d a ≤ d b) : a = b"),
         ("= 2 * M0 + E := by", "= 2 * M0 + 2 * E := by"), ("a = 1 ∨ a = -1", "a = 1 ∨ a = 0"),
         ("(slow : n ≤ k) : pull ≤ weight", "(slow : n ≤ k) : weight ≤ pull"), ("< 0) : Y < m", "< 0) : m < Y")]


def lean():
    import os, subprocess, tempfile
    here = sys.path[0]; src = open(here + "/Find968B.lean", encoding="utf8").read(); exe = "/root/sci/bin/lean/lean"
    run = lambda t: subprocess.run([exe, t], capture_output=True, text=True)
    ok = run(here + "/Find968B.lean"); print("the file",
        "ok" if ok.returncode == 0 and "error" not in ok.stdout else "BAD"); n = 0
    for old, new in FALSE:
        assert src.count(old) == 1, old
        with tempfile.NamedTemporaryFile("w", suffix=".lean", delete=False,
            encoding="utf8") as t: t.write(src.replace(old, new))
        r = run(t.name); os.unlink(t.name); bad = r.returncode != 0; n += bad; print("refused" if bad else "TAKEN", new)
    return ok.returncode == 0 and n == len(FALSE)


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--lean" in a: sys.exit(0 if lean() else 1)
    if "--mutants" in a:
        r = []
        for f in ALL:
            try: ok = f(True)[0]
            except Exception: ok = False
            r.append(not ok); print(f.__name__, "caught" if not ok else "MISSED")
        print(sum(r), "of", len(r), "caught"); sys.exit(0 if all(r) else 1)
    elif "--words" in a:
        page = open(a[a.index("--words") + 1] if len(a) > a.index("--words") + 1 else sys.path[0]
            + "/../FIND-968-B.md", encoding="utf8").read()
        bad = 0
        for w, g in WORDS:
            ok = g() == w and w in page; bad += not ok; print("%-12s %-12s %s" % (w, g(),
                "ok" if ok else "BAD (page has it: %s)" % (w in page)))
        sys.exit(1 if bad else 0)
    else:
        r = []
        for f in ALL:
            ok, info = f(); r.append(ok); print(f.__name__, "ok " if ok else "BAD", info)
        print(sum(r), "of", len(r), "pass"); sys.exit(0 if all(r) else 1)
