"""P-RES2: the v1 / v5 diagnostic chunks (g5diag/): per chunk and assembly, log10 of the largest over its nodes of G_k
(k = 0..4) per variant at the case's small mu, of the root over the words (v4w, v5w), and of max_(|J|<=3) G_J(1)."""
import glob, numpy as np
np.seterr(all='ignore')
for f in sorted(glob.glob('g5diag/*.npz')):
    Z = np.load(f, allow_pickle=True); print(f, 'u', Z['U'][0], 'v', Z['V'])
    for r in Z['res']:
        msk = np.asarray(r['mask'], bool)
        if not msk.any(): continue
        if r['mu'] == 1.0:
            print('  ', r['chart'], r['el'], 'mu 1  max_(k<=3) G(1):', ' '.join('%s %.3f' % (v, np.log10(np.nanmax(r[v + '_Gmax'][:4][:, msk]))) for v in ('v0', 'v1', 'v2', 'v3', 'v4', 'v5')))
        else:
            for v in ('v0', 'v1', 'v2', 'v3', 'v4', 'v5'):
                print('  ', r['chart'], r['el'], 'mu %g' % r['mu'], v, np.round(np.log10(np.nanmax(r[v + '_Gq'][:, msk], axis=1)), 3))
            for v in ('v4', 'v5'):
                print('  ', r['chart'], r['el'], 'mu %g' % r['mu'], v + 'w', np.round(np.log10(np.nanmax(r[v + '_Gw'][:, msk], axis=1)), 3))
