"""compare WP-GF regression checkpoints with p1A's own (read only): every float of every word, k = 0..3, and the cells.
usage: cmp_ckpt.py"""
import json
RUN = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpdp/runs/p1A'
G = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf'
def vals(b):
    return {k: v for k, v in b.items() if isinstance(v, dict)}
def mx(b):
    return max(max([v['Gw']] + list(v.get('GJ', [])) + list(v.get('Gmax_cells', []))) for v in vals(b).values())
for el, b, f in (('1_1', '0', 'r_11.json'), ('1_2', '7', 'r_12.json')):
    o = json.load(open('%s/gphi/el_%s.json' % (RUN, el)))['done'][b]
    r = json.load(open('%s/tests/%s' % (G, f)))['done'][b]
    n = sum(len(v['GJ']) + 1 + len(v.get('Gmax_cells', [])) for v in vals(o).values())
    print('element (%s) batch %s: cells equal %s; %d floats, all equal (repr round trip, so bit for bit): %s; largest stored %.6g, '
          'fixed %.6g; every fixed float <= stored: %s; cpu stored %.1f, fixed run %.1f' % (
        el.replace('_', ','), b, o['cells'] == r['cells'], n, vals(o) == vals(r), mx(o), mx(r),
        all(all(x <= y for x, y in zip(vr['GJ'] + [vr['Gw']] + vr.get('Gmax_cells', []), vo['GJ'] + [vo['Gw']] + vo.get('Gmax_cells', [])))
            for vo, vr in zip(vals(o).values(), vals(r).values())), o['cpu'], r['cpu']))
