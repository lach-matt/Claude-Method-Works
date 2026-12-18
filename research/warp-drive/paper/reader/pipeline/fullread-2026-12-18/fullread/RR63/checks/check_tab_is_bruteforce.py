"""RR63: orientation cross-check of the columns p, q, m of sec:tab-is by brute force over every p (numpy float64).

Not evidence for any bound: it confirms, independently of lem:is-reduction, that the least positive p d0 + q d1 - y is
attained at the printed (p, q) and agrees with the printed m to about five figures.  For each p >= 0 the least q >= 0
with p d0 + q d1 > y gives the excess d1 (ceil(t) - t), t = Y - 4p - p delta, Y = y/d1, delta = eps0/d1.
"""
import sys
sys.path.insert(0, '/tmp/claude-0/s/973586964190/scratchpad/fullread/RR63/checks')
import io, contextlib
from fractions import Fraction as F
import numpy as np
from flint import arb, ctx
with contextlib.redirect_stdout(io.StringIO()):
    from check_tab_is import R, C, dec_int, num

ctx.prec = 300
z = arb(1) / 250000
d0a = (arb(562501).sqrt() - 750) / 500
d1a = (((17 + 2 * z - arb(1000001000001).sqrt() / 125000)).sqrt() - 3) / 2
d0 = F(d0a.mid().str(80, radius=False)); d1 = F(d1a.mid().str(80, radius=False))
eps = d0 - 4 * d1
delta = float(eps / d1)
bad = 0; worst = 0.0
for kind, rows in (('real', R), ('nonreal', C)):
    for ln, c in rows:
        if kind == 'real':
            y = 3 - F(dec_int(c[2], 21), 10**21) - F(1, 2 * 10**21)
        else:
            y = 3 - F(dec_int(c[1], 22), 10**22)
        p_pr, q_pr, m_pr = int(c[3]), int(c[4]), float(num(c[5]))
        Y = y / d1
        Yi = Y.numerator // Y.denominator
        Yf = float(Y - Yi)
        P = int(y / d0) + 1
        p = np.arange(P + 1, dtype=np.int64)
        u = Yf - p * delta                  # t = (Yi - 4p) + u
        fl = np.floor(u)
        ex = 1.0 - (u - fl)                  # ceil(t) - t, with t not an integer
        ex[ex == 1.0] = 1.0                  # an integer t would give excess d1 (next q)
        q = (Yi - 4 * p) + fl.astype(np.int64) + 1
        valid = q >= 0
        exd = np.where(valid, ex, np.inf)
        j = int(np.argmin(exd))
        best = exd[j] * float(d1)
        # the p with q = 0 beyond y: excess p d0 - y
        alt = float(P * d0 - y)
        if alt < best:
            jp, jq, best = P, 0, alt
        else:
            jp, jq = j, int(q[j])
        rel = abs(best - m_pr) / m_pr
        worst = max(worst, rel)
        if (jp, jq) != (p_pr, q_pr) or rel > 2e-4:
            bad += 1
            print('DIFF line', ln, kind, c[0], (jp, jq), (p_pr, q_pr), best, m_pr)
print('rows', len(R) + len(C), 'disagreements', bad, 'largest relative difference of m', worst)
