"""the text's number at nodes of the validation cells (float, diag.py): at the (t, sigma) node of each cell where gres5's
k = 3 value at mu = 1 is largest, at the cell's three x-nodes, with p^(i) as the text takes it (sup over 41 x-samples of
(-1, 1); pmode text) and, for the first item of each file, as gres takes it (pmode nodes; must reproduce gres's v5).
usage: vdiag.py seed out/val_sN.json out/vdiag_sN.json [nph]"""
import sys, os, json, glob, time, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import phic as PH
from phic import CL
import diag as DG

seed = int(sys.argv[1]); R = json.load(open(sys.argv[2])); outp = sys.argv[3]; nph = int(sys.argv[4]) if len(sys.argv) > 4 else 4
bg = CL.Background(seed)
res = json.load(open(outp)) if os.path.exists(outp) else []
done = {r['tag'] for r in res}
for n, r in enumerate(R):
    if r['tag'] in done:
        continue
    it = r['item']; el = (it['i'], it['j'])
    best = (-1.0, None)
    for f in sorted(glob.glob(os.path.join(HERE, 'fl', 'run_%s_0' % r['tag'], 'out', '*.npz'))):
        Z = np.load(f, allow_pickle=True); U = np.atleast_1d(Z['U']); V = np.atleast_1d(Z['V'])
        for rr in Z['res']:
            if tuple(rr['el']) != el or abs(rr['mu'] - 1.0) > 1e-12:
                continue
            a = np.where(np.asarray(rr['mask'], bool), np.asarray(rr['v5_Gmax'])[3], -np.inf)
            j = int(np.argmax(a))
            if a[j] > best[0]:
                best = (float(a[j]), (float(U[j]), float(V[j])))
    u, v = best[1]
    t = PH.xi_to_t(math.asinh((u + 1.0) / CL.CHART.a)); s = PH.v_to_s(v)
    xs = list(np.linspace(r['cell'][2][0], r['cell'][2][1], 3))
    side = 'A' if xs[-1] <= 0 else 'B'
    rec = dict(tag=r['tag'], node=(u, v), ts=(t, s), xs=xs, gres_k3=best[0])
    for pmode in (['text', 'nodes'] if n == 0 else ['text']):
        for mu in ([1.0, r['mu_case']] if 'k4' in it and it['k4'] else [1.0]):
            kmax = 3
            T0 = time.time()
            D = DG.point_data(bg, [(t, s, x) for x in xs], PH.LAY[it['lay']]['h'][it['i']], PH.HV[it['j']], mu, kmax, pmode=pmode,
                              xnodes=xs, side=side)
            per = {0: [float(g) for g in D['G0']]}
            for k in range(1, kmax + 1):
                per[k] = []
                for ic in range(len(xs)):
                    b, bw, im = DG.phase_eval(D, k, ic, nph, domain=True)
                    per[k].append((float(b.max()), float(bw)))
            rec['%s|%g' % (pmode, mu)] = dict(per=per, time=time.time() - T0,
                                             Gmax=[max(per[0])] + [max(p[0] for p in per[k]) for k in range(1, kmax + 1)],
                                             Gw=[max(per[0])] + [max(p[1] for p in per[k]) for k in range(1, kmax + 1)])
            print(r['tag'], pmode, mu, 'node', (round(u, 5), round(v, 5)), 'Gmax', ['%.5g' % g for g in rec['%s|%g' % (pmode, mu)]['Gmax']],
                  'Gw', ['%.5g' % g for g in rec['%s|%g' % (pmode, mu)]['Gw']], '%.0f s' % (time.time() - T0), flush=True)
    res.append(rec)
    json.dump(res, open(outp + '.tmp', 'w'), indent=1); os.replace(outp + '.tmp', outp)
