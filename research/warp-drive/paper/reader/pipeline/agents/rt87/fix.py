import sys, textwrap
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()

def rep(old, new):
    global t
    n = t.count(old)
    assert n == 1, (n, old[:80])
    t = t.replace(old, new)

# header
rep('"App C" the appendix text of P-APPC2 (lines 1–1288); its Placement (1289–) is merge notes, not appendix text.\n',
    '"App C" the appendix text of P-APPC2 (lines 1–1288); its Placement (1289–) is merge notes, not appendix text.\n'
    '\nFixed copy by the reader R-T-87, 2026-12-12: the changes are listed in the review R-T-87. The copy applies as the\n'
    'draft does, with the line counts of §3 below.\n')

# table
rep('| 15 | WPH §2.1 (226–228) |', '| 15 | WPH §2.1 (235) |')
rep('| 18 | R-PREFLIGHT (436–439): admissible "if the table states the choice";',
    '| 18 | R-PREFLIGHT (436–439): admissible "if the table states the choice"; R-A-APPC4 n-4, n-5 (315–323);')
rep('The Placement\'s rounded ϑ₁ (four digits) are not the values used and are not printed. |',
    'The Placement\'s rounded ϑ₁ (four digits) are not the values used and are not printed. θ is named with its '
    'definition, so it is not read as an element of Θ_Ω (R-A-APPC4 n-4), and 𝔰₁ is among the data entered (n-5). |')
rep('| Ch87 def:tl5-hf-identity weights |', '| Ch87 def:tl5-hf-current (3753), the weights z, z̲ |')
rep('| Ch87 6020–6023 ("The numbers α, β, ρ are fixed face by face',
    '| Ch87 6019–6023 ("The numbers α, β, ρ are fixed face by face')

# E1a
rep('𝔤_(ϱ,q), 𝔤^l_(ϱ,s), 𝔤^l_(ϱ,t), 𝔤^l_(ϱ,q), 𝔤_ϱ^l, 𝔎^D, 𝔎^D_ϱ, 𝔎^D₀ and 𝔎^ℵ of [[def:tl5-hfaleph-constants]]; and so is\n'
    'every number formed from these, and from numbers that do not involve the 𝔮_(jj′), through maxima, minima, sums,\n'
    'products, integrals and suprema with nonnegative coefficients.\n',
    '𝔤_(ϱ,q), 𝔤^l_(ϱ,s), 𝔤^l_(ϱ,t), 𝔤^l_(ϱ,q), 𝔤_ϱ^l, 𝔎^D, 𝔎^D_ϱ, 𝔎^D₀ and 𝔎^ℵ of [[def:tl5-hfaleph-constants]]; and, with\n'
    '𝔮^Ξ_(jj′) in place of 𝔮_(jj′) at every point, so is every number formed from these, and from nonnegative numbers that do\n'
    'not involve the 𝔮_(jj′), through maxima, minima, sums, products, integrals and suprema with nonnegative coefficients.\n')

# E1b
rep('nonnegative coefficients of nondecreasing functions of the 𝔮_(jj′) are nondecreasing in them.\n',
    'nonnegative coefficients of nonnegative nondecreasing functions of the 𝔮_(jj′) are nondecreasing in them.\n')

# E2
rep('𝔎₀. [[lem:tl5-hfaleph-kinds]] holds with max(𝔷, 𝔤₁) in place of 𝔨_B: its proof uses of 𝔨_B only 1 ≤ 𝔨_B, 𝔷 ≤ 𝔨_B\n'
    'and, for a factor H, |H| ≤ 𝔨_B |h|; and in its setting 𝔰 ≤ 𝔰₀^♮ ≤ 𝔰_♭ on Q(a, b), so that |H| ≤ 𝔤₁ |h| there by\n'
    '[[lem:tl5-hfc-h]], with 𝔤₁ = 1 + 2𝔰_♭ ≥ 1. For N ≥ 6, 𝔎^ℵ := 𝔎^D. Let\n',
    '𝔎₀. [[lem:tl5-hfaleph-kinds]] holds with max(𝔷, 𝔤₁) in place of 𝔨_B: its proof uses of 𝔨_B only 1 ≤ 𝔨_B, 𝔷 ≤ 𝔨_B\n'
    'and, for a factor H, |H| ≤ 𝔨_B |h|, and in (d) that the 𝔨_B of 𝔓′ is at most that of 𝔓, max(𝔷, 2); and\n'
    '1 ≤ 𝔤₁ = 1 + 2𝔰_♭ ≤ 5/4, and in its setting 𝔰 ≤ 𝔰_♭ on Q(a, b), as 𝔰₀^♮ and the thresholds that replace it are at\n'
    'most 𝔰_♭, so that |H| ≤ 𝔤₁ |h| there by [[lem:tl5-hfc-h]]. For N ≥ 6, 𝔎^ℵ := 𝔎^D. Let\n')
rep('uses 𝔨_B at 11861 (f₂ for H; 1 ≤ 𝔨_B and 𝔷 ≤ 𝔨_B), 11865 and 11869 (the same f₂), and 11880 (𝔨_B ≥ 1). The bound\n',
    'uses 𝔨_B at 11861 (f₂ for H; 1 ≤ 𝔨_B and 𝔷 ≤ 𝔨_B), 11865 and 11869 (the same f₂), and 11880–11881 ((d): 𝔨_B ≥ 1,\n'
    'and 𝔓′ ≤ 𝔓, which compares the 𝔨_B of 𝔓′ with the max(𝔷, 2) of 𝔓 at 5771; 𝔤₁ ≤ 5/4 < 2 as 𝔰_♭ ≤ 1/8, 5622 and 7837;\n'
    'the thresholds 𝔰₀^♮, 𝔰₀^μ and 𝔰₀^q are minima with 𝔰_♭, 5828 and 9963–9964). The bound\n')

# E3 note
rep('(WPH 210–218)', '(WPH 163–166)')

# E4 placement and text
rep('### E4. App C, sec:appc-outcomes: a new lemma, inserted after line 1253 (items 6, 7)',
    '### E4. App C, sec:appc-outcomes: a new lemma, inserted after line 1255 (items 6, 7)')
rep('Insert after the line "[[pending:computational-appc-targets]]." that ends E5\'s new text (old line 1253), before old line\n'
    '1254 ("For each element [[sec:appc-spot]] also gives …"), with one empty line before and after:\n',
    'Insert after old line 1255 ("[[lem:appc-analytic]] (i) and (ii), the numbers r_s, q_R and M, and the numbers\n'
    'B^(ab)_(ij,α)."), which ends the paragraph that E5\'s new text begins, with one empty line before it; old line 1256\n'
    '(empty) follows it, and then the heading of sec:appc-spot. So the paragraph is not split:\n')
rep('so 4A_ℵ B_ℵ ≤ 4k^♯ c_S ε^♯/η^♯ ≤ 1/10 by the first term of the minimum that defines ε^♯. This is\n'
    '[[eq:tl5-hfaleph-closing4]], whose left side is 4A_ℵ B_ℵ; and η_ℵ > 0. So Y_ℵ is defined,\n',
    'so 4A_ℵ B_ℵ ≤ 4k^♯ c_S ε^♯/η^♯ ≤ 1/10 by the first term of the minimum that defines ε^♯. So\n'
    '[[eq:tl5-hfaleph-closing4]] holds, its left side being 4A_ℵ B_ℵ; and as η_ℵ > 0, Y_ℵ is defined,\n')
rep('two are conditions on the data of [[thm:tl5-hfaleph4]], and its hypothesis (b), on the rates, is not shown by the\n'
    'certificates.\n',
    'two are conditions on the data of [[thm:tl5-hfaleph4]]. Its hypothesis (b), on the rates, is not shown by the\n'
    'certificates: it is a condition on the rates of the case, which follows by (a) of [[lem:tl5-hfxi-rates]] from one on\n'
    'each set of a finite covering of D^κ, and the rates are entered with the targets [[pending:computational-appc-targets]].\n')

# E5: disjoint intervals, rewrap the first paragraph from its fourth line
lines = t.split('\n')
i0 = lines.index('[[lem:tl5-hfomega-mixed]] that takes, on each of finitely many intervals of t that cover [−10, u*], the option of least')
i1 = lines.index('the targets [[pending:computational-appc-targets]].', i0)
para = ' '.join(lines[i0:i1 + 1])
old = 'on each of finitely many intervals of t that cover [−10, u*],'
assert para.count(old) == 1
para = para.replace(old, 'on each of finitely many disjoint intervals of t whose union is [−10, u*],')
keep = ['v* − 1/2', 'u* + 10', '3 × 10⁻⁶', '3 × 10⁻⁵', '(1, D_A)', '(2, D*)', '(1, D*)', '(2, D_A)',
        '10^(7k/96 − 2)', '(u* + 10)/100', '3/100 <', '< 3 =']
for k in sorted(keep, key=len, reverse=True):
    para = para.replace(k, k.replace(' ', '\u00a0'))
words = para.split(' ')
out, cur = [], ''
for w in words:
    if cur and len(cur) + 1 + len(w) > 120:
        out.append(cur); cur = w
    else:
        cur = (cur + ' ' + w) if cur else w
out.append(cur)
out = [x.replace('\u00a0', ' ') for x in out]
print('E5 para lines old', i1 - i0 + 1, 'new', len(out))
lines[i0:i1 + 1] = out
t = '\n'.join(lines)
rep("- The intervals: SLAB-G's slabs; P-SLABTXT 264–265. The paragraph after lem:tl5-hft-face (6026–6031) gives that the\n",
    "- The intervals: SLAB-G's slabs; P-SLABTXT 264–265. They are disjoint, so that the choice takes one option at each t\n"
    "  (lem:tl5-hfomega-mixed assigns an option o_t to each t); the integral bound may use any finite cover. The paragraph\n"
    "  after lem:tl5-hft-face (6026–6031) gives that the\n")

# section 3
rep("  (11567), lem:tl5-hfomega-transport (11198), lem:tl5-hfphi-residual (10564), sec:appc-norm (App C 1200). The only\n"
    "  pending marker used is [[pending:computational-appc-targets]], already in App C (1245, 1253, 1348); no marker is new.\n",
    "  (11567), lem:tl5-hfomega-transport (11198), lem:tl5-hfphi-residual (10564), lem:tl5-hfxi-rates (10237),\n"
    "  sec:appc-norm (App C 1200). The only pending marker used is [[pending:computational-appc-targets]], already in App C\n"
    "  (1245, 1253, 1348); no marker is new.\n")
rep("- **Merge notes (Placement of P-APPC2; not text).** E3 adds 19 lines to the appendix text, E5 adds 13 and E4 adds 34\n"
    "  (with its two empty lines), so lines after 1253 move by 66 (computed from the blocks above; to be recounted at the\n"
    "  merge): the crosswalk row of sec:appc-spot (PENDING:1257) moves to 1323; new rows for eq:appc-split,\n"
    "  eq:appc-budgets and lem:appc-closing are added; the row of sec:appc-outcomes keeps its line (1229) and its description\n"
    "  may name the split and the lemma. The Placement's description of the data and of the tie rule (1353–1358, 1367–1369)\n"
    "  may then point to the appendix text. Ch87's own crosswalk shifts after 10088, 10146 and 11974 (by 4, 7 and 4 lines).\n",
    "- **Merge notes (Placement of P-APPC2; not text).** E3 adds 19 lines to the appendix text, E5 adds 12 and E4 adds 34\n"
    "  (with the empty line before it), so lines 1254–1255 move by 31 and lines after 1255 by 65 (computed from the blocks\n"
    "  above and checked by applying the edits to copies; to be recounted at the merge): the crosswalk row of sec:appc-spot\n"
    "  (PENDING:1257) moves to 1322; new rows for eq:appc-split, eq:appc-budgets and lem:appc-closing are added; the row of\n"
    "  sec:appc-outcomes keeps its line (1229) and its description may name the split and the lemma. The Placement's\n"
    "  description of the data and of the tie rule (1353–1358, 1367–1369) may then point to the appendix text. In Ch87 the\n"
    "  lines after 10088, 10146 and 11974 move by 4, 11 and 16 in all (E1a 4, E1b 7, E2 5); crosswalk/87-ten-l5.tsv records\n"
    "  source lines in the proofs, not lines of the chapter, so none of its rows moves.\n")
open(dst, 'w', encoding='utf-8').write(t)
