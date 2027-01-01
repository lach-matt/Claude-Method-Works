#!/usr/bin/env python3
"""Second reading of MANYTIMES-1027: own sums, nothing taken from the page's program.

  python3.11 -B check_manytimes.py --selftest   k01 to k18, each once
  python3.11 -B check_manytimes.py --mutants    every broken copy has to be caught
  python3.11 -B check_manytimes.py --lean       the proofs pass, the false copies are refused
  python3.11 -B check_manytimes.py --words      each old text of WORDS-1027.tsv stands once in its file

By hand, and used here:
(A) The no, in any number d of ways of space. A_1^m, A_2^m: the tables that stand before d/dx^m of grain 1, grain 2, with
    A^0 = 1; for each grain 1, A^1 .. A^d are independent (k03). Pulls V1, V2 that act on their own grain's spin at most.
    The beats can be swapped only if  sum_m A_1^m (d_1m V2) = sum_n (d_2n V1) A_2^n.  Left of it the tables of grain 1
    are independent, so d_1m V2 = sum_n z_mn A_2^n and d_2n V1 = sum_m z_mn A_1^m with plain numbers z_mn. Second slopes
    agree, so z_m. has no curl in x1, and z_.n none in x2: z_mn = d_1m d_2n F, for all pairs that are apart if a loop in
    the room of such pairs can always be drawn together, that is for d >= 3 (the room is a ball's skin of d - 1 ways times
    a room without holes). Then V2 - sum_n A_2^n d_2n F no longer hangs on x1, nor V1 - sum_m A_1^m d_1m F on x2, and F is
    only a turn of the wave. So each grain feels an outside field at most. With pulls that are plain numbers only z_00 is
    left. Where the two touch nothing can be added either, for d >= 2 (k05). d = 7: done.
(B) Pulls that mix both spins: the odd one of print (1603.02538, (14)) needs just one table that turns the sign of all the
    others, so it fits in seven ways as in three (k16). That none there is alike for all movers isn't redone.
(C) Moments that are mutually apart lie on one slice: take L, the steepest of the finitely many slopes, L < 1, and the
    surface t(x) = min_i (t_i + L |x - x_i|): it runs through all of them and is nowhere steeper than L (k11).
(D) A reading of the other grain's mean, or of what it has been found to be, light's time ago: what is done to grain 1
    leaves grain 2's own mean and the chances of its looks as they are; so each beat hangs on its own grain's past and on
    marks already made, and beats of unlike grains can be swapped (k08, k09). Nothing of this makes them share.
"""
import itertools
import os
import random
import sys
import time

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np  # noqa: E402

MUT = set()
HERE = os.path.dirname(os.path.abspath(__file__))


def mut(n):
    return n in MUT


X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1.0, -1]).astype(complex)
I2 = np.eye(2, dtype=complex)


# ------------------------------------------------------------------ free grains in one way of space, by Fourier's sum
N, LEN = 256, 40.0
xs = (np.arange(N) - N // 2) * LEN / N
dx = LEN / N
ks = 2 * np.pi * np.fft.fftfreq(N, dx)


def packet(x0, k0, w, s):
    f = np.exp(-(xs - x0) ** 2 / (2 * w * w) + 1j * k0 * xs)[:, None] * np.array(s, complex)[None, :]
    return f / np.sqrt((abs(f) ** 2).sum() * dx)


def move(F, m, t):
    E = np.sqrt(ks ** 2 + m * m)
    HF = np.einsum("kab,kb->ka", ks[:, None, None] * X + m * Z, F)
    return np.cos(E * t)[:, None] * F - 1j * (np.sin(E * t) / E)[:, None] * HF


def on_cut(f, m, tx):
    F = np.fft.fft(f, axis=0)
    ph = np.exp(1j * np.outer(xs - xs[0], ks)) / N
    return np.array([ph[i] @ move(F, m, tx[i]) for i in range(N)])


A_ = [packet(-3, 1.2, 1.1, (1, .3j)), packet(-2, -.7, .9, (.2, 1))]
B_ = [packet(3, -1, 1.0, (1, 1)), packet(2.5, .4, 1.3, (1, -.5j))]
C_ = [.8, .6j]
M1, M2 = 1.0, 0.4


def whole_on(tx, slope):
    a = [on_cut(f, M1, tx) for f in A_]
    b = [on_cut(f, M2, tx) for f in B_]
    psi = sum(c * np.einsum("ia,jb->iajb", p, q) for c, p, q in zip(C_, a, b))
    W = np.eye(2)[None] - slope[:, None, None] * X
    return float((np.einsum("iajb,iac,jbd,icjd->", psi.conj(), W, W, psi) * dx * dx).real)


def k01():
    """Two free grains that share, moved on in either order."""
    F = sum(c * np.einsum("ia,jb->iajb", np.fft.fft(p, axis=0), np.fft.fft(q, axis=0)) for c, p, q in zip(C_, A_, B_))
    U1 = np.array([move(np.tile(np.eye(2)[s], (N, 1)).astype(complex), M1, 1.7) for s in (0, 1)]).transpose(1, 2, 0)
    U2 = np.array([move(np.tile(np.eye(2)[s], (N, 1)).astype(complex), M2, .6) for s in (0, 1)]).transpose(1, 2, 0)
    pull = np.exp(1j * .5 * np.cos(ks))[None, None, :, None] if mut("pull_in_between") else 1
    r1 = np.einsum("jbd,iajd->iajb", U2, pull * np.einsum("iac,icjb->iajb", U1, F))
    r2 = np.einsum("iac,icjb->iajb", U1, np.einsum("jbd,iajd->iajb", U2, F))
    gap = float(abs(r1 - r2).max() / abs(r1).max())
    return gap < 1e-12, f"gap {gap:.0e}"


def k02():
    """Chances on a slanted and on a bent slice add up to those at one moment; without the tilt's part they don't."""
    flat = whole_on(0 * xs, 0 * xs)
    v = 0.6
    s1 = whole_on(v * xs, 0 * xs + (0 if mut("tilt_forgotten") else v)) / flat
    s2 = whole_on(1.3 * np.sin(.6 * xs), .78 * np.cos(.6 * xs)) / flat
    return abs(s1 - 1) < 1e-8 and abs(s2 - 1) < 1e-8, f"slanted {s1:.10f}, bent {s2:.10f}"


# ------------------------------------------------------------------ the no in any number of ways
def tables(n):
    m = (n + 1) // 2
    out = []
    for k in range(m):
        for P in (X, Y):
            T = np.eye(1)
            for j in range(m):
                T = np.kron(T, Z if j < k else (P if j == k else I2))
            out.append(T)
    T = np.eye(1)
    for _ in range(m):
        T = np.kron(T, Z)
    out.append(T)
    return out


def k03():
    """1, A^1 .. A^d are independent, d = 1 .. 9 (by traces); what swaps with all A has two parts where d is odd."""
    say = []
    for d in range(1, 10):
        g = tables(d + 1)[:d]
        if mut("one_table_twice") and d == 7:
            g[6] = g[0]
        n = g[0].shape[0]
        T = [np.eye(n)] + g
        G = np.array([[np.trace(a.conj().T @ b) / n for b in T] for a in T])
        if np.linalg.matrix_rank(G) != d + 1:
            return False, f"d = {d}: not independent"
        if d in (3, 7):
            part = 0
            for r in range(d + 1):
                for S in itertools.combinations(range(d), r):
                    P = np.eye(n)
                    for i in S:
                        P = P @ g[i]
                    part += abs(np.trace(P)) ** 2
            say.append(f"d = {d}: size {n}, swaps with all: {part / 2 ** d:.0f}")
            if round(part / 2 ** d) != 2:
                return False, "commutant"
    return True, "; ".join(say)


def k04():
    """sum_m A_1^m Y_m = sum_n Z_n A_2^n has just (d + 1)^2 answers, all made of numbers z_mn (d = 1, 2, 3)."""
    got = []
    for d in (1, 2, 3):
        g = tables(d + 1)[:d]
        if d == 2:
            g = [X, Y]
        n = g[0].shape[0]
        T = [np.eye(n)] + g
        cols = []
        for m in range(d + 1):
            for e in range(n * n):
                E = np.zeros(n * n)
                E[e] = 1
                cols.append(np.kron(T[m], E.reshape(n, n)).ravel())
        for m in range(d + 1):
            for e in range(n * n):
                E = np.zeros(n * n)
                E[e] = 1
                cols.append(-np.kron(E.reshape(n, n), T[m]).ravel())
        M = np.array(cols)
        if mut("other_spin_too"):
            M = M[: M.shape[0] // 2 * 2 - 1]
        null = M.shape[0] - np.linalg.matrix_rank(M)
        got.append((d, null, (d + 1) ** 2))
    return all(a == b for _, a, b in got), "; ".join(f"d = {d}: {a} of {b}" for d, a, b in got)


def k05():
    """Touching: a start that sits on the spot where two meet has a finite length only in one way of space."""
    def size(d, K):
        k = np.linspace(0, K, 200001)
        y = k ** (d - 1) / (k * k + 1)
        return float(np.sum(.5 * (y[1:] + y[:-1]) * np.diff(k)))
    grow = {d: size(d, 2000.0) / size(d, 200.0) for d in (1, 2, 3, 7)}
    if mut("touch_everywhere"):
        grow[3] = 1.0
    return grow[1] < 1.01 and all(grow[d] > 1.3 for d in (2, 3, 7)), \
        ", ".join(f"d = {d}: times {g:.3g}" for d, g in grow.items())


def k06():
    """In Newton's world, with one now for all, two free slow grains have a wave with two times as well."""
    F = np.exp(-ks[:, None] ** 2 - .7 * ks[None, :] ** 2 + .9 * ks[:, None] * ks[None, :]).astype(complex)
    F /= np.linalg.norm(F)
    a = np.exp(-1j * ks ** 2 / 2 * 1.3)[:, None]
    b = np.exp(-1j * ks ** 2 / 3 * 2.1)[None, :]
    fit = abs(b * (a * F) - a * (b * F)).max()
    v, t, x = .3, np.array([1.0, 2.0]), np.array([0.0, 50.0])
    newton = np.diff(t)[0] > 0                                  # the order there is the same for every mover
    gam = 1 / np.sqrt(1 - v * v)
    einstein = np.diff(gam * (t - v * x))[0]                    # here it turns round (c = 1)
    if mut("no_now_in_newtons"):
        newton = False
    return fit < 1e-15 and newton and einstein < 0, \
        f"fits within {fit:.0e}; second comes {einstein:.1f} 'later' for a mover here, later for all there"


def k07():
    """The mark t_j isn't what a clock on the grain counts: one mark, many counts."""
    F = np.fft.fft(A_[0], axis=0)
    w = (abs(F) ** 2).sum(1)
    w /= w.sum()
    own = M1 / np.sqrt(ks ** 2 + M1 ** 2)                        # own seconds for each second of the mark
    if mut("mark_is_clock"):
        own = np.ones(N)
    mean = float(w @ own)
    spread = float(np.sqrt(w @ (own - mean) ** 2))
    return mean < .95 and spread > .05, f"at mark 1 the grain's own count is {mean:.2f}, give or take {spread:.2f}"


# ------------------------------------------------------------------ gravity's two ways out of 910
def rot(h, a):
    w, v = np.linalg.eigh(h)
    return v @ np.diag(np.exp(-1j * a * w)) @ v.conj().T


def negativity(rho):
    r = rho.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
    e = np.linalg.eigvalsh(r)
    return float(-e[e < 0].sum())


def deals(n, lag, rng, many):
    """Orders in which neither grain runs on past the marks it must have felt."""
    out = []
    while len(out) < many:
        i = j = 0
        d = []
        while i < n or j < n:
            can = ([0] if i < n and i - lag < j else []) + ([1] if j < n and j - lag < i else [])
            w = rng.choice(can)
            d.append(w)
            i += w == 0
            j += w == 1
        out.append(d)
    return out


def look(s, sharp=.6):
    return np.diag([np.sqrt((1 + s * sharp) / 2), np.sqrt((1 - s * sharp) / 2)]).astype(complex)


def told(psi, deal, marks, lag):
    """Each grain is looked at weakly, the mark (it trembles) goes to the other at light's pace and turns it."""
    i = j = 0
    for who in deal:
        if who == 0:
            m = marks[1][i - lag] if i >= lag else 0
            if mut("told_at_once"):
                m = marks[1][j - 1] if j else 0
            psi = np.kron(look(marks[0][i]) @ rot(X + .8 * m * Z, .5), I2) @ psi
            i += 1
        else:
            m = marks[0][j - lag] if j >= lag else 0
            psi = np.kron(I2, look(marks[1][j]) @ rot(.7 * X + .8 * m * Z, .5)) @ psi
            j += 1
    return psi


def k08():
    """A gravity that trembles by itself and answers to where the other is: it fits, pulls, and makes nothing share."""
    n, lag = 3, 1
    rng = random.Random(8)
    D = deals(n, lag, rng, 8)
    a0, b0 = np.array([.8, .6]), np.array([.6, .8j])

    def run(b):
        rho, worst, tot = np.zeros((4, 4), complex), 0.0, 0.0
        for m in itertools.product((1, -1), repeat=2 * n):
            marks = (m[:n], m[n:])
            ends = [told(np.kron(a0, b).astype(complex), d, marks, lag) for d in D]
            worst = max([worst] + [abs(e - ends[0]).max() for e in ends])
            rho += np.outer(ends[0], ends[0].conj())
            tot += np.linalg.norm(ends[0]) ** 2
        return rho, worst, tot
    rho, worst, tot = run(b0)
    rho2, _, _ = run(np.array([1, 0]))
    one = [r.reshape(2, 2, 2, 2).trace(axis1=1, axis2=3) for r in (rho, rho2)]
    felt = float(abs(np.linalg.eigvalsh(one[0] - one[1])).max())
    neg = negativity(rho)
    if mut("shares_after_all"):
        v = np.array([1, 0, 0, 1]) / np.sqrt(2)
        neg = negativity(.5 * rho + .5 * np.outer(v, v))
    return worst < 1e-12 and abs(tot - 1) < 1e-12 and neg < 1e-12 and felt > .01, \
        f"{len(D)} orders within {worst:.0e} for each of 64 rows of marks; chances {tot:.12f}; shared {neg:.0e}; " \
        f"another start of grain 2 moves grain 1's chances by {felt:.3f}"


def k09():
    """A pull by the other's mean, light's time ago: fits for two, pulls, and leaves what they share as it was."""
    n, lag = 8, 2
    rng = random.Random(9)
    D = deals(n, lag, rng, 12)

    def go(psi, deal):
        m = ([], [])
        ij = [0, 0]
        for who in deal:
            i = ij[who]
            old = m[1 - who][i - lag] if i >= lag else 0.0
            if mut("mean_right_now"):
                old = m[1 - who][-1] if m[1 - who] else 0.0
            u = rot((X if who == 0 else .6 * X) + .9 * old * Z, .3)
            psi = (np.kron(u, I2) if who == 0 else np.kron(I2, u)) @ psi
            O = np.kron(Z, I2) if who == 0 else np.kron(I2, Z)
            m[who].append(float((psi.conj() @ O @ psi).real))
            ij[who] += 1
        return psi
    s = np.array([.8, .1, .3j, .5], complex)
    s /= np.linalg.norm(s)
    ends = [go(s.copy(), d) for d in D]
    worst = max(abs(e - ends[0]).max() for e in ends)
    n0, n1 = negativity(np.outer(s, s.conj())), negativity(np.outer(ends[0], ends[0].conj()))
    return worst < 1e-12 and abs(n0 - n1) < 1e-12, f"12 orders within {worst:.0e}; shared {n0:.3f}, {n1:.3f}"


# ------------------------------------------------------------------ clocks from inside
def k10():
    """One condition for each grain and its hand: one whole for each start. The hands here go round, as in the page's own."""
    T = 7
    e1, e2 = np.array([0, 2]), np.array([1, 3])
    th = .4
    R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])

    def u2(t):
        return R @ np.diag(np.exp(-2j * np.pi * e2 * t / T)) @ R.T

    def u1(t):
        return np.diag(np.exp(-2j * np.pi * e1 * t / T))
    S = np.roll(np.eye(T), 1, axis=0)
    P = np.kron(np.kron(S, np.eye(T)), np.kron(u1(1), I2))
    Q = np.kron(np.kron(np.eye(T), S), np.kron(I2, u2(1)))
    if mut("one_condition"):
        P = Q = P @ Q
    K = sum((O - np.eye(len(O))).conj().T @ (O - np.eye(len(O))) for O in (P, Q))
    w, v = np.linalg.eigh(K)
    kept = v[:, w < 1e-9]
    if kept.shape[1] != 4:
        return False, f"{kept.shape[1]} wholes"
    W = kept[:, 1].reshape(T, T, 4)
    s = W[0, 0]
    worst = max(abs(W[a, b] - np.kron(u1(a), u2(b)) @ s).max() for a in range(T) for b in range(T))
    again = abs(np.kron(u1(T), u2(T)) - np.eye(4)).max()
    return worst < 1e-10 and again < 1e-12, f"4 wholes; read at (a, b) it is the wave, {worst:.0e}; after 7 beats it is home"


def k11():
    """Moments of 40 grains, mutually apart, in three ways of space: one slice runs through all of them."""
    rng = np.random.default_rng(11)
    p = rng.uniform(-1, 1, (40, 3))
    t = .55 * np.sin(1.5 * p[:, 0]) + .2 * p[:, 1] * p[:, 2]
    D = np.linalg.norm(p[:, None] - p[None], axis=-1) + np.eye(40)
    q = abs(t[:, None] - t[None]) / D
    L = q.max()
    if mut("too_steep"):
        t[3] += 3
        L = .99
    def f(x):
        return (t + L * np.linalg.norm(x - p, axis=-1)).min()
    miss = max(abs(f(p[i]) - t[i]) for i in range(40))
    y = rng.uniform(-3, 3, (400, 3))
    h = np.array([f(a) for a in y])
    steep = (abs(h[:, None] - h[None]) / (np.linalg.norm(y[:, None] - y[None], axis=-1) + np.eye(400))).max()
    return L < 1 and miss < 1e-12 and steep <= L + 1e-9, f"steepest slope {L:.2f}; misses by {miss:.0e}; slice's own {steep:.2f}"


def k12():
    """Amounts: 320 zs, 5.7 ns, 1.53 ps, 1.7e-34 s, and how near one moment 4.6e5 c asks the two looks to be."""
    c, hb, G = 299792458.0, 1.054571817e-34, 6.6743e-11
    near, far = .958e-10 / c / 1e-21, 1.7 / c
    win = 2500 * 55 / c ** 2
    blur = (np.pi * hb * G / (c ** 4 * 1e-10)) ** .5
    same = 55 / (4.6e5 * c) * c * 1e3                            # mm of way
    if mut("no_square"):
        win = 2500 * 55 / c
    return abs(near - 319.6) < .5 and abs(far - 5.67e-9) < 1e-11 and abs(win - 1.53e-12) < 1e-14 \
        and abs(blur - 1.66e-34) < 2e-36 and abs(same - .12) < .005, \
        f"{near:.0f} zs, {far:.2e} s, {win:.2e} s, {blur:.2e} s, {same:.2f} mm (one step of their scan)"


def k13():
    """Coulomb's pull, half to each: the two beats miss by i x.(a1 + a2)/(2 r^3), by slopes taken in steps."""
    p, q = np.array([.3, -1.1, .7]), np.array([-.4, .6, 1.9])
    h = 1e-4

    def V(a, b):
        return .5 / np.linalg.norm(a - b)
    r = np.linalg.norm(p - q)
    worst = 0
    for k in range(3):
        e = np.eye(3)[k] * h
        c1 = -1j * (V(p + e, q) - V(p - e, q)) / (2 * h)
        c2 = 1j * (V(p, q + e) - V(p, q - e)) / (2 * h)
        if mut("minus_sign"):
            c2 = -c2
        want = 1j * (p[k] - q[k]) / (2 * r ** 3)
        worst = max(worst, abs(c1 - want), abs(c2 - want))
    return worst < 1e-7, f"within {worst:.0e}"


def k14():
    """Turn a loop of pairs that are apart: in two ways of space it can't be drawn together, from three up it can."""
    a = np.linspace(0, 2 * np.pi, 721)

    def winds(z):
        return int(round(np.ptp(np.unwrap(np.angle(z))) / (2 * np.pi)))
    two = winds(np.cos(a) + 1j * np.sin(a))
    least = 9.0                                                  # in three ways: tilt the loop over the top, tau = 0.2
    for s in np.linspace(0, 1, 101):
        up = s * np.pi / 2
        loop = np.stack([np.cos(up) * np.cos(a), np.cos(up) * np.sin(a), np.sin(up) + 0 * a])
        if mut("no_third_way"):
            loop[2] = 0
        least = min(least, np.linalg.norm(loop, axis=0).min())
    return two == 1 and least > .2, f"winds {two} time in two ways; in three it shrinks to a spot, never nearer than {least:.2f}"


def k15():
    """Fields, print's no by a second road: pairs made when a flat slice of free weightless waves is bent a little.
    For a bend of wave number q the amount for k and q - k goes as (w w' + k.k')/(2 sqrt(w w')); its squares are added."""
    def total(n, K):
        q = np.zeros(max(n, 2))
        q[0] = 1.0
        k = np.geomspace(3, K, 400)
        if n == 1:
            s = 0.0
            for sg in (1, -1):
                kk = sg * k
                ww = abs(kk) * abs(1 - kk)
                am = (ww + kk * (1 - kk)) / (2 * np.sqrt(ww))
                s += np.sum(.5 * (am[1:] ** 2 + am[:-1] ** 2) * np.diff(k))
            return s
        th = np.linspace(0, np.pi, 181)
        s = np.zeros(len(k))
        for j, kk in enumerate(k):
            c = np.cos(th)
            w2 = np.sqrt(kk * kk - 2 * kk * c + 1)
            dot = kk * c - kk * kk
            am = (kk * w2 + dot) / (2 * np.sqrt(kk * w2))
            if mut("bend_makes_none"):
                am = am * 0
            g = am ** 2 * np.sin(th) ** (n - 2) * kk ** (n - 1)
            s[j] = np.sum(.5 * (g[1:] + g[:-1]) * np.diff(th))
        return np.sum(.5 * (s[1:] + s[:-1]) * np.diff(k))
    out = {n: (total(n, 300.0), total(n, 3000.0)) for n in (1, 2, 3, 7)}
    ok = max(out[1]) < 1e-20 and all(out[n][1] > 1.3 * out[n][0] > 0 for n in (2, 3, 7))
    if not ok:
        return False, "no pairs"
    return ok, "one way: none; " + ", ".join(f"{n}: times {out[n][1] / out[n][0]:.3g} for ten times finer" for n in (2, 3, 7))


def k16():
    """Print's odd pulls, mixing both spins, fit in seven ways of space as in three (1603.02538, (14))."""
    rng = np.random.default_rng(16)
    say = []
    for d in (3, 7):
        T = tables(d + 1)
        al, be = T[:d], T[d]
        n = be.shape[0]
        g5 = np.eye(n)
        for a in al:
            g5 = g5 @ a
        g5 = g5 * (1j if np.linalg.norm(g5 @ g5 + np.eye(n)) < 1e-9 else 1)
        gam = [be] + [be @ a for a in al]                        # gamma^0, gamma^a
        A = [np.eye(n)] + al
        C, c, x = rng.normal(size=d + 1), rng.normal(size=d + 1), rng.normal(size=d + 1)
        ph = 2 * (c @ x)
        E = np.cos(ph) * np.eye(n) + 1j * np.sin(ph) * g5
        gC = sum(a * b for a, b in zip(C, gam))
        al2 = sum(a * b for a, b in zip(c, A))
        wrong = mut("wrong_phase")
        # [D1, D2] with D1 = i A1 d1 - gC E, D2 = i A2 d2 - m b2 - g5 al2: what is left is one sum of two tables
        # (the second table, al2, stands beside both parts alike, so the first decides)
        part1 = 1j * gC @ ((1j if wrong else 2j) * g5 @ E)
        part2 = gC @ E @ g5 - g5 @ gC @ E
        own = max(abs(a @ g5 - g5 @ a).max() for a in al)
        miss = abs(part1 + part2).max()
        if min(abs(part1).max(), abs(al2).max()) < .01:
            return False, "nothing there"
        if miss > 1e-12 or own > 1e-12:
            return False, f"d = {d}: misses by {miss:.1f}"
        say.append(f"d = {d}: {miss:.0e}")
    return True, "the two beats swap, " + ", ".join(say)


def k17():
    """On a slice through two far moments both orders turn up: what the experiment's two moving mirrors reckon."""
    c = 299792458.0
    v, d, dt = 2500.0, 55.0, 1e-12                               # second look 1 ps later in the laboratory

    def later(u):
        return (dt - u * d / c ** 2) / np.sqrt(1 - (u / c) ** 2)
    a, b = later(-v), later(v)                                   # by the left and by the right moving mirror
    if mut("mirrors_at_rest"):
        a, b = later(0), later(0)
    return a * b < 0, f"{a:.2e} s and {b:.2e} s: one has it later, the other sooner"


def k18():
    """Chances: on a ring of time the wave with two times asks each grain to come home by itself, the usual one only both."""
    e1, e2 = np.array([0, 1]), np.array([.5, 1.5])               # in rounds
    both = [(a, b) for a in e1 for b in e2 if abs((a + b) % 1) < 1e-12]
    half = e1 + .5
    sums = [(a, b) for a in half for b in e2 if abs((a + b) % 1) < 1e-12]
    each = [(a, b) for a in half for b in e2 if abs(a % 1) < 1e-12 and abs(b % 1) < 1e-12]
    if mut("each_or_both"):
        each = sums
    return len(both) == 0 and len(sums) == 4 and len(each) == 0, f"both together {len(sums)} of 4, each by itself {len(each)}"


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16, k17, k18]
MUTANTS = [("pull_in_between", k01), ("tilt_forgotten", k02), ("one_table_twice", k03), ("other_spin_too", k04),
           ("touch_everywhere", k05), ("no_now_in_newtons", k06), ("mark_is_clock", k07), ("told_at_once", k08),
           ("shares_after_all", k08), ("mean_right_now", k09), ("one_condition", k10), ("too_steep", k11), ("no_square", k12),
           ("minus_sign", k13), ("no_third_way", k14), ("bend_makes_none", k15), ("wrong_phase", k16),
           ("mirrors_at_rest", k17), ("each_or_both", k18)]

LEAN = "/root/sci/bin/lean/lean"
FALSE = [
    ("∀ p ∈ l, c ≤ p.1 + ((x - p.2).natAbs : Int)) → c ≤ cut a l x", "∀ p ∈ l, c ≤ p.1 + ((x - p.2).natAbs : Int)) → c < cut a l x"),
    ("(cut a l x - cut a l y).natAbs ≤ (x - y).natAbs", "(cut a l x - cut a l y).natAbs < (x - y).natAbs"),
    ("now (g e) = now e + 1 ∧", "now (g e) = now e + 2 ∧"),
    ("(f q.1, q.2).2 = q.2", "(f q.1, q.2).1 = q.1"),
]


def lean():
    import subprocess
    import tempfile
    src = open(os.path.join(HERE, "CheckManytimes1027.lean"), encoding="utf8").read()

    def passes(text):
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, "a.lean")
            open(f, "w", encoding="utf8").write(text)
            r = subprocess.run([LEAN, f], capture_output=True, text=True, timeout=50)
        return r.returncode == 0, r.stdout + r.stderr
    ok, out = passes(src)
    print("proofs:", "pass" if ok else "FAIL", "|", out.strip().replace("\n", "; ")[:700])
    ok &= "sorry" not in src
    for old, new in FALSE:
        assert src.count(old) == 1, old
        good, _ = passes(src.replace(old, new))
        print("false copy", "PASSED (bad)" if good else "refused", ":", new[:80])
        ok &= not good
    return ok


def words():
    print("the changes of words have been carried (WORDS-1027.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    """Columns n, file, old, new, kind, why. Files: the page itself (mended copy's source) or the record, read only."""
    import csv
    top = os.path.dirname(HERE)
    where = {"MANYTIMES-1027.md": os.path.join(os.path.dirname(os.path.dirname(top)), "T"),
             "MANYTIMES-1027.tsv": os.path.join(os.path.dirname(os.path.dirname(top)), "T"),
             "manytimes_1027.py": os.path.join(os.path.dirname(os.path.dirname(top)), "T", "lemmas"),
             "Manytimes1027.lean": os.path.join(os.path.dirname(os.path.dirname(top)), "T", "lemmas")}
    record = "/home/user/Claude-Method-Works/research/warp-drive/docket68"
    bad = n = 0
    with open(os.path.join(top, "WORDS-1027.tsv"), encoding="utf8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            path = os.path.join(where.get(r["file"], record), r["file"])
            t = open(path, encoding="utf8").read()
            k = t.count(r["old"].replace("\\n", "\n"))
            n += 1
            if k != 1:
                bad += 1
                print("n", r["n"], r["file"], "stands", k, "times:", r["old"][:70])
    print(f"{n - bad} of {n} old texts stand just once")
    return bad == 0


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    t0, bad = time.time(), 0
    if arg == "--selftest":
        for f in CHECKS:
            ok, say = f()
            bad += not ok
            print("ok  " if ok else "FAIL", f.__name__, say)
        print(f"{len(CHECKS) - bad} of {len(CHECKS)} hold; {time.time() - t0:.1f} s")
    elif arg == "--mutants":
        for name, f in MUTANTS:
            MUT.clear()
            MUT.add(name)
            try:
                ok, say = f()
            except Exception as e:
                ok, say = False, "breaks down: " + type(e).__name__
            bad += bool(ok)
            print("MISSED" if ok else "caught", name, "in", f.__name__, "|", say[:110])
        MUT.clear()
        print(f"{len(MUTANTS) - bad} of {len(MUTANTS)} broken copies caught; {time.time() - t0:.1f} s")
    elif arg == "--lean":
        bad = not lean()
    elif arg == "--words":
        bad = not words()
    else:
        print(__doc__)
        bad = 1
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
