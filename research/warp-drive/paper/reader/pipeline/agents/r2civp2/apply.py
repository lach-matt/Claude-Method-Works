import sys
R, S = sys.argv[1], sys.argv[2]
L = open(R + '/proofs/P-CIVP2.md', encoding='utf-8').read().split('\n')
def blk(a, b): return '\n'.join(L[a-1:b])
reps = [('83-localised-data', (658,659), (663,668)), ('83-localised-data', (672,679), (683,695)),
        ('90-scope', (700,701), (705,707)), ('90-scope', (711,711), (715,721)),
        ('01-introduction', (725,726), (730,732)), ('03-theorems', (736,736), (740,744)),
        ('98-references', (783,785), (789,791))]
for ch, o, n in reps:
    p = S + '/chapters/%s.md' % ch
    t = open(p, encoding='utf-8').read()
    old, new = blk(*o), blk(*n)
    assert t.count(old) == 1, (ch, o)
    t = t.replace(old, new)
    open(p, 'w', encoding='utf-8').write(t)
# item 1
p = S + '/chapters/83-localised-data.md'
t = open(p, encoding='utf-8').read()
h = '### The static Killing field and the charge {#sec:loc-kid}'
assert t.count('\n\n' + h) == 1
sec = blk(1, 631)
t = t.replace('\n\n' + h, '\n\n' + sec + '\n\n' + h)
open(p, 'w', encoding='utf-8').write(t)
# item 7
p = S + '/chapters/95-standard-results.md'
t = open(p, encoding='utf-8').read()
h = '**Theorem {#thm:std-ctg-neighbourhood}**'
assert t.count(h) == 1
t = t.replace(h, blk(749, 778) + '\n\n' + h)
open(p, 'w', encoding='utf-8').write(t)
print('applied')
