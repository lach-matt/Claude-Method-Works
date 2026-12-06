"""P-GRD27 printer: python3 prM.py SUF [SUF ...]: per record levelV_s*_[46]_*_vq_dDK<SUF>.json here, the figure and its gain on
round 26's record (p26/, _LA at level four, _LU at level six), what binds, the entries of s_* at the optimum, the optimum where it
moved, and the SK record (computed)."""
import json, sys, os, glob
CASE = {('1', '-2.0'): 's1 D_A', ('2', '-2.0'): 's2 D_A', ('1', '-1.1'): 's1 D*', ('2', '-1.1'): 's2 D*'}
def load(fn):
    J = json.load(open(fn)); return J[list(J)[0]]
def ent(J, v, N):
    return J['patt'][N]['%g' % v[10]]['ssup']['%g|%g' % (v[6], v[7])]['%g' % v[22]][2:]
for suf in sys.argv[1:]:
    for fn in sorted(glob.glob('levelV_s*_*_*_vq_dDK%s.json' % suf)):
        b = os.path.basename(fn).split('_'); S = b[1][1:]; N = b[2]; U = b[3]
        bt = '_LA' if N == '4' else '_LU'; bf = 'p26/levelV_s%s_%s_%s_vq_dDK%s.json' % (S, N, U, bt)
        J = load(fn); B = load(bf); v = J['rule']['1|-']; m = B['rule']['1|-']
        EN = ['C_P0', 'C_1', 'k_rec' if N == '4' else 'M2']
        e = ent(J, v, N); eb = ent(B, m, N); o = sorted(range(3), key=lambda i: -e[i])
        par = (v[10], v[22], v[6], v[7], v[9], v[5], v[11]); parb = (m[10], m[22], m[6], m[7], m[9], m[5], m[11])
        mv = '' if par == parb else ' | moved: x %g t1 %.3g t2 %g sb %g th %g sp %g (was x %g t1 %.3g t2 %g sb %g th %g sp %g)' % (
            v[22], v[6], v[7], v[9], v[5], v[11], m[22], m[6], m[7], m[9], m[5], m[11])
        print('L%s %-6s %s: %.4f (%+.4f on %.4f) f %.3f rho %.3f | %s %.3f | %s leads %.3f over %s%s' % (N, CASE[(S, U)], suf, v[0], v[0] - m[0], m[0], v[1], v[2],
              's_* binds, closing' if v[12] > 0 else 'closing binds, s_*', abs(v[12]), EN[o[0]], e[o[0]] - e[o[1]], EN[o[1]], mv))
        print('    entries %s | base %s' % (' '.join('%s %.3f' % (EN[i], e[i]) for i in range(3)), ' '.join('%s %.3f' % (EN[i], eb[i]) for i in range(3))))
        p27 = J.get('p27')
        if p27:
            kd = p27['stat'].get('KD', {}); ky = sorted(kd)
            print('    p27 env %s | KD new/old at x_D (log10 max): %s' % (p27['env'], ' '.join('%s %.4f' % (k, kd[k]['new_over_old_max']) for k in ky)))
            kk = p27['stat'].get('kinds', {})
            for k in sorted(kk)[:1]:
                q = kk[k]; print('    kinds %s (n=N medians): B %.4g R %.4g V %.4g O %.4g Z %.4g | D %.4g csm %.4g err %.1e' % (k, q['cB'][-1][1], q['cR'][-1][1], q['cV'][-1][1], q['cO'][-1][1], q['cZ'][-1][1], q['cD'][-1][1], q['csm'][-1][1], q['err']))
        p = J['patt'][N]['%g' % v[10]]
        for k in ('shsm', 'shycon'):
            if k in p: print('    %s %s' % (k, json.dumps(p[k])[:400]))
        if N == '4' and 'krec_sup' in p:
            ks = p['krec_sup']; print('    krec_sup krec %.4f tC1 %.4f C1G %.4f' % (ks['krec'], ks['tC1'], ks['kinds'].get('C1G', float('nan'))))
        if 'n18' in p:
            n = p['n18'].get('%g' % v[22]) or {}
            print('    n18 at x*: ups_at_sup %s ups_lo_frac %s K_over_KS %s' % (n.get('ups_at_sup'), n.get('ups_lo_frac'), n.get('K_over_KS_at_sup')))
