import sys, pathlib
sys.dont_write_bytecode = True
P = pathlib.Path('/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters')
O = pathlib.Path('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pubaudit/front')

FIX = {}

FIX['00-front.md'] = [
("""μ0 > √72 l5², the outgoing expansion of the round spheres has one zero on each column crossing the horizon, converging
to it at O(λ), and after the shell every sphere's mass is the limit's to O(λ²). Solutions with the same properties are
""",
"""μ0 > √72 l5², the outgoing expansion of the round spheres has one zero on each column crossing the horizon, converging
to it at O(λ); before and after the shell every sphere's mass is the limit's to O(λ²). Solutions with the same properties are
"""),
("""far as they are explicit, among them an upper bound for λ0 at a numerical point; for the loss d with which the settling
proof applies the Nash–Moser theorem, a lower bound at every point of the set on which settling is proved at which the
damping parameter is at least 10⁶, which grows like the inverse square of the gauge parameter and like the square of the
damping parameter, so that d is unbounded on that set, and, at a parameter point not shown to lie in it, for one
admissible choice of the index sets, weights, orders and inner products, 1.403 × 10²⁰ < d < 1.42556 × 10³⁸; at equality,
μ0 = √72 l5², timelike
curves of g_λ cross the boundary in a layer whose width tends to zero with λ; and at the physical wavelength 10 l5
there is no separation of scales, existence holding where the solution is the seed and on a strip beyond it.
""",
"""far as they are explicit, among them an upper bound for λ0 at a numerical point, and the loss d with which the settling
proof applies the Nash–Moser theorem is bounded below at every point of the set on which settling is proved at which
the damping parameter is at least 10⁶, by a bound that grows like the inverse square of the gauge parameter and like the
square of the damping parameter, so that d is unbounded on that set, while at a parameter point not shown to lie in it,
for one admissible choice of the index sets, weights, orders and inner products, 1.403 × 10²⁰ < d < 1.42556 × 10³⁸; at
equality, μ0 = √72 l5², timelike curves of g_λ cross the boundary in a layer whose width tends to zero with λ; and at
the prescribed wavelength 10 l5 there is no separation of scales, existence holding where the solution is the seed and,
when the ingoing data cone is short enough, on a strip beyond it whose width is not estimated.
"""),
]

FIX['01-introduction.md'] = [
("(the smallness condition of Theorem 4.2)", "(the smallness condition of their Theorem 4.2)"),
("""prescribed wavelength of 10 l5; there existence holds where the solution is the seed and on a strip beyond it whose
width is not estimated ([[thm:ten-l5]]). [[ch:scope]] collects these statements.
""",
"""prescribed wavelength of 10 l5; there existence holds where the solution is the seed and, when the ingoing data cone is
short enough, on a strip beyond it whose width is not estimated ([[thm:ten-l5]]); existence on a whole region close to
an explicit background is reduced to explicit inequalities on the background, its residual and the data, and these are
established for no background at 10 l5 ([[thm:tl5-hf]], [[rem:tl5-beyond]]). [[ch:scope]] collects these statements.
"""),
]

FIX['03-theorems.md'] = [
("""stages, λ ≤ λ_Ω := min(1, δ0)/10 with δ0 = q0 − a as in [[sec:domain]] (a condition the construction imposes, not a
bound below which the theorem holds: that is λ0), and the data are solved in H^s(S³) with s > 3/2 + 4 ([[ch:data]]). λ0
""",
"""stages, λ ≤ λ_Ω := min(1, δ0)/10 with δ0 = q0 − a as in [[sec:domain]] (written λ1 in [[eq:lambda-one]], and not the
threshold λ1 of [[thm:settling]]; a condition the construction imposes, not a bound below which the theorem holds: that
is λ0), and the data are solved in H^s(S³) with s > 3/2 + 6, by a contraction at the index s − 2 ([[ch:data]]). λ0
"""),
("""  perturbation settles to the change of mass on each region r ≤ R, the horizon included, at the linear rate with two
""",
"""  perturbation settles to the change of mass on each region r_♭ < r ≤ R′, the horizon included, at the linear rate with two
"""),
("""  sets, weights, orders and inner products ([[thm:uc-integer]]), and at the other damping parameters h = 1/γ_C ∈ (0,
  10⁻⁶) with the same gauge parameters, for the index sets as the proofs construct them, lower bounds that are unbounded
""",
"""  sets, weights, orders and inner products ([[thm:uc-integer]]), and at the other damping parameters h = 1/γ_C ∈ (0,
  10⁻⁶) with the same gauge parameters at which the parameter point is admissible, which is not decided at any of them,
  for the index sets as the proofs construct them, lower bounds that are unbounded
"""),
("""  the first stage's mean correction there ([[prop:lambda0]], [[rem:m22-value]]); at the prescribed wavelength 10 l5
  there is no separation of scales, and existence holds where the solution is the seed and on a strip beyond it whose
  width is not estimated ([[thm:ten-l5]]).
""",
"""  the first stage's mean correction there ([[prop:lambda0]], [[rem:m22-value]]); at the prescribed wavelength 10 l5
  there is no separation of scales, and existence holds where the solution is the seed and, when the ingoing data cone
  is short enough, on a strip beyond it whose width is not estimated ([[thm:ten-l5]]); for data close to an explicit
  background, existence on a whole region is reduced to explicit inequalities on the background, its residual and the
  data ([[thm:tl5-hf]], [[thm:tl5-hf4]], and with sharper constants [[thm:tl5-hfaleph4]], [[thm:tl5-hfaleph]]), and
  these are established for no background at 10 l5 ([[rem:tl5-beyond]]).
"""),
]

FIX['90-scope.md'] = [
("""([[cor:tl5-cip-staged]]). So the regularity of the data is no obstruction. No existence is claimed beyond the strip: the
continuation lemma, which applies stage by stage, needs an a priori estimate on a whole region, the axes included, and a
closing condition, and the residual bounds proved hold at points and on boxes of a region not of that form
([[lem:tl5-continuation]], [[rem:tl5-beyond]]). Beyond v = 1/2 the shift on the outgoing data cone is the solution of
""",
"""([[cor:tl5-cip-staged]]). So the regularity of the data is no obstruction. No existence is claimed beyond the strip: the
continuation lemma, which applies stage by stage, needs an a priori estimate on a whole region, the axes included, and a
closing condition. For solutions close to an explicit background that estimate is proved, under hypotheses that are
explicit inequalities on the background, its residual and the data, the closing condition among them ([[thm:tl5-hf]],
[[thm:tl5-hf4]], and with sharper constants [[thm:tl5-hfaleph4]], [[thm:tl5-hfaleph]]); these hypotheses are established
for no background at 10 l5, the residual bounds proved holding at points and on boxes of a region not of that form
([[lem:tl5-continuation]], [[rem:tl5-beyond]]). Beyond v = 1/2 the shift on the outgoing data cone is the solution of
"""),
]

FIX['27-s08-iota-normal.md'] = [
("#### Proof of Proposition 3.1 {#sec:ii-f-3-6}", "#### Proof of [[prop:ii-f-3-1]] {#sec:ii-f-3-6}"),
("#### Proof of Proposition 5.1 {#sec:ii-f-5-6}", "#### Proof of [[prop:ii-f-5-1]] {#sec:ii-f-5-6}"),
]

FIX['63-own-data.md'] = [
("(Sections [[sec:own-orders]] and [[sec:own-sigma]])", "([[sec:own-orders]] and [[sec:own-sigma]])"),
("(Sections [[sec:far-homogeneity]], [[sec:cutoff-expansion]], [[sec:own-continuation]] and [[sec:own-vacuum]])",
 "([[sec:far-homogeneity]], [[sec:cutoff-expansion]], [[sec:own-continuation]] and [[sec:own-vacuum]])"),
]

FIX['83-localised-data.md'] = [
("the trace in the frame. Lemma [[lem:loc-cone-frame]] gives", "the trace in the frame. [[lem:loc-cone-frame]] gives"),
]

for name, fixes in FIX.items():
    src = (P / name).read_text(encoding='utf-8')
    out = src
    for old, new in fixes:
        n = out.count(old)
        assert n == 1, (name, n, old[:60])
        out = out.replace(old, new)
    (O / name).write_text(out, encoding='utf-8')
    long = [(i + 1, len(l)) for i, l in enumerate(out.split('\n')) if len(l) > 120]
    oldlong = [(i + 1, len(l)) for i, l in enumerate(src.split('\n')) if len(l) > 120]
    print(name, 'fixes', len(fixes), 'lines>120 new', long[:10], 'orig', oldlong[:5])
