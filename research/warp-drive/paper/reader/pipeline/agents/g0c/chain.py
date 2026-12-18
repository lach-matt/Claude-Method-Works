"""G0c: the replacement chain from G0b's level-3 figure to P-HF's level-6 figure (computed figures; the order of the
replacements is a bookkeeping choice, stated in the report)."""
import json, math, glob
from summarize import G0B, LOGB, fix
def J(fn, ust):
    return fix(json.load(open(fn))['%.2f' % float(ust)])['levels']
def bestk(rows, f):
    xs = [r for k, r in rows.items() if k.startswith('x')]
    return min(xs, key=f)
res = {}
for seed in (1, 2):
    for ust in ('-2.0', '-1.1'):
        tag = ('s%d' % seed, '%.2f' % float(ust))
        A = G0B[tag]
        main = J('levelN_s%d_34567_%s.json' % (seed, ust), ust)
        m1 = J('levelN_s%d_36_-2.0_-1.1_m1.json' % seed, ust)
        r = {}
        B = bestk(m1['3'], lambda x: x['g0btype']['Mw_half']); r['B'] = B['g0btype']['Mw_half']
        C = bestk(main['3'], lambda x: x['g0btype']['Mw_half']); r['C'] = C['g0btype']['Mw_half']
        D = bestk(main['6'], lambda x: x['g0btype']['Mw_half']); r['D'] = D['g0btype']['Mw_half']; muD = D['mu']
        E = bestk(main['6'], lambda x: x['g0btype']['Mw_full']); r['E'] = E['g0btype']['Mw_full']
        F = bestk(main['6'], lambda x: -x['logf']); r['F'] = F['logMw']
        Fg = bestk(main['6'], lambda x: -x['graded']['logf']); r['Fg'] = Fg['graded']['logMw']
        # graded + level-matched mu power (one mu^-N/2 removed), re-optimised over mu
        Fgh = min(((x['graded']['logMw'] - 3 * math.log10(1 / x['mu']), x) for k, x in main['6'].items() if k.startswith('x')), key=lambda t: t[0])
        Fh = min(((x['logMw'] - 3 * math.log10(1 / x['mu']), x) for k, x in main['6'].items() if k.startswith('x')), key=lambda t: t[0])
        fl3 = main['3']['floor1']; fl6 = main['6']['floor1']
        # splits of C -> D
        muC = C['mu']
        mu_part = 3 * math.log10(1 / muD) - 1.5 * math.log10(1 / muC)
        floor6_at_muD = fl6['g0btype']['Mw_half'] + 3 * math.log10(1 / muD)
        floor3_at_muC = fl3['g0btype']['Mw_half'] + 1.5 * math.log10(1 / muC)
        cross6 = D['g0btype']['Mw_half'] - floor6_at_muD
        cross3 = C['g0btype']['Mw_half'] - floor3_at_muC
        same = fl6['g0btype']['Mw_half'] - fl3['g0btype']['Mw_half']
        # targets
        fC = LOGB - C['g0btype']['Mw_half'] - math.log10(C['conv_s'])
        fD = LOGB - D['g0btype']['Mw_half'] - math.log10(D['conv_s'])
        fD3conv = LOGB - D['g0btype']['Mw_half'] - math.log10(C['conv_s'])
        fE = LOGB - E['g0btype']['Mw_full'] - math.log10(E['conv_s'])
        r.update(cross3=cross3, same=same, A=A['Mw'], fA=A['f'], muD=muD, mu_part=mu_part, cross6=cross6, fC=fC, fD=fD, fE=fE, fF=F['logf'], rhoF=F['logrho'], frhoF=F['logfrho'],
                 fFg=Fg['graded']['logf'], rhoFg=Fg['graded']['logrho'], muF=F['mu'], resid6=fD3conv - fD,
                 Fgh=Fgh[0], fFgh=Fgh[1]['graded']['logf'] + 3 * math.log10(1 / Fgh[1]['mu']), muFgh=Fgh[1]['mu'],
                 Fh=Fh[0], LB=B['L'], LC=C['L'], LD=D['L'], LF=F['L'], fl3=fl3['L'], fl6=fl6['L'], FGF=F['logF2G'], FGD=D['g0btype']['F2G_half'],
                 convC=C['conv_s'], convD=D['conv_s'], conv0=D['conv0'], muB=B['mu'], muC=C['mu'], muE=E['mu'])
        res['%s %s' % tag] = r
        print('%s %s: A (G0b rec) %.2f f %.1f | B (P-HF matrix L3, one same-level term) %.2f mu %g | C (+ j-fold same-level) %.2f mu %g f %.1f | D (L6, mu^-N/2) %.2f mu %g f %.1f [mu %.2f, cross %.2f->%.2f, same-level/floors %.2f] | E (mu^-N) %.2f f %.1f | F (P-HF) %.2f f %.1f rho %.1f | graded %.2f f %.1f | graded+mu^-N/2 %.2f | resid conv L6/L3 %.2f'
              % (tag[0], tag[1], r['A'], r['fA'], r['B'], B['mu'], r['C'], C['mu'], fC, r['D'], muD, fD, mu_part, cross3, cross6, same, r['E'], fE, r['F'], r['fF'], r['rhoF'], r['Fg'], r['fFg'], r['Fgh'], r['resid6']))
json.dump(res, open('chain.json', 'w'), indent=1)
