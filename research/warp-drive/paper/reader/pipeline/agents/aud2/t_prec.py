"""RIG-AUD2: flint's global precision.  cells.py sets ctx.prec = 300 at import; rnew._kball sets 200 on its first call and
leaves it there, so every later remat runs at 200 bits.  Compare remat at both precisions, bit for bit, on the
pilot's interval widths (2^-7 cells), and check that the 200-bit radius still covers the 300-bit midpoint difference.
Usage: python3 t_prec.py CODEDIR"""
import sys, os
CODE = os.path.abspath(sys.argv[1]); sys.path.insert(0, os.path.join(CODE, '..', 'g0')); sys.path.insert(0, CODE)
import numpy as np
from flint import ctx
import cells as CL, rnew as RN
print('after import cells: prec', ctx.prec)
RN.ArRig.SQ(3)
print('after one rnew constant (ArRig.SQ(3)): prec', ctx.prec)
rng = np.random.default_rng(3); diffs = 0; tot = 0; cover = True
for t in range(40):
    lo = float(rng.uniform(-1, 1)); hi = lo + 2.0 ** -7
    ctx.prec = 300; A = CL.remat(lo, hi, 12, 9)
    ctx.prec = 200; B = CL.remat(lo, hi, 12, 9)
    diffs += int(np.sum(A.mid != B.mid) + np.sum(A.rad != B.rad)); tot += 2 * A.mid.size
    cover &= bool(np.all(np.abs(A.mid - B.mid) <= A.rad + B.rad))
print('remat entries differing between 300 and 200 bits: %d of %d; balls overlap everywhere: %s' % (diffs, tot, cover))
