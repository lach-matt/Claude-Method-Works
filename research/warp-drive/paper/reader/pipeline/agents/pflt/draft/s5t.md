**The runs (computed: full rule, levelM_pf7.py, the evaluator's K₃ and the program's 𝒞_f; f/10 / ϱ/10 [rounded down]).**
(d) is against the XSC record; (b) is against (d).

| case | XSC (record) | (d): step, tau, strip | Δ (d) | (b): + opt | Δ (b) |
|---|---|---|---|---|---|
| (1, D_A) | −20.61750 / −20.46780 [−20.62 / −20.47] | −20.61250 / −20.46280 [−20.62 / −20.47] (same row) | **+0.00500 / +0.00500** | −20.61252 / −20.46282 (same row) | −0.00002 / −0.00002 |
| (2, D_A) | −19.52882 / −19.40808 [−19.53 / −19.41] | −19.54695 / −19.42621 [−19.55 / −19.43] (same row) | **−0.01813 / −0.01813** | −19.54698 / −19.42624 (same row) | −0.00003 / −0.00003 |
| (1, D\*) | −27.69710 / −27.52847 [−27.70 / −27.53] | −27.69710 / −27.52847 [−27.70 / −27.53] (same row) | **0 / 0** (to 10⁻⁵) | not run | 0 (deduced) |
| (2, D\*) | −24.69334 / −24.69048 [−24.70 / −24.70] | −24.69334 / −24.69048 [−24.70 / −24.70] (same row) | **0 / 0** (to 10⁻⁵) | not run | 0 (deduced) |

**Each quantity's part, at the rule row (computed from the records' pft and row fields with run/s5attr.py; the
attribution is deduced from levelM_pf5.py 2700–2775).** The slab values are compared with the node trapezoid at the same
row, in log₁₀:

| case | ΔS_F | ΔS_M | Δ𝔯_M^ϱ | Δ𝔯_M^0 | Δε_M | S_M's share of S_F + S_M (slab values) | f and ϱ from S_F / from S_M |
|---|---|---|---|---|---|---|---|
| (1, D_A) | −0.073 | +0.053 | +0.052 | +0.046 | +0.047 | 0.58 | +0.035 / −0.027 |
| (2, D_A) | −0.010 | +0.044 | +0.041 | +0.036 | +0.033 | 0.53 | +0.005 / −0.023 |
| (1, D\*) | −0.793 | +0.015 | +0.015 | +0.015 | +0.015 | 0.77 | closing slack: 0 / 0 (it would be +0.353 / −0.005 if the closing bound) |
| (2, D\*) | −0.385 | +0.012 | +0.012 | +0.011 | +0.012 | 0.50 | closing slack: 0 / 0 (it would be +0.237 / −0.004 if the closing bound) |

- **How each enters (deduced from the code).**
  - **S_F and S_M** enter f only through their sum, in the closing: ε = min(0.1/(K_c(S_F + S_M)), the 𝔰₁ route).
  - **ε_M** enters ϱ's first route only, as ε_M η₀ against the convergence term. At every rule row of XSC and C7 that term
    is 9 to 12 decades below the convergence term, so ε_M's change cannot move ϱ.
  - **𝔯_M^ϱ** enters the second route. That route stands 0.8–3.3 decades above the binding first route at those rows,
    so 𝔯_M^ϱ cannot move ϱ either.
  - **𝔯_M^0** enters only through η₀, inside the ε_M term.
- **So in D_A the whole of (d) is S_F + S_M through the closing**, which binds there (by 0.011 and 0.009 decades at
  XSC's rows), and ϱ moves with f because its first route carries the same ε. In (1, D_A) the upper sum lowers S_F by
  more than it raises S_M: f gains 0.005. In (2, D_A) S_F barely moves, S_M rises, and f loses 0.018.
- **In D\* the closing is slack at COMB27's rows**, by 0.72 decades (1, D\*) and 1.00 (2, D\*). There (d) cannot move
  either figure at a fixed row (deduced), and only a re-choice of row can. The runs agree (computed): the rule keeps XSC's row in both D\* cases, and the figures are unchanged
  to 10⁻⁵. The slabs lower S_F by 0.79 and 0.39 decades and widen the closing's slack to 1.06 and 1.23. That slack is
  room the D\* targets do not use, because f there is set by the 𝔰₁ route, through sup W, which item 5 leaves a maximum
  over nodes (§9).
- **(b) costs nothing measurable.** The evaluator already takes, at each node, the pointwise least of its options. One
  option per slab can only be worse, and it is worse by 2–3·10⁻⁵ decades (computed). S_M at the row is unchanged at
  three decimals, and Δ𝔯_M^ϱ moves by at most 0.004.
- **(b) was not run in D\*** (deduced nil). One option per slab can only raise S_M and 𝔯, and in D_A that moved the
  figures by 10⁻⁵. In D\* S_M enters only through the closing, which is slack, and 𝔯 only through routes that do not
  bind.
- **The strip is in every (d) and (b) figure**, and it is an extrapolation, not a bound (§9).
