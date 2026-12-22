"""FLOAT evaluation of production's g-hat (prodbg.py's definition, read: seed + (v-1/2)^4 * blended element polynomials)
at points (t, sigma, x) of element (i, j)'s chart.  A float diagnostic only: no rounding control."""
import sys, math
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf/diag')
from setup import *
import prodbg as PB
from numpy.polynomial import chebyshev as CB
FIELDS = PB.FIELDS
_mid = {}
def mid(i, j, k):
    if (i, j, k) not in _mid:
        _mid[(i, j, k)] = case().mid(i, j, k)
    return _mid[(i, j, k)]

def chebT(x, n):
    x = np.asarray(x, float); T = np.empty((len(x), n)); T[:, 0] = 1.0
    if n > 1: T[:, 1] = x
    for k in range(2, n): T[:, k] = 2 * x * T[:, k - 1] - T[:, k - 2]
    return T

def cheb3(t, s, x, c, chunk=256):
    out = np.empty(len(t))
    for p0 in range(0, len(t), chunk):
        sl = slice(p0, p0 + chunk)
        Tt, Ts, Tx = chebT(t[sl], c.shape[0]), chebT(s[sl], c.shape[1]), chebT(x[sl], c.shape[2])
        A = np.einsum('abk,pk->pab', c, Tx)
        out[sl] = np.einsum('pab,pa,pb->p', A, Tt, Ts)
    return out

def cheb3grid(tv, sv, xv, c):
    """the Chebyshev series c at the tensor grid tv x sv x xv, by three contractions: (nt, ns, nx)"""
    Tt, Ts, Tx = chebT(tv, c.shape[0]), chebT(sv, c.shape[1]), chebT(xv, c.shape[2])
    A = np.tensordot(c, Tx, axes=([2], [1]))          # (a, b, nx)
    A = np.tensordot(A, Ts, axes=([1], [1]))          # (a, nx, ns)
    A = np.tensordot(A, Tt, axes=([0], [1]))          # (nx, ns, nt)
    return np.transpose(A, (2, 1, 0))

def fields_grid(i, j, tv, sv, xv):
    """fields() on the tensor grid tv x sv x xv (each 1-d), returned as arrays (nt, ns, nx)"""
    C = case(); L = PB.LAYOUTS[C.lay]; E = C.el[(i, j)]
    tv, sv, xv = (np.asarray(a, float) for a in (tv, sv, xv))
    xi1 = float(E['m']) + float(E['h']) * tv; v1 = float(E['mv']) + float(E['hv']) * sv
    sh = (len(tv), len(sv), len(xv))
    xi = np.broadcast_to(xi1[:, None, None], sh); v = np.broadcast_to(v1[None, :, None], sh)
    x = np.broadcast_to(xv[None, None, :], sh)
    u = np.sinh(xi) / 500.0 - 1.0
    own = {k: cheb3grid(tv, sv, xv, mid(i, j, k)) for k in FIELDS}
    P = {k: own[k].copy() for k in FIELDS}
    cl, d = float(L['c'][0]), float(L['d'])
    phx = Phi((xi - (cl - d)) / (2 * d))
    cv, dv = float(PB.VLAY['c'][0]), float(PB.VLAY['d'])
    phv = Phi((v - (cv - dv)) / (2 * dv))
    chi = {1: 1 - phx, 2: phx}; psi = {1: 1 - phv, 2: phv}
    wts = {}
    for i2 in (1, 2):
        for j2 in (1, 2):
            if (i2, j2) == (i, j): continue
            w = chi[i2] * psi[j2]; wts[(i2, j2)] = w
            if not np.any(w != 0): continue
            E2 = C.el[(i2, j2)]
            t2 = (xi1 - float(E2['m'])) / float(E2['h']); s2 = (v1 - float(E2['mv'])) / float(E2['hv'])
            for k in FIELDS:
                with np.errstate(all='ignore'):
                    G2 = cheb3grid(t2, s2, xv, mid(i2, j2, k))
                P[k] = P[k] + np.where(w != 0, w * (G2 - own[k]), 0.0)
    Rs = seedR(u, v)
    f = 1 - Rs ** -2; g = 1 - u ** -2
    Ws = 0.5 * np.log(f / (2 * g))
    e4 = (v - 0.5) ** 4
    F = {'R': Rs + e4 * P['R'], 'W': Ws + e4 * P['W'], 'm': e4 * P['m'], 'n': e4 * P['n'], 's': e4 * P['s']}
    return F, dict(u=u, v=v, xi=xi, x=x, Rs=Rs, Ws=Ws, P=P, own=own, wts=wts)

def Phi(s):
    s = np.asarray(s, float); out = np.where(s >= 1, 1.0, 0.0)
    m = (s > 0) & (s < 1)
    sm = s[m]; g = (1 - 2 * sm) / (sm * (1 - sm))
    with np.errstate(over='ignore'):
        out[m] = 1.0 / (1.0 + np.exp(g))
    return out

def seedR(u, v):
    H = v - 2 * u + np.log((u + 1) / (u - 1))
    R = np.maximum(H / 2, 1.5)
    for _ in range(80):
        g = 2 * R + np.log((R - 1) / (R + 1)) - H
        R = np.maximum(R - g * (1 - R ** -2) / 2, 1 + 1e-14)
    return R

def fields(i, j, t, s, x, blend=True):
    """dict of the five fields at the points (arrays), plus u, v, xi and the weights"""
    C = case(); L = PB.LAYOUTS[C.lay]; E = C.el[(i, j)]
    t, s, x = (np.asarray(a, float) for a in (t, s, x))
    xi = float(E['m']) + float(E['h']) * t
    u = np.sinh(xi) / 500.0 - 1.0
    v = float(E['mv']) + float(E['hv']) * s
    own = {k: cheb3(t, s, x, mid(i, j, k)) for k in FIELDS}
    P = {k: own[k].copy() for k in FIELDS}
    cl, d = float(L['c'][0]), float(L['d'])
    phx = Phi((xi - (cl - d)) / (2 * d))
    cv, dv = float(PB.VLAY['c'][0]), float(PB.VLAY['d'])
    phv = Phi((v - (cv - dv)) / (2 * dv))
    chi = {1: 1 - phx, 2: phx}; psi = {1: 1 - phv, 2: phv}
    wts = {}
    if blend:
        for i2 in (1, 2):
            for j2 in (1, 2):
                if (i2, j2) == (i, j): continue
                w = chi[i2] * psi[j2]; wts[(i2, j2)] = w
                if not np.any(w != 0): continue
                E2 = C.el[(i2, j2)]
                t2 = (xi - float(E2['m'])) / float(E2['h']); s2 = (v - float(E2['mv'])) / float(E2['hv'])
                for k in FIELDS:
                    P[k] = P[k] + w * (cheb3(t2, s2, x, mid(i2, j2, k)) - own[k])
    Rs = seedR(u, v)
    f = 1 - Rs ** -2; g = 1 - u ** -2
    Ws = 0.5 * np.log(f / (2 * g))
    e4 = (v - 0.5) ** 4
    F = {'R': Rs + e4 * P['R'], 'W': Ws + e4 * P['W'], 'm': e4 * P['m'], 'n': e4 * P['n'], 's': e4 * P['s']}
    return F, dict(u=u, v=v, xi=xi, Rs=Rs, Ws=Ws, P=P, own=own, wts=wts)
