import mpmath as mp, sys
sys.path.insert(0, '.')
from ell1num import metric, dgx
mp.mp.dps = 50
m = mp.mpf(1)
h = mp.mpf('1e-15')

def make(a, b, which):
    # which: 'A1' -> d/da (J12 direction), 'A2' -> d/db (J34), 'm' -> d/dm
    def gfun(x):
        return metric(x, a, b)[0]
    def gdot(x):
        e = mp.mpf('1e-15')
        if which == 'A1':
            return (metric(x, a+e, b)[0] - metric(x, a-e, b)[0])/(2*e)
        if which == 'A2':
            return (metric(x, a, b+e)[0] - metric(x, a, b-e)[0])/(2*e)
    return gfun, gdot

def w_dot_v(x, a, b, which, vec):
    gfun, gdot = make(a, b, which)
    g = gfun(x); gi = g**-1
    D = [mp.zeros(5,5)] + [dgx(lambda xx: gfun(xx), x, i) for i in range(4)]
    Gam = [[[sum(gi[l,s]*(D[mu][s,nu] + D[nu][s,mu] - D[s][mu,nu]) for s in range(5))/2 for nu in range(5)] for mu in range(5)] for l in range(5)]
    def Ghf(xx):
        gg = gfun(xx); gdd = gdot(xx); gii = gg**-1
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
    return w, gi

def ell(a, b, which, nodes=3):
    a = mp.mpf(a); b = mp.mpf(b)
    # horizon r+ : largest root of (y+a^2)(y+b^2) - m y = 0
    s = a**2 + b**2
    y = ((m - s) + mp.sqrt((m - s)**2 - 4*a**2*b**2))/2
    rp = mp.sqrt(y)
    gl = mp.calculus.quadrature.GaussLegendre(mp.mp)
    pts = gl.calc_nodes(nodes, mp.mp.prec)
    tot = 0
    for (t, wt) in pts:
        eta = (t+1)*mp.pi/4; wq = wt*mp.pi/4
        def xmap(rr, et, p1, p2):
            A1 = mp.sqrt(rr**2 + a**2); A2 = mp.sqrt(rr**2 + b**2)
            return [A1*mp.cos(et)*mp.cos(p1), A1*mp.cos(et)*mp.sin(p1), A2*mp.sin(et)*mp.cos(p2), A2*mp.sin(et)*mp.sin(p2)]
        p1 = mp.mpf('0.3'); p2 = mp.mpf('0.7')
        x = xmap(rp, eta, p1, p2)
        # Jacobian of (r, eta, p1, p2) -> x
        J = mp.matrix(4,4)
        args = [rp, eta, p1, p2]
        for j in range(4):
            ap = list(args); am = list(args); ap[j] += h; am[j] -= h
            xp = xmap(*ap); xm = xmap(*am)
            for i in range(4):
                J[i,j] = (xp[i]-xm[i])/(2*h)
        jac = abs(mp.det(J))
        w, gi = w_dot_v(x, a, b, which, None)
        rf = lambda xx: metric(xx, a, b)[1]
        dr = [mp.mpf(0)] + [dgx(rf, x, i) for i in range(4)]
        gr = [sum(gi[mu,nu]*dr[nu] for nu in range(5)) for mu in range(5)]
        f = sum(w[mu]*gr[mu] for mu in range(5))
        tot += wq*f*jac*(2*mp.pi)**2
    return tot

if __name__ == '__main__':
    for (a,b,which) in [('0','0','A1'), ('0.2','0','A1'), ('0.1','0','A1'), ('0.2','0','A2'), ('0.2','0.1','A1'), ('0.2','0.1','A2')]:
        print(a, b, which, mp.nstr(ell(a,b,which), 15)); sys.stdout.flush()
