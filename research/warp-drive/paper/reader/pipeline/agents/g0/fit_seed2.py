import numpy as np
import fitD as FD, fitD2 as F2
f132, f264, f528, f24 = [FD.load('runs/d2_%s.npz' % n) for n in ('M16_132', 'M16_264', 'M16_528', 'M24_264')]
u, v = f264['u'], f264['v']
for name, (ulo, uhi, vlo, vhi) in {'u<=-2': (-10, -2, .5, 3.5), '[-2,-1.3]': (-2, -1.3, .5, 3.5), '[-1.3,-1.1],v<=2': (-1.3, -1.1, .5, 2.0), '[-1.3,-1.1],v>=2': (-1.3, -1.1, 2.0, 3.5)}.items():
    iu = (u >= ulo-1e-9) & (u <= uhi+1e-9); jv = (v >= vlo-1e-9) & (v <= vhi+1e-9)
    s = []
    for k in ('R', 'm', 'n', 'W', 's'):
        dn = np.abs(f528[k][::2, ::2] - f264[k])[np.ix_(iu, jv)].max(); dc = np.abs(f264[k][::2, ::2] - f132[k])[np.ix_(iu[::2], jv[::2])].max()
        s.append('%s %.1e/%.1e (%.1f)' % (k, dn, dc, dc / max(dn, 1e-300)))
    print('seed 2', name, ' 528-264 / 264-132 (ratio):', '; '.join(s))
from numpy.polynomial import chebyshev as Ch
x16, x24 = f264['x'], f24['x']
T16 = np.cos(np.outer(np.arange(16), np.arccos(x16)))
for k in ('R', 'm', 'n', 'W', 's'):
    C16 = f264[k] @ np.linalg.inv(T16.T).T
    val = Ch.chebval(x24, np.moveaxis(C16, 2, 0))
    iu = u <= -1.1 + 1e-9; jv = (v >= .5) & (v <= 3.5)
    print('seed 2 M24 - M16 %s on D*: %.1e; max |%s| %.2e' % (k, np.abs(val - f24[k])[np.ix_(iu, jv)].max(), k, np.abs(f264[k][np.ix_(iu, jv)]).max()))
C, ch = F2.fit2(FD.richardson(f528, f264), 40, 48)
np.savez('appC2_R528_264_40_48.npz', **C)
C, ch = F2.fit2(f528, 40, 48)
np.savez('appC2_F528_40_48.npz', **C)
print('written')
