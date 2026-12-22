import sys, os, numpy as np, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phic as PH, diag as DG
from phic import CL, TK
TK.set_order(3)
bg = CL.Background(1)
t, s = -0.18798625, 0.17333335; eps = 2.0 ** -24
idx = PH.basisN(3)
box = [(t - eps, t + eps, s - eps, s + eps)]
pn = DG.p_tables_nodes(bg, t, s, [-0.25, -0.1875, -0.125], 3, eps)
xs = np.linspace(-0.999, 0.999, 41)
pd = DG.p_tables_nodes(bg, t, s, list(xs), 3, eps)
print('alpha  nodes(P,S)   dense41(P,S)  pieces8/32/128 (P)')
res = {}
for npc in (8, 32, 128):
    T0 = time.time(); res[npc] = PH.p_tables(bg, box, 3, npieces=npc); print('npieces', npc, '%.1fs' % (time.time() - T0))
for ia, a in enumerate(idx):
    print(a, '%.3g %.3g | %.3g %.3g | %.3g %.3g %.3g | S %.3g %.3g %.3g' % (pn['P'][ia], pn['S'][ia], pd['P'][ia], pd['S'][ia],
          res[8]['P'][ia, 0], res[32]['P'][ia, 0], res[128]['P'][ia, 0], res[8]['S'][ia, 0], res[32]['S'][ia, 0], res[128]['S'][ia, 0]))
