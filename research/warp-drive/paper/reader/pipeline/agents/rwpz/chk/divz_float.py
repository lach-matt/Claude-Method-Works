"""WP-Z div Z check (a), FLOAT: at R-WP-CPL's five xterm points, the covariant divergence of Z = zb e3 + z e4 computed
from the Christoffels (d_mu Z^mu + Gamma^mu_(mu nu) Z^nu, g0's metric jets) against the remark's formula (lemmaF's divL,
divLb, which use log(Omega^2 R^3)), for the (u, v) weights on the seed radius and, as the negative control, WP-CPL's
weights on the approximant's R; also B_3_3 with and without b d_x zb for both."""
import sys, os, json
import numpy as np
CODE = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpz/run/code'
sys.path.insert(0, CODE)
import bfloat as BF
PTS = [('1A', (-0.03, -0.27, -0.9)), ('1A', (-0.300516, 0.232, -0.5)), ('1S', (0.744248, 0.417567, -0.5)),
       ('2A', (-0.819645, -0.248, -0.5)), ('2S', (-0.661715, 0.621, -0.5))]
out = []
for case, p in PTS:
    g = BF.geometry(int(case[0]), [p])[0]
    par = BF.par_of(case)
    row = dict(case=case, pt=p, R=g['R'], Rs=g['Rs'], Rx=g['Rx'], Rsx=g['Rsx'])
    for w in ('seed', 'approx'):
        rem, cov, xt = BF.divz(g, par, w)
        Bx, _ = BF.blocks(g, par, xterm=True, weights=w)
        B0, _ = BF.blocks(g, par, xterm=False, weights=w)
        row[w] = dict(rem=rem, cov=cov, xterm=xt, cov_minus_rem=cov - rem, resid=cov - rem - xt,
                      rel=(cov - rem) / max(abs(cov), 1e-300), B33=Bx[3, 3], B33_rem=B0[3, 3], dB33=Bx[3, 3] - B0[3, 3],
                      dB33_rel=(Bx[3, 3] - B0[3, 3]) / abs(Bx[3, 3]))
    out.append(row)
    s, a = row['seed'], row['approx']
    print('%s %-28s seed: cov-rem %+.3e (rel %+.2e) | approx: cov-rem %+.3e = b dx zb %+.3e (resid %+.1e), dB33 %+.3e rel %+.3e'
          % (case, p, s['cov_minus_rem'], s['rel'], a['cov_minus_rem'], a['xterm'], a['resid'], a['dB33'], a['dB33_rel']))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'divz_float.json'), 'w'), indent=1, default=float)
