import re, sys, hashlib, difflib
fn = sys.argv[1]; old = sys.argv[2] if len(sys.argv) > 2 else None
txt = open(fn, encoding='utf-8').read(); L = txt.split('\n')
print('md5', hashlib.md5(txt.encode()).hexdigest(), 'wc -l', txt.count('\n'))
pi = L.index('### Placement'); cw = L.index('### Crosswalk rows')
print('Placement at', pi + 1, 'Crosswalk at', cw + 1)
# labels before Placement
lab = {}
for i in range(pi):
    for m in re.finditer(r'\{#([^}]+)\}', L[i]):
        lab.setdefault(m.group(1), i + 1)
rows = [(i + 1, l) for i, l in enumerate(L) if i > cw and '@PENDING:' in l]
print('labels', len(lab), 'rows', len(rows))
bad = []; seen = []
for ln, l in rows:
    parts = l.strip().split('\t'); key = parts[0]; num = int(re.search(r'@PENDING:(\d+)', l).group(1))
    seen.append(key)
    if lab.get(key) != num: bad.append((key, num, lab.get(key)))
print('row mismatches', bad)
print('labels without rows', [k for k in lab if k not in seen], 'rows without labels', [k for k in seen if k not in lab])
nums = [int(re.search(r'@PENDING:(\d+)', l).group(1)) for _, l in rows]
print('rows in order', nums == sorted(nums))
print('pending', txt.count('[[pending:'), 'slots', txt.count('⟨to be entered⟩'))
print('pending before Placement', '\n'.join(L[:pi]).count('[[pending:'))
long_ = [(i + 1, len(L[i])) for i in range(len(L)) if len(L[i]) > 121 and not (i > cw and '\t' in L[i])]
print('lines > 121 non-TSV', long_)
if old:
    O = open(old, encoding='utf-8').read().split('\n')
    sm = difflib.SequenceMatcher(None, O, L, autojunk=False); added = []
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op != 'equal': added += list(range(b1, b2))
    print('added/changed lines', len(added))
    print('added > 120 non-TSV', [(i + 1, len(L[i])) for i in added if len(L[i]) > 120 and '\t' not in L[i]])
    fs = re.compile(r'^\s*(\+ |- |\* |> |#|=|\|)')
    print('added forbidden starts', [(i + 1, L[i][:30]) for i in added if fs.match(L[i])])
labs = re.findall(r'\{#([^}]+)\}', '\n'.join(L[:pi])) + re.findall(r'\[\[([^\]]+)\]\]', txt)
print('non-lowercase labels', [x for x in labs if x != x.lower()])
# all lines starting with forbidden chars in whole file (context)
fs2 = re.compile(r'^(\+ |\* |> |#|=|\|)')
print('lines starting with + * > # = | (any)', [(i + 1, L[i][:40]) for i in range(len(L)) if fs2.match(L[i].lstrip()) and not L[i].startswith('#')][:20])
