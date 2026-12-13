import hashlib, re, sys
P = 'proofs/P-GRD23.md'
CH = 'chapters/87-ten-l5.md'
XW = 'crosswalk/87-ten-l5.tsv'
commit = sys.argv[1]
src = open(P, encoding='utf-8').read()
assert hashlib.md5(src.encode()).hexdigest() == 'f1ecd35c575c24ede63ef025a6f80b49'
lines = src.split('\n')
end = lines.index('### Placement')
sec = lines[:end]
while sec and sec[-1] == '':
    sec.pop()
assert sec[0].startswith('### ') and '{#sec:tl5-hftheta}' in sec[0]
assert len(sec) == 250, len(sec)
old2 = ("unchanged. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of [[thm:tl5-hfpsi4]] and [[thm:tl5-hfpsi]] are\n"
        "established in this paper for no background at 10 l5.")
new2 = old2 + ("\n[[sec:tl5-hftheta]] enlarges the smallness 𝔰₁^v of the bootstrap "
               "([[thm:tl5-hftheta4]], [[thm:tl5-hftheta]]).")
assert new2 in src
ch = open(CH, encoding='utf-8').read()
assert hashlib.md5(ch.encode()).hexdigest().startswith('0061f4d3')
assert ch.count(old2) == 1
body = ch.rstrip('\n')
assert body.endswith(old2)
body = body[:-len(old2)] + new2
body = body + '\n\n' + '\n'.join(sec) + '\n'
open(CH, 'w', encoding='utf-8').write(body)
i = lines.index('### Crosswalk rows')
rows = [l.strip() for l in lines[i + 1:] if l.startswith('    ') and '\t' in l]
assert len(rows) == 15, len(rows)
xw = open(XW, encoding='utf-8').read().rstrip('\n').split('\n')
newrows = []
for r in rows:
    r = r.replace('paper/reader/proofs/P-GRD23.md@PENDING:', 'paper/reader/proofs/P-GRD23.md@%s:' % commit)
    assert '@%s:' % commit in r
    lab, ref = r.split('\t')[:2]
    n = int(ref.rsplit(':', 1)[1])
    assert '{#%s}' % lab in lines[n - 1] or ('#%s' % lab) in lines[n - 1], (lab, n, lines[n - 1][:80])
    newrows.append(r)
open(XW, 'w', encoding='utf-8').write('\n'.join(xw + newrows) + '\n')
print('ok', len(body.split('\n')), len(xw) + len(newrows))
