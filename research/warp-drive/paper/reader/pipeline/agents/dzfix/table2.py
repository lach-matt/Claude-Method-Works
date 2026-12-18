"""DZ-FIX2: the movement table from the records (f/10 = r[1] - 1, rho/10 = r[2] - 1 of rule '1|-').  For each case and
patch tag: the value, its movement against the record behind the pinned targets and against DZ-FIX's full patch P, the
rounded-down figures against the pins; '@old' is the record's rule_th row at the pinned theta, used only where its discrete
choices equal the pinned ones.  usage: table2.py [TAG ...]   (default: _P _PT _GR _G _PTG)"""
import json, math, os, sys
fl = lambda x: math.floor(x * 100 + 1e-9) / 100
CASES = [('(1, D_A)', 1, '-2.0', '../pgrd25/levelV_s1_4_-2.0_vq_dDK_ZSC.json', (-20.79, -21.17)),
         ('(2, D*)', 2, '-1.1', '../scopeh/levelV_s2_4_-1.1_vq_dDK_ZS.json', (-24.88, -24.92)),
         ('(1, D*)', 1, '-1.1', '../scopeh/levelV_s1_4_-1.1_vq_dDK_ZS.json', (-27.87, -28.04)),
         ('(2, D_A)', 2, '-2.0', '../pgrd25/levelV_s2_4_-2.0_vq_dDK_ZSC.json', (-20.14, -20.18))]
IDX = (5, 7, 8, 9, 10, 11, 22)
TAGS = sys.argv[1:] or ['_P', '_PT', '_GR', '_G', '_PTG']


def load(fn):
    r = json.load(open(fn)); return r[list(r)[0]]


def at_theta(B, th):
    k = [k for k in B['rule_th'] if k.startswith('1|-|') and abs(float(k.split('|')[2]) - th) < 1e-12]
    return (k[0], B['rule_th'][k[0]]) if k else (None, None)


for nm, s, u, ref, (pr, pf) in CASES:
    R = load(ref); a = R['rule']['1|-']; f0, r0 = a[1] - 1, a[2] - 1
    print('%s  pinned rho %.2f f %.2f | record f/10 %.5f rho/10 %.5f  (th %g t2 %g r %g sb %g mu %g sp %g x %g)' % (
        nm, pr, pf, f0, r0, a[5], a[7], a[8], a[9], a[10], a[11], a[22]))
    fP = 'levelV_s%d_4_%s_vq_dDK_ZSC_P.json' % (s, u)
    P = load(fP)['rule']['1|-'] if os.path.exists(fP) else None
    for tag in TAGS:
        fn = 'levelV_s%d_4_%s_vq_dDK_ZSC%s.json' % (s, u, tag)
        if not os.path.exists(fn): continue
        B = load(fn); b = B['rule']['1|-']; f1, r1 = b[1] - 1, b[2] - 1
        same = all(a[i] == b[i] for i in IDX)
        dP = ' vs P f %+.5f rho %+.5f' % (f1 - (P[1] - 1), r1 - (P[2] - 1)) if (P is not None and tag != '_P') else ''
        print('  %-5s f/10 %.5f (%+.5f) rho/10 %.5f (%+.5f) down %.2f/%.2f %s/%s %s%s' % (
            tag, f1, f1 - f0, r1, r1 - r0, fl(f1), fl(r1), 'ok' if f1 >= pf else 'FAIL', 'ok' if r1 >= pr else 'FAIL',
            'opt same' if same else 'opt MOVED th %g t2 %g r %g sb %g mu %g sp %g x %g' % (b[5], b[7], b[8], b[9], b[10], b[11], b[22]), dP))
        if not same:
            k, c = at_theta(B, a[5])
            if c is None: continue
            ok = all(a[i] == c[i] for i in IDX); f2, r2 = c[1] - 1, c[2] - 1
            print('  %-5s f/10 %.5f (%+.5f) rho/10 %.5f (%+.5f) down %.2f/%.2f %s/%s  [rule_th %s, choices equal: %s%s]' % (
                '@old', f2, f2 - f0, r2, r2 - r0, fl(f2), fl(r2), 'ok' if f2 >= pf else 'FAIL', 'ok' if r2 >= pr else 'FAIL', k, ok,
                '' if ok else ' (t2 %g r %g sb %g mu %g sp %g x %g)' % (c[7], c[8], c[9], c[10], c[11], c[22])))
        d = B.get('dzfix', {})
        if 'pt' in d: print('        pt: %s' % d['pt'])
