## 6. Validation of S_F and S_M, and what follows for the pins (brief item 6)

**The evaluator, re-run.** I re-made the (1, D_A) dump myself, with SLAB-G's second evaluator copy ev/levelM_sg2.py
(b736011e) under my copy of chainE.sh (the same environment and grids; S/rslabg/ev/). Its json equals the XSC record on
every key (calc/cmprec.py: 0 differences), as SLAB-G's four did. The run took 194 s of CPU (839 s wall, 1,038 MB).

**S_F and S_M, re-run** (validate.py, unchanged, on my dump; equal-mass slabs, mix 0.2; K = 50; mode `tau`, and `uv`
for S_F): @@V6_RUN@@

| leaf | E | E′−E | Et−E′ (i) | Tuv−Et (ii) | Ttau−Tuv (iii) | B(50)−Ttau (iv) | report's (i)–(iv) |
|---|---|---|---|---|---|---|---|
@@V6_TABLE@@

@@V6_AFTER@@

**The four differences.**
- **(i)** is the text's sup of the sum against the evaluator's sum of separate suprema in the r = 3 option and in 𝔛₂;
  sup(a + b) ≤ sup a + sup b gives its sign (text smaller) without computation, and the per-row ratios (0.92 to 1.00) are
  of the right size. Confirmed.
- **(ii), the face.** Σ₁(t, v*) = {τ₁ = t, τ₂ ≤ v*} ∩ D̄ is the segment u = t − κ′(v − ½), v from ½ (or from where
  u = −10) to v(1 − κκ′) = v* − κ(t + 10) − κκ′/2, about 3.41 at t = −2: slanted and shorter than the evaluator's
  column u = t, v ∈ [½, 7/2]. With the evaluator's weight φ(u, v) and Φ_o nondecreasing, the slant lowers the weight at
  the top of the face (u < t), so the text is smaller: −0.005 to −0.031 in D_A and −0.30 to −0.75 on S_F in D*, where
  a_o near u* is 100 to 160. The geometry and the sign check out; the sizes are what the re-run reproduces.
- **(ii), the quadrature and the strip.** The evaluator's trapezoid over its 24 rows stops at the last row −2.0228, so it
  omits [−2.0228, −2], where the weight is largest; the text's integral runs to u* = −2. In D_A this part is positive
  (+0.014 on Σ₁, +0.017 to +0.034 on S_M) and is what makes the text's S_M larger at (1, D_A). In the stub the strip is
  the clamped last row (§4, (c)), so its size is itself a float reading; a proved provider will put its own value there.
- **(iii)** τ₁ = u + κ′(v − ½) ≥ u and τ₂ = v + κ(u + 10) ≥ v on D̄, and the rates are nonnegative (checked at load,
  `rates_nonneg` True in my runs), so φ(τ₁, τ₂) ≥ φ(u, v) at every point and the column is ≥ 0. On Σ₁(t, v*), τ₁ = t
  exactly, so the text's weight gives back the slant's loss in (ii); in D* they nearly cancel. S_M's w_t is φ(t, v*) in
  both readings, so (iii) is 0 there. Confirmed.
- **(iv)** is ≥ 0 on every leaf, as it must be, against a quadrature error ≤ 9·10⁻⁵.

**What follows for the pins (M1).** The closing binds in D_A: the record's 𝔰_* column ((lclose − leps_s)/ln 10,
levelM_dz.py 2571–2573, stored at 2590) is −0.0111 at (1, D_A) and −0.0092 at (2, D_A), so ε is set by lclose = log(0.1/K_c) −
log(S_F + S_M), with S_F the record's leaf less log₁₀(8√2) (stored with it at 2591), and f and ϱ both follow it (f = sp·ε/conv_s;
ϱ by rt1 = (1 − sp)ε/(c_r·cvr + eMc·η₀), 2584–2586, the row's binding term in all four cases). In D* it does not bind (𝔰_* +0.716
and +1.000), so the record's overstatement there changes nothing. Holding the text's integrals of the stub in place
of the record's (calc/pinfinal.py):

| case | log₁₀(S_F + S_M), Ttau − E | at the bound (K = 800 S_F, 200 S_M) | 𝒮₀[s₄], weight 1, limit − E | need of f moves | need of ϱ moves (𝒮₀ / 𝒮) | printed target / need |
|---|---|---|---|---|---|---|
@@PIN_TABLE@@

@@PIN_AFTER@@
