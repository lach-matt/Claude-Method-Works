"""Check Lemma two-dust-equations and two-dust-identities (80-two-dusts.md lines 118-207).

Round double-null metric in 5D: g0 = -2 e^{2 sigma} du dv + R^2 (dth^2 + cos^2 th dphi1^2 + sin^2 th dphi2^2).
Computes the Ricci tensor and the Kretschmann scalar symbolically and compares with the printed formulas,
then checks identities (i)-(vi) modulo the evolution equations and constraints.
"""
import sympy as sp

u, v, th, p1, p2 = sp.symbols('u v vartheta phi1 phi2')
X = [u, v, th, p1, p2]
s = sp.Function('sigma')(u, v)
R = sp.Function('R')(u, v)
g = sp.zeros(5, 5)
g[0, 1] = g[1, 0] = -sp.exp(2*s)
g[2, 2] = R**2
g[3, 3] = R**2*sp.cos(th)**2
g[4, 4] = R**2*sp.sin(th)**2
gi = g.inv()
n = 5
Gam = [[[sp.simplify(sum(gi[a, d]*(sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
                         for d in range(n))/2) for c in range(n)] for b in range(n)] for a in range(n)]


def riemann(a, b, c, d):
    # R^a_{bcd} = d_c Gam^a_{db} - d_d Gam^a_{cb} + Gam^a_{ce} Gam^e_{db} - Gam^a_{de} Gam^e_{cb}
    return (sp.diff(Gam[a][d][b], X[c]) - sp.diff(Gam[a][c][b], X[d])
            + sum(Gam[a][c][e]*Gam[e][d][b] - Gam[a][d][e]*Gam[e][c][b] for e in range(n)))


Rup = [[[[sp.simplify(riemann(a, b, c, d)) for d in range(n)] for c in range(n)] for b in range(n)] for a in range(n)]
Ric = sp.Matrix(n, n, lambda b, d: sp.simplify(sum(Rup[a][b][a][d] for a in range(n))))
Ru, Rv = sp.diff(R, u), sp.diff(R, v)
Ruu, Rvv, Ruv = sp.diff(R, u, 2), sp.diff(R, v, 2), sp.diff(R, u, v)
su, sv, suv = sp.diff(s, u), sp.diff(s, v), sp.diff(s, u, v)
printed = {
    (0, 0): -(3/R)*(Ruu - 2*su*Ru),
    (1, 1): -(3/R)*(Rvv - 2*sv*Rv),
    (0, 1): -2*suv - 3*Ruv/R,
}
for k, val in printed.items():
    print('Ric', k, sp.simplify(Ric[k] - val) == 0)
gam = [1, sp.cos(th)**2, sp.sin(th)**2]
for i in range(3):
    val = 2*sp.exp(-2*s)*(R*Ruv + sp.exp(2*s) + 2*Ru*Rv)*gam[i]
    print('Ric_AA', i, sp.simplify(Ric[2+i, 2+i] - val) == 0)
off = [Ric[i, j] for i in range(n) for j in range(n) if i != j and (i, j) not in [(0, 1), (1, 0)]]
print('other components zero:', all(sp.simplify(o) == 0 for o in off))

# Kretschmann: R_abcd R^abcd
Rdown = [[[[sum(g[a, e]*Rup[e][b][c][d] for e in range(n)) for d in range(n)] for c in range(n)] for b in range(n)]
         for a in range(n)]
K = 0
for a in range(n):
    for b in range(n):
        for c in range(n):
            for d in range(n):
                if Rdown[a][b][c][d] == 0:
                    continue
                # raise all indices (metric is block diagonal-ish; use full inverse)
                up = sum(gi[a, e]*gi[b, f]*gi[c, h]*gi[d, k]*Rdown[e][f][h][k]
                         for e in range(n) for f in range(n) for h in range(n) for k in range(n)
                         if gi[a, e] != 0 and gi[b, f] != 0 and gi[c, h] != 0 and gi[d, k] != 0)
                K += Rdown[a][b][c][d]*up
K = sp.simplify(K)
# Now impose the two-null-dust equations: express R_uv, sigma_uv, R_uu, R_vv via mu, A, B
A, B, mu = sp.symbols('A B mu', positive=True)  # values at a point
Rs, Ru_s, Rv_s, ss = sp.symbols('R_ Ru Rv s_')
sub = {}
mu_expr = Rs**2*(1 + 2*sp.exp(-2*ss)*Ru_s*Rv_s)
# second derivatives from equations
Ruv_val = -(sp.exp(2*ss) + 2*Ru_s*Rv_s)/Rs
suv_val = 3*(sp.exp(2*ss) + 2*Ru_s*Rv_s)/(2*Rs**2)
su_s, sv_s = sp.symbols('su sv')
Ruu_val = 2*su_s*Ru_s - B/(3*Rs**2)
Rvv_val = 2*sv_s*Rv_s - A/(3*Rs**2)
rep = {sp.Derivative(R, u, v): Ruv_val, sp.Derivative(R, (u, 2)): Ruu_val, sp.Derivative(R, (v, 2)): Rvv_val,
       sp.Derivative(s, u, v): suv_val}
Ksub = K.subs(rep).subs({sp.Derivative(R, u): Ru_s, sp.Derivative(R, v): Rv_s, sp.Derivative(s, u): su_s,
                         sp.Derivative(s, v): sv_s}).subs({R: Rs, s: ss})
Kprinted = 72*mu_expr**2/Rs**8 + sp.Rational(8, 3)*sp.exp(-4*ss)*A*B/Rs**6
print('Kretschmann (vi):', sp.simplify(sp.expand(Ksub - Kprinted)) == 0)
# check also that the Ricci with the equations is (A/R^3) dv dv + (B/R^3) du du
Ricsub = Ric.subs(rep).subs({sp.Derivative(R, u): Ru_s, sp.Derivative(R, v): Rv_s, sp.Derivative(s, u): su_s,
                             sp.Derivative(s, v): sv_s}).subs({R: Rs, s: ss})
target = sp.zeros(5, 5)
target[0, 0] = B/Rs**3
target[1, 1] = A/Rs**3
print('Ric = (A/R^3)dv dv + (B/R^3) du du:', sp.simplify(Ricsub - target) == sp.zeros(5, 5))
# diagnostics for the two False lines above
d = sp.simplify(sp.trigsimp(Ric[4, 4] - 2*sp.exp(-2*s)*(R*Ruv + sp.exp(2*s) + 2*Ru*Rv)*sp.sin(th)**2))
print('diff Ric_44 (after trigsimp):', d)
D = (Ricsub - target).applyfunc(lambda e: sp.simplify(sp.trigsimp(e)))
print('diff Ric with equations (after trigsimp):', D)
print('residual identically zero (rewrite in sin/cos):',
      sp.simplify(sp.expand_trig((d).rewrite(sp.sin))) == 0,
      [sp.N(d.subs(th, t)) for t in (0.3, 0.7, 1.1)])
