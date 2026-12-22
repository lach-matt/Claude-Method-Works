"""R-WPE: build WPE.fixed.md from WPE.md (read only) by exact replacements, each asserted to occur exactly once."""
import sys, hashlib
src = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/notes/reports/WPE.md'
dst = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpe/WPE.fixed.md'
s = open(src, encoding='utf-8').read()
assert hashlib.md5(s.encode()).hexdigest().startswith('628e72d0')
E = []
def rep(old, new):
    E.append((old, new))
# header note
rep("# WPE: the rates of work package E: admissibility for (𝔅_N, E_o^N, E_i^N), measured in float, with the proved test built\n",
    "# WPE: the rates of work package E: admissibility for (𝔅_N, E_o^N, E_i^N), measured in float, with the proved test built\n\n"
    "*Fixed copy (R-WPE, 2026-12-11): the corrections of review R-WPE (M1, m1–m6, n1–n7) applied to WPE.md md5 628e72d0. "
    "The code repair of M1 is `S/rwpe/code_fix/ratetest.py`; the analyses cited for m1–m3 are in `S/rwpe/`.*\n")
# summary: mechanism (m2)
rep("""  need them 6.0, 10.4, 15.7 and 18.8 % higher. The evaluator's rates reach 1.070, 1.110, 1.013 and 1.127. An LP
  constrained at the nodes leaves the rates exactly as low as the nodes allow, and no cover, however fine, can pass
  them. Read this way, the test SCOPE-R row E describes (node rates, then a cell test) **fails in float in all four
  cases.** This is the package's main finding. Its direction does not depend on how the stub models the data between
  nodes; its size does, and only WP-D's enclosures will fix it.""",
"""  need them 6.0, 10.4, 15.7 and 18.8 % higher. The evaluator's rates reach 1.070, 1.110, 1.013 and 1.127. The τ-LP
  puts its knots at the v-nodes but constrains the rates at τ₂ = v_j + κ(u_i + 10), and it lowers the knots that enter
  the constraints only through interpolation weights; R1's a_i is a sawtooth, and the worst points sit next to its
  lowered knots. No cover, however fine, can pass such rates. Read this way, the test SCOPE-R row E describes (node
  rates from that LP, then a cell test) **fails in float in all four cases.** This is the package's main finding. Its
  direction survives every model of the data between nodes tried (R-WPE: multilinear, log-multilinear, cubic); its size
  does not, and only WP-D's enclosures will fix it. Fitting at the nodes as such is not the cause: on the stub, the
  evaluator's rates in the evaluator's own reading pass between the nodes as well as at them.""")
rep("  - +12.6, +11.6, +15.3 and +14.2 % in Φ_o(u*) + Φ_i(v*) over R1 at depth 1;",
    "  - +12.6, +11.6, +15.3 and +14.2 % in the Φ ends (Σ wu·a_o + Σ wv·a_i) over R1 at depth 1;")
# n1
rep("- lower enclosures of the four nonzero diagonals of E_o and E_i.",
    "- lower enclosures of the six nonzero diagonal entries of E_o and E_i (four distinct quantities).")
# n5 summary
rep("""- The R2 test costs about 1.3 ms per cell, and R1c about 9 ms per cell plus the LP. The LP sets the memory, at about
  2.2 kB per row, so one job under 2.5 GB holds about 40,000 cells and WP-D's cover should be adaptive.
- Once WP-D's enclosures exist, WP-E is well under a core-hour per case.""",
"""- The R2 test costs about 1.3 ms per cell, and R1c about 9 ms per cell plus the LP. The LP sets the memory, growing by
  about 2.7 kB per row, so one job under 2.5 GB holds about 1.06 million rows, or 39,000 cells, and WP-D's cover should
  be adaptive.
- Once WP-D's enclosures exist, WP-E is well under a core-hour per case, the LP at that size excepted (its CPU grows
  faster than linearly in the rows and was not timed near 40,000 cells).""")
# m4
rep("with τ₁ = u + κ′(v − 1/2), τ₂ = v + κ(u + 10), κ = κ′ = 1/100, D^κ = {τ₁ ≤ u*, τ₂ ≤ v*}, v* = 7/2, u* = −2 (D_A) or",
    "with τ₁ = u + κ′(v − 1/2), τ₂ = v + κ(u + 10), κ, κ′ ∈ (0, 1/4] free in the text with κ′(v* − ½) < u* + 10 and\n"
    "κ(u* + 10) < v* − ½ (def:tl5-wg-domains, 87:2109–2114; the evaluator, and every figure here, use κ = κ′ = 1/100),\n"
    "D^κ = {τ₁ ≤ u*, τ₂ ≤ v*}, v* = 7/2, u* = −2 (D_A) or")
# m1: rem:tl5-hf-weight
rep("""satisfy it with κ = κ′ = 0 at every point of D̄ satisfy it as stated (τ₁ ≥ u, τ₂ ≥ v).
""",
"""satisfy it with κ = κ′ = 0 at every point of D̄ satisfy it as stated (τ₁ ≥ u, τ₂ ≥ v).

**The evaluator's reading in the text** (rem:tl5-hf-weight, 87:3970–3975). φ need not be Φ_o(τ₁) + Φ_i(τ₂): any C¹
φ(τ₁, τ₂) ≥ 0 with ∂φ ≥ 0 satisfying eq:tl5-hf-admissible with (a_o, a_i) := ∂_τφ gives eq:tl5-hf-linear. For the
evaluator's φ = Φ_o(u) + Φ_i(v), ∂_τ₁φ = (a_o(u) − κ a_i(v))/(1 − κκ′) and ∂_τ₂φ = (a_i(v) − κ′ a_o(u))/(1 − κκ′), and
the tilted combinations are exactly a_o(u) and a_i(v): the condition becomes the untilted (u, v) reading (M0 of §5.2).
∂φ ≥ 0 holds at every node of D^κ in all four cases (computed by R-WPE). So for prop:tl5-hf-linear the text admits the
evaluator's reading. The remark is not stated for hypothesis (b) of thm:tl5-hfpsi4, thm:tl5-hfpsi and
thm:tl5-hfaleph4, which use the hat rates (1 − ϑ₁) a_o, (1 − ϑ₂) a_i with ϑ₁ ≠ ϑ₂ (lem:tl5-hfv-close); there
(1 − ϑ_k)∂_τkφ does not tilt back to (1 − ϑ₁) a_o(u). The τ-reading below is therefore the text's for hypothesis (b).
What would settle the question is a sentence of the author's extending rem:tl5-hf-weight to hypothesis (b), with the
hat rates for two different ϑ and what replaces Φ_o(u*) + Φ_i(v*) in the constants.
""")
# n6
rep("""`ev/levelM_wpe.py` is COMB27's `levelM_dz.py` (md5 38c26247, copied as `ev/levelM_ref.py`) with two environment-gated
patches and no other change; with neither variable set it is the reference program""",
"""`ev/levelM_wpe.py` is COMB27's `levelM_dz.py` (md5 38c26247, copied as `ev/levelM_ref.py`) with two environment-gated
patches, one ungated line that keeps a reference to the per-order inputs for the dump (`COUPL_PER[0] = per` in
`couplings()`), and a `WPE_EXIT` switch inside the dump branch; with neither variable set it is the reference program""")
# M1
rep("2. α_ℓ = (1 − ϑ₁)·min a_o over the cell's exact τ₁-range (exact, `PLRate.rate_min`), rounded down; β_ℓ likewise;",
    "2. α_ℓ = (1 − ϑ₁)·min a_o over the cell's exact τ₁-range (exact, in Fractions: `rate_min_exact` of\n"
    "   `S/rwpe/code_fix/ratetest.py`; `PLRate.rate_min`, which the first version called, rounds the range's ends to binary64\n"
    "   and returned up to 1.3 × 10⁻¹⁵ relative above the minimum in about a fifth of the cells, R-WPE M1), rounded down;\n"
    "   β_ℓ likewise;")
# m5 / n7: selftest
rep("""| a negative off-diagonal upper bound of 𝔅 | the hypothesis of def:tl5-hf-rates is enforced | refused (assertion) |
""",
"""| a negative off-diagonal upper bound of 𝔅 | the hypothesis of def:tl5-hf-rates is enforced | refused (assertion) |

The recursion check's printed error varies between runs (1.8–2.2 × 10⁻¹⁵), because `RateTest.names` is a set iterated
in hash order. Not covered by these checks: ϑ ≠ 0; the reduced `M_m` and the per-component `F_m_k` paths of
`couplings_up` (the stub delivers the other two); the rate minimum over a τ-range that is not binary64 (added in
`S/rwpe/code_fix/selftest_fix.py`, with a negative control on which the old `rate_min` fails); the one-ulp column at
u = −10 that `grid_cells` adds; and R1c, which has no selftest.
""")
# m2 §5.4
rep("""on the stub's data, in every case, and in the half of D^κ where the program never looks: the failures sit at v-values
between v-nodes (2.4506 is the midpoint of the v-nodes 2.388 and 2.513), on the stretch where a_i falls steeply and the
required rate changes faster than a straight line between two nodes can follow, and near u* in D* where a_o rises
steeply (a_o reaches 159 at (1, D*)). An LP that constrains the rates at the nodes only binds them there, so it leaves
them exactly as low as the nodes allow and nothing for the points between. A per-cell proof cannot pass such rates
however fine the cover.""",
"""on the stub's data, in every case, and in the half of D^κ where the program never looks: the failures sit at v-values
between v-nodes (2.4506 is the midpoint of the v-nodes 2.388 and 2.513), just past a knot of R1's a_i that the τ-LP
pushed below its neighbours, and near u* in D* where a_o rises steeply (a_o reaches 159 at (1, D*)). The τ-LP puts its
knots at the v-nodes but constrains the rates at τ₂ = v_j + κ(u_i + 10), so each knot enters the constraints only
through interpolation weights, and the objective lowers it as far as they allow: R1's a_i is a sawtooth (3 to 10 of its
35 interior knots are strict local minima, against 1 to 3 for the evaluator's a_i). At (1, D_A) the worst point reads
a_i at τ₂ = 2.530, next to the knot 2.513 whose value 2.579 lies 78 % below the chord of its neighbours 4.910 and
4.276 (R-WPE, computed). The same node values read along the data's own cells pass between the nodes in D_A, and the
evaluator's rates in the evaluator's reading pass between the nodes in every case, on the multilinear model. A per-cell
proof cannot pass R1 however fine the cover.""")
rep("""enclosures will say. The direction of the finding does not depend on the model (rates fitted at sample points with no
margin fail between them unless the requirement happens to be linear there); its size does.""",
"""enclosures will say. R-WPE re-derived the sup λ under four models of the data between nodes (multilinear, which
reproduces the table above, log-multilinear, cubic in v, cubic in both): R1 fails in every case under each (1.036–1.067,
1.086–1.141, 1.133–1.158, 1.153–1.207). So the direction of the finding does not depend on the model, and its size does.
It is a property of R1's knots, not of fitting at nodes: a requirement that is convex between two constraint points is
met by the chord.""")
# m3
rep("| φ_tc moves by: the τ-reading alone, evaluator's rates | +0.172 | +0.123 | 0 | 0 |",
    "| φ_tc moves by: the strip [u_N, u*] that the τ-reading's clamp at u* adds, evaluator's rates (0.0228 a_o(u_N)) | +0.172 | +0.123 | 0 | 0 |")
rep("""**What R1 does to f, plainly (FLOAT, computed).** Every difference here is attributed to the evaluator, not to the text.""",
"""**What R1 does to f, plainly (FLOAT, computed).** Every difference here is attributed to the evaluator's reading, which
rem:tl5-hf-weight admits for prop:tl5-hf-linear but no statement extends to hypothesis (b) (§1). In D_A part of every
difference is the strip: the evaluator's φ, and so its B0 f and ϱ, stops at the last u node, while the τ-reading
integrates the rate on to u* (+0.172 and +0.123 at the top node with the evaluator's rates, +0.176 and +0.121 with R1's,
about −0.037 and −0.027 decades of f, estimated), so the D_A gains below are net of that cost.""")
# m6 and n4, n2
rep("| … depth 3 / depth 4 (estimated) | 3.5 % / 1.9 % | 3.4 % / 2.0 % | 4.2 % / 2.4 % | 4.8 % / 3.2 % |",
    "| … depth 3 / depth 4 (estimated) | 3.5 % / 1.9 % | 3.4 % / 2.0 % | 4.2 % / 2.3 % | 4.8 % / 3.2 % |")
rep("""(max λ 0.999999) shows that the allowance of 10⁻⁶ is what the outward rounding needs, and no more.""",
"""(max λ 0.9999990003) shows that the LP binds at its inflated target 1/(1 + 10⁻⁶): the rounding there takes 3.4 × 10⁻¹⁰
of the 10⁻⁶ allowance, which is sized by the certificate's over-read (up to 2.8 × 10⁻⁷, §5.4).""")
rep("- Φ_o(u*) + Φ_i(v*) rises over R1 by 11.6–15.3 % at depth 1 and by 6.1–7.9 % at depth 2. The excess halves with the cell",
    "- The Φ ends (Σ wu·a_o + Σ wv·a_i; in D_A short of u* by the strip, which moves no printed digit) rise over R1 by\n"
    "  11.6–15.3 % at depth 1 and by 6.1–7.9 % at depth 2. The excess halves with the cell")
# m6, n3
rep("The next halving of the cell side, to depth 3, would recover about 0.11, 0.08, 0.29 and 0.18 decades of f (estimated",
    "The next halving of the cell side, to depth 3, would recover about 0.11, 0.08, 0.29 and 0.17 decades of f (estimated")
rep("""u-node in D_A, near u* in D*, and in v on 2.4 ≤ v ≤ 3. Every pair offered to the evaluator must carry the same
admissible hat rates (§5.6).""",
"""u-node in D_A, near u* in D*, and in v on 2.4 ≤ v ≤ 3. Every pair the evaluator may select must carry admissible hat
rates (§5.6); the same hat rates for all pairs, as `r1/mkpairs.py` writes, is the simplest way.""")
# n5 §7
rep("""  HiGHS grows faster than linearly in the rows. The LP sets the job's peak: 671 MB at 337,661 rows and 1,341 MB at
  600,944, about 2.2 kB per row. **Under the 2.5 GB limit a single LP therefore holds about 1.1 million rows, or 40,000
  cells at 27 rows per cell** (estimated).""",
"""  HiGHS grows faster than linearly in the rows. The LP sets the job's peak: 671 MB at 337,661 rows and 1,341 MB at
  600,944, 2.1 and 2.3 kB per row in total and 2.7 kB per row between the two. **Under the 2.5 GB limit a single LP
  therefore holds about 1.06 million rows, or 39,000 cells at 27 rows per cell** (estimated, on that slope).""")
rep("""- **Total for WP-E once WP-D's enclosures exist: under one core-hour per case (estimated)**, against SCOPE-R's estimate
  of 2–10 core-hours for both seeds.""",
"""- **Total for WP-E once WP-D's enclosures exist: under one core-hour per case (estimated), the LP at 40,000 cells
  excepted**, whose CPU was not measured near that size (2.0, 14.6 and 276 CPU-s at the three sizes run), against
  SCOPE-R's estimate of 2–10 core-hours for both seeds.""")
rep("| `r2/ratetest.py` | 8f9da6d1 | 10716 |",
    "| `r2/ratetest.py` | 8f9da6d1 | 10716 |\n| (R-WPE) `S/rwpe/code_fix/ratetest.py`, the M1 repair | see R-WPE | |")
for old, new in E:
    n = s.count(old)
    assert n == 1, (n, old[:80])
    s = s.replace(old, new)
open(dst, 'w', encoding='utf-8').write(s)
print('applied %d edits; %d lines; md5 %s' % (len(E), s.count('\n'), hashlib.md5(s.encode()).hexdigest()))
