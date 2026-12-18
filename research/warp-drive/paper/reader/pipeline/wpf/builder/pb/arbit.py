"""RIG-COND: arbitrate the nodes where the closed form and the coordinate form disagree in floating point: both formulas
in thin-ball arithmetic (outward rounded) from the same float jets.  Each ball encloses its formula's exact value at
those inputs; the closed form's ball is narrow, the coordinate form's is wide near the axes.
usage: arbit.py val3_s*_*.json ..."""
import sys, json, numpy as np
sys.path.insert(0, '../g0')
import sources as S0
import cells as CL, rnew as RN, rhat as RH, bjet as BJ
from ball import Ball
for fn in sys.argv[1:]:
    V = json.load(open(fn))
    Z = np.load(CL.APP[V['seed']]); Cd = {k: Z[k] for k in Z.files}
    for (rel, u, v, x, ref, new) in V['worst'][:3]:
        ch = CL.CHART
        t = (np.arcsinh((u + 1) / ch.a) - ch.xa) / ch.h - 1; s = (2 * v - ch.va - ch.vb) / (ch.vb - ch.va)
        Ff, U, Vv, X = S0.approx_from_cheb(Cd, ch, np.array([t]), np.array([s]), np.array([x]), 2)
        flt = RN.rnorm_float(Ff, X, U).ravel()[0]
        Fb = {k: BJ.BJet(Ball(Ff[k].c), 2) for k in Ff}
        Sb, _ = RN.rsq(Fb, Ball(X), Ball(U), RN.ArRig)
        lo, hi = np.sqrt(Sb.lower().ravel()[0]), np.sqrt(Sb.upper().ravel()[0])
        up2, lo2 = RH.rnorm(Fb, Ball(X), Ball(U))
        print('%s u %.4f v %.4f x %+.6f: closed float %.12g  ball [%.12g, %.12g] (rel w %.1e) | coord float %.12g  ball [%.6g, %.6g] (rel w %.1e) | closed float in closed ball: %s; coord float in closed ball: %s'
              % (fn, u, v, x, flt, lo, hi, (hi - lo) / flt, ref, lo2.ravel()[0], up2.ravel()[0], (up2.ravel()[0] - lo2.ravel()[0]) / flt, lo <= flt <= hi, lo <= ref <= hi), flush=True)
