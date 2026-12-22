import sys, time, numpy as np
sys.path.insert(0, '../g0')
import sources as S, evalapp as EA, geom as Gm, lemmaF as LF
from jets import Jet
N = int(sys.argv[1]); nt, ns, nx = [int(a) for a in sys.argv[2:5]]
Z = np.load('../g0/appC_R528_264_40_48.npz'); ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
t0 = time.time()
F, U, V, X = S.approx_from_cheb({k: Z[k] for k in Z.files}, ch, EA.nodes(nt), EA.nodes(ns), EA.gauss(nx), N)
t1 = time.time()
Xj = Jet.var(2, X, N)
gj, bj, E2Wj = Gm.metric_jets(F, Xj, N)
t2 = time.time()
print('N', N, 'npts', U.size, 'fields %.1f s metric %.1f s' % (t1 - t0, t2 - t1))
