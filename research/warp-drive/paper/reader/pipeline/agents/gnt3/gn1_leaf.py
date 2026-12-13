"""GN1: the face section is a leaf of both families.

Metric: chapter 83's double-null class metric eq:loc-double-null with ARBITRARY functions
Omega, gam (=gamma_theta), b, Ac, As of (u, v, th).  For every such metric u and v are exact null phases,
so it plays the formal solution (no Einstein equation is needed for the leaf identity).

Slice: Sigma_tau = {T = tau}, T := v - F(u, th) with F(0, th) = 0 (so T restricted to C_out = {u=0} is a
function of v alone: the face-adapted property of chapter 81's chart), F_u(0,th) < 0 (spacelike).
F_u(0, th) may depend on th, so the slice is tilted in a non-round way off the face.

On S := Sigma_tau cap {u = 0} = {u = 0, v = tau} we compare, for both families (p = du, Theta = box u) and
(p = dv, Theta = box v):

  H_geom : mean curvature of the leaf S cap M3 inside (M3, gamma3), M3 = Sigma cap {phi1 = 0}, computed by
           brute force from the induced metric in the coordinates (u, th, phi2) of M3, normal along grad u;
  H_L    : step (1) of lem:class-planar-shear,  (Theta - kappa1 + p(n) tr K_Sigma|TSigma_L) / |p^Sigma|,
           kappa1 = g^{-1}(p, dAc), n future unit normal, K_Sigma(X,Y) = g(nabla_X n, Y).

and the covariant identity  Theta = theta_S[p] := - tr_{TS} p(nabla_X Y).
"""
import sympy as sp

u, v, th, p1, p2 = sp.symbols('u v theta phi1 phi2', real=True)
X = [u, v, th, p1, p2]
tau = sp.Symbol('tau', real=True)

def make_metric(Om, gm, bb, Ac, As, extra=None):
    g = sp.zeros(5, 5)
    g[0, 1] = g[1, 0] = -2*Om**2
    g[0, 0] = gm*bb**2
    g[0, 2] = g[2, 0] = -gm*bb
    g[2, 2] = gm
    g[3, 3] = sp.exp(2*Ac)
    g[4, 4] = sp.exp(2*As)
    if extra is not None:
        g = g + extra
    return g

def christoffel(g, ginv):
    n = 5
    dg = [[[sp.diff(g[i, j], X[k]) for k in range(n)] for j in range(n)] for i in range(n)]
    Gam = [[[0]*n for _ in range(n)] for _ in range(n)]
    for a in range(n):
        for b_ in range(n):
            for c in range(b_, n):
                s = 0
                for d in range(n):
                    if ginv[a, d] != 0:
                        s += ginv[a, d]*(dg[d][b_][c] + dg[d][c][b_] - dg[b_][c][d])
                Gam[a][b_][c] = Gam[a][c][b_] = sp.Rational(1, 2)*s
    return Gam

def box(f, g, ginv, Gam):
    s = 0
    for a in range(5):
        for b_ in range(5):
            if ginv[a, b_] != 0:
                h = sp.diff(f, X[a], X[b_]) - sum(Gam[c][a][b_]*sp.diff(f, X[c]) for c in range(5))
                s += ginv[a, b_]*h
    return s

def covD_covector(w, Gam):
    # (nabla_a w)_b = d_a w_b - Gam^c_ab w_c
    return [[sp.diff(w[b_], X[a]) - sum(Gam[c][a][b_]*w[c] for c in range(5)) for b_ in range(5)] for a in range(5)]

def compute(g, Th_out=None, Th_in=None, pout=None, pin=None, F=None, at=None):
    """Return dict of quantities on S (u=0, v=tau) for the slice T = v - F(u, th)."""
    ginv = sp.simplify(g.inv())
    Gam = christoffel(g, ginv)
    T = v - F
    dT = [sp.diff(T, x) for x in X]
    norm2 = sum(ginv[a, b_]*dT[a]*dT[b_] for a in range(5) for b_ in range(5))
    N = 1/sp.sqrt(-norm2)
    nflat = [-N*c for c in dT]
    nvec = [sum(ginv[a, b_]*nflat[b_] for b_ in range(5)) for a in range(5)]
    Dn = covD_covector(nflat, Gam)
    # tangent vectors of S: d_th, d_phi1, d_phi2 (S = {u=0, v=tau}); on S, dT(d_th) = -F_th = 0
    e_th = [0, 0, 1, 0, 0]; e_1 = [0, 0, 0, 1, 0]; e_2 = [0, 0, 0, 0, 1]
    def K(Xv, Yv):
        return sum(Xv[a]*Yv[b_]*Dn[a][b_] for a in range(5) for b_ in range(5))
    def gg(Xv, Yv):
        return sum(Xv[a]*Yv[b_]*g[a, b_] for a in range(5) for b_ in range(5))
    trK_L = K(e_th, e_th)/gg(e_th, e_th) + K(e_2, e_2)/gg(e_2, e_2)   # diagonal S-metric
    out = {}
    fams = {}
    if pout is not None:
        fams['out'] = (pout, Th_out)
    if pin is not None:
        fams['in'] = (pin, Th_in)
    for name, (p, Th) in fams.items():
        # spatial part of p: restriction to T Sigma; |p^Sigma|^2 = g^{-1}(p,p) + p(n)^2  (p decomposed along n)
        pn = sum(p[a]*nvec[a] for a in range(5))
        pp = sum(ginv[a, b_]*p[a]*p[b_] for a in range(5) for b_ in range(5))
        psig = sp.sqrt(pp + pn**2)
        kap1 = sum(ginv[a, b_]*p[a]*sp.diff(g[3, 3], X[b_]) for a in range(5) for b_ in range(5))/(2*g[3, 3])
        HL = (Th - kap1 + pn*trK_L)/psig
        # theta_S[p] = - tr_TS p(nabla_X Y),  nabla_X Y = Gam^c_ab X^a Y^b
        def chi(Xv, Yv):
            return -sum(p[c]*Gam[c][a][b_]*Xv[a]*Yv[b_] for a in range(5) for b_ in range(5) for c in range(5))
        thetaS = chi(e_th, e_th)/gg(e_th, e_th) + chi(e_1, e_1)/gg(e_1, e_1) + chi(e_2, e_2)/gg(e_2, e_2)
        out[name] = dict(HL=HL, thetaS=thetaS, Theta=Th, pn=pn, psig=psig, pth=p[2])
    # brute force: mean curvature of {u=0} inside M3 with coordinates (u, th, phi2), v = tau + F(u, th)
    Vf = tau + F
    sub = {v: Vf, p1: 0}
    Xu = [1, sp.diff(Vf, u), 0, 0, 0]
    Xth = [0, sp.diff(Vf, th), 1, 0, 0]
    X2 = [0, 0, 0, 0, 1]
    basis = [Xu, Xth, X2]
    gs = g.subs(sub)
    gam3 = sp.Matrix(3, 3, lambda i, j: sum(basis[i][a]*basis[j][b_]*gs[a, b_] for a in range(5) for b_ in range(5)))
    Y = [u, th, p2]
    gi3 = gam3.inv()
    sq = sp.sqrt(gam3.det())
    nu_up = [gi3[i, 0]/sp.sqrt(gi3[0, 0]) for i in range(3)]   # grad u / |grad u|
    Hgeom = sum(sp.diff(sq*nu_up[i], Y[i]) for i in range(3))/sq
    out['Hgeom'] = Hgeom
    return out

def evalat(expr, pt):
    return sp.N(expr.subs(pt), 40)

if __name__ == '__main__':
    import random
    random.seed(7)
    R = lambda: sp.Rational(random.randint(-9, 9), random.randint(5, 13))
    def poly():
        return sum(R()*u**i*v**j*th**k for i in range(3) for j in range(3) for k in range(3) if i+j+k <= 3)
    # a "generic perturbed" class metric (not a solution; u, v are exact null phases for every choice)
    Om = sp.exp(poly()/7)
    gm = sp.exp(sp.Rational(2)*sp.log(5) + poly()/6)
    bb = poly()/5
    Ac = sp.log(5) + poly()/8
    As = sp.log(5) + poly()/8
    F = u*(-sp.Rational(3, 2) + u*R() + th*R() + th**2*R() + v*R())    # F(0,th)=0, F_u(0,th)<0 near th~0.4
    g = make_metric(Om, gm, bb, Ac, As)
    ginv = sp.simplify(g.inv())
    Gam = christoffel(g, ginv)
    du = [1, 0, 0, 0, 0]; dv = [0, 1, 0, 0, 0]
    # eikonal check
    print('g^{-1}(du,du) =', sp.simplify(ginv[0, 0]), '  g^{-1}(dv,dv) =', sp.simplify(ginv[1, 1]))
    Bu = box(u, g, ginv, Gam); Bv = box(v, g, ginv, Gam)
    res = compute(g, Th_out=Bu, Th_in=Bv, pout=du, pin=dv, F=F)
    for k in range(4):
        pt = {u: 0, v: sp.Rational(random.randint(1, 9), 10), th: sp.Rational(random.randint(1, 14), 10), p1: 0, p2: 0}
        pt[tau] = pt[v] - F.subs({u: 0})          # S = Sigma_tau cap {u=0} is {v = tau}
        Hg = evalat(res['Hgeom'], pt)
        Ho = evalat(res['out']['HL'], pt)
        Hi = evalat(res['in']['HL'], pt)
        so = sp.sign(evalat(res['out']['pth'], pt) + 0)  # unused
        print(f"pt v={pt[v]}, th={pt[th]}: H_geom={Hg:.15e}")
        print(f"   H_L(out, Theta=box u)={Ho:.15e}  diff={sp.N(Hg-Ho, 5)}")
        sgn = sp.sign(evalat(sp.diff(F, u), pt))   # dv^Sigma = F_u du^Sigma on S
        print(f"   H_L(in,  Theta=box v)={Hi:.15e}  sgn(F_u)={sgn}  diff(H_geom - sgn*H_L)={sp.N(Hg - sgn*Hi, 5)}")
        print(f"   theta_S[du]-box u = {sp.N(evalat(res['out']['thetaS']-Bu, pt), 5)},"
              f"  theta_S[dv]-box v = {sp.N(evalat(res['in']['thetaS']-Bv, pt), 5)}")
