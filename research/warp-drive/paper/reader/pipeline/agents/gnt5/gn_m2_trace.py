"""GN-M2: the leaf average across tilted slices.  Fixed-time L^2 versus space-time L^2.

Flat model of the non-local term of Route M (S-T5 M4).  Planar variable y in R^2, rho = |y|, radial functions.
Evolution time tau; closure time t_A = tau - a rho^2 (bent to the past, a > 0: M1 (c)).  The leaf arc of the point
(tau, r) is the segment {(tau - a (r^2 - rho^2), rho) : 0 <= rho <= r} of the slice t_A = tau - a r^2 (straight leaves:
the flat, linearised case, where eq:class-leaf-volterra is the average of prop:class-flat-model (b)).
    Af(tau, r) := r^-2 int_0^r 2 rho f(tau - a (r^2 - rho^2), rho) d rho        (average over the arc, weight rho)
Claim tested (S-T5 M4 step 3 says the opposite):
  (i)  sup over slices of BOTH families of ||f||_{L^2} does NOT bound ||Af||_{L^2(Sigma_tau)} at a fixed tau;
  (ii) the space-time norm does: ||Af||_{L^2(slab)} <= ||f||_{L^2(slab')}.
Family f_N: on the slice t of t_A, V(t, rho) = phi(rho/lam(t))/lam(t), lam(t) = max(theta sqrt((tau* - t)/a), lam_min),
for tau* - eps <= t <= tau*, and 0 otherwise; phi(s) = (1 - s^2)^3 on [0, 1).
Also the order-one version: U = N^-1 cos(N z) V with lam_min = N^-1/2: its first derivatives are bounded on all slices,
and d_z A U = -sin(N z) A V, whose norm on Sigma_tau* grows like (log N)^(1/2).
"""
import numpy as np
from scipy import integrate

a = 1.0; theta = 0.5; tau_star = 0.0; eps = 0.25
phi = lambda s: np.where(s < 1, (1 - s * s) ** 3, 0.0)
c_phi = 2 * np.pi * integrate.quad(lambda s: float(phi(s)) ** 2 * s, 0, 1)[0]   # ||V(t)||^2 on every slice
Phi_inf = integrate.quad(lambda s: 2 * s * float(phi(s)), 0, 1)[0]


def lam(t, lam_min):
    return np.maximum(theta * np.sqrt(np.maximum(tau_star - t, 0) / a), lam_min)


def psi(s):
    """smooth step: 1 for s <= 1/2, 0 for s >= 1"""
    s = np.clip(2 * np.asarray(s, dtype=float) - 1, 0, 1)
    return np.where(s <= 0, 1.0, np.where(s >= 1, 0.0, 1.0 / (1.0 + np.exp(1.0 / np.maximum(1 - s, 1e-300) - 1.0 / np.maximum(s, 1e-300)))))


def V(t, rho, lam_min):
    # switched on smoothly over tau* - eps <= t <= tau* - eps/2, off smoothly over tau* <= t <= tau* + a lam_min^2/theta^2
    L = lam(t, lam_min)
    on = psi((tau_star - t) / eps)
    off = psi(np.maximum(t - tau_star, 0) / (a * lam_min ** 2 / theta ** 2) / 2 + 0.5 * (t > tau_star))
    return on * off * phi(rho / L) / L


def f(taup, rho, lam_min):          # f as a function on space-time, (tau', rho)
    return V(taup - a * rho ** 2, rho, lam_min)


def Af_on_sigma(taus, r, lam_min, n=4000):
    rho = np.linspace(0, r, n + 1)
    vals = 2 * rho * f(taus - a * (r * r - rho * rho), rho, lam_min)
    return integrate.simpson(vals, x=rho) / r ** 2


def norm_Af_sigma(taus, lam_min, rmax=0.5, nr=1500):
    # log-spaced r to resolve r ~ lam_min
    rs = np.geomspace(lam_min / 50, rmax, nr)
    A = np.array([Af_on_sigma(taus, r, lam_min) for r in rs])
    return np.sqrt(2 * np.pi * integrate.simpson(A ** 2 * rs, x=rs))


def norm_f_sigma(taup, lam_min, rmax=0.6):
    # f on Sigma_tau' concentrates near rho = 0 when tau' -> tau*; integrate on a log grid
    rs = np.geomspace(1e-9, rmax, 20000)
    vals = f(taup, rs, lam_min) ** 2 * rs
    return np.sqrt(2 * np.pi * integrate.simpson(vals, x=rs))


print(f"model: a={a}, theta={theta}, eps={eps};  ||V(t)||^2 on every t_A slice = {c_phi:.6f}")
print("lam_min     ||Af||^2 on Sigma_tau*    predicted 2 pi theta^2 Phi^2 log(theta rmax/lam_min) + O(1)   sup_tau' ||f||^2_{Sigma_tau'}")
for lam_min in [1e-2, 1e-3, 1e-4, 1e-5, 1e-6]:
    nA = norm_Af_sigma(tau_star, lam_min)
    pred = 2 * np.pi * theta ** 2 * Phi_inf ** 2 * np.log(theta * 0.5 / lam_min)
    taups = tau_star - np.concatenate([np.geomspace(1e-12, eps, 60), [0.0]])
    supf = max(norm_f_sigma(tp, lam_min) ** 2 for tp in taups)
    print(f"{lam_min:8.0e}   {nA**2:12.5f}              {pred:12.5f}                                         {supf:.5f}")

# (ii) space-time norms: Jacobian of (t, y) -> (tau' = t + a|y|^2, y) is 1, so
# ||Af||^2_{L^2(slab)} = int dt ||A_t V(t)||^2 and ||f||^2_{L^2(slab')} = int dt ||V(t)||^2 = eps c_phi.
def slice_hardy_ratio(t, lam_min, rmax=0.6, nr=3000):
    rs = np.geomspace(lam_min / 50, rmax, nr)
    L = lam(t, lam_min)
    # A_t V(t)(r) = r^-2 int_0^r 2 rho phi(rho/L)/L d rho = (L/r^2) Phi(r/L)
    Phi = np.array([integrate.quad(lambda s: 2 * s * float(phi(s)), 0, min(r / L, 1))[0] for r in rs])
    AV = (L / rs ** 2) * Phi
    nAV = 2 * np.pi * integrate.simpson(AV ** 2 * rs, x=rs)
    return nAV / c_phi


print("\n(ii) slice-wise Hardy: ||A_t V(t)||^2 / ||V(t)||^2 on t_A slices (<= 4: the normalised average has L^2 constant 2; the paper's calA of prop:class-flat-model (b) is half of it, constant 1)")
for lam_min in [1e-3, 1e-6]:
    ts = tau_star - np.geomspace(1e-10, eps, 25)
    ratios = [slice_hardy_ratio(t, lam_min) for t in ts]
    slab_A = integrate.simpson(np.array(ratios) * c_phi, x=ts[::-1] if False else ts) if False else None
    print(f"  lam_min={lam_min:.0e}: max ratio {max(ratios):.4f}, min ratio {min(ratios):.4f}"
          f"  -> ||Af||^2_slab <= {max(ratios):.4f} * eps * c_phi = {max(ratios)*eps*c_phi:.5f} (bounded in lam_min)")

# order one: U_N = N^-1 cos(N z) V with lam_min = N^-1/2.  First derivatives of U_N on t_A slices:
#   d_z U = -sin(N z) V,  d_rho U = N^-1 cos(N z) d_rho V,  d_t U = N^-1 cos(N z) d_t V.
print("\norder one: lam_min = N^-1/2; sup_t of N^-1||d_rho V(t)||, N^-1||d_t V(t)|| on t_A slices, and ||Af||^2 on Sigma_tau*")
for N in [1e2, 1e4, 1e6, 1e8]:
    lm = N ** -0.5
    ts = tau_star - np.geomspace(1e-14, eps * 0.999, 200)
    rs = np.geomspace(1e-9, 1.0, 6000)
    best_r = 0; best_t = 0
    for t in ts:
        h = 1e-6 * max(tau_star - t, 1e-12)
        drV = np.gradient(V(t, rs, lm), rs)
        dtV = (V(t + h, rs, lm) - V(t - h, rs, lm)) / (2 * h)
        best_r = max(best_r, np.sqrt(2 * np.pi * integrate.simpson(drV ** 2 * rs, x=rs)) / N)
        best_t = max(best_t, np.sqrt(2 * np.pi * integrate.simpson(dtV ** 2 * rs, x=rs)) / N)
    # the same first derivatives on the tau'-slices (the other family): d_t V at (tau' - a rho^2, rho)
    best_tS = 0
    for tp in tau_star - np.concatenate([np.geomspace(1e-14, eps, 80), [0.0]]):
        rr = np.geomspace(1e-9, 1.0, 6000)
        tt = tp - a * rr ** 2
        h = 1e-6 * np.maximum(tau_star - tt, 1e-12)
        dtV = (V(tt + h, rr, lm) - V(tt - h, rr, lm)) / (2 * h)
        best_tS = max(best_tS, np.sqrt(2 * np.pi * integrate.simpson(dtV ** 2 * rr, x=rr)) / N)
    nA = norm_Af_sigma(tau_star, lm)
    print(f"  N={N:8.0e}: on tau-slices N^-1 sup||d_t V|| = {best_tS:.4f};  N^-1 sup||d_rho V|| = {best_r:.4f},  N^-1 sup||d_t V|| = {best_t:.4f},"
          f"  ||A V||^2_(Sigma_tau*) = {nA**2:.4f}  (||d_z A U||^2 = half of it on average over z)")
