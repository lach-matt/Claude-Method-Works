"""G0c: tables from levelN_*.json (computed numbers; the chain of replacements is deduced bookkeeping)."""
import json, glob, math, sys
G0B = {('s1', '-2.00'): dict(Mw=12.63, f=-16.5, FG=17.62, floor=10.87, mu=1e-3),
       ('s2', '-2.00'): dict(Mw=11.76, f=-15.6, FG=16.10, floor=9.71, mu=1e-3),
       ('s1', '-1.10'): dict(Mw=17.99, f=-21.9, FG=28.05, floor=20.17, mu=1e-4),
       ('s2', '-1.10'): dict(Mw=15.27, f=-19.1, FG=22.33, floor=15.28, mu=1e-3)}
LOGB = math.log10(0.1 / (1 + math.sqrt(2)))      # merged closing 8 (sqrt2 delta + 2 eps) S_F <= 0.1, delta <= eps, M_w = 8 sqrt2 S_F
def retarget(d):
    """targets at the merged closing condition (factor 2 eps_w): f, and rho from the closing and r_w parts"""
    leps = min(d['logAwclose'], d['logAwsstar']) - math.log10(2 + math.sqrt(2))
    d['logf'] = math.log10(0.5) + leps - math.log10(d['conv_s'])
    d['logrho'] = min(math.log10(0.5) + leps - math.log10(d['conv_r']), math.log10(0.025 / d['rw']))
    return d
def fix(R):
    for N, rows in R['levels'].items():
        for k, d in rows.items():
            retarget(d); retarget(d['graded'])
    return R
def load(seed, ust):
    for fn in glob.glob('levelN_s%d_34567_%s.json' % (seed, ust)):
        return fix(json.load(open(fn))['%.2f' % float(ust)])
def best(rows, key):
    xs = [r for k, r in rows.items() if k.startswith('x')]
    return min(xs, key=key)
if __name__ == '__main__':
    out = {}
    for seed in (1, 2):
        for ust in ('-2.0', '-1.1'):
            R = load(seed, ust)
            if R is None:
                continue
            tag = ('s%d' % seed, '%.2f' % float(ust))
            print('=== seed %d, u* = %s   (record G0b L3: log Mw %.2f, f 1e%.1f, F3^2G %.2f, floor %.2f)' % (seed, ust, G0B[tag]['Mw'], G0B[tag]['f'], G0B[tag]['FG'], G0B[tag]['floor']))
            print(' level0 5-block %.2f, 4-block %.2f' % (R['L0_5'], R['L0_4']))
            for N, rows in sorted(R['levels'].items()):
                fl = rows['floor1']
                bP = best(rows, lambda r: -r['logf'])                 # P-HF as written: mu giving the loosest f
                bG = best(rows, lambda r: -r['graded']['logf'])
                bH = best(rows, lambda r: r['g0btype']['Mw_half'])
                bF = best(rows, lambda r: r['g0btype']['Mw_full'])
                fH = LOGB - bH['g0btype']['Mw_half'] - math.log10(bH['conv_s'])
                fF = LOGB - bF['g0btype']['Mw_full'] - math.log10(bF['conv_s'])
                print(' N=%s | P-HF: logF2 %.2f logG %.2f F2G %.2f logMw %.2f f %.1f rho %.1f [%s] mu %g | floor(mu=1, no cross): F2 %.2f F2G %.2f Mw %.2f f %.1f'
                      % (N, bP['L'], bP['logG'], bP['logF2G'], bP['logMw'], bP['logf'], bP['logrho'], bP['bind'], bP['mu'], fl['L'], fl['logF2G'], fl['logMw'], fl['logf']))
                print('       graded: Mw %.2f f %.1f rho %.1f mu %g | G0b-type mu^-N/2: Mw %.2f (F2 %.2f, F2G %.2f) f %.1f mu %g conv_s %.0f | mu^-N: Mw %.2f f %.1f mu %g | floor G0b-type %.2f'
                      % (bG['graded']['logMw'], bG['graded']['logf'], bG['graded']['logrho'], bG['mu'], bH['g0btype']['Mw_half'], bH['L'], bH['g0btype']['F2G_half'], fH, bH['mu'], bH['conv_s'],
                         bF['g0btype']['Mw_full'], fF, bF['mu'], fl['g0btype']['Mw_half']))
                m = bP['med']
                print('       maxima at the P-HF optimum: g_N %.1e k1 %.1e Lam %.1e C_S %.1e C1 %.1e C_inf %.1e c_N %.1e alphaA %.1e sigN %.1e conv0 %.0f conv_s %.2e conv_r %.2e s0 %.1e s1 %.1e rw %.1e'
                      % (m['gNmax'], m['k1max'], m['Lammax'], m['CSmax'], m['C1max'], m['Cinfmax'], m['cNmax'], m['alphaAmax'], m['sigNmax'], bP['conv0'], bP['conv_s'], bP['conv_r'], bP['s0'], bP['s1'], bP['rw']))
                out['%s %s %s' % (tag[0], tag[1], N)] = dict(P=bP, G=bG, H=bH, F=bF, floor=fl, fH=fH, fF=fF)
    json.dump(out, open('summary.json', 'w'), indent=1, default=float)
