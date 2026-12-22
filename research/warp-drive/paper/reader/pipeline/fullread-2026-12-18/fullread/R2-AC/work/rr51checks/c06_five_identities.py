# RR51 check 6: lem:loc-scalar-reduction (c): eq:loc-ev-red, eq:loc-moncrief, c_1..c_4, e_1, e_0, P_2, P_1, P_0,
# P~_0, z'/z, P_2 z^2, P_2 z z', and the Qp identity, i.e. eq:loc-ev; lem:loc-positivity. sympy, exact.
import sympy as sp
R, mu, m = sp.symbols('R mu m', positive=True)
vs = mu/R**2; f = 1 - vs; k2 = m + 3; H = m + 6*vs
A = sp.Function('A')(R); F = sp.Function('F')(R); l = sp.Function('ell')(R)
d = lambda e, n=1: sp.diff(e, R, n)
C = R**-2*((k2 + 6 + 6*vs)*f*A + 3*R*f**2*d(A) + 4*(k2 - 3)*F - 6*R*(1 + 3*f)*d(F) - 6*R**2*f*d(F, 2))
EV = R*f**2*(k2/2 + 6 + 12*vs)*A**2 + 6*R**2*f**3*A*d(A) - 3*R**3*f**2*d(A)*d(F) - 6*R**3*f**2*A*d(F, 2) \
    - 12*R**2*f*(1 + f)*A*d(F) + 3*k2*R*f*A*F + (10*k2 - 24)*R*F**2 - 12*R**3*f*F*d(F, 2) - 12*R**2*(1 + 3*f)*F*d(F)
Ered = (k2/2)*R*f**2*A**2 + 3*k2*R*f*A*F - R**2*f*(k2 + 12*f)*A*d(F) + (14*k2 - 24)*R*F**2 + 24*R**3*f*d(F)**2
B1 = 3*R**2*f**3*A**2 - 6*R**3*f**2*A*d(F) + (12*mu - 2*k2*R**2)*F**2 - 12*R**3*f*F*d(F) + 3*R**4*f*d(F)**2
z = lambda e: sp.cancel(sp.together(e))
print('1 eq:loc-ev-red      :', z(EV - (Ered + R**4*d(F)*C + d(B1))))
ellAF = A - (2*R/f)*d(F) + (2*H/(3*f**2))*F
kM = (k2 + 6 + 6*vs)/(3*R*f)
print('2 eq:loc-moncrief    :', z(d(ellAF) + kM*ellAF - (2*k2*H/(9*R*f**3))*F - (R/(3*f**2))*C))
# third: substitute A = l + (2R/f)F' - (2H/(3f^2))F into Ered
Asub = l + (2*R/f)*d(F) - (2*H/(3*f**2))*F
c1 = -(k2*R/3)*(2*m - 9 + 21*vs)
c2 = R**2*f*(m - 9 + 12*vs)
c3 = (2*R/(9*f**2))*(m**3 - 6*m**2 + 36*m + 81 + 21*m**2*vs - 117*m*vs - 324*vs + 153*m*vs**2 + 351*vs**2)
c4 = -(2*R**2/(3*f))*(m**2 - 18*m - 27 + 27*m*vs - 27*vs + 72*vs**2)
Ered_l = Ered.subs(A, Asub).doit()
print('3 E_red(ell, F)      :', z(Ered_l - ((k2/2)*R*f**2*l**2 + c1*l*F + c2*l*d(F) + c3*F**2 + c4*F*d(F))))
e1 = c1 - d(c2); e0 = c3 - d(c4)/2
print('4 e_1                :', z(e1 + (R/3)*(2*m**2 + 3*m - 81 + 21*m*vs + 63*vs + 72*vs**2)))
print('4 e_0                :', z(e0 - (2*k2*R/(9*f**2))*(m**2 - 6*m + 15*m*vs - 54*vs + 72*vs**2)))
print('4 E_red rearranged   :', z((k2/2)*R*f**2*l**2 + c1*l*F + c2*l*d(F) + c3*F**2 + c4*F*d(F)
                                  - ((k2/2)*R*f**2*l**2 + F*(e1*l - c2*d(l)) + e0*F**2 + d(c2*l*F + c4*F**2/2))))
pp = 9*R*f**3/(2*k2*H)
P2 = -pp*c2 + pp**2*e0
P1 = pp*e1 - pp*kM*c2 + 2*pp**2*kM*e0
P0 = (k2/2)*R*f**2 + pp*kM*e1 + pp**2*kM**2*e0
print('5 P_2                :', z(P2 - 27*m*R**3*f**5/(2*k2*H**2)))
print('5 P_1                :', z(P1 + 3*R**2*f**3*(m**3 - 3*m**2 - 54*m + 15*m**2*vs + 45*m*vs + 54*m*vs**2 + 54*vs**2)/(2*k2*H**2)))
print('5 P_0                :', z(P0 + 3*R*f**2*(m**3 - 12*m**2 - 81*m + 2*m**3*vs + 24*m**2*vs + 18*m*vs + 24*m**2*vs**2
                                                   + 126*m*vs**2 + 54*vs**2 + 72*m*vs**3 + 108*vs**3)/(2*k2*H**2)))
Fl = pp*(d(l) + kM*l)
lhs5 = (k2/2)*R*f**2*l**2 + F*(e1*l - c2*d(l)) + e0*F**2
print('5 E_red on F=p(l\'+kl):', z(lhs5.subs(F, Fl).doit() - (P2*d(l)**2 + P1*l*d(l) + P0*l**2)))
Pt0 = P0 - d(P1)/2
print('5 P~_0               :', z(Pt0 - 27*m*R*f**3*(m**2 + 3*m - m**2*vs - 9*m*vs - 54*vs - 10*m*vs**2 - 18*vs**2 - 24*vs**3)/(2*k2*H**3)))
zz = H/(R**sp.Rational(3, 2)*f**2)
print("6 z'/z               :", z(d(zz)/zz + (3*m + 5*m*vs + 42*vs + 6*vs**2)/(2*R*f*H)))
print('6 P_2 z^2            :', z(P2*zz**2 - 27*m*f/(2*k2)))
print("6 P_2 z z'           :", z(P2*zz*d(zz) + 27*m*(3*m + 5*m*vs + 42*vs + 6*vs**2)/(4*k2*R*H)))
Qp = 1296*vs**3 + (624*m - 144)*vs**2 + 36*m*(m - 12)*vs + 16*m**3 + 60*m**2
print('6 Qp identity        :', z(P2*d(zz)**2 + Pt0*zz**2 - d(P2*zz*d(zz)) - 27*m*Qp/(32*k2*R**2*H**2)))
Ph = sp.Function('Phi')(R)
lz = zz*Ph
print('6 ell = z Phi        :', z(P2*d(lz)**2 + Pt0*lz**2 - (P2*zz**2*d(Ph)**2 + (P2*d(zz)**2 + Pt0*zz**2 - d(P2*zz*d(zz)))*Ph**2
                                                           + d(P2*zz*d(zz)*Ph**2))))
# E_V on the constraint against eq:loc-ev: overall factor 27m/(2k^2) (f Phi'^2 + Qp Phi^2/(16 R^2 H^2))
print('6 factor             :', z(27*m/(2*k2)*Qp/(16*R**2*H**2) - 27*m*Qp/(32*k2*R**2*H**2)))
# Phi_M := R^{3/2} f^2 ell / H  <=> ell = z Phi_M
# KI potential: f Qp/(16 R^2 H^2) = V_S of lem:rw-potentials (W_S = V_S/f):
r2WS = k2 + sp.Rational(3, 4) - sp.Rational(39, 4)*vs - (72*vs - 120*vs**2)/H + 288*vs**2*f/H**2
print('KI potential         :', z(Qp/(16*H**2) - r2WS))
# lem:loc-positivity
s_, t = sp.symbols('s t', nonnegative=True)
Q5 = sp.expand(Qp.subs(mu, s_*R**2).subs(m, 5))
print('Qp(m=5)              :', Q5, ' disc of quadratic part:', 1260**2 - 4*2976*3500)
Qt = sp.Poly(sp.expand(Qp.subs(mu, s_*R**2).subs(m, 12 + t)), s_, t)
print('Qp(m=12+t) coeffs >= 0:', all(c >= 0 for c in Qt.coeffs()), Qt.coeffs()[:6], '...')
# class modes m = 4j(j+1) - 3: j=1 -> 5, j=2 -> 21 (>= 12)
print('class m:', [4*j*(j + 1) - 3 for j in range(1, 5)])
