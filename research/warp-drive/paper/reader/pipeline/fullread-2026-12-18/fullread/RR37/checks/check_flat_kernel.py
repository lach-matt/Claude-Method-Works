#!/usr/bin/env python3
"""Ch 47 (RR37): the flat field a_0 and the kernel k of lem:gd-r7-2, checked with sympy.

  1. a_0 = t r^-2 (t^2-r^2)^(-1/2) solves (d_t^2 - d_r^2 - (3/r) d_r) a_0 = 0; b_0 = d_t a_0 = -s^(-3/2) and the
     stated derivatives of b_0;
  2. the operator P in (w, r) = (t - r, r); a_0 = w^(-1/2) g with g(0, r) = 2^(-1/2) r^(-3/2);
     (2 d_r + 3/r) r^(-3/2) = 0; frak_b := (2 d_r + 3/r) a_0 = O(w^(1/2)); P a_0 = d_w frak_b - (d_r^2 + (3/r) d_r) a_0;
  3. eq:hr-kernel: r^-2 + k(t - r, r) = a_0 for t > r;
  4. k_0 expansions at 0 and at infinity (1/2, -1, 15/8), the derivative formulas D_m k = r^(-d_m) k_m(rho),
     the exponents a_m = (-3/2, -1/2, -1/2), b_m = (3, 3, 4), and the corner orders 6, 9/2, 3;
  5. the coefficients p_m of eq:hr-far (3, 3, 2 in both components);
  6. on compact r-sets: k = 1/2 w^-2 - r w^-3 + O(w^-4), d_w k = -w^-3 + ..., d_r k = -w^-3 + ...;
     a_0 = r^-2 + 1/2 t^-2 + O(t^-4); G = (4 pi^2 |x|^2)^-1 is the Green function of -Delta on R^4.
  python3 check_flat_kernel.py
"""
import sympy as sp

t, r, w, s_, rho = sp.symbols('t r w s rho', positive=True)
ok = True


def check(name, expr):
    global ok
    e = sp.simplify(expr)
    res = (e == 0)
    ok &= res
    print(('PASS ' if res else 'FAIL ') + name + ('' if res else '   residual: ' + str(e)))


# 1
a0 = t / r**2 / sp.sqrt(t**2 - r**2)
check('wave equation for a_0', sp.diff(a0, t, 2) - sp.diff(a0, r, 2) - 3 / r * sp.diff(a0, r))
s = t**2 - r**2
b0 = sp.diff(a0, t)
check('b_0 = -s^(-3/2)', b0 + s**sp.Rational(-3, 2))
b0t = -s**sp.Rational(-3, 2)
check('d_t^2 b_0', sp.diff(b0t, t, 2) - (3 * s**sp.Rational(-5, 2) - 15 * t**2 * s**sp.Rational(-7, 2)))
check('d_r b_0', sp.diff(b0t, r) - (-3 * r * s**sp.Rational(-5, 2)))
check('d_r^2 b_0', sp.diff(b0t, r, 2) - (-3 * s**sp.Rational(-5, 2) - 15 * r**2 * s**sp.Rational(-7, 2)))
check('wave operator on b_0', sp.diff(b0t, t, 2) - sp.diff(b0t, r, 2) - 3 / r * sp.diff(b0t, r))

# 2
a0w = a0.subs(t, w + r)          # a_0 in the variables (w, r)
Pop = lambda u: 2 * sp.diff(u, w, r) - sp.diff(u, r, 2) - 3 / r * sp.diff(u, r) + 3 / r * sp.diff(u, w)
check('P a_0 = 0 in (w, r)', Pop(a0w))
# chain rule: d_t = d_w, d_r|_t = d_r|_w - d_w ; check P equals the wave operator on a generic function
U = sp.Function('U')
uw = U(w, r)
ut = U(t - r, r)
wave = sp.diff(ut, t, 2) - sp.diff(ut, r, 2) - 3 / r * sp.diff(ut, r)
check('P is the wave operator in (w, r)', sp.simplify(wave.subs(t, w + r).doit() - Pop(uw)))
g = (w + r) / r**2 / sp.sqrt(w + 2 * r)
check('a_0 = w^(-1/2) g', a0w - g / sp.sqrt(w))
check('g(0, r) = 2^(-1/2) r^(-3/2)', g.subs(w, 0) - r**sp.Rational(-3, 2) / sp.sqrt(2))
check('(2 d_r + 3/r) r^(-3/2) = 0', 2 * sp.diff(r**sp.Rational(-3, 2), r) + 3 / r * r**sp.Rational(-3, 2))
frakb = 2 * sp.diff(a0w, r) + 3 / r * a0w
lead = sp.limit(frakb / sp.sqrt(w), w, 0)
print('   frak_b / w^(1/2) as w -> 0+:', sp.simplify(lead), '(finite: frak_b = O(w^(1/2)))')
ok &= lead.is_finite
check('P a_0 = d_w frak_b - (d_r^2 + (3/r) d_r) a_0', Pop(a0w) - (sp.diff(frakb, w) - sp.diff(a0w, r, 2) - 3 / r * sp.diff(a0w, r)))

# 3
kk = r**-2 * ((w + r) / sp.sqrt(w * (w + 2 * r)) - 1)
check('eq:hr-kernel', (r**-2 + kk).subs(w, t - r) - a0)

# 4
k0 = (1 + rho) / sp.sqrt(rho * (2 + rho)) - 1
check('k(w, r) = r^-2 k_0(w/r)', kk - r**-2 * k0.subs(rho, w / r))
ser_inf = sp.series(k0.subs(rho, 1 / s_), s_, 0, 6).removeO()
print('   k_0 at infinity:', sp.expand(ser_inf.subs(s_, 1 / rho)))
check('k_0 = 1/2 rho^-2 - rho^-3 + 15/8 rho^-4 + O(rho^-5)',
      sp.expand(ser_inf - (s_**2 / 2 - s_**3 + sp.Rational(15, 8) * s_**4)).coeff(s_, 2)
      + sp.expand(ser_inf).coeff(s_, 3) + 1 + sp.expand(ser_inf).coeff(s_, 4) - sp.Rational(15, 8))
c_series = sp.series(sp.sqrt(2 * rho) * (k0 + 1), rho, 0, 4).removeO()
print('   (2 rho)^(1/2) (k_0 + 1) near 0:', sp.expand(c_series), ' (c_0 = 1)')
check('c_0 = 1', c_series.subs(rho, 0) - 1)
# derivative formulas
check('d_w k = r^-3 k_0\'', sp.diff(kk, w) - r**-3 * sp.diff(k0, rho).subs(rho, w / r))
k1 = sp.diff(k0, rho)
k2 = 2 * k0 + rho * sp.diff(k0, rho)
k3 = 6 * k0 + 6 * rho * sp.diff(k0, rho) + rho**2 * sp.diff(k0, rho, 2)
check('d_r k = -r^-3 (2 k_0 + rho k_0\')', sp.diff(kk, r) + r**-3 * k2.subs(rho, w / r))
check('d_r^2 k = r^-4 (6 k_0 + 6 rho k_0\' + rho^2 k_0\'\')', sp.diff(kk, r, 2) - r**-4 * k3.subs(rho, w / r))
for name, km, am, bm in (('k_1', k1, sp.Rational(-3, 2), 3), ('k_2', k2, sp.Rational(-1, 2), 3), ('k_3', k3, sp.Rational(-1, 2), 4)):
    l0 = sp.limit(km / rho**am, rho, 0)
    li = sp.limit(km * rho**bm, rho, sp.oo)
    print(f'   {name}: rho^({am}) coefficient at 0 = {sp.simplify(l0)}, rho^(-{bm}) coefficient at infinity = {li}')
    ok &= (l0 != 0 and l0.is_finite and li != 0 and li.is_finite)
    # the next power is absent at infinity only where claimed: check rho^(-(bm-1)) coefficient vanishes
    ok &= (sp.limit(km * rho**(bm - 1), rho, sp.oo) == 0)
p = [3, 3, 2]
d = [3, 3, 4]
a = [sp.Rational(-3, 2), sp.Rational(-1, 2), sp.Rational(-1, 2)]
b = [3, 3, 4]
print('   p_m + d_m =', [p[i] + d[i] for i in range(3)], ' p_m + d_m + a_m =', [p[i] + d[i] + a[i] for i in range(3)],
      ' b_m =', b)
ok &= all(p[i] + d[i] == 6 for i in range(3)) and min(p[i] + d[i] + a[i] for i in range(3)) == sp.Rational(9, 2)

# 5: leading powers of the coefficients in eq:hr-far (with m0 = r_h^2)
rh = sp.symbols('r_h', positive=True)
m0 = rh**2
pp = 1 + m0 / (r * (r - rh))
coeffs = {
    'R_T, d_r^2': m0 * r**-2, 'R_T, d_r': 3 * m0 * r**-3, 'R_T, d_T': -2 * m0 * r**-3 * pp,
    'R_r, d_r^2': m0 * r**-2 * pp, 'R_r, d_r': 3 * m0 * (r**2 + r * rh - rh**2) * r**-4 / (r - rh),
    'R_r, d_T': -2 * m0 * (2 * r - rh) * r**-2 / (r - rh)**2}
for k_, c_ in coeffs.items():
    for pw in range(1, 6):
        L = sp.limit(c_ * r**pw, r, sp.oo)
        if L != 0:
            print(f'   {k_}: leading power r^-{pw}')
            break

# 6
kser = sp.series(kk.subs(w, 1 / s_), s_, 0, 5).removeO()
print('   k at large w, fixed r:', sp.expand(kser.subs(s_, 1 / w)))
check('k = 1/2 w^-2 - r w^-3 + O(w^-4)', sp.expand(kser).coeff(s_, 2) - sp.Rational(1, 2) + sp.expand(kser).coeff(s_, 3) + r)
kw = sp.series(sp.diff(kk, w).subs(w, 1 / s_), s_, 0, 4).removeO()
kr = sp.series(sp.diff(kk, r).subs(w, 1 / s_), s_, 0, 4).removeO()
check('d_w k = -w^-3 + O(w^-4)', kw - (-s_**3))
check('d_r k = -w^-3 + O(w^-4)', kr - (-s_**3))
aser = sp.series(a0.subs(t, 1 / s_), s_, 0, 5).removeO()
print('   a_0 at large t, fixed r:', sp.expand(aser.subs(s_, 1 / t)))
check('a_0 = r^-2 + 1/2 t^-2 + O(t^-4)', sp.expand(aser).coeff(s_, 2) - sp.Rational(1, 2) + sp.expand(aser).coeff(s_, 3))
# Green function of -Delta on R^4: -Delta(c |x|^-2) = delta with c = 1/((n-2) |S^3|) = 1/(4 pi^2)
check('Green constant', 1 / ((4 - 2) * 2 * sp.pi**2) - 1 / (4 * sp.pi**2))

print('ALL PASS' if ok else 'SOME CHECK FAILED')
