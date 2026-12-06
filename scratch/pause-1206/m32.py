import hashlib, sys
P = 'proofs/P-GRD27.md'
CH = 'chapters/87-ten-l5.md'
XW = 'crosswalk/87-ten-l5.tsv'
commit = sys.argv[1]
src = open(P, encoding='utf-8').read()
assert hashlib.md5(src.encode()).hexdigest() == 'd936cea843d8d923a46acff340d648d8'
lines = src.split('\n')
end = lines.index('### Placement')
sec = lines[:end]
while sec and sec[-1] == '':
    sec.pop()
assert sec[0].startswith('### ') and '{#sec:tl5-hfaleph}' in sec[0]
ptr = ("[[sec:tl5-hfaleph]] sharpens the products and the couplings of one level "
       "([[thm:tl5-hfaleph4]], [[thm:tl5-hfaleph]]).")
assert ptr in src
ch = open(CH, encoding='utf-8').read()
assert hashlib.md5(ch.encode()).hexdigest() == '7a84b9cb73e53ce7f10fe3b8bb73e1aa'
body = ch.rstrip('\n')
last = body.split('\n')[-1]
print('last line of rem:tl5-hflambda-what:', last[:100])
body = body + '\n' + ptr + '\n\n' + '\n'.join(sec) + '\n'
open(CH, 'w', encoding='utf-8').write(body)
i = lines.index('### Crosswalk rows')
rows = [l.strip() for l in lines[i + 1:] if l.startswith('    ') and '\t' in l]
assert len(rows) == 15, len(rows)
xw = open(XW, encoding='utf-8').read().rstrip('\n').split('\n')
newrows = []
for r in rows:
    r = r.replace('paper/reader/proofs/P-GRD27.md@PENDING:', 'paper/reader/proofs/P-GRD27.md@%s:' % commit)
    assert '@%s:' % commit in r
    lab, ref = r.split('\t')[:2]
    n = int(ref.rsplit(':', 1)[1])
    assert '{#%s}' % lab in lines[n - 1] or ('#%s' % lab) in lines[n - 1], (lab, n, lines[n - 1][:80])
    newrows.append(r)
open(XW, 'w', encoding='utf-8').write('\n'.join(xw + newrows) + '\n')
h = hashlib.md5(body.encode()).hexdigest()
print('ok', len(body.split('\n')) - 1, len(xw) + len(newrows), h)
assert h == '6a21e38a6e4bbb56249271238b9ee6dd'
