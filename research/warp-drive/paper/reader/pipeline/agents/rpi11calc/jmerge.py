import re, sys
# usage: jmerge.py READER_DIR apply|check FILE:KIND ...
R = sys.argv[1]
apply = sys.argv[2] == 'apply'
specs = sys.argv[3:]

def blocks_pi11(path):
    t = open(path, encoding='utf-8').read().split('\n')
    s = next(i for i, l in enumerate(t) if l.startswith('#### 3. Placement'))
    e = next(i for i, l in enumerate(t) if l.startswith('#### 4. Why'))
    out = []; cur = None; i = s
    while i < e:
        l = t[i]
        m = re.match(r'\*Item (\d+a?)\. ', l)
        if m:
            hdr = l + ' ' + t[i + 1]
            f = re.search(r'chapters/([0-9a-z\-]+\.md)', hdr).group(1)
            cur = {'id': 'P-I11/' + m.group(1), 'file': f, 'old': None, 'new': None}
            out.append(cur)
        i = grab(t, i, cur)
        i += 1
    return out

def blocks_ub(path, tag, start_pat, end_pat):
    t = open(path, encoding='utf-8').read().split('\n')
    s = next(i for i, l in enumerate(t) if l.startswith(start_pat))
    e = next(i for i, l in enumerate(t) if l.startswith(end_pat) and i > s)
    out = []; cur = None; i = s
    while i < e:
        l = t[i]
        m = re.match(r'### ([A-Z][A-Za-z0-9]*)\. .*?([0-9a-z\-]+\.md) lines', l)
        if m:
            cur = {'id': tag + '/' + m.group(1), 'file': m.group(2), 'old': None, 'new': None}
            out.append(cur)
        i = grab(t, i, cur)
        i += 1
    return out

def grab(t, i, cur):
    l = t[i]
    if l.strip() in ('```old', '```new'):
        kind = l.strip()[3:]
        j = i + 1; b = []
        while t[j].strip() != '```':
            b.append(t[j]); j += 1
        if cur[kind] is not None:
            raise SystemExit('two %s blocks in %s' % (kind, cur['id']))
        cur[kind] = b
        return j
    return i

allb = []
for sp in specs:
    path, kind = sp.split(':')
    if kind == 'pi11':
        allb += blocks_pi11(path)
    elif kind == 'ub1':
        allb += blocks_ub(path, 'P-UB1', '## 5. Placement', '## 6.')
    elif kind == 'ub2':
        allb += blocks_ub(path, 'P-UB2', '## 5. The main set', '## 6.')
files = {}
ok = True
for b in allb:
    if b['old'] is None or b['new'] is None:
        print('MISSING block', b['id'], b['old'] is None, b['new'] is None); ok = False; continue
    f = b['file']
    if f not in files:
        files[f] = open(f'{R}/chapters/{f}', encoding='utf-8').read().split('\n')
    L = files[f]; n = len(b['old'])
    occ = [k for k in range(len(L) - n + 1) if L[k:k + n] == b['old']]
    b['occ'] = occ
    if len(occ) != 1:
        print('OCC', b['id'], f, len(occ)); ok = False
    for l in b['new']:
        if len(l) > 121:
            print('LONG', b['id'], len(l)); ok = False
print(len(allb), 'blocks')
by = {}
for b in allb:
    if len(b.get('occ', [])) == 1:
        by.setdefault(b['file'], []).append((b['occ'][0] + 1, b['occ'][0] + len(b['old']), b['id']))
for f, r in sorted(by.items()):
    r.sort()
    print(f, ' '.join('%s@%d-%d' % (x[2], x[0], x[1]) for x in r))
    for a, c in zip(r, r[1:]):
        if a[1] >= c[0]:
            print('OVERLAP', f, a, c); ok = False
print('ALL OK' if ok else 'PROBLEMS')
if apply and ok:
    for f, L in files.items():
        bs = sorted([b for b in allb if b['file'] == f], key=lambda b: -b['occ'][0])
        for b in bs:
            k = b['occ'][0]
            L[k:k + len(b['old'])] = b['new']
        open(f'{R}/chapters/{f}', 'w', encoding='utf-8').write('\n'.join(L))
    print('applied')
