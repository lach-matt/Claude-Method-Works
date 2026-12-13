"""A-APPC4: build P-APPC2.new.md from proofs/P-APPC2.md (md5 e2abed38...) by exact, asserted replacements.
usage: python3 mk_appc4.py SRC OUT"""
import hashlib, re, sys

SRC, OUT = sys.argv[1], sys.argv[2]
raw = open(SRC, 'rb').read()
assert hashlib.md5(raw).hexdigest() == 'e2abed38b657e34bf458ba9435b9e351', 'source md5'
T = raw.decode('utf-8')
assert T.count('\n') == 1510

BAD = ('+ ', '- ', '* ', '> ', '#', '=', '|')


def wrap(text, width=120, first='', cont=''):
    """Greedy wrap; no continuation line may start with a forbidden prefix; pairs such as (1, D_A) and
    numbers such as 3 × 10⁻⁶ are kept on one line (joined by a no-break space while wrapping)."""
    NB = ' '
    assert NB not in text
    text = re.sub(r'\(([^()\s]+), ([^()\s]+)\)', lambda m_: '(%s,%s%s)' % (m_.group(1), NB, m_.group(2)), text)
    text = re.sub(r'(\d) × (10)', r'\1' + NB + '×' + NB + r'\2', text)
    out = _wrap(text, width, first, cont)
    return out.replace(NB, ' ')


def _wrap(text, width, first, cont):
    words = text.split(' ')
    assert all(words), 'double space in %r' % text[:60]
    lines, cur, empty = [], first, True
    for w in words:
        if empty:
            cur = cur + w; empty = False
        elif len(cur + ' ' + w) <= width:
            cur = cur + ' ' + w
        else:
            lines.append(cur); cur = cont + w
    lines.append(cur)
    # repair: move words so that no continuation line starts with a forbidden prefix
    changed = True
    while changed:
        changed = False
        for i in range(1, len(lines)):
            body = lines[i][len(cont):]
            if body.startswith(BAD):
                prev = lines[i - 1]; k = prev.rfind(' ')
                assert k > len(first if i == 1 else cont), 'cannot repair'
                lines[i - 1] = prev[:k]; lines[i] = cont + prev[k + 1:] + ' ' + body
                changed = True
        for i in range(len(lines) - 1):                       # re-greedy overflow after a move
            if len(lines[i + 1]) > width:
                body = lines[i + 1]; k = body.rfind(' ', 0, width + 1)
                rest = body[k + 1:]
                lines[i + 1] = body[:k]
                if i + 2 < len(lines):
                    lines[i + 2] = cont + rest + ' ' + lines[i + 2][len(cont):]
                else:
                    lines.append(cont + rest)
                changed = True
    for l in lines: assert len(l) <= width, (len(l), l)
    return '\n'.join(lines)


def rep(old, new, n=1):
    global T
    c = T.count(old)
    assert c == n, (c, old[:80])
    T = T.replace(old, new)


# ---- 1. sec:appc-norm, the rates sentence (line 1210) ----
rep('at level four those of [[def:tl5-hf4-constants]] and (b) of [[thm:tl5-hfomega4]]),\n',
    'at level four those of [[def:tl5-hf4-constants]] and (b) of [[thm:tl5-hfaleph4]]),\n')

# ---- 2. the table of sec:appc-outcomes ----
rep('    (1, D_A)    10^(−20.79)  10^(−21.17)  2 × 2', '    (1, D_A)    10^(−20.47)  10^(−20.62)  2 × 2')
rep('    (2, D*)     10^(−24.88)  10^(−24.92)  2 × 2', '    (2, D*)     10^(−24.66)  10^(−24.70)  2 × 2')
rep('    (1, D*)     10^(−27.87)  10^(−28.04)  3 × 2', '    (1, D*)     10^(−27.53)  10^(−27.70)  3 × 2')

# ---- 3. the paragraph under the table ----
i0 = T.index('The targets are those of the closing conditions of [[thm:tl5-hfomega4]] at level four')
i1 = T.index('the numbers 𝒢^ϱ_ij are entered with the certificates\n[[pending:computational-appc-targets]].\n', i0)
i1 += len('the numbers 𝒢^ϱ_ij are entered with the certificates\n')
P = ('The targets are those of the closing conditions of [[thm:tl5-hfaleph4]] at level four with the constants with index ℵ '
     'evaluated for the three cases [[pending:computational-appc-targets]], formed with Θ_Ω = {0.3, 0.5, 0.7, 0.8, 0.9, 0.95, '
     '0.98, 0.995}, with U_Ω the 97 constant functions 10^(7k/96 − 2), k = 0, …, 96, and with the choice of options of '
     '[[lem:tl5-hfomega-mixed]] that takes for each t the option of least evaluated 𝔜^Λ_(o,t) of [[lem:tl5-hflambda-mixed]], '
     '∘ among them, whatever its 𝔜′_(o,t). The theorem holds for this choice, as for every choice; its comparison with the '
     'constants with index Π, which needs a choice admissible in products, is not used. For the case (2, D_A) the targets '
     'are ϱ_t = 10^(−19.41) and f = 10^(−19.53). The values of f above were formed with 7^(j′/2) √15 ρ⁻¹ in place of the '
     'numbers 𝒢^Φ_(j′) of [[lem:tl5-hfphi-residual]] (b), and are re-formed with these; the numbers 𝒢^ϱ_ij are entered with '
     'the certificates')
PW = wrap(P)
assert PW.count('[[pending:') == 1
T = T[:i0] + PW + '\n' + T[i1:]

# ---- 4. the parameters table and the sentence after it ----
rep('    (1, D_A)   32 × 30     (26, 39)     0–15, 16–23, 24–27, 28–29, 30, 31: M = 184     (9, 25)      (104, 136)    52\n',
    '    (1, D_A)   32 × 30     (26, 39)     0–15: M = 184;                                 (9, 25)      (104, 136)    52\n'
    '                                        16–23, 24–27, 28–29, 30, 31: M = 184           (9, 50)\n')
rep('For the case (2, D_A) the parameters of (1, D_A) serve, with M = 168 and p = 55.\n',
    wrap('In the case (1, D_A) the segment of the columns 0–15 has the counts (N_o, N_i) = (9, 25) and the other five '
         'segments have (9, 50); in the other two cases every segment has the counts of its row. For the case (2, D_A) the '
         'parameters of (1, D_A) serve, with M = 168 and p = 55.') + '\n')

# ---- 5. Placement, item 2, first bullet ----
rep('[[def:tl5-hf4-constants]] and (b) of\n  [[thm:tl5-hfomega4]]. [[rem:appc-rhs-origin]]',
    '[[def:tl5-hf4-constants]] and (b) of\n  [[thm:tl5-hfaleph4]]. [[rem:appc-rhs-origin]]')

# ---- 6. Placement, the parameters item ----
rep('10^(−20.79) = 1.6 × 10⁻²¹); its weighted bounds', '10^(−20.47) = 3.4 × 10⁻²¹); its weighted bounds')
rep('further below the present f, looser by 0.58 decades', 'further below the present f, looser by 1.13 decades')
old_tail = ('  before segment 0 (the spot value "G_R after the N_Ray sweeps" records it). N_o, N_i are fixed once the iteration\'s\n'
            '  convergence is measured at the production M in every row; the remark [[rem:appc-rule-defined]] is then checked by the\n'
            '  execution itself.\n')
NT = ('before segment 0 (the spot value "G_R after the N_Ray sweeps" records it). For (1, D_A) the counts N_o and N_i are '
      'fixed per segment, as [[sec:appc-parameters]] now states, by the coordinator\'s decision of 2026-12-06 (PROD-PREP), '
      'which the author may overrule. Measured, at the production M = 184 and in the rule\'s own arithmetic: segment 0, '
      'columns 0–15 in all 30 rows (480 cells), at (9, 25), where every outer step gains at least 3.3 decades (median 8.1) '
      'and the defect before the ninth and last correction is at most 1.22 × 10⁻⁵⁶; it exceeds the cell criterion 10⁻⁵⁷, '
      'two decades inside the accuracy 10⁻⁵⁵ that p = 52 needs, at three cells of column 15, which were accepted because '
      'the least gain of a step puts them below 10⁻⁵⁹ after that correction (deduced, not measured); and column 16, rows '
      '0–7, from segment 0\'s hand-off, at (11, 25) and (11, 50), where the defect after eight steps is 1.3 × 10⁻⁶² to '
      '1.7 × 10⁻⁵⁶ and 1.5 × 10⁻⁷⁷ to 9.6 × 10⁻⁷³, so that (9, 50) leaves it below 10⁻⁷² there. Extrapolated: the gain per '
      'step at N_i = 25 falls with the column (median 9.0 decades in column 0, 7.6 in column 15), so (9, 25) would miss '
      '10⁻⁵⁵ in columns 16–31, and (9, 50) is taken for all five segments of those columns on that trend; rows 8–29 of '
      'column 16 and the columns 17–31 were not measured before the choice. The production of segment 1 at (9, 50) checks '
      'it cell by cell (in the first eight cells it finished, in columns 16–18, the last defect is at most 1.3 × 10⁻⁷², '
      '2026-12-06, 04:10 UTC), and [[rem:appc-rule-defined]] is then checked by the execution itself. For (2, D_A), whose '
      'parameters are those of (1, D_A) at M = 168, and for (2, D*) and (1, D*) the counts stay provisional until they are '
      'measured in the same way.')
rep(old_tail, wrap(NT, first='  ', cont='  ') + '\n')

# ---- 7. Placement, the targets item ----
j0 = T.index('- [[pending:computational-appc-targets]]: the targets of [[sec:appc-outcomes]] are the level-four rule targets of\n')
j1 = T.index('- [[pending:computational-appc-1a]], [[pending:computational-appc-2d]]', j0)
assert T[j0:j1].endswith('  the numbers 𝒢^ϱ_ij are entered with the certificates.\n')
TG = ('[[pending:computational-appc-targets]]: the targets of [[sec:appc-outcomes]] are the level-four rule targets of '
      '[[thm:tl5-hfaleph4]] (chapter 87, sec:tl5-hfaleph, Section 57.43) at the choice that [[sec:appc-outcomes]] states, '
      'each the bound divided by ten and rounded down to two decimals. They are COMB27\'s (2026-12-06), read from its '
      'records ZSC (suffix XSC) in all four cases: the constants with index ℵ, with every sharpening of rounds 25 to 27 at '
      'level four (𝔨_dir^Λ, 𝔛^Λ_(1,t) and 𝔜^Λ_(o,t) of sec:tl5-hflambda, α_𝔄^(j,ν′,ℵ) and 𝔎^ℵ of sec:tl5-hfaleph), and with '
      'the four inputs DZ1, ZT, DZ2 and the Gram 𝔷 taken at each grid point from the bounds that DZ-FIX2 proves there. '
      'Each run is at the μ of the present pins, 10⁻⁵, 3 × 10⁻⁶, 10⁻⁶ and 3 × 10⁻⁵ for (1, D_A), (2, D*), (1, D*) and '
      '(2, D_A), the rest of the data chosen again by the evaluation\'s rule, with c_* at u* (RIG-S2): 3/8 in D_A and '
      '21/242 in D*, as the runs print. In the same order the data of the figures are θ = 0.6875, 0.8125, 0.75 and 0.75, '
      'ϑ₁ = 0.005613, 0.001289, 0.004297 and 0.001871, ϑ₂ = 0.03, 0.03, 0.1 and 0.01, s_b = 3 × 10⁻⁴, 10⁻⁴, 10⁻³ and '
      '10⁻⁴, split 0.99, 0.95, 0.95 and 0.99, 𝔵^z = 0.2, 0.8, 0.65 and 0.25, and r = 0.001 and c_r = 1 in all four (the '
      'evaluation\'s names where the text has none). In three cases these are the rule\'s optimum. Against the data of the '
      'present pins they have moved in D_A, in (1, D_A) in ϑ₁, ϑ₂, s_b and 𝔵^z and in (2, D_A) in θ, ϑ₁, ϑ₂ and 𝔵^z, and not '
      'in D*. For (2, D*) the table '
      'takes the record\'s row for θ = 0.8125, the present pins\' θ, whose data are the pins\' own; the rule\'s optimum has '
      'θ = 0.875, split 0.9 and 𝔵^z = 0.45, the rest the same. f rounds down to 10^(−24.70) in both rows, and this row\'s '
      'ϱ_t is 0.034 decades looser (10^(−24.66) against 10^(−24.70)) for an f 0.0016 decades stricter in the record\'s '
      'digits, so its pair is the looser one as printed, and both of its targets come from that one row. f is the smaller '
      'in all four cases, by 0.150, 0.039, 0.169 and 0.121 decades. The runs ZSY, which take only options that pass the '
      'condition on 𝔜′ of admissibility in products, tested in the text\'s forms on the faces of the grid, print the same '
      'targets in all four cases. The choice is the evaluation\'s: Θ_Ω and U_Ω are the evaluator\'s defaults, and on each '
      'face of its grid it takes the option of least 𝔜^Λ_(o,t) in its own forms, ∘ among them, with no condition on '
      '𝔜′_(o,t) (on a tie ∘, or among the options that of least weight, the first pair before the second); its forms bound '
      'the text\'s 𝔛^Λ_(1,t), and the text\'s 𝔜^Λ_(o,t) and 𝔜′_(o,t) of the option taken, from above (R-P-GRD25 §7, '
      'P-GRD26 §3), so the figures are this choice\'s targets or stricter. The sections sec:tl5-hflambda and '
      'sec:tl5-hfaleph add no other option at level four (υ ranges more widely only for N ≥ 6). These targets rest on '
      '[[thm:tl5-hfaleph4]] alone, which holds for every choice of options ([[rem:tl5-hfaleph-what]]), so a residual within '
      'them meets its closing conditions with this choice whatever is proved later. For every choice the theorem\'s '
      'constants are at most those of [[thm:tl5-hflambda4]] formed with the same choice and, through them, those of '
      '[[thm:tl5-hfomega4]]; so at this choice and these data neither of those theorems has targets looser than these. Its '
      'comparison with the constants with index Π holds only for a choice admissible in products '
      '([[lem:tl5-hflambda-mixed]]); it is not used, and no containment of [[thm:tl5-hfpi4]] is claimed. Of that '
      'admissibility the evaluation shows the condition on 𝔜 at every face of its grid and at every level 𝔵^z it takes, '
      'the evaluated 𝔜^Λ_(o,t) of the option taken lying at least 0.32 decades below a lower bound of 𝔜_(∘,t); the '
      'condition on 𝔜′ it does not test in ZSC, where at its diagnostic level 𝔵^z = 0.05 the option taken exceeds ∘ in '
      '𝔜′_(o,t), in the text\'s form, by up to 10^0.24, 10^0.26, 10^0.27 and 10^0.21 at some face, in the same order of the '
      'cases, which the condition asks '
      '𝔛^Λ_(1,t) to make up against 𝔛^u_(1,t) [𝔨₂]_t^(1/2) at the same face. The runs ZSY test it, on the faces of the grid '
      'only. A later level-four theorem has targets no stricter than these where it contains [[thm:tl5-hfaleph4]] at this '
      'choice and these data; otherwise its targets are formed anew. Against the present pins the new targets are looser in '
      'both, in ϱ_t and f by 0.320 and 0.543 decades for (1, D_A), 0.221 and 0.221 for (2, D*), 0.336 and 0.336 for '
      '(1, D*) and 0.730 and 0.643 for (2, D_A) (differences of the bounds in the records\' digits). For (2, D*) they are '
      'looser as well than round 24\'s pair of [[thm:tl5-hfpi4]] (ϱ/10 = 10^(−24.7404) and f/10 = 10^(−24.9515), SCOPE-H '
      '§2.4), by 0.084 and 0.257, a comparison across two evaluations; that pair was allowed in the previous revision only '
      'because neither pair was looser in both, and it is withdrawn. Which theorem, which choice and which figures are '
      'settled; what stays open is the standing of the evaluation. Of its inputs, DZ1, ZT, DZ2 and 𝔷 are proved at each '
      'grid point it takes, on that point\'s thin box, and nothing is proved between grid points. It takes each constant as '
      'its maximum over those grid points (G0w §6; SCOPE-H, P-GRD25 and COMB27 the same), a sampled supremum of proved '
      'point values and not a bound over the whole domain; its set, u ≤ u* for all v and x, contains D^κ properly, so its '
      'constants are at least those over the grid points of D^κ. The |D̂T| of ϰ₀ and of the balance of the zeroth-order '
      'step is the approximant\'s own value at the point, which lies inside its proved enclosure, not that enclosure; its '
      'faces are slices of constant u, not the tilted faces Σ₁(t, v*) of the text; and it makes the choice of options on '
      'the faces of its grid only. The appendix text does not say so. The coordinator decides whether the targets of a '
      'certificate may rest on it or the constants are bounded first. By the author\'s decision of 2026-12-04 the '
      'constants are bounded first (proved, not sampled; sec:tl5-hfxi). For this choice that route goes through (a) and '
      '(c) of [[lem:tl5-hfxi-theta]] as [[rem:tl5-hfaleph-what]] carries them over, through [[rem:tl5-hflambda-what]], '
      'which hold for every choice fixed with the other choices; its (d), the comparison with index ψ, carries at level '
      'four only for a choice admissible in products, and so is not used here. On that route the choice is first fixed at '
      'every t ∈ [−10, u*], each option on a Borel set as [[lem:tl5-hfomega-mixed]] requires, not only on the faces of the '
      'grid, and the targets are formed with it. With sec:tl5-hfphi (P-RES2) the values of f, which COMB27 still forms '
      'with 7^(j′/2) √15 ρ⁻¹, are re-formed with the numbers 𝒢^Φ_(j′) of [[lem:tl5-hfphi-residual]] (b), and the numbers '
      '𝒢^ϱ_ij are entered with the certificates.')
T = T[:j0] + wrap(TG, first='- ', cont='  ') + '\n' + T[j1:]

# ---- 8. the crosswalk row for sec:appc-outcomes ----
m = re.search(r'^(    sec:appc-outcomes\tpaper/reader/proofs/P-APPC2\.md@PENDING:\d+\tP-APPC2, section\t)(.*)$', T, re.M)
assert m and m.group(2).startswith('targets rho_t (bound of rho / 10)')
NEWDESC = ('targets rho_t (bound of rho / 10) and f (2f S_0[G] = bound of S[s_4] / 10) per case (COMB27 rule targets / 10 of '
           'thm:tl5-hfaleph4, records ZSC with DZ1, ZT, DZ2 and the Gram z proved at the grid points; Theta_Omega, U_Omega '
           'and the choice by least Y^Lambda stated; (2, D*) at the present pins\' choice; the round-24 alternative of '
           'thm:tl5-hfpi4 withdrawn); B^Xi_ij against f_ij, B^rho_ij against rho_ij; f to be re-formed with G^Phi_(j\'); '
           'outcomes pending')
T = T[:m.start(2)] + NEWDESC + T[m.end(2):]

# ---- 9. PENDING line numbers from the {#label} occurrences before '### Placement' ----
L = T.split('\n')
ip = L.index('### Placement')
pos = {}
for n, l in enumerate(L[:ip], 1):
    for lab in re.findall(r'\{#([^}]+)\}', l):
        assert lab not in pos, lab
        pos[lab] = n
rows = 0
for k, l in enumerate(L):
    mm = re.match(r'^    ([^\t]+)\tpaper/reader/proofs/P-APPC2\.md@PENDING:(\d+)\t', l)
    if mm:
        lab = mm.group(1); assert lab in pos, lab
        L[k] = l.replace('@PENDING:%s\t' % mm.group(2), '@PENDING:%d\t' % pos[lab], 1); rows += 1
assert rows == len(pos) == 90, (rows, len(pos))
T = '\n'.join(L)
open(OUT, 'w', encoding='utf-8').write(T)
print('written', OUT, T.count('\n'), 'lines; PENDING rows', rows, '; Placement at', ip + 1)
