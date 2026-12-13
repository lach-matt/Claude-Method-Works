"""diagnostic: our assembled F_m_k ends (max over x pieces) against the stub's FD/FY through adapters.wpe_fb_alias (FLOAT)"""
import os, sys, json
from fractions import Fraction as Fr
import numpy as np
sys.dont_write_bytecode = True
CODE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code'))
sys.path.insert(0, CODE); sys.path.insert(1, os.path.join(CODE, 'prov0'))
import e2
run = os.path.abspath(sys.argv[1]); cfg = json.load(open(os.path.join(run, 'config.json')))
A = dict(np.load(os.path.join(run, 'L00', 'assembled.npz')))
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpek')
slabg, ratetest, _ = e2.r2_modules()
import wk, adapters
Z = wk.load('1A'); P, _ = wk.provider('1A', Z=Z)
ratetest.set_kappa(Fr(1, 100), Fr(1, 100))
T = ratetest.RateTest(P, Z['C'].shape[0] - 1, wk.MU_EXACT['1A'], Fr(float(Z['t1'])), Fr(float(Z['t2'])), wk.USTAR['1A'])
C = slabg.Cells(T.dom)
ids = [C.add(float(a), float(b), float(c), float(dd), int(dp)) for (a, b, c, dd), dp in zip(A['cellbox'], A['depth'])]
al = adapters.wpe_fb_alias()
for nm in [n for n in e2.R2_UP if n.startswith('F_')]:
    src, f = al[nm]; iv = P.cell(src, C, ids)
    st = np.asarray(iv.hi, float)[0] * f; ours = A[nm][0]
    print('%-6s ours max %-12.6g stub max %-12.6g  ours/stub %.4f   pieces where stub > ours: %d of 16 (stub per node vs ours per piece, nodes %d)' % (
        nm, ours.max(), st.max(), ours.max() / st.max(), int(np.sum(st.max() > ours)), st.size))
