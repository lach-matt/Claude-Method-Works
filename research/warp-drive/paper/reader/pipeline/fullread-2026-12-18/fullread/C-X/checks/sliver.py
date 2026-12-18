# Sliver points: a level set of u_A, followed from the axis, can cross B_U when B_U is a leaf of U and not a level set.
# Flat model near an axis point z_B of an adapted boundary B of the same family, in the slice coordinates (z, r), r = |y|:
#   B_U  : z = z_B + a r^2        (a leaf of U, quadratic to the order C_L of the definition of an adapted boundary)
#   Omega_U on the side z < z_B + a r^2
#   level sets of u_A (= leaves of U'): z = c + b r^2, the leaf constant b differing from a while Delta_A != 0.
# Run with python3 (3.13.18 here), sympy 1.14.0. Exact arithmetic throughout.
import sympy as sp

a, b, zB, c, r, s, z = sp.symbols('a b z_B c r s z', real=True)

# A point x = (z, r) with r > 0 lies in Omega_U iff z < zB + a r^2.  The level set through x has c = z - b r^2.
cx = z - b * r**2
# The arc from the axis point (c, 0) to x is {(c + b s^2, s): 0 <= s <= r}; it lies in Omega_U iff
#   g(s) := c + b s^2 - zB - a s^2 < 0 on [0, r].  g is monotone in s^2, so it suffices to test s = 0 and s = r.
g = (cx + b * s**2) - (zB + a * s**2)
g0 = sp.simplify(g.subs(s, 0))      # = z - zB - b r^2
gr = sp.simplify(g.subs(s, r))      # = z - zB - a r^2  (< 0 iff x in Omega_U)
print('g(0) =', g0, '   g(r) =', gr)
# Sliver set S = {x in Omega_U : arc leaves Omega_U} = {g(r) < 0 <= g(0)} = {zB + b r^2 <= z < zB + a r^2}.
# It is nonempty for some r > 0 iff a > b; its width in z at radius r is (a - b) r^2.
width = sp.simplify((zB + a * r**2) - (zB + b * r**2))
print('sliver width at radius r:', sp.factor(width))
# If a < b no point of Omega_U has an arc leaving it: g(s) <= g(r) for all s in [0, r] when b - a > 0.
assert sp.simplify((g - gr).subs({}) - (b - a) * (s**2 - r**2)) == 0
print('g(s) - g(r) = (b - a)(s^2 - r^2): <= 0 on [0, r] iff b >= a  -> no sliver when b >= a')

# Explicit example: a = 2, b = 1, zB = 0, delta = 1/10, x = (3/200, 1/10).
ex = {a: 2, b: 1, zB: 0}
xz, xr = sp.Rational(3, 200), sp.Rational(1, 10)
inOmega = (xz - (0 + 2 * xr**2)) < 0
cval = xz - 1 * xr**2
print('example: x =', (xz, xr), ' in Omega_U:', inOmega, ' axis point of its level set c =', cval,
      ' outside Omega_U on the axis (c > z_B):', cval > 0)
rstar2 = sp.Rational(cval, 1) / (2 - 1)
print('the level set crosses B_U at r^2 =', rstar2, ', r =', sp.sqrt(rstar2), '=', sp.N(sp.sqrt(rstar2), 15),
      '< |x| =', xr, ':', sp.sqrt(rstar2) < xr)
assert inOmega and cval > 0 and sp.sqrt(rstar2) < xr
# Measure of the sliver in the disc {r <= delta} of the (z, r) half-plane (exact): int_0^delta (a - b) r^2 dr
d = sp.symbols('delta', positive=True)
area = sp.integrate(width, (r, 0, d))
print('area of the sliver over 0 < r < delta:', sp.factor(area), '; example:', area.subs({a: 2, b: 1, d: sp.Rational(1, 10)}))
# So sigma_A[U'](x), read along the level set of u_A from the axis, uses the leaf through points outside Omega_U,
# where p_A is not shown closed: Step 10 cannot use the arc of U' there.  The arc of U through x is the U-leaf
# z = z_x' + a' r^2 parallel to B_U; with a' = a (same leaf constant) it stays in Omega_U:
ap = a
gU = (z - ap * r**2 + ap * s**2) - (zB + a * s**2)
print('arc of U (leaf constant a) relative to B_U:', sp.simplify(gU), ' (constant in s, = g(r) < 0): stays in Omega_U')
print('SLIVER CHECK OK')
