"""RR18 check 5: Section s14-every-h (eq:s14-hn-two, eq:s14-ph-two, eq:s14-f-two, eq:s14-d-two, eq:s14-y and the
bounds of Lemma s14-line-far); exact (sympy).  Plus an mpmath orientation check of the counts of
Prop s14-scalar-every-h on a grid of (l, h)."""
import sympy as sp
import mpmath as mp

iota, kap, h, e, w, sig, K = sp.symbols('iota kappa h e w sigma K')
V = sp.Rational(1, 2)


def Nmat(kp, ii):
    vv = V
    return sp.Matrix([
        [h*(kp - ii**2 + 2*ii) - 2*vv*(ii - 2), 2*(ii - 2), 2*kp],
        [2*e*(ii + 1), h*(kp + 3 - ii**2 + 2*ii) + 2*e*vv*(ii + 1) - 4*vv*(ii - 2), -2*kp*(h + vv)],
        [-2*e, -2*(e*vv + h), h*(kp - 1 - ii**2 + 2*ii) - 2*vv*(ii - 3)]])


N2 = Nmat(kap, 2 + w)
a = kap - 2*w - w**2
claim = sp.Matrix([[h*a - w, 2*w, 2*kap],
                   [2*e*(w + 3), h*(a + 3) + e*(w + 3) - 2*w, -(1 + 2*h)*kap],
                   [-2*e, -(e + 2*h), h*(a - 1) + 1 - w]])
print('eq:s14-hn-two:', sp.expand(N2 - claim) == sp.zeros(3, 3))
M0 = claim.subs(h, 0)
M1 = sp.expand((claim - M0)/h)
print('M1 rows:', sp.expand(M1 - sp.Matrix([[a, 0, 0], [0, a + 3, -2*kap], [0, -2, a - 1]])) == sp.zeros(3, 3))
P = sp.expand(claim.det())
Ph = sp.Poly(P, h)
Pk = [sp.expand(Ph.coeff_monomial(h**k)) for k in range(4)]
P0c = w*(e*(5*w**2 + 10*w - 15 - 3*kap) - 2*w**2 + 2*w)
P1c = e*(6*w**4 + 29*w**3 + 36*w**2 + 9*w - 9*kap*w**2 - 21*kap*w + 3*kap**2 - 9*kap) - 5*w**4 - 7*w**3 + (5*kap + 7)*w**2 - (kap + 3)*w
P2c = (e*(w**5 + 7*w**4 + 17*w**3 + 17*w**2 + 6*w - 2*kap*w**3 - 8*kap*w**2 - 9*kap*w + kap**2*w + kap**2 - 3*kap)
       - 4*w**5 - 15*w**4 + (8*kap - 9)*w**3 + (16*kap + 7)*w**2 - (4*kap**2 - kap + 3)*w - kap**2 + 3*kap)
P3c = -(w**2 + 2*w - kap)*(w**2 + 4*w + 3 - kap)*(w**2 - 1 - kap)
for k, cl in enumerate((P0c, P1c, P2c, P3c)):
    print('P^(%d):' % k, sp.expand(Pk[k] - cl) == 0)
print('a^2+2a-3-4k factorisation:', sp.expand(a**2 + 2*a - 3 - 4*kap - (w**2 + 4*w + 3 - kap)*(w**2 - 1 - kap)) == 0)
Q5 = e*((V**2 - 1)*kap + (1 + V**2)*(iota - 3)*(iota + 1)) - 2*V**2*(iota - 2)*(iota - 3)
print('P^(0) = 4wQ5(2+w):', sp.expand(Pk[0] - 4*w*Q5.subs(iota, 2 + w)) == 0)
fs = [sp.expand(sp.Poly(P, w).coeff_monomial(w**k)) for k in range(7)]
fc = [h*kap*(kap - 3)*(3*e - (1 - e)*h + (kap + 1)*h**2),
      -3*e*(kap + 5) - h*(kap + 3 + 21*e*kap - 9*e) - h**2*((4 - e)*kap**2 - (1 - 9*e)*kap + 3 - 6*e) - 6*h**3*(kap**2 - 1),
      2 + 10*e + h*(5*kap + 7 - 9*e*kap + 36*e) + h**2*(16*kap + 7 - 8*e*kap + 17*e) - h**3*(3*kap**2 - 12*kap - 11),
      -2 + 5*e - h*(7 - 29*e) + h**2*(8*kap - 9 - 2*e*kap + 17*e) + 12*h**3*kap,
      -h*(5 - 6*e) - h**2*(15 - 7*e) + h**3*(3*kap - 10),
      -h**2*(4 - e) - 6*h**3,
      -h**3]
for k in range(7):
    print('f_%d:' % k, sp.expand(fs[k] - fc[k]) == 0)
f0, f1, f2, f3, f4, f5, f6 = fc
s = sp.Symbol('s')
Phi = f0 - f2*s + f4*s**2 - f6*s**3
Psi = f1 - f3*s + f5*s**2
y = sp.Symbol('y', real=True)
print('P(2+iy) = Phi(y^2) + i y Psi(y^2):', sp.expand(P.subs(w, sp.I*y) - (Phi.subs(s, y**2) + sp.I*y*Psi.subs(s, y**2))) == 0)
comb = sp.expand(-Phi - h*(kap + s)*Psi)
dc = [hh for hh in sp.Poly(comb, s).all_coeffs()[::-1]]
dclaim = [h*kap*(24*e + h*(2*kap + 20*e*kap - 6*e) + h**2*((3 - e)*kap**2 + (1 + 9*e)*kap + 6 - 6*e) + 6*h**3*(kap**2 - 1)),
          2 + 10*e + h*((3 - e)*kap + 7 + 51*e) + h**2*((10 + 42*e)*kap + 10 + 8*e)
          + h**3*((9 - 3*e)*kap**2 + (2 + 26*e)*kap + 14 - 6*e) + 6*h**4*(3*kap**2 - 1),
          h*(3 - e) + h**2*(8 + 22*e) + h**3*((9 - 3*e)*kap + 1 + 17*e) + 18*h**4*kap,
          h**3*(3 - e) + 6*h**4]
for k in range(4):
    print('d_%d:' % k, sp.expand(dc[k] - dclaim[k]) == 0)
print('d_j relations:', sp.expand(dc[0] - (-f0 - h*kap*f1)) == 0, sp.expand(dc[1] - (f2 + h*kap*f3 - h*f1)) == 0,
      sp.expand(dc[2] - (-f4 - h*kap*f5 + h*f3)) == 0, sp.expand(dc[3] - (f6 - h*f5)) == 0)

# Y of the line Re iota = -1/(2h)
Nh = h*Nmat(kap, iota)
Nh = Nh.subs({iota: sig/h, kap: K/h**2})
Nh[:, 2] = Nh[:, 2]*h
Nh[2, :] = Nh[2, :]/h
Nh = sp.simplify(Nh)
mm = K - sig - sig**2
Y = sp.Matrix([[mm + 2*h*(sig + 1), 2*sig - 4*h, 2*K],
               [2*e*(sig + h), mm - sig + 2*h*sig + 4*h + 3*h**2 + e*(sig + h), -(1 + 2*h)*K],
               [-2*e, -(e + 2*h), mm + 2*h*sig + 3*h - h**2]])
print('eq:s14-y:', sp.simplify(Nh - Y) == sp.zeros(3, 3))
F = sp.expand(h**3*sp.Matrix(Nmat(kap, iota)).det().subs(iota, sig/h))
print('F = det Y:', sp.simplify(F.subs(kap, K/h**2) - sp.expand(Y.det())) == 0, ' leading coeff in sigma:',
      sp.Poly(sp.expand(Y.det()), sig).LC())
Y0 = sp.Matrix([[mm, 2*sig, 2*K], [0, mm - sig, -K], [0, 0, mm]])
Z = sp.simplify(Y - Y0)
print('Z rows:', sp.simplify(Z - sp.Matrix([[2*h*(sig + 1), -4*h, 0],
                                            [2*e*(sig + h), 2*h*sig + 4*h + 3*h**2 + e*(sig + h), -2*h*K],
                                            [-2*e, -(e + 2*h), 2*h*sig + 3*h - h**2]])) == sp.zeros(3, 3))
yv = sp.Symbol('yv', real=True)
print('on sigma=-1/2+iy, mm =', sp.expand(mm.subs(sig, -sp.Rational(1, 2) + sp.I*yv)))
E = sp.Rational(1, 102400)
H = sp.Rational(1, 10**6)
x1, x2, x3 = 4*H, (6*E + 23*H)/4, 12*E + 25*H
print('4h, (6e+23h)/4, 12e+25h:', float(x1), float(x2), float(x3), ' all < 1.5e-4:', max(x1, x2, x3) < sp.Rational(15, 100000))
bound = 28*((1 + x1)*(1 + x2)*(1 + x3) - 1)
print('28((1+..)(1+..)(1+..)-1) =', float(bound), ' 28((1+1.5e-4)^3-1) =', float(28*((1 + sp.Rational(15, 100000))**3 - 1)))
print('12e + 12h <= 1 (for beta2 step):', 12*E + 12*H <= 1)

# orientation: counts of roots with Re < -1/(2h), Re > 2, and in between, mpmath
mp.mp.dps = 50
Pfull = sp.expand(Nmat(kap, iota).det().subs(e, E))
for hv in (sp.Rational(1, 10**6), sp.Rational(1, 10**7), sp.Rational(1, 10**9)):
    for l in (1, 2, 5, 30, 300):
        poly = sp.Poly(Pfull.subs({h: hv, kap: l*(l + 2)}), iota)
        cs = [mp.mpf(c.p)/mp.mpf(c.q) for c in poly.all_coeffs()]
        rts = mp.polyroots(cs, maxsteps=500, extraprec=500)
        left = sum(1 for z in rts if mp.re(z) < -1/(2*mp.mpf(hv.p)/hv.q))
        right = sum(1 for z in rts if mp.re(z) > 2 + mp.mpf('1e-30'))
        at2 = sum(1 for z in rts if abs(z - 2) < mp.mpf('1e-30'))
        print('h=%s l=%d: left %d, right(>2) %d, at 2: %d, min right Re %s' % (
            hv, l, left, right, at2, mp.nstr(min([mp.re(z) for z in rts if mp.re(z) > 0]), 15)))
