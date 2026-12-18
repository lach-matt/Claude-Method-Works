# RR58: referee's re-read of Ch 57, sections hfs to hfu

- **Unit:** RR58, Ch 57, `87-ten-l5.md`, lines 5602–7295 (167052 bytes). Every line was read in order.
- **Files, with their md5 when reading began:**
  - `chapters/87-ten-l5.md`, md5 102eaeba528380ac7603eeddbef2c08b, 12093 lines (re-confirmed at the end). Line
    numbers refer to this version.
  - `STYLE.md`, md5 991a0b238a9ae05b937fe81a2a2d67a4.
- **Cited statements read outside the unit (same file):**
  - 3676–3690: def:tl5-hf-frame, 0 < c < 1/2.
  - 3768: eq:tl5-hf-coercive.
  - 4170–4541: lem:tl5-hf-recovery, lem:tl5-hf-sphere, lem:tl5-hf-sobolev, eq:tl5-hf-cs-r, lem:tl5-hf-linfty with
    𝔨₂, C₁, C_(1,ϱ), C_(0,0) and C_(1,0).
  - 4800–4990: lem:tl5-hf4-face, 𝔵_r, 𝔱_r, 𝔪, ς_t.
  - 5186–5601: def:tl5-hfg-graded, the hfg constants, lem:tl5-hfg-mixed.
- **Start:** Fri Dec 18 07:15:25 UTC 2026.
- **End:** Fri Dec 18 07:50:39 UTC 2026 (from `date -u`).
- **Computation.** Everything was checked with sympy 1.14 (exact rationals and symbolic identities), python-flint 0.9
  (arb balls) for the numerical bounds of 𝔨_♯, and mpmath 1.3. All scripts run under `python3.13`; they are in
  `checks/`. mpmath partial sums of C_(E,r)² are printed for orientation only and are not evidence for any bound.
  - **`c1_ksharp.py`.**
    - 𝔨_♯(0) = √5. 𝔨_♯ is increasing. 𝔨_♯(1/4) = 3.29355… < 3.3 and 𝔨_♯(1/16) = 2.44177… < 2.45 < (6/5)(√3 + 8/3) =
      5.2784…
    - g in the proof of lem:tl5-hfz-rec: its convexity, g(1) = 𝔨_♯², g(0), and g(1) − g(0) =
      (3 + (4√2 + 2)𝔥 − 𝔥²)/(1 − 𝔥)².
    - The three coefficient comparisons for 𝔥 ≤ 1/4.
    - The constants of lem:tl5-hfz-abs and rem:tl5-hfz-what: 16/15 and 2/3.
  - **`c2_leaf.py`.**
    - The so(4) relations [J_i^±, J_l^±] and [J⁺, J⁻] = 0. The Casimir equals 3 on ℝ⁴, so c_(1/2,1/2) = 3.
    - C_(E,0)² = 1/12, by exact summation.
    - The algebra of lem:tl5-hfp-leaf: (4/3)(1 + c + c²) − (1 + c)² = (1 − c)²/3, (1 + c)²/2 ≤ 1 + c + c², and
      (2/9)^(1/2) < 0.48.
    - C♯_(E,0)² = 0.08725 ≤ 1/9.
    - For r ≤ 4, the multiplicities e_j(r) of (2[0] ⊕ [1])^(⊗r), with Σ e_j(2j + 1) = 5^r.
    - Orientation only: C_(E,r)², and C♯²/C² ≈ 1.05–1.07 ≤ 4/3.
  - **`c3_counts.py`.**
    - β₂^♮(1) − 1 = 7Λ₁ and β₂^♮(2) − 1 = 14Λ₁ + 10Λ₁² + 7Λ₂, also with the weights μ^(a/2); these feed ϖ₁ and ϖ₂.
    - The monomial count 5·3^k − 3·2^k − 2 ≤ (7/3)(4^k − 1) for k < 400, with equality at k = 1.
    - The hockey-stick identity.
    - 𝔠^Mq₁ and 𝔠^Mq₂ from the monomial counts of lem:tl5-hfq-m.
    - 43, 301, 602, 98 and 686.
    - ϖ′ ≤ 1320(Λ₂^μ)².
    - The threshold of rem:tl5-hfx-what: the roots in (k₁^μ + 1)/Λ₂^μ are 0.354 and 7.481 < 8.
    - 43(1 + 6Λ)² − (1 + 37Λ)² = 179Λ² + 442Λ + 42.
    - 8 · 1320 ≤ 43 · 4 · 72.
  - **`c4_hfv_to_hfu.py`.**
    - lem:tl5-hfv-conv: the identities for A, and the Cauchy–Schwarz gap as an exact square.
    - rem:tl5-hfv-what: 8√2, 16, and the limit 4.
    - lem:tl5-hfy-abs: the absorption M ≤ ((k₁ + 2𝔵)𝒥 + k₂ϱ)/(1 − 𝔵).
    - rem:tl5-hfy-what: the values at 𝔵 = 1/4 and the factor 2(1 − 𝔵).
    - The fixed-point identity R in lem:tl5-hfp-abs (b).
    - The algebra of 𝔩_D and 𝔩_J in lem:tl5-hfp-words.
    - lem:tl5-hfu-fam: k + 𝔵(k + 2)/(1 − 𝔵) = (k + 2𝔵)/(1 − 𝔵), and the ϱ part for w ≥ 1.
    - 𝔶₀𝔢₀² + 6𝔶₁𝔢₁² + 36 = 43𝔗(𝔶)² in all three settings.
    - The sums 301(μ/ν)⁴𝔗² and 49(μ/ν)³ of lem:tl5-hfu-mixed, and the bound (μ/ν)⁴𝔗² ≤ 1.
  - **`c5_hfq_theta_weights.py`.** The exponent bookkeeping behind RR58m1.

## Counts

| Grade | Count |
|---|---|
| M | 0 |
| m | 1 |
| n | 0 |

## Findings

### RR58m1 (m)

**Where:** 87-ten-l5.md:6270–6271, lem:tl5-hfq-theta, proof of eq:tl5-hfq-small.

**Text:**

> "Here 𝔫_Φ = 0 unless Φ = D̂²Ψ_B, and then 𝔫_Φ is the nonlinear part, whose factor Φ′ of largest order is a low quantity
> with a_(Φ′) ≤ μ^(b/2) a_Φ and r_(Φ′) ≤ ν^(b/2) r_Φ, b the letters on the background factors. With t := max_Φ |Φ(p)|/(a_Φ
> 𝔈 + r_Φ ℜ), [[eq:tl5-hfs-sum]] gives 𝔫_Φ ≤ t 𝔰 (k₃^♮(μ) a_Φ 𝔈 + k₃^♮(ν) r_Φ ℜ)"

**What is wrong.**
- The nonlinear part of the recovery of D̂²Ψ_B also contains terms multiplied by a coupling 𝔔_BJ, J ≠ B. Among them is
  H^(αβ) D̂_αD̂_βΨ_J with |J| < |B| and b = 0.
- The absorption constants carry the coupling with its weight. At line 6074, k₃^♮(μ) := (8/5) max (𝔠^♮_(|C|)(μ) +
  Σ_(J≠C) μ^((|C|−|J|)/2) ‖𝔔_CJ‖ (𝔠^♮_(|J|)(μ) + 1)), and k₃^♮(ν) is the same with ν.
- To bound such a term by t𝔰 k₃^♮(μ) a_Φ 𝔈, the factor Φ′ must give a_(Φ′) ≤ μ^((b+|B|−|J|)/2) a_Φ. With only the
  stated a_(Φ′) ≤ μ^(b/2) a_Φ, the term is bounded by a constant in which ‖𝔔_BJ‖ is unweighted. That constant is larger
  than k₃^♮(μ) when μ < 1, so the displayed inequality for 𝔫_Φ does not follow from what is written. The same holds for
  r and ν.
- The induction for eq:tl5-hfq-m2 in the same proof records the coupling weight ("the couplings 𝔔_CJ carry
  μ^((|C|−|J|)/2) ≤ ν^((|C|−|J|)/2)"), and so does the proof of lem:tl5-hft-small (b) ("the same count"). This step does
  not.

**Evidence.**
- Φ = D̂²Ψ_B has order o = |B| + 2, so a_Φ = μ^(−(|B|+4)/2).
- In a term with the coupling 𝔔_BJ, the factor Φ′ has order at most |J| − b + 2, as in the proof of
  lem:tl5-hft-small (b) at line 6100.
- So a_(Φ′) ≤ μ^(−(|J|−b+4)/2) = μ^((b+|B|−|J|)/2) a_Φ, and likewise r_(Φ′) ≤ ν^((b+|B|−|J|)/2) r_Φ.
- `checks/c5_hfq_theta_weights.py` confirms the exponent. At μ = 1/100 and |B| − |J| = 2 the missing factor is 1/100.
- The true bounds are stronger than the stated ones and are exactly what k₃^♮(μ) and k₃^♮(ν) require. The conclusion
  eq:tl5-hfq-small therefore holds; the proof only leaves the step out.

**Repair (local; in patches.json).**
- Old: "b the letters on the background factors. With t :="
- New: "b the letters on the background factors; in a term⏎multiplied by a coupling 𝔔_BJ, J ≠ B, the order of Φ′ is at
  most |J| − b + 2, and these bounds hold with the further⏎factors μ^((|B|−|J|)/2) and ν^((|B|−|J|)/2), which the
  couplings carry in k₃^♮(μ) and k₃^♮(ν). With t :="
- Here ⏎ marks a line break. Each of the three resulting lines is at most 116 characters.

## Hardest steps checked and found right

### hfs

- **β₂^♮.**
  - The recurrence and its coefficient 7 = 5 + 2.
  - The hockey stick Σ_l 2C(l − 1, j − 1) = 2C(k, j).
  - The count against (7/3)(4^k − 1).
- **Comparison with the hfg constants.** λ^♮ ≤ λ_k and b^♮_g ≤ b_g^g, with Λ monotone by def:tl5-hfg-graded; this
  includes line 5717, "Λ_(a_i) ≤ Λ_k".
- **lem:tl5-hfs-linfty.**
  - The induction with R_C closes.
  - The weights μ^((|C|+1−|J|)/2) of the couplings.
  - The first-order constant through Λ₂^μ.
  - The low-level step. There the Ψ_B terms in fact gain μ rather than μ^(1/2), which is harmless.
- **lem:tl5-hfs-products.** 𝔨_A, 𝔨_B, ℓ_P + ℓ_E ≤ n − b + 3, the μ^(b/2) step, and the case J < n.
- **lem:tl5-hfs-mixed.** ϖ₁ and ϖ₂ from β^♮ with the weights μ^(a/2); 98, 602 and 14ϖ₂.
- **Bootstrap Step 2.** 𝔓 ≤ 𝔎eY + 𝔎_ϱϱ + 𝔎₀η₀, and the expansion of S_M, 𝔯_M and ε_M.

### hft

- **lem:tl5-hft-leaf.** The Peter–Weyl and Frobenius dimension count; the Casimir through J^± (checked by
  computation); the reproducing-kernel bound; convergence from m ≤ 5^r and |j₁ − j₂| ≤ r; C_(E,0)² = 1/12; and
  ‖(1 + Ω)A‖² ≤ 6 Σ ‖ℒ^J A‖².
- **lem:tl5-hft-face.** The intrinsic norms with 𝔴₀ and 𝔳₀; 258 = 6 · 43; and 6C_(S³)²𝔭_r = 𝔭_r/2. The measurability
  paragraph (upper integral, (i)–(iii)) is sound.
- **lem:tl5-hft-small (a) and (b).** In (b), the letter counts and the coupling weights; in (a), the monotone Λ on S_a.
- **Option (b).** The thresholds through the supremum over D^κ ≤ the supremum over Q.

### hfq

- **lem:tl5-hfq-m.** The coefficients 𝔠^Mq₁ and 𝔠^Mq₂ from the monomial bounds, with 6 and 4 sets S.
- **lem:tl5-hfq-theta.**
  - The induction with separate μ and ν parts closes.
  - The ϱ replacements μ^((1−θ)n/2) ν^(−1/2) ν^(b/2).
  - θ = 0 and θ = 1 give options (a) and (b).
- **lem:tl5-hfq-mixed.** B ↦ σB and Z ↦ σZ are injective, giving 2 + 2ϖ₁ and 602 + 2ϖ₂.

### hfv

- **lem:tl5-hfv-close.** The caps θ_H, and the dφ(J̃) algebra.
- **lem:tl5-hfv-conv.** Cauchy–Schwarz gives 𝔣₂^o and 𝔣₂^i exactly; 1/A + c < 2c < 1 uses c < 1/2, which
  def:tl5-hf-frame gives.
- **lem:tl5-hfv-rec.** The weights μ², μ^(3/2) and μ.

### hfw to hfz

- **hfw and hfx.** The ratio 8𝔰₁^v; the √2 for D̂R′; ϖ′ ≤ 1320(Λ₂^μ)²; and the threshold 8Λ₂^μ ≤ k₁^μ + 1.
- **hfy.** 𝔵 ≤ 1/4; the absorption; the factors at 𝔵 = 1/4; and the open–closed argument for Σ_*.
- **lem:tl5-hfz-rec.**
  - The splitting X = X₀ + X₁, and R ≤ (X₀ + 2X₁)^(1/2) + ‖𝒞_(·1)‖|Ψ|.
  - The four diagonal terms are at most 2X₀^(1/2).
  - The plane Minkowski step, and the convexity of g.
  - g(1) ≥ g(0), and the comparison of coefficients.
- **lem:tl5-hfz-abs.** 𝔨_♯(1/16) < 2.45, 16/15 and 2/3.
- **hfz-words and hfz-c1.**
  - Schur's bound, and 𝔩 ≤ 43^(1/2)𝔨.
  - The comparisons with C₁^x and C₁^♮. The factor 43 of C₁^♮ sits in 258 = 43 · 6, so "whose term with k₁^μ is
    4|∂_γ|² · 2(2(k₁^μ + 1))²" is correct.

### hfp

- **lem:tl5-hfp-leaf.** The weighted identity (𝔶₀ + 𝔶₁c + c²)‖A_π‖², and C♯² ≤ (4/3)C² = (2/9) · 6C².
- **lem:tl5-hfp-abs (c).** The weights 𝔢_k, and 43𝔗(𝔶)².
- **lem:tl5-hfp-words.**
  - 𝔬_J² ≤ μ^(|C|+1), and the distinct words ZJB.
  - The nonlinear part gives 𝔵^z(k₁^D𝒟 + (k₁^p − k₁^D + 2)𝒥)/(1 − 𝔵^z) + 𝔬_J P_C.
  - The ϱ part gives (43n)^(1/2)𝔗μ^((b+3)/2)P_ϱ.
- **lem:tl5-hfp-c1.** The Minkowski split into the 𝒟_g and 𝒥_g parts with 𝔨₂′ = 𝔨₂ − 1/(2Ω̂²z̲); V against C_(1,ϱ)^p;
  𝔩_D + 𝔩_J = 𝔩 with the replacements; C₁^U({B}) ≤ C₁^z; and C₁^Γ ≤ √7 C₁^z.
- **lem:tl5-hfp-low.** Σ 2 · 7^b = 2𝔐^(m).

### hfu

- **lem:tl5-hfu-face.** The coefficients 𝔱_(r,0) and 𝔱_(r,1), each at most 𝔱_r.
- **lem:tl5-hfu-fam.** The bound of 𝔩(𝔙) and of 𝔞_𝔄(𝔙).
- **lem:tl5-hfu-mixed.** The four bounds X₁, X₂, Y₁ and Y₂ (98π², 686π², 301(μ/ν)⁴𝔗², 49(μ/ν)³) and the comparison with
  𝔛^q, 𝔜^q, 𝔛′ and 𝔜′ (lines 5797–5798 and 6285–6286).
- **thm:tl5-hfu.** The monotonicity argument.

## Lines not reached

None.
