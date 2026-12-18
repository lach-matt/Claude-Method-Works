"""P-GRD27 table: python3 anaM.py SUF ... -- per record here (and p26/ baselines with suffix p26:_LA etc.), the figure, f, rho,
binding, log10 S_F and S_M at the optimum, the sum, the entries of s_*, the optimum, the KD ratio and the family ratios."""
import json, sys, os, glob, math
CASE = {('1', '-2.0'): 's1 D_A', ('2', '-2.0'): 's2 D_A', ('1', '-1.1'): 's1 D*', ('2', '-1.1'): 's2 D*'}
L8 = math.log10(8 * math.sqrt(2))
def load(fn):
    J = json.load(open(fn)); return J[list(J)[0]]
for suf in sys.argv[1:]:
    pat = ('p26/levelV_s*_*_*_vq_dDK%s.json' % suf[4:]) if suf.startswith('p26:') else ('levelV_s*_*_*_vq_dDK%s.json' % suf)
    for fn in sorted(glob.glob(pat)):
        b = os.path.basename(fn).split('_'); S = b[1][1:]; N = b[2]; U = b[3]
        J = load(fn); v = J['rule']['1|-']
        e = J['patt'][N]['%g' % v[10]]['ssup']['%g|%g' % (v[6], v[7])]['%g' % v[22]][2:]
        sf = v[23] - L8 if v[23] is not None else float('nan'); sm = v[24] if (len(v) > 24 and v[24] is not None) else float('-inf')
        tot = math.log10(10 ** sf + (10 ** sm if sm > -1e9 else 0))
        bind = 's_*' if v[12] > 0 else 'closing'
        out = 'L%s %-6s %-8s fig %.4f f %.4f rho %.4f | %s binds, other %.3f | log SF %.3f SM %.3f sum %.3f | ent %s | x %g th %g sb %g t1 %.3g t2 %g sp %g' % (
            N, CASE[(S, U)], suf, v[0], v[1], v[2], bind, abs(v[12]), sf, sm, tot, ' '.join('%.3f' % x for x in e), v[22], v[5], v[9], v[6], v[7], v[11])
        p27 = J.get('p27')
        if p27 and p27['stat'].get('KD'):
            kd = p27['stat']['KD']; k0 = sorted(kd, key=lambda k: abs(float(k.split('|')[1]) - v[9]))[0]
            out += ' | KD %s max %.3f med %.3f CPp/CP %.3f KKp/KK %.3f' % (k0, kd[k0]['new_over_old_max'], kd[k0]['new_over_old_med'], kd[k0]['CPp_over_CP_med'], kd[k0]['KKp_over_KK_med'])
        sla = J.get('sla', {}).get(N, {})
        if sla:
            out += ' | fam ' + ' '.join('%s:%.3f/%.3f' % (k.split('|', 1)[1], math.log10(x['new_over_old_med']), math.log10(x['new_over_old_max'])) for k, x in sorted(sla.items()) if k.startswith('%g|' % v[10]))
        print(out)
