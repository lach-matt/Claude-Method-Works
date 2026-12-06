import hashlib, sys
P = 'proofs/P-RIG0.md'
CH = 'chapters/87-ten-l5.md'
XW = 'crosswalk/87-ten-l5.tsv'
commit = sys.argv[1]
src = open(P, encoding='utf-8').read()
assert hashlib.md5(src.encode()).hexdigest() == 'fb882d5908927bcf20c1cc3dbb10236f'
lines = src.split('\n')
end = lines.index('### Placement')
sec = lines[:end]
while sec and sec[-1] == '':
    sec.pop()
assert sec[0].startswith('### ') and '{#sec:tl5-hfxi}' in sec[0]
old2 = ("recovery constants are formed with 𝔰₁. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of [[thm:tl5-hftheta4]]\n"
        "and [[thm:tl5-hftheta]] are established in this paper for no background at 10 l5.")
ptr = ("[[sec:tl5-hfxi]] states what an evaluation of the constants of [[thm:tl5-hfpsi4]] and [[thm:tl5-hfpsi]] "
       "by bounds needs.")
assert ptr in src
new2 = old2 + '\n' + ptr
ch = open(CH, encoding='utf-8').read()
assert ch.count(old2) == 1
body = ch.rstrip('\n')
assert body.endswith(old2)
body = body[:-len(old2)] + new2
body = body + '\n\n' + '\n'.join(sec) + '\n'
open(CH, 'w', encoding='utf-8').write(body)
i = lines.index('### Crosswalk rows')
rows = [l.strip() for l in lines[i + 1:] if l.startswith('    ') and '\t' in l]
assert len(rows) == 12, len(rows)
xw = open(XW, encoding='utf-8').read().rstrip('\n').split('\n')
newrows = []
for r in rows:
    r = r.replace('paper/reader/proofs/P-RIG0.md@PENDING:', 'paper/reader/proofs/P-RIG0.md@%s:' % commit)
    assert '@%s:' % commit in r
    lab, ref = r.split('\t')[:2]
    n = int(ref.rsplit(':', 1)[1])
    assert '{#%s}' % lab in lines[n - 1] or ('#%s' % lab) in lines[n - 1], (lab, n, lines[n - 1][:80])
    newrows.append(r)
open(XW, 'w', encoding='utf-8').write('\n'.join(xw + newrows) + '\n')
print('ok', len(body.split('\n')), len(xw) + len(newrows))
