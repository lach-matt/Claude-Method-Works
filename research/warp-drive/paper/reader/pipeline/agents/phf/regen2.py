import re
p = 'proofs/P-HF.md'
s = open(p, encoding='utf-8').read()
body = s[:s.index('### Placement')].rstrip('\n')
pl = s[s.index('### Placement'):s.index('### Crosswalk rows')]
cwtxt = s[s.index('### Crosswalk rows'):]
tailnote = cwtxt[cwtxt.index('Notes to change in existing rows'):].rstrip('\n')
notes = {}
for l in cwtxt.split('\n'):
    if l.startswith('    ') and '\t' in l:
        f = l[4:].split('\t'); notes[f[0]] = f[3]
notes['lem:tl5-hf-conversions'] = 'khat tilt and the C^2 slice distance eps of thm:tl5-dn'
notes['thm:tl5-hf'] = ('(H1), (H2), (H4) proved, (H3) under the closing condition linear in F; data on N0 carried as data '
                       '(eta0); existence on D^kappa and double-null form via thm:tl5-dn')
notes['rem:tl5-hf-level'] = ('why N >= 5 (estimate) and N >= 6 (proof of (H2)); level 3 gives no pointwise D^2 h for '
                             'thm:tl5-dn; departs from the plan level 3')
# new texts of items 2-7 from the current placement
parts = re.split(r'\n\*(\d)\. [^\n]*Old:\n\n', '\n' + pl)
news = []
for k in range(1, len(parts), 2):
    old, new = parts[k + 1].split('\nNew:\n\n', 1)
    news.append(new.rstrip('\n'))
assert len(news) == 6
ch = open('chapters/87-ten-l5.md', encoding='utf-8').read().split('\n')
def find(prefix, start=0):
    for i in range(start, len(ch)):
        if ch[i].startswith(prefix):
            return i
    raise SystemExit('not found: ' + prefix)
def block(i):
    j = i
    while j < len(ch) and ch[j].strip():
        j += 1
    return i, j
sb = find('### Continuation beyond the seed {#sec:tl5-beyond}')
A = block(sb + 2)
lem = find('**Lemma {#lem:tl5-continuation}**')
endlem = find('Then there is a solution g on D, and y_σ(g) ≤ 2A for every σ ∈ [1/2, v*].', lem)
B = (lem, endlem + 1)
C = block(endlem + 2)
pr = find('*Proof.* First, if 4AB < 1', C[1])
endpr = find('So I = (1/2, v*], and v* ∈ I is the claim. ∎', pr)
D = (pr, endpr + 1)
E = block(endpr + 2)
F = block(find('**Remark {#rem:tl5-beyond}**'))
g0 = find('complement estimate on the high angular modes does not lower the constant at any angular resolution.')
G = (g0, g0 + 3)
assert ch[g0 + 2].endswith('No proof uses these observations.')
last = len(ch)
while not ch[last - 1].strip():
    last -= 1
newG = """complement estimate on the high angular modes does not lower the constant at any angular resolution. At F² = 10^66.9
a closing condition of the form 4F²G ε_r < 1, with ε_r the size of the residual and G the constant of a quadratic
remainder, asks a residual ε_r of order 10⁻⁶⁸/G, against the bounds 3.73 × 10⁻⁵ at points and 5.0 × 10⁻⁴ on sub-boxes
of [[prop:tl5-points]] and [[prop:tl5-boxes-second]]. No proof uses these observations."""
items = [(A, news[0], 'The first paragraph of [[sec:tl5-beyond]]'),
         (B, news[1], 'The statement of [[lem:tl5-continuation]]'),
         (C, news[2], 'The paragraph after the statement of [[lem:tl5-continuation]]'),
         (D, news[3], 'The proof of [[lem:tl5-continuation]]'),
         (E, news[4], 'The paragraph after the proof of [[lem:tl5-continuation]]'),
         (F, news[5], '[[rem:tl5-beyond]]'),
         (G, newG, 'The last three lines of [[rem:tl5-constants]], which uses G and ε_r after item 6 removes the paragraph '
                   'that defined them')]
out = ['### Placement', '',
 'This part and the crosswalk rows below are instructions for merging; they are not chapter text. Line numbers are those',
 'of the chapter sources at the time of writing and serve only to find the place; each old text is quoted exactly, and',
 'each new text replaces it as a whole, with the line breaks shown.', '',
 '*1. Where the section goes.* The section above, from its heading through [[rem:tl5-hf-level]], is inserted at the end',
 'of [[ch:ten-l5]], after the last line of [[rem:tl5-constants]] (line %d), with one blank line before it. It cites' % last,
 '[[lem:tl5-continuation]] in the form of item 3 below, and the labels of the wave-gauge sections (sec:tl5-wg, sec:tl5-dn),',
 'which come before [[sec:tl5-beyond]]; it defines the labels listed in the crosswalk rows, none of which is defined',
 'elsewhere. No number already printed changes.', '']
for n, ((i, j), new, name) in enumerate(items, 2):
    head = '*%d. %s (lines %d–%d).* Old:' % (n, name, i + 1, j)
    out.append(head); out.append('')
    out.extend(ch[i:j]); out.append(''); out.append('New:'); out.append('')
    out.extend(new.split('\n')); out.append('')
plac = '\n'.join(out).rstrip('\n')
rows = []
for i, l in enumerate(body.split('\n'), 1):
    for m in re.finditer(r'\{#([a-z]+):([a-z0-9-]+)\}', l):
        lab = m.group(1) + ':' + m.group(2)
        kind = {'sec': 'section', 'def': 'Definition', 'lem': 'Lemma', 'prop': 'Proposition', 'thm': 'Theorem',
                'cor': 'Corollary', 'rem': 'Remark', 'eq': 'display'}[m.group(1)]
        rows.append('    %s\tpaper/reader/proofs/P-HF.md:%d\tP-HF, %s\t%s' % (lab, i, kind, notes.get(lab, 'new')))
tailnote = tailnote.replace('(P-HF items 3-6)"', '(P-HF items 3-6)"').replace(
    'for a background (P-HF item 7)".', 'for a background (P-HF item 7)"; rem:tl5-constants, "closing condition stated '
    'in its own terms (P-HF item 8)".')
res = (body + '\n\n' + plac + '\n\n### Crosswalk rows\n\nRows for the crosswalk of [[ch:ten-l5]], in its four columns, '
       'separated by tabs, in chapter order; the line numbers\nare those of this file:\n\n' + '\n'.join(rows) + '\n\n'
       + tailnote + '\n')
open(p, 'w', encoding='utf-8').write(res)
print(len(rows), [(x[0][0] + 1, x[0][1]) for x in items], last)
