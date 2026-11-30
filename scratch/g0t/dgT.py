"""the P-GRD18 diagnostic runs (_tdg): python3 dgT.py [N] [TAG] -- at the optimum (mu, pair, x) of each case: at the operative point
(the theta-weighted sup of s_*'s entries) |T|^-1, lambda_M^-1/2, which leads, K_rec^r/(k_sharp K_rec), the chosen upsilon, K_sharp^u and
k_Gamma^u against k_sharp K_rec and k_sharp k_Gamma, omega, the kinds' shares (at upsilon = 1 and at the chosen upsilon), the entry's parts,
the profile over upsilon; at the face points where each C_1(W) is attained: K_rec^r/(k_sharp K_rec), the k_1-carried share, the fall."""
import json, os, sys
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
NS = [int(sys.argv[1])] if len(sys.argv) > 1 else [6, 4]
TG = sys.argv[2] if len(sys.argv) > 2 else '_tdg'
NM = ['C_P0', 'C_1', 'entry']
def fd(f):
    if not f: return '-'
    s = 'p %s kind %s:' % (f['p'], f['kind'])
    for k in ('U', 'D', 'J'):
        if k in f:
            g = f[k]
            s += ' [%s set %d q %s%s chk %.1e: K_rec^r/kK %.3f (log|T|^-1/lam^-1/2 %+.2f), k1 share of bracket %.3f, bracket share %.3f, fall of root %+.4f]' % (
                k, g['set'], g['q'], ' =p' if g['same_point'] else '', g['val_check'], g['KRR_over_KS'], g['Tinv_over_lmh'], g['k1_share_of_bracket'], g['bracket_share_of_integrand'], g['fall_root'])
    return s
for N in NS:
    for s, u, nm in CASES:
        fn = 'levelV_s%d_%d_%s%s.json' % (s, N, u, TG)
        if not os.path.exists(fn): print('L%d' % N, nm, 'missing'); continue
        J = json.load(open(fn))['%.2f' % float(u)]; v = J['rule']['1|-']
        P = J['patt'][str(N)]['%g' % v[10]]
        if 'dg18' not in P: print('L%d' % N, nm, 'no dg18', P.get('dg18_err')); continue
        dg = P['dg18']
        print('L%d %s: target %.3f at mu %g pair %s x %g | weighted sups (log10): C_P0 %.3f C_1 %.3f entry %.3f (its upsilon=1 form %.3f) led by %s' % (
            N, nm, v[0], dg['mu'], dg['pair'], dg['x'], *dg['wsup']['new'], dg['wsup']['entk'], NM[dg['wsup']['lead']]))
        for pn, p in dg['pts'].items():
            ks = p['kinds']
            kss = ' '.join('%s(w %.3g) %s' % (k_, q_['w'], '/'.join('%.3f' % q_[z] for z in ('share1', 'share2', 'share3'))) if isinstance(q_, dict) else '%s %s' % (k_, q_) for k_, q_ in ks.items())
            print('  %-7s |T|^-1 %.3f lam^-1/2 %.3f (t %.3f, %s leads) K_rec^r/kK %.3f | ups %.4g: K^u/kK %.3f kG^u/(k kG) %.3f om %.3f [grid %.3g] (om1 %.3f [%.3g]) | C_1^u/(k C_1^k) %.3f (C_1^r[om^u]/C_1[om1] %.3f) | entry/upsilon=1 form %.4f%s | h leads %s | kinds %s' % (
                pn, p['Tinv'], p['lmh'], 1 / p['t'], 'T' if p['T_leads'] else 'rot', p['KRR_over_KS'], p['ups'], p['K_over_KS'], p['kG_over_KSkG'], p['om'], p['wgrid'], p['om1'], p['w1grid'],
                p['C1u_over_kC1k'], p['G_over_Gold'], p['obj_over_k'], (' (M^(2) %+.4f)' % p['Mn2_over_Mn2k']) if 'Mn2_over_Mn2k' in p else (' (rho part %.4f, eta0 part %.4f)' % (p['krecr_over_k'], p['krec0_over_k'])),
                p['h_leads'], kss))
            print('          parts of the entry: %s | entries %s' % (' '.join('%s %.4f' % kv for kv in p['parts_share'].items()), ' '.join('%.4g' % z for z in p['entries'])))
            if p.get('profile'):
                pr = p['profile']; sel = [k_ for k_ in pr if pr[k_] is not None]
                want = [1 / 7, 0.2, 0.3, 0.5, 0.7, 1, 1.5, 2, 4, 7] + ([0.01, 0.02, 0.05, 0.1] if N == 4 else [])
                pick = sorted(set(min(sel, key=lambda k_: abs(float(k_) - w_)) for w_ in want), key=float)
                best = min(sel, key=lambda k_: pr[k_])
                print('          profile log10 entry(u)/entry(1): %s | best %s %+.4f' % (' '.join('%s:%+.3f' % (k_, pr[k_]) for k_ in pick), best, pr[best]))
            print('          face of C_1^u at p:', fd(p.get('face_C1u')))
            print('          face of C_1 at p:  ', fd(p.get('face_C1')))
        for n_, f in dg.get('fam', {}).items():
            if isinstance(f, str): print('  fam', n_, f); continue
            print('  C_1(W), n = %s: log10 sup %.3f | at its sup point %s' % (n_, f['C1_sup'], fd(f['face'])))
            print('                       at the operative point %s' % fd(f['at_op']))
