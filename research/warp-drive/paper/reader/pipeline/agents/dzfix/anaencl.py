"""DZ-FIX: the thin-box enclosures at the evaluation's grid points against the record constants DZ1, ZT and the PROVED
suprema over D^kappa, per case: the evaluation's grid for a case is u <= u* (all v, x), which is not D^kappa (the tilt);
'may' = the box may meet D^kappa, 'sure' = provably inside (face.Domain.flags).  usage: anaencl.py"""
import numpy as np, json, sys
sys.path.insert(0, '../g0')
import sources as S0
ch = S0.Chart(-10.0, -1.1, 0.5, 3.5)
DZ1R = {1: 2.19, 2: 1.78}; ZTR = {1: 1.41, 2: 0.93}
DZ1P = {(1, 'A'): 2.13993383686261, (2, 'A'): 1.9582448999488973, (1, 'S'): 2.516179038081249, (2, 'S'): 2.1794841225226826}
ZTP = {(1, 'A'): 0.3252310331511883, (2, 'A'): 0.19211815934722232, (1, 'S'): 1.3278979831576658, (2, 'S'): 0.9245150431171034}
out = {}
for seed in (1, 2):
    try:
        E = np.load('encl_s%d.npz' % seed)
    except FileNotFoundError:
        continue
    n = int(E['done']); P = E['P'][:n]
    u = ch.u_of_t(P[:, 0])
    for dom, ust in (('A', -2.0), ('S', -1.1)):
        g = u <= ust + 1e-9
        may = E['may' + dom][:n].astype(bool); sure = E['sure' + dom][:n].astype(bool)
        d = {}
        for nm, rec, prv in (('DZmax', DZ1R[seed], DZ1P[(seed, dom)]), ('DT', ZTR[seed], ZTP[(seed, dom)])):
            up = E[nm + '_up'][:n]
            d[nm] = dict(grid_max=float(up[g].max()), grid_may_max=float(up[g & may].max()), grid_out_max=(float(up[g & ~may].max()) if np.any(g & ~may) else None),
                         rec=rec, prv=prv, n_above_rec=int(np.sum(up[g] > rec)), n_above_prv=int(np.sum(up[g] > prv)),
                         n_above_prv_may=int(np.sum(up[g & may] > prv)), argmax=P[g][int(np.argmax(up[g]))].tolist())
        dd = E['DDZmax_up'][:n]; ddl = E['DDZmax_lo'][:n]
        d['DDZmax'] = dict(grid_max=float(dd[g].max()), grid_may_max=float(dd[g & may].max()), rel_width_max=float(np.max((dd[g] - ddl[g]) / dd[g])),
                           argmax=P[g][int(np.argmax(dd[g]))].tolist())
        z = E['zfr_up'][:n]
        d['zfr'] = dict(grid_max=float(z[g].max()), grid_may_max=float(z[g & may].max()))
        d['n'] = int(g.sum()); d['n_may'] = int((g & may).sum()); d['n_sure'] = int((g & sure).sum())
        out['%d%s' % (seed, dom)] = d
        print(seed, dom, json.dumps(d))
json.dump(out, open('anaencl.json', 'w'), indent=1)
