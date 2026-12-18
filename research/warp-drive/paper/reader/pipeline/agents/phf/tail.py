import re, sys
SP = sys.argv[1]
p = 'proofs/P-HF.md'
s = open(p, encoding='utf-8').read()
tailnote = s[s.index('Notes to change in existing rows'):].rstrip('\n')
s = s[:s.index('### Placement')].rstrip('\n')
old = open(SP + '/P-HF.backup.md', encoding='utf-8').read()
notes = {}
for l in old[old.index('### Crosswalk rows'):].split('\n'):
    if l.startswith('    ') and '\t' in l:
        f = l[4:].split('\t'); notes[f[0]] = f[3]
rows = []
for i, l in enumerate(s.split('\n'), 1):
    for m in re.finditer(r'\{#([a-z]+):([a-z0-9-]+)\}', l):
        lab = m.group(1) + ':' + m.group(2)
        kind = {'sec': 'section', 'def': 'Definition', 'lem': 'Lemma', 'prop': 'Proposition', 'thm': 'Theorem',
                'cor': 'Corollary', 'rem': 'Remark', 'eq': 'display'}[m.group(1)]
        rows.append('    %s\tpaper/reader/proofs/P-HF.md:%d\tP-HF, %s\t%s' % (lab, i, kind, notes.get(lab, 'new')))
pl = open(SP + '/placement.md', encoding='utf-8').read().rstrip('\n')
out = (s + '\n\n' + pl + '\n\n### Crosswalk rows\n\nRows for the crosswalk of [[ch:ten-l5]], in its four columns, '
       'separated by tabs, in chapter order; the line numbers\nare those of this file:\n\n' + '\n'.join(rows) +
       '\n\n' + tailnote + '\n')
open(p, 'w', encoding='utf-8').write(out)
print(len(rows))
