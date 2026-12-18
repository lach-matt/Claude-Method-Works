# RR64 — referee findings

**Unit.** Appendix B, the tables produced by programs: `chapters/96-tables.md` lines 2256–4208
(md5 9aeb0804a5326c45e0c79189df629544, 16583 lines; unchanged at the end of the reading). Sections:
sec:tab-t49 (2256–2416), sec:tab-s14-numerators (2418–2473), sec:tb-morawetz (2475–3089), sec:tb2 (3092–3262),
sec:tab-bg (3264–3669), sec:table-margins (3671–4207). Every line of the range was read.

**Read for definitions and uses (not refereed).** `chapters/33-s14-constraint-damping.md`
(8c40a5e302ab2a442d800e2765028360: 340–372, 520–640, 4640–4800), `chapters/34-s15-linearised.md`
(86555dcd5b63c36b3c3266b8c7e14a3d: line 940), `chapters/70-resolvent-bounds.md` (23c461bb66c899dfdae79e4604659ac1:
277–420, 596–760, 1082–1470), `chapters/83-localised-data.md` (68354adc351ffbe441295f0a5c702c6d: 40–70, 6837–7990),
`STYLE.md` (991a0b238a9ae05b937fe81a2a2d67a4), `PAPER.md` (c20dcebef59a146fb1bcb7bf357dbc70, grep only). Nothing under
notes/, proofs/, pipeline/, STATUS.md or OPEN-WORK.md was opened.

**Times.** Start Fri Dec 18 07:23:14 UTC 2026; end Fri Dec 18 07:49:19 UTC 2026.

**Tools.** Python 3.13.18. Exact algebra with sympy 1.14.0 and Python `Fraction` (discriminant and resultant,
numerators, weight polynomials, Bernstein coefficients, the approximant R̂ and Ŝ, jumps, table roundings). python-flint
0.9.0: fmpz_poly and acb roots (sec:tab-t49), arb ball arithmetic and arb_series Taylor coefficients (ray
expansions, seed-region Taylor and rest columns, derivative bounds). mpmath 1.3.0 at 40–60 digits, `mpmath.iv` endpoint
interval arithmetic (the enclosure rules of lem:bg-tools (d) and lem:margins-enclosure (a)), quadrature (the bend),
`odefun` (the shell ODE). No reported number comes from numpy. The scripts are in `checks/`, each runnable as is.

**What was recomputed. Every table was recomputed in full, so there was no sampling.**

- sec:tab-t49: all 10 coefficients of 𝔇 with disc 𝒫 = 144𝔇, and all 52 coefficients s_(a,b) with Res = 4𝔖. Both
  were checked as exact polynomial identities. The checks also covered the four brackets of the positive roots, the
  other five roots, and all 49 rows of the cubic table (sign, l_k, values, discriminant sign, root to 10 digits), and
  the uses in prop:t49-simple, prop:t49-pairs and cor:t49-right. Scripts: `t49.py`, `t49b.py`.
- sec:tab-s14-numerators: K, c, trK and G from the metric. All t_k and d_k are exact, and so are the four estimates of
  prop:np-10-14 (iii). Script: `s14num.py`.
- sec:tb-morawetz: every weight polynomial, the 44 positivity rows, the 190 piece rows (Bernstein coefficients, the η
  bounds, the S3 divisor and the products), the 13 S4 pieces, the m′/M′ tables, the monotonicity rows, and the T1/T3 Π
  polynomials with their 7 + 20 rows. Everything was done in exact rationals. Script: `morawetz.py`.
- sec:tb2: G_(l1) for Ψ_5, Ψ_7 and Ψ_11, the 503 Bernstein values, and every B♯ value. Also the algebraic rows
  (d)–(f): a_*, A_ν, α, the core and flank, w_I, m′, M′, p_I, p_∞, B♯ and the barriers. Also the 10 rows of
  sampled frequencies. Script: `band.py`.
- sec:tab-bg:
  - The 13 values of Ŝ at the segment ends, and Ŝ(u2), R̂(u2), R̂′(u2) and μ̃3 of prop:bg-nprime. Script:
    `bg1_rhat.py`.
  - The comparison table (12 rows): [R̂_min, R̂_max], ℬ_max, Λ, j₀, j₁, and E₀, E₁, I from eq:bg-comparison-2. The
    defects table: r, 𝔐, the 60-term Taylor tails, the Cauchy rests and δ. The figures of prop:bg-nprime (i)–(iv):
    4.067 × 10⁻⁷, 0.52953356, and the maxima 4.168 × 10⁻⁷ and 4.888 × 10⁻⁸. Scripts: `bg1_rhat.py`, `bg2_defects.py`.
  - The ray defects table, all columns: the column sums C_k, and 𝔰₀–𝔰₃ from the full Chebyshev expansion of P on each
    box in ball arithmetic. The ray chain table, all columns, including the initial errors at u1. Script: `bg3_rays.py`.
  - The seed table: Δ_k; the Taylor column, from ball power series of ẽ_k; the rest (c₆ on twenty parts, at most
    7.6 × 10⁻¹¹); and the totals. The partial-derivative bounds were confirmed as upper bounds. Also the point
    evaluations of prop:bg-seed (a) and prop:bg-region-three-end (a), Φ̃^(j)(2.77355) and sup|Φ̃⁗| ≤ 0.31813. Scripts:
    `bg4_seed.py`, `bg5_slice3.py`.
  - The slice in region III (10 rows). Script: `bg5_slice3.py`.
  - The end of region III (25 rows), by endpoint interval arithmetic in the written forms. It reproduces every printed
    enclosure; arb balls do not, because they overestimate products. Script: `bg6_r3end_iv.py`.
  - The packet slice (30 rows): ρ-brackets, R, μ, ℓ_v and ℬ; J and K as Chebyshev enclosures on each box; and qf, N_κ
    and κK^l_l by the enclosure rule. Script: `bg7_packet.py`.
- sec:table-margins:
  - The bump table (41 rows, every entry to the tenth decimal). Also |C − C̃| ≤ 6.5 × 10⁻⁶, |D − D̃| ≤ 4.5 × 10⁻⁶, and
    the three bend values of prop:margins-bend (b). Script: `margins1.py`.
  - The 32 seed cells. Columns (a) and (b) reproduce exactly (floored to three decimals) by lem:margins-enclosure (a) in
    the written form. Script: `margins1.py`.
  - The shell table (121 rows). 𝒜, 𝒜′ and 𝒜″ were recomputed; v̂_0 is exact; the scheme residuals are at most 9.8 × 10⁻⁹
    per line, summing to at most 4.2 × 10⁻⁷; an independent ODE solution agrees with the rows within 3.3 × 10⁻⁷; and the
    sum 6.517 ≤ 6.52 is used in lem:margins-shell-data (c). Script: `margins1.py`.
  - The Σ_τ0 table (121 rows: R0, a, N, S2, 𝔐, sign, bound). The zero cells are exactly 35, 36 and 54. The numbers
    used for those cells in thm:margins-hyperbolic were also checked. Script: `margins2.py`.
  - The bent slice (121 rows). φ, φ′ and φ″ come from quadrature of the bump; the table's Ξ, Φ4, 𝔐′, c_k and bound
    were recomputed; the largest bound is −3.041 × 10⁻⁴. Script: `margins2.py`.

**Quoted numbers.** Every `[[label]]` reference to the unit's 34 labels was checked; they occur only in chapters 33, 70,
83 and in 96 itself. The numbers these chapters take from the tables all match: the T1 and T3 figures, B♯ and the barrier
values, μ3, R(u2) and ℓ_v(u2), the ε at u2, R_u2 and ρ_u2, Γ/E² ≥ 10.4024, the −6.00 × 10⁻³ row, the cell values
0.456 and 0.438, μ(4.5) and R′(4.5), the band ends 4.2882 / 4.2955 / 4.5258 / 4.5310 and the margin −3.041 × 10⁻⁴.

## Counts

M: 0  m: 0  n: 1

## Findings

### RR64-n1 (n) — chapters/96-tables.md:3253

Quoted: `| [12, 12] | 23 | 5/2 | 73/400 | 83.424 | 4.8284 | 0.010527 | …`

**What is wrong.** At this row the table uses a = κ + 3/4 at l = l_1 = 23 exactly: a = 23·25 + 3/4 = 575.75, and
A_ν = 6(5/2)⁴ + (17/2)(5/2)³ = 367.1875. So α = (575.75 − 367.1875)/(5/2) = 83.425 **exactly**, which has five
significant digits. The section says "Constants are rounded as in [[sec:tb2-algebraic-rows]]", where "Lower bounds are
rounded down", and that rule prints 83.425. The printed 83.424 is one unit lower. Every other α in the table reproduces
under the rule; for example [24, 24] gives 202.3521… → 202.35.

**Evidence.** `checks/band.py` prints "points alpha [12, 12]: 83.424 vs 83.425". The bound is on the safe side. w_I ≥
4.8284 (exact 4.82845…), the barrier 3.91345 ≤ 3.914 and B♯ = 5.9896 ≤ 5.990 all hold with either value, so no
conclusion changes.

**Repair.** In `chapters/96-tables.md`, replace `| [12, 12] | 23 | 5/2 | 73/400 | 83.424 |` with
`| [12, 12] | 23 | 5/2 | 73/400 | 83.425 |`. The patch is in patches.json.

## Observations, not findings (each checked and harmless)

- **sec:table-sigma0, R0_k, seven rows (k = 19, 39, 48, 53, 54, 65, 117).** v̂_k + 0.68 ends in a 5 at the eighth
  decimal, so the seventh-decimal rounding is a tie. The printed digit is within 5 × 10⁻⁸ either way, which is what the
  proof of thm:margins-hyperbolic assumes.
- **sec:table-sigma-bent, twelve rows.** These have |R′_k + φ_k − R0_k| = 10⁻⁷ exactly, which the stated "≤ 10⁻⁷"
  allows.
- **sec:tab-bg-ray-chain.** The entries 2.681·10⁻⁵ and 5.681·10⁻⁶ carry four digits where the others carry three. They
  are still upper bounds of the recomputed 2.680·10⁻⁵ and 5.680·10⁻⁶.
- **First segment [5.7, 5.73].** [R̂_min, R̂_max] = [2.30689, 2.32101] and R̂′_max = 0.4701 are each one unit outward
  of the exact 2.30690, 2.32100 and 0.47. This is safe.
- **Bounds weaker than the tables give.** thm:margins-hyperbolic (a) and 83-localised-data.md:172 state
  κ′K′^l_l ≤ −2.96 × 10⁻⁴; the tables give −3.041 × 10⁻⁴. thm:bg-margins (a) states μ3 ∈ [0.8220998, 0.8221253];
  prop:bg-nprime gives [0.82211214, 0.82211297]. Both statements are weaker than the tables give and are true.
- **Packet table, κK^l_l column.** Endpoint evaluation of eq:bg-nk-packet on the printed boxes gives upper bounds of
  −6.66 × 10⁻³ or below. The printed column, whose largest entry is −6.00 × 10⁻³, is weaker and valid.

## Hardest steps checked and found right

- disc 𝒫 = 144𝔇 and Res_s(𝒜_k, ℬ_k) = 4𝔖(k, κ) as exact identities; the root brackets and the 49-row cubic table.
- The 190 Morawetz piece rows and the 503 band Bernstein values, exactly and under the stated rounding rules.
- 𝔰_m for the defect numerator P (a Chebyshev expansion of degree up to 89 × 36 on each of twelve boxes), and the ray
  chain carried to ε₃ = 3.65 × 10⁻⁵ at u2.
- The 60-term Taylor tails of R̂″ + ℬ/(3R̂²) and the comparison chain E₀, E₁, I through all twelve segments.
- The seed-region Taylor column: ẽ_k to order 6 in ball power series, and c₆ on twenty parts per interval.
- The end-of-region-III table and the 32 seed-cell columns (a) and (b) under the paper's own interval rule, in the
  written forms.
- The shell scheme: residuals and their sums. The Σ_τ0 sign and bound columns, and the cell-35/36/54 arguments. The bent
  slice from the bump by quadrature.
