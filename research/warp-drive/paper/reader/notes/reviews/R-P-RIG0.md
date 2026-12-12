# R-P-RIG0: an independent review of proofs/P-RIG0.md (sec:tl5-hfxi)

**File reviewed.** research/warp-drive/paper/reader/proofs/P-RIG0.md at 6d6250ef (branch ccr-af9edcf6-9a60sz), md5
8ce33c5e71f32a7ad5025b88f7408892, 481 lines. Its parts are:
- the chapter text, P:1–391, with P:392 blank (12 labels);
- the Placement, P:393–464;
- the crosswalk rows, P:465–481.

The writer's report is notes/reports/P-RIG0.md. The brief (scratchpad/rprig0/BRIEF.md) names S-RIG §1.3 and §3.6 as the
scope. R-P-GRD22 gives the form of this reading.

**Base.** chapters/87-ten-l5.md, md5 0061f4d3deae09ebbf6d111c205f4fc6, 9641 lines. It is the same at 56924576, the base
the Placement names, and at 6d6250ef (that commit adds only the proof and the report). Citations below are P:n for the
proof file, 87:n for the chapter and C:n for proofs/P-APPC2.md (md5 9986b695, not touched).

**Verdict: CONFIRMED WITH THE FIXED COPY.** 0 Major, 2 minor, 8 nits.
- **lem:tl5-hfxi-thresholds is right.** I read every line of the chapter that carries 𝔰₁^v: 192 lines (231
  occurrences), 87:6392–9639. Each use is of one of the four kinds of the proof, and each survives 𝔰₁^Ξ ≤ 𝔰₁^v and
  upper bounds 𝔵′ < 1 in place of the 𝔵's (§2).
  - The hardest cases hold: the three recovery lemmas take any 𝔥 ∈ [0, 1); the factors (1 − 𝔰₁)⁻¹ and the factor of ϱ
    come from them and from the products; at N = 4 the factor (1 − 𝔵^ψ_q)⁻¹ needs no order between the two new 𝔵's.
  - The existence never uses 𝔵 ≤ 1/4 or 𝔰₁^v ≤ 1/16. (b) and its bound 1/6, and (c), are right.
- **def:tl5-hfxi-terms and lem:tl5-hfxi-couplings are right.** I derived the recursion from eq:tl5-hf-system and the
  H = 0 map of lem:tl5-hf-recovery myself, with the same bijection and the same count C(j, m + 1) (§3).
  - Every quantity named is bounded.
  - A toy model of the substitution never exceeds the recursion: 35 random cases, ratio at most 1 (to 12 digits).
  - The program's recursion (levelG.py 82–130) is this one in its default mode. Its optional mode 'm1' is not: it
    counts the same-level term once, and the toy model shows that this is not a bound. The writer's list of input
    differences is accurate.
- **lem:tl5-hfxi-residual (a), (b) and (d) are right** against lem:tl5-hf-residual (e) as merged (§4). In (c) the
  argument is right, but the hypothesis is too strong for the use the Placement names: m1.
- **lem:tl5-hfxi-rates and lem:tl5-hfxi-data are right** (§5, §6).
  - Positive semidefiniteness of the cell matrix, or the allocation on the cell, does give admissibility as
    def:tl5-hf-rates defines it.
  - δ_w enters only A_ψ; I checked all 38 lines of the chain that carry it. The bound of δ_w² in (b) is right.
- **lem:tl5-hfxi-choices: the conclusion is right, but its account of continuity is not (m2).** No proof uses a
  derivative or a modulus of continuity of υ, 𝔲₀, 𝔲₁, 𝔲_M or 𝔫 (§7).
- **The minor findings.**
  - m1: lem:tl5-hfxi-residual (c) asks the open sets V_ℓ to cover the (u, v) of D^κ; its proof needs only that their
    closures do. Appendix C's certificates are suprema over the closed use intervals U_ij, whose interiors miss u = −10
    and v = 1/2.
  - m2: lem:tl5-hfxi-choices says that the functions of the point formed from the free functions are continuous, and
    that the definitions of the constants presuppose this. Neither holds: 𝔣₂^(o,j) and 𝔣₂^(i,j) are formed from 𝔫 by a
    choice at each point, and they are not continuous.
- **The nits.**
  - Five in the chapter text: n1, the scope of (j′ < j) in the recursion; n2, the order of the names ℳ, ℱ, ℋ; n3, the
    missing 𝔞_𝔄^υ(ΓB) in (c) and the Remark's reason; n4, "symmetric" in rates (c); n5, the range of υ in
    lem:tl5-hfr-low.
  - Three in the notes: n6, Placement item 6 (stale line numbers, symbol ranges); n7, item 4 (𝒫 and 𝒬 meet P-GRD23's
    draft); n8, item 5 (V for the elements, and the clash with the name B_ij).
- **The three open points.** All three are right.
  - ϱ_t needs the element's conversion factor.
  - B_ij is B^Ξ with k₀ = 4, and its name clashes with Appendix C's element box.
  - Measurability does not block an evaluation, but a sentence on upper integrals is advisable (§10).
- A tested fixed copy applies all ten fixes: md5 fb882d5908927bcf20c1cc3dbb10236f, 490 lines (§12).

## 1. Mechanics

The scratch tree is `git archive 6d6250ef` of chapters/, assemble.py, lint.py and OUTLINE.md, under
scratchpad/rprig0/tree/. The Placement is applied by scratchpad/rprig0/tools/merge.py. It reads item 2's old and new
text from the proof file and checks that the old text occurs once and ends the chapter.

- **Placement.**
  - Item 2's two old lines occur once, at 87:9640–9641, and they end the chapter.
  - The pointer line has 120 characters, and 110 once its labels resolve, as stated. It follows the pattern of 87:9337.
  - The section follows after a blank line. The chapter becomes 10,034 lines, the section at 87:9644–10034, as item 3
    says.
- **Checks** (each with the CPU prefix, at nice 19, one at a time):
  - `lint.py --chapters`: 62 files, 5424 labels, 0 hits.
  - `assemble.py --check`: labels 5424, problems 0.
  - In-memory check: `[] 0`. I did not run plain `assemble.py`.
- **Numbering** (tools/check.py, from assemble's own functions):
  - 0 of the 5,412 existing labels change, and 12 are added.
  - The section is Section 57.37. It has Lemma 57.291, Definition 57.292, Lemmas 57.293–57.297, Remark 57.298 and the
    displays (57.209)–(57.211). Item 3 agrees.
- **Crosswalk.** The 12 rows are in chapter order, give the line of their labels (1, 17, 25, 106, 128, 137, 219, 236,
  290, 324, 349, 376), are ASCII, have 4 tab-separated columns and follow crosswalk/87-ten-l5.tsv. The labels are
  lowercase.
- **Format.**
  - The longest chapter-text line has 121 characters (P:4), also with every label resolved. The notes are at most 121.
  - No wrapped prose line starts with "+ ", "- ", "* ", "> ", "#", "=" or "|". Three indented display continuations
    start with "+" or "=" after their indent (P:172, 189, 335), as the chapter's displays do (87:4425).
  - The chapter text names no file or program and has no code and no AI language. The only pattern hit is the word I,
    a word of Γ.
- **Index.** No label has the prefix tl5-hfxi, and no constant carries the index Ξ after 87:3650. P-GRD23's draft
  (scratchpad/reader/pgrd23/P-GRD23.md, under way) uses Θ and the prefix tl5-hftheta, and has no Ξ. The symbol census
  of item 6 is right in its conclusion; its line numbers are not (n6).

## 2. lem:tl5-hfxi-thresholds (P:17–104) holds

**The census.** I listed every occurrence of 𝔰₁^v in the chapter with its context: 192 lines, 231 occurrences. The
writer's "192 occurrences" counts lines. All of them lie in sec:tl5-hfv to sec:tl5-hfpsi, and each is of one of the four
kinds.
- **(i) The hypothesis 𝔰 ≤ 𝔰₁^v on Q(a, b)**, and its consequences.
  - Hypotheses: 87:6530, 6643, 6664, 6702, 6861, 6902, 6985, 7099, 7159, 7840, 8071, 8234, 8277, 9417, 9467.
  - The recoveries with 𝔥 = 𝔰₁^v: 87:6655, 6685, 6918, 6989, 7117, 8169, 8289, 8523, 8687. They are lem:tl5-hfz-rec,
    lem:tl5-hfk-rec and lem:tl5-hfr-rec, and all three are stated for every 𝔥 ∈ [0, 1) with |H| ≤ 𝔥 at the point
    (87:6582, 8036, 8426).
  - The products with the constants of absorption: 87:6543, 6658, 9461, 9494, 9501.
  - The factor 𝔰₁^v of ϱ: 87:6460, 6558, 6735, 6752, 7599, 7992.
- **(ii) The bootstrap.**
  - Step 1: 87:6409, 6455, 6554–6556, 6749–6750, 7029, 7222, 7779, 8365.
  - The choice of 𝔜 in thm:tl5-hfc: 87:7766–7767. It needs only 𝔜 𝔰_* < Y_c 𝔰₁, for any threshold.
  - |h| < c_* κ_m/2 and |H| < 𝔰_(θ,v) after Step 1 (87:6409, 4646 in its later forms). Persistence uses |H| ≤ 1/8
    (87:6417–6418, 7782).
- **(iii) Numbers in the constants.**
  - 𝔨_♯(𝔰₁^v), k₁, k₂^z, k₃^z and 𝔵^z: 87:6614–6623. The other places: 87:6632, 6822–6850, 7107, 8132–8135, 8281–8282,
    8499–8501, 8550, 8591–8594, 8634–8643, 8963, 9422, 9518.
  - In every absorption the inequality is m ≤ ℓ + y m′, with m′ ≥ 0. A larger 𝔵′ < 1 still solves it, as P:83–85
    says. The same holds for the t-argument of lem:tl5-hfq-theta, t ≤ 1 + 𝔵 t.
  - The places where 𝔵 enters a bound and is not absorbed hold for any 𝔵′ ≥ y. These are the nonlinear parts
    𝔵^z (2μ^(−(|C|+1)/2) 𝒥_g + 𝔐) (87:6695, 6925, 7125) and the identity 2(1 − 𝔵) + 2𝔵 = 2 (87:9568).
- **(iv) Comparisons only.**
  - 87:6468, 6660–6661, 6724–6729 and 6759–6761 use 𝔰₁^v ≤ 1/16 or 𝔵 ≤ 1/4. So do 9436, 9480 and 9586
    (𝔵^ψ ≤ 𝔵^ψ_q ≤ 𝔵^z).
  - No existence step uses a numerical bound of an 𝔵. I grepped every "𝔵… ≤" and "𝔵… <".
  - In any case 𝔰₁^Ξ ≤ 𝔰₁^v keeps 𝔰₁ ≤ 1/16.
- **Descriptive remarks** that list the thresholds as unchanged: 87:7813, 8009, 8209, 8400, 8761, 9074, 9335, 9639.

**The hardest cases** of the brief.
- **𝔥 = 𝔰₁^Ξ.** In lem:tl5-hfz-abs (87:6655) the bound |H| ≤ 𝔰 ≤ 𝔰₁^v ≤ 1/16 is used only to apply lem:tl5-hfz-rec, which
  needs 𝔥 < 1; 1/16 enters only the comparison 𝔨_♯ < 2.45.
- **lem:tl5-hfr-low** is an existence step. Its proof (87:8617–8622) uses 𝔨_♯² > 4𝔨_tr², which is an identity for
  every 𝔥, and υ ∈ [1/7, 7].
- **The factors (1 − 𝔰₁^Ξ)⁻¹.** They come from (1 − 𝔥)⁻¹ in front of |𝔣| in eq:tl5-hfz-rec. So the constants of
  absorption carry (5/8)(1 − 𝔰₁^Ξ)⁻¹, and their products with 𝔰 ≤ 𝔰₁^Ξ are at most the right sides of eq:tl5-hfxi-x. ✓
- **The factor of ϱ.** The bound k₂^z 𝔰 ϱ ≤ 𝔰₁^Ξ k₂^z ϱ holds under 𝔰 ≤ 𝔰₁^Ξ. ✓
- **N = 4.**
  - Step (a) of lem:tl5-hfpsi-point gives the product y ≤ (5/8)(1 − 𝔰₁^Ξ)⁻¹ 𝔰₁^Ξ k₃^ψ(p).
  - Pointwise k₃^ψ ≤ k₃^ψ(ν) (87:9507–9509). So y ≤ 𝔵^(ψ,Ξ)_q, and the absorption closes with (1 − 𝔵^(ψ,Ξ)_q)⁻¹,
    whatever the order of 𝔵^(ψ,Ξ) and 𝔵^(ψ,Ξ)_q. This is the argument of P:85–86. ✓
- **The thresholds 𝔰₀.** They "keep k₃" (87:6641), and they enter only through 𝔰₁^v. With 𝔰₁^Ξ ≤ 𝔰₁^v ≤ 𝔰₀/2, every
  hypothesis 𝔰 ≤ 𝔰₀^♮, 𝔰₀^μ or 𝔰₀^q (87:5825, 6085, 6192) holds. ✓

**A cross-check.** P-GRD23's draft makes the same census independently, for its lem:tl5-hftheta-small (its P:11–16).
It agrees with (i)–(iv).

**(b).** If k₃^Ξ ≥ sup k₃, then min(𝔰_♭, 1/(2k₃^Ξ)) ≤ 𝔰₀, so 𝔰₁^Ξ ≤ 𝔰₁^v; and 𝔰₁^Ξ > 0.
- Pointwise k₃^ψ ≤ k₃^♮(μ) ≤ k₃^♮(ω) = k₃ (87:9436, 9424–9426). At N = 4, k₃^ψ(ν) ≤ k₃^♮(ν) = k₃ (87:9509–9510). So
  the minima with k₃^Ξ are upper bounds, and the orders hold.
- 𝔰₁^Ξ k₃^Ξ ≤ 1/4 and (1 − 𝔰₁^Ξ)⁻¹ ≤ 16/15 give 𝔵^(z,Ξ) ≤ (5/8)(16/15)(1/4) = 1/6. ✓
- Computed: 10⁵ random (𝔰_♭, k₃^Ξ, c_* κ_m/2, 𝔰_θ^Ξ) give at most 0.16641.

**(c).**
- I checked 𝔨_♯² = 1 + 2𝔥(𝔥 + √2)/(1 − 𝔥)² + 4𝔨_tr² by hand, from (2 + √2𝔥)² = 4 + 4√2𝔥 + 2𝔥².
- This gives the two displayed forms of 𝔨_T(υ)² and 𝔨_R(υ)², and both are increasing (87:8430). Computed on a grid of
  𝔥 and υ: increasing.
- K_rec^r is an infimum of nondecreasing functions. ✓
- The list leaves out 𝔞_𝔄^υ(ΓB), which is formed with 𝔨_T(υ) and 𝔨_R(υ) (87:8551–8553). It is nondecreasing in them
  (n3).

**(a), (ii) and the conclusion.**
- η₀ < 𝔰₁^Ξ puts 1/2 in Σ_*, as 𝔰 ≤ η₀ on N₀.
- 𝔰_*^ψ < 𝔰₁^Ξ makes Σ_* open, and the choice of 𝔜 is that of 87:7766.
- 𝔰₁^Ξ ≤ min(c_* κ_m/2, 𝔰_(θ,v), 1/8). ✓

## 3. def:tl5-hfxi-terms and lem:tl5-hfxi-couplings (P:106–217) hold

**My derivation.**
- In eq:tl5-hf-system (87:4201) a term (k, S), |S| = m, has the operator 𝔏_(Z_S) 𝒦[π^(Z_k)] = 𝔭_K, with K = (Z_(s₁), …,
  Z_(s_m), Z_k). It acts on Ψ_J, J = J(k, S), |J| = j − 1 − m.
- For fixed (k, S), I ↦ (K, J) is a bijection: S ∪ {k} gets K in order, the rest gets J in order.
- The number of terms with |S| = m is Σ_(k=1)^j C(k − 1, m) = C(j, m + 1), by the hockey-stick identity.
- Substituting D̂²Ψ_J = ℛ^V (D̂Ψ_(ZJ))_Z + ℛ^D D̂Ψ_J + ℛ^Y Ψ_J + ℛ^L L̂Ψ_J (the H = 0 map, 87:4224, with D̂ℒ_ZΨ_J =
  D̂Ψ_(ZJ)) gives exactly P:171–172. The ℛ^V part reaches level j − m, the D, Y part level j − 1 − m, and the ℛ^L part
  the levels of 𝔄_(JJ′).
- The three stacked maps over the words K have the norms of def:tl5-hfxi-terms by the bijection. For the first:
  (Z, J) ↦ ZJ is a bijection onto the words of length j − m, which gives P:188–189.
- The triangle inequality over the C(j, m + 1) terms gives eq:tl5-hfxi-recursion. The bases are 𝔄_(∅J′) = 0 and
  𝔔_(∅∅) = 1, and 𝔔_(IJ′) = 0 for J′ ≠ I with |J′| ≥ |I|.
- The same-level coupling is the m = 0 part of ℭ^Ξ_(jjϰ) = j ℳ_(0,ϰ). This is why "(j′ < j)" must not apply to the
  first two lines of the display (n1).
- In def:tl5-hfxi-terms, ℋ_m is the norm of the second map and ℱ_(m,ϰ) that of the third, as the sentence after the
  display says. The list before it names them in the other order (n2).

**Per word (b).**
- The norm of v_Z ↦ 𝔭²_K · ℛ^V v, normed by |v_Z|, bounds the norm of the contribution to 𝔄_(I,ZJ) in the jet norm
  (|D̂Ψ|² + |Ψ|²)^(1/2) of lem:tl5-hf-linfty (87:4490).
- ‖𝔭²_K ℛ^L 𝔄_(JJ′)‖ ≤ ℋ′_m ‖𝔄_(JJ′)‖, as both norms have |·| on L̂Ψ. Terms that hit the same J′ are handled by the
  triangle inequality. ✓

**What is bounded.**
- **𝔅_N:** 𝔒 is √c Ω̂³ μ^((j−j′)/2) times ℭ (87:4265), so nonnegative multiples. **s_N:** nondecreasing in 𝔮 (87:4276).
- **α_𝔄^(j,ν′):** the definition at 87:5641 and 87:6615 is the sum computed at P:206–208, with the factor √2.
  **q₁:** 87:4486.
- **The sums in every k₃:** k₃ (87:4488), k₃^⋆/k₃^♮ (87:5311, 5719), k₃^♮(μ) and k₃^♮(ν) (87:6031) and k₃^ψ (87:9421).
  All have Σ_(J≠C) ν′^((|C|−|J|)/2) ‖𝔔_CJ‖ (c_(|J|) + 1) with ν′ ∈ {1, μ, ν}, which is the third display.
- **The norms 𝔞:** 𝔞_𝔄(B), 𝔞_𝔄(𝔚), 𝔞_𝔄(𝔙), 𝔞_𝔄^k and 𝔞_𝔄^k(ΓB) as cited (87:6667, 6909, 7115, 8081, 8245).
- **The new 𝔞_𝔄^υ(ΓB) ≤ K_♯^υ(p) 𝔞_𝔄(ΓB):** its map is that of 𝔞_𝔄(ΓB) with components multiplied by 𝔨_T(υ)|T(p)|⁻¹
  or 𝔨_R(υ)λ_M(p)^(−1/2), both at most K_♯^υ(p) (87:8436, 8551–8553). ✓
- No other coupling norm enters the constants. A grep of 𝔞_𝔄 after 87:8760 finds only these forms.

**(c).** If D has only a +-component ξ, then D(E₀) = D(E₁) = ξ/2, so |D|² = |ξ|²/2. Hence ℳ_(m,±) ≤ 2^(−1/2) ℳ_m, and
likewise for ℱ. The bound of ℳ′_m is the Cauchy–Schwarz inequality over seven terms. ✓

**A toy-model test** (computed; tools/coupl_test.py, independent of the writer's code).
- An alphabet of A letters, random maps 𝔭²_K, 𝔭¹_K, 𝔭⁰_K and ℛ^V, ℛ^D, ℛ^Y, ℛ^L, and jets in components (ξ₊, ξ₋, ξ_∥,
  ξ₀).
- It builds 𝔄_IJ and 𝔔_IJ by the substitution of def:tl5-hf-coupling, word by word. Then it compares ℭ_(jj′ϰ), 𝔮_(jj′),
  Σ_(|J|=j′) ‖𝔄_IJ‖ and Σ ‖𝔔_IJ‖ with the recursion formed from the stacked and per-word norms.
- (A, N) = (2, 3), (3, 3) and (2, 4); 20, 10 and 5 seeds. The largest ratio, actual over bound, is 1.000000000000. It is
  attained at the base cases (ℭ_(11ϰ) = ℳ_(0,ϰ), 𝔮_(jj) = 1), and never exceeded.

**The program** (scratchpad/g0w/levelG.py 82–130).
- Its recursion is eq:tl5-hfxi-recursion:
  - C[j][j−s] += C(j, s+1)·mv is ℳ_(s,ϰ).
  - C[j][j−1−s] += C(j, s+1)·(P2 + P1)·w, w = (2^(−1/2), 2^(−1/2), 1, 0), plus C(j, s+1)·(P3 + P0) on component 0, is
    ℱ_(s,ϰ) with the weights of (c).
  - Q11 is ℋ_s, X11 is ℋ′_s and √7·cs_x is ℳ′_s.
  - a, b, al and bl are 𝒜^Ξ and 𝒬^Ξ, also summed over j′.
- Not covered: **line 116, the option 'm1'** (MULT1, a sixth argument) uses the count 1 in place of C(j, 1) = j at s = 0.
  - The lemma does not cover it.
  - The toy model gives same-level norms up to 2.99 ℳ₀ at j = 3 and 3.98 ℳ₀ at j = 4, so the count 1 is not a bound.
  - It is labelled "G0b's same-level count … for the attribution", and g0c holds records made with it (…_m1.json).
  - An evaluation must not use it. The writer's report does not mention it.
- The writer's list of input differences is accurate:
  - DZ1 is hard-coded (line 18);
  - DZ2 is the Killing estimate (line 90);
  - exactm takes the "sup over three phases of phi" (g0c/exactm.py:3);
  - RC = (√3 + 8/3)K_rec and r0 = (8/3)‖𝓡̂‖ + √2‖𝒞‖ (lines 87–88) are larger than the H = 0 constants √3 + 2 and 2 of the
    proof of lem:tl5-hf-recovery.

## 4. lem:tl5-hfxi-residual (P:219–288): (a), (b), (d) hold; (c) holds with the closures

**(a).**
- **The chain rule.** As t depends on u only and σ on v only, ∂_u^a = Σ_b t_(ab) ∂_t^b with t_(a+1,b) = ∂_u t_(ab) +
  t′ t_(a,b−1). The definition at P:222–223 is consistent (t_(a+1,0) = 0, t_(a+1,a+1) = t′ t_(aa)), and ∂_v = h′⁻¹ ∂_σ.
  With β = (b, α₂, α₃), |β| ≤ |α| ≤ k₀, so μ^(|α|/2) sup |∂^α f̃_ab| ≤ 𝒩_α B^Ξ. ✓
- **The Leibniz rule** for Δ₁ and Δ₂ gives 𝒫^(i). ✓
- **Against lem:tl5-hf-residual (e) as merged (87:4066–4072),** term by term:
  - The six f̃_ab give the first kind.
  - Δ_i with U ≠ {1, …, k} or |α| < k gives the second kind, with |α⁺| = |α| + 1 ≤ k and the weight μ^((k−|α|−1)/2),
    k − |α| − 1 ≥ 0.
  - The top terms U = {1, …, k}, |α| = k give the third kind, with 2 sup |a ρ⁻¹ e^(−2P_i)|.
  - For k = 0 the only term of Δ_i is the top term, as it must be.
- The suprema are over V × S³ and V × (−1, 1), as in (e). ✓

**(b).** There are 7^(j′) words, so 𝒢_(j′) ≤ 7^(j′/2) max 𝒢_J. Then (Σ_(|J|=j′) |ℒ^J(2R̂ic)|²)^(1/2) ≤
2μ^(−j′/2) 𝒢_(j′) B^Ξ, and inserting this in eq:tl5-hf-sn with q ≥ 𝔮 gives 2B^Ξ 𝒢^q. ✓

**(c).**
- 𝒢 is upper semicontinuous: {𝒢 ≥ c} is a finite union of closed sets. So 𝒮₀[𝒢] is defined, and 𝒮 needs only a
  bounded measurable function (87:3921).
- At p with (u, v)(p) ∈ cl V_ℓ, s_N ≤ 2B^Ξ_ℓ 𝒢_ℓ ≤ 2f e^(φ_ℓ/2) 𝒢(p) ≤ 2f e^(φ(p)/2) 𝒢(p).
- e^(−φ)(2Ω̂² s_N)² ≤ (4fΩ̂²𝒢)², and likewise with √c. So each face norm is at most 2f times the unweighted one. ✓
  𝒞_f = 2𝒮₀[𝒢].
- **But (c) asks more than its proof uses (m1).** It asks that "open sets … cover the set of the (u, v) of D^κ". The
  proof uses only that the closures do: "ℓ with (u, v)(p) in the closure of V_ℓ", and (a) at p by continuity.
  - Appendix C's certificates bound suprema over the closed use intervals U_ij (C:1199–1201). So the open sets available
    for an element are the interiors of the U_ij.
  - These miss the points of D^κ with u = −10 or v = 1/2, where "the first boxes begin" (C:45). So as stated, (c) and
    (d) do not apply to the covering of Item 5.

**(d).** With μ = 1, (a) holds on cl V_ℓ × S³ for |J| ≤ N − 1 by continuity. ϱ(p) is a supremum over Q(τ₁(p),
τ₂(p)) ⊂ D^κ of |ℒ^J(2R̂ic)|, |J| ≤ N − 1 (87:4481; at level four |J| ≤ 3, 87:4927). ✓

## 5. lem:tl5-hfxi-rates (P:290–322) holds

- **(a).** For n ≥ 0, a_o + κa_i ≥ α_ℓ + κβ_ℓ ≥ 0, and likewise for a_i + κ′a_o. Then nᵀℰ_o(p)n ≥ nᵀĒ_o n ≥ 0, and
  nᵀ𝔐(p)n ≤ nᵀ𝔐̄n, as every n_ϰ n_λ ≥ 0.
  - The products of the nonnegative bounds give the left side of eq:tl5-hf-admissible ≥ nᵀ𝔘_ℓ n.
  - 𝔘_ℓ has nonpositive off-diagonal entries. So copositivity is positive semidefiniteness, by the remark at
    87:3885–3886, which gives nᵀMn ≥ |n|ᵀM|n|.
  - The rates are continuous and nonnegative, as def:tl5-hf-rates asks. ✓
- **(b).** The proof of lem:tl5-hf-allocation (87:3908–3910) at one point needs only: a symmetric 𝔐̄ with nonnegative
  off-diagonal entries, θ_ϰ ∈ [0, 1] matching the zeros of Ē_o and Ē_i, α_ℓ, β_ℓ ≥ 0, and κ, κ′ ≥ 0. ✓
- **(c).**
  - Hypothesis (b) of thm:tl5-hfpsi4 and thm:tl5-hfpsi (87:9548–9549, 9599–9600) is admissibility of (1 − ϑ₁)a_o and
    (1 − ϑ₂)a_i for (𝔅_N, E_o^N, E_i^N). These rates are continuous and nonnegative.
  - Entries of 𝔅 enter 𝔅_N with coefficient 1, so upper bounds serve; the diagonal entries 𝔟_ϰϰ may be negative.
  - 𝔒 is a nonnegative product. So the matrix formed from upper bounds and ℭ^Ξ is ≥ 𝔅_N entrywise, by
    lem:tl5-hfxi-couplings (a) and (c).
  - "Any matrix of upper bounds" must also be symmetric for (a) (n4).
- Positive semidefiniteness of the constant matrix, or the allocation on the cell, gives admissibility as
  def:tl5-hf-rates defines it, at every p of the cell. No margin is needed. ✓

## 6. lem:tl5-hfxi-data (P:324–347) holds

- **Where δ_w enters.** It is defined at 87:4609–4610; def:tl5-hf4-constants takes the same formula with N = 4
  (87:4983–4984, 4999). I checked all 38 lines with δ_w from 87:6316 to the end:
  - in the definitions of A (A_v, A_w^v, A_z, … A_j, A_ψ);
  - in the closing conditions, which are 4AB;
  - in the inequalities of Step 3 in the proofs;
  - in Remarks.
  B, η and 𝔰_*[𝔜] do not contain it, and 𝔰_*^ψ depends on it only through Y_ψ.
- **(a).** A_ψ is nondecreasing in δ_w, and B_ψ ≥ 0, so 4A_ψB_ψ ≤ 4A_ψ^Ξ B_ψ < 1. Y = 2A/(1 + (1 − 4AB)^(1/2)) is
  nondecreasing in A. 𝔰_*^ψ[𝔜] is nondecreasing in 𝔜: its term with A is a(p)𝔜 (87:7765–7766). ✓
- **(b).**
  - φ ≥ 0, as τ₁ ≥ u ≥ −10 and τ₂ ≥ v ≥ 1/2.
  - |w_±|² ≤ 2(|D̂_(E₀)Ψ|² + |D̂_(E₁)Ψ|²), so e_o ≤ 2Ω̂²(c|D̂Ψ|² + z̲|Ψ|²) and e_i ≤ 2Ω̂²(|D̂Ψ|² + z|Ψ|²).
  - |du(𝔟)| ≤ |H|(|du||T| + du(T)/2)|D̂Ψ|² with |du||T| = √2 c (87:4559) gives (√2 + 1/2)c|H||D̂Ψ|². The same with dv
    gives (√2 + 1/2)|H||D̂Ψ|².
  - Summing gives (b). ✓

## 7. lem:tl5-hfxi-choices (P:349–374): the conclusion holds; its account of continuity does not

**The uses.**
- υ is used at points only, through lem:tl5-hfr-rec, lem:tl5-hfr-fam and lem:tl5-hfr-low (87:8426–8631) and the
  constants formed with υ = υ(p) (87:8632–8634, 8963).
- The weights enter pointwise through 2⟨B, ℒB⟩₀ ≤ 𝔲|B|₀² + 𝔲⁻¹|ℒB|₀² (87:7445–7447, 7460, 9108–9144). Then:
  - integrals along the curves;
  - 𝔲₀^♯ = 𝔲₀ + 8𝔲₀⁻¹|D̂∂_γ|² (87:7873) and 𝔲₁^a = 𝔲₁ + 6|D̂∂_γ| (87:8834);
  - the closed set of lem:tl5-hff-zero (87:7906–7907).
- 𝔫 is used at points only, in lem:tl5-hfj-conv.
- No step differentiates a free function or bounds its differences. The multilinear interpolants lie in the ranges, by
  convex combination. ✓

**The ranges.** lem:tl5-hfr-low takes υ ∈ [1/7, 7] (87:8590). Its proof uses that range (87:8621–8622). The proof's
"they hold for every number υ > 0" is therefore not exact. The theorem's range for N ≥ 6 covers it (n5).

**The continuity of the functions of the point (m2).**
- The statement says that the free functions are used "through the continuity of the functions of the point formed from
  them".
- The proof says that "the functions of the point formed with them are continuous, as the definitions of the
  constants, which take suprema and integrals of them, presuppose".
- Neither holds:
  - 𝔣₂^(o,j) and 𝔣₂^(i,j) (87:9200–9201) are formed with 𝔫 by a choice at each point. They jump where the condition
    changes. So do 𝔣₂^i (87:6353–6356) and, with forms that change from face to face, the constants that take the face of
    their point.
  - The definitions take suprema of these functions, which need only boundedness, and integrals over t of such suprema.
- What the proofs use is continuity on the curves, the leaves and the faces, which the first half of the sentence says,
  and boundedness at points.
- The conclusion is unaffected. But an evaluation that relied on the stated continuity, for instance at a cell that the
  boundary of the choice crosses, could take a wrong enclosure.

## 8. The opening (P:3–15) and rem:tl5-hfxi-what (P:376–391)

- The opening states the six facts as the lemmas prove them.
- The Remark's monotonicity claim is true, but its reason does not cover C₁^υ(ΓB) of lem:tl5-hfr-fam (87:8553).
  - That constant is K_♯^υ(p) times a constant formed with the quotients 43^(1/2)𝔨_Γ^υ/K_♯^υ(p) and
    𝔞_𝔄^υ(ΓB)/K_♯^υ(p), and a quotient is not among "maxima, minima, sums, products, suprema and integrals".
  - Multiplied in, as the proof of lem:tl5-hfk-fam does with K_rec(p) (87:8116–8121), the factor leaves K_♯^υ(p), 𝔨_Γ^υ
    and 𝔞_𝔄^υ(ΓB) with nonnegative coefficients. I checked C₁^U, C₁^D, C₁^J of eq:tl5-hfp-c1, with k₁^(D,r) = K_rec^r and
    k₁^r − k₁^(D,r) nondecreasing. So the claim holds (n3).
- The rest of the Remark is right:
  - 𝔰₁^Ξ is on the helping side only in η₀ < 𝔰₁^Ξ and 𝔰_*^ψ < 𝔰₁^Ξ. η_ψ > 0 and the closing condition get harder as
    𝔰₁^Ξ grows.
  - The inputs are of order N + 3 (87:4258).

## 9. Placement, index, order with P-GRD23

- **Item 1–3.** They are right (§1).
- **Item 4.** Either order works as instructed.
  - P-GRD23's draft also appends its pointer to rem:tl5-hfpsi-what and expects the same two old lines to end the
    chapter (its rest_placement.md). Item 4 moves the later pointer into the earlier section's closing remark either way.
  - In either order both sections' numbers shift, as said.
  - "Symbols do not meet" is not quite right: the draft uses 𝒫 and 𝒬₀, 𝒬₁ proof-locally in lem:tl5-hftheta-quasi (its
    P:49–63) (n7).
  - For the coordinator, not a finding: the draft's lem:tl5-hftheta-small states, for its theorems, that 𝔰₁^v may be
    replaced by any 𝔰₁ ≤ min(𝔰_♭, c_* κ_m/2, 𝔰_(θ,Θ)) with 𝔵^z < 1. If P-GRD23 is merged first, the sentence extending
    lem:tl5-hfxi-thresholds to its theorems should cite that statement rather than repeat it.
- **Item 5.** The notes on Appendix C are right.
  - With m1 fixed, V is the interior of the use interval U_ij.
  - The name B_ij is already the element's box (C:32) (n8).
- **Item 6.** The conclusion is right. The facts given for it are not (n6):
  - The capital Ξ occurs at 87:1827–2619 (23 lines): the maps Ξ of sec:tl5-cip-existence and sec:tl5-wg-first-stage.
    The item says 87:1773–1794, the numbers of the base before lem:tl5-cip-fields was merged.
  - 𝒜, 𝒢, 𝒩 and 𝒰 also occur in sec:tl5-wg and sec:tl5-xt, up to 87:3194.
  - 𝒬, not mentioned, occurs at 87:1175–3491. All are before 87:3650.

## 10. The writer's three open points

1. **ϱ_t: right, and it should be decided before the targets are called proved.**
   - Appendix C compares B^ϱ_ij, the largest unweighted certificate of order ≤ 3 in the element's chart (t, σ, x), with
     ϱ_t = one tenth of the closing's ϱ (C:1222–1225).
   - The closing's ϱ bounds |ℒ^J(2R̂ic)|, |J| ≤ 3. lem:tl5-hfxi-residual (d) converts with 2 max_(|J|≤3) 𝒢_J(V_ij) at
     μ = 1. This factor carries the chart factors t′ = 1/(a h_i cosh ξ) (87:764) and 1/h′_j, and the coefficients with
     ρ⁻¹ = √72/R⁴. It is not ≤ 1 in general.
   - The program divides f by its conversion (levelG.py 2017: lf_ = … − log(conv_s)), but not ϱ.
   - What should be done: Appendix C should state ϱ_t as a target for 2 max_J 𝒢_J(V_ij) · B^ϱ_ij, element by element,
     as it does for f through f_ij. Equivalently, it should divide ϱ_t by the element's factor. The evaluation must use
     that form.
2. **B_ij: right.**
   - The "weighted certificate" of sec:appc-outcomes is B^Ξ with k₀ = 4: the largest over the eight f̃_ab and |α| ≤ 4
     of μ^(|α|/2) B^(ab)_(ij,α), for V = the interior of U_ij. B^ϱ_ij is B^Ξ with μ = 1, k₀ = 3.
   - In addition, B_ij already names the element's box in def:appc-layout (C:32). Appendix C should rename the
     certificate, for instance B^Ξ_ij, and define it by this formula, citing lem:tl5-hfxi-residual.
3. **Measurability: right, older than this section, and not an obstacle to the evaluation.**
   - With forms chosen per face, and already with 𝔣₂^i and 𝔣₂^(o,j), some functions of t whose integrals the constants
     take need not be measurable.
   - Every such integral enters the proofs only as an upper bound of the integral of a measurable function:
     - Step 3 of prop:tl5-hf-bootstrap (87:4675–4683) and its later forms;
     - prop:tl5-hf-linear for 𝒮 (87:3945–3954);
     - S_M, 𝔯_M and ε_M at level four, which enter the same inequality.
   - Upper (outer) integrals are monotone, subadditive and positively homogeneous, so the proofs hold with them.
   - An evaluation's upper sums over cells bound the upper integral.
   - What should be done: a sentence in the setting of thm:tl5-hfpsi4 and thm:tl5-hfpsi, or in sec:tl5-hfxi, saying
     that the integrals over t in the constants are upper integrals. That needs no condition on the forms. Restricting
     the forms to finitely many cells (S-RIG §3.6) is a second way, but it adds a hypothesis. I did not draft the
     sentence: it concerns the whole chain and is the coordinator's call. m2's fix only stops lem:tl5-hfxi-choices from
     claiming the opposite.

## 11. Findings

**m1 (minor), P:250, lem:tl5-hfxi-residual (c): the open sets must cover, where their closures suffice.**
- **The text.** "Let V₁, …, V_L be open sets of the kind above with closures in 𝒪 that cover the set of the (u, v) of
  D^κ, …"
- **Why.**
  - The proof (P:280–285) uses only that each p ∈ D^κ has (u, v)(p) in some cl V_ℓ, and (a) there by continuity. 𝒢 is
    defined by the closures.
  - Appendix C's certificates are suprema over the closed U_ij. Their interiors leave out the points of D^κ with
    u = −10 or v = 1/2, so (c) and (d), as stated, do not apply to Item 5's covering.
- **Fix (applied).** "Let V₁, …, V_L be open sets of the kind above whose closures lie in 𝒪 and cover the set of the
  (u, v) of D^κ (the sets themselves need not cover it), …". (d) refers to "the sets of (c)" and needs no change.

**m2 (minor), P:350–351 and P:370–372, lem:tl5-hfxi-choices: the continuity of the functions of the point.**
- **The text.** "… used only through their values at single points and through the continuity of the functions of the
  point formed from them" and "… and that the functions of the point formed with them are continuous, as the
  definitions of the constants, which take suprema and integrals of them, presuppose."
- **Why** (§7). 𝔣₂^(o,j) and 𝔣₂^(i,j) are formed with 𝔫 by a choice at each point and are not continuous. The
  definitions take suprema, which need boundedness only. The proofs use continuity on the curves, the leaves and the
  faces.
- **Fix (applied).**
  - Statement: "… through the continuity of the functions formed from them on the curves, the leaves and the faces;".
  - Proof: "… and that the functions of the point formed with them are bounded, as the suprema in the definitions of
    the constants need; these need not be continuous (𝔣₂^(o,j) and 𝔣₂^(i,j) of [[lem:tl5-hfj-conv]] are formed with 𝔫
    by a choice at each point), and no step uses their continuity."
  - Row: "… and the continuity of what is formed from them on curves, leaves and faces; …".

**n1 (nit), P:131 and P:137, eq:tl5-hfxi-recursion: the scope of (j′ < j).**
- **Why.** Placed at the end of the display, it reads as applying to all four lines. For ℭ^Ξ and 𝒜^Ξ the case j′ = j
  is the same-level coupling, j ℳ_(0,ϰ) and j ℳ′_0, and must be included.
- **Fix (applied).** "… and for j ≥ 1 and j′ ≤ j, for 𝔮^Ξ and 𝒬^Ξ only j′ < j, with the binomial coefficients …". The
  display loses "(j′ < j)", and its label keeps its column.

**n2 (nit), P:116, def:tl5-hfxi-terms: the order of the names.**
- **Why.** "let ℳ_(m,ϰ), ℱ_(m,ϰ) and ℋ_m be the operator norms at p of the maps" — followed by the v-map, the L-map and
  the (D, Y)-map — pairs ℱ with the L-map. The next sentence assigns ℋ_m to the second map and ℱ_(m,ϰ) to the third.
- **Fix (applied).** "let ℳ_(m,ϰ), ℋ_m and ℱ_(m,ϰ) be …".

**n3 (nit), P:44–46, P:103–104 and P:376–379: 𝔞_𝔄^υ(ΓB), and the quotients by K_♯^υ.**
- **Why** (§2, §8). (c) omits 𝔞_𝔄^υ(ΓB), which 𝔰₁^Ξ enters through 𝔨_T(υ) and 𝔨_R(υ). The Remark's reason does not
  cover the quotients in C₁^υ(ΓB).
- **Fix (applied).**
  - (c): "…, 𝔷₂^υ, 𝔨_Γ^υ and 𝔞_𝔄^υ(ΓB) of …".
  - Its proof: "…, 𝔨_Γ^υ and 𝔞_𝔄^υ(ΓB), the norm of a map whose components are multiplied by 𝔨_T(υ) |T(p)|⁻¹ or 𝔨_R(υ)
    λ_M(p)^(−1/2), are nondecreasing in 𝔨_T(υ) and 𝔨_R(υ),".
  - The Remark adds: "in C₁^υ(ΓB) of [[lem:tl5-hfr-fam]], K_♯^υ(p) times a constant formed with 43^(1/2)
    𝔨_Γ^υ/K_♯^υ(p) and 𝔞_𝔄^υ(ΓB)/K_♯^υ(p), the factor K_♯^υ(p) is multiplied in, as in the proof of
    [[lem:tl5-hfk-fam]], which leaves K_♯^υ(p), 𝔨_Γ^υ and 𝔞_𝔄^υ(ΓB) with nonnegative coefficients."

**n4 (nit), P:305, lem:tl5-hfxi-rates (c): "any matrix of upper bounds".**
- **Why.** (a) and the allocation need 𝔐̄_ℓ symmetric. Independent upper bounds of the (ϰ, λ) and (λ, ϰ) entries need
  not be.
- **Fix (applied).** "any symmetric matrix of upper bounds …".

**n5 (nit), P:359, proof of lem:tl5-hfxi-choices: "they hold for every number υ > 0".**
- **Why.** lem:tl5-hfr-low takes υ ∈ [1/7, 7] and uses it (§7).
- **Fix (applied).** "… they hold for every number υ > 0, [[lem:tl5-hfr-low]], used for N ≥ 6, for every υ ∈ [1/7, 7];".

**n6 (nit), P:451–457, Placement item 6: the census of Ξ and of the script letters.**
- **Fix (applied).**
  - "the capital Ξ occurs only at 87:1827–2619 (23 lines, the maps Ξ of sec:tl5-cip-existence and
    sec:tl5-wg-first-stage)".
  - "(𝒜, 𝒢, 𝒩, 𝒫, 𝒬 and 𝒰 occur only before it, at 87:1175–3491)".

**n7 (nit), P:421–422, Placement item 4: "symbols do not meet".**
- **Fix (applied).** "… and their labels and index letters (Ξ here, Θ there) do not meet; of the symbols only 𝒫 and 𝒬
  occur in both, in P-GRD23's draft proof-locally, in its lemma on the quasilinear term, and with other decorations."

**n8 (nit), P:438–439, Placement item 5: the elements' V, and the name B_ij.**
- **Fix (applied).** "… for the element's chart, with V the interior of the use interval U_ij, k₀ = 4: … Its
  certificates bound suprema over U_ij, and the U_ij, the closures of these V, cover the region, as (c) asks. The name
  B_ij is also that of the element's box in its def:appc-layout."

**Remarks on the report (not graded).**
- "all 192 occurrences" are 192 lines with 231 occurrences.
- The program's option 'm1' should be named in the report among the differences (§3).

## 12. The fixed copy

/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rprig0/P-RIG0.fixed.md

- md5 fb882d5908927bcf20c1cc3dbb10236f, 490 lines. Its parts are:
  - the chapter text, P:1–397, with P:398 blank (12 labels);
  - the Placement, P:399–473;
  - the crosswalk rows, P:474–490.
- **How it was made.**
  /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rprig0/tools/fix.py
  applies the ten fixes to a copy of the writer's file.
  - Each old text occurs exactly once in its paragraph, its lines joined by spaces.
  - Only the changed paragraphs are re-wrapped, by the rule of the writer's reflow.py (width 121, no forbidden line
    start). The writer's reflow.py is idempotent on the fixed chapter text (md5 90cf971a before and after), as it is
    on the original.
  - The display line of n1 is edited in place.
  - Item 3 is updated to the fixed copy: 10,040 lines, the section at 87:9644–10040.
  - The rows are regenerated with the lines of their labels, and the row of lem:tl5-hfxi-choices takes m2's wording.
- **Re-merged in a fresh tree from 6d6250ef,** it passes every check:
  - item 2 is found at 87:9640, and the pointer has 120 characters (110 resolved);
  - the chapter is 10,040 lines;
  - lint: 0 hits, 5424 labels;
  - check: 0 problems;
  - `[] 0`;
  - 0 of 5,412 existing numbers change, and the 12 added have the same numbers as before;
  - chapter-text lines are at most 121 characters, also resolved, and the notes at most 121;
  - no forbidden prose line start, and no file or program name and no code in the chapter text;
  - every new reference resolves;
  - the rows are in order, ASCII, with 4 tab-separated columns.
- **Crosswalk lines that moved.**
  - The chapter text grows by 6 lines: one in the proof of thresholds (c), one in residual (c), two in the proof of
    choices (n5, m2) and two in the Remark. The other changed paragraphs keep their number of lines.
  - The rows' lines become 1, 17, 25, 107, 129, 138, 220, 237, 292, 326, 351, 380.
- **What was not touched.**
  - No repository file was touched, and nothing was committed.
  - The program was read only, and no run of it was started. scratchpad/bsolv/, scratchpad/rig/, scratchpad/prig0/ and
    scratchpad/reader/pgrd23/ were read at most.
  - Computations: the three checks, tools/check.py, tools/coupl_test.py and two small numerical checks, each with the
    CPU prefix at nice 19, one at a time.

## Verdict

**CONFIRMED WITH THE FIXED COPY.** 0 Major, 2 minor, 8 nits. All of them are applied in the fixed copy, md5
fb882d5908927bcf20c1cc3dbb10236f, and checked.
- **The six facts are proved, and they are what the evaluation may use:**
  - thresholds and 𝔵's from upper bounds, with 𝔰₁^Ξ fixed first;
  - the couplings by the recursion with the counts C(j, m + 1), the program's default recursion being this one;
  - the residual through 𝒢_J, with 𝒞_f = 2𝒮₀[𝒢] and the bound of ϱ in (d);
  - admissibility verified cell by cell;
  - δ_w as a separate budget, bounded by the data on N;
  - the free functions continuous and in range, piecewise multilinear interpolants included.
- **m1** makes (c) and (d) apply to Appendix C's closed elements. **m2** removes a false claim about continuity that an
  evaluation could otherwise rely on.
- **Open points.**
  - ϱ_t must carry the element's conversion 2 max_J 𝒢_J (μ = 1) before it is a proved target.
  - Appendix C's B_ij should be renamed and defined as B^Ξ.
  - Measurability is best settled by a sentence that the constants' integrals over t are upper integrals.
