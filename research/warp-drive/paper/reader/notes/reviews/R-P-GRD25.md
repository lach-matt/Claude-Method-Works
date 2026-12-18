# R-P-GRD25: an independent review of proofs/P-GRD25.md (sec:tl5-hfomega)

**File reviewed.** research/warp-drive/paper/reader/proofs/P-GRD25.md at 59f4c703 (branch ccr-af9edcf6-9a60sz), md5
1174a9c78c6e08287f631d0e0d17bd29, 741 lines. Its parts are:
- the chapter text, P:1–388, with P:389 blank (18 labels);
- the Placement, P:390–447;
- the Comparison, P:449–720;
- the crosswalk rows, P:722–741 (18 rows).

The writer's report is notes/reports/P-GRD25.md; the scope it follows is notes/reports/SCOPE-H.md; the program and the
records are under scratchpad/pgrd25/ (read only), beside SCOPE-H's under scratchpad/scopeh/. R-P-GRD24 gives the form
of this reading. Citations are P:n for the proof file and 87:n for the chapter.

**Base.** chapters/87-ten-l5.md at 59f4c703, md5 35af5ea3bc22bdd339206afc08e7ba07, 11,019 lines. 59f4c703 is 71fce03d
with this file and its report added; the chapter is the file the Placement quotes at 3cd5e417 and 71fce03d, with
sec:tl5-hfpi as Section 57.40 at 87:10617–11019.

**Verdict: CONFIRMED WITH THE FIXED COPY.** 0 Major, 1 minor, 5 nits.
- **The five lemmas hold** (§2–§5):
  - the leaf eigenvalue λ̄_M and the joint constant 𝔨_(γ∥), attained and between the larger diagonal entry and the trace;
  - the third way of the zeroth-order step, with its three classes and a Borel choice at each point;
  - the transport at level four without ℓ_γ, the first pair at most the old form;
  - route B over a weighted family, with the column of 𝔙₂ and its 7 (μ/ν)^(3/2);
  - the four products against the energy of the face, option by option.
- **The central question.** thm:tl5-hfomega4 holds for every choice of options. No step of its proof uses 𝔜′_(o,t) ≤
  𝔜′_(∘,t) or 𝔜_(o,t) ≤ 𝔜_(∘,t). Admissibility enters only the containment and the monotone claims, as the text
  states (§5, §6).
- **The definition and both theorems.** They are complete and monotone. Every site of C_S^(f,Ω) and C_S^(h,Ω) carries a
  nonnegative coefficient. At an admissible choice they contain round 24, both levels kept (§6).
- **The minor finding** is in the Remark's carry-over of lem:tl5-hfxi-theta. It takes in that lemma's part (d), the
  comparison with index ψ, for every choice. At N = 4 that part holds only for a choice admissible with the constants
  formed as in (a) (§6, m1).
- **The Comparison.** Every figure was reproduced from the records, two roundings and one sentence apart (n2). The
  switch SH_YCON does what the notes say, and with it off the copy reproduces SCOPE-H's run (§7). The reason the notes
  give for the text's 𝔜′ ≤ old is loose, and "admissible" there means admissible in the evaluator's forms (n3).
- **The nits.**
  - One is in the chapter text: the empty U_Ω in 𝔜^Ω_(2,t) (n1).
  - Four are in the notes: n2, n3, the list of sites of C_S^j (n4), and def:tl5-hfpi-constants missing from the
    Placement's list of labels (n5).

## 1. Mechanics

The scratch tree is `git archive 59f4c703` of paper/reader. The Placement is applied by my merge script, adapted from
R-P-GRD24's.
- **What the merge script does.**
  - It reads item 2's old and new texts from the proof file, the new text up to the first blank line.
  - It checks that the old text occurs once and ends the chapter.
  - It appends the pointer line, one blank line and P:1–388.
  - It appends the 18 rows to the crosswalk, with @SCRATCH in place of @PENDING.
- **Where the scripts are.**
  /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpgrd25/tools/ holds:
  - merge.py;
  - check.sh (a fresh tree, the merge and the three checks);
  - form.py (numbers, lengths, forbidden starts, labels, rows and patterns);
  - fix25.py (the fixed copy).

- **Placement.**
  - Item 2's two old lines occur once, at 87:11018–11019, and they end the chapter.
  - The pointer line has 112 characters, as stated. Once its three labels resolve it has 95: "Section 57.41 sharpens the
    zeroth-order step and the products (Theorem 57.325, Theorem 57.326)."
  - The chapter becomes 11,409 lines, md5 3fb6278ddcb8e1e410b73f5002a0d267, as item 3 states (3fb6278d).
  - Its lines 1–11019 are the base byte for byte. Line 11020 is the pointer line, 11021 is blank, and 11022–11409 are
    P:1–388 byte for byte.
- **Checks** (merged tree):
  - `python3 lint.py --chapters`: 62 files, 5,482 labels, 0 hits;
  - `python3 assemble.py --check`: labels 5,482, 0 problems;
  - the in-memory assembled lint: `[] 0`.
- **Numbers.** 0 of the 5,464 existing numbers change. The 18 added are those item 3 states:
  - Section 57.41;
  - Lemmas 57.319–57.323 (rot, zero, transport, fam, mixed);
  - Definition 57.324;
  - Theorems 57.325 (thm:tl5-hfomega4) and 57.326 (thm:tl5-hfomega);
  - Remark 57.327;
  - the displays (57.229)–(57.236).
- **Item 4, the place.** The conclusion is right. The section cites lem:tl5-hfpi-dir, eq:tl5-hfpi-dir,
  lem:tl5-hfpi-column, lem:tl5-hfpi-words, lem:tl5-hfpi-transport, def:tl5-hfpi-constants, lem:tl5-hfxi-theta and
  rem:tl5-hfpi-what. Each is in Section 57.38 or 57.40, so the end of the chapter is the earliest place. sec:tl5-hfphi
  is not cited.
- **Items 4 and 5, the list of labels.** I held it against the 55 labels that P:1–388 cites (a grep for `[[`). It is
  complete but for one: def:tl5-hfpi-constants, cited at P:277, is in neither list (n5). It is in Section 57.40, so the
  place stands. Every cited label resolves.
- **Form** (§8).

## 2. lem:tl5-hfomega-rot (P:28–63) and eq:tl5-hfomega-kgp

**λ̄_M.** The proof of lem:tl5-hf-fields (a) gives the eigenvalues of M as R² e^(−2(P+Q)), R² e^(2P) and R² e^(2Q), so
λ̄_M is the largest.

**(a).** K_ab is tangent to the leaf and (f_j) is an orthonormal frame of it. So the sum over a < b of the |D̂_(K_ab)Ψ|²
is the quadratic form of M_jl = Σ_(a<b) ĝ(K_ab, f_j) ĝ(K_ab, f_l) in the D̂_(f_j)Ψ. That form is at most λ̄_M |∇̸Ψ|².
- The Lie bound |ℒ_ZΨ| ≤ |D̂_ZΨ| + 2|D̂Z| |Ψ| for a symmetric 2-tensor is the one in the proof of lem:tl5-hff-zero, by
  eq:tl5-hf-lie.
- With (x + y)² ≤ θ⁻¹x² + (1 − θ)⁻¹y², the second term gives 4(1 − θ)⁻¹ |D̂K_ab|² |Ψ|², and the sum over a < b is d_K².

**(b).**
- D̂_TΨ = √c Ω̂ (w₊ + w₋) follows from the frame of lem:tl5-hf-densities and T = ê₄ + c ê₃.
- With s = c/κ′, (1 + s)(c Ω̂²|w₊|² + c Ω̂²|w₋|²/s) is (1 + c/κ′)(c Ω̂²|w₊|² + κ′ Ω̂²|w₋|²). This takes only the first
  two parts of P₁.
- The leaf part λ̄_M |∇̸Ψ|² is λ̄_M 𝔨_∥ times the third part of P₁, since 𝔨_∥ (c + κ′) Ω̂² = 1 by eq:tl5-hfpi-dir. So the
  two enter by a maximum, max(λ̄_M 𝔨_∥, 1 + c/κ′), and not by a sum, as the notes say (P:538–540).
- |Ψ|² = 𝔨₀^j P₀, as 𝔨₀^j = 1/(2Ω̂²(z̲ + κ′z)).
- Γ is T and the six K_ab, which gives (b).

**(c) and 𝔨_(γ∥).**
- x has |x|² = P₁. v = (1, (κ′/c)^(1/2), (𝔨_γ − 𝔨̃_γ)^(1/2)) is real, as 𝔨_γ − 𝔨̃_γ = κ′² b̂² e^(2ζ)/((c + κ′) Ω̂²) ≥ 0,
  and |v|² = 𝔨_γ.
- |D̂_(∂_γ)Ψ| ≤ v·x is the bound in the proof of lem:tl5-hfpi-dir (b). |∇̸Ψ|² = 𝔨_∥ x₃². So the left side is at most
  xᵀAx with A = β vvᵀ + λ𝔨_∥ e₃e₃ᵀ = UUᵀ.
- UᵀU has diagonal β𝔨_γ and λ𝔨_∥, off-diagonal (βλ𝔨_∥(𝔨_γ − 𝔨̃_γ))^(1/2), and determinant β𝔨_γ λ𝔨_∥ − βλ𝔨_∥(𝔨_γ −
  𝔨̃_γ) = βλ𝔨_∥𝔨̃_γ ≥ 0.
- Its larger eigenvalue is (tr + (tr² − 4 det)^(1/2))/2. Here tr² − 4 det = (β𝔨_γ − λ𝔨_∥)² + 4βλ(𝔨_γ − 𝔨̃_γ)𝔨_∥,
  which is eq:tl5-hfomega-kgp; the form with the square of a difference shows it real.
- The eigenvalue is at least the larger diagonal entry (Rayleigh). It is at most the trace, both eigenvalues being
  nonnegative. It equals the larger diagonal entry when the off-diagonal entry vanishes, at b̂ = 0.
- SCOPE-H's λ_top is the same number (P:530–533).

## 3. lem:tl5-hfomega-zero (P:65–120) and eq:tl5-hfomega-cs

**The setting.** The step is that of lem:tl5-hfa-zero in the form of lem:tl5-hfj-face (b), with 𝔨_γ in place of 𝔨₁:
- α = 𝔲₀^a + 4ℓ_γ and β = 𝔲₀⁻¹;
- the face term Σ_(|J|≤2) 𝔶_(|J|) ∫ 𝔳₀⁴R⁻³(α|Ψ_(JB)|² + β|D̂_(∂_γ)Ψ_(JB)|²), with J running over the rotation words.

The first two entries of each minimum are the integrands of C_S^(f,j)(p)² and C_S^(h,j)(p)² with 𝔨_γ. I compared
them with lem:tl5-hfj-face (b) (87:9161–9162) and eq:tl5-hfa-cs (87:8913–8917).

**The third way (f).** All the words of a family have one length, so the three classes are disjoint by length.
- **The words JB with |J| = 2** keep only β|D̂_(∂_γ)Ψ|², at most β𝔨_γ P₁ (lem:tl5-hfpi-dir (b)), and β𝔨_γ ≤ 𝔨_(1,θ).
- **A word W = J′B with |J′| ≤ 1**:
  - It receives from the six K_ab W, each with 𝔶_(|J|) μ^(|B|+2) ≤ μ μ^(|W|), as in the second way. By (a) the six
    parts are at most μ^(|W|)(λ_θ|∇̸Ψ_W|² + z_θ P₀).
  - Its own part has the weight 𝔶_(|J′|) μ^(|B|+2) ≤ μ^(|W|).
  - Together, by (c), they are at most 𝔨_(γ∥)(β, λ_θ) P₁ + z_θ P₀ ≤ 𝔨_(1,θ)(P₁ + P₀).
- **The word B′ of B = ZB′ ∈ 𝔚**:
  - It receives from at most one word for each of the seven Z ∈ Γ, each with 𝔶₀ μ^(|B|+2) ≤ μ μ^(|B′|), and has no own
    part in this step.
  - By (b) it carries at most 𝔨_(f,θ)(P₁ + P₀). 𝔨_(f,θ) is μα times the bracket of (b), as written.
- **The common bound.** P₁ + P₀ = e_o + κ′e_i (lem:tl5-hfa-face (c)), so every word carries at most max(𝔨_(1,θ),
  𝔨_(f,θ)).

**The choice.** At each point the step takes, for all the classes at once, the way and the θ for which the largest
coefficient is least, with a fixed order breaking ties. The functions are continuous and there are finitely many
candidates, so each set of use is Borel. The integrand is the pointwise minimum of the three entries, and its supremum
is at most that of each entry. So C_S^(f,Ω) ≤ C_S^(f,j), with equality when Θ_Ω is empty ("the last entry … omitted").

**The word h.** J runs over the rotation words only, so only the six rotations hand down. The coefficients are these:
- |J| = 2 carries β𝔨_γ;
- |J| = 1 carries 𝔨_(1,θ), with 𝔶₁μ² ≤ μ^(|J|);
- h itself carries 𝔨_(γ∥)(𝔶₀^hμ²β, λ_θ) on the P₁ side and 𝔶₀^hμ²α𝔨₀^j + z_θ on the P₀ side, its own parts having the
  weight 𝔶₀^hμ², which is 𝔨_(h,θ).
The second entry of C_S^(h,Ω) is the old one, 6μ𝔷²𝔨₂^jα + 𝔶₀^hμ² max(α𝔨₀^j, β𝔨_γ) included. C_(0,0)^h and the parts
with η₀ are untouched.

## 4. lem:tl5-hfomega-transport (P:122–143) and lem:tl5-hfomega-fam (P:145–198)

### The transport

The products live in the setting of lem:tl5-hfu-face, whose forms (lem:tl5-hft-face (c)) have constant coefficients.
So (d/dv)|A|₀² = 2⟨A, ℒ_(∂_γ)A⟩₀ with no ℓ_γ term, and there is **no ℓ_γ** in either pair. This is right:
lem:tl5-hfpi-transport's 4ℓ_γ (6ℓ_γ for r = 3) comes from the forms of lem:tl5-hfj-forms, which are not used here.

**The two pairs.** Both use |ℒ_(∂_γ)A| ≤ |D̂_(∂_γ)A| + r|D̂∂_γ||A|.
- **The first pair** uses 2⟨A, ℒA⟩₀ ≤ 𝔲|A|₀² + 𝔲⁻¹|ℒA|₀², |·|₀ ≤ 𝔳₀^r|·| and (x + y)² ≤ 2x² + 2y². That gives
  𝔳₀^(2r)((𝔲 + 2r²𝔲⁻¹|D̂∂_γ|²)|A|² + 2𝔲⁻¹|D̂_(∂_γ)A|²).
- **The second pair** uses the Cauchy–Schwarz inequality of the forms and then 2|A||D̂_(∂_γ)A| ≤ 𝔲|A|² +
  𝔲⁻¹|D̂_(∂_γ)A|². That gives (𝔲 + 2r|D̂∂_γ|, 𝔲⁻¹).

**The integral.** The integration over S³ and v, with dω dv′ = R⁻³ dμ dτ₂/(1 − κκ′), keeps the coefficients under the
integral. The term on S_t is as in lem:tl5-hf4-face (a).

**The first pair at most lem:tl5-hfe-face (c).** With |D̂_(∂_γ)A| ≤ |∂_γ||D̂A| at each point of Σ ⊂ Σ₁(t, v*), the
first pair's integrand is at most 𝔱_(r,0)(t; 𝔲)|A|² + 𝔱_(r,1)(t; 𝔲)|D̂A|². Those are suprema over Σ₁(t, v*) of the same
coefficients. So the right side is at most that of the second inequality of eq:tl5-hfu-face in the form of
lem:tl5-hfe-face (c). The claim is made for the first pair only, which is all that is true: the second pair has no
counterpart there.

### The family

**(a), route B.**
- The leading term k₁^D(Σ_Z|D̂Ψ_(ZC)|²)^(1/2) has a norm over 𝔙 of at most k₁^D 𝒟_g, the words ZC being distinct with
  𝔬_C² ≤ μ^(|ZC|).
- The nonlinear part uses X^Θ of lem:tl5-hftheta-rec, and 2𝒥_g + X^Θ = (k₁^D𝒟_g + (k₁^(j,μ,p) − k₁^D + 2)𝒥_g)/(1 −
  𝔵^ψ). Its norm over 𝔙 is n^(1/2) times the bound.
- The parts with P add up to w_C P, as w_C ≥ 1.
- With 𝒟_g ≤ 𝒥_g the right side is 𝔩(𝔙)𝒥_g + P_𝔙 in its form with index Θ, as 𝔩_D^Ω + 𝔩_J^Ω = 𝔩(𝔙) term by term.

**(b), with 𝒟_γ(𝔙).**
- |H(q)| ≤ 𝔰(q) ≤ 𝔰₁ pointwise, so lem:tl5-hfpi-column (b) applies to Ψ_C at q.
- The middle term (1 − 𝔰₁)𝔵^ψ(2𝒥_g + X^Θ) + 𝔰₁X^Θ is exactly (𝔵^Π k₁^D 𝒟_g + (𝔵^Π(k₁^(j,μ,p) − k₁^D) +
  2𝔵^ψ)𝒥_g)/(1 − 𝔵^ψ), with 𝔵^Π = 𝔵^ψ + 𝔰₁(1 − 𝔵^ψ), as the text says:
  - with S := 2𝒥_g + X^Θ it is (1 − 𝔰₁)𝔵^ψ S + 𝔰₁(S − 2𝒥_g) = 𝔵^Π S − 2𝔰₁𝒥_g;
  - in the coefficient of 𝒥_g, times (1 − 𝔵^ψ), 2𝔵^Π − 2𝔰₁(1 − 𝔵^ψ) = 2𝔵^ψ.
- The parts with P add to ((1 − 𝔰₁)(1 − 𝔵^z) + (1 − 𝔰₁)𝔵^z + 𝔰₁)w_C P = w_C P exactly.
- The terms with 𝔷_Z and |Ψ_C| use 𝔬_C² ≤ μμ^(|C|), which gives μ^(1/2)(𝔨_𝒳𝔷′ + |∂_γ|𝔯_♯)𝒥_g. The couplings give
  ∂_γ^1 𝔞_𝔄(𝔙)𝒥_g.
- For 𝔙₂, the 49 words of length two with 𝔬_C² = μ³ and w_C² = ν^(−3), Σ𝔬_C²w_C² = 49(μ/ν)³. That gives the
  7(μ/ν)^(3/2) of 𝔜′_(o,t).

**(c).**
- lem:tl5-hfj-face (a) with (0, 1, 0) and (1, 1, 0) gives the bounds with 𝔨₂′ and 𝔨₂^j.
- lem:tl5-hfpi-column (c) with Φ_Z = Ψ_(ZC), and P₁ ≤ e_o + κ′e_i (lem:tl5-hfpi-dir (b)), gives 𝒟_γ(𝔙)² ≤ 𝔨_dir(1 −
  κκ′)ε_g. The words ZC are distinct, of length at most N.

## 5. lem:tl5-hfomega-mixed (P:200–274) and the central question

**The options.**
- **What an option is.** A weight 𝔲 ∈ U_Ω with one of the two pairs of the transport for r = 3; ∘ is the old bound.
- **A choice.** It assigns an option to each t on Borel sets. There are finitely many options. Each [·]_t is a supremum
  over the nested faces Σ₁(t, v*), so it is monotone in t and Borel. So t ↦ 𝔜_(o_t,t) and t ↦ 𝔜′_(o_t,t) are Borel, and
  S_M^Ω and 𝔯_M^Ω are defined.
- **Admissibility** (𝔜_(o_t,t) ≤ 𝔜_(∘,t) and 𝔜′_(o_t,t) ≤ 𝔜′_(∘,t) for every t) is defined, and it is used only in (b).
- **𝔜_(∘,t) = 𝔜^l_(1,t)[𝔨₂]_t^(1/2).** This follows from the old bound μ^(3/2)Y₁ ≤ 𝔜^l_(1,t)𝔍_g + … together with
  𝔍_g ≤ [𝔨₂]_t^(1/2) Y (eq:tl5-hfg-mixed).

**(a), factor by factor.**
- **μ²X₁.**
  - The words JB of the step are distinct with 𝔶_(|J|)μ⁴ ≤ μ^(|JB|), which gives 𝒟_g.
  - The remainders R′_(J,B) give ϖ₁^(1/2)𝒥_g, as in lem:tl5-hfu-mixed.
  - fam (c) and ‖gε_Σ^(1/2)‖_Σ ≤ [g]_t Y then give 𝔛^Ω_(1,t)Y.
- **μ²X₂.** fam (a) for 𝔙_Γ, the remainders and the old part with ϱ (𝔛′^u_(2,t)) give the bound.
- **μ^(3/2)Y₁, for each option o.**
  - eq:tl5-hfomega-transport is applied with r = 3 to A = D̂Ψ_B over the 49 words of length two.
  - D̂_(∂_γ)D̂Ψ_B = D̂²Ψ_B(∂_γ, ·), the first slot being the outer derivative.
  - μ³Σ|D̂Ψ_B|² ≤ μ𝒟_g² ≤ μ𝔨₂′ε_Σ.
  - fam (b) and (c) give the column bound L ε_Σ^(1/2) + 7(μ/ν)^(3/2)∂_γ^1 k₂^z ϱ/(1 − 𝔵^z).
  - (x² + (y + z)²)^(1/2) ≤ (x² + y²)^(1/2) + z, then Minkowski in L² of the face, then (x + y)^(1/2) ≤ x^(1/2) +
    y^(1/2), give 𝔜_(o,t)Y + 𝔜′_(o,t)ϱ + 𝔜″^u_(1,t)η₀.
  - The part with ϱ, with e^(−φ) ≤ 1 and Σ ⊂ Σ₁(t, v*), is 𝔜′_(o,t) with ς_t of def:tl5-hfu-constants (87:7142).
- **μ^(3/2)Y₂.**
  - Each pair with r = 2, through lem:tl5-hfj-face (a) with (c₀, 0, c₁) and 𝔨_γ, gives max(c₀𝔨₀^j, c₁𝔨_γ). The 343
    words of length three have μ³ = μ^(|B|).
  - The old bound is one more entry, so the least of the bounds holds.

**(b).**
- 𝔨₂′ ≤ 𝔨₂^j ≤ 𝔨₂^a ≤ 𝔨₂, and the supremum of a sum is at most the sum of the suprema. That gives the three
  inequalities for every choice.
- S_M^Π and 𝔯_M^Π are S_M^u and 𝔯_M^u of eq:tl5-hfu-constants (87:7153–7156) with 𝔜^l in place of 𝔜^u, in the forms
  with index Π. Their integrands carry 𝔛^u[𝔨₂]_t^(1/2) and 𝔜^l[𝔨₂]_t^(1/2) in the places where those of S_M^Ω and
  𝔯_M^Ω carry 𝔛^Ω and 𝔜^Ω.
- So for an admissible choice the comparison is term by term, w_t, 𝔠^Mq₁ and 𝔠^Mq₂ being nonnegative.
- The equality case is right, given the convention of n1 for an empty U_Ω.

**The central question.** Does thm:tl5-hfomega4 hold for every choice, and does any step use 𝔜′ ≤ old?
- **It holds for every choice.** The proof's "products" step (P:317–322) applies (a) on each face Σ₁(t, b′) with the
  option o_t. (a) holds for every option. The expansion then gives S_M^Ω Y_s³ + 𝔯_M^Ω Y_s² + ε_M^Ω Y_s with the
  constants of that choice.
- **No step uses 𝔜′_(o,t) ≤ 𝔜′^l_(1,t), or 𝔜_(o,t) ≤ 𝔜_(∘,t).** The rest of the proof uses only the values of the
  constants with index Ω: the closing, η_Ω > 0, 𝔰_*^Ω < 𝔰₁.
- **Admissibility enters only "If the choice of options is admissible, …"**, that is, the comparison with index Π and
  the implication of hypotheses.
- **The obstruction claim (P:488–498) is right.** An option fixes 𝔜 and 𝔜′ together, so a minimum on 𝔜 alone does not
  give a smaller 𝔯_M. The free runs show this happening (§7).

## 6. The definition, the theorems and the Remark

**def:tl5-hfomega-constants (P:276–291).**
- The constants with index Ω are those with index Π formed with C_S^(f,Ω) and C_S^(h,Ω) "wherever these enter".
- The sites named are C_P⁰, 𝔨_rec^p and 𝔐_p^(m) at def:tl5-hff-constants (87:7924–7930), "and every constant formed
  from these". This also covers the sites where a form of the recovery constant carries C_S^h or C_S^f directly:
  - 𝔨_rec^r at N = 4 (87:8636–8650, C_S^h at 87:8640);
  - 𝔨_rec^n(B) (87:8281) and 𝔨_rec^r(B) (87:8593) at N ≥ 6.
- Each of those replaces a form of 𝔨_rec^p, and the definition lists the 𝔨_rec(B). 𝔨_rec^k is declared a form of
  𝔨_rec^p (87:8137).
- At every one of these sites the zeroth-order constants enter with nonnegative coefficients, through maxima, minima,
  sums, products, integrals and suprema. I read each site.
- **Route (𝔰)** at N = 4: thm:tl5-hfomega4 names route (𝔰) among the data of thm:tl5-hfpi4, as that theorem does.
- 𝔯_M^Ω replaces 𝔯_M^Π, and ε_M^Ω := ε_M^Π. At N ≥ 6, S_M^Ω = ε_M^Ω = 0. η_Ω, A_Ω, B_Ω and Y_Ω are formed as the
  index Π ones are.

**thm:tl5-hfomega4 (P:293–332).**
- The proof is that of thm:tl5-hfpi4 with two changes, and both are complete.
  - The zeroth-order steps are taken from lem:tl5-hfomega-zero at every place where the proof, through those it
    repeats, takes lem:tl5-hff-zero with C_S^(f,j) and C_S^(h,j).
  - The products are taken from lem:tl5-hfomega-mixed (a) on the faces Σ₁(t, b′), b′ ≤ s. Y_s satisfies the hypothesis
    on Y by its definition. 𝔰 ≤ 𝔰₁ there comes from Step 1, as the column of fam (b) requires.
- No other step uses S_M, 𝔯_M or ε_M. I checked this against the proofs of thm:tl5-hfpi4 and thm:tl5-hfu.
- **Monotonicity:**
  - every constant with index Π is nondecreasing in the zeroth-order constants (the sites above);
  - 𝔯^Π is nondecreasing in 𝔯_M^Π, and η in 𝔯 the other way;
  - A and B are nonincreasing in η and nondecreasing in ε, ε_M, S_F and S_M;
  - Y = 2A/(1 + (1 − 4AB)^(1/2)) is nondecreasing in A and in B;
  - 𝔰_*^Π[𝔜] is nondecreasing in 𝔜 and in the constants.
- **The Π hypotheses imply these for an admissible choice.**
  - η_Ω ≥ η_Π > 0.
  - 4A_ΩB_Ω ≤ 4A_ΠB_Π < 1, so Y_Ω is defined.
  - 𝔰_*^Ω ≤ 𝔰_*^Π < 𝔰₁.
  - (a) and (b) are the same.
  - ∘ at every t is admissible, and with Θ_Ω, U_Ω empty and the old 𝔛 factors taken it gives equality.

**thm:tl5-hfomega (P:334–350).** It is the same with no products, at either route and for each option of
def:tl5-hft-constants. Containment holds for every Θ_Ω, which is right since there is no choice at N ≥ 6.

**Both levels** are kept, with the routes, the options, the υ ranges and the free 𝔰₁ of sec:tl5-hfpi.

**rem:tl5-hfomega-what (P:352–388).**
- **Its account of what changes is exact.**
  - "the third costs nothing where it does not gain" is right: the minimum is pointwise.
  - "one way serves all of them at a point" is the proof's Borel choice.
  - Y₁ and Y₂ are as in §5.
  - "thm:tl5-hfomega4 holds for every choice; … the containment needs both at most those of ∘, which is the
    admissibility" is the central answer of §5.
  - The aside on the remainders of X₁ (𝔨₀^j could replace 𝔨₂^j) is correctly marked "not done here".
- **The carry-over of lem:tl5-hfxi-theta (87:10281–10330, parts (a)–(g)).**
  - **(a) is proved by the Remark's reasons.**
    - The zeroth-order constants with index Ω involve none of 𝔰₁, 𝔵^z, 𝔵^ψ, 𝔵^ψ_q.
    - In the products these enter through the four 𝔩's and ς_t (87:7142, [k₂^z]_t(1 − 𝔵^z)⁻¹(area)^(1/2)), in the forms
      in which they enter 𝔩(𝔙), 𝔩_D^Π(𝔚) and 𝔩_J^Π(𝔚).
    - 𝔵^Π is formed with 𝔵^(ψ,Ξ), and the proof of fam holds with the Ξ numbers, as that of lem:tl5-hfpi-words does.
  - **(c) is proved by the same reasons.**
    - 𝔵^Π = 1 − (1 − 𝔵^ψ)(1 − 𝔰₁) is nondecreasing in both 𝔰₁ and 𝔵^ψ.
    - The factors (1 − 𝔰₁)⁻¹ and (1 − 𝔵^ψ)⁻¹ increase, and ς_t does too through 𝔵^z.
    - A minimum of nondecreasing numbers is nondecreasing.
    - s_Π is replaced as in rem:tl5-hfpi-what.
  - **(b) and (e)–(g)** carry as for Π: they do not concern the constants that change.
  - **(d) does not carry for every choice (m1).**
    - (d) says that each constant formed as in (a) is at most the one with index ψ it replaces, η ≥ η_ψ, and so on, so
      that the hypotheses of lem:tl5-hfxi-thresholds (a) imply those of (a).
    - For index Π, (d) holds as rem:tl5-hfpi-what carries it over. For index Ω it needs, in addition, Ω ≤ Π with the
      constants formed as in (a), and at N = 4 that is the admissibility of the choice for those constants.
    - For a choice that is not admissible, 𝔯_M^Ω can exceed 𝔯_M^Π: 𝔜′_(o,t) grows like 𝔲^(−1/2) as the weight falls,
      and U_Ω is any finite set of positive functions. The writer's free runs (§7) take weights about an order below
      𝔲_M, with the part with ϱ above the old one in the evaluator's form (P:663–666). So η_Ω < η_ψ is possible, and (d)
      fails.
    - The Remark's blanket "lem:tl5-hfxi-theta holds … with the constants with index Ω" therefore asserts (d) where it
      is false.
    - At N ≥ 6 there is no choice, and (d) holds.

## 7. The Comparison

**Records reproduced.** Every figure below was read again from the records under scratchpad/pgrd25/ (levelV_*_ZC,
_ZSY, _ZSC, base/*_w5s) and scratchpad/scopeh/. I started no run.

- **Level six (ZC)** −26.501 / −24.386 / −35.679 / −30.957, gains +0.2091 / +0.1337 / +0.0648 / +0.0290. These are
  SCOPE-H's Z figures, and seed 1 D_A is its ZC record (−26.50056) to every digit.
- **Level four, admissible (ZSY)** −20.297 / −19.305 / −27.033 / −23.916, gains +0.2478 / +0.1702 / +0.1166 / +0.0357.
- **Level four, free (ZSC)** −20.161 / −19.171, gains +0.3837 / +0.3038.
- **Also reproduced:**
  - the targets f/10 and ϱ/10 of all three blocks, and which of them binds;
  - S_F, S_M and their sum before and after;
  - the closing and 𝔰_* distances;
  - the optimum moves (x, 𝔰₁, ϑ₁, ϑ₂, 𝔰_♭, the split, θ);
  - the falls of C_P⁰ and of a_CSh_sup, and the leads of 𝔐^(2), 𝔨_rec and C₁ afterwards;
  - the factor quantiles at x = 0.05;
  - the weights 768–1075 / 464–649 / 2488–5760 / 1503–3481 (free 87–121 / 52–87);
  - the old-S_M figures −20.480 / −19.455 / −27.158 / unchanged.
- **Three figures differ (n2):**
  - log₁₀ S_F seed 1 D_A at the optimum is 14.27242 (rule entry [28][1]), so 14.272, not 14.273;
  - Z1's share in seed 1 D_A is 20.5444 − 20.4798 = 0.0646 (the old-S_M figure of the writer's NOTES.md:61, printed
    −20.480), so 0.065, not 0.064;
  - "C₁ and the entry do not move where the optimum does not" holds for C₁, but the entry 𝔐^(2), which carries C_S^h
    and C_S^f through 𝔐_p^(m), falls by 0.0013–0.0018 in the three unmoved cases.

**SCOPE-H with the switch off.** The copy levelJ.py (md5 f8fc0999) differs from levelJ_54f24f8c.py in 17 lines:
- the tracking of the chosen form bF_;
- YCON_ and Y1po_;
- ypn_;
- the one line `if YCON_: o_ = np.where(ypn_ <= Y1po_, o_, np.inf)` in the option loop (levelJ.py:1745–1770);
- the diagnostics at x == XD;
- SH_YCON in the environment record.
With SH_YCON unset every new line is inert or diagnostic. Seed 1 D_A free is SCOPE-H's ZSC record in all 4,958 common
numeric leaves, as P:658–659 states, and seed 2 matches ZS up to 3 × 10⁻⁵ for the c_* reason given.

**What SH_YCON admits.**
- ypn_ = 7·sqrt(max(vr·2·G2)/u)·sig is the evaluator's part with ϱ at weight u, and Y1po_ is the old one. ypn_ depends
  on u only and decreases in it. So the switch admits exactly the options whose part with ϱ is at most the old one in
  the evaluator's form, which is where u ≥ 𝔲_M.
- It uses the factor 2 for both pair forms. That is conservative for the second pair, whose c₁ is 𝔲⁻¹.
- The evaluator then keeps the new option only where its 𝔜 is below the old one (tk_).
- The diagnostics read −0.005 / −0.021 / −0.005 / 0 in the evaluator's form for the admissible runs, as stated. In the
  text's form they read −0.306 / −0.322 / −0.306 / −0.301; the last is exactly log₁₀ ½. For the free runs they read
  +0.495 / +0.516, and +0.194 / +0.215 in the text's form. All agree with P:663–665 and P:688–691.

**Is "admissible" admissible?** The text's condition has two halves.
- **The half with ϱ holds.** On a face where the evaluator admits an option, 𝔲 ≥ 𝔲_M, and the text's 𝔜′_(o,t) ≤
  𝔜′^l_(1,t) follows directly: c₁ ≤ 2𝔲⁻¹ ≤ 2𝔲_M⁻¹ and ∂_γ^1 ≤ |∂_γ| under the same supremum.
- **The reason P:617–618 gives is not a reason.** It says "as both evaluator forms bound the text's in the same way".
  Two upper bounds being ordered does not order what they bound (n3).
- **The half on 𝔜 is not certified**, as P:618–619 and P:709–713 say. The evaluator compares its own two upper bounds.
- **Whether it matters.** It matters only for the label. thm:tl5-hfomega4 holds for every choice. The figures are its
  figures at the option the evaluator takes, since the evaluator's 𝔜 bounds the text's for that option. Only the claim
  that this choice is contained by thm:tl5-hfpi4 is not shown. The writer discloses it. The fixed copy says in the
  bullet what "admissible" means for these runs.

**The evaluator bounds the text's constants from above.** I deduced each of the following from levelJ.py:
- SD_KDIR is found by bisection on the joint constant;
- dgam has |∂_γ| ≤ dgam ≤ √2|∂_γ| and √2∂_γ^1 ≤ dgam;
- the global d² = 6 max|D̂Z|² bounds d_K² pointwise;
- HMAX = min(c_*κ/2, …) ≥ 𝔰₁ in every run (seed 1 D* exactly at the cap, 1.73554 × 10⁻⁴);
- separate suprema of p1 and p2 bound the supremum of the sum;
- the part with ϱ, 2dgam²/u, is at least c₁(∂_γ^1)²;
- the transport forms with ℓ_γ = P21LG = 0 are the text's.

**"Every supremum at one point."** It is stated as an assumption with its consequences: the gains are figures of these
runs, not bounds at other choices. That is acceptable.

**Sites (n4).** P:467 says C_S^(f,j) and C_S^(h,j) enter the constants with index Π "only at the sites of
def:tl5-hff-constants". They also enter directly at 87:8640, 8281 and 8593 (§6). The chapter's definition is right as
written; the note is incomplete.

## 8. Form

- **Symbols.** No new symbol occurs in chapter 87 (grep), and no label has the prefix tl5-hfomega. The near-clashes
  P:507–513 lists are acceptable:
  - Ω̂ beside the index Ω and the Casimir Ω (87:5969–7039);
  - ∘ beside composition, last used at 87:3512;
  - c₀ beside the proof-local c₀ of 87:1688–2891;
  - z_θ beside z;
  - λ_θ beside the wavelength λ;
  - P_𝔙 beside P and Q.
  One more is not listed and is also acceptable: "option" in lem:tl5-hfomega-mixed beside "each option of
  def:tl5-hft-constants" in the proof of thm:tl5-hfomega. They are at different levels, and the second is named by its
  label.
- **Lengths.**
  - The section's lines are at most 120 raw and 120 resolved, and the paper's longest resolved line is 121.
  - The pointer line is 112 raw and 95 resolved.
  - In the notes, only the TSV rows exceed 121, as in every earlier file.
- **Labels.** There are 18, lowercase ASCII, each defined once, with the prefix tl5-hfomega.
- **Wrapped starts.** No line of P:1–388 begins with a forbidden start.
- **Patterns.**
  - No file name, code or AI language appears in the chapter text.
  - The pattern \bI\b hits only the multi-index I of Σ_(|I|≤4) (P:203, 204, 319).
- **Placement.** The pointer line is item 2 as stated. Item 3's counts are those of §1. Items 4 and 5 omit
  def:tl5-hfpi-constants (n5). Item 5 names the parts of lem:tl5-hfxi-theta that the Remark uses, which after m1
  include (d).
- **Crosswalk rows.** There are 18, one per label. Each @PENDING:n is the label's line, and the type and summary are
  right. After m1 the Remark's row should name (d) at N = 4.

## 9. Findings

**m1 (minor), P:380–388, rem:tl5-hfomega-what: the carry-over of lem:tl5-hfxi-theta.**
- **The text.** "[[lem:tl5-hfxi-theta]] holds for [[thm:tl5-hfomega4]] and [[thm:tl5-hfomega]] with the constants with
  index Ω in place of those with index Π, Θ_Ω, U_Ω and the choice of options being fixed …; and (c) holds with s_Π
  replaced as in [[rem:tl5-hfpi-what]]."
- **Why.**
  - The blanket carry-over includes part (d) (87:10309–10313), the comparison with index ψ. It is stated in every case,
    as is the matching notes line P:584–589 and the crosswalk row of the Remark.
  - At N = 4 that comparison passes through Ω ≤ Π. Ω ≤ Π holds for a choice admissible with the constants formed as in
    (a), and not otherwise.
  - 𝔜′_(o,t) grows like 𝔲^(−1/2) as the weight falls, so a choice that is not admissible can have 𝔯_M^Ω > 𝔯_M^Π. The
    writer's free choice of §7 is reported as one (P:663–666).
  - (a) and (c) are proved by the Remark's reasons, and (b) and (e)–(g) carry as for Π.
- **Fix (applied).**
  - The Remark now ends its carry-over "; (c) holds with s_Π replaced as in [[rem:tl5-hfpi-what]]; and at level four (d)
    holds for a choice of options that is admissible with 𝔜_(o,t), 𝔜′_(o,t) and those of ∘ formed as in (a), ∘ at every
    t among them, its comparison with index ψ passing through the constants with index Π." This adds one line.
  - The notes line P:588–589, Placement item 5 (P:446) and the crosswalk row say the same.

**n1 (nit), P:214, lem:tl5-hfomega-mixed: 𝔜^Ω_(2,t) when U_Ω is empty.**
- **The text.** "the inner minimum over the 𝔲 ∈ U_Ω and the pairs … with r = 2 and this 𝔲".
- **Why.** With U_Ω empty the inner minimum is over the empty set. The equality case of (b) and of thm:tl5-hfomega4 needs
  it to be absent. lem:tl5-hfomega-zero says so for Θ_Ω ("omitted when Θ_Ω is empty"); here it is unsaid.
- **Fix (applied).** "… with r = 2 and this 𝔲, omitted when U_Ω is empty, and …". The five lines are rewrapped, and the
  count is unchanged.

**n2 (nit), P:636–645, Comparison §3: two roundings and one sentence.**
- **The text.**
  - "log₁₀ S_F falls 14.466 → 14.273";
  - "Z1 accounts for 0.064 / 0.020";
  - "C₁ and the entry do not move where the optimum does not".
- **Why.** The record gives 14.27242, and 20.5444 − 20.4798 = 0.0646. The entry 𝔐^(2), which carries C_S^h and C_S^f
  through 𝔐_p^(m), falls by 0.0013–0.0018 where the optimum does not move.
- **Fix (applied).**
  - 14.272;
  - 0.065;
  - "where the optimum does not move, C₁ does not, and the entry, which carries C_S^h and C_S^f through 𝔐_p^(m), falls
    by 0.0013–0.0018."

**n3 (nit), P:616–620, Comparison §3: the SH_YCON bullet.**
- **The text.** "as both evaluator forms bound the text's in the same way, the text's 𝔜′_(o,t) ≤ 𝔜′^l_(1,t) then holds".
- **Why.**
  - Two upper bounds being ordered does not order what they bound.
  - The conclusion is true, for a direct reason: 𝔲 ≥ 𝔲_M gives c₁ ≤ 2𝔲⁻¹ ≤ 2𝔲_M⁻¹, and ∂_γ^1 ≤ |∂_γ|.
  - The bullet also leaves implicit that "admissible" below means admissible in the evaluator's forms. P:709–713 says
    so later.
- **Fix (applied).**
  - "𝔲 ≥ 𝔲_M gives the text's 𝔜′_(o,t) ≤ 𝔜′^l_(1,t) there, as c₁ ≤ 2𝔲⁻¹ ≤ 2𝔲_M⁻¹ and ∂_γ^1 ≤ |∂_γ|, …";
  - and, at the bullet's end, 'so "admissible" below, for these runs, means admissible in the evaluator's forms, which
    certifies the text's condition on the part with ϱ and not that on 𝔜;'.

**n4 (nit), P:464–471, Comparison, Containment: the sites of C_S^j.**
- **The text.** "C_S^(f,j) and C_S^(h,j) enter the constants with index Π … only at the sites of def:tl5-hff-constants".
- **Why.** They also enter directly, with nonnegative coefficients:
  - 𝔨_rec^r at N = 4 (87:8640);
  - 𝔨_rec^n(B) (87:8281) and 𝔨_rec^r(B) (87:8593) at N ≥ 6.
  The chapter's definition reaches these by "wherever these enter" and its list of the 𝔨_rec(B), so the text is right;
  the note is not.
- **Fix (applied).**
  - "only at the sites" becomes "at the sites";
  - added: "and directly, with nonnegative coefficients, in 𝔨_rec^r at N = 4 and in 𝔨_rec^n(B) and 𝔨_rec^r(B) at N ≥ 6
    (87:8640, 8281, 8593), which replace forms of 𝔨_rec^p and which the definition reaches by "wherever these enter"
    (it names the 𝔨_rec(B))".

**n5 (nit), P:428–432 and P:434–442, Placement items 4 and 5: the list of labels.**
- **The text.** Item 4: "uses lem:tl5-hfpi-dir, eq:tl5-hfpi-dir, lem:tl5-hfpi-column, lem:tl5-hfpi-words and
  lem:tl5-hfpi-transport by label"; item 5 lists the other labels the section uses.
- **Why.** def:tl5-hfpi-constants is cited at P:277 and is in neither list. The lists are what decides a re-basing
  ("If such a section changes a statement this one uses by label, the section is re-based on it"). It is in Section
  57.40, so the place stands.
- **Fix (applied).** Item 4: "lem:tl5-hfpi-words, lem:tl5-hfpi-transport and def:tl5-hfpi-constants by label". The
  paragraph is rewrapped, and its count is unchanged.

**Not graded.**
- 𝔲_M is not named among thm:tl5-hfomega4's data. It is not needed there: admissibility is stated through 𝔜′^l_(1,t),
  as thm:tl5-hfpi4 does.
- The near-clash of the two kinds of "option" is noted in §8.

## 10. The fixed copy

/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpgrd25/P-GRD25.fixed.md,
md5 c691556a695066a8c0ba9c172a0790cc, 748 lines. It was made by
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpgrd25/tools/fix25.py,
whose replacements are applied bottom-up. Each is exact within a stated line range and asserted to occur once. Each
block is rewrapped greedily at 120 with its own indentation.
- **Chapter text.**
  - P:214–218 are rewrapped with the count unchanged (n1).
  - P:386–388 become P:386–389 (m1).
  - The chapter text is now P:1–389, and no label moves, so the crosswalk's @PENDING numbers stand.
  - Merged, the chapter has 11,410 lines, md5 b6e4459e25082e3e641782b4d72aae68. The section is again Section 57.41, at
    87:11022–11410, 389 lines, with the same 18 numbers.
- **Notes.** The file grows by seven lines:
  - Placement: the base line, item 3's counts for the fixed copy, item 4's def:tl5-hfpi-constants (n5) and item 5's
    (a), (c) and (d);
  - Comparison: n4, m1's notes line, n3 and n2;
  - the Remark's crosswalk row (m1).
- **Tested** on a fresh scratch tree of 59f4c703 with the fixed copy merged:
  - `python3 lint.py --chapters`: 62 files, 5,482 labels, 0 hits;
  - `python3 assemble.py --check`: 0 problems;
  - the in-memory assembled lint: `[] 0`;
  - numbers: 0 of the 5,464 change, and the 18 added are as before;
  - lengths: the section at most 120 raw and resolved;
  - no forbidden starts, and the rows are unchanged but for the Remark's.
- **What I did and did not touch.**
  - The repository was not touched, and nothing was committed. Its HEAD is still 59f4c703, and git status is clean.
  - I started no run of the writer's program, and I read its records only (scratchpad/pgrd25/ and scratchpad/scopeh/).
  - scratchpad/bsolv/, scratchpad/prodprep/, rig4l/, rig5w/ and the running processes were not touched.
  - My computations (the record readers and the checks) ran one at a time, at nice 19, under the autogroup setting.

## Verdict

**CONFIRMED WITH THE FIXED COPY.** 0 Major, 1 minor, 5 nits, all applied in the fixed copy (md5
c691556a695066a8c0ba9c172a0790cc) and checked.
- **The zeroth-order step through the leaves is proved.**
  - The rotations' derivatives along the leaf take one eigenvalue λ̄_M.
  - T takes 1 + c/κ′ on the parts of P₁ with w₊ and w₋.
  - The own part along ∂_γ and the received leaf part join at 𝔨_(γ∥), which is attained.
  - The way is chosen pointwise on Borel sets, so C_S^(f,Ω) ≤ C_S^(f,j) and C_S^(h,Ω) ≤ C_S^(h,j).
- **The products of level four are proved against the energy of the face, option by option.**
  - The transport keeps its coefficients under the integral and has no ℓ_γ.
  - The column of 𝔙₂ gives 7(μ/ν)^(3/2).
- **thm:tl5-hfomega4 holds for every choice of options.** No step uses an option's 𝔜′ ≤ old. Containment and the
  implication from thm:tl5-hfpi4 hold exactly for admissible choices. thm:tl5-hfomega contains thm:tl5-hfpi outright.
- **After m1, the Remark says exactly what is proved,** including the carry-over of lem:tl5-hfxi-theta. Its (d)
  at N = 4 is restricted to an admissible choice.
- **The gains are figures of the theorems at the runs' parameters.**
  - Every figure was reproduced from the records.
  - The evaluator bounds the text's constants from above.
  - The runs called admissible are admissible in the evaluator's forms. The part with ϱ is certified in the text's form;
    the part on 𝔜 is not, which affects only the containment label of those runs.
