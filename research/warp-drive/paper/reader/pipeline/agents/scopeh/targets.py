"""SCOPE-H: the level-four targets f/10 and rho/10 (program's convention: one tenth is the figure minus 1) at the optimum
of a record, with what bounds each. usage: targets.py [DIR SUF]  (default: base/ _w5s, round 24's records)"""
import json, math, sys
d, suf = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ('base', '_w5s')
L = math.log10; LN = math.log(10)
for s, u, nm in ((1, '-2.0', '(1, D_A)'), (2, '-1.1', '(2, D*)'), (1, '-1.1', '(1, D*)'), (2, '-2.0', '(2, D_A)')):
    try:
        r = json.load(open('%s/levelV_s%d_4_%s_vq_dDK%s.json' % (d, s, u, suf)))
    except FileNotFoundError:
        print(nm, '-'); continue
    r = r[list(r)[0]]['rule']['1|-']
    mm, f, rho, by = r[0], r[1], r[2], r[3]
    eta0, th, t1, t2, rb, sb, mu, sp, gap, s1, eta = r[4:15]
    rt = r[15:18]; xa, xl = r[21], r[22]
    fb = 'the closing (s_* %.3f away)' % -gap if gap < 0 else 's_* (the closing %.3f away)' % gap
    names = ('eps', 'r', 's_*'); others = [names[i] + ' %.2f' % rt[i] for i in range(3) if i != by]
    strict = 'f, by %.3f' % (rho - f) if f <= rho else 'rho, by %.3f' % (f - rho)
    print('%-9s f %.3f rho %.3f stricter %-14s | f/10 %.3f; rho/10 %.3f | mu %g x %g s1 %.3g th1 %.3g th2 %g sb %g theta %g split %g eta0 10^%.1f r %g'
          % (nm, f, rho, strict, f - 1, rho - 1, mu, xl, s1, t1, t2, sb, th, sp, eta0, rb))
    print('          f bound by %s; rho bound by %s (%s), route %s' % (fb, names[by], '; '.join(others), r[29].get('route') if isinstance(r[29], dict) else '?'))
