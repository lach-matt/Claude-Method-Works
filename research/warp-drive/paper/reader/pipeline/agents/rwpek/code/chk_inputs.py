"""WPE-K: the sign facts Lemma 2 uses, on every case's grid (FLOAT data, exact comparisons): every coupling input (mv, P0-P3,
Q11, sqrt(c) O2^1.5) >= 0, the off-diagonal entries of B4 >= 0, Eo4, Ei4 >= 0.  Multilinear interpolation keeps these signs
on every cell (a convex combination of the corners).  usage: chk_inputs.py CASE..."""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpek/code')
from wk import *
bad = 0
for case in sys.argv[1:]:
    Z = load(case); N = Z['C'].shape[0] - 1
    fam = {'mv': [Z['mv_%d' % m] for m in range(N)], 'P0-P3': [Z['P%d_%d' % (j, m)] for m in range(N) for j in range(4)],
           'Q11': [Z['Q11_%d' % m] for m in range(N)], 'sqcO3': [np.sqrt(Z['c']) * Z['O2'] ** 1.5],
           'B4 offdiag': [Z['B4'][:, k, l] for k in range(4) for l in range(4) if k != l], 'Eo4': [Z['Eo4']], 'Ei4': [Z['Ei4']],
           'B4 diag': [Z['B4'][:, k, k] for k in range(4)]}
    out = []
    for f, L in fam.items():
        mn = min(float(np.min(x)) for x in L); out.append('%s %.3g' % (f, mn))
        if f != 'B4 diag' and not mn >= 0:
            bad += 1
    print(case, 'N', N, 'min:', ' | '.join(out), flush=True)
print('sign facts', 'PASS' if bad == 0 else 'FAIL (%d)' % bad)
