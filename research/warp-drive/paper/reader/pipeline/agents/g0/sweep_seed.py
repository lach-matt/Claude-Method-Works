import numpy as np, sys
import sources as S, lemmaF as LF, drive0 as D0
par0 = np.array([0.008, -0.015, 2.844, 2.153, -0.016, 0.033])
out = []
for ustar in (-2.0, -1.5, -1.3, -1.2, -1.1):
  for vstar in (3.5,):
    nu, nv = 72, 49
    xi = np.linspace(np.arcsinh(-9/0.002), np.arcsinh((ustar+1)/0.002), nu)
    u = -1 + 0.002*np.sinh(xi); v = np.linspace(0.5, vstar, nv); x = np.array([0.3])
    U, V, X = np.meshgrid(u, v, x, indexing='ij')
    F = S.seed(U, V, X, 2); geo = LF.pointwise(F, U, V, X, N=2)
    R = F['R'].val; Rv = F['R'].deriv_value((0,1,0)); Ru = F['R'].deriv_value((1,0,0))
    p, f = D0.optimise(geo, U, V, R, Rv, Ru, u, v, par0=par0, iters=50)
    A, B, a_o, a_i, ar = D0.solve(geo, U, V, R, Rv, Ru, p, u, v)
    Af, Bf, *_ = D0.solve(geo, U, V, R, Rv, Ru, p, u, v, full=True)
    g = LF.separable_global(ar, D0.TS, u, v)
    print('u* = %5.2f v* = %.1f: V: A = %.3f B = %.3f log10 F0^2 = %.2f | Sym2: A = %.3f B = %.3f log10 = %.2f | global-ratio A+B = %.2f'
          % (ustar, vstar, A, B, (A+B)/np.log(10)+np.log10(2), Af, Bf, (Af+Bf)/np.log(10)+np.log10(2), g[0]), flush=True)
    np.savez('seed_sweep_%.2f.npz' % ustar, u=u, v=v, a_o=a_o, a_i=a_i, par=p, A=A, B=B, Af=Af, Bf=Bf)
