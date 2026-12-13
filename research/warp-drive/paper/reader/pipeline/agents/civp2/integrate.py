import re, sys
S = sys.argv[1]
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-CIVP2.md'
s = open(P, encoding='utf-8').read()
body, place = s.split('### Placement', 1)
files = {'ch:localised-data': 'chapters/83-localised-data.md', 'ch:scope': 'chapters/90-scope.md',
         'ch:introduction': 'chapters/01-introduction.md', 'ch:theorems': 'chapters/03-theorems.md',
         'references': 'chapters/98-references.md'}
pairs = re.findall(r'\n\*(\d)\. ([^\n]*?)\*.*?Old:\n\n(.*?)\n\nNew:\n\n(.*?)(?=\n\n\*\d\.|\n\nOld:|\n*$)', place, re.S)
# simpler: walk items
items = re.split(r'\n\n(?=\*\d\. )', place)
def apply(fname, old, new):
    p = S + '/' + fname
    t = open(p, encoding='utf-8').read()
    assert t.count(old) == 1, (fname, old[:50], t.count(old))
    t = t.replace(old, new)
    open(p, 'w', encoding='utf-8').write(t)
for it in items:
    m = re.match(r'\*(\d)\. ', it)
    if not m: continue
    n = int(m.group(1))
    if n in (2, 3, 4, 5, 6, 8):
        f = {2: files['ch:localised-data'], 3: files['ch:localised-data'], 4: files['ch:scope'],
             5: files['ch:introduction'], 6: files['ch:theorems'], 8: files['references']}[n]
        for old, new in re.findall(r'Old:\n\n(.*?)\n\nNew:\n\n(.*?)(?=\n\nOld:|$)', it, re.S):
            apply(f, old, new.rstrip('\n'))
    if n == 7:
        entries = it.split('New:\n\n', 1)[1].rstrip('\n')
        p = S + '/chapters/95-standard-results.md'
        t = open(p, encoding='utf-8').read()
        anchor = '**Theorem {#thm:std-ctg-neighbourhood}**'
        assert t.count(anchor) == 1
        t = t.replace(anchor, entries + '\n\n' + anchor)
        open(p, 'w', encoding='utf-8').write(t)
# insert the section into chapter 83 before sec:loc-kid
p = S + '/chapters/83-localised-data.md'
t = open(p, encoding='utf-8').read()
anchor = '### The static Killing field and the charge {#sec:loc-kid}'
assert t.count(anchor) == 1
t = t.replace(anchor, body.rstrip('\n') + '\n\n' + anchor)
open(p, 'w', encoding='utf-8').write(t)
print('integrated')
