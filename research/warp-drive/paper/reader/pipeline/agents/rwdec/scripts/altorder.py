"""R-W-DEC: the node decomposition in the other order (first order switched first, then zeroth order), with W-DEC's
own node model (wdnm.py in the copy S/rwdec/code, imported, main() not called; nothing written there).
usage: WD_SEED=1|2 altorder.py OUT.json"""
import sys, os, json
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code')
sys.path.insert(0, os.path.abspath(C))
import wdnm as N
M = N.NM(); cache = {}
B = N.evaluate(M, N.BASE, cache)
E = N.evaluate(M, N.EVEND, cache)
order = [('u1', 'opt'), ('ingr1', 'ev'), ('u1', 'u1n'), ('fam', 'ev'), ('alg1', 'dump'), ('K', 'ev'), ('z', 'ev'), ('g1', 'ev'),
         ('u0', 'opt'), ('t', N.TEV), ('forms', 'ev'), ('ingr', 'ev'), ('u0', 'un'), ('alg0', 'dump')]
st = dict(N.BASE); prev = B; out = []
for k, v in order:
    st = dict(st, **{k: v}); q = N.evaluate(M, st, cache)
    out.append(dict(step='%s -> %s' % (k, v), W=q['W'], dW=q['W'] - prev['W'], lead=N.lead_at(M, q)['lead']))
    print(out[-1]['step'], round(q['W'], 6), round(out[-1]['dW'], 6), out[-1]['lead'], flush=True)
    prev = q
first = sum(o['dW'] for o in out[:8]); zeroth = sum(o['dW'] for o in out[8:])
res = dict(seed=N.wdev.SEEDA, B=B['W'], E=E['W'], end=prev['W'], end_minus_E=prev['W'] - E['W'], first=first, zeroth=zeroth, steps=out)
print(json.dumps({k: v for k, v in res.items() if k != 'steps'}, indent=1), flush=True)
json.dump(res, open(sys.argv[1], 'w'), indent=1, default=float)
