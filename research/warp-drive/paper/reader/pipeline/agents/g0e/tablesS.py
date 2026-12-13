import json, math
from summS import load
from bestS import best
CASES = [(1, '-2.00'), (2, '-2.00'), (1, '-1.10'), (2, '-1.10')]
G0D = {4: dict(Mw=[60.9, 61.3, 77.7, 71.1], f=[-66.3, -66.7, -83.7, -77.0], rho=[-86.8, -89.8, -107.0, -101.8], eta=[-60.7, -61.1, -77.6, -71.0]),
       6: dict(Mw=[92.1, 94.1, 107.3, 103.6], f=[-98.4, -100.3, -114.1, -110.4], rho=[-149.1, -156.2, -170.6, -169.1], eta=[-84.3, -86.0, -96.0, -93.1])}
L = math.log10
for N in (4, 6):
    print('\n=== level', N)
    rows = []
    for i, (seed, us) in enumerate(CASES):
        R = load(seed)
        kf, df = best(R, us, N, 'nat|', 'logf'); km, dm = best(R, us, N, 'nat|', 'logMw')
        ki, di = best(R, us, N, 'natint|', 'logf'); kim, dim = best(R, us, N, 'natint|', 'logMw')
        kg, dg = best(R, us, N, 'G0b|', 'logf')
        rows.append((seed, us, kf, df, km, dm, ki, di, kim, dim, dg))
        print('s%d %s | best f: %s Mw %.1f f %.1f rho %.1f eta %.1f s1 %.1e mu %g sb %s | f_close %.1f f_sw %.1f | min Mw %.1f (sb %s mu %g, f %.1f) | int: Mw %.1f f %.1f f_close %.1f, min Mw %.1f | G0b %.1f f %.1f mu %g' % (
            seed, us, kf, df['logMw'], df['logf'], df['logrho'], df['logeta'], df['s1'], df['mu'], kf.split('|')[1], df['logf_close'], df['logf_sw'],
            dm['logMw'], km.split('|')[1], dm['mu'], dm['logf'], di['logMw'], di['logf'], di['logf_close'], dim['logMw'], dg['logMw'], dg['logf'], dg['mu']))
        print('     vs G0d: Mw %+.1f f %+.1f rho %+.1f eta %+.1f | to G0b-type: Mw %.1f (min-row %.1f) f %.1f (closing-only %.1f; s_* costs %.1f) | intrinsic worth: Mw %.1f (min %.1f) f %.1f, f_close %.1f' % (
            df['logMw'] - G0D[N]['Mw'][i], df['logf'] - G0D[N]['f'][i], df['logrho'] - G0D[N]['rho'][i], df['logeta'] - G0D[N]['eta'][i],
            df['logMw'] - dg['logMw'], dm['logMw'] - dg['logMw'], dg['logf'] - df['logf'], dg['logf'] - df['logf_close'], df['logf_close'] - df['logf'],
            df['logMw'] - di['logMw'], dm['logMw'] - dim['logMw'], di['logf'] - df['logf'], di['logf_close'] - df['logf_close']))
        p = df['pt']
        cnl = L(9 * 2 ** N)
        items = dict(two=L(2), f2=p['f2'] - p['Ob'], word=N / 2 * L(7), cN=L(10 ** p['cN'] + 1) - cnl, q=p['gJ'] - p['top'], CS=p['CS'] - p['CSG'], C1=p['C1'] - p['CS'],
                     rec=p['CP'] - p['C1'], kB=p['B'] - p['CP'], br=p['KK'] - p['B'])
        tot = df['logSF'] + L(8 * 2 ** 0.5) - dg['logMw']
        print('     S_F items (pointwise at u=%.2f v=%.2f): ' % (p['u'], p['v']) + ' '.join('%s %.2f' % kv for kv in items.items()) + ' | sum %.1f vs M_F - G0b %.1f' % (sum(items.values()), tot))
        print('     s_* : log 1/s1 %.1f, lsupC %.1f (weighted %.1f), log S_tot %.1f, k3 %.1e' % (-L(df['s1']), df['lsupC'], df['lsupW'], df['logMw'] - L(8 * 2 ** 0.5), df['k3']))
        if N == 4:
            q = df['parts']
            print('     S_M parts face u=%.2f: e^phi/2 %.2f Om %.2f m %.2f | t1 %.2f = cM1 %.2f + X1 %.2f + Y1 %.2f | t2 %.2f = cM2 %.2f + X2 %.2f + Y2 %.2f | lam %.2f k2 %.2f' % (
                q['u'], q['ephi'], q['Om'], q['m'], q['t1'], q['cM1'], q['X1'], q['Y1'], q['t2'], q['cM2'], q['X2'], q['Y2'], q['lam'], q['k2']))
            qi = di['parts']
            print('     intrinsic S_M parts: m %.2f X1 %.2f Y1 %.2f X2 %.2f Y2 %.2f' % (qi['m'], qi['X1'], qi['Y1'], qi['X2'], qi['Y2']))
            qm = dm['parts']
            print('     min-Mw row S_M: SM %.1f SF %.1f cM1 %.2f t1 %.2f t2 %.2f' % (dm['logSM'], dm['logSF'], qm['cM1'], qm['t1'], qm['t2']))
