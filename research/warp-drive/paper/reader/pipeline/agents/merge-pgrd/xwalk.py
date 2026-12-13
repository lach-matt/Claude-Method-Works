import re, subprocess, hashlib
R = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
raw = subprocess.run(['git', '-C', R, 'show', 'aa184fc7:research/warp-drive/paper/reader/proofs/P-GRD.md'],
                     capture_output=True, check=True).stdout
assert hashlib.md5(raw).hexdigest() == '89589533b2065bba461764920e91e17c'
P = raw.decode('utf-8').split('\n')
end = P.index('### Placement')
lab = {}
for i, l in enumerate(P[:end]):
    for m in re.finditer(r'\{#([a-z]+:[a-z0-9-]+)\}', l):
        assert m.group(1) not in lab
        lab[m.group(1)] = i + 1
rows = []
s = P.index('### Crosswalk rows')
for l in P[s:]:
    if l.startswith('    ') and '\t' in l:
        f = l[4:].split('\t')
        assert len(f) == 4, f
        m = re.fullmatch(r'paper/reader/proofs/P-GRD\.md@PENDING:(\d+)', f[1])
        assert m, f[1]
        n = lab[f[0]]
        print('%-24s file-said %4s  actual %4d' % (f[0], m.group(1), n))
        f[1] = 'paper/reader/proofs/P-GRD.md@aa184fc7:%d' % n
        rows.append('\t'.join(f))
assert [r.split('\t')[0] for r in rows] == list(lab), 'row order != label order in section'
assert len(rows) == 24
xp = R + 'crosswalk/87-ten-l5.tsv'
X = open(xp, encoding='utf-8').read()
assert X.endswith('\n')
X = X[:-1].split('\n')
def note(label, add):
    idx = [k for k, r in enumerate(X) if r.split('\t')[0] == label]
    assert len(idx) == 1
    f = X[idx[0]].split('\t'); assert len(f) == 4
    f[3] = f[3] + add
    X[idx[0]] = '\t'.join(f)
note('thm:tl5-hf', '; sharpened constants in thm:tl5-hfg (P-GRD item 2)')
note('rem:tl5-hf4-level', '; points to rem:tl5-hfg-powers (P-GRD item 3)')
assert X[-1].split('\t')[0] == 'rem:tl5-hf4-level'
X += rows
open(xp, 'w', encoding='utf-8').write('\n'.join(X) + '\n')
print('rows now', len(X))
