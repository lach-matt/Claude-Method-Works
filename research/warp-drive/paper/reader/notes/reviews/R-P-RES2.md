# R-P-RES2: an independent review of proofs/P-RES2.md (sec:tl5-hfphi)

**File reviewed.** research/warp-drive/paper/reader/proofs/P-RES2.md at a2be3b01 (branch ccr-af9edcf6-9a60sz), md5
d6583dc32b649196e1637d7ec242a819, 360 lines. Its parts are:
- the chapter text, P:1–146, with P:147 blank (6 labels);
- the Placement, P:148–193;
- the Comparison, P:195–351;
- the crosswalk rows, P:353–360 (6 rows).

The writer's report is notes/reports/P-RES2.md, with the two Appendix C pairs; Appendix C is proofs/P-APPC2.md (md5
0f22e34f8da9356bf1f3d9d10be66419); the program and the records are under scratchpad/pres2/ (read only). R-P-GRD24 gives
the form of this reading. Citations are P:n for the proof file, 87:n for the chapter and C:n for P-APPC2.

**Base.** chapters/87-ten-l5.md at a2be3b01, md5 bc1425ddf99bb7ab2a82a14d062f36eb, 10,466 lines: the chapter of
dc40126f, which the Placement quotes at 453f8e61.

**Verdict: CONFIRMED WITH THE FIXED COPY.** 0 Major, 4 minor, 13 nits.
- **The frame lemma holds, and the identity is exact.** F^Φ is k-orthonormal, l = (|T|/√2)E_+, n̂ = (√2/|T|)E_−, and
  ρ²|R̂ic|² is the stated sum with no cross terms; checked by hand and symbolically (§2).
- **The new constant is a bound and is at most the old one.** Part (a) holds at every point, 𝒢^Φ_J ≤ 𝒢_J term by term,
  the factor min(α₃ + 1, 2) is right (for α₃ = 0, ∂_u and ∂_v do not act on (1 + x)⁻¹), and the closed form of 𝒢^Φ_∅ is
  right. Parts (b) and (c) follow, and (b), (c), (d) of lem:tl5-hfxi-residual hold with the new numbers by their own
  proofs (§3, §4).
- **The Θ theorems are served alike**, as the section says: the residual enters them only through 𝒮[s_N[2R̂ic]] and ϱ.
- **Every figure of the Comparison was reproduced from the records**, eight differences of printed entries apart (n3).
- **The minor findings.** m1: the Comparison's "lower bound" compares a supremum with node values and counts the gains
  from v0, RIG-S1's evaluation; counted from the old lemma as stated (v1) they are smaller, by 0.036–0.051 decades in
  𝒢_(j′) at the case's μ and 0.03–0.12 in max 𝒢_J(1) at the three node pairs measured. m2: "at most about 0.03" against
  the same paragraph's 0.02–0.06. m3: Appendix C's new deduction asks targets of elements that have none and leaves the
  q_(jj′,ℓ) of (c) unnamed. m4: the pointer line and five lines of the new Appendix C texts are 121 characters.
- **The nits.** Five in the chapter text (one citation, the closure of V × S³, the J = ∅ replacement in (b), the source
  of the √w factors, three lines at 121); five in the notes; two in Appendix C; one entry records three remarks with no
  change.

## 1. Mechanics

The scratch trees are `git archive a2be3b01` of paper/reader. My merge script reads Placement item 2's old and new text
from the proof file, checks that the old line occurs once and ends the chapter, appends the pointer line, one blank line
and P:1–146, and appends the 6 rows to the crosswalk with @SCRATCH in place of @PENDING; with the argument `chain` it
appends the pointer line after the chapter's current last line instead. The tools are under
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpres2/tools/.

- **Placement.** Item 2's old line occurs once, at 87:10466, and ends the chapter. The pointer line has 121 characters,
  103 once its labels resolve, as stated. The chapter becomes 10,614 lines, md5 6089c0aa27cec0d98132e372afec0c12.
- **Checks** (merged tree): `python3 lint.py --chapters` 62 files, 5,446 labels, 0 hits; `python3 assemble.py --check`
  0 problems; the in-memory assembled lint `[] 0`.
- **Numbers.** 0 of the 5,440 existing numbers change. Added: Section 57.39, Lemma 57.307, (57.219), Lemma 57.308,
  (57.220), Remark 57.309, as Placement item 3 states.
- **With P-GRD24** (md5 3bca259a287eae7afcace914d5e15754) merged after it, its pointer line after the last line of
  rem:tl5-hfphi-what: 11,019 lines, md5 ea095bf66a0f61fac4a3aed9acaa4045; lint 5,464 labels, 0 hits; assembly 0
  problems; `[] 0`. P-GRD24 is Section 57.40 with Lemmas 57.310–57.314, Definition 57.315, Theorems 57.316 and 57.317 and
  Remark 57.318, as item 5 states; none of P-RES2's numbers moves. P-GRD24's merge key "P-GRD24.md@PENDING:" matches its
  18 rows.

## 2. lem:tl5-hfphi-frame (P:16–39)

- E_± = (E₀ ± E₁)/√2 is the orthogonal map (1, 1; 1, −1)/√2 on the first two vectors of F, so F^Φ is k-orthonormal and
  the sum of the squares of the components is kept. In F^Φ, k is the identity and ĝ is the null pair
  ((0, −1), (−1, 0)) ⊕ 1 ⊕ 1 ⊕ 1 (symbolic check).
- l = ê₄ = √c Ω̂(E₀ + E₁) = (|T|/√2)E_+ and n̂ = ê₃/(2Ω̂²) = (√2/|T|)E_− with |T| = 2√c Ω̂, by eq:tl5-hf-null-pair.
- The components of ρR̂ic in F^Φ are those listed, by def:tl5-residual (the eight f_ab, the other components zero by
  lem:warped-ricci, n9); with f_lx = √w f̃_lx and f_nx = √w f̃_nx the sum of their squares is eq:tl5-hfphi-identity,
  with the off-diagonal slots counted twice: 2f̃_ln² and the factors 4|T|⁻², |T|² on w f̃_lx², w f̃_nx². Exact.

## 3. lem:tl5-hfphi-residual (a) (P:41–66, proof P:81–118)

- **The pointwise bound.** n_α and p^(i)_γ are the functions whose suprema over V are 𝒩_α and 𝒫^(i)_γ; at (u, v) the
  chain rule of the old proof gives μ^(|α|/2)|∂^α f̃_ab(u, v, y)| ≤ n_α(u, v)B^Ξ, as t_(ab) and h′ do not depend on x,
  and the Leibniz rule gives the bound of ∂^γΔ_i by p^(i)_γ. The reordering of eq:tl5-hf-residual-lie and its evaluation
  on (F^Φ_M, F^Φ_N) are of a finite sum of components of one tensor, so no commutator enters.
- **The Δ terms.** For |α| < k the first inequality of lem:tl5-hf-residual (d) gives z_(q,α) with p^(i)_(α⁺), |α⁺| ≤ k ≤
  k₀. For |α| = k only U = {1, …, k} enters (|α| ≤ |U| ≤ k); 𝒲_q = 2R²(K₁₂^♭)²/ρ has the single component
  ρ⁻¹(1 + x)e^(−2P) at (e_1, e_1), as e^(2A) = R²e^(2P)(1 + x)/2; for α₃ = 0, (1 + x)∂^α(Δ₁/(1 + x)) = ∂^αΔ₁, and for
  α₃ ≥ 1 the second inequality gives the 2. So the factor is min(α₃ + 1, 2), and z_(q,α)c^(q,α)_33 stays finite as x →
  −1.
- **J = ∅.** The replaced slots hold: |R̂ic(e_i, e_i)| = |f̃_ii|/ρ ≤ ρ⁻¹B^Ξ. The closed form of 𝒢^Φ_∅ is the identity
  with every |f̃_ab| replaced by B^Ξ: 4|T|⁻⁴ + 2 + |T|⁴/4 + w(4|T|⁻² + |T|²) + 3 (symbolic check of the components of the
  six ρ𝒲_q on F^Φ, with ρ𝒲_xx diagonal (1, e^(−2S−2P), e^(−2S−2Q)) and R e^(−S) e^(−ζ) = 2√w).
- **𝒢^Φ_J ≤ 𝒢_J.** Minkowski over (q, α) and over U; then z_(q,α)|a^U_α ℒ^(J∖U)𝒲_q| ≤ 𝒴_(q,U,α) term by term (n_α ≤ 𝒩_α,
  p^(i)_γ ≤ 𝒫^(i)_γ; at |α| = k, min(α₃ + 1, 2) ≤ 2 with |𝒲_q| = ρ⁻¹(1 ± x)e^(−2P_i)); at J = ∅ the replaced numbers are
  at most those replaced, as p^(1)_0 ≥ e^(2P). Each case of the old split (U ≠ {1, …, k} or |α| < k, and otherwise)
  is met.

## 4. Parts (b) and (c), the opening and the Remark

- **(b)** The proof of (a) gives, at each point with |x| < 1, the root of the sum over the words of length j′ at that
  point; continuity carries it to the closures (of V in 𝒪, times S³: n6). The old (b) uses 𝒢_(j′) only through this
  inequality, the old (c) through (a) and the proof of (b) on the closures of the V_ℓ, the old (d) through (a): so all
  three hold with the new numbers. The "Moreover" chain is right, given that the J = ∅ replacement holds in (b) too
  (n7).
- **(c)** is (d) of lem:tl5-hfxi-residual read as a condition on the B^Ξ_ℓ; 𝒢^Φ_J(V_ℓ) > 0 (𝒢^Φ_∅ > 0), so the
  quotient is defined.
- **The opening and item 4.** sec:tl5-hfxi's opening counts lem:tl5-hfxi-residual among the facts common to all its
  theorems, and the Θ theorems use the residual only through 𝒮[s_N[2R̂ic]] and ϱ; "serves … alike" is right.
- **The Remark.** Five steps, as counted. The rescaling is right: t̃ = t/λ gives t̃_(ab) = λ^(−b)t_(ab) by induction and
  ∂_t̃ = λ∂_t, h̃′ = λ′h′ gives |h̃′|^(−α₂) = λ′^(−α₂)|h′|^(−α₂) and ∂_σ̃ = λ′∂_σ, so B_(ab,β)λ^(β₁)λ′^(β₂) may be taken.
  The √w factors are not k-lengths of l and n̂ (n8).

## 5. The Comparison

Reproduced from res_1A/1D/2A/2D.json, ana_s1r.txt, ana_s2.txt, cv/ and g5diag/:
- the 𝒞_f table, the excess over the old factor (1.03, 1.02, 1.11, 1.07 to 0.51, 0.43, 0.62, 0.47, and 0.25, 0.26),
  the levers per seed, the chart paragraph and RIG-S1's 4.772, 4.761, 5.313 and 5.387; eight printed differences are
  differences of the rounded entries (n3);
- the ϱ_t factor table and the per-element numbers 2𝒢^ϱ_ij, with the spreads 1.86, 1.89, 3.06 and 1.75;
- "what the nodes say" (all twenty ratios) and the J = ∅ figures 0.03 / 0.38; c(u*) = 0.0868;
- c|t′| on the use intervals: 0.27, 0.58; 0.334, 0.659; 0.283, 0.656, 0.988, against 1/h_i of 0.76–1.65;
- v0 against RIG-S1's chunks: largest relative difference 4.44 × 10⁻¹⁶ over 390 entries (n2).

**What the measured gains bound** (m1, m2). At a node and the same sampled points, the expression of the lemma is v5,
and v5 ≤ v4 (grouping over U), so the falls from v0 measured with v4 and v4w are lower bounds of the lemma's falls from
v0. But v0 is RIG-S1's evaluation (the product of suprema), and the old lemma as stated is v1 < v0. From g5diag/ (the
larger of each pair, the three rows):

    quantity                         v0 − v1        v4 − v5        (v0 − v1) − (v4 − v5)
    𝒢_(j′), case's μ, k = 2          0.043–0.047    0.004–0.008    0.036–0.041
    𝒢_(j′), case's μ, k = 3          0.059–0.062    0.009–0.013    0.047–0.051
    max_(|J|≤3) 𝒢_J(1), μ = 1        0.098–0.142    0.022–0.054    0.047–0.120 (0.120 at u = −1.12)

So against the lemma as stated the gains in the tables are upper estimates, by about 0.04–0.05 on 𝒞_f's ingredients
and up to 0.12 on the ϱ_t factor near u*. And v4 − v5 in max 𝒢_J(1) is 0.022–0.054, not "at most about 0.03" (m2). The
report (notes/reports/P-RES2.md, the last bullet of lever 4) says the same as P:348–350 and needs the same correction.

## 6. Appendix C

Each old block of the report occurs once in P-APPC2 (C:1209–1218 and C:1222–1233), and the report's four blocks equal
the writer's files. Applied to a copy and linted with the merged chapters, the writer's copy has one new hit, the added
pending marker; every label it cites resolves after the merge (and lem:tl5-hfphi-residual does not before it).
- **Definitions.** ϱ_t as one tenth of the bound on ϱ of lem:tl5-hf-linfty at level four, and f through 2f𝒮₀[𝒢], are
  what the table's numbers are: ϱ_t = G0w's ϱ/10 and f = G0w's f/10, formed with the program's factor (RIG-S1 §5). So the
  new f sentence is right, and so is the rename of the certificate maximum to B^Ξ_ij (B_ij is the box of
  def:appc-layout).
- **Well-definedness.** D^κ = D̄ ∩ {τ₁ ≤ u*} ∩ {τ₂ ≤ v*} is closed and U_ij is a box, so φ_ij is attained where defined.
- **The deductions.** The interior of U_ij with the element's chart is a set of the kind of lem:tl5-hfxi-residual
  (t′ = ξ′/h_i ≠ 0, σ with m′_j, h′_j); its closure is U_ij, so φ_ℓ = φ_ij; B^Ξ_ij is B^Ξ with k₀ = 4, B^ϱ_ij is B^Ξ with
  μ = 1 and k₀ = 3, and 𝒢^ϱ_ij is the maximum of (c) with N − 1 = 3. So B^Ξ_ij ≤ f_ij gives 𝒮[s₄[2R̂ic]] ≤ 2f𝒮₀[𝒢] by
  (b) here and (c) there, and B^ϱ_ij ≤ ϱ_ij gives ϱ ≤ ϱ_t on D^κ by (c) here, for the elements that meet the tilted
  domain, whose U_ij cover its (u, v). As written the text asks it "for every element" (m3).

## 7. Form

- Chapter-text lines are at most 121 raw and resolved; three are 121 (P:29, 96, 140), allowed, and brought to 120 in the
  fixed copy (n10). The pointer line is 121 raw (m4). No wrapped line starts with a forbidden marker.
- The six labels are lowercase ASCII, prefix tl5-hfphi; none occurs in chapter 87 or in P-GRD24. No new symbol of the
  section occurs in chapter 87; 𝒢^ϱ_ij, ϱ_ij and B^Ξ_ij do not occur in P-APPC2.
- No file or program name, no code and no AI language in the chapter text (lint, 0 hits).
- The Placement is at the end of chapter 87, after rem:tl5-hfxi-what, with the pointer line, and item 5 provides for
  P-GRD24. The six rows are in order, four tab-separated ASCII columns, each at its label's line (1, 16, 26, 41, 57,
  130).
- The new Appendix C texts have five lines of 121 characters (target 2, 9, 10; outcomes 3, 15) (m4).

## 8. Findings

**m1 (minor), P:272–273, P:283–284, P:348–350, Comparison: what the gains bound.**
- **The text.** "𝒢^Φ_J of the lemma is at most v5 ≤ v4 at each node, so the gains measured with v4 and v4w are lower
  bounds of the lemma's"; "whose gains are therefore lower bounds of its own".
- **Why.** 𝒢^Φ_J is a supremum and is at least, not at most, its values at the nodes; the comparison holds between the
  expressions at the same sampled points. And the gains are counted from v0, above the old lemma as stated (v1): counted
  from v1 they are smaller by the amounts of §5.
- **Fix (applied).** P:283–284 and P:344–351 say what holds (falls from v0, at the sampled points) and give the
  differences against v1; P:273 names v5's place in the chain (n1).

**m2 (minor), P:348–350, Comparison.** "at most about 0.03 decades below the v4 and v4w" contradicts the same
paragraph's "lowers max_(|J|≤3) 𝒢_J(1) by 0.02–0.06". **Fix (applied).** 0.03 at the case's μ, 0.02–0.06 in max
𝒢_J(1).

**m3 (minor), Appendix C, pair 1.** "B^Ξ_ij ≤ f_ij for every element", "B^ϱ_ij ≤ ϱ_ij for every element" and "the closures
of these sets, the U_ij, cover the region": f_ij is not defined for an element with no point of U_ij in the tilted domain
(φ_ij is a minimum over the empty set), and the text has just said such an element needs no targets. (c) of
lem:tl5-hfxi-residual also needs numbers q_(jj′,ℓ), which the text does not name. **Fix (corrected text).** The U_ij
cover the region, so those with a point in the tilted domain cover the (u, v) of its points, and the conditions are
asked for each of these; "with numbers q_(jj′,ℓ) as there".

**m4 (minor), form.** The pointer line (P:167) is 121 raw, and target lines 2, 9, 10 and outcomes lines 3, 15 are 121;
new text is held to 120. **Fix (applied).** Pointer line "[[sec:tl5-hfphi]] bounds the Lie derivatives of the residual
component by component ([[lem:tl5-hfphi-residual]])." (113, 95 resolved), item 2's counts updated; the corrected
Appendix C texts are at most 119.

**n1 (nit), P:272–273.** "The variants, each an upper bound at the sampled points of the next": v4w is not an upper bound
of v5. **Fix (applied).** "The variants v0 to v4w, each an upper bound … of the next, and v5, at most v4 there".

**n2 (nit), P:272.** v0 reproduces RIG-S1 to 4.4 × 10⁻¹⁶, not 2 × 10⁻¹⁶. **Fix (applied).**

**n3 (nit), P:290–307, P:330–331.** Eight differences are of the printed entries: −0.736, −0.516, −0.788, −0.494, −0.307,
−0.128, −0.304 and 0.358, which from the unrounded values are −0.737, −0.517, −0.787, −0.493, −0.308, −0.129, −0.303
and 0.359. **Fix (applied).** The table's caption says "differences are those of the printed entries".

**n4 (nit), P:214.** "Φ occurs in chapter 87 as a symbol, never as an index": a_Φ, r_Φ, 𝔫_Φ, E_Φ, R_Φ (87:6039–6226)
index by a low quantity Φ. No "^Φ" occurs, so there is no clash. **Fix (applied).**

**n5 (nit), P:252–253.** "the maximising words of 𝒢_J(1) at every node are (K13)^k": measured at |J| = 3, at two nodes
per row, in the global chart. **Fix (applied).**

**n6 (nit), P:122–123, chapter text.** "the closure of V × S³ in 𝒪": 𝒪 is a set of (u, v). **Fix (applied).** "the
closure of V in 𝒪 times S³", as 87:10154 writes it.

**n7 (nit), P:59–60, chapter text.** The J = ∅ replacement reads as part of the definition of 𝒢^Φ_J; (b) forms "the
numbers 𝒴^Φ_MN" anew, and at j′ = 0 its "Moreover" needs the replaced ones. **Fix (applied).** "…are replaced by ρ⁻¹,
here and in (b)."

**n8 (nit), P:139–141, the Remark.** The factors √w do not come from l and n̂; they come from f_lx = √w f̃_lx and f_nx =
√w f̃_nx. **Fix (applied).** "its factors 2|T|⁻², |T|²/2, √2/|T| and |T|/√2 come from l … and n̂ …, the vectors of the
residual's frame against the unit vectors of k, and √w from f_lx = √w f̃_lx and f_nx = √w f̃_nx".

**n9 (nit), P:34–36, chapter text.** The vanishing of the other components is stated in def:tl5-residual (by
lem:warped-ricci), not in the display eq:tl5-residual. **Fix (applied).** "By [[def:tl5-residual]]".

**n10 (nit), P:29, 96, 140.** 121 characters, allowed; brought to 120 by rewrapping P:29–30 and P:96–100, and within
n8's lines.

**n11 (nit), Appendix C, pair 2.** "The values of f in the table were formed with …": the (2, D_A) value of the sentence
before was formed the same way. **Fix (corrected text).** "The values of f above".

**n12 (nit), Appendix C, outside the pairs.** P-APPC2's crosswalk rows for eq:appc-target ("kept from P-APPC; the minimum
taken over the points of U_ij …") and sec:appc-outcomes, and its pending entry at C:1313, describe the old texts.
Suggested rows, for the coordinator when the edits are applied:
- eq:appc-target: "the element targets f_ij = f e^(phi_ij/2) and rho_ij = rho_t/(2 G^rho_ij); phi_ij the minimum of phi
  over the points of U_ij in the tilted domain; G^rho_ij = max_(|J|<=3) G^Phi_J (mu = 1) on the interior of U_ij";
- sec:appc-outcomes: "targets rho_t (bound of rho / 10) and f (2f S_0[G] = bound of S[s_4] / 10) per case (G0w rule
  targets / 10, thm:tl5-hfpsi4); B^Xi_ij against f_ij, B^rho_ij against rho_ij; f to be re-formed with G^Phi_(j');
  outcomes pending";
- and at C:1313 one clause: the values of f are re-formed with the numbers 𝒢^Φ_(j′), and the 𝒢^ϱ_ij entered.

**n13 (nit), recorded, no change.** (a) The Remark's "taken at one point" (P:133–134) includes p^(i)_γ, which carries
suprema over x at (u, v); its definition says so. (b) The Remark's covering clause (P:135–136) is not a difference of
the proof: finer sets in (c) help the old lemma too; it is an aside to the third step. (c) Letters: c^(q,α)_MN beside
c(u) of |T| = 2√c Ω̂, p^(i)_γ beside the point p of ϱ(p), and in Appendix C 𝒢^Φ_J beside the partition Φ of
def:appc-pou; the indices tell them apart.

## 9. The fixed copy

/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpres2/P-RES2.fixed.md, md5
05fd0dd6cd7b189813875bb217987027, 371 lines, made by
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpres2/fix/build_fixed.py
(exact replacements, each asserted to occur once, and rewrapping of the touched lines only, into the same number of
lines in the chapter text).
- **Chapter text.** Lines 29–30, 34, 60, 96–100, 123 and 139–146 change; P:1–146 keep their count, so the crosswalk rows
  and the Placement's counts stand. All lines are at most 120, raw and resolved.
- **Placement.** Item 2's pointer line and its counts (113, 95). Nothing else.
- **Notes.** The file grows by 11 lines, all in the Comparison (m1, m2, n1–n5).
- **Tested** on fresh scratch trees of a2be3b01. Merged alone: 10,614 lines, md5 4ce5430951979085ee4dde0f66438b08, lines
  1–10466 the base byte for byte, 10467 the pointer line, 10468 blank, 10469–10614 P:1–146; lint 62 files, 5,446
  labels, 0 hits; assembly 0 problems; `[] 0`; 0 of 5,440 numbers change and the 6 added are as before; no forbidden
  starts; rows unchanged. With P-GRD24 merged after it: 11,019 lines, md5 35af5ea3bc22bdd339206afc08e7ba07, 5,464
  labels, 0 hits, 0 problems, `[] 0`, P-GRD24 Section 57.40 with the numbers of item 5.

**The corrected Appendix C texts**, each the exact replacement of the corresponding old block quoted in the report:
- /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpres2/appc_target.new.txt,
  md5 e8bb698581abfd0454f9be4270a23682, 16 lines, at most 119 characters (replaces "Old" of pair 1, C:1209–1218);
- /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpres2/appc_outcomes.new.txt,
  md5 6a00494c4cfd8c77027f9b4dbae1f19e, 18 lines, at most 114 characters (replaces "Old" of pair 2, C:1222–1233).

Pair 1's first two lines are the old lines again, its display the writer's; pair 2's table is the writer's. Applied to a
copy of P-APPC2 and linted with the fixed merged chapters, the hits are the writer's copy's (the added pending marker
the only new one), every cited label resolves, and no line exceeds 120. They are to be applied after P-RES2 is merged.

The repository was not touched and nothing was committed. I read the writer's records only and started no run of the
writer's program. scratchpad/bsolv/, scratchpad/prodprep/, scratchpad/g0x/, scratchpad/scopeh/ and the running
processes were not touched. My computations (the symbolic frame check, the record readers, the merges and checks) ran
one at a time, at nice 19 under the autogroup setting.

## Verdict

**CONFIRMED WITH THE FIXED COPY.** 0 Major, 4 minor, 13 nits; every fix that changes text is applied in the fixed copy,
md5 05fd0dd6cd7b189813875bb217987027, or in the corrected Appendix C texts, and checked.
- **The section proves what it states.** The frame identity is exact; 𝒢^Φ_J bounds μ^(k/2)|ℒ^J R̂ic|/B^Ξ at every point
  and is at most 𝒢_J; (b), (c), (d) of lem:tl5-hfxi-residual hold with the new numbers; the per-cell ϱ condition is (d)
  read on the B^Ξ_ℓ. A certificate that meets the new targets proves what the closing needs.
- **The measured gains are falls from RIG-S1's evaluation.** As such they are lower bounds at the sampled points;
  counted from the old lemma as stated they are smaller, by about 0.04–0.05 decades on f's ingredients and up to 0.12 on
  the ϱ_t factor near u*, at the nodes measured.
- **Appendix C's new targets are the right ones**, and with m3's correction the deduction from the certificates is
  complete.
