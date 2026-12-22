import json, sys, glob
for suf in sys.argv[1:]:
    for fn in sorted(glob.glob('levelV_s*_4_-2.0_vq_dDK%s.json' % suf)):
        J = json.load(open(fn)); J = J[list(J)[0]]
        v = J['rule']['1|-']
        p27 = J.get('p27', {}).get('stat', {})
        kd = p27.get('KD', {})
        print(fn, 'f', v[0], 'x', v[22], 'sb', v[9], 'mu', v[10], 'closing', v[12])
        for k in sorted(kd): print('   KD', k, {a: round(b, 4) for a, b in kd[k].items()})
        p = J['patt']['4']['%g' % v[10]]
        ks = [k for k in p.keys()]
        print('   patt keys', ks[:60])
