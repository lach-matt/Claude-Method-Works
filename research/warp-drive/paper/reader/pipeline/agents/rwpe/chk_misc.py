import sys, numpy as np
from fractions import Fraction as Fr
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/rwpe/w/m'); sys.path.insert(0, S + '/rwpe/w/r2'); sys.path.insert(0, S + '/rwpe/w/lib')
from wpelib import load
from stub import USTAR
from slabg import Domain, grid_cells
for case in ('1A', '2A', '1S', '2S'):
    Z = load(case); uu, vv = Z['uu'], Z['vv']; O2 = Z['O2']; c = Z['c']
    Eo, Ei = Z['Eo4'], Z['Ei4']
    print(case, 'uu[0] %.17g uu[-1] %.17g' % (uu[0], uu[-1]), 'Eo[:,1]==0', bool(np.all(Eo[:, 1] == 0)), 'Ei[:,0]==0', bool(np.all(Ei[:, 0] == 0)),
          'Eo0=Eo2=cO2', float(np.max(np.abs(Eo[:, 0] - c * O2) / (c * O2))), float(np.max(np.abs(Eo[:, 2] - c * O2) / (c * O2))),
          'Ei1=Ei2=O2', float(np.max(np.abs(Ei[:, 1] - O2) / O2)), float(np.max(np.abs(Ei[:, 2] - O2) / O2)),
          'Eo3>0', bool(np.all(Eo[:, 3] > 0)), 'Ei3>0', bool(np.all(Ei[:, 3] > 0)))
    # grid cells: count strip cells, one-ulp column
    C, ext = grid_cells(Domain(USTAR[case]), uu, vv)
    strip = sum(1 for i in range(len(C)) if C.u0[i] >= uu[-1] and C.u1[i] > uu[-1])
    ulpcol = sum(1 for i in range(len(C)) if C.u1[i] <= uu[0])
    print('   cells', len(C), 'strip beyond last u node', strip, 'one-ulp column at u=-10', ulpcol, 'ext', {k: float(v) for k, v in ext.items()})
    # rates: evaluator and R1; monotonicity; rem:tl5-hf-weight conditions for the evaluator's phi(u,v) on D^kappa nodes
    ao, ai = Z['a_o'], Z['a_i']; kap = 0.01
    d = np.diff(ai) / ai[:-1]
    print('   evaluator a_o nondecr', bool(np.all(np.diff(ao) >= 0)), 'a_i worst step %.3f' % d.min(), 'at v %.3f->%.3f' % (vv[np.argmin(d)], vv[np.argmin(d) + 1]),
          'a_i max %.3f at v %.3f, a_i(v*) %.3f, a_o max %.2f' % (ai.max(), vv[np.argmax(ai)], ai[-1], ao.max()))
    U, V = np.meshgrid(uu, vv, indexing='ij'); t1 = U + kap * (V - .5); t2 = V + kap * (U + 10)
    ins = (t1 <= float(USTAR[case]) + 1e-12) & (t2 <= 3.5 + 1e-12)
    A = np.repeat(ao[:, None], len(vv), 1); B = np.repeat(ai[None, :], len(uu), 0)
    g1 = (A - kap * B); g2 = (B - kap * A)
    print('   rem:tl5-hf-weight on D^kappa nodes: min (a_o(u) - kap a_i(v)) %.4f, min (a_i(v) - kap a_o(u)) %.4f; on the rectangle %.4f %.4f' % (
        g1[ins].min(), g2[ins].min(), g1.min(), g2.min()))
    r1 = np.load(S + '/wpe/r1/phi_%s_t.npz' % case); P = r1['pairs']; k = int(np.argmin(np.abs(P[:, 0] - Z['t1']) + np.abs(P[:, 1] - Z['t2'])))
    ro, ri = r1['tao_%d' % k], r1['tai_%d' % k]; d = np.diff(ri) / ri[:-1]
    print('   R1 a_o nondecr', bool(np.all(np.diff(ro) >= 0)), 'R1 a_i worst step %.3f' % d.min(), 'R1 a_o max %.2f, a_i max %.3f, a_i(v*) %.3f' % (ro.max(), ri.max(), ri[-1]))
