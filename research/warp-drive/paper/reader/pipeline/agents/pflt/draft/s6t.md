**The runs (computed: XF1 against KF1, full rule, K₃ floored at L, levelM_pf7.py; [rounded down: f / ϱ_t]).**

| case | KF1 rule row | XF1 rule row | Δ f / Δ ϱ | XF1 same-floor row | XF1 next-floor row |
|---|---|---|---|---|---|
| (1, D_A) | −20.61947 / −20.56320 (x 0.3) [−20.62 / −20.57] | −20.61909 / −20.52062 (θ 0.6875, x 0.28) [−20.62 / −20.53] | +0.00038 / +0.04258 | = rule row | −20.62233 / −20.37010 [−20.63 / −20.38] (θ 0.625, x 0.45) |
| (2, D_A) | −19.52882 / −19.40808 (x 0.25) [−19.53 / −19.41] | = KF1 | 0 / 0 | = rule row | [−19.54 / −19.07] (θ 0.6875, x 0.45) |
| (1, D\*) | −27.70243 / −27.67421 (x 0.75) [−27.71 / −27.68] | −27.70056 / −27.68036 (x 0.753451 = xcap, 𝔰₁ at its cap) [−27.71 / −27.69] | +0.00188 / −0.00615 | −27.70793 / −27.65684 [−27.71 / −27.66] (x 0.74) | [−27.72 / −27.63] (x 0.72) |
| (2, D\*) | −24.69334 / −24.69048 (x 0.45) [−24.70 / −24.70] | = KF1 | 0 / 0 | −24.69631 / −24.48248 [−24.70 / −24.49] (θ 0.8125, split 0.9, x 0.85) | as same-floor |

- **What the finer grid recovers (computed).** In (1, D_A) it recovers 0.043 of the 0.095 that K₃ ≥ L cost ϱ at the
  rule row. The rule takes x 0.28, between the default levels 0.25 and 0.3; f is unchanged at two decimals. In (1, D\*) the rule
  takes the cap level itself, and f rises by 0.0019, to −27.70056. That is short of the present pin −27.70 by 0.0006.
  **No finer x grid saves the (1, D\*) f pin** (deduced from 𝔰₁ = min(𝔰_max, x/(0.625K₃ + x))). At the cap level 𝔰₁
  is as large as it can be at that row, and a larger x only adds cost. The cap levels of the neighbouring rows
  (0.7597 at s_b = 10⁻³) lie within 0.0003 of a level XF1 has (0.76). In (2, ·) the floor does not bind and the rule's levels are
  unchanged, so nothing moves.
- **SCOPE-R's needed value is re-derived (computed, deduced).** The level at which 𝔰₁ meets its cap is
  x = cap·0.625K₃/(1 − cap). That gives 0.7597 at K₃ = L = 7,002.10 (s_b = 10⁻³, COMB27's row, SCOPE-R's figure) and
  0.753451 at the KF1 row's L = 6,944.90 (s_b = 3·10⁻⁴), which is the level XF1 added and the rule took.
- **An observation the pins did not use, again (computed).** In (2, D\*) the recorded front (levelM_pf7.py records every
  row, not only the best per θ) has a row at f −24.69631, which rounds to the same −24.70, with ϱ −24.48248: ϱ_t
  −24.49 against the pin's −24.66. It is a row at split 0.9, which the best-per-θ records of COMB27 do not show.
- In the item-7 runs the finer grid is in place (mk6.py levels from KF1). Its part of C7's change is inside "the rest"
  of §7's decomposition.
