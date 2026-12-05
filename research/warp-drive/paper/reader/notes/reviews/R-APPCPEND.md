# R-APPCPEND: an independent review of proofs/P-APPCPEND.md and the APPC-PEND edits (Appendix C, six markers)

**File reviewed.** research/warp-drive/paper/reader/proofs/P-APPCPEND.md at 6aa2658e (branch ccr-af9edcf6-9a60sz), md5
39b8b4214bae265a6c14c55c0496741e, 221 lines. Its parts are:
- Block 1, P:1–57: lem:tl5-cip-fields with its proof (chapter text P:6–57);
- Block 2, P:59–181: lem:tl5-hf-residual (a)–(e), eq:tl5-hf-residual, eq:tl5-hf-residual-lie, the proof, and one
  paragraph after it (chapter text P:64–181);
- the Placement, P:183–211, and the crosswalk rows, P:213–221.

The writer's report is notes/reports/APPC-PEND.md (md5 52169f04), with the edits E1–E5, the optional P1–P3, the two
bibliography entries and the crosswalk shifts. The writer's scratch is scratchpad/appcpend/ (its appc_edits.py holds the
edits as exact strings).

**Base.** chapters/87-ten-l5.md md5 77b847b8 (9,468 lines), proofs/P-APPC2.md md5 b9a9c802 (1,455 lines),
chapters/98-references.md md5 605cc07f (195 lines); all three are the same at 28489450, the base the Placement names,
and at 6aa2658e (that commit adds only the proof file, the report and a STATUS line). Citations: P:n for the proof file,
87:n for the chapter, C:n for P-APPC2.

**Verdict: CONFIRMED WITH THE FIXED COPY.** 0 Major, 3 minor, 10 nits.
- **Both lemmas are right.** I checked every step, and checked (a) and (b) of lem:tl5-hf-residual against an exact
  Ricci tensor (§3).
  - lem:tl5-cip-fields holds: the metric extends to a smooth, G-invariant, Lorentzian metric in double-null form on
    𝒪 × S³. Every clause of C:135–137 is covered, the chart change included. lem:tl5-cip-axis does not cover it.
  - (b), the exact decomposition, reproduces the Ricci tensor to a relative 9 × 10⁻⁴¹ at 40 digits, five random
    points. The seven other frame components vanish exactly. (a) holds: Δ₁ = 1.44 × 10⁻⁷ at 1 + x = 10⁻⁸, and
    Δ₂ = 2.7 × 10⁻⁸ at 1 − x = 10⁻⁸. The norm ρ⁻¹(1 + x)e^(−2P) of the last 𝒲_q is exact.
  - (c), (d) and (e) are right, and so is the top-order weight argument: derivatives of order at most |J| of the eight
    f̃_ab suffice, so the certificate's K does. lem:appc-regular gives the hypothesis.
- **Marker 3 is closed by the citations, but the target is defined where φ is not.** φ is defined only on the tilted
  domain (87:3737–3738, 87:2060). The last ξ-element's use interval reaches τ₁ > u*. A new edit E6 restricts the minimum
  (m3). The writer's own suggestion, "U_ij ∩ D^κ", would clash with the appendix's κ, the contact order κ = 4.
- **Marker 4's reduction is true and self-contained** once "(c)" names its definition (n6). Nothing else relies on the
  removed identity: its only citation, C:667, is a gloss.
- **The two references are right.** I checked them against the IEEE SA page, the NIST CSRC page, the FIPS title page
  and the Crossref records of both DOIs. They are in the right place in chapter 98. One location is loose (n7).
- **The minor findings.**
  - m1: the report calls its blocks exact, but E2, E3, E5 and P1–P3 are rewrapped. They occur in P-APPC2 only up to
    line breaks; the writer's script holds the exact strings.
  - m2: E5 writes φ = Φ_o(τ₁) + Φ_i(τ₂) in an appendix where τ₁ and τ₂ are the Chebyshev variables (C:1029–1155).
  - m3: φ_ij := min over U_ij of φ is undefined at points of U_ij outside the tilted domain.
- **The nits.**
  - Four in the proof file: lem:tl5-cip-form (a) is cited for a tensor not yet shown to be a metric (n1); (e) leaves
    the replaced supremum implicit (n2); the level-four ϱ is not cited (n3); Placement item 4 overstates where the
    expressions are smooth (n4).
  - Six in the edits and the report: E5's "combinations of the suprema of the jets" (n5); E2's bare "(c)" (n6); the
    NIST location (n7); the report's claim that no pointwise form exists (n8); P2's "(item 3)" points to text that
    item 3 lacks (n9); C:122–123's "R > 0 on 𝒪" (n10, outside the edits, no edit needed).
- A tested fixed copy applies n1–n4. EDITS.md gives every edit byte-exact, with E2 and E5 corrected, E6 and P4–P5 new,
  and [NIST15] adjusted. The checks pass with both.

## 1. Mechanics

The scratch tree is `git archive 6aa2658e` of paper/reader (scratchpad/rappcpend/work/tree, and tree2 for the fixed
copy). My merge script is scratchpad/rappcpend/work/merge.py. For each block it asserts the anchor lines of the
Placement, and it inserts the block with one blank line on each side. Appendix C goes in as chapters/97-approximant.md,
from C:1 to the last line of sec:appc-spot (C:1266) after the edits. The two entries go before the named lines of
chapter 98.

- **Placement.**
  - Item 1's anchor, "exchanged and 2P + Q = 0. Other charts differ from these by diffeomorphisms of S³. ∎", is 87:1266.
    It is followed by a blank line and lem:tl5-cip-causal (87:1268).
  - Item 2's anchor, "… multiple of π(ê₄, f_j).", is 87:3971, the end of the paragraph after lem:tl5-hf-fields. It is
    followed by a blank line and lem:tl5-hf-commutator (87:3973).
  - Every result and display Block 2 cites lies earlier in the chapter, except the forward citations of the closing
    paragraph (lem:tl5-hf-linfty, eq:tl5-hf-sn).
  - Block 1 is P:6–57 (52 lines), and Block 2 is P:64–181 (118 lines). Chapter 87 becomes 9,640 lines, with the blocks
    byte for byte.
- **Checks** (each run with nice 19 and autogroup 10).
  - Baseline (the archive unchanged): lint --chapters 62 files, 5408 labels, 0 hits; assemble --check 0 problems;
    in-memory `[] 0`.
  - Writer's version (the writer's exact edit strings, the entries as in the report):
    - `lint.py --chapters`: 63 files, 5502 labels, 7 hits. They are the seven computational pending markers of the
      appendix (parameters × 2, 1a, 2d, 1d, targets, spot).
    - `assemble.py --check`: labels 5502, 0 problems.
    - In-memory check: `[] 14`, each of the seven as pending and as unresolved.
    - This agrees with the report. I did not run plain `assemble.py`.
  - Fixed copy with EDITS.md (tree2): the same three results, 5502 labels, and no other hit, no line over 121 characters
    after resolution.
- **Numbering.**
  - lem:tl5-cip-fields is Lemma 57.46 and lem:tl5-hf-residual Lemma 57.126. The displays are (57.70) and (57.71).
    Appendix C is Appendix C.
  - 380 of the 5,408 existing printed numbers change: 243 results and 137 displays. Results move by one between the
    blocks and by two after Block 2; displays move by two after Block 2. That is Placement item 3. No section number
    changes.
  - No chapter file prints a number of Chapter 57. A search of chapters/ for "Lemma 57.n", "(57.n)" and the like finds
    only table entries. P-APPC2's Placement cites "Section 57.36", which does not move. The only result numbers in proof
    files are the informative ones of P-APPCPEND's Placement item 5. 44 historical notes under notes/ quote printed
    numbers; they are not paper text.
- **Crosswalk.**
  - P-APPCPEND's four rows give the lines of their labels: 6, 64, 81, 94. Each has four tab-separated columns, is ASCII,
    and is indented by four spaces.
  - In the fixed copy Block 1 is one line longer, so the rows read 6, 65, 82, 95. They are updated in it.
  - The report's shifts for P-APPC2 are right for its edits: the rows from sec:appc-iteration through
    eq:appc-certificate move by −2, and eq:appc-target, sec:appc-outcomes and sec:appc-spot by −1. I recomputed all 90
    labels.
  - With the corrected edits (E5 two lines longer, E6 one), the rows from 700 through 1203 still move by −2.
    eq:appc-target stays at 1213, sec:appc-outcomes goes to 1220 and sec:appc-spot to 1237 (EDITS.md §4).
- **Format.**
  - Every chapter-text line has at most 121 characters, also with labels resolved.
  - No wrapped line starts with a Markdown marker.
  - There are no file or program names, no code, and no process or AI words. The lint confirms it.
- **Numerical checks** (mine, under scratchpad/rappcpend/work/, one at a time):
  - ricci_check.py: an exact symbolic Ricci tensor of [[eq:tl5-metric]], with polynomial R, W, m, n, s and P, Q formed
    from m, n as in the appendix, evaluated at 40 digits. The output is ricci_check.out.
  - norm_check.py: the norm in k of 2R²(K₁₂^♭)²/ρ.
  - I started no run of the writer's checks and touched no solver.

## 2. lem:tl5-cip-fields (P:6–57) holds

**The leaf metric near the axes.**
- In the chart z₁ = (1 − |ξ|²)^(1/2)e^(iφ1), z₂ = ξ¹ + iξ², one has x = 1 − 2ρ², 1 − x² = 4ρ²(1 − ρ²) and
  dx²/(4(1 − x²)) = dρ²/(1 − ρ²).
- The three coefficients are A, Bρ² and C as stated. A = B at ρ = 0 exactly when −2(P + Q) = 2Q, that is when
  P + 2Q = 0. ✓
- D = (A − B)/ρ² is smooth by Hadamard's integral. The segment from 0 to ρ² stays in the domain, because the fields are
  smooth on a product neighbourhood N × (−1 − δ, 1 + δ) of each (u, v) × [−1, 1]. ✓
- The identities dρ² + ρ²dφ2² = |dξ|² and ρ²dρ² = (ξ·dξ)² give γ = B|dξ|² + D(ξ·dξ)² + C dφ1². This is positive
  definite at ρ = 0, and equals γ elsewhere. ✓

**The shift.**
- At fixed φ1 and φ2, ∂_x = −(4ρ²)⁻¹ ξ·∂_ξ, so b = β∂_x = −(1 − ρ²)s ξ·∂_ξ, which is smooth. ✓
- Near x = −1 the same holds with the roles exchanged: x = 2ρ² − 1, A = B at ρ = 0 exactly when 2P + Q = 0, and
  b = (1 − ρ²)s ξ·∂_ξ. ✓
- The two kinds of chart cover S³ (x > −1 and x < 1), and agreement on the dense set {|x| < 1} settles the overlaps. ✓

**The conclusion.**
- The tensor formed with W, γ and b is chart-independent: γ is a field of leaf metrics and b a field tangent to the
  leaves.
- G-invariance passes to the extension by continuity. On {|x| < 1} the second term is G_x(dx − β du)², with the G_x of
  87:88. ✓
- n1. lem:tl5-cip-form (a) is stated for "a smooth metric g". P:26–28 apply it to "a smooth symmetric tensor field".
  - The proof of (a) supplies the missing step: the field is block diagonal in the coframe (du, dv, dy^A − b^A du), so it
    is nondegenerate.
  - The fixed copy says so (P:27–29).

**Against the appendix (C:134–139).**
- "Smooth on 𝒪 × S³, axes included": the approximant's fields are polynomials in x (Chebyshev T_k) times functions
  smooth on {ξ < 0}, so they are smooth on {ξ < 0} × ℝ.
- P = (2(1 + x)m − (1 − x)n)/3 and Q = (2(1 − x)n − (1 + x)m)/3 give 2P + Q = (1 + x)m and P + 2Q = (1 − x)n. Both vanish
  where the lemma needs them to, and b = (1 − x²)s is its β. ✓
- "A smooth Lorentzian metric of the class", "in double-null form": ✓. "Invariant under the T² action and under the
  reflections": G = O(2) × O(2) contains both. ✓
- The chart. The lemma is in (u, v), and the appendix's 𝒪 is in (ξ, v). u = −1 + a sinh ξ is a diffeomorphism of
  {ξ < 0} onto {u < −1}, which C:134–135 already invokes ("and the chart"). E1's "in the coordinates (u, v)" is enough. ✓
- n10. The lemma needs R > 0 on 𝒪 × [−1, 1]; C:122–123 says "R > 0 on … 𝒪 … of the (ξ, v)-plane", with R a function of
  x as well. The natural reading is the lemma's. This is outside the edits, and no edit is needed.

**lem:tl5-cip-axis (87:1221–1266) does not cover it.**
- Its (a) is the converse: from a smooth metric to smooth fields.
- Its (b) extends only the leaf metrics, for one parameter v ∈ J with ∂_v^j, j ≤ k.
- Neither part treats the shift (1 − x²)s∂_x, two parameters, the signature, the double-null form or the invariance of
  the full metric.
- lem:tl5-cip-form (b) has the invariance and the double-null form, but it assumes smoothness.
- So the statement is new. Its proof repeats that of lem:tl5-cip-axis (b) for the leaf part, which is harmless.

## 3. lem:tl5-hf-residual (P:64–181) holds

**(b), the decomposition.**
- The dual frame of (l, n̂, e_x, e_1, e_2) is (dv, 2Ω²du, e^ζ(dx − b du), e^A dφ1, e^B dφ2). ✓
- e^ζ = Re^(−S)/(2√w), e^(2ζ)b = R²e^(−2S)s/4, and e^(2ζ)b² = R²e^(−2S)ws²/4. ✓
- With γ₀ = dx²/(4w) + ((1 + x)/2)dφ1² + ((1 − x)/2)dφ2², the φ-terms leave R²((1 + x)/2)Δ₁dφ1² and R²((1 − x)/2)Δ₂dφ2².
  ✓
- K₁₂^♭ = X₁dX₂ − X₂dX₁ = |z₁|²dφ1 = ((1 + x)/2)dφ1, so ((1 + x)/2)dφ1² = 2(K₁₂^♭)²/(1 + x). ✓
- Computed (ricci_check.py): ρ Ric minus the right side of [[eq:tl5-hf-residual]] has every coordinate component below
  9.3 × 10⁻⁴¹ relative, at five random points. The components ρRic(e_a, e_b) for the pairs l1, l2, n1, n2, x1, x2, 12
  are 0. (The writer reports 7 × 10⁻¹⁵ in double precision.)
- The 𝒲_q are smooth: du, dv, dx, K^♭ and γ₀ are smooth on S³, and b is the smooth field of Block 1. ✓
- |K₁₂^♭|² = ((1 + x)/2)²e^(−2A) = (1 + x)e^(−2P)/(2R²), since K₁₂^♭ vanishes on E₀ and E₁. Computed (norm_check.py):
  the k-norm of 2R²(K₁₂^♭)²/ρ equals ρ⁻¹(1 + x)e^(−2P) to 12 digits at four random points. ✓

**(a).**
- In the chart z₁ = ξ¹ + iξ²: K₁₂^♭ = ξ¹dξ² − ξ²dξ¹, K₃₄^♭ = (1 − |ξ|²)dφ2, and γ₀(∂_ξ¹, ∂_ξ¹) = 1 + (ξ¹)²/(1 − |ξ|²). ✓
- The two values at ξ = (t, 0) and (0, t) are R²e^(−2S)f̃_xx/(1 − t²) and R²(e^(−2S)f̃_xx + Δ₁). Their difference is
  R²(Δ₁ − e^(−2S)f̃_xx t²/(1 − t²)), and it tends to 0 by the continuity of ρR̂ic(∂_ξ¹, ∂_ξ¹). ✓
- Computed: at u = −2.6, v = 1.3, Δ₁ = 1.44 × 10⁻³, 10⁻⁵, 10⁻⁷ at 1 + x = 10⁻⁴, 10⁻⁶, 10⁻⁸. Δ₁/(1 + x) tends to 14.439.
  Δ₂ behaves alike at x = 1. ✓
- Side result: e^(2P) = e^(−2S) at x = −1, so f̃_11 = f̃_xx there (report §1.2). ✓

**(c).**
- ℒ^J(r𝒲) = Σ_U (Z_U r)ℒ^(J∖U)𝒲, with the order of letters kept. I checked k = 2 term by term, and the induction holds.
  ✓
- T = ∂_v + c(∂_u + b∂_x) on functions of (u, v, x). ✓
- K_ab(x) = X_a∂_bx − X_b∂_ax with x = X₁² + X₂² − X₃² − X₄² gives the six values stated. ✓
- The coefficients a^U_α are polynomials in c, cb, the K_ab(x) and their Γ-derivatives, so they are smooth. ✓

**(d).**
- The vanishing of the u- and v-derivatives of the extension at x = −1 follows by the integral argument. ✓
- G(x)/(1 + x) = ∫₀¹ G′(−1 + t(1 + x))dt, and its α₃-th derivative is ∫₀¹ t^(α₃)G^(α₃+1). This gives the factor
  (α₃ + 1)⁻¹. The supremum over the open interval equals that over [−1, x], by continuity. ✓
- The second inequality: (1 + x)H^(α₃) = G^(α₃) − α₃H^(α₃−1). The first inequality with α₃ − 1 bounds α₃|H^(α₃−1)| by
  sup|G^(α₃)|. ✓
- Near x = 1 the signs are right, G(x) = −(1 − x)∫₀¹ G′(1 − t(1 − x))dt. ✓

**(e) and the order.**
- The quotient's terms with U ≠ {1, …, k} or |α| < k have |α| ≤ k − 1. The first inequality then costs one
  x-derivative, so order |α| + 1 ≤ k.
- The terms with U = {1, …, k} and |α| = k have ℒ^∅𝒲_q = 𝒲_q, whose norm carries the factor 1 + x. The second inequality
  then gives 2 sup|a^U_α ρ⁻¹e^(−2P)| sup|∂^αΔ₁| at order k.
- So the top-order weight argument is right. The bound uses derivatives of order at most |J| of the f̃_ab, of Δ₁ and of
  Δ₂. By Leibniz, the derivatives of Δ₁ and Δ₂ are derivatives of f̃_11, f̃_22 and f̃_xx and of the k-jets of P and Q.
- The residual enters chapter 87 only as |ℒ^J(2R̂ic)|: with |J| ≤ N − 1 in ϱ (87:4308, and with N = 4 by
  lem:tl5-hf4-linfty, 87:4743), and with |J| ≤ N in s_N (87:4104). So K = N certified derivatives suffice. The
  certificate's suprema range over x ∈ [−1, 1] (prop:appc-element-bound). ✓
- n2. (e) says the supremum is "replaced by the bound of the first inequality of (d)". That bound depends on x. The fixed
  copy states the number used: (α₃ + 1)⁻¹ times the supremum of |∂^α∂_xΔ₁| over V × (−1, 1).
- n3. The closing paragraph cites ϱ of lem:tl5-hf-linfty (N ≥ 5) only. The appendix works at level four, whose ϱ is that
  of lem:tl5-hf4-linfty, the same quantity with N = 4. The fixed copy adds it.
- Coefficients "built from c …, X … and the jets of order at most N" is right: ℒ_T^N dx involves the N-th derivatives of
  b. ✓

**The hypothesis in the appendix.**
- lem:appc-regular writes the eight f̃_ab as polynomials in x and the 2-jets, divided by R, Ω² and e^S.
- For the approximant these expressions are smooth on an open set containing 𝒪 × [−1, 1], where R > 0. So the f̃_ab
  extend with all derivatives. ✓
- n4. Placement item 4 says the expressions are "smooth on {ξ < 0} × ℝ". They divide by R, which is assumed positive
  only near 𝒪 × [−1, 1]. The fixed copy says so (P:204–206).

**The printed sentence (C:1208–1209) and E5.**
- Read at points with |x| < 1, the sentence is trivially true. The components of Ric(ĝ) are combinations of the f_ab, but
  with coefficients such as 1/(1 + x) that are unbounded at the axes.
- In the sense the certificate needs, bounded up to the axes, nothing in the paper establishes it. [[eq:tl5-hf-residual]]
  shows why it is not immediate: the quotients Δ₁/(1 + x) and Δ₂/(1 − x).
- So the writer is right that the sentence is not usable as printed, and right to replace it by a bound by suprema. That
  bound is what lem:tl5-hf-residual (e) proves, and it suffices.
- n8. The report goes further (§1.2): "in the sense the certificate needs it does not hold pointwise".
  - That is not shown. The x-component of the contracted Bianchi identity contains E(A)(Ric_xx − Ric_11) with
    E(A) = e^(−ζ)(A°_x + 1/(2(1 + x))). It could express (f̃_xx − f̃_11)/(1 + x) near x = −1 through first derivatives of
    the f̃_ab with bounded coefficients.
  - Together with the (1 + x) weight at top order, that might give a pointwise bound of the same order. The hedged
    sentence of the report ("of the same order") is true.
  - Nothing in the paper text depends on this.
- n5. E5 says the Lie derivatives "are bounded on U_ij by explicit combinations of the suprema over U_ij of these
  derivatives and of the fields' jets".
  - What (e) gives is sums of products. One factor is a supremum of a derivative of an f̃_ab (or of Δ₁, Δ₂, which Leibniz
    reduces to these). The other is a supremum over U_ij × S³ of an explicit function of the jets, the point and c, such
    as |a^U_α ℒ^(J∖U)𝒲_q| with ρ⁻¹ = √72/R⁴.
  - Such a supremum is not a combination of suprema of the jets: an upper bound for R does not bound 1/R.
  - Corrected E5: "bounded on U_ij by sums of products of the suprema over U_ij of these derivatives with suprema there
    of explicit functions of the fields' jets and of the point".
  - The weight μ^(|I|/2) is a scalar factor. ✓

## 4. Marker 3: the weight is defined by the citations; the target is not defined everywhere

**The citations define what the appendix uses.**
- prop:tl5-hf-linear (87:3863) defines Φ_o, Φ_i and φ from continuous rates a_o, a_i ≥ 0.
- def:tl5-hf-norm (87:4419) fixes admissible rates for (𝔅_N, E_o^N, E_i^N) and φ as there.
- def:tl5-hf4-constants (87:4808) does the same at level four.
- The setting passes from def:tl5-hf4-constants to thm:tl5-hf4 (87:4965, "rates a_o, a_i as in
  [[def:tl5-hf4-constants]]"), through to thm:tl5-hfj4 and thm:tl5-hfpsi4. Its hypothesis (b) asks (1 − ϑ₁)a_o and
  (1 − ϑ₂)a_i to be admissible.
- The appendix uses only that φ is defined, and e^(−φ/2) ≤ e^(−φ_ij/2). The monotonicity of φ is not needed. ✓
- Which rates each case takes belongs to [[pending:computational-appc-targets]], as the report says.

**m3: the minimum runs over points where φ is not defined. The writer's observation is right, and I find it a real
defect.**
- φ is defined on D̄ ∩ {τ₁ ≤ u*, τ₂ ≤ v*} (lem:tl5-hf-identity, 87:3737–3738), which is the tilted domain D^κ of
  87:2060. Φ_o lives on [−10, u*].
- The last ξ-element's use interval reaches the upper end u* of the region, for every v ∈ [c′_(j−1) − d′, 7/2]. There
  τ₁ = u* + κ′(v − 1/2) > u* for v > 1/2, as κ′ > 0.
- So "φ_ij := min over U_ij of φ" names values that do not exist.
- The weighted norm and its source term ε_w = 𝒮[…] are integrals over faces in D^κ. So the restricted minimum is what
  the argument after [[eq:appc-target]] uses, and that argument is unchanged.
- An element can even miss D^κ entirely. For (1, D*), the corner (u, v) ≈ (−1.485, 1.9625) of element (3, 2) has
  τ₂ = 1.9625 + 8.515κ, which exceeds 7/2 when κ > 0.181, and κ may be as large as 1/4. The fix covers that case.
- The fix, E6, rewrites C:1213–1217. The display becomes "φ_ij := min of φ over the points of U_ij in the tilted domain",
  and the sentence cites [[def:tl5-wg-domains]].
- It does not write "D^κ". In this appendix κ is the contact order (C:113, κ = 4; rem:appc-contact), so "U_ij ∩ D^κ", the
  report's suggestion, would read as D⁴.
- E6 adds one line.

**m2: τ₁ and τ₂ have another meaning in the appendix.**
- E5 writes "φ = Φ_o(τ₁) + Φ_i(τ₂) of [[prop:tl5-hf-linear]]". In the appendix, τ₁ := (t − t_c)/t_h and
  τ₂ := (σ − σ_c)/σ_h are the Chebyshev variables. They are introduced in lem:appc-reexpand (C:1029) and used through
  prop:appc-element-bound (C:1155), a page before sec:appc-norm.
- The corrected E5 drops the formula: "the weight φ of the weighted norm, formed as in [[prop:tl5-hf-linear]] from its
  admissible rates a_o, a_i".

## 5. Marker 4: the reduced remark

**The new remark is true and nothing else relies on the removed part.**
- The new text keeps the last two sentences of the old one. Its antecedent comes from C:153 ("The rule follows the
  characteristic initial value problem … cell by cell") and C:666 ("they stand for ∂_u∂_vR, …").
- "Stand for" is this appendix's gloss for named numbers (C:252, 313, 351). So the remark claims nothing unproved, and
  its last two sentences keep their heuristic standing, as in the old text. "Neither the definition of ĝ nor its
  certificate uses it" stays true.
- The removed part (the identity, the divisibility by 1 ± x) is cited only from C:667, where (c) of def:appc-cell glosses
  its outputs with "([[rem:appc-rhs-origin]])". It is not cited anywhere in the chapters.
- After E2 that citation points to a remark that repeats the gloss and gives its purpose. That is harmless, and I propose
  no edit.
- n6. The new remark says "through (c)" with no definition named. In a remark after a whole subsection (C:688–691), the
  reader has to guess that it is (c) of [[def:appc-cell]]. The corrected E2 names it.
- The writer's decision not to state the identity (STYLE §1) is right. Its only support is the private exact check at
  random points.

## 6. Markers 5 and 6: the references

**[IEEE19].**
- The IEEE SA page (standards.ieee.org/ieee/754/6210) gives the following. Title "IEEE Standard for Floating-Point
  Arithmetic", Active Standard, superseding 754-2008. Board approval 2019-06-13, published 2019-07-22. Committee C/MSC
  (Microprocessor Standards Committee), IEEE Computer Society.
- The Crossref record of 10.1109/IEEESTD.2019.8766229 gives the following. Type standard, publisher IEEE, location
  Piscataway, NJ, USA. Standards body "Microprocessor Standards Committee of the IEEE Computer Society", approved
  2019-06-13, ISBN 978-1-5044-5924-2.
- The entry matches both. ✓

**[NIST15].**
- The CSRC page (csrc.nist.gov/pubs/fips/180-4/upd1/final) gives the following. "Secure Hash Standard (SHS)", FIPS
  180-4, author National Institute of Standards and Technology, published August 2015 (final 08/04/15). Institution U.S.
  Department of Commerce, DOI 10.6028/NIST.FIPS.180-4. Planning note: NIST has decided to revise it.
- The title page of the PDF says: Information Technology Laboratory, NIST, Gaithersburg, MD 20899-8900, August 2015,
  U.S. Department of Commerce.
- Crossref gives type report, publisher NIST (U.S.), location Washington, D.C., issued 2015.
- n7. "U.S. Department of Commerce, Gaithersburg, MD" puts the Department in Gaithersburg. The corrected entry has
  "Washington, DC", the location of the DOI's record. It could instead name NIST as publisher at Gaithersburg.

**Format and order.**
- The entries follow chapter 98's form ("- [KEY] Authors, *Title*, venue, publisher, place (year). doi:…") with
  two-space continuation lines.
- Titles of standards are in their published capitals, like [DLMF].
- The order of chapter 98 ignores case. [HV24] < [IEEE19] < [IK03] and [MP86] < [NIST15] < [Poi02] are right.
- "Floating-Point" is in the references, which are exempt from the word list (lint `refs`). The lint confirms it.
- E3's "the IEEE standard [IEEE19]" and E4's "the Secure Hash Standard [NIST15]" read correctly.

## 7. The edits

**m1: the report's blocks are not byte-exact.**
- E1 and E4 occur verbatim once.
- E2, E3 and E5 do not occur as printed. Neither do P1–P3. The report rewrapped them to its four-space indentation; for
  example, E3's old text is one line of the file (C:716) but two lines in the report.
- Each occurs exactly once after whitespace is normalised. The writer's scratch appc_edits.py holds the exact strings,
  and each occurs once. The writer's checks used those, so the report's figures stand.
- An integrator copying the report would find no match. EDITS.md gives every block with the file's own line breaks, and
  a round trip from it reproduces the md5s below.

**Reading in place.**
- E1 reads correctly ("([[lem:tl5-cip-fields]], in the coordinates (u, v)); its form is the double-null form, …").
- E2, as corrected (§5), reads correctly.
- E3 and E4 read correctly.
- E5, as corrected (§3, §4), reads: "… are bounded on U_ij by sums of products of the suprema over U_ij of these
  derivatives with suprema there of explicit functions of the fields' jets and of the point (Lemma 57.126, whose
  hypothesis on the f̃_ab holds by Lemma C.28). With the weight φ of the weighted norm, formed as in Proposition 57.121
  from its admissible rates a_o, a_i (Definition 57.143; at level four those of Definition 57.154 and (b) of
  Theorem 57.288), the target of element (i, j) is". I checked this in the assembled text.
- E6 follows (§4).

**The optional edits.**
- P1–P3 are right as Placement and crosswalk notes.
- n9. P2's new text says the entries are added "(item 3)". The report says item 3 "should also say" so, but gives no
  edit. P4 adds that sentence to item 3, with the merge order of P-APPCPEND.
- P5 updates eq:appc-target's crosswalk note for E6.

**Results after the corrected edits.**
- P-APPC2 after E1–E6: md5 c54cb18e, 1,456 lines.
- With P1–P5 and the renumbered rows: md5 9986b695, 1,452 lines.
- Chapter 98 after R1–R2: md5 41ba2c47, 201 lines.

## 8. Findings

| id | where | finding | fix |
|---|---|---|---|
| m1 | report §2.1, §2.3 | E2, E3, E5, P1–P3 printed rewrapped; not byte-exact | EDITS.md, exact blocks |
| m2 | E5 | φ = Φ_o(τ₁) + Φ_i(τ₂) clashes with the appendix's Chebyshev τ₁, τ₂ (C:1029–1155) | E5: "formed as in …" |
| m3 | C:1213–1217 | φ_ij is a minimum over points where φ is undefined (τ₁ > u* on the last ξ-elements) | E6 |
| n1 | P:26–28 | lem:tl5-cip-form (a) cited before the field is shown to be a metric | fixed copy P:27–29 |
| n2 | P:103–109 | (e): the replaced supremum depends on x; the number used is not stated | fixed copy P:104–110 |
| n3 | P:177–181 | the level-four ϱ (lem:tl5-hf4-linfty) not cited | fixed copy P:178–182 |
| n4 | P:204–205 | the regular expressions divide by R; "smooth on {ξ < 0} × ℝ" is too wide | fixed copy P:205–206 |
| n5 | E5 | "combinations of the suprema … of the fields' jets": suprema of functions of the jets | E5 corrected |
| n6 | E2 | bare "(c)" | E2: "(c) of [[def:appc-cell]]" |
| n7 | [NIST15] | "U.S. Department of Commerce, Gaithersburg, MD" | R2: "Washington, DC" |
| n8 | report §1.2 | "does not hold pointwise" not shown (the Bianchi identity is a candidate) | none (report only) |
| n9 | P2 | "(item 3)" points to a sentence item 3 lacks | P4 |
| n10 | C:122–123 | "R > 0 on 𝒪" for a function of x; the lemma needs 𝒪 × [−1, 1] | none needed |

## 9. The fixed copy and the corrected edits

**scratchpad/rappcpend/P-APPCPEND.fixed.md**, md5 2bbf80829709e0488cebadb5d54be881, 222 lines.
- It was made by scratchpad/rappcpend/work/mkfixed.py from the reviewed file. The script makes exact string replacements
  and reflows only the paragraphs it changes, at 120 characters, never starting a line with a Markdown marker.
- It applies n1 (one line longer), n2, n3 and n4, and updates the crosswalk rows to 6, 65, 82, 95. Nothing else changes.
- Merged by its Placement with EDITS.md, chapter 87 becomes 9,641 lines (md5 0061f4d3). The numbering is the same as the
  writer's: Lemma 57.46, Lemma 57.126, (57.70), (57.71), 380 numbers moved. The three checks give exactly the seven
  computational markers (§1).

**scratchpad/rappcpend/EDITS.md**.
- It holds E1–E6 for P-APPC2, R1–R2 for chapter 98, the optional P1–P5, and the crosswalk renumbering. Every block is
  exact.
- E1, E3 and E4 are the writer's. E2 and E5 are corrected (n6; m2, n5). E6, P4 and P5 are new. R2 changes the location
  (n7).
- The sources are scratchpad/rappcpend/work/edits_fixed.json and merge.py.
