import sys, numpy as np
sys.path.insert(0, '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver')
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/napp1')
import bsio, rep
from scipy.interpolate import RegularGridInterpolator
from numpy.polynomial import chebyshev as Ch
cfg = {}
for l in open(sys.argv[1]):
    t = l.split()
    if t: cfg.setdefault(t[0], []).append(t[1:])
M = int(cfg['M'][0][0]); xs = np.cos(np.pi * np.arange(M + 1) / M)
E = bsio.read_elem(cfg['out'][0][0] + '.elem'); rec = np.load(sys.argv[2]); fld = sys.argv[3]; fi = ['R','m','n','W','s'].index(fld)
u, v, xr = rec['u'], rec['v'], rec['x']; xi_r = np.arcsinh((u + 1) / 0.002)
V = Ch.chebvander(xs, M); C = np.linalg.solve(V, np.eye(M + 1)); Tx = Ch.chebvander(xr, M) @ C
IP = RegularGridInterpolator((xi_r, v), rec[fld].reshape(len(u), len(v), -1), method='cubic')
el = E[0]; xlo, xhi, vlo, vhi = (float(t) for t in cfg['elem'][0][:4])
xin = bsio.element_nodes(xlo, xhi, el['Nt']); vin = bsio.element_nodes(vlo, vhi, el['Ns']); G = el['hi'] + el['lo']
for a in range(el['Nt'] + 1):
    row = []
    for b in range(0, el['Ns'] + 1, 4):
        if not np.any(G[:, a, b] != 0) or xin[a] < xi_r.min(): continue
        U = -1 + 0.002 * np.sinh(xin[a]); Vv = vin[b]
        if Vv < 0.5: continue
        Rs, Ws = rep.seed_RW(np.array([U]), np.array([Vv]))
        F = (Vv - 0.5) ** 4 * (G[fi, a, b] @ Tx.T) + (Rs[0] if fld == 'R' else Ws[0] if fld == 'W' else 0)
        if fld in ('R', 'W'):
            Rh, Wh = rep.seed_RW(np.array([U]), np.array([0.5])); F = F - (Rh[0] if fld == 'R' else Wh[0]) + IP([[xin[a], 0.5]])[0]
        row.append('%.1e' % np.max(np.abs(F - IP([[xin[a], Vv]])[0])))
    if row: print('u=%.3f' % (-1 + 0.002 * np.sinh(xin[a])), ' '.join(row))
print('v:', ' '.join('%.2f' % vin[b] for b in range(0, el['Ns'] + 1, 4) if vin[b] >= 0.5))
