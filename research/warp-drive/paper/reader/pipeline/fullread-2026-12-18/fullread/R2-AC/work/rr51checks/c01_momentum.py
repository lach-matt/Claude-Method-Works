# RR51 check 1: lem:loc-momentum-constraints (eq:loc-dm, eq:loc-s2) and thm:charge-identity (eq:charge-flux).
# sympy, exact symbolic identities.
import sympy as sp
R, th = sp.symbols('R theta', positive=True)
G = sp.Function('G')(R); nu = sp.Function('nu')(R); bK = sp.Function('beta')(R)
kap0 = sp.Function('kappa0')(R); Y0 = sp.Function('Y0')(R)
sc = sp.sin(th)*sp.cos(th)
# ---------- part 1: div dK - d tr dK on gamma = G dR^2 + R^2(dth^2 + cos^2 dph1^2 + sin^2 dph2^2)
x = [R, th, sp.Symbol('p1'), sp.Symbol('p2')]
g = sp.diag(G, R**2, R**2*sp.cos(th)**2, R**2*sp.sin(th)**2)
gi = g.inv()
n = 4
Gam = [[[sp.simplify(sum(gi[a, d]*(sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d]))
                         for d in range(n))/2) for c in range(n)] for b in range(n)] for a in range(n)]
dk, Kt, p, s1, s2 = [sp.Function(nm)(R, th) for nm in ('dk', 'Kt', 'p', 's1', 's2')]
K = sp.zeros(4, 4)
K[0, 0] = G*dk; K[0, 1] = K[1, 0] = sp.sqrt(G)*R*p
K[1, 1] = R**2*(Kt/3 + s1); K[3, 3] = R**2*sp.sin(th)**2*(Kt/3 + s2); K[2, 2] = R**2*sp.cos(th)**2*(Kt/3 - s1 - s2)
tr = sp.simplify(sum(gi[a, b]*K[a, b] for a in range(n) for b in range(n)))
assert sp.simplify(tr - (dk + Kt)) == 0
def covdiv(b):
    s = 0
    for a in range(n):
        for c in range(n):
            # nabla_c K_ab = d_c K_ab - Gam^d_ca K_db - Gam^d_cb K_ad ; div_b = g^{ac} nabla_c K_ab
            term = sp.diff(K[a, b], x[c]) - sum(Gam[d][c][a]*K[d, b] + Gam[d][c][b]*K[a, d] for d in range(n))
            s += gi[a, c]*term
    return sp.simplify(s)
M = [sp.simplify(covdiv(b) - sp.diff(tr, x[b])) for b in range(n)]
MR_paper = -sp.diff(Kt, R) + (3*dk - Kt)/R + (sp.sqrt(G)/R)*(1/sc)*sp.diff(sc*p, th)
Mth_paper = (1/(sp.sqrt(G)*R**3))*sp.diff(R**4*p, R) - sp.Rational(2, 3)*sp.diff(Kt, th) - sp.diff(dk, th) \
    + sp.diff(s1, th) + (sp.cot(th) - 2*sp.tan(th))*s1 - s2/sc
print('eq:loc-dm R   :', sp.simplify(M[0] - MR_paper))
print('eq:loc-dm th  :', sp.simplify(M[1] - Mth_paper))
print('eq:loc-dm phi :', M[2], M[3])
# Dh = 2 trK0 trdK - 2<K0,dK>
Dh = 2*(kap0 + 3*Y0)*(dk + Kt) - 2*(kap0*dk + Y0*Kt)
print('Dh            :', sp.simplify(Dh - 2*(3*Y0*dk + (kap0 + 2*Y0)*Kt)))
# |dK|^2
nrm = sp.simplify(sum(gi[a, c]*gi[b, d]*K[a, b]*K[c, d] for a in range(n) for b in range(n) for c in range(n) for d in range(n)))
cc = bK - sp.Rational(2, 3)
expr = ((dk + Kt)**2 - nrm).subs(dk, cc*Kt)
print('(trdK)^2-|dK|^2:', sp.simplify(expr - ((2*bK - sp.Rational(2, 3))*Kt**2 - 2*p**2 - s1**2 - s2**2 - (s1 + s2)**2)))
# c := -(k0+2Y0)/(3Y0), beta_K := -k0/(3Y0): c = beta_K - 2/3 and 3c-1 = R a
cdef = -(kap0 + 2*Y0)/(3*Y0); bdef = -kap0/(3*Y0)
print('c = beta-2/3  :', sp.simplify(cdef - (bdef - sp.Rational(2, 3))))
# momentum seed with dk = c Kt: M_R = 0 <=> d_R Kt = a Kt + ...
aa = -3*(1 - bK)/R
MRs = MR_paper.subs(dk, cc*Kt)
print('M_R seed form :', sp.simplify(MRs - (-(sp.diff(Kt, R) - aa*Kt - (sp.sqrt(G)/R)*(1/sc)*sp.diff(sc*p, th)))))
# ---------- part 2: the charge identity
eta = sp.Function('eta')(R, th); S1 = sp.Function('S1')(R, th)
F = sp.Function('F')(R)
E = sp.exp(F)
a = -3*(1 - bK)/R
def fixE(e):
    e = e.subs(sp.Derivative(F, (R, 3)), sp.diff(a, R, 2)).subs(sp.Derivative(F, (R, 2)), sp.diff(a, R)).subs(sp.Derivative(F, R), a)
    return e
KtE = E*sp.diff(eta, th)/sc
pE = (R/sp.sqrt(G))*E*sp.diff(eta, R)/sc
s2E = sc*((1/(sp.sqrt(G)*R**3))*sp.diff(R**4*pE, R) - bK*sp.diff(KtE, th) + sp.diff(S1, th) + (sp.cot(th) - 2*sp.tan(th))*S1)
s2E = fixE(s2E)
q = nu*sc*((2*bK - sp.Rational(2, 3))*KtE**2 - 2*pE**2 - S1**2 - s2E**2 - (S1 + s2E)**2)
P = 8*nu*E**2*R/G - sp.diff(2*nu*E*R/sp.sqrt(G), R)*R*E/sp.sqrt(G)
P = fixE(P)
Gm = fixE(4*nu*E**2 - sp.diff(P, R))
Z = s2E + S1/2
X = sp.diff(eta, th) - sp.Rational(3, 2)*(sp.cos(2*th)/sc)*eta
d = -(2*nu*sc*(Z - E*eta/(2*sc**2))**2 + sp.Rational(3, 2)*nu*sc*(S1 - 2*E*X/(3*sc))**2 + Gm*eta**2/sp.sin(2*th))
A = 2*nu*bK*E**2*eta*sp.diff(eta, th)/sc - 2*nu*E*eta*S1 - nu*E**2*(sp.cos(2*th)/sc**2)*eta**2
B = -(P/2)*eta**2/sc - 2*nu*E**2*(R**2/G)*eta*sp.diff(eta, R)/sc
res = fixE(q - d - sp.diff(A, th) - sp.diff(B, R))
res = sp.expand(sp.simplify(res.rewrite(sp.exp)))
print('eq:charge-flux residual:', sp.simplify(res))
# ---------- part 3: Gamma at psi = 0 with E = sqrt(G)/R, nu = R^3: Gamma = 4 mu/R
mu = sp.Symbol('mu', positive=True)
Gv = 1 + mu/R**2
Ev = sp.sqrt(Gv)/R
av = sp.simplify(sp.diff(Ev, R)/Ev)
Pv = 8*R**3*Ev**2*R/Gv - sp.diff(2*R**3*Ev*R/sp.sqrt(Gv), R)*R*Ev/sp.sqrt(Gv)
print('Gamma(psi=0)  :', sp.simplify(4*R**3*Ev**2 - sp.diff(Pv, R)), ' a=', av)
