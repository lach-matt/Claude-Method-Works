"""WP-AX: node-level sensitivity of WPF's four aleph letters (alphaA, aA1, aA7) to the coupling multipliers (FLOAT).
For each case: log10 of (letter at multiplier / letter at 1), min / median / max over the evaluator's nodes."""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'pb'))
import numpy as np
import wpf as F
from wprov import NodeStub, dump_paths
def letters(st, KM, KA, ac=''):
    N, mu = st.N, st.mu
    A = [[F.I(a * (KA if jj < i else 1.0)) for jj, a in enumerate(row)] for i, row in enumerate(st.A())]
    M = st.M() * KM
    aC = [np.zeros(st.n)] + [i * M for i in range(1, N)] if ac == 'iM' else [a * KM for a in st.aC()]
    al = F.alpha_aleph(N - 1, mu, aC, A)
    a1 = F.family_aleph(mu, M, N - 1, 12 + (N - 3), 43.0, A, alpha_jmu_aleph=al)
    a7 = F.family_aleph(mu, M, N - 1, 12 + 7, 301.0, A, alpha_jmu_aleph=al)
    return {k: np.broadcast_to(np.asarray(v.hi, float), (st.n,)) for k, v in dict(alphaA=al, aA1=a1, aA7=a7).items()}
out = {}
for case in [(1, 'A'), (2, 'A'), (1, 'S'), (2, 'S')]:
    st = NodeStub(dump_paths(*case)[0])
    b = letters(st, 1, 1)
    r = {}
    # which part of alpha leads at the nodes: the diagonal (nu^1/2 a_C) or the off-diagonal sum, per row i
    N, mu = st.N, st.mu; Aw = st.A(); aC = st.aC()
    dia = np.max([math.sqrt(mu) * aC[i] for i in range(1, N)], axis=0)
    off = np.max([sum(mu ** ((i + 1 - jj) / 2) * Aw[i][jj] for jj in range(i)) for i in range(1, N)], axis=0)
    r['diag_over_off'] = [float(np.min(dia / off)), float(np.median(dia / off)), float(np.max(dia / off))]
    for KM, KA, ac in [(2, 1, ''), (1, 2, ''), (10, 1, ''), (1, 10, ''), (10, 10, ''), (1, 1, 'iM'), (2, 2, '')]:
        L = letters(st, KM, KA, ac)
        r['KM%g_KA%g%s' % (KM, KA, ac)] = {k: [float(np.min(np.log10(L[k] / b[k]))), float(np.median(np.log10(L[k] / b[k]))),
                                              float(np.max(np.log10(L[k] / b[k])))] for k in L}
    out['%d%s' % case] = r
    print(case, json.dumps(r), flush=True)
    del st
json.dump(out, open(os.path.join(HERE, 'out', 'sens.json'), 'w'), indent=1)
