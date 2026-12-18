# R-K3-DEC: find evaluator records (len > 22, fields as levelM_pf7c l.2791) per x in a levelV json; print rt1-3 (log10). Read only.
import sys, json
d = json.load(open(sys.argv[1]))
seen = {}
def walk(o, p, depth):
    if depth > 7: return
    if isinstance(o, dict):
        for k, v in o.items(): walk(v, p + '/' + str(k), depth + 1)
    elif isinstance(o, list):
        if len(o) > 22 and all(isinstance(o[i], (int, float)) for i in (0, 1, 2, 4, 8, 13, 15, 16, 17, 22)):
            x = round(o[22], 4); key = (p.split('/')[2] if p.count('/') > 1 else p, x)
            if key not in seen or o[0] > seen[key][0]: seen[key] = o
        else:
            for i, v in enumerate(o[:64]): walk(v, p + '[%d]' % i, depth + 1)
walk(d, '', 0)
for (k, x), o in sorted(seen.items(), key=lambda z: (z[0][0], z[0][1])):
    print('%-10s x %-6g lr %.4f by %d s1 %.4g r %g rt1 %.4f rt2 %.4f rt3 %.4f  rt3-lr %.3f' % (k, x, o[2], o[3], o[13], o[8], o[15], o[16], o[17], o[17] - o[2]))
