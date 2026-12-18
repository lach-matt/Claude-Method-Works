"""RR18 check 2: Prop np-10-12 (iv), Lemmas s14-q5 and s14-small-h, Prop np-10-54 (vector type and scalar type 0),
Lemma s14-limit-sides; exact rationals (sympy).  Also an orientation-only root count with mpmath at h = 1e-6."""
import sympy as sp
import mpmath as mp

iota, v, e, h, kap, tau = sp.symbols('iota v e h kappa tau')


def Nmat(kp, vv=v, ee=e, hh=h):
    ii = iota
    return sp.Matrix([
        [hh*(kp - ii**2 + 2*ii) - 2*vv*(ii - 2), 2*(ii - 2), 2*kp],
        [2*ee*(ii + 1), hh*(kp + 3 - ii**2 + 2*ii) + 2*ee*vv*(ii + 1) - 4*vv*(ii - 2), -2*kp*(hh + vv)],
        [-2*ee, -2*(ee*vv + hh), hh*(kp - 1 - ii**2 + 2*ii) - 2*vv*(ii - 3)]])


Pl = sp.expand(Nmat(kap).det())
C = (-h**2*iota**3 + h*(2*h + 2*e*v - 6*v)*iota**2
     + (3*h**2 + 2*e*h*v + 12*h*v + 4*e*(1 + v**2) - 8*v**2)*iota + 6*h*v + 4*e*(1 + v**2) + 16*v**2)
Q5 = e*((v**2 - 1)*kap + (1 + v**2)*(iota - 3)*(iota + 1)) - 2*v**2*(iota - 2)*(iota - 3)

# --- (iv) weight 1: e' = (3e-1)/2 ; root of C at h=0
ep = (3*e - 1)/2
C0 = sp.expand(C.subs(h, 0))
root = sp.solve(C0, iota)[0]
iw = (7*v**2 - 1 + 3*e*(1 + v**2))/(5*v**2 + 1 - 3*e*(1 + v**2))
print('(iv) root at h=0 with e->e\' equals iota_w:', sp.simplify(root.subs(e, ep) - iw) == 0)
print('(iv) iota_w at v=1/2:', sp.simplify(iw.subs(v, sp.Rational(1, 2)) - (1 + 5*e)/(3 - 5*e)) == 0)
# weight 1 trace coefficient, D=5: -1 + (1-e)(D/2-1) = -e'
print('(i) weight 1 coefficient = -e\':', sp.simplify(-1 + (1 - e)*sp.Rational(3, 2) + ep) == 0)

# --- at (v,e) = (1/2, 1/102400)
V = sp.Rational(1, 2)
E = sp.Rational(1, 102400)
Q5v = sp.expand(Q5.subs(v, V))
print('4Q5 form:', sp.expand(4*Q5v - (e*(5*(iota - 3)*(iota + 1) - 3*kap) - 2*(iota - 2)*(iota - 3))) == 0)
print('Q5(2) = -(15+3k)e/4:', sp.expand(Q5v.subs(iota, 2) + (15 + 3*kap)*e/4) == 0)
al, be, ga = [sp.Poly(Q5v, iota).coeff_monomial(iota**k) for k in (2, 1, 0)]
print('alpha,beta,gamma:', sp.simplify(al - (5*e/4 - sp.Rational(1, 2))) == 0, sp.simplify(be - 5*(1 - e)/2) == 0,
      sp.simplify(ga - (-3 - 15*e/4 - 3*e*kap/4)) == 0)
s = sp.simplify(-be/al)
print('sum of roots = (10-10e)/(2-5e):', sp.simplify(s - (10 - 10*e)/(2 - 5*e)) == 0, ' at E:', s.subs(e, E),
      ' = 5 + 1/13653:', s.subs(e, E) == 5 + sp.Rational(1, 13653))
disc = sp.expand(be**2 - 4*al*ga)
print('discriminant formula:', sp.expand(disc - ((1 - 10*e)**2/4 - sp.Rational(3, 2)*e*(1 - 5*e/2)*kap)) == 0)
kz = sp.solve(disc.subs(e, E), kap)[0]
print('kappa of double root:', kz, '== 232971380/13653:', kz == sp.Rational(232971380, 13653), ' integer?', kz.is_integer)
# Q5 < 0 for x <= 1 and x >= 4: check the argument numerically on a grid as orientation, and the inequality chain
# (25/2) e < 2 and 20 e < 2 trivially.

# --- small h: rescaled polynomial
Ptop = 0
for (a, b), coef in sp.Poly(Pl, h, iota).terms():
    if b == a + 3:
        Ptop += coef*tau**(3 - a)
Ptop = sp.expand(Ptop)
claimed = 8*v*(e*(1 + v**2) - 2*v**2)*tau**3 + (4*e*(1 + 2*v**2) - 20*v**2)*tau**2 + 2*v*(e - 4)*tau - 1
print('h=0 rescaled polynomial:', sp.expand(Ptop - claimed) == 0)
T = (tau + 1)*((5*e - 2)*tau**2 + (e - 3)*tau - 1)
print('at v=1/2 equals T(tau):', sp.expand(claimed.subs(v, V) - T) == 0)
qf = (5*e - 2)*tau**2 + (e - 3)*tau - 1
print('quadratic factor: disc', sp.expand((e - 3)**2 + 4*(5*e - 2)), ' value at -1:', sp.expand(qf.subs(tau, -1)))
# (b) l=0: terms h^a iota^(a+1) of C give quadratic factor
Ctop = 0
for (a, b), coef in sp.Poly(sp.expand(C), h, iota).terms():
    if b == a + 1:
        Ctop += coef*tau**(2 - a)
print('(b) top of C at v=1/2 equals quadratic factor:', sp.expand(Ctop.subs(v, V) - qf) == 0)
r0 = sp.solve(C0.subs(v, V), iota)[0]
print('(b) h=0 root of C at v=1/2:', sp.simplify(r0 - (4 + 5*e)/(2 - 5*e)) == 0)

# --- np-10-54 vector type and scalar type 0 at v = 1/2
pv = (-h*iota**2 + (2*h - 2*v)*iota + h*kap + 6*v).subs(v, V)
print('p_v = -(h i^2 - (2h-1) i - h k - 3):', sp.expand(pv + (h*iota**2 - (2*h - 1)*iota - h*kap - 3)) == 0)
q = h*iota**2 - (2*h - 1)*iota - h*kap - 3
print('q(2) =', sp.expand(q.subs(iota, 2)), '; q(-100) =', sp.expand(q.subs(iota, -100)))
Cv = sp.expand(C.subs(v, V))
C0v = (5*e - 2)*iota + 5*e + 4
Ch = -h**2*iota**3 + h*(2*h + e - 3)*iota**2 + (3*h**2 + e*h + 6*h)*iota + 3*h
print('C = C0 + C_h:', sp.expand(Cv - C0v - Ch) == 0)
alt = 3*h*(1 + 2*iota - iota**2) + h**2*iota*(3 + 2*iota - iota**2) + e*h*iota*(iota + 1)
print('C_h rewritten:', sp.expand(Ch - alt) == 0)
print('C0(2) = 15e:', sp.expand(C0v.subs(iota, 2) - 15*e) == 0)
hm = sp.Rational(1, 10**6)
lowb = 5*E + 4 - 3*10**4*hm - 700*hm + 3*hm*0
print('lower bound on [-100,0] (>= 4 - 0.031):', float(5*E + 4 - 3*10**4*hm - 700*hm), '>', 4 - 0.031)
print('3h^2+eh+6h <= 7h at h=1e-6:', (3*hm + E + 6) < 7)
sroots = sp.simplify(-(sp.Poly(Cv, iota).coeff_monomial(iota**2))/sp.Poly(Cv, iota).coeff_monomial(iota**3))
print('sum of roots of C:', sp.simplify(sroots - (2 - (3 - e)/h)) == 0, ' at h=1e-6,e=E:',
      float(sroots.subs({h: hm, e: E})))

# --- limit-sides
print('4Q5 expanded:', sp.expand(4*Q5v - ((5*e - 2)*iota**2 + (10 - 10*e)*iota - 12 - 15*e - 3*e*kap)) == 0)
mu = (5 - 5*e)/(2 - 5*e)
print('mu = 5/2 + 15e/(4-10e):', sp.simplify(mu - (sp.Rational(5, 2) + 15*e/(4 - 10*e))) == 0)
print('q(-2), q(-1), q(-1/2), q(0):', [sp.expand(qf.subs(tau, x)) for x in (-2, -1, sp.Rational(-1, 2), 0)])

# --- orientation only: root counts at h = 1e-6 with mpmath
mp.mp.dps = 60
hv = mp.mpf('1e-6')
ev = mp.mpf(1)/102400


def roots_of(expr):
    p = sp.Poly(expr, iota)
    cs = [mp.mpf(sp.Rational(c).p)/mp.mpf(sp.Rational(c).q) for c in p.all_coeffs()]
    return mp.polyroots(cs, maxsteps=400, extraprec=400)


for l in (0, 1, 2, 3, 10, 50):
    if l == 0:
        expr = sp.expand(Cv.subs({h: hm, e: E}))
    else:
        expr = sp.expand(Pl.subs({v: V, e: E, h: hm, kap: l*(l + 2)}))
    rts = roots_of(expr)
    print('l=%d roots (orientation):' % l, [mp.nstr(z, 12) for z in rts])
for l in (1, 2, 50):
    expr = sp.expand(pv.subs({h: hm, kap: l*(l + 2)}))
    print('p_v l=%d roots:' % l, [mp.nstr(z, 12) for z in roots_of(expr)])
