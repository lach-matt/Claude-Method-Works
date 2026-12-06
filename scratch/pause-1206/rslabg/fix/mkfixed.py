"""R-SLAB-G: builds S/rslabg/SLAB-G.fixed.md from notes/reports/SLAB-G.md (f65b9294) by exact replacements, each
asserted to occur once; then fills the placeholders from fill.json.  usage: mkfixed.py"""
import json, hashlib, sys
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
SRC = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/notes/reports/SLAB-G.md'
s = open(SRC).read()
assert hashlib.md5(s.encode()).hexdigest().startswith('f65b9294')
R = []
R.append(("# SLAB-G: the τ-slab machinery of work package G, built on stub letters\n",
"# SLAB-G: the τ-slab machinery of work package G, built on stub letters\n\n"
"> **Fixed copy, by the reader R-SLAB-G** (from notes/reports/SLAB-G.md, md5 f65b9294). Every change is marked\n"
"> [R-SLAB-G] and is listed with its reason in the review, S/reader/reviews/R-SLAB-G.md; nothing else differs. The code\n"
"> fixes are in S/rslabg/code_fix/, the reader's runs in S/rslabg/.\n"))
R.append(("   bound, and every operation is rounded outward. The weight",
"   bound, and every operation is rounded outward [R-SLAB-G: but for three sites of `integrals.py` where a value rounded\n"
"   to nearest entered a bound, by about an ulp; fixed in S/rslabg/code_fix/, §2.3]. The weight"))
R.append(("   (κ′ of the wrong sign, e^(−φ/2), an incidence shifted by a slab, halved line heights, a leaf maximised before the\n"
"   bracket is formed). The two incidence controls are each set beside their correct twin.\n",
"   (κ′ of the wrong sign, e^(−φ/2), an incidence shifted by a slab, halved line heights, a leaf maximised before the\n"
"   bracket is formed). The two incidence controls are each set beside their correct twin. [R-SLAB-G: They do not test\n"
"   𝔯_w, 𝔯_M or ε_M, S_M's 𝔠^Mq₂ part, the stub's interpolation and clamp, mode `uv` or equal-mass slabs (§3).]\n"))
R.append(("   - **In D* the record's leaves overstate the text's integrals of the same stub**, by up to 0.06 decades on S_F and 0.18\n"
"     on S_M.\n",
"   - **In D* the record's leaves overstate the text's integrals of the same stub**, by up to 0.06 decades on S_F and 0.18\n"
"     on S_M.\n"
"   - [R-SLAB-G] **In D_A they understate them, and there the closing binds.** @@PIN_SUM@@ (§4.6)\n"))
R.append(("   - **𝔯, ε and ε_M are built and selftested** (ε's S-norms against closed forms) **but not validated against the\n"
"     evaluator.** The brief put S_F and S_M first, and their validation took the time. The patched evaluator and the\n"
"     scripts for it are ready (§6, item 7).",
"   - [R-SLAB-G] **𝔯, ε and ε_M are built**; ε's S-norms are selftested against closed forms, 𝔯_w, 𝔯_M and ε_M are\n"
"     not. @@VR_SUM@@ (§6, item 7)."))
R.append(("**ε** (route 𝔰, 7933: ε^f := ε^l; ε^ℵ = ε^Λ = ε^Ω = ε^Π so formed):",
"**ε** (route 𝔰, 7933: ε^f := ε^l; ε^ℵ = ε^Λ = ε^Ω = ε^Π so formed [R-SLAB-G: through every index between, each of\n"
"which restates ε so formed: 6443, 6735, 7744, 8144, 8340, 8648, 8970, 9234, 9536, 10921]):"))
R.append(("- **Observation (not a defect found):** measurability in t of the brackets themselves is not stated. A face supremum\n"
"  of a continuous function over the compact faces Σ₁(t, v*) is upper semicontinuous in t (the faces vary continuously),\n"
"  hence Borel; the forms (𝔳₀, 𝔴₀) are fixed per face (lem:tl5-hft-face (c)) and the text does not say how they vary\n"
"  with t. On slabs every bracket is replaced by a constant upper bound per slab, which sidesteps the question for the\n"
"  bound, not for the text's own integral.",
"- [R-SLAB-G] **Measurability of the brackets in t: a narrow gap in the text.** A face supremum of an upper\n"
"  semicontinuous function over the faces Σ₁(t, v*), which vary continuously with t, is upper semicontinuous in t, hence\n"
"  Borel, and the L² face norms are measurable by Fubini. But the forms 𝔳₀, 𝔴₀ are set per face by the numbers α, β, ρ\n"
"  of lem:tl5-hft-face (5992–5993), which the text leaves free from one t to the next; a wild choice makes\n"
"  t ↦ [𝔳₀⁶R⁻³ …]_t, 𝔵_r(t), 𝔪(t) non-measurable and the text's dt-integrals undefined. On slabs every bracket is replaced\n"
"  by a constant upper bound per slab, which bounds every choice, measurable or not; the text needs one clause (§6,\n"
"  item 6)."))
R.append(("  that is piecewise constant in τ₁, hence not continuous, and is reached as a limit of continuous choices (§6, item 5).",
"  that is piecewise constant in τ₁, hence not continuous, and is reached as a limit of continuous choices, or admitted\n"
"  directly by one sentence in the text (§6, item 5) [R-SLAB-G]."))
R.append(("a FLOAT stub is FLOAT, however proved its other parts).\n",
"a FLOAT stub is FLOAT, however proved its other parts). [R-SLAB-G: S_F and S_M carry it; `r_M` (𝔯_M, ε_M) and\n"
"`S_norm` (ε) return no label (§6). Three sites of `integrals.py` round to nearest inside a bound: the ∘ bracket's square\n"
"at 276–277 (μ𝔱_(3,0) and the product added unrounded, the sum rounded up once), 𝔜′'s c₁ = 2/𝔲 or 1/𝔲 at 502, and\n"
"√q · ς_t at 504. Each can fall below the exact value of its expression by about an ulp; S/rslabg/code_fix/integrals.py\n"
"rounds every step up (@@ROUND@@).]\n"))
R.append(("cell times the piece, so this is a bound for any covering of the leaf, and with one piece it is the plain enclosure.",
"cell times the piece, so this is a bound for any covering of the leaf, and with one piece it is the plain enclosure.\n"
"[R-SLAB-G: The pieces must cover the leaf. The stub's default `leaf='nodes'` takes the 15 x nodes, which do not: a\n"
"bracket of several factors formed per node is the interpolant's value at the nodes, not a bound of the interpolated\n"
"bracket between them (`t_leaf`: 0 at the nodes against x(1 − x) = 1/4 between). That is the evaluator's float reading\n"
"of the leaf supremum, and every validation run used it; `'intervals'` is the covering reading.]"))
R.append(("Its leaf pieces are the 15 x nodes (`leaf='nodes'`), which is the stub's\n  own reading of the leaf supremum and the evaluator's;",
"Its leaf pieces are the 15 x nodes (`leaf='nodes'`), which is the stub's\n  own reading of the leaf supremum and the evaluator's, a float reading and not a covering [R-SLAB-G];"))
R.append(("The selftests taught six things, and each is now in the code.",
"[R-SLAB-G] **Re-run.** @@SELF@@\n\n"
"[R-SLAB-G] **What the selftests do not cover.** 𝔯_w, 𝔯_M and ε_M have no selftest: `r_w`, `r_M` and the ε_M\n"
"coefficient are never run against a closed form (they are validated against the evaluator in §6, item 7). S_M is\n"
"tested with constant brackets and 𝔠^Mq₂ = 0 (selftest.py:178), so its second part, 𝔜^Ω_(2,t) with its inner r = 2\n"
"minimum, 𝔛₂ and the decomposed 𝔜₂ brackets are never run, and with D = 0 the two forms differ only through 𝔲; the\n"
"comment at selftest.py:191 announces a negative control (a choice by the greatest bound) that is not implemented.\n"
"`GridFloatProvider` appears only in `t_leaf`: its interpolation, its clamp and the extension column are untested, since\n"
"every selftest grid ends at u*; and every one starts at −10 exactly, which is why the overlapping rows of the S-norm at\n"
"line depth ≥ 1 on the evaluator's grid (§2.5) went unseen. Mode `uv`, equal-mass slabs and `wint` with piecewise-linear rates (the selftests use\n"
"constant rates, for which `wint` is exact) are exercised only by the validation. The negative control with e^(−φ/2) is\n"
"set beside the refined 512-slab run, not beside an unrefined twin; its −62 % makes that immaterial.\n\n"
"The selftests taught six things, and each is now in the code."))
R.append(("the extension column is two ulps wide,", "the extension column is one ulp (2.2·10⁻¹⁶) wide [R-SLAB-G],"))
R.append(("There they are conservative, and a run of the text's own integrals can expect up to that much back.\n",
"There they are conservative, and a run of the text's own integrals can expect up to that much back.\n\n"
"[R-SLAB-G] **In D_A the record's leaves understate the text's integrals, and there the closing binds.** @@PIN_46@@\n"))
R.append(("- **The quadratures T** take 25 to 40 s a case, and the refined ones of §4.6, at two resolutions, about a minute.\n"
"  They are not part of the machinery.\n",
"- **The quadratures T** take 25 to 40 s a case, and the refined ones of §4.6, at two resolutions, about a minute.\n"
"  They are not part of the machinery.\n"
"- [R-SLAB-G] **These are the stub's times**, whose cell enclosure is an array lookup. In a proved run each of the\n"
"  0.37 to 0.51 million S_M refinements at K = 200 calls the provider for 26 brackets on every leaf piece, so the\n"
"  provider's cost per cell, not the machinery, will set the time; it should be measured on PORT-B's boxes before K is\n"
"  fixed.\n"))
R.append(("and the margins of the closing inequality, which are not known here.",
"and the margins of the closing inequality, which are not known here [R-SLAB-G: in D_A the closing binds and the\n"
"targets carry a factor of 8.8 to 9.6 (§4.6), and a slack of 0.01 to 0.015 decades is a factor 1.02 to 1.04 against it; in D*\n"
"the closing does not bind, with 0.72 and 1.00 decades to spare (the record's 𝔰_* column)]."))
R.append(("given, labelled by the weakest input. What it is given here",
"given, labelled by the weakest input [R-SLAB-G: S_F and S_M are; `r_M` and `S_norm` return no label and need one\n"
"before a proved run]. What it is given here"))
R.append(("   (a) (∂_γ¹)² in 𝔜′_(o,t) is bounded by |∂_γ|² (as the evaluator does);\n"
"   (b) the leaf measure dμ is bounded by 2π² max_x R³ per cell (the evaluator's `Ro`), and the leaf supremum by the\n"
"       maximum over 15 x nodes (the stub's piecewise-linear reading in x); a proved provider bounds the leaf;\n",
"   (a) (∂_γ¹)² in 𝔜′_(o,t) is bounded by |∂_γ|² (as the evaluator does) [R-SLAB-G: a bound, not a reading: a\n"
"       component is at most the norm, as the text itself uses at 10856; a proved provider needs an enclosure of |∂_γ|];\n"
"   (b) [R-SLAB-G] the leaf integral ∫ f² dμ, with dμ = R³ dω and ∫ dω = 2π² (3797, 3807), is at most\n"
"       2π² sup_leaf(R³ f²), which the code forms (vol·f² per x node); the evaluator's `Ro` takes the larger\n"
"       2π² max R³ · max f². Both are bounds. The float reading is the leaf supremum taken at the 15 x nodes, which do not\n"
"       cover the leaf; a proved provider bounds the leaf;\n"))
R.append(("5. **𝔲_M per slab.** def:tl5-hfe-constants asks 𝔲_M to be a positive continuous function on D̄ (10253–10260); a value\n"
"   fixed per τ₁-slab is not continuous across slab ends. The bound is still reachable: take 𝔲_M continuous, equal to the\n"
"   slab's value except on windows of width δ at the slab ends, where it moves monotonically between the two values; there\n"
"   𝔱_(3,0)(t; 𝔲) = [𝔳₀⁶R⁻³(𝔲 + 18𝔲⁻¹|D̂∂_γ|²)]_t is convex in 𝔲 and 𝔱_(3,1) decreasing, so on a window the ∘ bracket is\n"
"   at most the larger of its values at the two neighbouring 𝔲_M's, and the excess over the slab sum is at most\n"
"   (number of slab ends) × δ × (largest integrand), which → 0. The closing inequality is strict, so this suffices; but\n"
"   it is a step the text does not state, and the evaluator's per-row choice of 𝔲_M has the same character. Options in\n"
"   U_Ω need no continuity (assigned on Borel sets, 11236–11238).\n",
"5. **𝔲_M per slab.** def:tl5-hfe-constants asks 𝔲_M to be a positive continuous function on D̄ (10253–10260); a value\n"
"   fixed per τ₁-slab is not continuous across slab ends. [R-SLAB-G, corrected:] The bound is still reachable. Take 𝔲_M\n"
"   continuous and **a function of τ₁ alone**, equal to the slab's value except on windows of width δ at the slab ends,\n"
"   where it moves monotonically between the two values; it is then constant on every face Σ₁(t, v*). 𝔲 ↦ 𝔲⁻¹ is\n"
"   convex, so 𝔱_(3,0)(t; 𝔲) and 𝔱_(3,1)(t; 𝔲) are suprema over the face of functions convex in 𝔲, and so is the ∘\n"
"   bracket μ𝔱_(3,0) + 𝔱_(3,1)[𝔩(𝔙₂)]²; on a window it is at most the larger of its values at the two neighbouring\n"
"   slab values (a decreasing 𝔱_(3,1) alone would not give this). The same 𝔲_M enters 𝔜′^l_(1,t) =\n"
"   7(μ/ν)^(3/2)𝔱_(3,1)(t; 𝔲_M)^(1/2)ς_t (7582), and through it 𝔯_M, η_ℵ and A_ℵ; it is decreasing in 𝔲, so on a window it\n"
"   too is at most the larger of its two neighbouring values. The excess of S_M, 𝔯_M and ε_M over the slab sums is at\n"
"   most (number of slab ends) × δ × (largest integrand), which → 0, and the closing's three conditions (η_ℵ > 0,\n"
"   4A_ℵB_ℵ < 1, 𝔰_* < 𝔰₁) are strict, so they survive the limit. The evaluator's per-row 𝔲_M is in the same position\n"
"   for continuity. **A shorter route the text could take:** 𝔲_M is used only through lem:tl5-hfe-face on the faces\n"
"   Σ₁(a, b) and the spheres S_a with a = τ₁(p) (7460–7470, 7634–7636), and in the constants formed with it as factors\n"
"   under suprema over such faces; on each τ₁ is constant. A sentence at the end of lem:tl5-hfxi-choices (10260) would\n"
"   admit the per-slab value directly: \"For N = 4 the weight 𝔲_M may also be any positive function of τ₁ alone that is\n"
"   constant on each of finitely many intervals: it is used only on the faces Σ₁(a, b) and the spheres S_a, on which\n"
"   τ₁ = a, and there it is constant.\" Options in U_Ω need no continuity (assigned on Borel sets, 11236–11238).\n"))
R.append(("6. **Measurability of the brackets in t** (§1.4): not stated in the text; the slab bounds sidestep it for the bound, not\n"
"   for the text's own integral.\n",
"6. **Measurability of the brackets in t** (§1.4) [R-SLAB-G]: the one freedom the text leaves is the numbers α, β, ρ of\n"
"   lem:tl5-hft-face, fixed per face with no condition from one t to the next (5992–5993). The slab bounds bound every\n"
"   choice; the text's own integral needs a clause there, for instance: \"with numbers α, β, ρ fixed for each face\n"
"   Σ₁(a, b), in (c) the same for all the faces Σ₁(t, b) with one t, and Borel in t (constant on each of finitely many\n"
"   intervals suffices),\". Read the dt-integrals as upper integrals otherwise.\n"))
R.append(("7. **𝔯 (𝔯_w, 𝔯_M), ε and ε_M are built and selftested, but not validated against the evaluator.**",
"7. [R-SLAB-G] **𝔯 (𝔯_w, 𝔯_M), ε and ε_M are built; ε's S-norms are selftested, and R-SLAB-G has validated all three\n"
"   against the evaluator.** @@VR_6@@\n\n"
"   SLAB-G's original item, superseded: **not validated against the evaluator.**"))
R.append(("  maximum over the slab is at an end or at the kink, exactly). The rows may be those of a regular sub-grid (`depth` d:\n"
"  every base cell split d times), which removes the partial-row slack.",
"  maximum over the slab is at an end or at the kink, exactly). The rows may be those of a regular sub-grid (`depth` d:\n"
"  every base cell split d times), which removes the partial-row slack. [R-SLAB-G: on the evaluator's grid, whose first\n"
"  node is one ulp above −10, an unsplittable one-ulp column stays at depth 0 and the rows keyed by v0 overlapped, so\n"
"  for d ≥ 1 the sum counted half of each split row twice: a valid but looser bound that grew with d. In\n"
"  S/rslabg/code_fix/ the rows are the partition refined by every cell's range, a cell in every row it covers. Every\n"
"  validation run used d = 0, which was exact. @@LINES_FIX@@]"))
R.append(("argument is measured separately (§4). The rates must be ≥ 0 (asserted in `wint`; they are).",
"argument is measured separately (§4). The rates must be ≥ 0 (asserted in `wint`; they are). [R-SLAB-G: the margins of\n"
"`exp_half_up`, `exp_neg_up`, `wint` and `wint_neg` (4u, 8u) assume libm's exp and expm1 faithful to about an ulp, as\n"
"glibc's are, and, for `wint`, x = a_max h/2 below about 4, since rounding the argument costs about u(1 + x); here x is\n"
"below 0.1 at equal-mass K = 50 and below 1.8 for uniform K = 50 slabs in D*.]"))
for a, b in R:
    n = s.count(a)
    assert n == 1, (n, a[:80])
    s = s.replace(a, b)
F = json.load(open(S + '/rslabg/fix/fill.json'))
for k, v in F.items():
    assert s.count('@@%s@@' % k) == 1, k
    s = s.replace('@@%s@@' % k, v)
left = [x for x in ('@@LINES_FIX@@', '@@PIN_SUM@@', '@@VR_SUM@@', '@@ROUND@@', '@@SELF@@', '@@PIN_46@@', '@@VR_6@@') if x in s]
open(S + '/rslabg/SLAB-G.fixed.md', 'w').write(s)
print('wrote', hashlib.md5(s.encode()).hexdigest(), 'placeholders left', left)
