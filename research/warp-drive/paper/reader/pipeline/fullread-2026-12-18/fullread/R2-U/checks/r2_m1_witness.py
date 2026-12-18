#!/usr/bin/env python3
"""Second reader, RR46-m1: the witness phase eq:vlasov-witness near the axes, and the tubes of S.

Independent of the referee's c4 (which takes one-sided limits of theta alone).  Here:
 (a) u itself, restricted to the line (x1, 0, h, 0) through an axis point of {r >= 2} (x1 = 2.5), has
     one-sided h-slopes +k/x1 and -k/x1, k = 3 sin(alpha): not differentiable for alpha != 0.  Controls:
     at alpha = 0 both slopes vanish; at a point off the axes the two one-sided slopes agree.
 (b) the tubes of S: the rays dr/dtau = f w/(1 + m w), dtheta/dtau = f k/(r^2 (1 + m w)) from a grid of
     (r0, alpha) in [2.64, 3.36] x [-0.6, 0.6], followed while r <= 9 - 2 tau (RK4, fine step).  The drift
     |theta - theta0| does not depend on theta0, so on the tubes |theta - pi/4| <= 0.18 + max drift.
     Checks: max drift < 0.3975 (the printed bound), 0.18 + max drift <= 0.5775 < 0.6, min r >= 2.64, exit
     time < 2.49.  Negative control: a threshold below 0.18 + max drift (0.45) must be exceeded.
 (c) the restricted closed set {r >= 2, |theta - pi/4| <= 0.6} is off the axes: rho1, rho2 >= 2 sin(pi/4 - 0.6).
     The distance in theta between the tubes and the boundary of the open set is 0.6 - 0.5775 > 0.
 (d) the (V2) conclusion theta in [0.2078, pi/2 - 0.2078] read literally gives |theta - pi/4| <= 0.57760, which
     is above 0.5775: the bound 0.5775 comes from 0.18 + 0.3975, not from the printed interval.
Tools: mpmath (40 digits for (a)), plain floats with RK4 for (b).  Run: python3 r2_m1_witness.py
"""
import math
import sys
import mpmath as mp

fails = []


def ok(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)


mp.mp.dps = 40


def u_point(x, al):
    """eq:vlasov-witness at the spatial point x = (x1..x4) on the slice tau = 0 (t = -kappa(r))."""
    x1, x2, x3, x4 = x
    rho1 = mp.sqrt(x1**2 + x2**2)
    rho2 = mp.sqrt(x3**2 + x4**2)
    r = mp.sqrt(rho1**2 + rho2**2)
    th = mp.atan2(rho2, rho1)
    k = 3*mp.sin(al)
    kappa = mp.quad(lambda s: (1/s**2)/(1 - 1/s**2), [3, r])      # kappa' = m/f, kappa(3) = 0
    phi = mp.quad(lambda s: mp.sqrt(1 - (1 - 1/s**2)*k**2/s**2)/(1 - 1/s**2), [3, r])
    t = -kappa
    return -t + k*(th - mp.pi/4) + phi


def one_sided(x0, direction, al, h=mp.mpf('1e-12')):
    xp = [a + h*d for a, d in zip(x0, direction)]
    xm = [a - h*d for a, d in zip(x0, direction)]
    u0 = u_point(x0, al)
    return (u_point(xp, al) - u0)/h, (u0 - u_point(xm, al))/h


x1 = mp.mpf('2.5')
al = mp.mpf('0.3')
k = 3*mp.sin(al)
sp_, sm_ = one_sided([x1, 0, 0, 0], [0, 0, 1, 0], al)
print("   (a) slopes of u along x3 at (2.5,0,0,0), alpha = 0.3: right %s, left %s, k/x1 = %s"
      % (mp.nstr(sp_, 12), mp.nstr(sm_, 12), mp.nstr(k/x1, 12)))
ok("(a) right slope = +k/x1", abs(sp_ - k/x1) < mp.mpf('1e-9'))
ok("(a) left slope = -k/x1, so u is not differentiable at the axis point", abs(sm_ + k/x1) < mp.mpf('1e-9'))
c_p, c_m = one_sided([x1, 0, 0, 0], [0, 0, 1, 0], mp.mpf(0))
ok("(a) control alpha = 0 (k = 0): both slopes vanish", abs(c_p) < mp.mpf('1e-9') and abs(c_m) < mp.mpf('1e-9'))
q = 2.5/math.sqrt(2)
o_p, o_m = one_sided([mp.mpf(q), 0, mp.mpf(q), 0], [0, 0, 1, 0], al)
ok("(a) control off the axes (theta = pi/4): one-sided slopes agree", abs(o_p - o_m) < mp.mpf('1e-9'))


# ---------------- (b) rays from S ----------------
def rhs(r, kk):
    f = 1 - 1/r**2
    m = 1/r**2
    w = math.sqrt(1 - f*kk*kk/r**2)
    return f*w/(1 + m*w), f*kk/(r**2*(1 + m*w))


def ray(r0, alpha, dt=1e-3):
    kk = 3*math.sin(alpha)
    r, th, tau = r0, 0.0, 0.0
    worst, rmin = 0.0, r0
    while r <= 9 - 2*tau:
        worst = max(worst, abs(th))
        rmin = min(rmin, r)
        a1 = rhs(r, kk)
        a2 = rhs(r + dt/2*a1[0], kk)
        a3 = rhs(r + dt/2*a2[0], kk)
        a4 = rhs(r + dt*a3[0], kk)
        r += dt/6*(a1[0] + 2*a2[0] + 2*a3[0] + a4[0])
        th += dt/6*(a1[1] + 2*a2[1] + 2*a3[1] + a4[1])
        tau += dt
    return worst, rmin, tau


worst, rmin, tmax, arg = 0.0, 10.0, 0.0, None
for i in range(13):
    r0 = 2.64 + 0.72*i/12
    for j in range(25):
        alpha = -0.6 + 1.2*j/24
        wv, rm, te = ray(r0, alpha)
        if wv > worst:
            worst, arg = wv, (r0, alpha)
        rmin = min(rmin, rm)
        tmax = max(tmax, te)
print("   (b) max drift %.6f at (r0, alpha) = (%.3f, %.3f); min r %.4f; latest exit tau %.4f"
      % (worst, arg[0], arg[1], rmin, tmax))
ok("(b) max drift < 0.3975 (printed bound)", worst < 0.3975)
ok("(b) on the tubes |theta - pi/4| <= 0.18 + max drift <= 0.5775 < 0.6", 0.18 + worst <= 0.5775 < 0.6)
ok("(b) the tubes stay in r >= 2.64 > 2", rmin >= 2.64 - 1e-12)
ok("(b) every ray leaves Omega before tau = 2.49", tmax < 2.49)
ok("(b) negative control: the tubes do exceed |theta - pi/4| = 0.45", 0.18 + worst > 0.45)
ok("(b) negative control: the drift is attained at |alpha| = 0.6, r0 = 2.64",
   abs(abs(arg[1]) - 0.6) < 1e-9 and abs(arg[0] - 2.64) < 1e-9)

# ---------------- (c) the restricted sets are off the axes ----------------
gap_axes = 2*math.sin(math.pi/4 - 0.6)
print("   (c) on {r >= 2, |theta - pi/4| <= 0.6}: rho1, rho2 >= %.4f" % gap_axes)
ok("(c) the closed set of the extension lies off the axes", gap_axes > 0.36)
ok("(c) the tubes lie at positive theta-distance (>= 0.0225) inside the open set", 0.6 - 0.5775 >= 0.0225 - 1e-12)

# ---------------- (d) literal reading of the printed (V2) interval ----------------
lit = math.pi/4 - 0.2078
print("   (d) pi/4 - 0.2078 = %.6f" % lit)
ok("(d) the printed interval gives |theta - pi/4| <= 0.57760 > 0.5775 (cite 0.18 + 0.3975 instead)", lit > 0.5775)
ok("(d) 0.18 + 0.3975 = 0.5775 exactly", abs(0.18 + 0.3975 - 0.5775) < 1e-12)

print("\nfailures:", fails if fails else "none")
sys.exit(1 if fails else 0)
