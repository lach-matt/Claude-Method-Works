"""R-P-GRD24 reader: joint eigenvalue / k_dir with M isotropic (P = Q = 0) and kappa'/c < 0.1; also b = 0."""
import numpy as np, scipy.linalg as sl
src = open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpgrd24/work/colcheck.py').read()
exec(src.split('worst = dict(')[0])
for bzero in (False, True):
    out = []
    for it in range(800):
        g = geom()
        R = g['R']; M = R ** 2 * np.eye(3); g['M'] = M; g['lamM'] = R ** 2; g['trMi'] = 3 / R ** 2
        W = sl.qr(rng.normal(size=(6, 6)))[0][:3, :]; g['C'] = W / R
        g['kp'] = g['c'] * float(np.exp(rng.uniform(np.log(1e-3), np.log(0.1))))
        if bzero: g['b'] = 0.0
        k = consts(g); Pm = P1mat(g); L = Xmap(g, k)
        Pbh = np.linalg.inv(sl.sqrtm(sl.block_diag(*([Pm] * 7))).real)
        lj = float(np.linalg.eigvalsh(Pbh @ L.T @ L @ Pbh).max())
        out.append((g['kp'] / g['c'], lj / k['kdir']))
    o = np.array(out)
    print('b=0' if bzero else 'b random', 'n', len(o), 'joint/kdir min %.4f median %.4f max %.6f; 1 - kp/c min %.4f; violations of joint >= (1 - kp/c) kdir: %d'
          % (o[:, 1].min(), np.median(o[:, 1]), o[:, 1].max(), (1 - o[:, 0]).min(), int(np.sum(o[:, 1] < 1 - o[:, 0]))))
