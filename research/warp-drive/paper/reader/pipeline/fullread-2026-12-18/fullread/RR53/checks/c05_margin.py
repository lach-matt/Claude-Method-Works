"""RR53 check c05: the algebra of lem:l-24-margin (eq:l-24-m0, eq:l-24-dm0, eq:l-24-split and the bounds of b_1, b_2).

mu(v) is a symbolic function with mu'' = 2 kappa mu' (mu' = (2/9) A^2 env^2, env' = kappa env).  sympy 1.14.
"""
import sympy as sp

v = sp.symbols('v')
mu0, kap = sp.symbols('mu0 kappa', positive=True)
mu = sp.Function('mu')(v)
p = sp.sqrt(mu/mu0)
rq = (mu0*mu)**sp.Rational(1, 4)
m0 = p - 1 + rq*sp.diff(mu, v)/(2*mu)
mup = sp.diff(mu, v)
# kappa is the value at v; mu'' = 2 kappa mu' at v
m0p = sp.diff(m0, v).subs(sp.diff(mu, v, 2), 2*kap*mup)
P, M, D = sp.symbols('P M D', positive=True)   # P = p, M = mu - mu0, D = mu'
sub = {mu: mu0*P**2}
def at(e):
    return sp.simplify(e.subs(mup, D).subs(sub))
ok = []
m0_text = P - 1 + D/(2*sp.sqrt(mu0)*P**sp.Rational(3, 2))
ok.append(sp.simplify(at(m0) - m0_text) == 0)
dm0_text = D/(2*mu0*P) + kap*D/(sp.sqrt(mu0)*P**sp.Rational(3, 2)) - 3*D**2/(8*mu0**sp.Rational(3, 2)*P**sp.Rational(7, 2))
ok.append(sp.simplify(at(m0p) - dm0_text) == 0)
Mu = mu0*(P**2 - 1)                            # mu - mu0
a1 = kap*Mu/(mu0*(P + 1)); a2 = kap*D/(2*sp.sqrt(mu0)*P**sp.Rational(3, 2))
ok.append(sp.simplify(kap*m0_text - (a1 + a2)) == 0)
b1 = D*(P - 1)/(2*mu0*P*(P + 1)); b2 = 3*D**2/(8*mu0**sp.Rational(3, 2)*P**sp.Rational(7, 2))
split = (D - 2*kap*Mu)/(mu0*(P + 1)) - b1 - b2
ok.append(sp.simplify(dm0_text - 2*kap*m0_text - split) == 0)
vs = D/(mu0*kap)                               # varsigma
ok.append(sp.simplify(b2/a2 - 3*D/(4*mu0*kap*P**2)) == 0)
ok.append(sp.simplify(D/(mu0*(P + 1)) - b1 - D/(2*mu0*P)) == 0)
ok.append(sp.simplify(D/(2*mu0*P) - sp.sqrt(P)/(sp.sqrt(mu0)*kap)*a2) == 0)
# b_1 <= (vs/4) a_1 given p - 1 <= (mu - mu0)/(2 mu0) and p >= 1: check the chain at random admissible values
import random
random.seed(1)
good = True
for _ in range(2000):
    Pv = 1 + random.random()*3; m0v = random.random()*2 + 0.1; kv = random.random()*5 + 0.01
    Mv = m0v*(Pv**2 - 1); Dmin = 2*kv*Mv           # log-concavity: mu - mu0 <= mu'/(2 kappa)
    Dv = Dmin*(1 + random.random()*3) + 1e-9
    vals = {P: Pv, mu0: m0v, kap: kv, D: Dv}
    sv = float(vs.subs(vals))
    good &= float(b1.subs(vals)) <= sv/4*float(a1.subs(vals)) + 1e-12
    good &= float(b2.subs(vals)) <= 3*sv/4*float(a2.subs(vals)) + 1e-12
    good &= Pv**2 <= 1 + sv/2 + 1e-12
    lhs = float(dm0_text.subs(vals)); km = kv*float(m0_text.subs(vals))
    good &= (2 - 3*sv/4)*km - 1e-9 <= lhs <= (2 + (1 + sv/8)/(m0v**0.5*kv))*km + 1e-9
ok.append(good)
print('m0 = p - 1 + mu\'/(2 sqrt(mu0) p^(3/2)):', ok[0])
print('eq:l-24-dm0:', ok[1])
print('eq:l-24-m0 (kappa m0 = a1 + a2):', ok[2])
print('eq:l-24-split:', ok[3])
print('b2 = (3 mu\'/(4 mu0 kappa p^2)) a2:', ok[4])
print('mu\'/(mu0(p+1)) - b1 = mu\'/(2 mu0 p):', ok[5])
print('mu\'/(2 mu0 p) = (p^(1/2)/(sqrt(mu0) kappa)) a2:', ok[6])
print('bounds of b1, b2, p^2 and eq:l-24-margin-bounds at 2000 random admissible points:', ok[7])
print('ALL OK' if all(ok) else 'SOME FAIL')
