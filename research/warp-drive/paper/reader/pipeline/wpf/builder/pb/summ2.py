"""RIG-S3-A2: print the results of val_o2 and supbb in the form the report uses (reads JSON only)."""
import json, os, sys

def q(v): return '/'.join('%.4g' % x for x in v) if isinstance(v, list) else str(v)

for s in (1, 2):
    fn = 'val_o2_s%d.json' % s
    if not os.path.exists(fn): continue
    J = json.load(open(fn)); P = J['points']
    print('== val_o2 seed %d (n = %d points, h = %s)' % (s, P['n'], J['h']))
    for k, v in P.items():
        if isinstance(v, dict): print('  %-12s %s' % (k, json.dumps(v)))
        elif isinstance(v, list): print('  %-34s %s' % (k, q(v)))
        else: print('  %-12s %s' % (k, v))
    for k, v in J['cells'].items():
        print('  cells %s: n %d, %.0fs, violations %s of %d names; median rel widths %s' % (
            k, v['n'], v['time_s'], v['violations'] or 0, v['n_checked'], ' '.join('%s %.3g' % kv for kv in sorted(v['rel_width_median'].items()))))

for fn in sorted(f for f in os.listdir('.') if f.startswith('sup_s') and f.endswith('.json')):
    J = json.load(open(fn))
    print('== %s: seed %d dom %s order %d grid %s, cover %d, levels %d, %.0fs, done %s' % (fn, J['seed'], J['dom'], J['order'], J['grid'],
          J['cover_cells'], len(J['levels']), J['total_s'], J['done']))
    for k in J['U']:
        print('  %-8s [%.6g, %.6g]  gap %s  at %s' % (k, J['L'][k], J['U'][k], ('%.3g' % J['gap'][k]) if J['gap'][k] is not None else '-', J['L_point'][k]))
    if J.get('extra_sup'):
        print('  extra sup (upper over the cover): ' + ' '.join('%s %.5g' % kv for kv in J['extra_sup'].items()))
