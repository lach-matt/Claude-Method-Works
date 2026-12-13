import sys, re
SP = sys.argv[1]
ch_p = SP + '/chapters/87-ten-l5.md'
ch = open(ch_p, encoding='utf-8').read()
hf = open('proofs/P-HF.md', encoding='utf-8').read()
hf_sec = hf[:hf.index('### Placement')].rstrip('\n')
pl = hf[hf.index('### Placement'):hf.index('### Crosswalk rows')]
parts = re.split(r'\n\*(\d)\. [^\n]*Old:\n\n', '\n' + pl)
pairs = []
for k in range(1, len(parts), 2):
    old, new = parts[k + 1].split('\nNew:\n\n', 1)
    pairs.append((old.rstrip('\n'), new.rstrip('\n')))
assert len(pairs) == 7, len(pairs)
for old, new in pairs:
    assert ch.count(old) == 1, old[:80]
    ch = ch.replace(old, new)
ch = ch.rstrip('\n') + '\n\n' + hf_sec + '\n'
open(ch_p, 'w', encoding='utf-8').write(ch)
cw_p = SP + '/crosswalk/87-ten-l5.tsv'
cw = open(cw_p, encoding='utf-8').read().rstrip('\n')
t = hf[hf.index('### Crosswalk rows'):]
rows = [l[4:] for l in t.split('\n') if l.startswith('    ') and '\t' in l]
for r in rows:
    assert len(r.split('\t')) == 4, r
open(cw_p, 'w', encoding='utf-8').write(cw + '\n' + '\n'.join(rows) + '\n')
print('applied', len(pairs), 'pairs;', len(rows), 'rows')
