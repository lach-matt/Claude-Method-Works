# P-RES2 report: sharpening the residual conversion

(Saved by the coordinator from the agent's hand-back; the harness refused the agent's own write. The Appendix C texts
below are copied from the writer's files new_target.txt, new_outcomes.txt, old_target.txt and old_outcomes.txt in the
scratchpad's pres2/, with the edited copy appc_new.md, md5 dcd0d88b, beside them.) The one repository file written is
proofs/P-RES2.md, copied once; nothing was committed. Notes are in the scratchpad's pres2/NOTES.md.

## Verdict

A route holds and is drafted as **sec:tl5-hfphi, "The residual in the frame of its components"**. It uses the letter Φ
and the label prefix tl5-hfphi. It goes after sec:tl5-hfxi, with a pointer line added after the last line of
rem:tl5-hfxi-what. It contains three items:

- **lem:tl5-hfphi-frame.** The frame F^Φ = (E_+, E_−, e_x, e_1, e_2), with E_± = (E₀ ± E₁)/√2, is k-orthonormal. In
  it, l = (|T|/√2)E_+ and n̂ = (√2/|T|)E_−. The norm of the residual then has an exact form, eq:tl5-hfphi-identity:
  ρ²|R̂ic|² = 4|T|⁻⁴f̃_ll² + 2f̃_ln² + |T|⁴f̃_nn²/4 + w(4|T|⁻²f̃_lx² + |T|²f̃_nx²) + f̃_xx² + f̃_11² + f̃_22².
- **lem:tl5-hfphi-residual.** It proves three parts:
  - (a) μ^(k/2)|ℒ^J R̂ic| ≤ 𝒢^Φ_J(V) B^Ξ. The new constant is built as follows: the components are taken in F^Φ, and
    their squares are added under one root; the terms of one (q, α) are added before the absolute value is taken; the
    chart factors n_α and p^(i)_γ are taken at the point; a single supremum is taken over the whole expression; the
    factor is min(α₃ + 1, 2) at |α| = k. It also proves 𝒢^Φ_J ≤ 𝒢_J and gives 𝒢^Φ_∅ in closed form.
  - (b) Parts (b), (c) and (d) of lem:tl5-hfxi-residual hold with 𝒢^Φ_J. They also hold with 𝒢^Φ_(j′), which adds the
    words of one length at one point, and 𝒢^Φ_(j′) ≤ (Σ 𝒢^Φ_J²)^(1/2) ≤ 𝒢_(j′).
  - (c) The ϱ condition per cell: if B^Ξ_ℓ ≤ ϱ̄/(2 max_(|J|≤N−1) 𝒢^Φ_J(V_ℓ)) with μ = 1, then ϱ ≤ ϱ̄ on D^κ.
- **rem:tl5-hfphi-what.** It records the five steps of the proof that differ from lem:tl5-hfxi-residual; that the
  factors at J = ∅ belong to the norm, not to the bound; that the chart scales may be chosen for each set after the
  certificates are known (the B_(ab,β) are rescaled by the chain rule); and that the triangle inequality remains across
  q and α.

No earlier statement changes. Every new number is at most the old one, so every statement made with 𝒢_J stays true.
The section serves the ψ theorems and the Θ theorems alike (thm:tl5-hfpsi4, thm:tl5-hfpsi, thm:tl5-hftheta4 and
thm:tl5-hftheta), because the error 𝒮[s_N[2R̂ic]] and the number ϱ are common to all of them.

## What each lever became, and its measured gain per case

Everything below is log₁₀, floating point at lattice nodes and not certified. The engine is RIG-S1's, copied; its v0
reproduces RIG-S1's chunks to 4 × 10⁻¹⁶. "e" means Appendix C's element charts, which is the honest baseline because the
certificates live in those charts.

**𝒞_f per case** (the gain on f is the fall of log₁₀ 𝒞_f):

| case | old | RIG-S1 | v0 e | v2 e | v3 e | v4 e | v4w e | v4w g | gain v0 e → v4w e | gain against RIG-S1 |
|---|---|---|---|---|---|---|---|---|---|---|
| (1, D_A) | 3.747 | 4.772 | 4.992 | 4.860 | 4.563 | 4.563 | 4.256 | 4.002 | −0.736 | −0.516 |
| (2, D_A) | 3.740 | 4.761 | 4.979 | 4.849 | 4.551 | 4.551 | 4.168 | – | −0.811 | −0.593 |
| (1, D*) | 4.277 | 5.387 | 5.681 | 5.536 | 5.239 | 5.238 | 4.893 | 4.535 | −0.788 | −0.494 |
| (2, D*) | 4.239 | 5.313 | 5.523 | 5.395 | 5.091 | 5.091 | 4.712 | – | −0.811 | −0.601 |

- The excess over the old program's factor falls from RIG-S1's 1.03, 1.02, 1.11 and 1.07 decades to 0.51, 0.43, 0.62
  and 0.47 (rows in table order).
- The global chart "g" (v4w g) was run for seed 1 only; the two seed-2 cells are left empty for that reason.
- RIG-S1's figures 4.772, 4.761 and 5.313 are reproduced exactly. **Its printed 5.417 for (1, D*) is superseded by
  5.387**: it predates the ratio interpolation, as RIG-S1's own notes record.

**ϱ_t's factor**, 2 max_(|J|≤3) 𝒢_J(1):

| case | v0 | v2 | v3 | v4 | gain |
|---|---|---|---|---|---|
| (1, D_A) | 2.799 | 2.537 | 2.187 | 2.187 | −0.612 |
| (2, D_A) | 2.799 | 2.537 | 2.187 | 2.187 | −0.612 |
| (1, D*) | 4.470 | 4.156 | 3.966 | 3.966 | −0.504 |
| (2, D*) | 4.046 | 3.804 | 3.492 | 3.492 | −0.554 |

- The factor is the same in every chart: its maximising words are K13³, which carry no u- or v-derivative.
- Adding the words at one point (v4w) does not change it, since a maximum over the words commutes with the supremum.
- Per element, the allowance ϱ_ij exceeds the single ϱ_t/(2 max 𝒢) by up to 1.86 and 1.89 decades in the two D_A
  cases, 3.06 in (1, D*) and 1.75 in (2, D*). The per-element numbers are in the file.

The levers:

1. **The decomposition. Taken, as far as it goes.**
   - In F^Φ each of the eight 𝒲_q has a single component (𝒲_xx has three diagonal ones). So at J = ∅ the
     decomposition is orthogonal and the identity above is exact.
   - For J ≠ ∅, each component is bounded separately and the squares are added under one root.
   - The triangle inequality over U is avoided: the terms of one (q, α) are added before the absolute value.
   - Across q and α it is not avoidable. The certificates bound each derivative of each f̃_ab separately and fix no
     sign, so a component's bound has to add the terms. No frame makes the ℒ^J 𝒲_q orthogonal for every J at once.
   - Measured gains: frame form, v2 → v3: −0.297 and −0.297 decades on 𝒞_f in seed 1 (D_A / D*), −0.298 and −0.304 in
     seed 2; grouping over U, v4 → v5, at three pairs of nodes: −0.004 to −0.012 at k = 2 and 3, −0.009 to −0.032 with
     the words added at the point.
2. **The frame factors. Not artefacts.**
   - 2|T|⁻² = 1/(2cΩ̂²), |T|²/2 and the √w factors are the k-lengths of l and n̂ against the unit vectors E_±, so they
     belong to the closing's own norm.
   - What was an artefact: the triangle inequality attached the norm of each whole 𝒲_q to its term; and the old √15 ρ⁻¹
     left the factors out, so it is not a bound.
   - The repair: the residual's components are taken in its own frame, where the factors are absent, and the
     conversion to the closing's frame is made once, slot by slot, with the exact factor.
3. **The chart near u*. No change to Appendix C's element charts is proposed.**
   - (i) Near u* the growth of t′ is cancelled. A T-letter brings c ê₃, so the u-derivative enters as c t′, and
     c|t′| ≤ 1/h_i. On the use intervals its largest values are 0.27 to 0.99.
   - (ii) A rescaled chart moves factors between the conversion and the certificates (B_(ab,β) is multiplied by
     λ^(β₁)λ′^(β₂)). It therefore acts only through B^Ξ, the maximum over the orders.
   - Measured in seed 1, the global chart is exactly such a rescaling. It gains 0.254 decades in (1, D_A) and 0.358 in
     (1, D*) (v4w e → v4w g), less any rise of B^Ξ. **That rise cannot be known until the certificates are entered.**
   - (iii) What RIG-S1 read as growth with t′ is the growth of ρ⁻¹ and of 1/(2cΩ̂²) toward u*.
4. **The order of suprema and products. Taken twice.**
   - One point, one supremum (v0 → v2): −0.132 / −0.145 in seed 1, −0.130 / −0.128 in seed 2. The lemma as stated in
     sec:tl5-hfxi (v1) recovers about half of this.
   - Words added at one point (v4 → v4w): −0.307 / −0.345 in seed 1, −0.383 / −0.379 in seed 2.
   - The factor min(α₃ + 1, 2) (v3 → v4) gives about 0 on 𝒞_f, but −0.13 on 𝒢(1) at some nodes near u*.
   - At the three pairs of nodes measured, the lemma's own numbers lie at most about 0.03 below the v4 and v4w figures,
     so every gain above is a lower bound.
   - *Coordinator's correction (R-P-RES2 m1, m2):* this is not right. 𝒢^Φ_J is a supremum, at least its values at
     the nodes; the gains are falls from v0 at the sampled points, and counted from the old lemma as stated (v1) they
     are smaller, by 0.036–0.051 decades in 𝒢_(j′) at the case's μ and by 0.03–0.12 in max 𝒢_J(1). The "about 0.03"
     holds at the case's μ only (0.02–0.06 in max 𝒢_J(1)). The fixed copy states this.
5. **ϱ_t. Stated on the f̃_ab with the factor, per element.**
   - ϱ_ij := ϱ_t/(2𝒢^ϱ_ij), with 𝒢^ϱ_ij := max_(|J|≤3) 𝒢^Φ_J on the element's interior, in its chart, with μ = 1. The
     certificate B^ϱ_ij is then held directly against a number of its own element.
   - A target on the converted quantity |ℒ^J(2R̂ic)| would need a certificate of that quantity, and Appendix C's
     elements do not produce one.

## The file

- **proofs/P-RES2.md: 360 lines, md5 d6583dc32b649196e1637d7ec242a819.** It holds the section (lines 1–147), then
  "### Placement" (148), "### Comparison and measurements" (195) and "### Crosswalk rows" (353).
- **Labels:** sec:tl5-hfphi, lem:tl5-hfphi-frame, eq:tl5-hfphi-identity, lem:tl5-hfphi-residual,
  eq:tl5-hfphi-residual, rem:tl5-hfphi-what. The pointer line is 121 characters raw and 103 once the labels resolve.
- **Placement** is quoted against HEAD 453f8e61; chapter 87 is unchanged since dc40126f (md5 bc1425dd).
- **Merged on its own,** it becomes Section 57.39, with Lemmas 57.307 and 57.308, Remark 57.309 and displays (57.219)
  and (57.220). The chapter has 10,614 lines, with the section at 87:10469–10614.
- **Checks on a scratch tree with the section merged:** `lint.py --chapters`: 0 hits, 5,446 labels;
  `assemble.py --check`: 0 problems; in-memory check: `[] 0`. Every line of the section is at most 121 characters and
  no wrapped line starts with a marker.
- **Round 24:** with P-GRD24 merged after it, all three checks still pass (5,464 labels, 0, `[] 0`). P-GRD24 then
  becomes Section 57.40, with Lemmas 57.310–57.314, Definition 57.315, Theorems 57.316 and 57.317 and Remark 57.318, in
  a chapter of 11,019 lines. The two sections share no label and no new symbol, so P-GRD24 needs no re-basing.
- **Memory:** every job stayed under 4 GB, under a guard that caps the process tree at 3.9 GB; peaks 0.2 to 2.4 GB. An
  earlier seed-2 run was killed by the out-of-memory killer at about 4.7 GB, before the coordinator's note arrived; the
  rest of it was rerun in chunks one fifth as large.

## Open

- **The triangle inequality across q and α stays** for as long as the certificates bound each derivative of each f̃_ab
  separately.
- **The chart-scale gain is conditional:** 0.25 and 0.36 decades on f in seed 1, less any rise of B^Ξ. It can only be
  measured once the certificates are entered.
- B^Ξ, a maximum over the orders, could be replaced by per-order certificates. This is not done.
- **The f values in Appendix C's table, and the 𝒢^ϱ_ij, are pending.** They are to be re-formed with 𝒢^Φ by G0x and the
  rigorous evaluation (stages S2–S4).
- **All measured numbers are floating point at lattice nodes and not certified.** The v1 and v5 diagnostics cover three
  pairs of nodes only.
- RIG-S1's printed 5.417 for (1, D*) is superseded by 5.387.

## Appendix C edits

Apply these to proofs/P-APPC2.md (md5 0f22e34f, unchanged at 453f8e61) **only after P-RES2 is merged**, because they
cite lem:tl5-hfphi-residual. Linted against the merged chapters, the edited copy has one new hit only, the added pending
marker. (Coordinator's note: five lines of the new texts are 121 characters; new text is held to 120.)

**Pair 1 — the eq:appc-target paragraph (P-APPC2 lines 1209–1218).**

Old:
```
[[lem:appc-regular]]). With the weight φ of the weighted norm, formed as in [[prop:tl5-hf-linear]] from its admissible
rates a_o, a_i ([[def:tl5-hf-norm]]; at level four those of [[def:tl5-hf4-constants]] and (b) of [[thm:tl5-hfpsi4]]),
the target of element (i, j) is

    f_ij := f e^(φ_ij/2),   φ_ij := min of φ over the points of U_ij in the tilted domain,              {#eq:appc-target}

where f is the target of the case ([[sec:appc-outcomes]]) and the tilted domain is that of [[def:tl5-wg-domains]], on
which φ is defined and the weighted norm is taken; an element with no point of U_ij in it needs no target f_ij. Since
e^(−φ/2) ≤ e^(−φ_ij/2) at the points of U_ij in the tilted domain, a pointwise bound f_ij on U_ij for every element
gives the weighted norm of the residual at most the bound that f gives with φ ≡ 0 on the whole region.
```
New:
```
[[lem:appc-regular]]). With the weight φ of the weighted norm, formed as in [[prop:tl5-hf-linear]] from its admissible
rates a_o, a_i ([[def:tl5-hf-norm]]; at level four those of [[def:tl5-hf4-constants]] and (b) of [[thm:tl5-hfpsi4]]), the
targets of element (i, j) are

    f_ij := f e^(φ_ij/2),   ϱ_ij := ϱ_t/(2𝒢^ϱ_ij),                                                   {#eq:appc-target}

where f and ϱ_t are the targets of the case ([[sec:appc-outcomes]]), φ_ij is the minimum of φ over the points of U_ij in
the tilted domain of [[def:tl5-wg-domains]], on which φ is defined and the weighted norm is taken, and 𝒢^ϱ_ij is the
largest of the numbers 𝒢^Φ_J(V), |J| ≤ 3, of [[lem:tl5-hfphi-residual]], formed with 1 in place of μ on the interior V of
U_ij with the element's chart t, σ of [[eq:appc-element]]; an element with no point of U_ij in the tilted domain needs no
targets. The interior of U_ij, with this chart and the number B^Ξ_ij of [[sec:appc-outcomes]], is a set V_ℓ as in (c) of
[[lem:tl5-hfxi-residual]], whose number φ_ℓ is φ_ij as U_ij is a closed box, and the closures of these sets, the U_ij,
cover the region. So B^Ξ_ij ≤ f_ij for every element gives 𝒮[s₄[2R̂ic]] ≤ 2f 𝒮₀[𝒢] by (b) of [[lem:tl5-hfphi-residual]],
with 𝒢 formed there on these sets with the μ of the case; and B^ϱ_ij ≤ ϱ_ij for every element gives ϱ ≤ ϱ_t at every
point of the tilted domain, by (c) there, B^ϱ_ij being the number B^Ξ_ℓ of the same set formed with 1 in place of μ and
k₀ = 3.
```

**Pair 2 — sec:appc-outcomes (P-APPC2 lines 1222–1233).**

Old:
```
The targets of a case are one tenth of the bounds its closing needs: for the residual f̃_ab and its derivatives of
order at most 3, unweighted, the target ϱ_t; for the weighted derivatives of order at most 4 of [[sec:appc-norm]], the
target f. The allocated targets f_ij are [[eq:appc-target]], and B_ij is the largest of the weighted certificates
[[eq:appc-certificate]] of element (i, j); B^ϱ_ij is the largest of its unweighted certificates of order at most 3.

    case        ϱ_t          f            elements   B^ϱ_ij against ϱ_t; B_ij against f_ij
    (1, D_A)    10^(−21.67)  10^(−21.75)  2 × 2      ⟨to be entered⟩ [[pending:computational-appc-1a]]
    (2, D*)     10^(−25.34)  10^(−25.63)  2 × 2      ⟨to be entered⟩ [[pending:computational-appc-2d]]
    (1, D*)     10^(−28.39)  10^(−28.81)  3 × 2      ⟨to be entered⟩ [[pending:computational-appc-1d]]

The targets are those of the closing conditions of [[thm:tl5-hfpsi4]] at level four with the constants evaluated for the
three cases [[pending:computational-appc-targets]]; for the case (2, D_A) they are ϱ_t = 10^(−20.46) and f = 10^(−20.57).
```
New:
```
The targets of a case are ϱ_t and f. ϱ_t is one tenth of the bound that its closing needs of the number ϱ of
[[lem:tl5-hf-linfty]] at level four ([[lem:tl5-hf4-linfty]]), which bounds the unweighted Lie derivatives of order at
most 3 of 2R̂ic; and f is the number for which 2f 𝒮₀[𝒢] is one tenth of the bound that its closing needs of 𝒮[s₄[2R̂ic]],
with 𝒢 as in [[sec:appc-norm]]. B^Ξ_ij is the largest of the numbers μ^(|α|/2) B^(ab)_(ij,α) of element (i, j), over ab
and |α| ≤ 4, with the μ of the case, and B^ϱ_ij is the largest of its certificates [[eq:appc-certificate]] of order at
most 3; the allocated targets f_ij and ϱ_ij are [[eq:appc-target]]. So each certificate is held against a number of its
own element.

    case        ϱ_t          f            elements   B^ϱ_ij against ϱ_ij; B^Ξ_ij against f_ij
    (1, D_A)    10^(−21.67)  10^(−21.75)  2 × 2      ⟨to be entered⟩ [[pending:computational-appc-1a]]
    (2, D*)     10^(−25.34)  10^(−25.63)  2 × 2      ⟨to be entered⟩ [[pending:computational-appc-2d]]
    (1, D*)     10^(−28.39)  10^(−28.81)  3 × 2      ⟨to be entered⟩ [[pending:computational-appc-1d]]

The targets are those of the closing conditions of [[thm:tl5-hfpsi4]] at level four with the constants evaluated for the
three cases [[pending:computational-appc-targets]]; for the case (2, D_A) they are ϱ_t = 10^(−20.46) and f = 10^(−20.57).
The values of f in the table were formed with 7^(j′/2) √15 ρ⁻¹ in place of the numbers 𝒢^Φ_(j′) of
[[lem:tl5-hfphi-residual]] (b), and are re-formed with these; the numbers 𝒢^ϱ_ij are entered with the certificates
[[pending:computational-appc-targets]].
```
