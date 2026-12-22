import json, math
D0 = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/'
fl = lambda x: math.floor(x * 100 + 1e-9) / 100
def load(fn):
    J = json.load(open(fn)); return J[list(J)[0]]
PINS = {('1', '-2.0'): (-20.79, -21.17), ('2', '-1.1'): (-24.88, -24.92), ('1', '-1.1'): (-27.87, -28.04), ('2', '-2.0'): (-20.14, -20.18)}
for s, u in [('1', '-2.0'), ('2', '-2.0'), ('1', '-1.1'), ('2', '-1.1')]:
    for t in ('XSC', 'XSY'):
        J = load(D0 + 'comb27/levelV_s%s_4_%s_vq_dDK_%s.json' % (s, u, t))
        v = J['rule']['1|-']; f, r = v[1] - 1, v[2] - 1
        print(s, u, t, 'f %.5f rho %.5f down %.2f/%.2f margin %.5f | th %g t1 %.6g t2 %g r %g sb %g mu %g sp %g x %g eta %.4f | pins rho %.2f f %.2f looser rho %.5f f %.5f' % (
            f, r, fl(f), fl(r), r - f, v[5], v[6], v[7], v[8], v[9], v[10], v[11], v[22], 10 ** v[4] if v[4] is not None else float('nan'),
            PINS[(s, u)][0], PINS[(s, u)][1], r - PINS[(s, u)][0], f - PINS[(s, u)][1]))
        if s == '2' and u == '-1.1':
            for k, w in J['rule_th'].items():
                if k.startswith('1|-|'):
                    print('    rule_th', k, 'f %.5f rho %.5f down %.2f/%.2f margin %.5f th %g t1 %.6g t2 %g mu %g sp %g x %g' % (w[1]-1, w[2]-1, fl(w[1]-1), fl(w[2]-1), w[2]-w[1], w[5], w[6], w[7], w[10], w[11], w[22]))
