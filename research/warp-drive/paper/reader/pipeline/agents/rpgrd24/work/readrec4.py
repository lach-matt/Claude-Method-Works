"""R-P-GRD24 reader: level-four closing parts (read only)."""
import json, math
G = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
for s, u in ((1, '-2.0'), (2, '-2.0'), (1, '-1.1'), (2, '-1.1')):
    for tag, d in (('_vq_d_w5s', 'p23n'), ('_vq_dDK_w5s', 'p24n')):
        v = json.load(open('%s/%s/levelV_s%d_4_%s%s.json' % (G, d, s, u, tag)))['%.2f' % float(u)]['rule']['1|-']
        sf = v[23] - math.log10(8 * math.sqrt(2)); sm = v[24]
        tot = math.log10(10 ** sf + 10 ** sm) if sm is not None else None
        print(s, u, d, 'tgt %.3f' % v[0], 'logSF %.3f logSM %.3f sum %.3f' % (sf, sm, tot), 'v23 %.3f' % v[23],
              'th', v[5], 'x', v[22], 'xa', v[21], 's1 %.4g' % v[13], 'sb', v[9], 'split', v[11], 'mu', v[10], 'pair %.4g %g' % (v[6], v[7]))
