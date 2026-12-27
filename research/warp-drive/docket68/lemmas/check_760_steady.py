#!/usr/bin/env python3
"""check_760_steady.py -- second reader's own sums on what holds the coin's throat steady (items 760, 767, 768).
The page is CHECK-760-STEADY.md.
Own code, written from the laws; nothing is imported from the pages' scripts.

UNITS.  Lengths in the throat's radius a (or r_h), kappa^2 = 1 where not said, f = 1 - M/r^2 + c/r^4, Q = c/a^4,
q = sqrt f(a).  A ripple goes as exp(sig tau), tau the holder's own time.
COMPUTED HERE
  E1  the linear laws of gravity and of the lines' field, own derivation (polar waves on ds2 = -f dt2 + dr2/f + r2 dO3,
      gauge h_ti = h_ri = 0): the constraint is kept along the way, and Gauss's law of the sheet holds at the throat
  E2  ripples of a thin fluid holder, waves given off on both sides: the board's coin, one, two and three lobes
  E3  the same near cold: the power of the gate, and the gate at which a ripple is slower than a write
  E4  the same with a mirror close by on both sides, so that no wave gets away
  E5  the skin with its own Einstein term, cold: rate^2 = 4 + l(l+2)/3;  E6 the same skin, wide
  E7  round laws: the skin's, the lines-only skin's, their rates, and 15^(1/4)
  E8  the skin round nothing, and one more lines' skin round a cold mouth
  E9  light both ways: q = g + pi/(4 T g^2), the least L, T = 13.5 pi (a/L)^3
  E10 the null energy a ray meets on a layer: fields at rest between lines, or ringing; empty space between plates
  E11 the thin plane round the waist: a plain hole, no lines, lines, the third, 676's law, the count of lines
  E12 the smooth ending between two planes (768, section 6): R_kk, the distance, and that it runs off
  E13 two opposite poles: the strut's law, the centre;  E14 bend terms: stiffness, one size, the sign of a3
  E15 gravity turned at n: Q = 1 - 1/g, round rate, 1/2, 1.5;  E16 its ripples;  E17 its short waves
  E18 X = 3 pi/2, what light gets of vacuum and walls, the angle round two rings;  E19 no steady coin is above the bound
READ from the pages: the writes, l5, l, r_h, the lines that last.  ASSUMED: Einstein's law in five dimensions, thin
round sheets.  CLOSED, not touched: whose share is whose, coupled sides, reading at n, states of light.
Run: check_760_steady.py (numbers) | check_760_steady.py --selftest (numbers and one mutant each, all must be caught)
"""
import sys
import time
import warnings
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.linalg import null_space, schur
from scipy.optimize import brentq
from scipy.special import airy

warnings.filterwarnings("ignore")
PI = np.pi


def Mmat(r, s, M, c, k2):
    """y' = Mmat y, y = (A, B, D, al, be): h_tt = f A, h_tr = B, h_ij = 2 D r^2, h_rr = (A - 2D)/f, dA_t, dA_r"""
    e = np.sqrt(6 * c + 0j)
    W = r**4 - M * r * r + c
    m = np.zeros((5, 5), complex)
    m[0, :4] = [(r**4 - 3 * M * r * r + 5 * c) / (r * W), (2 * k2 * W + 3 * r**6 * s * s) / (3 * r * r * s * W),
                2 * (5 * M * r * r - 8 * c - 2 * r**4) / (r * W), -2 * e * r / W]
    m[1] = [r**4 * s / W, (3 * c - M * r * r - r**4) / (r * W), 2 * r**4 * s / W, 0, -2 * e / r**3]
    m[2, :3] = [1 / (2 * r), k2 / (6 * r * r * s), (3 * M * r * r - 4 * c - 2 * r**4) / (r * W)]
    m[3, 2], m[3, 4] = -4 * e / r**3, k2 * W / (r**6 * s) + s
    m[4, 3], m[4, 4] = r**8 * s / W**2, (3 * c - M * r * r - r**4) / (r * W)
    return m


def crow(r, s, M, c, k2, bad=0.):
    e = np.sqrt(6 * c + 0j)
    W = r**4 - M * r * r + c
    d = (-18 * M * M * r**4 + 9 * M * c * r * r - 6 * M * k2 * r**6 + 27 * M * r**6 + 6 * c * k2 * r**4 + 18 * c * r**4
         + 6 * k2 * r**8 + 9 * r**10 * s * s - 18 * r**8)
    return np.array([((18 + bad) * M * r * r - 27 * c + 3 * k2 * r**4 - 9 * r**4) / (6 * r**6),
                     (3 * M * k2 * r * r - 6 * c * k2 + 9 * r**6 * s * s) / (6 * r**7 * s), -d / (3 * r**6 * W),
                     3 * e / r**4, e * k2 * W / (r**9 * s)])


def side(s, M, c, l, wall=None, tol=1e-8, reach=14.):
    """two solutions at r = 1: those that die off outward (r taken into the complex plane), or a mirror at wall"""
    k2 = l * (l + 2)
    if wall:                                        # the wall's own shape and the field along it are held
        f, f1 = 1 - M / wall**2 + c / wall**4, 2 * M / wall**3 - 4 * c / wall**5
        cr = crow(wall, s, M, c, k2)
        v = np.array([f1 / f, 0, -1 / wall, -np.sqrt(6 * c + 0j) / wall**3, 0], complex)
        v[1] = -(cr @ v) / cr[1]
        Y0 = np.array([v, [0, -cr[4] / cr[1], 0, 0, 1.]], complex).T
        z = solve_ivp(lambda r, y: (Mmat(r, s, M, c, k2) @ y.reshape(5, 2)).ravel(), (wall, 1.), Y0.ravel(),
                      method="DOP853", rtol=tol, atol=tol * 1e-3)
        return z.y[:, -1].reshape(5, 2)
    d, S = np.exp(-1j * np.angle(s)), abs(s)
    X = max(reach / S, 6.)
    R = 1 + d * X
    cr = crow(R, s, M, c, k2)
    N = null_space(cr[None] / abs(cr).max())
    Z = schur(N.conj().T @ Mmat(R, s, M, c, k2) @ N * d, output="complex", sort=lambda z: z.real < 0)[1]
    Y0 = N @ Z[:, :2]
    Y0 = Y0 @ np.linalg.inv(Y0[[0, 3]])

    def rhs(x, y):
        y = y.reshape(5, 2)
        return (d * (Mmat(1 + d * x, s, M, c, k2) @ y) + S * y).ravel()
    return solve_ivp(rhs, (X, 0), Y0.ravel(), method="DOP853", rtol=tol, atol=tol * 1e-3).y[:, -1].reshape(5, 2)


def sheet(Y, sig, q, M, c, l):
    """what the sheet at r = 1 feels, columns: two waves, marks T, slip Z, marks P.
    rows: h_tautau, h_taui, h_L, h_T, K_tautau, K_taui, K_L, K_T, F_taui, E_n (own clock)"""
    k2, s, e, f = l * (l + 2), sig * q, np.sqrt(6 * c + 0j), q * q
    f1, f2 = 2 * M - 4 * c, -6 * M + 20 * c
    y = np.zeros((5, 5), complex)
    y[:, :2] = Y
    T, Z, P = np.eye(5)[2:]
    (A, B, D, al, be), (dA, dB, dD, dal, dbe) = y, Mmat(1., s, M, c, k2) @ y
    C = A - 2 * D
    htt = f * A - 2 * s * f * T - f1 * Z
    Ktt = q / 2 * (f1 * A + f * dA - 2 * s * B + C * f1 / 2)
    Ktt = Ktt - (s * f * f1 * T + (f * f2 / 2 + f1 * f1 / 4 + s * s) * Z) / q
    Kti = (f * s * P - f * B / 2 - s * Z - f * f1 * T / 2) / q
    return np.array([htt / f, (s * P - f * T) / q, 2 * D + 2 * Z - 2 * k2 * P / 3, 2 * P, Ktt / f, Kti / q,
                     q * (dD + 2 * D - C / 2) + Z * (f + f1 / 2) / q + k2 * (Z / q - 2 * q * P) / 3, 2 * q * P - Z / q,
                     (-e * Z - al) / q, e * (A - C) / 2 - 3 * e * Z + dal - s * be])


def mixed(R, q, M, c):
    """K^tau_tau, K_taui, K^L, K^T of one side"""
    return -R[4] + R[0] * (M - 2 * c) / q, R[5], R[6] - R[2] * q, R[7] - R[3] * q


def rules(sig, sides, l, eta=None, L=None, g=None, wall=None, bad=0., **kw):
    """the throat's rules; sides = ((M, c), (M, c)).  eta: fluid; L: skin; g: turned gravity, nothing there"""
    R = []
    for M, c in sides:
        q = np.sqrt(1 - M + c)
        R.append((sheet(side(sig * q, M, c, l, wall, **kw), sig, q, M, c, l), q, M, c))
    (r1, *_), (r2, *_) = R
    w = 1.
    if g:                                           # the turned side is worked with its field times sqrt(-g)
        w = np.sqrt(-g + 0j)
        w = w * np.sqrt(6 * R[1][3] + 0j) / (w * np.sqrt(6 * R[0][3] + 0j))
    rows = [np.r_[r1[i], -r2[i]] for i in range(4)] + [np.r_[r1[8], r2[8] / w], np.r_[r1[9], -r2[9] / w]]
    a, b = mixed(*R[0]), mixed(*R[1])
    tt, ti, LL, TT = [np.r_[a[i], b[i] * (-1 / g if g else 1)] for i in range(4)]
    htt, hti, hL, hT = [np.r_[r1[i], np.zeros(5)] for i in range(4)]
    k2, s = l * (l + 2), sig
    if g:
        rows += [tt, TT, LL, ti]
    elif L is None:
        rows += [tt + (2 + bad + 3 * eta) * LL, TT]
    else:                                           # sum of K_ab = L (R_ab - h_ab R/6), first order
        rtt = 1.5 * hL * s * s + k2 * s * hti - k2 * htt / 2
        rT = -hL / 2 + hT * s * s / 2 - hT * k2 / 6 - s * hti + htt / 2
        rL = hL * (s * s / 2 + 2 * k2 / 3 - 2) + hT * (2 * k2**2 / 9 - 2 * k2 / 3) + k2 * s * hti / 3 - k2 * htt / 6
        rti = -hL * s - hT * s * (k2 / 3 - 1) - hti
        sc = (rtt + 3 * rL) / 6
        rows += [tt - L * (rtt - sc), TT - L * rT, LL - L * (rL - sc), ti - L * rti]
    return np.array(rows)


def det(sig, sides, l, full=False, **kw):
    m = rules(sig, sides, l, **kw)
    if l == 1:                                      # no traceless parts; the marks left over are used to put Z = 0
        m = m[:, [0, 1, 5, 6, 7, 9]]
        n = [0, 1, 2, 4, 5, 6]
    else:
        m = m[:, [0, 1, 3, 5, 6, 7, 8, 9]]
        n = list(range(8))
    if full:
        v = np.linalg.svd(m[n] / abs(m[n]).max(1)[:, None])[2][-1].conj()
        return max(abs(m[8:] @ v) / (abs(m[8:]) @ abs(v)))
    return np.linalg.det(m[n] / abs(m[n]).max(1)[:, None])


def root(F, z, n=25):
    z0, z1 = z, z * 1.001 + 1e-4
    f0, f1 = F(z0), F(z1)
    for _ in range(n):
        z2 = z1 - f1 * (z1 - z0) / (f1 - f0)
        if abs(z2 - z1) > .3:
            z2 = z1 + .3 * (z2 - z1) / abs(z2 - z1)
        z0, f0, z1 = z1, f1, z2
        f1 = F(z1)
        if abs(z1 - z0) < 1e-10 or f1 == f0:
            break
    return z1


BOARD = ((.655, 1.01), (1.655, 1.01))
like = lambda q: ((2 - q * q, 1.),) * 2
near = lambda x, y, t: abs(x - y) <= t


def e1(mut=False):
    s, (M, c), l = .4 + .7j, BOARD[1], 3
    q = np.sqrt(1 - M + c)
    Y = side(s * q, M, c, l)
    cr = crow(1., s * q, M, c, 15, 1. if mut else 0.)
    a = max(abs(cr @ Y) / (abs(cr) @ abs(Y)))
    R = sheet(Y, s, q, M, c, l)
    tt, _, LL, TT = mixed(R, q, M, c)
    htt, hti, hL, hT = R[:4]
    qp, k2 = (M - 2 * c) / q, 15
    ric = 1.5 * hL * s * s + k2 * s * hti - k2 * htt / 2 + 3 * (
        hL * (s * s / 2 + 2 * k2 / 3 - 2) + hT * (2 * k2**2 / 9 - 2 * k2 / 3) + k2 * s * hti / 3 - k2 * htt / 6)
    d = ric + 2 * (qp * tt + 3 * q * LL) - 2 * (qp + 3 * q) * (tt + 3 * LL) - 2 * np.sqrt(6 * c) * R[9]
    b = max(abs(d)) / abs(ric).max()
    return a < 1e-7 and b < 1e-7, "constraint kept to %.0e, Gauss's law of the sheet to %.0e" % (a, b)


def e2(mut=False):
    want = ((1 / 3, 1, .0474 + 1.22j), (.5, 1, .1357 + 1.416j), (0., 2, .2313 + 1.018j), (1 / 3, 2, .1647 + 1.1439j),
            (1 / 3, 3, .2392 + 2.649j))
    got = [root(lambda z: det(z, BOARD, l, eta=e, bad=.5 if mut else 0.), z0 * 1.02) for e, l, z0 in want]
    ok = all(near(z, w, 2e-3) for z, (_, _, w) in zip(got, want))
    return ok, "board's coin, growth a clock: " + ", ".join(
        "%d lobes (stiffness %.2f) %.3f" % (l, e, z.real) for z, (e, l, _) in zip(got, want))


def e3(mut=False):
    g = [root(lambda z: det(z, like(q), 2, eta=1 / 3, tol=1e-9, reach=16.), z0).real
         for q, z0 in ((.15, .001 + 2.21j), (.1, .0001 + 2.324j))]
    p = np.log(g[0] / g[1]) / np.log(1.5)
    gates = [.1 * (1 / (T * .1 * g[1]))**(1 / (9 if not mut else 7)) for T in (3.7e25, 9.3e28)]
    return 8 < p < 9 and near(gates[0], 1.1e-3, 1e-4) and near(gates[1], 4.7e-4, 5e-5), \
        "near cold %.1e and %.1e a clock at gates 0.15 and 0.1, power %.1f (own clock); slower than a write under " \
        "%.1e, %.1e" % (*g, p, *gates)


def e4(mut=False):
    z = root(lambda z: det(z, BOARD, 2, eta=1 / 3, wall=1.3 if not mut else 2.5), .35 + .93j)
    F = abs(det(z, BOARD, 2, eta=1 / 3, wall=1.3))
    return near(z, .3593 + .9361j, 2e-3) and F < 1e-8, \
        "a mirror at 1.3 a on both sides, nothing gets away: two lobes still grow, %.2f a clock" % z.real


def e5(mut=False):
    out, grow = [], []
    for l, d in ((1, 4.5), (2, 2.8), (3, 2.2), (4, 1.9), (0, 3.66)):       # 0: the throat's own even wave of 3 lobes
        n, rule = l or 3, np.sqrt(4 + (l or 3) * ((l or 3) + 2) / 3 * (-1 if mut else 1) + 0j).real
        top = np.sqrt(4 + n * (n + 2) / 3)
        v = [root(lambda x: det(x, like(q), n, L=2 * q, wall=3., tol=1e-9), 1e-5 + 1j * (top - d * q))
             for q in (.02, .01)]
        out.append((2 * v[1].imag - v[0].imag, rule))
        grow += [abs(x.real) for x in v]
    return all(near(a, b, .01) for a, b in out) and max(grow) < 1e-8, "cold skin's ripples, 1 to 4 lobes: " + ", ".join(
        "%.3f (rule %.3f)" % x for x in out[:4]) + "; growth under %.0e; a wave of the throat with 3 lobes: %.3f, IN " \
        "TUNE with the ripple of 3" % (max(grow), out[4][0])


def e6(mut=False):
    S = ((.9, 1.), (1.9, 1.))
    L = sum(np.sqrt(1 - M + c) for M, c in S) * (1 if not mut else 1.2)
    want = ((1, .0511 + .709j), (2, .1786 + .989j), (3, .4136 + 1.659j), (4, .4533 + 2.3644j))
    got = [root(lambda z: det(z, S, l, L=L), w * 1.01) for l, w in want]
    left = max(det(z, S, l, L=L, full=True) for z, (l, _) in zip(got[1:], want[1:]))
    return all(near(z, w, 3e-3) for z, (_, w) in zip(got, want)) and left < 1e-6, \
        "WIDE skin (gates 1.05, 0.32; the README over alone), growth a clock for 1, 2, 3, 4 lobes: %s; rules left " \
        "out hold to %.0e" % (", ".join("%.2f" % z.real for z in got), left)


def ring(q1, q2, Q, work, a=1., bad=0.):
    """rate^2 of a round shake, from sum sqrt(f + v^2) + W(a, v^2) = 0; work(a, w) the sheet's part"""
    M = [(1 + Q - q * q) for q in (q1, q2)]
    F = lambda x, w: sum(np.sqrt(1 - m / x**2 + Q / x**4 + w) for m in M) + work(x, w)
    h = 2e-4
    return (F(1 + h, 0) + F(1 - h, 0) - 2 * F(1, 0)) / h**2 / (2 * (F(1, h * h) - F(1, 0)) / h**2 * (1 + bad)), \
        F(1, 0), (F(1 + h, 0) - F(1 - h, 0)) / (2 * h)


def e7(mut=False):
    rng, bad = np.random.default_rng(3), 0.
    for _ in range(20):
        q1, q2 = rng.uniform(.05, 1.3, 2)
        r, z, d = ring(q1, q2, 1., lambda x, w: -(q1 + q2) * (1 + w) / x, bad=.1 * mut)
        if abs(1 - 2 * q1 * q2) > .1:
            bad = max(bad, abs(r * (1 - 2 * q1 * q2) / 4 - 1), abs(z), abs(d))
        Q = 1 + 4 * q1 * q2                         # lines only: sum sqrt(f + v^2) = s c/a^5
        r, z, d = ring(q1, q2, Q, lambda x, w: -(q1 + q2) / x**5)
        bad = max(bad, abs(r - 4 * (1 + 2 * q1 * q2 - 4 * q1**2 - 4 * q2**2)) / 80, abs(z), abs(d) / 10)
    th = np.linspace(0, PI / 2, 20001)
    a = max(np.cos(2 * th) / (4 - np.sin(2 * th)))**-.5
    return bad < 1e-3 and near(a, 15**.25, 1e-6), "skin: L/a = q1 + q2 at Q = 1, rate^2 = 4/(1 - 2 q1 q2); lines-only " \
        "skin: Q, rate^2 as printed (worst miss %.0e); a whole README alone from %.3f r_h" % (bad, a)


def e8(mut=False):
    r = []
    for a, L in ((1., .3), (5., .01), (.01, 2.)):
        M = brentq(lambda m: np.sqrt(1 - m / a**2) - 1 - L / a, -1e9, a * a * (1 - 1e-12), xtol=1e-14)
        r.append(M / -(2 * a * L * (1 if not mut else .5) + L * L) - 1)
    x = np.linspace(0, 1, 100001)
    k = 2 * max(x**3 - x**5)
    return max(map(abs, r)) < 1e-6 and near(k, .37, .003), "skin round nothing: M = -(2aL + L^2) to %.0e; one more " \
        "lines' skin round a cold mouth: -%.3f s r_h" % (max(map(abs, r)), k)


def e9(mut=False):
    k = quad(lambda u: np.cosh(2 * u)**-3, 0, 30)[0] * 2      # (r'/N)' = -2/(T N^3), N = g cosh 2u
    l5, out = 1 / 1.52e9, []
    for T in (3.7e25, 2.2e28, 9.3e28):
        g = np.geomspace(1e-11, 1e-6, 200001)
        q = (g + k / (T * g * g)).min() * (1 if not mut else 1.3)
        out.append((2 * q / l5, 13.5 * PI / (2 * q)**3 / T))
    ok = near(k, PI / 4, 1e-6) and all(near(a, b, .1) and near(c, 1, 1e-3) for (a, c), b in zip(out, (15.9, 1.9, 1.17)))
    return ok, "light both ways adds %.4f/(T g^2) to the slope; least L %.1f, %.2f, %.2f l5; T = 13.5 pi (a/L)^3" \
        % (k, *[x[0] for x in out])


def e10(mut=False):
    x, u = np.linspace(-9, 9, 20001), .3
    h = x[1] - x[0]
    ph = .7 / np.cosh(x)
    d = -ph * np.tanh(x)                            # a lump of field between lines of energy u; it lets lines in easier
    work = (u / (1 + 2 * ph**2) - u).sum() * h      # so the lines gain
    V = d * d / 2 - (u / (1 + 2 * ph**2) - u)       # rest only if T_nn = -u all through: this fixes what V has to be
    T0 = (d * d / 2 + V).sum() * h
    slopes = (d * d).sum() * h * (1 if not mut else -1)
    # by the clock: a field that rings, cos(w t) F(x): T_kk = (dF cos - w F sin)^2 on every ray
    t = np.linspace(0, 6, 101)[:, None]
    ring_ = ((d * np.cos(1.3 * t) - 1.3 * ph * np.sin(1.3 * t))**2).min()
    k = lambda th: -1. + np.sin(th)**2 - 3 * np.cos(th)**2           # empty space between plates (four dimensions)
    ok = near(T0 + work, slopes, 1e-9) and work < 0 and ring_ >= 0 and k(0) == -4 and abs(k(PI / 2)) < 1e-12
    return ok, "field layer at rest between lines: own tension %.3f, the lines' work %.3f, sum = slopes^2 = %.3f; " \
        "between plates the gap alone gives a ray %.0f across, %.0f along (plates not counted)" % (
            T0, work, slopes, k(0), abs(k(PI / 2)))


def slip(M, c, start):
    """thin plane round the waist, still: xi -> z (1/r + D/r^2); D < 0 holds the throat, D > 0 sheds it"""
    R, a, x0, p0 = 400., *start
    f = lambda r: 1 - M / r**2 + c / r**4
    x, p = solve_ivp(lambda r, y: [y[1] / (f(r) * r**4), -2 * r * r * y[0]], (a, R), [x0, p0], rtol=1e-10, atol=1e-13,
                     method="DOP853").y[:, -1]
    A, B = R * x, -R * R * p / (f(R) * R**4)
    return (B - A) * R / (2 * A - B)


def nodes(k_of, w_of, e=1e-9):
    """does a still slip of the plane in the endless cold tube turn over?  k = sideways pull over weight"""
    k = k_of(1.)
    lam = (-1 + np.sqrt(1 - 2 * k + 0j)).real / 2

    def rhs(y, Y):
        rho = np.exp(y)
        r = 1 + rho
        F = (1 - 1 / r**2)**2
        return [rho * Y[1] / (F * r**4 * w_of(r)), -rho * 2 * r * r * k_of(r) * w_of(r) * Y[0]]
    r = 1 + e
    s = solve_ivp(rhs, (np.log(e), np.log(1e4)), [1., (1 - 1 / r**2)**2 * w_of(1.) * lam / e], rtol=1e-9, atol=1e-14,
                  method="DOP853", max_step=.5)
    return int((np.diff(np.sign(s.y[0])) != 0).sum())


def e11(mut=False):
    hole = slip(1., 0., (1 + 1e-6, 1., -2e-6))
    bare = slip(.75, 0., (1., 1., 0.))
    turn = [brentq(lambda q: slip(1 + Q - q * q, Q, (1., 1., 0.)), .3, 1.05)**2 / Q for Q in (.5, 1.)]
    mx = lambda u: nodes(lambda r: (1 - u / r**4) / (1 + u / r**4), lambda r: 1 + u / r**4)
    bi = lambda b: nodes(lambda r: 1 / (1 + (b / r**2)**2), lambda r: np.sqrt(1 + (b / r**2)**2))
    third = [mx(u) for u in (.28, .335, .6)] + [bi(b) for b in (.9, 1.005, 1.3)]
    n = []
    for rh, ell, l5 in ((8.5e-18, .667e-9, 5.6e-27), (2.1e-16, 10.607e-6, 1.4e-25)):
        tau = 3 / (4 * PI * l5**3 * ell)
        n += [np.sqrt(32 * PI / 137 * rh**4 * tau * w) for w in (1 / 3, 1 / 2)]       # Maxwell; 676's law, b = 1
    ok = abs(hole) < 1e-5 and bare < 0 and all(.74 < t < .8 for t in turn) and third[0] > 0 and third[3] > 0 \
        and third[1] == third[2] == third[4] == third[5] == 0 and near(n[0], 1.6e9 * (1 if not mut else 2), 5e7) \
        and near(n[2], 6.2e7, 1e6)
    return ok, "plain hole %.0e, no lines %.2f (holds); lines: turns at gate^2 = %.2f, %.2f Q; a third is right: %s " \
        "turnings at 0.28, 0.335, 0.6 of the push; 676's law b = 1: %s at 0.9, 1.005, 1.3. Lines: %.1e, %.1e (small)" \
        ", %.1e, %.1e (large)" % (hole, bare, *turn, third[:3], third[3:], *n)


def gpy(s, R=16.):
    s2 = s * s
    F = lambda r, b, d: (b * (2 * r**3 * s2 - 3 * r * r * s2 + 8) - 2 * d * (r - 2) * (4 * r - 3)) / (
        r * (r - 1) * (2 * r - 3))
    sl = -(8 - s2) / 2
    Y, pts = np.array([1 + sl * 1e-4, sl], complex), [1 + 1e-4, 1.2, 1.5 + .4j, 2., R]
    for p, q in zip(pts[:-1], pts[1:]):
        d = q - p
        Y = solve_ivp(lambda t, y: [d * y[1], d * F(p + t * d, *y)], (0, 1), Y, rtol=1e-10, atol=1e-14,
                      method="DOP853").y[:, -1]
    return Y[0].real * np.exp(-s * R)


def e12(mut=False):
    r, x, p = sp.symbols("r x p", positive=True)
    f = 1 - 1 / r                                   # ds2 = -dt2 + dr2/f + f dy2 + r2 dO2, our plane at y = 0
    Kr = sp.simplify(-sp.sqrt(f) * sp.diff(sp.sqrt(f), r) / r)       # curvature of (r, theta): twice it is R_rr
    kk = sp.simplify(2 * Kr * r**3)
    per = 4 * PI / float(sp.diff(f, r).subs(r, 1))
    s = brentq(gpy, .6, 1.1)
    ok = kk == (-1 if not mut else 1) and near(per / 2, 2 * PI, 1e-9) and near(1 / s, 1.14, .01)
    return ok, "smooth end between two planes: R_kk = %s a/r^3, distance %.3f a = 2 pi a; and it RUNS OFF, %.3f a " \
        "clock, e-fold in %.2f clocks" % (kk, per / 2, s, 1 / s)


def e13(mut=False):
    out = []
    for a in (10., 3., 1.):
        rp = 1 + np.sqrt(1 + a * a)
        F, q, B = ((1 + 1 / a**2)**2 - 1) / 4, rp / a, 2 / (rp + a)**2
        L = lambda b, A: (1 + b * A / 2)**2         # the outer field multiplies the axis by this; A = 2q between, 0 out
        ratio = (1 + 4 * F) / (L(B, 2 * q) / L(B, 0))**(2 if not mut else 1)
        out.append((abs(ratio - 1), F, ((a + B * rp) / rp)**2))
    u = sp.symbols("u")
    a, k2, R2 = 3, 10, (1 + sp.sqrt(10))**2
    N = a**2 * (1 - u**2) / (R2 - a**2 * u**2)      # B = 0: pace of clocks on the axis; proper length dl = a^2 S/k^3 du
    bend = float((sp.diff(N, u, 2) / N).subs(u, 0) * k2**3 / (a**4 * R2**2))
    ok = max(o[0] for o in out) < 1e-12 and near(out[2][1], .75, 1e-9) and near(out[0][2], .83, .01) \
        and near(out[2][2], .34, .01) and near(bend, -.040, 1e-3)
    return ok, "two cold poles: (1 + Bq)^4 = 1 + 4F at B = 2M/(r+ + a)^2 to %.0e; F %.3f, %.3f, %.2f; clock %.2f, " \
        "%.2f, %.2f; bend along at a = 3, B = 0: %.3f" % (max(o[0] for o in out), *[o[1] for o in out],
                                                          *[o[2] for o in out], bend)


_mini = []


def e14(mut=False):
    if not _mini:                                   # ds2 = -N2 dt2 + h2 dx2 + r2 dO2, F = P on the spheres
        x, K, P, a1, a2, a3 = sp.symbols("x K P a1 a2 a3", positive=True)
        N, h, r = [sp.Function(z)(x) for z in "Nhr"]
        D = lambda z: sp.diff(z, x) / h
        S, Kr, Kt, Kn = (1 - D(r)**2) / r**2, -D(D(r)) / r, -D(N) * D(r) / (N * r), -D(D(N)) / N
        B2 = P**2 / r**4
        L = N * h * r**2 * ((S + 2 * Kr + 2 * Kt + Kn) / K - B2 / 2 + 4 * a1 * (S + 2 * Kr + 2 * Kt + Kn) * B2
                            + 2 * a2 * (S + Kr + Kt) * B2 + 4 * a3 * S * B2)
        E = [(sp.diff(L, z) - sp.diff(sp.diff(L, sp.diff(z, x)), x) + sp.diff(sp.diff(L, sp.diff(z, x, 2)), x, 2)
              ).subs(h, 1).doit() for z in (N, h)]
        n = sp.expand(sp.simplify((N * E[0] - E[1]) / N * r**4))
        R, r1, r2, Nn, n1 = sp.symbols("R r1 r2 Nn n1", positive=True)
        cut = lambda z: sp.expand(z.subs(sp.diff(r, x, 2), r2).subs(sp.diff(r, x), r1).subs(sp.diff(N, x), n1)
                                  .subs(N, Nn).subs(r, R))
        n, e = cut(n), cut(sp.expand(sp.simplify(E[1])))
        _mini.append((n.coeff(r2, 1), n.coeff(r1, 2), e.subs({r1: 0, n1: 0}), (R, K, P, a1, a2, a3, Nn)))
    s2, s1, con, (R, K, P, a1, a2, a3, Nn) = _mini[0]
    st = sp.simplify(s2 / (-2 * R**5 / K) - (1 - 4 * K * a1 * P**2 / R**4)) == 0
    k = {K: R**4 / (4 * a1 * P**2)}
    # near the middle r = R + r2 x^2/2: the stiffness is 4 (r - R)/R, so 2/R of -2R^5/K has to meet the r'^2 part
    smooth = sp.simplify((-4 * R**4 / K).subs(k) + s1) / P**2
    size = sp.solve(sp.simplify(con.subs(k)), R**2) or sp.solve(sp.simplify(con.subs(k) * R**4 / (P**2 * Nn)), R)
    size = sp.simplify(size[0]**2 if size[0].has(sp.sqrt) or size[0].is_Pow else size[0]).subs(a2, -6 * a1 - a3 / 2)
    one = sp.simplify(smooth + 8 * (12 * a1 + 2 * a2 + a3)) == 0
    asq = sp.simplify(size - (6 * a3 - 8 * a1)) == 0
    # loop of the electron on empty bend: heat-kernel weights of Q = F^ab F^cd R_abcd, from tr a_3 (own reduction)
    q = -16 + 24 + 60 - 60 if not mut else -16 - 24 + 60 - 60
    a3e = q / 360 / 8 * 720             # in alpha/(720 pi m^2), L = -F^2/4 + a3 Riem FF, spheres bend plus
    return st and one and asq and near(a3e, 2, 1e-9), "stiffness 1 - 4 K a1 P^2/r^4: %s; smooth asks 12 a1 + 2 a2 " \
        "+ a3 = 0: %s; a^2 = 6 a3 - 8 a1: %s; the electron's a3 = %+.0f (alpha/720 pi m^2), so above nought" % (
            st, one, asq, a3e)


def turned(g, q1):
    Q = 1 - 1 / g
    return (1 + Q - q1 * q1, Q), (1 - g * Q - (g * q1)**2, -g * Q)


def e15(mut=False):
    bad = 0.
    for g, q1 in ((2., 1.2), (1.3, .7), (5., .4)):
        (M1, c1), (M2, c2) = turned(g, q1)
        f = [lambda r: 1 - M1 / r**2 + c1 / r**4, lambda r: 1 - M2 / r**2 + c2 / r**4]
        V = lambda r: (f[1](r) - g * g * f[0](r)) / (g * g - 1)          # v^2 of the bare join
        h = 1e-3
        rate = -(V(1 + h) + V(1 - h) - 2 * V(1)) / h**2 / 2
        lay = [(x(1 + h) / (1 + h)**2 - x(1 - h) / (1 - h)**2) / (2 * h) for x in f]      # does f/r^2 fall outward?
        bad = max(bad, abs(V(1)), abs(rate - 4), abs(lay[0] * g / 2 / (1 - 2 * g * q1 * q1) - 1),
                  abs(lay[1] / g / 2 / (1 - 2 * g * q1 * q1) - 1))
    before = lambda g: g * (2 - 1 / g)
    ex = turned(2., 1.5**.5)[1][0] / -2, turned(2., .5**.5)[1][0] / -2       # n's weight = M/(-g)
    gmin = 1.5 if not mut else 1.4
    ok = bad < 1e-3 and near(before(2.), 3, 1e-12) and near(before(gmin) - gmin, .5, 1e-9) \
        and near(ex[0], 3, 1e-9) and near(ex[1], 1, 1e-9)
    return ok, "turned gravity, Q = 1 - 1/g: stands bare at any size and gate, round rate 2/a (miss %.0e); light " \
        "falls away on both sides just when q1 q2 > 1/2; g = 2: n's side %.0f E, then %.0f E; g over 1.5" \
        % (bad, *ex)


def e16(mut=False):
    S = turned(2., 1.5**.5)
    z = [root(lambda x: det(x, S, l, g=2., tol=1e-7), w) for l, w in ((2, .09 + .37j), (3, .12 + .76j), (4, .13 + 1.2j))]
    left = [det(x, S, l, g=2., tol=1e-8, full=True) for x, l in zip(z, (2, 3, 4))]
    fold = [1 / x.real / 1.5**.5 for x in z]
    ok = near(fold[0], 9.1, .2) and near(fold[1], 6.8, .2) and near(fold[2], 6.3 if not mut else 9., .2)
    ok = ok and max(left) < 1e-5
    return ok, "turned gravity, g = 2: 2, 3, 4 lobes e-fold in %.1f, %.1f, %.1f of our clocks; rules left out: %.0e" \
        % (*fold, max(left))


def e17(mut=False):
    g, b = 2., 2.**(1 / 3)                          # q1 q2 < 1/2: waves hang at the throat; slopes 1 : g
    lam = lambda z: airy(z)[1] / airy(z)[0]
    F = lambda z: g * lam(z) - b * lam(z / b**2)
    out = []
    for x in np.arange(-6, 1, .7):
        for y in (.3, 1., 2.):
            z = root(F, x + 1j * y, 60)
            if abs(F(z)) < 1e-8 and abs(z.imag) > .05 and abs(z) < 12:
                out.append(z)
    best = min(out, key=abs) if out else 0
    # w^2 = k^2 - z alpha^2, alpha^2 as k^(4/3): Im w as k^(1/3)
    al = lambda k: (.5 * k * k)**(2 / 3)
    im = [abs(np.sqrt(k * k - best * al(k) + 0j).imag) for k in (1e3, 8e3)]
    ok = bool(out) and near(im[1] / im[0], 2 if not mut else 1, .05)
    return ok, "turned gravity, q1 q2 < 1/2: hanging waves with z = %s; growth doubles at a wave 8 times shorter " \
        "(%.2f)" % (np.round(best, 2), im[1] / max(im[0], 1e-30))


def e18(mut=False):
    E, G5 = 3 * PI / 8, 1.                          # a hole of radius 1: E = (3 pi/8) r_h^2 c^4/G5
    X = 4 * E * G5
    eta = np.diag([-1., 1, 1, 1, 1])
    ray = lambda th: np.array([1, np.cos(th), 0, 0, np.sin(th)])     # th: angle to the wall, whose normal is the last
    vac, wal = -.7 * eta, -.7 * np.diag([-1., 1, 1, 1, 0])
    on = lambda T, th: ray(th) @ T @ ray(th)
    ang = [X / b**2 for b in (1.5, 1.2)]            # two rings, spheres of radius b: 2 d 4 pi b^2/(8 pi G5) = X
    zero = [on(vac, .5), on(wal, 0.)] + ([on(wal, .5)] if mut else [])
    ok = near(X, 1.5 * PI, 1e-12) and max(map(abs, zero)) < 1e-12 and on(wal, .5) > 0 and 2 < ang[0] < ang[1] < 5
    return ok, "X = %.3f = 3 pi/2; vacuum energy gives nought on every ray, a wall's only along it (aslant: %.2f s); " \
        "two rings: angle too large by %.1f to %.1f" % (X, on(wal, .5) / .7, *ang)


def e19(mut=False):
    rng = np.random.default_rng(1)
    q1, q2, Q = rng.uniform(0, 2, (2, 400000)).tolist() + [rng.uniform(0, 4, 400000)]
    q1, q2 = np.array(q1), np.array(q2)
    S, I = q1 + q2, 1 / q1 + 1 / q2
    t = -(1 - Q) * I / 2
    L = S + t
    M = [1 + Q - q * q for q in (q1, q2)]
    fa = [2 * m - 4 * Q for m in M]
    faa = [-6 * m + 20 * Q for m in M]
    Faa = sum(b / (2 * q) - a * a / (4 * q**3) for a, b, q in zip(fa, faa, (q1, q2))) - 2 * L
    rate = Faa / (2 * (I / 2 - L))
    good = (rate > 0) & (I / 2 - L > 0) & (L > 0)
    over = [(m >= 2 * np.sqrt(Q)) & (abs(m) > 0) for m in M]
    face = lambda m: (m >= 2 * np.sqrt(Q)) & (m > 2)          # a face outside the throat: r^2 = (M + root)/2 > 1
    good &= ~face(M[0]) & ~face(M[1])
    n = int((good & (over[0] | over[1])).sum())
    if mut:
        n = int((~good & (over[0] | over[1])).sum())
    return n == 0 and good.sum() > 1e4, "of %d open, steady coins with the bend skin %d have a mouth as heavy as its " \
        "lines ask" % (good.sum(), n)


CHECKS = [e1, e2, e3, e4, e5, e6, e7, e8, e9, e10, e11, e12, e13, e14, e15, e16, e17, e18, e19]


def main():
    test, bad, t0 = "--selftest" in sys.argv, 0, time.time()
    for c in CHECKS:
        t = time.time()
        ok, txt = c()
        bad += not ok
        line = "%-4s %s %s" % (c.__name__.upper(), "ok  " if ok else "FAIL", txt)
        if test:
            try:
                m = c(True)[0]
            except Exception:
                m = False
            bad += bool(m)
            line += "  [mutant %s]" % ("LIVES" if m else "caught")
        print(line, "(%.1f s)" % (time.time() - t) if "-t" in sys.argv else "", flush=True)
    print("%d checks%s, %d bad, %.0f s" % (len(CHECKS), " and as many mutants" if test else "", bad, time.time() - t0))
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
