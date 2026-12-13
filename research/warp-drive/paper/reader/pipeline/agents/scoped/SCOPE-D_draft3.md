## 3. What would be needed to draft it

One section after sec:tl5-hfpsi, at both levels (N = 4, route (𝔰); N ≥ 6, either route), with υ, 𝔲₀, 𝔲₁, the families of
forms and 𝔫 as in sec:tl5-hfj. The index letter must be chosen by the grep of P-GRD21's report header: the free Latin
letters are taken as indices, χ is P-GRD21's (held), ψ is P-GRD22's, and γ clashes with ∂_γ. Nothing earlier is
edited. Five lemmas, a definition, two theorems and a remark (deduced):

1. **The transport with the derivative along the curves, any rank.** eq:tl5-hfe-face with
   (𝔲 + 2r|D̂∂_γ| + 2rℓ_γ) |ℒ^J A|² + 𝔲⁻¹ |D̂_(∂_γ) ℒ^J A|²: lem:tl5-hfj-forms (b) with r in place of 2, the proof that
   of lem:tl5-hfa-face (b) (87:8820–8822).
2. **The directional constants of the face density.**
   - |D̂_(∂_γ)Ψ|² ≤ 𝔨_γ P₁ and |D̂_(∂̃_γ)Ψ|² ≤ (1 + κ′/c) P₁;
   - |D̂_(αE₁+ℓ)Ψ|² ≤ (α² 𝔨_(E₁) + |ℓ|² 𝔨_∥) P₁ for ℓ tangent to the leaf.

   The proof is the Cauchy–Schwarz inequality with the weights cΩ̂², κ′Ω̂², (c + κ′)Ω̂² of P₁, from
   D̂_(ê₄)Ψ = √cΩ̂ w₊ and D̂_(ê₃)Ψ = (Ω̂/√c) w₋ (lem:tl5-hf-densities, 87:3764) and ∂_γ = ê₄ − κ′ê₃ + κ′b̂∂_x
   (lem:tl5-hf-sobolev, 87:4362). With 𝔨_γ ≤ 𝔨₁ the lemma also gives lever K: 𝔨₁ replaced by 𝔨_γ in every C_S.
3. **The column of ∂_γ of the recovery at a point of the face.** The identity of §1 (d)(ii), with ∂̃_γ, v_ab and the
   term ∂_γ^1 (𝔣 − 2𝓡̂Ψ − H^MN D̂²Ψ(M, N)), from lem:tl5-hf-recovery (87:4233–4243) and lem:tl5-hf-fields (a)
   (87:3991–3992, 87:4004). This is the new step. It is linear and needs no 𝔨_♯, υ or K_rec^r.
4. **The column over a family of words.** lem:tl5-hfp-words in the form of §1 (d)(iii):
   - the directional leading terms as a third energy 𝔇_γ, with 𝔇_γ² ≤ 𝔨_dir (1 − κκ′) ε_g, counted over the distinct
     words ZJB;
   - the couplings, the nonlinear part (lem:tl5-hfpsi-nl), the residual and the H term (lem:tl5-hfr-face (a)) through
     𝔣, with |∂_γ^1|;
   - the terms with 𝔷 through 𝔏_γ;
   - for ΓB, the three kinds of lem:tl5-hfr-fam, the leading terms of the first kind.
5. **The first-order step.** lem:tl5-hfa-c1 (a) and (b) and lem:tl5-hfj-face (b) with the bracket
   𝔲₁⁻¹ (𝔨_dir^(1/2) + 𝔩_D^γ 𝔨₂′^(1/2) + 𝔩_J^γ (𝔨₂^j)^(1/2))², and C_(1,ϱ) with |∂_γ^1|² in place of |∂_γ|². The bracket
   may be taken at each point as the smaller of the old and the new, with the ϱ part of the one chosen. That gives the
   containment for every background (each new constant is at most the one with index ψ it replaces) and the last claims
   of the theorems.

**The evaluator.** scratchpad/scoped/levelD.py (built by mkD.py from g0w/levelG.py) implements exactly this bracket
(switch SD_DIR) and lever K (SD_K1). With every switch off it is levelG.py: the H check (§2.4).

**Not needed.** No new count, no change of the recovery at p (𝒳_p^υ, 𝔨_T, 𝔨_R), of the zeroth-order step's form, of the
thresholds or of the rates. The products with no factor at a point at level four (lem:tl5-hfe-face (c), 𝔜^l_(1,t)) could
take the same step but are kept, as the text keeps them; S_M leads nowhere (G0w §G0w.6, record).

## 4. Obstructions and caveats

- **No mathematical obstruction found (deduced).** Each step is an identity of the recovery or a Cauchy–Schwarz
  inequality. The identities and inequalities were spot-checked on random data (computed, §1).
- **The practical obstruction is C_P⁰.** After D alone the entry sits 0.17 decade (level 6 seed 1 D\*) to 0.38 decade
  (level 4 seed 1 D_A) below C_P⁰, so most of what D gives cannot be used until C_P⁰ falls. Lever K lowers C_P⁰ by only
  0.078–0.100, which is DK's gain in D_A. The further price of C_P⁰ is §2.3.
- **The thresholds.** Round 23's thresholds move 𝔰₁^v, not the order of the entries (G0w §G0w.3, record: after them C_P⁰
  leads in D_A, the entry in D\*). DK on top of them is §2.3.
- **Every supremum at one point.** As in G0w §G0w.6, each figure is that of a run at the parameters named, with G0w's
  rules for the forms, L, L₀, 𝔫, 𝔲₀ and υ. 𝔲₁ is G0u's rule re-formed on the new bracket, and 𝔲₀'s rule re-forms
  with 𝔨_γ.
- **θ_T is chosen per point by bisection** (κ_T = κ_R). The per-word constants use the sum form of the Cauchy–Schwarz
  bounds (the joint eigenvalue would add at most κ′/c relative, ≤ 0.01 decade in C₁, deduced).
- **The bracket's conservative choices.**
  - 𝔩_J^γ keeps the factor (1 − 𝔰₁^v)⁻¹ on 𝔞_𝔄 and 𝔯_♯, which the step does not need.
  - The nonlinear and H parts are counted as 𝔵^ψ + 𝔥, without the factor (1 − 𝔰₁^v) that the step allows on the
    first; 𝔥 is the program's HMAX ≥ 𝔰₁^v.
  - |∂_γ| is the program's upper bound |∂_v| + κ′|∂_u| = √2 |∂_γ^1| (at b̂ = 0) where it remains.
  - C_(1,ϱ) is scaled uniformly by sup |∂_γ^1|/|∂_γ| = 2^(−1/2).
- **Not priced.**
  - The joint eigenvalue form.
  - The products with no factor at a point.
  - DK at level 4 on top of the thresholds.
  - Any rule for 𝔲₁ but G0u's.

  Not run, and deduced in §2.1 instead: D alone at level 6 D_A and seed 2 D\* and at level 4 seed 1 D\*, and K alone
  except at level 6 seed 1 D_A.
