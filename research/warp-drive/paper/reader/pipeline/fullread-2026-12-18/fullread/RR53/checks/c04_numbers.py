"""RR53 check c04: the numerical constants of the chapter, in exact rationals (fractions) and arb balls (python-flint).

Each line prints the claim and True/False.  Covers: thm:edge-past (arcsin(1/4), cos 0.253), lem:edge-a,
lem:edge-disc, prop:edge-envelope, cor:edge-envelope, rem:edge-envelope-limits, cor:l-24-envelopes,
prop:l-24-transition, rem:l-24-sharp, cor:l-24-period, prop:edge-dips (lambda_h), prop:edge-lambda-25.
Also re-derives eq:edge-a from eq:edge-envelope with sympy.  python-flint 0.9, sympy 1.14.
"""
from fractions import Fraction as Fr
import math
import flint
from flint import arb
import sympy as sp

flint.ctx.prec = 200
def A_(q):
    q = Fr(q)
    return arb(q.numerator)/q.denominator
ok_all = True
def claim(text, val):
    global ok_all
    ok_all &= bool(val)
    print(f'  {"OK " if val else "NO "} {text}')

pi = arb.pi()
print('thm:edge-past')
claim('arcsin(1/4) < 0.253', A_(Fr(1, 4)).asin() < arb('0.253'))
claim('(3/4) cos 0.253 > 0.72', A_(Fr(3, 4))*arb('0.253').cos() > arb('0.72'))

print('lem:edge-a: eq:edge-a from eq:edge-envelope, and the disc constants')
x = sp.symbols('x', positive=True)
xi = (2*(x + sp.Rational(1, 2)) - 4)/3
logenv = 12*sp.log(sp.cos(sp.pi*xi/2)) - xi**2/(1 - xi**2)
R0 = x**2*sp.diff(logenv, x)
R0text = sp.Rational(3, 4) - sp.Rational(3, 4)*(x/(3 - x))**2 + 4*sp.pi*x**2*sp.cot(sp.pi*x/3)
for xv in (sp.Rational(1, 7), sp.Rational(1, 2), sp.Rational(5, 3), sp.Rational(29, 10)):
    claim(f'R_0 formula at x = {xv}', abs(sp.N((R0 - R0text).subs(x, xv), 40)) < 1e-35)
claim('log env formula eq:edge-log (difference constant in x)',
      abs(sp.N(sp.diff(logenv - (1 + 12*sp.log(sp.sin(sp.pi*x/3)) - sp.Rational(3, 4)*(1/x + 1/(3 - x))), x).subs(x, sp.Rational(3, 5)), 40)) < 1e-35)
r = A_(Fr(1, 100))
e0 = A_(Fr(3, 4))*(r/(3 - r))**2 + 4*pi**2/9*r**3/(1 - r**2/9)
e0p = A_(Fr(9, 2))*r/(3 - r)**3 + 4*pi**2/9*(3*r**2 - r**4/9)/(1 - r**2/9)**2
claim('(3 - r)^2 >= 8.94, (3 - r)^3 >= 26.7 at r = 1/100', (3 - r)**2 >= arb('8.94') and (3 - r)**3 >= arb('26.7'))
claim('0.75/8.94 <= 0.0839 and 4.45/0.9999 * 0.01 <= 0.0446', Fr(75, 894) <= Fr(839, 10000) and Fr(445, 9999) <= Fr(446, 10000))
claim('ê_0(1/100)/r^2 < 1/7 (value %.5f)' % float((e0/r**2).mid()), e0/r**2 < A_(Fr(1, 7)))
claim('ê_0\'(1/100)/r <= 0.303 (value %.5f)' % float((e0p/r).mid()), e0p/r <= arb('0.303'))
claim('4.5/26.7 <= 0.1686 and 4.45*3/0.9999^2 <= 13.4', Fr(45, 267) <= Fr(1686, 10000) and Fr(1335, 1)/Fr(9999, 10000)**2/100 <= Fr(134, 10))
# the coefficient bound 2 zeta(2n) <= pi^2/3 is standard; check the Taylor coefficients of 1/w - cot w numerically
w = sp.symbols('w')
ser = sp.series(1/w - sp.cot(w), w, 0, 12).removeO()
coeffs = [ser.coeff(w, 2*n - 1) for n in range(1, 6)]
claim('Taylor coefficients of 1/w - cot w are 2 zeta(2n)/pi^(2n)', all(sp.simplify(cf - 2*sp.zeta(2*n)/sp.pi**(2*n)) == 0 for n, cf in zip(range(1, 6), coeffs)))

print('lem:edge-disc')
f = lambda n: Fr((n + 1)*(n + 14), 216*(n + 2)**4)
claim('max_n (n+1)(n+14)/(216(n+2)^4) <= 15/(216*27)', max(f(n) for n in range(1, 200)) <= Fr(15, 216*27))
claim('15/(216*27) < 1/388', Fr(15, 216*27) < Fr(1, 388))
claim('max_n (n+1)/(12(n+2)^2) <= 1/36', max(Fr(n + 1, 12*(n + 2)**2) for n in range(1, 200)) <= Fr(1, 36))
claim('1/36 + 1/388 < 0.031 < 3/32', Fr(1, 36) + Fr(1, 388) < Fr(31, 1000) < Fr(3, 32))
claim('4/3 + 8/27 = 44/27 <= 2', Fr(4, 3) + Fr(8, 27) == Fr(44, 27) <= 2)

print('prop:edge-envelope and cor:edge-envelope')
rho = lambda n: Fr(1, 24*(n + 2)**2)
claim('12 rho + rho^2/7 <= 0.056 < 3/32 at n = 1', 12*rho(1) + rho(1)**2/7 <= Fr(56, 1000) < Fr(3, 32))
claim('3/4 - 3/32 = 21/32 = 7a/8 (a = 3/4)', Fr(3, 4) - Fr(3, 32) == Fr(21, 32) == Fr(7, 8)*Fr(3, 4))
claim('12 + rho/2 <= 13', 12 + rho(1)/2 <= 13)
Bx = lambda n: Fr(2*(n + 1)*(n + 14), 1)/(Fr(3, 4)*96*(n + 2)**2)
claim('B_k x <= (n+14)/(36(n+2)) <= 15/108 < 1/7 for all n', all(Bx(n) <= Fr(n + 14, 36*(n + 2)) <= Fr(15, 108) for n in range(1, 300)) and Fr(15, 108) < Fr(1, 7))
claim('2kx <= 2(n+1)/(96(n+2)^2) <= 1/144', all(Fr(2*(n + 1), 96*(n + 2)**2) <= Fr(1, 144) for n in range(1, 300)))
claim('1/144 + 1/6048 < 1/140', Fr(1, 144) + Fr(1, 6048) < Fr(1, 140))
claim('1 - 1/(140 * 3/4) >= 99/100', 1 - 1/(140*Fr(3, 4)) >= Fr(99, 100))
claim('12/864 + 1/144 + 3/(7*864) < 0.0214', Fr(12, 864) + Fr(1, 144) + Fr(3, 7*864) < Fr(214, 10000))
claim('1/144 + 3/(7*864) < 0.0075', Fr(1, 144) + Fr(3, 7*864) < Fr(75, 10000))
claim('3/4 - 1/140 >= 0.74 and 1 - 1/140 >= 0.99', Fr(3, 4) - Fr(1, 140) >= Fr(74, 100) and 1 - Fr(1, 140) >= Fr(99, 100))
claim('0.0214/0.74 <= 1/30 and 0.0075/0.99 <= 1/30', Fr(214, 10000)/Fr(74, 100) <= Fr(1, 30) and Fr(75, 10000)/Fr(99, 100) <= Fr(1, 30))
claim('sqrt(0.74) >= 0.86, (61/30)/0.86 < 12/5', Fr(86, 100)**2 <= Fr(74, 100) and Fr(61, 30)/Fr(86, 100) < Fr(12, 5))
claim('sqrt(0.99) >= 0.99, (61/30)/0.99 < 21/10', Fr(99, 100)**2 <= Fr(99, 100) and Fr(61, 30)/Fr(99, 100) < Fr(21, 10))
claim('3/4 + 12/200 = 81/100', Fr(3, 4) + Fr(12, 200) == Fr(81, 100))
claim('2x^2/7 <= 0.002x for x <= 1/200', 2*Fr(1, 200)/7 <= Fr(2, 1000))
claim('11.998(3/4+12x) - 18(3/2+11.998x) = -18.0015 - 71.988x',
      Fr(11998, 1000)*Fr(3, 4) - 18*Fr(3, 2) == Fr(-180015, 10000) and Fr(11998, 1000)*12 - 18*Fr(11998, 1000) == Fr(-71988, 1000))
h = lambda xx: (A_(Fr(3, 2)) + arb('11.998')*xx)/(A_(Fr(3, 4)) + 12*xx)**A_(Fr(3, 2))
hv = h(A_(Fr(1, 200)))
claim('h(1/200) = 1.55999/0.729 = 2.13990... > 2.13951 (value %.7f)' % float(hv.mid()), hv > arb('2.13951') and abs(hv - arb('2.13990')) < arb('1e-5'))
claim('h(0) = 4/sqrt(3)', abs(h(arb(0)) - 4/arb(3).sqrt()) < arb('1e-50'))
claim('sqrt(3)/(60 J) < 1/2 for J >= 1;  J (12/5)(2/sqrt 3)/(96 J^2) = sqrt(3)/(60 J)',
      abs(A_(Fr(12, 5))*2/arb(3).sqrt()/96 - arb(3).sqrt()/60) < arb('1e-50') and arb(3).sqrt()/60 < A_(Fr(1, 2)))

print('rem:edge-envelope-limits')
lim = 4/arb(3).sqrt()
claim('4/sqrt 3 = 2.309...', abs(lim - arb('2.3094')) < arb('1e-4'))
claim('12/5 exceeds 4/sqrt 3 by 3.9 %% (%.3f %%)' % float(((A_(Fr(12, 5))/lim - 1)*100).mid()), abs((A_(Fr(12, 5))/lim - 1)*100 - arb('3.9')) < arb('0.05'))
claim('21/10 exceeds 2 by 5 %', Fr(21, 10)/2 - 1 == Fr(5, 100))
claim('2.13951 is 7.4 %% below 4/sqrt 3 (%.3f %%)' % float(((1 - arb('2.13951')/lim)*100).mid()), abs((1 - arb('2.13951')/lim)*100 - arb('7.4')) < arb('0.05'))
claim('rem:edge-sin4: 4!(pi/3)^4 = 8 pi^4/27', sp.simplify(24*(sp.pi/3)**4 - 8*sp.pi**4/27) == 0)

print('cor:l-24-envelopes')
claim('(a) (2/9)(4/25) = 8/225, (3/4)(8/225) = 2/75', Fr(2, 9)*Fr(4, 25) == Fr(8, 225) and Fr(3, 4)*Fr(8, 225) == Fr(2, 75))
claim('(a) 2/75 * L <= 1/10 iff L <= 15/4;  8/225 * L <= 1e-3 iff L <= 9/320', Fr(1, 10)/Fr(2, 75) == Fr(15, 4) and Fr(1, 1000)/Fr(8, 225) == Fr(9, 320))
claim('(b) kappa(1) = 4 pi/sqrt 3 + 9/16 > 7, 16 pi^2 > 147', 4*pi/arb(3).sqrt() + A_(Fr(9, 16)) > 7 and 16*pi**2 > 147)
claim('(b) (3/4)(1 - 1/4) = 9/16 and (3/4)(1 + 1/2) = 9/8, (3/4)^6 = 729/4096', Fr(3, 4)*(1 - Fr(1, 4)) == Fr(9, 16) and Fr(3, 4)*Fr(3, 2) == Fr(9, 8) and Fr(3, 4)**6 == Fr(729, 4096))
claim('(b) 2/(9*7) = 2/63, (3/4)(2/63) = 1/42, thresholds 21/5 and 63/2000',
      Fr(2, 63)*Fr(3, 4) == Fr(1, 42) and Fr(1, 10)*42 == Fr(21, 5) and Fr(1, 1000)/Fr(2, 63) == Fr(63, 2000))

print('prop:l-24-transition, rem:l-24-sharp, cor:l-24-period')
claim('1.001^2 = 1.002001', Fr(1001, 1000)**2 == Fr(1002001, 1000000))
for R_, val in ((Fr(11, 10), '0.8970489'), (Fr(106, 100), '0.93712894'), (Fr(1005, 1000), '0.992238995')):
    claim(f'1.99925 - 1.002001 R at R = {float(R_)} = {val}', Fr(199925, 100000) - Fr(1002001, 1000000)*R_ == Fr(val))
claim('(1 + 1e-3/8)/1e3 <= 1.001e-3;  0.999^2 >= 0.998', (1 + Fr(1, 8000))/1000 <= Fr(1001, 1000000) and Fr(999, 1000)**2 >= Fr(998, 1000))
claim('2.001001 - 0.998 * 1.1 = 0.903201', Fr('2.001001') - Fr('0.998')*Fr('1.1') == Fr('0.903201'))
claim('2.001001 - 0.998 * 1.075 = 0.928151 < 0.93', Fr('2.001001') - Fr('0.998')*Fr('1.075') == Fr('0.928151') < Fr('0.93'))
claim('0.903201 - 0.89 < 0.014', Fr('0.903201') - Fr('0.89') < Fr('0.014'))
claim('2 + 1.000125/2 <= 3', 2 + Fr('1.000125')/2 <= 3)
claim('e^(1/26) < 26/25', A_(Fr(1, 26)).exp() < A_(Fr(26, 25)))
claim('0.89 * 2 * 25/26 >= 1.71', Fr('0.89')*2*Fr(25, 26) >= Fr('1.71'))

print('prop:edge-dips: lambda_h')
for d_, E_ in ((Fr(1, 10), '35.79'), (Fr(1, 2), '40.14')):
    y = (2*A_(3 + d_).sqrt() + (A_(4*(3 + d_)) + arb('1.6')).sqrt())/arb('0.8')
    E = y**2/arb(10).log()
    claim(f'lambda_h({d_}) = 10^(-{E_}...)  (E = {float(E.mid()):.4f})', E > arb(E_) and E < arb(E_) + arb('0.01'))
    # y_h solves 0.4 y^2 - 2 sqrt(3+d) y - 1 = 0
    claim('   y_h is the root of 0.4y^2 - 2 sqrt(3+delta) y - 1', abs(arb('0.4')*y**2 - 2*A_(3 + d_).sqrt()*y - 1) < arb('1e-40'))
claim('N - 8.4 - delta >= 0.1 at N = 9, delta = 1/2', 9 - Fr('8.4') - Fr(1, 2) >= Fr('0.1'))

print('prop:edge-lambda-25')
f44 = math.factorial(44)
claim('44! = 2658271574788448768043625811014615890319638528000000000', f44 == 2658271574788448768043625811014615890319638528000000000)
claim('log10 44! >= 54.4245', arb(f44).log()/arb(10).log() >= arb('54.4245'))
claim('44 log10 88 >= 85.5572', 44*arb(88).log()/arb(10).log() >= arb('85.5572'))
claim('7744/(175 ln 10) <= 19.2182', arb(7744)/(175*arb(10).log()) <= arb('19.2182'))
claim('1 - (87/88)^2 = 175/7744', 1 - Fr(87, 88)**2 == Fr(175, 7744))
claim('54.4245 + 85.5572 - 19.2182 = 120.7635', Fr('54.4245') + Fr('85.5572') - Fr('19.2182') == Fr('120.7635'))
claim('log10 2 >= 0.301029 and 133 * 0.301029 >= 40.0368', arb(2).log()/arb(10).log() >= arb('0.301029') and 133*Fr('0.301029') >= Fr('40.0368'))
claim('40.0368 + 120.7635 >= 160.79', Fr('40.0368') + Fr('120.7635') >= Fr('160.79'))
claim('2.838846^2 < 8.059047 < 3.5 * 2.302585 and ln 10 >= 2.302585', Fr('2.838846')**2 < Fr('8.059047') < Fr('3.5')*Fr('2.302585') and arb(10).log() >= arb('2.302585'))
claim('44 * 0.301029 * 2.838846 >= 37.601', 44*Fr('0.301029')*Fr('2.838846') >= Fr('37.601'))
claim('37.601^2 + 2*160.79 >= 1735.415', Fr('37.601')**2 + 2*Fr('160.79') >= Fr('1735.415'))
claim('41.6583^2 <= 1735.414', Fr('41.6583')**2 <= Fr('1735.414'))
claim('79.2593^2 >= 6282.03', Fr('79.2593')**2 >= Fr('6282.03'))
# direct evaluation of E_H at delta = 1/2, M_P = 44 with B_44 replaced by its lower bound
b1 = 44*arb(2).log()/arb(10).log()*(arb('3.5')*arb(10).log()).sqrt()
lB = (arb(f44).log() + 44*arb(88).log() - arb(7744)/175)/arb(10).log()
c1 = 133*arb(2).log()/arb(10).log() + lB
y = b1 + (b1**2 + 2*c1).sqrt()
claim('E_H lower bound evaluated directly: %.3f >= 6282.03' % float((y**2).mid()), y**2 >= arb('6282.03'))
claim('d/ddelta of sqrt(3+d)/(2d) = (d - 2(3+d))/(4 d^2 sqrt(3+d))',
      sp.simplify(sp.diff(sp.sqrt(3 + x)/(2*x), x) - (x - 2*(3 + x))/(4*x**2*sp.sqrt(3 + x))) == 0)
print('\nALL OK' if ok_all else '\nSOME FAIL')
