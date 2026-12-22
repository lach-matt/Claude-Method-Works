# Check lem:ii-e-2-4 (current of the multiplier) and lem:ii-e-1-1 Minkowski check, n = 4.
import sympy as sp
t, zt, zr, H, beta, xi, eh = sp.symbols('t zt zr H beta xi etahat', real=True)
r, xI = sp.symbols('r x_I', positive=True)
c = 2*beta + 1
# Minkowski 4+1 in (t_*, r, omega): G = -2 zt zr + zr^2 + r^-2 |eta|^2, |eta|^2 = H (indep of r)
G = -2*zt*zr + zr**2 + H/r**2
# X = r^c (d_t + 2 r d_r)
Xt, Xr = r**c, 2*r**(c+1)
fX = Xt*zt + Xr*zr
HG = sp.diff(G, zr)*sp.diff(fX, r) - sp.diff(G, r)*sp.diff(fX, zr)   # nothing depends on t
divX = sp.diff(r**3*Xr, r)/r**3
K = sp.Rational(1, 2)*(HG - divX*G)
# substitute zr = -xi/(2r), H = r * etahat^2, r = x_I^-2
Ks = sp.simplify(K.subs({zr: -xi/(2*r), H: r*eh**2}).subs(r, xI**-2))
claim = xI**(-4*beta)*(-(2*beta+1)*zt**2 - 3*zt*xi - (2*beta+3)*eh**2
                       + xI**2*((2*beta-1)/sp.Integer(4)*xi**2 - (2*beta+1)/sp.Integer(2)*zt*xi))
print('K diff:', sp.simplify(sp.expand(Ks - claim)))
# T(X, -grad t_*)(zeta): ginv(dt*,.) : g^{tt}=0, g^{tr}=-1, g^{rr}=1
# -grad t_* as vector: -(g^{t mu}) d_mu = (0, +1) i.e. +d_r ; zeta(-grad t*) = zr
Vt, Vr = 0, 1
# g(X, V) with g = -dt^2 - 2 dt dr + r^2 gslash
gXV = -Xt*Vt - (Xt*Vr + Xr*Vt)
T = fX*(Vt*zt + Vr*zr) - sp.Rational(1, 2)*gXV*G
Ts = sp.simplify(T.subs({zr: -xi/(2*r), H: r*eh**2}).subs(r, xI**-2))
claimT = sp.Rational(1, 2)*xI**(-4*beta)*(xi**2 + eh**2 + xI**2*xi**2/4)
print('T diff:', sp.simplify(sp.expand(Ts - claimT)))
# check -grad t_* : grad t_* = g^{mu nu} (dt_*)_nu = (g^{tt}, g^{rt}) = (0,-1); so -grad = (0, 1). ok
