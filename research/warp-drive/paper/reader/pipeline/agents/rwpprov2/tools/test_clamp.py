"""R-WP-PROV2: the varpi' clamp in F's EntryAleph._bo_lo (R-WP-F1 m1).  usage: test_clamp.py WDIR
Calls _bo_lo on four cells whose varpi' lower ends are -1.5e-323 (the store's 0 rounded outward), 0, 2 and NaN.
With the clamp: the first equals the second and is finite; the third equals the formula unclamped; the fourth stays NaN.
On a tree without the clamp the first check fails (NaN), which is what it is for."""
import sys, os, math
W = os.path.abspath(sys.argv[1]); os.environ.setdefault('WPF_OUT', os.path.join(W, 'test', 'clamp_out'))
sys.path.insert(0, os.path.join(W, 'cons', 'wpf'))
import numpy as np
import wpfrun as WR


class V:
    def __init__(self, lo):
        self._lo = np.array(lo, float)

    def lo(self, bx=None):
        return self._lo


class Fake:
    pass


me = Fake(); me.prov = {'varpi': V([-1.5e-323, 0.0, 2.0, float('nan')])}
I = dict(_bx=None, dgam_lo=np.array([0.5] * 4), k2p=(None, np.array([3.0] * 4)), k0_lo=np.array([1.0] * 4))
el = (0.7, 1.3, 0, 0)
with np.errstate(invalid='ignore'):
    b = WR.EntryAleph._bo_lo(me, I, el)
k2j = np.maximum(I['k0_lo'], I['k2p'][1])
raw = WR.rdn(I['dgam_lo'][2] ** 2 * (el[0] * np.sqrt(I['k2p'][1][2]) + (el[1] + math.sqrt(2 * 2.0)) * np.sqrt(k2j[2])) ** 2, 16)
res = [('varpi\'_lo = -1.5e-323 gives a finite b_o lower end equal to varpi\'_lo = 0', bool(np.isfinite(b[0]) and b[0] == b[1])),
       ('varpi\'_lo = 2 gives the unclamped formula bit for bit', bool(b[2] == raw)),
       ('varpi\'_lo = NaN stays NaN (fails closed)', bool(np.isnan(b[3])))]
for nm, okv in res:
    print('%-4s %s' % ('ok' if okv else 'FAIL', nm))
print('%d checks, %d failed' % (len(res), sum(not o for _, o in res)))
sys.exit(1 if any(not o for _, o in res) else 0)
