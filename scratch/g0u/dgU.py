"""the operative-point comparison: python3 dgU.py NEWTAG REFTAG [N] -- from the dg arrays (dgU_*.npz) of two dg runs at the same (mu, pair,
x): at the operative point of each (the theta-weighted sup of the entries of s_*'s term) and over all points, the falls (log10 new/ref) of
C_1^(u,a)(Gamma B) = K^u G, the one-word C_1, C_1(Gamma), C_1(W_2), C_S^f, C_S^h, C_P^0 and the entry; upsilon and omega there (computed)."""
import numpy as np, glob, sys, math
CASES = [(1, '-2.00', 's1 D_A'), (2, '-2.00', 's2 D_A'), (1, '-1.10', 's1 D*'), (2, '-1.10', 's2 D*')]
nt, rt = sys.argv[1], sys.argv[2]; NS = [int(sys.argv[3])] if len(sys.argv) > 3 else [6, 4]
L = lambda a: math.log10(a)
for N in NS:
    for s, u, nm in CASES:
        fa = glob.glob('dgU_s%d_%d_%s%s_*.npz' % (s, N, u, nt)); fb = glob.glob('dgU_s%d_%d_%s%s_*.npz' % (s, N, u, rt))
        if not fa or not fb: print('L%d %s missing' % (N, nm)); continue
        A = dict(np.load(fa[0])); R = dict(np.load(fb[0]))
        same = abs(A['mu'][0] - R['mu'][0]) < 1e-15 and abs(A['x'][0] - R['x'][0]) < 1e-12 and np.allclose(A['pair'], R['pair'])
        q = {}
        for D in (A, R):
            D['C1u'] = D['K'] * D['G']
            if N >= 6: D['entry'] = D['ent2']
            else: D['entry'] = D['ent2']
            D['wmax'] = np.log(np.maximum.reduce([D['ent0'], D['ent1'], D['ent2']])) + D['lef']
        print('L%d %s: new mu %g pair %s x %g | ref mu %g pair %s x %g | same params %s' % (N, nm, A['mu'][0], A['pair'].tolist(), A['x'][0], R['mu'][0], R['pair'].tolist(), R['x'][0], same))
        ipA, ipR = int(A['ip'][0]), int(R['ip'][0])
        keys = ['C1u', 'C1_1', 'C1_7'] + (['C1_49'] if N >= 6 else []) + ['CSh', 'CSf', 'CP0', 'entry']
        if same:
            for lab, ip in (('ref op point', ipR), ('new op point', ipA)):
                print('   at the %s (%d%s): ' % (lab, ip, ', the same point' if ipA == ipR else '') + ' '.join('%s %+.4f' % (k, L(A[k][ip] / R[k][ip])) for k in keys) +
                      ' | ups %.3g -> %.3g om %.3f -> %.3f' % (R['ups'][ip], A['ups'][ip], R['om'][ip], A['om'][ip]))
            print('   sup over the points: ' + ' '.join('%s %+.4f' % (k, L(A[k].max() / R[k].max())) for k in keys))
            print('   pointwise C1u fall: min %+.4f med %+.4f max %+.4f' % tuple(float(f(np.log10(A['C1u'] / R['C1u']))) for f in (np.max, np.median, np.min)))
            print('   pointwise largest log10 new/ref (containment: <= 0): ' + ' '.join('%s %+.2e' % (k, float(np.max(np.log10(A[k] / R[k])))) for k in keys))
            fx = A['fxl'][0]
            print('   theta-weighted sups (log10): ref C_P0 %.3f C_1 %.3f entry %.3f | new %.3f %.3f %.3f' % tuple(
                [float(((np.log(D[k]) + D['lef']).max() + fx) / math.log(10)) for D in (R, A) for k in ('ent0', 'ent1', 'ent2')]))
        else:
            for lab, D in (('ref', R), ('new', A)):
                ip = int(D['ip'][0]); fx = D['fxl'][0]
                print('   %s op point %d: ups %.3g om %.3f | weighted sups C_P0 %.3f C_1 %.3f entry %.3f' % (lab, ip, D['ups'][ip], D['om'][ip],
                      *[float(((np.log(D[k]) + D['lef']).max() + fx) / math.log(10)) for k in ('ent0', 'ent1', 'ent2')]))
