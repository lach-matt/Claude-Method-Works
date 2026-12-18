"""S-APP (computed): amplitude and decay of the fields minus the exact seed (lem:tl5-seed: F(R) = e^{v-2u}(u+1)/(u-1),
F(R) = e^{2R}(R-1)/(R+1); e^{2W} = (R+1)^2 u^2 e^{v-2u-2R} / (2 R^2 (u-1)^2)), and of G := (F - F_seed)/(v - 1/2)^4,
the form in which the approximant matches the seed's 3-jet on N_0 exactly.  Seed 1, M = 24 run, 3 x 3 elements."""
import numpy as np, json
from tensor3d import coeffs, rate, A_CH
from xdecay import G0
Z = np.load(G0 + 'd1_M24_264.npz'); Z = {k: Z[k] for k in Z.files}
u, v = Z['u'], Z['v']
U, V = np.meshgrid(u, v, indexing='ij')
rhs = np.exp(V - 2 * U) * (U + 1) / (U - 1)
lo = np.full(U.shape, 1 + 1e-15); hi = np.full(U.shape, 60.0)
for _ in range(200):
    mid = 0.5 * (lo + hi); fm = np.exp(2 * mid) * (mid - 1) / (mid + 1)
    lo = np.where(fm > rhs, lo, mid); hi = np.where(fm > rhs, mid, hi)
R0 = 0.5 * (lo + hi)
W0 = 0.5 * np.log((R0 + 1) ** 2 * U ** 2 * np.exp(V - 2 * U - 2 * R0) / (2 * R0 ** 2 * (U - 1) ** 2))
D = dict(Z)
D['R'] = Z['R'] - R0[..., None]; D['W'] = Z['W'] - W0[..., None]
G = dict(D)
q = np.maximum(V - 0.5, 1e-3) ** 4
for k in ('R', 'm', 'n', 'W', 's'):
    G[k] = D[k] / q[..., None]
print('check on v <= 1/2 (seed region): max |R - R_seed| %.1e, |W - W_seed| %.1e' % (np.abs(D['R'][:, v <= 0.5]).max(), np.abs(D['W'][:, v <= 0.5]).max()))
XA, XB = np.arcsinh(-9.0 / A_CH), np.arcsinh(-0.1 / A_CH)
xe = np.linspace(XA, XB, 4); ve = np.linspace(0.5, 3.5, 4)
for a in range(3):
    for b in range(3):
        line = []
        for tag, Y in (('F', Z), ('F-seed', D), ('G', G)):
            if tag == 'G' and b == 0:
                continue      # (v - 1/2)^-4 is ill-conditioned on the data near v = 1/2: not measured there
            C = coeffs(Y, xe[a], xe[a + 1], ve[b], ve[b + 1], 40)
            for k in ('R', 'W'):
                c = np.abs(C[k]); A = c.max()
                r = [rate(c.max(axis=(1, 2)), 1e-13 * A, A), rate(c.max(axis=(0, 2)), 1e-13 * A, A)]
                line.append('%s %s A %.1e rho_t %.1f rho_s %.1f' % (tag, k, A, r[0], r[1]))
        print('u-el %d v-el %d: ' % (a, b) + ' | '.join(line))
