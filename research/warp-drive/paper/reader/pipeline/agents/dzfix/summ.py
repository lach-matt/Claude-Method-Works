"""DZ-FIX: the level-four targets of the patched runs against the records behind Appendix C's pinned targets.
usage: summ.py SUF [SUF ...]   (records levelV_s<s>_4_<u>_vq_dDK<SUF>.json in dzfix/; '_R24' suffixes are the round-24 runs)"""
import json, math, sys, os
S = os.path.dirname(os.path.abspath(__file__)) + '/..'
CASES = (('(1, D_A)', 1, '-2.0'), ('(2, D*)', 2, '-1.1'), ('(1, D*)', 1, '-1.1'), ('(2, D_A)', 2, '-2.0'))
PIN = {'(1, D_A)': (-20.79, -21.17), '(2, D*)': (-24.88, -24.92), '(1, D*)': (-27.87, -28.04), '(2, D_A)': (-20.14, -20.18),
       '(2, D*) R24': (-24.75, -24.96)}
REF = {'(1, D_A)': S + '/pgrd25/levelV_s1_4_-2.0_vq_dDK_ZSC.json', '(2, D*)': S + '/scopeh/levelV_s2_4_-1.1_vq_dDK_ZS.json',
       '(1, D*)': S + '/scopeh/levelV_s1_4_-1.1_vq_dDK_ZS.json', '(2, D_A)': S + '/pgrd25/levelV_s2_4_-2.0_vq_dDK_ZSC.json',
       '(2, D*) R24': S + '/pgrd25/base/levelV_s2_4_-1.1_vq_dDK_w5s.json'}
fl = lambda x: math.floor(x * 100 + 1e-9) / 100


def rule(fn):
    r = json.load(open(fn)); r = r[list(r)[0]]
    return r['rule']['1|-'], r


def opt(x):
    return 'th %g t1 %.3g t2 %g r %g sb %g sp %g x %g s1 %.3g by %d gap %+.3f' % (x[5], x[6], x[7], x[8], x[9], x[11], x[22], x[13], x[3], x[12])


for suf in sys.argv[1:]:
    print('== %s' % suf)
    r24 = 'R24' in suf
    for nm, s, u in ((('(2, D*) R24', 2, '-1.1'),) if r24 else CASES):
        fn = 'levelV_s%d_4_%s_vq_dDK%s.json' % (s, u, suf)
        if not os.path.exists(fn):
            print('%-12s -' % nm); continue
        a, _ = rule(REF[nm]); b, rb = rule(fn)
        f0, r0, f1, r1 = a[1] - 1, a[2] - 1, b[1] - 1, b[2] - 1
        pf, pr = PIN[nm][1], PIN[nm][0]
        print('%-12s f/10 %.5f -> %.5f (%+.5f)  rho/10 %.5f -> %.5f (%+.5f) | down: f %.2f rho %.2f | pinned f %.2f %s, rho %.2f %s'
              % (nm, f0, f1, f1 - f0, r0, r1, r1 - r0, fl(f1), fl(r1), pf, 'holds' if f1 >= pf else 'RE-PIN', pr, 'holds' if r1 >= pr else 'RE-PIN'))
        print('             old  %s\n             new  %s' % (opt(a), opt(b)))
        dz = rb.get('dzfix')
        if dz:
            print('             dzfix %s' % {k: dz[k] for k in dz if k not in ('mapping', 'encl')})
