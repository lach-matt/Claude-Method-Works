"""RIG-S1 dense node sets sized to the memory (levelS holds ~75 kB per node): x = G0w's 15 Gauss nodes and the axes at
+-(1 - EPS) (17 nodes) in both;
  dA2: D_A, t Lobatto 95 (G0w's 48 Lobatto nodes included) restricted to u <= -2 with u = -2 a node, sigma Lobatto 73 (G0w's 37
       included): 2x in u and v, 48 x 73 x 17 = 59,568 nodes;
  dS15: D*, t Lobatto 71, sigma Lobatto 55: 1.5x in u and v (u* = -1.1 a node), 71 x 55 x 17 = 66,385 nodes."""
import sys, os, numpy as np
sys.path.insert(0, '../g0')
import sources as S, evalapp as EA
ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
EPS = float(os.environ.get('RIG_XEPS', '1e-6'))
t_of_u = lambda u: (np.arcsinh((u + 1) / ch.a) - ch.xa) / ch.h - 1
xg = np.sort(np.concatenate([EA.gauss(15), [-1 + EPS, 1 - EPS]]))
for name, tg, sg in (('dA2', np.unique(np.concatenate([EA.nodes(95), [t_of_u(-2.0)]])), EA.nodes(73)), ('dS15', EA.nodes(71), EA.nodes(55))):
    if name == 'dA2':
        tg = tg[ch.u_of_t(tg) <= -2 + 1e-9]
    os.makedirs(name, exist_ok=True)
    np.savez(name + '/grid.npz', tg=tg, sg=sg, xg=xg)
    u = ch.u_of_t(tg)
    print('%s: %d x %d x %d = %d nodes; u in [%.4f, %.4f]' % (name, len(tg), len(sg), len(xg), len(tg) * len(sg) * len(xg), u.min(), u.max()))
