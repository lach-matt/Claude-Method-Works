import sys, re, subprocess, hashlib
R = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
CH = R + 'chapters/87-ten-l5.md'
CW = R + 'crosswalk/87-ten-l5.tsv'
PF = R + 'proofs/P-XT.md'
COMMIT = 'e280f2f9'

raw = open(PF, 'rb').read()
assert hashlib.md5(raw).hexdigest() == '5fa426c0e7a53e4f7787090732711b2f'
at = subprocess.run(['git', '-C', R, 'show', COMMIT + ':research/warp-drive/paper/reader/proofs/P-XT.md'],
                    capture_output=True, check=True).stdout
assert hashlib.md5(at).hexdigest() == '5fa426c0e7a53e4f7787090732711b2f', 'commit md5 mismatch'
P = raw.decode().split('\n')
if P[-1] == '': P = P[:-1]
L = lambda n: P[n-1]   # 1-based

# subsection: line 1 .. end of rem:tl5-xt-background (line before blank before ### Placement)
pl = P.index('### Placement') + 1
end = pl - 1
while L(end) == '': end -= 1
sub = P[0:end]
assert sub[0].startswith('#### The conditions (X) and (T) at the first stage {#sec:tl5-xt}')
assert any('{#rem:tl5-xt-background}' in s for s in sub)
print('subsection lines 1..%d (%d lines)' % (end, len(sub)))

def block(a, b):
    out = []
    for n in range(a, b+1):
        s = L(n)
        assert s.startswith('    '), (n, s)
        out.append(s[4:])
    return out

def find(lines, start_text, stop):  # indented block starting at line with given text
    i = next(n for n in range(1, len(P)+1) if L(n).strip().startswith(start_text) and L(n).startswith('    '))
    j = i
    while j + 1 <= len(P) and L(j+1).startswith('    '): j += 1
    return i, j

# Item 2
i2 = P.index('*2. The sentence on existence after [[def:tl5-wg-data]] (lines 2151–2153).* Old:') + 1
old2a = i2 + 2; old2b = old2a
while L(old2b+1).startswith('    '): old2b += 1
assert L(old2b+2) == 'New:'
new2a = old2b + 4; new2b = new2a
while new2b+1 <= len(P) and L(new2b+1).startswith('    '): new2b += 1
old2 = block(old2a, old2b); new2 = block(new2a, new2b)
# Item 3
i3 = P.index('*3. The end of the first paragraph of [[sec:tl5-wg-first-stage]] (line 2500).* Old:') + 1
old3a = i3 + 2; old3b = old3a
while L(old3b+1).startswith('    '): old3b += 1
assert L(old3b+2) == 'New:'
new3a = old3b + 4; new3b = new3a
while L(new3b+1).startswith('    '): new3b += 1
old3 = block(old3a, old3b); new3 = block(new3a, new3b)
print('item2 old P-XT %d-%d (%d lines), new %d-%d (%d lines)' % (old2a, old2b, len(old2), new2a, new2b, len(new2)))
print('item3 old P-XT %d-%d (%d lines), new %d-%d (%d lines)' % (old3a, old3b, len(old3), new3a, new3b, len(new3)))

C = open(CH, encoding='utf-8').read()
assert C.endswith('\n')
C = C[:-1].split('\n')

def occurrences(lines, pat):
    k = len(pat)
    return [i for i in range(len(lines)-k+1) if lines[i:i+k] == pat]

o2 = occurrences(C, old2); o3 = occurrences(C, old3)
print('item2 occurrences (1-based):', [x+1 for x in o2]); print('item3 occurrences:', [x+1 for x in o3])
anchor = '[[thm:tl5-wg-data]] the rest. ∎'
head = '### Double-null coordinates for a metric close to the background {#sec:tl5-dn}'
oa = [i for i, s in enumerate(C) if s == anchor]; oh = [i for i, s in enumerate(C) if s == head]
print('anchor occurrences:', [x+1 for x in oa], 'heading:', [x+1 for x in oh])
if len(o2) != 1 or len(o3) != 1 or len(oa) != 1 or len(oh) != 1:
    sys.exit('STOP: an old text does not occur exactly once')
a = oa[0]
assert C[a+1] == '' and C[a+2] == head, 'anchor not followed by blank + heading'
# also cor:tl5-wg-data-first-stage precedes anchor
assert any('{#cor:tl5-wg-data-first-stage}' in C[j] for j in range(a-12, a))
if '--dry' in sys.argv: sys.exit(0)
# apply in reverse order of position
edits = sorted([(o2[0], len(old2), new2), (o3[0], len(old3), new3), (a+2, 0, sub + [''])], key=lambda e: -e[0])
for pos, k, new in edits:
    C[pos:pos+k] = new
open(CH, 'w', encoding='utf-8').write('\n'.join(C) + '\n')
print('chapter written, %d lines' % len(C))
for pat, nm in ((new2, 'item2'), (new3, 'item3'), (sub[:1], 'sub')):
    print(nm, 'now at', [x+1 for x in occurrences(C, pat)])

# crosswalk
ci = P.index('### Crosswalk rows') + 1
rows = [s[4:] for s in P[ci:] if s.startswith('    ')]
assert len(rows) == 21, len(rows)
out = []
for r in rows:
    f = r.split('\t'); assert len(f) == 4, r
    m = re.fullmatch(r'paper/reader/proofs/P-XT\.md@PENDING:(\d+)', f[1]); assert m, f[1]
    n = int(m.group(1))
    atl = at.decode().split('\n')[n-1]
    assert '{#' + f[0] + '}' in atl, (f[0], n, atl)
    f[1] = 'paper/reader/proofs/P-XT.md@%s:%d' % (COMMIT, n)
    out.append('\t'.join(f))
W = open(CW, encoding='utf-8').read()
assert W.endswith('\n'); W = W[:-1].split('\n')
k = [i for i, s in enumerate(W) if s.split('\t')[0] == 'cor:tl5-wg-data-first-stage']; assert len(k) == 1
W[k[0]+1:k[0]+1] = out
open(CW, 'w', encoding='utf-8').write('\n'.join(W) + '\n')
print('crosswalk: %d rows inserted after line %d; now %d rows' % (len(out), k[0]+1, len(W)))
