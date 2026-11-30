"""Validation (a): the solver's approximant against the record's double-precision runs (dnsolve5.py, G0/G0b's runs),
over a region, by u-bands.  Reference: the Richardson combination (4 F528 - F264)/3 at M = 16, and its own error
estimate |F528 - F264|; the solver's fields are evaluated from its element coefficients (float), the record's by
cubic interpolation in (xi, v), with the interpolation's xi-error removed by subtracting the same interpolation at
v = 1/2 (where both equal the seed to < 2e-8).  usage: cmp_full.py case run.coef rich.npz r528.npz r264.npz"""
import sys, numpy as np
sys.path.insert(0, '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver')
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/napp1')
import approx, rep
from scipy.interpolate import RegularGridInterpolator
from numpy.polynomial import chebyshev as Ch
case, cf = sys.argv[1], sys.argv[2]
rec = np.load(sys.argv[3]); r5 = np.load(sys.argv[4]); r2 = np.load(sys.argv[5])
C = approx.read_coef(cf); L = rep.layout(case)
u, v, xr = rec['u'], rec['v'], rec['x']; xi_r = np.arcsinh((u + 1) / 0.002)
names = ['R', 'm', 'n', 'W', 's']
IP = {k: RegularGridInterpolator((xi_r, v), rec[k].reshape(len(u), len(v), -1), method='cubic') for k in names}
ERR = {k: np.abs(r5[k][::2, ::2] - r2[k]) for k in names}
bands = [(-10, -8), (-8, -6), (-6, -4), (-4, -3), (-3, -2)]
rng = np.random.default_rng(3)
out = {b: {k: [0.0, 0.0] for k in names} for b in bands}
for b in bands:
    for _ in range(60):
        U_ = rng.uniform(*b); V_ = rng.uniform(0.55, 3.45); X = np.arcsinh((U_ + 1) / 0.002)
        # element with the largest partition weight
        ie = int(np.argmin([abs(X - float(m)) / float(h) for m, h in L['xi']])); je = 0 if V_ < 2 else 1
        mx, hx = L['xi'][ie]; mv, hv = L['v'][je]
        t = (X - float(mx)) / float(hx); s = (V_ - float(mv)) / float(hv)
        e = ie * len(L['v']) + je
        Rs, Ws = rep.seed_RW(np.array([U_, U_]), np.array([V_, 0.5]))
        iu = np.argmin(abs(u - U_)); iv = np.argmin(abs(v - V_))
        for f, k in enumerate(names):
            c = C[e][f][..., 0]
            G = np.einsum('i,j,ijk->k', Ch.chebvander(np.array([t]), c.shape[0] - 1)[0], Ch.chebvander(np.array([s]), c.shape[1] - 1)[0], c)
            F = (V_ - 0.5) ** 4 * Ch.chebval(xr, G)
            if k == 'R': F = F + Rs[0]
            if k == 'W': F = F + Ws[0]
            ref = IP[k]([[X, V_]])[0]
            if k in ('R', 'W'): ref = ref - IP[k]([[X, 0.5]])[0] + (Rs[1] if k == 'R' else Ws[1])
            out[b][k][0] = max(out[b][k][0], np.abs(F - ref).max())
            out[b][k][1] = max(out[b][k][1], ERR[k][iu, iv].max())
print('u band       ' + '  '.join('%-24s' % ('%s: |solver - record| (record err)' % k)[:24] for k in names))
for b in bands:
    print('[%5.1f,%5.1f] ' % b + '  '.join('%.1e (%.1e)          ' % tuple(out[b][k]) for k in names))
