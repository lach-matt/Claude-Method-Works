"""RIG-S2: the closed-form thresholds, proved in ball arithmetic (python-flint arb, 200 bits).
s_(theta,Theta) = min(th1 inf 2c k'/(c^2+k'^2), th2 inf 2k c/(1+k^2 c^2)) (lem:tl5-hftheta-quasi (c)), c = (1-u^-2)/2,
kappa = kappa' = 1/100; on D^kappa c ranges over [c(u*), c(-10)] (u = -10 and (u*, 1/2) lie in D^kappa), the first
function decreases in c for c > kappa' and the second increases for kappa c < 1, so the infima are the values at
c(-10) and c_* = c(u*) exactly.  c_* kappa_m / 2 likewise.  The parameters are G0x's optimum's (records vB), each
float taken as the exact dyadic it is.  usage: thresholds.py [json_out]"""
import sys, json
from flint import arb, ctx
ctx.prec = 200
K = arb(1) / 100
def c(u): u = arb(u); return (1 - 1 / (u * u)) / 2
def t1(cc): return 2 * cc * K / (cc * cc + K * K)
def t2(cc): return 2 * K * cc / (1 + K * K * cc * cc)
# (level, seed, u*): (th1, th2, s_flat, theta, mu, s1_G0x, xz_G0x, K3_G0x, capv_G0x)
CASES = {
 (4, 1, -2.0): (0.001870858654694431, 0.01, 1e-4, 0.6875, 1e-5, 7.002639089732373e-05, 0.12000000000000002, 2741.631440272971, 7.55594112451805e-05),
 (4, 2, -2.0): (0.0005612575964083293, 0.003, 1e-4, 0.6875, 3e-5, 1.418423501073429e-05, 0.12000000000000001, 13535.962741845364, 2.266782337355415e-05),
 (4, 1, -1.1): (0.004297204377432445, 0.1, 3e-4, 0.75, 1e-6, 0.0001735535883185363, 0.6097134429850607, 5620.005956065394, 0.0001735535883185363),
 (4, 2, -1.1): (0.0012891613132297334, 0.03, 1e-4, 0.8125, 3e-6, 4.920314670342486e-05, 0.8, 26013.316337004268, 5.206607649556089e-05),
 (6, 1, -2.0): (0.005612575964083292, 0.03, 3e-4, 1.0, 1e-5, 0.00022667823373554146, 0.9243972347307107, 6523.344945957137, 0.00022667823373554146),
 (6, 2, -2.0): (0.005612575964083292, 0.03, 3e-4, 1.0, 3e-5, 0.00010682597309457186, 0.9899999999999999, 14826.270632297168, 0.00022667823373554146),
 (6, 1, -1.1): (0.004297204377432445, 0.1, 3e-4, 1.0, 1e-6, 0.00013826605928572713, 0.999, 11558.722392081754, 0.0001735535883185363),
 (6, 2, -1.1): (0.0012891613132297334, 0.03, 1e-4, 1.0, 3e-6, 3.391960133017301e-05, 0.999, 47121.59695955605, 5.206607649556089e-05)}
def up(x): return float(x.upper())    # outward: upper end of the ball
def lo(x): return float(x.lower())
out = {}
for key, (th1, th2, sb, th, mu, s1, xz, k3, capv) in CASES.items():
    N, seed, us = key
    cs, cm = c(us), c(-10)
    a1, a2 = arb(th1) * t1(cm), arb(th2) * t2(cs)
    sth = a1 if a1 < a2 else a2
    assert (a1 < a2) or (a2 < a1), 'overlap: compare at higher precision'
    ck = cs * K / 2
    cap = min([(lo(arb(sb)), 'sflat'), (lo(ck), 'c*km/2'), (lo(sth), 's_thTh')])
    out['%d|%d|%g' % key] = dict(c_star=[lo(cs), up(cs)], term1=[lo(a1), up(a1)], term2=[lo(a2), up(a2)], s_thTh=[lo(sth), up(sth)],
        ckm2=[lo(ck), up(ck)], s_flat=sb, cap_lower=cap[0], cap_by=cap[1], s1_G0x=s1, s1_G0x_admissible_by_cap=bool(s1 <= cap[0]),
        capv_G0x=capv, cap_loss_dec=float((arb(cap[0]) / arb(capv)).log() / arb(10).log()), K3_G0x=k3, xz_G0x=xz,
        s1_8over=float((arb(8) / (8 + 5 * arb(k3))).lower()))
    r = out['%d|%d|%g' % key]
    print('N=%d seed %d u*=%g: c*=%.10f  term1=%.6e term2=%.6e  s_thTh=%.6e  c*km/2=%.6e  s_flat=%g  cap=%.6e (%s)  G0x s1=%.6e %s  capv_G0x=%.6e loss %.4f dec'
          % (N, seed, us, r['c_star'][0], r['term1'][0], r['term2'][0], r['s_thTh'][0], r['ckm2'][0], sb, cap[0], cap[1], s1,
             'ok' if r['s1_G0x_admissible_by_cap'] else 'ABOVE CAP', capv, r['cap_loss_dec']))
if len(sys.argv) > 1: json.dump(out, open(sys.argv[1], 'w'), indent=1)
