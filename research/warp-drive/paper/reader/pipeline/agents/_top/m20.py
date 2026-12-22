import hashlib, re, sys
P = 'proofs/P-GRD20.md'
CH = 'chapters/87-ten-l5.md'
XW = 'crosswalk/87-ten-l5.tsv'
commit = sys.argv[1]
src = open(P, encoding='utf-8').read()
assert hashlib.md5(src.encode()).hexdigest() == 'dba0dcfac23989739af5c9752a736158'
lines = src.split('\n')
# the section: from line 1 through the line before "### Placement"
end = lines.index('### Placement')
sec = lines[:end]
while sec and sec[-1] == '':
    sec.pop()
assert sec[0].startswith('### ') and '{#sec:tl5-hfj}' in sec[0]
old2 = ("As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of [[thm:tl5-hfa4]] and [[thm:tl5-hfa]] are established in\n"
        "this paper for no background at 10 l5.")
new2 = old2 + ("\n[[sec:tl5-hfj]] varies the forms of the leaves and takes |Ψ|² from both densities "
               "([[thm:tl5-hfj4]], [[thm:tl5-hfj]]).")
assert new2.split('\n')[-1] in src
ch = open(CH, encoding='utf-8').read()
assert ch.count(old2) == 1
body = ch.rstrip('\n')
assert body.endswith(old2)
body = body[:-len(old2)] + new2
body = body + '\n\n' + '\n'.join(sec) + '\n'
open(CH, 'w', encoding='utf-8').write(body)
# crosswalk rows
i = lines.index('### Crosswalk rows')
rows = [l.strip() for l in lines[i + 1:] if l.startswith('    ') and '\t' in l]
assert len(rows) == 12, len(rows)
xw = open(XW, encoding='utf-8').read().rstrip('\n').split('\n')
newrows = []
for r in rows:
    r = r.replace('paper/reader/proofs/P-GRD20.md@PENDING:', 'paper/reader/proofs/P-GRD20.md@%s:' % commit)
    lab, ref = r.split('\t')[:2]
    n = int(ref.rsplit(':', 1)[1])
    assert '{#%s}' % lab in lines[n - 1] or ('#%s' % lab) in lines[n - 1], (lab, n, lines[n - 1][:80])
    newrows.append(r)
open(XW, 'w', encoding='utf-8').write('\n'.join(xw + newrows) + '\n')
print('ok', len(body.split('\n')), len(xw) + len(newrows))
