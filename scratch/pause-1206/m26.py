import hashlib, sys
P = 'proofs/P-RES2.md'
CH = 'chapters/87-ten-l5.md'
XW = 'crosswalk/87-ten-l5.tsv'
commit = sys.argv[1]
src = open(P, encoding='utf-8').read()
assert hashlib.md5(src.encode()).hexdigest() == '05fd0dd6cd7b189813875bb217987027'
lines = src.split('\n')
end = lines.index('### Placement')
sec = lines[:end]
while sec and sec[-1] == '':
    sec.pop()
assert sec[0].startswith('### ') and '{#sec:tl5-hfphi}' in sec[0]
old2 = "bounds of Ψ_I, D̂Ψ_I and H on N. None of these statements changes a constant or a closing condition."
ptr = ("[[sec:tl5-hfphi]] bounds the Lie derivatives of the residual component by component "
       "([[lem:tl5-hfphi-residual]]).")
assert (old2 + '\n' + ptr) in src
ch = open(CH, encoding='utf-8').read()
assert hashlib.md5(ch.encode()).hexdigest() == 'bc1425ddf99bb7ab2a82a14d062f36eb'
assert ch.count(old2) == 1
body = ch.rstrip('\n')
assert body.endswith(old2)
body = body + '\n' + ptr + '\n\n' + '\n'.join(sec) + '\n'
open(CH, 'w', encoding='utf-8').write(body)
i = lines.index('### Crosswalk rows')
rows = [l.strip() for l in lines[i + 1:] if l.startswith('    ') and '\t' in l]
assert len(rows) == 6, len(rows)
xw = open(XW, encoding='utf-8').read().rstrip('\n').split('\n')
newrows = []
for r in rows:
    r = r.replace('paper/reader/proofs/P-RES2.md@PENDING:', 'paper/reader/proofs/P-RES2.md@%s:' % commit)
    assert '@%s:' % commit in r
    lab, ref = r.split('\t')[:2]
    n = int(ref.rsplit(':', 1)[1])
    assert '{#%s}' % lab in lines[n - 1] or ('#%s' % lab) in lines[n - 1], (lab, n, lines[n - 1][:80])
    newrows.append(r)
open(XW, 'w', encoding='utf-8').write('\n'.join(xw + newrows) + '\n')
print('ok', len(body.split('\n')), len(xw) + len(newrows), hashlib.md5(body.encode()).hexdigest())
