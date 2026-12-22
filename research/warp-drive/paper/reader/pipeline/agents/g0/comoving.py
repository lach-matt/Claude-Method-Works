"""co-moving angular coordinates (computed estimate): frame size of the orbit-leaf deformation of the rotations with the
double-null angle (x constant along L; deformation in the Lb-row, prop. to b, frame weight sqrt(c)/Omega) against an angle
co-moving with Lb (deformation in the L-row, prop. to beta~ ~ int_{-10}^u d_v b du', frame weight 1/(sqrt(c) Omega))."""
import numpy as np
import sources as S, evalapp as EA
Z = np.load('appC_R528_264_40_48.npz'); ch = S.Chart(-10., -1.1, .5, 3.5)
tg = EA.nodes(81); sg = EA.nodes(37); xg = EA.gauss(15)
F, U, V, X = S.approx_from_cheb({k: Z[k] for k in Z.files}, ch, tg, sg, xg, 1)
u = U[:, 0, 0]
s = F['s'].val; sv = F['s'].deriv_value((0, 1, 0)); w = 1 - X ** 2
b = w * s; bv = w * sv
O = np.exp(F['W'].val); c = (1 - 1 / U ** 2) / 2
R = F['R'].val; P = (2 * (1 + X) * F['m'].val - (1 - X) * F['n'].val) / 3; Q = (2 * (1 - X) * F['n'].val - (1 + X) * F['m'].val) / 3
ez = R * np.exp(-(P + Q)) / (2 * np.sqrt(w))
o = np.argsort(u)
bt = np.zeros_like(b)
for k in range(1, len(u)):
    i0, i1 = o[k - 1], o[k]
    bt[i1] = bt[i0] + 0.5 * (bv[i0] + bv[i1]) * (u[i1] - u[i0])
cur = np.sqrt(c) / O * np.abs(b) * ez
com = np.abs(bt) * ez / (np.sqrt(c) * O)
print('max frame-weighted orbit-leaf size: current (x along L) %.3f; co-moving with Lb %.3f; ratio of maxima %.1f' % (cur.max(), com.max(), com.max() / cur.max()))
for um in (-2.0, -1.3):
    sel = U <= um
    print('  on u <= %.1f: current %.3f, co-moving %.3f' % (um, cur[sel].max(), com[sel].max()))
