# R-P-GRD20: an independent review of proofs/P-GRD20.md (sec:tl5-hfj)

**File reviewed.** research/warp-drive/paper/reader/proofs/P-GRD20.md at bbbcf103 (branch ccr-af9edcf6-9a60sz), md5
51a10cd50d832faee8614af74dc7defd, 498 lines. Its parts are:
- the chapter text, P:1–258, with P:259 blank (12 labels);
- the Placement, P:260–283;
- the Comparison, P:285–481;
- the crosswalk rows, P:483–498.

The writer's report is notes/reports/P-GRD20.md, with the drafts under scratchpad/reader/pgrd20/ and the spot checks
under scratchpad/p20n/. The previous reading, R-P-GRD19, gives the form of this one, and
notes/reports/P-GRD15-handoff.md gives the conventions it enforces.

**Base.** chapters/87-ten-l5.md, md5 d3990676bb2ec278ee0a47b7e33cd062, 8903 lines. The chapter and the crosswalk are the
same at 8d202f97, the base the Placement names, and at bbbcf103 (that commit adds only the proof and the report).
Citations below are P:n for the proof file and 87:n for the chapter.

**Verdict: CONFIRMED WITH THE FIXED COPY.** 0 Major, 1 minor, 10 nits.
- **lem:tl5-hfj-forms is right, at both ranks.**
  - On each leaf the form α(v)² du² + β(v)² dv² + ρ(v)² γ₀ has constant coefficients, so it is a form of
    lem:tl5-hft-leaf there. The leaf inequality is used once, on the leaf of p. Every other use of the form is a
    pointwise comparison at the point's own leaf, or the form of S_a in the terms on S_a. Nothing needs one form over the
    whole face, except lem:tl5-hfe-face (c) for S_M, which keeps its own forms.
  - The derivative is exact: with V commuting with ∂_γ, (d/dv)|B|₀² = 2⟨B, ℒ_(∂_γ)B⟩₀ − 2Σ_k(Σ_i c′_(k_i)/c_(k_i))
    B(e_k)². A form that decreases in v, towards p, costs at most 2rℓ_γ|B|₀², one ℓ_γ per covariant slot.
  - The cost is entered exactly where the proof puts it, in the coefficient of |B|²: 𝔲₁^a + 6ℓ_γ (rank three) and
    𝔲₀^a + 4ℓ_γ (symmetric 2-tensors).
- **The source of the gain is real.** λ(v)² h₀ with λ = e^(L(v_p−v)/6) is a legitimate family. It is C¹, and ℓ_γ =
  L/6, so the cost is L in the first-order integrands; 𝔴₀(p) does not change and 𝔳₀⁶ is divided by e^(L(v_p−v)). This
  is the exponential-weight identity of the transport, paid in full. Every supremum stays a supremum over the face. I
  checked this in the writer's program: the weight acts only on the first-order face suprema, the cost +L is in every
  first-order integrand that reaches a target, and the integrands that are weighted without the cost reach diagnostics
  only.
- lem:tl5-hfj-face and lem:tl5-hfj-conv are right. I derived eq:tl5-hfj-conv from the definitions of e_o and e_i; it
  rests on 2Ω̂²|D̂Ψ|² = P_o/c + P_i, which holds exactly. The pointwise choice of the pair is legitimate in every bound
  that uses it.
- The definition reaches every site, and both theorems hold with complete hypotheses.
- **Containment holds.** With constant forms, the same υ, 𝔲₀, 𝔲₁ and any 𝔫: ε^j = ε^a, η_j ≥ η_a, A_j ≤ A_a, B_j ≤
  B_a, Y_j ≤ Y_a and 𝔰_*^j ≤ 𝔰_*^a.
- **The minor finding.** m1: the runs choose the forms per constant, as G0u's program does. The theorems take one family
  per face for all the steps of one order, their parts with ϱ and η₀ included. Yet the Comparison calls the gains "the
  theorems' own constants at the parameters named".
- **The nits.**
  - Four in the chapter text: a clash of the local c with the multiplier c and its derivative c′, the parts with η₀
    missing from the opening's list, "the families" in two senses, and the scope of the Remark's lower bound.
  - Six in the Comparison: the records of the condition factor and the resolution of the upper figure, one figure taken
    from a run of all three changes, two optima at the ends of their grids, two G0u citations, two statements about the
    chapter in the scoping, and unmarked deductions.
- A tested fixed copy applies all eleven. No crosswalk line moves.

## 1. Mechanics

The scratch tree is `git archive bbbcf103` of paper/reader. The Placement is applied by my merge script
(scratchpad/reader/rpgrd20/tools/merge.py, adapted from rpgrd19). It reads item 2's old and new text from the proof file
itself, and checks that the old text occurs once and ends the chapter.

- **Placement.**
  - Item 2's two old lines occur once, at 87:8902–8903, and they are the last lines of the chapter.
  - The new pointer line has 118 characters, as stated, and 113 once its labels resolve ("Section 57.35", "Theorem
    57.279", "Theorem 57.280").
  - The section then goes after a blank line. "Line 8904, as changed by item 2" is right. The chapter becomes 9163
    lines, its lines 8906–9163 are P:1–258 byte for byte, and its lines 1–8903 are unchanged.
  - The pointer follows the pattern of the earlier pointers (87:8229, 87:8590).
- **Checks.**
  - `lint.py --chapters`: 62 files, 5394 labels, 0 hits.
  - `assemble.py --check`: labels 5394, 0 problems.
  - In-memory check: `[] 0`. I did not run plain `assemble.py`.
- **Numbering.**
  - 0 of the 5,382 existing printed numbers changes; 12 are added.
  - sec:tl5-hfj is Section 57.35. It holds Lemmas 57.275–57.277 (forms, face, conv), Definition 57.278, Theorems 57.279
    (thm:tl5-hfj4) and 57.280 (thm:tl5-hfj) and Remark 57.281, with displays (57.197)–(57.200). The report agrees.
- **Crosswalk.**
  - 12 of 12 rows give the line of their label: 1, 30, 68, 117, 127, 144, 162, 164, 170, 204, 211, 235.
  - Each row is indented by 4 spaces, has 4 tab-separated columns and is ASCII. The new labels are lowercase.
- **Format.**
  - The longest chapter-text line has 120 characters (P:15, and P:51), also with every label resolved.
  - Apart from the crosswalk rows, the notes are at most 121.
  - No wrapped chapter-text line starts with "+ ", "- ", "* ", "> ", "#", "=" or "|".
  - The chapter text names no file or program, and has no code and no AI language.
- **Sources.** The writer's sources (scratchpad/reader/pgrd20/src.md, rest.md, ptr.txt) and tools (wrap.py, pad.py,
  reflow.py, build.py) rebuild the file to md5 51a10cd5, and reflow.py is idempotent on rest.md. I made the fixed copy
  the same way (§9).
- **Numerical checks** (mine, nice 19, one at a time):
  - scratchpad/reader/rpgrd20/tools/spot20.py, output in rpgrd20/spot20.out;
  - the writer's records in scratchpad/p20n/, read only: its summary script summ20.py run over the levelV_*_w*.json
    records, the conversion lines of the run logs, and the diagnostic records p20_*.json. I started no run of the
    writer's program.
  They are cited below where they bear.

## 2. lem:tl5-hfj-forms (P:30–66) holds

**The setting.**
- The face is swept by γ_ω(v) = (a − κ′(v − 1/2), v, ω), 1/2 ≤ v ≤ v_p (87:4179). So v increases along the curves
  from S_a ⊂ N₀ to the leaf of p, ∂_γ v = 1, and κ′ is a constant. "Towards p" is the direction of increasing v. ✓
- At each point the form is α(v)² du² + β(v)² dv² + ρ(v)² γ₀. Its coefficients are constant on the leaf, so SO(4)
  preserves it there, which is what the proof of lem:tl5-hft-leaf needs (87:5785–5786). ✓

**(a), the leaf inequality.** It is applied once, on the leaf of p, with that leaf's numbers. C_(E,0)(𝔶) does not
depend on α, β, ρ (lem:tl5-hfd-leaf). |A(p)| ≤ 𝔴₀(p)^r |A(p)|₀ is taken with the form at p. ✓

**(a), the derivative.**
- X₁, X₂, X₃ are γ₀-orthonormal fields on S³, extended so that they have no components along ∂_u and ∂_v and do not
  depend on (u, v). So [∂_γ, V_k] = 0, as ∂_γ = ∂_v − κ′∂_u has constant coefficients, and (d/dv)B(V_(k₁), …, V_(k_r))
  = (ℒ_(∂_γ)B)(V_(k₁), …). ✓
- The fields V_k/c_k are h₀-orthonormal (c is the writer's name, ξ in the fixed copy: n1). |B|₀² = Σ_k Π_i
  c_(k_i)⁻² B(V_k)² is the norm of a covariant tensor, as every rank-r field of these steps is (D̂Ψ_B, the Ã_i, Ψ_B).
- (d/dv) Π_i c_(k_i)⁻² = −2(Σ_i c′_(k_i)/c_(k_i)) Π_i c_(k_i)⁻², and Π_i c_(k_i)⁻² B(V_k)² = B(e_k)². That gives the
  second display exactly. ✓
- Each −c′_k/c_k ≤ ℓ_γ, as ℓ_γ := max(0, −α′/α, −β′/β, −ρ′/ρ), and B(e_k)² ≥ 0. So the last term is at most
  2rℓ_γ|B|₀², one ℓ_γ per slot, whatever the signs of the other slots. A form that increases towards p costs nothing.
  Then 2rℓ_γ|B|₀² ≤ 2rℓ_γ 𝔳₀^(2r)|B|², with 𝔳₀ of the point's form. ✓
- The first term is route A of P-GRD19: 2⟨B, ℒB⟩₀ ≤ 2|B|₀|ℒB|₀ ≤ 2𝔳₀^(2r)|B||ℒB|, then |ℒ_(∂_γ)B| ≤ |∂_γ||D̂B| +
  r|D̂∂_γ||B| and 2xy ≤ 𝔲x² + 𝔲⁻¹y². ✓
- P-GRD19's ℓ with absolute values is a bound for ℓ_γ, as the Comparison says.

**(a), the integration.**
- g_J is C¹ on [1/2, v_p]: B = ℒ^J A is C¹ by the regularity of lem:tl5-hf-sobolev, α, β, ρ are C¹, and S³ is
  compact. So g_J′ = ∫_(S³) (d/dv)|B|₀² dω. ✓
- g_J(v_p) = g_J(1/2) + ∫ g_J′. The face measure is dω dv = R⁻³ dμ dτ₂/(1 − κκ′). g_J(1/2) ≤ sup_(S_a) 𝔳₀^(2r) ∫_(S_a)
  |ℒ^J A|² dω with the form of S_a. There is no Grönwall step: the right side holds |B|² on the face, not g_J. ✓
- **The regularity** (α, β, ρ positive and C¹ on [1/2, v_p]) is stated in the lemma. lem:tl5-hfj-face (b),
  def:tl5-hfj-constants and both theorems take their families "as in" it, so it is stated wherever it is needed. ✓

**(b).** r = 2 with |ℒ_(∂_γ)B| ≤ |D̂_(∂_γ)B| + 2|D̂∂_γ||B|, as in lem:tl5-hfa-face (b), and the cost is 4ℓ_γ = 2rℓ_γ. ✓
With constant numbers c′ = 0 and ℓ_γ = 0, and the proofs are those of lem:tl5-hfa-face (a), (b). ✓

**The family λ(v)² h₀** (the source of the gain).
- With h₀ a constant form and α = λα₀, β = λβ₀, ρ = λρ₀: α′/α = λ′/λ = −L/6 for λ = e^(L(v_p − v)/6). So ℓ_γ = L/6
  and 2rℓ_γ = L at rank three. ✓
- 𝔳₀ := sup|X|/|X|₀ is divided by λ and 𝔴₀ multiplied by it. As λ(v_p) = 1, 𝔴₀(p) is unchanged, and 𝔳₀⁶ under the
  supremum carries e^(−L(v_p − v)). It is the identity d/dv(λ^(−2r)f) = λ^(−2r)(f′ + 2rℓ_γ f) for f = |B|²_(h₀).
- So the weighting is a valid choice of the family in the lemma as stated, and its cost is paid in full.
- No supremum is replaced by a value at the leaf of p. The weight is 1 there and below 1 on the earlier leaves. The
  energy ℰ_g(p) that the supremum multiplies is the unweighted flux through the whole face.
- The terms on S_a fall as well, by λ(1/2)^(−2r). The writer keeps them as before, which is conservative.

**Tests** (tools/spot20.py; computed).
- 3,000 random cases of rank 1–3 (half of those of rank 2 symmetric), with c_k(v) = c_k⁰ e^(s_k v) of random signs and B
  affine in v.
  - The derivative formula agrees with central differences to 1.8 × 10⁻⁷.
  - The extra term never exceeds 2rℓ_γ|B|₀². The largest ratio is 1, reached when every slot decreases at the same rate.
- The weighted identity holds on a grid to 10⁻⁸ at L = 30. The weight on S_a is e^(−L(v_p − 1/2)).

## 3. lem:tl5-hfj-face (P:68–115) holds

**(a).**
- In the proof of lem:tl5-hfa-face (c), P₀ = 2Ω̂²(z̲ + κ′z)|Ψ|², so |Ψ|² = 𝔨₀^j P₀ exactly. The derivative part P₁,
  with 𝔨₂′ and 𝔨₁, is unchanged. ✓
- z and z̲ are the functions of def:tl5-hf-current at the point (87:3696), not bounds. 𝔨₀^j is a function on the face,
  used only under the suprema over the face, of C₁^j and of the C_S^j. So the pointwise use is consistent. The program
  forms it the same way, at each grid point.
- 𝔨₀^j ≤ 𝔨₀, strictly, as z > 0 and κ′ > 0. So 𝔨₂′ ≤ 𝔨₂^j ≤ 𝔨₂^a, and 6𝔨₀^j ≤ 7𝔨₂^j. ✓
- **Tests** (computed): 200,000 random points (c, κ′, Ω̂, z̲, z, b̂²e^(2ζ), the components and α, β, β′ over many
  decades, with zeros), with |D̂_(∂_γ)Ψ|² at its bound. The largest ratio to max(α𝔨₀^j, β𝔨₂′ + β′𝔨₁)(e_o + κ′e_i) is
  1 + 2 × 10⁻¹⁶.

**(b).**
- The proof of lem:tl5-hfa-c1 (a) uses f and W only as nonnegative continuous functions on the face. With the family,
  f = 𝔳₀⁶R⁻³(𝔲₁^a + 6ℓ_γ) and W = 𝔳₀⁶R⁻³𝔲₁⁻¹|∂_γ|² are such: 𝔳₀ is continuous, as α, β, ρ are, and ℓ_γ is too. ✓
- (a) enters only through 𝒟_g² ≤ (1 − κκ′)𝔨₂′ε_g and 𝒥_g² ≤ (1 − κκ′)𝔨₂^j ε_g. ✓
- V, S and the parts with η₀ come from the same application of the inequality, so they are formed with the same family:
  at p, on the face and on S_a. C_(1,ϱ)^j carries no 𝔨 and no |B|² coefficient, so it has no cost. ✓
- In lem:tl5-hfa-zero every occurrence of 𝔲₀^a is the coefficient of a |Ψ_W|² of the face form: in the first way, in
  6μ𝔷²𝔲₀^a and 7μ𝔷²𝔲₀^a of the second, and in the word h. So "𝔲₀^a + 4ℓ_γ in place of 𝔲₀^a" everywhere is right. ✓
- **At constant forms**, every integrand is nondecreasing in 𝔨₀ and 𝔨₂^a: max, min, and (μ^(1/2)𝔨₂′^(1/2) +
  ϖ′^(1/2)(𝔨₂^a)^(1/2))² with nonnegative coefficients. C_(1,ϱ)^j = C_(1,ϱ)^a, and the parts with η₀ are unchanged. ✓

## 4. lem:tl5-hfj-conv (P:117–142) holds

**My derivation.**
- By lem:tl5-hf-densities (87:3707), e_o = P_o + 2Ω̂²z̲|Ψ|² and e_i = P_i + 2Ω̂²z|Ψ|², with P_o = cΩ̂²(|w₊|² + |∇̸Ψ|²)
  and P_i = Ω̂²(|w₋|² + |∇̸Ψ|²).
- By eq:tl5-hf-coercive, |D̂Ψ|² = (|w₊|² + |w₋|²)/2 + |∇̸Ψ|². So 2Ω̂²|D̂Ψ|² = P_o/c + P_i, with equality. ✓
- 2Ω̂²|Ψ|² = 𝔫 · 2Ω̂²|Ψ|² + (1 − 𝔫) · 2Ω̂²|Ψ|², written through the two parts with the coefficients 𝔫/z̲ and (1 − 𝔫)/z.
  Each of the four terms is nonnegative, and each coefficient is at most 𝔨_o or 𝔨_i. With the weights μ^|C| this gives
  2Ω̂²𝒥_g² ≤ 𝔨_o e_o + 𝔨_i e_i, the weights of 𝒥_g (87:5050) and of e_o, e_i being the same. ✓
- At 𝔫 = 1 this is max(1/c, 1/z̲) e_o + e_i, already below (1/z̲ + 1/c) e_o + e_i. At 𝔨_o = A, 𝔨_i = 1 the factors are
  𝔣₂^o and 𝔣₂^i of lem:tl5-hfv-conv. ✓

**The Cauchy–Schwarz step.** √e_o + √c √e_i = 𝔨_o^(−1/2)(𝔨_o e_o)^(1/2) + (c/𝔨_i)^(1/2)(𝔨_i e_i)^(1/2) ≤ (1/𝔨_o +
c/𝔨_i)^(1/2)(𝔨_o e_o + 𝔨_i e_i)^(1/2), and 2Ω̂²𝒥_g ≤ √2 Ω̂ (𝔨_o e_o + 𝔨_i e_i)^(1/2). The product gives 𝔣^o e_o + 𝔣^i e_i
with the stated 𝔣^o, 𝔣^i. ✓

**The rule "where both are at most the old ones".**
- The choice depends only on the point (c, z, z̲, Ω̂, 𝔫), not on the fields. At every point one of two valid pairs is
  taken, so the second inequality holds pointwise. Mixing the entries of the two pairs would not be valid, and the
  rule does not mix them. ✓
- **Inside the bounds that use it.** In Step 2 the inequality is multiplied by the nonnegative μ^(−3/2) 𝔤_(𝒥,s) 𝔓 (or
  the 𝔎^D form of it, 87:7231–7237) and integrated over the bulk. Step 3 then foliates: the e_o part over the faces Σ₁,
  with the supremum of 𝔞_(o,s)e^(φ/2), and the e_i part over the faces Σ₂. A pointwise pair is exactly what this needs.
  The parts with ϱ and η₀ (𝔟_(o,s), 𝔟_(i,s), so 𝔯) are formed the same way. ✓
- The old 𝔣₂^i is already piecewise and discontinuous at c/z̲² + 1/z̲ = 2. So the new piecewise pair brings no new kind
  of function into the suprema and integrals.
- **The sites.** The conversion of the terms with 𝒥_g enters only 𝔞_(o,s), 𝔞_(i,s), 𝔟_(o,s) and 𝔟_(i,s): S_F through
  the products 𝔣₂^o𝔎^D and 𝔣₂^i𝔎^D, and 𝔯. It does not enter 𝔎 or 𝔎^D themselves, 𝔣₀ and 𝔣₁ (the 𝔮_H terms, kept),
  ε (the parts with ϱ go through 𝒮), the level-four products 𝔑^M_I (w_t, [𝔨₂]_t), or route (𝔯)'s 𝔯_ϱ^f (through
  𝒮). So the definition's sites are complete. At N ≥ 6, B_j = η_j⁻¹ S_F^j and the closing is
  eq:tl5-hfj-closing, consistently. ✓

**Tests** (computed): 200,000 random points with families of 1–5 fields and weights, over many decades, and 𝔫 random
with atoms at 0 and 1.
- The largest ratio of 2Ω̂²𝒥_g² to 𝔨_o e_o + 𝔨_i e_i is 1 − 10⁻⁹.
- The largest ratio of the left side of the second inequality to 𝔣₂^(o,j)e_o + 𝔣₂^(i,j)e_i is 1 − 10⁻⁹.
- The Remark's closed forms at 𝔫 = 0, z ≤ 1, and its two ratio bounds hold to 4 × 10⁻¹⁶.

## 5. The definition, the theorems, the containment, the opening and the Remark

**The sites.** Every replaced number reaches the sites the definition names, and the general clause covers the rest.
- **N = 4.** C₁^(υ,j), C₁^j and C_S^(h,j) reach 𝔨_rec^j. C_(1,ϱ)^j reaches 𝔨_rec^(ϱ,j). The parts with η₀ reach
  𝔨_rec^(0,j). Then C_P^v, C_(P,ϱ)^v, C_(P,0)^v, 𝔎, 𝔎_ϱ, 𝔎₀, 𝔎^D, S_F, 𝔯 and 𝔰_*.
- **N ≥ 6.** C₁^(υ,j)(ΓB), C₁^j({B}), C_S^(f,j), C_S^(h,j) and the C₁^j(𝔚_b) reach 𝔐_j^(m), and with C_P^(0,j) they reach
  C_(∞,μ)^(m), C_P^♮, 𝔎, 𝔎^D, S_F and 𝔰_*. Route (𝔯) carries C_P^(0,j) in 𝔯_ϱ^f and C_(P,0)⁰ in ε.
- **S_M.** S_M^u, 𝔯_M^u and ε_M^u (87:6980–6983) contain no replaced number, so S_M^j = S_M^a and ε_M^j = ε_M^a at all
  forms. The level-four products keep lem:tl5-hfe-face (c) with its forms, as the Remark says.

**The theorems.**
- **Hypotheses.** They are those of thm:tl5-hfa4 and thm:tl5-hfa: route (𝔰) at N = 4, either route at N ≥ 6, υ > 0
  at N = 4 and in [1/7, 7] at N ≥ 6, 𝔲₀ and 𝔲₁ positive and continuous. Two things are added: the two families of
  forms per face (C¹, through the definition), and 𝔫 continuous on D̄ with values in [0, 1]. Nothing is missing.
- **The free choice of the forms per face** has no continuity in (a, b), as in the old text ("free for each face",
  87:5975). So it is no new freedom of that kind.
- **eq:tl5-hfj-closing4 and eq:tl5-hfj-closing** are 4A_jB_j with the definition's A_j and B_j, and S_M = ε_M = 0 at
  N ≥ 6. ✓
- **The proofs.**
  - The steps of zeroth and first order are replaced through lem:tl5-hfj-face (b), and the bounds formed from them hold
    for every value of their constants.
  - The bound of 𝔰_P collects 𝔨_rec^j, 𝔨_rec^(ϱ,j) and 𝔨_rec^(0,j).
  - At N ≥ 6 the step of lem:tl5-hfr-low holds with 𝔐_j^(m). Its parts with ϱ and η₀ follow by the argument of
    87:8442–8449 for every value of the parts of one jet.
  - The conversion is replaced at its one site, the conversion of Step 2 that the proof of thm:tl5-hfv makes
    (87:6239). ✓
- **ε.** Under route (𝔰), ε holds no replaced number. Under route (𝔯) it holds C_(P,0)⁰, a part with η₀ (87:7761),
  which the families change and constant forms do not. So ε^j = ε^a at constant forms, as claimed. ✓

**Containment** (constant forms along each curve, the same υ, 𝔲₀, 𝔲₁, any 𝔫).
- ℓ_γ = 0, so 𝔳₀ and 𝔴₀ are those of lem:tl5-hfa-face. C_(1,ϱ)^j = C_(1,ϱ)^a, and the parts with η₀ are unchanged.
- 𝔨₀^j ≤ 𝔨₀ and 𝔨₂^j ≤ 𝔨₂^a, and the integrands are nondecreasing in them. So every first- and zeroth-order constant
  with index j is at most its counterpart. 𝔣₂^(o,j) ≤ 𝔣₂^o and 𝔣₂^(i,j) ≤ 𝔣₂^i at every point by construction.
- The constants with index a are nondecreasing in these numbers. So 𝔯^j ≤ 𝔯^a, S_F^j ≤ S_F^a, η_j ≥ η_a, A_j ≤ A_a,
  B_j ≤ B_a and 4A_jB_j ≤ 4A_aB_a < 1.
- Y = 2A/(1 + (1 − 4AB)^(1/2)) is nondecreasing in A and in B (computed: 100,000 random pairs, no violation), so
  Y_j ≤ Y_a. Then 𝔰_*^j = 𝔰_*^j[Y_j] ≤ 𝔰_*^j[Y_a] ≤ 𝔰_*^a[Y_a] = 𝔰_*^a.
- 𝔰₁^v and the rates are unchanged. So the hypotheses of thm:tl5-hfa4 and thm:tl5-hfa imply those of the new theorems,
  for every 𝔫. ✓
- At the old choice the new constants are not all equal to the old ones: 𝔨₀^j < 𝔨₀ everywhere. That is said (P:311–316),
  and the theorems claim the inequality only. ✓

**The opening (P:3–28) and the Remark (P:235–258), word by word.** Each mechanism matches the proofs:
- the form of each leaf, the leaf inequality on the leaf of p, and the cost 2rℓ_γ|B|₀² where the form decreases towards
  p;
- λ(v)² as a weight λ^(−2r) at the cost −2rλ′/λ;
- the whole part 2Ω̂²(z̲ + κ′z)|Ψ|², 𝔨₀^j/𝔨₀ = z̲/(z̲ + κ′z), and 𝔨₂^j < 𝔨₂^a where 𝔨₀ > 𝔨₂′;
- the share 𝔫 and the maxima of the constants through each density;
- the closed forms at 𝔫 = 0 and z ≤ 1, and the ratio bounds where c/z̲² + 1/z̲ > 2 (computed, §4);
- "no factor rises, whatever 𝔫 is";
- the list of what is unchanged. It rightly no longer lists the parts with η₀, which the families change.

Two statements differ slightly from the proofs:
- the opening's list of what the first two changes enter omits the parts with η₀ (n2);
- the Remark's "no family gives a constant below the one formed with the supremum over that leaf alone" holds for the
  constants with a supremum over the face. The parts with η₀ are formed on S_a, and under λ(v)² they fall by
  λ(1/2)^(−2r) (n4).

"Only the inequality on the leaf of p needs the form of lem:tl5-hft-leaf there" (P:238) describes where the leaf lemma
is applied. The lemma itself still takes a form of that type on every leaf, for the frame computation. I read the
sentence as the former and propose no change.

## 6. The Comparison

**The figures, each checked against the report or record it names.**
- **G0u §G0u.0 and §G0u.1.**
  - The P-GRD19 targets −28.203 / −26.186 / −36.972 / −32.735 (level six) and −21.372 / −20.339 / −28.293 / −25.457
    (level four) are printed to three decimals in §G0u.1. The writer's switched-off runs reproduce them (summ20.py over
    the _w records). ✓
  - 𝔲₁ at the operative μ, median 1,064 (§G0u.0) and least 708 (the u1n record). ✓
- **G0u §G0u.4.**
  - The per-leaf prices +0.150 / +0.147 / +0.206 / +0.203 and +0.133 / +0.125 / +0.206 / +0.196 ✓.
  - S_F ÷ 2 at +0.201 / +0.248 / 0.000 / +0.003 ✓.
  - C₁^(υ,a) ÷ 2 with S_F ÷ 2 at +0.361 / +0.436 / +0.286 / +0.297 ✓.
  - But that price scales C₁ by the cube of the ratio and C_S^f, C_S^h by its square, not all by the cube (n8).
- **"C₁ was next, 0.285 / 0.275 / 0.382 / 0.367 below".** These are G0u's §G0u.2 table (G0u:188), not §G0u.4, which has
  only the D_A pair in prose (n8).
- **G0t's per-point record**, 1.008 median and 1.16 largest at seed 1 D_A (R-P-GRD19 §6; G0f.md:143 has the same pair). ✓
- **G0q §G0q.0**, log₁₀ S_F / S_M = 16.00 / 14.91, 14.97 / 13.78, 22.40 / 20.52, 19.52 / 17.66, so 1.09–1.88 decades,
  as P-GRD19's fixed Comparison cites it (its line 508). ✓
- **The writer's runs.** summ20.py over the levelV_*_w*.json records gives every target, gain, distance of the
  closing, lead of 𝔰_*'s supremum and optimum of P:440–458, to the digit:
  - level six +0.196 / +0.421 / +0.122 / +0.390, the closing 3.85 / 3.07 / 5.93 / 5.34 away, the entry 0.233 / 0.194 /
    0.358 / 0.386 over C_P⁰;
  - level four +0.405 / +0.571 / +0.128 / +0.445, and their bindings and leads;
  - the parts: conversion +0.210 / +0.314, S_F 15.56 → 14.99 and 14.60 → 13.96, forms +0.118 / +0.232, L = 100 at
    seed 1 +0.192 (level six) and +0.118 (level four);
  - the upper figure +0.197 / +0.185 (the tip runs);
  - the face density adds 0.000: alone at level six seed 1 D_A, to the conversion at level six seed 1 D_A and at level
    four in D_A, and to the pair at level four seed 1 D_A.
- **The conversion.** The run logs' conversion lines ("dominated 1.0000") give the falls 0.38–1.20 (median 0.94) and
  0.58–0.85 (0.74) in D_A, and 0.06–1.26 (0.48) and 0.64–1.09 (0.90) in D*. The diagnostic records give the ranges of
  z, z̲ and c. ✓ With z̲ ≤ 0.51 and c ≥ 0.087, c/z̲² + 1/z̲ > 2 everywhere, as claimed.
- **The condition factor and C_S** (p20_*.json). Every quantile quoted is in the records. Two points are not as written
  (n5):
  - the records are the falls of the constant, that is of (𝔴₀(p)⁶ sup 𝔳₀⁶)^(1/2), not of 𝔴₀(p)⁶ sup 𝔳₀⁶;
  - their least values are negative: −0.004 / 0.000 / −0.019 / 0.000 for the condition factor, and 0.000 / 0.000 /
    −0.007 / −0.038 for C_S. On the last leaf alone the finite search of the forms does worse than on the whole face at
    a few points.
- **The chapter lines cited** all point at the passages named: 87:3707–3711, 4493, 5330, 5594, 5606, 5655–5658,
  5709, 5785–5786, 5818–5820, 5834–5835, 6178–6191, 6187, 6193, 6216–6217, 6671, 6980–6983, 7053, 7193–7200,
  7303–7305, 7312, 7316, 7319–7320, 7323, 7408, 7707, 8639–8649, 8656, 8664–8667 and 8740–8746. Two statements about
  what is there are not exact (n9):
  - ε_M^u holds no [𝔨₂]_t;
  - the |Ψ|² part of e_i is not used at 87:4493 either.

**The source of the gains, checked in the program** (scratchpad/p20n/levelW.py and mk.py, read).
- **The weight.** The patch adds −L(v_b − v) to the natural logarithm of 𝔳₀⁶ times the integrand, on the first-order
  ('past', k = 6) face suprema only. That is e^(−L(v_p − v)) = λ^(−6). The zeroth-order faces and the terms on S_a are
  not weighted.
- **The cost.** It adds +L to cX, the coefficient of the part with |B|² in gNEW. gNEW gives every first-order integrand
  that reaches a target: C1W for the families and the one word, C1W2 for ΓB. C_(1,ϱ) is weighted and has no |B|² part.
- **Integrands weighted without the cost.** The old integrands (C1Y, C1Yo, C1g_E) are weighted too, but without the
  cost. Under the new constants they reach only the diagnostic records, and Csu is never used.
- So the gains are computed as the lemma allows, with the cost in full.
- **The forms per constant.** The program, as G0u's and G0t's, chooses the form of each face separately for each
  constant: one search for C₁ with alternates, its own search for C_(1,ϱ) (levelW.py:931), and its own for the terms
  on S_a. The theorems now say explicitly that one family serves all the steps of one order on a face, their parts with
  ϱ and η₀ included. So the runs' constants may lie below those of the theorems, by an amount not measured. This is
  inherited from G0f–G0u, and the Comparison says "chosen per constant, as there". But it then calls the gains "the
  theorems' own constants at the parameters named" (m1). It bears most where a part with ϱ sets the target, as at level
  four seed 2 D* ("the bound on ϱ, −25.012").

**The deductions and the assumptions.**
- The assumption bullet carries "every supremum at one point" and "figures of these runs and not bounds of the theorems
  at other choices". The one upper figure is named as such. ✓ It is an upper figure only to the resolution of the
  search of the forms (n5).
- Two optima lie at the ends of their grids, which the text does not say (n7):
  - level four seed 2 D*: μ = 10⁻⁵, the largest value of its grid 10⁻⁵, 3 × 10⁻⁶, 10⁻⁶;
  - level four seed 1 D*: 𝔰_♭ = 0.01, the largest of 0.01, 10⁻⁴, 10⁻⁶ (𝔰_♭ may be up to 1/8).
- "The two together +0.405 / +0.571": the seed 2 figure is that of the run of all three changes (_wall30). No run of the
  pair alone exists at seed 2 (n6).
- Two explanations are deductions and are not marked: "so the gain of the forms comes from the integrand's other
  factors", and "as each frees the other's ceiling" (n10).
- **Not beyond what is proved.**
  - "What was proved" (P:396–402) matches the chapter text.
  - The per-point factor (a leaf inequality for forms that vary over S³), the 𝔨_B split (deduced; not attempted), routes
    A and B in S_M, 𝔫 ≠ 0 and the forms of the zeroth-order steps are under "Not done", each as such.
  - The obstructions are stated accurately, apart from ε_M^u (n9). The per-point factor is out of reach because the
    leaf of p needs an SO(4)-invariant form (87:5785–5786) and the face's condition is that of its last leaf. The 𝔨_B
    of 87:5594 and 87:6217 bounds an energy factor by 𝒥_g (87:5606), not through a density constant. Routes A and B act
    in 𝔜^l_(1,t), 𝔜′^l_(1,t) and [𝔨₂]_t, so in S_M^u and 𝔯_M^u, and neither reaches S_F, 𝔎 or 𝔎^D.

**On the report, not the file.**
- It repeats "the two together +0.405 / +0.571" and "unused since 87:4493" (n6, n9).
- It describes the falls of the condition factor without saying that they are falls of the constant (n5).
- Its gains table is "Through the theorems" (m1).

## 7. Form, the index letter j and the share 𝔫

- The form checks of §1 pass on the original and on the fixed copy.
- **The index letter j.**
  - The section letters taken are none, 4, g, s, t, q, v, w, x, y, z, p, u, d, e, c, f, k, n, r and a (all 30 section
    labels of 87 checked). l and h are constant indices, so b, i, j, m and o are the free Latin letters, as stated.
  - C₁^j, C_S^j, 𝔨₂^j, 𝔨₀^j, 𝔐_j, η_j, Y_j, S_F^j, 𝔯^j and ε^j occur nowhere in 87. A_j and B_j occur once, in the
    proof of prop:tl5-hfs-bootstrap (87:5699).
  - j is not on the P-GRD15 handoff's list of letters to avoid.
  - **I judge that none of the near-clashes the writer flags confuses a reader, so no change is proposed.**
    - A_j and B_j at 87:5699 are local sums over the words of length j in a proof 3,200 lines earlier. The proof of
      thm:tl5-hfj4 replaces A_a by A_j, and A_a does not occur there.
    - The order index of k₁^(j,·,r) is the first entry of a three-entry superscript. The new constants carry j alone.
    - The spin j of the leaf lemmas is internal to them; this section cites those lemmas and uses none of their j.
    - This is the precedent of the index a beside a := τ₁(p) (R-P-GRD19 §7).
- **The share 𝔫.** It occurs in 87 only as 𝔫_Φ (87:6047–6056), a nonlinear part in another section. No confusion.
  𝔨_o, 𝔨_i, P_o, P_i, 𝔣^o, 𝔣^i and ℓ_γ occur nowhere in 87.
- **One clash the writer did not flag does confuse: c** (n1).
  - The proof of lem:tl5-hfj-forms puts c := (α, β, ρ, ρ, ρ) and writes c_k, c′_k, and "If α, β and ρ are constant,
    c′ = 0".
  - In 87, c is the multiplier c(u) := f(−u)/2 of T = ê₄ + cê₃ (def:tl5-hf-frame, 87:3625), and c′ is its derivative
    (87:3643, 87:3776), which is not zero. The section's next lemma uses that c (𝔨_o = max(1/c, 𝔫/z̲), c/𝔨_i), as do 𝔨₂′
    and 𝔨₁.
  - The writer avoided P "being a metric function", and c is one.
  - ξ occurs in 87 only as local variables of other sections (Chebyshev points, a chart coordinate, dummy vectors), and
    nowhere in sec:tl5-hfa or this section. It has the same length, so nothing re-wraps.
  - The multi-index k = (k₁, …, k_r) and the frame e_k are local and declared, and their subscripts differ from e_o, e_i.
    I leave them.
- **"The families"** means families of forms in the definition (P:149) and the proof of thm:tl5-hfj4 (P:183). In the
  same sentence of the proof it also means families of words (the bound eq:tl5-hfp-family "of the families") (n3).
- **Spots to watch, no finding.**
  - α, β, β′ are numbers in lem:tl5-hfj-face (a), beside the form functions α, β of lem:tl5-hfj-forms. That is the
    precedent of lem:tl5-hfa-face (a)–(c), and "all numbers α, β, β′ ≥ 0" fixes the reading.
  - The fixed copy's Remark re-wraps so that one line starts with "< 𝔨₂^a" (P:248). "<" is not among the forbidden
    starts, and 87:3545 and thirteen other chapters have such lines. Lint passes.
- **Placement.** After the last line of rem:tl5-hfa-what ("this paper for no background at 10 l5."), with the pointer
  line the Placement gives. ✓
- **Crosswalk rows.** 4-space-indented, tab-separated, each @PENDING:n at its {#label}. ✓

## 8. Findings

**m1 (minor), P:413–416, P:461–462 and P:476, Comparison: the forms chosen per constant against one family per face.**
- **The text.**
  - "the forms: G0u's forms of the faces (chosen per constant, as there) times λ(v)², …, and the terms on S_a are kept
    as before, which is conservative;"
  - "Those prices are scalings; the gains above are the theorems' own constants at the parameters named."
- **What is wrong.**
  - lem:tl5-hfj-face (b), the definition and both theorems take two families per face. One family serves all the steps
    of first order: every C₁^j(𝔚), C₁^j({B}), C₁^(υ,j)(ΓB), and C_(1,ϱ)^j with the parts with η₀. The other serves all
    those of zeroth order. As the Placement puts it, "two families per face, one for each order of step".
  - The program, as G0u's, takes for each constant the best of its candidate forms of the face, with an independent
    search for C_(1,ϱ) and for the terms on S_a. So its constants can lie below those of any one family.
  - The computed gains are therefore gains of the program's constants. They are not the theorems' own constants, by an
    amount not measured. At level four seed 2 D* the target is the bound on ϱ, which carries C_(1,ϱ)^j.
- **Why it is minor.** The practice is inherited (G0f–G0u, against "numbers fixed for each face"), and the forms bullet
  discloses it. Baseline and new runs share it, so each gain is like for like. The fix is wording, and the evaluator can
  measure with one family.
- **Fix (applied).**
  - The forms bullet ends: "…, which is conservative; the theorems take one family for all the steps of one order on a
    face, their parts with ϱ and η₀ included, while the program, as G0u's, takes for each constant the best of its
    candidate forms of the face, so that its constants may lie below those of any one family, by an amount not
    measured;".
  - "… the gains above are formed with the theorems' constants at the parameters named, the forms chosen per constant
    as in G0u (above)."
  - For the evaluator: "… with the forms λ(v)² h₀ on the first-order faces, one family for all the first-order
    constants of a face, C_(1,ϱ)^j included, L per face or per point …".

**n1 (nit), P:51–65 (proof of lem:tl5-hfj-forms), and P:297, P:347, P:349 (Comparison): the local c.**
- **The text.** "put V := (∂_u, ∂_v, X₁, X₂, X₃) and c := (α, β, ρ, ρ, ρ). Then the fields e_k := V_k/c_k are …", then
  c′, c_(k_i)⁻², c′_(k_i)/c_(k_i), −c′_k/c_k and "If α, β and ρ are constant, c′ = 0 and ℓ_γ = 0".
- **Why.** c is the multiplier of the chapter and c′ its derivative (87:3625, 87:3643, 87:3776). The next lemma of the
  section uses c (§7). Read with that notation, "c′ = 0" is false.
- **Fix (applied).** ξ for c throughout the proof, and in the Comparison's three repetitions ("give ξ′ = 0", "e_k =
  V_k/ξ_k", "ξ′_(k_i)/ξ_(k_i)"). The lengths are unchanged.

**n2 (nit), P:22–24, the opening: the parts with η₀.**
- **The text.** "The first two changes enter the first-order constants, among them C₁^(υ,a)(ΓB) and the constant of
  one word, the part with ϱ of the first-order step and the zeroth-order constants, so …".
- **Why.** The forms also enter the parts with η₀ of both steps, the terms on S_a (lem:tl5-hfj-face (b),
  def:tl5-hfj-constants, P:334). The opening is held to the proofs (R-P-GRD12 m1).
- **Fix (applied).** "… the parts with ϱ and η₀ of the steps and the zeroth-order constants, so …". It is 3 characters
  shorter, and the paragraph re-wraps in the same number of lines.

**n3 (nit), P:149 and P:183: "the families".**
- **The text.** "with the parts with η₀ of the steps formed with the families" (def:tl5-hfj-constants). In the proof of
  thm:tl5-hfj4: "these steps give their bounds of Ψ_B(p), …, of D̂Ψ_B(p) and of the families with C_S^j, …, with their
  parts with η₀ formed with the families".
- **Why.** In that one sentence "the families" are first the families of words (eq:tl5-hfp-family) and then the
  families of forms.
- **Fix (applied).** "formed with the families of forms" at both places. Both paragraphs re-wrap in the same number of
  lines.

**n4 (nit), P:240–242 (Remark) and P:361–362 (Comparison): the scope of the lower bound.**
- **The text.** "The supremum over the face still contains the leaf of p, so no family gives a constant below the one
  formed with the supremum over that leaf alone, with the form of that leaf and ℓ_γ = 0".
- **Why.** That holds for the constants formed with a supremum over the face: C₁^j, C_(1,ϱ)^j, the C_S^j. The parts
  with η₀ are formed on S_a. Under λ(v)² they fall by λ(1/2)^(−2r), and they have no such lower bound.
- **Fix (applied).** "… so no family gives a constant with a supremum over the face below the one formed with …", and
  the same in the Comparison. The Remark re-wraps within its lines, after its label.

**n5 (nit), P:427–436, Comparison: the records of the condition factor, and the resolution of the upper figure.**
- **The text.**
  - "𝔴₀(p)⁶ sup 𝔳₀⁶ falls by 0.000 at the 5 / 25 / 50 / 75 % quantiles …, by at most 0.012 / 0.000 / 0.041 / 0.013 at a
    point …";
  - "The integrand of C_S, the same way: …";
  - "seed 1 D_A, +0.197 at level six and +0.185 at level four".
- **Why.**
  - diag.py records the log₁₀ fall of the constant, that is of (𝔴₀(p)⁶ sup 𝔳₀⁶)^(1/2) and of C_S. The squared factor
    falls by twice the figures.
  - The records' least values are negative: −0.004 / 0.000 / −0.019 / 0.000 for the condition factor, and 0.000 /
    0.000 / −0.007 / −0.038 for C_S. On the last leaf alone the program's search of the forms comes out worse than on
    the face at a few points, where the exact minimum cannot rise.
  - So "which no family passes" holds for the exact constants. The computed +0.197 / +0.185 bound them only to the
    resolution of that search. The family's +0.196 against +0.197 is within it.
- **Fix (applied).**
  - "(𝔴₀(p)⁶ sup 𝔳₀⁶)^(1/2), as it enters C₁, falls by …, by at most 0.012 / 0.000 / 0.041 / 0.013 and at least −0.004 /
    0.000 / −0.019 / 0.000 at a point (the search of the forms being finite), …";
  - "C_S with its integrand, the same way: …, largest 0.095 / 0.116 / 0.155 / 0.103, least 0.000 / 0.000 / −0.007 /
    −0.038, …";
  - "… +0.185 at level four, an upper figure to the resolution of the search of the forms (above)."

**n6 (nit), P:456–457, Comparison: the pair at seed 2 D_A.**
- **The text.** "the two together +0.405 / +0.571, more than their sum, as each frees the other's ceiling; the face
  density adds 0.000 to the conversion and to the pair (seed 1 D_A, …)".
- **Why.** +0.405 is the pair (_wLc, equal to _wall30 there). +0.571 is the run of all three changes (_wall30). No run
  of the pair alone exists at seed 2 D_A, where C_P⁰, which the face density lowers, leads 𝔰_*'s supremum afterwards. The
  report repeats it.
- **Fix (applied).** "the two together +0.405 at seed 1 (and +0.571 at seed 2 with the face density as well, the pair
  alone not run there), more than their sum, as each frees the other's ceiling (deduced); …".

**n7 (nit), P:452–453, Comparison: two optima at the ends of their grids.**
- **The text.** "The optimum moves to μ = 10⁻⁵, x = 0.06 at seed 1 D_A, to 𝔰_♭ = 0.01 at seed 1 D* and to μ = 10⁻⁵,
  x = 0.10, θ = 1 and the split 0.7 at seed 2 D*".
- **Why.**
  - The level-four seed 2 D* grid is 10⁻⁵, 3 × 10⁻⁶, 10⁻⁶ (q3.txt), so μ = 10⁻⁵ is its end.
  - The 𝔰_♭ grid at level four is 0.01, 10⁻⁴, 10⁻⁶ (runW.sh), while 𝔰_♭ may be up to 1/8.
  - The gains +0.445 and +0.128 may therefore be larger on wider grids. G0u §G0u.4 reran such a case.
- **Fix (applied).** After "it is G0u's at seed 2 D_A.": "The μ = 10⁻⁵ of seed 2 D* and the 𝔰_♭ = 0.01 of seed 1 D*
  are the ends of their grids (10⁻⁵ … 10⁻⁶ and 0.01 … 10⁻⁶), so the gains there may be larger on wider grids."

**n8 (nit), P:444 and P:366, Comparison: two G0u citations.**
- **The text.** "(C₁ was next, 0.285 / 0.275 / 0.382 / 0.367 below, §G0u.4)", and "G0u's price of the factor (§G0u.4, …)
  scales by (κ_leaf/κ_face)³ with that record".
- **Why.**
  - The four figures are G0u's §G0u.2 table (G0u:188). §G0u.4 has only 0.285 / 0.275, in prose.
  - §G0u.4 scales every C₁ by the cube and C_S^f, C_S^h by the square (G0u:283).
- **Fix (applied).** "§G0u.2", and "scales C₁ by (κ_leaf/κ_face)³ and C_S^f, C_S^h by its square with that record".

**n9 (nit), P:375–376 and P:382, Comparison: two statements about the chapter.**
- **The text.**
  - "its route B in the other uses of 𝔨₂ acts in [𝔨₂]_t of the same S_M^u, 𝔯_M^u, ε_M^u and in 𝔍_g …";
  - "lem:tl5-hf-densities gives |Ψ|² ≤ e_i/(2Ω̂²z) as well (87:3707–3711), unused since the first bootstrap (87:4493)."
- **Why.**
  - ε_M^u (87:6983) has no [𝔨₂]_t; S_M^u and 𝔯_M^u have it. R-P-GRD19 §5 wrote the same.
  - At 87:4492–4493 the first bootstrap also bounds |Ψ|² through e_o alone, so that bound is used in no conversion. The
    part 2Ω̂²z|Ψ|² of e_i enters only the explicit rates, as the diagonal entry of ℰ_i (87:3849–3850). "Unused since"
    reads as "last used at", as the brief to this reading read it.
- **Fix (applied).**
  - "… acts in [𝔨₂]_t of the same S_M^u and 𝔯_M^u (ε_M^u has none) and in 𝔍_g …";
  - "… as well (87:3707–3711), which no conversion uses: the first bootstrap also bounds |Ψ|² through e_o alone
    (87:4492–4493), and the part 2Ω̂²z|Ψ|² of e_i enters only the explicit rates (87:3849–3850)."

**n10 (nit), P:438–439, P:457 and P:334–335, Comparison: two unmarked deductions and one ambiguity.**
- **The text.**
  - "so the gain of the forms comes from the integrand's other factors near the leaf of p (R⁻³, |∂_γ|, the 𝔩), not from
    the condition factor.";
  - "as each frees the other's ceiling";
  - "The forms enter the parts with ϱ (C_(1,ϱ)^j) and η₀ as well; the face density and the conversion enter neither."
- **Why.**
  - The first two are inferences from the runs, not measured, and carry no mark.
  - The third comes just after "𝔣₂^(o,j) and 𝔣₂^(i,j) enter … 𝔯, through their parts with ϱ and η₀". The parts meant
    are those of the steps.
- **Fix (applied).**
  - "… not from the condition factor (deduced)."
  - "… (deduced)", in n6's fix.
  - "The forms enter the parts with ϱ and η₀ of the steps as well (C_(1,ϱ)^j and the terms on S_a); the face density
    and the conversion enter neither of these."

## 9. The fixed copy

/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/reader/rpgrd20/P-GRD20.fixed.md

- md5 dba0dcfac23989739af5c9752a736158, 508 lines. Its parts are:
  - the chapter text, P:1–258, with P:259 blank (12 labels);
  - the Placement, P:260–283, unchanged;
  - the Comparison, P:285–491;
  - the crosswalk rows, P:493–508.
- **How it was made.**
  /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/reader/rpgrd20/tools/fix20.py
  applies the eleven fixes to fresh copies of the writer's sources, in
  /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/reader/rpgrd20/fixbuild/.
  - Each old text occurs exactly once.
  - The chapter text is edited in src.md and re-wrapped by the writer's wrap.py and pad.py.
  - The Comparison is edited in rest.md, each old text matched across its line breaks. It is re-wrapped by the writer's
    reflow.py, which is idempotent on the result.
  - build.py rebuilds the file with the crosswalk rows at their labels.
- **Re-merged in a fresh tree** (`git archive bbbcf103`), it passes every check:
  - item 2 is found at 87:8902, and the new line has 118 characters (113 resolved);
  - the chapter becomes 9163 lines, its lines 8906–9163 are P:1–258, and its lines 1–8903 are unchanged;
  - lint: 0 hits, 5394 labels;
  - check: 0 problems;
  - `[] 0`;
  - 0 of 5382 existing numbers change, and the 12 added have the same numbers as before;
  - chapter-text lines are at most 120 characters, also resolved, and the notes at most 121 apart from the rows;
  - no forbidden line start in the chapter text, and no file or program name and no code there;
  - the 12 rows are in order, ASCII, 4 tab-separated columns.
- **Crosswalk lines that moved: none.**
  - The chapter-text fixes re-wrap within their paragraphs in the same number of lines: n1 keeps every length, n2 is 3
    characters shorter, and n3 and n4 re-wrap in place (n4 after the Remark's label).
  - So every label keeps its line: 1, 30, 68, 117, 127, 144, 162, 164, 170, 204, 211, 235. The rows are regenerated and
    are byte-identical to the writer's.
  - The file grows by 10 lines, all in the Comparison.
- The repository was not touched, and nothing was committed. I started no run of the writer's program, and read its
  records only. scratchpad/p20n/ and scratchpad/bsolv/ (PID 15912), and the certification job, were not touched.

## Verdict

**CONFIRMED WITH THE FIXED COPY.** 0 Major, 1 minor, 10 nits. All of them are applied in the fixed copy, md5
dba0dcfac23989739af5c9752a736158, and checked.
- **lem:tl5-hfj-forms is correct.**
  - The leaf form may vary with v: the leaf inequality is used once, on the leaf of p, with that leaf's form. Every
    other use is a pointwise comparison at the point's own leaf, or the form of S_a.
  - The derivative of |B|₀² along the curves gains exactly −2Σ_k(Σ_i c′_(k_i)/c_(k_i))B(e_k)², at most 2rℓ_γ|B|₀², with
    ℓ_γ the rate at which the form decreases towards p. That gives 𝔲₁^a + 6ℓ_γ and 𝔲₀^a + 4ℓ_γ, at the |B|²
    coefficient only.
  - The C¹ hypothesis is stated and carried.
- **The gain comes from where the writer says.** λ(v)² h₀ is a valid family with its cost paid in full, a weight
  e^(−L(v_p−v)) under suprema that remain suprema over the face. The writer's runs implement exactly that. The condition
  factor alone does not move.
- **lem:tl5-hfj-face and lem:tl5-hfj-conv are correct.** The whole part 2Ω̂²(z̲ + κ′z)|Ψ|² is used pointwise. The
  conversion through the two parts with a share 𝔫, and the pointwise choice of the pair, are valid in every bound that
  uses them.
- **The definition and both theorems are correct and complete.** The containment holds at constant forms for every 𝔫:
  ε^j = ε^a, η_j ≥ η_a, A_j ≤ A_a, B_j ≤ B_a, Y_j ≤ Y_a and 𝔰_*^j ≤ 𝔰_*^a.
- **The summaries** state the mechanisms as proved, after n2 and n4.
- **The Comparison.** Its figures are cited exactly or corrected (n5–n9), and its computed gains are the writer's runs.
  After m1 they are described as the program's constants, with the forms chosen per constant, and after n7 and n10 their
  limits and deductions are marked.
- **The letter j and the share 𝔫** need no change. The local c does (n1).
