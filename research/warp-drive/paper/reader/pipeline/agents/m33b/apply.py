"""Apply P-G24b T1-T45 (T41 variant A) then P-RI-1..3 to a reader directory.
usage: python3 apply.py DIR [--dry]   (DIR has chapters/)"""
import re, sys, os, hashlib, json
DIR = sys.argv[1]; DRY = '--dry' in sys.argv
PG = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-G24b.md'
PR = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-RI.md'
C33 = 'chapters/33-s14-constraint-damping.md'; C34 = 'chapters/34-s15-linearised.md'

def sections(path, head_rx, lo, hi):
    L = open(path, encoding='utf-8').read().split('\n')
    s0 = next(i for i, l in enumerate(L) if l.startswith(lo)); s1 = next(i for i, l in enumerate(L) if l.startswith(hi))
    secs = []; cur = None; i = s0
    while i < s1:
        l = L[i]; m = re.match(head_rx, l)
        if m:
            cur = {'id': m.group(1), 'head': l, 'fences': []}; secs.append(cur); i += 1; continue
        if l.startswith('### '):
            cur = None; i += 1; continue
        if cur is not None and l.startswith('```'):
            j = i + 1; body = []
            while not L[j].startswith('```'):
                body.append(L[j]); j += 1
            cur['fences'].append({'start': i + 2, 'body': body}); i = j + 1; continue
        i += 1
    return secs

items = []
for s in sections(PG, r'^### (T\d+)\. ', '## 5. Placement', '## 6. '):
    f = s['fences']
    if s['id'] == 'T41':
        assert len(f) == 4; old, new = f[2], f[3]
    else:
        assert len(f) == 2, s['id']; old, new = f[0], f[1]
    m = re.search(r'\(lines (\d+)–(\d+)\)\s*$', s['head'])
    items.append(('P-G24b', s['id'], C33, old, new, (int(m.group(1)), int(m.group(2)))))
for s in sections(PR, r'^### (P-RI-\d)\. ', '## 4. Placement', '## 5. '):
    f = s['fences']; assert len(f) == 2, s['id']
    m = re.search(r'lines (\d+)–(\d+)\)\s*$', s['head'])
    ch = C34 if 'chapter 34' in s['head'] else C33
    items.append(('P-RI', s['id'], ch, f[0], f[1], (int(m.group(1)), int(m.group(2)))))
ids = [it[1] for it in items if it[0] == 'P-G24b']
assert sorted(ids, key=lambda x: int(x[1:])) == ['T%d' % k for k in range(1, 46)], ids
print('items:', len(items))

chdir = os.path.join(DIR, 'chapters')
files = {f: open(os.path.join(chdir, f), encoding='utf-8').read().split('\n') for f in sorted(os.listdir(chdir)) if f.endswith('.md')}

def find(lines, block):
    n = len(block); return [i for i in range(len(lines) - n + 1) if lines[i:i + n] == block]

# disjointness check at the base, per file
base_pos = {}
for src, tid, ch, old, new, (a, b) in items:
    fn = os.path.basename(ch); hits = find(files[fn], old['body'])
    base_pos[tid] = hits
spans = {}
for src, tid, ch, old, new, ab in items:
    h = base_pos[tid]
    if len(h) == 1:
        spans.setdefault(ch, []).append((h[0], h[0] + len(old['body']) - 1, tid))
for ch, sp in spans.items():
    sp.sort()
    for x, y in zip(sp, sp[1:]):
        if x[1] >= y[0]: print('OVERLAP', ch, x, y)
log = []; stop = False
for src, tid, ch, old, new, (a, b) in items:
    fn = os.path.basename(ch); lines = files[fn]
    hits = find(lines, old['body'])
    allhits = {f: find(L, old['body']) for f, L in files.items()}
    tot = sum(len(v) for v in allhits.values())
    if len(hits) != 1 or tot != 1:
        print('STOP', tid, 'hits in', fn, len(hits), 'all chapters', tot, {k: v for k, v in allhits.items() if v}); log.append((src, tid, ch, None, None, len(old['body']), len(new['body']))); continue
    i = hits[0]
    base_line = base_pos[tid][0] + 1 if len(base_pos[tid]) == 1 else None
    files[fn] = lines[:i] + new['body'] + lines[i + len(old['body']):]
    log.append((src, tid, ch, base_line, (a, b), len(old['body']), len(new['body'])))
    if tid == 'T40':
        print('after P-G24b: ch33 md5', hashlib.md5('\n'.join(files[os.path.basename(C33)]).encode()).hexdigest(), len(files[os.path.basename(C33)]))
# compute new positions: re-find each new body in the final files
res = []
for (src, tid, ch, base_line, ab, no, nn), it in zip(log, items):
    fn = os.path.basename(ch); nh = find(files[fn], it[4]['body'])
    res.append({'src': src, 'id': tid, 'ch': fn[:2], 'given': ab, 'base': base_line, 'old_n': no, 'new_n': nn, 'new_at': [h + 1 for h in nh]})
for r in res: print(r)
for fn in (os.path.basename(C33), os.path.basename(C34)):
    txt = '\n'.join(files[fn])
    print(fn, hashlib.md5(txt.encode('utf-8')).hexdigest(), len(files[fn]))
    if not DRY:
        open(os.path.join(chdir, fn), 'w', encoding='utf-8').write(txt)
json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'apply-log%s.json' % ('-dry' if DRY else '')), 'w'), ensure_ascii=False, indent=0)
