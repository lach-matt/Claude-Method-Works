"""diagnostic (FLOAT, not a bound): R2's lambda on a test run's cells with groups of our assembled ends raised to the stub's
cell values (WPE-K's GridFloatProvider) where the stub's are larger: which group carries the difference between our
lambda and the stub's.   swap.py RUN [S]"""
import os, sys, json
from fractions import Fraction as Fr
import numpy as np
sys.dont_write_bytecode = True
CODE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code'))
sys.path.insert(0, CODE)
sys.path.insert(1, os.path.join(CODE, 'prov0'))
import e2, e2prov

run = os.path.abspath(sys.argv[1]); s = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
cfg = json.load(open(os.path.join(run, 'config.json')))
A = dict(np.load(os.path.join(run, 'L00', 'assembled.npz')))
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpek')
slabg, ratetest, _ = e2.r2_modules()
import wk, adapters
Z = wk.load('1A'); d = np.load(cfg['cover'])
P, _ = wk.provider('1A', rates=(np.asarray(d['ko'], float), np.asarray(d['ao'], float), np.asarray(d['ki'], float),
                                 np.asarray(d['ai'], float)), Z=Z)
ratetest.set_kappa(Fr(1, 100), Fr(1, 100))
Ts = ratetest.RateTest(P, Z['C'].shape[0] - 1, wk.MU_EXACT['1A'], Fr(float(Z['t1'])), Fr(float(Z['t2'])), wk.USTAR['1A'])
Cs = slabg.Cells(Ts.dom)
ids = [Cs.add(float(a), float(b), float(c), float(dd), int(dp)) for (a, b, c, dd), dp in zip(A['cellbox'], A['depth'])]
alias = adapters.wpe_fb_alias()
stub = {}
for nm in e2.R2_UP + e2.R2_LO:
    src, f = (alias[nm] if nm not in P.names() and nm in alias else (nm, 1.0))
    iv = P.cell(src, Cs, ids)
    v = (np.asarray(iv.hi, float).max(axis=-1) if nm in e2.R2_UP else np.asarray(iv.lo, float).min(axis=-1)) * f
    stub[nm] = v[:, None]                           # one value per cell, applied to every x piece


def lam(B):
    prov = e2prov.E2Provider(B, cfg['cover'], e2.R2_UP, e2.R2_LO)
    T = ratetest.RateTest(prov, e2prov.NORD, e2prov.MU, e2prov.TH1, Fr(3, 100), e2prov.USTAR)
    C = slabg.Cells(T.dom)
    ii = [C.add(float(a), float(b), float(c), float(dd), int(dp)) for (a, b, c, dd), dp in zip(A['cellbox'], A['depth'])]
    return [float(x) for x in T.test(C, ii, scale=float(cfg['scale']) * s)['lam']]


groups = dict(B=[n for n in e2.R2_UP if n.startswith('B_')], H=[n for n in e2.R2_UP if n.startswith('H_')],
              M=[n for n in e2.R2_UP if n.startswith('M_')], F=[n for n in e2.R2_UP if n.startswith('F_')],
              sqcO3=['sqcO3'], E=list(e2.R2_LO))
out = {'ours': lam(A)}
for g, names in groups.items():
    B = dict(A)
    for nm in names:
        B[nm] = np.maximum(A[nm], stub[nm]) if nm in e2.R2_UP else np.minimum(A[nm], np.maximum(stub[nm], 0.0))
    out['raised_' + g] = lam(B)
Ball = dict(A)
for nm in e2.R2_UP:
    Ball[nm] = np.maximum(A[nm], stub[nm])
for nm in e2.R2_LO:
    Ball[nm] = np.minimum(A[nm], np.maximum(stub[nm], 0.0))
out['raised_all'] = lam(Ball)
for k, v in out.items():
    print('%-14s %s' % (k, ' '.join('%.6f' % x for x in v)))
e2.atomic_json(os.path.join(run, 'L00', 'swap_s%g.json' % s), dict(s=s, lam=out, note='FLOAT diagnostic, not a bound'))
