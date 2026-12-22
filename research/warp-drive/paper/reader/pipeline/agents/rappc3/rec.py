import json, math, sys, os, hashlib
S = sys.argv[1]
cases = (('(1, D_A)', 1, '-2.0'), ('(2, D*)', 2, '-1.1'), ('(1, D*)', 1, '-1.1'), ('(2, D_A)', 2, '-2.0'))
sets = (('r24 base(pgrd25)', S + '/pgrd25/base', '_w5s'), ('r24 base(scopeh)', S + '/scopeh/base', '_w5s'),
        ('scopeh ZS', S + '/scopeh', '_ZS'), ('scopeh ZSC', S + '/scopeh', '_ZSC'),
        ('r25 ZSC (free)', S + '/pgrd25', '_ZSC'), ('r25 ZSY (adm)', S + '/pgrd25', '_ZSY'))
def rdown(x):
    return math.floor(x * 100 + 1e-12) / 100
for nm, s, u in cases:
    print('==', nm)
    for sn, d, suf in sets:
        fn = '%s/levelV_s%d_4_%s_vq_dDK%s.json' % (d, s, u, suf)
        if not os.path.exists(fn):
            continue
        r = json.load(open(fn)); R = r[list(r)[0]]; ru = R['rule']['1|-']
        f, rho, mu = ru[1], ru[2], ru[10]
        ck = ru[29].get('cK') if isinstance(ru[29], dict) else None
        md5 = hashlib.md5(open(fn, 'rb').read()).hexdigest()[:8]
        print('  %-18s f/10 %.5f rho/10 %.5f  -> rho_t %.2f f %.2f  mu %g  rho-f %.5f  cK %s x %s md5 %s' % (
            sn, f - 1, rho - 1, rdown(rho - 1), rdown(f - 1), mu, rho - f, ck, ru[22], md5))
