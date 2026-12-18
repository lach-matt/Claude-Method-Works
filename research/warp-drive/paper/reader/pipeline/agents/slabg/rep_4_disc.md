### 4.6 The differences, one by one

**The quadrature T had to be refined first.** The first T used uniform t: 1,200 points for S_F and 500 for S_M. In D*
that is too coarse. The evaluator's grid clusters at u* (its last u steps are 0.0026, 0.0015 and 0.0005), a_o reaches 159
at u* = −1.1, and the S_M integrand there e-folds over about 0.013 in t. A trapezoid with steps of 0.018 overestimates such
an integrand. At (1, D*) it put Ttau 0.073 decades too high on S_M and 0.013 on S_F's Σ₁, and so made B(K) − Ttau
**negative**: −0.057 at K = 50 and −0.066 at K = 200 on S_M, −0.009 at K = 800 on Σ₁. It is the quadrature's error and
not the bound's. T now runs on the uniform points together with every interval of the evaluator's own nodes cut into 16
(`validate.tgrid`). Its error, measured as |T(16 pieces) − T(8 pieces)|, is at most 9·10⁻⁵ decades in every case and on
every leaf, and with it every B(K) − Ttau is positive. In D_A the refinement moves T by at most 10⁻⁴. The old values are
kept in each json as `T_lin`.

**E′ − E = 0 in every case and on every leaf.** The dump is read exactly: the leaves recomputed from the dumped arrays by
the evaluator's own formula equal the record's json. As a further check of the factor reading, the evaluator's stored S_M
row integrands are rebuilt from its own dumped factors (`SMu_check`). They agree to 6·10⁻⁴ relative at (1, D_A), 2·10⁻⁴
at (2, D_A) and (2, D*), and 2·10⁻³ at (1, D*). This checks how I read the evaluator's factors, and it enters no column.

**(i) Et − E′, the factor forms (S_M only).** This is where the text and the evaluator differ in what they bound, not in
how they integrate. In the evaluator's r = 3 option the two terms μ c₀ 𝔨₂′ and c₁ LP2 are maximised **separately** over
the face and then added (p1 + p2, each a separate maximum, divided by 𝔨₂). The text bounds the supremum of the sum,
[𝔳₀⁶R⁻³(μ c₀ 𝔨₂′ + c₁ LP2)]_t (eq:tl5-hflambda-factors). The supremum of a sum is at most the sum of the suprema, so
**the text's 𝔜₁ is smaller**, by a factor of 0.92 to 1.00 per row (the ratio lines above). The column on the 𝔠^Mq₁ part is
−0.020 at (1, D_A), −0.036 at (2, D_A), −0.001 at (1, D*) and −0.012 at (2, D*). On the 𝔠^Mq₂ part only 𝔛₂ differs, by
at most 1 % (its terms are likewise summed as separate maxima in the evaluator), and 𝔜₂ agrees exactly. Per row,
neither the text's least option nor the evaluator's choice is ∘ in any row of any case (`circ_rows` 0, and the
evaluator's `tk` flag marks every row as the new option). Which option each picks was not compared row by row.
**Side:** the text is smaller.

**(ii) Tuv − Et, the face, the quadrature and the strip**, all with the evaluator's weight φ(u, v). The case lines split
it in two by running the same quadrature on the evaluator's own rows only (`T_rows`):
- **The face** (T_rows − Et). The evaluator's face is the grid column at fixed u, v ∈ [½, 7/2]. The text's Σ₁(t, v*) is
  slanted (u = t − κ′(v − ½)) and stops at τ₂ = v*, that is at v ≈ 3.41. With the evaluator's weight, the slant costs
  e^((Φ_o(t) − Φ_o(t − κ′(v − ½)))/2) at the top of the face. In D_A that is small: −0.005 to −0.031. In D*, where a_o
  near u* is 100 to 160, it is **−0.30 to −0.75 decades on S_F** and −0.07 to −0.18 on S_M. On S_M it is the shorter face
  alone, since w_t's weight is the same in both readings.
- **The quadrature and the strip** (Tuv − T_rows). This is the evaluator's trapezoid over its 24 or 48 rows against the
  fine t grid, together with the strip [−2.0228, −2] of D_A that the evaluator's trapezoid omits (§4.4). In D_A the strip
  dominates and the part is positive: +0.014 on Σ₁ and +0.016 to +0.034 on S_M (Σ₂ has no strip, +0.001 to +0.002). In
  D*, where there is no strip, it is −0.008 to +0.002.

**(iii) Ttau − Tuv, the argument of φ (S_F only).** The text's weight is φ = Φ_o(τ₁) + Φ_i(τ₂) (prop:tl5-hf-linear). On
D̄, τ₁ = u + κ′(v − ½) ≥ u and τ₂ = v + κ(u + 10) ≥ v. The rates are nonnegative, so Φ is nondecreasing and **the text's
weight is the larger at every point**. The column is +0.070 to +0.090 in D_A and +0.29 to +0.73 in D*. On Σ₁(t, v*), τ₁ = t
exactly, so the text's weight gives back what the slanted face cost in (ii), and in D* the two nearly cancel: (ii) + (iii)
is −0.057 and −0.024 at (1, D*), and −0.017 and −0.004 at (2, D*). The brief's "where the text's τ-integral is larger" is
this column. S_M's w_t has φ(t, v*) = Φ_o(t) + Φ_i(v*) in both readings, so the column is 0 there.

**(iv) B(K) − Ttau, the slab slack.** It is nonnegative on every leaf, at every K and in every case: the slab sum is an
upper bound of the stub's τ-integral, as it must be. It is at least 0.0017 decades, against a quadrature error of at most
9·10⁻⁵, and it falls with K (§5.2).

**B − E, the side.** The brief's test is that where the text's τ-integral is larger than the evaluator's leaf
(Ttau > E), the slab sum must lie at or above E. The table below applies it to every leaf at the largest K run. **It holds
wherever it applies.**
- **D_A.** On S_F the text is larger in both cases, (iii) being +0.07 to +0.09, and the bound lies above E by 0.056 to
  0.077. On S_M the sign of Ttau − E is the sum of (i) and (ii). At (1, D_A) the strip wins, the text is larger, and the
  bound lies above E. At (2, D_A) the factor forms and the shorter face win, the text is smaller on both parts, and the
  bound lies below E at K = 200 (−0.028 and −0.004) while still above Ttau.
- **D*.** **The text's integral is smaller than the evaluator's leaf on every leaf**. On S_F the slanted, shorter face
  outweighs the τ argument by 0.004 to 0.057 decades. On S_M the face alone costs 0.07 to 0.18. So the bound lies below E
  on 7 of the 8 leaves (down to −0.176 on S_M at (1, D*)), above Ttau on all 8.

That is allowed: it is the text's factor form and face that give less, not a slab sum that misses anything. It also means
that **in D* the record's leaves overstate the text's S_F and S_M of the same stub**, by up to 0.06 decades on S_F and 0.18
on S_M. There they are conservative, and a run of the text's own integrals can expect up to that much back.

<<SIDES>>
