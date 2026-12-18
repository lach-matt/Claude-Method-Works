# R-P-GRD19: an independent review of proofs/P-GRD19.md (sec:tl5-hfa)

**File reviewed.** research/warp-drive/paper/reader/proofs/P-GRD19.md at c1ea4be9 (branch ccr-af9edcf6-9a60sz), md5
bee13b0537410029787b43c15f51e13e, 533 lines. Its parts are:
- the chapter text, P:1–311, with P:312 blank (14 labels);
- the Placement, P:313–336;
- the Comparison, P:338–514;
- the crosswalk rows, P:516–533.

The writer's report is notes/reports/P-GRD19.md, with the scoping notes scratchpad/reader/pgrd19/SCOPE.md and the spot
checks under scratchpad/p19n/. The previous reading, R-P-GRD18, gives the form of this one, and
notes/reports/P-GRD15-handoff.md gives the conventions it enforces.

**Base.** chapters/87-ten-l5.md, md5 4549ffe789135563009b3d88b43edc50, 8589 lines. The file is the same at 10b69dc0,
the base the Placement names, and at c1ea4be9 (that commit adds only the proof and the report). Citations below are P:n
for the proof file and 87:n for the chapter.

**Verdict: CONFIRMED WITH THE FIXED COPY.** 0 Major, 1 minor, 9 nits.
- Both routes are right in every step, at both levels.
  - Route A: |·|₀ is the pointwise norm of h₀, so Cauchy–Schwarz gives 2⟨B, ℒ_(∂_γ)B⟩₀ ≤ 2|B|₀ |ℒ_(∂_γ)B|₀ at each
    point.
    The bound of |ℒ_(∂_γ)B| is the old one, applied before the weight, with 2r = 6 for the rank-three fields D̂Ψ_B and
    4 for the symmetric 2-tensors Ψ_B. There is no Grönwall step: the derivative bound is integrated directly, as
    before.
  - Route B: the density splits into P₁ + P₀, both nonnegative. 𝔨₂′ and 𝔨₁ act through P₁ only, and 𝔨₀ = 1/(2Ω̂² z̲)
    through P₀ only.
- lem:tl5-hfa-c1 is right.
  - The abstract step (a) covers the families of lem:tl5-hfp-c1 and the frozen-coefficient fields with the norms
    |·|_Γ and |·|_υ of lem:tl5-hfk-fam, lem:tl5-hfn-fam and lem:tl5-hfr-fam.
  - (c) holds at the weight 2𝔲₁, by (𝔲 − 6d)²/(2𝔲) ≥ 0 and Minkowski in ℝ². C_(1,ϱ)^a = C_(1,ϱ)^l exactly.
- lem:tl5-hfa-zero is right in both ways of lem:tl5-hff-zero, the word h included, and its comparison at 2𝔲₀ holds.
- The definition reaches every site. Both theorems hold, with complete hypotheses.
- **Containment holds.** At the weights 𝔲₀/2 and 𝔲₁/2:
  - every constant with index a is at most the one with index r it replaces, and ε^a = ε^r under both routes;
  - η_a ≥ η_r, A_a ≤ A_r, B_a ≤ B_r, Y_a ≤ Y_r and 𝔰_*^a ≤ 𝔰_*^r;
  - 𝔲₀ and 𝔲₁ enter nothing else, so no other constant moves.
- **The minor finding.** m1: one sentence of the Remark states the comparison with the old first-order constants
  without the doubled weight. At one weight it is false in general.
- The nits:
  - two in the opening and the proof of lem:tl5-hfa-zero;
  - seven in the Comparison: a level-four ω^υ that G0t does not give, a mislabelled zeroth-order figure, two spreads,
    the marks "deduced", and three citations.
- A tested fixed copy applies all ten. No crosswalk line moves.

## 1. Mechanics

The scratch tree is `git archive c1ea4be9` of paper/reader. The Placement is applied by my merge script
(scratchpad/reader/rpgrd19/tools/merge.py, adapted from rpgrd18). It reads item 2's old and new text from the proof file
itself, and checks that the old text occurs once and ends the chapter.

- **Placement.**
  - Item 2's two old lines occur once, at 87:8588–8589, and they are the last lines of the chapter.
  - The new pointer line has 118 characters, as stated, and 113 once its labels resolve ("Section 57.34", "Theorem
    57.272", "Theorem 57.273").
  - The section then goes after a blank line. "Line 8590, as changed by item 2" is right. The chapter becomes 8902
    lines, and its lines 8592–8902 are P:1–311 byte for byte.
  - The pointer follows the pattern of rem:tl5-hfk-what and rem:tl5-hfn-what (87:8039, 87:8229).
- **Checks.**
  - `lint.py --chapters`: 62 files, 5382 labels, 0 hits.
  - `assemble.py --check`: labels 5382, 0 problems.
  - In-memory check: `[] 0`. I did not run plain `assemble.py`.
- **Numbering.**
  - 0 of the 5,368 existing printed numbers changes; 14 are added.
  - sec:tl5-hfa is Section 57.34. It holds Lemmas 57.268–57.270 (face, c1, zero), Definition 57.271, Theorems 57.272
    (thm:tl5-hfa4) and 57.273 (thm:tl5-hfa) and Remark 57.274, with displays (57.191)–(57.196). The report agrees.
- **Crosswalk.**
  - 14 of 14 rows give the line of their label: 1, 26, 39, 68, 76, 145, 153, 195, 213, 215, 220, 252, 258, 288.
  - Each row is indented by 4 spaces, has 4 tab-separated columns and is ASCII.
  - Merged, the crosswalk has 531 rows (and its header) for 531 labels, in the same order. The new labels are lowercase.
- **Format.**
  - The longest chapter-text line has 120 characters (P:9), also with every label resolved. The report's "resolved,
    at most 121" is a little high; the file is right.
  - Apart from the crosswalk rows, the notes are at most 121.
  - No wrapped chapter-text line starts with "+ ", "- ", "* ", "> ", "#", "=" or "|".
  - The chapter text names no file or program, and has no code and no AI language. The two hits of a capital I
    (P:85, P:87) are the index set I.
- **Sources.** The writer's sources (scratchpad/reader/pgrd19/src.md, rest.md, ptr.txt) and tools (wrap.py, pad.py,
  reflow.py, build.py) rebuild the file to md5 bee13b05, and reflow.py is idempotent on rest.md. I made the fixed copy
  the same way (§9).
- **Numerical checks** (mine, nice 19, at most two at a time):
  - scratchpad/reader/rpgrd19/tools/spot19.py, output in rpgrd19/spot19.out;
  - one run of an unchanged copy of the writer's program, in scratchpad/rp19r/ (runR.sh 1 4 −2.0 3e-6 0.05 at
    ω = 0.8 and 0.79), so as not to overwrite scratchpad/p19n/.
  They are cited below where they bear.

## 2. lem:tl5-hfa-face (P:26–66) holds

**(a), route A.**
- **The norm.** |·|₀ is the norm that h₀, a form with constant coefficients on each face (lem:tl5-hft-face,
  87:5818–5841), induces on tensors at a point. So 2⟨B, ℒ_(∂_γ)B⟩₀ ≤ 2|B|₀ |ℒ_(∂_γ)B|₀ is Cauchy–Schwarz at each point.
  |·|₀ ≤ 𝔳₀^r |·| then gives 2𝔳₀^(2r) |B| |ℒ_(∂_γ)B|, as B = ℒ^J A keeps the rank r. ✓
- **The Lie derivative.** |ℒ_(∂_γ)B| ≤ |∂_γ| |D̂B| + r |D̂∂_γ| |B| is the bound of 87:7320–7321 (lem:tl5-hf4-face),
  used as there. Only the order changes: the bound comes before the weight, so 2|B| · r d |B| = 2rd |B|² carries no
  weight. ✓
- **The expansion.** 2|∂_γ| |B| |D̂B| ≤ 𝔲|B|² + 𝔲⁻¹ |∂_γ|² |D̂B|² gives 𝔳₀^(2r)((𝔲 + 2rd)|B|² + 𝔲⁻¹ |∂_γ|² |D̂B|²). ✓
- **The integration.** It is that of 87:7310–7325. g_J(v_p) = g_J(1/2) + ∫∫ (d/dv)|B|₀². The pointwise bound is
  integrated over ω and v with dω dv = R⁻³ dμ dτ₂/(1 − κκ′). The terms at v = 1/2 and the bound of |A(p)|² through
  𝔴₀^(2r) and the leaf inequality are unchanged. No Grönwall step is used, before or after: the right side involves |B|²
  on the face, not g_J. So nothing depends on the size of the new coefficient. ✓
- **The comparison.** 𝔲 + 2r²𝔲⁻¹d² − (𝔲/2 + 2rd) = (𝔲 − 2rd)²/(2𝔲), and 2𝔲⁻¹ = (𝔲/2)⁻¹. So the new form at 𝔲/2 is at
  most the old one at 𝔲, coefficient by coefficient. ✓

**(b).** For a symmetric 2-tensor, ℒ_(∂_γ)B = D̂_(∂_γ)B + B(D̂∂_γ ·, ·) + B(·, D̂∂_γ ·) by torsion-freeness. So
|ℒ_(∂_γ)B| ≤ |D̂_(∂_γ)B| + 2|D̂∂_γ| |B|, as in 87:7327, and the coefficient is 𝔲 + 4d = 𝔲 + 2rd with r = 2. The terms on
S_a, sup_(S_a) 𝔳₀⁴ Σ_J 𝔶_(|J|) ∫_(S_a) |ℒ^J A|² dω, are those of the old (b). ✓
- The ranks in use are three in the first-order step (A_B = D̂Ψ_B, and the Ã_i, combinations of them), so 6 = 2r, and
  two in the zeroth-order step (Ψ_B), so 4. ✓

**(c), route B.**
- **The split.** By lem:tl5-hf-densities (87:3703–3711), e_o + κ′e_i = cΩ̂²|w₊|² + κ′Ω̂²|w₋|² + (c + κ′)Ω̂²|∇̸Ψ|² +
  2Ω̂²(z̲ + κ′z)|Ψ|², which is P₁ + P₀, both nonnegative. ✓
- **The derivative part.** |D̂Ψ|² = (|w₊|² + |w₋|²)/2 + |∇̸Ψ|² (eq:tl5-hf-coercive). With M := max(1/c, 1/κ′) =
  2Ω̂²𝔨₂′ we have Mc ≥ 1, Mκ′ ≥ 1 and M(c + κ′)/2 ≥ 1. So |D̂Ψ|² ≤ 𝔨₂′P₁. ✓
- **𝔨₁.** The bound 3(cΩ̂²|w₊|² + κ′²(Ω̂²/c)|w₋|² + κ′²b̂²e^(2ζ)|∇̸Ψ|²) of 87:4189–4190 is at most 𝔨₁P₁, by the three
  entries of 𝔨₁ := 3 max(1, κ′/c, κ′²b̂²e^(2ζ)/((c + κ′)Ω̂²)) (87:4176–4177). ✓
- **The zeroth-order part.** |Ψ|² ≤ 𝔨₀P₀, as z > 0 and κ′ > 0. ✓
- **The combination.** The derivative terms bound through P₁, with β𝔨₂′ + β′𝔨₁ (they still add), and the |Ψ|² term
  through P₀. So the left side is at most max(α𝔨₀, β𝔨₂′ + β′𝔨₁)(P₁ + P₀). The maximum is taken over the right two
  groups. 𝔨₀ is defined in (c). ✓
- **The constants.** 𝔨₂ := (1/z̲ + max(1/c, 1/κ′))/(2Ω̂²) (87:4318) = 𝔨₀ + 𝔨₂′. So 𝔨₂′ ≤ 𝔨₂^a ≤ 𝔨₂, and 𝔨₂^a ≥ 𝔨₂/2, as
  the Remark says. ✓

**Tests** (tools/spot19.py; computed).
- Route A: 4,000 random cases, of rank 1–3 (half of those of rank 2 symmetric), with random h₀, D̂B, ∂_γ, D̂∂_γ and 𝔲
  over e^(±6), the Lie derivative built slot by slot.
  - The largest ratio of 2⟨B, ℒB⟩₀ to the new (a) form was 0.394, and to the (b) form 0.471.
  - |B|₀ ≤ 𝔳₀^r |B| held (largest ratio 0.998).
  - The identity holds to 7 × 10⁻¹⁶.
- Route B: 200,000 random cases (c, κ′, Ω̂², z̲, z, b̂²e^(2ζ), the components and α, β, β′ over many decades, with
  zeros). The largest ratio to max(α𝔨₀, β𝔨₂′ + β′𝔨₁)(e_o + κ′e_i) was 1 + 2 × 10⁻¹⁶, with |D̂_(∂_γ)Ψ|² taken at its
  bound. The split identity holds to 6 × 10⁻¹⁶.

## 3. lem:tl5-hfa-c1 (P:68–143) holds

**(a), the abstract step.**
- Summing eq:tl5-hfe-face, in the form of lem:tl5-hfa-face (a) with r = 3 and 𝔲 = 𝔲₁, over i and multiplying by
  μ^(b+3) gives μ^(b+3) Σ_i |A_i(p)|² ≤ C_(E,0)(𝔶)² 𝔴₀(p)⁶ (∫ (f X₁² + W X₂²) + S). The terms on S_a sum to S, as
  sup_(S_a) 𝔳₀⁶ is a number. ✓
- With X₁ ≤ Kx₁ and X₂ ≤ Kx₂ + y, Minkowski in L²(face; ℝ²) and then in ℝ² gives the factor K(∫ (f x₁² + W x₂²))^(1/2)
  + V + S^(1/2). ✓
- ε_g := Σ_(|C|≤N) μ^|C| ε₁[Ψ_C] integrates to ℰ_g(p) (87:5058). By (c), 𝒟_g² ≤ (1 − κκ′)𝔨₂′ε_g and 𝒥_g² ≤ (1 −
  κκ′)𝔨₂^a ε_g at each point (𝒥_g at 87:5050, 𝒟_g at 87:6650). The bounds of x₁² and x₂² follow, and the factor
  (1 − κκ′) cancels the measure's. ✓
- **The scope.** The old first-order proofs use the face inequality only through two bounds at each face point, of
  exactly this form:
  - lem:tl5-hfp-c1, 87:6782–6785, with K = 1;
  - lem:tl5-hfk-fam, 87:7940–7941, with K = K_rec(p) and the fields Ã_i;
  - lem:tl5-hfn-fam, 87:8075–8097, with the words ZB;
  - lem:tl5-hfr-fam, 87:8391–8406, with K = K_♯^υ(p).
  The left sides of (a) are at most the norms |·|_Γ and |·|_υ of those proofs, by lem:tl5-hf-fields (a)
  (87:7915, 87:8397). So (a) covers every family and weighted norm of those lemmas, as claimed. ✓

**(b).**
- For the families: K = 1, the fields A_B, 𝔩_D^r(𝔚), 𝔩_J^r(𝔚) and y = (43n)^(1/2) 𝔗(𝔶) μ^((b+3)/2) P_ϱ are those of
  87:6782–6785 with lem:tl5-hfr-face (b). With W the new 𝔲₁⁻¹|∂_γ|²𝔳₀⁶R⁻³ and P_ϱ = w k₂^z ϱ(p)/(1 − 𝔵^z), V gives
  n^(1/2) μ^((b+3)/2) w C_(1,ϱ)^a ϱ(p). The η₀ part comes from S_a, which carries no weight. ✓
- For ΓB: y = 43^(1/2) 𝔨_Γ^υ 𝔗(𝔶) μ^((|B|+4)/2) P_ϱ is the term y of 87:7941 with 𝔨_Γ^υ, and b + 3 = |B| + 4. The
  conclusion is eq:tl5-hfr-fam with K_♯^υ C₁^a[𝔩̃_D, 𝔩̃_J] = C₁^(υ,a)(ΓB) and the factor 𝔨_Γ^υ on the parts with ϱ and
  η₀. ✓
- 𝒟_g takes 𝔨₂′ (x₁'s μ^(1/2) part and x₂'s 𝔩_D part), and 𝒥_g takes 𝔨₂^a = max(𝔨₀, 𝔨₂′). ✓

**(c), at the weight 2𝔲₁** (the convention throughout: the new weight is half the old).
- With 𝔲 := 2𝔲₁: 𝔲 + 18𝔲⁻¹d² − 𝔲₁^a = (𝔲 − 6d)²/(2𝔲) ≥ 0, and 𝔲₁⁻¹ = 2𝔲⁻¹. ✓
- (μ^(1/2)𝔨₂′^(1/2) + ϖ′^(1/2)(𝔨₂^a)^(1/2))² ≤ 𝔨₂(μ^(1/2) + ϖ′^(1/2))², and likewise the bracket. So the integrand is at
  most C₁^(U,l)'s term by term. ✓
- The integrand is |v_D + v_J|², with |v_D|² and |v_J|² at most the integrands of C₁^(D,l)² and C₁^(J,l)². Then
  (sup g(|v_D| + |v_J|)²)^(1/2) ≤ (sup g|v_D|²)^(1/2) + (sup g|v_J|²)^(1/2). ✓
- C_(1,ϱ)^a(𝔲₁) = C_(1,ϱ)^l(2𝔲₁) exactly. ✓
- The families follow, as min and max are monotone and C₁^υ(ΓB) is K_♯^υ(p) times C₁^r(ΓB) formed with 𝔩̃. ✓

**Tests** (computed): 20,000 random faces of 1–39 points, with 𝔲₁, d, μ, ϖ′, 𝔨₀, 𝔨₂′, |∂_γ|, 𝔩_D, 𝔩_J and 𝔳₀⁶R⁻³ over
many decades; in 30 % of them 𝔲₁ = 3d to ±5 %, where the square vanishes.
- C₁^a/C₁^(U,l) reached at most 1 − 3 × 10⁻⁶, and C₁^a/(C₁^(D,l) + C₁^(J,l)) at most 1 − 4 × 10⁻¹⁰, both at 2𝔲₁.
- **At one weight** the same cases give C₁^a/min(C₁^(U,l), C₁^(D,l) + C₁^(J,l)) up to 1.167. Route A raises the
  coefficient of the part with |B|² (𝔲₁ + 6d > 𝔲₁ + 18𝔲₁⁻¹d² where 𝔲₁ > 3d) while it halves the other. So the doubled
  weight is needed for the comparison, as (c) states (m1).

## 4. lem:tl5-hfa-zero (P:145–193) holds

- **The face term.** With eq:tl5-hfa-face for A = Ψ_B, 𝔲₀^a and 𝔲₀⁻¹ replace 𝔲₀^♯ and 2𝔲₀⁻¹ in the face term of
  87:7716. The terms on S_a and C_(E,0)(𝔶) are those of (b). ✓
- **The first way.** (c) with α = 𝔲₀^a, β = 0 and β′ = 𝔲₀⁻¹ gives max(𝔲₀^a𝔨₀, 𝔲₀⁻¹𝔨₁) per word. The weights
  𝔶_(|J|)μ^(|B|+2) ≤ μ^(|JB|) are as at 87:7718–7720. ✓
- **The second way.** I recounted it against 87:7723–7736.
  - The words JB with |J| = 2 keep only 𝔲₀⁻¹ on |D̂_(∂_γ)Ψ_W|², hence 𝔲₀⁻¹𝔨₁.
  - The words JB with |J| ≤ 1 take 6μ𝔷²𝔲₀^a on each of |Ψ_W|² and |D̂Ψ_W|² from the six words ZJB, plus 𝔲₀⁻¹ on their
    own D̂_(∂_γ) part. That gives max(6μ𝔷²𝔲₀^a𝔨₀, 𝔲₀⁻¹𝔨₁ + 6μ𝔷²𝔲₀^a𝔨₂′).
  - The words B′ take 7μ𝔷²𝔲₀^a on each, hence 7μ𝔷²𝔲₀^a𝔨₂^a.
  - All three are at most the second entry of C_S^(f,a)², as 6𝔨₀ ≤ 7𝔨₂^a. The classes are disjoint by length, and the
    pointwise choice of the way is that of 87:7732–7734. ✓
- **The word h.** h itself carries max((𝔶₀^hμ² + 6μ(𝔶₁μ)𝔷²)𝔲₀^a𝔨₀, 𝔶₀^hμ²𝔲₀⁻¹𝔨₁ + 6μ(𝔶₁μ)𝔷²𝔲₀^a𝔨₂′). By
  max(a + b, c + e) ≤ max(a, c) + max(b, e) and 𝔶₁μ ≤ 1, this is at most 𝔶₀^hμ² max(𝔲₀^a𝔨₀, 𝔲₀⁻¹𝔨₁) + 6μ𝔷²𝔲₀^a𝔨₂^a.
  The other classes are as above, the first way uses 𝔶₀^hμ² ≤ 1, and C_(0,0)^h is unchanged. ✓
- **The comparison at 2𝔲₀.** The old constants at 𝔲 = 2𝔲₀ carry 𝔲 + 8𝔲⁻¹d² = 2𝔲₀ + 4𝔲₀⁻¹d², and 2𝔲⁻¹𝔨₁ = 𝔲₀⁻¹𝔨₁.
  Then 2𝔲₀ + 4𝔲₀⁻¹d² − 𝔲₀^a = (𝔲₀ − 2d)²/𝔲₀. The four entry inequalities of P:189–191 hold. For C_S^(h,a), both members
  of its second-entry maximum are at most the old second entry. ✓
  - The paragraph writes 𝔲₀^♯ for the old weight's form 𝔲 + 8𝔲⁻¹d². Read with lem:tl5-hff-zero's definition and the
    present 𝔲₀, that is another quantity (n2).
- **Tests** (computed): 100,000 random faces, 30 % with 𝔲₀ = 2d to ±5 %. C_S^a/C_S^l, C_S^(f,a)/C_S^f and
  C_S^(h,a)/C_S^h (all at 2𝔲₀) never exceeded 1. The second-way and h-word class bounds held to 4 × 10⁻¹⁶.

## 5. The definition, the theorems, the containment and the Remark

**The sites.** I traced every constant the replaced numbers enter.
- **N = 4** (def:tl5-hfr-constants, 87:8464–8475).
  - 𝔨_rec^r takes C₁^(υ,a), C₁^a and C_S^(h,a), giving 𝔨_rec^a. 𝔨_rec^(ϱ,r) takes C_(1,ϱ)^a. 𝔨_rec^(0,r) holds none of
    them (C_(1,0)^p, C_(0,0)^h), and the proof keeps it.
  - These reach C_P^v, C_(P,ϱ)^v, 𝔎, 𝔎^D, S_F, 𝔯 and 𝔰_*. C_P⁰ (def:tl5-hff-constants, 87:7752) reaches the sites of
    lem:tl5-hfc-h and 𝔎. The general clause "wherever these enter, and in every constant formed from these" covers the
    rest.
- **N ≥ 6.**
  - 𝔨_rec^r(B) and 𝔐_r^(m) (eq:tl5-hfr-low, with 𝔐_p^(m) in its form with index f) take C₁^(υ,a)(ΓB), C₁^a({B}),
    C_S^(f,a), C_S^(h,a) and the C₁^a(𝔚_b).
  - These reach C_(∞,μ)^(m), C_P^♮, 𝔎, 𝔎^D, S_F and the term of 𝔰_* with A. C₁^a and C_P^(0,a) reach every
    C_(∞,μ)^(m), and with route (𝔯) C_P^(0,a) reaches 𝔯_ϱ^f (87:7762). The parts with ϱ take C_(1,ϱ)^a.
- **Not taken, and validly so.** The old bounds there stay proved, and the Remark and the Comparison say so:
  - the level-four products with no factor at a point: S_M^u, 𝔯_M^u and ε_M^u with [𝔨₂]_t (87:6980–6983), 𝔜^l_(1,t) with
    𝔲_M, and lem:tl5-hfe-face (c);
  - the original lem:tl5-hf4-mixed (87:4770–4772).
- **No other use of 𝔨₂ remains in a live constant.** The other uses (87:4327–7074) are earlier forms of C₁, superseded
  by C₁^l and now C₁^a, earlier forms of S_M (S_(M,g), S_(M,s), S_(M,q)), superseded by S_M^u, or remarks.
- **The weights.** 𝔲₀ and 𝔲₁ occur in 87 only in C_S^l, C₁^(U,l), C₁^(D,l), C₁^(J,l), C_(1,ϱ)^l (87:7393–7409), C_S^f
  and C_S^h (87:7698–7744), the proofs and the Remarks. So no other constant depends on them.
  - Nothing in the text needs 𝔲₁ ≥ 1.
  - G0t's program keeps 𝔲₁ ≥ 1 for its C_(1,ϱ)^l (§G0t.6). The same bound for C_(1,ϱ)^a, which has 𝔲₁⁻¹ for 2𝔲₁⁻¹,
    needs only 𝔲₁ ≥ 1/2. That holds at 2^(−1/2) and at 1/2 times G0t's weights.

**The theorems.**
- **Hypotheses.** They are those of thm:tl5-hfr4 and thm:tl5-hfr with index a: route (𝔰) at N = 4, either route at
  N ≥ 6, υ > 0 at N = 4 and in [1/7, 7] at N ≥ 6, and 𝔲₀, 𝔲₁ positive and continuous, which keeps every constant
  continuous on D̄, as for thm:tl5-hfe. 𝔲_M is kept. Nothing is missing.
- 4A_aB_a = 4η_a^(−3/2)(δ_w + η_a^(−1/2)(ε^a + ε_M^a))(S_F^a + S_M^a), and with S_M = ε_M = 0 at N ≥ 6. ✓
- **The proofs** are those of thm:tl5-hfr4 and thm:tl5-hfr with the steps of zeroth and first order replaced through
  lem:tl5-hfa-zero and lem:tl5-hfa-c1 (b).
  - The bound of 𝔰_P at a point collects 𝔨_rec^a, 𝔨_rec^(ϱ,a) and 𝔨_rec^(0,r).
  - At N ≥ 6 the step of lem:tl5-hfr-low holds with 𝔐_a^(m). Its parts with ϱ and η₀ are kept, by the argument of
    87:8442–8449, which holds for every value of the parts with ϱ and η₀ of one jet. So C_(1,ϱ)^a in them is admissible.
  - The proof of thm:tl5-hfr uses 𝔐_r^(m) only through that step (87:8550–8552). ✓
- **ε.** Route (𝔰)'s ε is 𝒮[s_N[2R̂ic] + 𝔰₁^v(1 − 𝔵^z)⁻¹𝔤_ϱ^l k₂^zϱ] (87:7426), and route (𝔯)'s holds C_(P,0)⁰
  (87:7761).
  Neither holds a replaced number, so ε^a := ε^r is valid under both routes. ✓

**Containment** (at the weights 𝔲₀/2 and 𝔲₁/2 against index r at 𝔲₀ and 𝔲₁).
- Every replaced number is at most the one it replaces: lem:tl5-hfa-c1 (c), lem:tl5-hfa-zero, and C_P^(0,a) ≤ C_P⁰ as
  𝔤₁ ≥ 0. The constants with index r are nondecreasing in them.
- So 𝔯^a ≤ 𝔯^r, η_a ≥ η_r, A_a ≤ A_r, B_a ≤ B_r and 4A_aB_a ≤ 4A_rB_r < 1.
- Y = 2A/(1 + (1 − 4AB)^(1/2)) is nondecreasing in A and in B, so Y_a ≤ Y_r (computed: 100,000 random pairs, never
  larger; the root identity holds to 2 × 10⁻¹⁶).
- 𝔰_*^a = 𝔰_*^a[Y_a] ≤ 𝔰_*^a[Y_r] ≤ 𝔰_*^r[Y_r] = 𝔰_*^r, as in 87:8527–8529.
- So the hypotheses of thm:tl5-hfr4 and thm:tl5-hfr with 𝔲₀, 𝔲₁ imply those of the new theorems with 𝔲₀/2, 𝔲₁/2, in the
  right direction. The weight convention is the same throughout: lem:tl5-hfa-c1 (c), lem:tl5-hfa-zero, both theorems,
  the opening, the Remark and the Comparison.
- Nothing is claimed for other weights beyond the theorems with their own constants (P:363–366). ✓

**The opening (P:3–24) and the Remark (P:288–311), word by word.** Each mechanism matches the proofs:
- 2|B|₀|ℒB|₀ and the expansion before the weight;
- the form at the weight 2𝔲;
- the split density, with 𝔨₂′ and 𝔨₁ through the derivative part and 1/(2Ω̂² z̲) through the other;
- "the larger of their coefficients, not their sum";
- 𝔨₂^a between 𝔨₂/2 and 𝔨₂;
- one integrand at most both C₁^(U,l) and C₁^(D,l) + C₁^(J,l) at twice the weight (the opening);
- the first way of the zeroth-order step and its least values at d = 0, (𝔨₁𝔨₀)^(1/2) against 2(2𝔨₁𝔨₀)^(1/2) (computed on
  a grid of 40,001 weights: to 5 × 10⁻⁴ and 10⁻⁷, the grid's resolution);
- the 2^(−1/2) remark: new form at 2^(−1/2)𝔲 ≤ 2^(−1/2) × old at 𝔲 + 2rd|B|² (computed, never exceeded);
- the list of what is unchanged, and ε^a = ε^r.

Two wordings differ from the proofs:
- the Remark's "which is at most both" (P:302) omits the doubled weight, without which it is false (m1);
- the opening cites "(a), (b)" for the form (𝔲 + 2r|D̂∂_γ|)|B|² + 𝔲⁻¹|∂_γ|²|D̂B|², which is (a)'s; (b) has
  (𝔲 + 4|D̂∂_γ|)|B|² + 𝔲⁻¹|D̂_(∂_γ)B|² (n1).

## 6. The Comparison

**The figures, each checked against the report or record it names.**
- **G0t §G0t.0.**
  - The level-six optima (10⁻⁵, 0.17 / 3 × 10⁻⁵, 0.17 / 10⁻⁶, 0.10 / 3 × 10⁻⁶, 0.14) and the level-four one at seed 1
    D_A (3 × 10⁻⁶, 0.05) are exact.
  - So are the closing 2.65–4.91 away and the one-for-one gain at level six. ✓
- **G0t §G0t.2.**
  - C₁^υ(ΓB) is 95.9 / 95.8 / 97.1 / 97.0 % of 𝔐_r^(2), printed "95.8–97.1 %".
  - The one-word C₁ is 0.271 / 0.262 / 0.371 / 0.342 below and C_P⁰ 0.493 / 0.693 / 0.501 / 0.790 below.
  - At level four, C₁^υ is 98.0 / 95.7 / 98.6 / 98.1 % of 𝔨_rec^r, printed "95.7–98.6 %", and C_P⁰ is +0.198 below at
    seed 1 D_A. ✓
  - But that figure is G0t's 𝔨_rec^r and C₁^υ, which the text writes as 𝔨_rec^a and C₁^(υ,a) (n7).
- **G0t §G0t.3 item 1.** ω^υ is 0.666 [0.68] in D_A and 0.987 / 1.000 [1] in D* at level six. ✓
  - "0.7 at level four" is not in G0t. From the same table, ω^υ = ω · (𝔨_Γ^υ/𝔨_♯𝔨_Γ)/(K_♯^υ/𝔨_♯K_rec) = 0.457 ×
    1.159/0.670 = 0.79 there: the point is the same at both levels, and ω is 0.457. G0t's rule rounds that up to 0.8
    (n3).
- **G0t §G0t.4.** C₁^υ(ΓB) ÷ 2 with C₁ ÷ 2: +0.296 / +0.300 / +0.294 / +0.296. ✓ The share of that halving,
  0.084/0.296 … 0.105/0.296, is 27.7–35.5 %, printed "about 28–36 %". ✓
- **G0t §G0t.1 and §G0t.6.** 𝔲₁ re-formed +0.001 to +0.024; the code's 𝔲₁ ≥ 1. ✓
- **G0t "Unchanged".** 𝔶 at s = 1, that is (μ⁻², μ⁻¹) (G0r-handoff; G0m). ✓ The paragraph is in G0t's preamble,
  before §G0t.0, not in §G0t.0 (n9).
- **G0t's records.** These are exact against scratchpad/g0t/levelV_*_tdg.json:
  - ϖ′ at the one-word supremum points ("xatt"): 2.10 × 10⁻¹¹ / 1.36 × 10⁻¹¹ / 1.87 × 10⁻¹³ at level six (s1 D_A,
    s2 D_A, s1 D*) and 1.70 × 10⁻¹² at level four, printed 1.9 × 10⁻¹³ to 2.1 × 10⁻¹¹;
  - the kappa record at seed 1 D_A, 1.131 / 1.648 per face and 1.008 / 1.161 per point. ✓
  - Seed 2 D* (4.95 × 10⁻¹⁴) is not among the cases named, and the text names its cases.
- **P-GRD18's report §2:** the adversarial ratio 1 − 3 × 10⁻¹⁴ (its line 103). ✓
- **The writer's spot checks** (scratchpad/p19n/p19_*.json and keep_s1_6_D_A.json), read by me:
  - the shares of 1/(2Ω̂² z̲) in 𝔨₂ (0.129 / 0.270 / 0.500 / 0.674 / 0.738 and 0.023 / 0.053 / 0.145 / 0.560 / 0.777),
    and so 0.50–0.98 and 0.22–0.98 between the 5 % and 95 % quantiles;
  - the medians of |D̂∂_γ| (0.129 / 0.128 / 0.292 / 0.282, largest 0.433 in D_A) and of 𝔲₁ (5,597 / 3,209 / 10,420 /
    8,072);
  - the falls of the suprema with both changes (0.1049 / 0.0986–0.0988 / 0.0842 / 0.0814–0.0816; 𝔚₂ 0.1049 / 0.0941 /
    0.0843 / 0.0819);
  - the pointwise ranges of ΓB (0.0931–0.1784 / 0.0930–0.2111 / 0.0778–0.1834 / 0.0794–0.1910);
  - the rebalanced figures; the level-four 0.0982 / 0.1046 / 0.0981 and 0.0930–0.1579 at ω = 0.7;
  - C_S's first way (0.0948 / 0.0949 / 0.0989 / 0.1009 median, 0.1056 / 0.1056 / 0.1118 / 0.1118 at the largest
    integrand). ✓
  - Three statements about these records are not exact. The transport alone falls pointwise by 0.0746–0.0753, a
    spread of 7 × 10⁻⁴, not 3 × 10⁻⁴, and at level four by up to 0.0778 for Γ (n4). The record called "the second way
    of C_S^f" (n5) is in the program the smaller of the two ways at each point, min_𝔲₀ min(first, second), old and new.
- **The line citations** all point at the passages named: 87:3707–3711, 4189–4190, 4318, 4350–4351, 4772, 5818–5820,
  6630–6636, 6748–6754, 6775–6786, 6787–6796, 6792–6794, 7319–7323, 7325–7329, 7399–7405, 7494–7496, 7702–7705,
  7713–7740, 8023–8025, 8299–8316 and 8587–8588.

**My run at level four** (computed; an unchanged copy of the writer's program at ω = 0.8 and 0.79, seed 1 D_A, μ =
3 × 10⁻⁶, x = 0.05): with both changes ΓB's supremum falls by 0.1003 (0.1000 at 0.79), pointwise 0.0930–0.1628. At 0.7
the writer's run gives 0.0981 and 0.0930–0.1579. So n3 moves the level-four figures by 0.002 and 0.005.

**The deductions.**
- **Level six through the theorems.** The gain is one for one with the fall of the entry's θ-weighted supremum, which
  is at most the largest fall over the points and the entry's parts.
  - The text bounds it by the largest pointwise fall of C₁^(υ,a)(ΓB), 0.178 / 0.211 / 0.183 / 0.191.
  - The other parts, 2.9–4.2 % of the entry at the operative point, can fall more. Pointwise, the one word, Γ and 𝔚₂
    fall by up to 0.195 / 0.212 / 0.191 / 0.191 in the same records. With the shares, this adds at most 0.001 to the
    bound (and at most 0.019 if those parts fell to nothing).
  - So "at most" holds only approximately, and the figure is not marked deduced (n6).
- **The level-six upper figure beside the estimate.** 0.178–0.211 is an upper figure and is called one. The estimate
  "about 0.105 / 0.099 / 0.084 / 0.082" is conditioned on the operative point falling as the supremum does. That is
  honest, and the assumption bullet (P:456–459) carries "every supremum at one point" and "upper figures".
  - For the reader: the least pointwise falls of C₁^(υ,a)(ΓB), 0.093 / 0.093 / 0.078 / 0.079 (in the text's own
    ranges), bracket the estimate from below. The text does not draw that conclusion. That is not a finding.
- **Level four.** "𝔰_* falls by up to the fall of C₁^(υ,a) at the operative point" uses G0t's 98.0 % at seed 1 D_A.
  C_P⁰ is 0.198 below there, so it does not cap a fall of 0.163, even if it did not fall itself. "Upper figure about
  0.1–0.16" stands after n3, but should be marked deduced (n6).
- **C_P⁰.** C_P⁰ = max(𝔤₁C_S^h, C_S^f) falls by about 0.05–0.07 where C_S^f gives it (the records of n5 at the largest
  integrand), and by up to about 0.11 where the first way gives C_S^h. So "about 0.05–0.11" stands. But "where the
  second way gives it" says the opposite of the figure's source, and the figure is deduced (n5).
- **Not beyond what is proved.**
  - "What was proved" (P:436–444) matches the chapter text.
  - h₀ along the curves, the direction-resolved step and an ℓ² bound of the nonlinear part are under "Not done", each
    marked deduced or not attempted.
  - The sites not taken are named. Their reason, "they lead nowhere in G0t" (P:503), goes beyond G0t, which does not
    report S_M. G0q §G0q.0 has S_M 1.09–1.88 decades below S_F at level four (n8).
- **Marking.**
  - The spot checks are marked computed and described as the writer's own, with a patched copy of G0t's program.
  - "Every supremum at one point" is assumed, the points named.
  - The gains are upper figures at the present optima, with re-optimisation named.
  - The deduced figures through the theorems lack the mark (n6).

**On the report, not the file.**
- It calls the index letter a "free in both senses". It does not say that the P-GRD15 handoff's conventions list a
  among the letters to avoid (§7 below).
- It repeats "the second way of C_S^f" (n5) and "0.7 at level 4" (n3).
- Its "resolved, at most 121" is 120 in the file.

## 7. Form, and the index letter a

- The form checks of §1 pass on the original and on the fixed copy.
- **The index letter a.** The conventions (P-GRD15 handoff) list a among the letters to avoid, as it is a variable in
  87.
  - a := τ₁(p) is named in the section itself (P:27). Q(a, b), Σ₁(a, b) and the leaf S_a occur throughout it, beside
    C₁^a, C_S^a, 𝔨₂^a, 𝔲₀^a, 𝔲₁^a, S_F^a, 𝔯^a, ε^a, η_a, A_a, B_a, Y_a and 𝔐_a^(m).
  - **I judge that it does not confuse a reader of the chapter, so no change is proposed.**
    - The chapter already uses the letter of a point or a variable as the index of constants: the constants with index
      p beside the point p (𝔐_p^(m), C_S^p, 𝔨_rec^p), and C_S^h, 𝔶^h beside the solution h.
    - In sec:tl5-hfa the variable a occurs only inside Q(a, b), Σ₁(a, b) and S_a, never as a superscript or as a
      subscript of η, A, B, Y or 𝔐.
    - Every a-indexed symbol is defined in place, and the squares follow the chapter's convention (C₁^a[·](p)², as
      C₁^z²).
  - **S_a against S_F^a, S_M^a and C_S^a.** The subscript a is the leaf, and the superscript a is the index on symbols
    with another letter. They are not confusable.
  - **A_a and B_a at 87:898** are the sums ℓ_a + P_a and ℓ_a + Q_a for a ∈ {u, v, uu, …}, 7,700 lines away in another
    section, where a runs over labels of derivatives. They are not confusable either.
  - **One spot to watch, no finding.** 𝔲₀^a and 𝔲₁^a, weights with a Latin superscript, could be read as powers 𝔲₀ to
    the a. The proof of lem:tl5-hfa-face writes 𝔳₀^r and 𝔳₀^(2r) as powers (P:50–52). Each is defined where it is
    introduced (P:70, P:146), so the reading is fixed there.
    - If the author prefers, 𝔲₀^♭ and 𝔲₁^♭ would pair with 𝔲₀^♯ of lem:tl5-hff-zero. ♭ occurs in 87 only as the
      subscript of 𝔰_♭, and no line length changes.
- **Proof-local symbols.** P₁, P₀ (proof of (c)), ε_g, f, W, X₁, X₂, x₁, x₂, v_D, v_J and 𝔩̃_D, 𝔩̃_J are each defined
  where they are used.
  - P₁ (87:5496) and X₁ (87:7002, 87:8297) exist elsewhere, in other sections.
  - 𝔨₀, P₀, ε_g, 𝔩_J′, v_D and v_J occur nowhere in 87.

## 8. Findings

**m1 (minor), P:300–302, rem:tl5-hfa-what: the comparison of the first-order constant without the doubled weight.**
- **The text.** "… so the minimum of C₁^(U,l) and C₁^(D,l) + C₁^(J,l) is replaced by one integrand at each point of the
  face, which is at most both."
- **What is wrong.** The integrand that replaces the minimum is that of lem:tl5-hfa-c1, with both changes. It is at
  most C₁^(U,l) and C₁^(D,l) + C₁^(J,l) only when these are formed with twice the weight, as lem:tl5-hfa-c1 (c) and the
  opening (P:16) say.
  - At one weight it is false in general. Route A raises the coefficient of the part with |B|² from 𝔲₁ + 18𝔲₁⁻¹d² to
    𝔲₁ + 6d wherever 𝔲₁ > 3d.
  - My random faces give a ratio up to 1.167 at one weight (§3).
- **Why it is minor.** It is one sentence of a Remark, and the next sentences and the proofs have the right comparison.
  But the conventions hold summaries to the proofs word for word, as R-P-GRD18 m1 did.
- **Fix (applied).** "… which, with the transport through the product, is at most both formed with twice the weight."
  The Remark gains one line at its end.

**n1 (nit), P:5–9, the opening: the form of (b).**
- **The text.** "… this gives (𝔲 + 2r |D̂∂_γ|) |B|² + 𝔲⁻¹ |∂_γ|² |D̂B|² ([[lem:tl5-hfa-face]] (a), (b)). That is at most
  the old form with the weight 2𝔲, …"
- **Why.** That form is (a)'s. (b), for symmetric 2-tensors, has (𝔲 + 4|D̂∂_γ|)|B|² + 𝔲⁻¹|D̂_(∂_γ)B|², with the
  derivative along ∂_γ and not |∂_γ| |D̂B|.
- **Fix (applied).** "… ([[lem:tl5-hfa-face]] (a); for symmetric 2-tensors (b) has (𝔲 + 4|D̂∂_γ|) |B|² + 𝔲⁻¹
  |D̂_(∂_γ)B|²). Each is at most the old form with the weight 2𝔲, …" The paragraph re-wraps in the same number of lines.

**n2 (nit), P:187–191, proof of lem:tl5-hfa-zero: 𝔲₀^♯ for the old weight's form.**
- **The text.** "… so that the old constants carry 𝔲₀^♯ = 𝔲 + 8𝔲⁻¹ d² and 2𝔲⁻¹ 𝔨₁ = 𝔲₀⁻¹ 𝔨₁. Then 𝔲₀^♯ − 𝔲₀^a = …",
  and 𝔲₀^♯ five times more.
- **Why.** lem:tl5-hff-zero defines 𝔲₀^♯ := 𝔲₀ + 8𝔲₀⁻¹|D̂∂_γ|². With the present 𝔲₀, the new weight, that is not
  𝔲 + 8𝔲⁻¹d² = 2𝔲₀ + 4𝔲₀⁻¹d². The paragraph means the old constants' 𝔲₀^♯ formed with 𝔲.
- **Fix (applied).** "… so that the old constants, formed with 𝔲, carry 𝔲^♯ := 𝔲 + 8𝔲⁻¹ d² as their 𝔲₀^♯, and 2𝔲⁻¹ 𝔨₁
  = 𝔲₀⁻¹ 𝔨₁. Then 𝔲^♯ − 𝔲₀^a = …", with 𝔲^♯ for 𝔲₀^♯ in the rest of the paragraph. The paragraph re-wraps in the same
  number of lines.

**n3 (nit), P:463, P:476–477 and P:492, Comparison: ω^υ at level four.**
- **The text.** "… the family ΓB at G0t's grid value of ω^υ at the operative point (0.68 in D_A, 1 in D*, §G0t.3 item 1;
  0.7 at level four)", then "0.098 / 0.105 / 0.098 (one word / Γ / ΓB) …, pointwise 0.093–0.158 for ΓB" and "(0.098 at
  the supremum, 0.158 at most, seed 1 D_A)".
- **Why.** G0t gives no ω^υ at level four. By §G0t.3 item 1 it is 0.457 × 1.159/0.670 = 0.79 there, which G0t's
  rule rounds up to 0.8. At 0.8 the writer's program gives 0.100 and 0.093–0.163 (§6; computed). Each figure moves by at
  most 0.005, and "about 0.1–0.16" stands.
- **Fix (applied).**
  - "… 0.8 at level four, where ω^υ = 0.457 · 1.159/0.670 = 0.79 by the same table, rounded up to the grid as there)";
  - "… 0.075 for the transport alone (pointwise up to 0.078 for Γ), and 0.098 / 0.105 / 0.100 (one word / Γ / ΓB) at the
    supremum with both, pointwise 0.093–0.163 for ΓB (computed; at ω^υ = 0.7, 0.098 and 0.093–0.158)";
  - "(0.100 at the supremum, 0.163 at most, seed 1 D_A)".

**n4 (nit), P:466–467, Comparison: the spread of the transport alone.**
- **The text.** "(0.0751–0.0752 / 0.075 / 0.075 / 0.075, the least and the largest pointwise falls agreeing to 3 ×
  10⁻⁴; computed)".
- **Why.** In the writer's records the pointwise falls lie in 0.0746–0.0753: 0.0747–0.0752 at seed 2 D_A and
  0.0746–0.0752 at seed 2 D* for the one word. That is a spread of up to 6–7 × 10⁻⁴. At level four Γ reaches 0.0778
  (n3's fix says so).
- **Fix (applied).** "(0.0751–0.0752 / 0.075 / 0.075 / 0.075, the pointwise falls lying in 0.0746–0.0753 in all four
  cases; computed)".

**n5 (nit), P:479–482, Comparison: the record called the second way of C_S^f.**
- **The text.** "… the second way of C_S^f by 0.133 / 0.125 / 0.084 / 0.081 at the median and 0.058 / 0.048 / 0.062 /
  0.056 at its largest integrand (…). So C_P⁰ falls by about 0.05–0.11 where the second way gives it; C_S^h is not
  checked apart."
- **Why.**
  - The program (p19n/patch.py, record "CSf") forms min_𝔲₀ min(first, second) for both the old and the new constant.
    So the figures are those of C_S^f itself, the smaller way taken at each point, not of its second way.
  - "So C_P⁰ falls by about 0.05–0.11 where the second way gives it" then reads backwards. 0.05–0.07 is C_S^f's fall at
    its largest integrand, and 0.11 is the first way's, which C_S^h shares.
  - The sentence is a deduction and is not marked as one.
- **Fix (applied).**
  - "… C_S^f, the smaller of its two ways at each point, by 0.133 / 0.125 / 0.084 / 0.081 …";
  - "So C_P⁰ falls by about 0.05–0.11 (deduced: 0.05–0.07 where C_S^f gives it, about 0.11 where the first way gives
    C_S^h; C_S^h is not checked apart)."

**n6 (nit), P:484–486 and P:494, Comparison: the level-six upper figure and the marks.**
- **The text.** "… all of which fall; so it is at most the largest pointwise fall of C₁^(υ,a)(ΓB) above, 0.178 / 0.211
  / 0.183 / 0.191, and about 0.105 / 0.099 / 0.084 / 0.082 if the operative point falls as the supremum does." and
  "Upper figure about 0.1–0.16; …"
- **Why.**
  - The entry's other parts, 2.9–4.2 % of it at the operative point (G0t §G0t.2), can fall more than C₁^(υ,a)(ΓB).
    In the same records the one word, Γ and 𝔚₂ fall pointwise by up to 0.195 / 0.212 / 0.191 / 0.191. With the shares
    that adds at most 0.001, so "at most" holds only approximately.
  - Both figures are deductions from the spot checks and G0t's shares, and are not marked deduced.
- **Fix (applied).**
  - "… so it is at most about the largest pointwise fall of C₁^(υ,a)(ΓB) above, 0.178 / 0.211 / 0.183 / 0.191 (the other
    parts, 2.9–4.2 % of the entry at the operative point, fall pointwise by at most 0.195 / 0.212 / 0.191 / 0.191 where
    checked, the one word, Γ and 𝔚₂, which adds at most 0.001), and about 0.105 / 0.099 / 0.084 / 0.082 if the
    operative point falls as the supremum does (deduced).";
  - "Upper figure about 0.1–0.16 (deduced); …".

**n7 (nit), P:491, Comparison: whose constants G0t measured.**
- **The text.** "𝔨_rec^a is 95.7–98.6 % C₁^(υ,a) (G0t §G0t.2)".
- **Why.** G0t measures P-GRD18's 𝔨_rec^r and C₁^υ. The share of the new constants is not measured.
- **Fix (applied).** "𝔨_rec^r is 95.7–98.6 % C₁^υ (G0t §G0t.2)".

**n8 (nit), P:501–503, Comparison: the products not taken.**
- **The text.** "… the same steps apply, not taken, as they lead nowhere in G0t."
- **Why.** The level-four products with no factor at a point form S_M. G0t does not report S_M; the last report that
  does is G0q (§G0q.0: log₁₀ S_F / S_M = 16.00 / 14.91, 14.97 / 13.78, 22.40 / 20.52, 19.52 / 17.66). This is
  R-P-GRD18 n7's point again.
- **Fix (applied).** "… the same steps apply, not taken, as they lead nowhere (S_M lies 1.09–1.88 decades below S_F in
  G0q §G0q.0; G0t does not report S_M)."

**n9 (nit), P:422–423, Comparison: where G0t says "Unchanged".**
- **The text.** "(𝔶 at s = 1, G0t §G0t.0 "Unchanged")".
- **Why.** The "Unchanged" paragraph is in G0t's preamble, before §G0t.0. The headline table of §G0t.0 does not list
  𝔶; §G0t.5 does.
- **Fix (applied).** "(𝔶 at s = 1, G0t, "Unchanged", before §G0t.0)".

## 9. The fixed copy

/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/reader/rpgrd19/P-GRD19.fixed.md

- md5 2026865d4d3f33b10264dab236dd12a4, 538 lines. Its parts are:
  - the chapter text, P:1–312, with P:313 blank (14 labels);
  - the Placement, P:314–337;
  - the Comparison, P:339–519;
  - the crosswalk rows, P:521–538.
- **How it was made.**
  /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/reader/rpgrd19/tools/fix19.py
  applies the ten fixes to fresh copies of the writer's sources, in
  /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/reader/rpgrd19/fixbuild/.
  - Each old text occurs exactly once.
  - The chapter text is edited in src.md and re-wrapped by the writer's wrap.py and pad.py.
  - The Comparison is joined block by block, edited, and re-wrapped by the writer's reflow.py, which is idempotent on
    the result.
  - build.py rebuilds the file with the crosswalk rows at their labels. The Placement is unchanged.
- **Re-merged in a fresh tree** (`git archive c1ea4be9`), it passes every check:
  - item 2 is found at 87:8588, and the new line has 118 characters (113 resolved);
  - the chapter becomes 8903 lines, and its lines 8592–8903 are P:1–312;
  - lint: 0 hits, 5382 labels;
  - check: 0 problems;
  - `[] 0`;
  - 0 of 5368 existing numbers change, and the 14 added have the same numbers as before;
  - the crosswalk has 531 rows for 531 labels, in order, ASCII;
  - chapter-text lines are at most 120 characters, also resolved, and the notes at most 121 apart from the rows;
  - no forbidden line start in the chapter text, and no file or program name and no code there.
- **Crosswalk lines that moved: none.**
  - The fixes in the opening (n1) and in the proof of lem:tl5-hfa-zero (n2) re-wrap in the same number of lines.
  - The Remark's extra line (m1) comes after its label.
  - So every label keeps its line: 1, 26, 39, 68, 76, 145, 153, 195, 213, 215, 220, 252, 258, 288. The rows are
    regenerated and are byte-identical to the writer's.
  - The file grows by 5 lines: one at the end of the chapter text, four in the Comparison.
- The repository was not touched, and nothing was committed. My one run of the writer's program used a copy in
  scratchpad/rp19r/; scratchpad/p19n/ and scratchpad/bsolv/ were not touched.

## Verdict

**CONFIRMED WITH THE FIXED COPY.** 0 Major, 1 minor, 9 nits. All of them are applied in the fixed copy, md5
2026865d4d3f33b10264dab236dd12a4, and checked.
- **lem:tl5-hfa-face is correct.**
  - Route A: Cauchy–Schwarz in the pointwise norm |·|₀ of h₀, then the old bound of the Lie derivative before the
    weight, with 2r = 6 at rank three and 4 for symmetric 2-tensors. The integration along the curves is unchanged, and
    no Grönwall step is involved.
  - Route B: the density is the sum of its derivative part and 2Ω̂²(z̲ + κ′z)|Ψ|². 𝔨₂′ and 𝔨₁ act on the first and 𝔨₀ on
    the second, so coefficients combine by the maximum, and 𝔨₂′ ≤ 𝔨₂^a ≤ 𝔨₂.
- **lem:tl5-hfa-c1 is correct.**
  - (a) is the common form of the first-order face step of lem:tl5-hfp-c1, lem:tl5-hfk-fam, lem:tl5-hfn-fam and
    lem:tl5-hfr-fam, for their families and norms.
  - (b) gives eq:tl5-hfp-family and eq:tl5-hfr-fam with C₁^a(𝔚), C₁^a, C₁^(υ,a)(ΓB) and C_(1,ϱ)^a, with 𝔨₂′ on 𝒟_g and
    𝔨₂^a on 𝒥_g.
  - (c) holds at the weight 2𝔲₁, and only there.
- **lem:tl5-hfa-zero is correct** in both ways and for the word h, and its comparison at 2𝔲₀ holds.
- **The definition and both theorems are correct and complete.**
  - Every site is reached, at N = 4 (𝔨_rec^a, 𝔨_rec^(ϱ,a), C_P^v, C_(P,ϱ)^v, C_P^(0,a), 𝔎, 𝔎^D, S_F, 𝔯, 𝔰_*) and at
    N ≥ 6 (𝔐_a^(m), C_(∞,μ)^(m), C_P^♮, 𝔎, 𝔎^D, S_F, 𝔰_*, and 𝔯_ϱ^f with route (𝔯)).
  - The products with no factor at a point and the other uses of 𝔨₂ are validly left as they are.
  - ε^a = ε^r under both routes. υ and its ranges are those of sec:tl5-hfr.
- **Containment.** With the weights 𝔲₀/2 and 𝔲₁/2 every new constant is at most the one it replaces. η_a ≥ η_r,
  A_a ≤ A_r, B_a ≤ B_r, Y_a ≤ Y_r and 𝔰_*^a ≤ 𝔰_*^r. So the hypotheses of thm:tl5-hfr4 and thm:tl5-hfr imply those of
  the new theorems. Nothing else depends on the weights.
- **The summaries.** The opening and the Remark state the mechanisms as proved, after m1 and n1.
- **The Comparison.** Its figures are cited exactly or corrected (n3–n9). The spot checks are marked as the writer's
  computations, the upper figures and the estimate are stated honestly, and after n5 and n6 the deductions are marked.
- **The index letter a** needs no change (§7).
