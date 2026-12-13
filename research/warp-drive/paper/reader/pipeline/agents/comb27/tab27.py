"""COMB27 table (computed, from the records).  For each case: the record behind the pins (B), DZ-FIX2's per-point patch
alone (D: dzfix ZSC_PTG in D*, ZSC_PT (zfrmax) in D_A, and this directory's _PSC (zfr) where run), round 27's _MA alone
(R, SH_YCON = 1), and the combination in ZSC (_XSC) and ZSY (_XSY), plus any factorial cell run here (_LSC: the levers
alone in ZSC; _PSY: the patch alone in ZSY).  f/10 = r[1] - 1, rho/10 = r[2] - 1 of rule '1|-'; 'down' rounds both down to
two decimals.  Leaves at the optimum: log10 S_F (r[23] - log10 8 sqrt 2) and S_M (r[24]); the entries of s_*'s supremum
(C_P0, C_1, k_rec; patt/<N>/<mu>/ssup/<t1|t2>/<x>[2:]); what binds (closing gap r[12] > 0: s_* binds) and by how much.
usage: tab27.py [N]   (N = 4 default; 6 lists the level-six records)"""
import json, math, os, sys
D0 = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/'
L8 = math.log10(8 * math.sqrt(2)); fl = lambda x: math.floor(x * 100 + 1e-9) / 100
N = sys.argv[1] if len(sys.argv) > 1 else '4'
PINS = {('1', '-2.0'): (-20.79, -21.17), ('2', '-1.1'): (-24.88, -24.92), ('1', '-1.1'): (-27.87, -28.04), ('2', '-2.0'): (-20.14, -20.18)}
NAME = {('1', '-2.0'): '(1, D_A)', ('2', '-2.0'): '(2, D_A)', ('1', '-1.1'): '(1, D*)', ('2', '-1.1'): '(2, D*)'}
def load(fn):
    J = json.load(open(fn)); return J[list(J)[0]]
def row(lab, fn, base=None):
    if not os.path.exists(fn): return None
    J = load(fn); v = J['rule']['1|-']
    try: e = J['patt'][N]['%g' % v[10]]['ssup']['%g|%g' % (v[6], v[7])]['%g' % v[22]][2:]
    except Exception: e = []
    sf = v[23] - L8; sm = v[24] if v[24] is not None else float('nan')
    f, r = v[1] - 1, v[2] - 1
    mv = '' if base is None else ' | move f %+.5f rho %+.5f' % (f - base[0], r - base[1])
    kd = (J.get('p27') or {}).get('stat', {}).get('KD', {})
    if kd:
        k0 = sorted(kd, key=lambda k: abs(float(k.split('|')[1]) - v[9]))[0]
        mv += ' | KD(%s) max %.3f med %.3f' % (k0, kd[k0]['new_over_old_max'], kd[k0]['new_over_old_med'])
    print('  %-4s f/10 %.5f rho/10 %.5f down %.2f/%.2f | th %g t1 %.4g t2 %g r %g sb %g mu %g sp %g x %g | %s binds, other %.3f | SF %.3f SM %.3f | ent %s%s   [%s]' % (
        lab, f, r, fl(f), fl(r), v[5], v[6], v[7], v[8], v[9], v[10], v[11], v[22], 's_*' if v[12] > 0 else 'closing', abs(v[12]),
        sf, sm, ' '.join('%.3f' % x for x in e), mv, fn.replace(D0, 'S/')))
    return (f, r)
CASES = [('1', '-2.0'), ('2', '-2.0'), ('1', '-1.1'), ('2', '-1.1')]
for s, u in CASES:
    print('%s  pins rho/f %.2f / %.2f' % (NAME[(s, u)], *PINS[(s, u)]) if N == '4' else NAME[(s, u)])
    if N == '4':
        B = row('B', D0 + ('pgrd25/levelV_s%s_4_%s_vq_dDK_ZSC.json' % (s, u) if u == '-2.0' else 'scopeh/levelV_s%s_4_%s_vq_dDK_ZS.json' % (s, u)))
        Dz = row('D', D0 + 'dzfix/levelV_s%s_4_%s_vq_dDK_ZSC_%s.json' % (s, u, 'PT' if u == '-2.0' else 'PTG'), B)
        Dp = row('Dzfr', D0 + 'comb27/levelV_s%s_4_%s_vq_dDK_PSC.json' % (s, u), B)
        BY = row('BY', D0 + 'pgrd25/levelV_s%s_4_%s_vq_dDK_ZSY.json' % (s, u))
        R26 = row('R26', D0 + 'pgrd26/levelV_s%s_4_%s_vq_dDK_LA.json' % (s, u), BY)
        R = row('R', D0 + 'pgrd27/levelV_s%s_4_%s_vq_dDK_MA.json' % (s, u), BY)
        row('LSC', D0 + 'comb27/levelV_s%s_4_%s_vq_dDK_LSC.json' % (s, u), B)
        row('PSY', D0 + 'comb27/levelV_s%s_4_%s_vq_dDK_PSY.json' % (s, u), BY)
        for t in ('XSC', 'XSY'):
            X = row(t, D0 + 'comb27/levelV_s%s_4_%s_vq_dDK_%s.json' % (s, u, t), B)
            if X:
                for lab, ref in (('pins', PINS[(s, u)][::-1]), ('D', Dz), ('Dzfr', Dp), ('R', R)):
                    if ref: print('       %s vs %-4s f %+.5f rho %+.5f' % (t, lab, X[0] - ref[0], X[1] - ref[1]))
    else:
        Bl = row('R27', D0 + 'pgrd27/levelV_s%s_6_%s_vq_dDK_LUA.json' % (s, u))
        row('R26', D0 + 'pgrd26/levelV_s%s_6_%s_vq_dDK_LU.json' % (s, u))
        row('XLU', D0 + 'comb27/levelV_s%s_6_%s_vq_dDK_XLU.json' % (s, u), Bl)
