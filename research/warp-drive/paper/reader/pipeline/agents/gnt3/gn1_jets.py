"""GN1, exact symbolic version (jet variables).

Every quantity in the leaf identity at a point of S needs only the 1-jet of the metric and the 2-jet of the
slice function (box u = -g^{ab} Gam^u_ab; K_Sigma(X,Y) = -N nabla^2 T(X,Y) for X,Y tangent; the mean
curvature of the leaf needs d(gamma3)).  So the metric functions may be replaced, without loss, by their
first-order Taylor polynomials at the point with SYMBOLIC coefficients: the identity is then checked for the
general class metric of eq:loc-double-null at a general point.  The point is (u, v, th) = (0, 0, 0)
(the metric has no explicit th-dependence), the slice T = v - F(u, th), F = u (f1 + f2 th) + f3 u^2/2,
so T|_{u=0} = v (face-adapted) and Sigma_0 cap {u=0} = {u = 0, v = 0} = S.

Unknown jets:  W = Omega^2, G = gamma_theta, B = b, C = e^{2Ac}, E = e^{2As}; value and d_u, d_v, d_th.
"""
import sympy as sp
import itertools

u, v, th, p1, p2 = X = sp.symbols('u v theta phi1 phi2', real=True)

def lin(name, positive=False):
    c0 = sp.Symbol(name + '0', positive=positive)
    cu, cv, ct = sp.symbols(f'{name}_u {name}_v {name}_t', real=True)
    return c0 + cu*u + cv*v + ct*th, (c0, cu, cv, ct)

W, jW = lin('W', True); G, jG = lin('G', True); B, jB = lin('B'); C, jC = lin('C', True); E, jE = lin('E', True)
f1 = sp.Symbol('f1', negative=True); f2, f3 = sp.symbols('f2 f3', real=True)
F = u*(f1 + f2*th) + f3*u**2/2
ORIGIN = {u: 0, v: 0, th: 0, p1: 0, p2: 0}

def metric(W, G, B, C, E):
    g = sp.zeros(5, 5)
    g[0, 1] = g[1, 0] = -2*W
    g[0, 0] = G*B**2
    g[0, 2] = g[2, 0] = -G*B
    g[2, 2] = G
    g[3, 3] = C
    g[4, 4] = E
    return g

def at0(e):
    return sp.together(sp.sympify(e).subs(ORIGIN))

def geometry(g):
    """Christoffels, inverse at the origin (only 1-jets needed)."""
    g0 = g.subs(ORIGIN)
    gi0 = g0.inv()
    dg = [[[at0(sp.diff(g[i, j], X[k])) for k in range(5)] for j in range(5)] for i in range(5)]
    Gam = [[[sp.Rational(1, 2)*sum(gi0[a, d]*(dg[d][b][c] + dg[d][c][b] - dg[b][c][d]) for d in range(5))
             for c in range(5)] for b in range(5)] for a in range(5)]
    return g0, gi0, Gam

def leaf_identity(g, Theta_by_family=None):
    g0, gi0, Gam = geometry(g)
    T = v - F
    dT = [at0(sp.diff(T, x)) for x in X]
    ddT = [[at0(sp.diff(T, x, y)) for y in X] for x in X]
    nT = sum(gi0[a, b]*dT[a]*dT[b] for a in range(5) for b in range(5))
    N = 1/sp.sqrt(-nT)
    nflat = [-N*c for c in dT]
    nvec = [sum(gi0[a, b]*nflat[b] for b in range(5)) for a in range(5)]
    def hessT(Xv, Yv):  # nabla^2 T (X, Y)
        return sum(Xv[a]*Yv[b]*(ddT[a][b] - sum(Gam[c][a][b]*dT[c] for c in range(5))) for a in range(5) for b in range(5))
    e_th = [0, 0, 1, 0, 0]; e_1 = [0, 0, 0, 1, 0]; e_2 = [0, 0, 0, 0, 1]
    K = lambda Xv, Yv: -N*hessT(Xv, Yv)
    gg = lambda Xv, Yv: sum(Xv[a]*Yv[b]*g0[a, b] for a in range(5) for b in range(5))
    trK_L = K(e_th, e_th)/gg(e_th, e_th) + K(e_2, e_2)/gg(e_2, e_2)
    du = [1, 0, 0, 0, 0]; dv = [0, 1, 0, 0, 0]
    boxu = -sum(gi0[a, b]*Gam[0][a][b] for a in range(5) for b in range(5))
    boxv = -sum(gi0[a, b]*Gam[1][a][b] for a in range(5) for b in range(5))
    Theta = {'out': boxu, 'in': boxv}
    if Theta_by_family is not None:
        Theta.update(Theta_by_family)
    dC = [at0(sp.diff(g[3, 3], x)) for x in X]
    res = {'box': {'out': boxu, 'in': boxv}}
    for name, p in (('out', du), ('in', dv)):
        pn = sum(p[a]*nvec[a] for a in range(5))
        pp = sum(gi0[a, b]*p[a]*p[b] for a in range(5) for b in range(5))
        psig = sp.sqrt(pp + pn**2)
        kap1 = sum(gi0[a, b]*p[a]*dC[b] for a in range(5) for b in range(5))/(2*g0[3, 3])
        HL = (Theta[name] - kap1 + pn*trK_L)/psig
        chi = lambda Xv, Yv: -sum(p[c]*Gam[c][a][b]*Xv[a]*Yv[b] for a in range(5) for b in range(5) for c in range(5))
        thetaS = sum(chi(e, e)/gg(e, e) for e in (e_th, e_1, e_2))
        res[name] = dict(HL=HL, thetaS=thetaS, psig=psig, pn=pn)
    # brute-force mean curvature of {u = 0} in M3 = {T = 0, phi1 = 0}, coordinates (u, th, phi2), v = F(u, th)
    Vf = F
    basis = [[1, sp.diff(Vf, u), 0, 0, 0], [0, sp.diff(Vf, th), 1, 0, 0], [0, 0, 0, 0, 1]]
    gs = g.subs({v: Vf})
    gam3 = sp.Matrix(3, 3, lambda i, j: sp.expand(sum(basis[i][a]*basis[j][b]*gs[a, b] for a in range(5) for b in range(5))))
    Y = [u, th, p2]
    gi3 = gam3.inv()
    det3 = gam3.det()
    vec = [sp.sqrt(det3)*gi3[i, 0]/sp.sqrt(gi3[0, 0]) for i in range(3)]
    Hgeom = sum(at0(sp.diff(vec[i], Y[i])) for i in range(3))/at0(sp.sqrt(det3))
    res['Hgeom'] = sp.simplify(Hgeom)
    res['sign_in'] = sp.sign(f1)   # dv^Sigma = F_u du^Sigma on S, F_u = f1 < 0
    return res

def report(res, label):
    print('==', label)
    d_out = sp.simplify(res['Hgeom'] - res['out']['HL'])
    d_in = sp.simplify(res['Hgeom'] - res['sign_in']*res['in']['HL'])
    t_out = sp.simplify(res['out']['thetaS'] - res['box']['out'])
    t_in = sp.simplify(res['in']['thetaS'] - res['box']['in'])
    print('  H_geom - H_L[out]            =', d_out)
    print('  H_geom - sgn * H_L[in]        =', d_in)
    print('  theta_S[du] - box u           =', t_out)
    print('  theta_S[dv] - box v           =', t_in)
    return d_out, d_in

if __name__ == '__main__':
    g = metric(W, G, B, C, E)
    res = leaf_identity(g)
    print('box u at S =', sp.simplify(res['box']['out']))
    print('box v at S =', sp.simplify(res['box']['in']))
    report(res, 'formal state = the metric itself (general jets)')

    # Positive control: a state agreeing with the formal one to first order in g (perturbation u^2 Gp)
    # and to zeroth order in (p, Theta): metric g + u^2 Gp, Theta, p unchanged.
    Gp = sp.Matrix(5, 5, lambda i, j: sp.Symbol(f'q{min(i,j)}{max(i,j)}'))
    res2 = leaf_identity(metric(W, G, B, C, E) + u**2*Gp,
                         Theta_by_family={'out': res['box']['out'], 'in': res['box']['in']})
    report(res2, 'state = g + u^2 Gp (formal 1-jet kept), Theta and p formal')

    # Negative control 1: the 1-jet of g is NOT the formal one: g + u Gp (symmetric, class-shaped:
    # only the (th,th) and (phi2,phi2) entries, i.e. a change of the transverse derivative of the section
    # metric), Theta kept at the formal values.  The face section must stop being a leaf.
    Gq = sp.zeros(5, 5); Gq[2, 2] = sp.Symbol('a22'); Gq[4, 4] = sp.Symbol('a44')
    res3 = leaf_identity(metric(W, G, B, C, E) + u*Gq,
                         Theta_by_family={'out': res['box']['out'], 'in': res['box']['in']})
    report(res3, 'state = g + u Gq (transverse 1-jet changed), Theta formal  [expect nonzero]')
    # ... but if Theta is re-set to the expansion of S for the new metric, S is a leaf again (iff criterion)
    res4 = leaf_identity(metric(W, G, B, C, E) + u*Gq)
    res4b = leaf_identity(metric(W, G, B, C, E) + u*Gq,
                          Theta_by_family={'out': res4['out']['thetaS'], 'in': res4['in']['thetaS']})
    report(res4b, 'state = g + u Gq with Theta := theta_S[p; g + u Gq]  [expect 0: the iff criterion]')
