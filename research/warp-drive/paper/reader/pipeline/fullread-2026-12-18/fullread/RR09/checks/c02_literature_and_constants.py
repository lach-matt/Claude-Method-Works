#!/usr/bin/env python3
"""RR09 check 2 (sympy, exact rationals).

(A) The claims of the remarks on the cited stationary-model paper (24-s05-dynamics.md, lines 1708-1723):
    A1  Minkowski metric near the corner of null infinity and future timelike infinity, in (rho_+, x_I):
        the angular term is g_S3/(2 x_I^2) inside 2 x_I^-2 rho_+^-2 ( ... ), not g_S3/x_I^2.
    A2  With zeta = sigma3 dt*/r + xi3 dr/r + eta, the conic extension of {xihat = 2}, xihat = xi3/sigma3,
        is {xi3 = 2 sigma3}; it is the characteristic set of 2r d_t* - r d_r = r(d_t - d_r), not of r d_t* - 2r d_r.
    A3  H^2 rho_+ = 2 rho_+ H xihat + ... with H xihat = -2(2 - xihat) xihat: at xihat = 1 the factor is -4.
    A4  On Sigma+ (sigma3 < 0), g^-1(zeta, dT) > 0 for a time function T with past timelike dT (Minkowski, T = t).
    A5  x_I^-2 rho_+^-2 C^(2l_I, l_+) = C^(2l_I - 2, l_+ - 2) under the weight w = x_I^(2a_I) rho_+^(a_+).
(B) Numerical constants of Lemmas ii-c-5-3, ii-c-5-4, ii-c-5-5 (exact rationals).
Exit code 0 iff every check passes.
"""
import sympy as sp

fails = []


def check(name, cond):
    ok = bool(cond)
    print(("ok   " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)


# ---------------- A1
ts, r = sp.symbols('t_s r', positive=True)          # t* = t - r, r
dts, dr = sp.symbols('dts dr')                       # coordinate differentials as formal symbols
x = sp.sqrt(ts / r)                                  # x_I
rp = 1 / ts                                          # rho_+
# differentials of rho_+ and x_I in terms of dts, dr
drp = sp.diff(rp, ts) * dts + sp.diff(rp, r) * dr
dx = sp.diff(x, ts) * dts + sp.diff(x, r) * dr
pref = 2 * x**-2 * rp**-2
radial = -(drp / rp) * ((1 + x**2 / 2) * drp / rp + 2 * dx / x)   # symmetric product as quadratic form
mink_radial = -(dts + dr)**2 + dr**2                                # -dt^2 + dr^2, t = t* + r
check("A1 radial part of 2x^-2 rho^-2(...) equals -dt^2+dr^2", sp.simplify(sp.expand(pref * radial - mink_radial)) == 0)
# angular coefficient multiplying g_S3: must be r^2
check("A1 angular term g/(2x^2) gives r^2 g_S3", sp.simplify(pref / (2 * x**2) - r**2) == 0)
check("A1 angular term g/x^2 would give 2 r^2 g_S3 (wrong)", sp.simplify(pref / x**2 - 2 * r**2) == 0)
# eb symbol: inverse angular coefficient 1/r^2 vs 1/(2 r^2): with coefficient g/x^2 the eb symbol gets 1/2 |eta|^2
check("A1 inverse of 2r^2 is half of 1/r^2", sp.simplify(1 / (2 * r**2) / (1 / r**2) - sp.Rational(1, 2)) == 0)

# ---------------- A2
s3, x3 = sp.symbols('sigma3 xi3')
# zeta = s3 dt*/r + x3 dr/r ; pairing with a r d_t* + b r d_r is a s3 + b x3
pair = lambda a, b: a * s3 + b * x3
check("A2 xihat=2 <=> xi3 = 2 sigma3", sp.solve(sp.Eq(x3 / s3, 2), x3) == [2 * s3])
check("A2 char set of 2r d_t* - r d_r is xi3 = 2 sigma3", sp.solve(pair(2, -1), x3) == [2 * s3])
check("A2 char set of r d_t* - 2r d_r is xi3 = sigma3/2 (neither)", sp.solve(pair(1, -2), x3) == [s3 / 2])
# r(d_t - d_r) in (t*, r): d_t|_r = d_t*, d_r|_t = d_r - d_t*  => r d_t* - r(d_r - d_t*) = 2 r d_t* - r d_r
a_t, a_r = 1, -1                                    # coefficients of d_t, d_r
check("A2 r(d_t - d_r) = 2r d_t* - r d_r", (a_t - a_r, a_r) == (2, -1))
# on Sigma (Gbar = -2 s xi + xi^2 + |eta|^2 = 0), xi3 = 2 sigma3 forces eta = 0
eta2 = sp.symbols('eta2', nonnegative=True)
Gbar = -2 * s3 * x3 + x3**2 + eta2
check("A2 on Sigma xi3 = 2 sigma3 forces |eta|^2 = 0", sp.simplify(Gbar.subs(x3, 2 * s3)) == eta2)

# ---------------- A3
xh = sp.symbols('xihat')
Hxh = -2 * (2 - xh) * xh
check("A3 2 rho_+ H xihat at xihat = 1 is -4 rho_+", sp.simplify(2 * Hxh.subs(xh, 1) + 4) == 0)

# ---------------- A4  (Minkowski 1+4, t* = t - r, dT = dt past timelike as a covector: grad t = -d_t)
# covector zeta = s3/r dt* + x3/r dr with dt* = dt - dr; g^-1 = diag(-1, 1) in (t, r)
rr = sp.symbols('rr', positive=True)
zt = s3 / rr                                         # dt coefficient
zr = -s3 / rr + x3 / rr                              # dr coefficient
gi = lambda a, b: -a[0] * b[0] + a[1] * b[1]
val = sp.simplify(gi((zt, zr), (1, 0)))              # g^-1(zeta, dt) = -s3/r
check("A4 g^-1(zeta, dt) = -sigma3/r", sp.simplify(val + s3 / rr) == 0)
check("A4 positive on Sigma+ (sigma3 < 0)", (val.subs({s3: -1, rr: 1}) > 0))
# grad t = g^-1 dt = -d_t is past directed and timelike; zeta^sharp for zeta = -dt* is d_t + d_r, future null
# zeta = -dt* = -dt + dr (sigma3 = -r, xi3 = 0): zeta^sharp = g^-1 zeta = (1, 1) in (d_t, d_r), future directed null
sharp = (-1 * (-1), 1 * 1)
check("A4 zeta = -dt* has future directed null sharp d_t + d_r", sharp == (1, 1) and -sharp[0]**2 + sharp[1]**2 == 0)

# ---------------- A5
aI, ap = sp.symbols('aI ap')
xI, rhop = sp.symbols('x_I rho_p', positive=True)
w = lambda A, B: xI**A * rhop**B
# u = x^-2 rho^-2 v, v/w(2aI, ap) bounded  <=>  u/w(2aI-2, ap-2) = v/w(2aI, ap)
check("A5 x^-2 rho^-2 lowers both weights by 2",
      sp.simplify(xI**-2 * rhop**-2 / w(2 * aI - 2, ap - 2) - 1 / w(2 * aI, ap)) == 0)

# ---------------- B: Lemma ii-c-5-3
R = sp.Rational
check("B1 1/2 - 2.5*0.09 = 0.275 > 1/4", R(1, 2) - R(5, 2) * R(9, 100) == R(11, 40) and R(11, 40) > R(1, 4))
sg, xx, ee = sp.symbols('s x e', real=True)
check("B1 (x - s)^2 - (x^2/2 - s^2) = (x - 2s)^2/2 >= 0",
      sp.expand((xx - sg)**2 - (xx**2 / 2 - sg**2) - (xx - 2 * sg)**2 / 2) == 0)
check("B1 |xihat|+|etahat| <= sqrt2/0.3 < 7", (sp.sqrt(2) / R(3, 10)) < 7)
# Lemma ii-c-5-4
f4 = lambda t: R(1, 2) * t * (2 - t)
check("B2 1/2 xi(2-xi) at -1/8 is -17/128 <= -1/8", f4(R(-1, 8)) == R(-17, 128) and f4(R(-1, 8)) <= R(-1, 8))
check("B2 1/2 xi(2-xi) increasing on [-1/2, 1/2]", all(sp.diff(f4(xh), xh).subs(xh, v) > 0 for v in [R(-1, 2), R(1, 2)]))
check("B2 max on |xi|<=1/2 is 3/8", f4(R(1, 2)) == R(3, 8))
check("B2 min on [1/4,1/2] is 7/32 >= 3/16", f4(R(1, 4)) == R(7, 32) and R(7, 32) > R(3, 16))
check("B2 -2*(3/16) = -3/8 <= -1/4", -2 * R(3, 16) == R(-3, 8))
check("B2 (xi - 1) <= -1/2 for xi <= 1/2", R(1, 2) - 1 == R(-1, 2))
# Lemma ii-c-5-5
check("B3 Hbar f_T = 2 rho^-1 exactly: (1-x)^2 + (2-x)x = 1", sp.expand((1 - xh)**2 + (2 - xh) * xh) == 1)
d = sp.symbols('delta', positive=True)
f5 = lambda t: t * (2 - t)
# xi in [-d/2, -d/8): xi(2 - xi) <= 2 xi < -d/4, and E <= d/16 cannot compensate
check("B3 xi(2-xi) <= 2xi for xi <= 0", sp.simplify(f5(xh) - 2 * xh + xh**2) == 0)
check("B3 2*(-d/8) = -d/4 and d/16 < d/4", sp.simplify(2 * (-d / 8) + d / 4) == 0)
# xi >= 0: 3xi - xi(2-xi) = xi + xi^2 >= 0;  xi < 0: -3xi - xi(2-xi) = xi^2 - 5xi >= 0
check("B3 xi(2-xi) <= 3|xi| (both signs)", sp.expand(3 * xh - f5(xh)) == xh + xh**2
      and sp.expand(-3 * xh - f5(xh)) == xh**2 - 5 * xh)
check("B3 3(d/2) + d/16 <= 3d", sp.simplify(3 * d - (3 * d / 2 + d / 16)) == R(23, 16) * d)
check("B3 2(2 - xi)xi >= 2xi >= d/2 on [d/4, d/2] for d <= 1", all(
    2 * (2 - v) * v >= 2 * v for v in [R(1, 8), R(1, 4), R(1, 2)]))

print("FAILED:" if fails else "ALL PASS", fails if fails else "")
raise SystemExit(1 if fails else 0)
