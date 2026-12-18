import json, math
from summS import load
from bestS import best
for N in (4, 6):
    for seed, us in ((1, '-2.00'), (2, '-2.00'), (1, '-1.10'), (2, '-1.10')):
        R = load(seed)
        for pref in ('nat|', 'natint|'):
            k, d = best(R, us, N, pref, 'logf')
            p = d['pt']; m = d['mx']
            print('N%d s%d %s %-24s mu %g sb-row: Mw %.1f SF %.1f SM %s | f %.1f close %.1f sw %.1f | lsupC %.1f lsupW %.1f log s1 %.1f conv_s %.1f k3 %.1f' % (
                N, seed, us, k, d['mu'], d['logMw'], d['logSF'], '%.1f' % d['logSM'] if d['logSM'] is not None else '-', d['logf'], d['logf_close'], d['logf_sw'], d['lsupC'], d['lsupW'], math.log10(d['s1']), math.log10(d['conv_s']), math.log10(d['k3'])))
            print('     pt(u=%.2f v=%.2f): ephi %.2f ao %.2f [f0CP %.2f f2gK %.2f] gJ %.2f (7^N/2(cN+1) %.2f, cN %.2f) KK %.2f [A=2CS kA %.2f, B=CP kB %.2f] CP %.2f CS %.2f C1 %.2f k1(mP)sqrt(2M)max %.2f k1mu %.2f kA %.2f kB %.2f f2 %.2f f0 %.2f | CSG %.2f O/sqrt c %.2f' % (
                p['u'], p['v'], p['ephi'], p['ao'], p['f0CP'], p['f2gK'], p['gJ'], p['top'], p['cN'], p['KK'], p['A'], p['B'], p['CP'], p['CS'], p['C1'], p['fmx'], p['k1'], p['kA'], p['kB'], p['f2'], p['f0'], p['CSG'], p['Ob']))
            if d['parts']:
                q = d['parts']
                print('     SM face u=%.2f: ephi %.2f Om %.2f m %.2f | t1 %.2f (cM1 %.2f X1 %.2f Y1 %.2f) t2 %.2f (cM2 %.2f X2 %.2f Y2 %.2f) lam %.2f k2 %.2f' % (
                    q['u'], q['ephi'], q['Om'], q['m'], q['t1'], q['cM1'], q['X1'], q['Y1'], q['t2'], q['cM2'], q['X2'], q['Y2'], q['lam'], q['k2']))
