"""GN-M2: the toy model of S-T5 M4, evolved numerically.  One wave field, two transports, a Volterra leaf term on two
foliations, in the orbit space (tau, rho) of a planar R^2 (radial functions; the z direction suppressed).

    phi_tt = phi_rr + phi_r / r - phi + (theta_1 + theta_2)/2
    d_t theta_A + b_A r d_r theta_A = -sigma_A^2/4 + phi_t ,        A = 1, 2
    sigma_A(t, r) := theta_A(t, r) - Av_A theta_A (t, r),
    Av_A f (t, r) := r^-2 int_0^r 2 rho f(t - a_A (r^2 - rho^2), rho) d rho     (the arc in the slice t_A = t - a_A r^2)

b_1 = 0.3, b_2 = -0.2 (transports vanishing on the axis, as rays at an axis run along it), a_1 = 0.5, a_2 = 1.5
(two closure times bent to the past by different amounts).  Initial data at t = 0 with history theta_A = theta_A(0) for
t < 0 (the memory is fed by the data, as in a Cauchy problem started where the non-local term is switched off).
Checks: the energies E_0, E_1 stay bounded, the scheme converges at second order, and nothing is needed but the past.
"""
import numpy as np


def run(N, T=1.0, a=(0.5, 1.5), b=(0.3, -0.2), L=2.5, store_every=1):
    dr = L / N
    r = (np.arange(N + 1) + 0.5) * dr          # cell-centred, r > 0; mirror condition at the axis
    r = r[:-1]
    M = len(r)
    dt = 0.25 * dr
    nt = int(round(T / dt))
    phi = np.exp(-8 * r ** 2) * 0.5
    pi = np.zeros(M)
    th = [0.3 * np.exp(-10 * (r - 0.2) ** 2), 0.2 * np.cos(2 * r) * np.exp(-6 * r ** 2)]
    hist = np.zeros((2, nt + 2, M))                  # history at times 0, dt, 2dt, ...
    hist[0, 0] = th[0]; hist[1, 0] = th[1]
    I, J = np.meshgrid(np.arange(M), np.arange(M), indexing='ij')
    mask = J <= I
    # int_0^{r_i} 2 rho f d rho: full cells j < i (midpoint rule) and the half cell [i dr, r_i] with f(r_i)
    wts = np.where(J < I, 2 * r[None, :] * dr, 0.0) + np.where(J == I, (I + 0.25) * dr ** 2, 0.0)
    wts = wts / (r[:, None] ** 2)

    def ext(f):     # even extension across r = 0 and zero-gradient at r = L
        return np.concatenate([f[:1], f, f[-1:]])

    def lap(f):
        g = ext(f)
        return (g[2:] - 2 * g[1:-1] + g[:-2]) / dr ** 2 + (g[2:] - g[:-2]) / (2 * dr) / r

    def dr_(f):
        g = ext(f)
        return (g[2:] - g[:-2]) / (2 * dr)

    def Av(A, t_now, thA_now, n_now):
        """Average along the arcs.  History is stored at the times k dt, k <= n_now; points of an arc later than
        n_now dt (only inside the current step) are interpolated between hist[n_now] and the current values."""
        tt = np.maximum(t_now - a[A] * (r[:, None] ** 2 - r[None, :] ** 2), 0.0)
        tn = n_now * dt
        k = np.minimum(tt, tn) / dt
        k0 = np.minimum(np.floor(k).astype(int), max(n_now - 1, 0)); w = k - k0
        if n_now == 0:
            past = hist[A, 0][J] * np.ones_like(tt)
        else:
            past = (1 - w) * hist[A, k0, J] + w * hist[A, k0 + 1, J]
        if t_now > tn:
            wl = (tt - tn) / (t_now - tn)
            late = (1 - wl) * hist[A, n_now][J] + wl * thA_now[J]
            vals = np.where(tt > tn, late, past)
        else:
            vals = np.where(tt >= tn, thA_now[J], past)
        return np.sum(wts * vals, axis=1)

    def rhs(t, n, phi, pi, th):
        sig = [th[A] - Av(A, t, th[A], n) for A in (0, 1)]
        dphi = pi
        dpi = lap(phi) - phi + 0.5 * (th[0] + th[1])
        dth = [-b[A] * r * dr_(th[A]) - 0.25 * sig[A] ** 2 + pi for A in (0, 1)]
        return dphi, dpi, dth, sig

    E0 = []; E1 = []; S = []
    t = 0.0
    for n in range(nt):
        # RK2 (Heun) keeps the memory interpolation simple and second order
        d1 = rhs(t, n, phi, pi, th)
        phi1 = phi + dt * d1[0]; pi1 = pi + dt * d1[1]; th1 = [th[A] + dt * d1[2][A] for A in (0, 1)]
        d2 = rhs(t + dt, n, phi1, pi1, th1)
        phi = phi + 0.5 * dt * (d1[0] + d2[0]); pi = pi + 0.5 * dt * (d1[1] + d2[1])
        th = [th[A] + 0.5 * dt * (d1[2][A] + d2[2][A]) for A in (0, 1)]
        t += dt
        hist[0, n + 1] = th[0]; hist[1, n + 1] = th[1]
        w = 2 * np.pi * r * dr
        E0.append(np.sum(w * (pi ** 2 + dr_(phi) ** 2 + phi ** 2 + th[0] ** 2 + th[1] ** 2)))
        E1.append(E0[-1] + np.sum(w * (dr_(pi) ** 2 + lap(phi) ** 2 + dr_(th[0]) ** 2 + dr_(th[1]) ** 2)))
        S.append(max(np.sqrt(np.sum(w * d1[3][A] ** 2)) for A in (0, 1)))
    return r, phi, th, np.array(E0), np.array(E1), np.array(S)


if __name__ == '__main__':
    res = {}
    for N in [50, 100, 200]:
        r, phi, th, E0, E1, S = run(N)
        res[N] = (r, phi, th)
        print(f"N={N:4d}: E0 at t=0+,0.5,1: {E0[0]:.6f} {E0[len(E0)//2]:.6f} {E0[-1]:.6f};"
              f"  E1: {E1[0]:.5f} {E1[len(E1)//2]:.5f} {E1[-1]:.5f};  max_t ||sigma||_L2(Sigma_t): {S.max():.5f}")
    # self-convergence of theta_1 at t = 1 on the coarse grid points (cell-centred grids nest by averaging)
    def coarsen(f):
        return 0.5 * (f[0::2] + f[1::2])
    e1 = np.max(np.abs(coarsen(res[100][2][0]) - res[50][2][0]))
    e2 = np.max(np.abs(coarsen(res[200][2][0]) - res[100][2][0]))
    print(f"self-convergence of theta_1(t=1): |100-50| = {e1:.3e}, |200-100| = {e2:.3e}, order = {np.log2(e1/e2):.2f}")
