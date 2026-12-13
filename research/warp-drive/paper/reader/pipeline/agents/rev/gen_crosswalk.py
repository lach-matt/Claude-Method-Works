import re, sys
sys.path.insert(0, '.')
from wrap import wrap
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-F123.md'
SRC = 'paper/reader/proofs/P-F123.md@PENDING:%d'
s = open(P, encoding='utf-8').read()
i = s.index('### Crosswalk rows')
body = s[:i]
L = body[:body.index('### Placement')].split('\n')
old_rows = {}
for line in s[i:].split('\n'):
    if line.startswith('    ') and '\t' in line:
        f = line.strip().split('\t'); old_rows[f[0]] = f
kind = {'sec': 'section', 'def': 'Definition', 'lem': 'Lemma', 'eq': 'display', 'prop': 'Proposition', 'thm': 'Theorem',
        'rem': 'Remark', 'cor': 'Corollary'}
note = {
 'lem:tl5-cip-axis': 'class functions smooth at the axes',
 'lem:tl5-cip-data-extend': 'data extended; constraints kept',
 'lem:tl5-cip-dn-form': 'double-null form; agreement with data',
 'def:tl5-cip-development': 'development; M-tilde built',
 'def:tl5-cip-data': 'data as a field on N; constraints; D_s',
 'sec:tl5-cip-staged': 'new; 10 l5 in two stages',
 'cor:tl5-cip-staged': 'two smooth stages; C3 gluing',
 'rem:tl5-cip-regularity': 'stages; obstruction (H1)-(H3)',
 'lem:tl5-cip-jets': 'transverse jets on N0, N1; finite order m',
 'lem:tl5-cip-extend': 'Seeley; C^m gluing; local zero extension',
}
rows = []
for n, line in enumerate(L, 1):
    for m in re.finditer(r'\{#(\w+):([a-z0-9\-]+)\}', line):
        lab = m.group(1) + ':' + m.group(2)
        if lab in old_rows:
            f = old_rows[lab][:]
            f[1] = SRC % n
            if lab in note: f[3] = note[lab]
        else:
            k = 'subsection' if m.group(1) == 'sec' else kind[m.group(1)]
            f = [lab, SRC % n, 'P-F123, ' + k, note[lab]]
        rows.append('    ' + '\t'.join(f))
Pl = body.split('\n')
ln = [k for k, l in enumerate(Pl, 1) if '{#thm:std-cp-rendall}' in l]
assert len(ln) == 1
head = ("### Crosswalk rows\n\nRows for the crosswalk of [[ch:ten-l5]], in its four columns, separated by tabs; the line "
        "numbers are those of this\nfile, at the line that carries the label:\n\n")
app = ("Row for the crosswalk of [[app:standard-results]]:\n\n    " + '\t'.join(['thm:std-cp-rendall', SRC % ln[0],
       'P-F123, Theorem', 'CP12 Theorem 2.1, pp. 3-5, quoted']))
notes = wrap(
"Notes to change in existing rows of the crosswalk of [[ch:ten-l5]]: ch:ten-l5, \"opening: strip beyond the seed; "
"thm:tl5-cip and cor:tl5-cip-staged named (P-F123 text 2)\"; prop:cone-exact, \"closing sentence names "
"lem:tl5-cip-shift (P-F123 text 3)\"; def:tl5-problem, \"the shift beyond v = 1/2 is the solution of Ric_vx = 0, C4 in v "
"and smooth on each stage (lem:tl5-cip-shift; P-F123 text 4)\"; thm:ten-l5, \"(b) extended: for u* < u0 a solution on a "
"strip beyond the seed, of class C3, unique among piecewise smooth ones; closing sentence and proof changed "
"(cor:tl5-cip-staged; P-F123 texts 5-6)\"; sec:tl5-beyond, \"the lead sentence names thm:tl5-cip for (F1)-(F3) (P-F123 "
"text 7)\"; lem:tl5-continuation, \"(F1)-(F3) no longer hypotheses: proved for smooth data in thm:tl5-cip; statement "
"refers to def:tl5-cip-data and eq:tl5-cip-constraints; applies stage by stage at 10 l5 (P-F123 texts 8-10)\"; "
"rem:tl5-beyond, \"retitled; regularity no obstruction (cor:tl5-cip-staged); the obstacle is (H1)-(H3) (P-F123 text "
"11)\". Crosswalk of [[ch:scope]]: sec:scope-ten-l5, \"strip beyond the seed; local theory for smooth data and the "
"stages stated; obstruction (H1)-(H3); shift constraint solved (P-F123 text 12)\". Crosswalk of [[ch:introduction]]: "
"sec:introduction-scope, \"existence also on a strip beyond the seed (P-F123 text 13)\". Crosswalk of [[ch:theorems]]: "
"sec:further-results, \"existence also on a strip beyond the seed (P-F123 text 14)\". The front matter has no crosswalk "
"rows (P-F123 text 15). Crosswalk of [[app:standard-results]]: thm:std-seeley, \"extended by the construction of the "
"proof, p. 625 (P-F123 text 16 (i))\"; thm:std-ctg-neighbourhood, \"[CTG23] pp. 2 and 9 and [CCTW16] pp. 53 and 55 quoted for "
"the data and for the double-null form of the solution (P-F123 text 16 (ii))\"; the new row thm:std-cp-rendall above "
"(P-F123 text 16 (iii)). The bibliography: the title of [CTG23] ends \"in higher dimensions\" (P-F123 text 17 (ii)).")
s = body + head + '\n'.join(rows) + '\n\n' + app + '\n\n' + notes + '\n'
open(P, 'w', encoding='utf-8').write(s)
print(len(rows), 'rows')
