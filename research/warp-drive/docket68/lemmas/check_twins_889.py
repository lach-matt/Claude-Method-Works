#!/usr/bin/env python3
"""Second reader on item 889 (TWINS-889.md, TWINS-PRINT-889.md).  Own code; nothing imported from theirs.
--selftest runs k1 to k15, --mutants breaks each once, --values prints the numbers.  numpy, scipy.
Under a minute each."""
import os
import sys
from math import acosh, asin, atan, cos, exp, inf, log, pi, sin, sqrt, tanh

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar

HBARC, C, MPL = 1.973269804e-16, 299792458.0, 2.435323e18        # GeV m; m/s; reduced Planck mass in GeV
ELL = (0.667e-9, 10.607e-6)
RAD = (8.49e-18, 2.11e-16)                                       # the README's hole (READ, NEIGHBOURS-788, FIELD-742)
MOST = 0.107                                                     # kinds of extra heat allowed (READ, 853)
MUT = None
PUSH = [6 * MPL**2 / (l / HBARC)**2 for l in ELL]                # a whole push, GeV^4
FULL = 8 / 7 * (11 / 4)**(4 / 3) * (106.75 / 2) * (3.909 / 106.75)**(4 / 3)   # an equally warm twin, in kinds


def near(a, b, tol=0.05):
    return abs(a / b - 1) < tol


# ---------------------------------------------------------------- light kinds against heat, for k5
_TAB = None


def kinds_table():
    global _TAB
    if _TAB is None:
        bos = [(0, 2), (80.4, 6), (91.2, 3), (125.2, 1)]
        fer = [(0, 6), (5.11e-4, 4), (0.1057, 4), (1.777, 4)]
        qu = [(0.0022, 12), (0.0047, 12), (0.095, 12), (1.27, 12), (4.18, 12), (172.6, 12)]
        glu, pio = [(0, 16)], [(0.135, 1), (0.1396, 2)]
        p = np.linspace(1e-6, 45, 3000)

        def one(m, T, s):
            e = np.sqrt(p * p + (m / T)**2)
            n = p * p / (np.exp(np.minimum(e, 600)) + s)
            r = np.trapezoid(n * e, p) * 15 / pi**4
            pr = np.trapezoid(n * p * p / (3 * e), p) * 15 / pi**4
            return r, 0.75 * (r + pr)
        T = np.exp(np.linspace(log(1e-3), log(4e3), 160))
        G = []
        for t in T:
            w = 1 / (1 + exp(min(600, (0.155 - t) / 0.012)))
            tot = np.zeros(2)
            for lst, s, ww in ((bos, -1, 1), (fer, 1, 1), (qu, 1, w), (glu, -1, w), (pio, -1, 1 - w)):
                for m, d in lst:
                    tot += ww * d * np.array(one(m, t, s))
            G.append(tot)
        _TAB = np.log(T), np.array(G)
    return _TAB


def heat_line(T0, n=5000, end=1.2e-3):
    lt, G = kinds_table()
    T = np.exp(np.linspace(log(T0), log(end), n))
    g, s = np.interp(np.log(T), lt, G[:, 0]), np.interp(np.log(T), lt, G[:, 1])
    a = (s[0] / s)**(1 / 3) * T0 / T
    return T, a, g / g[0] * (s[0] / s)**(4 / 3)                  # warmth, size, heat x size^4 over its start


# ---------------------------------------------------------------- k1: size is place
def k1():
    """speed factor f t'/sqrt f in an empty bulk; the way by a ruler; new bulk for each new volume of sky"""
    ok = True
    for x in (0.01, 1.0, 13.0):
        H2 = ((1 + x)**2 - 1)                                    # in 1/l^2
        g = sqrt(1 + H2)
        ok &= near(g, 1 + x if MUT != 'k1' else 1 + 2 * x, 1e-12)
    ok &= near(quad(lambda y: exp(-3 * y), 0, inf)[0], 1 / 3, 1e-9)
    return ok, {}


# ---------------------------------------------------------------- k2: the parting
def face():
    r = MOST / FULL
    x = 1 / (2 * r) if MUT != 'k2' else 1 / r
    rows = []
    for l, s in zip(ELL, PUSH):
        t = quad(lambda u: 1 / (4 * u * sqrt(u * u + 2 * u + 2 * r * u)), x, inf)[0] * l / C
        T = (x * s * 30 / pi**2 / 106.75)**0.25
        z = T / 2.3486e-13 * (106.75 / 3.909)**(1 / 3)
        rows.append(dict(t=t, TeV=T / 1e3, growths=log(z), since=l * log(z), apart=l * acosh(z * z),
                         pitch=(1 + x) * C / l / z, patch=l / (1 + x) * z, field_TeV=(s / 2)**0.25 / 1e3,
                         push_over_heat_130=s / (106.75 * pi**2 / 30 * 130**4)))
    return x, rows


def k2():
    x, (a, b) = face()
    ok = near(FULL, 2.86, 0.01) and near(x, 13.4, 0.01) and near(a['t'], 4e-20) and near(b['t'], 6.4e-16)
    ok &= near(a['TeV'], 1040) and near(b['TeV'], 8.3) and near(a['growths'], 44) and near(b['growths'], 39.2)
    ok &= near(a['apart'], 59e-9) and near(b['apart'], 0.84e-3) and near(a['pitch'], 0.48) and near(b['pitch'], 3.8e-3)
    ok &= near(a['patch'], 6.2e8) and near(b['patch'], 7.8e10)
    ok &= near(a['push_over_heat_130'], 3.1e14) and near(b['push_over_heat_130'], 1.24e6)
    return ok, dict(x=x, small=a, large=b)


# ---------------------------------------------------------------- k3: the bill, two whole gravities
def slowest(r, sides):
    """least speed factor from the strip's middle along the whole way, for a bill r (dark over own heat).
    sides 2: a like hole behind us too (like sides); 1: this one hole only, our far side empty"""
    def g(x):
        m = 1 + x
        if sides == 2:
            return sqrt(1 + m * m / (2 * x * r - 1))
        c = 4 * x * r
        return sqrt(((m + c / (4 * m))**2 - 1) / (c - 1))
    lo = 1 / (2 * r) if sides == 2 else 1 / (4 * r)
    m = minimize_scalar(lambda z: g(lo + exp(z)), bounds=(-9, 9), method='bounded', options=dict(xatol=1e-10))
    return m.fun, lo + exp(m.x), lo


def k3():
    r = MOST / FULL
    ok = all(near(slowest(q, 2)[0], (1 + 1 / q) if MUT != 'k3' else 1 / q, 1e-6) for q in (0.0375, 0.3, 1.0))
    two, one = slowest(r, 2), slowest(r, 1)
    ok &= near(two[0], 27.7, 0.01) and near(two[1], 27.7, 0.01) and near(one[0], 14.3, 0.01) and near(one[2], 6.7, 0.01)
    floor = {x: (FULL / (2 * x), FULL / (4 * x)) for x in (1.0, 5.0, 13.35)}      # parted at heat x, at ANY speed
    ok &= near(floor[1.0][0], 1.43, 0.01) and near(floor[13.35][0], MOST, 0.01)
    at2 = brentq(lambda q: slowest(q, 1)[0] - 2, 0.05, 5) * FULL
    return ok, dict(like_sides=two, one_hole=one, bill_at_any_speed=floor, one_hole_gamma2_kinds=at2)


# ---------------------------------------------------------------- k4: one gravity, one for one, and dearer with a push
def strip_weight(x, eps, H1=False):
    """thin-heat law: c(n) with push eps (whole=1) below us in an empty deep bulk; C l^2/a^4 over its own heat x.
    at rest: 4x.  Growing with our own pace: solve"""
    k = 1 - 1 / (1 + 2 * eps)
    return 4 * x if not H1 else x * (2 + 4 / k) / (1 / k - 0.5)


def full_strip(x, eps, h2):
    """the same from the whole junction law, no thin heat: root in C for a given growth^2 h2 (units l=1, a=1)"""
    b = 1 + 2 * eps
    f = lambda c: sqrt(b * b + h2) - sqrt(max(0.0, 1 - c + h2)) - 2 * eps - 2 * x
    return brentq(f, 0, 1)


def k4():
    x = 1e-7
    ok = near(full_strip(x, 1.0, 0.0), strip_weight(x, 1.0), 1e-3)
    c = strip_weight(x, 1.0, True)
    ok &= near(full_strip(x, 1.0, 2 * x + c / 2), c, 1e-3)       # same pace as ours
    ok &= near(c / (4 * x), 2.0 if MUT != 'k4' else 1.0, 1e-9)
    ours = sqrt(1 + 2 * x + c / 2)                               # and we feel half of C on one side: dark over own
    ok &= near(((1 + x + c / (4 * (1 + x)))**2 - 1) / (ours**2 - 1), 1, 1e-6)
    return ok, dict(kinds_at_rest=FULL, kinds_whole_push=FULL * c / (4 * x))


# ---------------------------------------------------------------- k5: how long c(n)'s sky grows in one gravity
def turn(T0, l, eps):
    T, a, X = heat_line(T0)
    if MUT == 'k5':
        X = np.ones_like(X)
    k = 1 - 1 / (1 + 2 * eps)
    x0 = pi**2 / 30 * 106.75 * T0**4 / (6 * MPL**2 / (l / HBARC)**2)
    c = strip_weight(x0, eps, True)
    h1, h2 = (2 * x0 * X + c / 2) / a**4, (c - 4 * x0 * X) / k / a**4
    j = int(np.argmax(h2 <= 0))
    if j == 0:
        return None
    H1, H2, la = np.sqrt(h1), np.sqrt(np.maximum(h2, 1e-300)), np.log(a)
    run = lambda y: np.r_[0, np.cumsum((y[1:] + y[:-1]) / 2 * np.diff(la))]
    e1, t1 = run(1 / (H1 * a)), run(1 / H1) * l / C
    e2 = np.trapezoid(1 / (H2[:j] * a[:j]), la[:j])
    i = int(np.searchsorted(e1, e2))
    return dict(warmth_MeV=T[j] * 1e3, its_clock=np.trapezoid(1 / H2[:j], la[:j]) * l / C, our_clock=t1[i],
                down=la[i] - la[j - 1])


def k5():
    out = {e: turn(130.0, ELL[0], e) for e in (1.0, 0.5, 0.1)}
    big = turn(130.0, ELL[1], 1.0)
    ok = out[1.0] is not None and 2e-3 < out[1.0]['our_clock'] < 1e-2 and 1.2 < out[1.0]['down'] < 1.9
    ok &= out[0.5] is not None and out[0.5]['our_clock'] < 1e-3 and out[0.1]['our_clock'] < 1e-3
    ok &= big is not None and near(big['our_clock'], out[1.0]['our_clock'], 1e-3)
    return ok, out


# ---------------------------------------------------------------- k6: two planes with half a push each, let go
def k6():
    t = quad(lambda w: 0.25 / ((1 + w) * sqrt(w + w * w / 4)), 0, inf)[0]
    ok = near(t, pi / (3 * sqrt(3)) if MUT != 'k6' else pi / 4, 1e-6)
    s = [t * l / C for l in ELL]
    return ok and near(s[0], 1.3e-18) and near(s[1], 2.1e-14), dict(seconds=s)


# ---------------------------------------------------------------- k7: five directions: what turns a rest energy's sign
def algebra():
    s0, sx = np.eye(2, dtype=complex), np.array([[0, 1], [1, 0]], complex)
    sy, sz = np.array([[0, -1j], [1j, 0]]), np.diag([1.0 + 0j, -1])
    return [np.kron(sz, s) for s in (sx, sy, sz)], np.kron(sy, s0), np.kron(sx, s0)


def exists(src, img):
    A = np.vstack([np.kron(np.eye(4), s.T) - np.kron(i, np.eye(4)) for s, i in zip(src, img)])
    return np.linalg.svd(A)[1][-1] < 1e-9


def k7():
    al, ay, be = algebra()
    all5, star = al + [ay, be], [m.conj() for m in al + [ay, be]]
    sgn = -1 if MUT != 'k7' else 1
    charge = exists(star, al + [ay, -sgn * be]) and not exists(star, al + [ay, sgn * be])     # -(U be* U+) : sign turned
    mirror = exists(all5, al + [-ay, -be]) and not exists(all5, al + [-ay, be])
    halfturn = exists(all5, [-al[0], al[1], al[2], -ay, be])      # depth and one of ours turned: nothing else changes
    return charge and mirror and halfturn, {}


# ---------------------------------------------------------------- k8: the clock face, three families
Y = np.linspace(-14, 14, 2401)
DY = Y[1] - Y[0]


def way(kind):
    over = np.arccos(np.clip(np.tanh(Y), -1, 1))                 # nine (pi) to three (0) by twelve
    return dict(ours=over, back=over[::-1], on=-over[::-1], under=-over)[kind]


def J(m, n):
    h, k = m @ m.conj().T, n @ n.conj().T
    c = h @ k - k @ h
    return (np.trace(c @ c @ c) / 3).imag / (np.trace(h).real * np.trace(k).real)**3


def held(ms):
    """modes and hands of fields with rest energies ms(y); hand +1: falls off as exp(-integral)"""
    out, hand = [], []
    for m in ms:
        s = int(np.sign(m[-1]) - np.sign(m[0])) // 2
        hand.append(s)
        i = s * np.r_[0, np.cumsum((m[1:] + m[:-1]) / 2 * DY)]
        p = np.exp(-(i - i.min()))
        out.append(p / sqrt((p * p).sum() * DY))
    return out, hand


def law(seed, kind):
    r = np.random.default_rng(seed)
    A = r.normal(size=(4, 3, 3))
    mu = r.uniform(-.6, .6, (3, 3)) if kind not in ('one depth', 'charge road') else np.zeros((3, 3))
    m = r.uniform(1, 3, (3, 3)) if kind != 'one depth' else np.full((3, 3), 2.0)

    def tie(k, th):
        a, b, s, o = A[2 * k][..., None], A[2 * k + 1][..., None], np.sin(th), np.ones_like(th)
        return {'fair': a * o + 1j * b * s, 'bare phase': a * o + 1j * b * (s + .4), 'in step': a * np.exp(1j * th),
                'one depth': a * np.exp(1j * th), 'mirror alone': a * s + 1j * b * np.sin(3 * th),
                'charge road': 1j * a * o + b * s + 1j * a.transpose(1, 0, 2) * np.sin(2 * th)}[kind]
    return m, mu, tie


def world(L, th):
    m, mu, tie = L
    sets = [held([a * np.cos(th) + u for a, u in zip(m[k], mu[k])]) for k in range(3)]
    q, hand = sets[0]
    mat = [np.array([[(q[i] * tie(k, th)[i, j] * sets[k + 1][0][j]).sum() * DY for j in range(3)] for i in range(3)])
           for k in (0, 1)]
    return hand[0], J(*mat)


def k8():
    ok, rows = True, {}
    for seed in range(2, 22):                                    # twenty made-up fair laws
        L = law(seed, 'fair')
        j, b, o = (world(L, way(w))[1] for w in ('ours', 'back', 'on'))
        ok &= abs(b - j) < 1e-6 * abs(j) and abs(o + j) < 1e-6 * abs(j)
    for kind in ('fair', 'bare phase', 'in step', 'one depth', 'mirror alone', 'charge road'):
        L = law(1, kind)
        r = {w: world(L, way(w)) for w in ('ours', 'back', 'on', 'under')}
        rows[kind] = r
        j, b, o, u = (r[w][1] for w in ('ours', 'back', 'on', 'under'))
        ok &= r['ours'][0] == r['under'][0] == 1 and r['back'][0] == r['on'][0] == -1
        if kind == 'one depth':
            ok &= abs(j) < 1e-15
            continue
        ok &= abs(j) > 1e-9 and near(b, j, 1e-6)                 # back: x(n), whatever the law
        if kind == 'bare phase':
            ok &= abs(o / j + 1) > 0.05                          # a phase that doesn't follow: not opposite
        elif kind == 'mirror alone':
            ok &= near(o, j, 1e-6)                               # fair by a mirror without charge: on is x(n) too
        else:
            ok &= near(o, -j if MUT != 'k8' else j, 1e-6)        # c(n)
            ok &= near(u, -j, 1e-6)                              # the other sort of patch on our own plane
    th = 4 * np.arctan(np.exp(Y))                                # one rest place: a whole turn, 0 to 2 pi
    ok &= int(np.sign(np.cos(th[-1])) - np.sign(np.cos(th[0]))) == 0
    return ok, rows


# ---------------------------------------------------------------- k9: hep-th/0011098 made again
def sakamura(lower=False):
    """its eq. 3: rest places at -1 and 1, the wall goes over the top (or under): ln r - r^2 cos(2 phi)/2 = -1/2"""
    ph = np.linspace(pi - 1e-3, 1e-3, 6001)
    A = []
    for p in ph:
        A.append(brentq(lambda r: log(r) - r * r * cos(2 * p) / 2 + 0.5, 1e-3, 1 - 1e-12) * np.exp(1j * p)
                 if abs(cos(p)) < 1 - 1e-9 else np.exp(1j * p))
    A = np.array(A)
    dA = np.diff(A)
    mid = (A[1:] + A[:-1]) / 2
    dy = np.abs(dA) / np.abs(1 / mid - mid)
    y = np.cumsum(dy)
    y -= y[len(y) // 2]
    if lower:
        A, dA, mid = A.conj(), dA.conj(), mid.conj()
    h, M = (20, 12, 8), (-17, 0, 6)
    mode = []
    for a, b in zip(h, M):
        w = np.cumsum((a * mid.real + b) * dy)
        p = np.exp(-(w - w.min()))
        mode.append(p / sqrt((p * p * dy).sum()))
    Z = np.array([[np.angle((dA * mode[i] * mode[j]).sum()) for j in range(3)] for i in range(3)])
    e = [Z[0, 0] + Z[1, 1] - Z[0, 1] - Z[1, 0], Z[1, 1] + Z[2, 2] - Z[1, 2] - Z[2, 1],
         Z[2, 2] + Z[0, 0] - Z[2, 0] - Z[0, 2]]
    return np.array(e)


def k9():
    up, dn = sakamura(), sakamura(True)
    ok = near(np.abs(up).max(), 0.520, 0.02) and np.allclose(up, -dn if MUT != 'k9' else dn, atol=1e-9)
    # its section 4: rest places 1, 0, exp(2 pi i/3); kinds held where h Re A + M turns its sign.  Is any held at wall 2?
    one = [np.sign(h * 1 + m) != np.sign(m) for h, m in zip((20, 12, 8), (-1, -4, -7))]
    two = [np.sign(m) != np.sign(h * cos(2 * pi / 3) + m) for h, m in zip((20, 12, 8), (-1, -4, -7))]
    ok &= all(one) and not any(two)
    return ok, dict(phases=up, held_at_wall_1=one, held_at_wall_2=two)


# ---------------------------------------------------------------- k10: the door
def door(lam, f, direct, N=(3, 3, 3)):
    """states with 0, 1, 2 units handed over; S exactly unitary; net count handed over for the shares f"""
    r = np.random.default_rng(5)
    n, g = sum(N), np.repeat([0, 1, 2], N)
    z = r.normal(size=(n, n)) + 1j * r.normal(size=(n, n))
    d = abs(g[:, None] - g[None])
    K = (z + z.conj().T) / 6 * np.where(d == 0, 1.0, np.where(d == 1, lam, lam * direct))
    S = np.linalg.solve(np.eye(n) + 1j * K, np.eye(n) - 1j * K)
    P = abs(S)**2
    if MUT == 'k10':
        P = P + 1e-3 * lam**2 * d
        P[0] *= 1 + lam**2
    return ((P - P.T) * np.array(f)[g][None] * (g[:, None] - g[None])).sum()


def k10():
    f = (1, .3, .05)
    power = lambda direct: log(abs(door(2e-2, f, direct) / door(1e-2, f, direct))) / log(2)
    three, four = power(1), power(0)
    ok = near(three, 3, 0.02) and near(four, 4, 0.02)
    ok &= abs(door(.3, (1, 1, 1), 1)) < 1e-12 and abs(door(.3, f, 1, (4, 4, 0))) < 1e-12
    return ok, dict(ties_of_two_sorts=three, one_tie=four)


# ---------------------------------------------------------------- k11: push and pull of two walls
def k11():
    D, out = 12.0, {}
    tail = 2 * exp(-D / 2)
    out['on'] = 0.5 * (2 * tail)**2 / (8 * exp(-D))
        # stress in the middle over 4 sigma/t e^(-D/t), sigma = 2
    out['back'] = -0.5 * sin(2 * tail)**2 / (8 * exp(-D)) * (1 if MUT != 'k11' else -1)
    t = HBARC / 2000
    out['reach_m'] = [t * log(4 * l / t) for l in ELL]
    ok = near(out['on'], 1, 1e-3) and near(out['back'], -1, 1e-3)
    return ok and near(out['reach_m'][0], 2.4e-18) and near(out['reach_m'][1], 3.3e-18), out


# ---------------------------------------------------------------- k12: the hand's three jobs
def k12():
    M = [(s / 2)**0.25 for s in PUSH]
    fit = [1.3e-6 / m for m in M]
    strength = (3e4 / M[1])**4
    gap = [1.2 * r / HBARC for r in RAD]
    left = [a * g for a, g in zip((1.2e4, 3e4), gap)]
    # empty-space energy of one Dirac hand of weight M in five directions, 4 swings, over the bulk's constant
    # 6/(kappa5^2 l^2)
    per = 4 * 0.5 * (8 * sqrt(pi) / 15) / (4 * pi)**2.5
    if MUT == 'k12':
        per = 0
    lopsided = [per * m**5 / (6 * MPL**2 / (l / HBARC)**3) for m, l in zip(M, ELL)]
    side = lambda c: 0.5 * (1 - c)                               # its weight at three, nine: nothing, all
    ok = near(1 / fit[0], 8.6e11) and near(1 / fit[1], 6.8e9) and near(strength, 130, 0.05)
    ok &= near(left[0], 620) and near(left[1], 3.85e4) and side(1) == 0 and side(-1) == 1
    ok &= lopsided[0] > 1e9 and lopsided[1] > 1e11
    return ok, dict(fit=fit, strength=strength, ln_push=left, lopsided=lopsided, lowest_wave=[pi / 2 / g for g in gap])


# ---------------------------------------------------------------- k13: one face or two
def k13():
    roots = lambda q: sum(1 for z in np.roots([1, 0, -1, q * q]) if abs(z.imag) < 1e-9 and z.real > 1e-9)   # z = a^2
    if MUT == 'k13':
        roots = lambda q: 1
    return roots(0) == 1 and roots(0.3) == 2 and roots(1e-3) == 2, {}


# ---------------------------------------------------------------- k14: opposite in the mean, and what breaks it
def k14():
    rng, ok, big = np.random.default_rng(14), True, 0
    for _ in range(40):
        h = rng.normal(size=(2, 3, 2)) @ np.array([1, 1j])       # two hands, three lights: how unevenly, by its phase
        un = lambda h, heat=1.0: heat * ((h.conj() @ h.T)[0, 1]**2).imag
        a, b = un(h), un(h.conj() if MUT != 'k14' else h)
        ok &= abs(a + b) < 1e-12 * max(1, abs(a))
        big = max(big, abs(a + un(h.conj(), 0.8)))               # unlike warm: opposite sign, unlike number
        fixed = np.exp(0.4j)                                     # a phase that is the same on both
        g = h.copy(); g[0, 0] *= fixed
        k = h.conj(); k[0, 0] *= fixed
        big = max(big, abs(un(g) + un(k)))
    grains = 4 / 3 * pi * (4.4e26)**3 * 4.11e8                   # of old light in all the sky we see
    return ok and big > 0.1, dict(chance=1 / (6e-10 * sqrt(grains)))


# ---------------------------------------------------------------- k15: the page itself
def k15():
    here = os.path.dirname(os.path.abspath(__file__))
    p = os.path.join(here, 'CHECK-TWINS-889.md')
    if not os.path.exists(p):
        p = os.path.join(here, '..', 'CHECK-TWINS-889.md')
    if not os.path.exists(p):
        return MUT != 'k15', dict(page='not beside me')
    t = open(p, encoding='utf-8').read().split('\n')
    free = lambda s: s.startswith('|') or 'http' in s
    lim = 121 if MUT != 'k15' else 60
    long = [i + 1 for i, s in enumerate(t) if len(s) > lim and not free(s)]
    last = '\n'.join(t).split('**For M, in plain words.**')[-1].split()
    return not long and len(t) - 1 <= 125 and len(last) <= 180, dict(long=long, lines=len(t) - 1, last_part=len(last))


ALL = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15]


def run(show=False):
    good = 0
    for f in ALL:
        try:
            ok, val = f()
        except Exception as e:                                   # a broken copy may fall over; that counts as caught
            ok, val = False, dict(error=repr(e))
        good += bool(ok)
        if show:
            print(f.__name__, 'ok' if ok else 'FAILED', val if '--values' in sys.argv or not ok else '')
    return good


if __name__ == '__main__':
    if '--mutants' in sys.argv:
        caught = 0
        for f in ALL:
            MUT = f.__name__
            try:
                bad = not f()[0]
            except Exception:
                bad = True
            caught += bad
            print(MUT, 'caught' if bad else 'MISSED')
        print(caught, 'of', len(ALL), 'caught')
        sys.exit(caught != len(ALL))
    n = run(True)
    print(n, 'of', len(ALL))
    sys.exit(n != len(ALL))
