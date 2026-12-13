## 5. What follows for the coordinator: the options for the one re-pin in (1, D_A) (item 5)

No choice is made here.

**How to read the table.**
- **Targets** are log₁₀ f/10 / log₁₀ ϱ_t, rounded down:
  - first as C7 measured them (PREFLIGHT, reproduced here);
  - then with the text's faces (M1, RC7cr, computed; restricted lists, item 3).
- **The (2,1) margin** is log₁₀ of ϱ_21 = ϱ_t/10^2.187 against the expected B₃ ≈ 1.2·10⁻²⁴ (−23.92; estimated). There
  is no ×3.8 (M3).
- **The bracket** is that margin after the worst of R-PHI-C's allowances on the factor (−0.27; M2).
- **How M2 moves f.** 𝒢^Φ's enclosures in place of P-RES2's floats lower every row's f by the same amount, up to 0.16
  (R-PHI-C; M2). Re-reading C7p's front under a uniform shift of f, the rule row and the same-floor row stay the same
  rows at every shift up to −0.16; only their printed f falls (computed, `shiftrule.py`). So M2 moves each option's f
  target by up to −0.16 and leaves its ϱ_t unchanged.

| option | targets, C7 (report) | (2,1) margin | targets with the text's faces (RC7cr) | (2,1) margin [after −0.27] | f after M2's worst (−0.16) | what must be measured (besides M1, M2) |
|---|---|---|---|---|---|---|
| **rule row** | −21.13 / −21.09 | 0.64 | −21.20 / −20.95 (θ 0.75, x 0.17) | 0.78 [0.51] | −21.36 | (2,1)'s own part at M = 184; layout-B factor on the production's ĝ (PHI-G) |
| **same-floor row** | −21.13 / −20.37 | 1.36 | −21.20 / −20.26 (θ 0.625, x 0.35) | 1.47 [1.20] | −21.36 | the same two, with 1.2 decades of room; a stated choice (P-APPC2's (2, D\*) precedent) |
| **chart g** | −20.87 / −20.52 | 1.21 | ≈ −20.94 / not run (f estimated) | not run | ≈ −21.10 | B^Ξ_ij under g (§9 item 6); the chart-g factor 2𝒢^ϱ_ij |
| **front, floor − 0.05** | −21.18 / −19.44 | 2.29 | −21.25 / −19.37 | 2.36 [2.09] | −21.41 | nothing that decides it; the row must be stated |
| **front, floor − 0.10** | −21.23 / −19.21 | 2.52 | −21.29 / −19.23 | 2.50 [2.23] | −21.45 | the same |

Notes on the table:
- f in the "after M2" column is the RC7cr floor lowered by 0.16, R-PHI-C's bound. It is not a measurement.
- The front rows' f is the floor each is read at; the unrounded rows are in item 3.
- Chart g's f with the text's faces is C7g's −20.86867 lowered by RC7cr's 0.071 (estimated). C7g with `corner,tauw` was
  not run.

**What each option needs measured, besides M1 and M2, which every option needs.**
- **Rule row.**
  - (2,1)'s own part at M = 184. It is uncertified in any layout, with a majorant ×2.3·10⁴ (2,2)'s. At 0.78 decades, and
    0.51 after R-PHI-C's worst allowance, it decides the option.
  - PHI-G's layout-B factor on the production's ĝ (m1). Every 0.1 there is 0.1 of margin.
- **Same-floor row.**
  - The same two, with 1.2–1.5 decades of room.
  - It is admissible by P-APPC2's own (2, D\*) precedent, provided the table states the choice (item 3).
- **Chart g.**
  - B^Ξ_ij under the global chart (§9 item 6). P-RES2's chart g is the element chart rescaled, so it is usable only with
    the certificates multiplied by (h_g/h_i)^(β₁) ((3/2)/h′_j)^(β₂). It gains its 0.25 decades on f less the rise of
    B^Ξ under that multiplication ("The certificates decide; they are not yet entered", meas_tables 42–47).
  - The same multiplication bears on the (2,1) margin, since the 1.21 holds chart e's certificates against chart g's
    ϱ_t. The factor itself is chart-free (K13³, meas_tables 29–30).
- **A row lower on the front.**
  - Nothing new for ϱ: 2.3–2.5 decades absorb the own part's uncertainty.
  - The f side: the production has about 7.5 decades on f (μ²Λ₄ ≈ 1.7·10⁻²⁹ against 10^(−21.23)). So 0.05–0.10 of f
    costs nothing the production can feel.
  - Two costs:
    - It gives up f that Appendix C's pins print, and the printed f is the stricter target in every case.
    - The front is steep, so the pinned row must be stated.

**Which of PREFLIGHT's §9 items block the re-pin (deduced).**

| §9 item | blocks the (1, D_A) re-pin? |
|---|---|
| 1. K₃ over D^κ | **No, with an allowance.** In D_A the closing sets f at a fixed row, and K₃ moves f only through the rule's re-choice: −0.006 at 1.32 L (§2). A pin with 0.01 of f to spare covers a cover up to RIG-LIE2's ×1.33. |
| 2. W, the C_S constants and K₃ over D^κ stay node maxima | **Not by itself.** In D_A W enters only the 𝔰₁ route, which stood 0.011 decades above the binding closing at XSC's row (§5). M1 raises S_F and so lowers the closing further, which widens that gap. It must still be enclosed before the pin is a bound. |
| 3. The strip is an extrapolation | **Yes.** It is inside every slab figure, and at (1, D_A) it carries about +0.014 of S_F (SLAB-G). It must become a bound before the f target is one. |
| 4. Which row is pinned | **Yes.** It is the choice this table sets out. |
| 5. No certificates | **Yes for the rule row; no for a row lower on the front.** The same-floor row and chart g sit in between. |
| 6. B^Ξ under chart g | **Only for chart g.** |
| 7. Factors on layout A | **Bears on the margin, not the targets.** See m1: the use sets are the same, so what remains is node against supremum and the background ĝ, which PHI-G measures. |
| 8. Per-row constants not in the rule | **No.** They are conservative and would give back about 0.008 of f. |
| 9. The chart factor ×3.8 | **No.** It does not apply (M3). |
| 10. D\* has no solve | **No.** It does not bear on (1, D_A). |

**And two that §9 does not list, which do block:**
- **M1.** The faces with the text's weight and corner. f moves by −0.071 in (1, D_A) (RC7cr; restricted lists), about −0.05 in (2, D_A) (estimated).
- **M2.** 𝒢^Φ as enclosures in place of P-RES2's node floats. f moves by up to −0.16, and the factor by up to −0.27.
