# RR49: findings

- **Unit:** RR49, Ch 53. `sec:loc-t5` (Further dust families at the axes) and `sec:civp-axes` (Developments of data
  of any size through the axes).
- **File read in full:** `chapters/83-localised-data.md`, md5 `68354adc351ffbe441295f0a5c702c6d`, lines 3269–4953.
- **Read only to check cited statements (same file):** 789–811 (def:loc-cone-data), 985–1060 (lem:loc-cone-borel,
  lem:loc-cone-jets), 1148–1185, 2470–2710 (thm:loc-axis, lem:loc-axis-jets), 2735–2780 (lem:loc-axis-leaf),
  2854–2930 (sec:loc-axis-reduced), 3007–3041 (lem:loc-axis-propagation).
- **Also read:** `STYLE.md`, md5 `991a0b238a9ae05b937fe81a2a2d67a4`. `PAPER.md` (md5 `c20dcebef59a146fb1bcb7bf357dbc70`)
  was not read.
- **Started:** Fri Dec 18 07:03:49 UTC 2026. **Ended:** Fri Dec 18 07:45 UTC 2026 (from `date -u`).
- **Tools:** Python 3.13.18, sympy 1.14.0 and mpmath 1.3.0. Every script is in `checks/`, and each prints `ALL OK` or
  `PASS` when the paper's claim (or the corrected claim) holds:
  - `check_principal.py` (~46 s) checks the principal parts in lem:civp-axes-principal against the Ricci tensor of a
    generic metric in natural double-null form. This includes the cancellation of `b^C ∂_u∂_v γ` in E(L̲, ∂_A).
  - `check_raychaudhuri.py` (~21 s) checks Ric_vv = −∂_v trχ + ∂_v ln Ω² trχ − |χ|² and its n = 3 reduction to
    eq:civp-axes-raychaudhuri, including the constant 1/12.
  - `check_signs.py` checks ∇²u(P, ·), θ_S, P_A^u and dv(∂_v). These give findings n1–n4.
  - `check_borel_corner.py` builds a model of the Borel construction at the corner, giving finding M1.
  - `check_corner_numbers.py` checks the numbers of prop:civp-axes-corner, prop:civp-axes-faces, lem:loc-t5-jets,
    lem:loc-t5-times, rem:civp-axes-riccati, and the memory and interval lengths.
  - `check_zeta_jets.py` checks corner compatibility of a cut-off product of jets, giving finding m1.
  - `build_patches.py` builds and validates `patches.json`. On a copy of the file it checks that each old text occurs
    once, that no patches overlap and that every new line is at most 120 characters, and it applies all patches to
    the copy.

**Counts:** M 1, m 4, n 7.

---

## RR49-M1 (M). The formal density of a further family is not supported in B_A when 𝒦_A meets the corner sphere

- **Where:** `83-localised-data.md:3372–3377`, `:3381`, `:3437–3440`, used at `:3762–3765`.
- **Text:**
  - 3372–3373: "let B_A be the set of the points within 2δ_e, in u or in v, of the points of 𝒦_A on the same generator of N,
    which contains the support of the density of the formal state below"
  - 3377: "B_A ∩ N = 𝒦_A"
  - 3381: "the row of q_A is homogeneous in q_A where ξ_A < 1, the formal density vanishing there"
  - 3439–3440: "q̂_A the sum for q_A, supported in B_A, as the derivatives of q_A vanish on N ∖ 𝒦_A"
  - 3762–3763: "q̂_A vanishes where ξ_A < 1, its support lying in the interior of {ξ_A = 1}"

**What is wrong.** The hypotheses (F-a)–(F-c) allow 𝒦_A to meet the corner sphere S_c. Indeed, (F-c) exists for that
case. Where it does, the paper's two claims about B_A fail.

1. **q̂_A is not supported in B_A.** In lem:loc-cone-borel the Borel sum has three parts: an outgoing part, an ingoing
   part, and a corner correction −Σ_{j,k} χ(u/…)χ(v/…) u^j v^k c_jk/(j!k!) with c_jk = ∂_u^j ∂_v^k at S_c. Its support
   is {|u| ≤ 2ε_B, v ≥ −2ε_B} ∪ {|v| ≤ 2ε_B, u ≥ 0}. Over a point ω with (0, 0, ω) ∈ 𝒦_A, where the jets c_jk of q_A
   need not vanish, the corner correction is nonzero in the box {0 < u, v ≤ 2δ_e}. The box contains points that are
   more than 2δ_e from 𝒦_A along both generators through them, so they are not in B_A. They can also lie off the tube
   𝒯̊_A. In the model of `check_borel_corner.py` (P = ∂_u + ∂_v, q = F(v − u), ε_B = s), q̂(2s, 4s) = −c (printed
   −1.0). This point is neither in B_A nor in the tube {|v − u| ≤ s}, and at all 36 grid points of that region the
   value is −c ≠ 0. The value is also negative, so a sign condition on the density fails as well.
2. **B_A ∩ N ⊋ 𝒦_A.** Under any reading of "within 2δ_e … on the same generator", B_A ∩ N contains the generator
   segments of length 2δ_e that issue from 𝒦_A ∩ S_c. Here δ_e = δ_c/8 is fixed by the background, not by family A.
   Those segments can leave the crossing sets, where supp ξ_A ∩ N must lie (3374–3375), and can come near the tangency
   sets.

**Consequence.** It is not proved, and for an admissible ξ_A it is false, that "q̂_A vanishes where ξ_A < 1". The step
at 3762–3765 needs this: the q_A row is homogeneous where ξ_A < 1, so q_A vanishes on 𝒯 ∖ 𝒯_A and keeps its sign along
curves. Without it the density propagation, and with it lem:loc-t5-constraints and the proof of thm:loc-t5, break for
families whose crossing set meets S_c. The theorem's statement is not affected for families with 𝒦_A ∩ S_c = ∅.

**Evidence:** `checks/check_borel_corner.py` implements lem:loc-cone-borel and reproduces the edge values. It then
exhibits the nonzero negative corner term outside B_A and outside the tube.

**Repair (REPAIR NEEDED; confidence about 85 %).**
- Take the Borel sums of ζ_A(u_A − ů_A) and of q_A at a scale δ_A ∈ (0, δ_e] that depends on 𝒦_A′. lem:loc-cone-borel
  allows any ε_B, and thm:loc-t5 lets the constants depend on 𝒦_A′. Choose δ_A so small that the generator segments of
  length 2δ_A from 𝒦_A ∩ S_c lie in the interior of 𝒦_A′.
- Define B_A as the set at 3372 with δ_A in place of δ_e, together with the corner boxes
  {|u| ≤ 2δ_A, |v| ≤ 2δ_A, (0, 0, ω) ∈ 𝒦_A}.
- Replace "B_A ∩ N = 𝒦_A" by "B_A ∩ N ⊂ 𝒦_A′". This set lies in the crossing sets by (F-b) for 𝒦_A′.
- Then the statement "q̂_A supported in B_A" holds, and ξ_A = 1 near 𝒯̊_A ∪ B_A gives 3762–3763.
- What else uses the formal state is unaffected. Û = Ů on {τ0 ≤ τ_0′} and thm:loc-t5 (d) only gain from the smaller
  support.
- No local patch is given.

---

## RR49-m1 (m). Wrong compatibility notion for the cut-off jets

- **Where:** `:3435–3437`.
- **Text:** "Let ζ_A be a smooth G-invariant function on N, supported in the crossing sets and equal to 1 near supp ξ_A ∩
  N. The fields' derivatives a_j, b_k …, and ζ_A times those of u_A − ů_A and q_A, are smooth on the edges, and at S_c
  they agree in the sense of (i) of [[def:loc-cone-data]] by (F-c);"

**What is wrong.**
- The Borel construction needs the jets to satisfy (i) of [[lem:loc-cone-jets]], ∂_v^k a_j(0) = ∂_u^j b_k(0) at S_c.
  Item (i) of def:loc-cone-data only asks for equal values on S_c. The reference is wrong.
- ζ_A times a compatible pair of jets stays compatible only if ζ_A is constant along the generators of N near S_c. A
  general ζ_A breaks this. The required property of ζ_A is free to impose, but the text does not impose it.

**Evidence:** `checks/check_zeta_jets.py`. With a ζ that varies along a generator, the two mixed derivatives are 0 and
1. With ζ constant along generators they agree.

**Repair:** patch RR49-m1 adds "and constant along the generators of N near S_c, as we may". It also replaces the
reference with "(i) of [[lem:loc-cone-jets]] by (F-c), ζ_A being constant along the generators there".

---

## RR49-m2 (m). v_A cannot be fixed with the radius δ when 𝒦_A meets the corner sphere near the axis

- **Where:** `:3452–3453`, also `:3457–3458`, `:3469`, `:3526–3527`.
- **Text:** "Fix v_A > 0 such that supp ξ_A ∩ N_o ∩ {ρ_i ≤ δ} lies in {v ≥ 2v_A} ([[lem:loc-t5-tubes]] and the choice of
  ξ_A)."

**What is wrong.**
- δ is fixed by the background, and the set 𝒲 of lem:loc-t5-tubes is only some neighbourhood of the corner circle
  S_c ∩ axis i, possibly much thinner than δ.
- If 𝒦_A meets S_c at a point with 0 < ρ_i ≤ δ, then supp ξ_A ∩ N_o ∩ {ρ_i ≤ δ} contains points with v = 0, and no
  v_A > 0 exists.
- The requirements on ψ_A at 3457–3458 (equal to 1 near those points, 0 for v ≤ v_A) then contradict each other.
- What the argument needs is a radius small enough that supp ξ_A ∩ N near the axis stays away from S_c. Compactness of
  supp ξ_A ∩ N and its disjointness from 𝒲 give such a radius.

**Repair:** patch RR49-m2 introduces δ_A ∈ (0, δ] (with the reason) at 3452 and uses it at 3457–3458 and 3526–3527. At
3469 it requires δ_* ≤ every δ_A. Nothing later depends on the radius being δ itself.

---

## RR49-m3 (m). R = 0 is claimed on {τ0 ≤ τ_0′}, but the proof gives it on {τ ≤ τ_0′}

- **Where:** `:3615`, `:3639–3640`, `:3653–3654`.
- **Text:**
  - 3615: "zero on {τ0 ≤ τ_0′}"
  - 3639: "On {τ0 ≤ τ_0′}, Û = Ů, the arcs used there lying in {τ ≤ τ(x)} ⊂ {τ0 ≤ τ_0′}"
  - 3654: "{τ ≤ τ_init} ⊂ {τ0 ≤ τ_0′}"

**What is wrong.**
- τ = τ0 + KΣχ_*ρ_i² ≥ τ0, so {τ ≤ τ(x)} ⊂ {τ0 ≤ τ(x)}. Near an axis, at a point x with τ0(x) ≤ τ_0′ close to τ_0′,
  τ(x) = τ0(x) + KΣχ_*ρ_i² > τ_0′. Then {τ ≤ τ(x)} contains points on the axis, where τ = τ0, with
  τ_0′ < τ0 ≤ τ(x). The inclusion "{τ ≤ τ(x)} ⊂ {τ0 ≤ τ_0′}" is therefore false in general.
- What is proved, and all that is used (at 3653–3654 with τ_init < τ_0′), is R = 0 on {τ ≤ τ_0′}. The arcs then lie in
  {τ ≤ τ_0′} ⊂ {τ0 ≤ τ_0′}, where Û = Ů, and θ1_F = 0 there because F ⊂ {τ0 ≥ τ_c} and τ_c > τ_0′.
- The stated result is stronger than the proof, but nothing uses the stronger form.

**Evidence:** `checks/check_corner_numbers.py` checks τ_init < τ_0′ < τ_c.

**Repair:** patch RR49-m3 replaces the statement and its two uses with {τ ≤ τ_0′}.

---

## RR49-m4 (m). The change of angle is not undone before comparing with D_max

- **Where:** `:4813–4818`.
- **Text:** "Normalise b on the second by [[lem:civp-axes-extension]] (d), … equal to the induced data on the given edges.
  [[prop:civp-axes-corner]] gives a class solution in double-null form on [a_R − η, a_R − η + σ″] × [b_R − η, b_R − η +
  σ″] × S³ that induces them;"

**What is wrong.**
- After the normalisation by (d), the extended data equal the induced data only after the change of angle.
- The solution of prop:civp-axes-corner therefore induces the transformed data, not the data of the maximal
  development. The text goes on to glue it to D_max.
- Undoing the change of angle is one sentence. It does not depend on v, and Step 4 of prop:civp-axes-faces does the
  same.

**Repair:** patch RR49-m4.

---

## RR49-n1 (n). `:3402–3403`

- **Text:** "while du(∂_v) = dv(∂_v) = du(X) = dv(X) = 0;"
- **What is wrong:** dv(∂_v) = 1. Only du(∂_v) = 0 is used, since the stress term carries du_A and the metric's
  dv-components drop out.
- **Evidence:** `check_signs.py`.
- **Repair:** patch RR49-n1.

## RR49-n2 (n). `:3416`

- **Text:** "P_A^u = g^(uv) ∂_vU_A ≠ 0"
- **What is wrong:** P_A = g⁻¹p_A with p_A = −du_A, so P_A^u = −g^(uv) ∂_vU_A. Only "≠ 0" is used.
- **Evidence:** `check_signs.py`.
- **Repair:** patch RR49-n2.

## RR49-n3 (n). `:3511` and `:3629`

- **Text:** "∇²û_A(P̂_A, ·) = ½ d(Ĝ⁻¹(dû_A, dû_A))"
- **What is wrong:** With P̂_A = −Ĝ⁻¹dû_A this is −½ d(…). Only its vanishing is used.
- **Evidence:** `check_signs.py`, including a failing control on the printed sign.
- **Repair:** patch RR49-n3, at both sites.

## RR49-n4 (n). `:3513`

- **Text:** "θ_S = −tr_(TS) ∇²(−û_A) = □_Ĝ(−û_A)"
- **What is wrong:** As in lem:loc-axis-leaf (iii), which gives θ_S = −tr_TS ∇²v = □(−v), the middle term is
  −tr_(TS) ∇²û_A. The printed middle term has the wrong sign, and the outer two terms are right.
- **Evidence:** `check_signs.py`.
- **Repair:** patch RR49-n4.

## RR49-n5 (n). `:3533`, the site the coordinator asked about

- **Text:** "spacelike with 𝒰^♭ to their past as in (2) of [[sec:loc-axis-reduced]]"
- **What is wrong:** 𝒰^♭ = {τ_init ≤ τ ≤ s*, …} lies to the future of {τ = τ_init}, and to the past of {τ = s*} and
  of the far cuts. I agree with the previous unit's referee. Line 4431 correctly excludes Σ_init, and 4638 and 4664
  read correctly.
- **Repair:** patch RR49-n5.

## RR49-n6 (n). `:3796–3797`

- **Text:** "∂_u^(j−1) of the equation does not contain ∂_u^(j−1)∂_vu_A with a nonzero factor."
- **What is wrong:** On N_i the eikonal equation is differentiated in v, and the unknowns are ∂_v^j u_A, as set up
  in the preceding sentence and in the N_i case of lem:loc-t5-jets. The u and v are exchanged.
- **Repair:** patch RR49-n6, which makes it "∂_v^(j−1) of the equation does not contain ∂_v^j u_A".

## RR49-n7 (n). `:4751`

- **Text:** "with L = L(η) < ∞ a bound for their derivatives ∇̊^i ∂_u^(m+4), i ≤ m + 3, on [0, w] × S³"
- **What is wrong:** "their" refers to the free functions, but the estimate of (b) that follows is applied to all
  the functions on N_η. Every function on N_η has finite such norms, so a bound over all of them exists.
- **Repair:** patch RR49-n7.

---

## Not reported

- In thm:civp-axes (a), prop:civp-axes-faces uses Λ ≥ 1. This is harmless: take max(Λ, 1).
- "compact tangency set" is wording only.

## Hardest steps checked and found right

- **lem:civp-axes-principal:** the principal parts of E(L̲, ∂_v), E(L̲, ∂_A) and E(∂_A, ∂_B), with no ∂_u². The
  term −(b^C/(2Ω²)) ∂_u∂_v γ_CA in Ric_uA cancels against b^B Ric_BA. Checked with sympy (`check_principal.py`).
- **eq:civp-axes-raychaudhuri** and its constant, checked with sympy (`check_raychaudhuri.py`).
- **prop:civp-axes-corner:**
  - Step 1: ∂_τ = ½(u + δ_c)∂_u + ½(v + δ_c)∂_v, the identity for 4Ĝ(∂_τ, ∂_τ), and the case bounds (sampled maxima
    21.13 ≤ 119 and 0.1133 ≤ 348).
  - δ_c = δ_1/32, and τ_c − ½ > ln(δ_c²/4).
  - The chart facts of Step 2 and the inversion of Step 7.
- **prop:civp-axes-unique:** the μ-condition, the conormals and the star-shaped sets.
- **prop:civp-axes-faces, Steps 0–6, and the criterion:** 2m + 8 = 12k + 46, 2η ≤ 1/(2(1 + L)), σ″ ≥ 2η and ℓ″ ≥ 3σ″.
- **lem:civp-axes-extension (a), (b), (d):** including b′ = ψ_u^*(b − b(u, 0)) and the change of angle on N_i.
- **lem:civp-axes-jets (iii):** the loss is at most 3 per order, so C^(m−4j) is safe.
- **prop:civp-axes-formal (b), (c)**, **rem:civp-axes-riccati** (w = w_0/(1 + w_0 v/4), v_η + σ_c ≥ V + 3σ_c/4) and
  **lem:civp-axes-free-data**.
- **lem:loc-t5-jets (b):** the induction, and m_0 ≥ k + 3 + 4j.
- **lem:loc-t5-times (a)–(d):** including the derivative bound in (c).
- **The interval and memory lengths:** L_I = s* − τ_init + 3m_* + 3 with m = 2m_* + 2.
- **lem:loc-t5-forcing:** (M0) and (M1′), the compatible paths (C2), and the Sobolev step k − 5 > 2.
- **Other sec:loc-t5 results:**
  - prop:loc-t5-grazing (b): the graph and sign argument.
  - lem:loc-t5-uniqueness.
  - lem:loc-t5-constraints: the Δ_A equation agrees with lem:loc-axis-propagation, and the weights κ_A and the phases
    are right.
- **thm:loc-t5's numbers** (k ≥ 9, m_0 = 6k + 18, m_1 = 12k + 42 = 2p) agree with thm:loc-axis. thm:civp-axes and its
  corollaries agree with the propositions.
