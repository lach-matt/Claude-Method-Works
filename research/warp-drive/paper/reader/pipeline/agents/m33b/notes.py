import re, json
L = open('/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-G24b.md', encoding='utf-8').read().split('\n')
s = next(i for i, l in enumerate(L) if l.startswith('Notes to append to existing rows'))
items = []
for l in L[s + 1:]:
    if l.startswith('- '): items.append(l[2:])
    elif l.startswith('  ') and items: items[-1] += ' ' + l.strip()
    elif l.strip() == '': continue
    else: break
out = []
for it in items:
    m = re.match(r'^([a-z0-9:\-, ]+): "(.*)"$', it)
    assert m, it
    keys = [k.strip() for k in m.group(1).split(',')]
    out.append((keys, m.group(2)))
for k, n in out: print(k, '|', n)
json.dump(out, open('notes.json', 'w'), ensure_ascii=False)
# rows block
s = next(i for i, l in enumerate(L) if l.startswith('New rows for crosswalk'))
f0 = next(i for i in range(s, len(L)) if L[i].startswith('```text'))
f1 = next(i for i in range(f0 + 1, len(L)) if L[i].startswith('```'))
rows = L[f0 + 1:f1]
print(len(rows), [r.count('\t') for r in rows])
json.dump(rows, open('rows.json', 'w'), ensure_ascii=False)
t0 = next(i for i in range(s, len(L)) if L[i].startswith('| new label'))
after = []
for l in L[t0 + 2:]:
    if not l.startswith('|'): break
    a, b = [x.strip() for x in l.strip('|').split('|')]
    after.append((a, b))
print(after)
json.dump(after, open('after.json', 'w'))
