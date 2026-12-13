"""WP-PROV: K3, k3^psi(mu), k3^psi(nu) over the written elements of a partial store, per H row (computed, a partial
maximum: the whole-domain K3 is at least this, since it is the maximum over more leaves).  Also the stored k3_<case>
over the same leaves, and the time per leaf.  usage: k3part.py RUN CASE.json [--case 1A]"""
import sys, os, json, time
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storeprov as SP

run, cfn = sys.argv[1], sys.argv[2]
cs = sys.argv[sys.argv.index('--case') + 1] if '--case' in sys.argv else '1A'
St = SP.Store(run, cs)
C = json.load(open(cfn))
out = dict(run=run, case=cfn, rows=[])
for e in sorted(St.E):
    kept = [k for k in range(len(St.c_kind)) if St.c_kind[k] == 0 and tuple(St.c_elem[k]) == e
            and not St.outside(St.c_ex[k][0][0], St.c_ex[k][1][0])]
    try:
        stored = max(St.value_at(int(St.c_lev[k]), int(St.c_idx[k]), 'let:k3_' + cs)[0] for k in kept)
    except SP.Refusal as r:
        out['rows'].append(dict(element=e, refused=str(r)[:200])); continue
    for row in C['rows']:
        t0 = time.process_time()
        r = St.k3_sup(repr(float(row['mu'])), str(Fr(str(row['theta']))), repr(float(row['s_flat'])), kept=kept)
        dt = time.process_time() - t0
        out['rows'].append(dict(element=e, row=row['id'], leaves=len(kept), k3=r['k3'], psi=r['psi'], psinu=r['psinu'],
                                K3_case=row['K3'], stored_k3_case_max=stored, cpu_s=dt, cpu_s_per_leaf=dt / len(kept)))
        print(json.dumps(out['rows'][-1]), flush=True)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out', 'k3part.json'), 'w'), indent=1)
