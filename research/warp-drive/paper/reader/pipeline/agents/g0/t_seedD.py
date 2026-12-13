import numpy as np, time, sys
from jets import Jet
import sources as S, lemmaF as LF, drive0 as D0
ustar = float(sys.argv[1]) if len(sys.argv) > 1 else -1.1
vstar = float(sys.argv[2]) if len(sys.argv) > 2 else 3.5
nu, nv = 72, 49
xi = np.linspace(np.arcsinh(-9/0.002), np.arcsinh((ustar+1)/0.002), nu)
u = -1 + 0.002*np.sinh(xi); v = np.linspace(0.5, vstar, nv); x = np.array([0.3])
U, V, X = np.meshgrid(u, v, x, indexing='ij')
F = S.seed(U, V, X, 2)
geo = LF.pointwise(F, U, V, X, N=2)
R = F['R'].val; Rv = F['R'].deriv_value((0,1,0)); Ru = F['R'].deriv_value((1,0,0))
t0 = time.time()
for par in ([0,0,2,2,0,0], [1,1,2,2,0,0], [-1,-1,2,2,0,0], [0,0,4,4,0,0], [0,0,0,0,0,0]):
    A, B, a_o, a_i, ar = D0.solve(geo, U, V, R, Rv, Ru, np.array(par, float), u, v)
    print(par, 'A = %.3f B = %.3f  A+B = %.3f  log10 F0^2 = %.2f  (%.1f s)' % (A, B, A+B, (A+B)/np.log(10)+np.log10(2), time.time()-t0))
p, f = D0.optimise(geo, U, V, R, Rv, Ru, u, v, iters=80)
A, B, a_o, a_i, ar = D0.solve(geo, U, V, R, Rv, Ru, p, u, v)
print('optimised', np.round(p,3), 'A = %.3f B = %.3f A+B = %.3f log10 F0^2 = %.2f; log10 e^{2(A+B)} = %.2f' % (A, B, A+B, (A+B)/np.log(10)+np.log10(2), 2*(A+B)/np.log(10)))
g = LF.separable_global(ar, D0.TS, u, v)
print('global single ratio (scoping style) A+B = %.3f (t = %.3g)' % (g[0], g[1]))
np.savez('seedD_%.2f_%.1f.npz' % (ustar, vstar), u=u, v=v, a_o=a_o, a_i=a_i, par=p)
print('a_o at u = ', [('%.2f:%.2f' % (u[i], a_o[i])) for i in range(0, nu, 8)] + ['%.3f:%.2f' % (u[-1], a_o[-1])])
print('a_i at v = ', [('%.2f:%.2f' % (v[j], a_i[j])) for j in range(0, nv, 8)])
