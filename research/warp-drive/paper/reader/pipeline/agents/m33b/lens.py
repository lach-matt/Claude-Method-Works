import sys, os, re
sys.path.insert(0, os.getcwd())
import assemble as a
n, l, p1 = a.number(a.load()); f, c, o, p2 = a.resolve(n, l)
def report(name, lines, lo=0):
    long = [(i + 1, len(x)) for i, x in enumerate(lines) if len(x) > 121]
    mx = max(len(x) for x in lines)
    starts = []
    for i, x in enumerate(lines):
        if i == 0: continue
        prev = lines[i - 1]
        if prev.strip() == '': continue
        if re.match(r'^(\+ |- |\* |> |#|=|\|)', x):
            starts.append((i + 1, x[:70]))
    bs = sum(1 for x in lines if '\\' in x)
    print(name, 'lines', len(lines), 'max', mx, 'over121', long, 'backslash-lines', bs)
    for s in starts: print('   start-hit', s)
for fn in ('chapters/33-s14-constraint-damping.md', 'chapters/34-s15-linearised.md'):
    report(fn, open(fn, encoding='utf-8').read().split('\n'))
report('assembled', f)
# assembled portion of chapter 33 and 34
txt = f
i33 = next(i for i, x in enumerate(txt) if x.startswith('## ') and 'Constraint damping' in x) if any('Constraint damping' in x for x in txt) else None
print('ch33 heading idx', i33)
