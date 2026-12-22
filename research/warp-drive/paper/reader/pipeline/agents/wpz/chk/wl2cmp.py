"""WP-Z: W-L2's final at one leaf, new (u, v) weights (S/wpz/wl2/code/out) against W-L2's own (S/wl2/code/out): log10 W
of the first query, after each refinement round, the deep query and covq; the at_W box, the lead and the points."""
import json, sys
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
out = {}
for tag in sys.argv[1:]:
    a = json.load(open(S + '/wpz/wl2/code/out/wdv_%s.json' % tag)); b = json.load(open(S + '/wl2/code/out/wdv_%s.json' % tag))
    def stages(d):
        r = [('first', d['query']['log10W'])] + [('REF %d' % x['step'], x['log10W']) for x in d['ref']]
        r += [('deep', d['deep']['log10W']), ('covq', d['final_covq']['log10W'])]
        return r
    sa, sb = stages(a), stages(b)
    rows = [(n, va, vb, va - vb) for (n, va), (_, vb) in zip(sa, sb)]
    for n, va, vb, dv in rows:
        print('%s %-6s new %.9f old %.9f  change %+.3e' % (tag, n, va, vb, dv))
    for k in ('deep', 'final_covq'):
        print('   %s at_W box same: %s; cells %s / %s; at_W new %s' % (k, a[k].get('at_W_box') == b[k].get('at_W_box'), a[k].get('cells'), b[k].get('cells'),
              json.dumps({kk: round(vv, 7) for kk, vv in a[k].get('at_W', {}).items()})))
    pa, pb = a.get('points') or {}, b.get('points') or {}
    print('   points new %s old %s; cover %s / %s; cpu %.0f / %.0f; VmHWM %.0f' % (pa.get('log10W_points'), pb.get('log10W_points'), a.get('cover'), b.get('cover'), a['cpu_s'], b['cpu_s'], a['VmHWM_MB']))
    out[tag] = dict(stages=rows, at_W_same={k: a[k].get('at_W_box') == b[k].get('at_W_box') for k in ('deep', 'final_covq')},
                    at_W_new={k: a[k].get('at_W') for k in ('deep', 'final_covq')}, points=(pa.get('log10W_points'), pb.get('log10W_points')),
                    cpu=a['cpu_s'], VmHWM=a['VmHWM_MB'])
json.dump(out, open(S + '/wpz/chk/wl2cmp_%s.json' % '_'.join(sys.argv[1:]), 'w'), indent=1)
