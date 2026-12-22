"""[WP-Z 2026-12-12: the weights z, zb on the seed radius R_s(u, v), as bfloat's; WPZ_WEIGHTS=approx restores the old.]
lemmaF's 5 x 5 sum-of-norms bound (full = True) at points, beside the exact 4 x 4 (FLOAT; consistency, not containment)"""
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'ref', 'mex', 'g0'))
import sources as S, lemmaF as LF
import bfloat as BF
seed = int(sys.argv[1]); pts = [tuple(float(v) for v in p.split(',')) for p in sys.argv[2].split(';')]; case = sys.argv[3]
Zc = np.load(os.path.join(HERE, '..', 'ref', 'mex', 'g0', BF.APP[seed])); ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
par = BF.par_of(case); k_i, k_o, e_i, e_o, l_v, l_u = par
for p in pts:
    F, U, V, X3 = S.approx_from_cheb({k: Zc[k] for k in Zc.files}, ch, np.array([p[0]]), np.array([p[1]]), np.array([p[2]]), 2)
    geo = LF.pointwise(F, U, V, X3, N=2, full=True)
    Rf = S.seed(U, V, X3, 2)['R'] if BF.WEIGHTS == 'seed' else F['R']     # WP-Z: the (u, v) weights on R_s (WPZ_WEIGHTS=approx: the old)
    R = Rf.val.ravel(); Ru = Rf.deriv_value((1, 0, 0)).ravel(); Rv = Rf.deriv_value((0, 1, 0)).ravel()
    zL = np.exp(k_i) * R ** (-e_i) * np.exp(-l_v * (V.ravel() - 0.5)); zLb = np.exp(k_o) * R ** (-e_o) * np.exp(-l_u * (U.ravel() + 10))
    B, Eo, Ei = LF.assemble(geo, zL, zLb, zL * (-e_i * Rv / R - l_v), zLb * (-e_o * Ru / R - l_u), full=True)
    ex = BF.run(seed, [p], [case])[0]
    B = B[0]
    pairs = [('B_0_0', B[0, 0]), ('B_1_1', B[1, 1]), ('B_0_1', B[0, 1]), ('B_0_3', B[0, 4]), ('B_1_3', B[1, 4]),
             ('B_3_3', B[4, 4]), ('B_0_2', np.hypot(B[0, 2], B[0, 3])), ('B_2_3', np.hypot(B[2, 4], B[3, 4]))]
    for k, v in pairs:
        e = ex['%s_%s' % (k, case)]
        print('%s exact %.6f  lemmaF(full) %.6f  exact <= lemmaF: %s' % (k, e, v, e <= v + 1e-12))
