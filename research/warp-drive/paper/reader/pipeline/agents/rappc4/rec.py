import json, math, sys
D0 = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/'
def fl(x):
    return math.floor(x * 100 + 1e-9) / 100
def load(fn):
    J = json.load(open(fn)); return J[list(J)[0]]
def show(lab, v):
    f, r = v[1] - 1, v[2] - 1
    print('  %-22s f/10 %.5f rho/10 %.5f -> %.2f / %.2f margin %.5f | by %d eta0 %.4g th %g t1 %.7g t2 %g r %g sb %g mu %g sp %g gap %.4f s1 %.4g eta %.4f | xa %.4g x %g s_ %g | route %s' % (
        lab, f, r, fl(f), fl(r), r - f, v[3], 10**v[4], v[5], v[6], v[7], v[8], v[9], v[10], v[11], v[12], v[13], v[14], v[21], v[22], v[25], v[-1].get('route') if isinstance(v[-1], dict) else '?'))
for s, u in [('1', '-2.0'), ('2', '-1.1'), ('1', '-1.1'), ('2', '-2.0')]:
    for t in ('XSC', 'XSY'):
        fn = D0 + 'comb27/levelV_s%s_4_%s_vq_dDK_%s.json' % (s, u, t)
        J = load(fn)
        print(s, u, t, 'rule keys', list(J['rule']))
        show('rule 1|-', J['rule']['1|-'])
        if s == '2' and u == '-1.1' or len(sys.argv) > 1:
            for k in sorted(J['rule_th']):
                if k.startswith('1|-|'):
                    show('th ' + k, J['rule_th'][k])
