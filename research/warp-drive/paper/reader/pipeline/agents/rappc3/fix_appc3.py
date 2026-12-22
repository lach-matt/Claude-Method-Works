"""R-A-APPC3: the reader's fixed copy of the amended Appendix C.

usage: python3 -I fix_appc3.py SRC OUT
SRC is scratchpad/appc3/P-APPC2.new.md (md5 9801b419...). The script asserts the source md5, applies the fixes of
R-A-APPC3 (m-1 to m-4 and n-2), reflows only the paragraphs it touches, recomputes the PENDING line numbers of the
crosswalk rows from the {#label} lines before '### Placement', and writes OUT.
"""
import hashlib, re, sys, textwrap

src, out = sys.argv[1], sys.argv[2]
raw = open(src, encoding='utf-8').read()
assert hashlib.md5(raw.encode()).hexdigest() == '9801b41928e0c6616ba6e7c1bcef1c66', 'source md5'
L = raw.split('\n')

# ---- m-4: the (2, D*) alternative, appendix text (lines 1250-1252 of the source) ----
old_app = [
    'within the allocated targets formed from either pair meet the closing conditions of the theorem that gives that pair.',
    'The values of f above were formed with 7^(j′/2) √15 ρ⁻¹ in place of the numbers 𝒢^Φ_(j′) of [[lem:tl5-hfphi-residual]]',
    '(b), and are re-formed with these; the numbers 𝒢^ϱ_ij are entered with the certificates',
]
new_app = [
    'within the allocated targets formed from one of the two pairs meet the closing conditions of the theorem that gives',
    'that pair; the outcome of the case states which pair it is held against. The values of f above were formed with',
    '7^(j′/2) √15 ρ⁻¹ in place of the numbers 𝒢^Φ_(j′) of [[lem:tl5-hfphi-residual]] (b), and are re-formed with these;',
    'the numbers 𝒢^ϱ_ij are entered with the certificates',
]
i0 = L.index(old_app[0])
assert L[i0:i0 + 3] == old_app and i0 == 1249, i0
assert L[i0 + 3] == '[[pending:computational-appc-targets]].'
L[i0:i0 + 3] = new_app

# ---- the targets bullet of the Placement: m-1, m-2, m-3, n-2 ----
b0 = L.index('- [[pending:computational-appc-targets]]: the targets of [[sec:appc-outcomes]] are the level-four rule targets of')
b1 = b0 + 1
while L[b1].startswith('  '):
    b1 += 1
assert L[b1].startswith('- [[pending:computational-appc-1a]]'), L[b1][:40]
# keep the bullet's lines before the first one that changes; reflow from there on
k = [j for j in range(b0, b1) if L[j].startswith("  the evaluator's defaults, and on each face of its grid it takes")]
assert len(k) == 1 and k[0] == 1346, k  # 1345 in the source, one line lower after m-4
k = k[0]
bullet = ' '.join(l[2:] for l in L[k:b1])
assert '  ' not in bullet

def rep(s, old, new):
    assert s.count(old) == 1, old
    return s.replace(old, new)

# n-2: the tie rule of the evaluation's choice
bullet = rep(bullet,
    'it takes the option of least 𝔜_(o,t) in its own forms, ∘ among them, with no condition on 𝔜′_(o,t);',
    'it takes the option of least 𝔜_(o,t) in its own forms, ∘ among them, with no condition on 𝔜′_(o,t) (on a tie ∘, '
    'or among the options that of least weight, the first pair before the second);')
# m-1: the diagnostic level is not the optimum's
bullet = rep(bullet,
    'This choice is not admissible where the evaluation measures it, in D_A at its diagnostic level: there 𝔜′_(o,t) '
    'exceeds 𝔜′_(∘,t) at some face by at least 10^0.19 and 10^0.21 in the text\'s form (in D* it is not measured).',
    'This choice is not admissible where the evaluation measures it, in D_A at its diagnostic level 𝔵^z = 0.05, which '
    'is not the optimum\'s 0.14 and 0.06, the option taken depending on 𝔵^z: there 𝔜′_(o,t) exceeds 𝔜′_(∘,t) at some '
    'face by at least 10^0.19 and 10^0.21 in the text\'s form (at the optimum and in D* it is not measured).')
# m-2: whose optimum moved
bullet = rep(bullet,
    'Containment compares the theorems at the same data, and the data differ as well: the optimum has moved in every '
    'case.',
    'Containment compares the theorems at the same data, and the data of these targets differ from round 24\'s as well: '
    'their optimum has moved in every case, while that of the admissible runs has moved in D* only.')
# m-3: the choice fixed at every t on the route of bounding first
bullet = rep(bullet,
    'carries them over, which hold for every choice; its (d), the comparison with index ψ, carries at level four only '
    'for an admissible choice, and so is not used here.',
    'carries them over, which hold for every choice fixed with the other choices; its (d), the comparison with index ψ, '
    'carries at level four only for an admissible choice, and so is not used here. On that route the choice is first '
    'fixed at every t ∈ [−10, u*], each option on a Borel set as [[lem:tl5-hfomega-mixed]] requires, not only on the '
    'faces of the grid, and the targets are formed with it.')

# no break inside "3 × 10⁻⁶", "x = y", "t ∈ [...]" or "(1, D_A)": those spaces are held by \x01 while wrapping
NB = '\x01'
prot = re.sub(r' (×|=|∈) ', lambda m_: NB + m_.group(1) + NB, bullet)
prot = re.sub(r'\((\d), (D_A|D\*)\)', lambda m_: '(' + m_.group(1) + ',' + NB + m_.group(2) + ')', prot)
wrapped = [w.replace(NB, ' ') for w in textwrap.wrap(prot, width=120, initial_indent='  ', subsequent_indent='  ',
                                                     break_long_words=False, break_on_hyphens=False)]
assert ' '.join(w[2:] for w in wrapped) == bullet
bad = re.compile(r'^\s*(\+ |- |\* |> |#|=|\|)')
for w in wrapped:
    assert not bad.match(w), w
L[k:b1] = wrapped

# ---- PENDING numbers of the crosswalk rows ----
pi = L.index('### Placement'); cw = L.index('### Crosswalk rows')
lab = {}
for i in range(pi):
    for m in re.finditer(r'\{#([^}]+)\}', L[i]):
        lab.setdefault(m.group(1), i + 1)
nrow = 0
for i in range(cw + 1, len(L)):
    m = re.match(r'(\s*)([^\t]+)\t(paper/reader/proofs/P-APPC2\.md@PENDING:)(\d+)(\t.*)$', L[i])
    if m:
        L[i] = m.group(1) + m.group(2) + '\t' + m.group(3) + str(lab[m.group(2)]) + m.group(5)
        nrow += 1
assert nrow == 90, nrow
txt = '\n'.join(L)
open(out, 'w', encoding='utf-8').write(txt)
print('wrote', out, 'md5', hashlib.md5(txt.encode()).hexdigest(), 'lines', txt.count('\n'))
