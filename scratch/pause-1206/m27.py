import hashlib, sys
P = 'proofs/P-GRD24.md'
CH = 'chapters/87-ten-l5.md'
XW = 'crosswalk/87-ten-l5.tsv'
commit = sys.argv[1]
src = open(P, encoding='utf-8').read()
assert hashlib.md5(src.encode()).hexdigest() == '3bca259a287eae7afcace914d5e15754'
lines = src.split('\n')
end = lines.index('### Placement')
sec = lines[:end]
while sec and sec[-1] == '':
    sec.pop()
assert sec[0].startswith('### ') and '{#sec:tl5-hfpi}' in sec[0]
ptr = ("[[sec:tl5-hfpi]] sharpens the first-order step and the directional constants "
       "([[thm:tl5-hfpi4]], [[thm:tl5-hfpi]]).")
assert ptr in src
ch = open(CH, encoding='utf-8').read()
assert hashlib.md5(ch.encode()).hexdigest() == '4ce5430951979085ee4dde0f66438b08'
body = ch.rstrip('\n')
last = body.split('\n')[-1]
print('last line of rem:tl5-hfphi-what:', last[:100])
body = body + '\n' + ptr + '\n\n' + '\n'.join(sec) + '\n'
open(CH, 'w', encoding='utf-8').write(body)
i = lines.index('### Crosswalk rows')
rows = [l.strip() for l in lines[i + 1:] if l.startswith('    ') and '\t' in l]
assert len(rows) == 18, len(rows)
xw = open(XW, encoding='utf-8').read().rstrip('\n').split('\n')
newrows = []
for r in rows:
    r = r.replace('paper/reader/proofs/P-GRD24.md@PENDING:', 'paper/reader/proofs/P-GRD24.md@%s:' % commit)
    assert '@%s:' % commit in r
    lab, ref = r.split('\t')[:2]
    n = int(ref.rsplit(':', 1)[1])
    assert '{#%s}' % lab in lines[n - 1] or ('#%s' % lab) in lines[n - 1], (lab, n, lines[n - 1][:80])
    newrows.append(r)
open(XW, 'w', encoding='utf-8').write('\n'.join(xw + newrows) + '\n')
h = hashlib.md5(body.encode()).hexdigest()
print('ok', len(body.split('\n')) - 1, len(xw) + len(newrows), h)
assert h == '35af5ea3bc22bdd339206afc08e7ba07'
