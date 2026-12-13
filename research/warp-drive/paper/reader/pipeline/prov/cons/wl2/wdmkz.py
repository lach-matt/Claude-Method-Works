"""W-DEC: write the zeta files (wdzeta.make_zeta0 at the given t values, make_zeta1 with the given letter mixes)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, wdzeta as WZ
for a in sys.argv[1:]:
    kind, val = a.split(':')
    if kind == 'z0':
        Z = WZ.make_zeta0(float(val), os.path.join(WZ.OUT, 'zeta0_t%g.npz' % float(val)))
    else:
        Z = WZ.make_zeta1(os.path.join(WZ.OUT, 'zeta1_%s.npz' % val), val)
    print(Z.name, 'vertex values quantiles', np.quantile(Z.Z, [0, .1, .5, .9, 1]).round(4).tolist(),
          'neighbour ratio max (u, v, x):', [float(np.max(np.abs(np.diff(np.log(Z.Z), axis=ax)))) for ax in range(3)], flush=True)
