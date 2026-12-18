import json, os
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
for seed, us, name in CASES:
    base = json.load(open('levelV_s%d_4_%s_w.json' % (seed, us)))['%.2f' % float(us)]['rule']['1|-']
    out = ['%s: proved %.2f' % (name, base[0])]
    fh = 'levelV_s%d_4_%s_h.json' % (seed, us); fc = 'levelV_s%d_4_%s_c1.json' % (seed, us)
    if os.path.exists(fh):
        R = json.load(open(fh))['%.2f' % float(us)]['rule']
        for g, lab in (('-', 'restricted grid'), ('nw', 'word count dropped'), ('c9', 'c^nat_j(mu) -> 9*2^j')):
            v = R.get('1|%s' % g)
            if v: out.append('%s %.2f (%+.2f; th %g t2 %g mu %g split %g; %s %.1f)' % (lab, v[0], v[0] - base[0], v[5], v[7], v[10], v[11], 's_* binds' if v[12] > 0 else 'closing binds', abs(v[12])))
    if os.path.exists(fc):
        R = json.load(open(fc))['%.2f' % float(us)]['rule']
        v = R.get('1|-')
        if v: out.append('C1/10 %.2f (%+.2f; th %g t2 %g mu %g; %s %.1f)' % (v[0], v[0] - base[0], v[5], v[7], v[10], 's_* binds' if v[12] > 0 else 'closing binds', abs(v[12])))
    print(' | '.join(out))
