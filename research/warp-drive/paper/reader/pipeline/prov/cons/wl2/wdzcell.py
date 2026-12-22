#!/usr/bin/env python3
"""W-L2 (FLOAT diagnostic, no bound): where zeta1 sits against the cell optimum.  On every cover cell the n = 7 and n = 1
brackets are A + C + B (bracket_C1 without its v0^6 R^-3): A = u1_up X (u1_up = PORT-B's rule times zhi), C = 6 |D d_gam| X,
B = u1inv_up min(b_o, b_Pi) (u1inv_up with 1/zlo).  Scaling zeta1 by c gives c A + C + B / c, least at c* = (B/A)^1/2.
Prints the quantiles of c* and of the bracket's possible fall (A + B + C)/(2 (A B)^1/2 + C) over all cover cells and over
the O2 cells (tau1 >= u* - 0.15, where W sits), for each zeta1 file given.
usage: wdzcell.py LEAF ZETA1FILE..."""
import os, sys, json, math, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'pb'))
import numpy as np
import wpfrun as WR, wdproved as WP, wdself4 as S4

leaf = sys.argv[1]; out = {}
c0 = time.process_time()
for zf in sys.argv[2:]:
    E = S4.load(dict(S4.SW0, SEL1='same', LEAF=leaf, ZETA1=zf))
    I = E.Iface; mu = E.mu_up
    e1, e7 = E._ells(I); kL = I['kdirL']
    u1, u1i = E._u1(I, kL, E.su2)
    X = (np.sqrt(mu * I['k2p'][0]) + np.sqrt(I['varpi'] * I['k2j'])) ** 2
    hitm = np.isfinite(WP.o2_contain(*E.o2src, E.cover)['zp'])
    r = {}
    for n_, ee in (('n7', e7), ('n1', e1)):
        lD, lJ, lDd, lJd = ee
        lJp = lJ + np.sqrt(2 * I['varpi']); lJdp = lJd + I['dgam'] * np.sqrt(2 * I['varpi'])
        bo = I['dgam'] ** 2 * (lD * np.sqrt(I['k2p'][0]) + lJp * np.sqrt(I['k2j'])) ** 2
        bP = (np.sqrt(kL[0]) + lDd * np.sqrt(I['k2p'][0]) + lJdp * np.sqrt(I['k2j'])) ** 2
        A = u1 * X; B = u1i * np.minimum(bo, bP); C = 6 * I['Ddg'] * X
        ok = np.isfinite(A) & np.isfinite(B) & (A > 0) & (B > 0)
        cs = np.sqrt(B / A); fall = np.log10((A + B + C) / (2 * np.sqrt(A * B) + C))
        q = lambda a: [float(x) for x in np.quantile(a, [0.05, 0.25, 0.5, 0.75, 0.95])]
        r[n_] = dict(cstar_all=q(cs[ok]), cstar_o2=q(cs[ok & hitm]), fall_dec_all=q(fall[ok]), fall_dec_o2=q(fall[ok & hitm]),
                     C_share_o2=q((C / (A + B + C))[ok & hitm]))
    out[zf] = r
    print(zf, json.dumps(r), flush=True)
    del E
out['cpu_s'] = time.process_time() - c0; out['VmHWM_MB'] = WR.vmhwm_mb()
json.dump(out, open(os.path.join(WR.OUT, 'wdzcell_%s.json' % leaf), 'w'), indent=1)
print('cpu %.0f s VmHWM %.0f MB' % (out['cpu_s'], out['VmHWM_MB']))
