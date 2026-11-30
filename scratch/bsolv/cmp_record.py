"""compare solver element-node values with the record's double-precision run (interpolated), float diagnostics"""
import sys, numpy as np
sys.path.insert(0, '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver')
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/napp1')
import bsio, rep
from scipy.interpolate import RegularGridInterpolator
cfg = {}
for l in open(sys.argv[1]):
    t = l.split()
    if t: cfg.setdefault(t[0], []).append(t[1:])
VMAX = float(sys.argv[3]) if len(sys.argv) > 3 else 9.0
M = int(cfg['M'][0][0]); xs = np.cos(np.pi * np.arange(M + 1) / M)
E = bsio.read_elem(cfg['out'][0][0] + '.elem')
rec = np.load(sys.argv[2])
u, v, xr = rec['u'], rec['v'], rec['x']
xi_r = np.arcsinh((u + 1) / 0.002)
# Chebyshev interpolation in x from Lobatto values to the record's x nodes
from numpy.polynomial import chebyshev as Ch
V = Ch.chebvander(xs, M); C = np.linalg.solve(V, np.eye(M + 1)); Vr = Ch.chebvander(xr, M)
Tx = Vr @ C          # (len(xr), M+1)
names = ['R', 'm', 'n', 'W', 's']
worst = {k: 0 for k in names}
IP = {k: RegularGridInterpolator((xi_r, v), rec[k].reshape(len(u), len(v), -1), method='cubic') for k in names}
where = {}
for e, el in enumerate(E):
    xlo, xhi, vlo, vhi = (float(t) for t in cfg['elem'][e][:4])
    xin = bsio.element_nodes(xlo, xhi, el['Nt']); vin = bsio.element_nodes(vlo, vhi, el['Ns'])
    G = el['hi'] + el['lo']
    for a in range(el['Nt'] + 1):
        for b in range(el['Ns'] + 1):
            if not np.any(G[:, a, b] != 0): continue
            X, Vv = xin[a], vin[b]
            if not (xi_r.min() < X < xi_r.max() and v.min() < Vv < min(v.max(), VMAX)): continue
            U = -1 + 0.002 * np.sinh(X)
            Rs, Ws = rep.seed_RW(np.array([U]), np.array([Vv]))
            for fi, k in enumerate(names):
                F = (Vv - 0.5) ** 4 * (G[fi, a, b] @ Tx.T)
                if k == 'R': F = F + Rs[0]
                if k == 'W': F = F + Ws[0]
                Fr = IP[k]([[X, Vv]])[0]
                d = np.max(np.abs(F - Fr))
                if d > worst[k]: worst[k] = d; where[k] = (round(U, 3), round(Vv, 3))
print('max |solver - record| over filled element nodes:', {k: '%.2e' % w for k, w in worst.items()}); print(where)
