"""RIG-S1: are the per-node quantities stable at x = +-(1 - eps)?  cdb (lvl3b), pointwise geometry (lemmaF, pointx) and the
fields' derivatives (zfields' route) at a few (t, sigma) and x = 1 - eps, -1 + eps, eps = 1e-2 .. 1e-7 (computed)"""
import sys, numpy as np
sys.path.insert(0, '../g0'); sys.path.insert(0, '../g0c')
import sources as S, lemmaF as LF, lvl3b, pointx as PX
Z = np.load('../g0/appC_R528_264_40_48.npz'); ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
tg = np.array([-0.2, 0.95]); sg = np.array([0.3, 0.9])
for sgn in (1, -1):
    rows = []
    for eps in (1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7):
        xg = np.array([sgn * (1 - eps)])
        F, U, V, X = S.approx_from_cheb({k: Z[k] for k in Z.files}, ch, tg, sg, xg, 3)
        cdb = lvl3b.commutator_data_b(F, U, V, X)
        geo = LF.pointwise(F, U, V, X, N=2, full=True); ex = PX.extra(F, U, V, X)
        rows.append((eps, cdb['cs'], cdb['P1'], cdb['P0'], cdb['pitot'], cdb['lamM'], geo['HS'] if 'HS' in geo else ex['HS'], ex['DT'], ex['C1']))
    print('x -> %+d:' % sgn)
    for r in rows:
        print('  eps %.0e  cs %s  P1 %s  P0 %s  pitot %s  lamM %s  HS %s  DT %s  C1 %s' % ((r[0],) + tuple(np.array2string(np.asarray(a), precision=5) for a in r[1:])))
