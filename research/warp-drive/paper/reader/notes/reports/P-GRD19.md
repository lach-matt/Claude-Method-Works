# P-GRD19: writer's report (sec:tl5-hfa; the transport along the curves through the product, and the two parts of the face densities)

Writer's report. Two routes hold and are drafted at both levels; both act on the common first-order integrand, so they
lower every C₁(𝔚) (the one-word C₁, C₁(Γ), C₁^υ(ΓB), the 𝔚_b) together, and they also lower the zeroth-order constants
C_S^l, C_S^f, C_S^h, hence C_P⁰. Candidates (b) and (c) do not hold; their obstructions are stated below.

**File:** research/warp-drive/paper/reader/proofs/P-GRD19.md, md5 bee13b0537410029787b43c15f51e13e, 533 lines, copied
once.
- Base: HEAD 10b69dc0, chapter md5 4549ffe7, 8589 lines.
- Layout: chapter text 1–311 (14 labels), Placement 313–336, Comparison 338–514, crosswalk rows 516–533.
- Assembled numbering:
  - Section 57.34;
  - Lemmas 57.268–57.270 (face, c1, zero);
  - Definition 57.271;
  - Theorems 57.272 (thm:tl5-hfa4, N = 4) and 57.273 (thm:tl5-hfa, N ≥ 6);
  - Remark 57.274;
  - displays (57.191)–(57.196).
- Index letter **a**, label prefix tl5-hfa. Free in both senses (not a section letter; not a constant index; l, h, ♯
  avoided). Checked by grep in chapter 87: C₁^a, C_S^a, 𝔨₂^a, 𝔲₀^a, 𝔲₁^a, 𝔐_a, η_a, Y_a, S_F^a, 𝔯^a, ε^a, 𝔨_rec^a,
  C_P^(0,a), C_(1,ϱ)^a and "hfa" occur nowhere. Near-clashes a reader may flag:
  - a is also the local name a := τ₁(p) (Q(a, b), Σ₁(a, b), S_a, the leaf); S_F^a and S_a differ;
  - A_a and B_a occur once at 87:898 with another meaning (another section);
  - the proof-local P₁, P₀ (lem:tl5-hfa-face (c)) and ε_g (lem:tl5-hfa-c1 (a)) are new; P_ϱ, P_C exist.
- Drafts in scratchpad/reader/pgrd19/: src.md, chapter.md, rest.md, ptr.txt, SCOPE.md (scoping notes kept through the
  restart), tools/ (adapted), orig/, tree/. Spot checks in scratchpad/p19n/ (levelP.py, a patched copy of G0t's program,
  stopping after the face constants; runP.sh, summ.py, p19_*.json, p_*.log). No handoff note was needed.

## 1. What each candidate became

**(a) The integrand of def:tl5-hfe-constants.**
- **The 2 and the 18: proved (route A).** Both come from one step of lem:tl5-hfe-face (a) (87:7319–7323):
  2⟨B, ℒ_∂γB⟩₀ ≤ 𝔲|B|₀² + 𝔲⁻¹|ℒ_∂γB|₀², then |ℒ_∂γB| ≤ |∂γ||D̂B| + r|D̂∂γ||B| and (x + y)² ≤ 2x² + 2y². Bounding
  2⟨B, ℒ_∂γB⟩₀ by 2|B|₀|ℒ_∂γB|₀ and expanding first gives (𝔲 + 2r|D̂∂γ|)|B|² + 𝔲⁻¹|∂γ|²|D̂B|²: the 2 becomes 1, the
  18𝔲⁻¹|D̂∂γ|² becomes 6|D̂∂γ|. At the weight 𝔲/2 it is at most the old form with 𝔲 ((𝔲 − 2rd)²/(2𝔲) ≥ 0). Same in (b)
  (8 → 4|D̂∂γ|, 2 → 1), so in C_S^l and, through 𝔲₀^♯, in C_S^f and C_S^h. A weighted split of the old step cannot
  reach it.
- **The square (μ^½ + ϖ′^½)²: no gain by a weighted split** ((x + y)² is the least value over s of the split). ϖ′ is
  10⁻¹³–10⁻¹¹ against μ ≥ 10⁻⁶ at the one-word supremum points (G0t's diagnostic records).
- **𝔨₂ and 𝔨₂′: proved (route B, found under (a)/(d)).** 𝔨₂ = 1/(2Ω̂²z̲) + 𝔨₂′ is a sum of two constants, each against
  the whole density e_o + κ′e_i. The density is the sum of a derivative part and the part 2Ω̂²(z̲ + κ′z)|Ψ|²; 𝔨₂′, 𝔨₁
  bound derivatives through the first, 1/(2Ω̂²z̲) bounds |Ψ|² through the second. So α|Ψ|² + β|D̂Ψ|² + β′|D̂_∂γΨ|² ≤
  max(α𝔨₀, β𝔨₂′ + β′𝔨₁)(e_o + κ′e_i): coefficients combine by a maximum. In the first-order constant: 𝒟_g takes 𝔨₂′,
  𝒥_g takes 𝔨₂^a = max(𝔨₀, 𝔨₂′), in one pointwise integrand that is at most both C₁^(U,l) and C₁^(D,l) + C₁^(J,l)
  (Minkowski in ℝ²). In the zeroth-order step (both ways of lem:tl5-hff-zero) each word takes the larger coefficient.
- **C_(E,0)(𝔶):** no loss found (the exact constant of the leaf inequality by its proof).
- **𝔴₀(p)⁶ sup 𝔳₀⁶: not drafted; a route, deduced.** h₀ could depend on v along the curves, each leaf keeping a form of
  lem:tl5-hft-leaf. Then (d/dv)|B|₀² ≤ 2|B|₀|ℒ_∂γB|₀ + 2rℓ|B|₀², ℓ := max(|α′/α|, |β′/β|, |ρ′/ρ|). The face condition
  number would be replaced by the leaves' ones at the cost 2rℓ in the |B|² coefficient (small against 𝔲₁). G0t's
  kappa records (seed 1 D_A): per face 1.13 median, 1.65 largest; per point 1.008, 1.16. Worth measuring; not proved.

**(b) 5 = 𝔨_♯² and 2 + 3υ: does not hold.** In the proof of lem:tl5-hfr-rec (b) the bound at 𝔥 = 0, 2X − ξ₀² − ξ₁² +
(ξ₀ + √3ξ₁)², is maximal at ξ₀² = X_T, ξ₁² = X_R and is attained (P-GRD18's adversarial check, 1 − 3·10⁻¹⁴). Given X_T
and X_R no sharper identity holds; the T row has no slack (1 from X, 1 + 3υ from the trace). What would be needed:
bounds of the diagonal entries D̂²Ψ(0, 0), D̂²Ψ(j, j) apart from the rest of X_T, X_R, i.e. face energies of D̂_(E₀)ℒ_TΨ
and D̂_(f_j)ℒ_KΨ apart from the other directions.

**(c) The 43^½ and the count 7: does not hold at the operative weights.**
- 43 = 1 + 6 + 36 words J. (43n)^½ is the ℓ² norm over 43n pairs of a nonlinear-part bound uniform in the pair (proof
  of lem:tl5-hfp-words, 87:6748–6754).
- Keeping (𝔶_(|J|)μ^(2−|J|))^½ of 𝔬_J gives (𝔶₀μ² + 6𝔶₁μ + 36)^½ (deduced). That is 43^½ at the largest weights, the
  ones evaluated (𝔶 at s = 1).
- What would be needed: the nonlinear part of the second derivatives bounded in ℓ² over the words (lem:tl5-hfg-products
  in ℓ² form).
- The seven face energies of ZB are not summed where a weighted sum would serve. ℰ_g(p) is the only face quantity. A
  weighted sum would need energies weighted by the last letter in the bootstrap (rem:tl5-hfk-what).

**(d) Found on the way.**
- Route B at the zeroth order: lem:tl5-hfa-zero.
- The factor 1/κ′ of 𝔨₂′ (κ′ = 0.01 in the evaluations) multiplies only the w₋ component. In the first-order bracket only
  D̂_∂γD̂Ψ enters. Its components with second index ≠ E₁ come through the fields from D̂_∂γℒ_ZΨ, bounded with 𝔨₁ ≈ 3 in
  place of |∂γ|²𝔨₂′. Only the E₁ column (row of E₁ and the trace) needs the E₀/E₁ derivatives.
- What would be needed: a direction-resolved first-order face inequality and a recovery of D̂²Ψ(∂γ, ·). Deduced from the
  proof of lem:tl5-hf-recovery; not attempted.

**What was proved (the chapter text).**
- **lem:tl5-hfa-face:**
  - (a), (b): the transport through the product, for rank r and for symmetric 2-tensors (eq:tl5-hfa-face);
  - (c): the two parts of the density, with 𝔨₀ = 1/(2Ω̂²z̲) and 𝔨₂^a = max(𝔨₀, 𝔨₂′), 𝔨₂′ ≤ 𝔨₂^a ≤ 𝔨₂.
- **lem:tl5-hfa-c1:**
  - C₁^a[𝔩_D, 𝔩_J] and C_(1,ϱ)^a (eq:tl5-hfa-c1), with 𝔲₁^a = 𝔲₁ + 6|D̂∂γ|;
  - (a) an abstract face step, valid for every family and every weighted norm of lem:tl5-hfp-c1, lem:tl5-hfk-fam,
    lem:tl5-hfn-fam and lem:tl5-hfr-fam;
  - (b) the first-order step, eq:tl5-hfp-family and eq:tl5-hfr-fam with C₁^a(𝔚), C₁^a, C₁^(υ,a)(ΓB) and C_(1,ϱ)^a;
  - (c) at the weight 2𝔲₁: C₁^a ≤ min(C₁^(U,l), C₁^(D,l) + C₁^(J,l)) and C_(1,ϱ)^a = C_(1,ϱ)^l.
- **lem:tl5-hfa-zero:** C_S^a, C_S^(f,a), C_S^(h,a) (eq:tl5-hfa-cs), and their comparison at the weight 2𝔲₀.
- **def:tl5-hfa-constants**, **thm:tl5-hfa4** (N = 4, route (𝔰)) and **thm:tl5-hfa** (N ≥ 6, either route).

**Optional items.**
- C_P⁰ (the level-4 seed-1 ceiling after C₁^υ): lowered, through C_S^(f,a) and C_S^(h,a), as part of the change.
- 𝔲₁ formed with the brackets of index r: no sentence stops it, and no text is needed.
  - thm:tl5-hfr4 and thm:tl5-hfr are stated in the setting of thm:tl5-hfe, where 𝔲₀, 𝔲₁ and 𝔲_M are any positive
    continuous functions.
  - rem:tl5-hfr-what's "the weights … are unchanged" (87:8587–8588) says how they enter, not which values they take, and
    def:tl5-hfr-constants names no weight. (Y/X)^½ with K_rec^r is continuous and positive.
  - Only the termwise containment of thm:tl5-hfr4 and thm:tl5-hfr compares at equal weights. The same holds for 𝔲₀ and
    𝔲₁ here.

## 2. Containment, checks, crosswalk

**Labels (14):** sec:tl5-hfa, lem:tl5-hfa-face, eq:tl5-hfa-face, lem:tl5-hfa-c1, eq:tl5-hfa-c1, lem:tl5-hfa-zero,
eq:tl5-hfa-cs, def:tl5-hfa-constants, eq:tl5-hfa-constants, thm:tl5-hfa4, eq:tl5-hfa-closing4, thm:tl5-hfa,
eq:tl5-hfa-closing, rem:tl5-hfa-what.

**Containment.** The old choice is the weights 𝔲₀/2 and 𝔲₁/2, where thm:tl5-hfr4 and thm:tl5-hfr are taken with 𝔲₀, 𝔲₁.
- With them, every new constant is at most the index-r one it replaces:
  - C₁^a(𝔚) ≤ C₁^r(𝔚), C₁^a ≤ C₁^r, C₁^(Γ,a) ≤ C₁^(Γ,r), C₁^(υ,a)(ΓB) ≤ C₁^υ(ΓB);
  - C_(1,ϱ)^a = C_(1,ϱ)^l;
  - C_S^a ≤ C_S^l, C_S^(f,a) ≤ C_S^f, C_S^(h,a) ≤ C_S^h, so C_P^(0,a) ≤ C_P⁰.
- ε^a = ε^r, as no replaced constant enters ε, by either route.
- Hence η_a ≥ η_r, A_a ≤ A_r, B_a ≤ B_r, Y_a ≤ Y_r and 𝔰_*^a ≤ 𝔰_*^r. The hypotheses of thm:tl5-hfr4 / thm:tl5-hfr with
  𝔲₀, 𝔲₁ imply those of thm:tl5-hfa4 / thm:tl5-hfa with 𝔲₀/2, 𝔲₁/2 (the last claims of the theorems).
- No earlier text is edited, so the present closing conditions stay valid.
- The new constants enter both 𝔰_* and the closing condition:
  - N = 4: through 𝔨_rec^a, 𝔨_rec^(ϱ,a), C_P^v, C_P^(0,a), 𝔎, 𝔎^D and S_F;
  - N ≥ 6: through 𝔐_a^(m), C_(∞,μ)^(m), C_P^♮, 𝔎, 𝔎^D and S_F, and with route (𝔯) C_P^(0,a) in 𝔯_ϱ^f.
- υ and its ranges are as in sec:tl5-hfr. Both levels are kept.

**Checks** (fresh scratch tree from 10b69dc0, section merged):
- `lint.py --chapters`: 62 files, 5382 labels, 0 hits.
- `assemble.py --check`: 0 problems.
- In-memory check: `[] 0`.
- Numbering: 0 of 5368 existing numbers change; 14 are added.
- Lines: chapter text ≤ 120 characters; resolved, at most 121. No forbidden line starts. No file or program names in the
  chapter text.
- Pointer line (118 characters; resolved: "Section 57.34 bounds the transport by the product and splits the face
  densities (Theorem 57.272, Theorem 57.273)."): "[[sec:tl5-hfa]] bounds the transport by the product and splits the
  face densities ([[thm:tl5-hfa4]], [[thm:tl5-hfa]])."
- Crosswalk: 14 rows, ASCII.

**Crosswalk rows** (P-GRD19.md@PENDING:<line>):

| label | line |
|---|---|
| sec:tl5-hfa | 1 |
| lem:tl5-hfa-face | 26 |
| eq:tl5-hfa-face | 39 |
| lem:tl5-hfa-c1 | 68 |
| eq:tl5-hfa-c1 | 76 |
| lem:tl5-hfa-zero | 145 |
| eq:tl5-hfa-cs | 153 |
| def:tl5-hfa-constants | 195 |
| eq:tl5-hfa-constants | 213 |
| thm:tl5-hfa4 | 215 |
| eq:tl5-hfa-closing4 | 220 |
| thm:tl5-hfa | 252 |
| eq:tl5-hfa-closing | 258 |
| rem:tl5-hfa-what | 288 |

## 3. Gains: upper figures, every supremum at one point

How they were computed:
- face constants only, with my patched copy of G0t's program, at nice 19, two jobs at a time;
- at the level-6 optima of G0t §G0t.0 and at level 4 for seed 1 D_A;
- ΓB at ω^υ's grid value (0.68 in D_A, 1 in D*, 0.7 at level 4);
- order: seed 1 D_A / seed 2 D_A / seed 1 D* / seed 2 D*.

**Route A alone** (weight 2^(−½)𝔲₁): every first-order constant falls by 0.075 at every point, for the one word, Γ, 𝔚₂
and ΓB. This is 2^(−¼): 6|D̂∂γ| is small against 𝔲₁ (median 3·10³–10⁴).

**Both routes** (weight 2^(−½)𝔲₁):
- The supremum over the points falls by 0.105 / 0.099 / 0.084 / 0.082. The one word, Γ and ΓB agree to 0.001.
- The pointwise fall of C₁^(υ,a)(ΓB) is 0.093–0.178 / 0.093–0.211 / 0.078–0.183 / 0.079–0.191.
- With 𝔲₁ rebalanced for Γ's new bracket:
  - ΓB 0.126 / 0.120 / 0.085 / 0.087;
  - one word 0.142 / 0.135 / 0.098 / 0.113;
  - 𝔚₂ 0.072 / 0.061 / 0.073 / 0.052.
  The rule for 𝔲₁ matters by up to 0.05.

**Level 4, seed 1 D_A:** route A alone 0.075; both routes 0.098 (one word) / 0.105 (Γ) / 0.098 (ΓB) at the supremum.
The pointwise fall for ΓB is 0.093–0.158.

**The zeroth order** (pointwise, each at its own best 𝔲₀):
- the first way of C_S falls by 0.095–0.101 (median) and 0.106–0.112 (at its largest integrand);
- the second way of C_S^f falls by 0.08–0.14 (median) and 0.05–0.07 (at its largest integrand);
- so C_P⁰ falls by about 0.05–0.11.

**Through the theorems.**
- **Level 6:** one for one with the leading entry (G0t §G0t.0). Its parts all fall. Upper figure 0.178 / 0.211 / 0.183
  / 0.191; about 0.105 / 0.099 / 0.084 / 0.082 if the operative point falls as the supremum does.
  - The one-word C₁ falls with it, so the ceiling stays 0.26–0.37 below.
  - C_P⁰ (0.49–0.79 below) falls 0.05–0.11.
  - The closing is 2.65–4.91 away.
  - For comparison: G0t's price for C₁^υ ÷ 2 with C₁ ÷ 2 is +0.294 to +0.300. These falls are about 28–36 % of it in
    decades.
- **Level 4:** 𝔰_* falls with C₁^(υ,a) (95.7–98.6 % of 𝔨_rec, G0t §G0t.2), by up to about 0.1–0.16 at seed 1 D_A. The
  closing moves through the same constants, and C_P⁰ (the next entry at seed 1) falls with C_S. The other three level-4
  cases were not checked.

## 4. What is left open

- h₀ varying along the curves (item (a)): a route, deduced, worth measuring.
- The direction-resolved first-order step (item (d)): what would be needed is stated above.
- An ℓ² bound of the nonlinear part over the words (item (c)).
- The separation of the diagonal entries in the recovery (item (b)).
- Route A in the level-4 products with no factor at a point (lem:tl5-hfe-face (c), 𝔜^l_(1,t)), and route B in the other
  uses of 𝔨₂ (the products, sec:tl5-hfu): the same steps apply; not taken.
- The evaluator should:
  - measure the targets with the weights 2^(−½) times G0t's, and with 𝔲₁, 𝔲₀ rebalanced for the new brackets;
  - check that the new constants formed with half of G0t's weights are at most G0t's.

No repository file other than proofs/P-GRD19.md was written; nothing was committed. Only my own spot-check jobs
(scratchpad/p19n/) were started; none was killed; the jobs under scratchpad/bsolv/ were not touched.
