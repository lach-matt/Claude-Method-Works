#!/usr/bin/env python3
"""E1 (scoping, floating point): the target region's geometry in the paper's double-null labels.

Model: the seed (Tangherlini, mu0 = 1) for v <= 1/2, then ingoing Vaidya with the paper's mass law
mu'(v) = (2/9) A^2 env(v)^2 (eq:mu-rate), A = 1, env = sin^4(pi (v - 1/2)/3) on [1/2, 7/2].
In the seed v is the advanced EF time, so along an outgoing generator u = const, dR/dv = (1 - mu(v)/R^2)/2.
R(u, 1/2) from the seed's implicit equation F(R) = e^{v - 2u}(u + 1)/(u - 1), F(R) = e^{2R}(R - 1)/(R + 1).
This is the high-frequency (averaged) geometry, not the solution at 10 l5; it locates the horizons to O(0.01) in u.
"""
import numpy as np
from mpmath import mp, mpf, findroot, exp, log, sin, pi, quad

mp.dps = 30


def env(v):
    v = mpf(v)
    if v <= 0.5 or v >= 3.5:
        return mpf(0)
    return sin(pi * (v - mpf(1) / 2) / 3) ** 4


def mu(v):
    v = mpf(v)
    if v <= 0.5:
        return mpf(1)
    vv = min(v, mpf(3.5))
    return 1 + mpf(2) / 9 * quad(lambda s: env(s) ** 2, [0.5, vv])


def R_seed(u, v):
    u, v = mpf(u), mpf(v)
    rhs = exp(v - 2 * u) * (u + 1) / (u - 1)
    if rhs <= -1:
        return None
    Fz = lambda R: exp(2 * R) * (R - 1) / (R + 1) - rhs
    # bracket: F increasing on (0, inf) from -1 to inf
    lo, hi = mpf('1e-30'), mpf(50)
    for _ in range(200):
        mid = (lo + hi) / 2
        if Fz(mid) > 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


# tabulate mu on a fine grid for the ODE
VG = np.linspace(0.5, 3.5, 3001)
MU = np.array([float(mu(v)) for v in VG])


def mu_f(v):
    if v <= 0.5:
        return 1.0
    if v >= 3.5:
        return MU[-1]
    return float(np.interp(v, VG, MU))


def ray(u, v_end=12.0, h=1e-3):
    """RK4 for dR/dv = (1 - mu/R^2)/2 from v = 1/2; returns (v, R) arrays, stopping at R < 0.05"""
    R = float(R_seed(u, 0.5))
    v = 0.5
    vs, Rs = [v], [R]
    f = lambda v, R: 0.5 * (1 - mu_f(v) / R ** 2)
    while v < v_end - 1e-12:
        k1 = f(v, R); k2 = f(v + h / 2, R + h * k1 / 2); k3 = f(v + h / 2, R + h * k2 / 2); k4 = f(v + h, R + h * k3)
        R += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        v += h
        vs.append(v); Rs.append(R)
        if R < 0.05 or R > 60:
            break
    return np.array(vs), np.array(Rs)


def main():
    mu_end = MU[-1]
    print('mu_end = %.6f (exact 227/192 = %.6f); final horizon radius sqrt(mu_end) = %.5f' %
          (mu_end, 227 / 192, np.sqrt(mu_end)))
    # u_0: the seed reaches v = 1/2 only for u < u_0
    print('seed: R(u, 1/2) at u = -10, -4, -2, -1.3, -1.1, -1.05, -1.02, -1.0, -0.9:',
          ['%.4f' % float(R_seed(u, 0.5)) for u in (-10, -4, -2, -1.3, -1.1, -1.05, -1.02, -1.0, -0.9)])
    # event horizon of the model: bisection on escape
    lo, hi = -1.3, -0.999
    for _ in range(40):
        mid = (lo + hi) / 2
        vs, Rs = ray(mid, v_end=40.0, h=2e-3)
        if Rs[-1] > np.sqrt(mu_end) and Rs[-1] > 1.5:   # escapes
            lo = mid
        else:
            hi = mid
    uH = (lo + hi) / 2
    print('model final event horizon: u_H = %.6f' % uH)
    # apparent horizon on each ingoing cone: R(u, v)^2 = mu(v)
    print('apparent horizon u_AH(v) (R^2 = mu(v) on the cone v), against the record\'s MOTS bands:')
    us = np.linspace(-1.08, -0.995, 341)
    rays = {u: ray(u, v_end=6.0) for u in us}
    for vq in (0.5, 1.0, 1.5, 1.75, 1.9, 2.0, 2.5, 3.0, 3.5, 4.5):
        best = None
        for u in us:
            vs, Rs = rays[u]
            if vs[-1] < vq:
                continue
            R = np.interp(vq, vs, Rs)
            if R * R - mu_f(vq) < 0:      # first trapped ray (u increasing)
                best = u
                break
        print('   v = %.2f: u_AH ~ %s' % (vq, ('%.4f' % best) if best is not None else 'none in range'))
    print('   record (seed 1): v = 1.5: [-1.0070, -1.0035]; v = 1.75: [-1.0121, -1.0056];'
          ' (seed 2): v = 1.5: [-1.0029, -1.0014]; v = 1.9: [-1.0080, -1.0036]')
    # rays: R at v = 2, 3.5, 4.5 and where they end
    print('outgoing generators: R(v) and the v where R reaches 0.05 (model singularity):')
    for u in (-1.3, -1.2, -1.15, -1.1, -1.08, -1.06, -1.05, -1.04, -1.03, -1.02, -1.01, -1.0, -0.99):
        vs, Rs = ray(u, v_end=12.0)
        def at(vq):
            return ('%.3f' % np.interp(vq, vs, Rs)) if vs[-1] >= vq else 'gone'
        end = ('R->0 at v = %.2f' % vs[-1]) if Rs[-1] < 0.06 else ('R(12) = %.2f' % Rs[-1])
        print('   u = %6.3f: R(1/2) = %.4f, R(2) = %s, R(3.5) = %s, R(4.5) = %s, R(7) = %s; %s'
              % (u, Rs[0], at(2.0), at(3.5), at(4.5), at(7.0), end))
    # the redshift: e^{2W} on the seed along u = const at v = 1/2 (the lapse the double-null labels carry)
    print('seed lapse e^{2W} = f(R)/(2 f(-u)) at v = 1/2 and v = 3.5 (seed continued), u = -1.1, -1.05, -1.02:')
    for u in (-1.1, -1.05, -1.02):
        for vq in (0.5, 3.5):
            R = R_seed(u, vq)
            fR = 1 - 1 / R ** 2; fu = 1 - 1 / mpf(u) ** 2
            print('   u = %.2f v = %.1f: R = %.4f, e^{2W} = %.4f' % (u, vq, float(R), float(fR / (2 * fu))))


if __name__ == '__main__':
    main()
