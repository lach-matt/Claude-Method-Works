import re, sys, subprocess, hashlib
R = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
blob = subprocess.run(['git', 'show', 'e0b27615:research/warp-drive/paper/reader/proofs/P-HF.md'], cwd=R,
                      capture_output=True, check=True).stdout
assert hashlib.md5(blob).hexdigest() == '593f7309cee01b12fa3b25568132e24c'
P = blob.decode('utf-8').split('\n')
ic = P.index('### Crosswalk rows')
rows = []
for line in P[ic + 1:]:
    if line.startswith('    ') and '\t' in line:
        f = line[4:].split('\t')
        assert len(f) == 4, f
        rows.append(f)
print('rows parsed', len(rows))
# label lines in P-HF
lab = {}
for i, l in enumerate(P, 1):
    for m in re.finditer(r'\{#([a-z]+:[a-z0-9-]+)\}', l):
        if i < P.index('### Placement') + 1:
            assert m.group(1) not in lab
            lab[m.group(1)] = i
print('labels defined in section', len(lab))
new = []
for f in rows:
    m = re.fullmatch(r'paper/reader/proofs/P-HF\.md:(\d+)', f[1]); assert m, f
    n = int(m.group(1))
    assert lab.get(f[0]) == n, (f[0], n, lab.get(f[0]))
    new.append([f[0], 'paper/reader/proofs/P-HF.md@e0b27615:%d' % n, f[2], f[3]])
assert [r[0] for r in new] == sorted(lab, key=lab.get), 'order/set mismatch'
# notes
txt = '\n'.join(P[ic:])
m = re.search(r'Notes to change in existing rows.*?:\s*(.*)$', txt, re.S)
body = ' '.join(m.group(1).split())
notes = re.findall(r'([a-z]+:[a-z0-9-]+), "([^"]*)"', body)
print(notes)
tagmap = {'(P-HF items 3-6)': '(P-HF texts 3-6)', '(P-HF item 7)': '(P-HF text 7)', '(P-HF item 8)': '(P-HF text 8)'}
cw = open(R + 'crosswalk/87-ten-l5.tsv', encoding='utf-8').read()
assert cw.endswith('\n')
L = cw[:-1].split('\n')
T = [l.split('\t') for l in L]
for key, note in notes:
    for old, newtag in tagmap.items():
        if note.endswith(old):
            note = note[:-len(old)] + newtag; break
    else:
        sys.exit('no tag ' + note)
    idx = [i for i, t in enumerate(T) if t[0] == key]; assert len(idx) == 1
    t = T[idx[0]]
    t[3] = (t[3] + '; ' + note) if t[3] else note
    print('NOTE', key, '->', t[3][-200:])
assert T[-1][0] == 'rem:tl5-constants'
T += new
out = '\n'.join('\t'.join(t) for t in T) + '\n'
open(sys.argv[1], 'w', encoding='utf-8').write(out)
print('total rows', len(T) - 1)
