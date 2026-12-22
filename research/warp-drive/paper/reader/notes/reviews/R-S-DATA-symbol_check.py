# R-S-DATA check 1: principal-symbol claim for S3 on N0 (exact, sympy).
# Background: constant double-null metric g0 = -2 Om2 du dv + diag(a1,a2,a3) (flat); h = (v-1/2)^4 Z, Z constant,
# Z_vv = Z_vA = 0 (double-null form). Claim: 2 d_v^2 Ric(g0 + eps h) at v = 1/2, to first order in eps, equals
# eps*(xi^a xi_m D_na + xi^a xi_n D_ma - xi_m xi_n trD) with D = 24 Z, xi = dv; so only vv and vA are nonzero,
# S3_vv = -gamma^AB D_AB and S3_vA = g^uv D_uA; Z_uv (the W part) and the trace-free part of Z_AB drop out.
# Check 2: seed numbers on N0 (mpmath, FLOAT), as in sdata/seedgrowth.py.
import sympy as sp
u, v, eps, Om2 = sp.symbols('u v epsilon Omega2', positive=True)
a = sp.symbols('a1:4', positive=True)
X = [u, v] + list(sp.symbols('y1:4'))
n = 5
g0 = sp.zeros(n); g0[0, 1] = g0[1, 0] = -Om2
for i in range(3): g0[2+i, 2+i] = a[i]
Z = sp.zeros(n)
names = {}
for i in range(n):
    for j in range(i, n):
        if (i, j) == (1, 1) or (i == 1 and j >= 2): continue   # Z_vv = Z_vA = 0
        s = sp.Symbol('Z%d%d' % (i, j)); Z[i, j] = Z[j, i] = s
h = (v - sp.Rational(1, 2))**4 * Z
g = g0 + eps*h
g0inv = g0.inv()
ginv = g0inv - eps*g0inv*h*g0inv          # exact to first order in eps
def Gam(l, m, k):
    return sum(ginv[l, s]*(sp.diff(g[s, m], X[k]) + sp.diff(g[s, k], X[m]) - sp.diff(g[m, k], X[s])) for s in range(n))/2
G = [[[sp.expand(Gam(l, m, k)) for k in range(n)] for m in range(n)] for l in range(n)]
def ric(m, k):
    r = 0
    for l in range(n):
        r += sp.diff(G[l][m][k], X[l]) - sp.diff(G[l][m][l], X[k])
        for s in range(n):
            r += G[l][l][s]*G[s][m][k] - G[l][k][s]*G[s][m][l]
    return r
xi = [0, 1, 0, 0, 0]
xiup = [sum(g0inv[a_, b_]*xi[b_] for b_ in range(n)) for a_ in range(n)]
D = 24*Z
trD = sum(g0inv[i, j]*D[i, j] for i in range(n) for j in range(n))
ok = True
for m in range(n):
    for k in range(m, n):
        R1 = sp.diff(ric(m, k), eps).subs(eps, 0)          # first order in eps
        S3 = sp.simplify(2*sp.diff(R1, v, 2).subs(v, sp.Rational(1, 2)))
        pred = sp.simplify(sum(xiup[al]*(xi[m]*D[k, al] + xi[k]*D[m, al]) for al in range(n)) - xi[m]*xi[k]*trD)
        good = sp.simplify(S3 - pred) == 0
        ok &= good
        if S3 != 0 or not good: print('S3[%s,%s] =' % ('uvxyz'[m], 'uvxyz'[k]), S3, '| predicted', pred, '| match', good)
print('principal-symbol claim, all components:', ok)
from mpmath import mp, mpf, log, findroot, exp
mp.dps = 30
f = lambda r: 1 - 1/r**2
Rs = lambda uu: findroot(lambda R: 2*R + log((R-1)/(R+1)) - (mpf(1)/2 - 2*uu + log((uu+1)/(uu-1))), (mpf('1.0000001'), mpf(40)), solver='anderson')
rs = Rs(mpf(-10))
for uu in [mpf(-2), mpf('-1.1')]:
    R = Rs(uu); print('u =', float(uu), 'R_s =', mp.nstr(R, 10), '(r_s/R)^1.5 =', mp.nstr((rs/R)**1.5, 8), 'c(u) =', mp.nstr(f(-uu)/2, 8))
print('r_s =', mp.nstr(rs, 12), ' c(-10) =', mp.nstr(f(mpf(10))/2, 6), ' 4.996*3*e^0.33 =', mp.nstr(mpf('4.996')*3*exp(mpf('0.33')), 8))
print([l.strip() for l in open('/proc/self/status') if l.startswith('VmHWM')])
