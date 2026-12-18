"""WPE: the D* node in margins.py's node set (tau1 <= u* + 1e-12, tau2 <= v* + 1e-12) and not in V2's exact clip. Exact
Fractions of the binary64 node coordinates; kappa = 1/100 exactly.  usage: nodecheck.py CASE..."""
import sys
from fractions import Fraction as Fr
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/rwpe/w/m')
from wpelib import load
K = Fr(1, 100)
for case in sys.argv[1:]:
    Z = load(case); ust = Fr(str(float(Z['ust'][0]))); vst = Fr(7, 2)
    fl = ex = 0; diff = []
    for u in Z['uu']:
        for v in Z['vv']:
            t1f = u + 0.01 * (v - 0.5); t2f = v + 0.01 * (u + 10)
            inf = (t1f <= float(ust) + 1e-12) and (t2f <= 3.5 + 1e-12)
            U, V = Fr(float(u)), Fr(float(v)); t1 = U + K * (V - Fr(1, 2)); t2 = V + K * (U + 10)
            ine = (t1 <= ust) and (t2 <= vst)
            fl += inf; ex += ine
            if inf != ine: diff.append((float(u), float(v), float(t1 - ust), float(t2 - vst)))
    print(case, 'float-tol nodes', fl, 'exact nodes', ex, 'differ', diff)
