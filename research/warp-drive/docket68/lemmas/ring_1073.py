#!/usr/bin/env python3
"""RING-1073: does the README's order come unharmed through the ring round our hole where W's gather?

Own sums, r01 to r27. Units: GeV, 1/GeV, metre, tesla; hbar = c = 1 where nothing is said.
Pairs of numbers: ell = 0.667 nm (an example); 10.607 um. One thread; each run under a minute.
  python3.11 -B ring_1073.py             prints the numbers
  python3.11 -B ring_1073.py --selftest  numbered checks
  python3.11 -B ring_1073.py --mutants   broken copies, each has to fail
"""
import os
for _v in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ.setdefault(_v, '1')
import sys
from math import pi, sqrt, log, log2, exp, tanh
import numpy as np
from scipy.linalg import solve_banded

BUG = None


def bad(k):
    return BUG == k


# --- given numbers ------------------------------------------------------------------------------
HC = 1.973269804e-16             # hbar c, GeV m
LP2 = 2.612280e-70               # Planck length squared, m^2
MW, MZ, MH = 80.3692, 91.188, 125.20
MMU, ME = 0.1056583755, 0.51099895e-3
S2 = 1 - (MW / MZ) ** 2          # the weak force's mixing, from the two weights
C2 = 1 - S2
T2 = S2 / C2
AZ = 1 / 128.                    # light's strength where W's gather (recalled, rounded)
AY = AZ / C2                     # hypercharge's, inside
ELL = (0.667e-9, 10.607e-6)
NBITS = 1.4e28
FEW = ((43000, 62000), (8600, 12400))        # NOTLIGHT-1070, 1067
MOST = (3.5e9, 1.3e8)
LANES_OFF = (8, 5)               # kinds on which the hole glows, record
SHIFT = 0.68                     # the change begins at this share of the plain sum's field (READ 2206.14008)
EB_T = 1.602176634e-19 * 1.054571817e-34 * 299792458 ** 2 / (1.602176634e-10) ** 2   # charge times 1 T, GeV^2


def radius(ell):
    return (4 * NBITS * log(2) * LP2 * ell / (2 * pi ** 2)) ** (1 / 3)


R = tuple(radius(x) for x in ELL)                     # m
RG = tuple(x / HC for x in R)                         # 1/GeV
TH = tuple(1 / (2 * pi * x) for x in RG)              # heat, GeV


def two(v, f='%.3g'):
    return '; '.join(f % x for x in v)


def near(a, b, t=.03):
    return abs(a - b) <= t * abs(b)


# --- 1. where the ring lies ------------------------------------------------------------------------
def rim(n, i, level):
    "how far out (in the hole's radii) charge times field is over level * mW^2"
    eb = n / (2 * RG[i] ** 2)
    if bad('flux'):
        eb = n / RG[i] ** 2
    return sqrt(eb / (level * MW ** 2))


LEV = {'plain': 1., 'numbers': SHIFT, 'higgs': (MH / MW) ** 2}


def lines_for_edge(i, level):
    return 2 * RG[i] ** 2 * level * MW ** 2


# --- 2. which hand, which kinds ---------------------------------------------------------------------
def hand(charge, out):
    """charge in its lowest step on lines that run out of the hole (out=+1) or into it (-1); it runs in.
    The lowest step has charge * field * spin greatest. Returns +1 right-handed, -1 left-handed."""
    lev = {s: abs(charge) - charge * out * s for s in (1, -1)}        # twice the energy squared over field
    spin = min(lev, key=lev.get)
    if bad('spin'):
        spin = -spin
    return spin * (-1)                                                # it moves along -r


def feels(charge, out, own=True):
    "does the W turn it into another kind? A particle does if left-handed, its opposite if right-handed"
    return hand(charge, out) == (-1 if own else 1)


KINDS = {  # name: charge, colours, family, up?
    'e': (-1, 1, 1, 0), 'mu': (-1, 1, 2, 0), 'tau': (-1, 1, 3, 0),
    'd': (-1 / 3, 3, 1, 0), 's': (-1 / 3, 3, 2, 0), 'b': (-1 / 3, 3, 3, 0),
    'u': (2 / 3, 3, 1, 1), 'c': (2 / 3, 3, 2, 1)}
OUTSIDE = (('e', 'mu', 'tau', 'd', 's', 'b', 'u', 'c'), ('e', 'mu', 'd', 's', 'u'))


def count(i, out):
    """lanes a line that run in from outside, and what becomes of them at the bubble, by the net count of each
    weak pair (an index: no pattern of W's can change it). Returns rows kind: in, on as own kind, on as another, back"""
    rows = {}
    for k in OUTSIDE[i]:
        q, col, fam, up = KINDS[k]
        n = abs(q) * col
        weak = feels(q, out)
        if not weak:
            rows[k] = (n, n, 0., 0.)
        elif col == 1:                                   # charged lepton: partner has no charge, all go on
            rows[k] = (n, n, 0., 0.)
        elif up:                                         # net of the pair: (2/3 - 1/3) * 3 = 1 goes on
            rows[k] = (n, 1., 0., n - 1.)
        else:                                            # down kind against its partner's stream: none goes on as itself
            light = {1: 'u', 2: 'c', 3: 't'}[fam] in OUTSIDE[i]
            rows[k] = (n, 0., 0., n) if light else (n, 0., n, 0.)   # a partner too heavy outside: goes on as that one
    if bad('quarks'):
        rows['u'] = (2., 2., 0., 0.)
    return rows


def hankel_rank(nu, nd, w, p=1000003):
    """lanes of the upper partner (nu of them) against the lower one's (nd run the other way), w the W field's
    nu + nd - 1 numbers; exact, in whole numbers modulo a prime. Rank = lanes that are turned back"""
    m = [[w[a + b] % p for b in range(nu)] for a in range(nd)]
    r = 0
    for c in range(nu):
        piv = next((x for x in range(r, nd) if m[x][c]), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        inv = pow(m[r][c], p - 2, p)
        m[r] = [v * inv % p for v in m[r]]
        for x in range(nd):
            if x != r and m[x][c]:
                f = m[x][c]
                m[x] = [(v - f * y) % p for v, y in zip(m[x], m[r])]
        r += 1
    return r


# --- 3. the pattern of gathered W's (plain sums of the weak law with equal weights of Z and Higgs) -----
def cellw(X, Y, b, L0, M=8):
    return sum(np.exp(1j * pi * m + 1j * (2 * pi * (m + .5) / L0) * X - b * (Y + 2 * pi * (m + .5) / L0 / b) ** 2 / 2)
               for m in range(-M, M))


def laplace(n, d):
    k = 2 * pi * np.fft.fftfreq(n, d)
    F = np.fft.fft(np.eye(n))
    D2 = np.real(np.linalg.inv(F) @ np.diag(-k ** 2) @ F)
    return np.kron(D2, np.eye(n)) + np.kron(np.eye(n), D2)


def pattern(b, n, w0, L):
    """h: Higgs value squared over its usual one; w: 2 e^2 |W|^2 / mW^2. b: charge times field over mW^2.
    lap ln h = (h-1)/c2 + w/s2 ; lap ln w = -2 (h + w/s2) + hollows"""
    N, lap = n * n, laplace(n, L / n)
    W0 = (w0 / w0.mean()).ravel()
    hm = (1 / C2 - b) / T2
    p, v = np.full(N, log(hm)), np.full(N, log((b - hm) * S2) + 2 * log(hm))
    for it in range(40):
        ep = np.exp(p)
        w = W0 * np.exp(v - 2 * p)
        r = np.r_[lap @ p - ((ep - 1) / C2 + w / S2), lap @ v - (2 * T2 * ep - 2 / C2 + 2 * b)]
        J = np.block([[lap - np.diag(ep / C2 - 2 * w / S2), -np.diag(w / S2)], [-np.diag(2 * T2 * ep), lap]])
        dx = np.linalg.solve(J, -r)
        s = min(1, 1 / abs(dx).max())
        p += s * dx[:N]
        v += s * dx[N:]
        if abs(dx).max() < 1e-9:
            return np.exp(p).reshape(n, n), (W0 * np.exp(v - 2 * p)).reshape(n, n), True
    return np.exp(p).reshape(n, n), (W0 * np.exp(v - 2 * p)).reshape(n, n), False


def even(b, n):
    if b <= 1:
        return np.ones((n, n)), np.zeros((n, n))
    L0 = sqrt(2 * pi / b)
    x = np.arange(n) * L0 / n
    X, Y = np.meshgrid(x, x, indexing='ij')
    h, w, ok = pattern(b, n, abs(cellw(X, Y, b, L0)) ** 2, L0)
    return h, w


def waves(n, d):
    k = 2 * pi * np.fft.fftfreq(n, d)
    return np.meshgrid(k, k, indexing='ij')


def unlap(f, d):
    KX, KY = waves(f.shape[0], d)
    K2 = KX ** 2 + KY ** 2
    K2[0, 0] = 1
    c = -np.fft.fft2(f - f.mean()) / K2
    c[0, 0] = 0
    return np.real(np.fft.ifft2(c))


def aside(h, d, b):
    "mean square way a right-handed lane is pushed aside, in the lane's own widths squared (1/b)"
    r = T2 * (1 - h)
    KX, KY = waves(h.shape[0], d)
    c = np.fft.fft2(unlap(r, d))
    return float((abs(c) ** 2 * (KX ** 2 + KY ** 2)).sum() / h.size ** 2 / b)


def theta2(Z):
    q = exp(-pi)
    Z = (Z.real + .5) % 1 - .5 + 1j * ((Z.imag + .5) % 1 - .5)
    t = sum(2 * (-1) ** m * q ** ((m + .5) ** 2) * np.sin((2 * m + 1) * pi * Z) for m in range(7))
    return abs(t) ** 2 * np.exp(-2 * pi * Z.imag ** 2)


def uneven(b, zeros, n):
    L = sqrt(2 * pi * len(zeros) / b)
    x = np.arange(n) / n
    X, Y = np.meshgrid(x, x, indexing='ij')
    w0 = np.ones((n, n))
    for z in zeros:
        f = theta2(X + 1j * Y - z)
        w0 = w0 * f / f.mean()
    h, w, ok = pattern(b, n, w0, L)
    return aside(h, L / n, b), h, ok


def right_uneven(zeros, bs, n=18):
    "right-handed lanes, one for each hollow, carried through a pattern that isn't even: least share that stays itself"
    N, pr, r0, own = len(zeros), None, None, []
    for b in bs:
        L = sqrt(2 * pi * N / b)
        h = uneven(b, zeros, n)[1] if b > 1 else np.ones((n, n))
        x = np.arange(n) * L / n
        X, Y = np.meshgrid(x, x, indexing='ij')
        fr = unlap(1 + T2 * (1 - h), L / n)
        F = []
        for j in range(N):
            e0 = sum(np.exp(1j * k * X - b * (Y + k / b) ** 2 / 2) for q in range(-4, 5) for k in [2 * pi * (q * N + j) / L])
            F.append((e0 * np.exp(-fr)).ravel() * L / n)
        o = ortho(np.array(F))
        if pr is None:
            pr, r0 = o, o
            continue
        u, sv, v = np.linalg.svd(o.conj() @ pr.T)
        pr = (u @ v).T @ o
        own.append(float((abs(np.einsum('ij,ij->i', pr.conj(), r0)) ** 2).min()))
    return own


# --- 4. the lanes, followed through it ------------------------------------------------------------
def lanes(b, nc=4, n=12):
    "nc^2 lanes of the left-handed pair (e, nu) and of the right-handed electron in the even pattern"
    h, w = even(b, n)
    L0 = sqrt(2 * pi / b)
    L = nc * L0
    d, m, N = L0 / n, nc * n, nc * nc
    x = np.arange(m) * d
    X, Y = np.meshgrid(x, x, indexing='ij')
    h, w = np.tile(h, (nc, nc)), np.tile(w, (nc, nc))
    hyp = .5 * (1 + T2 * (1 - h))                     # half the hypercharge's pull on an electron
    wf = .5 * (h + w / S2)
    fe, fn, fr = unlap(hyp + wf, d), unlap(hyp - wf, d), unlap(2 * hyp, d)
    al = np.sqrt(w / S2) / 2 * np.exp(1j * np.angle(cellw(X, Y, b, L0, 8 + 2 * nc)))
    KX, KY = waves(m, d)
    tw = np.exp(1j * pi / L * (X - Y))
    KX, KY = KX + pi / L, KY - pi / L
    lh, rh = [], []
    for j in range(N):
        e0 = sum(np.exp(1j * pi * q) * np.exp(1j * k * X - b * (Y + k / b) ** 2 / 2)
                 for q in range(-3, 4) for k in [2 * pi * (q * N + j + .5) / L])
        e = e0 * np.exp(-fe)
        s = 2j * np.conj(al) * e * np.exp(fn) / tw
        nu = np.fft.ifft2(np.fft.fft2(s) / (1j * KX - KY)) * tw * np.exp(-fn)
        lh.append(np.r_[e.ravel(), nu.ravel()] * d)
        rh.append((e0 * np.exp(-fr)).ravel() * d)
    return np.array(lh), np.array(rh), dict(L=L, d=d, m=m, h=h, al=al, X=X, Y=Y, fe=fe, fn=fn)


def ortho(F):
    return np.linalg.inv(np.linalg.cholesky(F.conj() @ F.T)).conj() @ F


def follow(bs):
    "carry the lanes from outside to the bubble, step by step; the lanes' table stays one to one just if no overlap is 0"
    out = {'lh': 1., 'rh': 1., 'own': 1., 'cond': 1.}
    for a, b in enumerate(bs):
        lh, rh, q = lanes(b)
        if bad('merge') and a == 5:
            lh[1] = lh[0] + 1e-5 * lh[1]
        g = np.linalg.eigvalsh(lh.conj() @ lh.T)
        out['cond'] = max(out['cond'], g[-1] / max(g[0], 1e-300))
        ol, or_ = ortho(lh), ortho(rh)
        if a == 0:
            pl, pr, l0, r0 = ol, or_, ol, or_
            continue
        for key, new, old in (('lh', ol, pl), ('rh', or_, pr)):
            u, s, v = np.linalg.svd(new.conj() @ old.T)
            out[key] = min(out[key], s.min())
            if key == 'lh':
                pl = (u @ v).T @ new
            else:
                pr = (u @ v).T @ new
        out['own'] = min(out['own'], (abs(np.einsum('ij,ij->i', pr.conj(), r0)) ** 2).min())
    m = q['m']
    k = (abs(pl[:, :m * m].T @ l0[:, :m * m].conj()) ** 2 + abs(pl[:, m * m:].T @ l0[:, :m * m].conj()) ** 2)
    x = np.arange(m) / m
    X, Y = [z.ravel() for z in np.meshgrid(x, x, indexing='ij')]

    def dist(A, B):
        z = np.subtract.outer(A, B)
        return ((z + .5) % 1 - .5) ** 2
    d2 = (dist(X, X) + dist(Y, Y)) * 2 * pi * len(pl)             # in lane's widths squared
    k0 = abs(l0[:, :m * m].T @ l0[:, :m * m].conj()) ** 2
    out['moved'] = float((k * d2).sum() / k.sum() - (k0 * d2).sum() / k0.sum())
    out['nu'] = float((abs(pl[:, m * m:]) ** 2).sum() / len(pl))
    return out


def levels(b, nc=2, n=10):
    "second road: the steps of the left-handed pair on a grid with links, no lanes put in by hand"
    _, _, q = lanes(b, nc, 2 * n)
    M, d2, L, X, Y = q['m'], q['d'], q['L'], q['X'], q['Y']
    KX, KY = waves(M, d2)

    def grad(f, K):
        return np.fft.ifft2(1j * K * np.fft.fft2(f)).real
    d, m = 2 * d2, M // 2
    A = np.zeros((2, M, M, 2, 2), complex)
    A[0, ..., 0, 0] = -b * Y - grad(q['fe'], KY)
    A[1, ..., 0, 0] = grad(q['fe'], KX)
    A[0, ..., 1, 1] = -grad(q['fn'], KY)
    A[1, ..., 1, 1] = grad(q['fn'], KX)
    A[0, ..., 0, 1], A[0, ..., 1, 0] = q['al'], q['al'].conj()
    A[1, ..., 0, 1], A[1, ..., 1, 0] = 1j * q['al'], -1j * q['al'].conj()

    def link(a):
        w, v = np.linalg.eigh(a)
        return np.einsum('...ij,...j,...kj->...ik', v, np.exp(-1j * w * d), v.conj())
    U = link(A[0][1::2, 0::2]), link(A[1][0::2, 1::2])
    hs = q['h'][::2, ::2]
    F = np.stack([.5 * (1 + T2 * (1 - hs) + hs), .5 * (1 + T2 * (1 - hs) - hs)], -1)
    if bad('twist'):
        F = F * .5
    H = np.zeros((2 * m * m, 2 * m * m), complex)
    for i in range(m):
        for j in range(m):
            o = 2 * (i * m + j)
            for a in (0, 1):
                H[o + a, o + a] += 4 / d ** 2 - F[i, j, a]
            ox = -np.eye(2) if i == m - 1 else np.eye(2)
            oy = np.diag([-np.exp(-1j * b * L * X[2 * i, 0]), -1]) if j == m - 1 else np.eye(2)
            for (ii, jj, u) in (((i + 1) % m, j, U[0][i, j] @ ox), (i, (j + 1) % m, U[1][i, j] @ oy)):
                t = 2 * (ii * m + jj)
                H[o:o + 2, t:t + 2] -= u / d ** 2
                H[t:t + 2, o:o + 2] -= u.conj().T / d ** 2
    return np.linalg.eigvalsh(H)


# --- 5. does light get loose where the strength changes? ---------------------------------------------
def through(l, w, N, F, r1, r2, a_out=AZ, a_in=AY, ppw=40):
    """a wave of charge of the pattern l, with its own pull along, runs in through r1 < r < r2 (1/GeV), where light's
    strength goes from a_out to a_in. Returns shares: goes on, comes back along the lanes, gets loose as light.
    phi'' + w2 phi = K/r2 (y + phi) ; (a y')' + w2 a y = a L/r2 (y + phi) ; K = 4 pi a N F / (4 pi^2)"""
    L = l * (l + 1.)
    c2 = N * F / (4 * pi ** 2)
    K = 4 * pi * a_out * c2
    rin = .35 * r1
    far = max(3 * r2, 1.6 * sqrt(K + L) / w, r2 + 25 / w)
    st = min(2 * pi / w / ppw, (r2 - r1) / 60)
    n = min(int((far - rin) / st) + 1, 60000)
    st = (far - rin) / (n - 1)
    r = rin + st * np.arange(n)

    def al(x):
        s = np.clip((x - r1) / (r2 - r1), 0, 1)
        return a_in + (a_out - a_in) * (1 - np.cos(pi * s)) / 2
    a, ah = al(r), al(r[:-1] + st / 2)
    Kr, Lr = 4 * pi * a * c2 / r ** 2, a * L / r ** 2
    M, b = np.zeros((7, 2 * n), complex), np.zeros(2 * n, complex)
    i = np.arange(1, n - 1)
    M[3, 2 * i] += -2 / st ** 2 + w * w - Kr[i]
    M[5, 2 * (i - 1)] += 1 / st ** 2
    M[1, 2 * (i + 1)] += 1 / st ** 2
    M[2, 2 * i + 1] += -Kr[i]
    M[3, 2 * i + 1] += -(ah[i] + ah[i - 1]) / st ** 2 + w * w * a[i] - Lr[i]
    M[5, 2 * (i - 1) + 1] += ah[i - 1] / st ** 2
    M[1, 2 * (i + 1) + 1] += ah[i] / st ** 2
    M[4, 2 * i] += -Lr[i]
    k = 2 / st * np.arcsin(w * st / 2)
    e = np.exp(1j * k * st)

    def put(p, q, v):
        M[3 + p - q, q] += v
    put(0, 0, 1)
    put(0, 2, -e)
    put(1, 0, 1)
    put(1, 1, 1)
    m = n - 1
    q = sqrt(max(w * w - (K + L) / far ** 2, 1e-9))
    eh = np.exp(1j * q * st)
    for c, v in ((2 * m, 1), (2 * m + 1, 1), (2 * m - 2, -eh), (2 * m - 1, -eh)):
        put(2 * m + 1, c, v)
    f1, f2 = L / (K + L), -K / (K + L)
    for c, v in ((2 * m, f1), (2 * m + 1, f2), (2 * m - 2, -e * f1), (2 * m - 1, -e * f2)):
        put(2 * m, c, v)
    b[2 * m] = np.exp(-1j * k * far) - e * np.exp(-1j * k * (far - st))
    x = solve_banded((3, 3), M, b)
    ph, y = x[::2], x[1::2]
    Ki = 4 * pi * a_in * c2 * (0 if bad('pull') else 1)
    on = abs(ph[0]) ** 2 * (1 + Ki / L) / (1 + K / L)
    back = abs((f1 * ph + f2 * y)[-1] - np.exp(-1j * k * far)) ** 2
    loose = abs((ph + y)[-1]) ** 2 * K / (K + L) * q / (k * (1 + K / L))
    return on, back, loose


def file_share(i, N, F, g, r1, r2, a_in=AY):
    "share of the file's order (weighed by bits) that comes back or gets loose, over all patterns and colours of wave"
    T = hot(i, g)
    xs = np.array([.05, .15, .4, .8, 1.5, 2.5, 4., 6.])
    ls = [1, 2, 4, 7, 12, 20, 33, 55, 90, 150]
    wt = np.array([x / (exp(x) - 1) - log(1 - exp(-x)) for x in xs])
    wx = np.gradient(xs) * wt
    wx /= wx.sum()
    res = np.zeros(2)
    for x, c in zip(xs, wx):
        v = np.array([through(l, x * T, N, F, r1, r2, AZ, a_in)[1:] for l in ls])
        for z in (0, 1):
            f = (2 * np.array(ls) + 1) * np.maximum(v[:, z], 1e-30)
            res[z] += c * (f[0] + sum((f[q + 1] + f[q]) / 2 * (ls[q + 1] - ls[q]) for q in range(len(ls) - 1)))
    return res / (N * g)


def hot(i, g):
    "heat of a file of g kinds that fills the hole as fast as it glows on 8; 5 kinds"
    return TH[i] * sqrt(LANES_OFF[i] / g)


# --- 6. marks -----------------------------------------------------------------------------------------
def unsure(i, N, f, r1, r2):
    "how unsure a warm ring's own turning is: root of (its sluggishness times heat); f: share of the field's weight in it"
    return sqrt(f * (2 / 3) * N ** 2 / (8 * AZ) * (r2 - r1) * TH[i])


def light_roof(i, g):
    "all that light as warm as the file can carry off the rim, over what the file brings: bits for bits"
    T = hot(i, g)
    r2 = 1 / (2 * SHIFT * MW ** 2)                                   # rim squared over the number of lines
    s = 4 * pi * r2 * (4 / 3) * (pi ** 2 / 60) * T ** 2 / (g * pi / 6)
    return s * (.1 if bad('roof') else 1)


def soft(eta2, b, f, lg):
    "odds that a charge pushed aside by eta lane's widths sets the pattern swinging (its stiffness taken as nought)"
    return eta2 * b * AZ / (2 * pi * f) * lg


def out(ok, name, text):
    return (name, bool(ok), text)


# --- the checks -------------------------------------------------------------------------------------------
def part_where():
    c = []
    c.append(out(near(R[0], 7.0e-18, .02) and near(R[1], 1.8e-16, .03) and near(TH[0], 4.49, .01) and near(TH[1], .177, .02),
                 'r01', 'hole: radius %s m, heat %s GeV (record 7.0e-18; 1.8e-16, 4.5; 0.18)' % (two(R), two(TH))))
    t = []
    for i in (0, 1):
        for n in FEW[i] + (MOST[i],):
            t.append((i, n, n / (2 * RG[i] ** 2) / EB_T) + tuple(rim(n, i, LEV[k]) for k in ('higgs', 'plain', 'numbers')))
    c.append(out(near(t[0][3], 33, .02) and near(t[0][4], 51.4, .01) and near(t[1][5], 75, .02) and near(t[2][4], 14700, .03)
                 and t[3][4] < 1 < t[3][5] and near(t[5][4], 110, .05) and near(t[0][2], 2.9e23, .03), 'r02',
                 'ring, in the hole\'s radii (case, lines, field at the edge in T, bubble out to, belt out to by the plain sum, '
                 'by numbers): ' + ' | '.join('%d %.3g %.2g T %.3g %.3g %.3g' % x for x in t)))
    no = [[lines_for_edge(i, LEV[k]) for k in ('numbers', 'plain')] for i in (0, 1)]
    hi = lines_for_edge(1, .73) * 1.02
    c.append(out(no[0][1] < 20 and no[1][0] < FEW[1][0] < no[1][1] and hi < FEW[1][0], 'r03',
                 'no ring at all under so many lines (by numbers, plain): %s | %s; LOADED asks 43,000; 8,600 at the least. '
                 'By numbers with their error and the size of a W counted: under %.0f' % (two(no[0]), two(no[1], '%.0f'), hi)))
    w = [(rim(FEW[0][0], 0, 1.) - rim(FEW[0][0], 0, LEV['higgs'])) * RG[0], 1 / MW]
    c.append(out(w[0] / w[1] > 40, 'r04', 'the belt is %.3g /GeV deep, %.0f widths of a W; a grain of 12 GeV has %.2g /GeV '
                 'a radian' % (w[0], w[0] / w[1], 1 / 12)))
    return c


def part_hand():
    c = []
    t = {(nm, o): (hand(q, o), feels(q, o, own)) for nm, q, own in (('electron', -1, True), ('positron', 1, False)) for o in (1, -1)}
    c.append(out(not t['electron', 1][1] and not t['positron', 1][1] and t['electron', -1][1] and t['positron', -1][1], 'r05',
                 'lines that run OUT of the hole: what runs in is a right-handed electron, a left-handed positron, no weak charge; '
                 'lines that run IN: a left-handed electron, a right-handed positron, both with weak charge'))
    at_n = {o: [-hand(q, o) == (-1 if own else 1) for q, own in ((-1, True), (1, False))] for o in (1, -1)}
    c.append(out(not any(at_n[-1]) and all(at_n[1]), 'r26',
                 'at n, where it runs outward: no weak charge either if the lines run INTO the hole there, as they do when they run '
                 'straight through and out of it here'))
    N = FEW[0][0]
    turn = {o: (N - 1) / 2 - ((N / 2 - 1) / 2 if feels(-1, o) else (N - 1) / 2) for o in (1, -1)}
    c.append(out(turn[1] == 0 and near(turn[-1], 10750, 1e-3), 'r06',
                 'turning that a charge hands to the ring: %.0f units if lines run out, %.0f if they run in' % (turn[1], turn[-1])))
    txt, ok = [], True
    for i in (0, 1):
        for o in (1, -1):
            v = count(i, o)
            tot, on, other, back = (sum(x[z] for x in v.values()) for z in range(4))
            lep = [v[k] for k in v if k in ('e', 'mu', 'tau')]
            qk = [v[k] for k in v if k not in ('e', 'mu', 'tau')]
            ok &= abs(on + other - LANES_OFF[i]) < 1e-9 and all(x[0] == x[1] for x in lep)
            ok &= abs(sum(x[3] for x in qk) / sum(x[0] for x in qk) - (2 / 7, 1 / 4)[i]) < 1e-9
            txt.append('case %d lines %s: %g in, %g on, %g on as another kind, %g back' % (i, 'out' if o > 0 else 'in', tot, on, other, back))
    c.append(out(ok, 'r07', 'lanes a line by the net count: ' + ' | '.join(txt) + '; 8 of 10 and 5 of 6 as the record has; '
                 'quarks turned back 2 in 7; 1 in 4; leptons none'))
    rng = np.random.default_rng(7)
    ok, rk = True, []
    for N in (12, 24, 48):
        for kind in range(4):
            w = [int(x) for x in rng.integers(1, 10 ** 6, N)]
            if kind == 1:
                w = [x if k % 5 == 0 else 0 for k, x in enumerate(w)]
            if kind == 2:
                w = [0] * (N - 1) + [0]
                w[N // 3 - 1 if not bad('rank') else 0] = 1
            if kind == 3:
                w = [pow(3, k, 1000003) for k in range(N)]
            rk.append(hankel_rank(2 * N // 3, N // 3, w) * 3 / N)
            ok &= hankel_rank(N, 0, w) == 0
    c.append(out(ok and all(rk[j] == 1 for j in (0, 2, 4, 6, 8, 10)) and rk[3] < 1, 'r08',
                 'exact, by whole numbers: no pattern of W\'s turns a lepton lane back (the partner has no lane to turn into); of '
                 'quarks a third of the lines\' count, for 3 made-up cases even 1 lane alone: shares %s' % two(rk, '%.2f')))
    return c


def part_pattern():
    c = []
    bs = (1.05, 1.15, 1.25)
    v = []
    for b in bs:
        h, w = even(b, 24)
        v.append((h.mean() / ((1 / C2 - b) / T2), (h + w / S2).mean() / b, aside(h, sqrt(2 * pi / b) / 24, b), h.min(), h.max()))
    c.append(out(all(near(x[0], 1, 1e-6) and near(x[1], 1, 1e-6) for x in v) and max(x[2] for x in v) < 6e-6, 'r09',
                 'even pattern at field %s: mean Higgs square and lines as the law has them to 1e-6; a right-handed lane is pushed '
                 'aside by %s of its width' % (two(bs), two([sqrt(x[2]) for x in v], '%.1e'))))
    rng = np.random.default_rng(1073)
    u = []
    for s in range(2):
        z = [complex(*rng.random(2)) for _ in range(4)]
        e, h, ok = uneven(1.05, z, 18)
        u.append((e, ok))
    e, h, ok = uneven(1.05, [.5 + .5j] * 4, 18)
    u.append((e, ok))
    off = [.25 + .25j, .75 + .25j, .25 + .75j, .7 + .7j]
    for b in (1.12, 1.2):
        e, h, ok = uneven(b, off, 18)
        u.append((e, ok))
    c.append(out(all(x[1] for x in u) and max(x[0] for x in u) < 4e-4, 'r10',
                 'uneven patterns (hollows by lot twice, four in one spot, one out of its place twice): aside by %s of a lane\'s width; '
                 'sums that don\'t settle stay under 0.045' % two([sqrt(x[0]) for x in u], '%.2g')))
    own = right_uneven(off, (1., 1.02, 1.05, 1.1, 1.15, 1.2, 1.24))
    c.append(out(min(own) > .999, 'r25', 'right-handed lanes through an uneven pattern: at worst %.1e of one lies elsewhere on the way, %.1e '
                 'near its inner end' % (1 - min(own), 1 - own[-1])))
    return c


def part_lanes():
    c = []
    bs = np.r_[1., 1.001, 1.005, 1.01, 1.02, 1.04, 1.06, 1.09, 1.12, 1.16, 1.2, 1.24, 1.27, 1.283, 1 / C2 - 5e-4]
    o = follow(bs)
    c.append(out(o['own'] > .999999 and o['rh'] > .999999, 'r11',
                 'right-handed lanes, 16 followed from outside into the bubble: each stays itself to %.1e all the way' % (1 - o['own'])))
    c.append(out(o['lh'] > .9 and o['cond'] < 10 and .2 < o['nu'] < .8, 'r12',
                 'left-handed lanes: one to one (least overlap a step %.4f, never near nought); inside %.2f of them are neutrinos; '
                 'moved by %.2f lane\'s widths' % (o['lh'], o['nu'], sqrt(o['moved']))))
    t = [levels(b) for b in (1., 1.1, 1.25)]
    c.append(out(all(max(abs(x[:4])) < .02 and x[4] > .7 for x in t), 'r13',
                 'second road, a grid with nothing put in: for 4 lines just 4 lanes at nought (off by at most %.3f), the next step at '
                 '%s GeV' % (max(max(abs(x[:4])) for x in t), two([sqrt(x[4]) * MW for x in t]))))
    return c, o


def part_light():
    c = []
    N, F = FEW[0][0], 3 + 11 / 3
    r1, r2 = 33 * RG[0], 51.4 * RG[0]
    a = [through(l, w, N, F, r1, r2) for l, w in ((1, 1.), (10, 4.5), (50, 12.), (10, 40.))]
    b = [through(l, w, N, F, r1, r2, ppw=80) for l, w in ((10, 4.5), (10, 40.))]
    c.append(out(all(abs(sum(x) - 1) < 1e-4 for x in a + b), 'r14',
                 'charge\'s wave through the belt, strength 1/128 to 1/%.0f: what goes on, back and loose adds up to 1 within %.0e'
                 % (1 / AY, max(abs(sum(x) - 1) for x in a + b))))
    hill = sqrt(AZ * N * F / pi) / r2
    s = {g: file_share(0, N, F, g, r1, r2) for g in (1, 2)}
    p = file_share(1, FEW[1][1], 4., 2, .75 * RG[1], 1.1 * RG[1], AZ * 1.06)
    c.append(out(a[2][2] < 1e-7 and a[3][2] > 1e-4, 'r15',
                 'light loosed: %.0e of a wave of 12 GeV, %.0e of one of 40 GeV: there the lanes\' own charge keeps light under %.0f '
                 'GeV in' % (a[2][2], a[3][2], hill)))
    c.append(out(s[2][0] < 2e-4 and s[2][1] < 1e-4 and s[1][0] < 3e-4 and p[0] < 2e-4, 'r16',
                 'of the whole file, electrons and muons: %.1e comes back along the lanes, %.1e gets loose; electrons alone %.1e, %.1e; '
                 'at 10.607 um %.1e, %.0e (flat sum)' % (s[2][0], s[2][1], s[1][0], s[1][1], p[0], p[1])))
    return c, s


def part_mark(o=None, s=None):
    c = []
    N, g = FEW[0][0], 2
    r1, r2 = 33 * RG[0], 51.4 * RG[0]
    kick = N / 4 / sqrt(3)
    u = [unsure(0, N, f, r1, r2) for f in (.02, .2)]
    c.append(out(u[0] > 4 * kick and u[1] < 2e5, 'r17',
                 'a warm ring\'s own turning is unsure by %s units, if 2 to 20 in 100 of the field\'s weight turns with it; one charge '
                 'brings %.0f a direction (lines that run in)' % (two(u), kick)))
    T = hot(0, g)
    n = N * g * T * log(2) / pi * r2                                 # charges in the time light takes over the rim
    bits = N * g * pi * T / 6 / log(2) * r2
    many = sqrt(n) * kick
    nb = 10 * .5 * log2(1 + (many / u[0]) ** 2)
    c.append(out(many > 10 * u[1] and nb / bits < 2e-4, 'r18',
                 'but %.2g charges come in the time light takes over the rim, and bring %.2g: over what it is unsure by. Still ten whole '
                 'numbers of the ring tell at most %.0f bits of %.2g: %.0e of the README' % (n, many, nb, bits, nb / bits)))
    c.append(out(n * kick / many > 100, 'r19', 'if all came with one sign: %.1g; half of each sign evens out all but 1 in %.0f'
                 % (n * kick, n * kick / many)))
    rf = [[light_roof(i, g) for g in (1, 2)] for i in (0, 1)]
    alt = [2.7566 * hot(0, g) ** 3 * (rim(N, 0, SHIFT) * RG[0]) ** 2 / (N * g * pi * hot(0, g) / 6) for g in (1, 2)]
    c.append(out(near(rf[0][1], alt[1], .01) and near(rf[0][0], alt[0], .01) and rf[0][1] < .03, 'r20',
                 'roof by count: all light as warm as the file that the rim can send off, over the file: electrons alone %s, with muons '
                 '%s; the number of lines drops out' % (two([x[0] for x in rf]), two([x[1] for x in rf]))))
    mv = o['moved'] if o else 1.
    lo, hi = soft(4e-6, 1.15, 1., 1.5), soft(2e-3, 1.15, .1, 2.5) / tanh(1 / (r2 - r1) / 2 / TH[0])
    lo2, hi2 = soft(mv, 1.15, 1., 1.5), soft(mv, 1.15, .1, 2.5) / tanh(1 / (r2 - r1) / 2 / TH[0])
    if bad('hand'):
        hi = hi2
    c.append(out(hi < 1e-3 and hi2 < 1, 'r21',
                 'odds that one charge sets the pattern swinging: right-handed %.0e to %.0e, left-handed %.0e to %.1g (estimate)'
                 % (lo, hi, lo2, hi2)))
    tot = hi + (s[2][0] + s[2][1] if s else 5e-5) + .5 * 1.4e-3 * hi2  # the last: muons' other hand, r24
    c.append(out(tot < 1e-3, 'r22', 'all marks and losses of a right-handed file: at most %.0e, %.1g bits of 1.4e28; n\'s pairs or room '
                 'grow by as much' % (tot, tot * NBITS)))
    return c


def part_rest():
    c = []
    w = [(rim(FEW[0][0], 0, 1.) - rim(FEW[0][0], 0, LEV['higgs'])) * RG[0]][0]
    late = [x / w / MW ** 2 for x in (1., 1e-3)]
    c.append(out(late[0] * 12 < .01, 'r23', 'lanes differ in time by some %s /GeV (left-, right-handed), %.0e of a wave of 12 GeV: '
                 'nobody overtakes' % (two(late, '%.0e'), late[0] * 12)))
    E = [hot(i, 2) * .98 for i in (0, 1)]

    def other(m, T):                                                 # weighed by bits, slow grains counted
        x = m / T * np.exp(np.linspace(1e-9, log(60 * T / m), 200001))
        b = np.log1p(np.exp(-x)) + x / (np.exp(x) + 1)
        return float(np.trapezoid(b * (1 - np.sqrt(1 - (m / T / x) ** 2)) / 2, x) / np.trapezoid(b, x))
    mix = [other(MMU, x / .98) for x in E] + [other(ME, hot(i, 1)) for i in (0, 1)]
    if bad('rest'):
        mix[0] = (MMU / 2 / .1) ** 2
    lane = pi * hot(0, 1) ** 2 / 12 / (MW ** 2 / (2 * AZ))
    c.append(out(mix[0] < 3e-3 and .01 < mix[1] < .1 and mix[3] < 3e-4 and lane < 1e-3, 'r24',
                 'rest weight mixes the other hand in: muons %s, electrons %s; the file on a line weighs %.0e of the line there'
                 % (two(mix[:2], '%.1e'), two(mix[2:], '%.0e'), lane)))
    tail = [log(1 + exp(-MW / hot(i, 2))) / log(2) for i in (0, 1)]
    c.append(out(1e-4 < tail[0] < 3e-4 and tail[1] < 1e-90, 'r27', 'grains of the file that have the energy for a loose W: %.1e; %.0e'
                 % tuple(tail)))
    return c


def everything():
    c = part_where() + part_hand() + part_pattern()
    a, o = part_lanes()
    b, s = part_light()
    return c + a + b + part_mark(o, s) + part_rest()


NUM = {'RG': ((RG[0] * 1.3, RG[1] * 1.3), part_where), 'LEV': ({'plain': 1.3, 'numbers': 1.1, 'higgs': 2.4}, part_where),
       'LANES_OFF': ((9, 6), part_hand), 'T2': (T2 * 1.1, part_pattern), 'AZ': (1 / 1280., lambda: part_light()[0]),
       'FEW': (((430, 620), (86, 124)), part_mark)}
STEP = {'flux': part_where, 'spin': part_hand, 'quarks': part_hand, 'rank': part_hand, 'merge': lambda: part_lanes()[0],
        'twist': lambda: part_lanes()[0], 'pull': lambda: part_light()[0], 'roof': part_mark, 'hand': part_mark,
        'rest': part_rest}


def mutants():
    global BUG
    n = 0
    for k, f in STEP.items():
        BUG = k
        try:
            r = [x[0] for x in f() if not x[1]]
        except Exception as e:
            r = [type(e).__name__]
        BUG = None
        n += bool(r)
        print('%-10s %s' % (k, 'caught by ' + ', '.join(r) if r else 'NOT CAUGHT'))
    g = globals()
    for k, (v, f) in NUM.items():
        old, g[k] = g[k], v
        try:
            r = [x[0] for x in f() if not x[1]]
        except Exception as e:
            r = [type(e).__name__]
        g[k] = old
        n += bool(r)
        print('%-10s %s' % (k, 'caught by ' + ', '.join(r) if r else 'NOT CAUGHT'))
    t = len(STEP) + len(NUM)
    print('%d of %d broken copies caught' % (n, t))
    return n == t


if __name__ == '__main__':
    if '--mutants' in sys.argv:
        sys.exit(0 if mutants() else 1)
    res = everything()
    for a, ok, t in res:
        print('%s %s %s' % (a, 'ok ' if ok else 'BAD', t))
    print('%d of %d' % (sum(x[1] for x in res), len(res)))
    sys.exit(0 if all(x[1] for x in res) else 1)
