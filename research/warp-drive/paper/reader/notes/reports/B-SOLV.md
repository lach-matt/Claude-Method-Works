# B-SOLV: the compiled solver for the approximant, the double-double pilot, and the quad-double production

Report only. Code and small validation files are in `research/warp-drive/paper/reader/solver/` (README there); large
outputs in `scratchpad/bsolv/`. Nothing in chapters/, crosswalk/, proofs/, notes/ or PAPER.md was edited; nothing was
committed; nothing under method/, drive/, extracted/ or recovered/ was read. The record's solver
(docket68/n1star/dnsolve5.py) and runs (G0/G0b's `scratchpad/g0/runs/`) were used read-only as the reference.
Labels: **computed** (floating point unless said otherwise), **certified** (ball arithmetic, a bound), **deduced**.

## 0. Status in one paragraph

A compiled characteristic solver (C++, OpenMP, double-double, quad-double by `-DUSE_QD`) for the axis-regular
evolution system is built and validated. The double-double pilot (seed 2, D_A, P-APPC's layout) ran in 66 min of
cell time on 4 cores; its unquantized approximant has residual **max 8.3e-26, median 8.5e-28** (curvature units,
1960 points incl. the axes, dd evaluation), and its printed tables reach **max 1.3e-22–2.0e-22** at per-element quanta
p = 32–34 / 32–33 (2,823 / 2,505 pages) and **1.8e-19** at p = 30 (1,932 pages) — the level-4 target 10^−20.9 of
G0c is met at the sample points by 1.8–2 decades (computed). The certification pipeline was restructured for blocks
of 10⁶ integers (FLINT integer matrices) and reproduces N-APP1's stand-in bound exactly. **Certified** from the printed
integers of the pilot's p = 30 tables: on the whole use region of every element the residual is **≤ 1.0e-15**
(10^−15.0; per element 5.5e-16, 1.0e-15, 1.5e-16, 9.9e-16), the elements' own residuals being 6e-19–2.5e-17 and the
**overlap correction** the rest — G0b's level-3 target 10^−14.6 is met at level 0, P-APPC's tabled f = 10^−16.6 and
G0c's level-4 target are not; the derivative orders (to 4) are certified but far above every target, limited by the
E_α tails (N) and by the overlaps, which scale with the quantum (§5). Double-double tables cannot be printed finer
than p ≈ 30–31 and still certify (§7.2), so **level 4 needs the quad-double tables**, at p ≈ 40 by the scaling of the
overlap term (deduced). Three structural findings bear on P-APPC (§7): the box extensions into the side quadrants,
the double-double noise floor against the certificate, and the blend's derivatives at order K. Seed 1 on D_A is
running in quad-double (production, checkpointed; ≈ 9–10 h under the present load, ≈ 6–7 h alone);
seed 2 on D* is configured, not run (projected ≈ 14 h qd); seed 1 on D* was not run, as instructed.
**Targets moved after the last brief:** notes/reports/G0d.md and G0e.md (dated today) put level 4 at f ≈ 10^−39.7
(seed 2, D_A), 10^−40.9 (seed 1, D_A), 10^−49.1 (seed 2, D*); the qd runs as configured (M = 92–100, p 16/24) are
sized for G0c's 10^−20.9–10^−25.4 and resolve ≈ 1e-28–1e-34 in x; G0e's figures would need M ≈ 120–180 and higher
p_v (deduced from the measured rates, §2(b)). I have not changed the runs for it.

## 1. What was built (solver/, see its README)

- `derive.py`, `gen.py`, `gen_res.py`: from P-APPC's axis-regular components (regform.py, verified identical to
  chapter 87's formula by N-APP1), the evolution system E1 = (f_11 − f_xx)/(1 + x), E2 = (f_22 − f_xx)/(1 − x),
  E3 = f_xx, E4 = f_ln for (R, m, n, W)_uv and E5 = f_lx/√w for s_vv, with exact polynomial divisions by 1 ± x.
  **The target matrix has determinant −1/(Ω⁸R)** (nondegenerate at the axes, solved explicitly: m_uv = −Ω²r₁,
  n_uv = −Ω²r₂, R_uv = R(S_uv − Ω²r₃), W_uv = Ω²r₄ − 3R_uv/(2R)); E5 contains no u-derivative (a transport of s
  along each outgoing cone). Generated C++ templates: 948 multiplications (RHS), 2,096 (the eight residual
  components). (computed, exact sympy)
- `dd.h`, `qd.h`, `real.h`: double-double (≈ 32 digits) and quad-double (≈ 64 digits; Hida–Li–Bailey accurate
  addition and multiplication), with exp, log, expm1, log1p, sin/cos, sinh/cosh, asinh, sqrt; checked against
  mpmath to 1e-32 and 1e-64. `diff.h`: difference arithmetic about a reference state.
- `solver.cpp`: characteristic cell marching. Chebyshev–Lobatto in x (axes included), a tensor grid of cells in
  (ξ, v) with Lobatto nodes of degrees p_ξ, p_v; unknown G = (F − F_seed)/(v − ½)⁴ in every cell; the cells next to
  N₀ use Radau nodes excluding v = ½ and the exact operators q ↦ ε⁻⁴∫₀^ε t³q, φ ↦ ε⁻⁴∫₀^ε(ε − t)t²φ, so **G is
  produced directly near N₀**; the right-hand sides in difference arithmetic about the seed (relative accuracy
  in the perturbation, not in R ≈ 10); **defect correction**: residual in dd/qd, correction by Picard sweeps in
  double (difference arithmetic about the current state), 3–4 outer steps in dd, 5–6 in qd (the first three in dd);
  N₁ data (m, n of eq:cone-data, W = W_seed, R by Raychaudhuri, s by its own transport), N₀ the seed, and the
  analytic continuation into all four quadrants around (−10, ½) for the boxes that extend beyond the region;
  OpenMP within cells; checkpoints every `ckpt_minutes` (default 20) at column ends, resume by rerunning.
  The implicit angular treatment was not needed: with defect correction the inner Picard sweeps in double cost
  ≈ 10 % of a qd cell; the cost is the working-precision residual (§6).
- `jets.cpp`: the jets on N₀⁺ by the transport hierarchy (Taylor arithmetic through the same equations; s_k
  algebraic in lower orders, a_k by the linear transport with the seed's coefficients, initial values the data's
  Taylor coefficients at (−10, ½)) — independent of the cells. (On the seed the coefficient of F_vx vanishes, so
  the transport is pointwise in x, as N-APP1 read off.)
- `coef.cpp` (element-node values → Chebyshev coefficients), `tables.py` (P-APPC's printed blocks with line checks
  and block sums, read back and verified; page counts), `evalres.cpp` (the residual of a printed or unquantized
  approximant at sample points, partition of unity included, dd or qd), `post.py`, `rates.py`, `jetcheck.py`,
  `cert3.py` (P-APPC prop:appc-element-bound from the printed integers, FLINT integer matrices for the exact
  re-expansions, slab-wise ball arithmetic; reproduces N-APP1's stand-in bound 5.889e-4 for element (2,2) in 2.4 min
  against 6.5), `overlapK.py` (prop:appc-overlap for derivative orders ≤ K with (K + 2)-jets: derivative-majorant
  arithmetic, exact strip coefficients of the difference polynomials, the seed's derivatives by bivariate Taylor
  arithmetic in balls; at K = 0 it reproduces N-APP1's overlap.py within a factor 3–10, being more conservative),
  `overlap2.py`/`cert2.py` (N-APP1's procedures with one quantum per block; reproduce N-APP1 exactly); `certsum.py`
  sums an element's certificate B = own + Λ per derivative order).

## 2. Validation

**(a) Against the record (computed; `validation/record_s2A.txt`).** The pilot against the Richardson combination
(4F₅₂₈ − F₂₆₄)/3 of dnsolve5.py at M = 16, by u-bands over D_A (60 random points each, all x-nodes):

| u-band | R | m | n | W | s | record's own |F₅₂₈ − F₂₆₄| (m) |
|---|---|---|---|---|---|---|
| [−10, −8] | 3.6e-7 | 5.6e-7 | 9.6e-7 | 2.4e-7 | 1.4e-8 | 7.1e-8 |
| [−8, −6] | 3.1e-8 | 9.0e-8 | 4.0e-8 | 6.1e-8 | 9.1e-9 | 2.8e-7 |
| [−6, −4] | 3.4e-8 | 1.1e-7 | 1.3e-7 | 1.2e-7 | 1.6e-8 | 8.7e-7 |
| [−4, −3] | 8.5e-8 | 2.1e-7 | 2.5e-7 | 1.9e-7 | 2.2e-8 | 5.7e-6 |
| [−3, −2] | 1.9e-7 | 4.5e-7 | 4.6e-7 | 2.7e-7 | 6.9e-8 | 1.6e-5 |

Within the record's discretization error except in the first band, where the record's M = 16 angular truncation
(not in its 528/264 estimate) is the larger (the M = 24 run agrees with the solver to 8e-7 there). A first
comparison showed a v-independent R offset of 5e-5: an artefact of cubic interpolation of the record in ξ, removed
by subtracting the interpolant at v = ½.

**(b) Convergence (computed; `validation/convergence.txt`, `validation/rates_s2A.txt`).**
- Degree (first three columns, u ∈ [−10, −8.9], 30 × 30 cells): p_ξ/p_v 10/12 → 12/16 lowers the error from 4e-16 to
  1.3e-22 (relative, R): ≈ 30× per unit of p_v. Cell size at p_v = 16: 30 → 45 rows lowers it by 1300 ≈ 1.5^17.7,
  i.e. h^(p+1). The pilot (16/24) is beyond the dd floor in the cells.
- Angle: M = 40 → 56 → 80: 1e-15 → 1e-21 → ≈ 1e-30 (relative), ρ_x = 2.37 (the data's bound is 1 + √2 = 2.414).
- Element coefficients (geometric fits over 25–30 decades; S-APP's in brackets, its 2 × 2 equal-split layout):

| element | ρ_t | ρ_σ | ρ_x |
|---|---|---|---|
| (1,1) | 5.4–6.4 (9–21) | 2.9–3.0 (2.4–4.1) | 2.0–2.1 (2.4–2.8) |
| (1,2) | 3.7–4.1 (5–21) | 3.0 (2.5–4.1) | 2.0–2.2 (2.4–2.8) |
| (2,1) | 5.4–6.6 (8–21) | 2.1–2.7 (2.4–3.5) | 1.7 (2.4–3.7) |
| (2,2) | 4.5–5.2 (5–20) | 2.7–2.8 (2.5–3.6) | 2.3–2.4 (2.3–3.2) |

  ρ_σ is within S-APP's ±30 % except element (2,1) (m −38 %); ρ_t and ρ_x are 20–50 % slower than S-APP's. S-APP's
  x-rates above 2.414 cannot persist (they were fitted over 10 decades of M = 24 runs); the elements (2,1) and
  (1,1) are slowed by their box extensions below v = ½ (§7.1). S-APP's risk 1 (slower decay → more pages) is
  realised: §4.
- The qd solver at the pilot's resolution agrees with the dd pilot to ≈ 1e-28 relative (m, n) on the first column:
  the dd pilot's own accuracy.

**(c) The axis-regular residual at test points (computed, dd; `validation/residual_s2A.txt`).** max_ab |f̃_ab|,
1960 points (7 × 7 per element use box, 6 random x plus x = ±1, ±0.999):

| approximant | max | median | worst element |
|---|---|---|---|
| unquantized (solver's coefficients) | 8.3e-26 | 8.5e-28 | (2,2), at (u, v, x) = (−2, 3.5, −1), f_nn |
| printed, p = 30 | 1.8e-19 | 5.2e-23 | (1,2) |
| printed, p = 32, 33, 31, 32 | 2.0e-22 | 6.3e-25 | (1,2) |
| printed, p = 32, 34, 32, 33 | 1.3e-22 | 1.1e-25 | (1,1), (1,2) |
| printed, p = 27 / 29 / 31 | 1.4e-16 / 8.1e-19 / 1.5e-20 | | (1,2) |

  The printed residual is ≈ 1e11 × quantum in max and 1e7 × in median (N-APP1 measured 9 decades on its stand-in).

**The jets on N₀⁺ (computed; `validation/jets_s2A.txt`).** The pilot's approximant carries the development's
v-jets through G (κ = 4). Against the transport hierarchy (45-digit comparison, interior of the ξ-elements):
order 4: ≤ 5e-28 (m), 1.5e-29 (n), ~1e-31 for R, W, s (whose order-4 jets vanish, as does R's order-5 jet: the
hierarchy gives 0 there); order 5: ≤ 1e-25 (m), 6e-27 (n); order 6: ≤ 9e-24; order 7: ≤ 1.5e-21. So for level 4
(orders 4–5) the carried jets agree with the transport to ≤ 1e-25 — the size of the jets' error that stands beside
δ_w (computed; not an enclosure, §5);
level 6 (orders 4–7) to ≤ 2e-21. The hierarchy itself agrees with the solver's first-row cells to the same level.
A reference part with κ = N + 2 (separate jet tables and G_κ = (F − F_ref)/(v − ½)^κ) is ill-conditioned near N₀
unless G_κ is produced in the first-row cells against the hierarchy's jets; in qd that is feasible (the
inconsistency of the hierarchy's jets is ~1e-60), in dd it is not; not built.

## 3. Runs

| case | precision | resolution | cells | time (4 cores) | status |
|---|---|---|---|---|---|
| seed 2, D_A (pilot) | dd | M = 80, p 16/24, 30 × 30 (+ Q2–Q4 31) | 961 | 66 min cell time (≈ 2 min/column alone) | done |
| seed 1, D_A | qd | M = 92, p 16/24, 30 × 30 (+ 31), both layouts sampled | 961 | 5 of 30 Q1 columns in 103 min (load 9–10 on 4 cores) → ≈ 9–10 h under that load, 6–7 h alone | running (PID 22070), checkpoint every 20 min |
| seed 2, D* | qd | M = 100, p 16/24, 62 × 30 (+ 2 + 31 + 2) | ≈ 1,990 | ≈ 14 h projected | config written, not run |
| seed 2, D_A | qd | M = 92, p 16/24 | 961 | ≈ 7 h projected | config written, not run |
| seed 1, D* | — | — | — | — | not run, as instructed (§8) |

The dd seed 1 D_A and seed 2 D* runs of the original brief were replaced by the qd production (the coordinator's
update): the pilot validates the pipeline; the level-4 targets of G0c are beyond dd except seed 2 D_A.

**When seed 1 D_A finishes** (`s1A.log` ends with `DONE`; if the process is interrupted, rerun `../solver_qd s1A.cfg`
in `bsolv/s1A_qd/` and it resumes from `s1A.ckpt`; `$SOL` = research/warp-drive/paper/reader/solver):

    cd bsolv/s1A_qd && ../coef_qd s1A.elem s1A.coef                      # ≈ 30 min (8 elements, qd)
    python3 $SOL/tables.py s1A s1A.coef tab_P P P P P P                 # or e<p11>/<p12>/<p21>/<p22>
    EVALRES=../evalres_qd python3 $SOL/post.py s1A s1A.coef post "P,..." 7  # residual of the printed tables
    python3 $SOL/rates.py s1A s1A.coef <S-APP rates> rates.json; python3 $SOL/jetcheck.py ...
    cert3.py / overlapK.py / certsum.py as in §5 (ρ per element from `cert3.py --majorant`)

The qd path was checked on a one-column qd run as far as the tables' integers (the coefficient transform of a qd
`.elem`, 8 min for four elements under load; the four-part coefficients read and quantized exactly at p = 40); the
printing, read-back and certification code is precision-independent (Python integers). `tables.py` and the certification
print and certify P-APPC's layout (the `.elem`'s elements 1–4); layout B (elements 5–8, §7.1) is sampled but printing it
needs its boxes in `napp1/rep.py`'s layouts, i.e. a change of def:appc-layouts, which is the editors' decision.

## 4. Tables and page counts (pilot, P-APPC's layout, 79 lines × 121 characters)

| quanta (elements 11, 12, 21, 22) | entries | lines | pages | text size |
|---|---|---|---|---|
| 26, 26, 26, 26 (≈ level-3 target /10) | 1,062,231 | 83,095 | 1,052 | 9.8 MB |
| 27 uniform | 1,215,085 | 97,669 | 1,236 | 11.5 MB |
| 30 uniform (certifiable, §5) | 1,747,576 | 152,593 | 1,932 | 18.1 MB |
| 32, 33, 31, 32 (dd noise excluded) | 2,161,619 | 197,906 | 2,505 | 23.5 MB |
| 32, 34, 32, 33 (max 1.3e-22) | 2,478,499 | 223,023 | 2,823 | 26.5 MB |

Every block was printed and read back with all line checks and block sums verified. Against S-APP's 425 pages
(worst-case rule) at the level-3 target, the level-3 equivalent here is ≈ 1,050 pages: x-degree 80 everywhere
(slower x-decay than S-APP assumed), σ-degrees up to 144 in the elements whose boxes extend below v = ½, and rows
printed with interior zeros (fill ≈ 37 % of the box against S-APP's staircase 17.5 %). Above p ≈ 31 the dd noise
plateau is printed too (degrees 96 in t for m, n); qd tables at the same quanta would be smaller.
**Format**: at p ≳ 30 the block sums are ~p-digit integers and the line "S1 = …,  S2 = …,  S0 = …" exceeds 121
characters; `tables.py` sets them one per line (P-APPC sec:appc-format has them on one line).

## 5. Certification (pilot, p = 30 tables; level 0 and orders ≤ 4)

From the printed integers of the p = 30 tables (1,932 pages): `cert3.py` (prop:appc-element-bound, the element's own
residual on its use box, 192-bit balls), `overlapK.py` (prop:appc-overlap on every transition strip, derivative orders
≤ K = 4 with 6-jets, 256-bit balls; slivers of width < 1/1000 that lie outside U_ij dropped), `certsum.py` for the
sums. All **certified**; curvature units; derivatives in the element's (t, σ, x) as in eq:appc-certificate. Files:
`validation/cert_s2A_p30.txt`.

B_k = own + Λ, the largest over the multi-indices |α| = k and the eight components ab:

| element | N; ρ; M; nodes; time (1 core) | k = 0 | k = 1 | k = 2 | k = 3 | k = 4 |
|---|---|---|---|---|---|---|
| (1,1) | (68,152,205); (2.5,1.5,1.35); 3.9e5; 2.17M; 17 min | 6.4e-19 + 5.5e-16 | 7.8e-15 + 4.6e-13 | 1.1e-10 + 3.1e-10 | 9.5e-7 + 1.7e-7 | 6.0e-3 + 8.8e-5 |
| (1,2) | (85,144,173); (2,1.5,1.4); 7.7e5; 2.17M; 16 min | 2.5e-17 + 9.9e-16 | 3.1e-13 + 6.6e-13 | 3.2e-9 + 3.8e-10 | 2.0e-5 + 1.9e-7 | 8.8e-2 + 8.4e-5 |
| (2,1) | (88,151,182); (2,1.5,1.4); 1.0e6; 2.48M; 18 min | 1.8e-18 + 1.5e-16 | 2.2e-14 + 1.5e-13 | 2.5e-10 + 1.4e-10 | 1.7e-6 + 1.2e-7 | 8.4e-3 + 8.8e-5 |
| (2,2) | (72,141,194); (2.5,1.6,1.4); 2.6e8; 2.02M; 15 min | 3.6e-18 + 9.9e-16 | 8.1e-14 + 6.6e-13 | 1.1e-9 + 3.8e-10 | 8.2e-6 + 1.9e-7 | 4.6e-2 + 8.4e-5 |
| **whole use region, max** | | **1.0e-15** | 9.7e-13 | 3.5e-9 | 2.0e-5 | 8.8e-2 |

**Against the targets** (seed 2, D_A; the element targets f_ij = f e^(φ_ij/2) ≥ f, so comparing with f is safe):
- **Level 0**: 1.0e-15 = 10^−15.0 everywhere. G0b's level-3 target 10^−14.6: **met** (by 0.4 decade, at level 0).
  P-APPC sec:appc-outcomes' f = 10^−16.6: **not met** (1.6 decades over). G0c's level-4 10^−20.9: **not met**, and not
  reachable from these tables at all (their residual at the sample points is already 1.8e-19).
- **Derivatives**, weighted by μ^(k/2) as an indication only (the norm weights the Lie derivatives ℒ^I, combinations of
  these derivatives with f_ab and the fields' jets, pending:lem-tl5-f3-residual; (u, v)-derivatives differ from
  (t, σ)-derivatives by chart factors 0.2–1.8 per order): max over k ≤ 3 at μ = 1e-3, 3.6e-11 / 6.3e-10 / 5.8e-11 /
  2.7e-10 (elements 11, 12, 21, 22) against 10^−14.6, **not met by 5.4 decades**; max over k ≤ 4 at μ = 1e-4 (G0c's μ
  for seed 2, D_A), 6.1e-11 / 8.8e-10 / 8.5e-11 / 4.6e-10 against 10^−20.9, **not met by 11.8 decades**.

**What limits it** (computed from the same runs):
- **The own bounds are tail-dominated at every order.** The interpolant part Σ|c^(ab,α)| is 5e-20–4e-18 at k = 0 and
  1.7e-8–2.6e-7 at k = 4; the tails E_α are 4e-19–2e-17 and 6e-3–9e-2. E_α grows like N^(2|α|)ρ^(−N): with N → ∞ the
  own bounds would fall to the Σ|c| column (k = 4 weighted at μ = 1e-4: 1.7e-16–2.6e-15). For k = 4 at the Σ|c| level
  element (2,2) needs N ≈ (104, 202, 280) (≈ 6M nodes, ≈ 45 min; cert3 is linear in the nodes).
- **The overlaps are not tail-limited**, and with N → ∞ they bind: μ^(3/2)Λ₃ ≈ 6e-12 at μ = 1e-3. Λ is linear in
  the mismatch of neighbouring elements on the strips, and that mismatch is the tables' own truncation: on the dominant
  strip of (2,2), sup|G_12 − G_22| = 2e-28 at p = 30 (≈ 200 quanta, ~10⁶ dropped or rounded coefficients), carried
  mostly by the high x-modes (sup |∂_x²| = 3.9e-22, sup |∂_x⁴| = 2.3e-16; computed, §7.3). **Λ falls with the quantum**:
  at p ≈ 40, Λ₀ ≈ 1e-25 and μ²Λ₄ ≈ 1e-22 (μ = 1e-4), below a tenth of G0c's target (deduced, linear scaling, if
  the qd tables' mismatch is set by their quantum as the dd tables' is). Seed 2 D_A at p ≈ 40: ≈ 4,400 pages
  (the pilot's 1,932 at p = 30 plus ≈ 250 per decade; deduced).
- **Double-double forbids p ≈ 40**: the dd coefficients plateau at ≈ 1e-33 and tables printed at p > 31 make the
  majorant M explode (§7.2). The qd production's tables are the ones to certify for level 4.

**The jets of the printed tables** (computed, 45 digits; `validation/jets_s2A.txt`): the p = 30 tables carry the
v-jets on N₀⁺ against the transport hierarchy to ≤ 3.1e-28 at order 4 (m; R and W, whose exact order-4 jets vanish,
1.2e-28 and 1.9e-28 — the quantization, against 2e-31 unquantized), ≤ 5.6e-26 at order 5, ≤ 3.1e-24 at order 6,
≤ 4.4e-22 at order 7. These are differences of floating evaluations, not enclosures; a certified enclosure (the
hierarchy in ball arithmetic beside cert3) is not built.

**Cost**: 15–18 min per element at 2.0–2.5M nodes on one core (four elements 66 min), 1–2 min per strip for the
overlaps (all strips of an element ≈ 4–5 min).

## 6. Costs

- dd pilot: 961 cells, 3,974 s of cell time; per cell ≈ 4 s (34k nodes): 4 outer residuals (≈ 0.4 s each) and
  ≈ 90 inner double sweeps (≈ 30 ms each).
- qd at M = 92, p 18/26: the qd residual ≈ 8 s per evaluation on 4 threads (47.7k nodes: ≈ 500 µs per node in
  difference arithmetic, ≈ 30 % in the x-derivative products); inner sweeps ≈ 1 s per outer step. With the first
  three outer steps in dd and the stop at 1e-39: ≈ 20–28 s per cell alone. **Measured in production** (seed 1, D_A,
  M = 92, p 16/24, element nodes 112 × 160 × 93 for eight elements): columns of 30 cells in 826, 1,579, 1,355 and 908 s
  (28–53 s per cell) with the machine's load average at 9–10 on 4 cores (other agents' jobs and the certification);
  the outer iteration settles at updates ≈ 1e-40 (relative), the cells that stop there against tol 1e-44 are logged.
- Projections: seed 2 or seed 1 on D_A ≈ 6–7 h; seed 2 on D* ≈ 13–14 h (twice the columns); seed 1 on D* at
  M ≈ 160–190 (its x-rate 1.6–1.9 near u*) ≈ 3–5 × seed 2 D*, ≈ 40–70 h on 4 cores in qd.
- Certification (cert3, python-flint, one core): measured 15–18 min per element at 2.0–2.5M nodes (the pilot's
  p = 30 tables, §5); linear in the nodes. Level 4 at the qd targets: ≈ 6M nodes per element (≈ 45 min) if the qd
  coefficients decay as the pilot's (larger ρ, fewer nodes, if they decay faster). Overlaps (overlapK): 1–2 min per
  strip, ≈ 4–5 min per element.

## 7. Findings that bear on P-APPC and S-APP

1. **The side-quadrant extensions.** def:appc-layouts lets the boxes of the elements (1, ·) extend to u ≈ −10.6 and
   those of (·, 1) to v = 0.4145. There the polynomial must represent the analytic continuation of the solution into
   the quadrants {u < −10, v > ½} and {u > −10, v < ½} of the characteristic problem, where the Riemann function of
   an angular mode l is I₀(2l√|ΔuΔv|) rather than J₀ (deduced): angular structure grows like e^(2l√|ΔuΔv|).
   Measured (m): ρ_x = 2.24 at (−10.59, 1), 1.73 at (−10.59, 3.58); 1.99 at (−5, 0.4145), 1.75 at (−3, 0.4145),
   **1.52 at (−1.94, 0.4145) with |c₈₀| = 1e-20**, against |c₈₀| ≤ 1e-31 throughout the region itself. For seed 2 D*
   (u to −1.09 and −11.26) it is worse. Resolving the continuation needs M ≈ 160–170 for those elements and raises
   their σ-degrees (144 in the pilot); boxes that start at u = −10 and v = ½ (no inner nine tenths on those two
   edges; the endpoint Markov factor there instead of the interior Bernstein factor) remove the problem. The qd
   runs sample both layouts ("layout B": ξ from −9.105, v from ½ at those edges) so either can be printed.
2. **Double-double noise and Method B.** The dd coefficients plateau at ≈ 1e-33 (absolute). Printed with quanta
   below it, the noise sits at high degree in two directions at once and the polyellipse majorant explodes
   (10¹⁰ in the weighted sums at ρ = (2, 1.6, 1.6)); certifiable dd tables need p ≤ 30–31, i.e. a residual
   ≈ 1e-19 (pilot): enough for level 3, not for level 4. This is N-APP1's §9.2 in numbers.
3. **The overlaps at order K.** prop:appc-overlap multiplies the mismatch of neighbouring elements on the strips by
   the partition's derivatives up to order K + 2 (φ₆/(2d)⁶ ≈ 4e12 in ξ, 4e13 in v). With the mismatch bounded by
   coefficient sums of the exact difference polynomial (≈ 7e-25 in F at p = 30), the certified Λ is ≈ 1e-15 at level 0
   and ≈ 1e-4 at order 4 (all four elements, §5) — above the elements' own residuals by 1–3 decades at level 0.
   **Measured lever** (computed: the exact strip coefficients of G_12 − G_22 at 256 bits, evaluated on a 63 × 63 × 161
   grid of the dominant strip of (2,2), all five fields): the coefficient sums exceed the sup of the difference by
   ×39–44 for the values, ×24–43 for first and second t- and σ-derivatives, but only **×5–8 for the first and second
   x-derivatives and ×4–6 at ∂_x⁴**,
   which carry Λ at the orders that bind. A certified sup by interpolation at nodes pays a Lebesgue constant (≈ 74 for
   the tensor grid at these degrees, more for derivatives), which cancels that gain: sharper bounds of the difference
   polynomial are not the lever. The lever that works is **the quantum**: the mismatch is the tables' truncation (≈ 200
   quanta), and Λ is linear in it. Wider transitions d (Λ_k ∝ d^(−k−2) at the top orders) and the μ^(|I|/2) weights of
   the level-K norm are the others.
4. **Page counts**: ≈ 2.5 × S-APP's at the level-3 equivalent (§4); x needs 80+ modes everywhere.
5. **Header format** at p ≳ 30 (§4).

## 8. What remains for seed 1 on D*

Not run (decision pending). G0c puts its level-4 target at f ≈ 10^−29.0, at the end of qd's reach; G0e (today) at
10^−52.2, beyond it. On the solver side, at G0c's target (deduced from the measured rates and costs):
- qd, M ≈ 160–190 (x-rate 1.6–1.9 near u*), 61 × 30 cells or smaller (the inner Picard's stiffness grows with M²:
  ≈ 1.5× the sweeps), p 16/24 or 18/26; layout B (§7.1), since P-APPC's side-quadrant boxes reach u ≈ −10.83 and
  −1.09 where the continuation is worst; ≈ 40–70 h on 4 cores without other load (≈ 1.5× that under the present
  load), checkpointed and resumable as the other runs.
- Tables at p ≈ 40–45 (the overlap term falls linearly with the quantum, §5): ≈ 15,000–20,000 pages (deduced,
  rough: S-APP's ratio 1,740/425 = 4.1 to seed 2 D_A at level 3, applied to the pilot's 1,932 pages at p = 30 and its
  ≈ 250 pages per decade of quantum).
- Certification at f ≈ 1e-30 with Method B: N ≈ 200–300 per direction (10⁷ nodes per element, ≈ 1.5–2 h per element
  in cert3) unless the qd coefficients decay fast enough to allow larger ρ.
- The jets on N₀⁺ to order 5 (level 4): the hierarchy in qd is consistent to ~1e-60; the carried jets of a qd run
  are measured against it with `jetcheck.py`.

## 9. Files

Code and small files: `research/warp-drive/paper/reader/solver/` (README.md; derive/gen/gen_res, rhs_gen.h,
res_gen.h, dd.h, qd.h, real.h, diff.h, solver.cpp, jets.cpp, coef.cpp, evalres.cpp, consts.py, mkcfg.py, bsio.py,
approx.py, tables.py, post.py, rates.py, jetcheck.py, cert2.py, cert3.py, overlap2.py, overlapK.py, certsum.py,
seedtower.py, regform.py; napp1/ = N-APP1's rep, cert, majorant, overlap, regform copied unchanged so that the
directory is self-contained; validation/*.txt, among them cert_s2A_p30.txt).

Large outputs (scratchpad `bsolv/`; sizes):

| path (under scratchpad/bsolv/) | size | content |
|---|---|---|
| s2A_dd/s2A_merged.elem | 365 MB | pilot: G at the element boxes' Lobatto nodes (96 × 144 × 80), all four elements, dd |
| s2A_dd/s2A.coef | 365 MB | pilot: Chebyshev coefficients (dd), the source of every table |
| s2A_dd/s2A.ckpt | 395 MB | pilot: final checkpoint (resume state; not needed any more) |
| s2A_dd/s2A.elem | 365 MB | pilot as run (one node line per element of row 1 unfilled; superseded by _merged) |
| s2A_dd/s2A.jets, s2A_hier.bin | 31 MB, 21 MB | jets on N₀⁺: from the cells, and from the transport hierarchy |
| s2A_dd/tab_{26,27,30,n,e}_tables.txt | 10, 12, 18, 23, 27 MB | the printed tables (quanta of §4) |
| s2A_dd/tab_*_z.pkl, tab_*.json | 8–29 MB, 4 kB | the integers (for the certification) and the block statistics |
| s2A_dd/cert/, lever/ | 0.2 MB | certification logs and JSON (cert3, overlapK, certsum; copied to validation/) |
| s1A_qd/ | 2.1 GB now (≈ 5.4 GB at the end: .ckpt and .elem of 8 elements, qd) | seed 1 D_A production, running |
| conv/, qcheck/ | 245 MB, 0.7 GB | convergence study and the qd/dd consistency check (both can go) |
| s2A_qd/, s2D_qd/ | configs | ready to run (`../solver_qd s2D.cfg`) |

## 10. Continuation: the quad-double references after G0f/G0g (tables replaced by a rule)

**Instructions in force.** The printed tables are eliminated: each seed's approximant will be the exact output of a
deterministic rule (S-RULE designs it). The qd runs are reference solutions, to validate the rule and size its
parameters. Level-4 targets after the fourth sharpening (G0g): ϱ ≈ 1e-32.4 (seed 1 D_A), 1e-30.9 (seed 2 D_A),
1e-39.6 (seed 1 D*), 1e-36.9 (seed 2 D*); f = 1e-30.2, −28.5, −36.9, −33.4. Resolution aimed at one decade below ϱ.
Seed 2 D* held until S-RULE reports; seed 1 D* not run (cost below).

**Measurements behind the sizing (computed).**
- *x, seed 1, in qd*: from the stopped M = 92 run's checkpoint (`ana/ckptspec.py`, 80-digit transform of the four-part
  values), u ∈ [−10, −6.7]: the x-spectrum decays geometrically from 2e-2 to 8e-37 at k = 88 (m; n, s alike),
  ρ_x ≈ 2.3–2.5, with no slower tail down to qd depth. Near u = −2 the design value is S-APP's lower figure 2.2.
- *(ξ, v), seed 1, in dd* (`pconv/`, first three columns, M = 40, element-node differences): p 10/12 → 12/16 → 14/20:
  9.9e-18, 2.6e-23, 3.3e-26 (relative to max|G|); 14/20 against 18/20 and against 16/24 both 3.3e-26, and 14/20 against
  14/28 2.3e-28: the error is **ξ-limited**, ≈ 1.25 decades per degree of p_ξ at Δξ = 0.075; the v-error is ≤ 2e-28 at
  p_v = 20 (dd's accumulated floor ≈ 1e-28 stops the measurement there).
- *(ξ, v), seed 2, the same test*: 3.8e-16, 1.4e-22, 1.8e-26 at 10/12, 12/16, 14/20; 14/20 against 18/20 1.8e-26
  (ξ-limited, as seed 1), against 14/28 4.5e-28 (v ≤ the dd floor at p_v = 20). Both seeds need ≈ 1.25 decades per
  degree of p_ξ at Δξ = 0.075 in the first columns, where the ξ-cells are widest in u.
- *Seed 2 D\* when released* (sized as seed 1 D_A, one decade below ϱ = 1e-36.9, G ≈ 1e-47.5 relative): M ≈ 132
  (ρ_x ≥ 2.3, S-APP), p ≈ 32/34, ≈ 1,980 cells of ≈ 154k nodes, ≈ 310 CPU-s per cell, ≈ 170 CPU-hours (≈ 2 days on four
  free cores; 4–8 days at the load of 2026-11-27).
- *Residual against solution level*: the pilot's unquantized residual (8.3e-26, at the axis) is ≈ 1e7 × its top
  x-mode level; each derivative of the residual adds ≈ k_top for the rotation fields (≈ 600 per order in the
  (t, σ, x)-bounds of the certificate, §5). The run is sized for G at ≈ 1e-43 relative, between the reading "level-0
  residual one decade below ϱ" (1e-39 would do) and "C³ residual one decade below ϱ" (1e-46); the residual it reaches
  is measured at the end.

**Code: the incremental residual (`incref`, qd builds, default on).** After the single qd residual at the dd floor
(relative 2.5e-29), the later outer residuals are r(G) = r(G_ref) + I[Ψ(G) − Ψ(G_ref)] − (G − G_ref), the bracket in dd
difference arithmetic about the qd reference jets (a common rounding offset of the reference cancels to first order in
G − G_ref ~ 1e-29). Checked (`inctest/`, M = 48, p 12/16, one column of six cells): identical outer histories (1.47e-43
at the same step), solutions equal to 3.5e-57 relative, 64 s against 116 s for the column; its own floor ≈ 1e-57 (qd's
1e-63). A full-qd timing at M = 152, p 22/35 (127k nodes per cell): 673 and 583 s per cell under load 9–10, 1,077 CPU-s
for two cells with setup; the four qd residuals were 66 % of the cell, so `incref` replaces three of them by dd-cost
evaluations (≈ 1/15 each).

**Seed 1 D_A, running** (PID 11454 from 20:49 UTC, `scratchpad/bsolv/s1A_r/`): M = 124, p 28/30, 30 × 30 cells and the
side quadrants (961), P-APPC's layout A sampled at 104 × 152 (layout B dropped), tol 1e-50, floor 1e-47 (G to
≈ 1e-47 relative in each cell's iteration), checkpoint every 20 min; resume by rerunning `../solver_qd s1A.cfg` there.

**Seed 1 D\*, reference at ϱ ≈ 1e-40.6 (estimate, not run).** M ≈ 250 (ρ_x ≈ 1.6 near (u*, v ≥ 2), S-APP's M = 24
figure, to be confirmed), p ≈ 33/36, ≈ 1,920 cells of ≈ 317k nodes, ≈ 800 CPU-s per cell, ≈ 430 CPU-hours: ≈ 4.5–5 days
on the four cores alone, 2–3 weeks at the load of 2026-11-27; ≈ 5 GB for each of element file, checkpoint and
coefficients.

**Measured cost (columns 1–5).** 150 cells in 12,697 s of cell time; 28,839 CPU-s at 4 h elapsed, ≈ 190 CPU-s per cell
(112k nodes: ≈ 1.7 ms of CPU per node per cell, to relative updates < 1e-47), every cell at the floor (worst 9.9e-48).
Wall time per column 2,735–3,613 s at load 6–9, 1,362–1,706 s at load 3.5–4.

**For S-RULE: the column-15 line** (`scratchpad/irule/qdref/`, README there). `grab15.sh` copies the checkpoint written
after Q1 column 15 (read-only, md5 recorded) and extracts with `solver/ckptline.py` the state on ξ₁₅ = −7.9734899343…
(u₁₅ = −3.9029705394…): G of R, m, n, W at the 30 rows' 31 v-nodes and the 125 x-nodes, four doubles per value.

## 11. The finished seed 1 D_A reference, and B₃/q certified on its tables (P-APPC2, computational-appc-parameters)

**The run.** DONE 19:14 UTC 2026-11-28: 961 cells, 75,634 s of cell time (≈ 190 CPU-s per cell), every cell at the outer
floor 1e-47 (worst last update ≤ 9.9e-48; four inner growth stops, all recovered). `s1A.coef` checked sound.
**Residual of the unquantized reference** (computed, qd, 1,960 points incl. the axes): max 4.0e-36, median 1.1e-39;
≤ 3.5e-38 for u < −3, rising to 4e-36 at u = −2 (x-truncation at M = 124 where the x-rate falls to ≈ 2.1).
**Rule cell (0,0) against the reference** (computed: S-RULE's production-parameter cell (0,0), `irule/PROD/seg_00`,
against the reference's element (1,1) series in 256-bit balls, 45 nodes incl. both axes): max |difference| R 9.1e-47,
m 3.2e-51, n 8.5e-51, W 1.5e-48, s 5.1e-51 (worst at the top right node on the axis x = −1). No segment-0 hand-off of the
rule exists yet, so the comparison with `qdref/line15.npz` was not possible.

**B₃/q, certified at p = 37** (tables `s1A_r/tab/tab_37_z.pkl`, 5,195 pages' worth of integers; cert3 K = 3, 192-bit
balls, 3.5–6.0M nodes per element; overlapK K = 3, 256 bits; `s1A_r/cert/certsum37.out`):

| element | own B₃ (Σ|c| + tail) | overlap Λ₃ | B₃ | B₃/q | B₀/q |
|---|---|---|---|---|---|
| (1,1) | 2.95e-14 (5.2e-16 + 2.9e-14) | 1.96e-12 | 1.99e-12 | 2.0e25 | 4.5e15 |
| (1,2) | 2.94e-14 (1.7e-15 + 2.8e-14) | 3.91e-12 | 3.93e-12 | 3.9e25 | 2.6e16 |
| (2,1) | 3.05e-14 (5.7e-16 + 3.0e-14) | 1.96e-12 | 1.99e-12 | 2.0e25 | 3.0e15 |
| (2,2) | 2.43e-14 (3.4e-16 + 2.4e-14) | 3.91e-12 | 3.93e-12 | 3.9e25 | 2.6e16 |

Overlap-dominated at every order (the own bounds are tail-dominated by design, N chosen for tail₃ ≲ 3e-14).

**The overlap term against the quantum** (overlapK, (2,2) and (1,1); max|dF| = the coefficient-sum bound of the
mismatch on the strip):

| p | 36 | 37 | 38 | 40 | 42 | 44 | 46 | 50 |
|---|---|---|---|---|---|---|---|---|
| ξ-strip (1,2)/(2,2): Λ₃/q | 2.5e25 | 3.9e25 | 5.95e25 | 1.3e26 | 2.35e26 | 3.86e26 | 5.4e26 | 9.1e26 |
| v-strip (2,1)/(2,2): Λ₃ | 7.4e-12 | 8.6e-13 | 9.6e-14 | 1.2e-15 | 1.5e-17 | 2.5e-19 | **1.66e-19** | **1.65e-19** |
| v-strip max|dF| | 1.2e-31 | 1.3e-32 | 1.4e-33 | 1.7e-35 | 2.0e-37 | 5.7e-39 | **4.0e-39** | **4.0e-39** |

- Through p = 44 every mismatch scales with q (rounding). From p ≈ 45 the v-strip between (2,1) and (2,2) stops: its
  mismatch is the reference's own, from element (2,1), whose σ-coefficients plateau at 2e-41 (σ-degrees 130–152;
  the other elements plateau at 1e-49 to 1e-51) and whose x-coefficient at k = 124 is 5e-30 (others 3e-39 to 2.5e-44):
  the box of (2,1) reaches v = 0.4145 at u up to −1.94, the side-quadrant continuation of §7.1. Its overlap floor is
  **Λ₃ ≈ 1.65e-19**, thirteen decades above ϱ_t = 10^−32.3, for any p ≥ 46.
- At p = 56 (the rule's provisional quantum) the interior ξ-strip (1,2)/(2,2) floors too: max|dF| 4.4e-44 (p = 50) →
  1.26e-48 (p = 56), a factor 3.5e4 for six decades instead of 1e6; **Λ₃ = 2.06e-28** (Λ₃/q = 2.1e28), from the σ-tails
  at 1e-49–1e-51 of the interior elements (the jumps of the cell solution's derivatives at cell boundaries, interpolated
  by the elements). The corner strip, which involves (2,1), is floored at Λ₃ ≈ 1e-27.

**What this means for P-APPC2's parameters (pending:computational-appc-parameters).**
1. B₃/q cannot fix p alone: B₃ ∝ q only while rounding dominates the mismatch between neighbouring elements on the
   transition strips; then the approximant's own mismatch sets a floor that no p removes.
2. At p = 56 this reference gives B₃ ≥ 2.1e-28 on the interior strip and 1.65e-19 on the strip next to element (2,1),
   against ϱ_t = 10^−32.3 = 5e-33: short by 4.6 and 13.5 decades.
3. The side-quadrant floor goes with layout A's boxes below v = ½ (and left of u = −10): layout B (boxes from v = ½,
   u = −10) is needed, i.e. a change of def:appc-layouts.
4. For B₃ ≤ ϱ_t the strip mismatch must reach max|dF| ≲ 3e-53 (Λ₃/max|dF| ≈ 1.6e20 measured): the quantum p ≳ 60 and
   element data consistent (smooth) to ≈ 1e-57 per coefficient, i.e. a cell solution resolved to ≈ 1e-55 in (ξ, v)
   (p_ξ ≈ 37 at Δξ = 0.075 by the measured 1.25 decades per degree; p_v by v's ≥ 1.4 decades per degree) and x-modes
   to ≈ 1e-58 at M ≈ 180 (ρ_x ≈ 2.1 near u = −2). Alternatively the certificate's overlap bound changes (it multiplies
   the mismatch by fifth x-derivative weights ≈ n^10/945 of the printed degree).

## 12. Against the current level-4 targets (interim: layout A; layout B and the p_ξ question pending on s1B_r)

**Targets** (notes/reports/G0t.md §G0t.5, thm:tl5-hfr4, "f/10; ϱ/10"; round 19 moves them up by ≈ 0.1, so these are
conservative): (1, D_A) ϱ_t = 10^−22.38 = 4.2e-23 (unweighted, orders ≤ 3), f = 10^−22.49 = 3.2e-23 (weighted by μ^(k/2),
orders ≤ 4, μ = 3e-6); (2, D*) 10^−26.10 / 10^−26.54 (μ 3e-6); (1, D*) 10^−29.17 / 10^−29.38 (μ 1e-6). §11's verdict was
measured against P-APPC2's stale 10^−32.3 (thm:tl5-hfv).

**Correction.** §11 item 3 said the reference sampled layout B's elements; the resized run did not (it sampled layout A
only, and its final checkpoint had been deleted). Layout B is being computed by a rerun (`s1B_r/`, below).

**1–2. The smallest p (layout A, certified overlaps; the binding target is ϱ).** The interior ξ-strip (1,2)/(2,2):

| p | 46 | 50 | 52 | 56 |
|---|---|---|---|---|
| Λ₃ | 5.4e-20 | 9.1e-24 | **1.16e-25** | 2.1e-28 (mismatch floored at ≈ 1e-48) |
| margin to ϱ_t = 4.2e-23 (decades) | −3.1 | 0.66 | **2.56** | 5.3 |

- The coordinator's arithmetic is right: 9.1e26 × 1e-50 = 9.1e-24 meets ϱ_t at p = 50, by 0.66 decades; the v-strip
  next to (2,1) (floor 1.65e-19 for every p ≥ 46) misses it by log₁₀(1.65e-19/4.2e-23) = 3.6 decades.
- **p = 52** is the smallest quantum with a margin of more than one decade after allowing a factor 10 for the passage
  from the (t, σ, x)-derivatives of the certificate to the Lie derivatives of ϱ (the chart factors alone are ≤ 1.56 per
  order at u = −2: ∂_u = ∂_t/(|u + 1| h_i), h_i = 0.64; ≤ 3.8 at order 3). At p = 52 the corner strip gives
  Λ₃ = 1.2e-27.
- **The element's own part at p = 52** (sized, not yet certified): the majorant is unchanged from p = 37 ((2,2):
  M = 1.85e11 at ρ = (2.5, 1.6, 1.4), 7.8e11 at (2.5, 1.6, 1.45)): it is set by the seed and the low degrees, not by the
  printed tail. Its tail₃ ≤ 1e-24 needs N ≈ (126, 256, 326), 10.5M nodes per element (≈ 2.5 h on a free core, ≈ 10 GB at
  the p = 37 runs' memory per node); the interpolant part at p = 52 is ≈ 1e-30 (it scales with the table's residual).
  So B₃ ≈ 1e-24 + 1.2e-25 at p = 52, margin ≈ 1.6 decades.

**4. The weighted order-≤ 4 certificate (certified overlaps at p = 52, (2,2)).** Λ₄ = 1.37e-22 on the interior ξ-strip,
1.5e-24 on the corner, 1.84e-16 on the v-strip next to (2,1). With μ = 3e-6 the weights are μ^(k/2) = 1, 1.7e-3, 3e-6,
5.2e-9, 9e-12: the weighted terms are μ²Λ₄ = 1.2e-33 (interior), 1.7e-27 (the A-layout floor strip), and the order-0 term
Λ₀ = 2.4e-35. All are ≥ 4 decades below f = 3.2e-23 (even the floor strip), and f_ij = f e^(φ_ij/2) ≥ f. **The weighted
target does not bind; ϱ does, by ≥ 6 decades in the comparison.** The own part at order 4 needs tail₄ ≤ 3e-12, which the
order-3 sizing above (N ≈ (126, 256, 326)) more than covers (5.8M nodes suffice; at that N the own order-4 tail is
≈ 1e-19, weighted 1e-30, deduced), so one cert3 run at K = 4 certifies both.

**3. Layout B (pending on s1B_r).** The rerun: PID 15912 from 01:59 UTC, `scratchpad/bsolv/s1B_r/`, nice 5, two threads;
M = 124, p 28/30, Q1 and the Q2 strip to ξ = −9.106; outer floor 1e-53 (s1A_r: 1e-47). ≈ 55 CPU-h, ETA about 08:00 UTC
2026-11-30 at the present share (1.3–1.9 cores). Layout B as certified: P-APPC's layout A except that the boxes of the
first ξ-elements start at ξ(−10) rounded down to 3 decimals (−9.105, u = −10.0002) and those of the first v-elements at
v = ½ (no part in u < −10 or v < ½); the partition (ξ cut −8.01 ± 0.055, v cut 2 ± 0.0375), the use intervals and all
other box ends unchanged. For printing and certification it is the case `s1AB` of the scratchpad copy
`scratchpad/bsolv/napp1B/rep.py` (layout(case) = layout A with those two ends moved). What def:appc-layouts would have to
say: "the box of each first element in ξ starts at ξ̂₀ rounded down to 1/1000, and the box of each first element in v
starts at 1/2; every other box end is the end of the use interval moved outward by one ninth of the use interval's
half-width, rounded outward to 1/1000 (ξ) and 1/10000 (v)". Early evidence will come at column 16 (≈ 16 h): element
(1,2)B is then complete in the checkpoint, and its t-tail (4.9e-48 at t-degree 80 in layout A, where its box reaches
u = −10.6) shows whether the left side-quadrant extension raises it.

**5. Parameters (interim).** For (1, D_A): **p = 52**, **layout B** (pending its certificate), p_ξ/p_v and M as the
reference (28/30, 124) or the rule's provisional values (26/39, 184) — the rule's p_ξ = 26 gives ≈ 3 decades less (ξ-)
accuracy than the reference by the measured 1.25 decades per degree, which matters only through the inter-element
floor (below) — margins ≈ 1.6 decades to ϱ_t and ≈ 7 to f (deduced: at the order-3 sizing the own order-4 tail is
≈ 1e-19, weighted 1e-30). Expected for the stricter cases (deduced from the (1, D_A)
measurements; seed 2's x-rate ≥ 2.3 is better): (2, D*) ϱ_t = 7.9e-27 needs Λ₃/q ≈ 1e27–2e28 × q ≤ 7.9e-28, p ≈ 55–56,
and an interior floor below ≈ 1e-28 — met by the layout-A interior floor (2e-28) only to within a factor 2–3; (1, D*)
ϱ_t = 6.8e-30 needs p ≈ 58–59 and the floor lowered by ≥ 2.5 decades. **Whether that floor is set by p_ξ** is pending
on s1B_r: element (2,2) is identical in both layouts, and its σ-plateau (5e-50 at σ-degrees 130–152 in s1A_r) equals the
iteration floor of s1A_r (relative updates 1e-47 × max|G| ≈ 5e-3), while its t-tail (the ξ-direction, p_ξ's) is far
lower (3.9e-56 at t-degree 104). The interim reading is that the floor is the outer-iteration floor, not p_ξ; s1B_r
(floor 1e-53) tests it directly. If confirmed, the rule's floor is its N_o (its cell (0,0) reached 2e-77 in nine
steps), and p_ξ lowers the floor only below the iteration level, at ≈ 1.25 decades per degree.

**Targets updated** (notes/reports/G0u.md §G0u.6, thm:tl5-hfa4, 0.1 looser than G0t's): (1, D_A) ϱ_t = 10^−22.26 =
5.5e-23, f = 10^−22.37 = 4.3e-23; (2, D*) 10^−26.02 / 10^−26.46; (1, D*) 10^−29.09 / 10^−29.29. p = 52 stands.

**Element (2,2) at p = 52, certified (own part, orders ≤ 4)** — (2,2) is the same element in both layouts. The exact
derivative arrays of the p = 52 table, re-expanded to the 9/10 use box, needed > 11 GB (≈ 50M integers of ≈ 280 digits),
so the certificate is on the element box itself (t ∈ [−1, 1], no re-expansion in t) in two σ-halves (σ ∈ [0, 1] and
[−1, 0]); their union contains U₂₂ and the bound is the larger of the two (`ana/cert3split.py`; N = (140, 136, 328),
ρ = (2.3, 2.4, 1.45), M = 2.7e12 and 1.5e12, 192-bit balls, 6.36M nodes and ≈ 55 min each, ≤ 8 GB):

| |α| | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| σ ∈ [0, 1] (v ∈ [2.73, 3.59]) | 1.40e-35 | 2.08e-31 | 1.08e-27 | 3.58e-24 | 1.19e-20 |
| σ ∈ [−1, 0] (v ∈ [1.88, 2.73]) | 4.56e-35 | 6.95e-31 | 3.57e-27 | **1.12e-23** | **2.68e-20** |
| interpolant part (lower half) | 4.53e-35 | 6.95e-31 | 3.57e-27 | 1.10e-23 | 2.42e-20 |

- **B₃(2,2) = 1.12e-23 (own) + 1.2e-25 (overlaps, interior ξ-strip and corner) = 1.13e-23**, against ϱ_t = 5.5e-23:
  **met, margin 0.69 decades** (on the whole element box, a superset of U₂₂). The v-strip with (2,1) is excluded here:
  layout A's floor there (1.65e-19) is what layout B is for (pending on s1B_r).
- **The own part is the reference's own residual, not the quantum or the tail**: the interpolant part is 98 % of it, and
  B₀ = 4.6e-35 matches the unquantized reference's sampled residual (4e-36 at u = −2, and larger beyond u = −2 inside
  the box). Its third derivatives are ≈ 2e11 × B₀, the endpoint growth T_k‴(1) ≈ k⁶/15 of the top x-modes (k ≈ 124):
  it is the x-truncation of the reference at M = 124 near u = −2. With the rule's M = 184 this part falls by
  ≈ 2.1^(−60), ≈ 19 decades (deduced), and the rule's own part is then set by the tail, ≈ 1e-24 at this N.
- **Weighted (f)**: μ^(k/2)B_k = 4.6e-35, 1.2e-33, 1.1e-32, 5.8e-32, 2.4e-31 (μ = 3e-6) against f = 4.3e-23: margin
  8.3 decades. f does not bind; ϱ does.

**5, revised: what sets the interior floor (computed).** Four short qd runs at the reference's cell size (first 6
columns × 7 rows, M = 124, one test element ξ ∈ [−9.05, −8.70] × v ∈ [0.55, 1.15]); the element's coefficient tails at
σ-degree 100 (absolute; t- and x-tails identical in all four):

| run | R | m | s |
|---|---|---|---|
| p 28/30 (reference), N₁ Raychaudhuri tolerance 1e-34 | 6.5e-48 | 2.4e-52 | 3.9e-53 |
| p 34/30 | same | same | same |
| p 28/36 | same | same | same |
| **p 28/30, N₁ tolerance 1e-62** | **1.2e-56** | **2.0e-57** | **4.8e-58** |

With the column-17 comparison (identical σ-tails at outer floors 1e-47 and 1e-53), **the σ-plateau is neither p_ξ, nor
p_v, nor the outer iteration: it is the N₁ data's Raychaudhuri sweeps**, which `solver.cpp` (n1_row) stops at a
relative change of 1e-34 (a double-double setting kept in the qd build). The row-to-row error of G_R puts kinks at the
row boundaries into every field. With the tolerance at 1e-62 the plateau falls by 5 decades (m, s) to 8 (R): the
interior overlap floor of this reference (Λ₃ ≈ 2e-28 at p = 56) is an artifact, and the expected floor with the fix is
≈ 1e-33 (deduced, Λ scaling with the plateau), which puts (1, D*)'s 10^−29.09 within reach at p ≈ 58–59. For the rule:
its N_Ray = 40 sweeps must converge G_R on N₁ to the rule's own precision; the spot value "G_R after the N_Ray sweeps"
is the check. The fix in solver.cpp (not made: no repository edits): the stopping tolerance of n1_row should follow
the working precision (scratch build with key `n1tol`: `scratchpad/bsolv/srcn1/`, `solver_qd_n1`).

### 12, state at 02:00 UTC 2026-11-30 (written down for the budget pause)

**Targets in force** (the conservative set): G0v §G0v.6, thm:tl5-hfj4 — (1, D_A) ϱ_t = 10^−21.82 = 1.5e-22, f = 10^−21.96
= 1.1e-22; (2, D*) 10^−26.01 / 10^−25.95; (1, D*) 10^−29.10 / 10^−29.16 (G0w, round 22, will be looser). Against them:
- interior ξ-strip (layout A, certified overlaps): Λ₃ = 9.1e-24 at p = 50 (margin 1.2 decades), **1.16e-25 at p = 52
  (3.1 decades)**; corner 1.2e-27 at p = 52;
- element (2,2) at p = 52 (certified, own + overlaps): **B₃ = 1.13e-23, margin 1.1 decades**; weighted max μ²B₄ =
  2.4e-31, **f met by 8.7 decades** (f does not bind; ϱ does);
- layout A's v-strip next to (2,1): Λ₃ = 1.65e-19 for every p ≥ 46, **fails by 3.0 decades** — what layout B is for.
- **p = 52 stands** for (1, D_A).

**Layout B, early result (column-17 checkpoint of s1B_r, computed, 256-bit balls on σ × x slices).** Element (1,1)B,
whose box no longer reaches v < ½: its top x-coefficients at ξ ≈ −8.0 fall from 1.0e-27 (degree 80) and 1.4e-39 (degree
124) in layout A to 4.0e-34 and 9.8e-48 in layout B (8 decades at the top degree; at ξ ≈ −8.4 from 2.4e-43 to 1.9e-49),
the level of the interior element (1,2). The side-quadrant content goes with the box extension. **The certificates of
the (2,1)/(2,2) strip in layout B are pending on s1B_r** (its elements (2,·) need columns 14–30 and the Q2 strip).

**The interior floor is an artifact of the solver's N₁ data, now fixed in the repository (9d0b8ae8).** The table of
item 5, revised, above: the σ-plateau does not move with p_ξ (+6), p_v (+6) or the outer floor (1e-47 → 1e-53), and falls
by 5–8 decades when the N₁ Raychaudhuri sweeps are converged to 1e-62 instead of 1e-34. Consequences:
- **Item 5**: the floor is not set by p_ξ. Raising p_ξ does not lower it (measured: no change for +6). With the N₁ data
  converged, the expected interior floor is ≈ 1e-33 (deduced: Λ scales with the plateau, 2e-28 × 10^−5), below
  (1, D*)'s ϱ_t = 7.9e-30 by ≈ 3.5 decades and (2, D*)'s 9.8e-27 by ≈ 7.
- **The rule's N_Ray** (P-APPC2 def:appc-rule-data, N_Ray = 40): the rule's G_R on N₁ must be converged to the
  rule's own precision, or the rule's output carries the same kinks at row boundaries and the same floor. Check: the
  change of G_R in the last of the N_Ray sweeps, per row, should be at the 2^−320 level (the spot value "G_R after the
  N_Ray sweeps" against 41 or 50 sweeps); if not, raise N_Ray.
- **The solver**: n1tol (9d0b8ae8; default 1e-62 in qd, 1e-34 in dd; `n1tol 1e-34` reproduces earlier qd runs). s1A_r and
  s1B_r were computed with 1e-34: their residual away from u = −2 (≈ 2e-38 for u < −3) is probably this limit too
  (plausible, not tested); their x-truncation residual at u = −2 (4e-36) is not.

**How I would size (2, D*) and (1, D*).** A full-domain qd reference with the fixed tolerance would be a D* run, not the
28 h D_A rerun (s1A/s1B cover D_A only), and costs ≈ 130 (2, D*) and ≈ 320 (1, D*) CPU-hours: not needed before
production. What the sizing needs is (a) Λ₃/q at the rule's degrees and (b) the inter-element floor with converged N₁
data; both can be measured on short qd pilots (6–8 columns at the case's cell size, the fixed solver, two layout-B
elements that share a ξ-strip and a v-strip, tables at p = 55–60 and overlapK to order 4: a few hours each), and the
rule's own certificates are the final check, since they bound its exact output. Expected (deduced from (1, D_A)):
(2, D*) p ≈ 55–56, (1, D*) p ≈ 58–59, layout B in both; M from the x-rate near u* (seed 1 ≈ 1.6–1.9: M ≈ 250 at
(1, D*), as estimated before).

### 12.L Layout B at p = 52: the certificates of the run s1B_r (2026-11-30, coordinator)

The layout B reference run s1B_r finished (930 cells, DONE at 09:07 UTC, after six container restarts resumed from its
column checkpoints, the last columns on four threads). The post-processing produced the coefficients, the layout B tables
at p = 52 (case s1AB) and the overlap certificates to order 4 for (2,2) and (2,1) (`s1B_r/cert/ovB52K4_22.log`,
`ovB52K4_21.log`). Certified Λ by order (t, σ, x), computed:

| element, strip | max dF | Λ₀ | Λ₃ | Λ₄ |
|---|---|---|---|---|
| (2,2), interior ξ-strip | 4.81e-46 | 2.18e-35 | 9.86e-26 | 1.15e-22 |
| (2,2), v-strip with (2,1) | 3.13e-41 | 1.10e-31 | **2.02e-22** | 1.66e-19 |
| (2,2), corner | 8.99e-45 | 1.50e-36 | 7.87e-28 | 9.04e-25 |
| (2,1), ξ-strip | 3.47e-47 | 8.37e-37 | 2.41e-26 | 5.55e-23 |
| (2,1), v-strip with (2,2) | 3.13e-41 | 1.10e-31 | **1.76e-22** | 1.42e-19 |
| (2,1), corner | 9.00e-45 | 1.51e-36 | 9.16e-28 | 1.04e-24 |

- **Layout B removes the side-quadrant floor:** the v-strip next to (2,1) falls from Λ₃ = 1.65e-19 (layout A, every
  p ≥ 46) to 1.76e-22 / 2.02e-22, three decades.
- **It does not leave margin there.** Against the current target ϱ_t = 10^(−21.67) = 2.14e-22 (thm:tl5-hfpsi4, G0w) the
  strip passes by 0.08 / 0.03 decades before the own parts; with (2,2)'s certified own part (B₃ own 1.12e-23) the total
  is 2.13e-22, at the target. Against G0v's 1.5e-22 it fails. Any factor for converting the (t, σ, x)-derivatives into
  the norm's derivatives (§12 allowed up to 10; the chart factors alone are at most 3.8 at order 3) puts it above.
- **It is not the quantum.** max dF on the v-strip is 3.13e-41, eleven decades above q = 10⁻⁵², so raising p does not
  lower it. Deduced: it is the elements' mismatch from the reference's own x-truncation at M = 124 near u = −2 (the
  residual 4e-36 there, §11; (2,2)'s own part is 98 % the same cause). At the rule's M = 184 that part is expected to
  fall by about 19 decades (§12, deduced), so the rule's own certificates, not this reference, decide the strip.
- The weighted order-4 terms do not bind: μ²Λ₄ ≤ 1.7e-29 at μ = 10⁻⁵ against f = 10^(−21.75).
- Not done: the own part of (2,1)B (the majorant scan `msB52_21.out` gives M = 6.1e16 at ρ = (2.3, 2.0, 1.4); the other
  three ρ failed), and the overlaps of (1,1)B, (1,2)B.

### 12.M What limits the v-strip, and the rerun (2026-11-30, coordinator)

The two elements' signed difference on the v-strip, evaluated exactly from the p = 52 tables on a 9 × 9 × 9 grid of the
strip (`scratchpad/vdiag/diag.out`), computed, in the field m (the others alike):
- it grows from 3.6e-49 at the strip's left end (ξ = −7.955) to 6.9e-43 at its right end (ξ = −6.908, near u = −2);
- in x it peaks at x ≈ −0.25 to 0 (2.2e-43, 6.9e-43) and falls to 1e-48 at x = ±1;
- in v it is flat within a factor of ten, with nothing at the row boundaries, so it is not the N₁ tolerance;
- its x-coefficients do not decay: about 2e-50 at each of the last five degrees, against 1e-57 in ξ.

So the strip is limited by the reference's x-resolution where the solution's x-analyticity is lowest: ρ_x ≈ 2.1 near
u = −2 (§11) gives 2.1^−124 ≈ 1e-40 at M = 124, the size of the mismatch. The rule's M = 184 gives about 2e-60. The
reference is being rerun as `s1C_r`: layout B, M = 184, n1tol 1e-62 (the repository solver of 9d0b8ae8), otherwise as
s1B_r. Its certificates replace those of §12.L.
