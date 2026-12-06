"""R-SLAB-G: the S_F / S_M validation table of the review's section 6 from validate.py's json (K = 50), set beside the
report's (1, D_A) figures.  usage: v6_table.py JSON"""
import json, sys
o = json.load(open(sys.argv[1]))
E, Ep, Et, T = o['E'], o['Erepro'], o['Et'], o['T']
B = o['B']['tau|50']; Buv = o['B'].get('uv|50', {})
REP = {'SF_o': ('—', -0.0177, +0.0714, +0.0112), 'SF_i': ('—', -0.0203, +0.0903, +0.0139),
       'SM_A': (-0.0202, +0.0289, +0.0000, +0.0363), 'SM_B': (-0.0007, +0.0288, +0.0000, +0.0354)}
NM = {'SF_o': 'S_F, Σ₁ part', 'SF_i': 'S_F, Σ₂ part', 'SM_A': 'S_M, 𝔠^Mq₁ part', 'SM_B': 'S_M, 𝔠^Mq₂ part'}
f = lambda x: '%+.4f' % x
for k in ('SF_o', 'SF_i', 'SM_A', 'SM_B'):
    prev = Et[k] if k in Et else Ep[k]
    i = f(Et[k] - Ep[k]) if k in Et else '—'
    ii = T['uv'][k] - prev; iii = T['tau'][k] - T['uv'][k]; iv = B[k] - T['tau'][k]
    r = REP[k]
    rep = ' / '.join([r[0] if isinstance(r[0], str) else f(r[0])] + [f(x) for x in r[1:]])
    print('| %s | %.4f | %s | %s | %s | %s | %s | %s |' % (NM[k], E[k], f(Ep[k] - E[k]), i, f(ii), f(iii), f(iv), rep))
print('uv|50 S_F:', {k: round(Buv[k] - T['uv'][k], 4) for k in ('SF_o', 'SF_i') if k in Buv})
print('times: T %.0f s; tau|50 S_F %.1f s S_M %.1f s; total %.0f s; refinements S_F %s S_M %s; n_circ %s n_form2 %s; cells %s' % (
    o.get('T_time', 0), B.get('time_SF', 0), B.get('time_SM', 0), o.get('time', 0), B.get('refinements_SF'), B.get('refinements_SM'), B.get('n_circ'), B.get('n_form2'), B.get('cells')))
print('rows', o.get('rows_choice'), 'SMu_check', o.get('SMu_check'), 'checks', o.get('checks'))
print('B(50) - E:', {k: round(B[k] - E[k], 4) for k in E})
