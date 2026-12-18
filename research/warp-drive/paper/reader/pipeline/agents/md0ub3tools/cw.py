#!/usr/bin/env python3
"""Crosswalk rows and notes for P-D0 + P-UB3 + R-P-UB3 n1, n2.

usage: cw.py TOOLS_DIR TREE_DIR   (reads TOOLS_DIR/base/*.tsv and the two proof files at their commits)
"""
import re, sys, os, hashlib

tools, tree = sys.argv[1], sys.argv[2]
pd0 = open(os.path.join(tools, 'P-D0@5d862c93.md'), encoding='utf-8').read()
pub3 = open(os.path.join(tools, 'P-UB3@c781c178.md'), encoding='utf-8').read()
assert hashlib.md5(pd0.encode()).hexdigest() == '1265f3bd480c2df7bf0300e8a43d4c4f'
assert hashlib.md5(pub3.encode()).hexdigest() == '00c0b5a11bc2db904135d473bc60b6fb'
PD0, PUB3 = pd0.split('\n'), pub3.split('\n')

def load(f):
    rows = open(os.path.join(tools, 'base', f), encoding='utf-8').read().split('\n')
    assert rows[-1] == '', f
    return [r.split('\t') for r in rows[:-1]]

def find(rows, lab):
    k = [i for i, r in enumerate(rows) if r[0] == lab]
    assert len(k) == 1, (lab, k)
    return k[0]

def append_note(rows, lab, text):
    r = rows[find(rows, lab)]
    assert len(r) == 4, lab
    r[3] = (r[3] + '; ' + text) if r[3] else text

def append_source(rows, lab, src, name):
    r = rows[find(rows, lab)]
    r[1] = r[1] + '; ' + src
    r[2] = r[2] + '; ' + name

# ---- P-D0: the nine new rows (section 7 bullets), sources at 5d862c93 label lines
s7 = PD0.index('## 7. Crosswalk')
s8 = PD0.index('## 8. Checks run')
bul, cur = [], None
for L in PD0[s7:s8]:
    if L.startswith('- '):
        cur = L[2:]; bul.append(cur)
    elif L.startswith('  ') and bul and cur is not None:
        bul[-1] += ' ' + L.strip()
    else:
        cur = None
bul = bul[:9]
lines = {'prop:is-cb-normal': 405, 'eq:is-cb-normal': 410, 'rem:is-cb-open': 444, 'def:is-flat-set': 461,
         'eq:is-flat-d0': 470, 'lem:is-flat-memberships': 472, 'eq:is-flat-memb': 480, 'lem:is-flat-uses': 526,
         'thm:is-flat-serves': 566}
new71 = []
for b in bul:
    f = b.split(' | ')
    assert len(f) == 4, f
    lab, src, name, note = f
    assert src.startswith('paper/reader/proofs/P-D0.md@ace76b95:')
    N = lines[lab]
    assert ('{#%s}' % lab) in PD0[N - 1], (lab, N)
    new71.append([lab, 'paper/reader/proofs/P-D0.md@5d862c93:%d' % N, name, note])
assert [r[0] for r in new71] == list(lines)

c71 = load('71-explicit-constants.tsv')
k = find(c71, 'thm:is-d0')
c71[k + 1:k + 1] = new71

# ---- P-D0: notes to existing rows (section 7, last paragraph)
pd0_notes = [
    ('sec:is', 'P-D0 T1: opening: 𝔡₀ removed from the increments of Λ whatever c_b is (thm:is-flat-serves); the choice of '
               'def:uc-choice takes ℰ^φ_ind, ℰ^(ι,φ)_ind'),
    ('sec:is-smaller', 'P-D0 T2: a term may be recorded relative to a lower order; this removes 𝔡₀ (thm:is-flat-serves)'),
    ('thm:is-d0', 'P-D0 review: title qualified; last sentence of (c) points to thm:is-flat-serves (P-D0 T14, T15)'),
    ('cor:is-flat', 'P-D0 T3: hypothesis c_b = 0 replaced by the index sets of thm:is-flat-serves'),
    ('rem:is-summary', 'P-D0 T4: ℰ^φ_ind, ℰ^(ι,φ)_ind omit 𝔡₀ whatever c_b is, and the choice takes them; c_b at a rotating b '
                       'and the omission of 𝔡₁ not determined'),
    ('rem:uc-offset-d0', 'P-D0 T5: second half: recorded relative to the order 1, the terms of ω̇_b(0, ·) at 2 + 𝔡₀ + ℕ₀ need '
                         'only 1 + 𝔡₀ + ℕ₀; ℰ^φ_ind omits 𝔡₀ whatever c_b is'),
    ('thm:uc-reduction', 'P-D0 T13: (iii) adds μ♭_Z, N_Λ ≤ 3,683,190,611 and k̄_0, l_*, J_* for ℰ^φ_ind, ℰ^(ι,φ)_ind'),
    ('def:uc-choice', 'P-D0 T6–T9: ℰ^φ_ind, ε_K = 9.99·10⁻¹⁴, ε_+ = 9.995·10⁻¹⁴'),
    ('eq:uc-choice', 'P-D0 T6: ε_K = 9.99·10⁻¹⁴, ε_+ = 9.995·10⁻¹⁴'),
    ('lem:uc-admissible', 'P-D0 T6–T9: ℰ^φ_ind, ε_K = 9.99·10⁻¹⁴, ε_+ = 9.995·10⁻¹⁴'),
    ('eq:uc-deltas', 'P-D0 T7: Δβ_0 = 9.97002999·10⁻¹⁴'),
    ('lem:uc-gaps', 'P-D0 T10, T11: also for the index sets of def:uc-choice (ℰ^φ_ind, ℰ^(ι,φ)_ind)'),
    ('lem:uc-lambda', 'P-D0 T12: N̄_Λ = 77,112,616,084'),
    ('thm:tr-transfer', 'P-D0 review: (iii) with the index sets as constructed (P-D0 T16)'),
]
for lab, t in pd0_notes:
    append_note(c71, lab, t)

# ---- P-UB3: the 46 rows of its section 6 (existing labels): source, source name and note appended
info, cur = {}, None
i = 0
while i < len(PUB3):
    m = re.match(r'^#### (U\d+[a-z]?)\. (\S+\.md),', PUB3[i])
    if m:
        cur = m.group(1); info[cur] = {'file': m.group(2)}
    if PUB3[i] == '```new':
        j = i + 1; labs = {}
        while PUB3[j] != '```':
            for kk in re.findall(r'\{#([a-z]+:[a-z0-9\-]+)\}', PUB3[j]):
                labs[kk] = j + 1
            j += 1
        info[cur].update(start=i + 2, labels=labs)
        i = j
    i += 1
cw = {'71-explicit-constants.md': c71, '01-introduction.md': load('01-introduction.tsv'),
      '03-theorems.md': load('03-theorems.tsv'), '90-scope.md': load('90-scope.tsv')}
ub3rows = [l[4:].split('\t') for l in PUB3 if l.startswith('    ') and '\tpaper/reader/proofs/P-UB3.md@PENDING:' in l]
assert len(ub3rows) == 46
moved = []
for lab, src, name, note in ub3rows:
    N = int(src.rsplit(':', 1)[1])
    u = name.split('text ')[1]
    d = info[u]
    assert N == d['start'], (lab, N, d['start'])
    N2 = d['labels'].get(lab, N)
    if N2 != N:
        moved.append((lab, N, N2))
    rows = cw[d['file']]
    append_source(rows, lab, 'paper/reader/proofs/P-UB3.md@c781c178:%d' % N2, name)
    append_note(rows, lab, '%s (P-UB3 text %s)' % (note, u))

# ---- R-P-UB3 nits
append_note(c71, 'prop:uc-dependence',
            'the statement names D_acc and D_NM, not D′_*, as the integers of thm:uc-integer (P-UB3 review n1)')
append_note(c71, 'rem:uc-missing', 'first paragraph also cites cor:is-flat (P-UB3 review n2)')

for f, rows in [('71-explicit-constants.tsv', c71), ('01-introduction.tsv', cw['01-introduction.md']),
                ('03-theorems.tsv', cw['03-theorems.md']), ('90-scope.tsv', cw['90-scope.md'])]:
    for r in rows:
        assert len(r) == 4 and all('\t' not in x and '\n' not in x for x in r), r
    open(os.path.join(tree, 'crosswalk', f), 'w', encoding='utf-8').write('\n'.join('\t'.join(r) for r in rows) + '\n')
print('label lines used in place of the first line of the text:', moved)
