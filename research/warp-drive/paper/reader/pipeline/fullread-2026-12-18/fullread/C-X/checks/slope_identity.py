# The comparison identity of the near-B regime of the revised Step 10:
#   if (r h')' = G_U(r, h, h')                         (h the arc of U through x)
#   and d/dr[r s(r, k(r))] = G_V(r, k, s(r, k)) along every level set k' = s(r, k) of u_A
#       (i.e. d_r(r s) + s d_z(r s) = G_V(r, z, s), the differential form of the leaf equation for U' = V),
#   then with w(r) := s(r, h(r)) and q := h' - w,
#       (r q)' = G_U(r, h, h') - G_V(r, h, w) - r (d_z s)(r, h) q.
# Run with python3 (3.13.18 here), sympy 1.14.0, mpmath 1.3.0.  Exact arithmetic except the last, numeric, part.
import sympy as sp
import mpmath as mp

r, z, p = sp.symbols('r z p', real=True)

# 1. Generic check: h, s, G_U, G_V undetermined functions.
h = sp.Function('h')(r)
s = sp.Function('s')
GU = sp.Function('G_U')
GV = sp.Function('G_V')
S_r, S_z = sp.symbols('S_r S_z')          # values of d_r s and d_z s at (r, h(r))
w = s(r, h)
hp = h.diff(r)
# d/dr of r (h' - w), chain rule written out with S_r, S_z for the partials of s at (r, h):
lhs = sp.diff(r * hp, r) - w - r * (S_r + S_z * hp)
# the two hypotheses: (r h')' = G_U(r,h,h');  d_r(r s) + s d_z(r s) = G_V  at (r, h), i.e. s + r S_r + r s S_z = G_V(r,h,s)
lhs = lhs.subs(sp.diff(r * hp, r), GU(r, h, hp))
S_r_val = sp.solve(sp.Eq(w + r * S_r + r * w * S_z, GV(r, h, w)), S_r)[0]
lhs = lhs.subs(S_r, S_r_val)
rhs = GU(r, h, hp) - GV(r, h, w) - r * S_z * (hp - w)
d1 = sp.simplify(sp.expand(lhs - rhs))
print('generic identity, lhs - rhs =', d1)
assert d1 == 0

# 2. Concrete check with explicit functions, no symbols for the partials: choose a slope field s and an arc h,
#    define G_V and G_U from them, and differentiate honestly.
S = r * (1 + z + r * z**2) / 2                                  # |s| <= C r, d_z s bounded near the axis
hh = sp.Rational(1, 7) + r**2 / 3 + r**3                        # an arc with h'(0) = 0
GVexpr = sp.diff(r * S, r) + S * sp.diff(r * S, z)               # G_V(r, z, s(r,z)) on the slope field
# G_V as a function of (r, z, p) whose restriction to p = s gives the above (any such extension works; take it affine in p):
GV3 = lambda R, Z, P: (S + r * sp.diff(S, r) + P * r * sp.diff(S, z)).subs({r: R, z: Z})
assert sp.simplify(GV3(r, z, S) - GVexpr) == 0
GUval = sp.diff(r * sp.diff(hh, r), r)                           # G_U(r, h, h') along the arc
wv = S.subs(z, hh)
q = sp.diff(hh, r) - wv
lhs2 = sp.diff(r * q, r)
rhs2 = GUval - GV3(r, hh, wv) - r * sp.diff(S, z).subs(z, hh) * q
d2 = sp.simplify(sp.expand(lhs2 - rhs2))
print('concrete identity, lhs - rhs =', d2)
assert d2 == 0
print('q(0) =', sp.limit(q, r, 0), '; q =', sp.expand(q))

# 3. The level set through a point really has slope s: for this S, solve k' = S(r, k) numerically and check that
#    d/dr[r k'] = G_V(r, k, k') along it (mpmath, 30 digits).
mp.mp.dps = 30
Sf = sp.lambdify((r, z), S, 'mpmath')
GVf = sp.lambdify((r, z), GVexpr, 'mpmath')
sol = mp.odefun(lambda R, K: Sf(R, K), 0, mp.mpf(1) / 7)
for R in [mp.mpf('0.05'), mp.mpf('0.1'), mp.mpf('0.2')]:
    K = sol(R)
    dk = Sf(R, K)
    # d/dr[r k'] by a central difference of r * S(r, k(r))
    eps = mp.mpf('1e-10')
    num = ((R + eps) * Sf(R + eps, sol(R + eps)) - (R - eps) * Sf(R - eps, sol(R - eps))) / (2 * eps)
    print('r =', R, ' d/dr[r k\'] =', mp.nstr(num, 15), '  G_V(r,k,k\') =', mp.nstr(GVf(R, K), 15),
          '  diff =', mp.nstr(num - GVf(R, K), 3))
    assert abs(num - GVf(R, K)) < mp.mpf('1e-15')

# 4. The bound used with q(0) = 0: Q := r q solves Q' = F - k(r) Q with Q(0) = 0, |k| <= K, so |Q(r)| <= e^(K r) int_0^r |F|.
#    Numeric check on a sample F, k.
F = lambda R: mp.sin(7 * R) * R + mp.mpf('0.3') * R**2
k = lambda R: mp.mpf('2.5') * mp.cos(3 * R)
Kmax = mp.mpf('2.5')
Qsol = mp.odefun(lambda R, Q: F(R) - k(R) * Q, 0, 0)
for R in [mp.mpf('0.1'), mp.mpf('0.3'), mp.mpf('0.6')]:
    lhsb = abs(Qsol(R))
    rhsb = mp.e**(Kmax * R) * mp.quad(lambda t: abs(F(t)), [0, R])
    print('r =', R, ' |r q| =', mp.nstr(lhsb, 12), ' <= e^(K r) int |F| =', mp.nstr(rhsb, 12), lhsb <= rhsb)
    assert lhsb <= rhsb
print('SLOPE IDENTITY CHECK OK')
