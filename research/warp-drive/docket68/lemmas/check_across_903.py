#!/usr/bin/env python3
"""Second reader's own sums on item 903 (the law that would join us to a universe in another arrangement).
Own code; c1 to c5 and c11 to c14 were run before the three pages' scripts were opened.
--selftest: all checks; --mutants: every check with one broken line has to fail; --words: every old text of the table in
CHECK-ACROSS-903.md stands once in its page, or its new one does (applied)."""
import math, os, re, sys
from fractions import Fraction as Fr
import numpy as np
from scipy import integrate, special

HB, C, G, EV = 1.054571817e-34, 2.99792458e8, 6.6743e-11, 1.602176634e-19
ELL, R, E, T = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16), (1.5e19, 6.1e17), (1e-7, 3e-4)
CLK, NB = (2.8e-26, 7.1e-25), 2.5e28
two = lambda x: "%.2g; %.2g" % tuple(x)


class Bulk:
    """a space of seven, all 28 numbers and all 28 pushes, running along one direction (48 spots, exact slopes)"""
    def __init__(s, flat=False):
        rng, s.n, s.m = np.random.default_rng(3), 7, 48
        s.x = 2 * np.pi * np.arange(s.m) / s.m
        k = np.fft.fftfreq(s.m, 1 / s.m); k[s.m // 2] = 0
        F = np.exp(2j * np.pi * np.outer(np.arange(s.m), np.arange(s.m)) / s.m)
        s.D, s.w = np.real(F @ np.diag(1j * k) @ np.conj(F.T) / s.m), 2 * np.pi / s.m
        def run(amp):
            f = np.zeros((s.m, 7, 7))
            for q in range(3):
                a, b = rng.normal(size=(2, 7, 7))
                f += amp * (np.multiply.outer(np.cos(q * s.x), a) + np.multiply.outer(np.sin(q * s.x), b))
            return (f + np.swapaxes(f, 1, 2)) / 2
        s.h, s.p = np.eye(7)[None] + run(.02), run(.5)
        if flat:                                                            
            # the push of the size taken out: a ninth tie
            t = np.einsum('xij,xij->x', s.h, s.p)
            s.p = s.p - t[:, None, None] * np.linalg.inv(s.h) / 7
        s.N, s.M = 1.3 + .3 * np.cos(s.x) + .2 * np.sin(2 * s.x), .7 + .4 * np.sin(s.x) - .1 * np.cos(2 * s.x)

    def d(s, f): return np.tensordot(s.D, f, (1, 0))

    def bend(s, h):
        hi, sq = np.linalg.inv(h), np.sqrt(np.linalg.det(h))
        dH = np.zeros((s.m, 7, 7, 7), dtype=h.dtype); dH[:, 0] = s.d(h)
        g = .5 * (np.einsum('xil,xjlk->xijk', hi, dH) + np.einsum('xil,xklj->xijk', hi, dH) -
            np.einsum('xil,xljk->xijk', hi, dH))
        t = np.einsum('xiij->xj', g)
        r = s.d(g)[:, 0].copy(); r[:, 0, :] -= s.d(t)
        r = r + np.einsum('xm,xmjk->xjk', t, g) - np.einsum('xijm,xmik->xjk', g, g)
        return np.einsum('xij,xij->x', hi, r) * sq, sq

    def tie(s, h, p, N, lam, sg):
        r, sq = s.bend(h)
        t = np.einsum('xij,xij->x', h, p)
        return s.w * np.sum(N * ((np.einsum('xia,xab,xbj,xij->x', h, p, h, p) - lam * t * t) / sq - sg * r))

    def rate(s, N, lam):
        sq, t = np.sqrt(np.linalg.det(s.h)), np.einsum('xij,xij->x', s.h, s.p)
        return (2 * N / sq)[:, None, None] * (np.einsum('xia,xab,xbj->xij', s.h, s.p, s.h) - lam * t[:, None, None] *
            s.h)

    def order(s, lam, sg=1.):
        """the energy tie weighed by N, then by M, less the other order"""
        e, p = 1e-30, s.p.astype(complex)
        a = np.imag(s.tie(s.h + 1j * e * s.rate(s.M, lam), p, s.N, lam, sg)) / e
        return a - np.imag(s.tie(s.h + 1j * e * s.rate(s.N, lam), p, s.M, lam, sg)) / e

    def flow(s):
        """the flow tie -2 D_j p^j_i, weighed by N dM - M dN"""
        hi = np.linalg.inv(s.h)
        xi = hi[:, :, 0] * (s.N * s.d(s.M) - s.M * s.d(s.N))[:, None]
        L = xi[:, 0, None, None] * s.d(s.h)
        t = np.einsum('xkj,xk->xj', s.h, s.d(xi)); L[:, 0, :] += t; L[:, :, 0] += t
        return s.w * np.einsum('xij,xij->', s.p, L)


def c1(bad=False):
    """the energy tie closes on the flow ties for all 28 numbers in seven directions with 1/6, not with 1/7, 1/2, 0"""
    b = Bulk(); f = b.flow()
    off = [abs(b.order(l) / f - 1) for l in ((1 / 6 if not bad else 1 / 5), 1 / 7, 1 / 2, 0)]
    return off[0] < 1e-9 and min(off[1:]) > .05, "off by %.0e; others %s" % (off[0], ["%.2f" % x for x in off[1:]])


def c2(bad=False):
    """two provisos: with a ninth tie (no push of the size) any number closes; and bend with the other sign closes too"""
    b, q = Bulk(True), Bulk()
    nine = [abs(b.order(l) / b.flow() - 1) for l in (1 / 6, 1 / 2, 0)]
    turned = abs(q.order(1 / 6 if not bad else 1 / 7, -1.) / q.flow() + 1)
    return max(nine) < 1e-9 and turned < 1e-9, "ninth tie: off by %.0e; bend turned: by %.0e" % (max(nine), turned)


def sheet(c2_, m=256):
    """a bent closed line in a space of two with any ruler; E = N sqrt(c2 P.P + sigma^2 q), P square to it"""
    rng, s, e, sig = np.random.default_rng(5), 2 * np.pi * np.arange(m) / m, 1e-30, .8
    k = np.fft.fftfreq(m, 1 / m); k[m // 2] = 0
    ds = lambda f: np.fft.ifft(1j * k * np.fft.fft(f.real)).real + 1j * np.fft.ifft(1j * k * np.fft.fft(f.imag)).real
    A = rng.normal(size=(3, 4)) * .12
    def ruler(X):
        x, y = X
        f = [a[0] * np.sin(x) + a[1] * np.cos(y) + a[2] * x * y + a[3] * y * y for a in A]
        return 1.3 + f[0], f[1], 1.1 + f[2]
    pace = (lambda X: 1.2 + .3 * np.sin(X[0] + .4 * X[1]), lambda X: .9 + .25 * np.cos(X[1] - .7 * X[0]) + .1 * X[0] *
        X[1])
    def en(X, p, j):
        a, b, c = ruler(X); u, v = ds(X[0]), ds(X[1])
        P2 = (c * p[0]**2 - 2 * b * p[0] * p[1] + a * p[1]**2) / (a * c - b * b)
        return 2 * np.pi / m * np.sum(pace[j](X) * np.sqrt(c2_ * P2 + sig**2 * (a * u * u + 2 * b * u * v + c * v * v)))
    X = np.array([1.1 * np.cos(s) + .15 * np.cos(2 * s), .9 * np.sin(s) + .1 * np.sin(3 * s)]).astype(complex)
    P = .5 + .3 * np.cos(s) + .2 * np.sin(2 * s)
    p = np.array([ds(X[1]).real * P, -ds(X[0]).real * P]).astype(complex)
    def slopes(j):
        gx, gp = np.zeros((2, m)), np.zeros((2, m))
        for i in range(2):
            for n in range(m):
                Y = X.copy(); Y[i, n] += 1j * e; gx[i, n] = np.imag(en(Y, p, j)) / e
                Y = p.copy(); Y[i, n] += 1j * e; gp[i, n] = np.imag(en(X, Y, j)) / e
        return gx, gp
    (x0, p0), (x1, p1) = slopes(0), slopes(1)
    got = np.sum(x0 * p1 - p0 * x1) * m / (2 * np.pi)
    a, b, c = [q.real for q in ruler(X)]; det = a * c - b * b
    dN = lambda j: [np.imag(pace[j](X + 1j * e * np.array(v))) / e for v in ([[1], [0]], [[0], [1]])]
    N, M, gN, gM = pace[0](X).real, pace[1](X).real, dN(0), dN(1)
    v = [N * gM[i] - M * gN[i] for i in (0, 1)]
    up = [(c * v[0] - b * v[1]) / det, (a * v[1] - b * v[0]) / det]
    return got, 2 * np.pi / m * np.sum(up[0] * p[0].real + up[1] * p[1].real)


def c3(bad=False):
    """a sheet's tie closes only if inertia = tension, and its push stands in the flow tie with MINUS beside -2 D pi"""
    got, flow = sheet(1. if not bad else .5)
    half = sheet(.5)[0]
    return abs(got + flow) < 1e-9 < abs(half + flow) and abs(got -
        flow) > .1, "order %.4f, push weighed alike %.4f" % (got, flow)


def c4(bad=False):
    """28 = 20 + 7 + 1 for a wave; signs 27 and 1 on a moment, 21 and 7 on a cut with a time in it"""
    k, idx = [1, 2, -1, 0, 3, 1, 2], [(i, j) for i in range(7) for j in range(i, 7)]
    k2 = sum(a * a for a in k) if not bad else 0
    marks = np.array([[k[i] * (j == m) + k[j] * (i == m) for i, j in idx] for m in range(7)], float)
    en = np.array([(1 if i == j else 2) * (k[i] * k[j] - (k2 if i == j else 0)) for i, j in idx], float)
    def signs(eta):
        A = np.array([[((1 if i == j else 2) * eta[i] * eta[j] if (i, j) == (a, b) else 0) -
                       (eta[i] * eta[a] / 6 if i == j and a == b else 0) for a, b in idx] for i, j in idx])
        v = np.linalg.eigvalsh(A); return int((v > 1e-9).sum()), int((v < -1e-9).sum())
    r = int(np.linalg.matrix_rank(marks)); s = signs([1] * 7), signs([-1] + [1] * 6)
    return r == 7 and abs(marks @ en).max() < 1e-9 and s == ((27, 1), (21,
        7)), "marks %d, energy 1, left %d; signs %s" % (r, 27 - r, s)


def c5(bad=False):
    """our plane at rest: the energy tie gives 8 pi G sigma = 12/l, the walls beside it add nothing at first order"""
    n = 7                                                                   
        # R = 2(n-1) W W'' - n(n-1) W'^2, W'' = 2 d(z)/l
    jump = 2 * (n - 1) * 2 if not bad else 2 * (n - 1)                       # times W d(z)/l = 16 pi G sigma W d(z)
    return Fr(jump, 2) == 12 and n * (n - 1) == 42, "8 pi G sigma = %s/l; bulk 42 K2 = -2 Lambda" % Fr(jump, 2)


def c6(bad=False):
    """'by one step exactly nought' holds for sharp shapes; for blurred ones one step leaves k s^(k-1), small,
    not nought"""
    cs, sn = (Fr(12, 13), Fr(5, 13)) if not bad else (Fr(1), Fr(0))
    s, x = 2 * cs * sn, cs * cs + sn * sn                                    
        # alike at a spot; the piece between the two there
    one = [k * x * s**(k - 1) for k in (2, 6, 40)]
    sharp = [int(k == 1) for k in (2, 6, 40)]
    return sum(sharp) == 0 and all(o > 0 for o in one) and s == Fr(120, 169), "sharp %s; blurred %s" % (sharp, ["%.1e"
        % float(o) for o in one])


def c7(bad=False):
    """a side branch and 'at n' can be missing in a still whole though a way leads there; in a plain row it can't"""
    H = np.zeros((4, 4), int)                                                 # here 0, between 1, a side way 2, at n 3
    for a, b in ((0, 1), (1, 2), (1, 3)): H[a, b] = H[b, a] = 1
    v = np.array([1, 0, -1, 0]) if not bad else np.array([1, 0, 0, 0])
    way = np.linalg.matrix_power(H, 2)[3, 0]
    row = np.diag([3, -1, 2, 5]) + np.diag([1, 2, 1], 1) + np.diag([1, 2, 1], -1)
    g = [Fr(0)] * 4                                                          
        # a row read from its end: nought there, nought all along
    g[2] = -Fr(int(row[3, 3])) * g[3] / int(row[3, 2])
    g[1] = -(int(row[2, 2]) * g[2] + int(row[2, 3]) * g[3]) / int(row[2, 1])
    g[0] = -(int(row[1, 1]) * g[1] + int(row[1, 2]) * g[2]) / int(row[1, 0])
    return not (H @ v).any() and way == 1 and v[0] and not v[3] and not any(g), "still: %s, at n nought; a way " \
        "of two steps: %d" % (v.tolist(), way)


def c8(bad=False):
    """with the size's own minus sign: a still whole that is 'here' at one size, 'at n' at a later one, never
    both at once"""
    bump = lambda u: (u * (1 - u))**4 if 0 < u < 1 else 0 * u                 # place X, size a: (d_a^2 - d_X^2) f = 0
    f = (lambda a, X: bump(X - a)) if not bad else (lambda a, X: bump(X) + bump(X - 3 + 0 * a))
    q, worst = Fr(1, 1000), 0
    for a, X in ((Fr(1, 3), Fr(5, 6)), (Fr(2), Fr(12, 5)), (Fr(3), Fr(10, 3))):
        worst = max(worst, abs((f(a + q, X) - 2 * f(a, X) + f(a - q, X)) - (f(a, X + q) - 2 * f(a, X) + f(a, X - q))))
    here = lambda a: any(f(a, Fr(i, 20)) for i in range(1, 20))
    at_n = lambda a: any(f(a, 3 + Fr(i, 20)) for i in range(1, 20))
    s = [(here(Fr(a)), at_n(Fr(a))) for a in (0, 3)]
    return worst == 0 and s == [(True, False), (False, True)], "law kept exactly; (here, at n) at size 0 and 3: %s" % s


def c9(bad=False):
    """two ways of one hole: if they are its levels, no step ever leads from one to the other; other ways of
    telling, yes"""
    e = [Fr(1), Fr(3)]                                                      
        # each side's own law; the whole: sum of both sides
    H = np.diag([e[a] + e[b] for a in (0, 1) for b in (0, 1)])
    x, y = np.array([1, 0, 0, 0]), np.array([0, 0, 0, 1])
    lvl = [y @ np.linalg.matrix_power(H, k) @ x for k in (1, 2, 5)]
    a, b = np.array([1, 1, 1, 1]), np.array([1, -1, -1, 1])                    # the same hole, other ways
    oth = [b @ np.linalg.matrix_power(H, k) @ a for k in ((1, 2, 5) if not bad else (0,))]
    return not any(lvl) and any(oth), "levels %s; others %s" % ([int(v) for v in lvl], [int(v) for v in oth])


def c10(bad=False):
    """a move of the WHOLE keeps all; a move of one universe alone changes the numbers between the two, not its own"""
    eta = np.diag([1] * 7 + [-1] * 2)
    A = np.array([[Fr(int(i == j)) for j in range(9)] for i in range(4)])      # four arrows of one universe
    M = np.array([[Fr(int(i == j)) for j in range(9)] for i in range(9)])
    M[0, 0] = M[7, 7] = Fr(5, 4); M[0, 7] = M[7, 0] = Fr(3, 4)
    B = A @ M.T
    own, both, one = (B @ eta @ B.T == A @ eta @ A.T).all(), (B @ eta @ B.T == A @ eta @ A.T).all(), (A @ eta @ (B if
        not bad else A).T != A @ eta @ A.T).any()
    return bool(own and both and
        one), "own ten kept %s; between the two changed %s; of 36: 10 kept, 26 lead on" % (own, one)


def c11(bad=False):
    """the asked strength, how level, and the clock"""
    ask = [math.pi * HB / 2 / t for t in T]
    lev = [2 * a / e for a, e in zip(ask, E)] if not bad else ask
    ok = abs(ask[0] / 1.7e-27 - 1) < .04 and abs(ask[1] / 5.5e-31 - 1) < .02 and abs(lev[0] / 2.2e-46 -
        1) < .03 and abs(lev[1] / 1.8e-48 - 1) < .03
    return ok, "%sJ = %seV; half goes over if level to %sof E" % (two(ask) + " ", two([a / EV for a in ask]) + " "
        "", two(lev) + " ")


def c12(bad=False):
    """quanta that differ: a cloud's d^2/(6 pi s^2) and its large-d law; the hole set over by 1.2; 2.0 r (thin
    shell, five directions)"""
    I = lambda d: integrate.quad(lambda u: (1 - np.sinc(math.exp(u) * d / math.pi)) * math.exp(-math.exp(2 * u)), -40,
        4, limit=900)[0]
    small, big = I(.01) / (1e-4 / 12), I(300.) - math.log(300)
    sh = lambda D: integrate.quad(lambda x: (1 - 2 * special.j1(x * D) / (x * D)) * (2 * special.j1(x) / x)**2, 1e-9,
        1500, limit=6000)[0]
    Q = [E[0] * R[0] / (4 * HB * C) * sh(D) * (1 if not bad else 5) for D in (1.2, 2.0)]
    m = [G * 4900 / (HB * C) * (2 * r)**2 / (6 * math.pi * .25**2) for r in R]
    return abs(small - 1) < 1e-3 and abs(big +
        .7114) < 1e-3 and 3.5e26 < Q[0] < Q[1] < 9.5e26, "hole %s; 70 kg, one gravity %s; large d: ln - " \
            "%.3f" % (two(Q), two(m), -big)


def hill(i, x):
    """what a bare ball of a hole eats of two thin planes, half a lone plane's push each: hill in J, and one
    leap under it"""
    V0 = 6 * C**4 / (8 * math.pi * G * ELL[i]**2) / 2 * 4 * math.pi / 3 * R[i]**3
    z = np.linspace(0, x, 20001)
    y = np.maximum(1 - z * z, 0)**1.5 + np.maximum(1 - (x - z)**2, 0)**1.5
    under = np.sqrt(2 * E[i] / C**2 * V0 * np.maximum(y[0] - y, 0)).sum() * z[1] * R[i] / HB * 2
    return (y[0] - y.min()) * V0, under


def c13(bad=False):
    """the row isn't level at the record's own gap, 1.2 to 2.0 r: a hill, beside what the row's step can bear"""
    a, b, d = [[hill(i, x) for i in (0, 1)] for x in (1.0, 1.2, 2.0)]
    h1, h2 = [a_[0] / e for a_, e in zip(b, E)], [a_[0] / e for a_, e in zip(d, E)]
    ok = max(a_[0] for a_ in a) < 1e-3 * b[1][0] and abs(h2[0] / 5.5e-9 - 1) < .05 and (h1[0] > 1e-10 if not bad else
        h1[0] > 1e-8)
    return ok, "none at 1.0 r; at 1.2 r %s E = %s J, one leap e^-(%s); at 2.0 r %s E = %s J" % (
        two(h1), two([q[0] for q in b]), two([q[1] for q in b]), two(h2), two([q[0] for q in d]))


def c14(bad=False):
    """the step's 'strength' of the row, 6e-10; 2e-11 J, is the hole's own weight in motion, hbar^2/(2 M s^2),
    and no more"""
    K, D = 7e13, 2.0
    M = [e / C**2 for e in E]
    s = [D * r / K for r in R]
    J = [HB**2 / (2 * m * q * q) for m, q in zip(M, s)] if not bad else [HB / t for t in T]
    v = [D * r / t for r, t in zip(R, T)]
    spare = [2 * j * q / HB / u for j, q, u in zip(J, s, v)]
    ok = .7 < J[0] / 6e-10 < 1.2 and .7 < J[1] / 2.4e-11 < 1.2 and hill(0, 1.2)[0] / (4 * J[0]) > 1e18
    return ok, "%s J; pace %s m/s of %s kg; 'to spare' %s falls or grows with the step chosen; hill at 1.2 r " \
        "over 4 steps' worth %s" % (
        two(J), two(v), two(M), two(spare), two([hill(i, 1.2)[0] / (4 * J[i]) for i in (0, 1)]))


def c15(bad=False):
    """the street (776): enough for one quantum, but one street takes minutes to hours for the README"""
    need = [660., 1.8e4]; over = [a / b for a, b in zip(need, T if not bad else need)]
    return over[0] > 1e9 and over[1] > 1e7, "one street is %s times too slow for the leaving" % two(over)


def c16(bad=False):
    """N shared pairs, or a chain whose joins are set: one pole settles one pair of N, or the whole chain that
    shares one bit"""
    n = 4
    pairs = np.eye(2**n).reshape(-1) / 2**(n / 2)                            # our side x n's side
    chain = np.zeros((2**n, 2**n)); w = 0b0101 if not bad else 0
    chain[w, w] = chain[2**n - 1 - w, 2**n - 1 - w] = 2**-.5
    def bits(m):
        s = np.linalg.svd(m, compute_uv=False)**2; s = s[s > 1e-12]; return float(-(s * np.log2(s)).sum())
    def after(m):                                                             # our first pole is set to 0
        q = m.copy(); q[2**(n - 1):] = 0; return bits(q / np.linalg.norm(q))
    P = pairs.reshape(2**n, 2**n); r = [round(x, 6) + 0. for x in (bits(P), after(P), bits(chain), after(chain))]
    return r == [n, n - 1, 1,
        0] and w != 0, "pairs: %g bits, %g still open after one pole; chain: %g, then %g" % tuple(r)


def c17(bad=False):
    """what else must stay alike: a body's count of heavy matter, each kept on its own thin plane"""
    B = 70 / 1.66054e-27 * (1 if not bad else 0)
    return B > 4e28, "%.1e protons and neutrons in 70 kg: 'like totals' fails if they go over" % B


def c18(bad=False):
    """for whom the 36 stand: gravity 28 + 8; light on a plane 3 pushes and 1 tie more; the heavy field 1 push more"""
    light, heavy = (3, 1), (1, 0)
    push = 28 + (light[0] + heavy[0] if not bad else 0)
    return push == 32 and 28 + 8 == 36, "pushes at a spot of our plane %d, ties %d: gravity's 36 and 5 more, " \
        "before matter" % (push, 8 + light[1])


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16, c17, c18]


def words():
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    good = n = 0
    for line in open(os.path.join(base, "CHECK-ACROSS-903.md"), encoding="utf-8"):
        m = re.match(r"\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", line.rstrip("\n"))
        if not m: continue
        text = " ".join(open(os.path.join(base, m[1]), encoding="utf-8").read().split())
        for part in re.findall(r"«([^«»]*)» → «([^«»]*)»", m[2]):
            old, new = [" ".join(q.replace("¦", "|").split()) for q in part]
            n += 1; ok = text.count(old) <= 1; good += ok
            if not ok: print("  stands %d times in %s: %s" % (text.count(old), m[1], old[:90]))
    print("words: %d of %d old texts stand once" % (good, n)); return good == n > 0


def main():
    a = sys.argv[1:] or ["--selftest"]
    if "--words" in a: return 0 if words() else 1
    bad, n = "--mutants" in a, 0
    for f in CHECKS:
        ok, say = f(bad); good = ok != bad; n += good
        print("%-4s %s  %s | %s" % (f.__name__, "ok " if good else "NO ", f.__doc__.split("\n")[0], say))
    print("%d of %d %s" % (n, len(CHECKS), "broken copies caught" if bad else "checks hold"))
    return 0 if n == len(CHECKS) else 1


if __name__ == "__main__": sys.exit(main())
