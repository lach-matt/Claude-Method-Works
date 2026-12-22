import json, math
exec(open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rappc4/rec.py').read().split('for s, u in')[0])
for s, u in [('1', '-2.0'), ('2', '-1.1'), ('1', '-1.1'), ('2', '-2.0')]:
    for t in ('XSC', 'XSY'):
        J = load(D0 + 'comb27/levelV_s%s_4_%s_vq_dDK_%s.json' % (s, u, t))
        sh = J['sh']['4']; env = sh['env']; st = sh['stat']; sk = st.get('sk', {})
        p = sk.get('p10x', {})
        xs = sorted(p, key=lambda k: float(k.split('|')[1]))
        mus = set(k.split('|')[0] for k in p)
        cx = [p[k][0] for k in xs]; cxp = [p[k][1] for k in xs]; sh_ = [p[k][2] for k in xs]
        print(s, u, t, 'env', {k: v for k, v in env.items() if v is not None}, '| sk keys', list(sk))
        print('   p10x n', len(xs), 'mus', mus, 'x range', xs[0], xs[-1], 'min cx %.4f min cxp %.4f min share %.4f' % (min(c for c in cx if c is not None), min(c for c in cxp if c is not None), min(sh_)), 'None', sum(c is None for c in cx))
        mu = J['rule']['1|-'][10]
        pa = J['patt']['4']['%g' % mu]
        print('   shycon', pa.get('shycon'), '\n   shsm X1', pa.get('shsm', {}).get('X1'), 'uY', pa.get('shsm', {}).get('uY'), 'newshare', pa.get('shsm', {}).get('Y1_new_share'))
        print('   yt', sk.get('yt'), '\n   x1', sk.get('x1'), 'p9', {k: {kk: vv for kk, vv in v.items() if kk in ('yhalf_cert_min', 'new_share')} for k, v in sk.get('p9', {}).items()})
