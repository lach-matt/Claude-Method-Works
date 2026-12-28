#!/usr/bin/env python3
"""Item 856, brief E: the 36 cells of an older text in M's Materials, set beside today's numbers and our own bulk's.
Own code, numpy only. Run plain for the numbers, --selftest for the checks, --mutants for broken copies, --tsv to write
the table of claims. One process, under a minute. Nothing here is a row; nothing is absorbed."""
import math, sys, itertools, os
from math import comb
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
MUT = None                                   # name of the broken copy in force


def m(name):
    return MUT == name


# ---------------------------------------------------------------- measured (READ)
# Planck 2018 (1807.06209, Table 2, TT,TE,EE+lowE+lensing); SPT-3G D1 + Planck + ACT with DESI DR2 (2506.20707, Table VI);
# DES six years + DESI DR2 + CMB, moving dark energy (2605.27221, Table S1).
PLANCK = dict(wb=(0.02237, 0.00015), wc=(0.1200, 0.0012), h=(0.6736, 0.0054), ol=(0.6847, 0.0073), om=(0.3153, 0.0073))
NEWEST = dict(wb=(0.022478, 0.000091), wc=(0.11809, 0.00060), h=(0.6810, 0.0024), ol=(0.6954, 0.0033), om=(0.3045, 0.0033))
DESY6 = dict(ob=(0.04949, 0.00081), om=(0.311, 0.005), w0=-0.82, wa=-0.63)
ONU = 0.00064                                # neutrinos of 0.06 eV, times h^2 (recalled: sum/93.1)
PAPER = (2, 10, 24)


def shares(d):
    h2 = 1.0 if m('no_h2') else d['h'][0] ** 2
    ob, oc = d['wb'][0] / h2, d['wc'][0] / h2
    rb, rc, rh = d['wb'][1] / d['wb'][0], d['wc'][1] / d['wc'][0], 2 * d['h'][1] / d['h'][0]
    # least and most error: errors that partly cancel, errors that add (ordinary: r=+0.55; dark: r=-0.99 with h)
    eb = sorted((ob * math.hypot(rb, rh), ob * math.sqrt(rb ** 2 + rh ** 2 - 2 * 0.55 * rb * rh)))
    ec = sorted((oc * math.hypot(rc, rh), oc * math.sqrt(rc ** 2 + rh ** 2 + 2 * 0.99 * rc * rh)))
    ratio = d['wc'][0] / d['wb'][0]
    er = sorted((ratio * math.hypot(rb, rc), ratio * math.sqrt(rb ** 2 + rc ** 2 + 2 * 0.45 * rb * rc)))
    return dict(ob=ob, oc=oc, ol=d['ol'][0], eb=eb, ec=ec, el=d['ol'][1], ratio=ratio, er=er)


def off(value, central, errs):
    """distance in standard errors, (least, most)"""
    errs = errs if isinstance(errs, (list, tuple)) else (errs, errs)
    return abs(value - central) / max(errs), abs(value - central) / min(errs)


# ---------------------------------------------------------------- when was the dark energy two thirds
GYR_PER_H = 977.792                          # 1/(km/s/Mpc) in Gyr


def when_share(om, h, share=2 / 3, w0=-1.0, wa=0.0):
    if m('share_half'):
        share = 0.5
    ol = 1 - om

    def rde(a):
        return ol * a ** (-3 * (1 + w0 + wa)) * math.exp(-3 * wa * (1 - a))

    lo, hi = 0.2, 3.0
    f = lambda a: rde(a) / (rde(a) + om * a ** -3) - share
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if f(mid) < 0:
            lo = mid
        else:
            hi = mid
    a1 = 0.5 * (lo + hi)
    n = 2000
    aa = np.linspace(a1, 1.0, n + 1)
    H = np.sqrt([rde(a) + om * a ** -3 for a in aa])
    g = 1 / H if m('no_1pz') else 1 / (aa * H)
    t = float(np.sum((g[1:] + g[:-1]) / 2 * np.diff(aa)))
    return a1, t * GYR_PER_H / (100 * h)


# ---------------------------------------------------------------- counts
def T(n):
    return n * (n - 1) // 2 if m('metric_minus') else n * (n + 1) // 2


def grav_free(D):
    return D * (D - 1) // 2 if m('free_wrong') else D * (D - 3) // 2


def split_metric(a, b):
    """parts of a (a+b)-dimensional metric: own of a, mixed, own of b"""
    return T(a), a * b, T(b)


def little_split(D):
    """gravity's free parts in D dimensions, one direction taken out: spin 0, 1, 2 of the next lower one (exact)"""
    n = D - 2                                # turns of the free parts: SO(n), traceless symmetric table
    ten, vec, sca = T(n - 1) - 1, n - 1, 1
    if m('branch'):
        ten -= 1
    return sca, vec, ten


def our_classes():
    """the 36 parts in the shape of 638, three walls alike: (name, how many)"""
    c = [('our four with our four', 10), ('our four with the depth', 4), ('our four with the walls', 12),
         ('depth with depth', 1), ('wall with itself', 3), ('wall with wall', 3), ('depth with walls', 3)]
    if m('classes'):
        c[3] = ('depth with depth', 2)
    return c


def subset_sums(v):
    s = {0}
    for x in v:
        s |= {y + x for y in s}
    return s


def even_on_plane():
    """parts that are not nought by the mirrors of 667 (four outside directions, each may be mirrored)"""
    keep = 0
    for i in range(8):
        for j in range(i, 8):
            oi, oj = (i if i >= 4 else -1), (j if j >= 4 else -1)
            if (oi == oj) if not m('mirror') else True:
                keep += 1
    return keep


def square_triangles(top):
    tri = {n * (n + 1) // 2 for n in range(1, 2000)}
    return [k * k for k in range(1, 400) if k * k in tri and k * k <= top]


def strip(k=6, r=2):
    """a k by k square with a strip of r columns: on the diagonal, off it, outside the strip; and how many subshells
    with l < n lie in each"""
    cells = [(n, l) for n in range(1, k + 1) for l in range(k)]
    ok = (lambda n, l: l <= n) if m('l_le_n') else (lambda n, l: l < n)
    dia = [c for c in cells if c[1] < r and c[0] == c[1] + 1]
    offd = [c for c in cells if c[1] < r and c[0] != c[1] + 1]
    out = [c for c in cells if c[1] >= r]
    return [(len(x), sum(ok(*c) for c in x)) for x in (dia, offd, out, cells)]


def closure(cells):
    """the record's order closure: axis alphabets and running maxima; returns E"""
    X = set(cells)
    d = len(next(iter(X)))
    A = [sorted({x[i] for x in X}) for i in range(d)]
    phi = {(i, j): {v: max(x[i] for x in X if x[j] <= v) for v in A[j]} for i in range(d) for j in range(d) if i != j}
    adm = sum(all(x[i] <= phi[i, j][x[j]] for i in range(d) for j in range(d) if i != j) for x in itertools.product(*A))
    return adm - len(X)


def periodic(he=18):
    if m('helium'):
        he = 2
    occ = [(1, 1), (1, he)]
    for p in range(2, 8):
        occ += [(p, g) for g in (list(range(1, 3)) + list(range(13, 19)) if p < 4 else range(1, 19))]
    return occ


# ---------------------------------------------------------------- how easily numbers hit the shares
def natural(Ds):
    s = set()
    for d in Ds:
        s |= {d * (d + 1) // 2, d, d - 2, d * (d - 1) // 2, 2 ** (d // 2), d * d, d * d - 1}
        if d > 3:
            s.add(d * (d - 3) // 2)
        s |= {comb(d, p) for p in range(2, d - 1)} | {comb(d - 2, p) for p in range(1, d - 2)}
    for n in range(1, 8):
        s |= {4 * n, n * (n + 1) // 2}
    return sorted(x for x in s if 0 < x <= 300)


def rel(t, tgt):
    w = sum(t)
    return [t[i] / w / tgt[i] - 1 for i in range(3)]


def rms(t, tgt):
    return math.sqrt(sum(x * x for x in rel(t, tgt)) / 3)


def chance(tgt):
    r0 = rms(PAPER, tgt) + 1e-12
    if m('loose'):
        r0 *= 3
    out = {}
    for name, Ds in (('own', (4, 5, 8)), ('wide', range(2, 12))):
        N = natural(Ds)
        S = set(N)
        tr = [(a, b, W - a - b) for W in N for a in N for b in N if a < b < W - a - b]
        hit = sorted((t for t in tr if rms(t, tgt) <= r0), key=lambda t: rms(t, tgt))
        out[name] = dict(n=len(tr), hits=len(hit), best=hit[:4], rank=hit.index(PAPER) + 1 if PAPER in hit else None,
                         dens=len([x for x in N if x <= 36]))
    good = []
    for W in range(3, 61):
        ts = [(a, b, W - a - b) for a in range(1, W) for b in range(a + 1, W) if W - a - b > b]
        if ts and min(rms(t, tgt) for t in ts) <= r0:
            good.append(W)
    out['wholes'] = (len(good), 58)
    ten = []                                 # splits by one rule: a block split of a table, or one direction taken out
    for D in range(4, 12):
        for a in range(1, D // 2 + 1):
            ten.append((tuple(sorted(split_metric(a, D - a))), f'table {D} = {a} + {D - a}'))
        if D > 4:
            ten.append((little_split(D), f'free parts, {D} to {D - 1}'))
    out['one_rule'] = (len(ten), [x for x in ten if rms(x[0], tgt) <= r0])
    kr = [(rms((r, r * (k - 1), k * (k - r)), tgt), k, r) for k in range(2, 13) for r in range(1, k)]
    out['square'] = (len(kr), sorted(kr)[:2])
    return out


# ---------------------------------------------------------------- weights from counts
def equal_heat(rho_c=None):
    """36 parts with a like share of all energy today, each at one heat: what heat would that be? And what do light's
    two parts hold at the heat that is measured?"""
    hbar, c, k, G = 1.054571817e-34, 2.99792458e8, 1.380649e-23, 6.6743e-11
    H = 67.36e3 / 3.0856776e22
    rho = 3 * H * H / (8 * math.pi * G) * c * c
    arad = math.pi ** 2 * k ** 4 / (15 * (hbar * c) ** 3)     # two parts
    per = rho / 36
    Tq = (2 * per / arad) ** 0.25 if not m('heat') else (per / arad) ** 0.25
    return rho, Tq, arad * 2.7255 ** 4 / rho


def ell_from_count(n):
    """if n free parts each left one plain unit hbar c/(16 pi^2 l^4) as dark energy (88.1 um = (hbar c/rho)^(1/4), 665)"""
    return 88.1 * (n / (16 * math.pi ** 2)) ** 0.25


def rooms(N, kept=1.0, weight=1.0):
    """N like rooms, one is ours: dark to ordinary, if a part 'kept' stays shut in and a piece weighs 'weight' there
    (READ, 2605.13958, eqs 1.1 and 4.4)"""
    return (N - 1) * kept * weight / (1 + (N - 1) * (1 - kept))


def light_field(phi_i=None, V0=None, tmax=260.0, dt=0.004):
    """664/665's light field: V ~ 1 - cos, reach one Planck unit, let go from rest; quarter turn and 0.685 today.
    Units: H0 = 1, Planck mass = 1. Returns w now, turn now, share now, the share it settles at"""
    def run(pi, v0, stop_at_1, tm):
        # start deep in the matter time, a = 0.02
        a, p, v, t = 0.02, pi, 0.0, 0.0
        rm0 = 3 * 0.3153

        def f(a, p, v):
            V = v0 * (1 - math.cos(p))
            H = math.sqrt((rm0 / a ** 3 + v * v / 2 + V) / 3)
            return a * H, v, -3 * H * v - v0 * math.sin(p)
        acc, n, tail = 0.0, 0, []
        while t < tm:
            s = dt * (0.02 if a < 0.1 else 0.25 if a < 1 else 1)
            k1 = f(a, p, v)
            k2 = f(a + s / 2 * k1[0], p + s / 2 * k1[1], v + s / 2 * k1[2])
            k3 = f(a + s / 2 * k2[0], p + s / 2 * k2[1], v + s / 2 * k2[2])
            k4 = f(a + s * k3[0], p + s * k3[1], v + s * k3[2])
            a += s / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
            p += s / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
            v += s / 6 * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2])
            t += s
            if stop_at_1 and a >= 1:
                break
            if not stop_at_1 and t > tm * 0.5:
                rp = v * v / 2 + v0 * (1 - math.cos(p))
                tail.append(rp / (rp + rm0 / a ** 3))
        rp = v * v / 2 + v0 * (1 - math.cos(p))
        w = (v * v / 2 - v0 * (1 - math.cos(p))) / rp
        return p, w, rp / (rp + rm0 / a ** 3), tail
    pi, v0 = 1.85, 2.1
    for _ in range(12):                      # aim: turn pi/2 and share 0.6847 at a = 1
        p, w, s, _t = run(pi, v0, True, 5)
        pi += (math.pi / 2 - p) * 0.7
        v0 *= (0.6847 / s) ** 2.2
        if abs(p - math.pi / 2) < 2e-4 and abs(s - 0.6847) < 2e-5:
            break
    p, w, s, _t = run(pi, v0, True, 5)
    _p, _w, _s, tail = run(pi, v0, False, tmax)
    return dict(w=w, turn=p, share=s, late=(min(tail), max(tail)), v0=v0, pi=pi)


# ---------------------------------------------------------------- atoms
def screened(Z, nin, n, P):
    """the paper's rule: the core of nin electrons hides nin (1 - P) charges; energy in Hartree"""
    if m('P_zero'):
        P = 0.0
    z = Z - nin * (1 - P)
    return -z * z / (2 * n * n)


def series(Zc, n, delta):
    return -Zc * Zc / (2 * (n - delta) ** 2)


# captured series defects of the record's own table (COORDINATES-2.13): (Z, charge) -> (s, d)
DEF = {(19, 1): (2.1912, 0.246), (20, 2): (1.8265, 0.6341), (21, 3): (1.5848, 0.65335)}


def helium(N=9, lmax=2, lam=2.1):
    """own small sum over s, p and d pairs for helium: energy, and the weight that lies outside the best single pair"""
    if m('he_s_only'):
        lmax = 0
    if m('he_z'):
        Zn = 2.2
    else:
        Zn = 2.0
    M = 2600
    x = (np.arange(M) + 0.5) / M
    r = 14.0 * x ** 2 / (1.0 - 0.55 * x)     # fine near the kernel
    w = 14.0 * (2 * x * (1 - 0.55 * x) + 0.55 * x ** 2) / (1 - 0.55 * x) ** 2 / M
    U, H1 = [], []
    for l in range(lmax + 1):
        al, y = 2 * l + 2, 2 * lam * r

        def lag(n, a):
            p0, p1 = np.ones_like(y), 1 + a - y
            if n < 0:
                return np.zeros_like(y)
            if n == 0:
                return p0
            for k in range(1, n):
                p0, p1 = p1, ((2 * k + 1 + a - y) * p1 - (k + a) * p0) / (k + 1)
            return p1
        u, du = [], []
        for n in range(N):
            L, dL = lag(n, al), -lag(n - 1, al + 1)
            f = r ** (l + 1) * np.exp(-lam * r) * L
            g = r ** l * np.exp(-lam * r) * ((l + 1 - lam * r) * L + 2 * lam * r * dL)
            c = 1 / math.sqrt(np.sum(w * f * f))
            u.append(c * f)
            du.append(c * g)
        u, du = np.array(u), np.array(du)
        S = (u * w) @ u.T
        K = 0.5 * (du * w) @ du.T + ((l * (l + 1) / (2 * r ** 2) - Zn / r) * w * u) @ u.T
        e, v = np.linalg.eigh(S)
        X = v / np.sqrt(e)
        U.append(X.T @ u)
        H1.append(X.T @ K @ X)

    def threej2(l, k, lp):                   # (l k lp; 0 0 0)^2
        J = l + k + lp
        if J % 2 or k < abs(l - lp) or k > l + lp:
            return 0.0
        g = J // 2
        F = math.factorial
        return F(J - 2 * l) * F(J - 2 * k) * F(J - 2 * lp) / F(J + 1) * (F(g) / (F(g - l) * F(g - k) * F(g - lp))) ** 2
    nb = N * N
    H = np.zeros(((lmax + 1) * nb,) * 2)
    I = np.eye(N)
    for l in range(lmax + 1):
        H[l * nb:(l + 1) * nb, l * nb:(l + 1) * nb] += np.kron(H1[l], I) + np.kron(I, H1[l])
        for lp in range(lmax + 1):
            rho = np.einsum('ag,bg->abg', U[l], U[lp]).reshape(nb, -1)
            for k in range(abs(l - lp), l + lp + 1, 2):
                A = math.sqrt((2 * l + 1) * (2 * lp + 1)) * threej2(l, k, lp) * (-1) ** (l + lp)
                f = rho * w * r ** k
                g = rho * w / r ** (k + 1)
                Y = (np.cumsum(f, 1) - 0.5 * f) / r ** (k + 1) + (np.cumsum(g[:, ::-1], 1)[:, ::-1] - 0.5 * g) * r ** k
                R = (rho * w) @ Y.T          # [ab, cd]: a,c in l; b,d in lp
                R = R.reshape(N, N, N, N).transpose(0, 2, 1, 3).reshape(nb, nb)
                H[l * nb:(l + 1) * nb, lp * nb:(lp + 1) * nb] += A * R
    e, v = np.linalg.eigh((H + H.T) / 2)
    c = v[:, 0]
    wts = []
    for l in range(lmax + 1):
        sv = np.linalg.svd(c[l * nb:(l + 1) * nb].reshape(N, N), compute_uv=False)
        wts.append(sv ** 2)
    return e[0], 1 - wts[0][0], [float(x[1] if i == 0 else x[0]) for i, x in enumerate(wts)]


def one_table(seed=1, dim=6, pairs=3):
    """a single determinant's table of one-particle numbers obeys the paper's 'closure'; does one with correlation?"""
    rng = np.random.default_rng(seed)
    q, _ = np.linalg.qr(rng.normal(size=(dim, dim)))
    occ = np.array([1.0] * pairs + [0.0] * (dim - pairs))
    res = []
    for n in (occ, np.array([0.97, 0.95, 0.9, 0.1, 0.05, 0.03])):
        if m('occ') and n is occ:
            n = occ * 0.9
        g = (q * n) @ q.T
        d = np.diag(g)
        res.append(float(np.max(np.abs((g ** 2).sum(1) - d ** 2 - d * (1 - d)))))
    return res


# ---------------------------------------------------------------- the Hall part
MORF = {1: 0.1012, 2: 0.0500, 3: 0.035, 4: 0.027}         # READ, cond-mat/0202407, zero thickness, endless size


def hall(n):
    s = 2 * n + (0 if m('jain') else 1)
    first = 10 / 36 / math.sqrt(s)           # the paper's gap
    second = 10 / 36 / s                     # what the paper's own mass at one half gives
    return first, second, MORF[n]


def thickness(x):
    """softening by the well's width x (in magnetic lengths): the paper's; the computed one with the spread of a hard well"""
    sd = x * math.sqrt(1 / 12 - 1 / (2 * math.pi ** 2))
    c2 = math.cos(math.radians(34.18)) ** 2
    return 1 / (1 + (24 / 36) * x / math.sqrt(3)), c2 / math.sqrt(1 + 0.1468 * sd ** 2) + (1 - c2) / (1 + 1.542 * sd ** 2)


def braids():
    sx = np.array([[0, 1], [1, 0]], complex)
    sy = np.array([[0, -1j], [1j, 0]])
    sz = np.diag([1, -1]).astype(complex)
    I = np.eye(2)
    g = [np.kron(sx, I), np.kron(sy, I), np.kron(sz, sx), np.kron(sz, sy)]
    if m('braid'):
        g[2] = np.kron(I, sx)
    sign = np.allclose(g[2] @ g[1], -1j * np.kron(sx, sx)), np.allclose(g[2] @ g[1], 1j * np.kron(sx, sx))
    B = [(np.eye(4) + g[i + 1] @ g[i]) / math.sqrt(2) for i in range(3)]
    yb = np.allclose(B[0] @ B[1] @ B[0], B[1] @ B[0] @ B[1])
    F = np.array([[1, 1], [1, -1]]) / math.sqrt(2)
    R = np.diag([np.exp(-1j * math.pi / 8), np.exp(3j * math.pi / 8)])
    # a braid of the ising kind: F R F R F R is a pure phase (hexagon in this gauge)
    h = F @ R @ F @ R @ F @ R
    hexa = np.allclose(h, h[0, 0] * np.eye(2))
    return sign, yb, hexa


def three_body():
    left = 18 - 6 - 3 - 1                    # what the paper takes out, as it lists it
    lag = lambda a, b, c: (a * b + b * c + c * a) / (a + b + c) ** 2
    return left, lag(1, 1, 1) < 1 / 27, lag(1, 0.01, 1e-4) < 1 / 27


def weiss(lam, a=200e-9, B=10.0):
    hb, e = 1.054571817e-34, 1.602176634e-19
    kf = math.sqrt(e * B / hb)
    return 2 * hb * kf / (e * a * (lam + 0.25))


# ---------------------------------------------------------------- facts, checks
def facts(slow=True):
    F = {}
    F['P'], F['N'] = shares(PLANCK), shares(NEWEST)
    p = [x / 36 for x in PAPER]
    for k in 'PN':
        s = F[k]
        F[k + 'off'] = dict(ob=off(p[0], s['ob'], s['eb']), oc=off(p[1], s['oc'], s['ec']), ol=off(p[2], s['ol'], s['el']),
                            ratio=off(5.0, s['ratio'], s['er']))
    dm = DESY6['om'][0] - DESY6['ob'][0] - ONU / 0.674 ** 2
    F['Doff'] = (off(p[0], DESY6['ob'][0], DESY6['ob'][1]), off(p[1], dm, 0.0051), off(p[2], 1 - DESY6['om'][0], 0.005))
    F['Dsh'] = (DESY6['ob'][0], dm, 1 - DESY6['om'][0])
    F['when'] = {k: when_share(d['om'][0], d['h'][0]) for k, d in (('P', PLANCK), ('N', NEWEST))}
    F['whenerr'] = [when_share(PLANCK['om'][0] + s * PLANCK['om'][1], 0.6736)[1] for s in (1, -1)]
    F['whenD'] = when_share(0.311, 0.674, w0=DESY6['w0'], wa=DESY6['wa'])
    F['band'] = when_share(0.3153, 0.6736, 2 / 3 - 0.01)[1] - when_share(0.3153, 0.6736, 2 / 3 + 0.01)[1]
    r = F['P']['ratio']
    F['then'] = ((1 / 3) / (1 + r + ONU / 0.02237), (1 / 3) * r / (1 + r + ONU / 0.02237))
    F['past'] = [0.6847 / (0.6847 + 0.3153 * (1 + z) ** 3) for z in (1, 3, 1089)]
    F['T'] = (T(8), split_metric(4, 4), grav_free(8), grav_free(5), grav_free(4), [T(n) for n in (8, 7, 6, 5, 4)])
    F['little'] = little_split(8)
    v = [c for _, c in our_classes()]
    F['classes'] = (sum(v), sorted(subset_sums(v[1:])))
    F['even'] = even_on_plane()
    F['sqtri'] = square_triangles(2000)
    F['strip'] = strip()
    F['E'] = (closure(periodic()), closure([(n, l) for n in range(1, 7) for l in range(6) if l < n]))
    F['He2'] = closure(periodic(2))
    F['chance'] = chance((F['P']['ob'], F['P']['oc'], F['P']['ol']))
    F['chanceN'] = chance((F['N']['ob'], F['N']['oc'], F['N']['ol']))
    F['heat'] = equal_heat()
    F['ell'] = [ell_from_count(n) for n in (2, 10, 24)]
    F['cross'] = {(Z, c): (screened(Z, 18, 4, .2), screened(Z, 18, 3, 0), series(c, 4, DEF[Z, c][0]), series(c, 3, DEF[Z, c][1]))
                  for Z, c in DEF}
    F['back'] = next(Z for Z in range(19, 60) if screened(Z, 18, 3, 0) < screened(Z, 18, 4, .2))
    F['table'] = one_table()
    F['hall'] = [hall(n) for n in (1, 2, 3, 4)]
    F['thick'] = thickness(1.5)
    F['braid'] = braids()
    F['3b'] = three_body()
    F['rooms'] = (rooms(6), rooms(7, 1, .894), rooms(8, .96), rooms(8, .963))
    F['weiss'] = [weiss(l) for l in (1, 2, 3, 4)]
    F['berry'] = (0.04204 / 2.90372, 2 * math.pi * 0.04204 / 2.90372)
    if slow:
        F['he'] = helium()
        F['lf'] = light_field()
    return F


def checks(F):
    P, N, c = F['P'], F['N'], F['chance']
    near = lambda a, b, e: abs(a - b) <= e
    L = [
        ('c1 shares of Planck: 4.93, 26.4, 68.5', near(P['ob'], .0493, .0002) and near(P['oc'], .2645, .0005)),
        ('c2 newest: 4.85, 25.5; with the dark energy and neutrinos they sum to one',
         near(N['ob'], .0485, .0002) and near(N['ob'] + N['oc'] + N['ol'] + ONU / .681 ** 2, 1, .0008)),
        ('c3 ratio 5.36 and 5.25', near(P['ratio'], 5.364, .002) and near(N['ratio'], 5.254, .002)),
        ('c4 five is 4.5 to 6 errors off (Planck), 6 to 8 (newest)', 4.4 < F['Poff']['ratio'][0] < 5 and 6 < F['Noff']['ratio'][0] < F['Noff']['ratio'][1] < 8),
        ('c5 ordinary share 7 to 10 errors off, dark energy 2.5, then 8 to 9',
         7 < F['Poff']['ob'][0] < 7.6 and 9 < F['Poff']['ob'][1] < 9.8 and near(F['Poff']['ol'][0], 2.47, .05) and near(F['Noff']['ol'][0], 8.7, .1)),
        ('c6 two thirds 0.40 Gyr ago (Planck), 0.63 (newest)', near(F['when']['P'][1], .3956, .003) and near(F['when']['N'][1], .629, .004)),
        ('c7 at that date the shares were 5.2 and 28.0', near(F['then'][0], .0521, .0004) and near(F['then'][1], .2797, .001)),
        ('c8 a metric of eight has 36 parts: 10, 16, 10', F['T'][0] == 36 and F['T'][1] == (10, 16, 10)),
        ('c9 free parts 20, 5, 2', F['T'][2:5] == (20, 5, 2)),
        ('c10 the chain of moves 36 28 21 15 10 (667)', F['T'][5] == [36, 28, 21, 15, 10]),
        ('c11 twenty free parts = 1 + 5 + 14', F['little'] == (1, 5, 14) and sum(F['little']) == F['T'][2]),
        ('c12 our shape: the classes sum to 36; neither 2 nor 24 can be made of the other 26',
         F['classes'][0] == 36 and 2 not in F['classes'][1] and 24 not in F['classes'][1]),
        ('c13 the mirrors leave 14 parts on our plane', F['even'] == 14),
        ('c14 36 is square and triangle at once; the next is 1225', F['sqtri'] == [1, 36, 1225]),
        ('c15 strip of two columns: 2, 10, 24; with l < n in them 2, 9, 10; 21 in all',
         [x[0] for x in F['strip']] == [2, 10, 24, 36] and [x[1] for x in F['strip']] == [2, 9, 10, 21]),
        ('c16 E = 36 for the table on the wall, 20 with helium at two, 0 for the 21 subshells', F['E'] == (36, 0) and F['He2'] == 20),
        ('c17 chance: 10 of 600 triples of our own counts land as near, and the paper is the last of them',
         c['own']['n'] == 600 and c['own']['hits'] == 10 and c['own']['rank'] == 10),
        ('c18 some 4 in 10 whole numbers up to 60 have such a split', .35 < c['wholes'][0] / c['wholes'][1] < .45),
        ('c19 one-rule splits: 3 of 35 are as near, 20 = 1 + 5 + 14 among them; 36 = 10 + 16 + 10 is not',
         c['one_rule'][0] == 35 and len(c['one_rule'][1]) == 3 and (1, 5, 14) in [x[0] for x in c['one_rule'][1]]),
        ('c35 5 : 25 : 70 is nearer to the newest data than the paper on all three; to Planck on two',
         all(abs(a) < abs(b) for a, b in zip(rel((1, 5, 14), (N['ob'], N['oc'], N['ol'])), rel(PAPER, (N['ob'], N['oc'], N['ol']))))
         and sum(abs(a) < abs(b) for a, b in zip(rel((1, 5, 14), (P['ob'], P['oc'], P['ol'])), rel(PAPER, (P['ob'], P['oc'], P['ol'])))) == 2),
        ('c20 like shares at one heat would be 15 K; light holds 5e-5', near(F['heat'][1], 15.4, .3) and near(F['heat'][2], 5.4e-5, 2e-6)),
        ('c21 a plain count puts l at 30 to 55 um, over the window', all(28 < x < 57 for x in F['ell'])),
        ('c22 paper: 4s -0.661, 3d -0.056', near(F['cross'][19, 1][0], -.66125, 1e-5) and near(F['cross'][19, 1][1], -.05556, 1e-4)),
        ('c23 series: 3d is under 4s at scandium three, not before; the paper turns only at Z = 29',
         F['cross'][21, 3][3] < F['cross'][21, 3][2] and F['cross'][20, 2][2] < F['cross'][20, 2][3] and F['back'] == 29),
        ('c24 the paper closure holds for one determinant only', F['table'][0] < 1e-12 and F['table'][1] > 1e-3),
        ('c25 gaps: 1.6 to 3.4 times too large; its own mass gives 0.9 to 1.15',
         near(F['hall'][0][0] / .1012, 1.585, .01) and near(F['hall'][3][0] / .027, 3.43, .02) and all(.9 < h[1] / h[2] < 1.16 for h in F['hall'])),
        ('c26 braids: sign slip in the text, the rule itself holds', F['braid'] == ((True, False), True, True)),
        ('c27 three bodies: 8 are left, not 6; the masses decide the triangle', F['3b'] == (8, False, True)),
        ('c28 grating fields 0.649 0.361 0.250 0.191', all(near(a, b, 6e-4) for a, b in zip(F['weiss'], (.649, .361, .250, .191)))),
        ('c29 phase -0.0910 follows from its inputs', near(F['berry'][1], .09097, 1e-4)),
        ('c32 softening of a well 1.5 lengths wide: 0.63 in the text, 0.96 computed', near(F['thick'][0], .634, .001) and near(F['thick'][1], .964, .003)),
        ('c34 like rooms: six give 5 at the most, seven 5.4 with their weights, eight 5.25 to 5.36 if 4 in 100 get out',
         F['rooms'][0] == 5 and near(F['rooms'][1], 5.36, .01) and near(F['rooms'][2], 5.25, .02) and near(F['rooms'][3], 5.36, .02)),
        ('c33 shells to krypton 2, 8, 26: 22.2 for the dark matter, 6 errors off (Planck)',
         near(8 / 36, .2222, 1e-4) and off(8 / 36, P['oc'], P['ec'])[0] > 5),
    ]
    if 'he' in F:
        e, o, w = F['he']
        L += [('c30 helium: energy -2.902, weight outside the best pair 0.008, half of the text\'s 0.0145',
               -2.9035 < e < -2.9010 and near(o, .0080, .0004)),
              ('c31 the light field: w -0.87 now, settles at a share far over two thirds',
               near(F['lf']['w'], -.87, .02) and F['lf']['late'][0] > .8 and near(F['lf']['late'][0], F['lf']['late'][1], .04))]
    return L


MUTANTS = ['no_h2', 'share_half', 'no_1pz', 'metric_minus', 'free_wrong', 'branch', 'classes', 'mirror', 'l_le_n', 'helium', 'loose',
           'heat', 'P_zero', 'he_s_only', 'he_z', 'occ', 'jain', 'braid']


ROWS = [
    # paper's line, claim, the paper's number, what a test gives, verdict, how, where the corpus has better
    ('20-27', 'the three shares of the sky', '5 / 27 / 68', '4.93, 26.4, 68.5 (Planck); 4.85, 25.5, 69.5 (newest)', 'right', 'READ', '-'),
    ('29-45', 'ordinary matter is 2 of 36', '5.56', '4.93: 7 to 9 errors off; newest 4.85: 18 and more', 'wrong as a number', 'computed from READ', '-'),
    ('29-45', 'dark matter is 10 of 36', '27.78', '26.4: 1.9 to 2.7 errors; newest 25.5: 7.5 to 10', 'wrong by the newest', 'computed from READ', '-'),
    ('29-45', 'dark energy is 24 of 36', '66.67', '68.5: 2.5 errors; newest 69.5: 8.7', 'wrong by the newest; right 0.2 to 0.6 Gyr ago', 'computed from READ', '-'),
    ('29-45', 'dark to ordinary is 5', '5', '5.36 +- 0.08 (READ): 4.7 to 5.6 errors; newest 5.25 +- 0.04: 6.2 to 7.4', 'wrong', 'computed from READ', '-'),
    ('37-39', 'light\'s two swings stand for all matter seen', '2', 'light itself holds 0.0054 in 100 today, not 5.6', 'wrong', 'computed', '-'),
    ('41', 'a metric in four dimensions has 10 parts', '10', '10', 'right', 'exact', 'COPIES-667.md, 1'),
    ('42-43', 'those 10 weigh as dark matter', '10 cells', '2 of the 10 are free, 8 are tied down by the law; the tied ones hold no energy of their own', 'wrong as said', 'exact, then known law', 'S/r855 works the field'),
    ('43', 'the 10 don\'t touch light', '-', 'gravity bends light', 'wrong', 'known', '-'),
    ('45-46', '24 is the free room of a string, or of E8', '24', '26 - 2 = 24 for the plain string; E8 has 240 roots and rank 8', 'half right, no link to the sky', 'known', '-'),
    ('42; 113-121', 'the 10 lie off the diagonal, and 4 of them on it', '10; 4 + 6', 'both are said; one table can\'t do both', 'wrong, or two tables are meant', 'exact', '-'),
    ('63-65', 'shells hold 2, then 10, then 24 are left', '2, 10, 24', 'the 10 holds the 2 already, so 26 are left: 2, 8, 26 (krypton)', 'wrong', 'exact', '-'),
    ('86-95', 'pressure of a constant dark energy pushes', 'w = -1', 'right as known; the newest data lean to a moving one, 3.0 errors (READ, 2605.27221)', 'right', 'known; READ', 'LIGHTLAW-665.md'),
    ('130', 'three bodies: 6 + 6 numbers each, 18 in all', '18', '3 + 3 each make 18', 'right sum, wrong parts', 'exact', '-'),
    ('132-135', 'taking out 6, 3 and 1 leaves 6', '6', '18 - 6 - 3 - 1 = 8', 'wrong', 'exact', 'CHAPTER-THREEBODY.md'),
    ('124-128', 'paths don\'t depend on the masses', '-', 'three bodies in a triangle hold only if the sum of mass products is under 1/27 of the whole squared', 'wrong', 'exact (known)', 'CHAPTER-THREEBODY.md; the three-body paper'),
    ('139-141', 'meetings of two bodies can be smoothed over', '-', 'known since 1920 and 1965 for two; not for three at once', 'right, known', 'recalled', 'INPUTS, register 1616'),
    ('153', '18 electrons are half of 36 cells', '1/2', 'the square\'s cells are subshells there, and those hold 182 electrons', 'wrong', 'exact', '-'),
    ('160-182', '4s at potassium', '-0.661', '-0.153 (measured series); -0.148 (the record\'s chain)', 'wrong, 4.3 times too deep', 'computed', 'lowdin/chain, Z = 19'),
    ('174-182', '3d at potassium', '-0.056', '-0.066 (series); -0.058 (chain)', 'near', 'computed', 'lowdin/chain, Z = 19'),
    ('182-184', '4s before 3d at Z = 19', '4s first', '4s first', 'right for another reason', 'computed', 'THE-LOWDIN-SOLUTION; register 1437'),
    ('184', 'the rule 2/10 proves it', 'P = 0.20', 'same rule, same electrons, Z = 21: says 4s; measured 3d. The rule turns at Z = 29, nature at 21', 'wrong', 'computed', 'lowdin/; COORDINATES'),
    ('192', 'subshells with l under n in the square', '15', '21 (15 are the ones not allowed)', 'wrong', 'exact', 'cypher.py; registers 1650, 1651 repeat the 15'),
    ('212-216', 'n and l cost alike, so n + l orders', '-', 'the rule put in by hand; the record: 96 of 106 steps', 'can\'t count as a derivation', 'deduced', 'register 1437; lowdin/'),
    ('218-224', 'at one n + l the smaller n dives deeper', 'smaller l', 'smaller n has the LARGER l there, and dives less', 'wrong; the order is right', 'exact', 'papers/lowdin; register 1414'),
    ('225-226', 'the square gives the whole table', 'all', 'it stops at n = 6: 7s and 7p are missing (Z = 87, 88, 113 to 118)', 'wrong', 'exact', '-'),
    ('268-286', 'a sum rule fixes all of the correlation', '100 in 100', 'that rule holds for a single determinant only, whose correlation is nought', 'wrong, it says the opposite', 'exact, checked', '-'),
    ('352-362', 'helium: 0.0145 of the state has moved', '0.0145', '0.0081 (2s 0.0038, 2p 0.0039; own sum, energy -2.9027)', 'wrong by 1.8', 'computed', '-'),
    ('362-366', 'helium\'s phase falls short by 5.2 degrees', '-0.0910', 'follows from its inputs; but a real state without spin has a phase of 0 or half a turn, and no loop is given', 'wrong', 'exact', '-'),
    ('314-318', 'a closed 14-dimensional room', '14', 'the record: that argument runs backwards', 'wrong', 'register 1615', 'register 1615'),
    ('393-397', 'whole Hall numbers for the three blocks', '1; 2 to 5; 0', 'no law given, one block has four values', 'can\'t be tested', '-', '-'),
    ('418-421', 'jumps along the edge can\'t go back', '-', 'full places are shut by Pauli\'s rule; an empty one is fallen into at once (2p to 1s)', 'wrong', 'known', 'section 12.11.8'),
    ('447-449', 'Hall state 1/3 is 12 of 36', '1/3', 'the state is real; any whole number that 3 divides does it', 'right for another reason', 'exact', 'research/warp-drive/fqh.py'),
    ('451-453', 'Hall state 1/5 is 2 of 10', '1/5', 'another rule than for 1/3 (part to part, not part to whole)', 'right for another reason', 'exact', 'fqh.py'),
    ('469', 'Hall state 2/5', '14.4 cells', 'no whole number of cells', 'wrong', 'exact', 'fqh.py'),
    ('455-463', 'charges e/3, e/5; turns pi/3, pi/5', '-', 'as known', 'right, known', 'recalled', 'fqh.py: 168 quasiparticles'),
    ('495-503', 'light changes l by one', '+-1', 'as known: light carries one unit and flips the mirror sign', 'right for another reason', 'known', 'section 12.11.8: 840 cells; r2-ch13e.py'),
    ('504-507', '2s to 1s takes two pieces of light', '2', 'as known', 'right, known', 'recalled', '-'),
    ('544-563', 'gap at 1/3, "an exact upper bound"', '0.1604', '0.1012 (READ, cond-mat/0202407)', 'wrong by 1.6; not a bound that says much', 'READ', '-'),
    ('636-645', 'gaps at 2/5, 3/7, 4/9', '0.124, 0.105, 0.093', '0.050, 0.035, 0.027', 'wrong by 2.5 to 3.4', 'READ', '-'),
    ('744-761', 'mass at one half, 3.6', '3.6', 'its own mass gives gaps 0.093, 0.056, 0.040, 0.031: within 8 to 14 in 100 of the computed; it clashes with the gaps above', 'near, by a number and not by a law', 'computed', '-'),
    ('586-613', 'a thick layer softens the gap', '0.634 at 1.5', '0.964 for a hard well that wide', 'right in kind, wrong in size', 'computed from READ', '-'),
    ('614-617', 'fits experiment "without fitting"', '0.05 to 0.07', 'a loss of 0.04 is put in by hand', 'wrong', 'deduced', '-'),
    ('727-742', 'at one half the Fermi number is one over the length', '1', 'as known', 'right, known', 'exact', '-'),
    ('789-794', 'grating fields', '0.649, 0.361, 0.250, 0.191 T', '0.649, 0.361, 0.250, 0.191', 'right, known', 'computed', '-'),
    ('832-847', '2/3 is weaker than 1/3 by 3/10 per mixing', '6.4 in 100', 'follows from the 0.30 put in', 'can\'t be tested', 'computed', '-'),
    ('850-960', 'pairs at 5/2; braids', '-', 'the braid rule holds; one product has a wrong sign (line 939)', 'right, known; a slip', 'exact, checked', 'readrezayi.py: 363 primaries'),
    ('966-1026', 'room grows as the root of 2 to the N', '-', 'as known', 'right, known', 'recalled', 'readrezayi.py'),
    ('1028-1105', 'cleaning magic states: 35 e^3', '0.00028', '0.00028', 'right, known', 'computed', '-'),
    ('1107-1155', 'the F and R tables of the Ising kind', '-', 'they fit one another (checked)', 'right, known', 'exact, checked', 'readrezayi.py'),
    ('1157-1379', 'interferometers, heat, edges', '-', 'textbook matter, no use of the 36 cells', 'right in the main, known; not checked line by line', 'recalled', '-'),
]


def write_tsv():
    with open(os.path.join(HERE, 'CELLS36-856.tsv'), 'w') as f:
        f.write('n\tline in the text\tclaim\tits number\twhat a test gives\tverdict\thow\twhere the corpus has better\n')
        for i, r in enumerate(ROWS, 1):
            f.write('\t'.join([str(i)] + list(r)) + '\n')
    v = {}
    for r in ROWS:
        k = 'near' if r[4].startswith('near') else 'right for another reason' if 'another reason' in r[4] else \
            "can't" if r[4].startswith("can't") else 'wrong' if r[4].startswith('wrong') or 'wrong' in r[4] else 'right'
        v[k] = v.get(k, 0) + 1
    print(len(ROWS), 'rows', v)


def main():
    global MUT
    if '--tsv' in sys.argv:
        write_tsv()
        return 0
    if '--mutants' in sys.argv:
        ok = 0
        for x in MUTANTS:
            MUT = x
            F = facts(slow=False)
            if x.startswith('he_'):
                F['he'], F['lf'] = helium(), dict(w=-.87, late=(.9, .9))
            bad = [n.split()[0] for n, v in checks(F) if not v]
            ok += bool(bad)
            print(f"{x:14s} {'caught by ' + ', '.join(bad) if bad else 'NOT CAUGHT'}")
        MUT = None
        print(f'{ok} of {len(MUTANTS)} broken copies caught')
        return 0 if ok == len(MUTANTS) else 1
    F = facts()
    if '--selftest' in sys.argv:
        L = checks(F)
        for n, v in L:
            print('ok  ' if v else 'FAIL', n)
        print(f'{sum(v for _, v in L)} of {len(L)}')
        return 0 if all(v for _, v in L) else 1
    for k, v in F.items():
        print(k, v)
    return 0


if __name__ == '__main__':
    sys.exit(main())
