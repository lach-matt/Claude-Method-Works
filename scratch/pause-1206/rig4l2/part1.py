"""RIG-LIE2 part 1: the engine's thin balls at G0x's maximising nodes (the program's k3 with the growth-model letters:
'base') and at the maxima of the same program with RIG-S1's lie5c letters ('lam'), their D^kappa-boundary and
axis-ward neighbours, and the top nodes; per point the proved lower end of k3 from the T-words (nodeval.py) and, for a
subset, the proved upper end at the point (all words, the triangle bound over the S^3 fibre).
usage: part1.py CASE [NFULL]     CASE in 1A 2A 1S 2S   -> part1_<CASE>.json"""
import sys, json, time, math, numpy as np
import cells as CL, nodeval as NV

case = sys.argv[1]; NFULL = int(sys.argv[2]) if len(sys.argv) > 2 else 6
seed = int(case[0]); dom = case[1]
ust = -2.0 if dom == 'A' else -1.1
KAP = 0.01
A = json.load(open('k3n_anal.json'))
ch = CL.CHART


def t_of_u(u):
    return (math.asinh((u + 1.0) / ch.a) - ch.xa) / ch.h - 1.0


def v_of_s(s):
    return (s * (ch.vb - ch.va) + (ch.va + ch.vb)) / 2.0


pts, tags = [], []
def add(t, s, x, tag):
    p = [float(t), float(s), float(x)]
    for q in pts:
        if max(abs(a - b) for a, b in zip(p, q)) < 1e-12:
            return
    pts.append(p); tags.append(tag)


for var in ('base', 'lam'):
    r = A['%s_%s' % (case, var)]
    a = r['argmax_in_Dkappa']
    g = r['argmax']
    add(g['t'], g['sigma'], g['x'], var + ':rect_argmax')      # the program's own maximising node (may lie outside D^kappa)
    add(a['t'], a['sigma'], a['x'], var + ':argmax')
    for nd in r['top12']:
        if nd['in_Dkappa']:
            add(nd['t'], nd['sigma'], nd['x'], var + ':top')
    for nm in ('L1', 'L2', 'LR1'):
        b = r['argmax_' + nm]
        if b['in_Dkappa']:
            add(b['t'], b['sigma'], b['x'], var + ':argmax_' + nm)
    # boundary of D^kappa in u at the argmax's (sigma, x), and axis-ward x
    sgrid = np.array(r['sigma_grid']) if 'sigma_grid' in r else None
    for (s, x, lab) in ((a['sigma'], a['x'], ''), (g['sigma'], g['x'], 'R')):
        sg = 1.0 if x > 0 else -1.0
        for ds in (0.0, -0.04, 0.04, -0.08, 0.08):
            ss = min(max(s + ds, -1.0), 1.0)
            v = v_of_s(ss)
            ub = ust - KAP * (v - 0.5) - 1e-7
            ub = min(ub, (3.5 - v) / KAP - 10.0 - 1e-7)          # tau_2 <= 7/2
            tb = min(t_of_u(ub), 1.0)
            for xx in ((x, sg * 0.999, sg * 1.0) if ds == 0.0 else (x, sg * 1.0)):
                add(tb, ss, xx, var + ':bdry' + lab)
        for xx in (sg * 0.999, sg * 0.99999, sg * 1.0):
            add(a['t'], a['sigma'], xx, var + ':axisward')
P = np.array(pts)
T0 = time.time()
res = NV.evaluate(seed, P, 'T')
klo, _ = NV.k3_bounds(res, seed, dom)
may, sure = NV.in_dkappa(seed, dom, P)
tT = time.time() - T0
out = dict(case=case, points=[], time_T=tT)
for i in range(len(P)):
    out['points'].append(dict(p=P[i].tolist(), tag=tags[i], in_Dkappa=bool(sure[i]), k3_lower=float(klo[i]),
                              low=NV.letters_table(res, i, 'low')))
inD = np.nonzero(sure)[0]
iL = int(inD[np.argmax(klo[inD])]) if len(inD) else -1
out['L'] = float(klo[iL]) if iL >= 0 else None
out['L_at'] = P[iL].tolist() if iL >= 0 else None
print('%s: %d points, T mode %.1f s; L = %s at %s (%s)' % (case, len(P), tT, out['L'], out['L_at'], tags[iL] if iL >= 0 else ''), flush=True)
# full mode at the argmaxes (base, lam), their boundary points, and the best T point
sel = [i for i, tg in enumerate(tags) if tg.endswith(':rect_argmax') or tg.endswith(':argmax')] + [iL]
bd = [i for i, tg in enumerate(tags) if ':bdry' in tg and sure[i]]
bd = sorted(bd, key=lambda i: -klo[i])
sel += bd
sel = list(dict.fromkeys(sel))[:NFULL]
T1 = time.time()
rf = NV.evaluate(seed, P[sel], 'full')
fl, fu = NV.k3_bounds(rf, seed, dom)
out['time_full'] = time.time() - T1
out['full'] = []
for j, i in enumerate(sel):
    d = dict(p=P[i].tolist(), tag=tags[i], in_Dkappa=bool(sure[i]), k3_lower_T=float(klo[i]), k3_upper=float(fu[j]),
             upp=NV.letters_table(rf, j, 'upp'))
    out['full'].append(d)
    print('  full %-18s p %s inD %d  k3 in [%.1f, %.1f]  upp L %s LR %s H %s' % (tags[i], ['%.5f' % v for v in P[i]], sure[i],
          klo[i], fu[j], ['%.4g' % v for v in d['upp']['L']], ['%.4g' % v for v in d['upp']['LR']], ['%.3g' % v for v in d['upp']['H']]), flush=True)
print('full mode %.1f s for %d points' % (out['time_full'], len(sel)), flush=True)
for i in np.argsort(-klo)[:10]:
    print('  T %-18s p %s inD %d k3_lower %.1f  low L %s' % (tags[i], ['%.5f' % v for v in P[i]], sure[i], klo[i],
          ['%.4g' % v for v in out['points'][i]['low']['L']]), flush=True)
json.dump(out, open('part1_%s.json' % case, 'w'), indent=1)
