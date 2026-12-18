"""R-CX check 1: is C-X's gap real?  An exact nonlinear model, independent of C-X's quadratic one.

Model.  Flat M3 = R^3 with coordinates (z, y), y in R^2, r = |y|.  A leaf of a state with constant mean curvature H
is a graph z = h(r) solving the paper's leaf equation in the flat case (lem:class-leaf (c) with A3 = B3 = 1,
C3 = D3 = 0):  (r h')' = G(r, h, h'),  G(r, z, q) = r H / a_L - E_L,  a_L = -1/N^3,  N^2 = 1 + q^2,  E_L = q^3.
Part A re-derives a_L and E_L from the divergence of the unit normal (Cartesian, sympy) and checks that the sphere
caps  z = z0 + R - sqrt(R^2 - r^2)  solve it with H = -2/R.

Part B.  B_U is the leaf of U through z_B = 0 (U has H_a = -2/R_a), Omega_U = {z < phi_a(r)} on that side.  The level
sets of u_A are the leaves of U' (H_b = -2/R_b), z = c + phi_b(r).  H_a - H_b is eps*Delta_A/|p^Sigma| in the paper.
A point x of Omega_U whose level set has its axis point c outside Omega_U exists iff R_a < R_b (exact, symbolic),
with an exact rational example and its crossing radius; negative control R_a >= R_b: the set is empty.  The leaf of U
through the example point never meets B_U (same family, z-translates).

Part C.  The consequence: at the example point the arc of U' runs outside Omega_U, where U' is not the level-set state.
Two extensions of U' outside Omega_U (H_b there, and H_b + e) agree on Omega_U, yet sigma[U'](x) differs, and the
difference grows with e; for e = 0 it equals the true level-set shear sigma_u(x).  So sigma[U'](x) is not controlled
by data on Omega_U: the display cannot be read through U' at such points.

Run: python3 gap_spheres.py   (sympy, mpmath).  Exit 1 on any failure.
"""
import sys
import sympy as sp
import mpmath as mp

fails = []
def check(name, ok):
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        fails.append(name)

# ---------------- Part A: the flat leaf equation from the divergence of the normal ----------------
z, y1, y2, r = sp.symbols('z y1 y2 r', real=True)
hp, hpp = sp.symbols('hp hpp', real=True)
N = sp.sqrt(1 + hp**2)
H_expected = -(hpp / N**3 + hp / (r * N))      # the flat leaf mean curvature, upward normal
def div_normal(prof):
    """div of the unit normal grad F/|grad F| of F = z - prof(|y|), Cartesian, evaluated at y = (r, 0)."""
    rho = sp.sqrt(y1**2 + y2**2)
    F = z - prof.subs(r, rho)
    grad = [sp.diff(F, v) for v in (z, y1, y2)]
    nrm = sp.sqrt(sum(g**2 for g in grad))
    return sum(sp.diff(grad[i] / nrm, v) for i, v in enumerate((z, y1, y2)))
for prof in (r**2 / 3 + r**4 / 7, sp.sin(r)**2 / 2, sp.log(1 + r**2)):
    dv = div_normal(prof)
    ok = True
    for rv in (sp.Rational(3, 7), sp.Rational(1, 5), sp.Rational(6, 5)):
        lhs_v = dv.subs({y2: 0, y1: rv, z: 0})
        rhs_v = H_expected.subs({hp: sp.diff(prof, r), hpp: sp.diff(prof, r, 2)}).subs(r, rv)
        ok &= abs(sp.N(lhs_v - rhs_v, 50)) < sp.Float('1e-40')
    check("A1 div(nu) = -(h2/N^3 + h1/(r N)) for profile %s" % prof, ok)
# negative control: the formula with the sign of the second term flipped does not match the divergence
dv = div_normal(r**2 / 3 + r**4 / 7)
wrong = -(hpp / N**3 - hp / (r * N))
check("A1n negative control: -(h2/N^3 - h1/(r N)) fails", abs(sp.N((dv.subs({y2: 0, y1: sp.Rational(3, 7), z: 0})
      - wrong.subs({hp: sp.diff(r**2/3 + r**4/7, r), hpp: sp.diff(r**2/3 + r**4/7, r, 2)}).subs(r, sp.Rational(3, 7))), 30)) > 0.1)
a_L = -1 / N**3
H = sp.Symbol('H')
E_L = sp.simplify(r * H_expected / a_L - (hp + r * hpp))  # E_L := r H_L/a_L - (r h')'
check("A2 E_L = q^3 (no second derivative left)", sp.simplify(E_L - hp**3) == 0)
R = sp.Symbol('R', positive=True)
phi = R - sp.sqrt(R**2 - r**2)
G = lambda rr, zz, q, HH: -rr * HH * (1 + q**2)**sp.Rational(3, 2) - q**3
lhs = sp.diff(r * sp.diff(phi, r), r)
rhs = G(r, phi, sp.diff(phi, r), -2 / R)
check("A3 sphere cap solves (r h1)' = G with H = -2/R", sp.simplify((lhs - rhs).subs(r, R * sp.Rational(3, 5))) == 0
      and sp.simplify((lhs - rhs).subs(r, R * sp.Rational(5, 13))) == 0)
rhs_wrong = G(r, phi, sp.diff(phi, r), 2 / R)
check("A3n negative control: H = +2/R does not solve it", sp.simplify((lhs - rhs_wrong).subs({R: 5, r: 3})) != 0)
Hsph = H_expected.subs({hp: sp.diff(phi, r), hpp: sp.diff(phi, r, 2)})
check('A4 mean curvature of the cap is -2/R', all(sp.simplify((Hsph + 2 / R).subs({R: Rv, r: rv})) == 0
      for Rv, rv in ((5, 3), (13, 5), (sp.Rational(5, 2), 2))))

# ---------------- Part B: the sliver ----------------
Ra, Rb = sp.symbols('R_a R_b', positive=True)
phi_a = Ra - sp.sqrt(Ra**2 - r**2)
phi_b = Rb - sp.sqrt(Rb**2 - r**2)
dphi_dR = sp.diff(R - sp.sqrt(R**2 - r**2), R)
# phi is strictly decreasing in R for 0 < r < R:  1 - R/sqrt(R^2 - r^2) < 0
check('B1 d phi/dR = 1 - R/sqrt(R^2-r^2) < 0', sp.simplify(dphi_dR - (1 - R / sp.sqrt(R**2 - r**2))) == 0)
# sliver S = {(z, r): phi_b(r) <= z < phi_a(r)} (z_B = 0): nonempty at radius r iff phi_a(r) > phi_b(r) iff R_a < R_b
def sliver_width(Ra_, Rb_, rr):
    return sp.nsimplify(phi_a.subs({Ra: Ra_, r: rr}) - phi_b.subs({Rb: Rb_, r: rr}))
# exact rational example: r = 24, R_a = 74 (sqrt = 70, phi_a = 4), R_b = 145 (sqrt = 143, phi_b = 2)
ex_r, ex_Ra, ex_Rb = sp.Integer(24), sp.Integer(74), sp.Integer(145)
pa = phi_a.subs({Ra: ex_Ra, r: ex_r}); pb = phi_b.subs({Rb: ex_Rb, r: ex_r})
check('B2 exact phi_a(24) = 4, phi_b(24) = 2', pa == 4 and pb == 2)
xz = sp.Integer(3)                       # x = (z, r) = (3, 24)
check('B3 x = (3, 24) lies in Omega_U = {z < phi_a(r)}', xz < pa)
c = xz - pb
check('B4 its level set meets the axis at c = 1 > z_B = 0, outside Omega_U', c == 1 and c > 0)
rc = sp.symbols('rc', positive=True)
sol = [s for s in sp.solve(sp.Eq(c + phi_b.subs({Rb: ex_Rb, r: rc}), phi_a.subs({Ra: ex_Ra, r: rc})), rc) if s.is_real]
check('B5 the level set crosses B_U at one radius r_c in (0, 24)', len(sol) == 1 and 0 < sol[0] < 24)
print('     r_c =', sol[0], '=', sp.N(sol[0], 20))
# the leaf of U through x is the z-translate phi_a(r) + (3 - 4) = phi_a(r) - 1 < phi_a(r): never meets B_U
check('B6 the leaf of U through x stays in Omega_U (it is phi_a - 1)', sp.simplify((phi_a - 1) - phi_a) == -1)
# negative controls: R_a >= R_b gives an empty sliver at every radius tested (exact)
neg_ok = True
for Ra_, Rb_ in ((145, 74), (74, 74), (13, 5), (sp.Rational(7, 2), 3)):
    for rr in (sp.Rational(1, 3), sp.Rational(1, 1), sp.Rational(5, 2)):
        if rr < min(Ra_, Rb_):
            w = sp.N(phi_a.subs({Ra: Ra_, r: rr}) - phi_b.subs({Rb: Rb_, r: rr}), 40)
            neg_ok &= (w <= 0)
check('B7 negative control: R_a >= R_b leaves no sliver', neg_ok)
pos_ok = True
for Ra_, Rb_ in ((74, 145), (3, 4), (sp.Rational(1, 4), sp.Rational(1, 2))):
    for rr in (sp.Rational(1, 10), sp.Rational(1, 5)):
        if rr < min(Ra_, Rb_):
            pos_ok &= (sp.N(phi_a.subs({Ra: Ra_, r: rr}) - phi_b.subs({Rb: Rb_, r: rr}), 40) > 0)
check('B8 R_a < R_b: sliver of positive width at every radius tested', pos_ok)
# small-radius width: (a - b) r^2 + O(r^4) with a = 1/(2R_a), b = 1/(2R_b)
w_series = sp.series(phi_a - phi_b, r, 0, 4).removeO()
check('B9 width = (1/(2R_a) - 1/(2R_b)) r^2 + O(r^4)', sp.simplify(w_series - (1/(2*Ra) - 1/(2*Rb)) * r**2) == 0)

# ---------------- Part C: sigma[U'](x) depends on U' outside Omega_U ----------------
mp.mp.dps = 40
Ra_n, Rb_n = mp.mpf(74), mp.mpf(145)
pa_n = lambda rr: Ra_n - mp.sqrt(Ra_n**2 - rr**2)
pb_n = lambda rr: Rb_n - mp.sqrt(Rb_n**2 - rr**2)
x_r, x_z = mp.mpf(24), mp.mpf(3)
def kphi(rr, q):                       # k_phi = nu^r / r, nu^r = -q/N (flat)
    return -q / (rr * mp.sqrt(1 + q**2))
def sigma(rr, q, HH):                  # k_r - k_phi = H - 2 k_phi
    return HH - 2 * kphi(rr, q)
Hb = -2 / Rb_n
def leaf_slope_at_x(e, steps=4000):
    """U' has H = H_b in Omega_U and H_b + e outside.  Outside it, from the axis point c0 > 0 the leaf is the cap of
    radius 2/|H_b + e| (exact); from its crossing of B_U on, integrate the regular ODE with H_b (RK4).  Shoot c0 so
    that the leaf passes through x; return its slope at x."""
    He = Hb + e
    Re = -2 / He
    pe = lambda rr: Re - mp.sqrt(Re**2 - rr**2)
    def run(c0):
        r1 = mp.findroot(lambda rr: c0 + pe(rr) - pa_n(rr), (mp.mpf('1e-6'), x_r - mp.mpf('1e-6')), solver='anderson')
        h = c0 + pe(r1); q = r1 / mp.sqrt(Re**2 - r1**2)
        def f(rr, Y):
            hh, qq = Y
            Gv = -rr * Hb * (1 + qq**2)**mp.mpf(1.5) - qq**3
            return (qq, (Gv - qq) / rr)       # (r q)' = G  ->  q' = (G - q)/r
        n = steps; dr = (x_r - r1) / n; rr = r1; Y = (h, q)
        for _ in range(n):
            k1 = f(rr, Y)
            k2 = f(rr + dr/2, (Y[0] + dr/2*k1[0], Y[1] + dr/2*k1[1]))
            k3 = f(rr + dr/2, (Y[0] + dr/2*k2[0], Y[1] + dr/2*k2[1]))
            k4 = f(rr + dr, (Y[0] + dr*k3[0], Y[1] + dr*k3[1]))
            Y = (Y[0] + dr/6*(k1[0] + 2*k2[0] + 2*k3[0] + k4[0]), Y[1] + dr/6*(k1[1] + 2*k2[1] + 2*k3[1] + k4[1]))
            rr += dr
        return Y
    c0 = mp.findroot(lambda cc: run(cc)[0] - x_z, mp.mpf(1))
    return c0, run(c0)[1]
sig_u = sigma(x_r, x_r / mp.sqrt(Rb_n**2 - x_r**2), Hb)   # true level-set shear at x
res = []
for e in (mp.mpf(0), mp.mpf('0.002'), mp.mpf('0.004'), mp.mpf('-0.002')):
    c0, qx = leaf_slope_at_x(e)
    res.append((e, c0, sigma(x_r, qx, Hb) - sig_u))
    print('     e = %-7s axis point of the arc of U\' = %s, sigma[U\'](x) - sigma_u(x) = %s'
          % (mp.nstr(e, 3), mp.nstr(c0, 12), mp.nstr(res[-1][2], 6)))
check('C1 e = 0: the arc of U\' is the level set (axis point 1) and sigma[U\'] = sigma_u',
      abs(res[0][1] - 1) < mp.mpf('1e-10') and abs(res[0][2]) < mp.mpf('1e-10'))
check('C2 e != 0: same data on Omega_U, sigma[U\'](x) != sigma_u(x)', all(abs(t[2]) > mp.mpf('1e-6') for t in res[1:]))
check('C3 the discrepancy grows with e (not bounded by data on Omega_U)', abs(res[2][2]) > 1.5 * abs(res[1][2]))
check('C4 and changes sign with e', res[1][2] * res[3][2] < 0)
print('%d checks failed' % len(fails))
sys.exit(1 if fails else 0)
