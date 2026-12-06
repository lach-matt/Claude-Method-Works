"""float diagnostic: residual of G0b's global interpolant itself (no element fit), with the regular scheme"""
import sys, numpy as np
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0')
import sources as S0
from jets import Jet, compose_chart
import assemble_f as A
G0 = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0/'
seed = int(sys.argv[1])
Gl = dict(np.load(G0 + ('appC_R528_264_40_48.npz' if seed == 1 else 'appC2_R528_264_40_48.npz')))
ch = S0.Chart(-10.0, -1.1, 0.5, 3.5)
rng = np.random.default_rng(5)
for (ua, ub, va, vb, tag) in ((-10, -4, 0.5, 2, 'far early'), (-10, -4, 2, 3.5, 'far late'), (-10, -4, 3.3, 3.5, 'far, v>3.3'), (-4, -2, 2, 3.5, 'near late')):
    n = 3000
    U = rng.uniform(ua, ub, n); V = rng.uniform(va, vb, n); X = rng.uniform(-0.997, 0.997, n)
    N = 2
    u = Jet.var(0, U, N); v = Jet.var(1, V, N); xj = Jet.var(2, X, N)
    xi = S0.asinh_jet((u + 1) / ch.a); tj = (xi - ch.xa) / ch.h - 1; sj = (2 * v - 4) / 3
    F = {}
    for k in ('R', 'm', 'n', 'W', 's'):
        d = A.eval_poly_derivs(Gl[k], tj.val, sj.val, X, N)
        F[k] = compose_chart(d, tj, sj, xj, N)
    f = A.residual(F, X)
    mx = np.max(np.abs(np.stack([f[ab] for ab in f])), axis=0)
    worst = max(f, key=lambda ab: np.abs(f[ab]).max())
    print('seed %d %-12s global interpolant: max %.2e (%s) median %.2e' % (seed, tag, mx.max(), worst, np.median(mx)))
