import sys, re
sys.path.insert(0, sys.argv[1])
from new_texts_flowed import NEW
SP = sys.argv[1]
ch_p = SP + '/chapters/87-ten-l5.md'
ch = open(ch_p, encoding='utf-8').read()
h29 = open('proofs/P-H29.md', encoding='utf-8').read()
h29_sec = h29[:h29.index('### Placement')].rstrip('\n')
hf = open('proofs/P-HF.md', encoding='utf-8').read()
hf_sec = hf[:hf.index('### Placement')].rstrip('\n')
pl = hf[hf.index('### Placement'):hf.index('### Crosswalk rows')]
# old/new pairs from the placement section
parts = re.split(r'\n\*(\d)\. [^\n]*Old:\n\n', '\n' + pl)
pairs = []
for k in range(1, len(parts), 2):
    body = parts[k + 1]
    old, new = body.split('\nNew:\n\n', 1)
    pairs.append((old.rstrip('\n'), new.rstrip('\n')))
assert len(pairs) == 6, len(pairs)
for old, new in pairs:
    assert ch.count(old) == 1, old[:80]
    ch = ch.replace(old, new)
mark = '### Continuation beyond the seed {#sec:tl5-beyond}'
assert ch.count(mark) == 1
ch = ch.replace(mark, h29_sec + '\n\n' + mark)
ch = ch.rstrip('\n') + '\n\n' + hf_sec + '\n'
open(ch_p, 'w', encoding='utf-8').write(ch)
# crosswalk rows
cw_p = SP + '/crosswalk/87-ten-l5.tsv'
cw = open(cw_p, encoding='utf-8').read().rstrip('\n')
def rows(text):
    t = text[text.index('### Crosswalk rows'):]
    return [l[4:] for l in t.split('\n') if l.startswith('    ') and '\t' in l]
r29, rhf = rows(h29), rows(hf)
for r in r29 + rhf:
    assert len(r.split('\t')) == 4, r
cw = cw + '\n' + '\n'.join(r29 + rhf) + '\n'
open(cw_p, 'w', encoding='utf-8').write(cw)
print('applied', len(pairs), 'pairs;', len(r29), len(rhf), 'rows')
