import sympy as sp
i, h, e, v, k, w = sp.symbols('iota h e v kappa w')

def hN(l=None, kap=k):
    M = sp.Matrix([
        [h*(kap - i**2 + 2*i) - 2*v*(i - 2), 2*(i - 2), 2*kap],
        [2*e*(i + 1), h*(kap + 3 - i**2 + 2*i) + 2*e*v*(i + 1) - 4*v*(i - 2), -2*kap*(h + v)],
        [-2*e, -2*(e*v + h), h*(kap - 1 - i**2 + 2*i) - 2*v*(i - 3)]])
    return M

P = sp.expand(hN().det())
M0 = hN(kap=0)[:2, :2]
P0 = sp.expand(M0.det())
C = (-h**2*i**3 + h*(2*h + 2*e*v - 6*v)*i**2 + (3*h**2 + 2*e*h*v + 12*h*v + 4*e*(1 + v**2) - 8*v**2)*i
     + 6*h*v + 4*e*(1 + v**2) + 16*v**2)
print('P0 + (i-2)C =', sp.simplify(P0 + (i - 2)*C))
half = {v: sp.Rational(1, 2)}
Ch = sp.expand(C.subs(half))
print('C(2) =', sp.factor(Ch.subs(i, 2)), ' target', sp.expand(3*h + 6*h**2 + 15*e + 6*e*h - Ch.subs(i, 2)))
print('C(3) =', sp.expand(Ch.subs(i, 3)), ' diff', sp.expand(-2 + 20*e - 6*h + 12*e*h - Ch.subs(i, 3)))
# eq:s14-f-two
f = [h*k*(k - 3)*(3*e - (1 - e)*h + (k + 1)*h**2),
     -3*e*(k + 5) - h*(k + 3 + 21*e*k - 9*e) - h**2*((4 - e)*k**2 - (1 - 9*e)*k + 3 - 6*e) - 6*h**3*(k**2 - 1),
     2 + 10*e + h*(5*k + 7 - 9*e*k + 36*e) + h**2*(16*k + 7 - 8*e*k + 17*e) - h**3*(3*k**2 - 12*k - 11),
     -2 + 5*e - h*(7 - 29*e) + h**2*(8*k - 9 - 2*e*k + 17*e) + 12*h**3*k,
     -h*(5 - 6*e) - h**2*(15 - 7*e) + h**3*(3*k - 10),
     -h**2*(4 - e) - 6*h**3,
     -h**3]
Pw = sp.expand(P.subs(half).subs(i, 2 + w))
Fw = sp.expand(sum(f[j]*w**j for j in range(7)))
print('f-two identity:', sp.expand(Pw - Fw) == 0)
P1 = sp.expand(P.subs(half).subs(k, 3))
P13 = sp.expand(P1.subs(i, 3))
print('P1(3) =', P13, ' diff', sp.expand(P13 - (-9*e + (4 - 10*e)*h + 15*h**2)))
P152 = sp.expand(P1.subs(i, sp.Rational(5, 2)))
tgt = (sp.Rational(1, 4) - 71*e/8 + (sp.Rational(21, 16) - 83*e/4)*h - (sp.Rational(55, 16) + 189*e/32)*h**2
       - 945*h**3/64)
print('P1(5/2) =', P152, ' diff', sp.expand(P152 - tgt))
print('P1(2) =', sp.expand(P1.subs(i, 2)))
f1k3 = sp.expand(f[1].subs(k, 3))
print('f1 at k=3:', f1k3, ' dP1(2):', sp.expand(sp.diff(P1, i).subs(i, 2) - f1k3))
E = sp.Rational(1, 102400)
# sign checks over h in (0,1e-6]
print('9e =', float(9*E), ' 4h+15h^2 at 1e-6:', 4e-6 + 15e-12)
print('1/4-71e/8 =', float(sp.Rational(1, 4) - 71*E/8))
print('21/16-83e/4 >0:', float(sp.Rational(21, 16) - 83*E/4))
H = sp.Rational(1, 10**6)
print('(55/16+189e/32)h^2+945h^3/64 at 1e-6:', float((sp.Rational(55, 16) + 189*E/32)*H**2 + 945*H**3/64))
print('20e+12eh at 1e-6 =', float(20*E + 12*E*H))
import pickle
pickle.dump({'P': P}, open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpi11calc/P.pkl', 'wb'))
