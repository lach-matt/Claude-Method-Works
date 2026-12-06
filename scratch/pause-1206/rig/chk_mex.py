"""RIG-S1: mexact's m = 0 terms (torus) on one G0w-grid chunk against G0c's exactm (three phases)"""
import glob, numpy as np
E = np.load('../g0c/exactm_s1.npz')
for fn in sorted(glob.glob('mexchk/s1_grid_c*.npz')):
    Z = np.load(fn); it, js = int(Z['it']), Z['js']
    sl = lambda a: a.reshape(48, 37, 15)[it, js].ravel()
    for k, ke in (('Mf', 'mfull'), ('Mp', 'mp'), ('Mm', 'mm'), ('Mpar', 'mpar'), ('H', 'pi11')):
        r = np.log10(Z[k][0] / sl(E[ke]))
        print('%s m=0 %-5s vs exactm %-6s: log10 ratio min %+.4f median %+.4f max %+.4f' % (fn, k, ke, r.min(), np.median(r), r.max()))
    for k in ('Mf', 'Mp', 'Mm', 'Mpar', 'Mpr', 'H', 'Hpr'):
        print('   %-5s max per order m = 0..3: %s' % (k, np.round(Z[k].max(axis=1), 3)))
    print('   timing words %.0f s, families %.0f s' % tuple(Z['t']))
