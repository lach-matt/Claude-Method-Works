"""RR12 check 02: Hamilton fields eq:ii-f-3-9 to eq:ii-f-3-12, eq:ii-f-1-15/16 (normalisation),
radial sets eq:ii-f-1-14 and their position for real z (rem:ii-f-families), beta_rho and H(phi) in (R1)-(R4),
the flow on the zero section. One flat angular coordinate w stands in for S^3 (H^{S^3}_g -> d_eta g d_w).
sympy, exact."""
import sympy as sp
ok = True
def check(name, expr):
    global ok
    e = sp.simplify(expr)
    good = (e == 0)
    ok &= bool(good)
    print(("PASS " if good else "FAIL ") + name + ("" if good else f"  residual={e}"))

h, x, R = sp.symbols('h x R', positive=True)
xi, eta, zx, zw, t = sp.symbols('xi eta zeta_x zeta_w t', real=True)

def field_FI(q):
    """classical Hamilton field of q(x, xi, eta), xi = h x zeta_x, eta = h x zeta_w, in coords (x, w, xi, eta)"""
    qc = q.subs({xi: h*x*zx, eta: h*x*zw})
    xd = sp.diff(qc, zx); wd = sp.diff(qc, zw); zxd = -sp.diff(qc, x); zwd = 0
    xid = h*xd*zx + h*x*zxd; etad = h*xd*zw + h*x*zwd
    back = {zx: xi/(h*x), zw: eta/(h*x)}
    return [sp.simplify(e.subs(back)) for e in (xd, wd, xid, etad)]

def pred_39(g):
    """eq:ii-f-3-9: h^-1 H_g = d_xi g (x d_x + eta d_eta) - (x d_x g + eta d_eta g) d_xi + x H^S_g"""
    gx = sp.diff(g, xi)
    return [gx*x, x*sp.diff(g, eta), -(x*sp.diff(g, x) + eta*sp.diff(g, eta)), gx*eta]

g = sp.Function('g')(x, xi, eta)
H = field_FI(g)
P = pred_39(g)
for i, nm in enumerate("x w xi eta".split()):
    check(f"eq3-9 component {nm}: H_g = h * (rhs)", H[i] - h*P[i])
# H_p for p = x^2 g, rescaled by varpi = h x^2: = h^-1 H_g - 2 g d_xi
Hp = field_FI(x**2*g)
for i, nm in enumerate("x w xi eta".split()):
    extra = -2*g if nm == 'xi' else 0
    check(f"(h x^2)^-1 H_(x^2 g) = h^-1 H_g - 2g d_xi, comp {nm}", Hp[i]/(h*x**2) - (P[i] + extra))
# eq3-10 at Re z = 1
g1 = xi**2/2 - xi + eta**2 + x**2*xi**2/4
F1 = [e/(h*x**2) for e in field_FI(x**2*g1)]
check("eq3-10 x-comp: (xi-1) x", (F1[0]).subs(x, 0) if False else sp.limit(F1[0]/x, x, 0) - (xi - 1))
check("eq3-10 x^-1 H x = xi - 1 + x^2 xi/2", F1[0]/x - (xi - 1 + x**2*xi/2))
check("eq3-10 xi-comp at x=0", F1[2].subs(x, 0) - (2*xi - xi**2 - 4*eta**2))
check("eq3-10 eta-comp at x=0", F1[3].subs(x, 0) - (xi - 1)*eta)
# eq1-15: its right side (xi-1)(x d_x + eta d_eta) - 2|eta|^2 d_xi + x H_|eta|^2 versus H_(x^-2 G) for G = x^2 g1
G1 = x**2*g1
Hg = field_FI(sp.simplify(G1/x**2))
rhs115 = [(xi - 1)*x, x*2*eta, -2*eta**2, (xi - 1)*eta]
print("  eq1-15: classical H_(x^-2 G) / (printed right side), xi- and eta-components at x = 0:",
      sp.simplify(Hg[2].subs(x, 0)/rhs115[2]), sp.simplify(Hg[3].subs(x, 0)/rhs115[3]))
check("eq1-15 right side equals h^-1 H_(x^-2 G) at x = 0 (xi comp)", (Hg[2]/h).subs(x, 0) - rhs115[2])
check("eq1-15 right side equals h^-1 H_(x^-2 G), x comp to first order", sp.series(Hg[0]/h - rhs115[0], x, 0, 2).removeO())

# F_K: xi = zeta_R h R/(h+R), eta = zeta_w h/(h+R)
zR = sp.symbols('zeta_R', real=True)
def field_FK(q):
    qc = q.subs({xi: zR*h*R/(h+R), eta: zw*h/(h+R)})
    Rd = sp.diff(qc, zR); wd = sp.diff(qc, zw); zRd = -sp.diff(qc, R)
    xid = sp.diff(zR*h*R/(h+R), R)*Rd + h*R/(h+R)*zRd
    etad = sp.diff(zw*h/(h+R), R)*Rd
    back = {zR: xi*(h+R)/(h*R), zw: eta*(h+R)/h}
    return [sp.simplify(e.subs(back)) for e in (Rd, wd, xid, etad)]
p = sp.Function('p')(R, xi, eta)
rp = h/(h+R)
Hk = field_FK(p)
Vp = R*sp.diff(p, R) + rp*xi*sp.diff(p, xi) - (1 - rp)*eta*sp.diff(p, eta)   # V at fixed h
px = sp.diff(p, xi)
pred311 = [px*R, sp.diff(p, eta), px*rp*xi - Vp, -px*(1 - rp)*eta]
for i, nm in enumerate("R w xi eta".split()):
    check(f"eq3-11 comp {nm}: rho'^-1 H_p = d_xi p V - (Vp) d_xi + H^S_p", Hk[i]/rp - pred311[i])
# eq3-12 at hhat = 0 (h -> 0, R fixed), p = 2 xi + (1+2R) xi^2 + eta^2
p1 = 2*xi + (1 + 2*R)*xi**2 + eta**2
Hk1 = field_FK(p1)
lim = [sp.limit(e/rp, h, 0) for e in Hk1]
pred312 = [(2*(1 + 2*R)*xi + 2)*R, 2*eta, 2*(eta**2 - R*xi**2), -(2*(1 + 2*R)*xi + 2)*eta]
for i, nm in enumerate("R w xi eta".split()):
    check(f"eq3-12 comp {nm}", lim[i] - pred312[i])
# eq1-16 = hhat * eq3-12 equals the classical field H_p at sf (rho'/hhat -> 1)
hh = sp.symbols('hhat', positive=True)
for i, nm in enumerate("R w xi eta".split()):
    check(f"eq1-16 = classical H_(G) at sf, comp {nm}", sp.limit((Hk1[i]/(h/R)).subs(h, hh*R), hh, 0) - pred312[i])

# radial sets for real z (R = 0, eta = 0): field vanishes there for all xi; char set 2 z xi + xi^2 = 0
z = sp.symbols('z', real=True)
pz = 2*(z + R*xi)*xi + xi**2 + eta**2
sol = sp.solve(pz.subs({R: 0, eta: 0}), xi)
print("  cf radial points over R = 0 for real z: xi_ch in", sol, "(text: '= -+2z'; for z near -1 the in-set is at -2z = +2|z|)")
check("R_(cf,-1,in) at xi_ch = +2 (eq1-14) = -2z at z = -1", (-2*z).subs(z, -1) - 2)
# I+ end: x^-2 G = 1/2 (xi - 2z) xi + eta^2: in-set at xi = 2z
print("  I+ radial points for real z:", sp.solve((xi**2/2 - z*xi), xi))

# beta_rho and H(phi)
# (R1) P, z=1: beta = x^-1 H x at xi = 2
check("(R1) beta_rho = 1", (F1[0]/x).subs({x: 0, xi: 2}) - 1)
phi1 = (xi - 2)**2 + eta**2
Hphi1 = F1[2].subs(x, 0)*sp.diff(phi1, xi) + F1[3].subs(x, 0)*sp.diff(phi1, eta)
check("(R1) H phi", Hphi1 - (-2*xi*(xi - 2)**2 - 8*(xi - 2)*eta**2 + 2*(xi - 1)*eta**2))
# (R2) P~, p = x^2 g, g = -xi + t(1/2 xi^2 + eta^2 + 1/4 x^2 xi^2), t = Re z^-1
g2 = -xi + t*(xi**2/2 + eta**2 + x**2*xi**2/4)
F2 = [e/(h*x**2) for e in field_FI(x**2*g2)]
check("(R2) beta_rho = -1", (F2[0]/x).subs({x: 0, xi: 0, eta: 0}) + 1)
phi2 = xi**2 + eta**2
Hphi2 = F2[2].subs(x, 0)*2*xi + F2[3].subs(x, 0)*2*eta
check("(R2) H phi = -4 xi t|eta|^2 - 4 xi g + 2 d_xi g |eta|^2",
      Hphi2 - (-4*xi*t*eta**2 - 4*xi*g2.subs(x, 0) + 2*sp.diff(g2, xi).subs(x, 0)*eta**2))
# (R3) P, z=1 at R=0: beta = 2(1+2R) xi + 2 at xi=-2
check("(R3) beta_rho = -2", (lim[0]/R).subs({R: 0, xi: -2}) + 2)
phi3 = (xi + 2)**2 + eta**2
Hphi3 = (lim[2]*sp.diff(phi3, xi) + lim[3]*sp.diff(phi3, eta)).subs(R, 0)
check("(R3) H phi = 4|eta|^2 at R = 0", Hphi3 - 4*eta**2)
check("(R3) (xi+1)^2 = 1 - |eta|^2 + g at R=0", sp.expand((xi + 1)**2 - (1 - eta**2 + p1.subs(R, 0))))
# (R4) P~: p = 2 xi + t((1+2R) xi^2 + eta^2)
p4 = 2*xi + t*((1 + 2*R)*xi**2 + eta**2)
Hk4 = field_FK(p4)
lim4 = [sp.limit(e/rp, h, 0) for e in Hk4]
check("(R4) beta_rho = 2", (lim4[0]/R).subs({R: 0, xi: 0}) - 2)
Hphi4 = (lim4[2]*2*xi + lim4[3]*2*eta).subs(R, 0)
check("(R4) H phi = -4|eta|^2 at R = 0", Hphi4 + 4*eta**2)
# zero section flows (Lemma 3.4 (b)): 2R d_R near F_K, -x d_x near F_I, for every t
check("o_sf flow near F_K: R-comp 2R, xi-comp 0", sp.Abs(lim4[0].subs({xi: 0, eta: 0}) - 2*R) + sp.Abs(lim4[2].subs({xi: 0, eta: 0})))
check("o_sf flow near F_I: x-comp -x, xi-comp 0", sp.Abs(F2[0].subs({xi: 0, eta: 0}) + x) + sp.Abs(F2[2].subs({xi: 0, eta: 0})))
# dilation conjugacy (rem:ii-f-families / the order near o_sf): field of p_t = 2xi + tQ equals the pullback of p_1's
# field by the fibre dilation (xi,eta) -> (t xi, t eta); so H_{p_t} b = H_{p_1}(b o M_t^{-1}) o M_t, not H_{p_1} b
Q = (1 + 2*R)*xi**2 + eta**2
pt = 2*xi + t*Q
check("p_t(xi,eta) = t^-1 p_1(t xi, t eta)", sp.expand(pt - p1.subs({xi: t*xi, eta: t*eta}, simultaneous=True)/t))
print("ALL PASS" if ok else "SOME FAIL")
