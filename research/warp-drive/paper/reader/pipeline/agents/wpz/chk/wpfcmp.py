"""WP-Z: WPF's proved-parts W, new (u, v) weights (S/wpz/wpf/out) against WPF's own run (S/wpf/out), per case: log10 W,
query levels, at_W box and lead, and per query cell the relative change of each letter-free part (same boxes required)."""
import json, sys, numpy as np
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
out = {}
for case in sys.argv[1:]:
    a = json.load(open(S + '/wpz/wpf/out/wpfrun_%s.json' % case)); b = json.load(open(S + '/wpf/out/wpfrun_%s.json' % case))
    A = np.load(S + '/wpz/wpf/out/wpfrun_%s_cells.npz' % case); B = np.load(S + '/wpf/out/wpfrun_%s_cells.npz' % case)
    r = dict(log10W_new=a['log10W'], log10W_old=b['log10W'], dW={k: a['log10W'][k] - b['log10W'][k] for k in a['log10W']},
             cover=(a['cover_cells'], b['cover_cells']), levels=([(l['level'], l['cells']) for l in a['query_levels']], [(l['level'], l['cells']) for l in b['query_levels']]),
             at_W_box_same=a['at_W_box'] == b['at_W_box'], lead=(a['lead_frac'], b['lead_frac']), cpu=(a['cpu_s'], b['cpu_s']))
    r['same_boxes'] = A['boxes'].shape == B['boxes'].shape and bool(np.array_equal(A['boxes'], B['boxes']))
    if r['same_boxes']:
        r['cells'] = {}
        for k in ('CSf', 'CSh', 'CSf3', 'CSh3', 'C1', 'C1L2', 'krec_Pi1L2', 'C1G_Pi1L2', 'CP0_txt', 'entry_txtPi1L2'):
            q = A[k] / B[k] - 1; f = np.isfinite(q)
            i = int(np.argmax(np.where(f, np.abs(q), -1)))
            r['cells'][k] = dict(min=float(q[f].min()), max=float(q[f].max()), med=float(np.median(q[f])), at=A['boxes'][i].tolist())
    out[case] = r
    print(case, 'dW txtPi1L2 %+.3e' % r['dW']['entry_txtPi1L2'], 'new %.9f old %.9f' % (a['log10W']['entry_txtPi1L2'], b['log10W']['entry_txtPi1L2']),
          'cover', r['cover'], 'same boxes', r['same_boxes'], 'at_W same', r['at_W_box_same'], 'lead', a['lead_frac'], b['lead_frac'])
    if r['same_boxes']:
        for k, v in r['cells'].items():
            print('   %-15s rel change min %+.2e med %+.2e max %+.2e' % (k, v['min'], v['med'], v['max']))
    else:
        print('   levels', r['levels'])
json.dump(out, open(S + '/wpz/chk/wpfcmp_%s.json' % '_'.join(sys.argv[1:]), 'w'), indent=1)
