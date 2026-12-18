#!/usr/bin/env python3
"""Crosswalk rows and notes of proofs/P-F123.md (pinned f4542afa). Usage: xwalk.py PROOF XWDIR"""
import os, re, sys

proof, xw = sys.argv[1], sys.argv[2]
COMMIT = 'f4542afa'
P = open(proof, encoding='utf-8').read().split('\n')

rows = []
for k in list(range(1215, 1245)) + [1248]:
    s = P[k - 1]
    assert s.startswith('    ') and not s.startswith('     '), k
    f = s[4:].split('\t')
    assert len(f) == 4, (k, f)
    lab, src = f[0], f[1]
    m = re.fullmatch(r'paper/reader/proofs/P-F123\.md@PENDING:(\d+)', src)
    assert m, src
    n = int(m.group(1))
    carriers = [i + 1 for i, t in enumerate(P) if '{#' + lab + '}' in t]
    assert carriers == [n], (lab, n, carriers)
    f[1] = f'paper/reader/proofs/P-F123.md@{COMMIT}:{n}'
    rows.append((k, f))
print('rows', len(rows), 'all N verified against the pinned file')

# chapter order of the new ch87 labels equals the file's order
ch87_rows = [f for k, f in rows if k < 1248]
ns = [int(f[1].rsplit(':', 1)[1]) for f in ch87_rows]
assert ns == sorted(ns)


def load(name):
    t = open(os.path.join(xw, name), encoding='utf-8').read()
    assert t.endswith('\n')
    L = [r.split('\t') for r in t[:-1].split('\n')]
    for r in L:
        assert len(r) == 4, (name, r)
    return L


def save(name, L):
    for r in L:
        assert len(r) == 4 and all('\n' not in c for c in r)
    open(os.path.join(xw, name), 'w', encoding='utf-8').write('\n'.join('\t'.join(r) for r in L) + '\n')


def idx(L, lab):
    h = [i for i, r in enumerate(L) if r[0] == lab]
    assert len(h) == 1, (lab, h)
    return h[0]


NOTES = {
    '87-ten-l5.tsv': [
        ('ch:ten-l5', 'opening: strip beyond the seed; thm:tl5-cip and cor:tl5-cip-staged named (P-F123 text 2)'),
        ('prop:cone-exact', 'closing sentence names lem:tl5-cip-shift (P-F123 text 3)'),
        ('def:tl5-problem', 'the shift beyond v = 1/2 is the solution of Ric_vx = 0, C4 in v and smooth on each stage '
                            '(lem:tl5-cip-shift; P-F123 text 4)'),
        ('thm:ten-l5', '(b) extended: for u* < u0 a solution on a strip beyond the seed, of class C3, unique among '
                       'piecewise smooth ones; closing sentence and proof changed (cor:tl5-cip-staged; P-F123 texts 5-6)'),
        ('sec:tl5-beyond', 'the lead sentence names thm:tl5-cip for (F1)-(F3) (P-F123 text 7)'),
        ('lem:tl5-continuation', '(F1)-(F3) no longer hypotheses: proved for smooth data in thm:tl5-cip; statement '
                                 'refers to def:tl5-cip-data and eq:tl5-cip-constraints; applies stage by stage at 10 l5 '
                                 '(P-F123 texts 8-10)'),
        ('rem:tl5-beyond', 'retitled; regularity no obstruction (cor:tl5-cip-staged); the obstacle is (H1)-(H3) '
                           '(P-F123 text 11)'),
    ],
    '90-scope.tsv': [
        ('sec:scope-ten-l5', 'strip beyond the seed; local theory for smooth data and the stages stated; obstruction '
                             '(H1)-(H3); shift constraint solved (P-F123 text 12)'),
    ],
    '01-introduction.tsv': [
        ('sec:introduction-scope', 'existence also on a strip beyond the seed (P-F123 text 13)'),
    ],
    '03-theorems.tsv': [
        ('sec:further-results', 'existence also on a strip beyond the seed (P-F123 text 14)'),
    ],
    '95-standard-results.tsv': [
        ('thm:std-seeley', 'extended by the construction of the proof, p. 625 (P-F123 text 16 (i))'),
        ('thm:std-ctg-neighbourhood', '[CTG23] pp. 2 and 9 and [CCTW16] pp. 53 and 55 quoted for the data and for the '
                                      'double-null form of the solution (P-F123 text 16 (ii))'),
    ],
}

# each note must occur verbatim in the file's notes paragraph (lines 1250-1266), joined with one space
para = ' '.join(P[1249:1266])
for name, lst in NOTES.items():
    for lab, note in lst:
        assert f'{lab}, "{note}"' in para, (lab, note)
print('notes verbatim in the file')

# 87: insert the 30 rows after rem:tl5-how-checked, before sec:tl5-beyond
L = load('87-ten-l5.tsv')
before = len(L) - 1
i = idx(L, 'rem:tl5-how-checked')
assert L[i + 1][0] == 'sec:tl5-beyond'
for r in ch87_rows:
    assert all(x[0] != r[0] for x in L)
L[i + 1:i + 1] = [list(r) for r in ch87_rows]
for lab, note in NOTES['87-ten-l5.tsv']:
    j = idx(L, lab)
    L[j][3] = L[j][3] + '; ' + note if L[j][3] else note
save('87-ten-l5.tsv', L)
print('87:', before, '->', len(L) - 1, 'rows; new rows at lines', i + 2, '-', i + 1 + len(ch87_rows))

# 95: new row after thm:std-ctg-neighbourhood
L = load('95-standard-results.tsv')
before = len(L) - 1
i = idx(L, 'thm:std-ctg-neighbourhood')
r95 = [f for k, f in rows if k == 1248][0]
assert all(x[0] != r95[0] for x in L)
L[i + 1:i + 1] = [list(r95)]
for lab, note in NOTES['95-standard-results.tsv']:
    j = idx(L, lab)
    L[j][3] = L[j][3] + '; ' + note if L[j][3] else note
save('95-standard-results.tsv', L)
print('95:', before, '->', len(L) - 1, 'rows; new row at line', i + 2, 'after', L[i][0], 'before', L[i + 2][0])

for name in ('90-scope.tsv', '01-introduction.tsv', '03-theorems.tsv'):
    L = load(name)
    for lab, note in NOTES[name]:
        j = idx(L, lab)
        L[j][3] = L[j][3] + '; ' + note if L[j][3] else note
        print(name, lab, 'line', j + 1)
    save(name, L)
