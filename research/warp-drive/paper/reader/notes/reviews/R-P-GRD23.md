# R-P-GRD23: an independent review of proofs/P-GRD23.md (sec:tl5-hftheta)

**File reviewed.** research/warp-drive/paper/reader/proofs/P-GRD23.md at 2a368a83 (branch ccr-af9edcf6-9a60sz), md5
78ac78bb46c5f1c6dc3b6b319504f097, 510 lines. Its parts are:
- the chapter text, P:1–250, with P:251 blank (15 labels);
- the Placement, P:252–280;
- the Comparison, P:281–492;
- the crosswalk rows, P:494–510.

The writer's report is notes/reports/P-GRD23.md, the program and records are under scratchpad/p23n/ (read only), and
G0w (notes/reports/G0w.md, records under scratchpad/g0w/) is the measurement the section builds on. R-P-GRD22 gives the
form of this reading. Citations are P:n for the proof file and 87:n for the chapter.

**Base.** chapters/87-ten-l5.md, md5 0061f4d3deae09ebbf6d111c205f4fc6, 9641 lines. It is the same at 56924576 (the
base the Placement names), at 2a368a83 (the brief's HEAD) and at cd075863, the branch head while I read: that commit adds
only eight lines to notes/DECISIONS.md.

**Verdict: CONFIRMED WITH THE FIXED COPY.** 0 Major, 3 minor, 12 nits.
- **lem:tl5-hftheta-quasi is right, and its factors are the least ones.** I checked the frame values, the form of B, the
  rank-one reduction and eq:tl5-hftheta-identity symbolically (sympy, my own script), both discriminants and both
  factorisations of 𝔪₀, 𝔪₁, and the equality case. A numerical maximisation of the ratio over random rank-15 data and
  random H reaches θ̂ to 3 × 10⁻¹⁰ from below and never exceeds it (§2).
- **lem:tl5-hftheta-small is right in its substance.** I walked the chain from thm:tl5-hfy to thm:tl5-hfpsi4 and
  thm:tl5-hfpsi. After Step 1 of thm:tl5-hfy, which forms Σ_* with 𝔰₁^v itself, 𝔰 ≤ 𝔰₁^v enters only through
  𝔰 ≤ 𝔰_♭ (|H| ≤ 1/8 and 𝔰 ≤ 1 with it), |H| ≤ 𝔥 < 1 in the recoveries, and the products with the constants of
  absorption. Every constant from thm:tl5-hfz on is formed with explicit factors 1/(1 − 𝔵^z), 1/(1 − 𝔵^ψ) and
  1/(1 − 𝔵^ψ_q), never with a number that needs 𝔵 ≤ 1/4. That includes level four's persistence P(4). The numbers
  𝔰₁^v ≤ 1/16, 𝔵 ≤ 1/4 and 𝔵^z ≤ 1/6 enter only comparisons. The record's claim that freeing the threshold needs every
  absorption redone (P-GRD22's report §1 (e)) is indeed wrong (§3).
- **lem:tl5-hftheta-rec is right.** The record's own induction (87:5736–5746, 6207–6215) is already on |C|, and every
  second derivative in 𝔑′_C is of a shorter word. So lem:tl5-hfpsi-nl is a valid step, and the fixed point
  X^Θ = (L_X + 2𝔵^ψ 𝒥_g)/(1 − 𝔵^ψ) closes it. The parts with ϱ keep 𝔵^z through the factor 𝔵^z P (§4).
- **The cap 𝔰_♭ in place of 𝔰_♭/2, the definition, both theorems and the containment hold** (§5, §6).
- **The gains are real figures of the writer's runs.** Every figure of the Comparison was reproduced from the records:
  +0.754 / +0.714 / +0.582 / +0.772 at level six and +0.161 / +0.022 / +0.561 / +0.536 at level four. The program with
  its switches off reproduces G0w's record in all 6,648 leaves (my run of the writer's comparer). Its switches implement
  what the theorems allow. Every deduced figure checks (§7).
- **The minor findings.**
  - m1: lem:tl5-hftheta-small states that each lemma holds with 𝔰₁. That includes the comparisons of lem:tl5-hfz-abs and
    lem:tl5-hfz-c1, which fail for larger 𝔵 and which its own proof sets apart.
  - m2: the Remark says the recovery constants are unchanged, two sentences after listing 𝔨_♯ and (1 − 𝔰₁)⁻¹ among the
    costs of a larger 𝔰₁.
  - m3: the Comparison calls the fourth switch (lem:tl5-hftheta-rec) "a price, not a theorem". It is drafted as a lemma,
    and the headline figures include it.
- **The nits.** Three are in the chapter text only: the Remark's cost list, the k₁^D of 𝔩_D, and "(b)" in the proof of
  thm:tl5-hftheta4. Two touch both the chapter text and the notes: 1/(1 − x), and the equality clause of
  thm:tl5-hftheta4. The other seven are notes-only: B in the letter note, P-RIG0's order, two line citations, G0w's
  flag, the 𝔰_♭ grid, the deduced against computed figures, and the split at its grid's end.
- A tested fixed copy applies all fifteen. The chapter text keeps its 250 lines, so no crosswalk line moves.

## 1. Mechanics

The scratch tree is `git archive 2a368a83` of paper/reader. The Placement is applied by my merge script, adapted from
R-P-GRD22's. It reads item 2's old and new texts from the proof file itself, and checks that the old text occurs once
and ends the chapter. The script is
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpgrd23/tools/merge.py.

- **Placement.**
  - Item 2's two old lines occur once, at 87:9640–9641, and they end the chapter.
  - The pointer line has 109 characters, as stated. It follows the pattern of 87:9334.
  - The chapter becomes 9,893 lines. Its lines 9644–9893 are P:1–250 byte for byte, and its lines 1–9641 are unchanged.
- **Checks** (merged tree):
  - `python3 lint.py --chapters`: 62 files, 5,427 labels, 0 hits;
  - `python3 assemble.py --check`: 0 problems;
  - the in-memory assembled lint: `[] 0`.
- **Numbers.** 0 of the 5,412 existing numbers change. The 15 added are Section 57.37, Lemmas 57.291–57.293, Definition
  57.294, Theorems 57.295–57.296, Remark 57.297 and the displays (57.209)–(57.215), as stated.
- **Form.**
  - Chapter-text lines are at most 120 characters, also after the labels resolve. The notes are at most 121, apart from
    the rows.
  - No wrapped line of the chapter text starts with a forbidden marker.
  - The 15 labels are lowercase. The 15 rows are in order, ASCII, four tab-separated columns, and each row's line holds
    its label.
  - The chapter text names no file or program and contains no code and no AI language.
- **P-RIG0.** At 2a368a83, proofs/P-RIG0.md (sec:tl5-hfxi, adopted, not merged) is also placed after
  rem:tl5-hfpsi-what, and its Placement item 4 proposes P-GRD23 first. P-GRD23's Placement does not mention it (n4).

## 2. lem:tl5-hftheta-quasi (P:25–82) holds, with its least factors

**The setting.**
- With F = (E₀, E₁, f₁, f₂, f₃) (def:tl5-hf-frame), du(E₀) = −du(E₁) = c/|T| and dv(E₀) = dv(E₁) = 1/|T|
  (87:4559–4560).
- τ₁ = u + κ′(v − 1/2) and τ₂ = v + κ(u + 10) (87:2113), so dτ₁ = du + κ′dv and dτ₂ = dv + κdu.
- So t₀ = ℓ₊ + ℓ₋ and t₁ = ℓ₋ − ℓ₊, with (ℓ₊, ℓ₋) = (c, κ′) or (κc, 1), and t_j = 0. ✓
- B_MN is dτ(𝔟) written in frame components, H symmetric. ✓
- By lem:tl5-hf-densities, e_o = cΩ̂²(|w₊|² + |∇̸Ψ|²) + 2Ω̂² z̲|Ψ|² and e_i = Ω̂²(|w₋|² + |∇̸Ψ|²) + 2Ω̂² z|Ψ|². So the two
  densities are at least Ω̂²𝒫 with the stated coefficients, with equality where Ψ = 0. ✓
- |H| is the k-norm, Σ(H^MN)², F being k-orthonormal. ✓

**The rank-one reduction.**
- B is linear in the Gram matrix ⟨V_M, V_N⟩ = Σ_i y^(i)_M y^(i)_N over an orthonormal basis of the symmetric 2-tensors.
  So B = Σ_i B(y^(i)), with B(y) = (ỹ yᵀ + y ỹᵀ)/2, and 𝒫 = Σ_i 𝒫(y^(i)). ✓
- The triangle inequality for the Frobenius norm ("Minkowski") reduces the claim to one y. |B(y)|² = (|ỹ|²|y|² +
  (ỹ·y)²)/2. ✓

**The identity** (my script
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpgrd23/work/ident.py,
sympy 1.14, computed).
- Checked exactly:
  - the formula for |B(y)|²;
  - ỹ₊, ỹ₋ and 𝒫 in the coordinates y_±;
  - eq:tl5-hftheta-identity itself;
  - 𝔪₀ = (x + 2z)(x − z)² + 2xz²;
  - 𝔪₁ = x²z(x − z)² + x⁵ + x²z³ + xz⁴ + z⁵;
  - 4ac − (2b)² = 8ℓ₊ℓ₋(ℓ₊ − ℓ₋)²(ℓ₊ + ℓ₋)²(ℓ₊² − ℓ₊ℓ₋ + ℓ₋²) for 𝒬₀;
  - 4ac − (2b)² = 4ℓ₊ℓ₋(ℓ₊ − ℓ₋)²(ℓ₊ + ℓ₋)⁴(ℓ₊² + ℓ₋²)² for 𝒬₁.
- The diagonal coefficients ℓ₊𝔪₀(ℓ₊, ℓ₋), … are positive. So 𝒬₀, 𝒬₁ ≥ 0, the right side is nonnegative, and
  |B(y)| ≤ (θ̂/2)𝒫(y). ✓
- θ̂ is (c² + κ′²)/(2cκ′) and (1 + κ²c²)/(2κc) at the two pairs. ✓

**Attained.**
- At y′ = 0, ℓ₊y₊ = ℓ₋y₋ ≠ 0 the right side vanishes, and |B|² − (θ̂/2)²𝒫² = 0 symbolically, with 𝒫 = 2ℓ₊ℓ₋(ℓ₊ +
  ℓ₋) > 0.
- Ψ(p) = 0 with V_M = y_M ξ₁ (any first jet is realised), and H := B(y). Then the Cauchy–Schwarz step is an equality.
  So (a)'s "cannot be replaced by smaller numbers" holds at every point, H ≠ 0. ✓
- Numerically (numcheck.py, computed): over 4,000 random draws (ℓ₊, ℓ₋ over e^(±6), Gram ranks 1–15, random H),
  computed from the definition of 𝔟 directly, the ratio 2|dτ(𝔟)|/(θ̂|H|𝒫) is at most 0.575. BFGS maximisation
  reaches 0.9999999997.

**(b), (c).**
- (2√2 + 1)θ̂ = (√2 + 1/2)(ℓ₊² + ℓ₋²)/(ℓ₊ℓ₋) ≤ (√2 + 1/2)(ℓ₊ + ℓ₋)/m, as m² ≤ m m′. For τ₂, min(κc, 1) = κc, since
  κ ≤ 1/4 and c < 1/2. Over 10⁵ draws the ratio (2√2 + 1)θ̂/old reaches 0.99999988 (equality at ℓ₊ = ℓ₋). ✓
- 𝔰_(θ,Θ) ≥ (2√2 + 1)𝔰_(θ,v) follows pointwise and through the infima. ✓
- lem:tl5-hfv-close uses lem:tl5-hf-quasilinear (b) only through the two face bounds (87:6343–6349). These are the face
  densities (1 − ϑ_i)ε_i and eq:tl5-hfv-dphi. So (c) holds with θ̂_i|H|. ✓
- The persistence lemmas use the same two bounds and the rates (87:4689–4730, 5049–5137, thm:tl5-hfv's last sentence).
  So the persistence paragraph of thm:tl5-hftheta4 is right. ✓

**"ϑ cannot be made larger"** (P:385–386 and the report). The face densities need ϑ_i < 1, and lem:tl5-hfv-close
already allows ϑ_i ∈ (0, 1) with η = 1 − max ϑ − 𝔯. In that sense the range is maximal. The pointwise form (P:393–394,
§4) is a different statement, correctly left undrafted.

## 3. lem:tl5-hftheta-small (P:84–106): the chain audit

**Σ_* with 𝔰₁^v itself.**
- thm:tl5-hfy forms Σ_* := {σ : 𝔰 ≤ 𝔰₁^v on D^κ_σ} (87:6553–6557).
- thm:tl5-hfz repeats it (87:6749–6750). thm:tl5-hfc (i) uses "the argument with Σ_* of the proof of thm:tl5-hfy"
  (87:7779), and so do thm:tl5-hfn (87:8365–8366) and thm:tl5-hfr (87:8720).
- The open-closed argument needs only 𝔰(p) ≤ 𝔰_* < 𝔰₁^v and η₀ < 𝔰₁^v. The factor 1/2 of 𝔰₀/2 served only the
  pre-hfy Step 1 (87:4644, 5015). ✓

**The uses of the smallness after thm:tl5-hfy.** These are the three of the proof, and I found no fourth.
- (i) 𝔰 ≤ 𝔰_♭, |H| ≤ 1/8 and 𝔰 ≤ 1, as lem:tl5-hfy-abs says (87:6541–6543).
  - The counts: 𝔰^(q−2) ≤ 𝔰_♭ (87:5289, 7545), and 1 + |H| ≤ 𝔤₁ (87:5691, 7725–7728).
  - lem:tl5-hfc-h, lem:tl5-hfq-m and lem:tl5-hfpsi-count (𝔰(p) ≤ 𝔰_♭).
  - lem:tl5-hf-quadratic needs 𝔰 ≤ 1/8.
  - lem:tl5-hf-recovery needs |H| ≤ 1/4 (8/5 = (4/3)(6/5)).
  - "it uses only 𝔰 ≤ 𝔰_* < 𝔰₁ ≤ min(1/16, 𝔰_θ)" at 87:5545, 5567, 5903, 6123 and 6302 serves |H| ≤ 1/8 only.
- (ii) |H| ≤ 𝔥 in lem:tl5-hfz-rec, lem:tl5-hfk-rec and lem:tl5-hfr-rec. All three are stated for 𝔥 ∈ [0, 1).
  - For lem:tl5-hfr-rec, 𝔨_T(υ)² ≥ 𝔨_♯² − 3𝔨_tr² > 0 for every 𝔥 < 1 (87:8455).
  - Its K_rec^r, 𝔨_tr, 𝔨_T and 𝔨_R are nondecreasing in 𝔥.
  - The "≤ 1/16" at 87:6655 is used only to apply lem:tl5-hfz-rec.
- (iii) The absorptions.
  - From thm:tl5-hfz on, "the constants with index z are the constants of thm:tl5-hfy formed with … 𝔵^z … in place of …
    𝔵" (87:6639–6641). Every constant is written with 1/(1 − 𝔵^z): 𝔩, C_(1,ϱ)^z (87:6633–6636), 𝔩_D, 𝔩_J (87:6832–6833),
    𝔩(𝔙) (87:7107), ς_t (87:7142), λ_t (87:7197), ε^z, ε^l (87:6735, 7599), the routes (87:7934–7935) and P_ϱ.
  - Then 𝔵^ψ and 𝔵^ψ_q enter the factors in front of the maxima (87:9522–9530). So 𝔵 itself, which can exceed 1 when
    𝔵^z < 1 (𝔵^z ≤ (5/7)𝔵 for 𝔰₁ ≤ 1/8), appears in no constant of the theorems acted on.
  - Each closing is an identity of the form L + 𝔵(2X + R) = R, 𝔰_g ≤ m + 𝔵𝔰_g or t ≤ 1 + 𝔵t, with finite left sides.
- The ϱ term of Step 2 enters the theorems' proofs, not the lemmas, as 𝔰₁(1 − 𝔵^z)⁻¹𝔤_ϱk₂^zϱ. The definition re-forms
  it with 𝔰₁. ✓

**Where 𝔵 ≤ 1/4, 𝔵^z ≤ 1/6 and 𝔰₁^v ≤ 1/16 are used.**
- In lem:tl5-hfz-abs's "Moreover" (87:6647–6648, 6660–6661).
- In lem:tl5-hfz-c1's comparison (87:6723–6729).
- In the theorems' last claims.
- In remarks (87:6468, 6758).
- Nowhere in a bound. ✓

**Level four's persistence.**
- P(4) (87:5064–5067) needs a pointwise bound of |D̂²Ψ_B|, |B| ≤ 3, by a constant times 𝒥₁ + ϱ.
- thm:tl5-hf4t (87:6135–6137) replaced eq:tl5-hf4-m2 by the bound of M_g^(3), and "that proof needs only some such
  bound". thm:tl5-hfc (ii) (87:7781–7784) keeps it.
- Under 𝔰 ≤ 𝔰₁ on D^κ_s, lem:tl5-hfz-abs in the forms of lem:tl5-hfq-theta gives it with (k₁ + 2𝔵^z)/(1 − 𝔵^z) and
  k₂^z/(1 − 𝔵^z), both finite for 𝔵^z < 1, as (5/8)(1 − 𝔰₁)⁻¹k₃^♮(μ) ≤ (5/8)(1 − 𝔰₁)⁻¹k₃^♮(ν).
- At N ≥ 6 the step to level m recovers in increasing |B| with |H| ≤ 1/8 only (87:4704–4710). ✓
- The other conclusions (|h|_k̂ < κ_m/2, ε ≤ ε_𝔰𝔰_*) use no smallness beyond c_*κ_m/2 (lem:tl5-hf-conversions). ✓

**The statement (m1).** The proof is right about the bounds. But the conclusion, "each lemma … holds with 𝔰₁ in place
of 𝔰₁^v", also covers the lemmas' comparisons:
- lem:tl5-hfz-abs's "𝔵^z ≤ 2𝔵/3 ≤ 1/6": the first inequality needs 𝔰₁ ≤ 1/16, and the second needs 𝔵 ≤ 1/4.
- lem:tl5-hfz-c1's "C₁^z ≤ C₁^x and C_(1,ϱ)^z ≤ C_(1,ϱ)" go through (k + 2𝔵)/(1 − 𝔵) ≤ 2(k + 1), which holds only for
  𝔵 ≤ 1/2, and are meaningless for 𝔵 ≥ 1.

The proof itself sets these apart (P:104–106).

## 4. lem:tl5-hftheta-rec (P:108–129) holds

- **Every second derivative in 𝔑′_C is of a shorter word.**
  - The subtracted term H^(αβ)D̂_αD̂_βΨ_C is absorbed by the recovery's (1 − 𝔥) (lem:tl5-hfz-rec).
  - The terms H^(αβ)D̂_αD̂_βΨ_J have |J| < |C|.
  - In a monomial of 𝔑_J a second derivative D̂²Ψ_K has |K| ≤ |J| − b, and |K| < |C| even in the exceptional case, which
    has b ≥ 1 for J = C (87:5340–5341, 5743, 9446–9450).
  - So lem:tl5-hfpsi-nl needs its hypothesis only for |C′| < |C|.
  - The record's own inductions (87:5736–5746 and 6207–6215) are already by induction on |C|. The denominators 1 − 𝔵^z
    come from closing them with one bound R_C for all lengths, the shorter words being bounded by R_C as well.
- **The step.**
  - With w_(C′) = ω^((|C|−|C′|)/2) w_C (w_C = 1, μ^(−(|C|+1)/2), ν^(−(|C|+1)/2) for ω = 1, μ, ν), the hypothesis
    for the shorter words is exactly lem:tl5-hfpsi-nl's, with X := X^Θ and P := w_C P.
  - The linear part of lem:tl5-hfz-rec splits as k₁^D μ^(−(|C|+1)/2)𝒟_g + (k₁^(j,μ,p) − k₁^D)μ^(−(|C|+1)/2)𝒥_g +
    w_C k₂^z ϱ(p), as in lem:tl5-hfp-abs (b) (87:6873–6884), w_C ≥ 1.
  - X^Θ(1 − 𝔵^ψ) = k₁^D𝒟_g + (k₁ − k₁^D + 2𝔵^ψ)𝒥_g and P(1 − 𝔵^z) = k₂^zϱ. So the sum is μ^(−(|C|+1)/2)X^Θ + w_C P. ✓
  - The base |C| = 0 has no shorter word. ✓
- **Every option.** lem:tl5-hfpsi-nl is stated with ω = 1 for option (a), μ for option (b) and ν at level four. The
  part with P carries 𝔵^z formed with k₃^♮(ω), the chosen set's constant of absorption. ✓
- **The form of lem:tl5-hfr-face (a).** It recovers through lem:tl5-hfr-rec (c), with K_rec^r in place of 𝔨_♯K_rec.
  The same induction closes with k₁^(D,r) and k₁^r. ✓
- **The uses.**
  - The X-part sites are those lem:tl5-hfy-abs lists (87:6534–6539) and their later forms. Those are 𝔨_A, λ_t^μ and
    λ_t^(μ,2), the 𝔩 forms through 𝔐 in the proofs of lem:tl5-hfp-words, lem:tl5-hfu-fam and lem:tl5-hfr-face (b), and
    the forms with 𝔨_Γ.
  - I found no other constant built on the X part of the bound with 1 − 𝔵^z. C₁^z's 𝔩 is replaced by C₁^p from
    def:tl5-hfp-constants on.
  - For lem:tl5-hfu-fam, X^Θ ≤ (k₁^(j,μ,p) + 2𝔵^ψ)𝒥_g/(1 − 𝔵^ψ), as 𝒟_g ≤ 𝒥_g. That gives the definition's
    n^(1/2)𝔵^ψ(k₁^(j,μ,p) + 2)/(1 − 𝔵^ψ). ✓
  - The parts with ϱ (P_ϱ, C_(1,ϱ), ς_t, the products' and ε's terms) keep 𝔵^z. ✓

## 5. The cap 𝔰_♭ in place of 𝔰_♭/2

- Nothing after thm:tl5-hfy uses 𝔰₁^v ≤ 𝔰_♭/2.
  - The only appearance of 𝔰_♭/2 is rem:tl5-hfw-what (87:6468), a remark before hfy.
  - The counts need 𝔰 ≤ 𝔰_♭ at their points: 87:5289, 7545, and 𝔤₁ = 1 + 2𝔰_♭ at 87:5620, 5691, 7725–7728.
  - lem:tl5-hfc-h needs 𝔰(q) ≤ 𝔰_♭.
- 𝔰_♭ ≤ 1/8 (87:5220) keeps |H| ≤ 1/8. ✓

## 6. The definition, the theorems, the containment, the opening and the Remark

- **def:tl5-hftheta-constants.**
  - 𝔵^z = 𝔰₁ sup(5/8)(1 − 𝔰₁)⁻¹k₃ (87:6620). So eq:tl5-hftheta-s1's second condition is 𝔵^z < 1. k₃ does not depend
    on 𝔰₁.
  - The places where 𝔰₁^v enters the constants with index ψ are the definition's list: 𝔨_♯; the numbers of lem:tl5-hfk-rec
    and lem:tl5-hfr-rec, with 𝔨_Γ^υ and def:tl5-hfa-constants through them; (1 − 𝔰₁^v)⁻¹; 𝔵^z, 𝔵^ψ, 𝔵^ψ_q; and the ε term.
    The grep at 87:6567–9641 shows no other.
  - The nonlinear part of 𝔩_D^ψ carries k₁^D, which the list of its new forms omits (n11).
- **The theorems.**
  - Step 1, the second derivatives, Steps 2 and 3 and the persistence cover every use of the smallness of §3.
  - Hypotheses (a)–(c) are those of thm:tl5-hfpsi4 and thm:tl5-hfpsi, with 𝔰₁ and the index Θ.
  - The number 𝔜 is chosen as in thm:tl5-hfc.
  - "(b)" in the proof is the theorem's hypothesis, not the lemma's part (n10).
- **The containment.**
  - 𝔰₁^v ≤ 𝔰₀/2 ≤ 𝔰_♭, 𝔰₁^v ≤ c_*κ_m/2, 𝔰₁^v ≤ 𝔰_(θ,v) ≤ 𝔰_(θ,Θ), and 𝔵^z ≤ 1/6.
  - At 𝔰₁ = 𝔰₁^v the constants differ only through X^Θ: 𝔨_A, λ, and the 𝔩 denominators.
  - Each replaced number is at most the old one. Every constant is nondecreasing through maxima, minima, sums, products,
    integrals and suprema with nonnegative coefficients. Y and 𝔰_*[𝔜] are monotone. ✓
  - The reason given should be 1/(1 − x), not x/(1 − x), for the 𝔩 parts (n2).
  - The equality clause should name X^Θ (n12).
- **The opening (P:3–23)** states what is proved. "In two ways, and lowers the cost of a larger one" matches the three
  items.
- **The Remark (P:230–250)** is right except two points:
  - "The counts, the recovery constants, … are unchanged" (P:248) contradicts P:242 and the definition (m2).
  - Its cost list omits K_rec^r and the other numbers formed from 𝔥 (n1).
- **The Remark's other statements.**
  - The old factor's two terms and density bound, and the least factor (ℓ + 1/ℓ)/2 against (√2 + 1/2)(ℓ + 1).
  - Where the larger 𝔵^z enters: the parts with ϱ, and with option (a) the factor in front of the maxima. With option (b)
    and at level four that factor carries 𝔵^ψ and 𝔵^ψ_q.
  - Each was checked against the definition and lem:tl5-hfpsi-point.

## 7. The Comparison

**The program** (read only).
- levelG_copy.py equals scratchpad/g0w/levelG.py (md5 ee03a96b). mkH.py's four patches are as described.
- P23TH uses inf 2cκ′/(c² + κ′²) and inf 2κc/(1 + κ²c²). The upper bound HMAX of 𝔰₁ in 𝔨_♯, (1 − 𝔰₁)⁻¹ and 𝔨_tr is the
  largest cap of the pairs. It is formed from these coefficients and is at least every 𝔰₁ the runs take.
- P23FREE takes 𝔰₁ = min(cap, x/((5/8)k₃ + x)), whose 𝔵^z is x below the cap. It uses the grid level at or above the
  true 𝔵^z, and skips 𝔵^z ≥ 1.
- P23SB, and P23REC (x R(μ) in the 𝒥-part denominators, 𝔨_A and λ_t, the ϱ parts keeping x).
- The ε term uses the run's s1 and the grid's x (levelH.py:2037).
- So every configuration a run takes satisfies eq:tl5-hftheta-s1. Its constants are at least the theorem's, which makes
  each figure a theorem figure under the assumption stated.
- The "xo = min(0.25, …)" at levelH.py:875 and 1532 feeds only diagnostic records.

**The figures.**
- The switches-off run equals G0w's level-six seed 1 D_A headline in 6,648 leaves, 0 differ (cmpall.py, computed).
- Every computed figure of P:433–475 was read from the records levelV_*_vq_{a,b,c,d}_w5 and _w5s with the writer's
  tab23.py, and log₁₀ S_F from the records. The figures are the targets, gains, 𝔰₁, 𝔵^z, the pairs, 𝔰_♭, μ, θ, the
  split, the closing distances, the leads and log₁₀ S_F.
- tab23.py labels q_a's 𝔰₁ "x (free)", as its test `'P23SB'` is always true. The text's 𝔰_♭/2 is right.
- The run incident is in runs.done: 09:22:41 to 09:22:53, rc 143, record discarded.

**The deduced figures.** Each was recomputed from the records' unrounded caps:
- level six: log₁₀(2.2668/0.3980) = 0.756, log₁₀(7.556/1.729) = 0.640, and 0.583 at both D* cases (ratio 3.8318);
- 0.215 and 0.069 (to 1/(4 sup k₃)), 0.171 and 0.056 (to the old cap), 0.022 (to 𝔵^z = 1);
- level four: log₁₀(1.7355/0.446) = 0.59.

**What is not as written** (nits):
- the Comparison calls the fourth switch a price, though it is lem:tl5-hftheta-rec (m3);
- two line citations (n5);
- the attribution of G0w's flag (n6);
- the level-six 𝔰_♭ grid, which also left 10⁻⁸ out (chain2.sh; n7);
- computed gains that exceed deduced upper figures with no word of why (n8);
- "inside each grid" for a split at its grid's end (n9).

**The assumption "every supremum at one point"** is the standing one of these rounds. The writer states it with its
consequence: the gains are figures of the runs, not bounds of the theorems at other choices. The deduced figures are
upper figures for 𝔰₁ alone at G0w's optimum. Correct as stated.

## 8. Form, the index Θ and the proof-local names

- **Θ.**
  - Θ occurs in 87 only at 87:969–3100, before sec:tl5-hf (87:3650), as stated.
  - θ̂ occurs only at 87:2027, and 𝒫, 𝒬 and ỹ only before 87:3650.
  - ℓ₊, ℓ₋, t_M, 𝔪₀, 𝔪₁, 𝒬₀, 𝒬₁, ξ_i and y^(i) do not occur.
- **Near-clashes the letter note misses.**
  - The proof-local matrix B and its norm |B| of lem:tl5-hftheta-quasi stand beside the words B, their lengths |B| in the
    same section (P:195) and B_Θ (n3).
  - Ξ is reserved by P-RIG0 (n4).
- **Form** as in §1.

## 9. Findings

**m1 (minor), P:84–89 and P:106: lem:tl5-hftheta-small claims more than its bounds.**
- **The text.** "then each lemma of [[sec:tl5-hfz]] to [[sec:tl5-hfpsi]] whose hypothesis is 𝔰 ≤ 𝔰₁^v on that set …
  holds with 𝔰₁ in place of 𝔰₁^v."
- **Why.**
  - lem:tl5-hfz-abs states "𝔵^z ≤ 2𝔵/3 ≤ 1/6": the first inequality needs 𝔰₁ ≤ 1/16, and the second needs 𝔵 ≤ 1/4.
  - lem:tl5-hfz-c1 states C₁^z ≤ C₁^x and C_(1,ϱ)^z ≤ C_(1,ϱ), through (k + 2𝔵)/(1 − 𝔵) ≤ 2(k + 1). That holds only
    for 𝔵 ≤ 1/2, and is undefined for 𝔵 ≥ 1, which 𝔵^z < 1 allows.
  - The proof (P:104–106) itself says these are comparisons and never bounds.
- **Fix (applied).**
  - The statement ends "holds with 𝔰₁ in place of 𝔰₁^v, its comparisons of constants with those they replace excepted."
  - The proof's last sentence becomes "So the bounds hold as written with 𝔰₁ in place of 𝔰₁^v."

**m2 (minor), P:248, the Remark: the recovery constants.**
- **The text.** "The counts, the recovery constants, the weights, the forms and the rates are unchanged."
- **Why.** P:242 lists 𝔨_♯ and (1 − 𝔰₁)⁻¹ among the costs of a larger 𝔰₁, and the definition forms the recovery
  constants (k₁^(j,·,p), K_rec^r, …) with 𝔰₁.
- **Fix (applied).** "The counts, the weights, the forms and the rates are unchanged, and the recovery constants are
  formed with 𝔰₁." The paragraph re-wraps within P:242–250.

**m3 (minor), P:427, Comparison: the fourth switch.**
- **The text.** "the fourth (P23REC) is a price, not a theorem (§4)".
- **Why.**
  - It is lem:tl5-hftheta-rec, listed as drafted in §2 (P:401–402) and absent from §4.
  - The headline figures "through the theorems" (P:441–449, records _vq_d) include it, and P:450 prices the lemma.
  - As written, the headline would rest on an unproved price.
- **Fix (applied).** "the fourth (P23REC) is lem:tl5-hftheta-rec: …".

**n1 (nit), P:242, the Remark: the costs of a larger 𝔰₁.** The list omits K_rec^r and the other numbers formed from
𝔥 = 𝔰₁ in lem:tl5-hfr-rec (𝔨_tr, 𝔨_T(υ), 𝔨_R(υ)), which the definition includes and which are nondecreasing in 𝔰₁.
**Fix (applied).** "𝔨_♯, K_rec^r, the factors (1 − 𝔰₁)⁻¹".

**n2 (nit), P:202 (proof of thm:tl5-hftheta4) and P:296 (Comparison): the monotonicity used.** In the 𝔩 parts the
numerator is already 𝔵^ψ at index ψ. So 𝔵^ψ/(1 − 𝔵^ψ) ≤ 𝔵^ψ/(1 − 𝔵^z) needs 1/(1 − x) increasing. That x/(1 − x) is
increasing compares with index j instead. **Fix (applied).** "x/(1 − x)" → "1/(1 − x)", twice.

**n3 (nit), P:318–321, the letter note: B.** The proof-local matrix B, and |B| for its norm (P:46–57), stand beside the
words B and their lengths |B| (P:195, "|B| ≤ 3") and B_Θ in the same section. **Fix (applied).** Added to the
near-clashes.

**n4 (nit), P:276–279 and P:308–309, the Placement: P-RIG0.**
- P-RIG0 (sec:tl5-hfxi, adopted at 2a368a83, not merged) is also placed after rem:tl5-hfpsi-what, and its item 4 proposes
  P-GRD23 first. P-GRD23's item 3 mentions only P-GRD21, and its numbers assume that order.
- The letter note omits Ξ.
- **Fix (applied).** Item 3 states the order and what moves if P-RIG0 is merged first, with P-RIG0's pointer line to
  rem:tl5-hftheta-what, as P-RIG0's item 4 says. The letter note adds "Ξ by P-RIG0 (adopted, unmerged)".

**n5 (nit), P:357 and P:377, Comparison: two line citations.**
- "87:6585–6588 are in remarks": those lines are the statement of lem:tl5-hfz-rec. The remark is 87:6758, and 87:6655 is
  a proof use that needs only 𝔥 < 1.
- "(87:5289, 87:7372)": 87:7372 is 𝔎^D. The count is 87:7545, as the report has.
- **Fix (applied).** 87:6758 and 87:7545.

**n6 (nit), P:436–437, Comparison: what G0w flagged.**
- The text: "which it flagged as needing 𝔵 ≤ 1/4 dropped".
- G0w §G0w.3 says the seed 1 D_A figures had x ≤ 1/4 (0.196, 0.232). It flagged the figures elsewhere, where x reached
  5/16. These two were prices because they changed the threshold itself.
- **Fix (applied).**

**n7 (nit), P:429–430, Comparison: the widened 𝔰_♭ grid.** At level six the widened runs used {10⁻³, 3 × 10⁻⁴, 10⁻⁴,
10⁻⁶} (chain2.sh), so 10⁻⁸ was left out, not only two values added. This is harmless: 𝔰₁ ≤ 𝔰_♭ = 10⁻⁸ cannot be
optimal, and G0w's level-six optima are at 10⁻⁴. **Fix (applied).**

**n8 (nit), P:441–449 and P:474–475, Comparison: computed against deduced.**
- At level six the computed gains at seed 2 D_A and seed 2 D* (+0.714, +0.772) exceed the deduced upper figures at G0w's
  pair (+0.640, +0.583), with no word of why. The pair moves to (0.0056, 0.03) and (0.0013, 0.03), and 𝔰_♭ to
  3 × 10⁻⁴ at seed 2 D_A.
- At level four the text names two exceedances where there are three: seed 2 D_A gains +0.022 against 0.
- **Fix (applied).** A sentence at P:449. P:474–475 now name +0.022 and log₁₀ S_F = 13.55 against 13.57 (records).

**n9 (nit), P:460, Comparison: "inside each grid".** The split 0.999 at level four seed 2 D_A is the end of its grid
(SPL starts at 0.999), as in G0w. **Fix (applied).** "μ inside each grid, the split 0.999 at the end of its grid as in
G0w".

**n10 (nit), P:188 and P:194, proof of thm:tl5-hftheta4: "(b)".** "[[lem:tl5-hftheta-quasi]] (c), with (b)" and "with
the rates of (b)" mean the theorem's hypothesis (b), but read as the lemma's part (b), which is irrelevant there.
**Fix (applied).** "hypothesis (b)", twice, re-wrapped within the paragraphs.

**n11 (nit), P:144, def:tl5-hftheta-constants: the factor k₁^D.** The nonlinear part of 𝔩_D^ψ(𝔚) =
k₁^D(1 + (43n)^(1/2)𝔵^ψ/(1 − 𝔵^z)) becomes k₁^D(43n)^(1/2)𝔵^ψ/(1 − 𝔵^ψ). The list writes it without k₁^D, unlike the
other two forms. **Fix (applied).**

**n12 (nit), P:166–167 (thm:tl5-hftheta4) and P:299–300 (Comparison): the equality clause.**
- "with equality when 𝔵^z is taken for 𝔵^ψ in the parts with 𝒟_g and 𝒥_g" is ambiguous. Taken in all those parts,
  the 𝔩 numerators included, it gives the constants with index j, not ψ. The intended place is X^Θ.
- The Comparison cites "the last claims of the theorems", but only thm:tl5-hftheta4 states the clause.
- **Fix (applied).** "in X^Θ ([[eq:tl5-hftheta-rec]])", and "the last claim of thm:tl5-hftheta4 and the last
  paragraph of its proof".

## 10. The fixed copy

/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpgrd23/P-GRD23.fixed.md

- md5 f1ecd35c575c24ede63ef025a6f80b49, 519 lines. Its parts are:
  - the chapter text, P:1–250, with P:251 blank (15 labels);
  - the Placement, P:252–284;
  - the Comparison, P:285–501;
  - the crosswalk rows, P:503–519.
- **How it was made.**
  /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpgrd23/tools/fix23.py
  applies each fix to the writer's file. Each old text occurs exactly once in its range. Each range is re-wrapped at 120,
  with the original indent, and the chapter-text ranges keep their line counts. The wrapper never starts a line with a
  forbidden marker.
- **Re-merged in a fresh tree** (`git archive 2a368a83`), it passes every check:
  - item 2 is found at 87:9640, and the pointer line has 109 characters;
  - the chapter becomes 9,893 lines, its lines 9644–9893 are the fixed P:1–250, and its lines 1–9641 are unchanged;
  - lint: 62 files, 5,427 labels, 0 hits;
  - check: 0 problems;
  - `[] 0`;
  - 0 of the 5,412 existing numbers change, and the 15 added have the numbers stated;
  - chapter-text lines are at most 120 characters, also resolved, and the notes at most 121 apart from the rows;
  - no forbidden line start in the chapter text, and no file or program name and no code there;
  - the 15 rows are in order, ASCII, four tab-separated columns, each at its label's line.
- **Crosswalk lines that moved: none.**
  - The chapter text keeps 250 lines, so every label keeps its line: 1, 25, 28, 65, 84, 108, 113, 131, 136, 152, 154,
    161, 209, 216, 230.
  - The rows are the writer's, byte for byte.
  - The file grows by 9 lines, all in the notes.
- The repository was not touched, and nothing was committed. I started no run of the writer's program, and read its
  records only (scratchpad/p23n/, scratchpad/g0w/). scratchpad/bsolv/, scratchpad/prodprep/ and the running processes
  were not touched. My computations (sympy, a numpy check, the record readers) ran one at a time, at nice 19 under the
  autogroup setting.

## Verdict

**CONFIRMED WITH THE FIXED COPY.** 0 Major, 3 minor, 12 nits. All of them are applied in the fixed copy, md5
f1ecd35c575c24ede63ef025a6f80b49, and checked.
- **The least factors are proved and attained.**
  - θ̂₁ = (c² + κ′²)/(2cκ′) and θ̂₂ = (1 + κ²c²)/(2κc) bound the flux of the quasilinear term by the face densities.
    The identity, the two binary forms and the equality case are exact.
  - Each factor is at most 1/(2√2 + 1) of the old, so 𝔰_(θ,Θ) ≥ (2√2 + 1)𝔰_(θ,v).
- **The threshold 1/(2 sup k₃) and the factor 1/2 are free after thm:tl5-hfy.**
  - Every bound of the chain closes with 1/(1 − 𝔵^z), 1/(1 − 𝔵^ψ) or 1/(1 − 𝔵^ψ_q), under 𝔰 ≤ 𝔰_♭ and 𝔥 < 1. That
    includes level four's persistence.
  - 𝔵 ≤ 1/4 and 𝔵^z ≤ 1/6 serve only comparisons. P-GRD22's report was wrong that every absorption must be redone.
- **lem:tl5-hftheta-rec is a valid induction.** The parts with 𝒟_g and 𝒥_g take 𝔵^ψ, denominators included, and the
  parts with ϱ keep 𝔵^z.
- **The definition and both theorems are complete, and the containment at 𝔰₁ = 𝔰₁^v holds.** After m1, m2, n1, n11 and
  n12 the statements and the Remark say exactly what is proved.
- **The gains are figures of valid runs.** Each one was reproduced from the records: +0.58 to +0.77 at level six and up
  to +0.56 at level four, with the configurations inside the theorems' range. After m3 and n5–n9 the Comparison's
  statements about them are exact.
