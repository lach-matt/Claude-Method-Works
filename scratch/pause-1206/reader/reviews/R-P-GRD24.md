# R-P-GRD24: an independent review of proofs/P-GRD24.md (sec:tl5-hfpi)

**File reviewed.** research/warp-drive/paper/reader/proofs/P-GRD24.md at 453f8e61 (branch ccr-af9edcf6-9a60sz), md5
ca2a15915036fce4b6747578420710d0, 693 lines. Its parts are:
- the chapter text, P:1–403, with P:404 blank (18 labels);
- the Placement, P:405–470;
- the Comparison, P:472–672;
- the crosswalk rows, P:674–693 (18 rows).

The writer's report is notes/reports/P-GRD24.md; the scope it follows is notes/reports/SCOPE-D.md; the program and the
records are under scratchpad/p24n/ (read only), beside round 23's under scratchpad/p23n/. R-P-GRD23 gives the form of
this reading. Citations are P:n for the proof file and 87:n for the chapter.

**Base.** chapters/87-ten-l5.md at 453f8e61, md5 bc1425ddf99bb7ab2a82a14d062f36eb, 10,466 lines: the chapter of dc40126f
(the last commit that touches it), as the Placement says. Lines 87:1–9641 are those SCOPE-D cites.

**Verdict: CONFIRMED WITH THE FIXED COPY.** 0 Major, 1 minor, 7 nits.
- **The five lemmas hold.** The transport in rank r, the components of ∂_γ and ∂̃_γ, the four directional constants (𝔨_γ
  attained), the column identity of the recovery along ∂_γ, the bound through 𝔨_dir with 𝔨_dir the least over t of the
  larger coefficient, the words with the exact bookkeeping of the column of E₁ (𝔵^Π, the parts with ϱ summing to P_C, no
  factor (1 − 𝔰₁)⁻¹), and the step with min(𝔟_o, 𝔟_Π), Σ^Π and s_Π, which is well defined and not circular (§2–§5).
- **𝔨₁ → 𝔨_γ is complete.** All 49 lines of chapter 87 that carry 𝔨₁ are the constant of |D̂_(∂_γ)Ψ|² ≤ 𝔨₁(…) or the
  constants and remarks built on it; none uses 𝔨₁ otherwise (§2).
- **The definition and both theorems are complete, monotone and contain round 23** at the same choices (§6), and the
  Remark's carry-over of lem:tl5-hfxi-theta, with its one change in (c), is right (§6).
- **Every figure of the Comparison was reproduced from the records**, one rounding apart (§7).
- **The minor finding** is the Comparison's selection paragraph: the figures it calls ratios of roots are ratios of
  brackets, and "So Σ^Π is the whole face" does not follow from the program's brackets, which are upper bounds of the
  text's. The targets do not depend on it (§7, m1).
- **The nits.** Four are in the chapter text (the transport's "r = 2", the measurability of 𝒟, the source of the term
  with H in the Remark, "for every family" in the Remark's last sentences); three are in the notes (sup ∂_γ^1/|∂_γ|, a
  rounding, the joint form of 𝔨_dir).

## 1. Mechanics

The scratch tree is `git archive 453f8e61` of paper/reader. The Placement is applied by my merge script, adapted from
R-P-GRD23's: it reads item 2's old and new texts from the proof file, checks that the old text occurs once and ends the
chapter, appends the pointer line, one blank line and P:1–403, and appends the 18 rows to the crosswalk with @SCRATCH in
place of @PENDING. The scripts are under
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpgrd24/tools/.

- **Placement.**
  - Item 2's two old lines occur once, at 87:10465–10466, and they end the chapter.
  - The pointer line has 115 characters, 107 once its three labels resolve, as stated.
  - The chapter becomes 10,871 lines, md5 67669204a62cfce15852e0ae02cf0d35, as the report states. Its lines 1–10466 are
    the base byte for byte, 10467 is the pointer line, 10468 is blank, and 10469–10871 are P:1–403 byte for byte.
- **Checks** (merged tree):
  - `python3 lint.py --chapters`: 62 files, 5,458 labels, 0 hits;
  - `python3 assemble.py --check`: labels 5,458, 0 problems;
  - the in-memory assembled lint: `[] 0`.
- **Numbers.** 0 of the 5,440 existing numbers change. The 18 added are Section 57.39, Lemmas 57.307–57.311, Definition
  57.312, Theorems 57.313 (thm:tl5-hfpi4) and 57.314 (thm:tl5-hfpi), Remark 57.315 and the displays (57.219)–(57.226),
  as Placement item 3 states.
- **Form** (§8).

## 2. lem:tl5-hfpi-transport (P:24–36) and lem:tl5-hfpi-dir (P:38–80)

**The transport.** The proof replaces, in the proof of lem:tl5-hfj-forms (a) (87:9108–), the bound of
|ℒ_(∂_γ)B| by |D̂_(∂_γ)B| + r|D̂∂_γ||B|, which is the torsion-free identity ℒ_X B = D̂_X B + Σ_slots B(…, D̂X(·), …)
used in lem:tl5-hfa-face (b), valid in every rank, and then 2|B||D̂_(∂_γ)B| ≤ 𝔲|B|² + 𝔲⁻¹|D̂_(∂_γ)B|². The rest of that
proof (the ℓ_γ term from the forms of the leaves, the weights, S_a) does not see the change. The new function is at most
the old one as |D̂_(∂_γ)B| ≤ |∂_γ||D̂B|. For r = 2, eq:tl5-hfe-face with this function is eq:tl5-hfa-face (87:8803) with
𝔲 + 4|D̂∂_γ| + 4ℓ_γ, but lem:tl5-hfj-forms (b) is stated for symmetric 2-tensors only, so "for r = 2 the statement is
lem:tl5-hfj-forms (b)" holds for symmetric A (n1). The first-order step applies it with r = 3 to A_B = D̂Ψ_B, which the
lemma covers.

**(a).** From eq:tl5-hf-null-pair, ê₄ = √cΩ̂(E₀ + E₁), ê₃ = (Ω̂/√c)(E₀ − E₁), and ∂_γ = ê₄ − κ′ê₃ + κ′b̂∂_x (87:4362)
give ∂_γ^0 = Ω̂(c − κ′)/√c, ∂_γ^1 = Ω̂(c + κ′)/√c, ∂̃_γ = ∂_γ^1 E₀ + ∂_γ^0 E₁ and (∂_γ^1)²𝔨_∥ = 1 + κ′/c = 𝔨̃_γ. Checked
by hand.

**(b).** P₁ is diagonal in (w₊, w₋, ∇̸Ψ) with the weights cΩ̂², κ′Ω̂², (c + κ′)Ω̂², and D̂_XΨ is linear in the frame
components of X; the weighted Cauchy–Schwarz inequality gives |D̂_XΨ|² ≤ (Σ (component)²/weight) P₁, attained when D̂Ψ is
proportional to the weighted components. For X = ∂_γ the sum is 𝔨_γ, for ∂̃_γ it is 𝔨̃_γ, for αE₁ + ℓ it is
α²𝔨_(E₁) + |ℓ|²𝔨_∥. My script
(/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpgrd24/work/colcheck.py,
4,000 random frames with c ∈ [10⁻³, 0.5], κ′ ∈ [10⁻³, 1], Ω̂, e^ζ ∈ [e⁻³, e³], b̂ random or 0) computes the
generalized eigenvalues of each bound against P₁: the largest ratio to 𝔨_γ is 1 + 7 × 10⁻¹⁵, attained to 7.7 × 10⁻¹⁵;
to 𝔨̃_γ 1 + 1.1 × 10⁻¹⁴; to α²𝔨_(E₁) + |ℓ|²𝔨_∥ at most 1 + 8.4 × 10⁻¹⁴.

**(c).** 𝔨_γ/𝔨₁ ranged over [0.3333, 0.9791] in the same frames, as 𝔨₁ = 3 max of the three terms whose sum is 𝔨_γ.
I read all 49 lines of chapter 87 that carry 𝔨₁ (4344, 4349, 4363, 5999, 7461–7501, 7572, 7667, 7872–7917, 8776–8829,
8913–8955, 9062–9072, 9147–9173): each is the definition, the bound |D̂_(∂_γ)Ψ|² ≤ 𝔨₁(e_o + κ′e_i) or ≤ 𝔨₁P₁, a
zeroth-order constant built on it (C_S^E, C_S^l, C_S^a, C_S^j and their (f) and (h) forms, eq:tl5-hfa-cs), the face
bound of lem:tl5-hfe-face (b), or a remark about these. None uses 𝔨₁ in another way, so (c) and the theorems' "every
bound into which 𝔨₁ enters" are right, and each such constant is nondecreasing in 𝔨₁ (eq:tl5-hfa-cs: coefficient 𝔲₀⁻¹,
through maxima, minima and sums).

## 3. lem:tl5-hfpi-column (P:82–154)

**(a).** From lem:tl5-hf-recovery (87:4213–): D̂²Ψ(A, 0) = |T|⁻¹(D̂_Aℒ_TΨ − 𝔷_(T,A)) and D̂²Ψ(A, j) = Σ c^ab_j(…);
contracting with ∂_γ^A gives the columns of E₀ and f_j. For E₁: D̂²Ψ(A, 1) = D̂²Ψ(1, A) + 𝒞_(A1)Ψ for A ≠ 1, and the
trace identity gives (1 + H^11)D̂²Ψ(1,1) = 𝔣 − 2𝓡̂Ψ + D̂²Ψ(0,0) − Σ_j D̂²Ψ(j,j) − Σ_((M,N)≠(1,1)) H^MN D̂²Ψ(M,N). Moving
H^11D̂²Ψ(1,1) back gives the full contraction H^MN D̂²Ψ(M, N). Then ∂_γ^0 D̂²Ψ(1,0) + ∂_γ^1 D̂²Ψ(0,0) is |T|⁻¹y_T(∂̃_γ),
and ∂_γ^j D̂²Ψ(1,j) − ∂_γ^1 D̂²Ψ(j,j) is Σ y_(K_ab)(v_ab). I verified the identity on random data, with H summed over all
(M, N) (relative error 3.9 × 10⁻¹⁴), and the columns of E₀ and f_j. **(1, 0) and (0, 0) do combine along ∂̃_γ**: the
coefficient of y_T is ∂_γ^0 E₁ + ∂_γ^1 E₀ = ∂̃_γ, the second outgoing direction.

**(b).** Σ_(a<b)|v_ab|² ≤ 𝔨_v (largest ratio 1 + 2.6 × 10⁻¹²), using Σ_j |Σ c^ab_j v_ab|² ≤ λ_M⁻¹ Σ |v_ab|² (87:3991)
and Σ_ab |c^ab|² = tr M⁻¹; the operator norm of 𝒳_γ is at most 𝔨_𝒳 (largest ratio 0.9999985). 𝒞_(∂_γ1) and 2𝓡̂ are
bounded by |∂_γ|𝔯_♯, 𝔯_♯ := 2‖𝓡̂‖ + ‖𝒞_(·1)‖ as in lem:tl5-hfz-rec (87:6584), and the rest by ∂_γ^1(|𝔣| + |H||D̂²Ψ|).

**(c).** With the three bounds of lem:tl5-hfpi-dir (b) on the three kinds of column and one parameter t, the coefficients
are 𝔨_T^γ + t|T|⁻²𝔨̃_γ and 𝔨_R^γ + 𝔨_ℓ/t; their larger is least where they meet, at the larger root of
(λ − 𝔨_T^γ)(λ − 𝔨_R^γ) = |T|⁻²𝔨̃_γ𝔨_ℓ, which is eq:tl5-hfpi-kdir. Symbolically checked by hand; numerically the closed
form agrees with SCOPE-D's bisection (levelD.py lines 250–254, transcribed) to 7.9 × 10⁻¹², and with a brute-force
minimum over t to the grid's resolution (5 × 10⁻⁵). The joint generalized eigenvalue of |𝒳_γ x|² against Σ_Z P₁[Φ_Z]
never exceeds 𝔨_dir (largest ratio 0.9999972), so (c) holds.

**𝔨_dir is not attained in general.** The joint eigenvalue, with the actual coefficients c^ab_j, was 0.046–1.0 of 𝔨_dir
over the 4,000 frames (median 0.62–0.86 by the size of κ′/c); with M a multiple of the identity, κ′/c < 0.1 and b̂ random
or 0 it was 0.750–0.999 (800 frames each), below (1 − κ′/c)𝔨_dir in 522 and 457 of them (scripts jointcheck.py and
jointiso.py beside colcheck.py). The text claims no attainment, so the lemma is unaffected; the Comparison's note on the
joint form (P:666–668) states a bound this does not bear out (n7).

## 4. lem:tl5-hfpi-words (P:156–198)

- **𝒟_γ(𝔚)².** The leading terms of the column for the words of 𝔚 are 𝒳_γ(D̂Ψ_(ZJB)); the words ZJB are distinct, of
  length at most N, with 𝔬_J² ≤ μ^(|ZJB|) (as 𝔶_k ≤ μ^(k−2) of lem:tl5-hfp-words), so (c) of the column lemma summed over
  them gives 𝒟_γ(𝔚)² ≤ 𝔨_dir Σ P₁[Ψ_(C′)] ≤ 𝔨_dir(1 − κκ′)ε_g, with P₁ ≤ e_o + κ′e_i = (1 − κκ′)ε₁.
- **𝔩_D^Π, 𝔩_J^Π.** The terms with 𝔷_Z go with μ^(1/2)𝔨_𝒳𝔷′ (𝔷′ = (𝔷₁′² + 𝔷₂′²)^(1/2), 87:6821), those with |Ψ_C| with
  μ^(1/2)|∂_γ|𝔯_♯, the couplings with ∂_γ^1 𝔞_𝔄(𝔚). The nonlinear terms enter through lem:tl5-hfpsi-nl with 𝔰₁ in place
  of 𝔰₁^v (lem:tl5-hftheta-small), whose hypothesis the induction of lem:tl5-hftheta-rec supplies for the shorter words.
  The term with H is 𝔰₁ times the bound X^Θ of |D̂²Ψ_C| of the step (eq:tl5-hftheta-rec with k₁^(D,r), k₁^r), not moved
  to the left. Their sum, (1 − 𝔰₁)𝔵^ψ(2𝒥_g + X^Θ) + 𝔰₁X^Θ = 2(1 − 𝔰₁)𝔵^ψ𝒥_g + 𝔵^Π X^Θ, is by hand
  (𝔵^Π k₁^(D,r)𝒟_g + (𝔵^Π(k₁^r − k₁^(D,r)) + 2𝔵^ψ)𝒥_g)/(1 − 𝔵^ψ), as 𝔵^Π + (1 − 𝔰₁)(1 − 𝔵^ψ) = 1; with the factor
  ∂_γ^1(43n)^(1/2) this is eq:tl5-hfpi-l.
- **The parts with ϱ.** (1 − 𝔰₁)(1 − 𝔵^z) from the residual (the bound k₂^zϱ(p) of 87:6923–6924), (1 − 𝔰₁)𝔵^z from the
  nonlinear terms and 𝔰₁ from the term with H add up to 1, so to P_C exactly, with the factor ∂_γ^1. No factor
  (1 − 𝔰₁)⁻¹ is needed anywhere, as stated.
- 𝔵^Π − 𝔵^ψ = 𝔰₁(1 − 𝔵^ψ) ∈ [0, 𝔰₁] as 𝔵^ψ ≤ 𝔵^z < 1.

## 5. lem:tl5-hfpi-c1 (P:200–296)

- **(a).** The proof bounds X₃ by K x + s y pointwise, with x = x_Π where 𝔟_Π ≤ 𝔟_o and x_o elsewhere, and
  x² ≤ (1 − κκ′)min(𝔟_o, 𝔟_Π)ε_g; Minkowski in L² of the face then gives eq:tl5-hfpi-c1 and V. The integral ∫Wx² needs x
  measurable, and 𝒟 is only "a function" (n2); 𝔟_o and 𝔟_Π are continuous, so the set {𝔟_Π ≤ 𝔟_o} is closed and x is
  measurable once 𝒟 is (in (b) 𝒟 = 𝒟_γ(𝔚) and 𝒟_γ(ΓB) are continuous). The min bracket is right: x_o² ≤ (1 − κκ′)𝔟_o ε_g
  and x_Π² ≤ (1 − κκ′)𝔟_Π ε_g follow from the three energy bounds and Cauchy–Schwarz.
- **Σ^Π and s_Π.** Σ^Π is the intersection over the finitely many families (the 𝔚 of one length, the {B}, Γ and the
  ΓB with υ) of closed sets, so closed; s_Π is bounded and measurable, ≥ ∂_γ^1 on Σ^Π and = |∂_γ| elsewhere, so (a)
  allows it for each family, as (b) uses. **No circularity:** 𝔟_o and 𝔟_Π are built from 𝔨_dir, 𝔩^Θ, 𝔩^Π, ϖ′, 𝔨₂′, 𝔨₂^j,
  none of which involves C_(1,ϱ)^Π or s_Π, and C_(1,ϱ)^Π is formed after Σ^Π.
- **(b).** The third bound of (a) holds with 𝒟_γ(𝔚), 𝔩_D^Π, 𝔩_J^Π and the same y; the remainder D̂_(∂_γ)R′_(J,B) is
  bounded by |∂_γ|(2ϖ′)^(1/2)𝒥_g, which 𝔩_J^(∂′) carries. For eq:tl5-hfr-fam the |·|_υ norm of the first kind of terms is
  at most K_♯^υ(p) times their Euclidean norm, the second kind takes 43^(1/2)𝔨_Γ^υ, the third 𝔞_𝔄^υ(ΓB), as in
  lem:tl5-hfr-fam; checked.
- **(c).** With 𝔟_o in place of the minimum the function under the supremum is that of C₁^j (eq:tl5-hfa-c1 in the form of
  lem:tl5-hfj-face (b)); min ≤ 𝔟_o and s_Π ≤ |∂_γ| give the comparisons, with equality as stated.

## 6. The definition, the theorems and the Remark

- **def:tl5-hfpi-constants** replaces exactly the six first-order constants and 𝔨₁, and lists the constants formed from
  them at both levels; η_Π, A_Π, B_Π, Y_Π and 𝔰_*^Π follow round 23's pattern.
- **The theorems.** The proofs are round 23's with two substitutions, each covered: every first-order step of those
  proofs (the one word, the families, ΓB, at every level and option, lem:tl5-hfr-low through eq:tl5-hfr-fam) is a use of
  lem:tl5-hfa-c1 (b) in the form of lem:tl5-hfj-face (b), which lem:tl5-hfpi-c1 (b) replaces under the same hypothesis
  𝔰 ≤ 𝔰₁; and 𝔨₁ enters only as in §2 (c). Monotonicity: each constant with index Θ is nondecreasing in the first- and
  zeroth-order constants, Y = 2A/(1 + (1 − 4AB)^(1/2)) is nondecreasing in A and B, η in 𝔯 decreasing, and 𝔰_*[𝔜]
  nondecreasing; so η_Π ≥ η_Θ, A_Π ≤ A_Θ, B_Π ≤ B_Θ, Y_Π ≤ Y_Θ, 𝔰_*^Π ≤ 𝔰_*^Θ, and the hypotheses of thm:tl5-hftheta4 and
  thm:tl5-hftheta imply these. **The equality case** (𝔨₁ for 𝔨_γ, 𝔟_o for the minimum, s_Π = |∂_γ|) gives back round
  23's constants exactly, as lem:tl5-hfpi-c1 (c) and def:tl5-hfpi-constants show.
- **rem:tl5-hfpi-what.** It states what is proved, with two imprecisions. "come from 𝔣 in the entry (1, 1)" puts the term
  with H in 𝔣, but 𝔣 := L̂Ψ + H·D̂²Ψ already contains H and the term −H^MN D̂²Ψ(M, N) comes from the trace identity (n3).
  The function s for lem:tl5-hfxi-theta (c) must be allowed for every family, which the example says and the requirement
  does not (n4).
- **The carry-over to lem:tl5-hfxi-theta** (87:10281–10442). Its (a) replaces 𝔵^z, 𝔵^ψ, 𝔵^ψ_q by 𝔵^(·,Ξ) ≥ them, and its
  proof's (iii) and (iv) (87:10350–10362) close the induction with X^(Θ,Ξ); 𝔵^Π is nondecreasing in 𝔵^ψ and 𝔰₁, and the
  proof of lem:tl5-hfpi-words uses 𝔵^ψ, 𝔵^z and X only through those bounds, so it holds with them. (c) is monotonicity
  in 𝔰₁ of the evaluated constants; s_Π can move non-monotonically with Σ^Π, so a fixed admissible s is needed, as the
  Remark says. 𝔨_γ, 𝔨_𝒳, 𝔨_dir and the parts with 𝔷′, 𝔯_♯ and 𝔞_𝔄 involve neither 𝔰₁ nor the 𝔵's. Right.

## 7. The Comparison

**Reproduced from the records** (scratchpad/p24n/, read only; my readers readrec.py and readrec4.py under
scratchpad/rpgrd24/work/). Program md5s as stated: levelI.py f285cc9d…, levelD.py 22ef6e30… (equal to scoped/levelD.py),
p23n/levelH.py 20ad723f…, mkI.py c5819ae9…. The switches-off check: 10,935 common leaves, 164 differing by at most
3.55 × 10⁻¹⁵, target −26.7902 in both.
- Level six: targets −26.706 / −24.520 / −35.744 / −30.986, gains +0.084 / +0.078 / +0.148 / +0.146; on G0w's headline
  +0.8376 / +0.7924 / +0.7296 / +0.9179, so the third is +0.730, not +0.729 (n5); closing 2.89 / 2.25 / 4.88 / 4.53
  (round 23: 2.86 / 2.17 / 4.86 / 4.52); C_P⁰ leads by 0.207 / 0.132 / 0.060 / 0.028, C₁ 0.261 / 0.273 / 0.313 / 0.359
  below the entry; the falls of C_P⁰, the entry and C₁, the optimum and the root ratios and shares: all as stated.
- Level four: targets and gains as stated; log₁₀ S_F 14.572 → 14.466, 13.550 → 13.377, 20.670 → 20.479, 17.520 →
  17.364; S_M 14.671, 13.640, 20.638 (20.637), 17.355; the sums and their falls, the closing distances, the moves of the
  optimum and the leads 0.287 / 0.213 / 0.094 / 0.035: all as stated.
- 𝔨_γ/𝔨₁ 0.340–0.342 (D_A) and 0.340–0.373 (D*); 𝔰₁ ≤ HMAX in every run (HMAX 7.556 × 10⁻⁴ for D_A, 1.7355 × 10⁻⁴
  for D*); the calls 4,677 / 4,305 / 5,740.

**The selection (m1).** The record's max_new_over_old is the largest YN_/YI_ (levelI.py line 889), a ratio of the
brackets, which are squares (YI_ = dgam²(…)², line 881); the root ratio is half its log (line 886). So 0.43 / 0.47 /
0.42 / 0.45 and 0.237 / 0.329 / 0.239 / 0.434 are bracket ratios; the roots' ratio is at most 0.656 / 0.683 / 0.644 /
0.669 and 0.487 / 0.573 / 0.489 / 0.659. More important, the program's new bracket is an upper bound of 𝔟_Π (its 𝔨_𝒳
with dgam², its 𝔯_♯ with (1 − HMAX)⁻¹, its 𝔨_dir by bisection), and its old bracket is 𝔟_o with dgam ≤ √2|∂_γ| for
|∂_γ| and its own 𝔩_D, 𝔩_J. YN_ < YI_ therefore gives only 𝔟_Π ≤ 2 · 0.467 F² 𝔟_o, F the factor by which the program's
sum exceeds the text's, not 𝔟_Π ≤ 𝔟_o; Σ^Π is the whole face at the points evaluated if F ≤ 1.03, which holds if the
program's other factors are the text's up to (1 − HMAX)⁻¹, and the records do not show that. This matters only for
C_(1,ϱ): the program scales it by 2^(−1/2) with dgam, which bounds C_(1,ϱ)^Π where s_Π = ∂_γ^1, but at a point off Σ^Π
C_(1,ϱ)^Π may be up to √2 times the program's. **The targets are robust.** C_(1,ϱ) enters the program only through the
parts with ϱ (CPr, CSN, CSNt, CsrW, Csru and the a_, b_ of Rrho, lines 1509–1735 and 1814–1861, each linear in it), so
only rt2 and rt3 of the ϱ route (line 2087), which move by at most log₁₀√2 = 0.151; at the optimum they lie at least
1.048 decades above the target at level six (rt3, which binds the route: 1.905 / 1.048 / 5.662 / 3.386; rt2 3.261 /
1.840 / 9.177 / 6.194) and 1.727 at level four (rt2 2.172 / 1.727 / 2.498 / 2.510; rt3 5.876 / 5.462 / 9.376 / 6.873),
where rt1, which does not carry C_(1,ϱ), binds. So "each target is a figure of the theorems" (P:594–596) stands, by
this margin rather than by the selection. No patched run was needed.

**sup ∂_γ^1/|∂_γ| (n6).** P:554–555 writes the scale as sup ∂_γ^1/|∂_γ| = 2^(−1/2). With the text's |∂_γ| the ratio is
at least 2^(−1/2) ((c + κ′)/(2(c² + κ′²))^(1/2) at b̂ = 0, up to 1 at c = κ′); 2^(−1/2) is the supremum against the
program's dgam (record RR = 0.70711), which is what makes the scale an upper bound. P:633 says so correctly.

## 8. Form

- Chapter-text lines are at most 121 characters, also after the labels resolve (the longest, P:164, is 121 both ways).
  The notes are at most 121, apart from the rows.
- No wrapped line of the chapter text starts with a forbidden marker. The 18 labels are lowercase, ASCII, prefix
  tl5-hfpi; none occurs in chapter 87 at the base.
- The chapter text names no file or program and contains no code and no AI language ("level four" is the paper's
  level N = 4; "I" is an index set).
- Placement at the end of chapter 87, after rem:tl5-hfxi-what, with the pointer line, as instructed. The pointer line
  follows the pattern of 87:9894–9895; like those, it is not recorded in rem:tl5-hfxi-what's crosswalk row, which is
  the practice for pointer lines.
- The 18 rows are in order, four tab-separated columns, ASCII, and each row's line (1, 24, 38, 43, 82, 102, 108, 156,
  165, 200, 213, 298, 311, 313, 320, 351, 358, 371) holds its label.
- **Symbols.** None of 𝔨_γ, 𝔨̃_γ, 𝔨_dir, 𝔨_v, 𝔨_ℓ, 𝔨_∥, 𝔨_(E₁), 𝔨_𝒳, 𝔟_o, 𝔟_Π, Σ^Π, s_Π, 𝒳_γ, 𝒟_γ, 𝔵^Π, ∂̃_γ, ∂_γ^0,
  ∂_γ^1, ∂_γ^∥, 𝔩_D^Θ, 𝔩_J^Θ, η_Π, A_Π or Y_Π occurs in chapter 87; Π occurs only as the product sign at 87:4327 and
  87:9134. 𝔨_T and 𝔨_R occur 33 times each as 𝔨_T(υ), 𝔨_R(υ) (87:8412–8436); the section writes 𝔨_T^γ, 𝔨_R^γ, a
  near-clash the Comparison names. v_ab and y_T occur before only as generic or local names (87:3991, 8039, 8434).

## 9. Findings

**m1 (minor), P:629–634, with P:554–555, P:577–578 and P:594–596, Comparison: the selection.**
- **The text.** "the largest ratio of the new root to the old … is 0.43 / 0.47 / 0.42 / 0.45 … So Σ^Π is the whole face
  at every point evaluated, s_Π = ∂_γ^1 there, and the program's uniform scale 2^(−1/2) of C_(1,ϱ) bounds C_(1,ϱ)^Π from
  above"; P:577–578 "In the runs below Σ^Π is the whole face at every point evaluated".
- **Why.** The figures are ratios of brackets (squares). The program's brackets are upper bounds of the text's, so the
  program's selection does not give 𝔟_Π ≤ 𝔟_o; it gives 𝔟_Π ≤ 0.934F²𝔟_o, with F not recorded (§7).
- **Fix (applied).** The paragraph gives the bracket ratios with their source and the root ratios, states what they
  give (𝔟_Π ≤ 0.934F²𝔟_o, Σ^Π whole if F ≤ 1.03), that C_(1,ϱ)^Π may exceed the program's by up to √2 off Σ^Π, and why
  the targets do not depend on it (the margin of rt2 and rt3). P:554–555, P:577–578 and P:596 point to it.

**n1 (nit), P:29, lem:tl5-hfpi-transport.** "for r = 2 the statement is lem:tl5-hfj-forms (b)": that lemma's (b) is for
symmetric 2-tensors. **Fix (applied).** "for a symmetric 2-tensor A the statement is …".

**n2 (nit), P:233, lem:tl5-hfpi-c1 (a).** 𝒟 is "a function", but x, which contains it, is integrated. **Fix (applied).**
"y ≥ 0 a continuous function and 𝒟 ≥ 0 a measurable function on Σ₁(a, b)".

**n3 (nit), P:384–385, the Remark.** "come from 𝔣 in the entry (1, 1)": the term H^MN D̂²Ψ(M, N) is not part of 𝔣 in the
column; it comes from the trace in that entry. **Fix (applied).** "come from the entry (1, 1)".

**n4 (nit), P:401–402, the Remark.** "a function s that lem:tl5-hfpi-c1 (a) allows for each 𝔰₁ considered": C_(1,ϱ)^Π is
one constant for all the families. **Fix (applied).** "allows for every family and each 𝔰₁ considered, such as |∂_γ|, or
∂_γ^1 on a set on which 𝔟_Π ≤ 𝔟_o for all of these and |∂_γ| elsewhere", in the same lines; the notes' P:577 the same.

**n5 (nit), P:602, Comparison.** +0.729 on G0w's headline in seed 1 D* is +0.7296. **Fix (applied).** +0.730.

**n6 (nit), P:555, Comparison.** "sup ∂_γ^1/|∂_γ| = 2^(−1/2)" holds for the program's dgam, not for |∂_γ| (§7).
**Fix (applied).** "sup ∂_γ^1/dgam = 2^(−1/2), dgam being its bound of |∂_γ| (√2 ∂_γ^1 ≤ dgam ≤ √2 |∂_γ|)".

**n7 (nit), P:666–668, Comparison §4: the joint form of 𝔨_dir.** "the joint largest eigenvalue … would be smaller by at
most κ′/c relative (SCOPE-D §4 …)". SCOPE-D's deduction (its §4, "the sum form of the Cauchy–Schwarz bounds") is not a
bound of the joint form: on random frames with κ′/c < 0.1 and M a multiple of the identity the joint eigenvalue is down
to 0.75 𝔨_dir, and lower with M anisotropic (§3). **Fix (applied).** The note says so and calls the form not priced.

## 10. The fixed copy

/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpgrd24/P-GRD24.fixed.md,
md5 3bca259a287eae7afcace914d5e15754, 709 lines, made by
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpgrd24/tools/fix24.py
(ten exact replacements, each asserted to occur once).
- **Chapter text.** Six lines change (P:29, 233, 384, 385, 401, 402), and the count of P:1–403 is unchanged, so the
  crosswalk rows and the Placement's counts stand. Merged, the chapter has 10,871 lines, md5
  ad80a1f544aff1a1a258167eb8d66313, and the section is again Section 57.39 at 87:10469–10871.
- **Notes.** The file grows by 16 lines, all in the Comparison (m1, n4's notes line, n5, n6, n7).
- **Tested** on a fresh scratch tree of 453f8e61 with the fixed copy merged: `python3 lint.py --chapters` 62 files, 5,458
  labels, 0 hits; `python3 assemble.py --check` 0 problems; the in-memory assembled lint `[] 0`; 0 of the 5,440 numbers
  change and the 18 added are as before; lines at most 121 raw and resolved; no forbidden starts; rows unchanged.
- The repository was not touched, and nothing was committed. I started no run of the writer's program and read its
  records only (scratchpad/p24n/, scratchpad/p23n/, scratchpad/g0w/). scratchpad/bsolv/, scratchpad/prodprep/,
  scratchpad/g0x/ and the running processes were not touched. My computations (the numpy checks and the record readers)
  ran one at a time, at nice 19 under the autogroup setting.

## Verdict

**CONFIRMED WITH THE FIXED COPY.** 0 Major, 1 minor, 7 nits, all applied in the fixed copy, md5
3bca259a287eae7afcace914d5e15754, and checked.
- **The first-order step along the curves is proved.** The transport keeps D̂_(∂_γ) in every rank; the column of ∂_γ of
  the recovery is exactly the derivatives along ∂_γ of the words, with (1, 0) and (0, 0) joined along ∂̃_γ, and only the
  couplings, the residual, the nonlinear terms and H carry the whole second derivative, with ∂_γ^1; 𝔨_dir is the least
  over t of the larger coefficient.
- **𝔨_γ is the attained constant** of |D̂_(∂_γ)Ψ|² against P₁, between 𝔨₁/3 and 𝔨₁, and it replaces 𝔨₁ everywhere 𝔨₁
  enters.
- **The theorems contain round 23** at the same choices, with equality in the stated case, and the Remark, after n3 and
  n4, says exactly what is proved, including the carry-over of lem:tl5-hfxi-theta.
- **The gains are figures of the theorems at the runs' parameters**: every figure was reproduced from the records, and
  after m1 the Comparison's claim about the selection is exact; the targets hold by the ϱ route's margin of at least
  1.05 decades, against at most 0.151 that the selection could cost.
