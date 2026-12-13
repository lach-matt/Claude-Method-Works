import math
from sumT import load, best, CASES
L = math.log10
for N in (4, 6):
    for seed, us in CASES:
        R, K = load(seed)
        for v in ('E|b|-|', 'E|a|-|'):
            k, d = best(R, us, N, v)
            p = d['pt']
            if not p:
                # pt stored only for rows of E with hyp '' / nw: take the same (sb, mu) row
                continue
            g = best(R, us, N, 'G0b|')[1]
            cnl = L(9 * 2 ** N)
            items = dict(two=L(2), f2=p['f2'] - p['Ob'], word=N / 2 * L(7), cN=L(10 ** p['cN'] + 1) - cnl, q=p['gJ'] - p['top'], CS=p['CS'] - p['CSG'],
                         C1=p['C1'] - p['CS'], rec=p['CP'] - p['C1'], kB=p['B'] - p['CP'], br=p['KK'] - p['B'])
            print('N%d s%d %s %-22s Mw %.1f SF %.1f SM %s f %.1f | log s1 %.1f lsupW %.1f lclose %.1f leps_s %.1f conv_s %.1f | M_F-G0b %.1f items %s sum %.1f' % (
                N, seed, us, k, d['logMw'], d['logSF'], '%.1f' % d['logSM'] if d['logSM'] is not None else '-', d['logf'], L(d['s1']), d['lsupW'], d['lclose'], d['leps_s'], L(d['conv_s']),
                d['logSF'] + L(8 * 2 ** 0.5) - g['logMw'], ' '.join('%s %.2f' % kv for kv in items.items()), sum(items.values())))
            print('     pt u=%.2f v=%.2f: ephi %.2f ao %.2f [f0CP %.2f f2gK %.2f] gJ %.2f cN %.2f KK %.2f [A %.2f B %.2f] CP %.2f CS %.2f C1 %.2f k1 %.2f k1P %.2f kB %.2f f2 %.2f CSG %.2f' % (
                p['u'], p['v'], p['ephi'], p['ao'], p['f0CP'], p['f2gK'], p['gJ'], p['cN'], p['KK'], p['A'], p['B'], p['CP'], p['CS'], p['C1'], p['k1'], p['k1P'], p['kB'], p['f2'], p['CSG']))
            if 'SM' in p:
                q = p['SM']
                print('     SM u=%.2f: ephi %.2f Om %.2f m %.2f cM1 %.2f X1 %.2f Y1 %.2f X2 %.2f Y2 %.2f lam %.2f k2 %.2f px3 %.2f t3 %.2f' % (
                    q['u'], q['ephi'], q['Om'], q['m'], q['cM1'], q['X1'], q['Y1'], q['X2'], q['Y2'], q['lam'], q['k2'], q['px3'], q['t3']))
