import sympy as sp
from fractions import Fraction as Fr
i, k, h, e, v = sp.symbols('iota kappa h e v')
# eq:s14-nl : hN_l(iota)
M = sp.Matrix([
 [h*(k - i**2 + 2*i) - 2*v*(i-2), 2*(i-2), 2*k],
 [2*e*(i+1), h*(k+3-i**2+2*i) + 2*e*v*(i+1) - 4*v*(i-2), -2*k*(h+v)],
 [-2*e, -2*(e*v+h), h*(k-1-i**2+2*i) - 2*v*(i-3)]])
P = sp.expand(M.det())
sub = {v: sp.Rational(1,2), e: sp.Rational(1,102400), h: sp.Rational(1,10**6)}
Pn = sp.expand(P.subs(sub)*64*10**18)
poly = sp.Poly(Pn, i)
print("64e18 P_l coefficients in kappa:")
for d, c in zip(range(6,-1,-1), poly.all_coeffs()):
    print(d, sp.expand(c))
# table pi_k of sec:tab-a
kk = k
table = {6: -64, 5: -255998991, 4: 192*kk - 319994650002515,
 3: 511997982*kk - 127994763015010999375,
 2: -192*kk**2 + 319992327003268*kk + 895982956005094002579,
 1: -255998991*kk**2 - 3218988513000625*kk - 2047993994985531001634,
 0: 64*kk**3 + 2322999247*kk**2 + 5157998188999183*kk + 1536019389993366000000}
ok = all(sp.expand(poly.coeff_monomial(i**d) - table[d]) == 0 for d in range(7))
print("table sec:tab-a matches determinant:", ok)
# C(iota) eq:s14-c0 vs l=0 block
M0 = M[:2,:2].subs(k,0)
P0 = sp.expand(M0.det())
C = -h**2*i**3 + h*(2*h+2*e*v-6*v)*i**2 + (3*h**2+2*e*h*v+12*h*v+4*e*(1+v**2)-8*v**2)*i + 6*h*v+4*e*(1+v**2)+16*v**2
print("P0 == -(i-2)C:", sp.expand(P0 + (i-2)*C) == 0)
# f-two check: P(2+w)
w = sp.symbols('w')
Pw = sp.expand(P.subs({v: sp.Rational(1,2)}).subs(i, 2+w))
f = {0: h*k*(k-3)*(3*e-(1-e)*h+(k+1)*h**2),
 1: -3*e*(k+5) - h*(k+3+21*e*k-9*e) - h**2*((4-e)*k**2-(1-9*e)*k+3-6*e) - 6*h**3*(k**2-1),
 2: 2+10*e + h*(5*k+7-9*e*k+36*e) + h**2*(16*k+7-8*e*k+17*e) - h**3*(3*k**2-12*k-11),
 3: -2+5*e - h*(7-29*e) + h**2*(8*k-9-2*e*k+17*e) + 12*h**3*k,
 4: -h*(5-6*e) - h**2*(15-7*e) + h**3*(3*k-10),
 5: -h**2*(4-e) - 6*h**3,
 6: -h**3}
okf = sp.expand(Pw - sum(f[j]*w**j for j in range(7))) == 0
print("eq:s14-f-two matches determinant:", okf)
import pickle
pickle.dump((str(P), str(C)), open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/vi11/P.pkl','wb'))
