# Independent check of prop:hierarchy-scri: the full Ricci tensor of the Bondi form, computed from scratch,
# with the coefficient functions general, expanded in s = r^(-1/2).
#  Part A: (0), (i), (ii) from R_rr and R_rth with beta, U general from s^1, P_i from s^3.
#  Part B: (iii), (iv), (v) from R_vr, R_AB, R_vv with beta = b6 s^6, U = u5 s^5 + u6 s^6 (as derived in (0)-(ii)),
#          W - 1 general from s^1, P_i general from s^3 (coefficients p, a, c5, c6 and q, b, d5, d6).
import sympy as sp

v, r, th, f1, f2, s = sp.symbols('v r theta phi1 phi2 s', positive=True)
X = [v, r, th, f1, f2]
c, sn = sp.cos(th), sp.sin(th)
F = lambda n: sp.Function(n)(v, th)

def metric(be, W, U, P1, P2):
    S = sp.exp(-2*(P1 + P2))
    g = sp.zeros(5, 5)
    g[0, 0] = -sp.exp(2*be)*W + r**2*S*U**2
    g[0, 1] = g[1, 0] = sp.exp(2*be)
    g[0, 2] = g[2, 0] = -r**2*S*U
    g[2, 2] = r**2*S
    g[3, 3] = r**2*c**2*sp.exp(2*P1)
    g[4, 4] = r**2*sn**2*sp.exp(2*P2)
    gi = sp.zeros(5, 5)
    gi[0, 1] = gi[1, 0] = sp.exp(-2*be)
    gi[1, 1] = sp.exp(-2*be)*W
    gi[1, 2] = gi[2, 1] = sp.exp(-2*be)*U
    gi[2, 2] = 1/(r**2*S)
    gi[3, 3] = 1/(r**2*c**2*sp.exp(2*P1))
    gi[4, 4] = 1/(r**2*sn**2*sp.exp(2*P2))
    return g, gi

# exact Ricci with symbolic functions, then substitute series
bF, WF, UF, P1F, P2F = [sp.Function(n)(v, r, th) for n in ('beta', 'W', 'U', 'P1', 'P2')]
g, gi = metric(bF, WF, UF, P1F, P2F)
Gam = [[[sum(gi[a, d]*(sp.diff(g[d, b], X[cc]) + sp.diff(g[d, cc], X[b]) - sp.diff(g[b, cc], X[d]))
             for d in range(5))/2 for cc in range(5)] for b in range(5)] for a in range(5)]

def ric(a, b):
    e = 0
    for cc in range(5):
        e += sp.diff(Gam[cc][a][b], X[cc]) - sp.diff(Gam[cc][a][cc], X[b])
        for d in range(5):
            e += Gam[cc][cc][d]*Gam[d][a][b] - Gam[cc][b][d]*Gam[d][a][cc]
    return e

def texp(e, N):
    # replace exp(x) (x = O(s)) by its Taylor polynomial of degree N
    return e.replace(sp.exp, lambda x: sum(x**n/sp.factorial(n) for n in range(N + 1)))

def series_coeffs(expr, subs, kmax, N):
    e = expr.subs(subs).doit()
    e = e.subs(r, s**-2)
    e = texp(e, N)
    e = sp.expand(e)
    e = sp.collect(e, s, evaluate=False)
    out = {}
    for k, val in e.items():
        p = sp.degree(k, s) if k != 1 else 0
        if k != 1 and not k.is_Pow and k != s:
            p = sp.Poly(k, s).degree()
        out[p] = out.get(p, 0) + val
    low = min(out)
    return {k: sp.simplify(out.get(k, 0)) for k in range(low, kmax + 1)}

def ser(cs, k0, k1):
    return sum(cs[k]*s**k for k in range(k0, k1 + 1))

R_ = lambda e: e.subs(s, r**sp.Rational(-1, 2))

# ---------------- Part A ----------------
b = {k: F(f'b{k}') for k in range(1, 7)}
u = {k: F(f'u{k}') for k in range(1, 7)}
pc = {k: F(f'p{k}') for k in range(3, 7)}
qc = {k: F(f'q{k}') for k in range(3, 7)}
subsA = {bF: R_(ser(b, 1, 6)), UF: R_(ser(u, 1, 6)), WF: 1 + sp.Function('w')(v, th)*r**sp.Rational(-1, 2),
         P1F: R_(ser(pc, 3, 6)), P2F: R_(ser(qc, 3, 6))}
Rrr = series_coeffs(ric(1, 1), subsA, 10, 10)
print('R_rr coefficients s^5..s^10:')
for k in range(min(Rrr), 11):
    print(' ', k, Rrr[k])
Rrt = series_coeffs(ric(1, 2), subsA, 6, 8)
print('R_rth coefficients s^1..s^6:')
for k in range(min(Rrt), 7):
    print(' ', k, sp.factor(Rrt[k]))
# solve in the stated order
sol = {}
for k in (5, 6):
    sol[b[k - 4]] = sp.solve(Rrr[k], b[k - 4])[0]
for k in (1, 2):
    sol[u[k]] = sp.solve(Rrt[k].subs(sol), u[k])[0]
for k in (7, 8, 9, 10):
    sol[b[k - 4]] = sp.solve(Rrr[k].subs(sol), b[k - 4])[0]
print('beta_1..beta_6 =', [sp.simplify(sol[b[k]]) for k in range(1, 7)])
for k in (3, 4, 5, 6):
    sol[u[k]] = sp.simplify(sp.solve(Rrt[k].subs(sol).doit(), u[k])[0])
p, q, a1, a2 = pc[3], qc[3], pc[4], qc[4]
u5 = sp.Rational(12, 5)*(p + q)*sp.tan(th) - (8*p + 16*q)/(5*sp.sin(2*th)) - sp.Rational(4, 5)*sp.diff(p + q, th)
u6 = 4*(a1 + a2)*sp.tan(th) - (8*a1 + 16*a2)/(3*sp.sin(2*th)) - sp.Rational(4, 3)*sp.diff(a1 + a2, th)
print('u_3, u_4 =', sol[u[3]], sol[u[4]])
print('u_5 - stated =', sp.simplify(sp.expand_trig(sol[u[5]] - u5)))
print('u_6 - stated =', sp.simplify(sp.expand_trig(sol[u[6]] - u6)))
print('beta_6 + (p^2+pq+q^2)/4 =', sp.simplify(sol[b[6]] + (p**2 + p*q + q**2)/4))

# ---------------- Part B ----------------
w = {k: F(f'w{k}') for k in range(1, 7)}
b6 = F('b6')
subsB = {bF: b6*r**-3, UF: R_(u5*s**5 + u6*s**6), WF: 1 + R_(ser(w, 1, 6)),
         P1F: R_(ser(pc, 3, 6)), P2F: R_(ser(qc, 3, 6))}
Rvr = series_coeffs(ric(0, 1), subsB, 7, 5)
print('R_vr coefficients:')
for k in range(min(Rvr), 8):
    print(' ', k, sp.simplify(Rvr[k]))
solW = {}
solW[w[1]] = sp.solve(Rvr[5], w[1])[0]
solW[w[2]] = sp.solve(Rvr[6].subs(solW).doit(), w[2])[0]
solW[w[3]] = sp.simplify(sp.solve(Rvr[7].subs(solW).doit(), w[3])[0])
div = lambda f: sp.diff(f*sp.sin(th)*sp.cos(th), th)/(sp.sin(th)*sp.cos(th))
print('w1, w2 =', solW[w[1]], solW[w[2]], '; w3 + (2/3) div u5 =', sp.simplify(solW[w[3]] + sp.Rational(2, 3)*div(u5)))
subsB2 = dict(subsB)
subsB2[WF] = 1 + R_(solW[w[3]]*s**3 + w[4]*s**4 + w[5]*s**5 + w[6]*s**6)
for (A, name, fac) in [(2, 'th th', 1), (3, 'phi1 phi1', sp.cos(th)**2), (4, 'phi2 phi2', sp.sin(th)**2)]:
    RA = series_coeffs(ric(A, A), subsB2, 2, 5)
    print(f'R_{name}: coefficients up to s^2:', {k: sp.simplify(RA[k]) for k in RA})
for (A, B) in [(2, 3), (2, 4), (3, 4)]:
    RA = series_coeffs(ric(A, B), subsB2, 2, 5)
    print(f'R_{A}{B}: coefficients up to s^2:', {k: sp.simplify(RA[k]) for k in RA})
Rvv = series_coeffs(ric(0, 0), subsB2, 6, 5)
print('R_vv coefficients:')
for k in range(min(Rvv), 7):
    print(' ', k, sp.simplify(Rvv[k]))
# the law: coefficient of s^6 with M = -w4
M = -w[4]
law = (sp.Rational(4, 3)*(sp.diff(p, v)**2 + sp.diff(p, v)*sp.diff(q, v) + sp.diff(q, v)**2)
       + sp.Rational(2, 3)*div(sp.diff(u6, v)))
sM = sp.solve(Rvv[6], sp.diff(w[4], v))[0]
print('d_v M - stated right side of eq:bondi-law-div =', sp.simplify(-sM - law))
