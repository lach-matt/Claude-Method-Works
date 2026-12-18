import numpy as np, time
from jets import Jet
import sources as S, lemmaF as LF
u = np.array([-10., -4., -2., -1.3, -1.1]); v = np.array([0.5, 2.0, 3.5]); x = np.array([-0.9, 0.0, 0.7])
U, V, X = np.meshgrid(u, v, x, indexing='ij')
F = S.seed(U, V, X, 3)
R = F['R'].val; E2W = (2*F['W']).exp().val
print('R_v - f/2:', np.abs(F['R'].deriv_value((0,1,0)) - (1-1/R**2)/2).max(), ' R_u + 2e^2W:', np.abs(F['R'].deriv_value((1,0,0)) + 2*E2W).max())
t0=time.time()
geo = LF.pointwise(F, U, V, X, N=2)
print('time', time.time()-t0)
fR = 1-1/R.ravel()**2
print('HS vs sqrt72/R^4:', np.abs(geo['HS']/(np.sqrt(72)/R.ravel()**4)-1).max())
print('Ric norm max:', geo['ricN'].max(), ' pi^X norm max:', geo['piN'].max())
print('|a| vs 1/(R^3 sqrt f):', np.abs(geo['aN']/(1/(R.ravel()**3*np.sqrt(fR)))-1).max())
print('QP max', np.abs(geo['QP']).max(), 'lK1', geo['lK1'].max(), 'k2', geo['k2'].max(), 'kc', geo['kc'].max())
print('lA/(2|a|):', (geo['lA']/(2*geo['aN'])).min(), (geo['lA']/(2*geo['aN'])).max(), ' lAc/(2|a|)', (geo['lAc']/(2*geo['aN'])).max(), 'lAF', (geo['lAF']/(2*geo['aN'])).max())
Rr = R.ravel()
for k in ('mp','mm','m2','mc','mpF','mmF','m2F','mcF'):
    print(k, 'x R^4/sqrt72: min %.3f max %.3f' % ((geo[k]*Rr**4/np.sqrt(72)).min(), (geo[k]*Rr**4/np.sqrt(72)).max()))
print('divL', geo['divL'][:4], 'divLb', geo['divLb'][:4])
