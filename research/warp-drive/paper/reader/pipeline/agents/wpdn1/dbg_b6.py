import sys, pickle
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpdn1/code')
import b6
from flint import arb, ctx
ctx.prec = 256; ctx.cap = 400
dv = pickle.load(open('../out/t_conv_40_0.05b.pkl', 'rb'))
rows = dv['rows'][10:12]
xs = [arb(dv['meta']['x'])]
vs = [arb(r['v']) for r in rows]
G, t0, blocks = b6.ghat_grid(b6.ghat.CASE_S1A, '1A', vs, xs)
for iv, rec in enumerate(rows):
    dev = b6.fields_from_dev(rec, xs[0])
    Gp = {key: {c: G[key][c][iv, 0] for c in G[key]} for key in G}
    print({k: (str(Gp[(1, 'R')][k])[:40]) for k in Gp[(1, 'R')]})
    hat = b6.hat_fields(Gp, vs[iv], xs[0], dev['r'], '1A')
    for k in ['g1', 'g2', 'g3', 'W', 'b']:
        print(k, dev[k].a.str(20), hat[k].a.str(20), [g.str(10) for g in dev[k].g], [g.str(10) for g in hat[k].g])
    q = b6.point(dev, hat, xs[0])
    for k in ['eps0', 'eps1', 'dinv', 'Ups', 'e2WUps', 'K1f']:
        print(k, q[k], b6.ub(q[k]))
    print([p for p in q['eps1_parts']])
