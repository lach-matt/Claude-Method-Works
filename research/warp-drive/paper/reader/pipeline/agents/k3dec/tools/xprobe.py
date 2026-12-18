#!/usr/bin/env python3
"""K3-DEC: k3's proved lower end on the boundary u_b(v) of D^kappa at x between -1 and 1, where PREFLIGHT's scan (x = +-1
only) has no point: next to u* and the blend strip, over (2,1)'s L0/1791 (v in [1.696, 1.867], x in [-0.125, 0]) and the
strip (v in [1.9625, 2.0375]).  Same construction as PREFLIGHT's k3scan/scan.py (read): RIG-LIE2's nodeval in T mode on
the provisional background, seed 1, domain A, u_b(v) = min(u* - kappa (v - 1/2), (7/2 - v)/kappa - 10) - 1e-7, kappa 0.01;
the engine modules imported read only from S/rig4l2 with bytecode off.  k3 re-formed at p1A's constants (theta 11/16,
mu 1e-5, s_b 1e-4) by k3b.  Only points proved in D^kappa (sure) count.  The x = -1 points at the scan's sigma values are
the control: they must reproduce PREFLIGHT's glob values.  Writes xprobe.npz and xprobe.json in S/k3dec.
Labels: each value is a PROVED lower end of k3 at the point, about the provisional background (not p1A's production
background); a value above (1 + tol) L proves that the provisional K3 exceeds that tolerance there."""
import sys, os, json, math, time
from fractions import Fraction
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
assert os.environ.get('PYTHONDONTWRITEBYTECODE') == '1'
sys.dont_write_bytecode = True
sys.path.insert(0, S + '/rig4l2')
import numpy as np
import cells as CL, nodeval as NV, k3b as KB
L = 3791.25
ch = CL.CHART; KAP = 0.01; ust = -2.0
t_of_u = lambda u: (math.asinh((u + 1.0) / ch.a) - ch.xa) / ch.h - 1.0
v_of_s = lambda s: (s * (ch.vb - ch.va) + (ch.va + ch.vb)) / 2.0
SG = [round(-0.32 + 0.04 * i, 4) for i in range(10)] + [-0.02, 0.0, 0.02]        # v 1.52 .. 1.88, and the strip
XS = [-1.0, -0.5, -0.25, -0.125, -0.0625, 0.0, 0.0625, 0.125, 0.25, 0.5, 1.0]
P = []
for s in SG:
    v = v_of_s(s); ub = min(ust - KAP * (v - 0.5), (3.5 - v) / KAP - 10.0) - 1e-7; tb = min(t_of_u(ub), 1.0)
    for x in XS:
        P.append([tb, s, x])
P = np.array(P)
T0 = time.time(); c0 = time.process_time()
res = NV.evaluate(1, P, 'T')
may, sure = NV.in_dkappa(1, 'A', P)
lw = res['low']
fr = Fraction(11, 16); nu = KB.dec(1e-5).pow(fr.numerator / fr.denominator)
KB.k3(lw['L'][0], lw['L'][1], lw['L'][2], lw['LR'], lw['H'], KB.dec(1e-4), nu)
k = np.where(sure, np.asarray(KB.k3.lower, float), np.nan)
np.savez(S + '/k3dec/xprobe.npz', P=P, k3lo=k, sure=sure, may=may)
print('%d points, %d sure; %.1f s wall, %.1f CPU-s' % (len(P), int(sure.sum()), time.time() - T0, time.process_time() - c0))
print('k3 lower end at (theta 11/16, s_b 1e-4, mu 1e-5) on u_b(v), provisional background; rows sigma (v), columns x')
print('sigma   v     ' + ' '.join('%8g' % x for x in XS))
K = k.reshape(len(SG), len(XS))
for i, s in enumerate(SG):
    print('%6.3f %5.3f ' % (s, v_of_s(s)) + ' '.join(('%8.1f' % q) if np.isfinite(q) else '       -' for q in K[i]))
i = int(np.nanargmax(k))
print('max %.2f at sigma %g (v %.4f) x %g; L %.2f; ratio %.4f; above 1.08 L: %d, 1.25 L: %d, 1.5 L: %d points' % (
    k[i], P[i, 1], v_of_s(P[i, 1]), P[i, 2], L, k[i] / L, int(np.nansum(k > 1.08 * L)), int(np.nansum(k > 1.25 * L)),
    int(np.nansum(k > 1.5 * L))))
json.dump(dict(sigma=SG, x=XS, v=[v_of_s(s) for s in SG], k3lo=[[None if not np.isfinite(q) else float(q) for q in r] for r in K],
               max=float(k[i]), at=P[i].tolist(), L=L), open(S + '/k3dec/xprobe.json', 'w'), indent=1)
