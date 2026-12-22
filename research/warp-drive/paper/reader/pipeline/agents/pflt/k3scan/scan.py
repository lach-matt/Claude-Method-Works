"""PREFLIGHT: T-word lower letters of k3 (RIG-LIE2's nodeval, proved at each point) on the boundary of D^kappa, stored per
point so that k3's proved lower end can be re-formed at any (s_b, theta, mu).  Same points as RIG-LIE2's part1c:
u_b(v) = min(u* - kappa (v - 1/2), (7/2 - v)/kappa - 10) - 1e-7, sigma on a grid, x in a list.
The engine modules are imported (read only) from S/rig4l2; bytecode writing must be off (PYTHONDONTWRITEBYTECODE=1).
usage: scan.py CASE SLO SHI STEP X1,X2,.. TAG  -> scan_<CASE>_<TAG>.npz (P, low letters L[3], LR[4], H[3], sure, may)"""
import sys, os, time, math, numpy as np
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
assert os.environ.get('PYTHONDONTWRITEBYTECODE') == '1'
sys.path.insert(0, S + '/rig4l2')
import cells as CL, nodeval as NV
case, slo, shi, step, xs, tag = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), [float(a) for a in sys.argv[5].split(',')], sys.argv[6]
seed = int(case[0]); dom = case[1]
ust = -2.0 if dom == 'A' else -1.1
KAP = 0.01; ch = CL.CHART
t_of_u = lambda u: (math.asinh((u + 1.0) / ch.a) - ch.xa) / ch.h - 1.0
v_of_s = lambda s: (s * (ch.vb - ch.va) + (ch.va + ch.vb)) / 2.0
P = []
nst = int(round((shi - slo) / step))
for i in range(nst + 1):
    s = float(min(max(slo + i * step, -1.0), 1.0)); v = v_of_s(s)
    ub = min(ust - KAP * (v - 0.5), (3.5 - v) / KAP - 10.0) - 1e-7
    tb = min(t_of_u(ub), 1.0)
    for x in xs:
        P.append([tb, s, x])
P = np.array(P)
T0 = time.time()
res = NV.evaluate(seed, P, 'T')
may, sure = NV.in_dkappa(seed, dom, P)
lw = res['low']
np.savez('scan_%s_%s.npz' % (case, tag), P=P, L=np.array(lw['L']), LR=np.array(lw['LR']), H=np.array(lw['H']), sure=sure, may=may,
         time=time.time() - T0)
klo, _ = NV.k3_bounds(res, seed, dom)            # at RIG-LIE2's own constants, for the cross-check against part1c
k = np.where(sure, klo, -np.inf); i0 = int(np.argmax(k))
print('%s %s: %d points, %.1f s; at RIG-LIE2 consts max k3 >= %.2f at %s (sure %s); %d sure' % (case, tag, len(P), time.time() - T0, klo[i0], P[i0].tolist(), sure[i0], int(sure.sum())), flush=True)
