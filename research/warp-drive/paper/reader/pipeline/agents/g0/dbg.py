import numpy as np
import sources as S, lemmaF as LF, drive0 as D0
ustar=-1.1; nu, nv = 72, 49
xi = np.linspace(np.arcsinh(-9/0.002), np.arcsinh((ustar+1)/0.002), nu)
u = -1 + 0.002*np.sinh(xi); v = np.linspace(0.5, 3.5, nv); x = np.array([0.3])
U, V, X = np.meshgrid(u, v, x, indexing='ij')
F = S.seed(U, V, X, 2)
geo = LF.pointwise(F, U, V, X, N=2)
R = F['R'].val; Rv = F['R'].deriv_value((0,1,0)); Ru = F['R'].deriv_value((1,0,0))
ar = D0.rates_for(geo, U, V, R, Rv, Ru, np.zeros(6)).max(axis=3)
for (i,j) in [(0,0),(0,48),(36,24),(71,0),(71,48)]:
    print(u[i], v[j], ' a(t) at t=1e-4,1e-2,1,1e2,1e4:', [('%.3g'%ar[k,i,j]) for k in (0,12,24,36,48)], ' b=t a:', [('%.3g'%(D0.TS[k]*ar[k,i,j])) for k in (0,12,24,36,48)])
B, Eo, Ei = LF.assemble(geo, np.ones(U.size), np.ones(U.size), np.zeros(U.size), np.zeros(U.size))
p = 0
print('B at p0:\n', np.round(B[p],4), '\nEo', Eo[p], 'Ei', Ei[p])
