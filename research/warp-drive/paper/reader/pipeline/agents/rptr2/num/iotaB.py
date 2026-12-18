from polys import *
import mpmath as m
m.mp.dps = 60
E = sp.Rational(1,102400)
def P(l, hh):
    kap = l*(l+2); X = hh*kap; W = hh/E; Y = E*kap
    Q = 2*i**2 - (3*X+10)*i + (4+X)*(3+X) + (3-2*W)*Y
    U = (2 + X - i)*Q
    FF = (F1 + h*F2 + h**2*F3).subs({x: X, w: W, h: hh})
    return sp.Poly(sp.expand(U + E*FF), i)
p = P(390, sp.Rational(1,10**6))
co = [m.mpf(sp.Rational(c).p)/sp.Rational(c).q for c in p.all_coeffs()]
rts = m.polyroots(co, maxsteps=200, extraprec=200)
near = [r for r in rts if abs(r - m.mpf('2.15288')) < 0.01]
print(near)
print('r_* =', m.mpf('2.152870531513212732616134'))
# compare with the integer polynomial of lem:is-gap-z: 64e18 P_390
P390 = [-64, -255998991, -319994620649555, -127994684740759511215, 944903378469873089619, -2546096242636821502034, 2379096657426967221840]
q = sp.Poly(sp.expand(64*10**18*p.as_expr()), i)
print([int(c) for c in q.all_coeffs()] == P390)
# excess at h=1e-6 and h_mu estimate
d0 = (m.sqrt(562501) - 750)/500
I = 17 + 2*m.mpf('4e-6') - m.sqrt(m.mpf(1000001000001))/125000
d1 = (m.sqrt(I) - 3)/2
ws = 356327*d0 + 1116082*d1
print('w_* =', ws, ' mu_Z approx', near[0].real + ws - 3)
def f(hh):
    pp = P(390, sp.Rational(hh))
    c = [m.mpf(sp.Rational(cc).p)/sp.Rational(cc).q for cc in pp.all_coeffs()]
    rr = [r for r in m.polyroots(c, maxsteps=200, extraprec=200) if abs(m.im(r)) < 1e-30 and abs(r - (2 + hh*152880)) < 0.01]
    return rr[0].real + ws - 3
for hh in [sp.Rational(1,10**6), sp.Rational(5,10**7), sp.Rational(10**6-1,10**12)]:
    print(float(hh), f(hh))
