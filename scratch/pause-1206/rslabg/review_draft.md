# R-SLAB-G: independent reading of SLAB-G (the τ-slab machinery of work package G)

Reader: R-SLAB-G. Branch ccr-af9edcf6-9a60sz at 4c02c0a9. No repository file was edited and nothing was committed. Every
run below was made in copies under S/rslabg/ (S = the session scratchpad), one at a time, at nice 19, on one thread,
under 2.4 GB; the four cores carried other work throughout (my jobs got about a quarter of a core: CPU/wall 0.23).

**What was read.**

| object | md5 | checked |
|---|---|---|
| the report, notes/reports/SLAB-G.md (rewrapped) | f65b9294 | read in full |
| the original, S/reader/reports/SLAB-G.md | 584cda13 | as stated in the brief |
| the code, S/slabg/: slabg.py 1b490b28, integrals.py 0111cec2, provider.py 1e8ab12f, phi.py 82d0cd91, selftest.py d579ab4b, validate.py 7698b6af, validate_r.py d0fbe360, TRANSCRIPTION.md d9059e47 | as listed | line by line; all 46 md5s of the report's §7 table match the files |
| the evaluator S/comb27/levelM_dz.py | 38c26247 | the S_F, S_M, closing and record lines (2255–2600) |
| the records S/comb27/levelV_s{1,2}_4_{-2.0,-1.1}_vq_dDK_XSC.json | | rule `1|-`, every key used |
| chapters/87-ten-l5.md | 6a21e38a | every line the report's §1 cites, and 3793–3810, 3918–3934, 5991–6035, 7460–7482, 7605–7640, 9908–9914, 10250–10270, 11120–11130 |
| notes/reports/COMB27.md, SCOPE-R.md (§3, §5 row G), PORT-B.md | | the parts the report leans on |
| proofs/P-APPC2.md | 443c510e | sec:appc-outcomes (1229 ff.) |

@@SUMMARY@@

## Findings

Graded M (a bound that is not a bound, a transcription that could lower a number, a claim about the text that is false),
m (a gap or mislabel that does not change a bound) and n (wording). Report line numbers are those of
notes/reports/SLAB-G.md (f65b9294).

@@FINDINGS@@

## 1. Transcription (brief item 1)

I held every integral and every factor of §1.2–1.3 against the text, symbol by symbol, and then against integrals.py.
They agree. In particular:

- **S_F** (5832–5833 over 4616–4617, 5822–5823, 4613; 11917 for 𝔎^ℵ): the integrand 𝔞_o e^(φ/2) is one point function
  ("the functions of p being evaluated at the point of the supremum", 5837). The code forms it as one bracket per cell,
  `A.bracket(g('ao'), ephi=True)` (integrals.py:186–187), with 𝔞_o supplied whole by the provider, never as a product
  of separately maximised factors. Σ₂(u*, t) carries τ₁ ≤ u*. μ^(−3/2) is divided out with μ's lower end (192–194).
- **𝔯_w** (5834, 5830–5831): no e^(φ/2); `r_w` brackets with `ephi=False` (472–480). The ϱ- and η₀-parts are bounded
  separately (Rrho, R0), which is the evaluator's split and an upper bound of the text's sup of the sum; validate_r also
  forms the text's combined form at the record's (ϱ, η₀) (`rw_text_at_record`), see §7.
- **ε** (7599 over 3930–3932 and 7933, ε^f := ε^l, then Π, Ω, Λ, ℵ "so formed"): L² face norms with e^(−φ) and
  dτ/(1 − κκ′). `Lines` parametrises Σ₁(t, v*) by v, and dτ₂/(1 − κκ′) = dv there exactly (τ₂ = v + κ(t − κ′(v − ½) +
  10)), so the row heights are the right measure (360–413). In mode `tau`, ‖f‖_(1,t) = e^(−Φ_o(t)/2) (∫ e^(−Φ_i(τ₂)) f²)^(1/2):
  `cell_eneg` keeps e^(−Φ_i(τ₂)) inside (416–433) and `wint_neg` integrates e^(−Φ_o(t)/2) (114–130). The leaf
  measure is dμ = R³ dω with ∫ dω = 2π² (3797, 3807), so 2π² sup_x(R³ f²) bounds the leaf integral; the code forms
  vol·f² per x node (validate_r.py:31–35), which is that bound read at the nodes (finding n6).
- **The evaluator's ϱ-part of ε** (`conv_r`): the evaluator multiplies it by 4𝔰₁/(1 − 𝔵) (levelM_dz.py:2584,
  "2 s1 g k2 → s1 g k2/(1 − x)"), so conv_r = 𝒮[¼ 𝔤 k₂] stands for 𝒮[𝔰₁^v (1 − 𝔵^z)⁻¹ 𝔤_ϱ^l k₂^z] up to that scalar,
  which 𝒮's linearity lets out. Same form as 7599.
- **w_t, 𝔪, 𝔵_r** (5839, 4870–4871): w_t = e^(φ(t,v*)/2)[2Ω̂²(1 + c/κ′)^(1/2)]_t 𝔪(t), φ(t, v*) = Φ_o(t) + Φ_i(v*);
  `W_k = wint(S1, k, 1)·e^(Φ_i(v*)/2)` (333) and `w = [Om]·[m]` (336).
- **𝔜^Λ with 𝔨_dir^Λ** (11518–11519, 11442): `Y1opt` (202–209) is [𝔳₀⁶R⁻³(μ c₀ 𝔨₂′ + c₁ LP2)] with LP2 = ((𝔨_dir^Λ)^(1/2)
  + 𝔩_D^(Ω,∂) 𝔨₂′^(1/2) + 𝔩_J^(Ω,∂) (𝔨₂^j)^(1/2))², as one bracket (the sup of the sum, not the evaluator's sum of
  sups: difference (i) of §4).
- **𝔜^Ω_(2,t)'s inner minimum** (11233–11235): per slab the smaller of the base form 𝔱₂^(1/2)[𝔨₂]^(1/2) and the r = 2
  option of least bound (316–328). Any option bounds the minimum at every t, so no choice is involved; correct.
- **The options** (11225–11227, 11143–11145; U_Ω, 97 weights): r = 3: (𝔲 + 18𝔲⁻¹|D̂∂_γ|², 2𝔲⁻¹) and (𝔲 + 6|D̂∂_γ|, 𝔲⁻¹);
  r = 2: (𝔲 + 8𝔲⁻¹|D̂∂_γ|², 2𝔲⁻¹) and (𝔲 + 4|D̂∂_γ|, 𝔲⁻¹). Y1opt and Y2opt carry exactly these. The decomposed
  brackets (247–252, 265–273) give each option a bound by sup(sum) ≤ sum(sups) and sup(max) = max(sups); valid.
- **∘** (11236, 7581): 𝔜^l_(1,t)[𝔨₂]^(1/2) with 𝔱_(3,0)(t; 𝔲) = [𝔳₀⁶R⁻³(𝔲 + 18𝔲⁻¹|D̂∂_γ|²)]_t and 𝔱_(3,1)(t; 𝔲) =
  [2𝔲⁻¹𝔳₀⁶R⁻³|∂_γ|²]_t (7477–7478): `T30` and `t31/UM` (222–225, 276–278). Correct; the rounding at 276–277 is
  finding m1.
- **ε_M and 𝔯_M** (7142–7156, 11242, 11525): ς_t = [k₂^z](1 − 𝔵^z)⁻¹(∫ dμ dτ₂/(1 − κκ′))^(1/2) (494);
  𝔜′ = 7(μ/ν)^(3/2)[𝔳₀⁶R⁻³ c₁ (∂_γ¹)²]^(1/2) ς_t, read with (∂_γ¹)² ≤ |∂_γ|² (499–504; for ∘, 𝔱_(3,1)(t; 𝔲_M)^(1/2));
  𝔜″₁, 𝔜″₂ = μ^(3/2)π(98[𝔳₀⁶])^(1/2), μ^(3/2)π(686[𝔳₀⁴])^(1/2) (506–507); 𝔛′ = 301^(1/2)𝔗(𝔶)(μ/ν)²C_(E,4)𝔵₄^(1/2)ς_t
  (509); the coefficients of ϱ, η₀ and ϱη₀ (511–513) are those of 11242/11525 and 7156. Correct.
- **The chain** (11920 ← 11600 ← 11305 ← Π ← l 7566 ← u 7136 ← s 5822–5848): each index re-forms constants and keeps the
  shapes; the report's §1.1 is right. Its ε line is shortened to "ε^ℵ = ε^Λ = ε^Ω = ε^Π so formed" without the
  intermediate indices (6443, 6735, 7744, 8144, 8340, 8648, 8970, 9234, 9536, 10921) that each restate ε (n1).
- **Kinds.** The letter / coupling / rate / letter-free classes of TRANSCRIPTION.md agree with how the stub is fed.

## 2. The choice of options (brief item 2)

- **Admissible for thm:tl5-hfaleph4 as stated.** lem:tl5-hfomega-mixed (11236–11238) asks only that each option be
  assigned on a Borel set; its bounds (a) hold for every option at every t, and admissibility (𝔜_(o_t,t) ≤ 𝔜_(∘,t),
  𝔜′_(o_t,t) ≤ 𝔜′_(∘,t)) enters only (b), the comparison with Π. lem:tl5-hflambda-mixed (11512–11525) adds admissibility
  in products, again only for the comparison. thm:tl5-hfaleph4 (11926–11934) holds for every choice. A choice constant
  on finitely many slabs is Borel. Confirmed.
- **The same option in 𝔜^Λ_(1,t) and 𝔜′_(o_t,t).** r_M reads `sm['choice']` and `sm['opts']` and, for ∘, `sm['iuM']`
  (integrals.py:497–504), so the slab's o_k (and its 𝔲_M) are those S_M used. Confirmed.
- **The choice minimises 𝔜^Λ_(1,t) alone** (283–290), not the slab's contribution to the closing, in which the same
  option also enters 𝔯_M through 𝔜′ (and so η_ℵ). Valid, since every choice is; not necessarily the best (n2).

## 3. 𝔲_M and measurability (brief item 3)

**Does the text require 𝔲_M continuous?** Yes. def:tl5-hfe-constants (7566) and thm:tl5-hfe (7605) take 𝔲_M a
positive continuous function on D̄, and lem:tl5-hfxi-choices (10252–10260) states continuity on D̄ as the hypothesis.
A value fixed per τ₁-slab is not continuous on D̄. The report is right that the text, as written, does not admit it.

**Is the report's limit argument (§6 item 5, lines 806–814) correct and complete?** Correct in its conclusion,
incomplete and with one wrong word (m2):
- "𝔱_(3,1) decreasing" (810) does not give "at most the larger of its values at the two neighbouring 𝔲_M's" for
  the ∘ bracket μ𝔱_(3,0) + 𝔱_(3,1)[𝔩(𝔙₂)]²: a decreasing term bounds by the smaller neighbour, the convex one by the
  larger, and their sum by neither. What holds is that 𝔲 ↦ 𝔲⁻¹ is **convex**, so the whole ∘ bracket, a supremum over
  the face of functions convex in 𝔲, is convex in 𝔲 and lies below the larger of its two end values.
- It omits **𝔜′^l_(1,t) = 7(μ/ν)^(3/2)𝔱_(3,1)(t; 𝔲_M)^(1/2)ς_t** (7582), through which the same 𝔲_M enters 𝔯_M, η_ℵ and
  A_ℵ. It is decreasing in 𝔲, so on a window it is at most its value at the smaller neighbour: also bounded by the larger
  of the two neighbouring slab values. It should be said.
- It should say that the continuous 𝔲_M is taken as a function of τ₁ alone (a ramp in τ₁ on each window), so that it is
  constant on each face Σ₁(t, v*); and that every quantity of the closing (S_M, 𝔯_M, ε_M, hence η_ℵ, A_ℵ, B_ℵ) is
  monotone in the window integrals and the closing's inequalities (η_ℵ > 0, 4A_ℵB_ℵ < 1, 𝔰_*^ℵ < 𝔰₁) are strict, so the
  excess (slab ends × δ × the largest integrand) → 0 preserves them.

With those three repairs the argument is complete.

**A shorter route the text could take.** 𝔲_M enters only through lem:tl5-hfe-face (7460–7470) at the step for Y₁
(7634–7636), on the faces Σ₁(a, b) and the sphere S_a with a = τ₁(p), and through the constants formed with it as
factors under suprema over those faces (lem:tl5-hfxi-choices, 10265–10270). On each of these τ₁ is constant. So a 𝔲_M
that is a function of τ₁ alone, constant on finitely many intervals, is constant on every face, curve and leaf it is
used on, which is all the proofs use. Draft, for the end of lem:tl5-hfxi-choices's statement (10260), in the text's
style:

> For N = 4 the weight 𝔲_M may also be any positive function of τ₁ alone that is constant on each of finitely many
> intervals: it is used only on the faces Σ₁(a, b) and the spheres S_a, on which τ₁ = a, and there it is constant.

**The evaluator's per-row 𝔲_M** is piecewise constant in u, so it is in the same position for continuity, and in a
slightly worse one for the sentence above: a step in u is not constant on the slanted faces Σ₁(t, v*), so the sentence
does not admit it; the limit argument does (pointwise convexity in 𝔲 on each face). Since the evaluator's leaves are
float estimates and not bounds of the text, this changes nothing in the record.

**Measurability of the brackets in t.** A real gap, and a narrow one (m3 against the text; the report's "not a defect
found", 159, understates it). The faces Σ₁(t, b) and Σ₂(a, t) are segments whose ends move continuously (piecewise
linearly) with t, so they vary continuously in the Hausdorff metric; the supremum over them of an upper semicontinuous
point function is upper semicontinuous in t, hence Borel, and the L² face norms of a bounded measurable s are
measurable by Fubini. The text secures this everywhere it chooses something pointwise (options on Borel sets, 11237;
the ways of lem:tl5-hff-zero, 11126–11127). The one freedom it leaves open is lem:tl5-hft-face (5992–5993): "numbers α, β,
ρ fixed for each face Σ₁(a, b)", with no condition on how they vary with the face. Through h₀ they set 𝔳₀ and 𝔴₀ on
each face, so t ↦ [𝔳₀⁶R⁻³ …]_t, 𝔵_r(t), 𝔪(t) can be non-measurable for a wild choice. It does not touch the bounds (the
slab sums bound every choice measurable or not, and the evaluator and the stub use one form for all faces), but the
text's integral is then undefined. Draft, appended to the first sentence of lem:tl5-hft-face (5993):

> …, the numbers being chosen as Borel functions of the face's parameter t (constant on each of finitely many intervals
> suffices), so that the functions of t formed with 𝔳₀ and 𝔴₀ below are Borel.

An alternative that needs no change of hypothesis: read each dt-integral of sec:tl5-hfs ff. as an upper integral,
which is monotone and subadditive and so serves every bound the closing uses. The first is the cleaner sentence.

## 4. Soundness of the machinery (brief item 4)

- **Exact incidence.** `clip_halfplane` (slabg.py:127–147) is Sutherland–Hodgman in Fractions; `Domain.polygon`
  (154–163) clips each float box, taken as exact dyadic Fractions, to u ≥ −10, v ≥ ½, u ≤ u*, v ≤ v*, τ₁ ≤ u*, τ₂ ≤ v*,
  and `Cells.add` (175–188) keeps the min and max of τ₁, τ₂ over its vertices. The polygon is convex and τ linear, so
  that interval is exactly the image: a cell meets Σ₁(t, v*) iff t lies in its τ₁-range. The cells' polygons cover D^κ
  (the grid, with the extension column, covers the box), so every point of Σ₁(t, v*) lies in a cell of the slab
  containing t. `incidence` (270–279) uses closed slabs and closed ranges, so a cell on a slab end is in both.
  Confirmed, and the geometry selftest confirms it on 3,631 face points.
- **Branch and bound** (`SlabMax`, 282–333). A popped cell is replaced in that slab by those of its children that meet
  I_k. The children are made at a float midpoint strictly inside (`splittable`, 197–200), from exact polygons, so they
  cover the parent; a child that does not meet I_k holds no point of a face of the slab. The heap therefore always
  covers the slab's faces, and M_k = the largest upper bound in it. Every exit (the top cell needs no split, is at
  dmax, or cannot be split; `iters`; `patience`) returns that M_k. The attained values `at` enter only the test
  `loose` and are never returned. **Every stopping rule returns an upper bound.** Confirmed.
- **Outward rounding.** IV steps one ulp outward after every operation (64–112); `iv_sum_up` sums widths × maxima
  exactly in Fractions and rounds once up (118–124); slab ends and τ are Fractions. Two sites in integrals.py round
  to nearest inside a bound (finding m1). `exp_half_up`, `exp_neg_up` (phi.py; integrals.py:355–357) and `wint` /
  `wint_neg` (94–130) add margins of 4u and 8u to libm's exp and expm1, which assumes those are faithful to within
  about an ulp (glibc's are) and, for `wint`, that x = a_max h/2 stays below about 4 (the rounding of the argument
  costs about u(1 + x)); with slabs cut into 8 pieces at the rates' nodes, x is below 0.1 at equal-mass K = 50 and
  below 1.8 even for uniform K = 50 slabs in D* (a_o ≤ 159). Sound, but the assumption should be stated (n3).
- **The factored weight.** On Σ₁(t, v*), τ₁ ≡ t, so e^(Φ_o(τ₁)/2) = e^(Φ_o(t)/2) on the whole face and
  sup_(Σ₁(t)) F e^(φ/2) = e^(Φ_o(t)/2) sup_(Σ₁(t)) F e^(Φ_i(τ₂)/2) ≤ e^(Φ_o(t)/2) M_k for t ∈ I_k. Integrating over I_k:
  **the bound is the slab's supremum of the bracket times the integral of the weight**, not the product of two
  suprema, and it bounds the text's ∫ sup exactly as stated (integrals.py:56–60, 76–92, 132–136). Σ₂ the same with o, i
  exchanged (τ₂ ≡ t). S_M's w_t has φ(t, v*), a function of t alone (333); the S-norm's e^(−Φ_o(t)/2) leaves the
  square root the same way (464–466). `wint` bounds ∫ e^(Φ/2) per piece by e^(Φ(x₀)/2)(e^(a_max h/2) − 1)/(a_max/2),
  valid because Φ(t) ≤ Φ(x₀) + a_max(t − x₀) on a piece where the rate is linear; `wint_neg` the mirror with a_min.
  Mode `uv` bounds e^((Φ_o(u) + Φ_i(v))/2) on a cell by its value at (min(τ₁max, e_(k+1), u₁), min(τ₂max, v₁)), valid as
  u ≤ τ₁ and v ≤ τ₂.
- **Slab edges** (`by_density`, 248–258): quantiles of a float density on 20,001 points, rounded to binary64 and taken
  as exact Fractions, the ends exactly lo and hi; duplicates are dropped, so K can come out smaller (the runs record
  K1, K2). Any increasing edges give valid bounds. Confirmed.
- **The extension column and its clamp** (`grid_cells`, 213–232): when the grid stops short of u*, a column to up(u*)
  is added (the polygon clip removes what lies beyond u*), and the stub there returns the last row clamped. The clamp
  is a float reading (the report's §6 4(c)). In D* the column [float(−1.1), up(−11/10)] is **one** ulp (2.2·10⁻¹⁶) wide,
  not two (report 539–541; n4); it cannot be split and its clamp equals the last row, so it changes nothing.
- **Labels.** S_F and S_M carry the weakest of the provider's, the scalars' and the rates' labels (integrals.py:194,
  339–344). `r_M` (483–529) and `S_norm` (457–469) return **no label**, and `r_w` omits the rates' label, correctly
  since it has no weight. The report's §6 (780) says every result is "labelled by the weakest input"; for 𝔯_M, ε_M and
  ε that is not so (m4).
- **The stub's three readings (report §6 item 4).**
  - (a) (∂_γ¹)² ≤ |∂_γ|² is **a bound**, not a reading: a component is at most the norm, and the text itself uses
    ∂_γ¹ ≤ |∂_γ| (10856). A proved provider needs only an enclosure of |∂_γ|.
  - (b) The leaf measure is dμ = R³ dω with ∫ dω = 2π² (3797, 3807), so ∫_leaf f² dμ ≤ 2π² sup_leaf(R³ f²) ≤
    2π² sup R³ · sup f². Both are **bounds**. The code forms the first, the tighter one (vol·f² per x node,
    validate_r.py:31–35); the report's 4(b) describes the second, the evaluator's `Ro` (n6). What is a **float
    reading** is taking the leaf supremum at the 15 x nodes; a proved provider must bound the leaf.
  - (c) The clamp on the strip [−2.0228, −2] of D_A is a **float reading**; a proved provider covers the strip by its
    own enclosure. It matters: the strip carries most of (ii) on S_M at (1, D_A) (§6 below).
  - Not in the report's list but of the same kind: the couplings C_(E,3), C_(E,4) read off the evaluator's FQ/F4
    ratios and 𝔠^Mq_r from the evaluator are float couplings, and the rates are the evaluator's node values; the report
    lists them in its items 2–3.
- **The leaf reading is mislabelled** (m5). provider.py:18–20 and the report (246, 253–255) say the stub's enclosure
  is exact for the stub and that per-piece brackets are "a bound for any covering of the leaf". With `leaf='nodes'`
  (the default, and the reading every validation run used) the pieces are 15 points, which do not cover the leaf, and
  a bracket of several factors formed per node is the interpolant's value at the nodes, not an upper bound of the
  interpolant between them; the selftest `t_leaf` shows exactly this ([a b] = 0 at the nodes against x(1 − x) = 1/4
  between). The report's 804 calls the same thing "the stub's piecewise-linear reading in x". The reading is the
  evaluator's own, so the validation compares like with like; it is a float reading of the leaf, and should be named
  as one. `leaf='intervals'` is the covering reading.

## 5. Selftests (brief item 5)

**Re-run.** selftest.py, copied unchanged (d579ab4b) into S/rslabg/code/ with the modules it imports (slabg 1b490b28,
integrals 0111cec2, provider 1e8ab12f, phi 82d0cd91, ball 379625b6), run whole: **51 PASS, 0 FAIL** (code/selftest_rslabg.log,
md5 2c0e841a; cpu 355 s, wall 1,790 s at about a fifth of a core, 148 MB). Sorted, its 51 PASS lines are identical to the
last printed digit to SLAB-G's two logs (selftest_leaf.log and selftest_leafonly.log), so every slack, refinement count
and control figure the report's §3 table quotes is reproduced.

**Count.** 2 (leaf) + 2 (geometry) + 2 (interval) + 2 × [5 (S_F) + 5 (negative controls and their twins) + 2 (Ball)]
+ 3 (S_M) + 2 × [2 × 4 (S-norm) + 1 (halved lines)] = 51, as the report says.

**The negative controls, each against its twin.**
- κ′ of the wrong sign in the incidence (geometry): misses face points; the correct incidence on the same 3,631 points
  misses none. Rejected for the right reason.
- τ₁ = u − κ′(v − ½) for every cell, base and refined, 512 slabs, refined: falls below the exact value with e^(−u)
  (the shift is to larger u); its twin, the same run with the correct τ₁, is a bound. Rejected for the right reason,
  beside its twin.
- e^(−φ/2) in place of e^(φ/2): far below (−62 %). Its nearest twin is the refined 512-slab run, not an unrefined one;
  the gap is too large for that to matter (n).
- Incidence shifted by one slab, 8 slabs, unrefined: falls below with e^(u); the correct incidence on the same 8
  unrefined slabs is a bound. Rejected for the right reason, beside its twin.
- Line heights halved (S-norm): below the closed form. Its twin is the S-norm test itself at 256 slabs, depth 0
  (n = 256 is in the e^(−φ) series). Right reason.
- Leaf: [a b] per node is 0 where per interval and per whole leaf it is 1, and [a][b] as two brackets is 1 in all
  three: this pins the reading; it is a control of the reading, not of a bound (see m5).

**What the selftests do not cover** (m6):
- 𝔯_w, 𝔯_M and ε_M have **no** selftest: `r_w`, `r_M` and the ε_M coefficient are never run against a closed form.
  The report's "𝔯, ε and ε_M are built and selftested" (60, 821) is true of ε's S-norms only.
- S_M is tested only with constant brackets and 𝔠^Mq₂ = 0 (selftest.py:178), so partB, 𝔜^Ω_(2,t) and its inner
  r = 2 minimum, 𝔛₂ and the decomposed 𝔜₂ brackets are never exercised; D = 0, so the two forms differ only through 𝔲.
  The comment at selftest.py:191 announces a negative control "a choice by the GREATEST bound … must be rejected"
  that is not implemented.
- `GridFloatProvider` appears only in `t_leaf` (a 3 × 3 grid of constants): its interpolation, its clamp and the
  extension column are untested; every selftest grid ends exactly at u*.
- Mode `uv`, equal-mass slabs (`by_density`) and `wint` with piecewise-linear rates (the selftests use constant
  rates, for which `wint` is exact) are exercised only by the validation, which has no exact reference.
These leave the soundness argument of §4 standing (each is a composition of checked pieces), but the first two are
where a transcription slip would go unseen.

@@SEC6@@

@@SEC7@@

## 8. Costs and slack (brief item 8)

- **The figures.** Every range of §5.1, §5.2 and §5.4 agrees with the per-case tables of §4.3: the K = 50 slack
  ranges (S_F Σ₁ 0.011–0.030, Σ₂ 0.014–0.050; S_M 0.016–0.036 and 0.017–0.035), the K = 200 and 800 ranges, the falls by
  1.9–3.7 (50 → 200) and 1.4–3.1 (200 → 800, S_F), and the times (S_F 9–30 s at K = 200, 40–91 s at K = 800; S_M 206–297 s
  at K = 50, 838–1,218 s at K = 200). The K = 50 figures I re-ran (§6) reproduce to the fourth decimal.
- **The recommendation is sound**: equal-mass slabs, mix 0.2 on Σ₁ and 0.5 on Σ₂ (the mix table of §5.3 supports
  both), K = 800 for S_F and K = 200 for S_M, dmax raised with K for a slack below 0.002. Against what the slack must be
  read against, it is small: in D_A the closing binds and the pins carry a factor of about 9 (§6), so a slack of 0.01
  to 0.015 decades costs 2.3–3.5 % of it.
- **Two things to add (n7).** The times are for the float stub, whose cell enclosure is an array lookup. In the
  proved run each of the 0.37–0.51 million S_M refinements at K = 200 calls the proved provider for 26 brackets on 15
  leaf pieces, so the provider's cost per cell, not the machinery, will set the run time; it is worth measuring on
  PORT-B's boxes before K is fixed. And the slack the proved run carries in D_A adds to the move of §6: the bound
  at the recommended K lies 0.048 / 0.027 decades above the record in log₁₀(S_F + S_M) at (1, D_A) / (2, D_A), of
  which the slack is about 0.008 / 0.007.

@@FILES@@

@@VERDICT@@
