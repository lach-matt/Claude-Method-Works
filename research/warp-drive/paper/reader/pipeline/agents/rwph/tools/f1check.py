#!/usr/bin/env python3
"""R-WPH: independent check of F1 on COMB27's XSC records. For every rule_th row: the exact excess of
(5/8) s1 K3/(1 - s1) over the recorded x (both as exact binary doubles), the float xa as levelM_dz.py 2507 forms it,
whether xa exceeds the grid double (so that only the 1e-15 tolerance of 2513 admits it) and the reconstruction of s1
as levelM_dz.py 2498-2499 forms it. Also the cap condition s1 <= min(s_b, cK, capv) exactly."""
import json, sys
from fractions import Fraction as Fr
XLF = [0,0.005,0.01,0.02,0.03,0.04,0.05,0.06,0.07,0.08,0.09,0.1,0.12,0.14,0.17,0.2,0.25,0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8,0.85,0.9,0.95]
recs = [('(1,D_A)', 'levelV_s1_4_-2.0_vq_dDK_XSC.json'), ('(2,D*)', 'levelV_s2_4_-1.1_vq_dDK_XSC.json'),
        ('(1,D*)', 'levelV_s1_4_-1.1_vq_dDK_XSC.json'), ('(2,D_A)', 'levelV_s2_4_-2.0_vq_dDK_XSC.json')]
d0 = sys.argv[1]
for tag, fn in recs:
    D = json.load(open(d0 + '/' + fn)); D = D[list(D)[0]]
    for key, v in sorted(D['rule_th'].items()):
        cr = float(key.split('|')[0])
        th, s1, xl, sb = v[5], v[13], v[22], v[9]
        rfd = v[29]; k3, cK, capv = rfd['k3'], rfd['cK'], rfd['capv']
        exact = Fr(5, 8) * Fr(s1) * Fr(k3) / (1 - Fr(s1)) - Fr(xl)
        xa = s1 * k3 * (0.625 / (1 - s1))           # levelM_dz.py 2507 (ZON)
        smax = min(sb, cK, capv)                    # 2494 with P23SB=1
        sx = xl / (0.625 * k3 + xl)                 # 2498 at the recorded grid level
        how = 'cap' if s1 == smax else ('x-level' if s1 == min(smax, sx) else 'other')
        capok = Fr(s1) <= min(Fr(sb), Fr(cK), Fr(capv))
        if exact > 0 or cr == 1.0 and th in (0.875, 0.6875):
            print('%-8s cr %-4g th %-6g s1 %.17g x %-5g k3 %.17g  exact excess %+.3e  float xa-x %+.3e  tol needed %s  s1 from %s  cap ok %s'
                  % (tag, cr, th, s1, xl, k3, float(exact), xa - xl, xa > xl, how, capok))
