# Check lem:edge-constraint (v): linearised D = 0 at leading order, the solution k_tr, k_tt,
# the (v,r) components of y, and the horizon combination y_vv + F y_vr + F^2 y_rr/4 = a s/4.
# Also lem:edge-characteristic (c),(d) and the lapse/shift of the seed.
import sympy as sp
m, a, s, k, F, r, r0, mu0, c = sp.symbols('m a s k F r r0 mu0 c')
# inverse seed metric in (tau, r): g^tt=-(1+m), g^tr=m, g^rr=1-m
gi = sp.Matrix([[-(1+m), m],[m, 1-m]])
# check it is the inverse of -(1-m) dtau^2 + 2 m dtau dr + (1+m) dr^2 (the (v,r) seed with v=tau+r)
g = sp.Matrix([[-(1-m), m],[m, 1+m]])
print('inverse ok:', sp.simplify(gi*g - sp.eye(2)) == sp.zeros(2))
b = m/(1+m)  # shift
print('shift:', sp.simplify(g[0,1]/g[1,1] - b) == 0, ' lapse^2:', sp.simplify(-g[0,0] + g[1,1]*b**2))
# data induced by a: h_rr = a, h_tr = a b, h_tt = a b^2
h = sp.Matrix([[a*b**2, a*b],[a*b, a]])
ktt, ktr = sp.symbols('ktt ktr')
kh = sp.Matrix([[ktt, ktr],[ktr, k]])
idx = {0:'tau',1:'r'}
eqs = []
trk = sum(gi[i,j]*kh[i,j] for i in range(2) for j in range(2))
trh = sum(gi[i,j]*h[i,j] for i in range(2) for j in range(2))
for bb in range(2):
    e = sum(gi[aa,0]*kh[aa,bb] for aa in range(2)) + sum(gi[aa,1]*s*h[aa,bb] for aa in range(2))
    e -= sp.Rational(1,2)*(1 if bb==0 else 0)*trk + sp.Rational(1,2)*(1 if bb==1 else 0)*s*trh*0
    e -= sp.Rational(1,2)*(1 if bb==1 else 0)*s*trh
    eqs.append(sp.expand(e))
sol = sp.solve(eqs, [ktt, ktr], dict=True)[0]
print('k_tr - text:', sp.simplify(sol[ktr] - (a*s + 2*k*m*(1+m))/(2*(1+m)**2)))
print('k_tt - text:', sp.simplify(sol[ktt] - (2*a*m*s/(1+m)**3 - k*(1-m)/(1+m))))
kk = kh.subs(sol)
Fo = 1 - m
Y = (1 - Fo/2)*kk + (Fo/2)*s*h      # components in (tau, r)
yvv = Y[0,0]; yvr = Y[0,1] - Y[0,0]; yrr = Y[0,0] - 2*Y[0,1] + Y[1,1]
print('y_vv - text:', sp.simplify(yvv - (a*s*m*(2-m) - k*(1-m**2))/(2*(1+m))))
print('y_vr - text:', sp.simplify(yvr - (a*s*(1-2*m) + 2*k*(1+m))/(4*(1+m))))
print('y_rr:', sp.simplify(yrr))
print('horizon combination - a s/4:', sp.simplify(yvv + Fo*yvr + Fo**2*yrr/4 - a*s/4))
# lem:edge-characteristic (c): integrate the transport
Xvv, Xvr, Xrr = sp.symbols('Xvv Xvr Xrr')
cc = r0**sp.Rational(3,2)*Xrr
Wvr = r0**sp.Rational(3,2)*Xvr + mu0*cc/2*(r**-2 - r0**-2)    # r^(3/2) Z_vr
print('Zvr transport:', sp.simplify(sp.diff(Wvr, r) - (-mu0*cc/r**3)))
Wvv_h = r0**sp.Rational(3,2)*Xvv + sp.integrate(-2*mu0*r**-3*Wvr, (r, r0, sp.sqrt(mu0)))
Fr0 = 1 - mu0/r0**2
target = r0**sp.Rational(3,2)*(Xvv + Fr0*Xvr + Fr0**2*Xrr/4)
print('edge-transport:', sp.simplify(sp.expand(Wvv_h - target)))
# (d): null covectors c dtau + dr
cs = sp.solve(-(1+m)*c**2 + 2*m*c + (1-m), c)
print('null c:', cs, ' -F/(2-F):', sp.simplify(-(Fo)/(2-Fo)))
# Gamma_R
p = 3*r0**3/(r0**2+mu0)**2
KR = mu0**sp.Rational(-3,4)*r0**sp.Rational(3,2)/4
print('Gamma_R - text:', sp.simplify(KR*r0**sp.Rational(-7,2)/p - (r0**2+mu0)**2/(12*mu0**sp.Rational(3,4)*r0**5)))
# u-coordinates: g0 = -F du^2 - 2 du dr
u = sp.symbols('u')
print('(u,r) metric: dv = du + 2dr/F -> ', sp.expand(-F*(1 + 0)) )
