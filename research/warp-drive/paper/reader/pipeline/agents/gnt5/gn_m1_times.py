"""GN-M1: the closure times t_A and the evolution time tau of Route M (S-T5 M1), explicitly, in a flat model.

Model.  Minkowski space R^{4+1}, chart time t (the flat analogue of tau0 = v - R).  Corner sphere at t = 0, |x| = R0.
  C_out = {t = |x| - R0, t >= 0},  C_in = {t = R0 - |x|, t >= 0},  u = t - |x| + R0,  v = t + |x| - R0.
  R0 = 5.1 makes C_in reach R = 1.5 at u = 7.2, as for the paper's background (R >= 5 on C_out, R > 1.5 on C_in).
Families.
  v  (adapted ingoing),  u (adapted outgoing),
  A: w+ = t + d_E  (ingoing type at the axes: crossing on C_out, grazing on C_in),
  B: w- = t - d_E  (outgoing type: crossing on C_in, grazing on C_out),
  E the ellipsoid rho1^2/a1^2 + rho2^2/a2^2 <= 1 of lem:class-ellipse-phase.
Near axis 2 the meridional coordinates are (z, r) = (rho1, rho2); near axis 1 (z, r) = (rho2, rho1) and the
semi-axes are exchanged.
Times (no cut-off inside r < delta):
  t_A := t - g,  t_B := t + g,  g := (|x| - a_ax - d_E)/2,  a_ax := the semi-axis along the axis (a1 at axis 2),
  tau := t + K r^2.
Checks (S-T5 M1 (a)-(d)):
  (b) the face sections of t_A on C_out are A-sections and those of t_B on C_in are B-sections;
  (c) along every A-leaf (B-leaf) in a t_A (t_B) slice, from the axis to its endpoint x, tau increases;
  (a) dtau, dt_A, dt_B are timelike within r < delta;
  Lemma A: the face section of a t_A slice is the A-leaf through its axis point (so P and F are closed under leaves);
  memory depth: tau(x) - tau(axis point of the arc of x).
"""
import math, sys
import mpmath as mp
from ellipse import dE, grad_dE

mp.mp.dps = 30
R0 = mp.mpf('5.1')


def g_fun(z, r, a_ax, a_perp):
    R = mp.sqrt(z * z + r * r)
    return (R - a_ax - dE(z, r, a_ax, a_perp)) / 2


def leaf_z(m, r, a_ax, a_perp, zguess):
    """z with |x| + d_E = m at planar radius r (the A-leaves and B-leaves in their slices, see the docstring)."""
    f = lambda z: mp.sqrt(z * z + r * r) + dE(z, r, a_ax, a_perp) - m
    return mp.findroot(f, zguess)


def check_axis(a_ax, a_perp, K, delta, z0_list, nr=24, label=''):
    out = []
    worst_mono_A = mp.inf; worst_mono_B = mp.inf
    for z0 in z0_list:
        z0 = mp.mpf(z0)
        m = 2 * z0 - a_ax           # value of |x| + d_E on the axis point z0
        rs = [delta * (k + 1) / nr for k in range(nr)]
        zprev = z0
        phiA = [mp.mpf(0)]; phiB = [mp.mpf(0)]
        for r in rs:
            z = leaf_z(m, r, a_ax, a_perp, zprev); zprev = z
            g = g_fun(z, r, a_ax, a_perp)
            phiA.append(g + K * r * r)      # tau - t_A along the A-leaf (constant t_A)
            phiB.append(-g + K * r * r)     # tau - t_B along the B-leaf
        dA = [phiA[i + 1] - phiA[i] for i in range(nr)]
        dB = [phiB[i + 1] - phiB[i] for i in range(nr)]
        # normalised increments: (phi(r_{i+1}) - phi(r_i)) / (r_{i+1}^2 - r_i^2)
        rr = [mp.mpf(0)] + rs
        nA = [dA[i] / (rr[i + 1] ** 2 - rr[i] ** 2) for i in range(nr)]
        nB = [dB[i] / (rr[i + 1] ** 2 - rr[i] ** 2) for i in range(nr)]
        d = z0 - a_ax
        D = (a_perp ** 2 - a_ax ** 2) / (a_perp ** 2 + a_ax * d)
        pred_g = D / (4 * z0)     # g ~ pred_g r^2 along the leaf (deduced in the report)
        out.append((float(z0), float(min(nA)), float(max(nA)), float(min(nB)), float(max(nB)),
                    float(K + pred_g), float(K - pred_g), float(phiA[-1]), float(phiB[-1])))
        worst_mono_A = min(worst_mono_A, min(nA)); worst_mono_B = min(worst_mono_B, min(nB))
    print(f"--- {label}: a_ax={float(a_ax)}, a_perp={float(a_perp)}, K={float(K)}, delta={float(delta)}")
    print("   z0     min/max d(tau)/d(r^2) on A-leaf   min/max on B-leaf     predicted K+-D/(4z0)   memory A, B at r=delta")
    for row in out:
        print("  %5.2f   %+.6f %+.6f          %+.6f %+.6f      %+.6f %+.6f    %.3e %.3e" % row)
    return worst_mono_A, worst_mono_B


def check_faces(a_ax, a_perp, label=''):
    """(b): on C_out, t_A = (w+ - R0 + a_ax)/2 exactly; on C_in, t_B = (R0 - a_ax + w-)/2 exactly."""
    errA = 0; errB = 0
    for Rf in [mp.mpf('5.6'), mp.mpf('6.5'), mp.mpf('7.4')]:          # C_out: R = R0 + v/2
        for th in [mp.mpf('0.01'), mp.mpf('0.05'), mp.mpf('0.1')]:
            z = Rf * mp.cos(th); r = Rf * mp.sin(th)
            t = Rf - R0
            de = dE(z, r, a_ax, a_perp)
            tA = t - (Rf - a_ax - de) / 2
            wp = t + de
            errA = max(errA, abs(tA - (wp - R0 + a_ax) / 2))
    for Rf in [mp.mpf('4.6'), mp.mpf('3.5'), mp.mpf('2.0')]:          # C_in: R = R0 - u/2
        for th in [mp.mpf('0.01'), mp.mpf('0.05'), mp.mpf('0.1')]:
            z = Rf * mp.cos(th); r = Rf * mp.sin(th)
            t = R0 - Rf
            de = dE(z, r, a_ax, a_perp)
            tB = t + (Rf - a_ax - de) / 2
            wm = t - de
            errB = max(errB, abs(tB - (R0 - a_ax + wm) / 2))
    print(f"(b) {label}: max |t_A - (w+ - R0 + a_ax)/2| on C_out = {mp.nstr(errA, 3)};"
          f"  max |t_B - (R0 - a_ax + w-)/2| on C_in = {mp.nstr(errB, 3)}")


def check_lemmaA(a_ax, a_perp, label=''):
    """The face section of {t_A = c} on C_out and the A-leaf of that slice through the face's axis point coincide."""
    worst = 0
    for Rax in [mp.mpf('5.6'), mp.mpf('7.0')]:
        m = 2 * Rax - a_ax
        for r in [mp.mpf('0.1'), mp.mpf('0.3'), mp.mpf('0.5')]:
            # A-leaf point at planar radius r
            z = leaf_z(m, r, a_ax, a_perp, Rax)
            R = mp.sqrt(z * z + r * r)
            # face section of the slice t_A = c through the face axis point (R = Rax, t = Rax - R0):
            c = (Rax - R0) - 0      # g = 0 on the axis
            # is (t = R - R0, z, r) on that slice?  t_A = (R - R0) - g(z, r)
            tA = (R - R0) - g_fun(z, r, a_ax, a_perp)
            worst = max(worst, abs(tA - c))
    print(f"Lemma A {label}: max |t_A(leaf point placed on C_out) - c| = {mp.nstr(worst, 3)} (0 means the leaf lies in the face)")


def check_timelike(a_ax, a_perp, K, delta, label=''):
    worst_tau = -1 + 4 * K * K * delta * delta
    worst_g = 0
    for z0 in [mp.mpf('3.0'), mp.mpf('5.1'), mp.mpf('8.0')]:
        for r in [delta / 4, delta / 2, delta]:
            gz, gr = grad_dE(z0, r, a_ax, a_perp)
            R = mp.sqrt(z0 * z0 + r * r)
            xz, xr = z0 / R, r / R
            ng = mp.sqrt((xz - gz) ** 2 + (xr - gr) ** 2) / 2     # |grad g| = sin(beta/2)
            worst_g = max(worst_g, ng)
    # with tau = t + K r^2 chi(r/delta), |grad(K r^2 chi)| <= K delta (2 + sup|chi'|) on r < delta; sup|chi'| ~ 2.5
    print(f"(a) {label}: eta^-1(dtau,dtau) <= {float(worst_tau):+.4f} on r<delta (no cut-off); "
          f"max |grad g| = {float(worst_g):.4f} so eta^-1(dt_A,dt_A) <= {float(-1 + worst_g**2):+.4f};"
          f" with a cut-off chi, need K*delta*(2+2.5) < 1: K*delta*4.5 = {float(K*delta*4.5):.3f}")


if __name__ == '__main__':
    cases = [
        ('paper ellipse, axis 2', mp.mpf(1) / 2, mp.mpf(1) / 3),
        ('paper ellipse, axis 1', mp.mpf(1) / 3, mp.mpf(1) / 2),
        ('strongly non-round, axis 2', mp.mpf(3), mp.mpf(1)),
        ('strongly non-round, axis 1', mp.mpf(1), mp.mpf(3)),
    ]
    for label, a_ax, a_perp in cases:
        check_faces(a_ax, a_perp, label)
        check_lemmaA(a_ax, a_perp, label)
    print()
    # (c) without bend (K = 0): shows which family needs the bend at which axis
    for label, a_ax, a_perp in cases:
        z0s = ['4.0', '5.1', '6.5', '8.0'] if a_ax < 2 else ['4.5', '5.1', '6.5', '8.0']
        check_axis(a_ax, a_perp, mp.mpf(0), mp.mpf('0.5'), z0s, label=label + ' (K = 0)')
    print()
    # (c) with a bend
    for label, a_ax, a_perp, K in [('paper ellipse, axis 2', mp.mpf(1) / 2, mp.mpf(1) / 3, mp.mpf('0.01')),
                                   ('paper ellipse, axis 1', mp.mpf(1) / 3, mp.mpf(1) / 2, mp.mpf('0.01')),
                                   ('strongly non-round, axis 2', mp.mpf(3), mp.mpf(1), mp.mpf('0.1')),
                                   ('strongly non-round, axis 1', mp.mpf(1), mp.mpf(3), mp.mpf('0.1'))]:
        z0s = ['4.0', '5.1', '6.5', '8.0'] if a_ax < 2 else ['4.5', '5.1', '6.5', '8.0']
        wa, wb = check_axis(a_ax, a_perp, K, mp.mpf('0.5'), z0s, label=label + ' (bent)')
        print(f"   min normalised slope A: {float(wa):+.5f}, B: {float(wb):+.5f}  -> monotone: {wa > 0 and wb > 0}")
        check_timelike(a_ax, a_perp, K, mp.mpf('0.5'), label)
