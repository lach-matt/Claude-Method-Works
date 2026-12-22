"""sumI.py: per run of levelI (DK on round 23's headline), the selection record and the geometry ratios."""
import json, os
for N in (6, 4):
    for s, u in ((1, '-2.0'), (2, '-2.0'), (1, '-1.1'), (2, '-1.1')):
        fn = 'levelV_s%d_%d_%s_vq_dDK_w5s.json' % (s, N, u)
        if not os.path.exists(fn):
            print(N, s, u, '-'); continue
        J = json.load(open(fn))['%.2f' % float(u)]
        B = json.load(open('../p23n/levelV_s%d_%d_%s_vq_d_w5s.json' % (s, N, u)))['%.2f' % float(u)]
        sd = J['sd'][str(N)]; g = sd['geo']; v = J['rule']['1|-']; m = B['rule']['1|-']
        same = (v[10], v[22], v[6], v[7], v[9], v[5], v[11], v[13]) == (m[10], m[22], m[6], m[7], m[9], m[5], m[11], m[13])
        print(N, s, u, 'target %.3f base %.3f gain %+.3f' % (v[0], m[0], v[0] - m[0]), 'glob', sd['glob'],
              'kg/k1 %.3f-%.3f' % (min(g['kg_over_k1']), max(g['kg_over_k1'])), 'RR %.4f' % g['RR'],
              'opt same' if same else 'OPT MOVES', 'x', v[22], 'mu', v[10], 's1 %.3g' % v[13])
