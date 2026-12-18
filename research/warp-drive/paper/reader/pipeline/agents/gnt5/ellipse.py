"""Distance to the ellipse rho1^2/a1^2 + rho2^2/a2^2 = 1 in the meridional quarter plane, and helpers.

Used by the GN-M1 and GN-M3 checks.  Pure numpy/mpmath, no project files read.
The point (z, r) := (rho1, rho2).  d_E is the Euclidean distance in R^4 from x to E, which for a
G-invariant x equals the planar distance from (rho1, rho2) to the ellipse (lem:class-ellipse-phase).
"""
import math
import mpmath as mp

mp.mp.dps = 40


def foot_param(z, r, a1, a2):
    """Parameter t in [0, pi/2] of the nearest point y(t) = (a1 cos t, a2 sin t) of the ellipse to (z, r),
    (z, r) outside the ellipse, z, r >= 0.  Newton on the normality condition, in mpmath."""
    z = mp.mpf(z); r = mp.mpf(r); a1 = mp.mpf(a1); a2 = mp.mpf(a2)
    if r == 0:
        return mp.mpf(0)
    if z == 0:
        return mp.pi / 2
    # normality: (x - y(t)) . y'(t) = 0, y'(t) = (-a1 sin t, a2 cos t)
    def f(t):
        return (z - a1 * mp.cos(t)) * (-a1 * mp.sin(t)) + (r - a2 * mp.sin(t)) * (a2 * mp.cos(t))
    t0 = mp.atan2(r * a1, z * a2)  # initial guess
    t = mp.findroot(f, t0)
    return t


def dE(z, r, a1, a2):
    t = foot_param(z, r, a1, a2)
    yz = mp.mpf(a1) * mp.cos(t); yr = mp.mpf(a2) * mp.sin(t)
    return mp.sqrt((mp.mpf(z) - yz) ** 2 + (mp.mpf(r) - yr) ** 2)


def grad_dE(z, r, a1, a2):
    """Unit outer normal at the foot point = gradient of d_E."""
    t = foot_param(z, r, a1, a2)
    yz = mp.mpf(a1) * mp.cos(t); yr = mp.mpf(a2) * mp.sin(t)
    dz = mp.mpf(z) - yz; dr = mp.mpf(r) - yr
    n = mp.sqrt(dz * dz + dr * dr)
    return dz / n, dr / n
