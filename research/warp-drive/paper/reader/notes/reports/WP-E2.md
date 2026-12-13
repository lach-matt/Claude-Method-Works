# WP-E2: the vertex bound in cpl and E's per-cell driver (route (b), case (1, D_A))

Builder's report for SCOPE-P's builders' tasks 2 and 3 (fixed copy §7.3). Written 2026-12-13, finished at 08:01 UTC when
the coordinator stopped the work (the author has concluded the paper). Scratchpad paths are relative to S =
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad. Status labels: PROVED (a
proof is written out and the code follows it), computed (a measured number), estimated (an extrapolation from computed
numbers), FLOAT (a floating-point number that bounds nothing).

## 0. Summary

1. **The vertex bound** (task 2) is a module, `wpe2/code/cplv.py`, that replaces cpl's three bounds over a cell (the
   largest eigenvalue of a diagonal bulk block, the operator norm of an off-diagonal block, and the largest eigenvalue
   of a family Gram matrix) by the minimum of cpl's own bound and a vertex bound. The lemma behind it, Lemma V, is
   P-F7b carried over: convexity of λ_max and of the norm at the eight vertices for the affine part, Weyl or the
   triangle inequality for the rest, and ‖H‖ ≤ ‖𝔑‖ for |H| ≤ 𝔑 with 𝔑 = Σ_(|α|≥2)|c_α| + ϱ. Every vertex value is
   bounded outward through an eigenvector-basis bound with explicit rounding constants. **The proof is complete**
   (PROVED, `wpe2/LEMMA.md`), given tmk.py's error model.
2. **Selftests, all passed** (computed): exact rational checks of the eigenvalue bound on 90 near-degenerate matrices
   (0 failures; the no-rounding control fails 59); four negative controls that must and do fall below a sampled value;
   SCOPE-P's B_2_3 at 2⁻⁷ reproduced (excess 0.5957 % against vert.py's, relative difference 2.7 × 10⁻¹³; cpl's own
   29.20 % reproduced exactly); and on WP-CPL §4.1's 27-point sets, 4 cases × 3 sizes × 26 quantities, the new bound and
   the vertex part alone never fall below a point value (624 checks).
3. **The driver** (task 3), `wpe2/code/e2.py` with the provider `e2prov.py`, maps each V0x cell outward into element-
   chart boxes (the strip to u* included, no box straddling x = 0), cuts x into n_x pieces, runs cpl's B branch with
   the vertex bound on the fine boxes and cpl's M branch and cpf's ℱ on a coarse grid at 2⁻⁶, assembles each cell's
   ends as the max (min) over every box meeting each piece, hands them to R-WPE's fixed R2 under WPE-K's provider
   interface, splits a failing cell by Lemma 3 (children intersected with the parent, passes kept), and binds every
   output to the cover's md5, the engine's md5s and the provider's md5.
4. **Measured on the tightest cell** (V0x's argmin, row 14049): the whole pipeline ran (16 fine boxes, 8 coarse boxes
   for ℳ/ℋ and for ℱ), and R-WPE's R2 gives **λ = 0.884455 at s = 1**, 0.842 at 1.05, 0.804 at 1.10, so the tightest
   cell of V0x passes at level 0 with 11.5 % to spare; 516 near-point values computed independently on the same
   background all lie inside the assembled ends. Costs per box: fine 3.0–3.7 CPU-s, cpl's M branch 12.3 CPU-s in a call
   of eight (about 44 CPU-s per call plus 6.8 per box), cpf's ℱ 92.7 CPU-s; every job stayed below 0.6 GB. The stub
   reads 0.990 on the same cell: it over-models ℱ_0 about tenfold, and the evaluator's 𝔅 is up to 10 % above
   production's here (§4.2).
5. **Cost of the full run** (estimated from the measurements and an exact count of boxes): about **900–980 CPU-h at n_x =
   16 and 1,080–1,190 CPU-h at n_x = 24** for level 0 (ℱ about 457 CPU-h of it, the fine tier 360–645), plus about 210
   (320) CPU-s per failing cell; jobs of 0.4–0.6 GB, cut into about 22,300 chunks, that resume by rerunning the same
   command (§5).
6. **The run procedure** is prepared in `wpe2/run/` (not started): `run/README.md` and eight scripts: init (checks the
   cover's md5 and code.md5), the three tiers by loop, assemble, R2, split, repeat, verify (§6).
7. **Left open**: the run itself; one cell went through the whole pipeline, the split and verify path stopped half-way
   at level 1 when the work was stopped, the resume and deadline paths were exercised only in part; whether production's
   𝔅 or the evaluator's is the text's; cheaper coarse settings (§7, §8).

## 1. What was built

Everything is under `wpe2/` (6.5 MB of code, of which 6.4 MB are byte-identical copies). Nothing was written outside
`wpe2/` and this report; nothing under `wpdp/` or any other agent's directory was written, run against or signalled.

| file | what it is |
|---|---|
| `code/cplv.py` | the vertex bound: `lam_up` (eigenvalue bound of a float symmetric matrix with an entrywise error), `perron_up`, `sym_vertex`, `norm_vertex`, `opnorm_vertex`, `gram_vertex`; `install(mode)` routes cpl's `sym_top`, `opnorm_top`, `gram_top` through `min(cpl's own, vertex)` (mode `min`, the default), the vertex bound alone (`vertex`) or cpl's own (`std`) |
| `code/cplv_test.py` | its selftest, parts `unit`, `vert`, `c27` |
| `code/e2.py` | E's per-cell driver: `init`, `work`, `assemble`, `r2`, `split`, `verify`, `status` |
| `code/e2prov.py` | the provider handing the assembly to R2 (WPE-K's interface) and `run_r2` |
| `code/e2diag.py` | a diagnostic (not part of the run): R2 with groups of inputs replaced, and the stub's λ on the same cells |
| `code/job.sh` | the job wrapper (autogroup 10, oom_score_adj 800, nice 19, one thread, free > 4,000 MB, timeout) |
| `code/cpl0/` | byte-identical copy of `cplmod_p1A/code` (cpl a0a5a88b, cplmod 2d86d7dd, prodbg 0cb8e30e, tmk 2e5430af, …) |
| `code/cpf0/` | byte-identical copy of `cpfmod2gf_p1A/code` (cpfq fa8bf462, cpf 5e7a0f55, its cpl 39db23ad, prodbg 0cb8e30e) |
| `code/gf/` | `gffix.py` 1e5294a6, `gphi_gf.py` f8d9d1b1 (from `wpdp/gf`, read only; the driver checks both md5s) |
| `code/r2/` | R-WPE's fixed `ratetest.py` 82f7b04f and WPE-K's `lib/` (slabg 1b490b28, provider 1e8ab12f, phi 82d0cd91, ball 379625b6) |
| `code/prov0/` | `storeprov.py` 81e6e73f, `adapters.py` 9f31d490 (read for the name map and the geometry rules) |
| `code/bg/` | `case_cache_p1A.npz` (c8bfca4e, the 9 KB index of p1A's 20 block files, read in place, read only) and `p1A_config.json` (bc4939bf) |
| `code/code.md5` | md5 of every file under `code/` |
| `LEMMA.md` | Lemma V and its proof |
| `run/` | the run procedure: `README.md`, `env.sh`, `00_init.sh`, `10_work.sh`, `11_loop.sh`, `20_assemble.sh`, `30_r2.sh`, `40_split.sh`, `50_verify.sh` |
| `out/`, `logs/`, `test/` | selftest outputs, job logs, the test runs T1 and T8 |
| `NOTES.md` | the resume notes |

The md5s of my own files are in §9.

## 2. Task 2: the vertex bound

### 2.1 The lemma

A quantity of cpl on a cell is a Taylor model of order 3 in the normalised coordinates δ ∈ [−1, 1]³: X(δ) =
Σ_(|α|≤3) c_α δ^α + e(δ), |e| ≤ ϱ entrywise (tmk.py). Write L(δ) = c₀ + δ₁c₁ + δ₂c₂ + δ₃c₃ and 𝔑 = Σ_(|α|≥2)|c_α| + ϱ.

**Lemma V.** (V3) If X is symmetric (with symmetric coefficients and radius), then for every δ in the cell,
λ_max(X(δ)) ≤ max_(s∈{±1}³) λ_max(L(s)) + λ_max(𝔑). (V4) For every X, ‖X(δ)‖ ≤ max_s λ_max(L(s)ᵀL(s))^(1/2) +
λ_max(𝔑ᵀ𝔑)^(1/2). The computed numbers `sym_vertex`, `norm_vertex`, `opnorm_vertex`, `gram_vertex` are outward-rounded
upper bounds of these right sides, so 2Ω̂²𝔟_ϰϰ ≤ sym_vertex, 2Ω̂²𝔟_ϰλ ≤ opnorm_vertex (ϰ ≠ λ) and ℳ_(m,ϰ)², ℳ_m² ≤
gram_vertex on the whole cell (def:tl5-hf-blocks, def:tl5-hfxi-terms).

The proof (LEMMA.md §3) has six parts: (V1) convexity of λ_max and of the norm puts the maximum of the affine part at a
vertex; (V2) |H| ≤ 𝔑 gives ‖H‖ ≤ ‖𝔑‖, and for symmetric nonnegative 𝔑, ‖𝔑‖ = ρ(𝔑) = λ_max(𝔑) (Perron–Frobenius,
no irreducibility needed); (V3) Weyl; (V4) the triangle inequality; (V5) the vertex matrices formed in floats differ
from L(s) by at most rup(8U·S₁, 4) (E1 with four terms); (V6) an upper bound of λ_max(W) for every symmetric W within an
entrywise error E of a float matrix V̂: a congruence with V̂'s own float eigenvectors Q, the residual of QᵀWQ bounded
entrywise by rup(2nU(|Q|ᵀ|Y| + |Q|ᵀ|V̂||Q|) + |Q|ᵀE|Q|, 4n + 8), the 2 × 2 compression on the top eigenvector with
Gershgorin on the rest, and the congruence undone with ε ≥ ‖QᵀQ − I‖ by λ'(1 + 2ε) (λ' ≥ 0) or λ'/(1 + ε) (λ' < 0), every
constant explicit and every step rounded outward by tmk.py's E1, E2 and the grid fact R3 (upr of a correctly rounded
result bounds the exact result). The remainder is bounded on the whole cube, not at the vertices; the vertices are used
only for the affine part, which is what R-WP-CPF required of P-F7b. The proof is complete. What it rests on and does
not prove: tmk.py's model statement (0.1) for cpl's quantities (WP-CPL, PROVED there) and the platform assumptions
tmk.py states (binary64, round to nearest, correctly rounded basic operations and square root).

The default takes min(cpl's own bound, the vertex bound); both are upper bounds at every point of the cell, so the
minimum is. They lose different things: cpl's own bound (the 2 × 2 compression at the centre, with the whole first-order
spread in the error) loses a first-order term when the top eigenvalues are close, the vertex bound only the second-order
𝔑. This is P-F7b's comparison.

**One finding about the frozen cpl, recorded and not repaired** (LEMMA.md Remark 2). cpl.unscale computes
upr(λ'/max(fl(1 − ε), 1/2)); fl(1 − ε) can round up, so this step alone can fall short of λ'/(1 − ε) by a relative U.
It is covered by a surplus the paragraph proving it does not name: cpl.qtq_eps adds 4(n + 2)nU while the rounding of
fl(QᵀQ) it must cover is at most 2n²U(1 + ε), so cpl's ε exceeds a true bound by at least about 2n²U + 8nU ≥ 2U, which
is enough. So cpl's bound stands. My unscale_up rounds in the safe direction and does not need the surplus.

### 2.2 The implementation

`cplv.install()` replaces the three functions in cpl's namespace; `cpl.side_quantities` looks them up at call time, so
the frozen cpl.py is imported unchanged (md5 a0a5a88b). The B branch's diagonal blocks reach `sym_top` already
symmetrised by TMK arithmetic, whose coefficients and radius are then exactly symmetric; `_parts` checks this and, if it
ever failed, averages and charges the averaging error to 𝔑. A non-finite coefficient or radius gives +∞, as cpl does.

### 2.3 Selftests (computed; `out/selftest_*.json`, cplv md5 413ec139)

| part | what | result |
|---|---|---|
| `unit` lamexact | lam_up on 60 random symmetric matrices, n = 2..6, eigenvalues near-double, E = 0 and E = 10⁻¹²|V̂|; checked exactly: L·I − W is positive semidefinite in Fraction arithmetic (LDLᵀ) for W = V̂ and for the extreme W = V̂ + E∘sign(qqᵀ) | 90 tests, 0 failures, largest relative excess 7.0 × 10⁻¹²; negative control `no_round` fails 59 |
| `unit` cluster | n = 15 with an exactly double top eigenvalue 1 | lam_up 1 + 2.2 × 10⁻¹², cpl.sym_top 1 + 2.3 × 10⁻¹² |
| `unit` symv | a 3 × 3 symmetric member with linear, quadratic, cubic terms and ϱ₀₀ = 0.05, sampled on 21³ points with the radius at its worst sign | bound 1.41708 ≥ sampled 1.39388 (≤ sampled + 2ρ(𝔑)); controls no_hi 1.33708, no_rad 1.36708, centre 1.13, all below the sample: PASS |
| `unit` normv | a 4 × 3 member of the same kind, norm by SVD at every sample | bound 1.39056 ≥ sampled 1.37062; controls 1.31056, 1.34056, 1.13 below; gram = bound², transpose = bound: PASS |
| `vert` | SCOPE-P's ten anisotropic boxes of 1A (aniso_1A.json) at 2⁻⁷, B blocks | B_2_3 at box D: vertex 0.185362, cpl's 0.238066, near-point maximum 0.184265: excess **0.5957 %** (cpl's 29.198 %); vert.py's vertex values reproduced to 2.7 × 10⁻¹³ relative, cpl's exactly: PASS (2.9 CPU-s, 208 MB) |
| `c27` | WP-CPL §4.1's 27-point sets: the four centres (1A, 1S on seed 1; 2A, 2S on seed 2), boxes of half-width 2⁻⁸, 2⁻¹⁰, 2⁻¹² (points at 0.9 of the half-width), all ten B entries and all sixteen M entries (M_m, M_m_p, M_m_m, M_m_par, m = 0..3); point values from wpz/chk/bcont.json and wpcpl/logs/precv_<case>.log | the bound (min) and the vertex part alone are ≥ the 27-point maximum in all 624 checks; cpl's own B values reproduce bcont.json's to 0: PASS (274 CPU-s, 227 MB) |

The excess over the 27-point maximum, cpl's own against the vertex part (B_2_3 and B_0_3 are the blocks SCOPE-P names):

| case, half-width | B_2_3 | B_0_3 | M_3 |
|---|---|---|---|
| 1A, 2⁻⁸ | 12.40 % / 0.46 % | 0.37 % / 0.20 % | 0.35 % / 0.32 % |
| 1A, 2⁻¹⁰ | 1.27 % / 0.084 % | 0.043 % / 0.035 % | 0.052 % / 0.051 % |
| 1A, 2⁻¹² | 0.043 % / 0.019 % | 0.008 % / 0.008 % | 0.011 % / 0.011 % |
| 1S, 2⁻⁸ | 2.91 % / 0.26 % | 0.25 % / 0.25 % | 0.66 % / 0.53 % |
| 2A, 2⁻⁸ | 0.48 % / 0.40 % | 0.22 % / 0.21 % | 0.55 % / 0.60 % |
| 2S, 2⁻⁸ | 0.44 % / 0.39 % | 0.11 % / 0.10 % | 0.91 % / 0.80 % |

At 2A the vertex part is slightly above cpl's for M_3, which is why the default keeps the minimum. The largest excess
of the minimum over the point maximum, over all 26 quantities, is 0.14 % at 2⁻⁸, 0.029 % at 2⁻¹⁰ and 0.007 % at 2⁻¹²
(1A).

## 3. Task 3: the driver

### 3.1 Geometry (PROVED; exact arithmetic, checked per cell at planning)

For a cover cell [u₀, u₁] × [v₀, v₁] of V0x (row of `cov_1A_cand_1A_VL4~kc_x1.npz`), `slabg.Domain.polygon` gives its
exact polygon in D^κ (κ = κ′ = 1/100, u* = −2, v* = 7/2); its bounding box [u_a, u_b] × [v_a, v_b] is clipped to
D̄ = [−10, −2] × [1/2, 7/2]. u maps to ξ = asinh((u + 1)/A), A = 1/500, by arb at 200 bits, the lower end of ξ(u_a)'s
ball and the upper end of ξ(u_b)'s (storeprov.from_uv's rule), v exactly. The box in (ξ, v) is cut at layout 1A's seams
ξ = −801/100 and v = 2; each piece belongs to one element's use region, is mapped to that element's chart t = (ξ − m)/h,
σ = (v − m_v)/h_v exactly, rounded outward to the 2⁻²⁴ grid (floor of the lower end, ceiling of the upper, in
Fractions) and intersected with the element's `use_box_chart` (prodbg's own function, called on a stand-in carrying
only the element). A piece of zero width (a sliver) is widened by one grid step inside the use box. Then the union of
the chart boxes, mapped back exactly, is checked to contain the (ξ, v) box (Fraction box subtraction, storeprov's
box_sub); any remainder must be provably outside D^κ (storeprov.Store.outside's test, exact) or planning stops. The
strip to u* is included because the cover's cells reach u = −2 and element (2, ·)'s use box reaches ξ(−2) = −asinh(500)
(WPE §6 condition 1); the cells clipped by τ₁ ≤ u* use their polygon's bounding box.

x is cut at snap(−1 + 2k/n_x), k = 0..n_x, on the 2⁻²⁴ grid, with −1, 0 and 1 exact; n_x is even, so 0 is an end and no
box straddles x = 0 (asserted at planning and again by cpl.cell_quantities). A cell's end on a piece is the maximum
(upper ends) or minimum (lower ends) over every chart box meeting it, which covers the cell's part of D^κ times the
piece.

### 3.2 Tiers

- **fine**: cpl's B branch (mmax 0, want B) with the vertex bound, on every (chart box, x piece): the ten B entries,
  √cΩ̂³, the six lower ends cpl writes (E_o,0 = E_o,2, E_o,3, E_i,1 = E_i,2, E_i,3; E_o,1 = E_i,0 = 0 exactly), and
  T_lo, λ_M,lo, K_rec,0.
- **coarse c6**: the element's use box tiled by prodbg's elem_grid/elem_cells with the global chart's half-width 2⁻⁶
  (17 × 33 boxes per element), x into n_xc = 8; only the grid boxes meeting a fine box are planned. Two tiers on the
  same boxes: **cM**, cpl's M branch at mmax 3 with the vertex bound (ℳ_(m,ϰ), ℳ_m, ℋ_m, m = 0..3), and **cF**, cpf's ℱ
  (cpfq.cell_F, the frozen p1A copy, ℱ_(m,ϰ), ℱ^D_m, ℱ^Y_m, m = 0..3, batches capped as cpfmod2). A fine piece takes, for
  each coupling, the maximum over the coarse boxes meeting its fine boxes (closed boxes in the same chart on the same
  grid, so the comparison is exact).
- The m = 0 couplings go to the coarse tier by default (`--m0 coarse`); `--m0 fine` adds cpl's M branch at m = 0 to the
  fine tier and a tier fF of cpf's ℱ at m = 0 on the fine boxes, and the assembly then takes the smaller of the two.
  `--coarse-lo LEVEL,VMAX` adds a finer m = 0 tier below v = VMAX (SCOPE-P's F_(0,0) at 2⁻⁷ near v = 1/2); a piece uses
  it only if it covers all of the piece's fine boxes. cpfmod2's sub-box split near v = 1/2 and at the axis (a
  tightening, "a choice, not a bound") is not used.
- A box whose computation raises is halved down to single boxes; a single box that still raises gets +∞ (upper) or 0
  (lower), as cplmod and cpfmod2 do, and is counted in the chunk's record.

### 3.3 R2's inputs

`e2prov.E2Provider` has WPE-K's interface (`names()`, `cell(name, C, ids)` → `slabg.IV` of shape (cells, n_x),
`rates()`): the 43 upper names B_k_l, sqcO3, M_m_k (k = 0, 1, 2 = +, −, ∥), F_m_k (k = 0..3 = +, −, ∥, 0), H_m
(IV(0, hi)) and the 8 lower names Eo_k, Ei_k (IV(lo, +∞)), through adapters.wpe_map's correspondence; the units are those
of WPE's table (§6 of WPE.md), the same numbers the stub carries at its nodes. A cell is found by its binary64 box
exactly as slabg.Cells holds it; a cell the assembly lacks raises. The rates are V0's PL rates from the cover file
(PLRate(ko, ao, −10), PLRate(ki, ai, 1/2)); R2 runs at scale 1.01 s, so s = 1 is V0x itself. ϑ₁ = 0.005612575964083292
and ϑ₂ = 0.03 are checked against WPE's evaluator file; μ = 10⁻⁵, N = 4, u* = −2, κ = κ′ = 1/100. A cell with a
non-finite input, or a non-finite λ, counts as failing (R2's certify can return NaN from an infinite entry, and
NaN > 1 is false).

### 3.4 Lemma 3, splits, and the record

`split` takes the cells failing at level K (λ > 1 or not finite) and makes their children with slabg.Cells.children (the
float-midpoint quadrants), or two halves along the side that can be split (r2cover's rule; the cover's first column
[−10, −9.999999999999998] cannot be split in u). Level K + 1 plans only those children; passing cells are kept as they
are. At assembly every child's ends are intersected with its parent's, per x piece (min for upper ends, max for lower):
the parent's enclosure holds on the child, so the intersection is an enclosure, and it makes the child's inputs no worse
than the parent's, which is what Lemma 3's proof uses. `--nx-mult k` gives the children k n_x pieces; x_pieces(k n) ⊃
x_pieces(n), so each child piece lies in one parent piece. The coarse tiers are computed once, at level 0: a child's
coupling ends are its parent's.

Every chunk records the engine digest (md5 of every file under `code/` that the computation reads, the driver and the
provider included), the cover's md5 (a98a02cd…), the background (`prod:51bac7e8…`, with the md5s of the 20 block files
recorded at init) and the sha256 of its plan; `work` refuses to run against a changed engine, `assemble` and `r2` refuse
outputs bound to anything else, and `verify` checks the whole chain (§7).

## 4. Tests and measurements (computed)

All jobs ran through `code/job.sh` while the machine's load was 7 to 14 on four cores, so a job got 11 to 30 % of a core
and wall time was about eight times CPU time. CPU-s are the process's own (`time.process_time`) around the computation,
so they are the numbers to scale by; they vary by about ±20 % with the load (the same 16 fine boxes took 48.4 CPU-s in
one job and 58.1 in another).

### 4.1 Geometry: eight cells (test/T8) and the whole cover

The eight test cells (rows of the cover) are 14049 (V0x's argmin, λ = 0.99999962, u ∈ [−2.883, −2.848], v ∈ [2.340,
2.356], depth 3), 2231 (λ = 0.9999986, v from 0.5185), 25746 (depth 5), 7145 (the median λ), 1040 (straddles the ξ
seam at u ≈ −4.0109), 4681 (clipped at u*, λ = 0.99995), 0 (the u = −10 sliver, width 2 × 10⁻¹⁵) and 1520 (u₁ = −2).
Planning them at n_x = 16 gave 144 fine boxes and 96 coarse boxes, and the exact containment check passed for all
eight. Cell 1040 gets two chart boxes, in elements (1, 1) (t ∈ [0.712, 0.804]) and (2, 1) (t ∈ [−0.814, −0.803]);
every other cell one. The sliver gets a chart box one grid step wide (3 × 10⁻⁸); 4681 and 1520 map into element (2, ·)
inside its use box, which reaches ξ(u*).

Over the whole cover (the planning rule evaluated in floats for the count only, not a planning run): 26,554 cells have
one chart box and 159 two (the ξ seam; no cover cell straddles v = 2), 26,872 chart boxes in all; **429,952 fine boxes at
n_x = 16 and 644,928 at n_x = 24**. The coarse grid has 17 × 33 boxes per element at 2⁻⁶ (2,244), of which 2,221 meet a
fine box, so **17,768 coarse boxes at n_xc = 8**.

### 4.2 The tightest cell through the pipeline (test/T1, test/T1b)

Cell 14049 alone at n_x = 16: 16 fine boxes (one chart box × 16 x pieces), 8 coarse boxes (one grid box × 8 x pieces),
30 incidences between them.

| tier | boxes | CPU-s | CPU-s per box | VmHWM | failed boxes |
|---|---|---|---|---|---|
| fine (cpl B branch + vertex bound), one call of 16 | 16 | 48.4 (T1), 58.1 (T1b) | 3.02, 3.63 | 400, 395 MB | 0 |
| cM (cpl M branch, m ≤ 3, vertex bound), one call of 8 (T1) | 8 | 98.6 | 12.33 | 472 MB | 0 |
| cM, one box per call (T1b) | 8 | 404.1 | 50.5 (49.1–51.6) | 429 MB | 0 |
| cF (cpf ℱ, m ≤ 3), one box per chunk (T1b) | 8 | 741.2 | 92.65 (87.6–97.7) | 563 MB | 0 |

The M branch pays about 44 CPU-s per call whatever its size (a + b·n with a ≈ 44, b ≈ 6.8 from the two
measurements), so it should be called on as many boxes as the job's wall time allows; ℱ has no such sharing (its batch
is capped at one box for m ≥ 1, as cpfmod2) and costs about 93 CPU-s per box; WP-CPF2 measured 45.5 CPU-s per
production cell at m ≤ 3 on a quieter machine. T1b's fine values equal T1's bitwise (320 values); its cM values,
computed one box per call instead of eight, differ from T1's in 77 of 192 values by at most 1.6 × 10⁻¹⁵ relative (the
BLAS summation order changes with the batch; both are enclosures, E1 holding for any order).

**R2 on the tightest cell (computed; `test/T1b/L00/r2_s*.json`).** R-WPE's fixed R2 on the assembled ends of cell
14049 gives **λ = 0.884455 at s = 1** (V0x itself), 0.842338 at s = 1.05 and 0.804050 at s = 1.10: the tightest cell of
V0x passes at level 0 with about 11.5 % to spare, without refinement. R2 took 0.01 CPU-s for the cell (2 s with the
imports). `e2.py verify test/T1b --s 1` certifies the cell (§4.4).

**The near-point check (computed; `test/ptcheck.py`, `test/T1b/L00/ptcheck.json`, about 450 CPU-s).** Points of the cell
were mapped to element (2, 2)'s chart independently of the planning (floats), and cpl's B and M branches and cpf's ℱ
were run on boxes of half-width 2⁻²⁰ around them on the same background: 5 points (the centre and four points 2 % in
from the corners) × 4 x pieces (0, 5, 10, 15) for B, √c Ω̂³ and E, 10 of those boxes for ℳ and ℋ, one for ℱ. **All 516
comparisons lie inside the assembled ends.** The fine tier is tight: the largest point value over the end is 0.93–0.99
for the ten B entries and 0.998 for √c Ω̂³, and the lower ends of E sit 0.1 % below the points. The coarse tier is not:
ℳ_(0,ϰ) 0.73–0.93, ℋ_0 0.76, ℱ_(0,ϰ) 0.12–0.46, and for m ≥ 1 down to 10⁻³ or less. At this cell that costs little:
with the m ≥ 1 couplings set to zero, λ moves from 0.884455 to 0.879285 (`code/e2diag.py`, FLOAT diagnostic).

**Against the stub (FLOAT; `test/cmpstub.py`, `test/cmpF.py`, `test/swap.py`).** The stub (WPE-K's reading of WPE's
evaluator, COMB27's `levelM_dz.py`) gives λ = 0.990099 on the same cell at V0x, which is the cover's 0.99999962 divided
by 1.01. At the same (u, v) points the two agree where they compute the same thing the same way: √c Ω̂³ to 0.006 %, E_o
and E_i to 0.06 %. They differ in three places. (1) ℱ: the stub's ℱ_(0,±), ℱ_(0,∥) are 8 to 15 times our enclosures
(WPE §2: the evaluator carries ℱ "only in its product form", "a product of norms whose domination of the operator norm
is not checked"); ℱ_(0,0) is 1.45 times the stub's. (2) ℋ_m and ℳ_m for m ≥ 1 (the stub's growth model; ours are
direct). (3) 𝔅: at the same points the evaluator's B_0_3 and B_2_3, the entries that decide this cell, are 0.630 and
0.512 against production's 0.577 and 0.462 (our ends over the whole cell 0.603 and 0.475), and the stub carries 𝔟_++ =
𝔟_−− (B_0_0 = B_1_1 = 0.077) where production has 0.030 and 0.075. Raising groups of our ends to the stub's values
(a crude test that takes the stub's maximum over its x nodes for every piece) moves λ to 1.060 for 𝔅, 1.002 for ℱ, and
leaves it within 0.001 for ℳ, ℋ and E. So the 11.5 % comes from ℱ_0 (the stub over-models it) and from 𝔅 (the evaluator,
on the reader's background, is up to 10 % above production's ĝ here). The first is expected; the second means that
SCOPE-P's planning numbers, which rest on the stub's 𝔅, do not carry over to production's 𝔅 one for one. Which reading
of 𝔅 is the text's is not settled here; ours are enclosures of cpl's definition (WP-CPL) on p1A's background.


### 4.3 Interruption and resume

- **A job killed inside a chunk loses only that chunk (computed).** T1's cF job, one chunk of eight boxes, was killed by
  its own `timeout` at 5,400 s of wall time after about 670 CPU-s. It left no file and no temporary file in
  `out/cF_c6/`; `status` showed the chunk as not done. T1b (the same cell, one box per cF chunk) then ran it as eight
  chunks.
- **Rerunning skips what is done (computed).** In T1b, `run/11_loop.sh fine 0` ran the one fine chunk, ran the part a
  second time, saw "0 chunks written", and printed "L00 fine complete"; `11_loop.sh cM 0` did the same over eight chunks.
- **The loop and the deadline wrapper** (`code/e2dl.py`, which wraps e2.py's `complete` test and stops a job between
  chunks when the time left is less than 1.5 times the longest chunk) ran in every T1b loop job without reaching their
  stop condition; the stop itself was not exercised. The planned test on test/T8 (a job killed by a short timeout, then
  `--max-chunks`, then a short deadline) was not run.
- **Stopping for the coordinator (08:00 UTC)** was itself a resume point: the level-1 loop shell (PID 7913) was stopped
  first, the job (PID 7927) was let finish its chunk 1 and then stopped by its PID; L01 holds chunks 0 and 1 complete and
  nothing partial.

### 4.4 Split and the covering check

- **Verify at a passing s (computed).** `e2.py verify test/T1b --s 1`: "L00: 1 cells, 1 pass", "cover cells 1: 1
  certified, structure OK" (`test/T1b/verify_s1.json`).
- **Split at a failing s (computed, test value only).** R2 at s = 0.88 (rates V0x × 0.88, not a margin anyone proposes)
  gives λ = 1.005063 > 1. `e2.py split test/T1b --level 0 --s 0.88` planned level 1: the four children of the cell,
  64 fine boxes in four chunks, written with `L01/split.json` bound to the R2 file.
- **Level 1, stopped half-way.** `run/11_loop.sh fine 1` computed chunks 0 and 1 (58.8 and 57.7 CPU-s, 3.6–3.7 CPU-s per
  box, 417 MB) before the stop; chunks 2 and 3, the level-1 assembly (the children intersected with the parent),
  R2 at level 1 and `verify --s 0.88` were not run. So the Lemma 3 path through assembly and verify is implemented but
  not yet exercised; §8 gives the four commands that finish it.

### 4.5 Disk

A fine chunk of 16 boxes is 10.5 KB, a coarse chunk of one box 9–10 KB, each with a 77-byte `.sha256` (4 KB on disk
each, which dominates). For the full run (estimated): about 13,440 fine chunks of about 32 boxes (≈ 0.25 GB on disk at
n_x = 16, ≈ 0.3 GB at 24), 2 × 4,442 coarse chunks (≈ 0.12 GB), `assembled.npz` 26,713 × 51 × n_x × 8 bytes (174 MB at
16, 261 MB at 24): **about 0.55 GB at n_x = 16 and 0.7 GB at 24**, plus about 30,000 small files. `wpe2/` itself is
7.5 MB.

## 5. The cost of the full run (estimated)

From the exact box counts (§4.1) and the per-box costs measured on the tightest cell (§4.2), level 0 costs:

| part | n_x = 16 | n_x = 24 |
|---|---|---|
| fine: boxes × 3.0–3.6 CPU-s | 429,952 → 359–430 CPU-h | 644,928 → 538–645 CPU-h |
| cM: 17,768 boxes × about 17.9 CPU-s (chunks of 4) | 88 CPU-h | 88 CPU-h |
| cF: 17,768 boxes × 92.65 CPU-s | 457 CPU-h | 457 CPU-h |
| R2, assemble, split, verify | under 1 CPU-h | under 1 CPU-h |
| **level 0** | **about 900–980 CPU-h** | **about 1,080–1,190 CPU-h** |

The coarse tier does not depend on n_x (its x pieces are n_xc = 8, and x_pieces(16) and x_pieces(24) both refine
x_pieces(8)). Each failing cell then costs 4 children × n_x × 3.3 CPU-s ≈ 210 CPU-s at n_x = 16 and 320 at 24 (twice
that with `--nx-mult 2`): 1 % of the cells failing adds about 16 CPU-h (n_x = 16), 10 % about 160. How many fail is
what the first R2 pass measures; at the tightest cell λ is 0.884 at s = 1, so if production's inputs sit as far below
the stub elsewhere, few cells will fail even at s = 1; SCOPE-P's 209 infeasible cells at s = 1 were counted on the stub.
One cell is not a census: cells near v = 1/2, where SCOPE-P found ℱ_(0,0) binding, were not run (cell 2231 was planned
for that and not reached).

On four free cores this is about 10 days (n_x = 16) or 12 days (n_x = 24); at the share a nice-19 job got here during
the test (about 0.12 of a core) four parallel jobs would take about 80 days. SCOPE-P's central estimate for E was 900
CPU-h; the measurement lands there at n_x = 16, with ℱ about half of it.

**Splitting it into jobs.** Every job is one process of 0.4–0.6 GB (§4.2), so the 2.5 GB limit is never near; the
limit that matters is the wall time. With chunks of two cells (fine, about 100 CPU-s) and four coarse boxes (cM about
72 CPU-s, cF about 370 CPU-s), a job stops between chunks before JOB_TIMEOUT − 300 s and loses nothing; a job killed
anyway (timeout, OOM killer, restart) loses only its open chunk. Level 0 is 13,440 + 4,442 + 4,442 chunks; at 0.25 of a
core a 5,700 s job does about 1,350 CPU-s of work, so the run is about 2,500 jobs at n_x = 16 (about 3,000 at 24),
started one after another by `11_loop.sh` per part, as many parts in parallel as the machine's rules allow.

**Cheaper settings** (not measured on the cover, so whether the slack allows them is open): n_xc = 4 halves the coarse
tier (about −270 CPU-h); the couplings at 2⁻⁵ (`--coarse 5`) take about a quarter of the coarse boxes (about −410
CPU-h); calling the M branch on chunks of eight (it would need a separate chunking of cM and cF, not implemented)
saves about 27 CPU-h.


## 6. The run procedure (prepared in `wpe2/run/`, not started)

`run/README.md` is the procedure; the scripts only wrap `code/e2.py`, and every job goes through `code/job.sh`
(autogroup 10, oom_score_adj 800, nice 19, one thread, PYTHONDONTWRITEBYTECODE=1, refuses to start unless `free -m`
shows more than 4,000 MB available, `timeout` JOB_TIMEOUT = 5,700 s). Settings are in `run/env.sh`: RUN =
`wpe2/run/E1A`, NX = 16, SM = 1.05 (the margin s; R2 runs at 1.01 × 1.05 × V0's rates), NPARTS = 1.

| step | command (in `wpe2/run/`) | writes |
|---|---|---|
| 0 | `bash 00_init.sh` (checks the cover's md5 and `code.md5` first) | `E1A/config.json`, `E1A/L00/plan.npz`, `E1A/L00/coarse_c6.npz`, each with `.sha256` |
| 1 | `bash 11_loop.sh fine 0` | `E1A/L00/out/fine/cNNNNN.npz` (about 13,440 chunks of two cells of one element) |
| 2 | `bash 11_loop.sh cM 0` | `E1A/L00/out/cM_c6/cNNNNN.npz` (4,442 chunks of four coarse boxes) |
| 3 | `bash 11_loop.sh cF 0` | `E1A/L00/out/cF_c6/cNNNNN.npz` (4,442 chunks) |
| 4 | `bash 20_assemble.sh 0` | `E1A/L00/assembled.npz` (+ `.sha256`, `.json`) |
| 5 | `bash 30_r2.sh 0` | `E1A/L00/r2_s1.05.npz`, `.json` (λ per cell, the bindings) |
| 6 | `bash 40_split.sh 0` (or `… 0 1.05 2` to double the children's x pieces) | `E1A/L01/plan.npz`, `E1A/L01/split.json` |
| 7 | `bash 11_loop.sh fine 1; bash 20_assemble.sh 1; bash 30_r2.sh 1` | `E1A/L01/…` |
| … | repeat 6–7 for levels 2, 3, … until `40_split.sh` finds nothing failing | |
| end | `bash 50_verify.sh` | `E1A/verify_s1.05.json`; exit 0 iff every cover cell is certified |

Steps 1–3 are independent and can run in any order or, where the machine's rules allow, at once. `11_loop.sh` runs the
parts one job after another and repeats until no chunk is left; a job refused for memory is retried after five minutes;
a full pass that writes nothing stops the loop with exit 1 so a systematic failure is looked at.

**Resume.** Every output is written to a temporary name and renamed, then its sha256 the same way; a chunk counts as
done only when both agree. A killed job loses its open chunk and nothing else (seen in the test: the 8-box cF chunk
killed by its timeout left no file, §4.3). To resume, run the same step again. `e2.py status RUN` lists chunks done and
CPU per level and tier. A damaged chunk is discarded by deleting its `.npz` and `.sha256` together.

**The check that every cell is covered once** (`50_verify.sh`, e2.py verify; tested in §4.4): level 0 holds every one
of the 26,713 cover rows exactly once; at every level every (cell, x piece) has all its planned chart boxes and each
box was computed exactly once; every cell of level K ≥ 1 is a child of a cell that failed at K − 1 and the children of
each parent are exactly kids(parent); each level's R2 file is bound to that level's assembly; the leaves of each cover
cell (passing cells and failing cells not split) tile its part of D^κ, and the cover cell is certified when all pass.

## 7. What is left open

1. **The run itself** (task 9) is not started, by the brief.
2. **ℱ dominates the cost** (§5). Two cheaper settings are prepared and not measured on the whole cover: n_xc = 4
   (halves the coarse tier, at the price of coarser x pieces for the couplings), or the couplings at 2⁻⁵ (`--coarse 5`,
   about a quarter of the coarse boxes). Whether the slack allows either is a question for the run's first R2 pass, not
   for this report; the tightest cell's behaviour is in §4.
3. **cpfmod2's sub-box split** (WPCPF_SPLIT, near v = 1/2 and at the axis) is not used. That is valid (the split is a
   tightening) but ℱ may be looser there than p1A's; if cells near v = 1/2 fail on ℱ, adding it is the remedy.
4. **The m = 0 couplings** are in the coarse tier by default; `--m0 fine` is implemented and not measured.
5. **Refinement below level 0 recomputes only the fine tier.** A cell that fails because of a coarse coupling will not
   pass by splitting; it needs a finer coarse tier (`--coarse-lo`, or a second coarse grid), which the driver supports
   at level 0 only. `split.json` records the failing cells so this can be seen after the first pass.
6. **x refinement** happens only through `--nx-mult` at a split; there is no per-piece refinement in x.
7. **Test coverage was small**: one cell through the whole pipeline (§4), eight cells through the geometry, one resume
   test. The census of chart boxes (§5) is a float count of the planning rule over all 26,713 cells, not a planning run.
8. **The cpl.unscale step** (LEMMA.md Remark 2) is covered by a surplus elsewhere in cpl; recorded, not repaired.



## 8. State at the stop, and how to resume (notes for whoever picks this up)

Every process I started has ended; nothing of mine is running. Nothing under `wpdp/` or any other agent's directory was
written or signalled.

| directory (under `wpe2/test/`) | what is in it | state |
|---|---|---|
| `T1` | cell 14049, chunk-coarse 8: fine and cM done | cF never finished (killed by its timeout, §4.3); superseded by T1b; keep for the reproducibility comparison |
| `T1b` | cell 14049, chunk-coarse 1: L00 fine, cM, cF, `assembled.npz`, R2 at s = 1, 1.05, 1.1, 0.88, `diag.json`, `ptcheck.json`, `swap_s1.json`, `verify_s1.json` (certified) | L01 planned from the s = 0.88 split: fine chunks 0, 1 of 4 complete |
| `T8` | the eight test cells, geometry only (`plan.npz`, `coarse_c6.npz`) | no chunk computed |
| `run/E1A` | does not exist | the full run is not started |

To finish the level-1 test (about 120 CPU-s, from `wpe2/`):

    RUN=$PWD/test/T1b bash run/11_loop.sh fine 1
    JOB_TIMEOUT=1200 code/job.sh python3 code/e2.py assemble test/T1b --level 1
    JOB_TIMEOUT=1200 code/job.sh python3 code/e2.py r2 test/T1b --level 1 --s 0.88
    JOB_TIMEOUT=1200 code/job.sh python3 code/e2.py verify test/T1b --s 0.88

(`verify --s 1` must not be rerun on T1b after that: L01 exists only for s = 0.88, and verify at s = 1 would stop at L01
for want of an R2 file there.) Then, in the order I would have done them: the resume test on T8 (`JOB_TIMEOUT=150
code/job.sh python3 code/e2.py work test/T8 fine`, check that no chunk is partial, then `code/e2dl.py 900 work test/T8
fine` to see the deadline stop, then `work test/T8 fine --max-chunks 1` to see the skip); a second cell through the whole
pipeline at the run's own settings, cell 2231 near v = 1/2 (`code/e2.py init test/T2 --cover … --cells 2231 --nx 16
--nxc 8 --coarse 6 --m0 coarse --chunk-cells 2 --chunk-coarse 4 --blocks p1A`, then `RUN=$PWD/test/T2 bash
run/11_loop.sh` fine, cM and cF at level 0, assemble, r2 at s = 1 and 1.05, `test/ptcheck.py test/T2`), about 1,000
CPU-s; then the run itself per §6. `NOTES.md` carries the same state with times.

**Time and CPU used.** Selftests about 340 CPU-s (unit 0.1, vert 2.9, c27 274, plus a c27 job killed by the cgroup OOM
killer when another agent's 11.5 GB process filled the cgroup); T1 about 820 CPU-s (of which about 670 in the killed cF
chunk); T1b about 1,330 CPU-s (fine 58, cM 404, cF 741, level 1 116, R2 and diagnostics a few); the near-point check
about 450; in all about 3,000 CPU-s, 0.8 CPU-h, against the brief's four. Every job went through `code/job.sh`, one at a
time, the largest VmHWM 568 MB.

## 9. Files and md5s

`wpe2/code/code.md5` (md5 46517fa0f3c7ff8c9704395fbb402b19) lists all 129 files under `code/`. My own files:

| file | md5 |
|---|---|
| `code/cplv.py` | 413ec1395ae19739b5c75e6d771132e4 |
| `code/cplv_test.py` | 89b0cee00cca56c70a77ab7c10eaf2ae |
| `code/e2.py` | 71fb57dbb628fec86ee34e84d8805614 |
| `code/e2prov.py` | 7fdfb503c2d6e31c7e41719bdff3e279 |
| `code/e2dl.py` | a841f1b4022cada255c7c544c1f16974 |
| `code/e2diag.py` | 19460513418b74274807f57383ddcf5f |
| `code/job.sh` | da13b3a60800633722f339525eb3caa5 |
| `LEMMA.md` | 962470c1ac7fd1a40e710d878ce91f95 |
| `run/README.md` | 23fecb60bbc7e3df7f85ef9d589db586 |
| `run/env.sh`, `00_init.sh`, `10_work.sh`, `11_loop.sh` | a14cabab, 23bbadb1, 72f6f433, 6cd8293f |
| `run/20_assemble.sh`, `30_r2.sh`, `40_split.sh`, `50_verify.sh` | 2e0bcc06, 9fd6e827, e49d9465, ef08cb05 |
| `test/ptcheck.py`, `cmpstub.py`, `cmpF.py`, `swap.py`, `repro.py` | e4c567e9, 656dc197, 31078ea5, 44dce875, f640a445 |

The engine digest recorded by every test run (md5s of e2.py, e2prov.py, cplv.py and the copied cpl, cpf, gf, r2, prov0,
bg files) is 8b72f96f…; e2dl.py and e2diag.py are not part of it, by design (they change no number). The run scripts
were changed after the T1b jobs that used them (chunk-coarse 8 → 4 in `00_init.sh`, the loop's per-part mode); the
versions listed here are the final ones and are what T1b's level-1 loop ran, except `00_init.sh`, which no test ran.
