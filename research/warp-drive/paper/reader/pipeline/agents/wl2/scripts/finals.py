#!/usr/bin/env python3
"""W-L2: one table of the proved W runs (log10 W, rounded up at the 6th decimal), with the at-W terms of the lowest stage,
the (t, u0) share bound 4.89e-3 g1CSh / krec (section 2.4) and the floors after REF.  usage: finals.py tag ..."""
import json, math, os, sys
OUT = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wl2/code/out'
def up6(x): return math.ceil(x * 1e6 + 1e-6) / 1e6
for tag in sys.argv[1:]:
    fn = os.path.join(OUT, 'wdv_%s.json' % tag)
    if not os.path.exists(fn): print(tag, 'missing'); continue
    d = json.load(open(fn))
    st = [('first', d['query']['log10W'], d['query'].get('at_W'))]
    st += [('REF%d' % r['step'], r['log10W'], r.get('at_W')) for r in d.get('ref') or []]
    if d.get('deep'): st.append(('deep', d['deep']['log10W'], d['deep'].get('at_W')))
    if d.get('final_covq'): st.append(('covq', d['final_covq']['log10W'], d['final_covq'].get('at_W')))
    k, v, at = min(st, key=lambda t: t[1])
    nd = (d.get('nodes') or {}).get('after_ref') or d.get('nodes') or {}
    pt = (d.get('points') or {}).get('after_ref') or {}
    row = ' '.join('%s %.6f' % (a, up6(b)) for a, b, _ in st)
    print('%-18s %s | lowest %s %.6f' % (tag, row, k, up6(v)))
    if at:
        kr = at.get('krec_Pi1L2'); g = at.get('CSh3_g1')
        sh = 4.89e-3 * g / kr if kr and g else None
        print('   at W: krec %.7f g1CSh %.7f C1 %.7f CSf %.7f; share %.4f -> <= %.5f dec; g1CSh below krec by %.4f dec' % (
            kr, g, at.get('C1L2'), at.get('CSf3'), sh, -math.log10(1 - sh), math.log10(kr / g)))
    print('   nodes %s points %s record %.6f over_record %+.6f; cpu %.0f wall %.0f VmHWM %.0f' % (
        ('%.6f' % nd['log10W_nodes']) if 'log10W_nodes' in nd else '-', ('%.6f' % pt['log10W_points']) if 'log10W_points' in pt else '-',
        d['record_log10W'], up6(v) - d['record_log10W'], d['cpu_s'], d['wall_s'], d.get('VmHWM_MB', 0)))
