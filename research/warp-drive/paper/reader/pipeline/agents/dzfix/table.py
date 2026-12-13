"""DZ-FIX: the movement table from the records (f/10 = r[1] - 1, rho/10 = r[2] - 1 of rule '1|-'; the old-optimum value is the
patched record's rule_th row at the pinned theta, used only where its discrete choices equal the pinned ones)."""
import json, math, os
fl = lambda x: math.floor(x * 100 + 1e-9) / 100
CASES = [('(1, D_A)', 1, '-2.0', '../pgrd25/levelV_s1_4_-2.0_vq_dDK_ZSC.json', '_ZSC', (-20.79, -21.17)),
         ('(2, D*)', 2, '-1.1', '../scopeh/levelV_s2_4_-1.1_vq_dDK_ZS.json', '_ZSC', (-24.88, -24.92)),
         ('(1, D*)', 1, '-1.1', '../scopeh/levelV_s1_4_-1.1_vq_dDK_ZS.json', '_ZSC', (-27.87, -28.04)),
         ('(2, D_A)', 2, '-2.0', '../pgrd25/levelV_s2_4_-2.0_vq_dDK_ZSC.json', '_ZSC', (-20.14, -20.18)),
         ('(2, D*) r24', 2, '-1.1', '../pgrd25/base/levelV_s2_4_-1.1_vq_dDK_w5s.json', '_R24', (-24.75, -24.96))]
IDX = (5, 7, 8, 9, 10, 11, 22)
def load(fn):
    r = json.load(open(fn)); return r[list(r)[0]]
for nm, s, u, ref, pre, (pr, pf) in CASES:
    R = load(ref); a = R['rule']['1|-']; f0, r0 = a[1] - 1, a[2] - 1
    print('%s  pinned rho %.2f f %.2f | record f/10 %.5f rho/10 %.5f' % (nm, pr, pf, f0, r0))
    for tag in ('_ref', '_P', '_C', '_dz1', '_zt', '_dz2', '_zfrmax'):
        fn = 'levelV_s%d_4_%s_vq_dDK%s%s.json' % (s, u, pre, tag)
        if not os.path.exists(fn): continue
        B = load(fn); b = B['rule']['1|-']; f1, r1 = b[1] - 1, b[2] - 1
        same = all(a[i] == b[i] for i in IDX)
        line = '  %-8s f/10 %.5f (%+.5f) rho/10 %.5f (%+.5f) down %.2f/%.2f %s/%s %s' % (tag, f1, f1 - f0, r1, r1 - r0, fl(f1), fl(r1),
               'ok' if f1 >= pf else 'FAIL', 'ok' if r1 >= pr else 'FAIL', 'opt same' if same else 'opt MOVED th %g mu %g sb %g sp %g x %g' % (b[5], b[10], b[9], b[11], b[22]))
        print(line)
        if not same:
            k = [k for k in B['rule_th'] if k.startswith('1|-|') and abs(float(k.split('|')[2]) - a[5]) < 1e-12][0]
            c = B['rule_th'][k]; ok = all(a[i] == c[i] for i in IDX)
            f2, r2 = c[1] - 1, c[2] - 1
            print('  %-8s f/10 %.5f (%+.5f) rho/10 %.5f (%+.5f) down %.2f/%.2f %s/%s  [old optimum, rule_th %s, choices equal: %s]' % (
                '  @old', f2, f2 - f0, r2, r2 - r0, fl(f2), fl(r2), 'ok' if f2 >= pf else 'FAIL', 'ok' if r2 >= pr else 'FAIL', k, ok))
