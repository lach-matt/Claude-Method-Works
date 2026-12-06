"""RIG-LIE2 part 1b: refine the proved lower bound L along the boundary of D^kappa: T-words (nodeval) at the boundary
u_b(v) = min(u* - kappa (v - 1/2), (7/2 - v)/kappa - 10) (less 1e-7) for sigma on a fine grid around part 1's best
point, at x = +-1 (the axis) and +-0.999; then full mode at the best few.
usage: part1b.py CASE [HALF=0.1] [STEP=0.0025] [NFULL=3]  -> part1b_<CASE>.json"""
import sys, json, time, math, numpy as np
import cells as CL, nodeval as NV

case = sys.argv[1]
HALF = float(sys.argv[2]) if len(sys.argv) > 2 else 0.1
STEP = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0025
NFULL = int(sys.argv[4]) if len(sys.argv) > 4 else 3
seed = int(case[0]); dom = case[1]
ust = -2.0 if dom == 'A' else -1.1
KAP = 0.01
ch = CL.CHART
p1 = json.load(open('part1_%s.json' % case))
best = p1['L_at']
t_of_u = lambda u: (math.asinh((u + 1.0) / ch.a) - ch.xa) / ch.h - 1.0
v_of_s = lambda s: (s * (ch.vb - ch.va) + (ch.va + ch.vb)) / 2.0
sg = 1.0 if best[2] > 0 else -1.0
P = []
for s in np.arange(best[1] - HALF, best[1] + HALF + 1e-12, STEP):
    if s < -1 or s > 1: continue
    v = v_of_s(s)
    ub = min(ust - KAP * (v - 0.5), (3.5 - v) / KAP - 10.0) - 1e-7
    tb = min(t_of_u(ub), 1.0)
    for x in (sg * 1.0, sg * 0.999):
        P.append([tb, float(s), x])
P = np.array(P)
T0 = time.time()
res = NV.evaluate(seed, P, 'T')
klo, _ = NV.k3_bounds(res, seed, dom)
may, sure = NV.in_dkappa(seed, dom, P)
tT = time.time() - T0
k = np.where(sure, klo, -np.inf)
order = np.argsort(-k)
i0 = int(order[0])
out = dict(case=case, n=len(P), time_T=tT, L=float(klo[i0]), L_at=P[i0].tolist(), part1_L=p1['L'],
           scan=[dict(p=P[i].tolist(), in_Dkappa=bool(sure[i]), k3_lower=float(klo[i]), low=NV.letters_table(res, i, 'low')) for i in range(len(P))])
print('%s: %d points, T %.1f s; L = %.2f at %s (part 1: %.2f)' % (case, len(P), tT, klo[i0], P[i0].tolist(), p1['L']), flush=True)
sel = [int(i) for i in order[:NFULL]]
if not sel:
    json.dump(out, open('part1b_%s.json' % case, 'w'), indent=1); sys.exit(0)
T1 = time.time()
rf = NV.evaluate(seed, P[sel], 'full')
fl, fu = NV.k3_bounds(rf, seed, dom)
out['full'] = [dict(p=P[i].tolist(), k3_lower=float(klo[i]), k3_upper=float(fu[j]), upp=NV.letters_table(rf, j, 'upp')) for j, i in enumerate(sel)]
out['time_full'] = time.time() - T1
for j, i in enumerate(sel):
    print('  full p %s k3 in [%.2f, %.2f]' % (['%.5f' % v for v in P[i]], klo[i], fu[j]), flush=True)
json.dump(out, open('part1b_%s.json' % case, 'w'), indent=1)
