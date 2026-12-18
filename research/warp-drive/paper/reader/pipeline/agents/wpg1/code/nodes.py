"""WP-G1: the validation nodes -- the evaluator's grid of WPP's and SLAB-G's dumps at (1, D_A), with chart coordinates,
and lookups of per-box tables (PORT-B's order-1 cover and WP-G1's own tables) at the nodes.

Nodes: SLAB-G's dump (sgdump_s1_-2.0_..., md5 f2f9841f) carries g_uu (24), g_vv (37) and 15 x nodes per (u, v) (Gauss:
x_k = cos(pi (k + 1/2)/15) reversed, progx.egrid, as wpp_e2e.py and sg_validate.py read them); node (i, j, k) is entry
(i * 37 + j) * 15 + k of every per-node array of both dumps (WPP's wppdump_s1_-2.0_..., md5 5a7bd812).
Chart (PORT-B cells.py; g0/sources.Chart(-10, -1.1, 0.5, 3.5)): t = (arsinh((u + 1)/a) - xa)/h - 1, sigma = (2v - 4)/3."""
import os, sys, math
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')
WPPDUMP = os.path.join(DATA, 'wppdump_s1_-2.0_mu1e-05_sb0.0003_x0.2.npz')
SGDUMP = os.path.join(DATA, 'sgdump_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1.npz')


def chart():
    sys.path.insert(0, os.path.join(HERE, 'g0'))
    import sources as S0
    return S0.Chart(-10.0, -1.1, 0.5, 3.5)


def t_of_u(u, ch=None):
    ch = ch or chart()
    return (np.arcsinh((np.asarray(u, float) + 1) / ch.a) - ch.xa) / ch.h - 1


def s_of_v(v, ch=None):
    ch = ch or chart()
    return (2 * np.asarray(v, float) - (ch.va + ch.vb)) / (ch.vb - ch.va)


def load(fn):
    z = np.load(fn)
    return {k: z[k] for k in z.files}


def node_table(wfn=WPPDUMP, sfn=SGDUMP):
    Dw, Ds = load(wfn), load(sfn)
    uu, vv = np.asarray(Ds['g_uu'], float), np.asarray(Ds['g_vv'], float)
    nx = Ds['F4_m_nodes'].shape[2]
    xg = np.cos(np.pi * (np.arange(nx) + 0.5) / nx)[::-1]
    Ug, Vg, Xg = np.meshgrid(uu, vv, xg, indexing='ij')
    ch = chart()
    T = dict(u=Ug.ravel(), v=Vg.ravel(), x=Xg.ravel(), sh=(len(uu), len(vv), nx), uu=uu, vv=vv, xg=xg)
    T['t'] = t_of_u(T['u'], ch); T['s'] = s_of_v(T['v'], ch)
    return T, Dw, Ds


def boxes_at(boxes, pts, chunk=2000):
    """for each point (n, 3) the list of box indices containing it (closed boxes): a (n,) object array"""
    b = np.asarray(boxes, float)
    out = np.empty(len(pts), object)
    for s0 in range(0, len(pts), chunk):
        p = pts[s0:s0 + chunk]
        inside = np.ones((len(p), len(b)), bool)
        for d in range(3):
            inside &= (p[:, d, None] >= b[None, :, d, 0]) & (p[:, d, None] <= b[None, :, d, 1])
        for r in range(len(p)):
            out[s0 + r] = np.nonzero(inside[r])[0]
    return out


def table_at(vals, idx, how='max'):
    """per point, the max (or min) of vals over the boxes containing it; NaN where none"""
    o = np.full(len(idx), np.nan)
    for r, ii in enumerate(idx):
        if len(ii):
            o[r] = vals[ii].max() if how == 'max' else vals[ii].min()
    return o
