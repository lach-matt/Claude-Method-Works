# R-P-GRD26: an independent review of proofs/P-GRD26.md (sec:tl5-hflambda)

**File reviewed.** research/warp-drive/paper/reader/proofs/P-GRD26.md at f490cdae (branch ccr-af9edcf6-9a60sz), md5
f180055a317339a37035d78d6727011b, 693 lines. Its parts are:
- the chapter text, P:1–301 (14 labels);
- the Placement, P:302–363;
- the Comparison, P:364–677;
- the crosswalk rows, P:678–693 (14 rows).

The writer's report is notes/reports/P-GRD26.md (md5 962c4100); the scope it follows is notes/reports/SCOPE-K.md; the
program and the records are under scratchpad/pgrd26/ (read only), beside round 25's under scratchpad/pgrd25/ and
SCOPE-K's under scratchpad/scopek/. R-P-GRD25 gives the form of this reading. Citations are P:n for the proof file and
87:n for the chapter.

**Base.** chapters/87-ten-l5.md at f490cdae, md5 b6e4459e25082e3e641782b4d72aae68, 11,410 lines. f490cdae is 3e5a422e
with notes/DECISIONS.md, the writer's report and this file added; the chapter is the file the Placement quotes at
928c49a5 and 3e5a422e, with sec:tl5-hfomega as Section 57.41 at 87:11022–11410.

**Verdict: CONFIRMED WITH THE FIXED COPY.** 0 Major, 0 minor, 2 nits. The chapter text stands as written; both nits are
in the notes.
- **The four lemmas hold** (§2–§5):
  - J: the column of ∂_γ is a linear map of the weighted first derivatives, its Gram matrix in the scalar product q is
    block diagonal with the stated entries, so 𝔨_dir^Λ = max(λ_Λ, λ_M⁻¹ 𝔨_γ) is the least constant at each point,
    attained, and at most 𝔨_dir;
  - the split: 𝒥_g² = 𝒟_g² + 𝒱_g² and (𝒟_g + ϖ₁^(1/2) 𝒱_g)² ≤ (𝔨₂′ + ϖ₁ 𝔨₀^j)(1 − κκ′) ε_g at each point;
  - the products: 𝔛^Λ_(1,t) bounds μ² X₁ because the remainders R′_(J,B) are contracted with values only, and
    admissibility in products is exactly what the comparison with index Π needs, the choice entering S_M and 𝔯_M only
    through 𝔛₁ 𝔜₁ and 𝔛₁ (𝔜′₁ ϱ + 𝔜″₁ η₀);
  - U: 𝔨_♯² − 5𝔨_tr² = 𝔥 (3𝔥 + 3/√2 − 2)/(1 − 𝔥)² ≥ 0, and the first sufficient inequality of lem:tl5-hfr-low then holds
    on [9 − √79, 9 + √79], the second on [1/36, 38/3].
- **The definition and both theorems.** They are complete and monotone. thm:tl5-hflambda4 holds for every choice of
  options; Λ ≤ Ω holds for every choice with the same choice, and Λ ≤ Π for a choice admissible in products, which
  includes ∘ at every t and every choice admissible in round 25's sense (§6).
- **The fourteen sites of [1/7, 7].** All fourteen are the range of lem:tl5-hfr-low or a citation of it, and the end 1/7
  is used nowhere else; leaving them unedited and stating the wider range by lem:tl5-hflambda-low (b), (c) is sound
  (§5).
- **The Remark's carry-over** of lem:tl5-hfxi-theta, (c), (d) at level four for a choice admissible in products, and (g)
  with [υ_Λ, 7], is right (§6).
- **The Comparison.** Every figure was reproduced from the records, and I reran one case (level six, seed 2 D_A, J and
  U), which reproduces the record (§7). The switches bound the text's constants from above, SK_JNT = 1 forming 𝔨_dir^Λ
  exactly; the 𝔜′ test is in the text's forms; P10x certifies the half with 𝔜 at every face taken.
- **The nits.**
  - n1: Placement item 4 and the Comparison's Containment give 87:10632–10633 to the remark of sec:tl5-hfphi; those
    lines are the introduction of sec:tl5-hfpi.
  - n2: the near-clash list of the notes omits the proof-local y_± of lem:tl5-hftheta-quasi (87:9700–9715).

## 1. Mechanics

The scratch tree is `git archive HEAD` of paper/reader at f490cdae, under scratchpad/rpgrd26/. The Placement is applied
by my merge script, adapted from R-P-GRD25's.
- **What the merge script does.**
  - It reads item 2's old and new texts from the proof file, the new text up to the first blank line.
  - It checks that the old text occurs once and ends the chapter.
  - It appends the pointer line, one blank line and P:1–301.
  - It appends the 14 rows to the crosswalk, with @SCRATCH in place of @PENDING.
- **Where the scripts are.**
  /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpgrd26/tools/ holds:
  - merge.py;
  - check.sh (a fresh tree from HEAD, the merge and the three checks);
  - form.py (numbers, lengths, forbidden starts, labels, rows and patterns);
  - fix26.py (the fixed copy).
  The record readers ext.py to ext4.py, the numeric check of J (jcheck.py) and the rerun's comparison (cmprr.py) are in
  scratchpad/rpgrd26/ itself, and the rerun in scratchpad/rpgrd26/rr/.

- **Placement.**
  - Item 2's two old lines occur once, at 87:11409–11410, and they end the chapter.
  - The pointer line has 115 characters, as stated. Once its three labels resolve it has 95: "Section 57.42 sharpens
    𝔨_dir, the products and the range of υ (Theorem 57.333, Theorem 57.334)."
  - The chapter becomes 11,713 lines, md5 7a84b9cb73e53ce7f10fe3b8bb73e1aa, as item 3 states (7a84b9cb).
  - Its lines 1–11410 are the base byte for byte. Line 11411 is the pointer line, 11412 is blank, and 11413–11713 are
    P:1–301 byte for byte.
- **Checks** (merged tree):
  - `python3 lint.py --chapters`: 62 files, 5,496 labels, 0 hits;
  - `python3 assemble.py --check`: labels 5,496, 0 problems;
  - the in-memory assembled lint: `[] 0`.
- **Numbers.** 0 of the 5,482 existing numbers change. The 14 added are those item 3 states:
  - Section 57.42;
  - Lemmas 57.328–57.331 (dir, split, mixed, low);
  - Definition 57.332;
  - Theorems 57.333 (thm:tl5-hflambda4) and 57.334 (thm:tl5-hflambda);
  - Remark 57.335;
  - the displays (57.237)–(57.241).
- **Item 4, the place.** The conclusion is right. The section cites thm:tl5-hfomega4, thm:tl5-hfomega,
  lem:tl5-hfomega-zero, lem:tl5-hfomega-fam, lem:tl5-hfomega-mixed, def:tl5-hfomega-constants and rem:tl5-hfomega-what,
  all in Section 57.41, so the end of the chapter is the earliest place. The item's last sentence misplaces
  87:10632–10633 (n1).
- **Items 4 and 5, the list of labels.** I held it against the 44 external labels that P:1–301 cites (a grep for `[[`).
  It is complete, and every cited label resolves. sec:tl5-hfphi is named only as not used.
- **Form** (§8).

## 2. lem:tl5-hflambda-dir (P:26–84) and eq:tl5-hflambda-kdir

**The components.** By the proof of lem:tl5-hf-densities, D̂_(ê₄)Φ = √c Ω̂ w₊ and D̂_(ê₃)Φ = (Ω̂/√c) w₋. With y₊ :=
D̂_(ê₄)Φ, y₋ := (cκ′)^(1/2) D̂_(ê₃)Φ and y_j := 𝔨_∥^(−1/2) D̂_(f_j)Φ:
- c Ω̂² |w₊|² = |y₊|²; κ′ Ω̂² |w₋|² = cκ′ |D̂_(ê₃)Φ|² = |y₋|²; (c + κ′) Ω̂² |∇̸Ψ|² = Σ_j |y_j|², as 𝔨_∥ (c + κ′) Ω̂² = 1
  (eq:tl5-hfpi-dir). So P₁[Φ] = |y₊|² + |y₋|² + Σ_j |y_j|², as stated.
- D̂_XΦ = X⁺ y₊ + (cκ′)^(−1/2) X⁻ y₋ + 𝔨_∥^(1/2) Σ_j X^j y_j, and the row of L_Λ for a vector X is (X⁺, (cκ′)^(−1/2) X⁻,
  𝔨_∥^(1/2) X^j). The product of two such rows is q(X, X′) = X⁺ X′⁺ + X⁻ X′⁻/(cκ′) + 𝔨_∥ Σ_j X^j X′^j, so (G_Λ)_(ii′) =
  Σ_Z q(X_(Z,i), X_(Z,i′)).
- The y_(Z,k) of distinct Z and k are independent, and each is tensor-valued; applying L_Λ to each tensor component in
  an orthonormal basis gives the bound with the largest eigenvalue λ_G of G_Λ, and equality at y = L_Λᵀ e s, as the
  proof says. Values of the first derivatives at one point are those of fields linear in a chart times a cutoff, so the
  equality is attained by C¹ fields.

**The scalar products.** With ∂_γ = ê₄ − κ′ ê₃ + ∂_γ^∥, ∂̃_γ = ê₄ + κ′ ê₃ and E₁ = (ê₄/(√c Ω̂) − √c ê₃/Ω̂)/2:
- q(∂_γ, ∂_γ) = 1 + κ′/c + 𝔨_∥ |∂_γ^∥|² = 𝔨_γ, with |∂_γ^∥| = κ′ |b̂| e^ζ; q(∂̃_γ, ∂̃_γ) = 1 + κ′/c = 𝔨̃_γ; q(∂_γ,
  ∂̃_γ) = 1 − κ′/c;
- q(E₁, E₁) = (1/c + 1/κ′)/(4Ω̂²) = 𝔨_(E₁), q(E₁, f_l) = 0 and q(∂_γ, E₁) = 1/(√c Ω̂) = 𝔨_∥ ∂_γ^1, ∂_γ^1 = Ω̂ (c +
  κ′)/√c being the component of ∂_γ along E₁;
- so q(∂_γ, v_ab) = Σ_l c^ab_l (∂_γ^l 𝔨_∥ ∂_γ^1 − ∂_γ^1 𝔨_∥ ∂_γ^l) = 0: ∂_γ and the v_ab are orthogonal for q, which is
  what makes G_Λ block diagonal.

**The entries.**
- (G_Λ)_(00) = |T|⁻² 𝔨_γ, (G_Λ)_(01) = |T|⁻² (1 − κ′/c), and (G_Λ)_(11) = |T|⁻² 𝔨̃_γ + Σ_(a<b) q(v_ab, v_ab).
- Σ_(a<b) q(v_ab, v_ab) = 𝔨_(E₁) (∂_γ^∥)ᵀ M⁻¹ ∂_γ^∥ + 𝔨_∥ (∂_γ^1)² tr M⁻¹, by C Cᵀ = M⁻¹ (the proof of lem:tl5-hf-fields
  (a)), and 𝔨_∥ (∂_γ^1)² = (c + κ′)/c = 𝔨̃_γ.
- ∂_γ^∥ = κ′ b̂ ∂_x and ∂_x is an eigenvector of M with the eigenvalue R² e^(−2(P+Q)), since γ̂ and γ₀ are diagonal in
  the chart (x, φ1, φ2); so the quadratic form is R⁻² e^(2(P+Q)) |∂_γ^∥|², and the (1,1) entry is |T|⁻² 𝔨̃_γ + 𝔨_ℓ^Λ. At
  the axes the identity follows by continuity, as the text says.
- (G_Λ)_(0j) = 0, since only T has a row 0 and only the K_ab have rows j; (G_Λ)_(j1) = Σ c^ab_j q(∂_γ, v_ab) = 0;
  (G_Λ)_(jl) = 𝔨_γ (C Cᵀ)_(jl) = 𝔨_γ (M⁻¹)_(jl), whose largest eigenvalue is λ_M⁻¹ 𝔨_γ.
So λ_G = max(λ_Λ, λ_M⁻¹ 𝔨_γ) = 𝔨_dir^Λ.

**(b).** eq:tl5-hf-lambda gives R⁻² e^(2(P+Q)) ≤ λ_M⁻¹, so 𝔨_ℓ^Λ ≤ 𝔨_ℓ. 𝔨_dir^Λ ≤ 𝔨_dir needs no comparison of formulae:
by (a) 𝔨_dir^Λ is attained at each point, and lem:tl5-hfpi-column (c) gives the same bound with 𝔨_dir for every family.

**A numeric check.** jcheck.py builds 4,000 random frames (c, κ′, Ω̂, b̂, ζ, R, P, Q and an orthogonal frame of M),
forms L_Λ entry by entry from the definitions of the X_(Z,i), and compares: the q values with 𝔨_γ, 𝔨̃_γ, 1 − κ′/c and
𝔨_(E₁); the block structure of G_Λ and λ_G with 𝔨_dir^Λ of the display; the attainment; and 𝔨_dir^Λ with 𝔨_dir of
eq:tl5-hfpi-kdir. Results: the q values agree to 6 × 10⁻¹⁴; the off-diagonal blocks of G_Λ vanish to 2 × 10⁻¹⁶; λ_G
equals 𝔨_dir^Λ to 4 × 10⁻⁸ relative, in trials where G_Λ has a condition number up to 3 × 10⁸, so this is rounding (the
leaf block agrees with 𝔨_γ M⁻¹ to 9 × 10⁻⁹); the attainment holds to 10⁻¹⁵; and 𝔨_dir^Λ/𝔨_dir is at most 0.99986, below
1 in every trial. jcheck_diag.py is the same check with the residual split by component.

**(c).** In lem:tl5-hfpi-words, lem:tl5-hfpi-c1, lem:tl5-hfomega-fam and lem:tl5-hfomega-mixed, 𝔨_dir enters only as the
constant of lem:tl5-hfpi-column (c). I held this against the Comparison's list of sites (P:381–392) and read each one:
87:10788 and its proof 87:10811–10813, 87:10823, 87:10849 with 87:10878 and 10904, 87:11188 with 87:11217, and 87:11231
with 87:11272. The other sites are text, not bounds (n1 concerns one of them). The monotone claims are right:
- 𝔟_Π and 𝔜_(o,t) are nondecreasing in 𝔨_dir, as c₁ > 0; so is min(𝔟_o, 𝔟_Π), and the supremum of eq:tl5-hfpi-c1 with
  it;
- Σ^Π, where 𝔟_Π ≤ 𝔟_o for every family, can only grow as 𝔨_dir falls, so s_Π (∂_γ^1 ≤ |∂_γ| on Σ^Π) can only fall, and
  C_(1,ϱ)^Π with it.

**The Remark's account** (P:262–273) of why the Gram matrix gives more is exact: lem:tl5-hfpi-column (c) treats the
derivatives of Φ_T along ∂_γ and ∂̃_γ as apart (adding |T|⁻² 𝔨_γ and |T|⁻² 𝔨̃_γ) where q gives them the product |T|⁻² (1
− κ′/c), and it couples the f_j and E₁ through the Φ_(K_ab), which q separates.

## 3. lem:tl5-hflambda-split (P:86–98)

- 𝒱_g := (Σ_(|C|≤N) μ^|C| |Ψ_C|²)^(1/2) is the part of 𝒥_g with the values, so 𝒥_g² = 𝒟_g² + 𝒱_g² by the definitions of
  𝒥_g and 𝒟_g in lem:tl5-hfomega-fam.
- The pointwise split of the proof of lem:tl5-hfj-face (a), |D̂Ψ|² ≤ 𝔨₂′ P₁[Ψ] and |Ψ|² = 𝔨₀^j P₀[Ψ] (87:9172–9174), and
  P₁ + P₀ = e_o + κ′ e_i (the proof of lem:tl5-hfa-face (c)) give 𝒟_g² ≤ 𝔨₂′ x and 𝒱_g² = 𝔨₀^j y with x + y = (1 − κκ′)
  ε_g.
- (𝔨₂′ x)^(1/2) + (ϖ₁ 𝔨₀^j y)^(1/2) ≤ ((𝔨₂′ + ϖ₁ 𝔨₀^j)(x + y))^(1/2) is the Cauchy–Schwarz inequality in ℝ².
- The second line uses (a + b)^(1/2) ≤ a^(1/2) + b^(1/2) and 𝔨₀^j ≤ 𝔨₂^j. Both lines hold at every point, so under the
  supremum [·]_t as well.

The gain is that the two parts take the density once: where lem:tl5-hfomega-mixed bounded the derivative part and the
remainder part each by the whole density, with 𝔨₂′^(1/2) and ϖ₁^(1/2) (𝔨₂^j)^(1/2), here x and y share it.

## 4. lem:tl5-hflambda-mixed (P:100–150) and admissibility in products

**The definitions.**
- 𝔛^Λ_(1,t) = C_(E,3)(𝔶) 𝔵₃(t)^(1/2) [(𝔨₂′ + ϖ₁ 𝔨₀^j)^(1/2)]_t has round 25's prefactor; 𝔛^Ω_(1,t) (87:11229) has
  [𝔨₂′^(1/2) + ϖ₁^(1/2) (𝔨₂^j)^(1/2)]_t in its place.
- 𝔜^Λ_(o,t) is 𝔜_(o,t) of eq:tl5-hfomega-factors with (𝔨_dir^Λ)^(1/2) in place of 𝔨_dir^(1/2), every other part the
  same, and 𝔜^Λ_(∘,t) := 𝔜_(∘,t), which has no 𝔨_dir.
- A choice is admissible in products when 𝔛^Λ_(1,t) 𝔜^Λ_(o_t,t) ≤ 𝔛^u_(1,t) [𝔨₂]_t^(1/2) 𝔜_(∘,t) and 𝔛^Λ_(1,t)
  𝔜′_(o_t,t) ≤ 𝔛^u_(1,t) [𝔨₂]_t^(1/2) 𝔜′_(∘,t) for every t. Choices are Borel as in round 25 (finitely many options,
  monotone suprema), so S_M^Λ and 𝔯_M^Λ are defined.

**(a), μ² X₁.**
- The leading part: (Σ_(J,B) 𝔶_(|J|) μ⁴ |D̂Ψ_(JB)|²)^(1/2) ≤ 𝒟_g, the words JB being distinct with 𝔶_(|J|) μ⁴ ≤
  μ^(|JB|), as in the proof of lem:tl5-hfomega-mixed (a).
- The remainders: in the proof of lem:tl5-hfu-mixed every monomial of R′_(J,B) carries a background coefficient times
  Ψ_(σB), a value and not a derivative (87:7171–7174), with |σB| ≤ |JB| ≤ 4 = N and B ↦ σB injective. So that proof's
  bound holds with 𝒱_g in place of 𝒥_g, and Σ_J ρ′_(|J|)² = ϖ₁.
- Minkowski over the pairs (J, B) and the split give (𝔨₂′ + ϖ₁ 𝔨₀^j)^(1/2) ε_Σ^(1/2) at each point, and ‖g ε_Σ^(1/2)‖_Σ
  ≤ [g]_t Y gives 𝔛^Λ_(1,t) Y.
- The proof writes "bounded by a multiple of |Ψ_(σB)|" so as not to put a Λ_a beside 𝔛^Λ (P:434–435); that is a choice
  of words, and the bound is the one of lem:tl5-hfu-mixed.

**(a), μ^(3/2) Y₁.** The proof of lem:tl5-hfomega-mixed (a) for an option o uses 𝔨_dir only through 𝒟_γ(𝔙)² ≤ 𝔨_dir (1 −
κκ′) ε_g of lem:tl5-hfomega-fam (c), which lem:tl5-hflambda-dir (c) gives with 𝔨_dir^Λ. 𝔜′_(o,t), 𝔜″^u_(1,t) and the
bounds of μ² X₂ and μ^(3/2) Y₂ carry no 𝔨_dir (eq:tl5-hfomega-factors, 87:11229–11233).

**(b).**
- 𝔛^Λ_(1,t) ≤ 𝔛^Ω_(1,t) pointwise under the supremum by the split, and 𝔛^Ω_(1,t) ≤ 𝔛^u_(1,t) [𝔨₂]_t^(1/2) by
  lem:tl5-hfomega-mixed (b); 𝔜^Λ_(o,t) ≤ 𝔜_(o,t) as c₁ > 0.
- For every choice the integrands of S_M^Λ and 𝔯_M^Λ are those of S_M^Ω and 𝔯_M^Ω with smaller factors and the same
  nonnegative coefficients, so Λ ≤ Ω with the same choice.
- Round 25's admissibility implies admissibility in products: multiply 𝔛^Λ ≤ 𝔛^Ω ≤ 𝔛^u [𝔨₂]^(1/2) by 𝔜^Λ_(o_t,t) ≤
  𝔜_(o_t,t) ≤ 𝔜_(∘,t), and likewise with 𝔜′. Where o_t = ∘ both products need only 𝔛^Λ ≤ 𝔛^u [𝔨₂]^(1/2).
- The comparison with index Π. By eq:tl5-hfu-constants (87:7153–7156) in its forms with index Π, with 𝔜^l in place of
  𝔜^u, the terms with 𝔠^Mq₁ of S_M^Π and 𝔯_M^Π are w_t 𝔠^Mq₁ 𝔛^u [𝔨₂]^(1/2) 𝔜_(∘,t) and w_t 𝔠^Mq₁ 𝔛^u [𝔨₂]^(1/2)
  (𝔜′_(∘,t) ϱ + 𝔜″^u_(1,t) η₀), 𝔜_(∘,t) = 𝔜^l_(1,t) [𝔨₂]_t^(1/2) giving S_M^u its factor [𝔨₂]_t. The terms with 𝔠^Mq₂
  are round 25's and compare by its proof (87:11288–11295). So the two products and 𝔛^Λ ≤ 𝔛^u [𝔨₂]^(1/2) in the part
  with η₀ are exactly what is needed, term by term.
- The equality case: with 𝔨_dir and 𝔛^Ω_(1,t) the definitions are round 25's.

**Is admissibility in products enough?** Yes. The choice enters S_M and 𝔯_M only through the q₁ terms, X₁ having no part
with ϱ (the bound μ² X₁ ≤ 𝔛^Λ_(1,t) Y has none), and those terms are the two products and 𝔛₁ 𝔜″₁ η₀, with 𝔜″^u_(1,t) the
same on both sides. I checked this against the evaluator too: its integrands are SMint = w_S (𝔠^Mq₁ X₁ Y₁ + 𝔠^Mq₂ X₂
Y₂), RMRi = w_R (𝔠^Mq₁ X₁ Y₁′ + 𝔠^Mq₂ X₂′ Y₂) and RM0i = w_R (𝔠^Mq₁ X₁ Y₁″ + 𝔠^Mq₂ X₂ Y₂″)
(scratchpad/pgrd26/levelK.py:2082–2084), with no other place for the option. The condition is weaker than round 25's at
every t, and stating it with this section's factors on the left is right: it is the condition the comparison uses.

**The theorem holds for every choice.** As in round 25, no step of the proof of thm:tl5-hflambda4 uses either product
inequality; admissibility in products enters only the last claims with index Π.

## 5. lem:tl5-hflambda-low (P:152–179) and the fourteen sites

**(a).** With (1 − 𝔥)² 𝔨_♯² = (1 − 𝔥)² + (2 + √2 𝔥)² (lem:tl5-hfz-rec, 87:6584) and (1 − 𝔥)² 𝔨_tr² = 1 + 𝔥/√2
(lem:tl5-hfr-rec):
- (1 − 𝔥)² + (2 + √2 𝔥)² = 5 + (4√2 − 2) 𝔥 + 3𝔥², and 4√2 − 2 − 5/√2 = 3/√2 − 2 > 0, so the difference is 3𝔥² + (3/√2 −
  2) 𝔥 ≥ 0, equal to 0 at 𝔥 = 0 only.
- It agrees with the identity 𝔨_♯² = 1 + 2𝔥(𝔥 + √2)/(1 − 𝔥)² + 4𝔨_tr² of 87:10438–10439, which the proof does not need.

**(b).** The proof of lem:tl5-hfr-low (87:8615–8622) uses the range of υ only in the two sufficient inequalities, and of
𝔥 only 𝔨_♯² > 4𝔨_tr²:
- 𝔨_T(υ)² + 6𝔨_R(υ)² = 7𝔨_♯² + (3υ + 6υ⁻¹ − 9) 𝔨_tr² ≤ 16𝔨_♯² holds where (3υ + 6υ⁻¹ − 9) 𝔨_tr² ≤ 9𝔨_♯², so, by (a),
  where 3υ + 6υ⁻¹ ≤ 54, that is υ² − 18υ + 2 ≤ 0, on [9 − √79, 9 + √79]. 9 − √79 = 0.1118056, so 0.1118 < υ_Λ < 1/7 as
  stated. At 𝔥 = 0 and υ = υ_Λ it holds with equality, which the lemma's "it suffices" allows (≤).
- 𝔨_R(υ)² = 𝔨_♯² + (υ⁻¹ − 1) 𝔨_tr² ≤ 8𝔨_♯² needs (υ⁻¹ − 1) ≤ 35, υ ≥ 1/36; 𝔨_T(υ)² = 𝔨_♯² + 3(υ − 1) 𝔨_tr² ≤ 8𝔨_♯² needs
  υ ≤ 38/3. Both forms are those of 87:8619–8622.
- lem:tl5-hfr-rec and lem:tl5-hfr-fam, which the proof applies, hold for every υ > 0, as the text says.

**(c).** The seven theorems take υ only through υ(p) where lem:tl5-hfr-low applies at p: thm:tl5-hfr directly;
thm:tl5-hfa, thm:tl5-hfj and thm:tl5-hfpsi through lem:tl5-hfxi-choices and its proof; thm:tl5-hftheta through
lem:tl5-hfxi-theta (g); thm:tl5-hfpi and thm:tl5-hfomega through rem:tl5-hfpi-what and rem:tl5-hfomega-what. The
constants are formed point by point (def:tl5-hfr-constants, 87:8633). So (b) gives the step wherever it is used.

**The fourteen sites.** "1/7" occurs in chapter 87 on exactly the fourteen lines the notes list (P:440–445), each the
range [1/7, 7]: 87:8590, 8622, 8633, 8705, 9018, 9284, 9597, 9854, 10969, 11356, 8756, 10256, 10263, 10437. Each is the
range of lem:tl5-hfr-low or a citation of it, and no proof uses the end 1/7 elsewhere. Not editing them, and stating the
wider range by (b), (c), the definition and the Remark's account, is consistent: no statement of the chapter becomes
false, and every place that says where the range is used is named in the Remark.

**The lower end.** The deduced claim of P:655–658 is right: with δ := 9𝔨_♯²/𝔨_tr² − 45 ≥ 0 the condition is 3υ + 6υ⁻¹ ≤
54 + δ, and the lower root moves by (1 − 54/√2844)/6 = −0.0021 per unit of δ. At small 𝔥, 𝔨_tr² ≈ 1 and δ ≈ 9 (3/√2 − 2)
𝔥 ≈ 1.09 𝔥, so at 𝔥 below 10⁻³ the end moves by less than 3 × 10⁻⁶.

## 6. The definition, the theorems and the Remark

**def:tl5-hflambda-constants (P:181–195).**
- The constants with index Λ are those with index Ω formed with 𝔨_dir^Λ wherever 𝔨_dir enters: 𝔟_Π, Σ^Π and s_Π, so the
  first-order constants and C_(1,ϱ)^Π, and every constant formed from these; at N = 4 with 𝔯_M^Λ in place of 𝔯_M^Ω and
  S_M^Λ of the mixed lemma. These are all the sites (§2 (c)).
- At N ≥ 6 the range [υ_Λ, 7] is admitted for the constants with index Ω themselves, which lem:tl5-hflambda-low (c)
  makes meaningful (they are formed point by point).
- ε_M^Λ := ε_M^Ω at N = 4, S_M^Λ = ε_M^Λ := 0 at N ≥ 6; η_Λ, A_Λ, B_Λ, Y_Λ and 𝔰_*^Λ are formed as the index Ω ones are.

**thm:tl5-hflambda4 (P:197–238).**
- The proof is that of thm:tl5-hfomega4 with two changes, and both are complete:
  - the first-order steps: wherever that proof, through those it repeats, takes lem:tl5-hfpi-words, lem:tl5-hfpi-c1 or
    lem:tl5-hfomega-fam, lem:tl5-hflambda-dir (c) supplies them with 𝔨_dir^Λ;
  - the products: in Step 2, on the faces Σ₁(t, b′), b′ ≤ s, lem:tl5-hflambda-mixed (a) with Y := Y_s and the option
    o_t, so the expansion gives S_M^Λ Y_s³ + 𝔯_M^Λ Y_s² + ε_M^Λ Y_s.
- No other step uses 𝔨_dir, S_M, 𝔯_M or ε_M; the zeroth-order steps are round 25's, unchanged.
- **Monotonicity.** Every constant with index Π, as every one with index Ω, is nondecreasing in the first-order and
  zeroth-order constants and in C_(1,ϱ)^Π; 𝔯 in 𝔯_M; η the other way; A and B nonincreasing in η and nondecreasing in ε,
  ε_M, S_F and S_M; Y = 2A/(1 + (1 − 4AB)^(1/2)) nondecreasing in A and B; 𝔰_*[𝔜] nondecreasing in 𝔜 and the constants.
  So Λ ≤ Ω for every choice, Λ ≤ Π for a choice admissible in products (the zeroth-order constants with index Ω being at
  most those with index Π for every choice, by lem:tl5-hfomega-zero), and the hypotheses imply one another as stated.
- The statement gives A_Λ ≤ A_Ω and the like without "where η_Ω > 0"; the same holds of thm:tl5-hfomega4, and the
  implication of hypotheses supplies η > 0 where it is used. Not graded.

**thm:tl5-hflambda (P:240–260).** Its proof first widens thm:tl5-hfomega to [υ_Λ, 7] by lem:tl5-hflambda-low (c), then
applies it with the constants with index Λ and the first-order change, at either route and each option of
def:tl5-hft-constants. The containment "the hypotheses of thm:tl5-hfomega, whose υ has values in [1/7, 7], imply these
with the same υ" is right, and for υ with values below 1/7 the comparison is with thm:tl5-hfomega so widened, point by
point.

**Closing conditions.** eq:tl5-hflambda-closing4 and eq:tl5-hflambda-closing are 4A_Λ B_Λ < 1 written out with the
definition's A_Λ and B_Λ: 4 (η_Λ^(−1/2) δ_w + η_Λ⁻¹ (ε^Λ + ε_M^Λ)) η_Λ⁻¹ (S_F^Λ + S_M^Λ) = 4 η_Λ^(−3/2) (δ_w +
η_Λ^(−1/2) (ε^Λ + ε_M^Λ)) (S_F^Λ + S_M^Λ). Both levels are kept, with the routes, the options, υ, the free 𝔰₁ and every
choice of sec:tl5-hfomega.

**rem:tl5-hflambda-what (P:262–301).**
- **Its account of what changes is exact** (§2, §4, §5): the Gram matrix and its blocks, the part (∂_γ^∥)ᵀ M⁻¹ ∂_γ^∥
  taken exactly, the moves through 𝔟_Π, Σ^Π, s_Π and 𝔜_(o,t) only the right way, the split under one supremum, the
  products and why every choice admissible factor by factor is admissible in products, the two inequalities and [1/36,
  38/3], the fourteen sites, and the list of what is unchanged (𝔜′_(o,t) has no 𝔨_dir, so it is rightly in that list).
- **The carry-over of lem:tl5-hfxi-theta (87:10281–10330, parts (a)–(g)).**
  - (a): 𝔨_dir^Λ is formed from the frame alone, and 𝔛^Λ_(1,t) differs from 𝔛^Ω_(1,t) only under the supremum, by 𝔨₂′,
    ϖ₁ and 𝔨₀^j, its prefactor C_(E,3)(𝔶) 𝔵₃(t)^(1/2) being round 25's; neither change brings in 𝔰₁, 𝔵^z, 𝔵^ψ or 𝔵^ψ_q,
    so these enter as rem:tl5-hfomega-what states.
  - (c): s_Π formed with 𝔨_dir^Λ is replaced as in rem:tl5-hfpi-what; the monotonicity in 𝔰₁ and 𝔵^ψ is unaffected by
    the smaller constant.
  - (d) at level four: Λ ≤ Π holds for a choice admissible in products with the constants formed as in (a), and the
    Remark says exactly that, with ∘ at every t among them. This is round 25's repaired sentence (R-P-GRD25 m1) with
    this section's condition, and it is right.
  - (d) at N ≥ 6: there is no choice; for υ with values below 1/7 the comparison with index ψ is with the theorems
    widened by lem:tl5-hflambda-low (c), formed point by point with the same υ, and it holds.
  - (g): its proof uses the range only through lem:tl5-hfr-low, so [υ_Λ, 7] in its place is what (b) of the new lemma
    allows.
  - (b), (e) and (f) carry as for Ω: they do not concern the constants that change.

## 7. The Comparison

**Records reproduced.** Every figure below was read again from the records under scratchpad/pgrd26/ (levelV_*_LA, _LU,
_LJ, the round 25 copies in p25/ and runs.done) with my readers ext.py to ext4.py. The ten copies in p25/ are
byte-identical to the originals in scratchpad/pgrd25/ (md5 compared, all ten).

- **Level four (_LA)** −20.1442 / −19.0710 / −27.0235 / −23.9093, gains +0.1524 / +0.2340 / +0.0095 / +0.0065 on round
  25's admissible −20.2966 / −19.3050 / −27.0330 / −23.9158. In D_A these are SCOPE-K's K figures to the printed digits;
  seed 1 D* is SCOPE-K's J figure.
- **Level six, J and U (_LU)** −26.4984 / −24.3817 / −35.6698 / −30.9507, gains +0.0022 / +0.0046 / +0.0089 / +0.0060 on
  −26.5006 / −24.3864 / −35.6787 / −30.9567.
- **Level six D_A, J alone (_LJ)** −26.4992 (+0.0014) and −24.3855 (+0.0008), so U adds +0.0008 and +0.0038.
- **υ at the supremum** (record n18 at the optimum): seed 1 D_A 1/7 → 0.1215; seed 2 D_A 0.155 → 0.11181, the lower end
  of the grid; D* 0.182 / 0.214, unchanged.
- **Also reproduced:**
  - which of 𝔰_* and the closing binds, and the distances (0.012 / 0.022 at level four D_A; 0.207 / 0.362 in D*; 2.85 /
    2.17 / 5.26 / 4.52 at level six);
  - log₁₀ S_F, S_M, 𝔛₁𝔜₁ and the sums at level four (S_F = record [23] − log₁₀ 8√2), before and after;
  - the optimum moves (θ, x, 𝔰_♭, the split, 𝔰₁ at the cap ϑ₂ Σ₂ with Σ₂ = 7.5 × 10⁻³);
  - the entries and leads (𝔨_rec over C_P⁰ by 0.064 / 0.166 and over C₁ by 0.297 / 0.348; 𝔐^(2) over C_P⁰ by 0.138 /
    0.242 and over C₁ by 0.308 / 0.359) and their falls;
  - the factor quantiles at x = 0.05 for all four cases, new and round 25's (patt/4/μ/shsm);
  - the weights 87–121 / 52–87 / 169–549 / 102–464;
  - the targets f/10 and ϱ/10 of all four cases, which is the stricter and what binds each, and round 25's;
  - the ratio 𝔨_dir^Λ/𝔨_dir, 0.968–0.980 in D_A and 0.847–0.980 / 0.893–0.980 in D*, never above 1, and the 2 × 2 block
    leading at every point;
  - SCOPE-K's figures as cited (K +0.1524 / +0.2340; J +0.0014, U +0.0008; the ceilings +0.103 / +0.086 and +0.395 /
    +0.725).
- **Rounded differences.** "S_F is now the larger part, by 0.349 / 0.564" and "the sum falls … by 0.165 / 0.238" are
  differences of the printed rounded figures; unrounded, seed 1's are 0.348 and 0.164. The reader recomputing from the
  printed figures gets the printed differences, so I do not grade this; R-P-GRD25 n2 was a rounding of a recorded
  figure, not of a difference.

**The rerun.** I reran level six, seed 2 D_A, J and U, from a copy of the evaluator (levelK.py, md5 df5cb01d, with
ceq.py, md5 4e52c6af) and runK.sh with only its directory changed and `python3 -B` (no bytecode written), in
scratchpad/rpgrd26/rr/, at nice 19, one thread. It started at 17:36:29 with 6,600 MB available and ended at 17:50:22
with rc 0, peak RSS 1,052 MB (the writer's took 15:27:08–15:42:32, the same peak). Its record
rr/levelV_s2_6_-2.0_vq_dDK_LU.json agrees with the writer's levelV_s2_6_-2.0_vq_dDK_LU.json in all 4,080 common numeric
leaves, exactly: the figure −24.381738324473282, ρ, θ, 𝔰_♭ 3 × 10⁻⁴, μ 3 × 10⁻⁵, the split 0.999, the closing 2.1738
decades away, 𝔰₁ 1.0251 × 10⁻⁴, x 0.95, and at the optimum the υ at the supremum and the median υ 0.11181, with 84 % of
the points at the lower end. (A first attempt stopped at an import because I had not copied ceq.py, the writer's module
beside levelK.py; with it copied, md5 equal, the run went through.)

**The evaluator bounds the text's constants from above.** I deduced each from levelK.py (df5cb01d), which differs from
SCOPE-K's c0793d46 by the 8-line P10x block inside a try, writing only to the record:
- **SK_JNT = 1** forms 𝔨_dir^Λ of eq:tl5-hflambda-kdir exactly at each point: the 2 × 2 block with |T|⁻² 𝔨_γ, |T|⁻²
  𝔨̃_γ + 𝔨_ℓ^Λ and |T|⁻² (1 − κ′/c), 𝔨_ℓ^Λ with R⁻² e^(2(P+Q)) |∂_γ^∥|² 𝔨_(E₁) + 𝔨̃_γ tr M⁻¹, and λ_M⁻¹ 𝔨_γ, maximised.
  The log line of the rerun prints the ratio 0.968–0.980 and k_l/k_l_text = 1 to 10⁻⁷.
- **SK_X1 = 2** takes the supremum of (𝔨₂′ + ϖ₁ 𝔨₀^j)^(1/2) over the face with round 25's forms of the prefactor, so its
  𝔛₁ is at least 𝔛^Λ_(1,t).
- **SK_YP = 1, SK_YT = 1**: X1o_ is exactly the text's 𝔛^u_(1,t) (normalised by [𝔨₂]_t^(1/2)), Ypt_o_ the text's
  𝔜′^l_(1,t) at 𝔲_M and ypt_ the text's 𝔜′ of the new option, so the half of admissibility in products with 𝔜′ is tested
  in the text's forms, with an 𝔛₁ at least the text's on the left.
- **The half with 𝔜.** The evaluator takes a new option only where its 𝔜 is below that of ∘ in its own forms (tk_). P10x
  compares the text's lower bound of 𝔜_(∘,t) (the part with 𝔲 at 𝔲_M alone) with the evaluator's new 𝔜, which bounds the
  text's from above. Its margins are positive at every face taken, at every level x: at the optimum x 0.368 / 0.296 /
  0.401 / 0.387 without the products and 0.586 / 0.755 / 0.507 / 0.659 with them, the least over x 0.348 / 0.265 / 0.399
  / 0.375 and 0.563 / 0.720 / 0.505 / 0.654. So the half with 𝔜 holds factor by factor in the text's forms, which is
  more than the products need.
- **The excess of 𝔜′** of the new option over the evaluator's 𝔜′ of ∘ is at most 10^0.168 / 10^0.215 / 10^0.272 /
  10^0.256, so round 25's admissibility would refuse these choices and the products admit them, the evaluator testing
  the product face by face. In D_A this holds even uniformly at x = 0.05: the largest excess (0.168 / 0.215) is below
  the least fall of 𝔛₁ there (0.188 / 0.320); in D* it does not hold uniformly (0.272 / 0.256 against 0.104 / 0.233),
  and the face-by-face test is what admits the options.
- **The grid of υ at level six** is 0.11181 and the points 7^(k/T) of round 25's grid above it, all in [υ_Λ, 7] as
  0.11181 ≥ 0.1118056.
- The other forms are round 25's, which R-P-GRD25 §7 found to bound the text's from above.

So every computed figure is that of a choice admissible in products, at an 𝔨_dir^Λ equal to the text's and factors at
least the text's: the figures are upper figures for the theorems at these parameters.

**"Every supremum at one point" and "one μ".** They are stated as assumptions with their consequences: the gains are
figures of these runs at round 25's μ, not bounds at other choices. That is acceptable, as in R-P-GRD25.

**The inputs.** The runs use the evaluator's present DZ1, DZ2, ZT and Gram 𝔷, which SCOPE-K §4 records as not all valid
bounds. The notes say so twice and say the figures are to be repeated with DZ-FIX's patch; the text does not depend on
them. Right.

**The deduced claims.** "What would pay next" (P:628–647) follows from the reproduced distances, leads and SCOPE-K's
ceilings; the statement that the room left at level four D_A is S_F's is a reading of those numbers, correctly marked as
unpriced. The seed 2 D_A observation (U acting where SCOPE-K deduced it could not) is measured, and the notes say its
cause was not analysed.

**Sites.** The Comparison's list of the sites of 𝔨_dir (P:381–392) is complete for bounds; one text site is
misattributed (n1). SCOPE-K's J.2 site 87:8832–8840 indeed carries no 𝔨_dir, and 𝔨_♯ is indeed defined in
lem:tl5-hfz-rec at 87:6584, as the notes correct.

## 8. Form

- **Symbols.** None of 𝔨_dir^Λ, 𝔨_ℓ^Λ, λ_Λ, υ_Λ, 𝒱_g, 𝔛^Λ, 𝔜^Λ, S_M^Λ, 𝔯_M^Λ, S_F^Λ, 𝔯^Λ, ε^Λ, ε_M^Λ, η_Λ, A_Λ, B_Λ,
  Y_Λ, 𝔰_*^Λ, L_Λ, G_Λ or λ_G occurs in chapter 87 at the base, and no label has the prefix tl5-hflambda. The
  near-clashes P:434–438 lists are acceptable:
  - the index Λ beside the background coefficients Λ_a (the proof's wording keeps them apart);
  - the proof-local q beside the proof-local p and q of 87:3042 and 3582;
  - λ_Λ and λ_G beside λ_M and the wavelength λ;
  - y₊ and y₋ beside w₊ and w₋;
  - 𝒱_g beside 𝒱, 𝒱_q, 𝒱_α and 𝒱^r.
  One more is not listed: the proof-local y_± := (y₀ ± y₁)/√2 of the proof of lem:tl5-hftheta-quasi (87:9700–9715). Both
  are proof-local, so it is harmless (n2).
- **The notation kept apart** (P:428–434) is right: SCOPE-K's 𝒵_g is 𝒱_g (𝒵 is z ê₄ + z̲ ê₃, 87:3751), its k is q (k is
  the metric), its 𝔨_dir^J is 𝔨_dir^Λ, and the split is stated with ϖ₁.
- **Lengths.**
  - The section's lines are at most 120 raw and 120 resolved, and the paper's longest resolved line is 121.
  - The pointer line is 115 raw and 95 resolved.
  - In the notes, only the TSV rows exceed 121, as in every earlier file.
- **Labels.** There are 14, lowercase ASCII, each defined once, with the prefix tl5-hflambda.
- **Wrapped starts.** No line of P:1–301 begins with a forbidden start.
- **Patterns.** No file name, code or AI language appears in the chapter text; the evaluator's switches and file names
  occur only in the Comparison.
- **Placement.** The pointer line is item 2 as stated. Item 3's counts are those of §1. Items 4 and 5 list every
  external label cited. Item 4 misplaces 87:10632–10633 (n1). Item 5 names the parts (c), (d) and (g) of
  lem:tl5-hfxi-theta that the Remark uses.
- **Crosswalk rows.** There are 14, one per label. Each @PENDING:n is the label's line (1, 26, 30, 86, 100, 107, 152,
  181, 195, 197, 203, 240, 247, 262), and the types and summaries are right. The form agrees with earlier rounds;
  @PENDING becomes the commit at seating.

## 9. Findings

**n1 (nit), P:341–345 and P:387, Placement item 4 and Comparison, Containment: the place of 87:10632–10633.**
- **The text.** Item 4: "sec:tl5-hfphi (Section 57.39) is not used; its remark mentions 𝔨_dir (87:10632–10633) and needs
  no change (Comparison)." Containment: "The other sites are text about it: rem:tl5-hfphi-what (87:10632–10633), …".
- **Why.** sec:tl5-hfphi is 87:10469–10616, and its remark rem:tl5-hfphi-what (87:10598 on) does not mention 𝔨_dir; no
  line of 87:10469–10616 has 𝔨_dir. 87:10632–10633 are in the introduction of sec:tl5-hfpi, which starts at 87:10617 ("…
  with an explicit function 𝔨_dir of the point …"). The conclusion, that the site is text and needs no change, stands.
- **Fix (applied).**
  - Item 4: "sec:tl5-hfphi (Section 57.39) is not used and does not mention 𝔨_dir; the introduction of sec:tl5-hfpi
    mentions it (87:10632–10633) and needs no change (Comparison)." The paragraph grows by one line.
  - Containment: "The other sites are text about it: the introduction of sec:tl5-hfpi (87:10632–10633),
    rem:tl5-hfpi-what …". The bullet is rewrapped, and its count is unchanged.

**n2 (nit), P:434–438, Comparison, the notation: one near-clash not listed.**
- **The text.** "Near-clashes a reader may flag: … y₊ and y₋ beside w₊ and w₋, which they are up to the factors √c Ω̂
  and (cκ′)^(1/2) Ω̂/√c; …".
- **Why.** The proof of lem:tl5-hftheta-quasi defines y_± := (y₀ ± y₁)/√2 and writes y₊, y₋ throughout 87:9700–9715. The
  new y₊, y₋ (P:46) and those are both proof-local, so nothing clashes, but the list is meant to name what a reader may
  flag.
- **Fix (applied).** "…, and beside the proof-local y_± of lem:tl5-hftheta-quasi (87:9700–9715), both proof-local; …".
  The paragraph is rewrapped, and its count is unchanged.

**Not graded.**
- The two rounded differences of §7.
- "87:11241–11244" (P:417): line 11244 is blank; the range is otherwise right.
- The theorems state A_Λ ≤ A_Ω and the like without "where η_Ω > 0", as thm:tl5-hfomega4 does (§6).
- The Placement's base line names 3e5a422e; HEAD is now f490cdae, which adds this file, its report and
  notes/DECISIONS.md and no chapter. Item 3's numbers and checks are the same on a fresh tree of f490cdae (§1), so the
  line needs no change.

## 10. The fixed copy

/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpgrd26/P-GRD26.fixed.md,
md5 0492926ea1084f035455ba186d3e3f57, 694 lines. It was made by
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpgrd26/tools/fix26.py,
whose replacements are applied bottom-up. Each is exact within a stated line range and asserted to occur once. Each
block is rewrapped greedily at 120 with its own indentation, and no wrapped line may start with a forbidden string.
- **Chapter text.** Unchanged: P:1–301 are byte for byte those of the file reviewed, so the merged chapter is again
  11,713 lines, md5 7a84b9cb73e53ce7f10fe3b8bb73e1aa, and the crosswalk's @PENDING numbers stand.
- **Notes.** The file grows by one line:
  - Placement item 4: P:341–345 become P:341–346 (n1);
  - Comparison, Containment: P:381–392 are rewrapped with the count unchanged (n1);
  - Comparison, the notation: P:425–438 are rewritten as P:426–439 with the count unchanged (n2);
  - the crosswalk rows are byte for byte the same.
- **Tested** on a fresh scratch tree of f490cdae with the fixed copy merged:
  - `python3 lint.py --chapters`: 62 files, 5,496 labels, 0 hits;
  - `python3 assemble.py --check`: labels 5,496, 0 problems;
  - the in-memory assembled lint: `[] 0`;
  - numbers: 0 of the 5,482 change, and the 14 added are as before;
  - lengths: the section at most 120 raw and resolved; in the notes only the TSV rows exceed 120;
  - no forbidden starts; 14 labels and 14 rows, matching.
- **What I did and did not touch.**
  - The repository was not touched, and nothing was committed. Its HEAD is still f490cdae, and git status is clean.
  - I read the writer's records only (scratchpad/pgrd26/, scratchpad/pgrd25/, scratchpad/scopek/) and reran one case in
    my own directory, scratchpad/rpgrd26/rr/.
  - scratchpad/bsolv/, scratchpad/prodprep/, rig4l/, rig4l2/, rig5w/, scopel/, dzfix/ and the running processes were not
    touched.
  - The rerun was my one job: one thread, nice 19, under the autogroup and OOM settings, started with more than 6,000 MB
    available, peak RSS about 1 GB, under a 2,400 s timeout. The light steps beside it (the record readers, the
    merged-tree lint of the fixed copy) took seconds; the numeric check of J ran after it.

## Verdict

**CONFIRMED WITH THE FIXED COPY.** 0 Major, 0 minor, 2 nits, both in the notes. The section's three sharpenings hold:
𝔨_dir^Λ is the exact constant of the column at each point and at most 𝔨_dir; the level-four products are bounded with
𝔛^Λ_(1,t), and admissibility in products is exactly what the comparison with round 24 needs; and the step at low levels
holds for υ down to 9 − √79. The chapter text can be merged as written; the fixed copy corrects two notes.
