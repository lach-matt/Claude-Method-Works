import json, os, glob, sys
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters'
F = '83-localised-data.md'
t = open(os.path.join(P, F), encoding='utf-8').read()
def span(old):
    n = t.count(old)
    if n != 1: return n, None
    i = t.index(old); a = t.count('\n', 0, i) + 1; b = a + old.count('\n')
    return 1, (i, i + len(old), a, b)
root = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
mine = sys.argv[1]
my = [p for p in json.load(open(mine)) if p['file'].endswith(F)]
others = []
for f in sorted(glob.glob(root + '/**/*.json', recursive=True)):
    if os.path.abspath(f) == os.path.abspath(mine) or '/R2-AC/' in f: continue
    try: d = json.load(open(f))
    except Exception: continue
    if isinstance(d, dict): d = d.get('patches', d.get('entries', []))
    if not isinstance(d, list): continue
    for p in d:
        if isinstance(p, dict) and str(p.get('file', '')).endswith(F) and 'old' in p:
            others.append((f.replace(root + '/', ''), p))
print('other entries on', F, ':', len(others))
for f, p in others:
    n, s = span(p['old'])
    print(f"  {f:40} {p.get('id','?'):16} occ={n} lines={s[2:] if s else None}")
for p in my:
    n, s = span(p['old'])
    print('MINE', p['id'], 'occ', n, 'lines', s[2:] if s else None)
    for f, q in others:
        m, r = span(q['old'])
        if s and r and not (r[1] <= s[0] or s[1] <= r[0]):
            print('   OVERLAP (chars) with', f, q.get('id'))
        elif s and r and not (r[3] < s[2] or s[3] < r[2]):
            print('   shares a line with', f, q.get('id'))
        if p['old'] in q['old'] or q['old'] in p['old']:
            print('   substring relation with', f, q.get('id'))
