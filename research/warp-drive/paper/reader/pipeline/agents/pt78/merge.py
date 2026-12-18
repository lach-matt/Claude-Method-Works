"""Apply the placement of proofs/P-T78.md to a scratch copy of the chapters."""
import re, sys, os
S = os.path.dirname(os.path.abspath(__file__))
M = os.path.join(S, 'merge', 'chapters')
t = open(sys.argv[1], encoding='utf-8').read()
body, place = t.split('### Placement', 1)
place = place.split('### Crosswalk rows')[0]
items = re.split(r'\n(?=\*\d+\. )', place)
item = {int(re.match(r'\*(\d+)\.', it).group(1)): it for it in items if re.match(r'\*\d+\.', it)}
STOPS = ['\n\nThe proof of [[thm:vi-c-2-1]] stands', '\n\n*Note for a later re-basing', '\n\nAfter items 6 and 7',
         '\n\n*14. ']
def oldnew(k):
    it = item[k]
    o = it.split('Old:\n\n', 1)[1].split('\n\nNew', 1)[0]
    n = it.split('\n\nNew', 1)[1].split(':\n\n', 1)[1]
    for st in STOPS:
        n = n.split(st)[0]
    return o.rstrip('\n'), n.rstrip('\n')
def chap(name):
    return os.path.join(M, name)
def replace_once(fn, o, n):
    s = open(fn, encoding='utf-8').read()
    c = s.count(o)
    assert c == 1, (fn, c, o[:80])
    s = s.replace(o, n)
    open(fn, 'w', encoding='utf-8').write(s)
    print('replaced in', os.path.basename(fn), len(o.split('\n')), '->', len(n.split('\n')), 'lines')
files = {2: '32-s13-gauge-potential.md', 5: '34-s15-linearised.md', 6: '46-s27-nonlinear.md',
         7: '46-s27-nonlinear.md', 8: '71-explicit-constants.md', 9: '71-explicit-constants.md',
         10: '71-explicit-constants.md', 11: '90-scope.md', 12: '34-s15-linearised.md', 13: '35-s16-iota-plus.md'}
for k, f in files.items():
    o, n = oldnew(k)
    replace_once(chap(f), o, n)
# item 1: insert the section after the (new) lemma iii-d-7-1, before the zero energy heading
sec = body.split('\n### The linearised gauge-fixed operator at the transition face')[0].rstrip('\n')
fn = chap('32-s13-gauge-potential.md')
s = open(fn, encoding='utf-8').read()
anchor = 'describes the gap. ∎\n\n### The zero energy setting {#sec:iii-d1-1}'
assert s.count(anchor) == 1
s = s.replace(anchor, 'describes the gap. ∎\n\n' + sec + '\n\n### The zero energy setting {#sec:iii-d1-1}')
open(fn, 'w', encoding='utf-8').write(s)
print('inserted section, lines', len(sec.split('\n')))
# item 4: insert lem:tf-lin-reduction before prop:iii-f1-3-3
lem = body.split('**Lemma {#lem:tf-lin-reduction}**', 1)[1]
lem = ('**Lemma {#lem:tf-lin-reduction}**' + lem).rstrip('\n')
fn = chap('34-s15-linearised.md')
s = open(fn, encoding='utf-8').read()
anchor = 'allowed for each ([[thm:i-c-4-3]] (2)). ∎\n\n**Proposition {#prop:iii-f1-3-3}**'
assert s.count(anchor) == 1
s = s.replace(anchor, 'allowed for each ([[thm:i-c-4-3]] (2)). ∎\n\n' + lem + '\n\n**Proposition {#prop:iii-f1-3-3}**')
open(fn, 'w', encoding='utf-8').write(s)
print('inserted lemma, lines', len(lem.split('\n')))
