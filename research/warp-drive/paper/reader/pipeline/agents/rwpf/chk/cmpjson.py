# R-WPF: compare two json outputs key by key; report every difference except the cost keys.
import json, sys
SKIP = {'wall_s', 'cpu_s', 'VmHWM_MB', 'cpu', 'wall', 'rss_MB', 'cpu_loop_s', 'cpu_total_s'}
a, b = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
diffs = []
def walk(x, y, p):
    if isinstance(x, dict) and isinstance(y, dict):
        for k in sorted(set(x) | set(y)):
            if k in SKIP: continue
            if k not in x or k not in y: diffs.append((p + '/' + k, 'missing in one', '')); continue
            walk(x[k], y[k], p + '/' + k)
    elif isinstance(x, list) and isinstance(y, list):
        if len(x) != len(y): diffs.append((p, 'length %d vs %d' % (len(x), len(y)), '')); return
        for i, (u, v) in enumerate(zip(x, y)): walk(u, v, p + '[%d]' % i)
    elif isinstance(x, (int, float)) and isinstance(y, (int, float)) and not isinstance(x, bool):
        if x != y:
            r = abs(x - y) / max(abs(x), abs(y), 1e-300)
            diffs.append((p, '%r vs %r' % (x, y), 'rel %.2e' % r))
    elif x != y:
        diffs.append((p, '%r vs %r' % (str(x)[:80], str(y)[:80]), ''))
walk(a, b, '')
print('%d differences (cost keys skipped)' % len(diffs))
for d in diffs[:int(sys.argv[3]) if len(sys.argv) > 3 else 60]: print(' ', *d)
