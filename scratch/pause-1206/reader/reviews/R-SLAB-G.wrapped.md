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

## Summary

1. **Transcription** (§1): every integral and factor of the report's §1 agrees with the text symbol by symbol and with
   integrals.py; the chain s → ℵ is right, with the ε line shortened (n1).
2. **The options** (§2): a per-slab choice is admissible for thm:tl5-hfaleph4 as stated, and the slab's option (and
   𝔲_M) is the one used in both 𝔜^Λ_(1,t) and 𝔜′_(o_t,t). Confirmed.
3. **𝔲_M and measurability** (§3): the text does require 𝔲_M continuous; the report's limit argument reaches the
   right conclusion but needs one word changed and two steps added (m1). The brackets' measurability in t is a real,
   narrow gap in the text, not a non-finding (m2). A draft sentence for each is given.
4. **The machinery** (§4) is sound: exact incidence, every stopping rule of the branch and bound returns an upper
   bound, the factored weight is the slab's supremum of the bracket times ∫ e^(φ/2) and bounds the text's ∫ sup, the
   slab edges and the extension column are right. Three sites round to nearest inside a bound (**M2**, fixed in
   S/rslabg/code_fix/ and tested); at line depth ≥ 1 the S-norm's rows overlap on the evaluator's grid, which inflates
   the bound instead of tightening it (m7, fixed and tested); `r_M` and `S_norm` carry no label (m3); the 15-node leaf
   reading is a float reading the report calls a covering (m4).
5. **Selftests** (§5): re-run whole, 51 PASS, 0 FAIL, every printed figure identical to SLAB-G's logs; each negative
   control is rejected for the right reason beside its twin. 𝔯_w, 𝔯_M, ε_M and S_M's second part have no test (m5).
6. **S_F and S_M** (§6): re-run at (1, D_A), K = 50, from a dump I made myself; every leaf, every difference (i)–(iv),
   every refinement count and the options reproduce the report's figures to the fourth decimal, and the signs and sizes
   of (i)–(iv) follow from the geometry and the weights. **In D_A, where the closing binds, the record's leaves
   understate the text's integrals of the same stub, so the printed D_A targets of P-APPC2 are about 1/8.8 to 1/9.6 of
   the need, not one tenth. They still close. This is a finding against the evaluator and the targets (M1), to be
   carried into the proved run; the report drew the D* consequence but not this one (m6).**
7. **𝔯, ε and ε_M** (§7), validated as the brief asks at (1, D_A) and (1, D*): every leaf reads exactly from the dump;
   𝔯_w's bounds fall through the record as K grows; ε's weight-1 S-norms come down on the record (at K = 800, line depth
   3: +0.009 and −0.0007 at (1, D_A), −0.019 and −0.012 at (1, D*)), and with e^(−φ), the text's own 𝒮, they lie 0.84 to
   1.47 decades below it; 𝔯_M and ε_M lie up to 0.21 above the record at (1, D_A), K = 50, where they weigh under 1 % of
   𝔯 and 10^(−11.6) of ε's ϱ term, and below it at (1, D*). The one leaf the text's integral exceeds beyond the slab
   slack is 𝒮₀[s_N[2R̂ic]] at (1, D_A), by at most 0.009 (in M1).
8. **Costs and slack** (§8): the figures agree with the per-case tables, and the recommendation (equal-mass slabs, K =
   800 for S_F and 200 for S_M) is sound; the provider's cost, not the machinery's, will set the proved run's time (n6).

## Findings

Graded M (a bound that is not a bound, a transcription that could lower a number, a claim about the text that is false),
m (a gap or mislabel that does not change a bound) and n (wording). Report line numbers are those of
notes/reports/SLAB-G.md (f65b9294).

| | where | what is wrong | fix |
|---|---|---|---|
| **M1** (against the evaluator and the targets, not SLAB-G's code) | S/comb27/levelM_dz.py 2263 (φ(u, v)), 2529–2530 (S_F leaves: trapezoid over the u rows, which stop at −2.0228 in D_A), 447–451 and 1723 (𝒮 with weight 1 on the same rows); proofs/P-APPC2.md 1231–1240 and 1249–1250; notes/reports/COMB27.md 20–21, 55–56 | In D_A, where the closing binds (𝔰_* −0.011 at (1, D_A), −0.009 at (2, D_A)), the record's leaves are floats that **understate the text's integrals of the same stub**: log₁₀(S_F + S_M) by 0.040 and 0.019 decades (Ttau; 0.048 and 0.027 at the bounds, K = 800 on S_F and 200 on S_M), and 𝒮₀[s₄[2R̂ic]], the weight-1 norm P-APPC2 forms f with, by at most 0.009 decades (the bound at K = 800 and line depth 3 on the fixed code, m7; about 0.003 by extrapolation in the depth), while 𝒮₀ of ε's ϱ part is at or below the record (−0.0007 at depth 3) at (1, D_A). The closing's need of f falls by 0.040 to 0.057 decades and that of ϱ by 0.039 to 0.048 (in 𝒮₀; in the text's 𝒮 the ϱ need rises by 0.8). So the D_A targets 10^(−20.47) / 10^(−20.62) and 10^(−19.41) / 10^(−19.53) are about 1/8.8 to 1/9.2 at (1, D_A) and 1/9.2 to 1/9.6 at (2, D_A) (f; ϱ_t the same if ε's ϱ part is formed with 𝒮₀) of the need, not "one tenth" (P-APPC2 1231–1234). They still close. In D* the record's leaves overstate the text's (conservative) and the closing does not bind there. | Carry into the proved run: form the D_A targets from the text's τ-integrals (φ(τ₁, τ₂), the faces Σ₁(t, v*) to u*, the strip to u* = −2), or keep the measured factor (about 1.1 on S_F + S_M, 1.10 to 1.14 in all on f at (1, D_A)) in hand. In P-APPC2 sec:appc-outcomes, "one tenth of the bound that its closing needs" is one tenth of the evaluator's need. Detail in §6. |
| **M2** | S/slabg/integrals.py 276–277, 502, 504 | Three sites round to nearest inside a bound, against the report's "every operation is rounded outward" (25, 213): the ∘ bracket's square adds μ𝔱_(3,0) and the product unrounded and rounds the sum up once; 𝔜′'s c₁ = 2/𝔲 or 1/𝔲 is unrounded; √q · ς_t multiplies a correctly rounded root by ς_t and rounds once. Held against exact rationals on 200,000 random binary64 inputs each (code_fix/test_round.py), the original falls below the exact value of its expression in **76** (276) and **977** (504) cases, and in none at 502, where nothing guarantees it. The deficit is at most about an ulp, far inside every slack, so no printed figure moves; but a proved run must not carry it. | Fixed in S/rslabg/code_fix/integrals.py (bd46f5fd, which also carries m7's fix; b459e99b, code_fix/integrals_pre_lines.py, without it): every step rounded up. The fixed sites fall below in 0 of the 200,000 at each; the S_M selftest re-run on the fixed code (b459e99b; m7's fix touches no S_M code) passes (slack 7.550·10⁻¹⁵, ∘ winning the tie in 256 of 256 slabs, least bound (1.0, 2), the figures of the original), and at (1, D_A), K = 4, S_M, 𝔯_M and ε_M move by at most one ulp: S_M's two parts, 𝔯_M's η₀ coefficient and ε_M identical, 𝔯_M's ϱ coefficient up by 2.2·10⁻¹⁶ relative, the options the same (calc/rm_small.py, code/rm4_orig.json against code/rm4_fix.json). |
| m1 | report 806–814 (§6 item 5), 164–168 | The 𝔲_M limit argument has one wrong word and two omissions. "𝔱_(3,1) decreasing" does not give "at most the larger of its values at the two neighbouring 𝔲_M's" for the ∘ bracket: what does is that 𝔲 ↦ 𝔲⁻¹ is convex, so the bracket (a supremum of functions convex in 𝔲) is convex. It omits 𝔜′^l_(1,t) (7582), through which 𝔲_M enters 𝔯_M, η_ℵ and A_ℵ. It does not say that the continuous 𝔲_M is taken as a function of τ₁ (so constant on each face) or that the closing's three inequalities are strict. | Corrected text in the fixed copy, §6 item 5, with the one-sentence alternative for the text (§3 below). |
| m2 | report 159–163, 818–819 | "Observation (not a defect found)" understates it. The brackets' measurability in t is a real, narrow gap in the text: the numbers α, β, ρ of lem:tl5-hft-face (5992–5993) that set 𝔳₀, 𝔴₀ on each face are free from one t to the next, and a wild choice makes the text's dt-integrals undefined. The slab bounds bound every choice; the text's integral needs a clause. | Fixed copy §1.4 and §6 item 6, with the draft clause (§3 below). |
| m3 | report 214, 781; integrals.py 457–469 (`S_norm`), 483–520 (`r_M`) | "Every result carries the weakest label that entered it" and "labelled by the weakest input" are false for 𝔯_M, ε_M and ε: `r_M` and `S_norm` return no label. With a MIXED provider their results would carry none. | Fixed copy §2.3 and §6; in the code, return `label=weakest(A.P.label, A.rlab, labels of the scalars used)` from both before a proved run. |
| m4 | report 244–246, 256–258, 804; provider.py 6–9 against 25–27 and 56 | The interface asks for leaf pieces **covering** the leaf (provider.py 6–9; the report's "a bound for any covering"), and the default `leaf='nodes'`, which every validation run used, gives 15 points, not a covering: a bracket of several factors per node is the interpolant's value at the nodes, not a bound between them (`t_leaf` itself shows 0 at the nodes against x(1 − x) = 1/4 between). The report's 804 calls it "the stub's piecewise-linear reading". It is the evaluator's float reading of the leaf supremum, which makes the validation like for like; it is mislabelled, not wrong. | Fixed copy §2.4 and §6 item 4(b): name it a float reading; `'intervals'` is the covering reading. |
| m5 | report 29–31, 60, 821; selftest.py 178, 191 | "𝔯, ε and ε_M are built and selftested" is true of ε's S-norms only: `r_w`, `r_M` and ε_M have no selftest. S_M is tested only with constant brackets and 𝔠^Mq₂ = 0 (178), so its second part, 𝔜^Ω_(2,t)'s inner minimum and the decomposed 𝔜₂ brackets never run; the comment at 191 announces a control (a choice by the greatest bound) that is not implemented; the stub's interpolation, clamp and extension column, mode `uv`, equal-mass slabs and `wint` on piecewise-linear rates are tested only through the validation. | Fixed copy summary item 3 and §3 (a list of what is not covered); add closed-form tests of `r_w`, `r_M` and S_M with 𝔠^Mq₂ ≠ 0 before a proved run. |
| m6 | report 34–49 (summary 4), 601–614 (§4.6) | The report draws the D* consequence (the record overstates the text) but not the D_A one, where the record understates the text and the closing binds: M1. The brief asked for it. | Fixed copy summary item 4 and §4.6. |
| m7 | S/slabg/integrals.py 360–385 (`Lines.__init__`), 404–413, 452; report 318–320 | At line depth d ≥ 1 the rows are keyed by each base cell's v0 and take the height of the first cell with that key. The evaluator's grid starts one ulp above −10 (uu[0] = −9.999999999999998), so `grid_cells` inserts a one-ulp column [−10, uu[0]] whose 36 cells cannot be split: they stay at depth 0, come first, and give each row keyed by a parent's v0 the parent's whole height, while the parent's upper children form a second row over the same upper half. The sum over rows counts that half twice. The result is still an upper bound, but a looser one that grows with d: at (1, D_A), K = 800, weight 1, the conv_s bound is 6,227 / 6,775 / 6,969 / 7,049 at d = 0 / 1 / 2 / 3, rising where the report (318–320) says the sub-grid "removes the partial-row slack". The selftests miss it because their grids start at −10 exactly. Every validation run used d = 0, which is exact. | Fixed in code_fix/integrals.py (bd46f5fd): the rows are the partition refined by every base cell's range, and a cell belongs to every row it covers; at d = 0 nothing changes. Re-run (code_fix/selftest_snorm.py): t_Snorm's 14 checks pass with the original's figures, and a regression check with the first u-node one ulp above −10 keeps the Σ₁ slack at 1.4·10⁻³ for d = 0, 1, 2 on the fix, where the original gives 0.22 and 0.32 and fails it. On the evaluator's (1, D_A) at K = 800 the fixed bound falls with d: conv_s +0.047 / +0.026 / +0.015 / +0.009 above the record at d = 0 / 1 / 2 / 3. Fixed copy §2.5. |
| n1 | report 103 | "ε^ℵ = ε^Λ = ε^Ω = ε^Π so formed" skips the indices between l and Π, each of which restates ε so formed (6443, 6735, 7744, 8144, 8340, 8648, 8970, 9234, 9536, 10921). | Listed in the fixed copy. |
| n2 | integrals.py 283–290; report 24–27 | The option of a slab is the one of least 𝔜^Λ_(1,t), not of least contribution to the closing, in which the same option also enters 𝔯_M through 𝔜′. Valid (every choice is), not necessarily the best. | A remark; no change needed. |
| n3 | report 218–229 (§2.3) | The margins of `exp_half_up`, `exp_neg_up`, `wint` and `wint_neg` (4u, 8u) assume libm's exp and expm1 faithful to about an ulp and, for `wint`, x = a_max h/2 below about 4. Both hold here (x < 0.1 at equal-mass K = 50, < 1.8 for uniform K = 50 in D*); phi.py's docstring states the first, the report neither. | One sentence in §2.3. |
| n4 | report 540 | In D* the extension column [float(−1.1), up(−11/10)] is **one** ulp (2.2·10⁻¹⁶) wide, not two. | Fixed copy §4.4. |
| n5 | report 803–804 | Item 4(a), (∂_γ¹)² ≤ \|∂_γ\|², is a bound, not a reading (the text uses ∂_γ¹ ≤ \|∂_γ\|, 10856). Item 4(b) describes the evaluator's `Ro` (2π² max R³ · max f²); the code forms the tighter 2π² sup(R³ f²) per node (validate_r.py 31–35). Both are bounds; the float reading is the 15 nodes. | Fixed copy §6 item 4. |
| n6 | report §5.1, §5.4 (680–681, 767–768) | The times are the stub's (array lookups); in a proved run the provider's cost per cell will set them. "The margins of the closing inequality, which are not known here": they are in the record (𝔰_*), and in D_A the slack the recommended K leaves (about 0.008 / 0.007 decades of the 0.048 / 0.027) is a factor 1.02 to 1.04 against a margin of 8.8 to 9.6. | Fixed copy §5.1 and §5.4. |
| n7 | report §3 table (the e^(−φ/2) control) | The e^(−φ/2) control's twin is the refined 512-slab run, not an unrefined twin; with −62 % it does not matter. | Noted in the fixed copy's §3. |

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
  10)), so the row heights are the right measure (360–413). In mode `tau`, ‖f‖_(1,t) = e^(−Φ_o(t)/2) (∫ e^(−Φ_i(τ₂))
  f²)^(1/2): `cell_eneg` keeps e^(−Φ_i(τ₂)) inside (416–433) and `wint_neg` integrates e^(−Φ_o(t)/2) (114–130). The leaf
  measure is dμ = R³ dω with ∫ dω = 2π² (3797, 3807), so 2π² sup_x(R³ f²) bounds the leaf integral; the code forms
  vol·f² per x node (validate_r.py:31–35), which is that bound read at the nodes (finding n5).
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
  finding M2.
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
incomplete and with one wrong word (m1):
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

**Measurability of the brackets in t.** A real gap, and a narrow one (m2 against the text; the report's "not a defect
found", 159, understates it). The faces Σ₁(t, b) and Σ₂(a, t) are segments whose ends move continuously (piecewise
linearly) with t, so they vary continuously in the Hausdorff metric; the supremum over them of an upper semicontinuous
point function is upper semicontinuous in t, hence Borel, and the L² face norms of a bounded measurable s are
measurable by Fubini. The text secures this everywhere it chooses something pointwise (options on Borel sets, 11237;
the ways of lem:tl5-hff-zero, 11126–11127). The one freedom it leaves open is lem:tl5-hft-face (5992–5993): "numbers α,
β, ρ fixed for each face Σ₁(a, b)", with no condition on how they vary with the face. Through h₀ they set 𝔳₀ and 𝔴₀ on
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
  exactly in Fractions and rounds once up (118–124); slab ends and τ are Fractions. Three sites in integrals.py
  (276–277, 502, 504) round to nearest inside a bound (finding M2). `exp_half_up`, `exp_neg_up` (phi.py;
  integrals.py:355–357) and `wint` / `wint_neg` (94–130) add margins of 4u and 8u to libm's exp and expm1, which assumes
  those are faithful to within about an ulp (glibc's are) and, for `wint`, that x = a_max h/2 stays below about 4 (the
  rounding of the argument costs about u(1 + x)); with slabs cut into 8 pieces at the rates' nodes, x is below 0.1 at
  equal-mass K = 50 and below 1.8 even for uniform K = 50 slabs in D* (a_o ≤ 159). Sound, but the assumption should be
  stated (n3).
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
- **The S-norm's rows** (`Lines`, integrals.py:360–413; `face_sq_up`, 436–455). At line depth 0 the rows are the
  grid's rows, a face of slab k meets row j only in cells of row j meeting I_k, and Σ_j h_j max_(row j ∩ I_k)[g] bounds
  ∫_face g dv exactly as the report argues. At depth d ≥ 1 it does not hold as built: the rows are keyed by each base
  cell's v0 and take the height of the **first** cell with that key. The evaluator's grid starts at uu[0] =
  −9.999999999999998, one ulp above −10, so `grid_cells` inserts the column [−10, uu[0]]; its 36 cells cannot be split,
  stay at depth 0, come first in the base, and give every row keyed by a parent's v0 the parent's whole height, while
  the parent's upper children form a second row over the same upper half (calc/lines_dbg.py: at d = 1 on Σ₁, 36 keys
  whose cells disagree on their upper end; Σ₂ none). The sum over rows then counts half of every split row twice. Each
  face point still lies in a row whose height counts it, so the result is **still an upper bound**, but the overlap
  adds slack where the report (318–320) says the sub-grid removes it, and it grows with d: at (1, D_A), K = 800, weight
  1, conv_s is 6,227 / 6,775 / 6,969 / 7,049 at d = 0 / 1 / 2 / 3 (code/vr3d_s1_-2.0.log); on a closed-form test with
  the first u-node one ulp above −10 the Σ₁ slack goes 0.0014 / 0.22 / 0.32 at d = 0 / 1 / 2 (m7). Every validation run
  used d = 0, which is exact. Fixed in code_fix/integrals.py (bd46f5fd): the rows are the intervals of the partition
  refined by every base cell's clipped range, and a cell belongs to every row it covers; at d = 0 this is the grid's
  rows. Re-run: t_Snorm's 14 checks pass on the fix with the original's figures (the selftest grids start at −10, so the
  rows are unchanged); the regression check keeps the Σ₁ slack at 0.0014 for d = 0, 1, 2 (code_fix/selftest_snorm.log;
  the original fails it, selftest_snorm_orig.log); and at (1, D_A), K = 800, the bound now falls with d: conv_s 6,227 /
  5,930 / 5,779 / 5,703, that is +0.047 / +0.026 / +0.015 / +0.009 above the record (code_fix/vr3d_fix_s1A.log).
- **Labels.** S_F and S_M carry the weakest of the provider's, the scalars' and the rates' labels (integrals.py:194,
  339–344). `r_M` (483–529) and `S_norm` (457–469) return **no label**, and `r_w` omits the rates' label, correctly
  since it has no weight. The report's §6 (780) says every result is "labelled by the weakest input"; for 𝔯_M, ε_M and
  ε that is not so (m3).
- **The stub's three readings (report §6 item 4).**
  - (a) (∂_γ¹)² ≤ |∂_γ|² is **a bound**, not a reading: a component is at most the norm, and the text itself uses
    ∂_γ¹ ≤ |∂_γ| (10856). A proved provider needs only an enclosure of |∂_γ|.
  - (b) The leaf measure is dμ = R³ dω with ∫ dω = 2π² (3797, 3807), so ∫_leaf f² dμ ≤ 2π² sup_leaf(R³ f²) ≤
    2π² sup R³ · sup f². Both are **bounds**. The code forms the first, the tighter one (vol·f² per x node,
    validate_r.py:31–35); the report's 4(b) describes the second, the evaluator's `Ro` (n5). What is a **float
    reading** is taking the leaf supremum at the 15 x nodes; a proved provider must bound the leaf.
  - (c) The clamp on the strip [−2.0228, −2] of D_A is a **float reading**; a proved provider covers the strip by its
    own enclosure. It matters: the strip carries most of (ii) on S_M at (1, D_A) (§6 below).
  - Not in the report's list but of the same kind: the couplings C_(E,3), C_(E,4) read off the evaluator's FQ/F4
    ratios and 𝔠^Mq_r from the evaluator are float couplings, and the rates are the evaluator's node values; the report
    lists them in its items 2–3.
- **The leaf reading is mislabelled** (m4). provider.py:18–20 and the report (246, 253–255) say the stub's enclosure
  is exact for the stub and that per-piece brackets are "a bound for any covering of the leaf". With `leaf='nodes'`
  (the default, and the reading every validation run used) the pieces are 15 points, which do not cover the leaf, and
  a bracket of several factors formed per node is the interpolant's value at the nodes, not an upper bound of the
  interpolant between them; the selftest `t_leaf` shows exactly this ([a b] = 0 at the nodes against x(1 − x) = 1/4
  between). The report's 804 calls the same thing "the stub's piecewise-linear reading in x". The reading is the
  evaluator's own, so the validation compares like with like; it is a float reading of the leaf, and should be named
  as one. `leaf='intervals'` is the covering reading.

## 5. Selftests (brief item 5)

**Re-run.** selftest.py, copied unchanged (d579ab4b) into S/rslabg/code/ with the modules it imports (slabg 1b490b28,
integrals 0111cec2, provider 1e8ab12f, phi 82d0cd91, ball 379625b6), run whole: **51 PASS, 0 FAIL**
(code/selftest_rslabg.log, md5 2c0e841a; cpu 355 s, wall 1,790 s at about a fifth of a core, 148 MB). Sorted, its 51
PASS lines are identical to the last printed digit to SLAB-G's two logs (selftest_leaf.log and selftest_leafonly.log),
so every slack, refinement count and control figure the report's §3 table quotes is reproduced.

**Count.** 2 (leaf) + 2 (geometry) + 2 (interval) + 2 × [5 (S_F) + 5 (negative controls and their twins) + 2 (Ball)]
+ 3 (S_M) + 2 × [2 × 4 (S-norm) + 1 (halved lines)] = 51, as the report says.

**The negative controls, each against its twin.**
- κ′ of the wrong sign in the incidence (geometry): misses face points; the correct incidence on the same 3,631 points
  misses none. Rejected for the right reason.
- τ₁ = u − κ′(v − ½) for every cell, base and refined, 512 slabs, refined: falls below the exact value with e^(−u)
  (the shift is to larger u); its twin, the same run with the correct τ₁, is a bound. Rejected for the right reason,
  beside its twin.
- e^(−φ/2) in place of e^(φ/2): far below (−62 %). Its nearest twin is the refined 512-slab run, not an unrefined one;
  the gap is too large for that to matter (n7).
- Incidence shifted by one slab, 8 slabs, unrefined: falls below with e^(u); the correct incidence on the same 8
  unrefined slabs is a bound. Rejected for the right reason, beside its twin.
- Line heights halved (S-norm): below the closed form. Its twin is the S-norm test itself at 256 slabs, depth 0
  (n = 256 is in the e^(−φ) series). Right reason.
- Leaf: [a b] per node is 0 where per interval and per whole leaf it is 1, and [a][b] as two brackets is 1 in all
  three: this pins the reading; it is a control of the reading, not of a bound (see m4).

**What the selftests do not cover** (m5):
- 𝔯_w, 𝔯_M and ε_M have **no** selftest: `r_w`, `r_M` and the ε_M coefficient are never run against a closed form.
  The report's "𝔯, ε and ε_M are built and selftested" (60, 821) is true of ε's S-norms only.
- S_M is tested only with constant brackets and 𝔠^Mq₂ = 0 (selftest.py:178), so partB, 𝔜^Ω_(2,t) and its inner
  r = 2 minimum, 𝔛₂ and the decomposed 𝔜₂ brackets are never exercised; D = 0, so the two forms differ only through 𝔲.
  The comment at selftest.py:191 announces a negative control "a choice by the GREATEST bound … must be rejected"
  that is not implemented.
- `GridFloatProvider` appears only in `t_leaf` (a 3 × 3 grid of constants): its interpolation, its clamp and the
  extension column are untested; every selftest grid ends exactly at u* and starts exactly at −10, which is why the
  overlapping rows of m7 (a grid starting one ulp above −10, as the evaluator's does) went unseen.
- Mode `uv`, equal-mass slabs (`by_density`) and `wint` with piecewise-linear rates (the selftests use constant
  rates, for which `wint` is exact) are exercised only by the validation, which has no exact reference.
These leave the soundness argument of §4 standing (each is a composition of checked pieces), but the first two are
where a transcription slip would go unseen.

## 6. Validation of S_F and S_M, and what follows for the pins (brief item 6)

**The evaluator, re-run.** I re-made the (1, D_A) dump myself, with SLAB-G's second evaluator copy ev/levelM_sg2.py
(b736011e) under my copy of chainE.sh (the same environment and grids; S/rslabg/ev/). Its json equals the XSC record on
every key (calc/cmprec.py: 0 differences), as SLAB-G's four did. The run took 194 s of CPU (839 s wall, 1,038 MB).

**S_F and S_M, re-run** (validate.py, unchanged, on my dump; equal-mass slabs, mix 0.2; K = 50; mode `tau`, and `uv`
for S_F): every leaf and every difference reproduces the report's (1, D_A) row to the fourth decimal (last column), and
so do the refinement counts (S_F 1,813 and 617, S_M 126,656), the cells (846 → 65,028), the options (form 2 in all 50
slabs, ∘ in none; the evaluator's rows: ∘ in none of 24), the factor ratios behind (i) and SMu_check (6.0·10⁻⁴). CPU 220
s, wall 1,110 s (code/val_s1A_K50.log; json
code/sgdump2_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1_rvalw50.json).

| leaf | E | E′−E | Et−E′ (i) | Tuv−Et (ii) | Ttau−Tuv (iii) | B(50)−Ttau (iv) | report's (i)–(iv) |
|---|---|---|---|---|---|---|---|
| S_F, Σ₁ part | 14.4983 | +0.0000 | — | −0.0177 | +0.0714 | +0.0112 | — / −0.0177 / +0.0714 / +0.0112 |
| S_F, Σ₂ part | 14.8679 | +0.0000 | — | −0.0203 | +0.0903 | +0.0139 | — / −0.0203 / +0.0903 / +0.0139 |
| S_M, 𝔠^Mq₁ part | 13.5362 | +0.0000 | −0.0202 | +0.0289 | +0.0000 | +0.0363 | −0.0202 / +0.0289 / +0.0000 / +0.0363 |
| S_M, 𝔠^Mq₂ part | 12.9804 | +0.0000 | −0.0007 | +0.0288 | +0.0000 | +0.0354 | −0.0007 / +0.0288 / +0.0000 / +0.0354 |

The last column gives the report's (i) / (ii) / (iii) / (iv) for the same leaf. B(50) − E is +0.065 and +0.084 on S_F,
+0.045 and +0.064 on S_M; mode `uv` at K = 50 lies +0.029 and +0.026 above Tuv on S_F (the report gives +0.010 and
+0.008 at K = 200). The load checks (the face forms of Ω̂, 𝔨₂, 𝔪, 𝔵₃, 𝔵₄, 𝔩₂, the spread of C_(E,3), C_(E,4) and φ) are
all at rounding level, below 10⁻¹⁴.

**The four differences.**
- **(i)** is the text's sup of the sum against the evaluator's sum of separate suprema in the r = 3 option and in 𝔛₂;
  sup(a + b) ≤ sup a + sup b gives its sign (text smaller) without computation, and the per-row ratios (0.92 to 1.00) are
  of the right size. Confirmed.
- **(ii), the face.** Σ₁(t, v*) = {τ₁ = t, τ₂ ≤ v*} ∩ D̄ is the segment u = t − κ′(v − ½), v from ½ (or from where
  u = −10) to v(1 − κκ′) = v* − κ(t + 10) − κκ′/2, about 3.41 at t = −2: slanted and shorter than the evaluator's
  column u = t, v ∈ [½, 7/2]. With the evaluator's weight φ(u, v) and Φ_o nondecreasing, the slant lowers the weight at
  the top of the face (u < t), so the text is smaller: −0.005 to −0.031 in D_A and −0.30 to −0.75 on S_F in D*, where
  a_o near u* is 100 to 160. The geometry and the sign check out; the sizes are what the re-run reproduces.
- **(ii), the quadrature and the strip.** The evaluator's trapezoid over its 24 rows stops at the last row −2.0228, so it
  omits [−2.0228, −2], where the weight is largest; the text's integral runs to u* = −2. In D_A this part is positive
  (+0.014 on Σ₁, +0.017 to +0.034 on S_M) and is what makes the text's S_M larger at (1, D_A). In the stub the strip is
  the clamped last row (§4, (c)), so its size is itself a float reading; a proved provider will put its own value there.
- **(iii)** τ₁ = u + κ′(v − ½) ≥ u and τ₂ = v + κ(u + 10) ≥ v on D̄, and the rates are nonnegative (checked at load,
  `rates_nonneg` True in my runs), so φ(τ₁, τ₂) ≥ φ(u, v) at every point and the column is ≥ 0. On Σ₁(t, v*), τ₁ = t
  exactly, so the text's weight gives back the slant's loss in (ii); in D* they nearly cancel. S_M's w_t is φ(t, v*) in
  both readings, so (iii) is 0 there. Confirmed.
- **(iv)** is ≥ 0 on every leaf, as it must be, against a quadrature error ≤ 9·10⁻⁵.

**What follows for the pins (M1).** The closing binds in D_A: the record's 𝔰_* column ((lclose − leps_s)/ln 10,
levelM_dz.py 2571–2573, stored at 2590) is −0.0111 at (1, D_A) and −0.0092 at (2, D_A), so ε is set by lclose =
log(0.1/K_c) − log(S_F + S_M), with S_F the record's leaf less log₁₀(8√2) (stored with it at 2591), and f and ϱ both
follow it (f = sp·ε/conv_s; ϱ by rt1 = (1 − sp)ε/(c_r·cvr + eMc·η₀), 2584–2586, the row's binding term in all four
cases). In D* it does not bind (𝔰_* +0.716 and +1.000), so the record's overstatement there changes nothing. Holding the
text's integrals of the stub in place of the record's (calc/pinfinal.py):

| case | log₁₀(S_F + S_M), Ttau − E | at the bound (K = 800 S_F, 200 S_M) | 𝒮₀[s₄], weight 1, limit − E | need of f moves | need of ϱ moves (𝒮₀ / 𝒮) | printed target / need |
|---|---|---|---|---|---|---|
| (1, D_A) | +0.040 | +0.048 | ≤ +0.009 (K = 800, line depth 3, fixed code; about +0.003 extrapolated); ϱ part ≤ −0.0007 | −0.040 to −0.057 | −0.039 to −0.048 / +0.83 | f 1/9.2 to 1/8.8 (printed as 1/10.06 of the record's need); ϱ_t 1/9.2 to 1/9.0 in 𝒮₀, 1/68 in 𝒮 (printed 1/10.05) |
| (2, D_A) | +0.019 | +0.027 | not run | −0.019 to −0.027 from S_F + S_M (−0.036 with 𝒮₀ moving as at (1, D_A)) | −0.019 to −0.027 / not run | f 1/9.6 to 1/9.4 (1/9.2 with 𝒮₀ as at (1, D_A)); ϱ_t 1/9.6 to 1/9.45 in 𝒮₀ (printed 1/10.03, 1/10.04) |
| (1, D*) | < 0 (report §4.3: the record overstates, up to 0.06 on S_F and 0.18 on S_M) | < 0 | ≤ −0.019 (K = 800, depth 3, fixed code): the record overstates; ϱ part ≤ −0.012 | 0: 𝒮₀[s₄] overstates the text's, so the need of f can only rise | 0 (the closing does not bind: 𝔰_* = +0.716) | one tenth or less, as printed |
| (2, D*) | < 0 | < 0 | not run | 0 from S_F + S_M (𝔰_* = +1.000) | 0 | one tenth from S_F + S_M |

**M1.** In D_A the closing binds, and the record's leaves understate the text's integrals of the same stub; so every D_A
target rests on leaves the text's integral exceeds: S_F and S_M (through ε, for both f and ϱ_t) by 0.040 and 0.019
decades, and 𝒮₀[s₄[2R̂ic]] (for f) by at most 0.009 at (1, D_A). COMB27's new pins (its lines 20–21 and 55–56: the
record's f/10 and ρ/10, rounded down) and P-APPC2's targets (1240–1250) are those numbers. They still close: f is 1/8.8
to 1/9.6 of the text's need instead of 1/10. But P-APPC2's "one tenth of the bound that its closing needs" (1231–1234)
is one tenth of the evaluator's need, not of the text's. That is a finding against the evaluator's record, not against
SLAB-G, whose slab sums are what show it, and it must be carried into the proved run: either the D_A targets are formed
there from the text's τ-integrals (φ(τ₁, τ₂), the faces Σ₁(t, v*), the strip up to u* = −2, which the evaluator's
trapezoid omits), or the factor 1.10 to 1.14 on f is kept in hand. ϱ_t is safe in the text's own 𝒮: with e^(−φ), ε's ϱ
part lies 0.87 decades below the record, so the need of ϱ rises; it moves with f only if ε's ϱ part is formed with 𝒮₀,
as the evaluator forms it. In D* every leaf the closing reads overstates the text's integral of the stub (S_F + S_M by
the report's §4.3; 𝒮₀[s₄] and ε's ϱ part by 0.019 and 0.012 at K = 800, depth 3, §7), and the closing does not bind, so
the D* targets stand as printed, with room to spare.

## 7. The integrals SLAB-G did not validate: 𝔯, ε and ε_M (brief item 7)

**What was run.** SLAB-G's patched evaluator ev/levelM_sg2.py (b736011e), in my copy of ev/ with chainE.sh's settings
(ev/chainE_r.sh, ev/chainE_r1.sh: a per-job timeout raised for D*, nothing else changed), dumped the two cases (1, D_A)
and (1, D*) (194 s and 373 s of CPU, 839 s and 1,617 s wall, at most 1.8 GB) at the record optimum. Each dump's json
equals the XSC record on every key (calc/cmprec.py). Then validate_r.py, copied as code/validate_r2.py with two switches
added: MODES, and SLABS = `mass` for validate.py's equal-mass slabs (mix 0.2). The original validate_r.py builds
**uniform** slabs, unlike the report's S_F/S_M validation (its §4); with it the r_M bound at K = 50 would carry the
uniform slabs' slack (0.15 to 0.20 on S_M, report §5.2). code/validate_r3.py adds ONLY = S or SW, which runs the S-norms
(and 𝔯_w) alone, cheaply, at larger K, so that the slab slack can be told from the evaluator's error; r_M is the
expensive part (987 s of the 1,024 s at (1, D_A), K = 50).

Leaves (natural numbers; validate_r.py's docstring): Rrho, R0 are 𝔯_w's coefficients of ϱ and η₀; rMr, rM0 𝔯_M's;
eMc = ε_M/(ϱη₀); conv_s = 𝒮[s_N[2R̂ic]] per unit f, conv_r the 𝒮 of ε's ϱ part. Load checks in every case: E′ = E on
all seven leaves (the evaluator's formula from the dumped arrays reproduces the record's leaves exactly), ς_t as the
evaluator forms it equals the dumped one (sig_check 0), rates nonnegative, n_circ 0 (∘ never chosen).

The S-norms are formed twice: with **weight 1**, which is the evaluator's form and the text's 𝒮₀ (𝒮 with φ replaced by
0, 3937), and with **e^(−φ)**, the text's 𝒮 (3930–3932). φ ≥ 0 gives 𝒮 ≤ 𝒮₀ (3958). Which one bears on a target
depends on how the proof spends the weight: P-APPC2 bounds 𝒮[s₄[2R̂ic]] ≤ 2f 𝒮₀[𝒢] (10156) and spends e^(−φ) on its
element targets, f_ij = f e^(φ_ij/2) (P-APPC2 1216), so for f the weight-1 reading is the right one; for the ϱ part of ε
the text's 𝒮 applies directly, since ϱ is a constant.

**(1, D_A)** (ev/sgdump2_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1.npz; equal-mass slabs, mode `tau`;
validate_r2 at K = 50: 64,083 cells, ∘ chosen in no slab, 𝔯_w 22 s, 𝔯_M 987 s, S-norms 3 s; validate_r3 for the
S-norms and 𝔯_w at K = 200 and 800, and, on the fixed code, at line depths 1 to 3)

| leaf | E (log₁₀) | E′ − E | B(50) − E | B(200) − E | B(800) − E | B(800, depth 3, fixed code) − E |
|---|---|---|---|---|---|---|
| 𝔯_w, coefficient of ϱ (Rrho) | 15.2179 | 0 | +0.0207 | +0.0031 | −0.0015 | |
| 𝔯_w, coefficient of η₀ (R0) | 14.3714 | 0 | +0.0177 | +0.0064 | +0.0028 | |
| 𝔯_M, coefficient of ϱ (rMr) | 13.8838 | 0 | +0.2145 | | | |
| 𝔯_M, coefficient of η₀ (rM0) | 8.8690 | 0 | +0.0538 | | | |
| ε_M/(ϱη₀) (eMc) | 7.7205 | 0 | +0.0846 | | | |
| 𝒮₀[s_N[2R̂ic]] per unit f (conv_s), weight 1 | 3.7471 | 0 | +0.0643 | +0.0510 | +0.0472 | +0.0090 |
| the same with e^(−φ), the text's 𝒮 | | | −1.0586 | −1.0770 | −1.0834 | −1.1376 |
| 𝒮₀ of ε's ϱ part (conv_r), weight 1 | 4.8370 | 0 | +0.0220 | +0.0172 | +0.0157 | −0.0007 |
| the same with e^(−φ) | | | −0.8317 | −0.8401 | −0.8435 | −0.8745 |

At the record's (ϱ, η₀): 𝔯_w in the text's form (the supremum of the sum) 5.534·10⁻⁴, as the evaluator splits it
5.798·10⁻⁴ (B) against the evaluator's own 5.5625·10⁻⁴ (+0.018). With 𝔯_M (4.27·10⁻⁶ bound, 2.61·10⁻⁶ record) the
total 𝔯 is 5.58·10⁻⁴ with 𝔯_w in the text's form and 5.84·10⁻⁴ split, against the record's 5.59·10⁻⁴ and r = 10⁻³.
Split by side, the η₀ side is 5.21·10⁻⁴ against the evaluator's allotment r/2 = 5·10⁻⁴ (4 % over the allotment, not
over r; the ϱ side uses 6.3·10⁻⁵ of its 5·10⁻⁴). ε_M at the record: 4.62·10⁻³⁰ against 3.81·10⁻³⁰, negligible beside ε.

**(1, D*)** (ev/sgdump2_s1_-1.1_mu1e-06_t0.0042972_0.1_sb0.001_th0.75_x0.65_s1.npz; equal-mass slabs, mode `tau`;
validate_r2 at K = 50: 54,620 cells, ∘ chosen in no slab, 𝔯_w 22 s, 𝔯_M 754 s, S-norms 4 s; validate_r3 on the
fixed code for the S-norms and 𝔯_w at K = 50, 200 and 800, line depths 0 and 3: 262 s CPU, 1,309 s wall)

| leaf | E (log₁₀) | E′ − E | B(50) − E | B(200) − E | B(800) − E | depth 3, fixed code: K = 50 / 200 / 800 |
|---|---|---|---|---|---|---|
| 𝔯_w, coefficient of ϱ (Rrho) | 18.4336 | 0 | −0.1357 | −0.1898 | −0.2033 |  |
| 𝔯_w, coefficient of η₀ (R0) | 15.9099 | 0 | +0.0328 | −0.0162 | −0.0289 |  |
| 𝔯_M, coefficient of ϱ (rMr) | 20.5780 | 0 | −0.0811 |  |  |  |
| 𝔯_M, coefficient of η₀ (rM0) | 12.7400 | 0 | −0.1419 |  |  |  |
| ε_M/(ϱη₀) (eMc) | 12.6914 | 0 | −0.1954 |  |  |  |
| 𝒮₀[s_N[2R̂ic]] per unit f (conv_s), weight 1 | 4.2768 | 0 | +0.0787 | +0.0266 | +0.0108 | +0.0437 / −0.0073 / −0.0193 |
| the same with e^(−φ), the text's 𝒮 |  |  | −1.3114 | −1.3841 | −1.4081 | −1.3773 / −1.4461 / −1.4661 |
| 𝒮₀ of ε's ϱ part (conv_r), weight 1 | 5.5320 | 0 | +0.0438 | +0.0198 | +0.0134 | +0.0146 / −0.0069 / −0.0121 |
| the same with e^(−φ) |  |  | −0.9773 | −0.9966 | −1.0008 | −1.0036 / −1.0281 / −1.0348 |

At the record's (ϱ, η₀) = (2.96·10⁻²⁷, 6.15·10⁻²⁰): 𝔯_w in the text's form 5.405·10⁻⁴, split 5.388·10⁻⁴ (B, K = 50)
against the evaluator's 4.997·10⁻⁴; with 𝔯_M (1.17·10⁻⁶ bound, 1.46·10⁻⁶ record) the total is 5.40 to 5.42·10⁻⁴
against the record's 5.01·10⁻⁴ and r = 10⁻³. ε_M at the record: 5.7·10⁻³⁴ against 8.9·10⁻³⁴.

**Reading.**
- **The dumps.** E′ = E on every leaf in both cases, sig_check 0, rates nonnegative, ∘ chosen in no slab: the slab sums
  and the evaluator read the same arrays, and what differs is the integral.
- **𝔯_w.** At (1, D_A) the bound falls through the record as K grows (Rrho +0.021 → −0.002, R0 +0.018 → +0.003 from
  K = 50 to 800): the evaluator's coefficients are the text's to within the slab slack. At (1, D*) Rrho lies 0.14 below
  the record already at K = 50, conservative as S_F is there (the slanted face), and R0 goes from +0.033 at K = 50 to
  −0.016 and −0.029 at K = 200 and 800: slack, then below the record. In the text's own form (the supremum of the sum)
  𝔯_w is 4.5 % below the split at (1, D_A); at (1, D*), where the ϱ part is 10⁻³ of the whole, the two bounds agree to
  0.3 % (the text's form comes out the larger: both are bounds of different brackets, and the text's value lies below
  the smaller).
- **𝔯 in the closing.** 𝔯 enters only through η_ℵ = 1 − max(ϑ₁, ϑ₂) − 𝔯^ℵ (11923), which asks of the sum that it stay
  below the budget r; the evaluator allots r/2 to each side (η₀ = (r/2)/(R0 + rM0), rt2 = log((r/2)/(Rrho + rMr)),
  levelM_dz.py 2574, 2576). With the bounds the sum is 5.6 to 5.8·10⁻⁴ at (1, D_A) and 5.4·10⁻⁴ at (1, D*), against
  r = 10⁻³. The η₀ side alone exceeds r/2 by 4 % and 8 % at K = 50 (at (1, D*) only by slack: R0 falls below the record
  by K = 200); r/2 is the evaluator's allotment, not the text's condition, and the ϱ side leaves far more unused.
  Nothing moves.
- **𝔯_M and ε_M.** At (1, D_A), K = 50, the bounds lie 0.05 to 0.21 decades above the record; I did not run them at
  larger K (𝔯_M is 95 % of a validate_r case's cost), so there slack and any understatement are not separated. Both are
  small where they enter: 𝔯_M is 4.3·10⁻⁶ of the 5.8·10⁻⁴ of 𝔯 (under 1 %), and ε_M·η₀ enters rt1's denominator
  10^(−11.6) below c_r·cvr. At (1, D*) all three lie 0.08 to 0.20 below the record already at K = 50: conservative.
- **ε's S-norms.** With weight 1, which is the evaluator's form and the text's 𝒮₀, the bounds come down on the record
  as K and the line depth grow (on the fixed code; m7): at K = 800, depth 3, conv_s is +0.009 and conv_r −0.0007 at
  (1, D_A), and −0.019 and −0.012 at (1, D*). So the evaluator's S-norms are the text's 𝒮₀ of the stub to within
  about 0.01, and at (1, D*) the record overstates them. With e^(−φ), the text's own 𝒮, the bounds lie 0.84 to 1.14
  decades below the record at (1, D_A) and 1.00 to 1.47 at (1, D*): the evaluator's weight-1 reading overstates the
  text's ε by a factor of 7 to 29, on the safe side wherever ε is used as the text forms it (ε's ϱ part, hence ϱ_t).
  P-APPC2 forms f with 𝒮₀ (10156, 1216), so for f the weight-1 figure is the one that counts (M1).
- **What follows.** Of 𝔯, ε and ε_M, the only leaf the text's integral exceeds beyond the slab slack is 𝒮₀[s_N[2R̂ic]] at
  (1, D_A), by at most 0.009 decades; it is carried into M1. At (1, D*) every leaf is at or above the text's integral.
  The validation SLAB-G left open confirms both the machinery and, within these margins, the evaluator.

## 8. Costs and slack (brief item 8)

- **The figures.** Every range of §5.1, §5.2 and §5.4 agrees with the per-case tables of §4.3: the K = 50 slack
  ranges (S_F Σ₁ 0.011–0.030, Σ₂ 0.014–0.050; S_M 0.016–0.036 and 0.017–0.035), the K = 200 and 800 ranges, the falls by
  1.9–3.7 (50 → 200) and 1.4–3.1 (200 → 800, S_F), and the times (S_F 9–30 s at K = 200, 40–91 s at K = 800; S_M 206–297
  s at K = 50, 838–1,218 s at K = 200). The K = 50 figures I re-ran (§6) reproduce to the fourth decimal.
- **The recommendation is sound**: equal-mass slabs, mix 0.2 on Σ₁ and 0.5 on Σ₂ (the mix table of §5.3 supports
  both), K = 800 for S_F and K = 200 for S_M, dmax raised with K for a slack below 0.002. Against what the slack must be
  read against, it is small: in D_A the closing binds and the pins carry a factor of 8.8 to 9.6 (§6), and a slack of
  0.01 to 0.015 decades is a factor of 1.02 to 1.04 against it.
- **Two things to add (n6).** The times are for the float stub, whose cell enclosure is an array lookup. In the
  proved run each of the 0.37–0.51 million S_M refinements at K = 200 calls the proved provider for 26 brackets on 15
  leaf pieces, so the provider's cost per cell, not the machinery, will set the run time; it is worth measuring on
  PORT-B's boxes before K is fixed. And the slack the proved run carries in D_A adds to the move of §6: the bound
  at the recommended K lies 0.048 / 0.027 decades above the record in log₁₀(S_F + S_M) at (1, D_A) / (2, D_A), of
  which the slack is about 0.008 / 0.007.

## Files

Everything I ran or wrote is under S/rslabg/ (S =
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad); the dumps themselves
(ev/sgdump2_*.npz) are inputs, not listed. md5 prefixes measured at assembly; NOTES.md is still being appended to.

| file (under S/rslabg/) | md5 | what |
|---|---|---|
| code_fix/integrals.py | bd46f5fd | integrals.py with the fixes of M2 (276–277, 502, 504) and m7 (`Lines`) |
| code_fix/integrals_pre_lines.py | b459e99b | the same with the M2 fixes only |
| code_fix/test_round.py | 752afb54 | M2: the three sites against exact rationals, 200,000 inputs each |
| code_fix/test_round.log | 6a75880c | its log |
| code_fix/selftest_sm.py | d72ce7e4 | M2: the S_M selftest (t_SM_options) on the fixed code |
| code_fix/selftest_sm.log | ab75ce38 | its log: 3 PASS |
| code_fix/selftest_snorm.py | df02f546 | m7: t_Snorm and the one-ulp-column regression check, on a given code directory |
| code_fix/selftest_snorm.log | a7693a51 | on the fixed code: 18 PASS |
| code_fix/selftest_snorm_orig.log | 875fa72e | the regression check on SLAB-G's integrals.py: fails as it should |
| code_fix/vr3d_fix_s1A.log | b522d3ee | m7: the S-norm depth study at (1, D_A), K = 800, on the fixed code |
| code/selftest_rslabg.log | 2c0e841a | §5: selftest.py re-run whole, 51 PASS |
| code/val_s1A_K50.log | 93c5d2ce | §6: validate.py at (1, D_A), K = 50 |
| code/validate_r2.py | d51d3e72 | §7: validate_r.py with MODES and SLABS (equal-mass slabs) |
| code/validate_r3.py | 5ebc2495 | §7: the same with ONLY (S-norms, 𝔯_w alone) and DEPTHS |
| code/vr3d_s1_-2.0.log | 22c97152 | m7: the depth study on SLAB-G's code (bound rising with depth) |
| code/lines_dbg_s1A.log | 1196bef1 | m7: the overlapping rows at depth 1 |
| code/snorm_strip_s1A.log | 27063b8c | §6: the strip [−2.0228, −2] added to the evaluator's S-norm |
| calc/lines_dbg.py | 5ae56699 | m7 diagnostic |
| calc/snorm_strip.py | 6a8f1fdf | §6 strip diagnostic |
| calc/pinfinal.py | fa13db98 | M1: the moves of the needs of f and ϱ |
| calc/cmprec.py | 8cdc27c6 | dump json against the XSC record |
| calc/v6_table.py | 242b3e9f | §6 table |
| calc/valr_table.py | abcd3333 | §7 tables |
| ev/chainE_r1.sh | 1fd52f99 | the dump chain (SLAB-G's chainE.sh, per-job timeout raised) |
| ev/levelV_s1_4_-2.0_vq_dDK_SG2.json | 957e33e6 | (1, D_A) dump run's record: equals XSC on every key |
| ev/levelV_s1_4_-1.1_vq_dDK_SG2.json | cd280b4c | (1, D*) dump run's record: equals XSC on every key |
| code/vr_s1_-1.1.log | ce8d1535 | §7: validate_r2 at (1, D*), K = 50 |
| code/sgdump2_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1_valr_mass.json | 3a038c6d | §7: (1, D_A), K = 50, all leaves |
| code/sgdump2_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1_valr_mass_SW.json | 5066af6e | §7: (1, D_A), S-norms and 𝔯_w at K = 50, 200, 800 |
| code_fix/sgdump2_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1_valr_mass_S_D0123.json | 5bc35bee | §7, m7: (1, D_A), K = 800, depths 0–3, fixed code |
| code/sgdump2_s1_-1.1_mu1e-06_t0.0042972_0.1_sb0.001_th0.75_x0.65_s1_valr_mass.json | a813e6f6 | §7: (1, D*), K = 50, all leaves |
| code_fix/sgdump2_s1_-1.1_mu1e-06_t0.0042972_0.1_sb0.001_th0.75_x0.65_s1_valr_mass_SW_D03.json | 184b608e | §7: (1, D*), K = 50, 200, 800, depths 0 and 3, fixed code |
| code_fix/vr3_fix_s1D.log | 979a121d | its log |
| code/sgdump2_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1_rvalw50.json | cae5cc9a | §6: validate.py at (1, D_A), K = 50 |
| calc/rm_small.py | aac4eeed | M2: S_M, 𝔯_M, ε_M at small K with a given integrals.py |
| code/rm4_orig.json | 03170be7 | M2: K = 4 on SLAB-G's code |
| code/rm4_fix.json | f89ce69c | M2: K = 4 on the fixed code |
| calc/v7_dstar.py | ea1721f6 | §7 (1, D*) table |
| fix/mkfixed.py | 3a2a6bce | builds the fixed copy from the report by asserted exact replacements |
| SLAB-G.fixed.md | 6660be55 | the fixed copy of the report |
| NOTES.md | 4b15c519 | the reader's running notes |

## Verdict

**CONFIRMED WITH THE FIXED COPY.**

SLAB-G's machinery computes the integrals the text states (§1), with a choice of options the theorem admits (§2), and
every number it returns is an upper bound of the text's integral of the provider's letters, up to the three roundings of
M2, each about an ulp, which S/rslabg/code_fix/integrals.py removes with its tests re-run; the overlapping rows of m7
made the S-norm looser, never lower, and are fixed there too. The selftests reproduce exactly (51 PASS), and so does the
S_F / S_M validation at (1, D_A). 𝔯, ε and ε_M, which SLAB-G built but did not validate, are validated here at (1, D_A)
and (1, D*) (§7): every leaf reads exactly, and the only one the text's integral exceeds beyond the slab slack is 𝒮₀[s₄]
at (1, D_A), by at most 0.009 decades, which M1 carries; 𝔯_M and ε_M at (1, D_A) are bounded at K = 50 only, up to 0.21
above the record, but weigh under 1 % of 𝔯 and nothing in ε. The report's claims about the text are right in their
conclusions; the 𝔲_M argument needs three repairs and the measurability observation is a real gap, each with a draft
sentence (§3). The fixed copy S/rslabg/SLAB-G.fixed.md carries every correction (M2, m1–m7, n1, n3–n7; n2 needs none)
and the D_A consequence the report did not draw.

M1 is a finding against the evaluator's record and the targets of proofs/P-APPC2.md, not against SLAB-G: in D_A, where
the closing binds, the f targets are 1/8.8 to 1/9.6 of the text's need rather than one tenth. They still close. The
proved run must form the D_A targets from the text's τ-integrals or carry the factor 1.10 to 1.14.

Before SLAB-G's machinery carries a proved run: the code fixes of S/rslabg/code_fix/ (M2, m7); labels on `r_M` and
`S_norm` (m3); closed-form tests of `r_w`, `r_M`, ε_M and S_M with 𝔠^Mq₂ ≠ 0 (m5); and a proved provider in place of the
stub's float readings (the 15 leaf nodes, the clamp on the strip to u*, and the evaluator's couplings and rates; §4).
