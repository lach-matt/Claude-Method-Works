#!/usr/bin/env python3
"""R2-N, unit RR18, finding m2: does the damping 1-form of the stability theory meet def:iii-b-6-1?

Exact (sympy). All on the (t, r) block, r = |x|, which is all that the 1-forms and the radial
time changes involve.
(a) The metric of prop:np-10-14 (eq:s14-tang) is eta + (m/r^2)(dt + dr)^2: ingoing Kerr-Schild time, the time of
    sec:iii-b-3-1 (g^KS at A = 0).
(b) The time change of eq:iii-b-3-3 (dt_KS = dt + 2m/(r^2 - m) dr where chi_inf = 1) turns it into
    eta + (m/r^2)(dt - dr)^2, the outgoing form of eq:iii-b-3-4: the time t of g_b near infinity.
(c) The outer piece c = r^-1(dt_KS - v dr) of eq:s14-cform, written in that t, is r^-1(dt - v dr) + a(r) dr with
    a = 2m r^-1 (r^2 - m)^-1, which vanishes for no r: the exact clause of def:iii-b-6-1 fails at every large |x|.
    a is rho^3 times a function smooth in rho = 1/r: a in |x|^-3 C^infty, radial.  (Via the static time, as the
    text of sec:iv4-0 argues, the term is m r^-1 (r^2 - m)^-1 dr: the same class; both are reported.)
(d) The model of the later chapters, cbar_C = |x|^-1(dtbar - v d|x|) with tbar = t_* + |x| and t_* = t - psi(|x|)
    (eq:iii-b-3-6), itself differs from |x|^-1(dt - v d|x|) by -8 m0 |x|^-3 d|x| for |x| >= 3R_1; so every proof
    that compares the operator with its model already absorbs a term of that class, and c_C - cbar_C is in
    |x|^-3 C^infty whether or not the exact clause holds.
A negative control: a correction term of order r^-2 (not in |x|^-3 C^infty) is detected as such.
"""
import sympy as sp

r, m, v, rho = sp.symbols('r m v rho', positive=True)
ok = True
def check(name, cond):
    global ok
    print(('OK   ' if cond else 'FAIL ') + name)
    ok = ok and bool(cond)

f = 1 - m/r**2
eta = sp.diag(-1, 1)                       # (t, r) block of Minkowski
def ks(sign):                              # eta + (m/r^2)(dt + sign dr)^2 in the basis (dt, dr)
    k = sp.Matrix([1, sign])
    return eta + m/r**2*k*k.T

# (a) eq:s14-tang: g = -f dt^2 + 2(1 - f) dt dr + (2 - f) dr^2
tang = sp.Matrix([[-f, 1 - f], [1 - f, 2 - f]])
check('(a) eq:s14-tang = eta + (m/r^2)(dt + dr)^2 (ingoing)', sp.simplify(tang - ks(+1)) == sp.zeros(2, 2))
check('(a) eq:s14-tang differs from the outgoing form', sp.simplify(tang - ks(-1)) != sp.zeros(2, 2))

# (b) pull back by dt_KS = dt + T dr, T = 2m/(r^2 - m)  (eq:iii-b-3-3 with chi_inf = 1)
T = 2*m/(r**2 - m)
J = sp.Matrix([[1, T], [0, 1]])            # rows: dt_KS, dr in terms of (dt, dr)
pulled = J.T*ks(+1)*J
check('(b) Phi_m^* of the ingoing form is the outgoing form eta + (m/r^2)(dt - dr)^2',
      sp.simplify(pulled - ks(-1)) == sp.zeros(2, 2))

# (c) the outer piece of eq:s14-cform in the time t
c_KS = sp.Matrix([1/r, -v/r])              # r^-1 (dt_KS - v dr), components on (dt_KS, dr)
c_t = J.T*c_KS                             # components on (dt, dr)
model = sp.Matrix([1/r, -v/r])
dev = sp.simplify(c_t - model)
a = sp.simplify(dev[1])
print('     deviation in t:', list(dev))
check('(c) deviation has no dt component and dr component a = 2m/(r(r^2 - m))',
      dev[0] == 0 and sp.simplify(a - 2*m/(r*(r**2 - m))) == 0)
check('(c) a has no zero for r > sqrt(m) (so the exact clause fails at every large |x|)',
      sp.solve(sp.Eq(a, 0), r) == [])
a_rho = sp.simplify(a.subs(r, 1/rho)/rho**3)
print('     rho^-3 a =', a_rho)
check('(c) rho^-3 a = 2m/(1 - m rho^2): smooth at rho = 0, value 2m', sp.simplify(a_rho - 2*m/(1 - m*rho**2)) == 0)
# static-time route: dt_s = dt_out + m/(r^2 - m) dr ; c = r^-1(dt_s - v dr) + O(m r^-3) dr per prop:np-10-14 (c)
a_static = sp.simplify((m/(r**2 - m))/r)
check('(c) via the static time the term is m/(r(r^2 - m)): also rho^3 times smooth',
      sp.limit(a_static.subs(r, 1/rho)/rho**3, rho, 0) == m)
# the ingoing/static relation the proposition states: t_KS - t_s has differential (1/f - 1) dr
check('(c) d(t_KS) - d(t_s) = (1/f - 1) dr = m/(r^2 - m) dr', sp.simplify((1/f - 1) - m/(r**2 - m)) == 0)

# (d) the model 1-form: dtbar = dt - psi' d|x| + d|x|, psi' = 1 - 8 m0/r^2 for r >= 3R_1
m0 = sp.Symbol('m0', positive=True)
psip = 1 - 8*m0/r**2
dtbar = sp.Matrix([1, 1 - psip])           # components of dtbar on (dt, dr)
cbar = (dtbar - v*sp.Matrix([0, 1]))/r
mdev = sp.simplify(model - cbar)
print('     |x|^-1(dt - v d|x|) - cbar_C =', list(mdev))
check('(d) the model differs from the exact form of def:iii-b-6-1 by -8 m0 r^-3 dr',
      mdev[0] == 0 and sp.simplify(mdev[1] + 8*m0/r**3) == 0)
tot = sp.simplify((c_t - cbar).subs(m, m0))
check('(d) c_C - cbar_C = (2m0/(r(r^2 - m0)) - 8m0/r^3) dr is in |x|^-3 C^infty (rho^-3 times it smooth)',
      tot[0] == 0 and sp.limit(tot[1].subs(r, 1/rho)/rho**3, rho, 0) == -6*m0)

# negative control: an r^-2 correction is not rho^3 times smooth
bad = m/r**2
check('negative control: an r^-2 term is caught (rho^-3 times it is unbounded)',
      sp.limit(bad.subs(r, 1/rho)/rho**3, rho, 0) == sp.oo)

print('ALL OK' if ok else 'SOME CHECK FAILED')
