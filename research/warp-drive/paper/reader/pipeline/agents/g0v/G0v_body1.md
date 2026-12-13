**Checks** (computed).
- **With the three changes off** (`chk`: no P-GRD20 switch, G0u's full μ grid) the program reproduces G0u's main exactly in all
  eight cases, in every key of the rule record (largest difference 0):
  - level 6: −28.203 / −26.186 / −36.972 / −32.735;
  - level 4: −21.372 / −20.339 / −28.293 / −25.457.
  On four-value μ grids (`chkz`, the grids of the containment check) the eight targets are the same to the digit, and other entries of the record differ by up
  to 6 × 10⁻⁵: one of G0u's candidate face forms is searched at the middle μ of the run's grid, so the per-constant constants
  depend slightly on the grid. Every comparison below is on like grids.
- **The writer's program is reproduced:** `levelW_rebuilt.py` = `p20n/levelW.py` byte for byte, and my `w30` (the writer's
  settings: forms per constant at L = 30, the face density, 𝔫 = 0) gives the writer's `_wall30` records with difference 0 in
  every rule key (level 4 seed 1 D_A, level 6 seed 2 D_A, on the writer's grids).
- **The containment** (`cont`: forms constant, the face density and the conversion on, 𝔫 = 0, G0u's weights 𝔲₀, 𝔲₁ exactly
  (`G0V_WOLD`), against `chkz` on the same grids; the arrays of every first-order constant at x_D and of C_S^(f,j), C_S^(h,j)
  for every μ compared point by point, `cmpV.py`):
  - **no supremum rises**: of the 25 (level 4) or 33 (level 6) first-order arrays, of C_P^(0,j), and of C_S^(h,j); the one
    exception is C_S^(f,j) at seed 2 D\*, μ = 10⁻⁵ (+0.008), where the leaf weight t of h chosen for C_P⁰ moved (0.05 against
    0.03): at the same t no supremum rises, and C_P^(0,j)'s does not rise there either;
  - **pointwise**, the first-order constants rise nowhere by more than +0.0035 decade (seed 2 D\* at level 4; +0.0008 at level
    6 seed 1 D_A) and fall by up to 0.03–0.11 at a point, and C_P^(0,j) rises by up to +0.0067 at a point (seed 1 D\*): this
    is the per-face choice of the face form by the face maximum, as in G0u §G0u.6, not the constants;
  - **no target is worse**: level 4 +0.210 / +0.314 / +0.000 / +0.003, level 6 +0.000 in all four (the conversion alone, at
    G0u's weights).
- **One family at constant forms** (`O`: one family per face for each order of step, L = 0, the changes off) gives G0u's eight
  targets to the digit: the per-constant choice of the forms that G0f–G0u used is worth nothing at P-GRD19's optimum.

---
## G0v.0 The headline (computed)

All three changes, as the theorems allow: one family per face for each order of step (first order: one (form, L) per face and
μ for every first-order constant, C_(1,ϱ)^j and the terms on S_a included; zeroth order: one form per face and (μ, t), constant
along the curves), L per face from {0, 0.3, 1, 2, 3, 5, 10, 30}, 𝔫 per point by the rule w = ½, 𝔲₁ by G0u's rule on the
bracket with 𝔨₂^j (the cost does not move it), on three-value μ grids around the optimum (`FKC_w5`; the same optima on the full
grid with 𝔫 = 0, `FKC`).

| | **seed 1, D_A** | **seed 2, D_A** | **seed 1, D\*** | **seed 2, D\*** |
|---|---|---|---|---|
| **level 6, P-GRD20 (thm:tl5-hfj), one family** | **10^−28.006** | **10^−25.762** | **10^−36.850** | **10^−32.345** |
| G0u (P-GRD19) | −28.203 | −26.186 | −36.972 | −32.735 |
| **gain** | **+0.197** | **+0.424** | **+0.122** | **+0.391** |
| the writer's figure, forms per constant, L = 30 (record, `_wall30`) | −28.007 (+0.196) | −25.766 (+0.421) | −36.849 (+0.122) | −32.346 (+0.390) |
| writer's upper figure for the forms (record, `_wtip`; to the resolution of the form search) | +0.197 | – | – | – |
| of the gain: the forms; the face density; the conversion (§G0v.1) | +0.197; 0; 0 | +0.424; 0; 0 | +0.122; 0; 0 | +0.391; 0; 0 |
| what binds afterwards | 𝔰_\* (the entry 𝔐^(2)), closing 3.89 away | 𝔰_\*, 3.10 | 𝔰_\*, 6.00 | 𝔰_\*, 5.38 |
| f / ϱ | −28.01 / −24.58 | −25.76 / −23.26 | −36.85 / −30.01 | −32.35 / −27.44 |
| optimum: μ; x; 𝔰₁^v; ϑ₁; ϑ₂; 𝔰_♭ (G0u's in all four) | 10⁻⁵; 0.17; 3.98 × 10⁻⁵; 0.0057; 0.03; 10⁻⁴ | 3 × 10⁻⁵; 0.17; 1.73 × 10⁻⁵; 0.0019; 0.01; 10⁻⁴ | 10⁻⁶; 0.10; 1.36 × 10⁻⁵; 0.0013; 0.03; 10⁻⁴ | 3 × 10⁻⁶; 0.14; 4.53 × 10⁻⁶; 4.4 × 10⁻⁴; 0.01; 10⁻⁴ |
| log₁₀ S_F (G0u) | 17.59 (18.40) | 16.16 (17.04) | 23.80 (25.01) | 19.97 (21.31) |
| **level 4, P-GRD20 (thm:tl5-hfj4), one family** | **10^−20.963** | **10^−19.744** | **10^−28.164** | **10^−25.009** |
| G0u (P-GRD19) | −21.372 | −20.339 | −28.293 | −25.457 |
| **gain** | **+0.408** | **+0.594** | **+0.129** | **+0.448** |
| the writer's figure (record, `_wall30`) | −20.967 (+0.405) | −19.768 (+0.571) | −28.165 (+0.128) | −25.012 (+0.445) |
| writer's upper figure for the forms (record, `_wtip`) | +0.185 | – | – | – |
| what binds afterwards | 𝔰_\* (the entry 𝔨_rec), closing 0.09 away | the closing (𝔰_\* 0.11 away) | 𝔰_\*, closing 0.90 | 𝔰_\*, closing 0.40; **ϱ sets the target** (f −24.951) |
| optimum: μ; x; 𝔰₁^v; ϑ₁; ϑ₂; 𝔰_♭; θ; split | 10⁻⁵; 0.06; 5.0 × 10⁻⁵; 0.0057; 0.03; 10⁻⁴; 13/16; 0.95 | 3 × 10⁻⁵; 0.05; 1.97 × 10⁻⁵; 0.0019; 0.01; 10⁻⁴; ⅞; 0.95 | 10⁻⁶; 0.03; 1.36 × 10⁻⁵; 0.0013; 0.03; 0.01; ⅞; 0.95 | 10⁻⁵; 0.10; 1.36 × 10⁻⁵; 0.0013; 0.03; 10⁻⁴; 1; 0.7 |
| (G0u: μ; x; 𝔰_♭; θ; split) | (3 × 10⁻⁶; 0.05; 10⁻⁴; 13/16; 0.95) | (the same) | (10⁻⁶; 0.03; 10⁻⁴; ⅞; 0.95) | (3 × 10⁻⁶; 0.14; 10⁻⁴; ⅞; 0.95) |
| log₁₀ S_F (G0u) | 14.85 (15.56) | 13.76 (14.60) | 20.90 (21.69) | 18.07 (19.26) |

@HEADNOTES@
