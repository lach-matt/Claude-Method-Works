import json, sys, math
fn = sys.argv[1]
J = json.load(open(fn)); k0 = list(J)[0]; J = J[k0]
print('top key', k0); print('keys', list(J)[:60])
r = J['rule']
print('rule keys', list(r))
for k, v in r.items(): print(k, v[:30] if isinstance(v, list) else v)
rt = J.get('rule_th')
if rt:
    print('rule_th keys', list(rt)[:40])
    for k, v in rt.items():
        if isinstance(v, dict):
            for kk, vv in v.items(): print(' ', k, kk, vv[:13] if isinstance(vv, list) else vv)
        else: print(' ', k, v[:13] if isinstance(v, list) else v)
