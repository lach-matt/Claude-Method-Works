"""RIG-S1: node sets.  dense2: t, sigma Lobatto with 2(n-1)+1 nodes (G0w's 48 and 37 Lobatto nodes included), the node
t(u = -2) added (D_A's end), x Lobatto 31 (G0w's 15 Gauss nodes are its odd nodes) with the axes at +-(1 - EPS);
g0wchk: G0w's own grid (for the per-node pipeline's reproduction check)."""
import sys, os, numpy as np
sys.path.insert(0, '../g0')
import sources as S, evalapp as EA
ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
EPS = float(os.environ.get('RIG_XEPS', '1e-6'))
def t_of_u(u):
    return (np.arcsinh((u + 1) / ch.a) - ch.xa) / ch.h - 1
os.makedirs('dense2', exist_ok=True); os.makedirs('g0wchk', exist_ok=True)
tg = np.unique(np.concatenate([EA.nodes(95), [t_of_u(-2.0)]])); sg = EA.nodes(73)
xg = np.cos(np.pi * np.arange(31) / 30)[::-1].copy(); xg[0] = -1 + EPS; xg[-1] = 1 - EPS
np.savez('dense2/grid.npz', tg=tg, sg=sg, xg=xg)
np.savez('g0wchk/grid.npz', tg=EA.nodes(48), sg=EA.nodes(37), xg=EA.gauss(15))
u = ch.u_of_t(tg)
print('dense2: %d x %d x %d = %d nodes; u nodes <= -2: %d (last %.6f); G0w nodes included: t %s s %s x %s' % (len(tg), len(sg), len(xg), len(tg) * len(sg) * len(xg),
      (u <= -2 + 1e-9).sum(), u[u <= -2 + 1e-9].max(), np.all(np.min(np.abs(EA.nodes(48)[:, None] - tg[None]), 1) < 1e-12),
      np.all(np.min(np.abs(EA.nodes(37)[:, None] - sg[None]), 1) < 1e-12), np.all(np.min(np.abs(EA.gauss(15)[:, None] - xg[None]), 1) < 1e-12)))
