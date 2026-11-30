import hashlib, re, sys
P = 'proofs/P-GRD19.md'
CH = 'chapters/87-ten-l5.md'
XW = 'crosswalk/87-ten-l5.tsv'
commit = sys.argv[1]
src = open(P, encoding='utf-8').read()
assert hashlib.md5(src.encode()).hexdigest() == '2026865d4d3f33b10264dab236dd12a4'
lines = src.split('\n')
# the section: from line 1 through the line before "### Placement"
end = lines.index('### Placement')
sec = lines[:end]
while sec and sec[-1] == '':
    sec.pop()
assert sec[0].startswith('### ') and '{#sec:tl5-hfa}' in sec[0]
old2 = ("and 𝔶₀^h, the routes, the thresholds 𝔰₀ and 𝔰₁^v and the rates are unchanged. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]],\n"
        "the hypotheses of [[thm:tl5-hfr4]] and [[thm:tl5-hfr]] are established in this paper for no background at 10 l5.")
new2 = old2 + ("\n[[sec:tl5-hfa]] bounds the transport by the product and splits the face densities "
               "([[thm:tl5-hfa4]], [[thm:tl5-hfa]]).")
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
assert len(rows) == 14, len(rows)
xw = open(XW, encoding='utf-8').read().rstrip('\n').split('\n')
newrows = []
for r in rows:
    r = r.replace('paper/reader/proofs/P-GRD19.md@PENDING:', 'paper/reader/proofs/P-GRD19.md@%s:' % commit)
    lab, ref = r.split('\t')[:2]
    n = int(ref.rsplit(':', 1)[1])
    assert '{#%s}' % lab in lines[n - 1] or ('#%s' % lab) in lines[n - 1], (lab, n, lines[n - 1][:80])
    newrows.append(r)
open(XW, 'w', encoding='utf-8').write('\n'.join(xw + newrows) + '\n')
print('ok', len(body.split('\n')), len(xw) + len(newrows))
