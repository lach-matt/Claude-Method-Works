import json, sys, math
a = json.load(open(sys.argv[1])); b = json.load(open(sys.argv[2]))
A = a[list(a)[0]]; B = b[list(b)[0]]
def walk(x, y, path, out):
    if isinstance(x, dict):
        for k in set(x) | set(y):
            if k not in x or k not in y: out.append((path + '/' + str(k), 'missing')); continue
            walk(x[k], y[k], path + '/' + str(k), out)
    elif isinstance(x, list):
        if len(x) != len(y): out.append((path, 'len %d %d' % (len(x), len(y)))); return
        for i, (p, q) in enumerate(zip(x, y)): walk(p, q, path + '[%d]' % i, out)
    else:
        if x != y:
            if isinstance(x, float) and isinstance(y, float) and (math.isnan(x) and math.isnan(y)): return
            out.append((path, '%r %r' % (x, y)))
out = []; walk(A, B, '', out)
print('keys', len(A), len(B), 'differences', len(out)); print(out[:10])
