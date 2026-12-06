"""RIG-LIE2 part 1c: T-word lower bounds of k3 (nodeval, proved at each point of D^kappa) on the boundary of D^kappa,
u_b(v) = min(u* - kappa (v - 1/2), (7/2 - v)/kappa - 10) (less 1e-7), for sigma on a grid and x in a list.
usage: part1c.py CASE SLO SHI STEP X1,X2,.. TAG  -> part1c_<CASE>_<TAG>.json"""
import sys, json, time, math, numpy as np
import cells as CL, nodeval as NV
case, slo, shi, step, xs, tag = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), [float(a) for a in sys.argv[5].split(',')], sys.argv[6]
seed = int(case[0]); dom = case[1]
ust = -2.0 if dom == 'A' else -1.1
KAP = 0.01; ch = CL.CHART
t_of_u = lambda u: (math.asinh((u + 1.0) / ch.a) - ch.xa) / ch.h - 1.0
v_of_s = lambda s: (s * (ch.vb - ch.va) + (ch.va + ch.vb)) / 2.0
P = []
for s in np.arange(slo, shi + 1e-12, step):
    s = float(min(max(s, -1.0), 1.0)); v = v_of_s(s)
    ub = min(ust - KAP * (v - 0.5), (3.5 - v) / KAP - 10.0) - 1e-7
    tb = min(t_of_u(ub), 1.0)
    for x in xs:
        P.append([tb, s, x])
P = np.array(P)
T0 = time.time()
res = NV.evaluate(seed, P, 'T')
klo, _ = NV.k3_bounds(res, seed, dom)
may, sure = NV.in_dkappa(seed, dom, P)
k = np.where(sure, klo, -np.inf); i0 = int(np.argmax(k))
out = dict(case=case, n=len(P), time_T=time.time() - T0, L=float(klo[i0]), L_at=P[i0].tolist(), L_in_Dkappa=bool(sure[i0]),
           scan=[dict(p=P[i].tolist(), in_Dkappa=bool(sure[i]), k3_lower=float(klo[i])) for i in range(len(P))])
print('%s %s: %d points, %.1f s; L = %.2f at %s (in D^kappa: %s)' % (case, tag, len(P), out['time_T'], klo[i0], P[i0].tolist(), sure[i0]), flush=True)
for x in xs:
    m = (P[:, 2] == x) & sure
    if m.any():
        j = np.nonzero(m)[0][np.argmax(klo[m])]
        print('  x %+.3f: max %.2f at sigma %.4f' % (x, klo[j], P[j, 1]), flush=True)
json.dump(out, open('part1c_%s_%s.json' % (case, tag), 'w'), indent=1)
