"""RIG-LIE2: where the program's k3 (G0x's levelX = RIG-S1's levelS with every switch off: the growth model; and with
RIG_LAM: RIG-S1's lie5c letters interpolated to G0w's grid) takes its maximum, per case.  Floats (the program's).
usage: anal_k3n.py  -> k3n_anal.json"""
import json, glob, numpy as np
KAP = 0.01
out = {}
CS = {('1', '-2.0'): '1A', ('2', '-2.0'): '2A', ('1', '-1.1'): '1S', ('2', '-1.1'): '2S'}
for fn in sorted(glob.glob('k3n_s*_*.npz')):
    p = fn[:-4].split('_'); sd, us, var = p[1][1:], p[2], p[3]
    Z = np.load(fn)
    tg, sg, xg = Z['tg'], Z['sg'], Z['xg']
    sh = (len(tg), len(sg), len(xg))
    U, V, X, k3 = Z['U'], Z['V'], Z['X'], Z['k3']
    ust = float(us)
    t1 = U + KAP * (V - 0.5); t2 = V + KAP * (U + 10)
    inD = (t1 <= ust) & (t2 <= 3.5)
    def node(i):
        it, js, ix = np.unravel_index(i, sh)
        return dict(i=int(i), t=float(tg[it]), sigma=float(sg[js]), x=float(xg[ix]), u=float(U[i]), v=float(V[i]),
                    in_Dkappa=bool(inD[i]), k3=float(k3[i]), j=int(np.argmax(Z['terms'][:, i])),
                    L=[float(Z['Lk'][k][i]) for k in range(1, 4)], LR=[float(Z['LR'][k][i]) for k in range(4)],
                    H=[float(Z['H'][k][i]) for k in range(3)])
    i = int(np.argmax(k3)); iD = int(np.nonzero(inD)[0][np.argmax(k3[inD])])
    order = np.argsort(-k3)[:12]
    rec = dict(k3_max=float(k3.max()), argmax=node(i), k3_max_in_Dkappa=float(k3[inD].max()), argmax_in_Dkappa=node(iD),
               top12=[node(j) for j in order], n_nodes=int(k3.size), n_in_Dkappa=int(inD.sum()),
               xg=[float(v) for v in xg], sigma_g_minmax=[float(sg.min()), float(sg.max())], t_g_max=float(tg.max()))
    for nm, arr in (('L1', Z['Lk'][1]), ('L2', Z['Lk'][2]), ('L3', Z['Lk'][3]), ('LR0', Z['LR'][0]), ('LR1', Z['LR'][1]), ('H0', Z['H'][0])):
        j = int(np.argmax(arr)); rec['argmax_' + nm] = dict(val=float(arr[j]), **{k: v for k, v in node(j).items() if k in ('t', 'sigma', 'x', 'u', 'v', 'in_Dkappa', 'k3')})
    out[CS[(sd, us)] + '_' + var] = rec
    a = rec['argmax']
    print('%s %-4s K3 %.2f at t %.4f s %.4f x %+.5f (u %.4f v %.4f) inD %s j %d L %s LR %s H %s | in D^k: %.2f' % (
        CS[(sd, us)], var, rec['k3_max'], a['t'], a['sigma'], a['x'], a['u'], a['v'], a['in_Dkappa'], a['j'],
        ['%.4g' % v for v in a['L']], ['%.4g' % v for v in a['LR']], ['%.3g' % v for v in a['H']], rec['k3_max_in_Dkappa']))
json.dump(out, open('k3n_anal.json', 'w'), indent=1)
