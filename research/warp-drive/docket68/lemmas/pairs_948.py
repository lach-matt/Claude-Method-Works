#!/usr/bin/env python3
"""pairs_948.py: the list of merged pairs, fitted with a copy of itself at weights times 1/R (item 948).  Own code,
numpy and scipy only.
Reads pairs_in_948.npz (made from public files) and pairs_948.json (what takes long: by --run, and by work/real2.py,
bent.py, settle.py, grow.py, vt.py).
  --selftest  --mutants  --words  --run PART
Words: a list is binned in cells of 1/20 in ln m1 and ln m2; lf is ln f, the shape; a the amount of a copy; k the
shift, R = exp(-k/20); T twice the gain in ln L."""
import sys, os, json, time, math, re, glob
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.linalg import cho_factor, cho_solve
from scipy.special import ndtr, ndtri
HERE = os.path.dirname(os.path.abspath(__file__)); STEP, NB, K0 = .05, 116, 3.0; X = (np.arange(NB) + .5) * STEP
J1, J2 = np.meshgrid(np.arange(NB), np.arange(NB), indexing='ij'); UP = J1 >= J2; HEAVY = X[J2] >= math.log(5.)
C, H0, OM = 299792.458, 67.9, .3065
_z = np.concatenate([[0], np.geomspace(1e-5, 8,
    6000)]); _E = np.sqrt(OM * (1 + _z)**3 + 1 - OM); _DC = cumulative_trapezoid(C / H0 / _E, _z,
        initial=0); _DL = _DC * (1 + _z)
zof = lambda d: np.interp(d, _DL, _z)
def dv(z): return 4 * np.pi * np.interp(z, _z, _DC)**2 * C / H0 / np.sqrt(OM * (1 + z)**3 + 1 - OM) / 1e9
def dldz(z): return np.interp(z, _z, _DC) + (1 + z) * C / H0 / np.sqrt(OM * (1 + z)**3 + 1 - OM)
def pix(m1, m2):
    a, b = (np.clip(np.floor(np.log(np.maximum(m, 1.0001)) / STEP).astype(int), 0, NB - 1) for m in (m1,
        m2)); return a * NB + b
IN = np.load(os.path.join(HERE, 'pairs_in_948.npz')) if os.path.exists(os.path.join(HERE, 'pairs_in_948.npz')) else None
# ---------------------------------------------------------------- the two shapes of our own list, ln f at each weight
KN = np.arange(40) * .15
B = np.array([np.interp(X, KN, np.eye(40)[k]) for k in range(40)]).T
D2 = np.diff(np.eye(40), 2, axis=0)
class Free:
    """a chain of straight bits, pulled to smoothness with strength tau"""
    def __init__(s, tau): s.tau = tau; s.n = 40; s.P = D2.T @ D2 / tau**2
    def start(s): return np.interp(KN, np.log([1, 1.4, 5, 10, 30, 60, 100, 300]), [2, 2, 0, 1, -.5, -3, -5, -9.])
    def f(s, p): return B @ p, B
    def pull(s, p): g = s.P @ p; return .5 * p @ g, g, s.P
class Twice:
    """two free chains, one for the heavier of a pair and one for the lighter: pairs need not be drawn from one list
    (a check, added after the first fits)"""
    def __init__(s, tau): s.n = 80; P = D2.T @ D2 / tau**2; E = np.eye(40); s.P = np.block([[P, 0 * P], [0 * P,
        P]]) + 1e-2 * np.block([[E, -E], [-E, E]])
    def start(s): q = Free(1.).start(); return np.concatenate([q, q])
    def f(s, p): Z = 0 * B; return np.concatenate([B @ p[:40], B @ p[40:]]), np.block([[B, Z], [Z, B]])
    def pull(s, p): g = s.P @ p; return .5 * p @ g, g, s.P
HUMPS = 3
class Peaks:
    """dead stars (one hump), a slope with a break and a soft foot, three humps"""
    mid = np.array([2., math.log(1.4), math.log(.2), 1., 1., 3., math.log(35.), math.log(5.)] + [1., math.log(10.),
        math.log(.12), -.5, math.log(20.), math.log(.15), 0., math.log(34.), math.log(.15)])
    wid = np.array([4., .25, .5, 4., 3., 3., .5, .5] + [4., .2, .5, 4., .25, .5, 4., .2, .5])
    def __init__(s): s.n = len(s.mid)
    def start(s): return s.mid.copy()
    def _f(s, p):
        hump = lambda a, m, w: np.exp(np.clip(a - .5 * ((X - m) / math.exp(w))**2, -60, 60))
        y = X - p[6]; soft = .1 * np.logaddexp(0,
            y / .1); sl = p[3] - p[4] * (X - math.log(10.)) - (p[5] - p[4]) * soft - np.logaddexp(0, -(X - p[7]) / .08)
        t = hump(*p[:3]) + np.exp(np.clip(sl, -60, 60)) + 1e-12
        for k in range(HUMPS): t = t + hump(*p[8 + 3 * k:11 + 3 * k])
        return np.log(t)
    def f(s, p):
        l = s._f(p); J = np.empty((NB, s.n))
        for k in range(s.n): q = p.copy(); q[k] += 1e-5; J[:, k] = (s._f(q) - l) / 1e-5
        return l, J
    def pull(s, p): d = (p - s.mid) / s.wid; return .5 * d @ d, d / s.wid, np.diag(s.wid**-2.)
# ---------------------------------------------------------------- how well a list fits
class Lis:
    """a list of pairs in cells: pair i, cell k, weight w, middle and spread of ln(1+z) there"""
    def __init__(s, I, K, W, L1, L2,
        n): s.I, s.K, s.W, s.L1, s.L2, s.n = I.astype(np.int64), K.astype(np.int64), W, L1.astype(float), L2.astype(
            float), n
def real(drop=None):
    I, n = IN['I'], len(IN['name']); g = np.ones(len(I), bool)
    if drop is not None: g = I != drop
    J = I[g].copy()
    if drop is not None: J[J > drop] -= 1; n -= 1
    return Lis(J, IN['K'][g], IN['W'][g], IN['L1'][g], IN['L2'][g], n)
# powers of m2/m1: one under and one over 5 Suns; or (a check, added later) one for all and a bend
QL = -STEP * (J1 - J2); PAIRING = dict(split=(QL * ~HEAVY, QL * HEAVY), bent=(QL, -QL**2))
class Fit:
    """our own list, and copies of it moved up by s cells (R = exp(-STEP s)); amounts a = M alpha, alpha >= 0; growth
    of copies: None = ours, or a number"""
    def __init__(s, lis, shape, shifts=(), M=None, grow=None, V=None, foot=0, cap=NB, pair='split'):
        s.q1, s.q2 = PAIRING[pair]
        s.l, s.sh, s.shifts, s.grow = lis, shape, list(shifts), grow; s.M = np.eye(len(
            s.shifts)) if M is None else np.asarray(M, float).reshape(len(s.shifts), -1)
        # the reach that goes with the list
        s.V, s.v1, s.v2 = (lis.V if hasattr(lis, 'V') else [IN[q].reshape(NB, NB).astype(float) for q in ('V', 'VL1',
            'VL2')]) if V is None else V
        j1, j2 = lis.K // NB, lis.K % NB; s.c = []
        for h in [0] + s.shifts:
            # a copy may be cut to a part of our list (cells of our own weights)
            lo, hi = (foot, cap) if len(s.c) else (0, NB)
            g = (j1 - h >= 0) & (j2 - h >= lo) & (j1 - h < hi) & (j2 - h < NB); v, a, b = (np.zeros((NB,
                NB)) for _ in range(3))
            o = slice(max(0, -h), NB - max(0, h)); t = slice(max(0, h), NB - max(0, -h)); v[o, o], a[o, o], b[o,
                o] = s.V[t, t], s.v1[t, t], s.v2[t, t]; v[:, :lo] = 0; v[hi:] = 0
            s.c.append(dict(I=lis.I[g], k=(j1[g] - h) * NB + j2[g] - h, a=j1[g] - h, b=j2[g] - h, w=lis.W[g],
                l1=lis.L1[g], l2=lis.L2[g], V=v, v1=a, v2=b))
        s.np = shape.n; s.na = s.M.shape[1]; s.nt = s.np + 3 + s.na
    # a push on the amounts, to find the most a crowd may weigh
    lin = None
    def go(s, p, deep=True):
        """ln L less the pull, its slope and its bend; p = shape, b under and over 5 Suns, growth, alpha"""
        q, b1, b2, kap, al = p[:s.np], p[s.np], p[s.np + 1], p[s.np + 2], p[s.np
            + 3:]; lf, J = s.sh.f(q); n = s.l.n; NN = 2 * NB
        if len(lf) == NB: lf = np.concatenate([lf, lf]); J = np.vstack([J, J])
        S = np.where(UP, np.exp(np.clip(lf[:NB, None] + lf[None, NB:] + b1 * s.q1 + b2 * s.q2, -80, 60)),
            0); Sr = S.ravel(); amp = np.concatenate([[1.], s.M @ al])
        E = np.zeros(n); tot = 0; keep = []
        for c, A in zip(s.c, amp):
            kc = kap if (c is s.c[0] or s.grow is None) else s.grow; d = kc - K0
            w = c['w'] * np.exp(d * c['l1'] + .5 * d * d * c['l2']) * Sr[c['k']]; v = c['V'] * np.exp(d * c['v1']
                + .5 * d * d * c['v2']) * S
            e = np.bincount(c['I'], w, n); E += A * e; T = v.sum(); tot += A * T; keep.append((w, v, e, T, d))
        E = np.maximum(E, 1e-300); pl, pg, pH = s.sh.pull(q); bp = np.array([b1 - 1,
            b2 - 1]) / 9; L = np.log(E).sum() - tot - pl - .5 * (b1 - 1)**2 / 9 - .5 * (b2 - 1)**2 / 9 - .5 * (kap
                - 3)**2 / 9 + (0 if s.lin is None else s.lin @ al)
        if not deep: return L
        m = NN + 3 + s.na; G = np.zeros((n, m)); H = np.zeros((m, m)); gr = np.zeros(m)
        for ci, (c, A, (w, v, e, T, d)) in enumerate(zip(s.c, amp, keep)):
            own = ci == 0 or s.grow is None; pr = w / E[c['I']]; zz = c['l1'] + d * c['l2']; Pk = np.bincount(c['k'],
                pr, NB * NB).reshape(NB, NB); g = np.zeros((n, NN + 3))
            g[:, :NB] = np.bincount(c['I'] * NB + c['a'], pr, n * NB).reshape(n, NB); g[:,
                NB:NN] = np.bincount(c['I'] * NB + c['b'], pr, n * NB).reshape(n, NB)
            for i, y in ((NN, s.q1), (NN + 1, s.q2)): g[:, i] = np.bincount(c['I'], pr * y.ravel()[c['k']], n)
            if own: g[:, NN + 2] = np.bincount(c['I'], pr * zz, n); Pz = np.bincount(c['k'], pr * zz,
                NB * NB).reshape(NB, NB); Pzz = np.bincount(c['k'], pr * (zz * zz + c['l2']), NB * NB).reshape(NB, NB)
            zv = c['v1'] + d * c['v2']; Mk = v - Pk; q1, q2 = s.q1, s.q2; rs = lambda y: np.concatenate([y.sum(1),
                y.sum(0)]); h = np.zeros((NN + 3, NN + 3)); sl = np.zeros(NN + 3)
            h[:NN, :NN] = np.diag(rs(Mk)); h[:NB, NB:NN] = Mk; h[NB:NN, :NB] = Mk.T; sl[:NN] = -rs(Mk); cols = [(NN,
                q1), (NN + 1, q2)]
            for i, y in cols:
                h[:NN, i] = h[i, :NN] = rs(Mk * y); sl[i] = -(Mk * y).sum()
                for k, yy in cols: h[i, k] = (Mk * y * yy).sum()
            if own:
                Mz = v * zv - Pz; h[:NN, NN + 2] = h[NN + 2, :NN] = rs(Mz); sl[NN + 2] = -Mz.sum(); h[NN + 2,
                    NN + 2] = (v * (zv * zv + c['v2'])).sum() - Pzz.sum()
                for i, y in cols: h[i, NN + 2] = h[NN + 2, i] = (Mz * y).sum()
            G[:, :NN + 3] += A * g; H[:NN + 3, :NN + 3] += A * h; gr[:NN + 3] += A * sl
            if ci:
                r = s.M[ci - 1]; G[:, NN + 3:] += np.outer(e / E,
                    r); gr[NN + 3:] += r * ((e / E).sum() - T); H[:NN + 3, NN + 3:] += np.outer(-sl, r); H[NN + 3:,
                        :NN + 3] += np.outer(r, -sl)
        H += G.T @ G; F = np.zeros((m, s.nt)); F[:NN, :s.np] = J; F[NN:,
            s.np:] = np.eye(m - NN); g = F.T @ gr; h = F.T @ H @ F
        g[s.np + 3:] += 0 if s.lin is None else s.lin; g[:s.np] -= pg; h[:s.np,
            :s.np] += pH; i = s.np; g[i:i + 2] -= bp; h[i, i] += 1 / 9; h[i + 1,
                i + 1] += 1 / 9; g[i + 2] -= (kap - 3) / 9; h[i + 2, i + 2] += 1 / 9
        return L, g, h, amp, E, tot
    def best(s, p0=None, hold=None, it=60, tol=1e-4):
        """climbs to the top; hold = {index of alpha: value} keeps an amount fixed"""
        p = np.concatenate([s.sh.start(), [0., 1.5, 3.], np.full(s.na, .02)]) if p0 is None else np.array(p0,
            float); fix = np.zeros(s.nt, bool); ia = s.np + 3
        for k, v in (hold or {}).items(): p[ia + k] = v; fix[ia + k] = True
        L, g, h = s.go(p)[:3]; mu = 0.
        for _ in range(it):
            off = fix.copy(); off[ia:] |= (p[ia:] <= 0) & (g[ia:] <= 0); f = np.flatnonzero(~off); hh = h[np.ix_(f,
                f)]; dg = np.abs(np.diag(hh)) + 1e-3
            while True:
                try: cf = cho_factor(hh + np.diag(mu * dg)); break
                except np.linalg.LinAlgError: mu = max(2 * mu, 1e-3)
            st = cho_solve(cf, g[f]); dec = g[f] @ st
            if dec < tol: break
            t = min(1., 3. / max(np.abs(st[f < ia]).max(), 1e-9)) if (f < ia).any() else 1.; ok = False
            for _b in range(12):
                q = p.copy(); q[f] += t * st; q[ia:] = np.maximum(q[ia:], 0); Ln = s.go(q, False)
                if Ln > L - 1e-9: ok = True; break
                t *= .4
            if not ok:
                if mu > 1e4: break
                mu = max(10 * mu, 1e-2); continue
            mu *= .2 if t > .9 else 1; mu = mu if mu > 1e-6 else 0; p = q; L, g, h = s.go(p)[:3]
        s.p, s.L, s.H = p, L, h; return L
# ---------------------------------------------------------------- made-up lists, thrown through the real reach
def world(shape, p, copies=(), kap=None, gkap=None):
    """pairs per cell of (ln m1, ln m2), ours and each copy (shift, amount); p as in Fit"""
    q = p[:shape.n]; b1, b2 = p[shape.n], p[shape.n + 1]; lf = shape.f(q)[0]; S = np.where(UP, np.exp(np.clip(lf[:NB,
        None] + lf[None, -NB:] - STEP * (J1 - J2) * np.where(HEAVY, b2, b1), -80, 60)), 0); out = [S]
    for h, a in copies:
        T = np.zeros((NB, NB)); o = slice(max(0, -h), NB - max(0, h)); t = slice(max(0, h), NB - max(0, -h)); T[t,
            t] = a * S[o, o]; out.append(T)
    return out
_SM = None
def widths():
    """for each real pair: middle chirp weight (seen), distance, and how well chirp weight, lopsidedness and distance
    are known"""
    global _SM
    if _SM is None: s = IN['sm']; _SM = np.c_[s[:, 1], s[:, 7], np.maximum(s[:, 21], 2e-3), np.clip(s[:, 22], .03,
        1.), np.clip(s[:, 23], .03, .8)]
    return _SM
# a made-up set of ears: what is heard is settled by the loudness as recorded, and the same loudness is then the datum
# (so nothing is counted twice)
SENS, EARS, TIME = 1.0, 10., 1.3
_f = np.geomspace(20, 2048,
    700); _x = _f / 215.; _NO = 1e-49 * (_x**-4.14 - 5 * _x**-2 + 111 * (1 - _x**2 + _x**4 / 2) / (1 + _x**2
        / 2)); TSUN, CM = 4.925491e-6, 299792.458 / 3.0857e19
def loud1(M, eta):
    """loudness at 1 Mpc, best placed: total weight as seen; a standard rough waveform and noise curve"""
    k = math.pi * M * TSUN; fm, fr, s, fc = ((a * eta**2 + b * eta + q) / k for a, b, q in ((.2974, .04481, .09556),
        (.59411, .089794, .19111), (.50801, .077515, .022369), (.84845, .12828, .27299)))
    A = np.where(_f < fm, (_f / fm)**(-7 / 6), np.where(_f < fr, (_f / fm)**(-2 / 3),
        (fr / fm)**(-2 / 3) * (s * s / 4) / ((_f - fr)**2 + s * s / 4)))
    A = np.where(_f < fc, A, 0) * (M * TSUN)**(5 / 6) * fm**(-7 / 6) / math.pi**(2 / 3) * math.sqrt(5 * eta / 24) * CM
    return 2 * math.sqrt(np.trapezoid(A * A / _NO, _f))
_GM, _GQ = np.linspace(.6, 8.2, 77), np.linspace(-5.8, 0, 24); _GL = np.log(np.maximum(np.array([[loud1(math.exp(m),
    math.exp(q) / (1 + math.exp(q))**2) for q in _GQ] for m in _GM]), 1e-6))
def loud(m1, m2):
    """the same, read off a table; m1, m2 as seen"""
    u = np.clip((np.log(m1 + m2) - _GM[0]) / (_GM[1] - _GM[0]), 0,
        75.999); v = np.clip((np.log(m2 / m1) - _GQ[0]) / (_GQ[1] - _GQ[0]), 0,
            22.999); i, j = u.astype(int), v.astype(int); u, v = u - i, v - j
    return np.exp(_GL[i, j] * (1 - u) * (1 - v) + _GL[i + 1, j] * u * (1 - v) + _GL[i,
        j + 1] * (1 - u) * v + _GL[i + 1, j + 1] * u * v) * SENS
def _look(n=200000):
    r = np.random.default_rng(0); c = r.uniform(-1, 1, n); p = r.uniform(0, 2 * math.pi, n); s = r.uniform(0, math.pi,
        n); i = r.uniform(-1, 1, n)
    a = .5 * (1 + c * c) * np.cos(2 * p) * np.cos(2 * s) - c * np.sin(2 * p) * np.sin(2 * s); b = .5 * (1 + c
        * c) * np.cos(2 * p) * np.sin(2 * s) + c * np.sin(2 * p) * np.cos(2 * s)
    return np.sqrt(a * a * (1 + i * i)**2 / 4 + b * b * i * i)
LOOK = _look(); _LIB = None
def library(N=9000000, seed=11):
    """made-up signals, the heard ones kept: weights, distance, loudness as recorded; and the reach in cells that
    goes with them"""
    global _LIB
    if _LIB is None:
        r = np.random.default_rng(seed); l1 = 5.8 * np.sqrt(r.uniform(size=N)); l2 = l1 * r.uniform(
            size=N); m1, m2 = np.exp(l1), np.exp(l2); zg = np.geomspace(1e-3, 6, 60); far = np.zeros(N)
        gm = np.arange(0, 5.81, .2); T = np.zeros((len(gm), len(gm)))
        for i, a in enumerate(gm):
            for j, b in enumerate(gm[:i + 1]): q = loud(np.exp(a) * (1 + zg), np.exp(b) * (1 + zg)) / np.interp(zg,
                _z, _DL); T[i, j] = zg[np.flatnonzero(q > EARS - 4)[-1]] if (q > EARS - 4).any() else 1e-3
            T[i, i + 1:] = T[i, i]
        i, j = np.minimum((l1 / .2).astype(int), len(gm) - 2), np.minimum((l2 / .2).astype(int),
            len(gm) - 2); far = np.maximum(np.maximum(T[i, j], T[i + 1, j]), np.maximum(T[i, np.minimum(j + 1, i)],
                T[i + 1, j + 1])) * 1.1 + 2e-3
        z = far * r.uniform(size=N)**(1 / 3); D = np.interp(z, _z, _DL); rho = r.choice(LOOK, N) * loud(m1 * (1 + z),
            m2 * (1 + z)) / D + r.normal(size=N); g = rho > EARS
        p = 2 / 5.8**2 * 3 * z**2 / far**3; w = TIME * (1 + z)**(K0 - 1) * dv(z) / p / N; m1, m2, z, w, rho = (x[g]
            for x in (m1, m2, z, w, rho)); k = pix(m1, m2); l = np.log1p(z); V = np.bincount(k, w,
                NB * NB); a = np.bincount(k, w * l, NB * NB); b = np.bincount(k, w * l * l,
                    NB * NB); h = V > 0; a[h] /= V[h]; b[h] = np.maximum(b[h] / V[h] - a[h]**2, 0)
        _LIB = dict(m1=m1, m2=m2, z=z, w=w, rho=rho, k=k, l=l, V=[x.reshape(NB, NB) for x in (V, a, b)])
    return _LIB
def madeup(rng, S, kaps, n=None, ns=300):
    """a list drawn from the cells S (a list: ours, copies), each with its growth; chirp weight and lopsidedness
    blurred as in the real pair nearest in chirp weight and distance, distance by loudness and unknown tilt"""
    Q = library(); m1, m2, z, w, k, l = (Q[q] for q in ('m1', 'm2', 'z', 'w', 'k',
        'l')); d = sum(w * s.ravel()[k] * np.exp((kp - K0) * l) for s, kp in zip(S, kaps)); N = d.sum()
    n = rng.poisson(N) if n is None else n; j = rng.choice(len(d), n,
        p=d / N); m1, m2, z, rho = m1[j], m2[j], z[j], Q['rho'][j]
    mc = np.log((m1 * m2)**.6 / (m1 + m2)**.2 * (1 + z)); lq = np.log(m2 / m1); D = np.log(np.interp(z, _z,
        _DL)); T = widths()
    near = np.argmin(((mc[:, None] - T[None, :, 0]) / .15)**2 + ((D[:, None] - T[None, :, 1]) / .4)**2,
        1); s1, s2 = T[near, 2], T[near, 3]
    o1, o2 = mc + s1 * rng.normal(size=n), lq + s2 * rng.normal(size=n); c = o1[:, None] + s1[:,
        None] * rng.normal(size=(n, ns)); top = ndtr(-o2 / s2)[:, None]; q = np.clip(o2[:, None] + s2[:,
            None] * ndtri(np.maximum(top * rng.uniform(size=(n, ns)), 1e-12)), -5.7, -1e-6)
    r = np.maximum(rho[:, None] + rng.normal(size=(n, ns)),
        .5); a = np.exp(c + .2 * np.log1p(np.exp(q)) - .6 * q); dd = rng.choice(LOOK, (n, ns)) * loud(a,
            a * np.exp(q)) / r; zz = zof(np.clip(dd, 1e-3, 5e4)); M1 = a / (1 + zz); M2 = M1 * np.exp(q)
    ww = (1 + zz)**(K0 - 1) * dv(zz) * dd / r / dldz(zz) / ns; I = np.repeat(np.arange(n),
        ns); key = I * NB * NB + pix(M1, M2).ravel(); u, inv = np.unique(key, return_inverse=True)
    lz = np.log1p(zz).ravel(); W = np.bincount(inv, ww.ravel()) + 1e-300; a = np.bincount(inv,
        ww.ravel() * lz) / W; b = np.maximum(np.bincount(inv, ww.ravel() * lz * lz) / W - a * a, 0)
    L = Lis(u // (NB * NB), u % (NB * NB), W, a, b, n); L.V = Q['V']; return L, (m1, m2, z)
# ---------------------------------------------------------------- what is run on a list
SH = [k for k in range(60, -23, -1) if k != 0]; Rof = lambda k: math.exp(-STEP * k)
def starts(sh, base, k, modes=(0, 1, 2)):
    """places to start climbing from: our list as fitted; and our list with its heavy end cut, for the copy to fill"""
    out = []
    for m in modes:
        p = base.p[:sh.n + 3].copy()
        if m and sh.n % 40 == 0:
            c = STEP * abs(k) * (.6 + .25
                * m) + math.log(10.) if k > 0 else math.log(10.) + .35 * m; cut = np.where(KN > c,
                    np.minimum((KN - c) * 4, 3.), 0); p[:sh.n] -= np.tile(cut, sh.n // 40)
        elif m: p[14] -= 5; p[5] += 1; p[11] -= 5 * (m == 2)
        out.append(p)
    return out
def gain(lis, sh, base, k, grow=None, M=None, amounts=((0, .02), (0, .15), (1, .1), (2, .1)), **kw):
    """T(R) = twice the gain by a copy at shift k (or several), each with its best amount"""
    ks = [k] if np.ndim(k) == 0 else list(k); F = Fit(lis, sh, ks, M, grow, **kw); P = starts(sh, base,
        ks[0]); best = None
    for m, a in amounts:
        L = F.best(np.concatenate([P[m], np.full(F.na, a / F.na)]))
        if best is None or L > best[0] + 1e-6: best = (L, F.p.copy())
    F.best(best[1]); return max(2 * (F.L - base.L), 0.), F
def held(lis, sh, base, k, a, grow=None, modes=(0, 1, 2), **kw):
    """as gain, with the amount held at a: the best over all starts"""
    F = Fit(lis, sh, [k], None, grow, **kw); best = None
    for p in starts(sh, base, k, modes):
        L = F.best(np.concatenate([p, [a]]), {0: a})
        if best is None or L > best[0]: best = (L, F.p.copy())
    F.p = best[1]; F.L = best[0]; return 2 * (best[0] - base.L), F
# ln L may fall so far: the true amount then lies under the limit in 92 to 96 of 100 made-up lists (1.35 gives 88 to 92)
DROP = 2.0
def bound(F, i=0, drop=DROP):
    """the amount where ln L has fallen by drop from its best, one side, all else fitted anew"""
    ia = F.sh.n + 3 + i; top, p, a0 = F.L, F.p.copy(), F.p[ia]; lo, hi, plo = a0, None, p; step = max(1
        / math.sqrt(max(F.H[ia, ia], 1e-9)), .02 * a0, 1e-6) * 2; a = a0 + step; G = Fit(F.l, F.sh, F.shifts, F.M,
            F.grow); G.q1, G.q2 = F.q1, F.q2; G.c = F.c; G.V = F.V; fl, fh = 0., None
    for _ in range(40):
        G.best(plo, {i: a}); f = top - G.L
        if f < drop: lo, fl, plo = a, f, G.p.copy(); a = a0 + (a - a0) * 2 if hi is None else None
        else: hi, fh = a, f; a = None
        if hi is not None:
            if hi - lo < .02 * hi: break
            t = (drop - fl) / (fh - fl); a = lo + (hi - lo) * min(max(math.sqrt(t) if lo == a0 else t, .1), .9)
        if a > 1e6: return float('inf')
    return lo + (hi - lo) * (drop - fl) / (fh - fl)
def load():
    f = os.path.join(HERE, 'pairs_948.json'); return json.load(open(f)) if os.path.exists(f) else {}
def save(d): json.dump(d, open(os.path.join(HERE, 'pairs_948.json'), 'w'), indent=0, separators=(',', ':'))
COARSE = [k for k in range(60, -23, -2) if abs(k) >= 4]
def scan(lis, sh, ks=COARSE, amounts=((0, .05), (1, .1)), grow=None):
    b = Fit(lis, sh); b.best(); return b, [(k,) + (lambda q: (q[0], float(q[1].p[-1])))(gain(lis, sh, b, k, grow,
        None, amounts)) for k in ks]
# ---------------------------------------------------------------- what takes long, part by part (python3 pairs_948.py
# --run PART [seconds]); saved in pairs_948.json
def ends():
    """our own list as fitted, both shapes"""
    l = real(); F, P = Free(1.), Peaks(); bF, bP = Fit(l, F), Fit(l, P); bF.best(); bP.best(); return l, F, P, bF, bP
def humps(P, bP, rng):
    """a shape like ours but with its three humps strewn at random places from 7 to 70 Suns (heights over the slope
    and widths kept)"""
    p = bP.p.copy(); m = np.sort(rng.uniform(math.log(7), math.log(70), 3)); base = P._f(np.concatenate([p[:8],
        np.tile([-50, 1, 0], 3)])); rng.shuffle(m)
    for i in range(3): old = p[9 + 3 * i]; p[8 + 3 * i] += np.interp(m[i], X, base) - np.interp(old, X,
        base); p[9 + 3 * i] = m[i]
    return p
def two(L, sh): b, r = scan(L, sh); return [float(b.L)] + [[k, round(float(T), 2), round(a, 5)] for k, T, a in r]
def cover(L, sh, k, a, grow=None):
    B = Fit(L, sh); B.best(); T, G = gain(L, sh, B, k, grow); return [round(float(x), 3) for x in (T, G.p[-1] / a,
        held(L, sh, B, k, a, grow)[0])]
def one(part, i, E):
    """the i-th made-up list of a set"""
    l, F, P, bF, bP = E; rng = np.random.default_rng([dict(empty=1, copy=2, hump35=3, strewn=4, hump35even=5, any=6,
        cutempty=1, cutstrewn=4, half=7)[part], i]); kp = bF.p[42]
    if part == 'empty': b = (bF, bP)[i % 2]; L, _ = madeup(rng, world(b.sh, b.p), [b.p[b.sh.n + 2]],
        303); return dict(F=two(L, F), P=two(L, P) if i < 40 else None)
    if part == 'strewn': p = humps(P, bP, rng); L, _ = madeup(rng, world(P, p), [p[P.n + 2]],
        303); return dict(m=np.exp(p[[9, 12, 15]]).round(1).tolist(), F=two(L, F))
    # empty lists (ours as fitted): can a good part of the list be theirs, not grown?  T at amount 0.08 for every R
    # from 0.18 to 0.61
    if part == 'half':
        L, _ = madeup(rng, world(F, bF.p), [kp], 303); B = Fit(L, F); B.best(); return [round(float(held(L, F, B, k,
            .08, 0., modes=(0, 2))[0]), 1) for k in range(10, 35)]
    # the same lists as empty and strewn; only holes of 2.5 to 22 Suns copied, best T over R 0.17 to 0.55
    if part[:3] == 'cut':
        b = (bF, bP)[i % 2] if part == 'cutempty' else bP; p = b.p if part == 'cutempty' else humps(P, bP,
            rng); L, _ = madeup(rng, world(b.sh, p), [p[b.sh.n + 2]], 303); B = Fit(L,
                F); B.best(); r = [(round(float(gain(L, F, B, k, None, None, ((0, .05), (1, .1)), foot=18,
                    cap=62)[0]), 2), k) for k in range(12, 37, 2)]; return list(max(r))
    if part == 'copy':
        R, W = (.2, .3, .5, 2.)[i % 4], (.03, .1, .2, .4,
            1.)[i // 4 % 5]; k = round(-math.log(R) / STEP); a = W * Rof(k); L, _ = madeup(rng, world(F, bF.p, [(k,
                a)]), [kp] * 2, 303); return dict(R=R, k=k, W=W, a=a, F=two(L, F), Ft=cover(L, F, k, a), Pt=cover(L,
                    P, k, a))
    if part == 'any': k = int(rng.choice([q for q in range(-22,
        61) if abs(q) >= 4])); W = float(np.exp(rng.uniform(math.log(.01), 0))); a = W * Rof(k); L, _ = madeup(rng,
            world(F, bF.p, [(k, a)]), [kp] * 2, 303); return [k, W] + cover(L, F, k, a)
    k, a, g = (24, .08, None) if part == 'hump35' else (25, .1, 0.); G = held(l, F, bF, k, a,
        g)[1]; L, _ = madeup(rng, world(F, G.p, [(k, a)]), [G.p[42], G.p[42] if g is None else g], 303); r = {}
    for nm, sh in (('F', F), ('P', P)): B = Fit(L, sh); B.best(); r[nm] = [round(float(x), 2) for x in [gain(L, sh, B,
        k, g)[0]] + [held(L, sh, B, k, x, g)[0] for x in (.06, .1)]]
    return r
WAYS = dict(F1=(Free, None), P1=(Peaks, None), F0=(Free, 0.), P0=(Peaks, 0.))
def long_run(part, sec=100.):
    t0 = time.time(); E = ends(); l, F, P, bF, bP = E; D = load(); bs = dict(F=(F, bF), P=(P,
        bP)); SETS = dict(empty=100, copy=160, hump35=70, strewn=60, hump35even=60, any=300, cutempty=37,
            cutstrewn=32, half=90)
    if part in SETS:
        O = D.setdefault('lists', {}).setdefault(part, [])
        while len(O) < SETS[part] and time.time() - t0 < sec: O.append(one(part, len(O), E))
    elif part[:2] in WAYS and part[2:] == ':real':                                   # T, best amount and limit at each R
        sh, b = bs[part[0]]; g = WAYS[part[:2]][1]; O = D.setdefault('real', {}).setdefault(part[:2], {})
        for k in SH:
            if str(k) not in O and time.time() - t0 < sec: T, G = gain(l, sh, b, k, g); O[str(k)] = [round(float(T),
                3), float(G.p[-1]), float(bound(G))]
    elif part == 'isle':
        D['isle'] = {'%s:%d' % (w, k): [round(float(held(l, *bs[w[0]], k, a, WAYS[w][1], modes=(0,
            1) if w[0] == 'P' else (0, 1, 2))[0]), 1) for a in (.02, .04, .06, .08, .1, .15,
                .2)] for w in WAYS for k in (21, 23, 24, 25, 27)}
    elif part == 'halfreal': D['halfreal'] = [round(float(held(l, F, bF, k, .08, 0.)[0]), 1) for k in range(10,
        35)]; print(D['halfreal'])
    elif part == 'cut':
        D['cut'] = {'%s:%d:%d' % (n, foot, cap): [[k] + [round(float(x), 3) for x in (lambda q: (q[0],
            q[1].p[-1]))(gain(l, *bs[n], k, None, foot=foot, cap=cap))] for k in (22, 24, 25, 26,
                28)] for n in 'FP' for foot, cap in ((0, NB), (18, NB), (18, 62), (0, 62))}
    # fore300, fore1000, fore3000: what longer lists would say
    elif part.startswith('fore'):
        n = int(part[4:]); O = D.setdefault('fore', {}).setdefault(str(n), [])
        while len(O) < 4 and time.time() - t0 < sec:
            L, _ = madeup(np.random.default_rng([9, n, len(O)]), world(F, bF.p), [bF.p[42]], n, ns=200); B = Fit(L,
                F); B.best(); O.append([round(float(bound(gain(L, F, B, k, None, None, ((0, .02),))[1])) / Rof(k),
                    5) for k in (-16, 14, 24, 32, 42)])
    else: raise SystemExit('no such part')
    save(D); print(part, 'done', round(time.time() - t0, 1), 's')
# ---------------------------------------------------------------- checks; m = 1 is a broken copy that must fail
near = lambda a, b, t: abs(a - b) <= t * abs(b)
_E = None
def base():
    global _E
    if _E is None: _E = ends()
    return _E
def often(R, p=1., zs=(0., .5), life=.005, w0=.015, w1=100., m=0):
    """pairs merging per pair born, told by our time: star-making follows the common fall of gas; a star's life goes
    as R^-1.5 by our clock and a pair's wait as R^-1/2 by its own [Q2: by ours as R^-1; done so in
    check_pairs_948.py, k02]; waits spread as wait^-p"""
    z = np.linspace(0, 12,
        3001); E = np.sqrt(OM * (1 + z)**3 + 1 - OM); y = 1 / ((1 + z)
            * E); tH = 977.8 / H0; t = tH * np.concatenate([[0],
                np.cumsum(y[1:] + y[:-1]) * (z[1] - z[0]) / 2]); T = tH * 2 / 3 / math.sqrt(1
                    - OM) * math.asinh(math.sqrt((1 - OM) / OM)) - t; sf = (1 + z)**2.7 / (1 + ((1 + z)
                        / 2.9)**5.6); u = np.geomspace(w0, w1, 2000); f = u**-p; f /= np.trapezoid(f, u); r = []
    for q in zs: tb = np.interp(q, z,
        T) - life * R**-1.5 - u * R**(-.5 if not m else -1.5); r.append(np.trapezoid(np.where(tb > T[-1],
            np.interp(tb, T[::-1], sf[::-1]), 0) * f, u))
    return np.array(r)
def rates(F):
    S = world(F.sh, F.p)[0]; k = F.p[F.sh.n + 2]; c = STEP**2 * np.where(J1 == J2, .5,
        1); lo = lambda j: np.exp(X[j]) < 2.5
    return (S * c * ~lo(J2)).sum() * 1.2**k, (S * c * lo(J1)).sum(), (S * c * (lo(J2) & ~lo(J1))).sum()
def v01(m=0):
    l = real(); s = [str(x) for x in IN['src']]; n = [str(x) for x in IN['name']]; c = [s.count(q) for q in ('throws',
        'own file', 'print')]
    return len(n) == 303 + m and len(set(n)) == 303 and c == [236, 64,
        3] and l.n == 303, '%d pairs; %d with a thousand throws, %d from their own files, %d from print' % (len(n), *c)
def v02(m=0):
    """W into counts: a grain of theirs weighs sqrt R of ours here, a star as ours holds R^-3/2 as many grains"""
    v = [(R, W / math.sqrt(R) / R**(-1.5 if not m else -1)) for R in (.2, .5, 2.) for W in (.1,
        .3)]; return all(near(x, W * R, 1e-12) for (R, x), W in zip(v, (.1, .3) * 3)), 'stars per room of ours: W R'
def v03(m=0):
    b = often(1.); r = {R: often(R, m=m) / b for R in (.5, .2, .12, .05)}; g = {R: math.log(often(R,
        m=m)[1] / often(R,
            m=m)[0]) / math.log(1.5) - math.log(b[1] / b[0]) / math.log(1.5) for R in r}; w = [often(.2,
                p)[0] / often(1., p)[0] for p in (.5, 1.5)]
    return all(.90 < x[0] < .98 for x in r.values()) and all(-.16 < x < 0 for x in g.values()) and near(w[0], .67,
        .02) and near(w[1], 1.06,
            .02), 'by their own clock: as many merge per star as with us to %.2f (R 0.5), %.2f (0.2), %.2f ' \
                '(0.12), %.2f (0.05); growth less by %.2f, %.2f, %.2f, %.2f; waits as wait^-1/2 or ^-3/2: %.2f, ' \
                '%.2f at R 0.2' % (*[r[R][0] for R in r], *[-g[R] for R in g], *w)
def v04(m=0):
    l, F, P, bF, bP = base(); S, T = world(F, bF.p, [(24, .1)]); k = 24 + m; return np.allclose(T[k:, k:],
        .1 * S[:NB - k, :NB - k], rtol=1e-12) and T[:24].sum() == 0, 'a copy at R 0.30 is our list moved up 24 cells'
def v05(m=0):
    l = real(); w = 0
    for sh in (Free(.5), Peaks(), Twice(1.)):
        F = Fit(l, sh, [24], None, 0.); r = np.random.default_rng(0); p = np.concatenate([sh.start(), [.3, 1.6, 2.8],
            [.05]]); p[:sh.n] += .05 * r.normal(size=sh.n); g = F.go(p)[1] * (1 + .01 * m)
        for i in list(r.choice(F.nt, 6, False)) + [F.nt - 1]: q = p.copy(); q[i] += 1e-4; a = F.go(q,
            False); q[i] -= 2e-4; w = max(w, abs((a - F.go(q, False)) / 2e-4 - g[i]) / (1 + abs(g[i])))
    return w < 1e-3, 'slopes against differences: off by %.1e' % w
def v06(m=0):
    l, F, P, bF, bP = base(); r = rates(bF) if not m else [x * 2 for x in rates(bF)]; q = rates(bP); e = bF.go(bF.p)[5]
    return near(e, 303, .01) and 25.8 < r[0] < 45.5 and 3.9 < r[1] < 107.7 and 5 < r[2] < 31.8 and near(r[0], 38.7,
        .02), 'our list alone: %.0f heard expected; two holes %.1f a year in a Gpc^3 at z 0.2 (print 25.8 to ' \
            '45.5), two dead stars %.0f (3.9 to 107.7), mixed %.1f (5.0 to 31.8); humps and slope: %.1f, %.0f, ' \
            '%.1f; growth %.2f' % (e, *r, *q, bF.p[42])
def v07(m=0):
    v = load()['vt']['1.0']; U, V = library()['V'][0], IN['V'].reshape(NB, NB); r = []
    for w in (1.4, 3, 5, 10, 20, 30, 40, 60): j = int(math.log(w) / STEP); r.append(V[j - 2:j + 3, max(j - 4,
        0):j + 1].mean() / U[j - 2:j + 3, max(j - 4, 0):j + 1].mean() / (1 + 9 * m))
    return all(near(x, 1,
        .04) for x in v[2:]) and all(1 / 3 < x < 3 for x
            in r), 'the reach against the published one, 259 pairs, four classes of weight: %.2f, %.2f, %.2f, ' \
                '%.2f; my rough ears against it %.2f to %.2f' % (*v[2:], min(r), max(r))
def v08(m=0):
    l, F, P, bF, bP = base(); D = load()['real']['F1']; o = [(k, gain(l, F, bF, k)[0] * (1 + m)) for k in (-8, 51,
        26)]; best = max((x[0], int(k)) for w in WAYS for k, x in load()['real'][w].items())
    return all(near(T, D[str(k)][0], .02) for k, T in o) and near(best[0], 5.75,
        .02), 'best T: R %.2f %.1f, R %.3f %.1f, R %.2f %.1f; largest of all four fits %.1f at R %.2f' % (
            *sum([(Rof(k), T) for k, T in o], ()), best[0], Rof(best[1]))
def v09(m=0):
    l, F, P, bF, bP = base(); D = load()['real']; o = []
    for w, sh, b, k in (('F1', F, bF, 14), ('F1', F, bF, 32), ('P1', P, bP, 42), ('F0', F, bF, 14)): T, G = gain(l,
        sh, b, k, WAYS[w][1]); o.append((bound(G, drop=DROP / (1 + 3 * m)), D[w][str(k)][2]))
    return all(near(a, b, .04) for a, b in o), 'limits done again: ' + ', '.join('%.4f' % a for a, b in o)
def v10(m=0):
    l, F, P, bF, bP = base(); a = held(l, F, bF, 24, .06, cap=NB if not m else 62, foot=18 * m)[0]; b = held(l, F, bF,
        25, .1, 0.)[0]; I = load()['isle']; return near(a, -7.2, .03) and near(b, 2.1, .05) and near(I['P1:24'][2],
            -10.8,
                .02), 'is the hump at 35 the copy of the one at 10? grown as ours: T %.1f (free), %.1f (humps); ' \
                    'not grown, R 0.29: %.1f, %.1f' % (a, I['P1:24'][2], b, I['P0:25'][4])
def v11(m=0):
    l, F, P, bF, bP = base(); r = np.random.default_rng(77); L, _ = madeup(r, world(F, bF.p, [(-14, .8 * (1 - m))]),
        [bF.p[42]] * 2, 303); b, s = scan(L, F, ks=(32, 14, -10, -14, -18), amounts=((0, .2),)); q = max(s,
            key=lambda x: x[1]); return q[0] == -14 and q[1] > 9 and near(q[2], .8,
                .6), 'a copy put in at R 2.01, amount 0.8: found at R %.2f, amount %.2f, T %.1f' % (Rof(q[0]), q[2],
                    q[1])
def tops(part, nm='F'): return np.array([max(r[1] for r in o[nm][1:]) for o in load()['lists'][part] if o[nm]])
def v12(m=0):
    a, b, c = tops('empty'), tops('empty', 'P'), tops('strewn'); x = 5.25 + 20 * m; s = [(t >= y).mean() for t,
        y in ((a, x), (b, x + .22), (c,
            x))]; return len(a) == 100 and s[0] > .02 and s[
                2] > .02, 'empty lists with a T as large as ours: %d of %d (free), %d of %d (humps), %d of %d ' \
                    'with humps anywhere; 1 in 100 of the empty lie over ' \
                    '%.1f' % \
        ((a >= x).sum(), len(a), (b >= x + .22).sum(), len(b), (c >= x).sum(), len(c), np.percentile(a, 99))
def v13(m=0):
    L = load()['lists']; F = np.array([o['F'] for o in L['hump35']]); P = np.array([o['P'] for o
        in L['hump35']]); G = np.array([o['F'] for o in L['hump35even']]); x = -7.2 + 10 * m; n = int((F[:,
            1] <= x).sum()); return n == 0 and len(
                F) >= 60, 'lists in which the hump at 35 is the copy, grown as ours: T at its amount middle %.0f; ' \
                    'as low as ours in %d of %d (humps: %d); not grown: best T middle %.1f, as low as ours in %d ' \
                    'of %d' % \
        (np.median(F[:, 1]), n, len(F), (P[:, 1] <= -10.8).sum(), np.median(G[:, 0]), (G[:, 0] <= 2.94).sum(), len(G))
def v14(m=0):
    L = load()['lists']; mark = 4. if not m else .3; under = lambda q: ~((q[:, 1] < 1) & (q[:, 0] - q[:,
        2] > mark)); A = under(np.array([o[2:] for o in L['any']])); F = under(np.array([o['Ft'] for o
            in L['copy']])); P = under(np.array([o['Pt'] for o in L['copy']]))
    return A.mean() > .93 and F.mean() > .93 and P.mean(
        ) > .9, 'true amount under the limit: %.0f in 100 of %d (any R, any W), %.0f and %.0f of 160 (free, ' \
            'humps)' % (100 * A.mean(), len(A), 100 * F.mean(), 100 * P.mean())
def seen(R, W):
    A = [o for o in load()['lists']['copy'] if o['R'] == R and o['W'] == W]; b = [max(o['F'][1:],
        key=lambda x: x[1])[0] for o in A]; return float(np.median([o['Ft'][0] for o
            in A])), float(np.median([o['Pt'][0] for o in A])), float(np.median([o['Ft'][1] for o in A])), sum(abs(k
                - A[0]['k']) <= 3 for k in b), len(A)
def v15(m=0):
    v = {(R, W): seen(R, W) for R in (.2, .3, .5, 2.) for W in (.03, .1, .2, .4,
        1.)}; r = np.median([v[q][2] for q in v if q[1] >= .1]); n = sum(v[q][3] for q in v if q[1] >= .2 - .19
            * m), sum(v[q][4] for q in v if q[1] >= .2 - .19 * m)
    return .8 < r < 1.1 and n[0] / n[
        1] > .7, 'copies put in: amount found over true %.2f; right place among all R in %d of %d with W 0.2 to ' \
            '1, %d of %d with W 0.03' % (r, *n, sum(v[R, .03][3] for R in (.2, .3, .5, 2.)), 32)
def v16(m=0):
    l, F, P, bF, bP = base(); ks = [k for k in range(60, 2, -2) if .0999 <= Rof(k) <= .8008]; T, G = gain(l, F, bF,
        ks, None, [[Rof(k)] for k in ks], ((0, .005),)); u = bound(G,
            drop=DROP) * len(ks) * (1 + m); C = load()['crowd']; return near(u, .0397, .05) and near(C['F0:0.1'][3],
                .108,
                    .03), 'a crowd strewn evenly from R 0.1 to 0.8 weighs at most %.3f in all (grown as ours), ' \
                        '%.2f (not); from 0.05 to 0.86 %.3f, %.2f; shares free: ' \
                        '%.2f' % \
        (u, max(C['F0:0.1'][3], C['P0:0.1'][3]), max(C['F1:0.05'][3], C['P1:0.05'][3]), max(C['F0:0.05'][3],
          C['P0:0.05'][3]), load()['free'])
# Q2: the throws' own guess isn't taken out here; see check_pairs_948.py, k13
def v17(m=0):
    from scipy.optimize import minimize
    from scipy.stats import chi2
    s = IN['sm'].astype(float); w, x, e = s[:, 10], s[:, 24], np.maximum(s[:, 25],
        .01) * (1 + 9 * m); f = lambda t, j: .5 * np.sum(np.log(t[1]**2 + e[j]**2 + 1e-6) + (x[j] - t[0])**2
            / (t[1]**2 + e[j]**2 + 1e-6)); ml = lambda j: min((minimize(f, [x[j].mean(), q], args=(j,),
                method='Nelder-Mead') for q in (.03, .1, .2)), key=lambda r: r.fun)
    G = [(w > a) & (w < b) for a, b in ((8, 13), (27, 43), (13, 24), (43,
        80))]; r = [ml(j) for j in G]; p = [float(chi2.sf(2 * (ml(G[a] | G[b]).fun - r[a].fun - r[b].fun), 2)) for a,
            b in ((0, 1), (2, 3))]
    return .001 < p[0] < .005 and .005 < p[1] < .03 and near(r[0].x[0], .063,
        .05), 'spin along the way round, middle and spread: 8 to 13 Suns %.3f, %.3f; 27 to 43 %.3f, %.3f; 13 to ' \
            '24 %.3f, %.3f; 43 to 80 %.3f, %.3f; alike by chance %.4f, ' \
            '%.3f' % (*sum([(q.x[0], abs(q.x[1])) for q in r], ()), *p)
def v18(m=0):
    l, F, P, bF, bP = base(); out = []
    for k, a, g in ((24, .08, None), (25, .1, 0.)):
        G = held(l, F, bF, k, a, g)[1]; S = world(F, G.p, [(k,
            a * (1 - .5 * m))]); go = G.p[42]; gc = go if g is None else g; V = lambda q: IN['V'].reshape(NB,
                NB) * np.exp((q - K0) * IN['VL1'].reshape(NB, NB) + .5 * (q - K0)**2 * IN['VL2'].reshape(NB,
                    NB)); m1, m2 = np.exp(X[J1]), np.exp(X[J2]); o1, o2 = m1 * Rof(k), m2 * Rof(k); c = S[1] * V(
                        gc); E = G.go(G.p)[4]
        w = l.W * (np.exp((go - K0) * l.L1) * S[0].ravel()[l.K] + np.exp((gc - K0) * l.L1)
            * S[1].ravel()[l.K]); saw = lambda z: float((np.bincount(l.I, w * z.ravel()[l.K],
                l.n) / E).sum()); z = [o1 < 2.5, (o1 >= 2.5) & (o2 < 2.5),
                    m1 > 75]; z[0] = z[0] & (m2 > 1.05 / Rof(k)); z[1] = z[1] & (m2 > 1.05
                        / Rof(k)); out.append((Rof(k), c.sum(), *[f(q) for q in z for f in (lambda q: c[q].sum(), saw)]))
    a, b = out; return near(a[1], 183, .03) and near(b[1], 80, .03) and near(a[2], 2.27,
        .05), 'if the hump at 35 were theirs: grown (R %.2f, amount 0.08) %.0f of 303 theirs, not grown (R %.2f, ' \
            '0.10) %.0f; their dead stars due %.1f, %.1f, seen there %.1f, %.1f; mixed due %.1f, %.1f, seen %.0f, ' \
            '%.0f; over 75 Suns due %.0f, %.0f, seen %.0f, ' \
            '%.0f' % (a[0], a[1], b[0], b[1], a[2], b[2], a[3], b[3], a[4], b[4], a[5], b[5], a[6], b[6], a[7], b[7])
def v19(m=0):
    l, F, P, bF, bP = base(); n = [str(x) for x in IN['name']]; r = []
    for k, w, a in ((51, 'GW231123_135430' if not m else 'GW190412_053044', .001), (-8, 'GW241109_115924',
        .1)): L = real(n.index(w)); B = Fit(L, F); B.best(bF.p); r.append(gain(L, F, B, k, None, None, ((0, a),))[0])
    return r[0] < .5 and near(r[1], 2.27,
        .1), 'without GW231123 T at R 0.078 falls from 4.1 to %.1f; without GW241109 at R 1.49 from 5.2 to ' \
            '%.1f' % tuple(r)
def table():
    D = load()['real']; out = []
    for k in SH:
        if abs(k) >= 3: x = [max(D[w][str(k)][2] for w in q) / Rof(k) for q in (('F1', 'P1'), ('F0',
            'P0'))]; out.append((k, Rof(k), *x))
    return out
def v20(m=0):
    T = table(); a = [R for k, R, x, y in T if R < 1 and x < R * R / (1 + m)]; b = [R for k, R, x,
        y in T if R < 1 and y < R * R]; return near(min(a), .105, .06) and near(min(b), .33,
            .06), 'as full as we by its own measure is too much from R %.2f to %.2f (grown as ours; but for a gap ' \
                'from %.3f to %.2f), from %.2f (not ' \
                'grown)' % \
        (min(a), max(a), *(lambda g: (min(g), max(g)))([R for k, R, x, y in T if min(a) < R < 1 and x >= R * R]), min(b))
def v21(m=0):
    f = load()['fore']; q = {n: np.median(np.array(f[n]),
        0) for n in f}; s = q['300'] / q['3000']; mark = 8.; need = {R: 303 * mark / seen(R, .1)[0] for R in (.2, .3,
            .5, 2.)}; return all(s > 1.5 + 9
                * m) and 300 < min(need.values(
                    )) < 1500, 'limits on W at R 2.2, 0.5, 0.3, 0.2, 0.12 with 300, 1,000, 3,000 pairs: %s; %s; ' \
                        '%s; pairs needed to see W = 0.1: ' \
                        '%s' % \
        (*[' '.join('%.3f' % x for x in q[n]) for n in ('300', '1000', '3000')],
          ', '.join('R %.1f %.0f' % x for x in need.items()))
def v22(m=0):
    l, F, P, bF, bP = base(); T = gain(l, F, bF, 25, None, None, ((1, .1), (0, .05)), foot=18,
        cap=62 if not m else NB)[0]; J = load(); r = np.array([x[0] for q in ('cutempty',
            'cutstrewn') for x in J['lists'][q]]); return near(T, 13.3,
                .02) and (r >= T).sum(
                    ) == 0, 'only holes of 2.5 to 22 Suns copied (a cut made afterwards), R 0.29: T %.1f (free), ' \
                        '%.1f (humps), %.1f (heavier and lighter each from a chain of its own); %d of %d lists ' \
                        'without a copy reach that; with the dead stars ' \
                        '%.1f' % (T, J['cut']['P:18:62'][2][1], J['bent']['T:split'][2]['holes to ' \
                        '22'][1][1], (r >= T).sum(), len(r), J['cut']['F:0:62'][2][1])
def v23(m=0):
    J = load(); a = max(J['halfreal']) - 20 * m; T = np.array([max(x) for x
        in J['lists']['half']]); q = np.array([x[15] for x
            in J['lists']['half']]); n = int((T >= a).sum()); return len(T) == 90 and n < 12 and near(a, 2.2,
                .03), 'a good part of the list theirs, not grown (amount 0.08): ours has T %.1f at R 0.29; empty ' \
                    'lists reach that somewhere in %d of %d; at R 0.29 their middle is ' \
                    '%.0f' % (a, n, len(T), np.median(q))
CHECKS = [v01, v02, v03, v04, v05, v06, v07, v08, v09, v10, v11, v12, v13, v14, v15, v16, v17, v18, v19, v20, v21,
    v22, v23]
def selftest(show=True):
    bad = 0; t0 = time.time()
    for f in CHECKS: t = time.time(); ok, s = f(); bad += not ok; print('%s %s %4.1f s  %s' % ('ok ' if ok else 'BAD',
        f.__name__, time.time() - t, s))
    print('%d checks, %d bad, %.0f s' % (len(CHECKS), bad, time.time() - t0)); return not bad
def mutants():
    miss = []; t0 = time.time()
    for f in CHECKS:
        try: ok = f(1)[0]
        except Exception: ok = False
        if ok: miss.append(f.__name__)
    print('%d broken copies, %d caught%s, %.0f s' % (len(CHECKS), len(CHECKS) - len(miss),
        '' if not miss else ' NOT: ' + ', '.join(miss), time.time() - t0)); return not miss
# ---------------------------------------------------------------- the page: lengths, words, and its numbers against
# the sums
def words():
    t = open(os.path.join(os.path.dirname(HERE), 'PAIRS-948.md'),
        encoding='utf8').read(); L = t.rstrip('\n').split('\n'); bad = ['line %d has %d signs' % (i + 1,
            len(x)) for i, x in enumerate(L) if len(x) > 121 and not x.startswith('|')]
    if len(L) > 140: bad.append('%d lines' % len(L))
    last = t[t.index('**For M, in plain words.**'):].strip(); n = len(last.split()) - 5
    if n > 150: bad.append('last paragraph %d words' % n)
    for w in ('at rest', 'the dial', 'brought near', 'motionless', 'nobody has tested'):
        if w in t.lower(): bad.append('word: ' + w)
    if 'CHECK-PAIRS-948.md' not in '\n'.join(L[:4]): bad.append('head')
    J = load(); T = {k: (x, y) for k, R, x,
        y in table()}; f2 = lambda x: ('%.2f' % x).lstrip('0') if x < 1 else '%.1f' % x
    row = lambda nm: [c.strip().strip('*') for c in next(x for x in L if x.replace('*',
        '').startswith('| ' + nm)).strip('|').split('|')][1:]
    Rs = [float(x) for x in row('R ')]; ks = [min(T, key=lambda k: abs(Rof(k) - R)) for R in Rs]
    for nm, want in (('best T', [max(J['real'][w][str(k)][0] for w in WAYS) for k in ks]), ('W at most, grown',
        [T[k][0] for k in ks]), ('W at most, not', [T[k][1] for k in ks]), ('full, by its own',
            [T[k][0] / Rof(k)**2 for k in ks])):
        for R, a, b in zip(Rs, row(nm), want):
            a = a.split()[0]; d = len(a.split('.')[1]) if '.' in a else 0
            if abs(float(a) - b) > .5001 * 10**-d + .004 * abs(b): bad.append('%s at R %s: %s against %.4f' % (nm, R,
                a, b))
    S = J['lists']; sp = {R: [seen(R, w)[3] for w in (.03, .1, .2, .4, 1.)] for R in (.2, .3, .5,
        2.)}; q3 = {n: np.median(np.array(J['fore'][n]), 0) for n in J['fore']}; hit = lambda n, i: v_[n][i]
    num = lambda f: [float(x) for x in re.findall(r'-?\d+\.?\d*', re.sub(r'(?<=\d),(?=\d{3})', '',
        f()[1]))]; n6, n12, n13, n14, n17, n18, n19, n22, n23 = map(num, (v06, v12, v13, v14, v17, v18, v19, v22,
            v23)); cr = J['crowd']
    want = [('0.08 at half our gravity', T[14][0], .08, .06), ('0.04 at a fifth', T[32][0], .04, .06), ('0.01 at an '
        'eighth', T[42][0], .01, .1), ('0.19, 0.07, 0.03', T[14][1], .19, .03), ('80 of 303', n18[7], 80, .01),
            ('(T 2.2)', max(J['halfreal']), 2.2, .03), ('7 of 90', n23[3], 7, 0),
            ('13.3 at R 0.29', n22[3], 13.3, .01), ('none of 69', n22[7], 69, 0), ('T is 4.3', n22[5], 4.3, .02),
                ('8.6 with the dead stars', n22[8], 8.6, .02), ('2.5 with the whole', J['real']['F1']['25'][0], 2.5,
                    .03), ('0.97 at half', often(.5)[0] / often(1.)[0], .97, .01), ('0.92 at 0.05',
                        often(.05)[0] / often(1.)[0], .92, .01),
            ('38.7 pairs of holes', n6[1], 38.7, .01), ('17.8 mixed', n6[9], 17.8, .01), ('84 of dead stars', n6[6],
                84, .01), ('7 of 100 empty', n12[0], 7, 0), ('17 of 40', n12[2], 17, 0), ('without it 2.3', n19[-1],
                    2.3, .02), ('72 of 96', sum(sum(x[2:]) for x in sp.values()), 72, 0), ('17 of 32',
                        sum(x[1] for x in sp.values()), 17, 0),
            ('7 of 32', sum(x[0] for x in sp.values()), 7, 0), ('right place in 3 of 8', sp[.5][4], 3, 0),
                ('96 of 100 of 300', n14[0], 96, 0), ('96 and 92 of 100', n14[4], 92, 0), ('−7.2 and −10.8',
                    J['isle']['P1:24'][2], -10.8, .01), ('+2.1 and +1.3', J['isle']['P0:25'][4], 1.3, .01),
                        ('16 lie as low', n13[-2], 16, 0), ('middle: +10', n13[1], 10, .05),
            ('183; 80', n18[3], 183, .01), ('2.2; 3.0 pairs', n18[8], 2.2, .02), ('3.1; 2.8', n18[12], 3.1, .02),
                ('11; 8 ', n18[17], 11, .01), ('0.018; 0.038', n17[7], .038, .03), ('0.105; 0.150', n17[10], .105,
                    .01), ('0.066; 0.079', n17[15], .079, .02), ('once in 400', 1 / n17[-2], 400, .1), ('once in 80',
                        1 / n17[-1], 80, .06),
            ('**0.04 in all**', cr['F1:0.1'][3], .04, .03), ('0.11 if not', cr['F0:0.1'][3], .11, .03),
                ('0.034 and 0.09', max(cr['F1:0.05'][3], cr['P1:0.05'][3]), .034, .02), ('0.024 at ½', q3['3000'][1],
                    .024, .04), ('0.009 at 0.3', q3['3000'][2], .009, .08), ('0.008 at', q3['3000'][3], .008, .06),
                        ('560 pairs', 2424 / seen(.3, .1)[0], 560, .02), ('1,800 at ½', 2424 / seen(.5, .1)[0], 1800,
                            .03),
            ('lose 70 with 3,000', -np.median(J['settle']['3000']), 70, .06), ('from 0.33 up', min(R for k, R, x,
                y in table() if R < 1 and y < R * R), .33, .02), ('from 0.11 to 0.86', min(R for k, R, x,
                    y in table() if R < 1 and x < R * R), .11, .06)]
    for w, x, y, tol in want:
        if w not in t.replace('\n  ', ' ').replace('\n   ', ' ').replace('\n', ' '): bad.append('not on the page: ' + w)
        if not near(float(x), y, tol + 1e-9): bad.append('%s: %s' % (w, x))
    rows = re.findall(r'\| \*\*In `([^`]+)`:\*\* \|(.*)\|',
        t); D = os.path.dirname(HERE) + '/'
    for p, r in rows:
        src = open(D + p, encoding='utf8').read()
        for a in re.findall(r'«((?:[^«»]|«[^»]*»)*)» →', r):
            if src.count(a) != 1: bad.append('%s: quote stands %d times: %s' % (p, src.count(a), a[:50]))
    print(
        '%d lines, longest %d, last paragraph %d words, %d change rows, %d numbers held against the sums; %d ' \
        'amiss' % (len(L), max(len(x) for x in L if not x.startswith('|')), n, len(rows), len(want), len(bad)))
    for b in bad: print('  ', b)
    return not bad
if __name__ == '__main__':
    a = sys.argv[1:] or ['--selftest']; ok = True
    if a[0] == '--run': long_run(a[1], float(a[2]) if len(a) > 2 else 100.)
    if '--selftest' in a: ok &= selftest()
    if '--mutants' in a: ok &= mutants()
    if '--words' in a: ok &= words()
    sys.exit(0 if ok else 1)
