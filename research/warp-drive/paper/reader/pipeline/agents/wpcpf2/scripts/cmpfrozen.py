"""compare a cpfmod2 sidecar's Q_raw with a frozen cpfmod sidecar's on the same cells (computed): per cell the count of
quantities equal, tighter (new < frozen) and looser, and the largest relative differences; split leaves (cpf_ns*cpf_nt*cpf_nx >
1) are reported apart, since their Q_raw also takes the split.  usage: cmpfrozen.py RUN NEW OLD [OUT.json]"""
import sys, glob, json, os
import numpy as np
run, new, old = sys.argv[1:4]
out = dict(run=run, new=new, old=old, cells=[])
for f in sorted(glob.glob(os.path.join(run, 'store', 'L??', 'c?????.%s.npz' % new))):
    fo = f.replace('.%s.npz' % new, '.%s.npz' % old)
    if not os.path.exists(fo):
        continue
    E, O = np.load(f), np.load(fo)
    qs = [q for q in E.files if q.endswith('_raw') and q in O.files]
    io = {c: i for i, c in enumerate(O['id'].tolist())}
    for i, cid in enumerate(E['id'].tolist()):
        j = io[cid]
        r = dict(chunk=f.split('/store/')[1][:10], id=cid, split=int(E['cpf_ns'][i] * E['cpf_nt'][i] * (E['cpf_nx'][i] if 'cpf_nx' in E.files else 1)) if 'cpf_ns' in E.files else 1,
                 interior=int(E['cpf_interior'][i]) if 'cpf_interior' in E.files else 0,
                 equal=0, tighter=0, looser=0, inf_new=0, rel=[])
        for q in qs:
            a, b = float(E[q][i]), float(O[q][j])
            if not np.isfinite(a):
                r['inf_new'] += 1; continue
            d = a / b - 1
            r['rel'].append(d)
            r['equal' if a == b else ('tighter' if a < b else 'looser')] += 1
        r['rel_min'], r['rel_max'] = (min(r['rel']), max(r['rel'])) if r['rel'] else (None, None)
        r['F_0_0'] = (float(E['F_0_0_raw'][i]), float(O['F_0_0_raw'][j])) if 'F_0_0_raw' in qs else None
        del r['rel']
        out['cells'].append(r)
        print('%s id %d split %d interior %d: %d equal, %d tighter, %d looser, %d +inf (not computed); rel [%s, %s]; F_0_0 %s'
              % (r['chunk'], cid, r['split'], r['interior'], r['equal'], r['tighter'], r['looser'], r['inf_new'],
                 '%.2e' % r['rel_min'] if r['rel_min'] is not None else '-',
                 '%.2e' % r['rel_max'] if r['rel_max'] is not None else '-', r['F_0_0']))
if len(sys.argv) > 4:
    json.dump(out, open(sys.argv[4], 'w'), indent=1)
