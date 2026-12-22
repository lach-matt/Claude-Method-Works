# R-K3-DEC: per-x front records of a levelV json: lr (rho), rt1, rt2, rt3 (log10), s1, r; read only.
import sys, json
d = json.load(open(sys.argv[1]))['-2.00']
pf = d['pfront']
print(type(pf).__name__, (list(pf.keys())[:20] if isinstance(pf, dict) else len(pf)))
def show(rec, tag):
    print(tag, 'mm %.4f lf %.4f lr %.4f by %d log10eta0 %.3f r %g s1 %.4g rt1 %.4f rt2 %.4f rt3 %.4f' % (
        rec[0], rec[1], rec[2], rec[3], rec[4], rec[8], rec[13], rec[15], rec[16], rec[17]))
if isinstance(pf, dict):
    for k, v in list(pf.items())[:40]:
        if isinstance(v, list) and v and isinstance(v[0], (int, float)) and len(v) > 17: show(v, k)
        elif isinstance(v, list) and v and isinstance(v[0], list) and len(v[0]) > 17:
            for i, w in enumerate(v[:14]): show(w, '%s[%d]' % (k, i))
        else: print(k, json.dumps(v)[:300])
else:
    for i, w in enumerate(pf[:14]):
        if isinstance(w, list) and len(w) > 17: show(w, str(i))
        else: print(i, json.dumps(w)[:300])
