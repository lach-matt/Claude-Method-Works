"""A-APPC3: the round-25 amendment of P-APPC2 (Appendix C), written to a copy. Reads the HEAD file, never writes it.
usage: python3 -I mk_appc3.py SRC OUT"""
import hashlib, re, sys

src, out = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()
assert hashlib.md5(t.encode()).hexdigest() == '65a9059d8ec46d929e942fcbf882654b'
L = t.split('\n')
assert len(L) == 1471 and L[-1] == ''
M = '−'


def wrap(text, first, rest, width=120):
    """Greedy wrap of one paragraph; tokens joined by U+00A0 stay together and are restored as spaces."""
    words, lines, cur, empty = text.split(' '), [], first, True
    for w in words:
        cand = cur + w if empty else cur + ' ' + w
        if empty or len(cand.replace(' ', ' ')) <= width:
            cur, empty = cand, False
        else:
            lines.append(cur)
            cur = rest + w
    lines.append(cur)
    lines = [ln.replace(' ', ' ') for ln in lines]
    for i, ln in enumerate(lines):
        assert len(ln) <= width, (len(ln), ln)
        if i:
            assert ln.startswith(rest) and not re.match(r'^(\+ |- |\* |> |#|=|\|)', ln[len(rest):]), ln
    return lines


def nb(s):
    return s.replace(' ', ' ')


edits = []  # (first line, last line, expected old lines, new lines), 1-based, inclusive


def rng(a, b):
    return L[a - 1:b]


# S7: the crosswalk row of sec:appc-outcomes
old7 = rng(1469, 1469)
o = '(round-24 rule targets / 10, SCOPE-H §2.4, thm:tl5-hfpi4)'
assert old7[0].count(o) == 1
edits.append((1469, 1469, old7, [old7[0].replace(o, '(round-25 rule targets / 10 at the free choice of options, '
                                                     'P-GRD25 §3, thm:tl5-hfomega4; Theta_Omega, U_Omega and the '
                                                     'choice stated)')]))

# S6: the targets item of the Placement
old6 = rng(1325, 1340)
assert old6[0].startswith('- [[pending:computational-appc-targets]]: the targets of')
assert old6[-1] == '  and the numbers 𝒢^ϱ_ij are entered with the certificates.'
new6 = (
    '[[pending:computational-appc-targets]]: the targets of [[sec:appc-outcomes]] are the level-four rule targets of '
    '[[thm:tl5-hfomega4]] (chapter 87, sec:tl5-hfomega, Section 57.41) at the choice of options that '
    '[[sec:appc-outcomes]] states, each the bound divided by ten and rounded down to two decimals. They are P-GRD25 §3\'s '
    'targets for the free choice: from round 25\'s records ZSC in D_A and from SCOPE-H\'s records ZS in D*, which round '
    '25\'s admissible runs ZSY reproduce there to every digit, for f and for ϱ. Each run is at round 24\'s optimum '
    + nb('μ = 10⁻⁵, 3 × 10⁻⁶, 10⁻⁶') + ' and ' + nb('3 × 10⁻⁵') + ' for ' + nb('(1, D_A), (2, D*), (1, D*)') + ' and '
    + nb('(2, D_A),') + ' the rest of the optimum chosen again, with c_* at u* (RIG-S2): 3/8 in D_A and 21/242 in D*, '
    'as the runs print. f is the smaller in all four cases, by 0.373, 0.039, 0.169 and 0.033 decades. The choice is '
    'the evaluation\'s: Θ_Ω and U_Ω are the evaluator\'s defaults, and on each face of its grid it takes the option of '
    'least 𝔜_(o,t) in its own forms, ∘ among them, with no condition on 𝔜′_(o,t); for the option taken its forms bound '
    'the text\'s 𝔜_(o,t) and 𝔜′_(o,t) from above, so the figures are this choice\'s targets or stricter (R-P-GRD25 §7). '
    'At its diagnostic level it takes in D_A the weights 87–121 and 52–87, an order below the 768–1075 and 464–649 of '
    'the admissible runs. Later '
    'sharpenings cannot invalidate these targets: they rest on [[thm:tl5-hfomega4]] alone, which holds for every '
    'choice of options, so a residual within them meets its closing conditions with this choice whatever is proved '
    'later. No containment is claimed for them. [[thm:tl5-hfomega4]] '
    'states that each constant with index Ω is at most the one with index Π it replaces, and that the hypotheses of '
    '[[thm:tl5-hfpi4]] imply its own, only for an admissible choice. This choice is not admissible where the '
    'evaluation measures it, in D_A at its diagnostic level: there 𝔜′_(o,t) exceeds 𝔜′_(∘,t) at some face by at '
    'least 10^0.19 and 10^0.21 in the text\'s form (in D* it is not measured). Nor is the choice of round 25\'s '
    'admissible runs shown admissible in the text\'s sense: the evaluation certifies its condition on 𝔜′ and not '
    'that on 𝔜. Containment compares the theorems at the same data, and the data differ as well: the optimum has moved '
    'in every case, so these targets are not uniformly looser than round 24\'s, and in (2, D*) ϱ_t is 0.137 decades '
    'stricter and f 0.036 looser. A later level-four theorem has targets no stricter than these where it contains '
    '[[thm:tl5-hfomega4]] at this choice and these data; otherwise its targets are formed anew. '
    'Which theorem, which choice and which figures are settled; what stays open is the standing of the evaluation. '
    'As for every earlier set, it takes each constant as its supremum over the grid points of the evaluation (G0w §6; '
    'SCOPE-H and P-GRD25 the same), which is not a bound over the whole domain, and it makes the choice of options on '
    'the faces of its grid only; the appendix text does not say so. The coordinator decides whether the targets of '
    'a certificate may rest on it or the constants are bounded first. By the author\'s decision of 2026-12-04 the '
    'constants are bounded first (proved, not sampled; sec:tl5-hfxi). For this choice that route goes through (a) '
    'and (c) of [[lem:tl5-hfxi-theta]] as [[rem:tl5-hfomega-what]] carries them over, which hold for every choice; '
    'its (d), the comparison with index ψ, carries at level four only for an admissible choice, and so is not used '
    'here. With sec:tl5-hfphi (P-RES2) the values of f are re-formed with the numbers 𝒢^Φ_(j′) of '
    '[[lem:tl5-hfphi-residual]] (b), and the numbers 𝒢^ϱ_ij are entered with the certificates.')
edits.append((1325, 1340, old6, wrap(new6, '- ', '  ')))

# S5: the parameters item: the present target of (1, D_A)
old5 = rng(1305, 1307)
assert old5[0] == "  overlaps on that strip and the corner) against ϱ_t = 1.5 × 10⁻²², G0v's slightly stricter target (now"
assert old5[1].startswith('  10^(−21.54) = 2.9 × 10⁻²²); its weighted bounds')
assert old5[2].endswith('so f, though the smaller target, does not bind. These')
new5 = ("overlaps on that strip and the corner) against ϱ_t = 1.5 × 10⁻²², G0v's stricter target (now "
        + nb('10^(−20.79) = 1.6 × 10⁻²¹);') + ' its weighted bounds, formed at ' + nb('μ = 3 × 10⁻⁶,')
        + " lie 8.7 decades below G0v's f, and by deduction about eight below G0w's f at its " + nb('μ = 10⁻⁵,')
        + ' and further below the present f, looser by 0.58 decades ' + nb('at that μ,') + ' so f, though the smaller target, '
        'does not bind. These')
edits.append((1305, 1307, old5, wrap(new5, '  ', '  ')))

# S4: the Placement's first pending item: (b) of the level-four theorem
old4 = rng(1299, 1299)
assert old4[0].startswith('  [[thm:tl5-hfpi4]]. [[rem:appc-rhs-origin]] is reduced')
edits.append((1299, 1299, old4, [old4[0].replace('[[thm:tl5-hfpi4]]', '[[thm:tl5-hfomega4]]', 1)]))

# S3: the sentence under the table
old3 = rng(1241, 1245)
assert old3[0].startswith('The targets are those of the closing conditions of [[thm:tl5-hfpi4]]')
assert old3[-1] == '[[pending:computational-appc-targets]].'
new3 = ('The targets are those of the closing conditions of [[thm:tl5-hfomega4]] at level four with the constants '
        'evaluated for the three cases [[pending:computational-appc-targets]], formed with '
        + nb('Θ_Ω = {0.3,') + ' 0.5, 0.7, 0.8, 0.9, 0.95, 0.98, 0.995}, with U_Ω the 97 constant functions '
        + nb('10^(7k/96 − 2), k = 0, …, 96,') + ' and with the choice of options of [[lem:tl5-hfomega-mixed]] that '
        'takes for each t the option of least evaluated 𝔜_(o,t), ∘ among them, whatever its 𝔜′_(o,t). The theorem '
        'holds for this choice, as for every choice; its comparison with the constants with index Π, which needs an '
        'admissible choice, is not used. For the case (2, D_A) the targets are ' + nb('ϱ_t = 10^(−20.14)') + ' and '
        + nb('f = 10^(−20.18).') + ' The values of f above were formed with ' + nb('7^(j′/2) √15 ρ⁻¹')
        + ' in place of the numbers 𝒢^Φ_(j′) of [[lem:tl5-hfphi-residual]] (b), and are re-formed with these; the '
        'numbers 𝒢^ϱ_ij are entered with the certificates [[pending:computational-appc-targets]].')
edits.append((1241, 1245, old3, wrap(new3, '', '')))

# S2: the table rows (round 25, the free choice, rounded down to two decimals)
old2 = rng(1237, 1239)
rows = [('(1, D_A)    ', '21.54', '21.55', '20.79', '21.17'),
        ('(2, D*)     ', '24.74', '24.96', '24.88', '24.92'),
        ('(1, D*)     ', '27.92', '28.15', '27.87', '28.04')]
new2 = []
for (case, r0, f0, r1, f1), ln in zip(rows, old2):
    a = f'    {case}10^({M}{r0})  10^({M}{f0})'
    assert ln.startswith(a), ln
    new2.append(f'    {case}10^({M}{r1})  10^({M}{f1})' + ln[len(a):])
edits.append((1237, 1239, old2, new2))

# S1: the rates sentence of sec:appc-norm
old1 = rng(1210, 1210)
assert old1[0].count('(b) of [[thm:tl5-hfpi4]]') == 1
edits.append((1210, 1210, old1, [old1[0].replace('[[thm:tl5-hfpi4]]', '[[thm:tl5-hfomega4]]')]))

# apply bottom-up
for a, b, old, new in sorted(edits, key=lambda e: -e[0]):
    assert L[a - 1:b] == old
    L[a - 1:b] = new

t2 = '\n'.join(L)
for bad in ('hfpi4]] imply', 'hfpsi4'):
    pass
# the only remaining names of index Π's theorem are in the containment sentences of the Placement
pi = L.index('### Placement')
assert 'hfpi' not in '\n'.join(L[:pi]), [i + 1 for i, l in enumerate(L[:pi]) if 'hfpi' in l]

# recompute the PENDING line numbers of the crosswalk rows from the labels before '### Placement'
lab = {}
for i, l in enumerate(L[:pi]):
    for m in re.finditer(r'\{#([^}]+)\}', l):
        lab.setdefault(m.group(1), []).append(i + 1)
ch = []
for k, l in enumerate(L):
    m = re.match(r'^    ([^\t]+)\t(paper/reader/proofs/P-APPC2\.md@PENDING:)(\d+)(\t.*)$', l)
    if m:
        key = m.group(1)
        assert len(lab.get(key, [])) == 1, (key, lab.get(key))
        nl = lab[key][0]
        if nl != int(m.group(3)):
            ch.append((key, int(m.group(3)), nl))
        L[k] = f'    {key}\t{m.group(2)}{nl}{m.group(4)}'
t2 = '\n'.join(L)
open(out, 'w', encoding='utf-8').write(t2)
print('lines', t.count('\n'), '->', t2.count('\n'), '; pending rows changed', len(ch))
for c in ch:
    print('  ', c)
print('md5', hashlib.md5(t2.encode()).hexdigest())
