#!/usr/bin/env python3
"""W-L2: the proved W's weight on rates with their own knots (wdrun2 rates_grid 'own', WPE-K's V0, V0x) against the
weight WPE's evaluator forms from the same file (levelM_wpe.wpe_phi, WPE_PHIMODE 'tau', its F_ copied verbatim), at every
evaluator node (u_i, v_j) and at points between them, the strip [u_N, u*] included.
Checks: the exact Phi (phi.py, Fractions) and wpe_phi's float agree to 1e-12 relative at every point; phi.py's outward
rounding brackets the exact value.  Controls: (1) the rates resampled onto the evaluator's 24 x 37 grid (what the default
grid assert protects against) differ from V0's by more than 1e-6 somewhere; (2) phi clipped at u_N instead of u* (no
strip) falls short at points with tau1 > u_N; (3) the other pair's rates differ.
usage: wdv0chk.py RATES.npz [RATES.npz ...]"""
import sys, os, json
from fractions import Fraction as Fr
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import phi as PH

S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
KAP = 0.01
UST, VST = -2.0, 3.5


def F_(nodes, r, start, tau):                       # levelM_wpe.wpe_phi's F_, verbatim
    cum = np.concatenate([[0.0], np.cumsum(0.5 * (r[1:] + r[:-1]) * np.diff(nodes))])
    i = np.clip(np.searchsorted(nodes, tau, side='right') - 1, 0, len(nodes) - 2)
    h = nodes[i + 1] - nodes[i]; d = np.clip(tau - nodes[i], 0.0, None)
    val = cum[i] + r[i] * d + (r[i + 1] - r[i]) * np.minimum(d, h) ** 2 / (2 * h)
    val = np.where(tau > nodes[-1], cum[-1] + r[-1] * (tau - nodes[-1]), val)
    val = np.where(tau < nodes[0], r[0] * (tau - nodes[0]), val)
    return val + r[0] * (nodes[0] - start)


def check(fn, rng):
    Z = np.load(fn); E = np.load(S + '/wpe/r1/phi_1A_c2p.npz')          # the evaluator's node grid (= st.sg's)
    uu, vv = np.asarray(E['nu'], float), np.asarray(E['nv'], float)
    k = 0
    no, ao = np.asarray(Z['nu'], float), np.asarray(Z['tao_%d' % k], float)
    nv, ai = np.asarray(Z['nv'], float), np.asarray(Z['tai_%d' % k], float)
    wt = PH.Weight(PH.PLRate(no, ao, -10.0), PH.PLRate(nv, ai, 0.5), UST, VST)
    U2, V2 = np.meshgrid(uu, vv, indexing='ij')
    up = rng.uniform(-10, UST, 400); vp = rng.uniform(0.5, VST, 400)
    us = np.concatenate([U2.ravel(), up, np.full(40, UST), rng.uniform(no[-1], UST, 40)])
    vs = np.concatenate([V2.ravel(), vp, rng.uniform(0.5, VST, 40), rng.uniform(0.5, 1.0, 40)])
    T1 = us + KAP * (vs - 0.5); T2 = vs + KAP * (us + 10)
    T1c = np.minimum(T1, UST); T2c = np.minimum(T2, VST)
    ev = F_(no, ao, -10.0, T1c) + F_(nv, ai, 0.5, T2c)
    ex = [wt.ao.Phi(float(a)) + wt.ai.Phi(float(b)) for a, b in zip(T1c, T2c)]
    exf = np.array([float(q) for q in ex])
    rel = float(np.max(np.abs(exf - ev) / np.maximum(1.0, np.abs(exf))))
    bracket = all(Fr(wt.sup(float(a), float(b))) >= q for a, b, q in zip(T1c[:200], T2c[:200], ex[:200]))
    # control 1: resampled onto the evaluator grid
    wr = PH.Weight(PH.PLRate(uu, np.interp(uu, no, ao), -10.0), PH.PLRate(vv, np.interp(vv, nv, ai), 0.5), UST, VST)
    c1 = float(np.max(np.abs(np.array([float(wr.ao.Phi(float(a)) + wr.ai.Phi(float(b))) for a, b in zip(T1c, T2c)]) - exf)))
    # control 2: no strip (clip tau1 at u_N)
    T1n = np.minimum(T1, no[-1])
    nos = np.array([float(wt.ao.Phi(float(a)) + wt.ai.Phi(float(b))) for a, b in zip(T1n, T2c)])
    sel = T1c > no[-1]
    c2 = int(np.sum(exf[sel] - nos[sel] > 1e-6)); strip_max = float(np.max(exf[sel] - nos[sel])) if sel.any() else 0.0
    # control 3: the other pair
    o3 = F_(no, np.asarray(Z['tao_1'], float), -10.0, T1c) + F_(nv, np.asarray(Z['tai_1'], float), 0.5, T2c)
    c3 = float(np.max(np.abs(o3 - ev)))
    r = dict(file=os.path.basename(fn), knots=[len(no), len(nv)], points=int(len(us)), max_rel_exact_vs_wpe_phi=rel,
             outward_bracket=bool(bracket), control_resampled_max_abs=c1, control_nostrip_points=c2,
             strip_phi_max=strip_max, strip_points=int(sel.sum()), control_other_pair_max_abs=c3)
    r['ok'] = bool(rel < 1e-12 and bracket and c1 > 1e-6 and c2 > 0 and c3 > 1e-6)
    return r


if __name__ == '__main__':
    rng = np.random.default_rng(11)
    out = [check(f, rng) for f in sys.argv[1:]]
    for r in out:
        print(json.dumps(r))
    print('ALL OK' if all(r['ok'] for r in out) else 'FAIL')
