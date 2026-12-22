# RR40 — referee findings

Unit: RR40, Ch 49, chapters/71-explicit-constants.md lines 1846–2931 (sections ec-upper, uc-close, uc-index-sets,
uc-ltf, uc-dbg, uc-counts, uc-reduction, uc-eval). Read in full, every line; no lines left unread.

Files (md5):
- P/chapters/71-explicit-constants.md — d20a4a1cdd862000326dafc2955ba20c — unit lines 1846–2931; also read for the
  cited statements: 53–125 (def:ec-point, offsets), 192–446 (def:ec-accounted-loss, lem:ec-theta-in,
  lem:ec-closed-forms and proof, rem:ec-other-losses), 1440–1550 (prop:ec-rounds, thm:loss-d), 4944–4975, 5017–5060,
  5120–5200 (lem:cs-levels, eq:cs-iterations, eq:cs-c0, lem:cs-sharp) and scattered lines named below.
- P/STYLE.md — 991a0b238a9ae05b937fe81a2a2d67a4.
- Other chapters read for cited statements only: 20-s01-spectral-bounded.md (lem:i-a-7-1, def:i-a-admissible (O3)),
  29-s10-nash-moser.md (lem:ii-g-4-1, lem:ii-g1-4-1), 34-s15-linearised.md (cor:iii-f1-3-4 and proof, sec:iii-f-2,
  lem:iii-f-3-1), 30-s11-myers-perry.md (eq:iii-b-6-5), 43-s24-tame.md (def:iii-j2-1-1, lem:iii-j2-1-2,
  lem:iii-j2-2-1), 41-s22-kerr-face.md (def:iii-i10-1-1, def:iii-i10-1-3, prop:iii-i11-3-1 Steps 0–4,
  prop:iii-i13-2-1 Step 4), 40-s21-parameters.md (lem:iii-i8-3-1 Steps 0–2, lem:iii-i8-3-2 Step 3.4′),
  42-s23-augmentation.md (thm:iii-i14-3-1 Steps 1–3, thm:iii-j-2-4 bounds), 32-s13-gauge-potential.md
  ((F1) of prop:iii-d2-3-1, lem:iii-d-4-1).

Start: Fri Dec 18 06:54:30 UTC 2026. End: Fri Dec 18 07:11:23 UTC 2026.

Checked by computation (scripts in checks/, each runnable as is with python3; python-flint 0.9.0, sympy 1.14.0):
- checks/c1_offsets.py — exact rationals and arb balls (400 bits): lem:uc-two-offsets in full (D = 1000001000001,
  the four printed squares, the bracket for I and √I, the brackets for 𝔡₀, 𝔡₁, a𝔡₀, b𝔡₁, the sum
  1.64158599…·10⁻¹⁴ to 1.64161040…·10⁻¹⁴, a𝔡₀ + (b − 1)𝔡₁ < 1.4901), and 1/𝔡₁, 0.4901/𝔡₁, 5/𝔡₁ and the product
  3.333330462964850822194855 · 1.47030127 > 4.901 of prop:uc-explicit.
- checks/c2_counts.py — exact rationals: eq:uc-deltas; the three products and ⌊1/Δβ_0⌋, ⌊(1 + ε_K)/Δβ_0⌋, L_<, L_>,
  R_b; every decimal bound of eq:uc-counts and of the first line (T_<, T_>, T_2, W, 4(1/Δτ + 2), window term
  < 4.84721·10¹⁷, total < 1.41633·10²⁰, and F_1 ≤ D_e); J′, k̄_max, 62N̄_Λ + 2 and + 10, N_ι, C_lev, J_* bounds
  34,202,065,807 and 15,000,015; I_lev, I_base, R_base, T_11 < T_12, C_*, D′_*; D_acc, D_NM and 21D_NM + 6
  recomputed from the formulas of prop:uc-dependence and equal to the printed integers; D_acc − L_>C_lev < 3.12·10²⁸;
  the lower bounds 3R > 1.40639·10²⁰, D_e < 1.0071·3R, and cor:uc-two-offsets (R > 4.16597·10²³, 1.2497·10²⁴,
  2.624·10²⁵).
- checks/c3_theta_in.py — sympy, exact: the 15 × 15 matrix of A + S on S²T* of five-dimensional Minkowski space at a
  point with |x| > 0, from eq:ec-theta-in-l with the conventions of the proof; V_1U_2 = 0, the stated T^C and T^Υ,
  m(A + S) = 0, diagonalisability, eigenvalues in the seven-element set, kernel of dimension 5; at the computational
  point and at five random rational parameter points.

## Counts by grade

M: 0. m: 0. n: 0.

## Findings

None. Every statement of the unit that I could check was found correct, with its proof; every number and integer
printed in the unit was reproduced exactly or by a strict bound in the stated direction. patches.json is empty.

## Hardest steps checked and found right

- lem:ec-split-loss (b)–(d): the composition rule (a + a′; max(c′, a′ + c), max(b, a + b′)) and its hypothesis
  d_0 ≥ b′ + c; the induction formula in (c) and the bound by Σa_i + max_i(max(c_i, b_i) − a_i)_+; the induction
  in (d) with d_0 ≥ A + 2X; and the reading of the families of lem:iii-j2-2-1 (excess over 2 paid once).
- lem:ec-theta-in-zero: all intermediate formulas, m(UV) = 0 through the block-triangular argument and
  UVf(UV) = Uf(VU)V, the projector construction of h, and ϑ_in = 0 (exact check c3).
- lem:ec-tf-loss and prop:uc-ltf against lem:ii-g1-4-1 (max, not sum): 𝗋_in = −¼ meets 𝗋_in > (−1 + ϑ_in)/2 − α_+ and
  𝗋_in ≥ 𝗋_out; sup 𝗋 − 𝗋_out ∈ (¼, 13/16), ℓ = max(1, s − 1), ℓ̃ = 0; the ztf orders; ε < ¼ at every application.
  (The bound 0 < ε < ½ at the end of lem:ec-tf-loss and ε < ¼ in prop:uc-ltf are different, both sufficient.)
- lem:ec-round-charges (c): the window count 2(⌊ℓ_I − 5/2⌋ + 1) and d^max_ι ≤ 12 on λ_♯ ≤ Re ϰ < 2; the latter
  follows from the first two clauses of lem:ec-closed-forms (e) with 1 < ℓ_I − Re ϰ < 2 (the strip clause there,
  which asks λ₋ < 3/2, is not the one needed, and the text does not claim it).
- lem:ec-counts (b), (c): the quadratic maxima (1 + Δβ/2)²/(2Δβ) and (α − 3 + Δβ/2)²/(2Δβ), the round counts from
  τ_0 = 2 + ε_g − 2ε and κ_3 = 1 + η_2 − 2ε (checked against lem:iii-i8-3-2 Step 3.4′, prop:iii-i13-2-1 Step 4 and
  prop:iii-i11-3-1 Step 4); (d)–(f) and the count N_b + 3 of window loops in the base (lem:iii-i8-3-1 Steps 0–2).
- prop:ec-upper: the chain argument for level 2, the term 4(1/Δτ + 2), and eq:ec-upper-counts (monotonicity of
  (L + x/2)²/(2x) on (0, 2L], α ≤ 4 + ε_K by def:iii-i10-1-3).
- cor:uc-two-offsets: λ_♯ + a𝔡₀ + b𝔡₁ ∈ Λ and (G); R > 4.16597·10²³; (b) against (F1) and lem:iii-d-4-1.
- prop:uc-dbg: d = 3 > 5/2 in lem:ii-g-4-1, ‖Φ_γ‖_m ≤ C‖h̃‖_(m+5), ‖h̃‖_m ≤ C‖β‖_(m+3), split loss (2; 11, 2).
- lem:uc-fourier-count and lem:uc-n-iota: the case E_I = ∅ of eq:ec-fourier-loss (formula (1) gives 1 + n_ι + 10),
  the count Σ_i (k̄_0 + 1 + J′i), and 9 + N_ι.
- lem:uc-admissible: existence of the levels (α_1 ∈ (2, α − 2), β_(K−1) > 4), of a♭_K and α_0; ε′_0 = 5·10⁻¹⁵;
  ε_K < 0.998ε_Υ; δ₄ exists.
- prop:uc-explicit, thm:uc-integer and prop:uc-dependence: all printed integers recomputed (c2); C_* against eq:cs-c0
  (1,587 + 44,227 + 48 = 45,862); D_acc = D_♭ of eq:cs-sharp; the monotonicity claims; the bound 3,000,004 under
  ε_+ < 10⁻⁷.
