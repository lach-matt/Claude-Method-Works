"""R-P-GRD24 reader: the joint generalized eigenvalue of |X_gamma x|^2 against sum P1, relative to k_dir, by kappa'/c."""
import numpy as np, scipy.linalg as sl
src = open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpgrd24/work/colcheck.py').read()
exec(src.split('worst = dict(')[0])
rows = []
for it in range(3000):
    g = geom(); k = consts(g); Pm = P1mat(g)
    L = Xmap(g, k)
    Pbig = sl.block_diag(*([Pm] * 7)); Pbh = np.linalg.inv(sl.sqrtm(Pbig).real)
    lj = float(np.linalg.eigvalsh(Pbh @ L.T @ L @ Pbh).max())
    ev = np.linalg.eigvalsh(g['M']); aniso = ev.max() / ev.min()
    rows.append((g['kp'] / g['c'], lj / k['kdir'], aniso))
r = np.array(rows)
for lo, hi in ((0, 0.1), (0.1, 1), (1, 10), (10, 1e9)):
    m = (r[:, 0] >= lo) & (r[:, 0] < hi)
    if m.any():
        iso = m & (r[:, 2] < 1.5)
        print('kp/c in [%g,%g): n %d, min joint/kdir %.4f, median %.4f; with M nearly isotropic (n %d) min %s' % (
            lo, hi, m.sum(), r[m, 1].min(), np.median(r[m, 1]), iso.sum(), ('%.4f' % r[iso, 1].min()) if iso.any() else '-'))
