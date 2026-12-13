import json, sys
for fn in sys.argv[1:]:
    J = json.load(open(fn)); J = J[list(J)[0]]; v = J['rule']['1|-']; N = fn.split('_')[2]
    mu = '%g' % v[10]; x = '%g' % v[22]
    p = J['patt'][N][mu]
    print(fn, 'fig %.4f mu %s x %s th %g t1 %g t2 %g sb %g sp %g gap %.3f s1 %.3g' % (v[0], mu, x, v[5], v[6], v[7], v[9], v[11], v[12], v[13]))
    n18 = p.get('n18', {}).get(x)
    print('  n18', n18)
    for k in ('krec_sup', 'n17', 'Mp2_split', 'shsm', 'shycon'):
        if k in p: print('  ', k, json.dumps(p[k])[:1500])
