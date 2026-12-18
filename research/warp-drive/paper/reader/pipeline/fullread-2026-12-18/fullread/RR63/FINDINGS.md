# RR63 — referee re-read, Appendix B (B.1 and B.2)

- Unit: RR63, printed Appendix B, sections B.1 (sec:tab-a: the sextic, its parts, the expansions near 2 and 3, the
  location constants, the crossings, the vector type) and B.2 (sec:tab-is: the real and the non-real roots of real part
  below 3).
- File: `P/chapters/96-tables.md`, md5 `9aeb0804a5326c45e0c79189df629544` at the start, lines 1–2255. Line numbers
  below refer to that version.
- Start 2026-12-18 07:23:11 UTC; end 2026-12-18 07:36:10 UTC by `date -u`. (The whole budget was not needed: every
  entry could be recomputed exactly.)
- Also read, to check the uses and the definitions: 33-s14-constraint-damping.md 159–260 (prop:np-10-12, eq:s14-nl),
  4121–4560 (sec:s14-pa: lem:s14-vector-distance, lem:s14-sextic-split, lem:s14-majorant, lem:s14-fixed-point,
  lem:s14-sextic-count, -small, -large, -crossings, prop:s14-damping-distance), 4594–4610, 4690–4800 (the other uses of
  the sextic, the split and the location constants); 71-explicit-constants.md 2936–2956, 3000–3060 (lem:is-offsets),
  3221–3530 (prop:is-iota, prop:is-mult, sec:is-z, lem:is-disc, lem:is-z3, prop:is-lambda, lem:is-reduction,
  lem:is-gap-z, thm:is-gap), 3640–3660 (prop:is-count), 3976–3990 (cor:is-flat), 5890–5900 (lem:tr-split); STYLE.md;
  PAPER.md only by grep (the printed section numbers B.1.1–B.2.2 and the count of references to each).

## What was checked, and with which tool

Every entry of the unit was recomputed; nothing was sampled. The prose lines were read in order; the 1949 table rows of
B.2 were checked row by row by computation, not by eye. All scripts are in `checks/` and parse the printed text of
96-tables.md themselves (`checks/parse.py`), so a transcription slip in the table would show.

- `check_tab_a_algebra.py` (sympy 1.14, exact rationals): det(hN_l) from the matrix of eq:s14-nl as printed,
  64·10¹⁸ times it at (v, e, h) = (1/2, 1/102400, 10⁻⁶) against π₀…π₆; the identity P_l = U + hR₁ + h²R₂ + h³R₃ in
  (ι, x, h, ε₀) with e = ε₀h and κ = x/h (so "for every ε₀" holds); both re-expansions; R̄₁, R̄₂, R̄₃, R̄₂′, R̄₃′ equal
  to the sums of the absolute values of the coefficients of R_j and ∂_ιR_j at ε₀ = 625/64; the quotient 𝒲 of W by U,
  the degree of the remainder and its ι²-coefficient −2(Λ⁰ + hΛ₁ + h²Λ₂) with the Λ_j of lem:s14-sextic-split (v);
  G₀…G₇ and L₀…L₈ as identities in (h, ξ, κ); the two expansions of 𝒬; R₁(3, 0) = −8; R₁(2,0) = R₂(2,0) = R₃(2) = 0;
  the two majorant bounds at |ξ| = 3 coefficientwise (computed coefficients 1, 19.766, 689.53, 1250.58 and 10⁻⁶,
  24.2969, 413.75, 1289.20). All exact equalities hold.
- `check_tab_a_pieces.py` (exact rationals): every inequality of every row of the three tables of B.1.4, with M̄_B,
  M̄_a, M̄_B′, M̄_a′ built from the printed re-expansions and N̄, N̄′ from the printed majorants; d_*, d^±, b^±, r⁺
  against the closed forms (by squaring); max c against lem:s14-sextic-split (ii); hM₀/𝒬_min ≤ ϱ, hM₀/V_min ≤ ϱ,
  L_Ξ < 1; Ξ_ζ/(1 − L_Ξ) < 0.0023 in the first row; ϱ_P < b⁻ and ϱ_B + ϱ_P < d⁻.
- `check_tab_a_crossings.py` (exact rationals and integers): γ_n = c⁰(n − 2), σ_n = (2/3)Π⁰((4n − 10)/3) and
  Π⁰ = Λ⁰ − c⁰ as identities; for n = 3…51 the nearest l and l′ (by search), |l(l+2) − K_n| ≤ l, |l′(l′+2) − K′_n| ≤ l′,
  and the correct rounding to two decimals of γ_n, σ_n, K′_n and both differences; the four least moduli and their exact
  values −14.39810, −321.67974, −141.07998, −392.12824; the vector table (X_k + f, both squares, strict betweenness),
  and, independently, that exactly these nine (k, f) with 2 ≤ k ≤ 50 survive the congruences modulo 8 and 25 and that no
  X_k ± 1 with 2 ≤ k ≤ 50 is a square.
- `check_tab_is.py` (exact integers): for each of the 1269 real rows the integers 10¹²⁶𝒫_l(r), 10¹²⁶𝒫_l(r + 10⁻²¹)
  (10⁶³ for l = 0, with 𝒫_0 of eq:is-c-int) and their opposite signs; for each of the 680 non-real rows the Gaussian
  integers 10¹³²𝒫_l(c), 10¹¹⁰𝒫_l′(c) and the inequality of the preamble; 2 < r, r + 10⁻²¹ < 3, 2 < a, a + 10⁻²¹ < 3,
  10⁻²¹ < b < 3; the row counts of lem:is-z3 (c) and the order of j; any two r differ by more than 2·10⁻²¹ (least
  difference 5.09·10⁻⁷); each b exceeds the previous by more than 2·10⁻²¹; and the reduction of lem:is-reduction in
  every row with the printed bounds of lem:is-offsets (b): n⁺, n⁻ and every p_n determined, n⁺ − n⁻ ≤ 2, the least
  candidate separated from the others, attained at the printed (p, q), at least the printed m, the others above m, and
  m equal to the lower bound rounded down to five significant figures.
- `check_tab_is_complete.py` (python-flint 0.9, arb balls at 300 bits): rigorous isolation of all roots of 𝒫_l for
  l = 0…1100; every root with 2 < Re < 3 other than the root 2 of P_1 is in exactly one row, the real ones in the order
  of j, and every row is matched; the printed bounds of lem:is-offsets (b) for 𝔡₀, 𝔡₁ and 𝔡₀ − 4𝔡₁ enclose the arb
  values of the closed forms of lem:is-offsets (a).
- `check_tab_is_bruteforce.py` (numpy, orientation only): the least positive p𝔡₀ + q𝔡₁ − y over every p ≥ 0, without
  lem:is-reduction; all 1949 rows agree on (p, q), and on m to within the five-figure rounding.
- `check_quoted.py` (sympy, exact): numbers other chapters compute from these tables (below).

Numbers quoted from the unit's tables elsewhere, all found to match: e_B/h = 0.04, 0.004, 0.1, 29 and e_P/h = 85, 11,
15, 17, 72 with the c bounds 11, 39, 321, 5155 (lem:s14-sextic-large, lem:s14-crossings, lem:is-z3, cor:t49-right);
0.0023 (prop:s14-damping-distance); 14.39, 321.67, 141.07, 392.12; R̄₁(1000, 70) < 5.67·10¹², hR̄₂ < 4.3·10⁹,
h²R̄₃ < 1.02·10⁶ and the bound 0.00862x² + 1.3823x + 45.381 (lem:s14-sextic-count); 49 and 47.6
(lem:s14-sextic-small); 94 (lem:s14-sextic-large (b)); eq:is-c-int = 102400·10¹²C; |𝒫_l″| < 7·10²¹ (lem:is-z3);
the least r 2.000002932350446240725 at l = 2, the largest r + 10⁻²¹ and a + 10⁻²¹ below 2.99998561 at l = 999, the
least a above 2.5141162 at l = 136 (lem:is-z3 (c)); every printed m ≥ 1.1076·10⁻¹⁵ except l = 390, j = 1, m =
1.6747·10⁻¹⁷ at (356327, 1116082), r_* inside that row, and the coefficients and two signs of 𝒫_390 (lem:is-gap-z);
S₁ = 1207.9363079930 < 1207.93630800, S₂ = 793.5592580999 < 793.55925810 and Σ y² = 150.7079167024 > 150.70791670
over the non-real rows (prop:is-count); the sums 3,623,813,354 and 1,227,124,256 of n⁺ + 1, the least (n⁺ + 1)𝔡₁ − y
at the non-real row l = 700 with the stated y-interval and n⁺ = 394194, and every other above 4.2406·10⁻¹⁰ (least
4.24068·10⁻¹⁰, at l = 869) (cor:is-flat). In PAPER.md the references resolve to B.1, B.1.1–B.1.6 and B.2 with the
counts of the chapter sources (10, 7, 2, 5, 2, 1 and 7).

## Counts

M: 0. m: 0. n: 3.

## Findings

**RR63-n1** (n). 96-tables.md:281–282. Text: "dividing the ends of the interval for θ_n = y − n𝔡₁ by the bounds for
ε₀ gives the same integer part p_n − 1".
What is wrong: ε₀ here must be 𝔡₀ − 4𝔡₁ (lem:is-offsets (b), 71-explicit-constants.md:3054, the ε₀ of p_n =
⌊θ_n/ε₀⌋ + 1 in lem:is-reduction, 71:3464), but the same appendix fixes "ε₀ := e/h = 625/64" for its first section
(96-tables.md:15) and uses it in that sense at lines 32–77, and B.2's own "Throughout" (line 265) does not reset it.
Read as 625/64 the sentence makes no sense (θ_n/ε₀ < 1 always), so a reader is sent looking; nothing else changes.
(Chapter 71 carries the same two meanings, at 3054 and 5895; that is outside this unit.)
Evidence: the computation of p_n succeeds in every row only with ε₀ = 𝔡₀ − 4𝔡₁ (`check_tab_is.py`).
Repair (patches.json RR63-n1): "…by the bounds for\nε₀ gives the same integer part p_n − 1; …" → "…by the bounds
for\nε₀ := 𝔡₀ − 4𝔡₁ of [[lem:is-offsets]] (b) (not the ε₀ = 625/64 of [[sec:tab-a]]) gives the same integer part
p_n − 1; …" (lines reflowed).

**RR63-n2** (n). 96-tables.md:28. Text: "*Used in* [[lem:s14-sextic-split]]: these are the coefficients of U + hR₁ +
h²R₂ + h³R₃ below at x = hκ, ε₀ = 625/64."
What is wrong: the π_k are the coefficients of 64·10¹⁸(U + hR₁ + h²R₂ + h³R₃) (line 20 and the check), not of
U + hR₁ + h²R₂ + h³R₃; the factor is dropped. Also, the table is used in seven further places that the line does not
name: sec:s14-exc-shifted (33-s14:4608, eq:t49-coeffs), sec:s14-exc-point (4696), cor:t49-right (4766), sec:is-z
(71:3336), lem:is-z3 (71:3377), lem:is-gap-z (71:3496), and sec:tab-is (96-tables.md:267).
Evidence: `check_tab_a_algebra.py`, "64e18 (U+hR1+...) at x=h kappa equals the pi_k".
Repair (patches.json RR63-n2): the whole line → "*Used in* [[lem:s14-sextic-split]], where these are the coefficients
of 64·10¹⁸(U + hR₁ + h²R₂ + h³R₃) below at\nx = hκ, ε₀ = 625/64, and in [[sec:s14-exc-shifted]],
[[sec:s14-exc-point]], [[cor:t49-right]], [[sec:is-z]],\n[[lem:is-z3]] and [[lem:is-gap-z]]."

**RR63-n3** (n). 96-tables.md:73 and 170. Texts: "*Used in* [[lem:s14-sextic-split]], [[lem:s14-sextic-count]],
[[lem:s14-sextic-small]] and [[lem:s14-sextic-large]]." and "*Used in* [[lem:s14-sextic-large]] and
[[lem:s14-crossings]]."
What is wrong: the house style heads each table with the result that uses it; the parts of the sextic are also used in
prop:t49-six (33-s14:4801, "[[sec:tab-a-split]]" for the identity with e = ε₀h) and lem:tr-split (71:5894, the degree
in ε₀ of R₁, R₂, R₃), and the location constants in cor:t49-right (33-s14:4777, e_B ≤ 29h and e_P ≤ 72h) and lem:is-z3
(71:3403, 3406, the rows [0.5, 4] and beyond). Navigation only; every use was checked and matches the table.
Repair (patches.json RR63-n3a, RR63-n3b): add "[[prop:t49-six]] and [[lem:tr-split]]" to the first, and
"[[cor:t49-right]] and [[lem:is-z3]]" to the second.

## The hardest steps checked and found right

1. The sextic and its split: 64·10¹⁸ det(hN_l) recomputed from the matrix of eq:s14-nl as printed in prop:np-10-12
   gives π₀…π₆ exactly, and U + hR₁ + h²R₂ + h³R₃ with the printed R_j equals det(hN_l) identically in (ι, x, h, ε₀)
   under e = ε₀h, κ = x/h, so "for every ε₀" (line 32) and its uses in prop:t49-six and lem:tr-split are sound.
2. The location constants, every inequality exactly; the tightest margins are M₁ of the B-row [0.5, 4] (required
   531.99942, printed 532), L_Ξ of the B-row [0.018, 0.5] (0.0033396 against 0.00334), 𝒬_min there (2(0.399)² =
   0.318402 against 0.3184), Ξ_ζ of the first complex row (0.00219103 against 0.002192), and e_P/h there (84.69
   against 85). The first-order formulas behind K_n and K′_n are right: γ_n = c⁰(n − 2) and σ_n = (2/3)Π⁰(x_n).
3. B.2 in full: 1269 exact sign changes, 680 exact disc criteria, the separations, and completeness by rigorous
   root isolation for l ≤ 1100 (every root of real part in (2, 3) is a row). The reduction of lem:is-reduction in every
   row, with the printed enclosures of 𝔡₀, 𝔡₁, ε₀ (themselves checked against arb): n⁺ and n⁻ determined at both ends,
   n⁺ − n⁻ ≤ 2, the least candidate separated and at the printed (p, q). In two rows (l = 199, j = 1 and l = 390, j = 1)
   the interval for m(y) straddles a fifth significant figure; the printed m is the round-down of the lower end, which
   is what the preamble states ("a lower bound for m(y), rounded down"), so neither is a finding.
4. The numbers other chapters draw from these tables, listed above, including S₁, S₂, Σ y² and the two sums of n⁺ + 1,
   all reproduced from the rows.

Lines not reached: none.
