import sys, numpy as np
sys.path.insert(0, '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver')
import bsio
def load(fn):
    e = bsio.read_elem(fn)[0]; return (e['hi'], e['lo']), e['filled']
pre = sys.argv[1]; runs = sys.argv[2:]
G = {r: load('%s_%s.elem' % (pre, r)) for r in runs}
for a, b in zip(runs[:-1], runs[1:]):
    ga, fa = G[a]; gb, fb = G[b]
    out = []
    for f, F in enumerate('RmnWs'):
        d = np.abs((ga[0][f] - gb[0][f]) + (ga[1][f] - gb[1][f])).max(); s = np.abs(gb[0][f]).max()
        out.append('%s %.1e' % (F, d / s))
    print('%s vs %s (filled %d/%d): max|dG|/max|G|' % (a, b, fa, fb), ' '.join(out))
