import math, os, numpy as np
def logadd(a, b):
    m = max(a, b); return m + math.log(math.exp(a - m) + math.exp(b - m))

PF_TAU = set(a_ for a_ in os.environ.get('PF_TAU', '').split(',') if a_)     # PREFLIGHT (item 5): step, tau, opt, strip
assert PF_TAU <= {'step', 'tau', 'opt', 'strip'}, PF_TAU
PF_SLABM = int(os.environ.get('PF_SLABM', '4'))
PF_CELLF = float(os.environ.get('PF_CELLF', '1'))    # PREFLIGHT (item 7): a per-cell over-estimate of every face integral and of W
PF_TSTAT = {}

def pf_edges(x, m):
    """each cell of the nodes x split into m slabs: the slab edges"""
    e_ = [x[0]]
    for i_ in range(len(x) - 1):
        for k_ in range(1, m + 1):
            e_.append(x[i_] + (x[i_ + 1] - x[i_]) * k_ / m)
    return np.array(e_)

def pf_interp(xs, G, T):
    """G (..., n) at increasing nodes xs, piecewise linear, at points T inside [xs[0], xs[-1]]"""
    i_ = np.clip(np.searchsorted(xs, T, side='right'), 1, len(xs) - 1)
    w_ = np.clip((T - xs[i_ - 1]) / (xs[i_] - xs[i_ - 1]), 0.0, 1.0)
    return G[..., i_ - 1] * (1 - w_) + G[..., i_] * w_

def pf_ext(xs, G, x_end):
    """G (..., n) extended linearly past xs[-1] to x_end (an estimate, not a value at a node)"""
    if x_end <= xs[-1] + 1e-12:
        return xs, G
    sl_ = (G[..., -1] - G[..., -2]) / (xs[-1] - xs[-2])
    return np.append(xs, x_end), np.concatenate([G, (G[..., -1] + sl_ * (x_end - xs[-1]))[..., None]], axis=-1)

def pf_logsum(M, w):
    """log sum_k w_k exp(M_k)"""
    m_ = float(np.max(M)); return m_ + math.log(float(np.sum(w * np.exp(M - m_))))

def pf_windowmax(xs, G, edges, d):
    """per slab [e_k, e_(k+1)]: max of G (..., n), piecewise linear on xs, over [e_k - d, e_(k+1)] within the nodes"""
    lo_ = np.maximum(edges[:-1] - d, xs[0]); hi_ = np.minimum(edges[1:], xs[-1])
    T_ = np.unique(np.concatenate([xs, lo_, hi_]))
    E_ = pf_interp(xs, np.maximum(G, -700.0), T_)
    il_ = np.searchsorted(T_, lo_ - 1e-13); ih_ = np.searchsorted(T_, hi_ + 1e-13, side='right')
    return np.stack([E_[..., il_[k_]:ih_[k_]].max(axis=-1) for k_ in range(len(lo_))], axis=-1)

def pf_taumax(xs, A, shifts, xmax, edges):
    """A (ncol, n): log values along x per column c, whose points lie at tau = x + shifts[c], x in [xs[0], xmax[c]];
    per slab [e_k, e_(k+1)] of tau: max over the columns of A_c (piecewise linear) on the part of the slab they reach"""
    T_ = [edges]
    for c_ in range(A.shape[0]):
        if xmax[c_] >= xs[0]:
            T_.append(xs[xs <= xmax[c_]] + shifts[c_]); T_.append(np.array([xmax[c_] + shifts[c_]]))
    T_ = np.unique(np.concatenate(T_))
    E_ = np.full(len(T_), -np.inf)
    for c_ in range(A.shape[0]):
        if xmax[c_] < xs[0]:
            continue
        x_ = T_ - shifts[c_]; ok_ = (x_ >= xs[0] - 1e-12) & (x_ <= xmax[c_] + 1e-12)
        if ok_.any():
            E_[ok_] = np.maximum(E_[ok_], pf_interp(xs, np.maximum(A[c_], -700.0), np.clip(x_[ok_], xs[0], xs[-1])))
    il_ = np.searchsorted(T_, edges[:-1] - 1e-13); ih_ = np.searchsorted(T_, edges[1:] + 1e-13, side='right')
    return np.array([E_[il_[k_]:ih_[k_]].max() for k_ in range(len(edges) - 1)])

def logtrap(ly, x):
    m = ly.max(); return m + math.log(np.trapezoid(np.exp(ly - m), x))

