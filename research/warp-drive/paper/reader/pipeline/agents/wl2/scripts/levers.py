#!/usr/bin/env python3
"""W-L2: one line per stage of each wdv_<tag>.json (first query, REF steps, deep query, covq; points and node floors),
log10 W rounded up at the 6th decimal (ceil(1e6 x + 1e-6) / 1e6, at least 1e-12 above: covers the float log10 (~2e-15) and the entry's last rounding,
both below 1e-15 decades)."""
import json, math, os, sys
OUT = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wl2/code/out'
def up6(x):
    return math.ceil(x * 1e6 + 1e-6) / 1e6 if x is not None else None
def lead(a):
    if not a: return ''
    k = max((k for k in a if k != 'entry_txtPi1L2'), key=lambda k: a[k])
    return '%s %.6f; krec %.6f g1CSh %.6f C1 %.6f CSf %.6f' % (k, a[k], a.get('krec_Pi1L2', 0), a.get('CSh3_g1', 0), a.get('C1L2', 0), a.get('CSf3', 0))
tags = sys.argv[1:] or sorted(f[4:-5] for f in os.listdir(OUT) if f.startswith('wdv_') and f.endswith('.json') and not f.endswith('_ref.json'))
for t in tags:
    fn = os.path.join(OUT, 'wdv_%s.json' % t)
    if not os.path.exists(fn):
        print(t, 'missing'); continue
    d = json.load(open(fn)); sw = d['switches']
    print('== %s  leaf %s  zeta1 %s  FAM1 %s  rates %s  cpu %.0f s  wall %.0f s  VmHWM %.0f MB' % (
        t, sw.get('LEAF', 'wpf'), sw.get('ZETA1'), sw.get('FAM1', 'off'), os.path.basename(str(d.get('rates'))), d['cpu_s'], d['wall_s'], d['VmHWM_MB']))
    print('  first query  %.6f  (%d levels, %d cells)  %s' % (up6(d['query']['log10W']), len(d['query']['levels']), d['query']['levels'][-1]['cells'], lead(d['query'].get('at_W'))))
    for r in d.get('ref') or []:
        print('  REF %d        %.6f  (cover %d)  %s' % (r['step'], up6(r['log10W']), r['cover'], lead(r.get('at_W'))))
    if d.get('deep'):
        q = d['deep']; print('  deep query   %.6f  (%d levels, %d cells, cpu %.0f)  %s' % (up6(q['log10W']), len(q['levels']), q['cells'], q['cpu_s'], lead(q.get('at_W'))))
    if d.get('final_covq'):
        q = d['final_covq']; print('  covq         %.6f  (%d cells, cpu %.0f)  %s' % (up6(q['log10W']), q['cells'], q['cpu_s'], lead(q.get('at_W'))))
    p = d.get('points')
    if p:
        print('  points (first selection) %.6f' % p['log10W_points'] + ('; after REF %.6f' % p['after_ref']['log10W_points'] if p.get('after_ref') else ''))
    n = d.get('nodes')
    if n:
        print('  nodes  ' + ('%.6f' % n['log10W_nodes'] if 'log10W_nodes' in n else '-') + ('; after REF %.6f' % n['after_ref']['log10W_nodes'] if n.get('after_ref') else ''))
