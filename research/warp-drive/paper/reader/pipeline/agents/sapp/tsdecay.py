"""S-APP (computed): (1) sign pattern of the x-spectrum of s near (u*, v) to locate its nearest complex singularity
(same sign: beyond x = +1; alternating: beyond x = -1; period-4 pattern: near the imaginary axis); fitted
singularity position from the decay rate.  (2) Chebyshev decay in t and sigma of G0's provisional D* approximant
appC_R528_264_40_48 (one element over D*, t = affine in arsinh((u+1)/0.002), sigma affine in v), per field."""
import numpy as np
from xdecay import xcoef, G0, NAMES
G = G0.replace('runs/', '')

Z = np.load(G0 + 'd1_M24_264.npz')
u, v, x = Z['u'], Z['v'], Z['x']
print('(1) x-spectrum signs of s and W at u = u*')
for vv in (1.5, 2.0, 2.5, 3.0, 3.5):
    i = np.argmin(np.abs(u + 1.1)); j = np.argmin(np.abs(v - vv))
    for k in ('s', 'm'):
        c = xcoef(Z[k][i, j], x)
        sg = ''.join('+' if e > 0 else '-' for e in c)
        # even/odd sub-sequences give the two ends: f(1) side ~ sum c_k, f(-1) side ~ sum (-1)^k c_k
        print('  v=%.1f %s signs %s  |even| tail %.1e |odd| tail %.1e' % (v[j], k, sg, np.abs(c[12::2]).max(), np.abs(c[13::2]).max()))
# evaluate s near the axes and its derivatives in x via the spectrum: where is it steep?
i = np.argmin(np.abs(u + 1.1)); j = np.argmin(np.abs(v - 2.75))
c = xcoef(Z['s'][i, j], x)
from numpy.polynomial import chebyshev as Ch
xs = np.linspace(-1, 1, 9)
print('  s(x) at u*, v=2.75:', ' '.join('%.3f' % y for y in Ch.chebval(xs, c)))
print('  s_xx(x)           :', ' '.join('%.1f' % y for y in Ch.chebval(xs, Ch.chebder(c, 2))))

print('(2) (t, sigma) decay of appC_R528_264_40_48 (single element over D*)')
A = np.load(G + 'appC_R528_264_40_48.npz')
for k in NAMES:
    C = A[k]                                  # (41, 49, 16)
    et = np.abs(C).max(axis=(1, 2)); es = np.abs(C).max(axis=(0, 2))
    print('  %s t-envelope: ' % k + ' '.join('%.0e' % e for e in et[::2]))
    print('  %s s-envelope: ' % k + ' '.join('%.0e' % e for e in es[::2]))
