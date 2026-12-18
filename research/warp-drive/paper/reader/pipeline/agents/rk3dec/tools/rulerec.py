# R-K3-DEC: walk a levelV json and print entries whose key mentions rule/best (read only).
import sys, json
d = json.load(open(sys.argv[1]))
def walk(o, p, depth):
    if depth > 4: return
    if isinstance(o, dict):
        for k, v in o.items():
            q = p + '/' + str(k)
            if any(s in str(k).lower() for s in ('rule', 'best')):
                print(q, json.dumps(v)[:700])
            walk(v, q, depth + 1)
    elif isinstance(o, list) and o and isinstance(o[0], (dict, list)):
        walk(o[0], p + '[0]', depth + 1)
walk(d, '', 0)
d2 = d['-2.00']; print(type(d2), (list(d2.keys())[:30] if isinstance(d2, dict) else len(d2)))
