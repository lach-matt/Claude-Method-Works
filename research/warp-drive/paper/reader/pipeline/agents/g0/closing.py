"""Closing quantities (computed) from rates a_o(u), a_i(v) on a rectangle [u0,u*] x [v0,v*]:
  single domain  Xi_1 = 4 F^2 G1 (delta + eps),   F^2 = 2 e^{A+B},  G1 = g (Su + Sv)  (g: local quadratic constant per
                 unit u / unit v, after the conversions of the report);
  weighted       Xi_w = 4 (delta + eps) g S_F,     S_F = int e^{phi(u,v*)/2} du + int e^{phi(u*,v)/2} dv,
                 phi = A(u) + B(v);
  chain          pieces [u_{k-1}, u_k] x [v0, v*] (strips in u) or level sets of phi; see chain().
Everything is per unit (delta + eps) g: the functions return the multipliers M with Xi = M (delta + eps) g."""
import numpy as np

def cumtrap(y, x):
    out = np.zeros_like(y); out[1:] = np.cumsum(0.5 * (y[1:] + y[:-1]) * np.diff(x)); return out

def single_and_weighted(u, v, a_o, a_i):
    A = cumtrap(a_o, u); B = cumtrap(a_i, v)
    F2 = 2 * np.exp(A[-1] + B[-1])
    S = (u[-1] - u[0]) + (v[-1] - v[0])
    M1 = 4 * F2 * S
    SF = np.trapezoid(np.exp((A + B[-1]) / 2), u) + np.trapezoid(np.exp((A[-1] + B) / 2), v)
    Mw = 4 * SF * np.sqrt(2)        # sqrt 2: Y -> y conversion of the face/sup convention (both families)
    return dict(A=A[-1], B=B[-1], F2=F2, S=S, M1=M1, SF=SF, Mw=Mw)

def chain_u(u, v, a_o, a_i_of_strip, cuts, theta=None):
    """strips in u at the given cut indices; each strip k: F_k^2 = 2 exp(A_k + B_k) with B_k from a_i_of_strip(i0, i1)
    (the ingoing rate needed on that strip), G_k = g (du_k + dv).  Tight bookkeeping: a_k <= (1 + theta_k) F_k a_{k-1};
    closing of strip k: 4 F_k^2 G_k a_{k-1} <= theta_k.  Returns the largest admissible (delta + eps) g for which every
    strip closes with theta_k = theta (default: optimised per k greedily: theta_k = 1)."""
    A = cumtrap(a_o, u)
    pieces = []
    for i0, i1 in zip(cuts[:-1], cuts[1:]):
        Ak = A[i1] - A[i0]
        Bk = np.trapezoid(a_i_of_strip(i0, i1), v)
        F2k = 2 * np.exp(Ak + Bk)
        Gk = (u[i1] - u[i0]) + (v[-1] - v[0])
        pieces.append((F2k, Gk))
    th = 1.0 if theta is None else theta
    # with a_0 = 1: a_{k-1} = prod_{j<k} (1 + th) F_j ; need 4 F_k^2 G_k a_{k-1} x <= th, x = (delta+eps) g
    amp = 1.0; worst = 0.0
    for F2k, Gk in pieces:
        worst = max(worst, 4 * F2k * Gk * amp / th)
        amp *= (1 + th) * np.sqrt(F2k)
    return 1.0 / worst, pieces, amp    # closing multiplier M_chain = worst: Xi_chain = worst * x

def geometric_cuts(u, a_o, ratio, n_pieces):
    """cut [u0, u*] so that the log-amplifications A_k of the strips form a geometric sequence with the given ratio,
    the largest piece first in amplification... (pieces ordered along u; A_k = A_1 ratio^(k-1))"""
    A = cumtrap(a_o, u); At = A[-1]
    w = ratio ** np.arange(n_pieces); w = w / w.sum()
    targets = np.concatenate([[0], np.cumsum(w) * At])
    cuts = [int(np.searchsorted(A, t)) for t in targets]
    cuts[0] = 0; cuts[-1] = len(u) - 1
    cuts = sorted(set(cuts))
    return cuts
