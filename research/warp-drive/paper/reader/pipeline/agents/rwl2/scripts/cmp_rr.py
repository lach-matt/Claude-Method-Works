"""R-W-L2: compare a rerun record with W-L2's stored one, stage by stage, bit for bit; and the selection files."""
import json, sys, numpy as np, math
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
a_tag, b_tag, sa, sb = sys.argv[1:5]
A = json.load(open(S + '/wl2/code/out/wdv_%s.json' % a_tag)); B = json.load(open(S + '/rwl2/code/out/wdv_%s.json' % b_tag))
def up6(x): return math.ceil(x * 1e6 + 1e-6) / 1e6
def stages(d):
    st = [('first', d['query']['log10W'], d['query'].get('at_W'), d['query']['levels'])]
    st += [('REF%d' % r['step'], r['log10W'], r['at_W'], r['levels']) for r in d['ref']]
    if d.get('deep'): st.append(('deep', d['deep']['log10W'], d['deep']['at_W'], d['deep']['levels']))
    if d.get('final_covq'): st.append(('covq', d['final_covq']['log10W'], d['final_covq']['at_W'], d['final_covq']['levels']))
    return st
for (na, wa, aa, la), (nb, wb, ab, lb) in zip(stages(A), stages(B)):
    print('%-6s %r %r %s at_W %s levels %s' % (na, wa, wb, 'EQUAL' if wa == wb else 'DIFF', 'EQUAL' if aa == ab else 'DIFF',
                                              'EQUAL' if la == lb else 'DIFF'))
for k in ('points', 'nodes'):
    print(k, 'EQUAL' if json.dumps({x: y for x, y in (A.get(k) or {}).items() if x != 'cpu_s'}, sort_keys=True, default=str) ==
          json.dumps({x: y for x, y in (B.get(k) or {}).items() if x != 'cpu_s'}, sort_keys=True, default=str) else 'DIFF (cpu excluded at top level only)')
print('cover', A['cover'], B['cover'], 'forms', A['n_forms0'], B['n_forms0'], A['n_forms1'], B['n_forms1'])
wl = min(s[1] for s in stages(B)); print('least stage of rerun', repr(wl), 'printed', '%.6f' % up6(wl), '; W-L2 printed', '%.6f' % up6(min(s[1] for s in stages(A))))
print('cpu', B['cpu_s'], 'VmHWM', B['VmHWM_MB'])
Za = np.load(S + '/wl2/code/out/' + sa); Zb = np.load(S + '/rwl2/code/out/' + sb)
for k in sorted(set(Za.files) | set(Zb.files)):
    print('sel', k, 'EQUAL' if (k in Za.files and k in Zb.files and np.array_equal(Za[k], Zb[k])) else 'DIFF')
