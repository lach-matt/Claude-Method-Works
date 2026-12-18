"""compare two levelV records leaf by leaf (numbers to rel 1e-9); prints the count of differing leaves and the first few"""
import json, sys, math
a = json.load(open(sys.argv[1])); b = json.load(open(sys.argv[2])); skip = set(sys.argv[3:])
diff = []; n = [0]
def walk(x, y, path):
    if path and path[-1] in skip: return
    if isinstance(x, dict) and isinstance(y, dict):
        for k in set(x) | set(y):
            if k not in x or k not in y: diff.append(('missing', path + [k])); continue
            walk(x[k], y[k], path + [k])
    elif isinstance(x, list) and isinstance(y, list):
        if len(x) != len(y): diff.append(('len', path)); return
        for i, (p, q) in enumerate(zip(x, y)): walk(p, q, path + [i])
    else:
        n[0] += 1
        if isinstance(x, (int, float)) and isinstance(y, (int, float)):
            if not (x == y or (math.isfinite(x) and math.isfinite(y) and abs(x - y) <= 1e-9 * max(abs(x), abs(y)))): diff.append((x, y, path))
        elif x != y: diff.append((x, y, path))
walk(a, b, [])
print('%d leaves, %d differ' % (n[0], len(diff)))
for d in diff[:12]: print('  ', d)
