#!/usr/bin/env python3
"""RR20 check 1: the sextic split of lem:s14-sextic-split, from eq:s14-nl, exact (sympy)."""
from sympy import (symbols, Matrix, Rational as Q, expand, simplify, factor, Poly, div, sqrt,
                   nsimplify, together, cancel, collect, S)

io, x, h, eps0, kap, e, v = symbols('iota x h epsilon0 kappa e v')

def hN(io, kap, h, e, v):
    return Matrix([
        [h*(kap - io**2 + 2*io) - 2*v*(io - 2), 2*(io - 2), 2*kap],
        [2*e*(io + 1), h*(kap + 3 - io**2 + 2*io) + 2*e*v*(io + 1) - 4*v*(io - 2), -2*kap*(h + v)],
        [-2*e, -2*(e*v + h), h*(kap - 1 - io**2 + 2*io) - 2*v*(io - 3)]])

Pl = expand(hN(io, kap, h, e, v).det())
# substitute v = 1/2, e = eps0 h, kappa = x/h
Pl_x = expand(Pl.subs({v: Q(1, 2), e: eps0*h}).subs(kap, x/h))

M0 = Matrix([[2 + x - io, 2*(io - 2), 2*x], [0, 4 + x - 2*io, -x], [-2*eps0, -(eps0 + 2), 3 + x - io]])
M1 = Matrix([[2*io - io**2, 0, 0], [2*eps0*(io + 1), (io + 1)*(eps0 + 3 - io), -2*x], [0, 0, 2*io - io**2 - 1]])
print('det(M0+hM1) == P_l(x) :', expand((M0 + h*M1).det() - Pl_x) == 0)

calQ = 2*io**2 - (3*x + 10)*io + x**2 + (5 + 3*eps0)*x + 12
U = expand((2 + x - io)*calQ)
print('det M0 == U :', expand(M0.det() - U) == 0)
R3 = io*(io - 2)*(io - 1)**2*(io + 1)*(eps0 + 3 - io)
print('det M1 == R3 :', expand(M1.det() - R3) == 0)

PP = Poly(expand((M0 + h*M1).det()), h)
c = {k: expand(PP.coeff_monomial(h**k)) for k in range(4)}
R1, R2 = c[1], c[2]
print('h^0 == U :', expand(c[0] - U) == 0, ' h^3 == R3:', expand(c[3] - R3) == 0)

# text formulas for R1 (via D2) and R2
D2 = ((2 + x - io)*((io + 1)*(eps0 + 3 - io)*(3 + x - io) - 2*(eps0 + 2)*x)
      - 4*eps0*(io + 1)*((io - 2)*(3 + x - io) + (eps0 + 2)*x)
      + 4*eps0*x*(2*(io - 2) + (io + 1)*(eps0 + 3 - io)))
R1t = (2*io - io**2)*((4 + x - 2*io)*(3 + x - io) - (eps0 + 2)*x) + D2 - (io - 1)**2*(2 + x - io)*(4 + x - 2*io)
R2t = (-(io - 1)**2*(io + 1)*((2 + x - io)*(eps0 + 3 - io) - 4*eps0*(io - 2))
       - (2*io - io**2)*(io - 1)**2*(4 + x - 2*io)
       + (2*io - io**2)*((io + 1)*(eps0 + 3 - io)*(3 + x - io) - 2*(eps0 + 2)*x))
print('R1 text formula :', expand(R1 - R1t) == 0)
print('R2 text formula :', expand(R2 - R2t) == 0)
# table formulas (96-tables.md lines 35-39)
R1tab = (eps0*(5*io**3 - 9*io**2*x + io*x**2 - 20*io**2 + 15*io*x - x**2 + 5*io - 3*x + 30)
         - 5*io**4 + 8*io**3*x - 3*io**2*x**2 + 33*io**3 - 32*io**2*x + 6*io*x**2 - 71*io**2 + 33*io*x - 2*x**2 + 45*io + x + 10)
R2tab = (eps0*(6*io**4 - 2*io**3*x - 19*io**3 + 4*io**2*x + 6*io**2 - io*x + 21*io - x - 10)
         - 4*io**5 + 3*io**4*x + 25*io**4 - 12*io**3*x - 49*io**3 + 12*io**2*x + 21*io**2 + 21*io - 3*x - 6)
print('R1 table :', expand(R1 - R1tab) == 0, ' R2 table :', expand(R2 - R2tab) == 0)

E0 = Q(625, 64)
hv = Q(1, 10**6)
print('eps0 = e/h :', Q(1, 102400)/hv == E0)
# table sextic coefficients
Pk = expand(64*10**18*Pl.subs({v: Q(1, 2), e: Q(1, 102400), h: hv}))
pk = Poly(Pk, io)
tab = {6: -64, 5: -255998991, 4: 192*kap - 319994650002515, 3: 511997982*kap - 127994763015010999375,
       2: -192*kap**2 + 319992327003268*kap + 895982956005094002579,
       1: -255998991*kap**2 - 3218988513000625*kap - 2047993994985531001634,
       0: 64*kap**3 + 2322999247*kap**2 + 5157998188999183*kap + 1536019389993366000000}
print('sextic table :', all(expand(pk.coeff_monomial(io**k) - tab[k]) == 0 for k in range(7)))

# (ii)
Qv = expand(calQ.subs(io, 2 + x))
print('Q(2+x,x) =', factor(Qv), '; at eps0:', factor(Qv.subs(eps0, E0)))
W = R1 + h*R2 + h**2*R3
WB = expand(W.subs(io, 2 + x).subs(eps0, E0))
c0 = x**2 + Q(5866, 1683)*x + Q(5000, 561)
c1 = Q(64, 1683)*x**4 - Q(2308, 1683)*x**3 - Q(4439, 561)*x**2 - Q(1019, 99)*x - 2
c2 = Q(64, 1683)*x**5 - Q(241, 1683)*x**4 - Q(415, 187)*x**3 - Q(625, 99)*x**2 - Q(11329, 1683)*x - Q(1378, 561)
print('W(2+x) = -(1683/64) x c :', expand(WB + Q(1683, 64)*x*(c0 + h*c1 + h**2*c2)) == 0)
print('R2(2+x) text :', expand(R2.subs(io, 2 + x) + x*(x**4 + 3*x**3 - 3*x**2 - 7*x + 6
                                    - eps0*(4*x**3 + 21*x**2 + 27*x + 6))) == 0)
print('R3(2+x) text :', expand(R3.subs(io, 2 + x) - x*(2 + x)*(1 + x)**2*(3 + x)*(eps0 + 1 - x)) == 0)
print('c2 factored :', expand(c2 - (2 + x)*(1 + x)**2*(3 + x)*(64*x - 689)/1683) == 0)
# s-free part of R1(2+x+s,x)
s = symbols('s')
R1B = expand(R1.subs(io, 2 + x + s).subs(eps0, E0))
R1Btab = (-5*s**4 - 12*s**3*x - 9*s**2*x**2 - 2*s*x**3 + Q(2677, 64)*s**3 + Q(1715, 32)*s**2*x - Q(465, 32)*s*x**2
          - Q(1683, 64)*x**3 + Q(3349, 32)*s**2 + Q(335, 64)*s*x - Q(2933, 32)*x**2 - Q(9567, 64)*s - Q(1875, 8)*x)
print('R1(2+x+s) table :', expand(R1B - R1Btab) == 0)
a = (3*x + 10)/4
R1a = expand(R1.subs(io, a + s).subs(eps0, E0))
R1atab = (-5*s**4 - 7*s**3*x - Q(15, 8)*s**2*x**2 + Q(9, 16)*s*x**3 + Q(27, 256)*x**4 + Q(2037, 64)*s**3
          + Q(3001, 256)*s**2*x - Q(36209, 1024)*s*x**2 - Q(80637, 4096)*x**3 + Q(20467, 128)*s**2
          - Q(7711, 256)*s*x - Q(212245, 2048)*x**2 - Q(4085, 256)*s - Q(221051, 1024)*x - Q(22355, 512))
print('R1(a+s) table :', expand(R1a - R1atab) == 0)

# bounds on |h c1 + h^2 c2|: sum of absolute values of terms at right end
def absmaj(p, X):
    P = Poly(p, x)
    return sum(abs(cf)*X**m[0] for m, cf in zip(P.monoms(), P.coeffs()))
for X, bd in [(16, Q(11, 1000)), (50, Q(43, 100)), (70, Q(143, 100))]:
    val = hv*absmaj(c1, X) + hv**2*absmaj(c2, X)
    print(f'|hc1+h^2c2| on [0,{X}] <=', float(val), '<', float(bd), val < bd)
for X, bd in [(Q(1, 2), Q(1092, 100)), (4, Q(3886, 100)), (16, Q(32069, 100)), (50, Q(26832, 10)), (70, 5153)]:
    print('c0(', X, ') =', float(c0.subs(x, X)), '<', float(bd), c0.subs(x, X) < bd)

# (iii) discriminant
disc = expand((3*x + 10)**2 - 8*(x**2 + (5 + 3*eps0)*x + 12))
print('disc Q =', disc.subs(eps0, E0), ' ; 24eps0-20 =', 24*E0 - 20)
DQ = x**2 - Q(1715, 8)*x + 4
print('DQ(0.01866)>0>DQ(0.01867):', DQ.subs(x, Q(1866, 100000)) > 0 > DQ.subs(x, Q(1867, 100000)))
print('x+ =', float(Q(1715, 16) + sqrt(Q(1715, 16)**2 - 4)))
zeta2 = expand(((3*x + 10)**2 - DQ)/16)
print('|zeta|^2 text :', expand(zeta2 - (8*x**2 + Q(2195, 8)*x + 96)/16) == 0)

# (v) Lambda via remainder
Wv = expand(W.subs(eps0, E0))
Uv = expand(U.subs(eps0, E0))
qt, rem = div(Poly(Wv, io), Poly(Uv, io))
rem2 = rem.coeff_monomial(io**2)
L0 = Q(17, 8)*x**2 - Q(5851, 128)*x - Q(9055, 128)
L1 = Q(47, 8)*x**3 - Q(2587, 16)*x**2 - Q(1079831, 8192)*x - Q(43031, 128)
L2 = Q(129, 32)*x**4 - Q(36419, 512)*x**3 - Q(157055, 32768)*x**2 + Q(1864635, 16384)*x - Q(12933, 64)
print('Lambda :', expand(rem2 + 2*(L0 + h*L1 + h**2*L2)) == 0)
W0 = Q(5, 2)*io + Q(9, 4)*x - Q(2997, 128)
W1 = 2*io**2 + (Q(7, 2)*x - Q(1779, 64))*io + Q(19, 4)*x**2 - Q(10179, 128)*x - Q(13991, 128)
W2 = (io**3/2 + (Q(5, 4)*x - Q(561, 128))*io**2 + (Q(17, 8)*x**2 - Q(473, 32)*x - Q(609, 32))*io
      + Q(49, 16)*x**3 - Q(18265, 512)*x**2 - Q(666461, 16384)*x - Q(7933, 128))
print('quotient table :', expand(qt.as_expr() - (W0 + h*W1 + h**2*W2)) == 0)
Pi0 = expand(L0 - c0)
print('Pi0 :', expand(Pi0 - (Q(9, 8)*x**2 - Q(10598081, 215424)*x - Q(5719855, 71808))) == 0)
for X, bd in [(35, Q(57, 100)), (70, Q(417, 100))]:
    val = hv*absmaj(expand(L1 - c1), X) + hv**2*absmaj(expand(L2 - c2), X)
    print(f'|Pi-Pi0| on [0,{X}] <=', float(val), val < bd)
xv = Q(4, 9)*Q(10598081, 215424)
print('vertex x, value', float(xv), float(Pi0.subs(x, xv)), ' Pi0(0,35,70):', [float(Pi0.subs(x, t)) for t in (0, 35, 70)])
print('Pi0prime(0,35,70):', [float(Pi0.diff(x).subs(x, t)) for t in (0, 35, 70)])

# numeric check of Re(W(zeta)/U'(zeta)) = Pi/2 at sample x
import mpmath as mp
mp.mp.dps = 40
for X in [Q(1, 10), Q(5, 2), 30, 69]:
    a_ = (3*X + 10)/Q(4); b_ = mp.sqrt(-DQ.subs(x, X))/4
    z = mp.mpc(a_, b_)
    Wn = mp.mpf(0); Un = mp.mpf(0)
    Wf = Poly(Wv.subs({x: X, h: hv}), io); Uf = Poly(Uv.subs(x, X).diff(io), io)
    Wz = sum(mp.mpf(float(0)) + mp.mpf(cf.p)/cf.q * z**m[0] for m, cf in zip(Wf.monoms(), Wf.coeffs()))
    Uz = sum(mp.mpf(cf.p)/cf.q * z**m[0] for m, cf in zip(Uf.monoms(), Uf.coeffs()))
    lhs = mp.re(Wz/Uz)
    PiX = (L0 + hv*L1 + hv**2*L2 - c0 - hv*c1 - hv**2*c2).subs(x, X)
    print('x=', X, ' Re W/U\' =', mp.nstr(lhs, 20), ' Pi/2 =', mp.nstr(mp.mpf(PiX.p)/PiX.q/2, 20))

# keep R1,R2 for other scripts
import pickle, os
pickle.dump({'R1': R1, 'R2': R2, 'R3': R3, 'U': U}, open(os.path.join(os.path.dirname(__file__), 'sextic.pkl'), 'wb'))
