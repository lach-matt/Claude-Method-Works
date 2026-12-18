# PREFLIGHT: the (f/10, rho/10) Pareto front (log10). Uses row['pfront'] (patch 7: every row the rule evaluates) when present,
# else rule_th (best min(f, rho) per theta). Also the "pin row": the largest rho among rows whose f/10, rounded down to two
# decimals, equals the rule row's.
import json, sys, math
fl2 = lambda v: math.floor(v * 100 + 1e-9) / 100
for fn in sys.argv[1:]:
    d = json.load(open(fn)); e = d[list(d)[0]]
    r = e['rule']['1|-']
    if 'pfront' in e:
        pts = [(p[0] - 1, p[1] - 1, p[2], p[4], p[6], p[7], p[5], p[3]) for p in e['pfront']]; src = 'pfront (all rows)'
    else:
        pts = [(v[1] - 1, v[2] - 1, v[5], v[9], v[22], v[13], v[11], v[7]) for k, v in e['rule_th'].items() if k.startswith('1|-|')]
        src = 'rule_th (best per theta)'
    pts.sort(key=lambda p: (-p[0], -p[1]))
    front = []; best_r = -1e9
    for p in pts:
        if p[1] > best_r + 1e-9: front.append(p); best_r = p[1]
    rf = r[1] - 1
    pin = max([p for p in front if fl2(p[0]) == fl2(rf)], key=lambda p: p[1], default=None)
    print('%s: rule row f %.5f rho %.5f; %s, %d front points' % (fn.split('/')[-1], rf, r[2] - 1, src, len(front)))
    for p in front[:10]:
        print('   f/10 %.5f rho/10 %.5f  th %g sb %g x %g s1 %.5g split %g th2 %g' % p)
    if pin: print('   PIN ROW (f rounds down to %.2f): f/10 %.5f rho/10 %.5f -> pins f %.2f rho %.2f  th %g sb %g x %g s1 %.5g split %g th2 %g'
                  % ((fl2(rf), pin[0], pin[1], fl2(pin[0]), fl2(pin[1])) + pin[2:]))
