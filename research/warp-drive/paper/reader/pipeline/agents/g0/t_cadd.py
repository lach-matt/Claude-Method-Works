import numpy as np, json
from jets import Jet
import sources as S, lemmaF as LF, drive0 as D0
ustar = -1.1; nu, nv = 72, 49
xi = np.linspace(np.arcsinh(-9/0.002), np.arcsinh((ustar+1)/0.002), nu)
u = -1 + 0.002*np.sinh(xi); v = np.linspace(0.5, 3.5, nv); x = np.array([0.3])
U, V, X = np.meshgrid(u, v, x, indexing='ij')
F = S.seed(U, V, X, 2)
R = F['R'].val; Rv = F['R'].deriv_value((0,1,0)); Ru = F['R'].deriv_value((1,0,0))
par = np.array(json.load(open('final_seedD.json'))['-1.10']['par'])
for (gam, wid) in ((0.0, 0.2), (0.02, 0.2), (0.05, 0.2), (0.1, 0.2), (0.05, 0.5), (0.1, 0.5), (0.2, 0.5), (-0.03, 0.2)):
    cadd = (lambda uu, g=gam, w=wid: g * (-((uu - ustar) * (1.0 / w)) * ((uu - ustar) * (1.0 / w))).exp())
    geo = LF.pointwise(F, U, V, X, N=2, cadd=cadd)
    A, B, a_o, a_i, ar = D0.solve(geo, U, V, R, Rv, Ru, par, u, v)
    print('c = f/2 + %.2f exp(-((u-u*)/%.1f)^2): A = %.3f B = %.3f log10 F0^2 = %.2f' % (gam, wid, A, B, (A+B)/np.log(10)+np.log10(2)), flush=True)
