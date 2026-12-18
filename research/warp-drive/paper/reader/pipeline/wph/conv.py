#!/usr/bin/env python3
"""COMB27 XSC record -> WPH/1 case files (one per case and c_r), every input FLOAT, read from the record's rows.

A record row (levelM_dz.py 2596-2599) is
  0 mm  1 log10 f  2 log10 rho  3 by  4 log10 eta0  5 theta  6 vartheta1  7 vartheta2  8 r  9 s_b  10 mu  11 sp
  12 (lclose - leps_s)/LN  13 s1  14 eta  15 rt1  16 rt2  17 rt3 (log10)  18 log10(c_r cvr)  19 log10(eMc eta0)
  20 log10(0.5 eps_cl/conv_s)  21 xa  22 xl  23 log10(8 sqrt2 S_F)  24 log10 S_M  25 s_  26 log10 qm  27 log10 tb
  28 cacheQ  29 rfd {route, cK, capv, k3, lsupW (log10 W), ...}.
Reconstruction (float, as the evaluator computes; LN = ln 10):
  S_F = exp(f23 LN - ln(8 sqrt2)), S_M = exp(f24 LN), W = exp(lsupW LN),
  C_f = conv_s = exp(ln 0.5 + lclose - f20 LN) with lclose recomputed in float as at levelM_dz.py 2570-2571,
  C_rho_eps = cvr = exp(f18 LN)/c_r, c_epsM = exp(f19 LN)/exp(f4 LN), R_rho + r_Mrho = (r/2)/exp(f16 LN),
  s_rho = L_rho/4 = (s1/exp(f17 LN))/4, eta0 = exp(f4 LN) (T5 given: the record carries no R_0, r_M0, L_eta).
Usage: conv.py RECORD.json OUTDIR TAG
"""
import json, math, os, sys

LN = math.log(10)
SQ2 = math.sqrt(2)


def logadd(a, b):                                      # levelM_dz.py 198 (read): log(e^a + e^b)
    m = max(a, b)
    return m + math.log1p(math.exp(-abs(a - b)))


def row_case(key, v, cr):
    rfd = v[29]
    t1, t2, r, s1, sp = v[6], v[7], v[8], v[13], v[11]
    lSF = v[23] * LN - math.log(8 * SQ2)
    lSM = v[24] * LN
    eta_ = 1 - max(t1, t2) - r
    Kc_ = 4 * eta_ ** -1.5 * (1 + eta_ ** -0.5)
    lclose = math.log(0.1 / Kc_) - logadd(lSF, lSM)
    conv_s = math.exp(math.log(0.5) + lclose - v[20] * LN)
    q = dict(
        id='th%s' % v[5], record=dict(key=key, fields=[x if not isinstance(x, (dict, list)) else None for x in v[:28]]),
        theta=v[5], mu=v[10], vartheta1=t1, vartheta2=t2, s_flat=v[9], r=r, sp=sp, c_r=cr, x_z=v[22], s1=s1,
        cK=rfd['cK'], s_theta=rfd['capv'], K3=rfd['k3'],
        S_F=math.exp(lSF), S_M=math.exp(lSM), W=math.exp(rfd['lsupW'] * LN), C_f=conv_s,
        C_rho_eps=math.exp(v[18] * LN) / cr, c_epsM=math.exp(v[19] * LN) / math.exp(v[4] * LN),
        R_rho=(r / 2) / math.exp(v[16] * LN), r_Mrho=0.0, s_rho=(s1 / math.exp(v[17] * LN)) / 4,
        eta0=math.exp(v[4] * LN), T5='given')
    return q


def main(rec, outdir, tag):
    d = json.load(open(rec))
    k0 = list(d)[0]
    D = d[k0]
    os.makedirs(outdir, exist_ok=True)
    made = []
    for cr in (1.0, 0.1):
        rows = []
        for key, v in D['rule_th'].items():
            if abs(float(key.split('|')[0]) - cr) > 1e-12:
                continue
            assert v[29]['route'] == 's'
            rows.append(row_case(key, v, cr))
        case = dict(schema='WPH/1', case=dict(tag=tag, u_star=k0, c_r=cr), default_label='FLOAT', T5='given',
                    allow_cr=(cr != 1.0), pick='rule',
                    source='COMB27 record %s, rule_th rows with c_r = %g (read; every input FLOAT)' % (os.path.basename(rec), cr),
                    rows=rows)
        fn = os.path.join(outdir, '%s_cr%g.json' % (tag, cr))
        json.dump(case, open(fn, 'w'), indent=1)
        made.append(fn)
    print(' '.join(made))


if __name__ == '__main__':
    main(*sys.argv[1:4])
