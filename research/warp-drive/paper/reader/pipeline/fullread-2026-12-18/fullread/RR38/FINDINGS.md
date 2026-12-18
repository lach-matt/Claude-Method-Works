# RR38 — Ch 48, The resolvent bounds

## Header

- Unit: RR38, Ch 48, P/chapters/70-resolvent-bounds.md, lines 1–2109. UNITS.tsv gives 1–2110; the file has 2109 lines,
  every one of them read.
- Files read, with md5 (each unchanged between start and end):
  - P/chapters/70-resolvent-bounds.md — 23c461bb66c899dfdae79e4604659ac1 — lines 1–2109 (the unit)
  - P/STYLE.md — 991a0b238a9ae05b937fe81a2a2d67a4 — whole
  - BRIEF-RR.md — 0d7c848d6551a8aee25fcf8b6b5d3a4c
  - Cited statements:
    - P/chapters/21-s02-spectral-high.md — e45967d8ccbbdebe011df02980dae224 — lines 140–240 (thm:i-b-1-3,
      eq:i-b-1-4), 1555–1620 (lem:i-b-6-6, prop:i-b-6-7, eq:i-b-6-11) and 1775–1900 (prop:i-b-8-1,
      eq:i-b-8-chain, eq:i-b-8-absorb, sec:i-b-8-4)
    - P/chapters/32-s13-gauge-potential.md — b45d98ea75680b7a1b484a9bf4fabf87 — lines 590–640 (prop:np-10-16)
    - P/chapters/34-s15-linearised.md — 86555dcd5b63c36b3c3266b8c7e14a3d — lines 910–960 (thm:s15-ki)
    - P/chapters/96-tables.md — 9aeb0804a5326c45e0c79189df629544 — sec:tb-morawetz, sec:tb-morawetz-monotone,
      sec:tb2 (polynomial multipliers, algebraic rows, points): lines 2475–2520, 3015–3040, 3092–3128, 3226–3265
    - P/chapters/71-explicit-constants.md — d20a4a1cdd862000326dafc2955ba20c — lines 6760–6765 (the quote of
      cor:band-one-derivative)
  - On the coordinator's instruction, for the flagged item only: S/fullread/RR05/patches.final.json
    (2f9cd87a291ad63f95fb8ae1fe46f87a, entry RR05-r2-1) and the lines of S/fullread/R2-F/REVIEW.md that concern ν′
    (621131e5da09b494de4542b0bd3beb49). Neither is a reading of Ch 48.
- Start 2026-12-18 06:54:20 UTC; end 2026-12-18 07:18:43 UTC (`date -u`).
- Computation: Python 3.13.18, sympy 1.14.0 (exact rationals and polynomials), mpmath 1.3.0 (50–80 digits). Scripts in
  S/fullread/RR38/checks/, each runnable as is, with its output beside it (.out):
  - c01_algebra.py (sympy, 86 checks): every symbolic identity of the chapter that can be stated as one — the radial
    equation and V_l, I_l, dV/dr bounds, the η facts, the general weight W = ηG with q′, q″, P_(a,b), P_l and the
    p(y) certificate, all exact numbers of lem:morawetz-weight-interval, the l = 0 weight (Q_4, its SOS form, Taylor
    expansion, W(4)), eq:pb-weight-poly, Π of rows T1 and T3 against the general weight, the band weight in z
    (Ξ, Ξ_z, Ξ_zz, η² = Ξ/32), eq:band-r and its expansion, 𝔢_0…𝔢_5, β_1, β_2, β_3, k′, (log h_ν)″, 735/65536.
  - c02_numbers.py (mpmath, 181 checks): every number printed in the Morawetz and band sections recomputed from its
    stated formula and constants — Λ, the closed-form conditions (least l = 14, 19, 50 at σ = 0.3, 1, 3), the bounds
    (i)–(iv) and ω_l, the table B_l, B_0 and its pieces, the Θ-rows (p_I and p_∞ exact; m′, M′ on a grid for
    orientation), all thirteen rows of prop:morawetz-polynomial, B*_l at σ → 0, 1/2, 1, 2, 3, 10, the H¹ table of
    cor:morawetz-one-derivative with (c) and (d), T1 and T3, the 15/16 transfer, the large-frequency values, all B♯ of
    the band (polynomial rows, algebraic rows (d)–(f) with α, core, flank, m′, M′, p_I, p_∞, the ten points with their
    barrier values), cor:band-one-derivative, F_Γ (with the true maximiser s_* = 1.20531 and exp(3g(s_*)) = 1.0026501),
    and 9996 and the threshold 19,991.
  - c03_blocks.py, c03b_roots.py (sympy exact, mpmath 80 digits): the indicial family of [[eq:rb-indicial-explicit]]
    built as printed; det N^y_l at l = 0, 2, 4 and all its roots; the c_k sums at ε_±; C and P_l rebuilt from their
    roots and set against every printed value; the six quasimode quotients of prop:rb-quasimode-point in exact
    rational arithmetic; M_33(1/2) = −19992.
  - c04_pieces.py (sympy exact): every Bernstein minimum and every piece product of rows T1 and T3.
  - c05_rows_orientation.py, c06_band_orientation.py (floating point, orientation only, not evidence): min_I W of
    every row of prop:morawetz-polynomial and of the band multipliers Ψ_5, Ψ_7, Ψ_11 against the printed w_I, w_*,
    m_*, m^*.
  All 343 checks pass (16 of them orientation only); no script reports a failure.

## Counts

M: 0. m: 1. n: 0.

## The flagged item: line 1555 and RR05-r2-1

Question: do line 1555 and what follows survive with ν′ restricted to (0, √3/2]? Is RR05-r2-1 right, and is it enough
for everything in Ch 48 that follows from line 1555?

Answer: yes, RR05-r2-1 is right; with it, every step of lem:rb-absorption (c) holds, and the one further gap (RR38-m1
below) does not depend on ν′.

Evidence. The proof of (c) at lines 1562–1566 takes the case split of sec:i-b-8-4. In the case Im σ < ν′|σ| it puts
h = |Re σ|⁻¹ and z = hσ and applies the chain of prop:i-b-8-1 (a)/(b), which needs z ∈ z_0 + i[0, 2ν′]. As Im z =
Im σ/|Re σ| < ν′/(1 − ν′²)^(1/2), and the supremum ν′/(1 − ν′²)^(1/2) is at most 2ν′ exactly when ν′ ≤ √3/2, the
proof as written needs ν′ ≤ √3/2 (example: ν′ = 19/20, σ = 1 + 3i has 9 < (361/400)·10, so Im σ < ν′|σ|, yet
Im z = 3 > 2ν′ = 1.9). With ν′ ∈ (0, √3/2] every remaining step was checked: h_1 ≤ (4C)^(−1/M) ≤ 1 as C ≥ ¼, so
C_0 ≥ (1 − ν′²)^(−1/2) ≥ 1; in the first case |Re σ|² > |σ|²(1 − ν′²) and |σ| ≥ C_0 give h < h_1 ≤ h_c, and
h^(1−δ) ≤ (1 − ν′²)^(−(1−δ)/2)|σ|^(−(1−δ)); in the second, z = σ/|σ| is in the setting of prop:i-b-8-1 (c), δ = 0
and h = |σ|⁻¹ ≤ C_0⁻¹ = h_1(1 − ν′²)^(1/2) < h_1. The restriction only improves the constants:
(1 − ν′²)^(−(1−δ)/2) ≤ 2 and C_0 ≤ 2h_1⁻¹. Nothing else in Ch 48 uses ν′; [[eq:rb-high-energy]] and
[[lem:rb-absorption]] are cited only at line 25 (the overview) and line 1570 (the remark), and in no other chapter of
the edition, so no later bound depends on ν′ being close to 1. Choosing ν′ ≤ √3/2 costs nothing, since
thm:i-b-1-3 (2) holds for every ν′ > 0.

## Findings

### RR38-m1 (m) — 70-resolvent-bounds.md:1552–1554

Quoted: "let C be the largest of the constants of the display [[eq:i-b-8-chain]] before absorption in the proof of
[[prop:i-b-8-1]], in its parts (a)–(c) (with δ = 0 in (b) and (c)), h_c the least of their thresholds"

What is wrong. Part (b) of prop:i-b-8-1 is a family: "For ν ≥ ν_1, [[eq:i-b-8-1]] holds for z ∈ z_0 + i[ν_1, ν]", with
a constant and a threshold for each ν, obtained by compactness in Im z ∈ [ν_1, ν]; nothing bounds them uniformly in ν.
So "the largest of the constants … in its parts (a)–(c)" and "the least of their thresholds" are not defined until ν
is fixed, and C, h_c, h_1 and C_0, hence [[eq:rb-high-energy]], are not explicit as stated. The ν that the proof
needs is the one of sec:i-b-8-4, ν = 2ν′ (part (1) with ν := 2ν′), or ν_1 if 2ν′ < ν_1, part (b) asking ν ≥ ν_1.
This is independent of RR05-r2-1 and present at every ν′.

Evidence. 21-s02-spectral-high.md:1786–1787 (part (b)), 1838–1843 (its proof, "uniformly for Im z ∈ [ν_1, ν] by
compactness"), 1872–1873 (sec:i-b-8-4: "z ∈ z_0 + i[0, 2ν′] … (part (1) with ν := 2ν′)").

Repair (local; in patches.json, its old string disjoint from RR05-r2-1's on line 1555):

old:
```
[[eq:i-b-8-chain]] before absorption in the proof of [[prop:i-b-8-1]], in its parts (a)–(c) (with δ = 0 in (b) and
(c)), h_c the least of their thresholds, C_K the constant of the absorption step [[eq:i-b-8-absorb]] there, h_1 as in
```
new:
```
[[eq:i-b-8-chain]] before absorption in the proof of [[prop:i-b-8-1]], in its parts (a)–(c) (with δ = 0 in (b) and
(c), and in (b) with ν := max(ν_1, 2ν′), ν_1 being that of (a), so that (a)–(c) cover every z of [[sec:i-b-8-4]]),
h_c the least of their thresholds, C_K the constant of the absorption step [[eq:i-b-8-absorb]] there, h_1 as in
```
With RR05-r2-1 applied as well, (a) and (b) at this ν cover Im z ∈ [0, 2ν′] ⊇ [0, ν′/(1 − ν′²)^(1/2)), and (c) the
case Im σ ≥ ν′|σ|. C_K needs no change: the constant of [[eq:i-b-8-absorb]] comes from w_(−M𝟏)/w_𝐨 ≤ Ch and does not
depend on ν.

## Hardest steps checked and found right

- lem:rb-absorption (c) with ν′ ∈ (0, √3/2], every step (above).
- lem:morawetz-weight-interval: (i)–(iv), every exact constant, the vertex bound in (ii), the monotonicity in (iv),
  and ω_1, …, ω_20 against the four bounds (c02 reproduces each ω_l to its printed digits, e.g. min = 0.0738823 at l = 1).
- prop:morawetz-l-zero: Q_4 and its SOS form, the Taylor bound, each piece of W ≥ W(4) = 5899185/536870912, and m′, M′.
- All Morawetz tables: B_l, B_0, the thirteen rows, B*_l, the one-derivative constants, T1, T3 (every Bernstein
  minimum and piece product, exactly), the 15/16 transfer (15/16 of the rounded entries, rounded up: safe), and the
  large-frequency values. Every printed value is an upper bound of the formula and within its rounding.
- The band: B♯ of Ψ_5, Ψ_7, Ψ_11 (10.51, 9.261, 9.544), the algebraic rows (10.297, 10.579, 10.381 with α, core,
  flank, m′, M′, p_I, p_∞), the ten points with their barrier bounds, and cor:band-one-derivative (283.06, 305.31,
  308.46, 283.76).
- lem:rb-interpolation: the three-lines application (rectangle, L = 2σ_0/κ_Γ, Λ = log σ_0, the range h ≤ h_0/2) and
  F_Γ ≤ 1.002659: e^(−5.35367)/5.35367 = 8.83648·10⁻⁴ < 8.8365·10⁻⁴; 4·1.002659 = 4.010636.
- The scalar-type blocks: the indicial family of [[eq:rb-indicial-explicit]], built exactly as printed, has
  determinant roots 1.00007474382036, 1.00000293235045 and 1.00001692237216 at l = 0, 2, 4, each inside its interval of
  [[eq:rb-roots-point]] (at l = 2 by 4.5·10⁻¹⁶ above the lower end, consistent with the printed sum 1.6962…·10⁻¹⁶),
  and equal to 1 + ε for the root ε of the printed cubic c_0 + c_1ε + c_2ε² + c_3ε³ to 20 digits; no other root has
  real part in (1, ι_l − 1]; the other roots are −l, l + 2 and the □^Υ roots plus 1 as the proof says. C and P_l rebuilt
  from these roots reproduce C(2) = c_0, P_l(2) = c_0 exactly and C(−1.5·10⁶), P_l(−1.5·10⁶), P_l(−999980),
  P_l(5/2), P_l(3) to the printed digits. All six quasimode quotients of prop:rb-quasimode-point hold in exact
  arithmetic (e.g. 2.61803·10⁻⁷ < 2.61805·10⁻⁷ at l = 2, β = 1).
- lem:rb-absorbed (the flux identity and its signs), lem:rb-gluing (the resolvent identity), lem:rb-horizon-exponents
  (x = 5000: −9998, −4999, −2559975/512, −0.0099, −1.01, −2.02), and ½|M_33(½)| = 9996 with the threshold
  l ≤ 19,991 ((κ + 1)² < 4·9996²(κ + 2) holds at l = 19,991 and fails at 19,992).
