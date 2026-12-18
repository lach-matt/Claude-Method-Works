# Independent check of eq:tl5-hftheta-identity and the PSD claims (P-GRD23, lem:tl5-hftheta-quasi)
import sympy as sp
lp, lm = sp.symbols('lp lm', positive=True)
y0, y1, y2, y3, y4 = sp.symbols('y0:5', real=True)
y = sp.Matrix([y0, y1, y2, y3, y4])
t = sp.Matrix([lp + lm, lm - lp, 0, 0, 0])
s = (lp + lm) / 2
yt = y0 * t - s * y                    # y~ := y0 t - ((l+ + l-)/2) y
B = (yt * y.T + y * yt.T) / 2           # B(y)_MN
B2 = sum(B[i, j]**2 for i in range(5) for j in range(5))
# check |B(y)|^2 = (|y~|^2|y|^2 + (y~.y)^2)/2
form = ((yt.dot(yt)) * (y.dot(y)) + (yt.dot(y))**2) / 2
print('|B|^2 formula:', sp.expand(B2 - form) == 0)
P = lp*(y0+y1)**2 + lm*(y0-y1)**2 + (lp+lm)*(y2**2+y3**2+y4**2)
lhs = (lp**2+lm**2)**2 * P**2 - 8*lp**2*lm**2*((yt.dot(yt))*(y.dot(y)) + (yt.dot(y))**2)
# right side in y_+ y_- coordinates
ypp = (y0+y1)/sp.sqrt(2); ymm = (y0-y1)/sp.sqrt(2)
yq2 = y2**2+y3**2+y4**2
m0 = lambda x, z: x**3 - x*z**2 + 2*z**3
m1 = lambda x, z: x**5 + x**4*z - 2*x**3*z**2 + 2*x**2*z**3 + x*z**4 + z**5
Q0 = lp*m0(lp,lm)*ypp**2 + 2*lp*lm*(lp**2+lm**2)*ypp*ymm + lm*m0(lm,lp)*ymm**2
Q1 = lp*m1(lp,lm)*ypp**2 + 8*lp**3*lm**3*ypp*ymm + lm*m1(lm,lp)*ymm**2
rhs = (lp-lm)**2*(lp+lm)**4*yq2**2 + 4*yq2*Q1 + 4*(lp*ypp - lm*ymm)**2*Q0
print('identity:', sp.expand(lhs - rhs) == 0)
# the y_pm expressions
ytp = (yt[0]+yt[1])/sp.sqrt(2); ytm = (yt[0]-yt[1])/sp.sqrt(2)
print('yt+:', sp.simplify(sp.expand(ytp - (((lm-lp)/2)*ypp + lm*ymm))) == 0)
print('yt-:', sp.simplify(sp.expand(ytm - (lp*ypp - ((lm-lp)/2)*ymm))) == 0)
print('P form:', sp.expand(P - (2*lp*ypp**2 + 2*lm*ymm**2 + (lp+lm)*yq2)) == 0)
# factorisations of m0, m1
x, z = sp.symbols('x z', positive=True)
print('m0 fac:', sp.expand(m0(x,z) - ((x+2*z)*(x-z)**2 + 2*x*z**2)) == 0)
print('m1 fac:', sp.expand(m1(x,z) - (x**2*z*(x-z)**2 + x**5 + x**2*z**3 + x*z**4 + z**5)) == 0)
# discriminants
d0 = 4*lp*lm*m0(lp,lm)*m0(lm,lp) - 4*lp**2*lm**2*(lp**2+lm**2)**2
print('disc0:', sp.expand(d0 - 8*lp*lm*(lp-lm)**2*(lp+lm)**2*(lp**2-lp*lm+lm**2)) == 0, sp.factor(d0))
d1 = 4*lp*lm*m1(lp,lm)*m1(lm,lp) - 64*lp**6*lm**6
print('disc1:', sp.expand(d1 - 4*lp*lm*(lp-lm)**2*(lp+lm)**4*(lp**2+lm**2)**2) == 0, sp.factor(d1))
# equality case: y'=0, lp y+ = lm y- != 0
th = (lp**2+lm**2)/(2*lp*lm)
sub = {y2:0, y3:0, y4:0}
# choose y+ = lm, y- = lp  -> y0 = (y+ + y-)/sqrt2, y1 = (y+ - y-)/sqrt2
sub.update({y0:(lm+lp)/sp.sqrt(2), y1:(lm-lp)/sp.sqrt(2)})
print('equality |B|^2 - (th/2)^2 P^2 =', sp.simplify(B2.subs(sub) - (th/2)**2*P.subs(sub)**2))
print('P>0 there:', sp.simplify(P.subs(sub)))
# factors with (l+,l-)=(c,k') and (k c, 1)
c, kp, k = sp.symbols('c kp k', positive=True)
print('theta1:', sp.simplify(th.subs({lp:c, lm:kp})), ' theta2:', sp.simplify(th.subs({lp:k*c, lm:1})))
