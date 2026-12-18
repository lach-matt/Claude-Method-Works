# Lemma s12-spheroidal, Lemma vi-b-1-1, Lemma vi-b1-0-1 (a),(c),(d), eq vi-b1-1-1/2, Lemma vi-b1-2-1 at b0.
# Numerical checks at random points with mpmath (50 digits) against the Kerr-Schild metric built from Def iii-b-3-2,
# and symbolic checks of the radial polynomial with sympy.
import mpmath as mp, random, sympy as sp
mp.mp.dps = 50
random.seed(7)
def mat(rows): return mp.matrix(rows)
def check_point():
    m = mp.mpf(random.uniform(0.7, 1.3)); a = mp.mpf(random.uniform(-0.05, 0.05)); b = mp.mpf(random.uniform(-0.05, 0.05))
    A = mat([[0, a, 0, 0], [-a, 0, 0, 0], [0, 0, 0, b], [0, 0, -b, 0]])
    s = a**2 + b**2; p2 = a**2*b**2
    r = mp.mpf(random.uniform(0.6, 3)); th = mp.mpf(random.uniform(0.2, 1.3)); ph = mp.mpf(random.uniform(0, 6)); ps = mp.mpf(random.uniform(0, 6))
    def X(r, th, ph, ps):
        return mat([mp.sqrt(r**2+a**2)*mp.sin(th)*mp.cos(ph), mp.sqrt(r**2+a**2)*mp.sin(th)*mp.sin(ph),
                    mp.sqrt(r**2+b**2)*mp.cos(th)*mp.cos(ps), mp.sqrt(r**2+b**2)*mp.cos(th)*mp.sin(ps)])
    x = X(r, th, ph, ps)
    I4 = mp.eye(4)
    Pi = lambda rr: rr**4 + s*rr**2 + p2
    M = lambda rr: (rr**2 + s)*I4 + A*A
    Q = lambda rr: Pi(rr) - (x.T*M(rr)*x)[0]
    rA = mp.findroot(Q, r)
    assert abs(rA - r) < mp.mpf(10)**-40
    Mr = M(r); P = Pi(r)
    lvec = Mr*(r*I4 + A)*x/P
    FA = 1 + (x.T*A*A*Mr*Mr*x)[0]/P**2
    H = m*r**2/(P*FA)
    rho2 = r**2 + a**2*mp.cos(th)**2 + b**2*mp.sin(th)**2
    out = {}
    out['H=m/rho2'] = H - m/rho2
    out['|l|=1'] = (lvec.T*lvec)[0] - 1
    # inverse metric: eta^-1 - H k# k#, coords (t, x); k = dt + l, k# = (-1, l)
    kt = mat([-1, lvec[0], lvec[1], lvec[2], lvec[3]])
    etainv = mp.diag([-1, 1, 1, 1, 1])
    Ginv = etainv - H*(kt*kt.T)
    # Jacobian dx/d(r,th,ph,ps)
    h = mp.mpf(10)**-20
    q0 = [r, th, ph, ps]
    J = mp.matrix(4, 4)
    for j in range(4):
        qp = list(q0); qm = list(q0); qp[j] += h; qm[j] -= h
        col = (X(*qp) - X(*qm))/(2*h)
        for i in range(4): J[i, j] = col[i]
    # covector nu = -E dt + p_r dr + p_th dth + p_ph dph + p_ps dps
    E = mp.mpf(random.choice([1, -1])); pr = mp.mpf(random.uniform(-2, 2)); pth = mp.mpf(random.uniform(-2, 2))
    pph = mp.mpf(random.uniform(-2, 2)); pps = mp.mpf(random.uniform(-2, 2))
    nux = (J.T)**-1 * mat([pr, pth, pph, pps])
    nu = mat([-E, nux[0], nux[1], nux[2], nux[3]])
    lhs = rho2*(nu.T*Ginv*nu)[0]
    Phi = -pph; Psi = -pps
    Et = E + a*Phi/(r**2+a**2) + b*Psi/(r**2+b**2)
    T = (a**2-b**2)*(Phi**2/(r**2+a**2) - Psi**2/(r**2+b**2))
    K = pth**2 + Phi**2/mp.sin(th)**2 + Psi**2/mp.cos(th)**2 - (a**2*mp.cos(th)**2 + b**2*mp.sin(th)**2)*E**2
    Afrak = P/r**2*pr**2 - r**2*E**2 - T - m*(Et + pr)**2
    out['rho2 g^-1(nu,nu) = A+K'] = lhs - (Afrak + K)
    # (c): alpha G = ptilde^2 - Rfrak
    Delta = P - m*r**2
    al = Delta/r**2; be = -m*Et; ga = -r**2*E**2 - T - m*Et**2
    pt = al*pr + be; Rf = be**2 - al*(ga + K)
    out['alpha G = pt^2 - R'] = al*(Afrak + K) - (pt**2 - Rf)
    # dr_A null identity: g^-1(dr_A, dr_A) = Delta/(r^2 rho2); dr_A as covector in (t,x): grad r_A
    D2inv = (r**2*I4 - A*A)**-1
    xD4x = (x.T*D2inv*D2inv*x)[0]
    grad = D2inv*x/(r*xD4x)
    drA = mat([0, grad[0], grad[1], grad[2], grad[3]])
    out['g^-1(drA,drA)'] = (drA.T*Ginv*drA)[0] - Delta/(r**2*rho2)
    # also numerical gradient of r_A via the root
    hh = mp.mpf(10)**-20
    ng = []
    for i in range(4):
        xp = x.copy(); xp[i] += hh; xm = x.copy(); xm[i] -= hh
        rp = mp.findroot(lambda rr: Pi(rr) - (xp.T*M(rr)*xp)[0], r)
        rm = mp.findroot(lambda rr: Pi(rr) - (xm.T*M(rr)*xm)[0], r)
        ng.append((rp - rm)/(2*hh))
    out['grad r_A'] = max(abs(ng[i] - grad[i]) for i in range(4))
    out['l(grad rA)=1'] = (lvec.T*grad)[0] - 1
    # 𝒫 = u Π R in the frame
    u = r**2
    Lam = K + s*E**2
    Pfr = m*(P*E + a*Phi*(u+b**2) + b*Psi*(u+a**2))**2 + Delta*(u*P*E**2 + (a**2-b**2)*(Phi**2*(u+b**2) - Psi**2*(u+a**2)) - K*P)
    out['P = u Pi R'] = Pfr - u*P*Rf
    return out
worst = {}
for k in range(40):
    o = check_point()
    for key, v in o.items():
        worst[key] = max(worst.get(key, 0), abs(v))
for key, v in worst.items():
    print(f'{key:28s} max |diff| = {mp.nstr(v, 5)}')
# symbolic: Q at A=0 and Lemma vi-b1-2-1 at b0
u, w, m, E, Lam, C, rr = sp.symbols('u w m E Lambda C r', positive=True)
Pi0 = u**2; Del0 = u**2 - m*u
P0 = m*(Pi0*E)**2 + Del0*(u*Pi0*E**2 - Lam*Pi0)
print('P at A=0:', sp.expand(P0 - (u**5*E**2 - Lam*u**4 + m*Lam*u**3)))
Qw = sp.expand(w**5*P0.subs(u, 1/w))
print('Q at A=0:', sp.simplify(Qw - (E**2 - Lam*w + m*Lam*w**2)))
R0 = rr**8*(1 - C/rr**2 + m*C/rr**4)/rr**4
print('R at b0:', sp.expand(R0 - (rr**4 - C*(rr**2 - m))))
rc = sp.sqrt(C/2)
print('Rc at b0:', sp.simplify(R0.subs(rr, rc) - C*(m - C/4)), ' S:', sp.simplify(sp.cancel((R0 - R0.subs(rr, rc))/(rr - rc)**2) - (rr + rc)**2))
print('radial derivative of Rc at C=4m:', sp.simplify((sp.diff((C*(m - C/4)).subs(C, C), C)*2*C).subs(C, 4*m)))
