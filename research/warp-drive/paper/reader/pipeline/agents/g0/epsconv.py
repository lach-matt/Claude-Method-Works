"""conversion of a pointwise residual bound |f_ab| <= f (in units of the curvature scale, eq:tl5-residual) into the source
norm of Lemma F0.4 at level 0 (computed, on the seed geometry; weight phi = 0 for eps_r, phi = A + B for eps_w):
eps = 2 [ int du ||Omega^2 2Ric||_{L2(C_u)} + int dv ||sqrt(c) Omega^2 2 Ric||_{L2(Cb_v)} ],  |Ric|_k <= f sqrt(72)/R^4
(|Ric|_k <= Frobenius over the 8 components ~ sqrt(8) f sqrt72/R^4; we use sqrt(8)), int_S dmu = 2 pi^2 R^3."""
import sys, numpy as np
import sources as S
for ustar in (-2.0, -1.5, -1.3, -1.2, -1.1):
    xi = np.linspace(np.arcsinh(-9/0.002), np.arcsinh((ustar+1)/0.002), 400)
    u = -1 + 0.002*np.sinh(xi); v = np.linspace(0.5, 3.5, 301)
    U, V = np.meshgrid(u, v, indexing='ij')
    F = S.seed(U[..., None], V[..., None], np.zeros(U.shape + (1,)), 1)
    R = F['R'].val[..., 0]; O2 = (2 * F['W']).exp().val[..., 0]; c = (1 - 1/U**2)/2
    ric = np.sqrt(8) * np.sqrt(72) / R**4
    dens_o = (O2**2 * (2*ric)**2) * 2*np.pi**2 * R**3          # per unit v on C_u
    dens_i = (c * O2**2 * (2*ric)**2) * 2*np.pi**2 * R**3      # per unit u on Cb_v
    No = np.sqrt(np.trapezoid(dens_o, v, axis=1)); Ni = np.sqrt(np.trapezoid(dens_i, u, axis=0))
    eps = 2 * (np.trapezoid(No, u) + np.trapezoid(Ni, v))
    print('u* = %.2f: eps_r / f = %.1f  (level 0; level 3 adds a factor ~ (1 + sum_j mu^{j/2} (K_rec / lambda)^j))' % (ustar, eps))
