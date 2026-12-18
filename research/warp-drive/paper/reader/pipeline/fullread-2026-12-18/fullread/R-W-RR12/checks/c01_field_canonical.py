"""R-W-RR12 check 01 (reader's own route): the sf field near F_K, derived from canonical coordinates.

Route.  Take the classical Hamilton field H_p in canonical coordinates (R, omega; zeta_R, zeta_omega) at fixed h,
for the real symbol p_t = 2 xi + t((1 + 2R) xi^2 + |eta|^2) written through the cone covectors
xi = h R zeta_R/(h + R), eta = h zeta_omega/(h + R), and rescale by rho' = h/(h + R).  The angular part is taken
flat (omega in R^3); it moves omega only, and every function tested here depends on |eta|^2, which the round
sphere's field preserves too.  Then let hhat = h/R -> 0 at fixed R (the face sf) and compare with the printed
field at hhat = 0, read for general t = Re(1/z):

    H_t = (2t(1 + 2R)xi + 2)(R d_R - eta.d_eta) + 2t(|eta|^2 - R xi^2) d_xi        (t = 1: the printed field)

Also: H_t annihilates p_t; H_t is linear in t; H_t(hhat) -> 0 (tangent to sf).
Negative control: the printed form with the sign of the d_xi component flipped must fail.
Interpreter: python3 (3.13) with sympy 1.14.
"""
import sympy as sp

ok = True


def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)


R, h, hh, t = sp.symbols('R h hhat t', positive=True)
zR = sp.Symbol('zeta_R', real=True)
zw = sp.symbols('zeta_w1:4', real=True)
X, E = sp.Symbol('xi', real=True), sp.symbols('eta1:4', real=True)

xi_c = h*R*zR/(h + R)
eta_c = [h*w/(h + R) for w in zw]
p = 2*xi_c + t*((1 + 2*R)*xi_c**2 + sum(e**2 for e in eta_c))
rho1 = h/(h + R)


def Ham(f):
    # canonical field; p and f do not depend on omega, so only the (R, zeta_R) pair and d_zeta_w p d_omega enter,
    # and d_omega f = 0 for the functions used here
    return sp.diff(p, zR)*sp.diff(f, R) - sp.diff(p, R)*sp.diff(f, zR)


back = {zR: X*(h + R)/(h*R)}
back.update({w: e*(h + R)/h for w, e in zip(zw, E)})


def field(f):
    expr = sp.simplify((Ham(f)/rho1).subs(back))
    return sp.simplify(sp.limit(sp.simplify(expr.subs(h, hh*R)), hh, 0))


eta2 = sum(e**2 for e in E)
pred = {
    'R': (2*t*(1 + 2*R)*X + 2)*R,
    'xi': 2*t*(eta2 - R*X**2),
}
for k, e in enumerate(E):
    pred['eta%d' % (k + 1)] = -(2*t*(1 + 2*R)*X + 2)*e

got = {'R': field(R), 'xi': field(xi_c)}
for k, ec in enumerate(eta_c):
    got['eta%d' % (k + 1)] = field(ec)
for k in pred:
    check("H_t %s from canonical coordinates = printed form (general t)" % k, sp.simplify(got[k] - pred[k]) == 0)

# H_t annihilates p_t at hhat = 0, and is linear in t
p0 = 2*X + t*((1 + 2*R)*X**2 + eta2)
Hp0 = got['R']*sp.diff(p0, R) + got['xi']*sp.diff(p0, X) + sum(got['eta%d' % (k + 1)]*sp.diff(p0, e)
                                                              for k, e in enumerate(E))
check("H_t p_t = 0 at hhat = 0", sp.simplify(Hp0) == 0)
check("H_t linear in t", all(sp.diff(got[k], t, 2) == 0 for k in got))

# tangency to sf: H(hhat) -> 0
hhat_c = h/R
H_hhat = sp.simplify((Ham(hhat_c)/rho1).subs(back))
check("H(hhat) -> 0 as hhat -> 0 (field tangent to sf)",
      sp.limit(sp.simplify(H_hhat.subs(h, hh*R)), hh, 0) == 0)

# negative control: a wrong field (sign of the d_xi part flipped) is caught
check("negative control: flipped d_xi component is rejected",
      sp.simplify(got['xi'] - (-pred['xi'])) != 0)

print("ALL PASS" if ok else "SOME FAIL")
