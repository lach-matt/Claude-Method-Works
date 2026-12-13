import sys, re
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad')
from items import *   # chdir to reader, P, L, ITEMS
import hashlib
assert hashlib.md5(open('proofs/P-K.md','rb').read()).hexdigest() == '5258f67d066990c6de53d35be8fcfbd6'

def rd(p): return open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8').write(s)

# --- chapters: old/new texts, whole lines, exactly once
texts = {}
for n, stem, o, nw in ITEMS:
    p = f'chapters/{stem}.md'
    ch = texts.get(p) or rd(p)
    old, new = L(*o), L(*nw)
    key = '\n' + old + '\n'
    c = ('\n' + ch).count(key)
    assert c == 1, (n, c)
    ch = ('\n' + ch).replace(key, '\n' + new + '\n', 1)[1:]
    texts[p] = ch

# --- item 1: the section into chapter 71
p = 'chapters/71-explicit-constants.md'
ch = texts[p]
sec = L(1, 316)
assert P[0].startswith('### The order of the data') and P[315].startswith('and λ_2 are not evaluated') and P[316] == ''
anchor = '\nunder both.\n\n### The first constants of the linear theory {#sec:ec-linear}\n'
assert ch.count(anchor) == 1
ch = ch.replace(anchor, '\nunder both.\n\n' + sec + '\n\n### The first constants of the linear theory {#sec:ec-linear}\n', 1)
texts[p] = ch
for p, s in texts.items():
    wr(p, s)
print('chapters written:', sorted(texts))

# --- crosswalk: new rows
PIN = 'paper/reader/proofs/P-K.md@6de81a35:'
rows_txt = L(441, 460)
blocks = re.split(r'\n\n', rows_txt)
new_rows = []
for b in blocks:
    t = ' '.join(b.split('\n'))
    m = re.match(r'Row (\d)\. (.*)$', t)
    assert m, t
    body = m.group(2)
    assert body.endswith('.')
    body = body[:-1]                     # the listing's full stop; crosswalk notes carry none
    f = body.split('; ', 3)
    assert len(f) == 4, f
    assert f[1].startswith('paper/reader/proofs/P-K.md:')
    f[1] = f[1].replace('paper/reader/proofs/P-K.md:', PIN)
    assert '\t' not in body
    new_rows.append('\t'.join(f))
assert len(new_rows) == 6
p = 'crosswalk/71-explicit-constants.tsv'
cw = rd(p).split('\n')
i = [k for k, r in enumerate(cw) if r.split('\t')[0] == 'eq:uc-d-small']
j = [k for k, r in enumerate(cw) if r.split('\t')[0] == 'sec:ec-linear']
assert len(i) == 1 and len(j) == 1 and j[0] == i[0] + 1
cw[j[0]:j[0]] = new_rows

# --- crosswalk: notes on existing rows
NOTES = [
 ('71-explicit-constants', 'ch:explicit-constants', 'opening states d_1 and K (P-K text 2)'),
 ('03-theorems', 'sec:settling-statement', 'the paragraph after thm:settling states K explicit in d (P-K text 3)'),
 ('46-s27-nonlinear', 'prop:iii-k-1-2', 'k′_k and d_1 counted in prop:uc-data-order (P-K texts 4–5)'),
 ('46-s27-nonlinear', 'thm:iii-k-3-2', 'k′_k and d_1 counted in prop:uc-data-order (P-K texts 4–5)'),
 ('63-own-data', 'thm:own-data', 'd_1, k1 and K* explicit in d (P-K texts 6–7)'),
 ('63-own-data', 'rem:own-half-changes', 'd_1, k1 and K* explicit in d (P-K texts 6–7)'),
 ('90-scope', 'sec:scope-constants', 'K and d_1 explicit in d (P-K texts 8–9)'),
 ('90-scope', 'sec:scope-after', 'K and d_1 explicit in d (P-K texts 8–9)'),
]
cws = {'crosswalk/71-explicit-constants.tsv': cw}
for stem, lab, note in NOTES:
    q = f'crosswalk/{stem}.tsv'
    rows = cws.get(q) or rd(q).split('\n')
    k = [x for x, r in enumerate(rows) if r.split('\t')[0] == lab]
    assert len(k) == 1, (stem, lab)
    f = rows[k[0]].split('\t')
    assert len(f) == 4, (lab, len(f))
    f[3] = (f[3] + '; ' + note) if f[3] else note
    rows[k[0]] = '\t'.join(f)
    cws[q] = rows
for q, rows in cws.items():
    wr(q, '\n'.join(rows))
print('crosswalks written:', sorted(cws))
