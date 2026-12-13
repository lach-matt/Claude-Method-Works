import re, sys, unicodedata
P = sys.argv[1]          # P-I11.md
R = sys.argv[2]          # scratch reader dir
apply = len(sys.argv) > 3 and sys.argv[3] == 'apply'
txt = open(P, encoding='utf-8').read().split('\n')
# locate section 3 and 4
s3 = next(i for i, l in enumerate(txt) if l.startswith('#### 3. Placement'))
s4 = next(i for i, l in enumerate(txt) if l.startswith('#### 4. Why'))
items = []
cur = None
i = s3
while i < s4:
    l = txt[i]
    m = re.match(r'\*Item (\d+)\. (.*)', l)
    if m:
        cur = {'n': int(m.group(1)), 'hdr': l, 'old': None, 'new': None}
        items.append(cur)
        # find chapter file in header (may wrap)
        hdr = l
        j = i + 1
        while 'chapters/' not in hdr and j < s4:
            hdr += ' ' + txt[j]; j += 1
        mm = re.search(r'chapters/([0-9a-z\-]+\.md)', hdr + ' ' + txt[i + 1])
        cur['file'] = mm.group(1)
    if l.strip() in ('```old', '```new'):
        kind = l.strip()[3:]
        j = i + 1
        block = []
        while txt[j].strip() != '```':
            block.append(txt[j]); j += 1
        cur[kind] = block
        i = j
    i += 1
ok = True
files = {}
for it in items:
    f = it['file']
    if f not in files:
        files[f] = open(f'{R}/chapters/{f}', encoding='utf-8').read().split('\n')
    lines = files[f]
    old = it['old']; n = len(old)
    occ = [k for k in range(len(lines) - n + 1) if lines[k:k + n] == old]
    it['occ'] = occ
    print(f"item {it['n']:2d} {f}: old {n} lines, occurrences {len(occ)} at {[o + 1 for o in occ]}; new {len(it['new'])} lines")
    if len(occ) != 1:
        ok = False
    # line length of new lines
    for l in it['new']:
        L = len(l)
        if L > 121:
            print('   LONG', L, l[:60]); ok = False
    for k, l in enumerate(it['new']):
        s = l.lstrip()
        if k > 0 and l and not l.startswith('    ') and re.match(r'(\+ |- |\* |> |#|=|\|)', l):
            print('   BAD START', repr(l[:40])); ok = False
# overlaps
for f in files:
    rngs = sorted((it['occ'][0], it['occ'][0] + len(it['old']), it['n']) for it in items if it['file'] == f and len(it['occ']) == 1)
    for a, b in zip(rngs, rngs[1:]):
        if a[1] > b[0]:
            print('OVERLAP', f, a, b); ok = False
print('ALL OK' if ok else 'PROBLEMS')
if apply and ok:
    for f in files:
        lines = files[f]
        its = sorted([it for it in items if it['file'] == f], key=lambda it: -it['occ'][0])
        for it in its:
            k = it['occ'][0]
            lines[k:k + len(it['old'])] = it['new']
        open(f'{R}/chapters/{f}', 'w', encoding='utf-8').write('\n'.join(lines))
        print('wrote', f)
