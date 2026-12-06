"""COMB27 (computed, from the records): why the gains add.  For each case and configuration, the four cells of the
2 x 2 (base, patch alone, levers alone, both), at the rule's optimum and, where all four cells share a choice, at a fixed
theta row.  Prints f/10, rho/10, the closing's log10(S_F + S_M) (D_A, where the closing binds) and s_*'s entries
(C_P0, C_1, k_rec) at the chosen (mu, t1|t2, x) (D*, where s_* binds through k_rec), and the interaction of each
(both - patch - levers, as gains against the base; 0 = they add)."""
import json, math, os, sys
D0 = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/'
L8 = math.log10(8 * math.sqrt(2))
def lsum(a, b): return max(a, b) + math.log10(1 + 10 ** (-abs(a - b)))
def load(fn):
    if not os.path.exists(D0 + fn): return None
    J = json.load(open(D0 + fn)); return J[list(J)[0]]
def leaves(R, v):
    mu, t1, t2, x = v[10], v[6], v[7], v[22]
    e = R['patt']['4']['%g' % mu]['ssup']['%g|%g' % (t1, t2)]['%g' % x]
    sf = v[23] - L8; sm = v[24]
    return dict(f=v[1] - 1, r=v[2] - 1, sf=sf, sm=sm, ls=lsum(sf, sm), cp0=e[2], c1=e[3], kr=e[4], gap=v[12],
                ch='th %g t2 %g sb %g sp %g x %g s1 %.3g' % (v[5], v[7], v[9], v[11], v[22], v[13]))
CASES = (('1', '-2.0', '(1, D_A)'), ('2', '-2.0', '(2, D_A)'), ('1', '-1.1', '(1, D*)'), ('2', '-1.1', '(2, D*)'))
for s, u, nm in CASES:
    c = 's%s_4_%s_vq_dDK' % (s, u)
    cells = {'ZSC': (('pgrd25/levelV_%s_ZSC.json' % c) if u == '-2.0' else ('scopeh/levelV_%s_ZS.json' % c),
                     ('comb27/levelV_%s_PSC.json' % c) if u == '-2.0' else ('dzfix/levelV_%s_ZSC_PTG.json' % c),
                     'comb27/levelV_%s_LSC.json' % c, 'comb27/levelV_%s_XSC.json' % c),
             'ZSY': ('pgrd25/levelV_%s_ZSY.json' % c, 'comb27/levelV_%s_PSY.json' % c, 'pgrd27/levelV_%s_MA.json' % c,
                     'comb27/levelV_%s_XSY.json' % c)}
    for cf, fns in cells.items():
        Rs = [load(fn) for fn in fns]
        if None in Rs:
            print(nm, cf, 'missing', [fn for fn, R in zip(fns, Rs) if R is None]); continue
        rows = [('optimum', [leaves(R, R['rule']['1|-']) for R in Rs])]
        ths = sorted(set(k.split('|')[2] for k in Rs[0]['rule_th'] if k.startswith('1|-|')), key=float)
        for th in ths:
            vs = [R['rule_th'].get('1|-|%s|1' % th) for R in Rs]
            if None in vs: continue
            Ls = [leaves(R, v) for R, v in zip(Rs, vs)]
            if len(set(L['ch'].rsplit(' s1', 1)[0] for L in Ls)) == 1:
                rows.append(('theta %s, one choice' % th, Ls))
        for lab, (B, P, L, X) in rows:
            print('%s %s %s' % (nm, cf, lab))
            for tag, Y in (('base', B), ('patch', P), ('levers', L), ('both', X)):
                print('   %-6s f/10 %.5f rho/10 %.5f | S_F %.3f S_M %.3f log(S_F+S_M) %.3f | C_P0 %.3f C_1 %.3f k_rec %.3f | gap %+.3f | %s'
                      % (tag, Y['f'], Y['r'], Y['sf'], Y['sm'], Y['ls'], Y['cp0'], Y['c1'], Y['kr'], Y['gap'], Y['ch']))
            for key, sg, name in (('f', 1, 'f'), ('r', 1, 'rho'), ('ls', -1, '-log(S_F+S_M)'), ('sf', -1, '-S_F'),
                                  ('sm', -1, '-S_M'), ('kr', -1, '-k_rec')):
                g = [sg * (Y[key] - B[key]) for Y in (P, L, X)]
                print('     gain %-14s patch %+.5f levers %+.5f both %+.5f interaction %+.5f' % (name, g[0], g[1], g[2], g[2] - g[0] - g[1]))
