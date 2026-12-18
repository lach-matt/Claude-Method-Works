"""R-WPE: does RateTest.rates_on take the minimum over the EXACT tau-range?  phi.PLRate.rate_min floats its arguments.
Compare alpha_WPE = down((1 - th1) * rate_min(lo, hi)) with the exact (1 - th1) * min over [lo, hi] (Fractions), on the
cells of the R1c cover of a case at a depth, with the R1c rates of that depth.  usage: chk_ratemin.py CASE DEPTH"""
import sys, numpy as np
from fractions import Fraction as Fr
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/rwpe/w/m'); sys.path.insert(0, S + '/rwpe/w/r2'); sys.path.insert(0, S + '/rwpe/w/lib')
from stub import MU_EXACT, USTAR
from wpelib import load
from slabg import Domain, grid_cells, down
from phi import PLRate
sys.path.insert(0, S + '/rwpe/code_fix'); from ratetest import rate_min_exact
case, DEPTH = sys.argv[1], int(sys.argv[2])
Z = load(case); uu, vv = Z['uu'], Z['vv']; t1, t2 = float(Z['t1']), float(Z['t2'])
R = np.load('%s/wpe/r1/phi_%s_c%d.npz' % (S, case, DEPTH)); P = R['pairs']
k = int(np.argmin(np.abs(P[:, 0] - t1) + np.abs(P[:, 1] - t2)))
ao = PLRate(uu, R['tao_%d' % k], -10); ai = PLRate(vv, R['tai_%d' % k], 0.5)
C, _ = grid_cells(Domain(USTAR[case]), uu, vv); ids = list(range(len(C)))
for d in range(DEPTH):
    nxt = []
    for i in ids:
        nxt.extend(C.children(i) if C.splittable(i) else [i])
    ids = nxt
def exact_min(r, lo, hi):
    cand = [r.value(lo), r.value(hi)] + [a for t, a in zip(r.t, r.a) if lo < t < hi]
    return min(cand)
th1, th2 = Fr(t1), Fr(t2)
bad = {'o': 0, 'i': 0}; fixbad = {'o': 0, 'i': 0}; fixdiff = {'o': 0, 'i': 0}; worst = {'o': Fr(0), 'i': Fr(0)}; nonexact = {'o': 0, 'i': 0}; ex = {}
for i in ids:
    for key, r, th, (lo, hi) in (('o', ao, th1, C.t1[i]), ('i', ai, th2, C.t2[i])):
        if Fr(float(lo)) != lo or Fr(float(hi)) != hi:
            nonexact[key] += 1
        a_wpe = down((1 - th) * r.rate_min(lo, hi))                 # what ratetest.rates_on computes
        m_ex = (1 - th) * exact_min(r, lo, hi)                       # the exact (1 - th) min over the exact range
        a_fix = down((1 - th) * rate_min_exact(r, lo, hi))           # code_fix/ratetest.py rates_on
        fixbad[key] += Fr(a_fix) > m_ex; fixdiff[key] += a_fix != a_wpe
        if Fr(a_wpe) > m_ex:
            bad[key] += 1
            rel = (Fr(a_wpe) - m_ex) / m_ex
            if rel > worst[key]:
                worst[key] = rel; ex[key] = (i, float(lo), float(hi), float(m_ex), a_wpe)
print(case, 'depth', DEPTH, 'cells', len(ids), '| tau ends not binary64: o %d, i %d' % (nonexact['o'], nonexact['i']),
      '| alpha_WPE > exact (1-th) min: o %d, i %d' % (bad['o'], bad['i']),
      '| worst rel excess o %.2e i %.2e' % (float(worst['o']), float(worst['i'])), ex)
print('code_fix: alpha_fix > exact: o %d, i %d | alpha_fix != alpha_WPE: o %d, i %d' % (fixbad['o'], fixbad['i'], fixdiff['o'], fixdiff['i']))
