# Check of eq:bondi-gamma-r, eq:bondi-ric-rr, eq:bondi-ric-rth (exact identities)
# for the five-dimensional Bondi form with beta, W, U, P1, P2 functions of (v, r, th).
import sympy as sp

v, r, th, f1, f2 = sp.symbols('v r theta phi1 phi2', real=True)
X = [v, r, th, f1, f2]
be = sp.Function('beta')(v, r, th)
W = sp.Function('W')(v, r, th)
U = sp.Function('U')(v, r, th)
P1 = sp.Function('P1')(v, r, th)
P2 = sp.Function('P2')(v, r, th)
S = sp.exp(-2*(P1 + P2))
c, s = sp.cos(th), sp.sin(th)

g = sp.zeros(5, 5)
g[0, 0] = -sp.exp(2*be)*W + r**2*S*U**2
g[0, 1] = g[1, 0] = sp.exp(2*be)
g[0, 2] = g[2, 0] = -r**2*S*U
g[2, 2] = r**2*S
g[3, 3] = r**2*c**2*sp.exp(2*P1)
g[4, 4] = r**2*s**2*sp.exp(2*P2)

# stated inverse
gi = sp.zeros(5, 5)
gi[0, 1] = gi[1, 0] = sp.exp(-2*be)
gi[1, 1] = sp.exp(-2*be)*W
gi[1, 2] = gi[2, 1] = sp.exp(-2*be)*U
gi[2, 2] = 1/(r**2*S)
gi[3, 3] = 1/(r**2*c**2*sp.exp(2*P1))
gi[4, 4] = 1/(r**2*s**2*sp.exp(2*P2))
assert sp.simplify(g*gi - sp.eye(5)) == sp.zeros(5, 5), 'inverse'
print('inverse of the Bondi form: as stated')

Gam = [[[sp.simplify(sum(gi[a, d]*(sp.diff(g[d, b], X[cc]) + sp.diff(g[d, cc], X[b]) - sp.diff(g[b, cc], X[d]))
                         for d in range(5))/2) for cc in range(5)] for b in range(5)] for a in range(5)]
V, R, T, F1, F2 = range(5)

def chk(name, expr, target):
    d = sp.simplify(sp.expand(expr - target))
    print(f'{name}: {"OK" if d == 0 else "DIFF " + str(d)}')

for b in range(5):
    chk(f'Gamma^v_r{b}', Gam[V][R][b], 0)
chk('Gamma^th_rr', Gam[T][R][R], 0)
chk('Gamma^phi1_rr', Gam[F1][R][R], 0)
chk('Gamma^phi2_rr', Gam[F2][R][R], 0)
chk('Gamma^r_rr', Gam[R][R][R], 2*sp.diff(be, r))
for (a, b, cc) in [(R, R, F1), (R, R, F2), (T, R, F1), (T, R, F2), (F1, R, T), (F2, R, T)]:
    chk(f'Gamma^{a}_{b}{cc} (reflection zero)', Gam[a][b][cc], 0)
chk('Gamma^r_rth', Gam[R][R][T], sp.diff(be, th) - sp.Rational(1, 2)*r**2*sp.exp(-2*be)*S*sp.diff(U, r))
chk('Gamma^th_rth', Gam[T][R][T], 1/r - sp.diff(P1 + P2, r))
chk('Gamma^phi1_rphi1', Gam[F1][R][F1], 1/r + sp.diff(P1, r))
chk('Gamma^phi2_rphi2', Gam[F2][R][F2], 1/r + sp.diff(P2, r))
chk('Gamma^th_rv', Gam[T][R][V], -sp.diff(r**2*S*U, r)/(2*r**2*S) - sp.exp(2*be)*sp.diff(be, th)/(r**2*S))
Gvthth = -sp.Rational(1, 2)*sp.exp(-2*be)*sp.diff(r**2*S, r)
chk('Gamma^v_thth', Gam[V][T][T], Gvthth)
chk('Gamma^th_thth', Gam[T][T][T], sp.Rational(1, 2)*sp.diff(sp.log(S), th) + U*Gvthth)
chk('Gamma^phi1_thphi1', Gam[F1][T][F1], sp.diff(P1, th) - sp.tan(th))
chk('Gamma^phi2_thphi2', Gam[F2][T][F2], sp.diff(P2, th) + sp.cot(th))

# Ricci: R_ab = d_c G^c_ab - d_b G^c_ac + G^c_cd G^d_ab - G^c_bd G^d_ac
def ric(a, b):
    e = 0
    for cc in range(5):
        e += sp.diff(Gam[cc][a][b], X[cc]) - sp.diff(Gam[cc][a][cc], X[b])
        for d in range(5):
            e += Gam[cc][cc][d]*Gam[d][a][b] - Gam[cc][b][d]*Gam[d][a][cc]
    return e

# sqrt|det g| claim
detg = sp.simplify(g.det())
chk('det g', detg, -sp.exp(4*be)*r**6*c**2*s**2)

Rrr = ric(R, R)
dP1, dP2 = sp.diff(P1, r), sp.diff(P2, r)
chk('R_rr (eq:bondi-ric-rr)', Rrr, 6/r*sp.diff(be, r) - 2*(dP1**2 + dP1*dP2 + dP2**2))
Rrt = ric(R, T)
B = sp.exp(-2*be)*S
tgt = (-1/(2*r**3)*sp.diff(r**5*B*sp.diff(U, r), r) - r**3*sp.diff(r**-3*sp.diff(be, th), r)
       - sp.diff(P1 + P2, r, th) + sp.tan(th)*(2*dP1 + dP2) - sp.cot(th)*(dP1 + 2*dP2)
       - (2*dP1*sp.diff(P1, th) + dP1*sp.diff(P2, th) + sp.diff(P1, th)*dP2 + 2*dP2*sp.diff(P2, th)))
chk('R_rth (eq:bondi-ric-rth)', Rrt, tgt)
