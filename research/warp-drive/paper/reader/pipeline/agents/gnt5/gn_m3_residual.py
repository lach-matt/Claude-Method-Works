"""GN-M3: infinite-order vanishing of the non-local residual at a face, per family, in the tilted slicing.

Model (flat, on one slice).  M3 = flat R^3 with coordinates (z, y), r = |y|, axis r = 0 (lem:class-leaf in the flat
case).  Leaves are surfaces of revolution z = h(r); with q := r h'/sqrt(1 + h'^2) the leaf equation of
lem:class-leaf (c) reads
    q(r) = - int_0^r rho H(h(rho), rho) d rho,       sigma_L(x) = H(x)/2 + q(r_x)/r_x^2,
a Volterra equation from the axis.  H is the mean-curvature field that the state supplies (H_L[Theta_A]).
The family is A = w+ = t + d_E of lem:class-ellipse-phase; in the flat model of gn_m1_times.py its leaves are
  - in the slices of the chart time t (Tier 3's slicing): the level sets of W = d_E;
  - in the slices of its own closure time t_A (Route M): the level sets of W = |x| + d_E.
The face section of C_out in the slice is the round circle |x| = R_F (t-slicing) or the level set of |x| + d_E through
the face's axis point (t_A slicing, Lemma A).  P is the side |x| > R_F, respectively W > W_F.
The 'true' state has H = H_true, the mean curvature of the level sets of W.  The extension U-hat agrees with it to
order N at the face: H_hat = H_true + eta * s^N, s the signed defining function of the face (s > 0 in P).
Residual at x in P:  Res(x) := sigma[U-hat](x) - sigma_true(x), U-hat's leaf through x being found by shooting from the
axis.  S-T3 T3-3 / S-T5 M6 claim: Res = O(d^N), d = depth of x below the face, when the face section is a leaf.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def foot(z, r, a1, a2):
    t = np.arctan2(r * a1, z * a2)
    for _ in range(60):
        st, ct = np.sin(t), np.cos(t)
        f = (z - a1 * ct) * (-a1 * st) + (r - a2 * st) * (a2 * ct)
        fp = (a1 * st) * (-a1 * st) + (z - a1 * ct) * (-a1 * ct) + (-a2 * ct) * (a2 * ct) + (r - a2 * st) * (-a2 * st)
        dt = f / fp
        t = t - dt
        if abs(dt) < 1e-17:
            break
    return t


def geom(z, r, a1, a2):
    t = foot(z, r, a1, a2)
    st, ct = np.sin(t), np.cos(t)
    yz, yr = a1 * ct, a2 * st
    nz, nr = a2 * ct, a1 * st
    nn = np.hypot(nz, nr); nz /= nn; nr /= nn
    d = (z - yz) * nz + (r - yr) * nr
    kap = a1 * a2 / (a1 ** 2 * st ** 2 + a2 ** 2 * ct ** 2) ** 1.5
    kd = kap / (1 + kap * d)
    Tz, Tr = -nr, nz            # unit tangent
    return d, nz, nr, kd, Tz, Tr, t


def W_and_H(z, r, a1, a2, case):
    """W, dW/dz, dW/dr and H = div_{R^3}(grad W/|grad W|) at (z, r), r > 0."""
    d, nz, nr, kd, Tz, Tr, t = geom(z, r, a1, a2)
    # n^r / r without cancellation: n^r = a1 sin t/|.|, and sin t / r is regular
    nr_over_r = (a1 * np.sin(t) / np.hypot(a2 * np.cos(t), a1 * np.sin(t))) / r
    if case == 'U':                       # W = d_E
        return d, nz, nr, kd + nr_over_r
    R = np.hypot(z, r)
    xz, xr = z / R, r / R
    Gz, Gr = xz + nz, xr + nr
    m = np.hypot(Gz, Gr)
    divG = 2 / R + kd + nr_over_r
    xn = xz * nz + xr * nr
    gz = ((nz - xn * xz) / R + kd * (Tz * xz + Tr * xr) * Tz) / m
    gr = ((nr - xn * xr) / R + kd * (Tz * xz + Tr * xr) * Tr) / m
    H = divG / m - (Gz * gz + Gr * gr) / m ** 2
    return R + d, Gz, Gr, H


def H_true_axis(z, a1, a2, case):
    # limit r -> 0 (even in r): evaluate at a tiny r
    return W_and_H(z, 1e-7, a1, a2, case)[3]


def leaf(z0, rx, Hfun):
    """Integrate the Volterra leaf from the axis point z0 to radius rx with the field Hfun(z, r)."""
    H0 = Hfun(z0, 1e-7)
    r0 = 1e-5
    y0 = [z0 - H0 * r0 ** 2 / 4, -H0 * r0 ** 2 / 2]
    def rhs(r, y):
        h, q = y
        s = q / r
        hp = s / np.sqrt(1 - s * s)
        return [hp, -r * Hfun(h, r)]
    sol = solve_ivp(rhs, [r0, rx], y0, method='DOP853', rtol=1e-13, atol=1e-15)
    return sol.y[0, -1], sol.y[1, -1]


def sigma_state(x_z, x_r, Hfun):
    f = lambda z0: leaf(z0, x_r, Hfun)[0] - x_z
    z0 = brentq(f, x_z - 0.2, x_z + 0.2, xtol=1e-15, rtol=1e-15)
    h, q = leaf(z0, x_r, Hfun)
    return 0.5 * Hfun(x_z, x_r) + q / x_r ** 2


def sigma_true_closed(x_z, x_r, a1, a2, case):
    W, Wz, Wr, H = W_and_H(x_z, x_r, a1, a2, case)
    return 0.5 * H - Wr / (x_r * np.hypot(Wz, Wr))


def run(a1, a2, label, Nord=2, eta=1.0, zF0=5.6):
    print(f"=== {label}: a1={a1}, a2={a2}, face axis point z={zF0}, U-hat - true = eta s^N with N={Nord}")
    for case in ['U', 'T']:
        Htrue = lambda z, r: W_and_H(z, r, a1, a2, case)[3]
        if case == 'U':
            sdef = lambda z, r: np.hypot(z, r) - zF0                     # face: round circle
            zface = lambda r: np.sqrt(zF0 ** 2 - r ** 2)
            name = "t-slicing (Tier 3's slices): face section = round circle, leaves = level sets of d_E"
        else:
            WF = W_and_H(zF0, 1e-9, a1, a2, 'T')[0]
            sdef = lambda z, r, WF=WF: W_and_H(z, r, a1, a2, 'T')[0] - WF   # face: level set of |x| + d_E
            zface = lambda r, WF=WF: brentq(lambda z: W_and_H(z, r, a1, a2, 'T')[0] - WF, zF0 - 0.3, zF0 + 0.3, xtol=1e-15)
            name = "t_A-slicing (Route M): face section = level set of |x| + d_E = an A-leaf"
        Hhat = lambda z, r: Htrue(z, r) + eta * sdef(z, r) ** Nord
        print(f"  [{case}] {name}")
        # validation: the ODE with H_true reproduces the closed-form sigma of the level set
        xz, xr = zface(0.2) + 0.01, 0.2
        val = sigma_state(xz, xr, Htrue) - sigma_true_closed(xz, xr, a1, a2, case)
        print(f"      validation |sigma_ODE[H_true] - sigma_level set| at r=0.2: {abs(val):.2e}")
        print("      r_x    d=0          d=1e-3       d=3e-3       d=1e-2       d=3e-2     slope log|Res|/log d (1e-3..1e-2)")
        for rx in [0.1, 0.2, 0.3]:
            zf = zface(rx)
            row = []
            for d in [0.0, 1e-3, 3e-3, 1e-2, 3e-2]:
                res = sigma_state(zf + d, rx, Hhat) - sigma_true_closed(zf + d, rx, a1, a2, case)
                row.append(res)
            sl = np.log(abs(row[3]) / abs(row[1])) / np.log(10.0) if row[1] != 0 else float('nan')
            print("      %.2f  " % rx + "  ".join("%+.3e" % v for v in row) + "    %.2f" % sl)


if __name__ == '__main__':
    run(0.5, 1 / 3, 'paper ellipse, axis 2', Nord=2)
    run(3.0, 1.0, 'strongly non-round, axis 2', Nord=2)
    run(3.0, 1.0, 'strongly non-round, axis 2', Nord=3)
