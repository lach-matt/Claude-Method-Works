"""Chapter 58 (Scope): every number the chapter quotes, recomputed from the cited statements.
Exact integers and rationals (fractions), and python-flint arb balls for the transcendental ones."""
from fractions import Fraction as F
from flint import arb, ctx

ctx.prec = 200


def show(label, ok):
    print(('OK   ' if ok else 'FAIL ') + label)
    return ok


# lines 13-16: x_K = 1 means l5^2 sqrt(72 mu^2 / r^8) = 1, i.e. r^8 = 72 mu^2 l5^4 = (sqrt72 mu l5^2)^2
mu, l5 = F(7, 5), F(1, 10)
r8 = 72*mu**2*l5**4
show('r_q^8 = (sqrt(72) mu l5^2)^2', r8 == 72*(mu*l5**2)**2)

# line 21: env = sin^4(pi (v - 1/2)/3) has a jump 24 (pi/3)^4 = 8 pi^4/27 in its fourth derivative at v = 1/2
import sympy as sp
v = sp.symbols('v')
env = sp.sin(sp.pi*(v - sp.Rational(1, 2))/3)**4
d4 = sp.diff(env, v, 4)
show('fourth derivative of env at 1/2 from the right = 8 pi^4/27, from the left 0 (C^3 not C^4)',
     sp.simplify(d4.subs(v, sp.Rational(1, 2)) - 8*sp.pi**4/27) == 0
     and all(sp.simplify(sp.diff(env, v, k).subs(v, sp.Rational(1, 2))) == 0 for k in range(4)))

# lines 49-52 and 244-246: lambda0 < 0.0024433 and 10 l5 = 1 at the first seed
show('409 * 0.0024433 < 1 (factor above 409)', 409*F('0.0024433') < 1)
print('     1/0.0024433 =', float(1/F('0.0024433')))

# lines 58-60: delta <= 2^-(32d+9) gives log10 delta < -(59/196)(32d+9) since 2^196 > 10^59
show('2^196 > 10^59', 2**196 > 10**59)

# lines 66-71: thm:ec-lb-proved, cor:ec-lb-delta
c = 3*(1 - F(2, 10**5))
g_coef = F(27360)**2                      # g(z)^-2 = 27360^2 z^-2 (1 + 27360 z/1088)^-2
show('27360/1088 <= 25.15, so (1 + 25.15z)^-2 <= (1 + (27360/1088) z)^-2', F(27360, 1088) <= F('25.15'))
print('     27360/1088 =', float(F(27360, 1088)))
show('d > 2.2456e9 z^-2(1+25.15z)^-2: 3(1-2e-5)*27360^2 > 2.2456e9', c*g_coef > F('2.2456e9'))
show('d > 0.3168 gamma_C^2: 3(1-2e-5)(13/40)^2 > 0.3168', c*F(13, 40)**2 > F('0.3168'))
show('N_NM > 4.7158e10 ...: 21*3(1-2e-5)*27360^2 > 4.7158e10', 21*c*g_coef > F('4.7158e10'))
show('N_NM > 6.654 gamma_C^2: 63(1-2e-5)(13/40)^2 > 6.654', 21*c*F(13, 40)**2 > F('6.654'))
k = F(59, 196)*32
show('(59/196)*32 = 472/49', k == F(472, 49))
show('log10 delta < -2.163e10 ...: (472/49)*3(1-2e-5)*27360^2 > 2.163e10', k*c*g_coef > F('2.163e10'))
show('log10 delta < -3.052 gamma_C^2: (472/49)*3(1-2e-5)(13/40)^2 > 3.052', k*c*F(13, 40)**2 > F('3.052'))

# lines 72-75: d > 1.403e20 at the computational point
d = F('1.403e20')
show('N_NM = 21d+6 > 2.946e21', 21*d + 6 > F('2.946e21'))
show('log10 delta < -(59/196)(32d+9) < -1.351e21', F(59, 196)*(32*d + 9) > F('1.351e21'))
show('21 * 1.2250e27 = 2.5725e28 (N_NM > 2.5725e28 strict)', 21*F('1.2250e27') == F('2.5725e28'))

# lines 77-80: thm:uc-integer and prop:uc-data-order
D_NM = 142555436217695100271475851685218689090
show('D_NM < 1.42556e38', D_NM < F('1.42556e38'))
show('21 D_NM + 6 = 2,993,664,160,571,597,105,700,992,885,389,592,470,896 < 2.99367e39',
     21*D_NM + 6 == 2993664160571597105700992885389592470896 and 21*D_NM + 6 < F('2.99367e39'))
show('22 D_NM + 345 = 3,136,219,596,789,292,205,972,468,737,074,811,160,325 < 3.13622e39',
     22*D_NM + 345 == 3136219596789292205972468737074811160325 and 22*D_NM + 345 < F('3.13622e39'))
show('with the exact D_NM and L_P <= 43: 22 D_NM + 349 < 3.13622e39', 22*D_NM + 349 < F('3.13622e39'))
bad = 22*F('1.42556e38') + 349
show('FINDING n1: from the printed rounded bound d < 1.42556e38 and L_P <= 43 alone, '
     'K <= 22*1.42556e38 + 349 is NOT below 3.13622e39', not (bad < F('3.13622e39')))
print('     22*1.42556e38 + 349 =', float(bad), ' vs 3.13622e39;  even with L_P <= 39:',
      float(22*F('1.42556e38') + 345))

# line 136-138 area not numeric; lines 115-118: 2.709e-12 < 2.71e-12
show('2.709e-12 < 2.71e-12', F('2.709e-12') < F('2.71e-12'))

# lines 244-249: prop:tl5-scales
q = arb(72)**(arb(1)/4)
q2 = (arb(72)/100)**(arb(1)/4)
show('72^(1/4) in (2.912, 2.913), > 2.91', q > arb('2.912') and q < arb('2.913'))
show('(72/100)^(1/4) in (0.9211, 0.9212), > 0.92', q2 > arb('0.9211') and q2 < arb('0.9212'))
print('     72^(1/4) =', q.str(10), ' (0.72)^(1/4) =', q2.str(10))
show('integer forms: 2.912^4 < 72 < 2.913^4, 0.9211^4 < 0.72 < 0.9212^4',
     F('2.912')**4 < 72 < F('2.913')**4 and F('0.9211')**4 < F('0.72') < F('0.9212')**4)

# lines 253-254: -0.7698 < u0 < -0.7697, u0 the root of 2u + ln((1-u)/(1+u)) = 1/2 on (-1, 0)
def G(u):
    u = arb(u)
    return 2*u + ((1 - u)/(1 + u)).log()
show('G(-0.7698) > 1/2 > G(-0.7697), G decreasing on (-1, 0)',
     G('-0.7698') > arb('0.5') and G('-0.7697') < arb('0.5'))
print('     G(-0.7698) =', G('-0.7698').str(8), ' G(-0.7697) =', G('-0.7697').str(8))
