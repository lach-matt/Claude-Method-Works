# R-P-GRD18: an independent review of proofs/P-GRD18.md (sec:tl5-hfr)

**File reviewed.** research/warp-drive/paper/reader/proofs/P-GRD18.md at ed274e22 (branch ccr-af9edcf6-9a60sz), md5
b1c1748044d019b0d28efab88d9586ae, 580 lines. Its parts are:
- the chapter text, P:1–357, with P:358 blank (16 labels);
- the Placement, P:359–382;
- the Comparison, P:383–560;
- the crosswalk rows, P:561–580.

The writer's report is notes/reports/P-GRD18.md. The previous reading, R-P-GRD17, gives the form of this one, and
notes/reports/P-GRD15-handoff.md gives the conventions it enforces.

**Base.** chapters/87-ten-l5.md, md5 e4e83684c2916533a17a04c4e6152f3b, 8228 lines, 501 labels. The file is the same at
884de114, the base the Placement names, and at ed274e22 (that commit adds only the proof and the report). Citations
below are P:n for the proof file and 87:n for the chapter.

**Verdict: CONFIRMED WITH THE FIXED COPY.** 0 Major, 3 minor, 9 nits.
- All four lemmas hold, both theorems hold, and the containment holds: at υ ≡ 1 the hypotheses of thm:tl5-hfk (N = 4)
  and of thm:tl5-hfn (N ≥ 6) imply those of thm:tl5-hfr4 and thm:tl5-hfr. Nothing is claimed for υ ≢ 1 beyond the
  theorems with their own constants, and the writer's open item at level four is handled rightly.
- The split bound of lem:tl5-hfr-rec (b) is right in every step, and it is sharp at 𝔥 = 0: for every υ the quadratic
  form it dominates is attained. The closed form of K_rec^r is right, and so are the ranges of the Remark.
- The kinds do split a scalar bound and not the vector, so one υ must serve all three. The form used, a change of the
  weights of 𝒳_p frozen at p, is right. The face site needs no υ: K_rec^r(q) is formed pointwise.
- The three minor findings:
  - m1: one sentence of the Remark can be read as a claim that K_rec^r is the exact norm;
  - m2: two sentences of the Comparison make that claim, against its own computation;
  - m3: the Comparison's level-six figures at p use K_rec^r, whose υ₀ ≈ 0.042 lies outside the range [1/7, 7] that
    thm:tl5-hfr admits in D_A; they remain upper figures, but too high.
- The nits are four in the chapter text, four in the Comparison and one in the Placement.
- A tested fixed copy applies all twelve.

## 1. Mechanics

The scratch tree is `git archive ed274e22` of paper/reader. The Placement is applied by my own merge script
(scratchpad/reader/rpgrd18/tools/merge.py, adapted from rpgrd17). It reads item 2's old and new text from the proof file
itself, and checks that the old text occurs once and ends the chapter.

- **Placement.**
  - Item 2's two old lines occur once, at 87:8227–8228, and they are the last lines of the chapter.
  - The new pointer line has 114 characters, as stated, and 109 once its labels resolve ("Section 57.33", "Theorem
    57.265", "Theorem 57.266").
  - The section then goes after a blank line. "Line 8229, as changed by item 2" is right. The chapter becomes 8587
    lines.
- **Checks.**
  - `lint.py --chapters`: 62 files, 5368 labels, 0 hits.
  - `assemble.py --check`: labels 5368, 0 problems.
  - In-memory check: `[] 0`. I did not run plain `assemble.py`.
- **Numbering.**
  - 0 of the 5,352 existing printed numbers changes; 16 are added.
  - sec:tl5-hfr is Section 57.33. It holds Lemmas 57.260–57.263 (rec, face, fam, low), Definition 57.264, Theorems
    57.265 (thm:tl5-hfr4) and 57.266 (thm:tl5-hfr) and Remark 57.267, with displays (57.184)–(57.190). The report
    agrees.
- **Crosswalk.**
  - 16 of 16 rows give the line of their label: 1, 23, 45, 93, 141, 153, 183, 189, 227, 238, 258, 260, 265, 299, 304,
    327.
  - Each row is indented by 4 spaces, has 4 tab-separated columns and is ASCII.
  - Merged, the crosswalk has 517 rows for 517 labels, in the same order. The new labels are lowercase.
- **Format.**
  - The longest chapter-text line has 120 characters (P:9), also with every label resolved. Apart from the crosswalk
    rows, the notes are at most 121.
  - No wrapped chapter-text line starts with "+ ", "- ", "* ", "> ", "#", "=" or "|".
  - The chapter text names no file or program, and has no code and no AI language.
- **Sources.** The writer's sources (scratchpad/reader/pgrd18/src.md, rest.md, ptr.txt) and tools (wrap.py, pad.py,
  reflow.py, build.py) rebuild the file to md5 b1c17480, and reflow.py is idempotent on rest.md. I made the fixed copy
  the same way (§10).
- **Numerical checks** (mine, nice 19, at most two at a time): scratchpad/reader/rpgrd18/tools/spot.py, adv.py and
  figs.py; output in rpgrd18/spot.out. They are cited below where they bear.

## 2. lem:tl5-hfr-rec (P:23–91) holds

**The split bound (b).** I rederived it from the proofs of lem:tl5-hf-recovery (87:4040–4076) and lem:tl5-hfz-rec
(87:6408–6438).
- **The two parts.** By 87:4060–4062, D̂²Ψ(A, 0) = |T|⁻¹(D̂_Aℒ_TΨ − 𝔷_(T,A)) and D̂²Ψ(A, j) = Σc^ab_j(…) for every A.
  So with u_Z, w_Z of the proof of lem:tl5-hfk-rec (b), X_T = |x_T|² and X_R = Σ_j|x_j|² are the column of E₀ and the
  columns of the f_j. X = X_T + X_R, and |𝒳_p^υ(u − w)|² = 𝔨_T²X_T + 𝔨_R²X_R exactly. ✓
- **R and the entries (A, 1).** R² = X + Σ_(A≠1)|D̂²Ψ(A, 1)|², and D̂²Ψ(A, 1) = D̂²Ψ(1, A) + 𝒞_(A1)Ψ. Minkowski gives
  R ≤ (X + X₁)^½ + ‖𝒞_(·1)‖|Ψ|. So the entries (1, B), B ≠ 1, count twice: once in X₁ ⊂ X and once as (B, 1). Also
  X₀ + 2X₁ = X + X₁ ≤ 2X. ✓
- **The trace entry.** |1 + H^11| ≥ 1 − 𝔥, and Cauchy–Schwarz gives |Σ_((M,N)≠(1,1)) H^MN D̂²Ψ(M, N)| ≤ |H|R ≤ 𝔥R. So
  (1 − 𝔥)|D̂²Ψ(1, 1)| ≤ ℓ₀ + √2𝔥X^½ + |𝔣| + (2‖𝓡̂‖ + 𝔥‖𝒞_(·1)‖)|Ψ|. ✓
- **Minkowski in the plane.** |(a + b, c + d)| ≤ |(a, c)| + b + d. With ‖𝒞‖ + 𝔥‖𝒞‖/(1 − 𝔥) = ‖𝒞‖/(1 − 𝔥) this gives
  |D̂²Ψ| ≤ G^½ + (1 − 𝔥)⁻¹(|𝔣| + 𝔯_♯|Ψ|), with G as stated. ✓
- **ξ₀ and ξ₁.** (0, 0) and (1, 0) are distinct entries of column 0, and (j, j) and (1, j) are distinct entries of
  columns j. So X₁ ≤ X_T − ξ₀² + X_R − ξ₁², and ℓ₀ ≤ ξ₀ + √3ξ₁ by Cauchy–Schwarz over j. ✓
- **The monotonicity.** ∂_ξ₀ ≥ −2ξ₀ + 2ξ₀ and ∂_ξ₁ ≥ −2ξ₁ + 6ξ₁, as (1 − 𝔥)⁻² ≥ 1. At the corner, 2X − X_T − X_R = X. ✓
- **The two AM–GM steps.**
  - 2√2𝔥X^½S ≤ (𝔥/√2)S² + 2√2𝔥X, with S := X_T^½ + √3X_R^½ (ε = ½). Then (S + √2𝔥X^½)² ≤ (1 + 𝔥/√2)S² +
    2𝔥(𝔥 + √2)X. ✓
  - 2√3(X_TX_R)^½ ≤ 3υX_T + υ⁻¹X_R. ✓
- **The collection.** 𝔨_♯² − 4𝔨_tr² = 1 + 2𝔥(𝔥 + √2)/(1 − 𝔥)², as (2 + √2𝔥)² − (4 + 2√2𝔥) = 2√2𝔥 + 2𝔥². So G ≤
  (𝔨_♯² − 3𝔨_tr² + 3υ𝔨_tr²)X_T + (𝔨_♯² − 𝔨_tr² + υ⁻¹𝔨_tr²)X_R = 𝔨_T²X_T + 𝔨_R²X_R. ✓
- **The rest.** |w_Z| ≤ 𝔷_Z, so (a), the monotonicity of |·|_υ in each entry and Minkowski in |·|_υ give the terms
  𝔷₁^υ and 𝔷₂^υ. ✓
- **Positivity.** 𝔨_T(υ)² ≥ 𝔨_♯² − 3𝔨_tr² = 1 + 2𝔥(𝔥 + √2)/(1 − 𝔥)² + 𝔨_tr² > 0 for every υ > 0, not only on a range.
  Also 𝔨_R² > 𝔨_♯² − 𝔨_tr² > 0. ✓
- **At υ = 1.** 𝔨_T(1) = 𝔨_R(1) = 𝔨_♯, and the right side of eq:tl5-hfr-rec is that of eq:tl5-hfk-rec term by term. ✓

**Tests** (tools/spot.py, tools/adv.py; computed).
- 36,000 random trials (frame entries, commutator terms, H with |H| ≤ 𝔥, 𝔣 and 𝓡̂Ψ; 𝔥 from 0 to ½; υ from e⁻⁴ to e⁴),
  with the entry (1, 1) solved from the trace identity. The largest ratio of |D̂²Ψ| to the bound was 0.863.
- A hill-climb at 𝔥 = 0.05, 0.2 and 0.4 and υ = 0.1, 1 and 5. The largest ratio was 0.970.
- At 𝔥 = 0 with H, 𝒞, 𝔣 and 𝓡̂Ψ zero, |D̂²Ψ|² is a quadratic form in the entries. Its largest ratio to 𝔨_T²X_T + 𝔨_R²X_R
  is 1 to 10⁻¹⁵ at υ = 0.05, 0.2, 1 and 3. So the bound is attained at 𝔥 = 0 for every υ, as the writer found.

**(a): the closed form.**
- υ ↦ 𝔨_T²|T|⁻² increases from (𝔨_♯² − 3𝔨_tr²)|T|⁻² to ∞, and υ ↦ 𝔨_R²λ_M⁻¹ decreases from ∞ to (𝔨_♯² − 𝔨_tr²)λ_M⁻¹.
  So the minimum of the larger is at the crossing υ₀.
- There (y₀ − α)(y₀ − β) = 3υ₀𝔨_tr²|T|⁻² · υ₀⁻¹𝔨_tr²λ_M⁻¹ = 3𝔨_tr⁴|T|⁻²λ_M⁻¹, and y₀ exceeds both limits, so it is the
  larger root. The display is that root. ✓
- Computed:
  - the value at the crossing, from υ₀'s own quadratic 3𝔨_tr²|T|⁻²υ² + (α − β)υ − 𝔨_tr²λ_M⁻¹ = 0, equals the display to
    4 × 10⁻⁸ (cancellation at ratios up to e²⁰) on 100,000 cases;
  - moving υ₀ by 0.1 % never lowers the maximum;
  - a grid minimum agrees to the grid's 1.3 × 10⁻⁴.
- K_rec^r ≤ 𝔨_♯K_rec, by υ = 1. ✓

**The ranges of the Remark** (P:336–340), at 𝔥 = 0, where K_rec^r² = s + 2l + (s² − sl + 4l²)^½ with s := |T|⁻² and
l := λ_M⁻¹.
- (s − 2l)² ≤ s² − sl + 4l² always. So K_rec^r² ≥ s + 2l + |s − 2l|, which is ≥ 2s when s ≥ l, and = 4l when l ≥ s.
- s² − sl + 4l² ≤ (4s − 2l)² iff s ≥ l, and ≤ (3l − s)² iff l ≥ s. These give 5s and 5l.
- So the ratio K_rec^r/(𝔨_♯K_rec) lies in [(2/5)^½, 1] where T leads and in [(4/5)^½, 1] where the rotations lead.
  Computed on 200,000 cases, 0 failures. ✓

**(c).** At υ₀, |𝒳^υ₀u| ≤ K_♯^υ₀|u| = K_rec^r|u| and |𝒳^υ₀w| ≤ K_rec^r(Σ𝔷_Z²)^½, with G^½ ≤ |𝒳^υ₀u| + |𝒳^υ₀w|. This
is eq:tl5-hfz-rec with K_rec^r. ✓ The proof uses υ₀ of the proof of (a) without naming it so (n2).

**The exact norm.** Nothing in the chapter text proves an exact norm, and nothing needs one.
- (c) and the closing form are bounds. K_rec^r is defined as an infimum of factors.
- One sentence of the Remark, "the least factor is K_rec^r" (P:340), can be read as the operator norm (m1).
- The Comparison computes ‖𝒲_p‖ at 𝔥 = 0. I checked it (tools/spot.py, 3,000 random frames, the map built entry by
  entry):
  - ‖𝒲_p‖² ≤ K_rec^r(0)² (largest ratio 1 + 4 × 10⁻¹⁶);
  - ‖𝒲_p‖² > 2K_rec² (smallest ratio 1.0008);
  - equality for equal eigenvalues (to 2 × 10⁻¹⁵);
  - ‖𝒲_p‖² is the secular root (to 9 × 10⁻¹⁴).
  The "iff" holds, as each term ρ_j²/(Λ − ρ_j²) of the secular function increases with ρ_j². But then K_rec^r is not
  "the norm", which two sentences of the Comparison say (m2).

## 3. lem:tl5-hfr-face (P:93–139) holds

**Where 𝔨_♯K_rec acts at the face points.**
- In lem:tl5-hfp-abs (b) (87:6704–6712) the face recovery is eq:tl5-hfz-rec with 𝔥 = 𝔰₁^v at each point q of Q(a, b).
  Its factor 𝔨_♯K_rec(q) multiplies only the two unweighted families: (Σ_Z|D̂Ψ_(ZC)|²)^½, giving k₁^D𝒟_g, and
  (Σ_Z𝔷_Z²)^½ ≤ 𝔷′(|D̂Ψ_C|² + |Ψ_C|²)^½, giving the term 𝔨_♯K_recν′^½𝔷′ of k₁^(j,ν′,p).
- lem:tl5-hfr-rec (c) bounds exactly these two by K_rec^r(q). So k₁^(D,r) = K_rec^r and k₁^(j,ν′,r) = K_rec^r(1 +
  ν′^½𝔷′) + (1 − 𝔰₁^v)⁻¹(ν′^½𝔯_♯ + α_𝔄^(j,ν′)) replace exactly the 𝔨_♯K_rec parts. ✓
- **No other use is touched.** The 𝔯_♯ and α_𝔄 parts, the factor 2𝔵^z of the absorption and k₂^z are unchanged.
  - The products (𝔨_A, λ_t^μ, λ_t^(μ,2) through M_g) keep k₁^(j,·,p).
  - So do the level-four products with no factor at a point (𝔩(𝔙₂)) and the parts with ϱ and η₀ of the bounds at a
    point.
  - This is valid: the old bounds stay proved. The Remark says so (P:353–355).
- **(a) is smaller than the old form.** With δ := k₁^D − k₁^(D,r) ≥ 0, the new minus the old coefficient form is
  −δ(𝒟_g + μ^½𝔷′𝒥_g) ≤ 0. So keeping the old M_g bounds in the products costs nothing.

**(a)–(c).**
- (a): the inductions of lem:tl5-hfy-abs and lem:tl5-hfz-abs (87:6708–6712) close with k₁^(D,r) and k₁^(j,μ,r). The
  identity for R is algebra in the coefficients, and k₁^(j,μ,r) − k₁^(D,r) ≥ 0, so the coefficient stays nonnegative. ✓
- (b): the parts are those of the proof of lem:tl5-hfp-words (87:6744–6757) with K_rec^r.
  - The nonlinear part gives 𝔵^z(2𝒥_g + (k₁^(D,r)𝒟_g + (k₁^r − k₁^(D,r) + 2𝔵^z)𝒥_g)/(1 − 𝔵^z)) = 𝔵^z(k₁^(D,r)𝒟_g +
    (k₁^r − k₁^(D,r) + 2)𝒥_g)/(1 − 𝔵^z). ✓
  - 𝔩_D^r and 𝔩_J^r are 𝔩_D and 𝔩_J with k₁^(D,r) and k₁^r. ✓
- (c): lem:tl5-hfp-c1, in the form of thm:tl5-hfe, uses eq:tl5-hfp-words only through its two bounds at each face point.
  It forms C₁^(U,l), C₁^(D,l) and C₁^(J,l) from 𝔩_D and 𝔩_J pointwise inside the suprema. Its parts with ϱ(p) and η₀ do
  not involve them. ✓
- (d):
  - k₁^r − k₁^(D,r) = K_rec^rμ^½𝔷′ + (1 − 𝔰₁^v)⁻¹(μ^½𝔯_♯ + α_𝔄^(N−1,μ)) ≤ k₁^p − k₁^D. ✓
  - 𝔩_D and 𝔩_J are nondecreasing in k₁^D and k₁^p − k₁^D with the stated nonnegative coefficients. The integrands carry
    them with the coefficient 2𝔲₁⁻¹|∂_γ|² ≥ 0, and a minimum of nondecreasing functions is nondecreasing. ✓
  - But the inequality k₁^r − k₁^(D,r) ≤ k₁^p − k₁^D is drawn only in the proof of (d), while lem:tl5-hfr-fam cites it
    from "(d)" (n3).

**Is υ frozen consistently?** Yes. No υ is frozen at the face points.
- K_rec^r(q) is the infimum at q, and lem:tl5-hfr-rec (c) is applied at q with q's own frame and q's own υ₀(q).
- The coefficients that are frozen at p (in Ã_i of lem:tl5-hfr-fam) are not those of the face recovery. The face
  recovery enters the integrands pointwise, and the suprema and integrals are taken of pointwise bounds, as with
  K_rec(q) before.
- K_rec^r is continuous in |T| and λ_M, so the suprema and integrals behave as before.

## 4. lem:tl5-hfr-fam (P:141–181) holds

**The frozen fields.**
- Ã₀ := 𝔨_T(υ)|T(p)|⁻¹A_T and Ã_j := 𝔨_R(υ)Σc^ab_j(p)A_(K_ab) have constant coefficients: υ, |T(p)|, λ_M(p) and c(p)
  are numbers of p. So ℒ^J and D̂ pass through them, and Σ_i|Ã_i(p)|² = |𝒳_p^υ(A_Z(p))_Z|².
- lem:tl5-hf-fields (a) at p is an inequality for the 3 × 6 matrix c(p), valid for vectors of any Euclidean space. It
  applies to the tensors ℒ^JA_Z(q) and D̂ℒ^JA_Z(q) at each point q of the face and of S_a, in the norm at q. ✓
- I reread lem:tl5-hfk-fam (87:7897–7953) and lem:tl5-hfn-fam (87:8060–8101). Beyond the family's words, their proofs
  use the two weights only through these facts, and through the three norms of the kinds. So the carry-over is sound. ✓

**The three kinds.**
- *First kind:* |y|_υ ≤ K_♯^υ(p)(Σy²)^½ by lem:tl5-hfr-rec (a). This covers the leading terms, the remainders, and the
  face recovery's leading term and its terms with 𝔷 and 𝔯_♯, which carry K_rec^r(q) through the face constants with
  index r. ✓
- *Second kind:* y_(J,Z) = u_J gives Σ_J(𝔨_T²|T|⁻² + 6𝔨_R²λ_M⁻¹)u_J² = 𝔨_Γ^υ²Σu_J². ✓
- *Third kind:* 𝔞_𝔄^υ, the operator norm with the components so weighted. ✓
- **One υ for all three: the claim is right.**
  - The left side of eq:tl5-hfr-fam is |Ã(p)|, one vector at p built with one υ.
  - The Sobolev inequality bounds it by one integral, and the kinds are parts of the bound of the integrand, joined by
    Minkowski in L² and by the suprema.
  - D̂Ψ_Z(p) is not split into parts each bounded by one kind, so no kind can take its own υ.
  - The same υ must also be the one of the recovery at p (lem:tl5-hfr-rec (b)), and it is: υ(p) in both, in the
    definition and in the theorems.
- *Homogeneity:* C₁^υ(ΓB) = K_♯^υ × C₁^r(ΓB)[43^½𝔨_Γ^υ/K_♯^υ, 𝔞_𝔄^υ/K_♯^υ] is the construction of lem:tl5-hfk-fam with
  K_♯^υ for K_rec(p). The number K_♯^υ² comes out of the integrals as K² did. ✓

**At υ = 1.**
- K_♯^1 = 𝔨_♯K_rec(p), 𝔨_Γ^1 = 𝔨_♯𝔨_Γ and 𝔞_𝔄^1 = 𝔨_♯𝔞_𝔄^k, by homogeneity of the operator norm. So the two ratios are
  43^½𝔨_Γ/K_rec and 𝔞_𝔄^k/K_rec, those of C₁^k(ΓB).
- C₁^1(ΓB) = 𝔨_♯K_rec × C₁^r(ΓB)[…], against C₁^k(ΓB) = K_rec × C₁^l(ΓB)[…]. These differ only through k₁^(D,r) ≤ k₁^D
  and k₁^r − k₁^(D,r) ≤ k₁^p − k₁^D, with the coefficient 43^½𝔨_Γ/K_rec ≥ 0 in place of (43n)^½.
- So C₁^1(ΓB) ≤ 𝔨_♯C₁^k(ΓB). At N = 4, ΓB = Γ and the same gives C₁^1 ≤ 𝔨_♯C₁^k. ✓

## 5. lem:tl5-hfr-low (P:183–225) holds

**The part with ℰ_g.** These are the four terms of the proof of lem:tl5-hfn-low (87:8103–8160) with lem:tl5-hfr-rec (b)
at υ = υ(p):
- the leading term, by eq:tl5-hfr-fam;
- 𝔷₁^υ|D̂Ψ_B| and 𝔷₂^υ|Ψ_B|, through C₁^r({B}) (lem:tl5-hfr-face (c)) and C_S^f, or C_S^h for B = ∅;
- (1 − 𝔰₁^v)⁻¹𝔯_♯|Ψ_B|;
- the couplings through L_g and 𝔐_p^(m), formed with C₁^r(𝔚_b) (lem:tl5-hfp-low with lem:tl5-hfr-face (c)).
So 𝔐_r^(m) bounds the part with ℰ_g for every B with |B| ≤ m. ✓

**The old parts with ϱ and η₀ stay valid on [1/7, 7].**
- The new parts are (𝔨_Γ^υ + ν′^½𝔷₁^υ + …)ē_ϱ and (𝔨_Γ^υ + ν′^½𝔷₁^υ + ν′𝔷₂^υ + (1 − 𝔰₁^v)⁻¹(ν′𝔯_♯ + …))ē₀.
- The step's coefficient is k₁^(m,ν′,p)(2𝔐^(m))^½ ≥ 4𝔨_♯K_rec(1 + ν′^½𝔷′) + 4(1 − 𝔰₁^v)⁻¹ν′^½𝔯_♯ + (1 −
  𝔰₁^v)⁻¹α(2𝔐^(m))^½, as 𝔐^(m) ≥ 8.
- It suffices that 𝔨_Γ^υ ≤ 4𝔨_♯K_rec and 𝔷₁^υ + 𝔷₂^υ ≤ 4𝔨_♯K_rec𝔷′, as ν′ ≤ ν′^½ ≤ 1.
- 𝔨_Γ^υ ≤ (𝔨_T² + 6𝔨_R²)^½K_rec, and 𝔷_i^υ ≤ max(𝔨_T, 𝔨_R)K_rec𝔷_i′.
- 𝔨_T² + 6𝔨_R² = 7𝔨_♯² + (3υ + 6υ⁻¹ − 9)𝔨_tr², with 3υ + 6υ⁻¹ ≤ 42.43 < 45 on [1/7, 7]. With 𝔨_♯² > 4𝔨_tr² this is
  < 16𝔨_♯².
- 𝔨_R² ≤ 𝔨_♯² + 6𝔨_tr² and 𝔨_T² ≤ 𝔨_♯² + 18𝔨_tr² < 5.5𝔨_♯², both below 8𝔨_♯². ✓
- Computed (tools/spot.py, 𝔥 ≤ ½, υ on a fine grid of [1/7, 7]): the two ratios reach at most 0.855 and 0.575 of their
  thresholds.
- In lem:tl5-hft-small (a), unweighted with ν′ = 1, the same holds. ✓

**𝔐_r ≤ 𝔐_n at υ ≡ 1.**
- 𝔷_i^1 = 𝔨_♯𝔷_i^k, C₁^1(ΓB) ≤ 𝔨_♯C₁^k(ΓB) and C₁^r(𝔚) ≤ C₁^l(𝔚). So 𝔨_rec^r(B) ≤ 𝔨_rec^n(B) term by term.
- 𝔐_p^(m) is nondecreasing in the C₁(𝔚_b). ✓

## 6. The definition, the theorems, the containment and the Remark

**The sites.**
- **N = 4.**
  - 𝔨_rec^(·,r) replace 𝔨_rec^(·,k) in C_P^v, C_(P,ϱ)^v and C_(P,0)^v. These are their only sites
    (def:tl5-hfk-constants, 87:7966–7970). From them come 𝔎 (C_P^v𝔨_B), 𝔎^D (87:7197–7198), S_F, 𝔯 and 𝔰_* (whose
    entries at N = 4 are C_P^v's, m_P being 0 there, 87:5053).
  - C₁^r(𝔚) and C₁^r reach every other site of C₁^l(𝔚) and C₁^l, among them the entry C₁ of C_P^v, as "wherever these
    enter otherwise" says.
- **N ≥ 6.**
  - 𝔐_r^(m) replaces 𝔐_n^(m), the entry of C_(∞,μ)^(m). That entry reaches C_P^♮ (m_P = 1), 𝔎, 𝔎^D, S_F and the term of
    𝔰_* with A (m = N − 4).
  - C₁^r reaches the entry C₁ of C_(∞,μ)^(m), and C₁^r(𝔚_b) reaches 𝔐_p^(m) inside 𝔐_r^(m).
- **No circularity.** 𝔰₁^v, which forms K_rec^r and 𝔨_T, 𝔨_R through 𝔥, involves no recovery constant: 𝔰_(θ,v)
  (87:6158), 1/(4k₃) and 𝔰_♭/2.
- **𝔯 and ε.** 𝔯 moves only at N = 4, through C_(P,ϱ)^v and C_(P,0)^v. ε does not move at either level. Route (𝔯)'s
  𝔯_ϱ^f carries only C_P⁰ (87:7762).

**The theorems.**
- Their proofs are those of thm:tl5-hfk and thm:tl5-hfn with two changes. The first-order step is changed through
  lem:tl5-hfr-face (c). The step at p is changed through lem:tl5-hfr-rec (b), lem:tl5-hfr-fam and, at N ≥ 6,
  lem:tl5-hfr-low.
- 𝔰 ≤ 𝔰₁^v on Q(a, b) holds where the bounds are formed, as in the proofs of thm:tl5-hfk and thm:tl5-hfn (87:8192–8194).
  So the face lemma's setting holds.
- The bounds formed from the steps are formed in the same way for all values of their constants. ✓
- Collecting the parts at N = 4 gives eq:tl5-hfr-krec exactly. The jets μ^(3/2)|D̂h| and μ|h| give C₁^r, C_(1,ϱ)^l,
  C_(1,0)^p, C_S^h and C_(0,0)^h. ✓
- **Hypotheses.** They are those of thm:tl5-hfk and thm:tl5-hfn, with υ continuous on D̄, positive at N = 4 and in
  [1/7, 7] at N ≥ 6. Continuity keeps 𝔨_T(υ(p)) and 𝔨_R(υ(p)) bounded on the compact D̄ and the constants continuous, as
  for 𝔲₀ and 𝔲₁ in thm:tl5-hfe. Nothing is missing.

**Containment at υ ≡ 1.**
- 𝔨_rec^(ϱ,r) = 𝔨_rec^(ϱ,k), 𝔨_rec^(0,r) = 𝔨_rec^(0,k) and 𝔨_rec^r ≤ 𝔨_rec^k. Also 𝔐_r^(m) ≤ 𝔐_n^(m), C₁^r(𝔚) ≤ C₁^l(𝔚)
  and C₁^r ≤ C₁^l.
- Every constant with index k or n is nondecreasing in these numbers. So S_F^r ≤ S_F, 𝔯^r ≤ 𝔯 (= 𝔯 at N ≥ 6), ε^r = ε,
  η_r ≥ η, A_r ≤ A and B_r ≤ B.
- Y = 2A/(1 + (1 − 4AB)^½) is nondecreasing in A and B, so Y_r ≤ Y, and 𝔰_*^r ≤ 𝔰_*^r[Y] ≤ 𝔰_*.
- So the hypotheses of thm:tl5-hfk and of thm:tl5-hfn imply those of the new theorems with υ ≡ 1, as both theorems state
  and in the right direction. ✓
- **For υ ≢ 1** nothing more is claimed.
  - The theorems hold with their own constants, and the face constants are smaller for every υ.
  - The constants at p may be larger: at least one of 𝔨_T(υ) and 𝔨_R(υ) exceeds 𝔨_♯.
  - The opening, the theorems and the Comparison (P:406–409) say exactly this.

**The writer's open item.** At level four a small υ can raise 𝔨_rec^(ϱ,r) above 𝔨_♯𝔨_Γ.
- At 𝔥 = 0, 𝔨_Γ^υ² − 𝔨_♯²𝔨_Γ² = (υ − 1)(3|T|⁻² − 6λ_M⁻¹/υ). So where T leads it exceeds 𝔨_♯𝔨_Γ outside the interval
  between 2t² and 1 (t := λ_M^(−½)/|T|⁻¹).
- This is handled rightly. 𝔨_rec^(ϱ,r) and 𝔨_rec^(0,r) are defined for the chosen υ and enter 𝔯^r and η_r. The
  hypotheses η_r > 0, the closing and 𝔰_*^r < 𝔰₁^v are stated with them, and no inequality with the index-k constants is
  claimed for υ ≢ 1.
- At the present optima the cost is small. 𝔨_Γ^υ rises by 0.05–0.06 decades at the best υ of the estimate. ϱ is bound by
  ε, which does not move, and the bounds of ϱ through 𝔯 and through 𝔰_* lie 2.39–4.10 and 5.65–8.76 decades above ε's
  (G0s §G0s.4; deduced). The Comparison's note on this sits under "Unchanged" (n8).

**The opening (P:3–21) and the Remark (P:327–357), word by word.** Each mechanism matches the proofs:
- the trace entry from the four diagonal entries;
- X_T and X_R;
- X_T^½ + √3X_R^½;
- 𝔨_T(υ), 𝔨_R(υ) and their values at 𝔥 = 0;
- K_rec^r on Euclidean-bounded families at the faces, in k₁^D, k₁^p and the second derivatives that the first-order step
  uses;
- C₁^r(𝔚) ≤ C₁^l(𝔚);
- the frozen combinations at p;
- the three kinds with one υ;
- the parts with ϱ and η₀ at both levels;
- the list of what is unchanged, including that k₁^(j,·,p) stays wherever it enters other than through the first-order
  constants.

Two wordings differ from the proofs:
- "the least factor is K_rec^r" (P:340) (m1);
- "This section makes two changes, at level four and at the levels N ≥ 6" reads as one change at each level, where both
  act at both (n1).

One point was checked and needs nothing. rem:tl5-hfk-what (87:8017–8040) says that a smaller factor for the first kind
"would need bounds that separate the face energies of the words ending in T from those of the words ending in a
rotation". The new section does not contradict it. That remark is about K_rec(p), and K_rec^r ≥ √2 K_rec: the section
improves the factor 𝔨_♯, not K_rec.

## 7. The Comparison

**The figures, each checked against the report it names.**
- **G0s §G0s.1.** These are all exact:
  - ϱ is 3.1–7.1 decades above f at level 6 (3.9 / 3.1 / 7.1 / 5.4);
  - C_P⁰ is 0.637 / 0.837 / 0.587 / 0.908 below the entry;
  - C₁ is 0.399 / 0.390 / 0.447 / 0.444 below;
  - at level four, the closing binds at D_A with 𝔰_* 0.21 / 0.29 spare, and 𝔰_* binds at D* with the closing 0.37 / 0.01
    spare;
  - 𝔨_rec^k leads by +0.393 / +0.387 / +0.416 / +0.439 and +0.45 / +0.63 / +0.42 / +0.89;
  - 𝔎 is led by C_P^v𝔨_B;
  - ϱ is 0.05–0.44 above f at level four, bound by ε. ✓
- **G0s §G0s.0.** 𝔰₁^v ≤ 3.98 × 10⁻⁵ at the level-six optima, printed ≤ 4 × 10⁻⁵, and the gain is one for one. ✓
- **G0s §G0s.2 item 3.** ω(p) = 0.457 / 0.456 / 0.684 / 0.611. C₁^k/(K_rec C₁^l) = 0.802 / 0.802 / 0.890 / 0.860 at
  level 6 and (0.850 / 0.866 / 0.901 / 0.902) at level 4. ✓
- **G0s §G0s.3.** 𝔨_♯K_rec ÷ 2 is +0.297 / +0.300 / +0.295 / +0.297, and kind 1 at ω +0.255 / +0.221 / +0.120 / +0.131.
  ✓
- **G0s, "Interpretation choices".** The code scales kinds 2 and 3 by the same ω. ✓
- **G0q §G0q.2 item 2.**
  - |T|⁻¹ = 1.098 / 1.088 / 1.578 / 1.371 and λ_M^(−½) = 0.380 / 0.399 / 0.866 / 0.757, at the point holding sup 𝔨_rec^p
    on the P-GRD14 optimum, as the text says;
  - the T part leads at 100 % of the face points;
  - medians +0.83 / +0.46 / +0.47 and ranges +0.40 … +1.07, +0.07 … +1.07, +0.23 … +1.07. ✓
- **G0r §G0r.4 item 1.** Kind 1 is 68.8 / 69.6 / 71.2 / 70.9 %, printed "68.8–71.2 %". ✓
- **The line citations** all point at the passages named: 87:3935, 4060–4062, 4067–4073, 6362–6363, 6459–6460, 6649,
  6650, 6688–6691, 6704–6712, 6707, 6748, 7489–7490, 7842–7845, 7897–7953, 7925–7926, 7959–7962, 8033–8035,
  8060–8101, 8085–8086, 8108–8109 and 8126–8127.

**The arithmetic, recomputed** (tools/figs.py, 𝔥 = 0).
- **The level-six ratios.** t = ((7ω² − 1)/6)^½ = 0.2775 / 0.2755 / 0.6158 / 0.5185, and the level-four ones
  0.3461 / 0.3667 / 0.5488 / 0.5522. ✓
- **K_rec^r/(𝔨_♯K_rec)** is 0.6522 / 0.6519 / 0.7552 / 0.7138 at level six (falls 0.186 / 0.186 / 0.122 / 0.146), and
  0.6645 / 0.6689 / 0.7256 / 0.7270 at level four (falls 0.178 / 0.175 / 0.139 / 0.138). ✓
- **But the minimiser is outside the admitted range.** υ₀ is 0.0423 / 0.0417 / 0.284 / 0.183 at level six, and
  thm:tl5-hfr admits υ ∈ [1/7, 7].
  - So in D_A the best admissible kind-1 factor at p is K_♯^(1/7) = (17/35)^½ 𝔨_♯K_rec = 0.697 𝔨_♯K_rec, a fall of
    0.157, not 0.186.
  - The general level-six bound at p is ½log₁₀(35/17) = 0.157, not 0.199.
  - The writer's own estimate sits at the bound 1/7 there, and its kind-1 fall 0.157 is this figure. The figures marked
    upper remain upper, but are 0.029 too high (m3).
- **Kind 2's least factor** is 0.921 / 0.920 / 0.999 / 0.992, at υ = t√2 = 0.39 / 0.39 / 0.87 / 0.73, inside the range.
  ✓
- **The one-υ estimate** reproduces:
  - level six: best υ 0.143 (the bound) / 0.143 / 0.284 / 0.183, falls 0.132 / 0.133 / 0.081 / 0.098;
  - level four: 0.131 / 0.142 / 0.211 / 0.214, falls 0.115 / 0.109 / 0.087 / 0.086 (the last υ is printed ≈ 0.22, n4);
  - kind-1 falls 0.157 / 0.157 / 0.122 / 0.146 and 0.160 / 0.157 / 0.139 / 0.138;
  - kind-2 rises 0.006 / 0.005 / 0.043 / 0.067 (0.0674 at t = 0.519) and 0.049 / 0.049 / 0.059 / 0.058. ✓
  - Without the range the level-six D_A estimate would be 0.136, at υ = 0.093. The range costs 0.004 there.
- **The faces.**
  - At the medians: 0.6378 / 0.6378 / 0.6646 / 0.6630 (falls 0.195 / 0.195 / 0.177 / 0.178).
  - Over the ranges: 0.634–0.676 (falls 0.170–0.198), 0.634–0.893 and 0.634–0.743.
  - The ceiling is ½log₁₀(5/2) = 0.1990. ✓
- **The sums through the theorems.** 0.385 / 0.385 / 0.321 / 0.345 and 0.377 / 0.374 / 0.338 / 0.337 add correctly. The
  first two at level six fall with m3, to 0.356.
- **The exact norm at 𝔥 = 0** (§2 above).
  - The heuristic 2 + 3 × 0.278² = 2.2319 prints as 2.231 (n4).
  - K_rec^r(0)²/|T|⁻² = 2.1275, ½log₁₀(2.1275/2) = 0.013 ("about 0.01").
  - (2 + 4t² + 2√3t)^½/√5 = 0.809 at t = 0.278, against 0.652. ✓

**The deductions.**
- The upper figure at p needs kinds 2 and 3 to fall no more than kind 1. Kind 2's fall is at most 0.036 at level six, so
  that condition is one on kind 3, as the text says. Every weight falls by at most (2/5)^½, or (17/35)^½ on [1/7, 7].
- The sum "fall at p plus fall at the faces" is an upper figure for the entry. The leading entry's two factors multiply,
  and the parts not carried by them do not fall.
- The kind-2 rise at level four, below 2t², is right (see §6).
- **Marking.**
  - The figures are marked deduced, not evaluated.
  - "Every supremum at one point" is assumed, with the points named and the mixing of G0q's level-four points with G0s's
    disclosed.
  - The gains are upper figures at the present optima, with re-optimisation named.
  - The estimate is labelled "an estimate, not a bound".
- **Not beyond what is proved,** apart from m2:
  - "What was proved" matches the chapter text;
  - the per-kind υ and λ₂, λ₃ are under "Not done";
  - the unweighted sites not taken are named with the reason.
- **Smaller points.**
  - "if the T part leads there as at level four" (P:502) is not an assumption: ω < (6/7)^½ forces it, by
    rem:tl5-hfk-what (n6).
  - "(they lead nowhere in G0s)" (P:475) goes beyond G0s, which shows only that 𝔎 is led by C_P^v𝔨_B everywhere (so
    𝔨_A, the k₁ in 𝔎, leads nowhere). G0s does not measure λ_t^μ, λ_t^(μ,2) or 𝔩(𝔙₂) (n7).
  - The ratio of the notes is called r, the section's index letter, beside K_rec^r(0) and K_rec^r(𝔥) (n5).

**On the report, not the file.**
- It says B_r occurs in 87 once. It occurs twice, at 87:4282 and 87:5512, both times as ℒ^(B_r).
- It states the condition at p as "kind 3 falls no more than kind 2". The file's "kinds 2 and 3 fall no more than kind
  1" is the one needed. The report's is stronger and also suffices.
- Its level-6 kind-1 falls 0.186 / 0.186 and its upper figures 0.385 / 0.385 carry m3.

## 8. Form, and the index letter r

- The form checks of §1 pass on the original and on the fixed copy.
- **The index letter r.** The conventions (P-GRD15 handoff) list r among the letters to avoid, as it is used as a
  variable in 87:
  - f(r) := 1 − r⁻² (def:tl5-hf-frame);
  - the rank r of lem:tl5-hf-khat, of C_(E,r) and of 𝔳₀^(2r) in eq:tl5-hfe-face;
  - the count r at 87:4282 and 87:5512;
  - B̄_r at 87:2272 and H^r at 87:2319.
  I judge that it does not confuse a reader of the chapter text, so no change is proposed there.
  - In the chapter text of sec:tl5-hfr, r is never a variable. Every r is the index: K_rec^r, k₁^(D,r), C₁^r, 𝔐_r, 𝔯^r,
    A_r, B_r, η_r, Y_r and the rest. The ranks of the cited Sobolev constants are written out ("tensors of rank three").
  - None of the new symbols occurs in 87 (grep). The nearest are ε_r at 87:3592–3593 (a remark on residuals, another
    symbol and another section) and F_(M_r) at 87:4156.
  - K_rec^r² follows the chapter's convention for squared indexed constants (C₁^z², 87:6461), so it does not read as a
    power.
  - **B_r** (twice in 87, as the last of the sub-words B₁, …, B_r in ℒ^(B_r), 87:4282 and 87:5512) is a superscript of ℒ
    2,700 and 4,000 lines away, in another role. B_r beside the words B of the section is the pattern A_k, B_k and A_n,
    B_n beside the words B of sec:tl5-hfk and sec:tl5-hfn.
  - **𝔯 and 𝔯_♯** are fraktur and distinct in print from r. 𝔯^r is the pattern of 𝔯^k, 𝔯^n and 𝔯^f.
- **ξ₀ and ξ₁** are proof-local in lem:tl5-hfr-rec (b), defined in the sentence that uses them and gone four lines
  later.
  - The ξ₀, ξ₁ of thm:tl5-wg-data (87:2703–3154), the component ξ₀ at 87:3774–3786 and the jets ξ_K of the maps of 𝔞_𝔄
    are in other sections, and ξ_K is indexed by words.
  - No change is needed.
- **The notes** are the one place where a variable r meets the index: t := λ_M^(−½)/|T|⁻¹ is called r beside K_rec^r(0)
  and K_rec^r(𝔥) (n5, applied there only).
- **Two observations, no finding.**
  - υ (Greek upsilon, 247 times in the chapter text) sits beside the index v (30 times: 𝔰₁^v, C_P^v, …), and some fonts
    draw them alike. No symbol takes both: no 𝔷₁^v, C₁^v, K_♯^v, 𝔨_Γ^v, 𝔞_𝔄^v or 𝒳_p^v exists.
  - The labels X_R and 𝔨_R sit beside the quantity R of lem:tl5-hfz-rec's proof in lem:tl5-hfr-rec (b). Both are
    defined in place.

## 9. Findings

**m1 (minor), P:340, rem:tl5-hfr-what: no exact norm.**
- **The text.** "On a family bounded only in the Euclidean norm the least factor is K_rec^r; …"
- **What is wrong.** "The least factor" can be read as the least possible factor, the operator norm of the recovery on
  such families. That is not proved, and it is false in general.
  - At 𝔥 = 0 the norm of the linear map is below K_rec^r unless λ₁ = λ₂ = λ₃ (§2).
  - At 𝔥 > 0 nothing about a norm is proved: the bound holds for every H with |H| ≤ 𝔥, and its factor is not
    shown to be attained.
  - What is proved, and what the opening says ("the least over υ of max(…)", P:12), is that K_rec^r is the least of the
    factors K_♯^υ.
- **Why it is minor.** It is one wording in a Remark, the definition is two lines above, and nothing uses it. But the
  conventions hold summaries to the proofs word for word, and an exact-norm claim must be proved or removed.
- **Fix (applied).** "… the least of the factors K_♯^υ is K_rec^r; …" The rest of the Remark re-wraps.

**m2 (minor), P:443 and P:481, Comparison items 1 and 2: "the norm".**
- **The text.** "On an unweighted vector the norm is K_rec^r(𝔥), the explicit larger root in lem:tl5-hfr-rec (a), …" and
  "… its form on unweighted families with K_rec^r, the explicit norm; …"
- **What is wrong.** Both claim that K_rec^r is an exact norm. The Comparison's own computation, which I confirmed,
  gives ‖𝒲_p‖ < K_rec^r(0) unless the eigenvalues are equal, and at 𝔥 > 0 nothing is proved beyond the bound.
- **Why it is minor.** It is in the notes, and the computation beside it is right. But it states exactly what the brief
  forbids unless proved.
- **Fix (applied).**
  - "On an unweighted vector the factor is K_rec^r(𝔥), … with K_rec^r ≤ 𝔨_♯K_rec; it bounds the norm and is not claimed
    to equal it (at 𝔥 = 0, ‖𝒲_p‖ ≤ K_rec^r(0), with equality iff λ₁ = λ₂ = λ₃, above)."
  - "… the explicit factor; …"

**m3 (minor), P:504–508 and P:525–528, Comparison: the level-six range of υ at p.**
- **The text.** "Site at p, kind 1 at its best υ: K_rec^r/(𝔨_♯K_rec) = 0.652 / 0.652 / 0.755 / 0.714 at level six (falls
  0.186 / 0.186 / 0.122 / 0.146) …; in general the fall at p is at most ½log₁₀(5/2) = 0.199 …" and, through the
  theorems, "0.186 + 0.199, 0.186 + 0.199, … = 0.385 / 0.385 / 0.321 / 0.345".
- **What is wrong.**
  - K_rec^r is the infimum over all υ > 0. Its minimiser υ₀ is 0.042 at both D_A points of level six, below the bound
    1/7 that thm:tl5-hfr imposes on υ at every point.
  - So the best kind-1 factor the theorem admits at p in D_A is K_♯^(1/7) = (17/35)^½ 𝔨_♯K_rec = 0.697 𝔨_♯K_rec, a fall
    of 0.157. In D* υ₀ = 0.28 / 0.18 is admissible, and the figures stand.
  - On [1/7, 7] every weight falls by at most (17/35)^½. So the general bound at p at level six is 0.157, not 0.199.
  - The Comparison knows the range: its own estimate puts the best υ at "the bound 1/7" in D_A, with kind 1 falling
    0.157 there (P:513–514).
- **Why it is minor.** The figures are marked as upper figures and remain upper figures, 0.029 too high. Level four is
  not affected, and neither is any chapter text.
- **Fix (applied).**
  - The bullet becomes: "Site at p, kind 1 at its best admissible υ: K_♯^υ/(𝔨_♯K_rec) = 0.697 / 0.697 / 0.755 / 0.714 at
    level six (falls 0.157 / 0.157 / 0.122 / 0.146; in D_A the υ₀ of K_rec^r, 0.042, lies below the bound 1/7 of
    thm:tl5-hfr, so υ = 1/7 there, where K_rec^r/(𝔨_♯K_rec) = 0.652 would need υ₀; in D* υ₀ = 0.28 / 0.18 is
    admissible and K_♯^υ₀ = K_rec^r), and K_rec^r/(𝔨_♯K_rec) = 0.665 / … at level four (…)."
  - Its last clause becomes: "… at most ½log₁₀(5/2) = 0.199 at level four and ½log₁₀(35/17) = 0.157 at level six (every
    weight's factor is at least (2/5)^½, and at least (17/35)^½ for υ ≥ 1/7)."
  - Through the theorems: "0.157 + 0.199, 0.157 + 0.199, 0.122 + 0.199, 0.146 + 0.199 = 0.356 / 0.356 / 0.321 / 0.345
    (in D* under the kind-3 condition above; 0.356 in general)."

**n1 (nit), P:3, the opening: two changes at two levels.**
- **The text.** "This section makes two changes, at level four and at the levels N ≥ 6."
- **Why.** The pattern of the earlier openings ("one change, at level four") reads this as one change at each level. In
  fact both changes, the split at p and K_rec^r at the faces, act at both levels.
- **Fix (applied).** "This section makes two changes, each at level four and at the levels N ≥ 6."

**n2 (nit), P:37 and P:90, lem:tl5-hfr-rec (a) and the proof of (c): quantifiers.**
- **The text.** "(a) For υ = 1, … For every family x, |𝒳_p^υ x| ≤ …" and "(c) With υ = υ₀, (a) gives …"
- **Why.** The second sentence of (a) holds for every υ > 0, but follows a sentence about υ = 1. υ₀ is introduced only
  inside the proof of (a).
- **Fix (applied).** "For every υ > 0 and every family x, …" and "(c) With υ = υ₀, the υ of the proof of (a) at which
  the infimum is attained, (a) gives …" The second adds one line.

**n3 (nit), P:115, P:135–136 and P:180–181, lem:tl5-hfr-face (d): the inequality cited from it.**
- **The text.** (d) states k₁^(D,r) ≤ k₁^D, k₁^(j,ν′,r) ≤ k₁^(j,ν′,p) and the C₁ inequalities. Its proof draws "k₁^r −
  k₁^(D,r) ≤ k₁^p − k₁^D" in passing. The proof of lem:tl5-hfr-fam then concludes "by [[lem:tl5-hfr-face]] (d)", which
  needs that inequality.
- **Fix (applied).**
  - (d): "k₁^(D,r) ≤ k₁^D, k₁^(j,ν′,r) ≤ k₁^(j,ν′,p), k₁^r − k₁^(D,r) ≤ k₁^p − k₁^D, C₁^r(𝔚) ≤ C₁^l(𝔚), …"
  - Its proof: "… which gives the first three inequalities."
  - This adds one line.

**n4 (nit), P:436 and P:513, Comparison items 1 and "What it gives": two roundings.**
- **The text.** "… it is 2.127|T|⁻² against 2.231|T|⁻²" and "best υ ≈ 0.13 / 0.14 / 0.21 / 0.22 at level four".
- **Why.** 2 + 3 × 0.278² = 2.2319, and the report repeats 2.231. The last best υ is υ₀ = 0.214 (at t = 0.552 or
  0.5522; the estimate's best υ is the kind-1 optimum there).
- **Fix (applied).** "2.232|T|⁻²" and "0.13 / 0.14 / 0.21 / 0.21".

**n5 (nit), P:458, P:501–503 and P:540–541, Comparison: the ratio called r.**
- **The text.** "(2 + 4r² + 2√3r)^½/√5 (r = λ_M^(−½)|T|; …)", "The ratio r := λ_M^(−½)/|T|⁻¹ at p", "r = ((7ω² −
  1)/6)^½", "r = 0.380/1.098", "[2r², 1]", "below 2r²".
- **Why.** r is the index of the section. In the notes it stands beside K_rec^r(0) and K_rec^r(𝔥), where a reader may
  take K_rec^r(0) for a function of the ratio. The chapter text never meets this.
- **Fix (applied).** t for the ratio throughout the notes.

**n6 (nit), P:502, Comparison: the T part at level six.**
- **The text.** "… if the T part leads there as at level four, r = ((7ω² − 1)/6)^½ …"
- **Why.** This is not an assumption. Where the rotations lead, ω ≥ (6/7)^½ = 0.926 (rem:tl5-hfk-what), and the four
  ω(p) are 0.457–0.684.
- **Fix (applied).** "… the T part leading there as ω < (6/7)^½ (rem:tl5-hfk-what), t = ((7ω² − 1)/6)^½ …"

**n7 (nit), P:475, Comparison item 1: what G0s shows of the products.**
- **The text.** "… not taken (they lead nowhere in G0s)."
- **Why.** G0s §G0s.1 shows that 𝔎 is led by C_P^v𝔨_B at every point, so 𝔨_A, the k₁ in 𝔎, leads nowhere. It does not
  measure λ_t^μ, λ_t^(μ,2) or 𝔩(𝔙₂).
- **Fix (applied).** "… not taken (𝔨_A leads 𝔎 at no point, 𝔎 being led by C_P^v𝔨_B everywhere, G0s §G0s.1; the others
  are not measured in G0s)."

**n8 (nit), P:539–542, Comparison: "Unchanged" lists what moves.**
- **The text.** "Unchanged: ε, the thresholds, the rates; at level six the parts with ϱ and η₀; at level four
  𝔨_rec^(ϱ,r) and 𝔨_rec^(0,r) move with υ (… for υ ∈ [2r², 1] …, and it exceeds it below 2r², …), so … should be checked
  against ϱ at level four (ϱ is 0.05–0.44 above f there, bound by ε, G0s §G0s.1)."
- **Why.**
  - The level-four clause is not unchanged.
  - [2r², 1] is an interval only for 2r² ≤ 1, and 𝔨_Γ^υ also exceeds 𝔨_♯𝔨_Γ on the other side of 1.
  - ε, which binds ϱ, is the one bound of ϱ that does not move.
- **Fix (applied).** Two bullets.
  - "Unchanged: ε, the thresholds, the rates; at level six the parts with ϱ and η₀."
  - "Moving with υ: at level four 𝔨_rec^(ϱ,r) and 𝔨_rec^(0,r). Where |T|⁻¹ leads, 𝔨_Γ^υ ≤ 𝔨_♯𝔨_Γ at 𝔥 = 0 exactly for υ
    between 2t² and 1; the best υ above lie below 2t² = 0.24 / 0.27 / 0.60 / 0.61 at level four, where 𝔨_Γ^υ rises by
    the 0.049 / 0.049 / 0.059 / 0.058 of kinds 2 and 3 above. So a υ chosen for the part with ℰ_g should be checked
    against ϱ at level four: ϱ is 0.05–0.44 above f there and bound by ε, which does not move (G0s §G0s.1), and its
    bounds through 𝔯 and through 𝔰_*, which move, lie 2.39–4.10 and 5.65–8.76 decades above that of ε (G0s §G0s.4;
    deduced)."
  - The margins are from G0s §G0s.4's level-four table: ϱ −21.51 / −25.22 / −28.28 / −20.55 against 𝔯's −18.99 /
    −21.12 / −24.95 / −18.16 and 𝔰_*'s −15.35 / −17.61 / −19.52 / −14.90.

**n9 (nit), P:380–381, Placement item 3: where the new constants are defined.**
- **The text.** "… the new constants are defined in lem:tl5-hfr-face, lem:tl5-hfr-low and def:tl5-hfr-constants by
  reference to them."
- **Why.** K_rec^r, 𝔨_T, 𝔨_R, 𝔨_tr, K_♯^υ and 𝔷_i^υ are defined in lem:tl5-hfr-rec, and 𝔨_Γ^υ, 𝔞_𝔄^υ and C₁^υ(ΓB) in
  lem:tl5-hfr-fam.
- **Fix (applied).** "… defined in lem:tl5-hfr-rec, lem:tl5-hfr-face, lem:tl5-hfr-fam, lem:tl5-hfr-low and
  def:tl5-hfr-constants by reference to them." This adds one line.

## 10. The fixed copy

/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/reader/rpgrd18/P-GRD18.fixed.md

- md5 3954982c8ce6ad9273249d982f391a21, 590 lines. The chapter text is P:1–359 (16 labels), with P:360 blank. Then come
  the Placement (P:361–385), the Comparison (P:386–570) and the crosswalk rows (P:571–590).
- **How it was made.**
  /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/reader/rpgrd18/tools/fix.py
  applies the fixes to copies of the writer's sources, in
  /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/reader/rpgrd18/fixbuild/.
  - Each old text occurs exactly once.
  - The chapter text is edited in src.md and re-wrapped by the writer's wrap.py and pad.py.
  - The Comparison is unwrapped block by block, edited, and re-wrapped by the writer's reflow.py, which is idempotent on
    the result. The Placement is edited line by line.
  - build.py rebuilds the file with the crosswalk rows at their labels.
- **Re-merged in a fresh tree** (`git archive ed274e22`), it passes every check:
  - item 2 is found at 87:8227, the new line at 114 characters (109 resolved), and the chapter becomes 8589 lines;
  - lint: 0 hits, 5368 labels;
  - check: 0 problems;
  - `[] 0`;
  - 0 of 5352 existing numbers change, and the 16 added have the same numbers as before;
  - the crosswalk has 517 rows for 517 labels, in order, ASCII;
  - chapter-text lines are at most 120 characters, also resolved, and the notes at most 121 apart from the rows;
  - no forbidden line start in the chapter text, no file or program name and no code there.
- **Crosswalk lines that moved.**
  - Unchanged: sec:tl5-hfr at 1, lem:tl5-hfr-rec at 23 and eq:tl5-hfr-rec at 45.
  - lem:tl5-hfr-face moves 93 → 94, as n2 adds a line to the proof of (c).
  - The labels after it move by two, as n2 and n3 add a line each before lem:tl5-hfr-fam:
    - lem:tl5-hfr-fam 141 → 143, eq:tl5-hfr-fam 153 → 155;
    - lem:tl5-hfr-low 183 → 185, eq:tl5-hfr-low 189 → 191;
    - def:tl5-hfr-constants 227 → 229, eq:tl5-hfr-krec 238 → 240, eq:tl5-hfr-constants 258 → 260;
    - thm:tl5-hfr4 260 → 262, eq:tl5-hfr-closing4 265 → 267;
    - thm:tl5-hfr 299 → 301, eq:tl5-hfr-closing 304 → 306;
    - rem:tl5-hfr-what 327 → 329.
  - The row notes are unchanged. The rows are regenerated with the new numbers.
- The repository was not touched, and nothing was committed.

## Verdict

**CONFIRMED WITH THE FIXED COPY.** 0 Major, 3 minor, 9 nits. All of them are applied in the fixed copy, md5
3954982c8ce6ad9273249d982f391a21, and checked.
- **lem:tl5-hfr-rec is correct.**
  - The split bound holds for every υ > 0, with 𝔥, H^11, 𝒞_(·1) and 𝓡̂ handled as in lem:tl5-hfz-rec, the entries (A, 1)
    counted twice and Minkowski in the plane as there.
  - 𝔨_T² > 0 for every υ. At υ = 1 the bound is eq:tl5-hfk-rec, and at 𝔥 = 0 it is attained for every υ.
  - The closed form of K_rec^r, K_rec^r ≤ 𝔨_♯K_rec, the ratio ranges and (c) are right.
  - No exact norm is proved or needed; after m1 and m2 none is claimed.
- **lem:tl5-hfr-face is correct.** K_rec^r replaces 𝔨_♯K_rec exactly where the face recovery acts on unweighted
  families, in k₁^D, in k₁^p and in the M_g bounds, with υ₀ taken pointwise. C₁^r(𝔚) ≤ C₁^l(𝔚).
- **lem:tl5-hfr-fam is correct.**
  - The kinds split a scalar bound, so one υ serves all three and the recovery at p.
  - The frozen-coefficient fields carry the weights as before.
  - C₁^υ(ΓB) ≤ 𝔨_♯C₁^k(ΓB) at υ = 1.
- **lem:tl5-hfr-low is correct.** The old parts with ϱ and η₀ stay valid on [1/7, 7], and 𝔐_r ≤ 𝔐_n at υ ≡ 1.
- **The definition and both theorems are correct and complete.** The definition reaches every site: C_P^v, 𝔎, 𝔎^D, S_F,
  𝔯 and 𝔰_* at N = 4, and C_(∞,μ)^(m) at N ≥ 6.
- **Containment.** At υ ≡ 1 the hypotheses of thm:tl5-hfk and of thm:tl5-hfn imply those of the new theorems. Nothing
  more is claimed for υ ≢ 1, and the level-four rise of 𝔨_rec^(ϱ,r) at small υ is rightly left to the theorem's own
  constants.
- **The Comparison.** Its figures are cited exactly and recompute. Its upper figures and estimates are marked. After m3
  the level-six figures at p respect the range of υ that thm:tl5-hfr admits.
- **The index letter r** needs no change in the chapter text; in the notes the ratio is renamed (n5).
