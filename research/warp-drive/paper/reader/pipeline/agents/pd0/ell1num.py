import mpmath as mp
mp.mp.dps = 60
m = mp.mpf(1)

def metric(x, a, b=0):
    # A = a J12 + b J34, Kerr-Schild Myers-Perry of the paper
    x1,x2,x3,x4 = x
    R2 = x1**2+x2**2+x3**2+x4**2
    s = a**2 + b**2
    p2 = a**2*b**2
    Ax2 = a**2*(x1**2+x2**2) + b**2*(x3**2+x4**2)
    y = (R2 - s + mp.sqrt((R2-s)**2 - 4*(p2 - s*R2 + Ax2)))/2
    r = mp.sqrt(y)
    # M/Pi = diag(1/(y+a^2),..,1/(y+b^2)); (r+A)x with J12 x = (x2,-x1,0,0), J34 x = (0,0,x4,-x3)
    v = [r*x1 + a*x2, r*x2 - a*x1, r*x3 + b*x4, r*x4 - b*x3]
    dg = [1/(y+a**2), 1/(y+a**2), 1/(y+b**2), 1/(y+b**2)]
    l = [dg[i]*v[i] for i in range(4)]
    # A^2 M^2 / Pi^2 : A^2 = -diag(a^2,a^2,b^2,b^2), M/Pi = dg
    F = 1 - (a**2*dg[0]**2*(x1**2+x2**2) + b**2*dg[2]**2*(x3**2+x4**2))
    Pi = (y+a**2)*(y+b**2)
    H = m*y/(Pi*F)
    k = [mp.mpf(1)] + l
    g = mp.matrix(5,5)
    eta = [-1,1,1,1,1]
    for i in range(5):
        for j in range(5):
            g[i,j] = (eta[i] if i==j else 0) + H*k[i]*k[j]
    return g, r

h = mp.mpf('1e-15')
ha = mp.mpf('1e-15')

def gfun(x, a):
    return metric(x, a)[0]

def dgx(f, x, i, *args):
    xp = list(x); xm = list(x)
    xp[i] += h; xm[i] -= h
    return (f(xp, *args) - f(xm, *args))/(2*h)

def gdot(x, a):
    return (gfun(x, a+ha) - gfun(x, a-ha))/(2*ha)

def wgradr(x, a):
    g = gfun(x, a)
    gi = g**-1
    gd = gdot(x, a)
    # derivatives d_mu g (mu=0 is t: zero)
    D = [mp.zeros(5,5)] + [dgx(gfun, x, i, a) for i in range(4)]
    Gam = [[[0]*5 for _ in range(5)] for _ in range(5)]
    for lam in range(5):
        for mu in range(5):
            for nu in range(5):
                Gam[lam][mu][nu] = sum(gi[lam,s]*(D[mu][s,nu] + D[nu][s,mu] - D[s][mu,nu]) for s in range(5))/2
    trg = sum(gi[i,j]*gd[i,j] for i in range(5) for j in range(5))
    def Ghf(xx):
        gg = gfun(xx, a); gdd = gdot(xx, a); gii = gg**-1
        t = sum(gii[i,j]*gdd[i,j] for i in range(5) for j in range(5))
        return gdd - gg*(t/2)
    Gh = Ghf(x)
    DGh = [mp.zeros(5,5)] + [dgx(lambda xx: Ghf(xx), x, i) for i in range(4)]
    w = []
    for nu in range(5):
        e = 0
        for mu in range(5):
            for al in range(5):
                t = DGh[al][mu,nu]
                for lam in range(5):
                    t -= Gam[lam][al][mu]*Gh[lam,nu] + Gam[lam][al][nu]*Gh[mu,lam]
                e += gi[mu,al]*t
        w.append(-2*e)
    # grad r
    rf = lambda xx: metric(xx, a)[1]
    dr = [mp.mpf(0)] + [dgx(rf, x, i) for i in range(4)]
    gr = [sum(gi[mu,nu]*dr[nu] for nu in range(5)) for mu in range(5)]
    return sum(w[mu]*gr[mu] for mu in range(5))

if __name__ == '__main__':
    import sys
    a0 = mp.mpf('1e-6')
    rh = mp.sqrt(m)
    # T^2-invariant integrand: depends on eta only; x = rh (cos eta, 0, sin eta, 0)
    # S^3 measure: cos(eta) sin(eta) d eta d xi1 d xi2, eta in [0, pi/2]
    nodes = 12
    xs, ws = [], []
    # Gauss-Legendre on [0, pi/2]
    import mpmath
    gl = mp.calculus.quadrature.GaussLegendre(mp.mp)
    pts = gl.calc_nodes(3, mp.mp.prec)  # degree 4 -> 3*2^(4-1) nodes
    tot0 = 0; tot1 = 0
    for (t, wt) in pts:
        eta = (t+1)*mp.pi/4
        wq = wt*mp.pi/4
        x = [rh*mp.cos(eta), mp.mpf(0), rh*mp.sin(eta), mp.mpf(0)]
        f0 = wgradr(x, mp.mpf(0))
        fp = wgradr(x, a0); fm = wgradr(x, -a0)
        f1 = (fp - fm)/(2*a0)
        meas = mp.cos(eta)*mp.sin(eta)*(2*mp.pi)**2
        tot0 += wq*meas*f0
        tot1 += wq*meas*f1
        print(float(eta), mp.nstr(f0, 12), mp.nstr(f1, 12))
        sys.stdout.flush()
    print('ell order0 =', mp.nstr(rh**3*tot0, 15))
    print('ell order1 coefficient (per unit a) =', mp.nstr(rh**3*tot1, 15))
