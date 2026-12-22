# Checks of Sections "coordinates", "photon sphere", "trapped set" at b0 (Tangherlini), symbolic.
import sympy as sp
r, xi, C, m, sig, Fp, z0 = sp.symbols('r xi C m sigma Fp z0', real=True)
f = 1 - m/r**2
# inverse metric in (v,r): G^vv=0, G^vr=1, G^rr=f
# covector -sig dtau + zeta, dtau = dv - F' dr, zeta = xi dr + eta
cv = -sig; cr = xi + sig*Fp
G = 2*cv*cr + f*cr**2 + C/r**2
P = sp.Poly(sp.expand(G), sig)
print('G0', sp.simplify(P.coeff_monomial(1) - (f*xi**2 + C/r**2)))
print('tau1', sp.simplify(P.coeff_monomial(sig) - (-2*(1-Fp*f)*xi)))
print('g00', sp.simplify(P.coeff_monomial(sig**2) - (Fp**2*f - 2*Fp)))
# static: F' = 1/f
Gs = sp.simplify(G.subs(Fp, 1/f).subs(sig, z0))
print('Gs', sp.simplify(Gs.subs(z0,1) - (f*xi**2 + C/r**2 - 1/f)), sp.simplify(Gs.subs(z0,-1) - (f*xi**2 + C/r**2 - 1/f)))
# Prop np-10-17-ii
Gsig = f*xi**2 + C/r**2 - sig**2/f
Hxi = -sp.diff(Gsig, r)
print('hxi a', sp.simplify(Hxi.subs(xi,0).subs(sig**2, f*C/r**2) - 2*C*(r**2-2*m)/(f*r**5)))
d = sp.diff(Hxi, r).subs({xi:0}).subs(C, 4*m*sig**2).subs(m, r**2/2)
print('dr Hxi at Gamma', sp.simplify(d - 16*sig**2/r**2))
# np-10-19-ii (a): H xi at sigma=1, xi=0 on G1=0
G1 = f*xi**2 + C/r**2 - 1/f
print('np19ii a', sp.simplify((-sp.diff(G1, r)).subs(xi,0).subs(C, r**2/f) - 2*(r**2-2*m)/(f**2*r**3)))
# Proposition vi-a-3-1 (b): exact rates on Sigma^s
u = 1 - 2*m/r**2
Hr = sp.diff(G1, xi); Hx = -sp.diff(G1, r)
def H(phi):
    return sp.diff(phi, r)*Hr + sp.diff(phi, xi)*Hx
Csig = r**2*(1/f - f*xi**2)   # C on Sigma^s
phi1 = f*xi - u; phi2 = f*xi + u
nu1 = 2*(r**4 + xi*(r**2-m)*(r**2-2*m))/(r**3*(r**2-m))
nu2 = 2*(r**4 - xi*(r**2-m)*(r**2-2*m))/(r**3*(r**2-m))
print('H phi1 + nu1 phi1 on Sigma', sp.simplify((H(phi1)).subs(C, Csig) + nu1*phi1))
print('H phi2 - nu2 phi2 on Sigma', sp.simplify((H(phi2)).subs(C, Csig) - nu2*phi2))
print('nu on Gamma', sp.simplify(nu1.subs(xi,0).subs(r, sp.sqrt(2*m)) - 4/sp.sqrt(2*m)))
# bracket {phi1,phi2} = d_xi phi1 d_r phi2 - d_r phi1 d_xi phi2
br = sp.diff(phi1, xi)*sp.diff(phi2, r) - sp.diff(phi1, r)*sp.diff(phi2, xi)
print('bracket', sp.simplify(br.subs(r, sp.sqrt(2*m)) - sp.sqrt(2/m)))
# intermediate identities
X = sp.Symbol('X')
print('f\'-2f/r', sp.simplify(sp.diff(f,r) - 2*f/r + 2*u/r))
print('2/r - f\'/f', sp.simplify(2/r - sp.diff(f,r)/f - 2*u/(r*f)))
print('1-u^2', sp.simplify(1 - u**2 - 4*m*f/r**2))
print('bracket1', sp.simplify(8*m/r**3 + 2*u**2/(r*f) - 2*r**4/(r**3*(r**2-m))))
# Prop vi-a-2-1: Hq
q = C/xi**2
H0r = 2*f*xi; H0xi = -(sp.diff(f,r)*xi**2 - 2*C/r**3)
s = sp.Symbol('s')  # sgn xi
for sg in (1,-1):
    Hq = sg/(sg*xi) * (sp.diff(q, xi)*H0xi)   # sgn(xi) |xi|^-1 = 1/xi
    print('Hq', sp.simplify(Hq - 2*q*(sp.diff(f,r) - 2*q/r**3)))
print("f'(rh)", sp.simplify(sp.diff(f,r).subs(r, sp.sqrt(m)) - 2/sp.sqrt(m)))
