# RR31 — referee findings

## Header

- **Unit:** RR31, Ch 37, `45-s26-exterior.md`, lines 1–1924 of the unit row (the file has 1,923 newline-terminated
  lines, so the split count is 1,924 with the trailing empty field). Measured size 166,217 bytes; the unit row says
  166,218, a one-byte difference in counting, not a different file.
- **File read in full:** P/chapters/45-s26-exterior.md, md5 `1fa105a6b446c54cf74acfc937e5e9a6`, lines 1–1923
  (md5 re-checked unchanged at the end).
- **Read only to check cited statements** (P = research/warp-drive/paper/reader/):
  - 36-s17-null-infinity.md, md5 `d0a0f00b2ac0277e80e68380d2ab373f`, lines 44–620 and 1721–1840 (lem:iii-c-4-1 to
    4-3, lem:iii-c-4-2 (Ā), prop:iii-c-4-4, rem:iii-c-4-5, def:iii-c-5-1, prop:iii-c-5-2, cor:iii-c-5-3,
    rem:s17-no-radiation, prop:np-10-64 (1)–(8)).
  - 30-s11-myers-perry.md, md5 `e3d05d7617c4551d2d517d571febb6bf`, lines 770–900 (eq:iii-b-3-3, lem:iii-b-3-5,
    prop:iii-b-3-6, lem:iii-b-3-7, lem:iii-b-3-9), 940–1000 (sec:iii-b-5), 1116–1275 (def:s11-b-analysis,
    lem:iii-a-1-1 to 1-3), 1665–1720 (lem:iii-a-3-2).
  - 29-s10-nash-moser.md, md5 `d032171d882683f9e46c0377c0d1adf0`, lines 40–115 (thm:ii-g-2-1, rem:ii-g-2-2).
  - 95-standard-results.md, md5 `8060f7c5ec3f4d858cfd4281fd01d3e2`, lines 14–60, 655–720, 795–830.
  - 38-s19-forward-cone.md, md5 `98731dd841f9f16ad443bba00224aa8c`, lines 305–330 (lem:s19-products), 372–400
    (lem:s19-inverse).
  - 34-s15-linearised.md, md5 `86555dcd5b63c36b3c3266b8c7e14a3d`, lines 71–90.
  - 27-s08-iota-normal.md, md5 `b3c0e02799f923bc7b0e28991131d57c`, lines 244–262 (lem:ii-f-1-3).
  - 98-references.md, md5 `41ba2c4769ed902240c1cd372849abb1`, lines 68–76.
- **Cited literature:** [Hin23a] (arXiv:2302.13804), Propositions 3.17 and 3.32 and their proofs, consulted by its
  arXiv identifier only (no text of this paper sent anywhere).
- **Start:** Fri Dec 18 06:46:22 UTC 2026 (`date -u`). **End:** Fri Dec 18 07:16:33 UTC 2026 (`date -u`).
- **Checked by computation** (sympy 1.14.0, Python 3.13.18; exact symbolic arithmetic, no floating point except a
  random-draw check of an inequality; all scripts in `checks/`, each runnable as `python3 checks/<name>.py`):
  - `c1_coordinates.py` — the frame relations for ∂₀, ∂₁; 4∂₀∂₁ = −2ρ₀²ρ_IX_I(X₀ − X_I) − ρ₀²ρ_I²(X_I + 1)X_I;
    the conjugation r^(3/2)□r^(−3/2) = 4∂₀∂₁ + ¾r⁻²; dρ_I and eq:iv-3-1; the density |dη| = ρ₀⁻⁵ρ_I⁻⁴|…|;
    V = ρ₀⁻¹(∂_t + 2κρ_I⁻¹∂₀) and η(V, V) modulo the stated class; the ζ computations (−143/144, (c − 1)(c + 1),
    Σ_fut). All true.
  - `c2_energy_identity.py` — eq:iv-3-3 as an exact identity; −div W; each expanded line of the proof of
    prop:iv-3-1; the angular part; that the w²-in-front form misses exactly −8α_I(α₀ − α_I)w²V; the per-slot
    determinant det/4κ = 4(d − α_I)(α₀ − α_I) − κd² of prop:iv1-2-2; the Poincaré kernel's L¹ norm 1/|α_I|. All true.
  - `c3_commutator_identity.py` — the commutator expansion of lem:iv1-2-4 for l = 1, …, 5 and its induction step, in
    noncommuting symbols with ad_Z = [·, Z]. True.
  - `c4_series_and_coords.py` — the Kerr–Schild to Boyer–Lindquist change and the series t_KS − t_BL, T_m, T_m′ and
    t − t_BL = m/r + m²/(3r³) + … (odd in 1/r); the (τ, ρ) coordinates, G_b(dτ, dτ) = τ² − 1, X₀ = ρ∂_ρ + 2ρ∂_τ,
    ρ_I = 1 − τ + 2ρ, X₀τ′ = (2 − C″)ρ; the Christoffel-difference formula and trace equations of prop:iii-c2-4-1;
    the Nash–Moser bookkeeping (N_NM = 153, 3d = 21 ≥ 8, k₂ = 308, the parameter identity, ε, γ₀, γ₁, γ₂ of
    thm:iv2-2-4, the J bound); that ℓ^♭₀, ℓ^♭_I satisfy eq:iii-c1-1-1 (200 random parameter draws). All true.
  - `c5_build_patches.py` — builds `patches.json` from the chapter file and checks that every `old` occurs exactly
    once, that no two patches overlap, and that no new line exceeds 120 characters. Run as
    `python3 checks/c5_build_patches.py <chapter file> patches.json`; prints `all ok: True`.
  - `refs.txt` — the 182 distinct cross-references of the unit, each resolved to its label (all resolve; the unit
    defines 112 labels).

## Counts

| Grade | Count |
|---|---|
| M | 0 |
| m | 2 |
| n | 1 |

## Findings

### RR31-m1 (m) — the size of c in prop:iv-3-1 and prop:iv1-2-2 depends on k (and α₀, α_I), but the statements fix it once

- **Where:** 45-s26-exterior.md:355–362 (statement of prop:iv-3-1), 441–443 and 453–455 (its absorptions);
  680–682, 699–701 and 724–730 (prop:iv1-2-2); used at 1007–1008 (lem:iv2-2-1) and 121–126 (the radius R₀).
- **Quoted:** "Let Ω ⊂ {x_I < c} ∩ {ρ₀ < 1} ∩ {t_* ≤ T₀}, c < c_♯, be open." … "Let Ω be as above, k ∈ ℕ₀, and α₀,
  α_I ∈ ℝ with α_I < min(α₀, 0)." … "with C depending on k, α₀, α_I, c and the geometry of Σ_in, Σ_fin."
  — and in the proof: "absorption for c small give ‖wu‖_(H¹_(e,b)) ≤ C‖wf‖_(L²_b)", "Summing over j, the last sum
  is absorbed for c small. This gives [[eq:iv-3-2]] at k + 1." In prop:iv1-2-2: "These terms are absorbed for
  x_I small." In lem:iv2-2-1: "Fix c ∈ (0, ½] so small that [[prop:iv1-2-2]] holds on Ω_c".
- **What is wrong:** prop:iv-3-1 is stated for every c < c_♯ and every k, α₀, α_I, with only C depending on them.
  The proof does not give that: at k = 0 the bulk term is absorbed only for c below a bound depending on α₀, α_I
  (through the positivity constant of the quadratic form) and κ; at each step of the induction the sum
  Σ_l ‖x_IX_lu‖ is absorbed against the constant of level k, so c must lie below a bound c_k that shrinks with k.
  prop:iv1-2-2 inherits the same dependence (on m and k). This matters downstream: lem:iv2-2-1 fixes one c "so
  small that prop:iv1-2-2 holds", and lines 121–126 make R₀ depend on that c; with c depending on the order, R₀
  would depend on the order too, while thm:iii-c1-2-1 needs every order and Step 1 of thm:iii-c1-3-1 raises α₀.
  No stated result fails: the estimate holds for every c < c_♯ once the region near ℐ⁺ where x_I is small is
  glued to the region away from it, which is exactly the device the chapter already has (prop:iv-4-1, whose
  higher orders are absorbed by the weight e^(−Λτ) and need no smallness of the domain, and rem:iv-4-2). [Hin23a]
  does the same ("provided we localize to a neighborhood of ℐ⁺ where x_I is small" in the proof of its
  Proposition 3.17; "upon localizing to a sufficiently small (only depending on m) neighborhood" in 3.32).
- **Evidence:** reading of 436–455, 678–701 against the statement 355–362 and 645–655; the Poincaré constant and
  the per-slot positivity, whose sizes fix the k = 0 threshold, recomputed in `checks/c2_energy_identity.py`.
- **Grade reason:** no result changes; the gap is closed by a short gluing paragraph.
- **Repair:** two entries with id RR31-m1 in `patches.json`.
  1. After "This gives [[eq:iv-3-2]] at k + 1." in the proof of prop:iv-3-1, a paragraph *Every c < c_♯*: the
     absorptions ask c ≤ c_k; for c_k < c < c_♯ solve first on Ω ∩ {x_I > c_k/2} (away from ℐ⁺, so near I₀ in a
     set {τ ≤ 1 − δ}) by prop:iv-4-1 and the compact-set estimate, then on Ω ∩ {x_I < c_k} by the case c ≤ c_k with
     data on the spacelike x_I⁻¹(c_k) entering as sources as in rem:iv-4-2; this gives eq:iv-3-2 for every c < c_♯
     with C depending on c.
  2. At the end of the proof of prop:iv1-2-2, "[[eq:iv1-2-1]]." becomes "[[eq:iv1-2-1]] for x_I below a bound
     depending on m, k, α₀ and α_I; on the rest of Ω the estimate near the interior of I₀ for the system, in the
     tame form of the proof of [[lem:iv2-2-2]], and the gluing of [[rem:iv-4-2]] give it, as in the last step of the
     proof of [[prop:iv-3-1]], for every Ω of [[sec:iv-3]]."
  With these, c in lem:iv2-2-1 and R₀ are fixed once, as lines 121–126 say. Confidence that the repair is
  correct: high for prop:iv-3-1; medium-high for the tame form away from ℐ⁺ (the chapter's lem:iv2-2-2 already
  runs prop:iv-4-1's argument for the system with the tame loss, line 1052).

### RR31-m2 (m) — thm:iii-c1-3-1, Step 2: α′ = ℓ_I is used with lem:iii-a-3-2, which needs ℓ_I ∉ Re π₁ℰ₀, not a hypothesis

- **Where:** 45-s26-exterior.md:1620–1622; used at 1634–1636 (slots 1–3) and in (ii)–(iv).
- **Quoted:** "lower ν slightly if needed so that α′ ∉ 3/2 + σ_Υ and α′ ∉ Re π₁ℰ₀ (which is not needed if
  α′ = ℓ_I, by the hypotheses)."
- **What is wrong:** the hypotheses (lines 1546–1547) are ℓ₀ ∉ Re π₁ℰ₀ and ℓ_I ∉ 3/2 + σ_Υ. They give the first
  condition at α′ = ℓ_I but not the second: nothing excludes ℓ_I ∈ Re π₁ℰ₀. The second is needed: Step 2 (i)
  applies lem:iii-a-3-2 to (X₀ − X_I)h_j = w_j with z = 0 and β = α′, and that lemma requires Re(w + z) ≠ β for
  all (w, 0) ∈ E, here Re w ≠ α′ for w ∈ ℰ₀ (30-s11-myers-perry.md, lem:iii-a-3-2). So the parenthesis is false as
  written when ℓ_I ∈ Re π₁ℰ₀ and the last repetition of Step 2 reaches α′ = ℓ_I.
- **Evidence:** the hypothesis list of lem:iii-a-3-2 (30-s11-myers-perry.md, 1665–1720) against the theorem's
  hypotheses at 1545–1548; the conclusion at ℓ_I is recovered from ℓ_I + δ by the inclusion of classes
  H^(E,α′) ⊂ H^(E,α) for α < α′ of def:s11-b-analysis (5), the expansions keeping exactly the terms with
  Re z ≤ α_H.
- **Grade reason:** the theorem stays true: its hypotheses on ℓ_I are strict inequalities and one exclusion of a
  discrete set, so ℓ_I can be raised by a small δ avoiding both discrete sets, and the class at the weight
  ℓ_I + δ lies in the class at ℓ_I. A two-sentence repair; the repetition count becomes J ≤ 4(ℓ_I + δ − ℓ^♭_I) + 1,
  still depending only on the data the theorem names.
- **Repair:** `patches.json` RR31-m2 replaces the parenthesis by: "If α′ = ℓ_I, the first holds by the
  hypotheses, but the second is not among them: if ℓ_I ∈ Re π₁ℰ₀, run this step with ℓ_I + δ in place of ℓ_I,
  δ > 0 so small that ℓ_I + δ still satisfies the strict hypotheses on ℓ_I and avoids 3/2 + σ_Υ and Re π₁ℰ₀; the
  class at the weight ℓ_I + δ lies in that at ℓ_I ([[def:s11-b-analysis]] (5)), and the count of repetitions below
  has ℓ_I + δ in place of ℓ_I." Confidence: high. (Alternative repair, if preferred: add ℓ_I ∉ Re π₁ℰ₀ to the
  hypotheses; this narrows the theorem and needs every use checked, so the patch takes the δ-shift.)

### RR31-n1 (n) — the exponent γ′ for the coefficients of L̃_g omits the x_IC^∞ part

- **Where:** 45-s26-exterior.md:680–682.
- **Quoted:** "the contribution of L̃_g, whose coefficients are O(c^(γ′)) on {x_I < c} for every
  γ′ < min(2 min Re ℱ − 2, 2ℓ_I − 2) by the smallness in [[prop:iv1-1-2]]".
- **What is wrong:** L̃_g = Σ_i(x_Ia_i + ã_i)P_i (line 701) has the part x_Ia_i, a_i ∈ C^∞, which is O(c) and no
  better; 2 min Re ℱ − 2 and 2ℓ_I − 2 both exceed 1 in this chapter (min Re ℱ_I,11 = 5/2 + (1 − e_Υ)γ_Υ, ℓ_I > 3/2).
  So the stated range of γ′ is too wide; the bound min(1, …) is the right one. The absorption for c small needs only
  some γ′ > 0, so nothing changes.
- **Repair:** `patches.json` RR31-n1: "γ′ < min(1, 2 min Re ℱ − 2, 2ℓ_I − 2) (the 1 from the part in x_IC^∞, the
  rest by the smallness in [[prop:iv1-1-2]])". Confidence: high.

## Hardest steps checked and found right

- eq:iv-3-3 as an exact identity, including its first-order term and the −8α_I(α₀ − α_I)w²V correction, and the
  Poincaré inequality with kernel norm |α_I|⁻¹ (c2).
- prop:iv1-2-2: the per-slot positivity (det/4κ = 4(d − α_I)(α₀ − α_I) − κd²) and the ε-scaled norm making the
  lower-triangular Ā nearly diagonal (c2, lem:iii-c-4-2).
- lem:iv1-2-4: the commutator expansion and its induction step (c3).
- lem:iv-2-1 and lem:iv-2-2: the eb density, the conjugation constant ¾, the eb form of 4∂₀∂₁, the commutators (c1).
- thm:iv2-2-4 and thm:iv2-3-1: the tame bookkeeping (ε, γ₀, γ₁, γ₂, the k ranges, the interpolation) and the
  Nash–Moser hypotheses (losses d = 7, N_NM = 153, constants C_k independent of the data for k ≤ N_NM,
  ε₀ = min(1, ε_NM/2), the shifted scales, uniqueness) (c4 and reading against thm:ii-g-2-1).
- thm:iii-c1-3-1 Step 1: [A, R] ∈ ρ₀ρ_I²Diff with the radiation field of slot 6 annihilated, the weights α₀ + 3.
- thm:iii-c1-3-1 Step 2: the slot integrations (i)–(iv) in the order of lem:iii-c-4-2, the e_Υ = −1 coincidence,
  and that no integer j ≥ 1 coincidence arises, as (1 + e_Υ)γ_Υ < ½ (apart from RR31-m2).
- prop:iii-c2-4-1 (the frame equations) and prop:iii-c2-4-2 (t − t_BL = m r⁻¹ + O(r⁻³)) (c4).
- lem:iii-c1-1-1 (spacelike boundaries), lem:s26-development (global hyperbolicity), the uses of lem:ii-f-1-3 at
  lines 151, 506, 1078, 1098 and 1297, and the substitutions into lem:s19-products and lem:s19-inverse.
- def:iii-c-5-1 / prop:iii-c-5-2: min Re ℱ_I,11 = 5/2 + (1 − e_Υ)γ_Υ, consistent with the unit's use.
- All 182 cross-references resolve (refs.txt).

Lines not reached: none.
