# WPE-K: rates for package E that hold between the nodes at less φ than R1c

*Fixed copy by R-WPE-K, 2026-12-11: the fixes of `S/reader/reviews/R-WPE-K.md` applied to `notes/reports/WPE-K.md`
(md5 6c584e14); nothing else is changed.*

Builder WPE-K, 2026-12-11, for the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of
Vacuum Spacetimes". The task is the brief `S/brief_wpek.txt`: build rates that are admissible between the nodes at less φ
than WPE's R1c, measure them in float on the stub, say what κ and κ′ do, run the best candidate per case through WPE's
evaluator, and state what the per-cell proof needs from WP-D.

S is the session scratchpad. Everything this package wrote is in `S/wpek/` (§12); this report is
`S/reader/reports/WPE-K.md`. No repository file was edited, added or committed. Nothing in `method/`, `drive/`,
`extracted/` or `recovered/` was read. No other agent's directory was written to.

**Inputs read:**
- `chapters/87-ten-l5.md` (md5 134adfed). The parts used are def:tl5-wg-domains (2109–2114) and sec:tl5-hf-rates
  (3826–3975: def:tl5-hf-rates, the remark after it, lem:tl5-hf-allocation, prop:tl5-hf-linear, rem:tl5-hf-weight).
- WPE's report, `S/reader/reports/WPE.md` (md5 ccb0a5f7), the copy the brief names. The repository copy
  `notes/reports/WPE.md` (98e9ef30) is the one R-WPE reviewed.
- R-WPE's review, `notes/reviews/R-WPE.md` (md5 d7aac279).
- WPE's code in `S/wpe/` (`m/`, `r1/`, `r2/`, `lib/`, `ev/`, `NOTES.md`).
- R-WPE's fixed test `S/rwpe/code_fix/ratetest.py` (md5 a36621f0), called R2 below.

Repository HEAD was a572cfcd when this work started and 76c11577 when it ended; the brief names 75f7db20. Chapter 87 did
not change.

**Labels.**
- **FLOAT**: a reading of the evaluator's float data, or of the stub that interpolates it. A FLOAT number is never a
  bound.
- **(computed)**: run here. **(read)**: taken from a file. **(estimated)**: extrapolated from measurements.
- **proved**: a lemma with its proof given in §3. The lemmas are exact statements about the stub and the text's
  condition. Every number they are applied to is FLOAT.

Nothing in this report proves admissibility for the text's 𝔅_N. That needs WP-D's enclosures, which do not exist yet.
What is proved is (a) that the tests used here imply what they are said to imply and (b) the implications behind the
floors of §4.4 (Props. 5 and 6). The floor values themselves are optima of float LPs (FLOAT), not proved bounds.

## Summary

**In plain words.**
- **At (1, D_A) the rate cost goes away.** The new rates V0 are admissible between the nodes on the stub, certified cell
  by cell by R-WPE's fixed test.
  - Through WPE's evaluator they move f and ϱ by **+0.057** decades against B0. R1c depth 2 moved them by −0.195 and
    −0.320. At D_A the deltas against B0 include the strip [u_N, u*], which V0's φ covers and B0's does not: about
    0.035 decades at (1, D_A) and 0.025 at (2, D_A) (estimated; R-WPE m3, §7).
  - With a 1 % rate margin (V0x) the move is still **+0.021**.
  - The margin of element (2,1) that the brief quotes (0.22 decades after R-PHI-C's allowance) therefore no longer loses
    WPE's depth-2 cost. It was not measured jointly with W-DEC's W here. All FLOAT.
- **The same holds in the other three cases.**
  - V0's Φ is at or below R1's: −0.44, −0.90, −0.00 and −0.66 % at (1, D_A), (2, D_A), (1, D*) and (2, D*). That is 6.5
    to 8.0 % below R1c depth 2.
  - Through the evaluator, against B0: +0.057, +0.033, +0.747, +0.319.
  - Against R1c depth 2: +0.252, +0.198, +0.625, +0.478.
  - A 1 % margin costs 0.037, 0.029, 0.080 and 0.054 decades, slightly less than R1c's.
- **How.** V0 is the τ-LP of WPE's R1 with two changes:
  - it is constrained at every vertex of the arrangement of grid lines and knot lines, not only at the nodes;
  - it has knots at the τ-values where the binding constraints read.

  Its rates are then certified by R2 on an adaptive cover: split every failing cell. Every cell passes in every case, and
  interval Cholesky agrees on every cell. By Lemma 2, that puts λ ≤ 1 at every point of D^κ on the stub.
- **Where R1c's cost came from** (§2, measured at (1, D_A)).
  - On a fixed cover the inner polygons cost 3.0 % of Φ against the exact cell optimum, at every resolution: uniform
    depth 1, depth 2 and pointwise.
  - The exact optimum on the uniform cover is +9.3 % over R1 at depth 1 and +3.4 % at depth 2. R1 is itself an
    inner-polygon solution at the nodes, so these are the cover's cost net of R1's own polygon loss; if that loss is the
    3.0 % measured at every other resolution (it was not measured at the nodes), R1c's whole excess over R1, 12.6 % and
    6.5 %, is the uniform cover's (estimated).
  - Kelley's cutting planes remove the polygon part exactly on a fixed cover. An adaptive cover removes the cover part.
- **The price is cells.** V0's covers have 26,713, 23,324, 50,239 and 46,437 cells, down to depth 6, 5, 9 and 5. R1c
  depth 2's uniform covers have 12,743 cells at D_A and 22,656 at D*.
  - V0 fails the uniform depth-1 and depth-2 covers in every case. It must: no rate on its knots below Φ 20.31 passes
    uniform depth 1 at (1, D_A) (Prop. 5), and that is more than R1c depth 2's Φ. R1c depth 2 fails depth 1 there too
    (774 cells).
  - For a uniform depth-2 cover the cheapest rate is K2, the exact cell optimum by Kelley's planes. Its Φ is +3.44 %
    over R1 at (1, D_A), against R1c's +6.51 %, and +3.29 % at (2, D_A), against R1c's +6.09 %.
  - Through the evaluator K2 gives −0.085 and −0.084 against B0, and +0.110 and +0.081 in f against R1c depth 2. It was
    not run at D*.
- **One finding against V0: the cubic data models.**
  - Between the nodes, under R-WPE's cubic-in-v and bicubic interpolants, V0's sup λ is 1.022 at (2, D_A), 1.012 at (1,
    D*) and 1.027 at (2, D*). At (1, D_A) it is 0.9962.
  - Under the multilinear and log-multilinear models it is below 1 everywhere.
  - R1c depth 2 stays below 1 under all four models in all four cases.
  - The excursions sit where V0 is tight and the cubic interpolant rises 1–3 % above the multilinear one between v-nodes.
    Only WP-D's enclosures can say which is nearer the truth.
  - V0c is V0 scaled to pass all four models on the lattice. In f it gives −0.032, +0.651 and +0.172 against B0 at
    (2, D_A), (1, D*) and (2, D*), and +0.133, +0.529 and +0.331 against R1c depth 2.
  - At (2, D*) the scale used, 1.0272, is short: V0's cubic-in-v sup there is 1.0272047, and V0 × 1.0272 has cubic-in-v
    sup 1.0000046 at one lattice point (R-WPE-K). The scale that passes all four is 1.02721 (cubic-in-v 0.99999, bicubic
    0.99719). It lowers f and ϱ by about 5 × 10⁻⁵ decades (estimated): +0.1721 against B0, +0.3307 against R1c depth 2.
  - That costs 0.065, 0.096 and 0.147 decades against V0. Each is the 1 %-margin cost times the percentage scale, so f is
    linear in the scale over this range (FLOAT).
- **The floor.** No rate on V0's knots that passes R2 on any cover has Φ below 18.059 at (1, D_A) (Prop. 6; a float LP).
  V0 is 3.0 % above it. The rates at the floor could not be certified on a cover of 150,000 cells: they are tight at too
  many points for the stub's corner enclosures.
- **κ, κ′.** The stub's matrices do not depend on κ; only τ, the tilt and D^κ do.
  - Rates built at κ = κ′ = 1/100 lose their slack when κ = κ′ moves either way (R1c depth 2: node λ 1.004 at 1/400,
    1.185 at 1/25); raising κ′ alone gives them more.
  - Rebuilt at another κ, Φ falls as κ grows: −2.0 % at 1/50, −4.3 % at 1/25, −12.4 % at 1/10, −49 % at 1/4. Almost all
    of it is in Φ_o, and κ rather than κ′ carries it.
  - That is not a free gain: D^κ shrinks (811 → 549 nodes at 1/4), and about twenty of the evaluator's quantities use κ
    (§6). As the brief asks, no other package was changed, so the evaluator was not re-run at another κ.
- **What WP-D's enclosures must satisfy** (Lemma 8, §8). On V0x's cover, a cell piece still passes with WP-D's inputs
  when:
  - the upper-end matrix is within δ|𝔐̄| of the stub's;
  - Ē is within a factor 1 − ε;
  - λ + δρ(|G|) ≤ 1 − ε.

  The tightest cell allows δ = 1.000 % or ε = 0.990 % in all four cases (both are the 1 % margin itself), and half the
  cells allow over 2 %. With Ē unchanged, a uniform relative widening of every input's upper end by 0.199 % is enough
  (§8: this uses that 𝔅's negative diagonal entries never share an entry of 𝔐̄ with a coupling term).
- **Proved, and not.**
  - Lemmas 1–4 and 7–8 and Props. 5–6 are proved in §3. They make the cell test imply admissibility at every point on the
    stub, keep a pass under refinement (for nested enclosures, such as the stub's), and give the floors (as
    implications; the floor values are float LP optima).
  - Every number is FLOAT. The stub is not an enclosure of the text's 𝔅_N, and no rate here is proved admissible until
    WP-D's enclosures exist.

**Per case (FLOAT; the four models are R-WPE's, on a 4 × 4 lattice per grid rectangle, which at D_A stops at the last u
node, not at u*; "R1c d2" is WPE's R1c at depth 2).**

| | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| best candidate | V0 = VL4~kc on its own cover | V0 (V0c = × 1.0225 for the cubic models) | V0 = V~kc on its own cover (V0c = × 1.0121) | V0 = V~kc on its own cover (V0c = × 1.0272; × 1.02721 needed, §5) |
| λ_max at the nodes | 0.995724 | 0.993844 | 0.991232 | 0.996900 |
| sup λ between the nodes: lin / geo / cubv / cub | 0.99676 / 0.99663 / 0.99624 / 0.99624 | 0.99401 / 0.99397 / **1.02246** / **1.02246** | 0.99763 / 0.99434 / **1.01209** / **1.00986** | 0.99710 / 0.99708 / **1.02720** / **1.02432** |
| sup λ on the stub over all of D^κ (cells, Lemma 2) | ≤ 0.9999996 | ≤ 0.999998 | ≤ 0.99999988 | ≤ 0.999999 |
| R2 on its own cover: cells (max depth), fail | 26,713 (6), 0 | 23,324 (5), 0 | 50,239 (9), 0 | 46,437 (5), 0 |
| Φ (Φ_o + Φ_i) | 9.0791 + 9.5258 = 18.6049 | 7.2823 + 8.1362 = 15.4185 | 19.7762 + 16.8355 = 36.6118 | 13.3119 + 13.2270 = 26.5389 |
| φ cost against R1 / R1m / R1c d1 / R1c d2 | −0.44 / −1.80 / −11.59 / −6.52 % | −0.90 / −2.46 / −11.17 / −6.59 % | −0.00 / −1.61 / −13.25 / −7.29 % | −0.66 / −2.58 / −13.04 / −7.97 % |
| log₁₀ f, log₁₀ ϱ | −19.55312, −19.40319 | −18.48440, −18.36337 | −25.93576, −25.76713 | −23.35794, −23.35502 |
| Δf, Δϱ against B0 | +0.0571, +0.0571 | +0.0328, +0.0328 | +0.7468, +0.7468 | +0.3190, +0.3190 |
| Δf, Δϱ against R1c d2 | +0.2518, +0.3768 | +0.1981, +0.3072 | +0.6253, +0.6253 | +0.4775, +0.4775 |
| cost of a 1 % margin (V0 → V0x), decades of f and of ϱ | 0.0365 | 0.0290 | 0.0795 | 0.0540 |
| V0c: Φ against R1c d2; Δf against B0 / R1c d2 | — (not needed) | −4.49 %; −0.0324 / +0.1329 | −6.17 %; +0.6506 / +0.5291 | −5.46 %; +0.1722 / +0.3307 at × 1.0272 (× 1.02721: ≈ +0.1721 / +0.3307, estimated) |
| WP-D budget on V0x's cover: min δ, ε | 1.000 %, 0.990 % | 1.000 %, 0.990 % | 1.000 %, 0.990 % | 1.000 %, 0.990 % |

**Costs.** 7,284 CPU-s logged, about 2.0 CPU-hours (§10). 2,088 of them are 14 evaluator runs: 106–115 CPU-s each at
D_A and 194–208 at D*. No job exceeded 1,846 MB, the evaluator at D*. Every job ran at nice 19, one at a time, under the
brief's preamble.

## 1. Setup, switches and reproductions

The rate test is R-WPE's fixed `ratetest.py`, copied to `S/wpek/ratetest.py`. The copy changes only the library path. It
also appends `set_kappa(kap, kapp)`, whose default (1/100, 1/100) is WPE's setting.

`S/wpek/lib/` holds byte copies of `S/wpe/lib/` (slabg 1b490b28, phi 82d0cd91, provider 1e8ab12f, ball 379625b6). The
helper modules `S/g0*` are reached through symlinks with `PYTHONDONTWRITEBYTECODE=1`.

The evaluator is WPE's `ev/levelM_wpe.py` (md5 910f5f3e), copied to `S/wpek/ev/` with WPE's `ceq.py` (4e52c6af) and WPE's
chain scripts. Only the output directory changed. It is run as WPE ran it: `chainR.sh` with `WPE_PHI=<file>
WPE_PHIMODE=tau`, one case at a time, on the case lines of WPE §5.

**Switches.** Every new construction sits behind a switch whose old setting reproduces WPE:

| switch | old setting | reproduces (checked) |
|---|---|---|
| `cand.py` constraint set (`R1`, `V`, `L<s>`, `VL<s>`), knots `~k<n,m,c>`, margin `@`, polygons `!o/!t/!k` | `R1`, knots `n`, no margin, inner polygons | WPE's `r1/phi_1A_t.npz` rates to rel. diff 0, node λ 0.998783 (t_wpek) |
| `r1ca.py --kelley K`, `--knots`, `--d0/--dmax` | K = 0, knots `n`, d0 = dmax = 1 | WPE's R1c depth 1 rates (rel. diff < 10⁻¹²) and its R2 max 0.9970788 on 3,233 cells (t_wpek) |
| `ratetest.set_kappa` | (1/100, 1/100) | τ₁, τ₂ and the diagonal coefficients bit for bit (t_wpek) |
| `r2cover.py --d0 --dmax` | d0 = dmax | a uniform cover, as WPE's |
| evaluator input | `WPE_PHI` = WPE's `r1/phi_1A_c2p.npz` | a levelV json **byte-identical** to WPE's R1c depth 2 record (md5 849faf0c): log₁₀ f −19.80495, ϱ −19.77995; 113.5 CPU-s, 1,056 MB |

All four cases share the case data of WPE: `S/wpe/ev/wpe_s<seed>_4_<u*>_<μ>.npz`, read in place. The chosen pair (ϑ₁, ϑ₂)
is the one of the B0 record.

## 2. Where R1c's φ goes (FLOAT, computed, (1, D_A))

R1c's LP asks each cell's pair (α_ℓ, β_ℓ) to lie in the **inner polygon** of the cell's admissible set
K_ℓ = {(A, B) ≥ 0 : D_ℓ(A, B) − 𝔐̄_ℓ ⪰ 0}. That polygon is the chords between the ray points at the evaluator's 21
slopes. K_ℓ itself is convex and closed upwards, and it is larger. The chords cost φ wherever the binding pair falls
between two rays.

Lemma 4 gives the opposite approximation: tangent cuts at the same ray points contain K_ℓ. **Kelley's method** starts
from the cuts and adds cuts at each round, at the pairs where the current rates fail. That converges to the exact cell
optimum, with the cut LP's value as a floor at every round (`r1ca.kelley_run`).

| rates | cover | Φ | vs R1 | gap to its floor |
|---|---|---|---|---|
| R1 (WPE) | nodes only | 18.6871 | 0 | — |
| R1c d1 (WPE) | uniform depth 1, 3,233 cells | 21.0429 | +12.61 % | — |
| **K1**: Kelley, node knots | uniform depth 1 | 20.4212 | +9.28 % | 0.005 % (floor 20.42019) |
| K1c: Kelley, knots c | uniform depth 1 | 20.3109 | +8.69 % | 0.006 % (floor 20.30972) |
| R1c d2 (WPE) | uniform depth 2, 12,743 cells | 19.9032 | +6.51 % | — |
| **K2**: Kelley, node knots | uniform depth 2 | 19.3306 | +3.44 % | 0.005 % (floor 19.32967) |
| V0 = VL4~kc (inner polygons at points) | adaptive, 26,713 cells | 18.6049 | −0.44 % | — |
| pointwise Kelley floor, knots c (V~kc!k) | every cover | ≥ 18.0593 | −3.36 % | — |

The polygon factor is the same at every resolution:
- 21.0429 / 20.4212 = 1.0304 at uniform depth 1;
- 19.9032 / 19.3306 = 1.0296 at uniform depth 2;
- 18.6049 / 18.0593 = 1.0302 pointwise.

This is of the size of the gap between chords and tangents at slopes 10^0.4 apart: on the model set xy ≥ 1 a pair may
need up to 2.7 % to reach K from either (computed, §3); the measured 3.0 % is larger, so the model does not account for
all of it. K1 and K2 are +9.3 % and +3.4 % over R1, which V0 does not pay. R1 is itself an inner-polygon solution at the
nodes, so those figures are the uniform cover's cost net of R1's own polygon loss; if that loss is ≈ 3 %, as at every
resolution measured, R1c's whole excess over R1 (12.6 % and 6.5 %) is the cover's (estimated).

Two more facts:
- **Knots matter, and are cheap.** The knots `c` are the evaluator's nodes plus the τ-values v_j + κ(u_N + 10) and
  u_i + κ′(v* − ½) at which R1's binding constraints read the rates. They lower the pointwise optimum below R1 (V~kc
  18.6036 against V 18.7767) and save 0.5 % on the uniform depth-1 cover (K1c against K1).
- **The vertices carry the pointwise program.** On the stub, V alone (3,213 points at node knots) and VL4 (15,740)
  differ by 0.004 % in Φ. The binding points are the vertices of the arrangement: where a grid line meets a knot line,
  so that a multilinear input and a PL rate both turn.

## 3. The lemmas the candidates rest on (proved)

Notation as in WPE §1. A cell ℓ of a cover of D^κ carries three things for each leaf piece:
- 𝔐̄_ℓ, symmetric with off-diagonal entries ≥ 0: the upper-end matrix R2 forms;
- Ē_(o,ℓ), Ē_(i,ℓ), diagonal and ≥ 0: the lower ends, clipped at 0, which def:tl5-hf-rates allows since E_o, E_i ≥ 0;
- the exact τ-ranges [τ₁⁻, τ₁⁺], [τ₂⁻, τ₂⁺] of the cell.

For a pair (A, B) ≥ 0 write D_ℓ(A, B) := (A + κB)Ē_(o,ℓ) + (B + κ′A)Ē_(i,ℓ) and
K_ℓ := {(A, B) ≥ 0 : D_ℓ(A, B) − 𝔐̄_ℓ ⪰ 0}. R2 passes on ℓ when its certificate satisfies λ_ℓ ≤ 1 at (A, B) = (α_ℓ, β_ℓ).
Here α_ℓ = (1 − ϑ₁) · min a_o over [τ₁⁻, τ₁⁺], rounded down, and β_ℓ likewise (WPE §3.4 with R-WPE's fix). The
certificate is a vector x > 0 with 𝔐̄_ℓ x ≤ λ_ℓ D_ℓ x, computed with outward rounding.

**Lemma 1 (PSD and the nonnegative orthant).** Let U be symmetric with nonpositive off-diagonal entries. If nᵀUn ≥ 0 for
every n ≥ 0, then xᵀUx ≥ 0 for every real x.

*Proof.* Since U_kl ≤ 0 off the diagonal and x_k x_l ≥ −|x_k||x_l|,
xᵀUx = Σ_k U_kk x_k² + Σ_(k≠l) U_kl x_k x_l ≥ Σ_k U_kk |x_k|² + Σ_(k≠l) U_kl |x_k||x_l| = |x|ᵀU|x| ≥ 0. ∎

So for D − 𝔐 the text's condition (for n ≥ 0) and positive semidefiniteness are the same thing, as the remark at
87:3888–3892 says. The lemmas below use PSD.

**Lemma 2 (cells give points).** Let p be a point of the cell. Suppose that at p:
- 𝔐(p) ≤ 𝔐̄_ℓ entrywise;
- ℰ_o(p) ≥ Ē_(o,ℓ) and ℰ_i(p) ≥ Ē_(i,ℓ);
- τ₁(p) and τ₂(p) lie in the cell's τ-ranges.

If R2 passes on ℓ, the hat rates satisfy eq:tl5-hf-admissible at p.

*Proof.* From x > 0 and 𝔐̄_ℓ x ≤ λ_ℓ D_ℓ x ≤ D_ℓ x, the symmetric Z-matrix D_ℓ − 𝔐̄_ℓ is diagonally dominant after
scaling by x, so it is PSD (Gershgorin). At p, â_o(τ₁(p)) ≥ α_ℓ and â_i(τ₂(p)) ≥ β_ℓ. All coefficients and diagonals are
nonnegative, so for n ≥ 0 nᵀ((â_o + κâ_i)ℰ_o(p) + (â_i + κ′â_o)ℰ_i(p))n ≥ nᵀD_ℓ(α_ℓ, β_ℓ)n ≥ nᵀ𝔐̄_ℓ n ≥ nᵀ𝔐(p)n. ∎

This is lem:tl5-hfxi-rates (a) read pointwise. **On the stub the hypotheses hold at every point of every cell**, for
each leaf piece as the stub reads it:
- The stub's inputs are multilinear in (u, v) on each grid rectangle. Their range over a box is therefore the range of
  their four corner values, and that is the stub's cell enclosure (computed in float and widened by two outward ulp
  steps, which absorb the rounding of the interpolation).
- Every coupling input is ≥ 0: mv, P0–P3, Q11 and √c Ω̂³ on all four grids. So are the off-diagonal entries of 𝔅 and Eo4,
  Ei4 (`chk_inputs.py`, computed; the minima over the four grids are 0, 2.7 × 10⁻¹¹,
  1.6 × 10⁻¹¹, 0.177, 3.2 × 10⁻¹², 0, 0). Convex
  combinations of corners keep these signs.
- 𝔅's diagonal can be negative (min −0.0015 at (1, D_A), −5.4 at (1, D*)). It enters 𝔐 linearly.
- eq:tl5-hf-bn with eq:tl5-hfxi-recursion is a sum of products with nonnegative coefficients. So 𝔐 is nondecreasing in
  every input, and 𝔐(p) ≤ 𝔐̄_ℓ.

Hence **a rate that passes R2 on any cover is admissible at every point of D^κ, on the stub.** Both sides are FLOAT: the
stub is not a bound of the text's 𝔅_N. The implication is exact.

**Lemma 3 (refinement keeps a pass).** If R2 passes on a cell, every cell inside it passes with the same certificate
vector.

*Proof.* A child box lies inside its parent, so on the stub its corner ranges lie inside the parent's. Hence
𝔐̄_child ≤ 𝔐̄_parent entrywise and Ē_child ≥ Ē_parent. Its τ-ranges lie inside the parent's, so α_child ≥ α_parent,
β_child ≥ β_parent and D_child ≥ D_parent. With the parent's x > 0:
𝔐̄_child x ≤ 𝔐̄_parent x ≤ λ_parent D_parent x ≤ λ_parent D_child x. ∎

The argument uses x rather than a spectral radius because 𝔐̄ may have negative diagonal entries. R2's own certificate on
the child uses the child's Perron vector, which is optimal up to rounding; WPE measured the over-read at ≤ 2.8 × 10⁻⁷.
The same argument with D scaled by s gives λ(s · rates) = λ/s, exactly up to the rounding of αs and βs (within 10⁻¹³,
measured by R-WPE-K); the V0x rows of §4.2 and §8 show it. "The scaling remark" below means this sentence.

**Lemma 4 (tangent cuts).** For every real vector x and every (A, B) ∈ K_ℓ,

    (A + κB) · xᵀĒ_o x + (B + κ′A) · xᵀĒ_i x ≥ xᵀ𝔐̄_ℓ x,

an inequality linear in (A, B).

Let t > 0 be a slope and D_t = Ē_o + tĒ_i, assumed positive. Let y be the top eigenvector of D_t^(−1/2)𝔐̄D_t^(−1/2), with
eigenvalue λ_t, and x = D_t^(−1/2)y. Then the ray point λ_t(1, t), in the tilted coordinates A′ = A + κB, B′ = B + κ′A,
satisfies the cut with equality. So the cut supports K_ℓ at the ray point when that point lies in the orthant. For
t > 1/κ or t < κ′ (five of the 21 slopes at each end) the ray point untilts to A < 0 or B < 0; the cut is still valid,
but it does not touch K_ℓ there.

*Proof.* The first part is xᵀ(D_ℓ(A, B) − 𝔐̄)x ≥ 0. For the second,
xᵀ𝔐̄x = yᵀD_t^(−1/2)𝔐̄D_t^(−1/2)y = λ_t yᵀy = λ_t xᵀD_t x = A′xᵀĒ_o x + B′xᵀĒ_i x. ∎

K_ℓ is convex and closed upwards. WPE's inner polygon (the chords between ray points and the two half-lines) lies inside
K_ℓ, so its rows are sufficient and conservative. The tangent cuts at the same ray points contain K_ℓ, so their rows are
necessary and relaxed.

How far apart the two are depends on the spacing of the slopes. The evaluator's 21 slopes are 10⁻⁴, …, 10⁴, a factor
10^0.4 apart. On K = {xy ≥ 1}:
- the chord between two neighbouring ray points has its midpoint at xy = 1.054;
- the two tangents meet at xy = 0.949;
- so a pair may need scaling by up to 2.7 % to reach K from either, and 5.4 % to move from one to the other (computed).

`t_wpek` checks the cuts on random symmetric 6 × 6 matrices (2 cells × 3 pieces, 9 slopes):
- no admissible pair of a 121 × 121 grid violates a cut;
- the cuts are tight at the ray points to 1.4 × 10⁻¹⁵;
- negative control: they admit 92 inadmissible pairs.

**Proposition 5 (a floor on a cover).** Fix the knots and a cover 𝒞. Let LP_cut(𝒞) be WPE's cell LP (R1c) with each
cell's polygon rows replaced by tangent cuts at any vectors x. R1c's LP has auxiliaries α_ℓ ≤ â_o at the candidate
points of the cell's τ₁-range (its ends and the knots inside), and β_ℓ likewise. Then every PL rate on these knots that
passes R2 on every cell of 𝒞 has Φ_o(u_N) + Φ_i(v*) ≥ the value of LP_cut(𝒞). Here Φ_o(u_N) is the integral of a_o from
−10 to the last u node u_N (at D_A it leaves out the strip [u_N, u*]), Φ_i(v*) that of a_i from 1/2 to v*, and Φ in this
report is their sum.

*Proof.* Let the rate pass.
- The exact minimum of a PL function over an interval is attained at an end or at a knot inside. So
  α*_ℓ := (1 − ϑ₁) · min a_o over the τ₁-range is ≤ â_o at every candidate point, and β*_ℓ likewise.
- R2's α_ℓ ≤ α*_ℓ (rounded down), and D_ℓ is nondecreasing in (A, B). So (α*_ℓ, β*_ℓ) ∈ K_ℓ, and it satisfies every cut
  by Lemma 4.
- The knot values together with (α*_ℓ, β*_ℓ) are therefore feasible for LP_cut(𝒞), with the rate's own objective. ∎

Kelley's method adds cuts to LP_cut, so every round's value is such a floor (§4.3).

**Proposition 6 (a floor valid for every cover).** Fix the knots and a finite set of points of D^κ. Let LP_pt be the
pointwise program at those points with tangent-cut rows, the cuts taken from the stub's 𝔐(p), ℰ(p) at each point. Every
PL rate on these knots that passes R2 on some cover, adaptive or not, has Φ ≥ the value of LP_pt.

*Proof.* By Lemma 2, such a rate is admissible at every point of D^κ on the stub. So its values at τ(p) satisfy every
cut at every chosen point (Lemma 4 with the point's own matrices). The rate is therefore feasible for LP_pt, with its
own objective. ∎

Both floors are values of float LPs (HiGHS through scipy), so they are FLOAT numbers, not enclosures. A rigorous floor
would need the LP's dual solution rechecked in exact arithmetic. The implications themselves are exact.

**Lemma 7 (the chord with curvature; offered, not used).** Let F(s), s ∈ [0, 1], be a C² family of symmetric matrices
with F(0) ⪰ μD̂ and F(1) ⪰ μD̂ for a fixed D̂ ⪰ 0, and F″(s) ⪯ KD̂ for all s. Then F(s) ⪰ (μ − K/8)D̂ for all s.

*Proof.* Fix x. The function g(s) := xᵀ(F(s) − (1 − s)F(0) − sF(1))x has g(0) = g(1) = 0 and g″ ≤ k := K · xᵀD̂x. Then
ψ(s) = g(s) + (k/2)s(1 − s) has ψ″ ≤ 0 and ψ(0) = ψ(1) = 0, so ψ ≥ 0 on [0, 1] and g(s) ≥ −(k/2)s(1 − s) ≥ −k/8. So
xᵀF(s)x ≥ (1 − s)xᵀF(0)x + s xᵀF(1)x − k/8 ≥ (μ − K/8)xᵀD̂x. ∎

This is the "chord suffices" route: a pointwise program with a margin μ at the constraint points holds between them once
K ≤ 8μ. It needs an enclosure of the second derivative of D − 𝔐 along every segment between constraint points. The rates
are PL in τ, so their part vanishes between knot crossings, but 𝔐's part does not, since eq:tl5-hf-bn multiplies inputs.
No package computes such enclosures, while the cell route (Lemma 2) needs only the enclosures WP-D must supply anyway.
So the candidates are certified by cells, and the lemma is recorded for the case WP-D prefers derivatives.

**Lemma 8 (what a cell's pass tolerates).** On a cell piece let D > 0 be the diagonal D_ℓ(α_ℓ, β_ℓ). Let
G = D^(−1/2)𝔐̄D^(−1/2), λ = λ_max(G) and ρ = λ_max(|G|), where |G| is the entrywise absolute value. Suppose matrices
𝔐̄_P (symmetric, off-diagonal ≥ 0) and Ē_P satisfy:
- 𝔐̄_P ≤ 𝔐̄ + δ|𝔐̄| entrywise;
- Ē_(o,P) ≥ (1 − ε)Ē_o and Ē_(i,P) ≥ (1 − ε)Ē_i;
- λ + δρ ≤ 1 − ε.

Then D_P − 𝔐̄_P ⪰ 0, with D_P formed from Ē_P at the same rates.

*Proof.* For n ≥ 0 the three facts below give
nᵀ𝔐̄_P n ≤ nᵀ𝔐̄n + δ nᵀ|𝔐̄|n ≤ (λ + δρ) nᵀDn ≤ (1 − ε) nᵀDn ≤ nᵀD_P n.
- nᵀ𝔐̄n ≤ λ nᵀDn (Rayleigh quotient of G at D^(1/2)n).
- nᵀ|𝔐̄|n ≤ ρ nᵀDn (the same for |G| = D^(−1/2)|𝔐̄|D^(−1/2)).
- D_P ≥ (1 − ε)D, because the rates' coefficients are nonnegative.

So D_P − 𝔐̄_P is copositive, and it is PSD by Lemma 1. ∎

If 𝔐̄ ≥ 0 entrywise, then ρ = λ and the budget δ = (1 − λ)/λ is exact: 𝔐̄ + δ′𝔐̄ fails for any δ′ > δ. The selftest uses
this as its negative control (§9).

## 4. Candidates at (1, D_A) (FLOAT, computed)

### 4.1 Pointwise programs (`cand.py`)

The τ-LP of WPE's R1 (hat rates (1 − ϑ)a, read at τ₁ = u + κ′(v − ½), τ₂ = v + κ(u + 10), with the tilt, on D^κ), with
the constraint set and the knots changed. Its points are:
- **R1**: the nodes, with the evaluator's ray data.
- **V**: every vertex of the arrangement of the grid lines (u = u_i, v = v_j, and u = u* where the grid stops short) and
  the knot lines (τ₁ = a knot of a_o or u*, τ₂ = a knot of a_i), inside D^κ.
- **L4**: R1m's 4 × 4 lattice per grid rectangle, the strip to u* included.

At points other than nodes, the ray data are recomputed from the stub's interpolants at that point (21 slopes, as the
evaluator's).

| program | points | node λ | Φ_o + Φ_i | vs R1 | CPU-s |
|---|---|---|---|---|---|
| R1 (= WPE) | 811 | 0.998783 | 9.2741 + 9.4130 = 18.6871 | 0 | 0.8 |
| V | 3,213 | 0.995660 | 18.7767 | +0.48 % | 30.6 |
| L4 | 12,527 | 0.996507 | 18.7586 | +0.38 % | 117.6 |
| VL4 | 15,740 | 0.995566 | 18.7775 | +0.48 % | 12.4 |
| V@1.01 (λ ≤ 1/1.01 at the points) | 3,213 | 0.985802 | 18.9645 | +1.48 % | 1.4 |
| VL4@1.01 | 15,740 | 0.985708 | 18.9653 | +1.49 % | 14.5 |
| VL4+ch0.05 (no sawtooth deeper than 5 % in a_i) | 15,740 | 0.995739 | 19.0224 | +1.79 % | 13.2 |
| V~kc (47 + 70 knots) | 7,109 | 0.995758 | 18.6036 | −0.45 % | 72.7 |
| **VL4~kc** | 19,636 | 0.995724 | 9.0791 + 9.5258 = **18.6049** | **−0.44 %** | 23.1 (rays cached) |

Between the points, on R-WPE's four data models (an7.py, 12,526 lattice points, 811 nodes):

| rates | lin | geo | cubv | cub | points above 1 |
|---|---|---|---|---|---|
| R1 (WPE) | 1.04929 | 1.03581 | — | — | as R-WPE |
| VL4 | 0.99658 | 0.99648 | 0.99782 | 0.99782 | 0 |
| **VL4~kc** | **0.99676** | **0.99663** | **0.99624** | **0.99624** | 0 |
| VL4@1.01 | 0.98672 | 0.98662 | 0.98794 | 0.98794 | 0 |
| R1c d2 (WPE, `wpe:c2p`) | 0.99288 | 0.99288 | 0.99288 | 0.99288 | 0 |

### 4.2 Certification on an adaptive cover: the V family (`r2cover.py`, `r2check.py`)

Rates are fixed in advance (VL4~kc × (1 + m)). R2 is then run on the uniform depth-1 cover, and every failing cell is
split until it passes or reaches depth 12. One cell type needed care. The grid's first u-node is −9.999999999999998, so
`slabg` adds a sliver column [−10, u₀] of width 2 × 10⁻¹⁵ that `Cells.children` cannot split. `r2cover.kids` splits such
a cell along v only.

| m | leaves | depth histogram (0, 1, …) | Φ | vs R1 | CPU-s |
|---|---|---|---|---|---|
| 2 % | 10,746 | 30, 1968, 3831, 4309, 608 | 18.9770 | +1.55 % | 22.3 |
| 1 % | 15,555 | 27, 1710, 4087, 6918, 2609, 204 | 18.7910 | +0.56 % | 31.3 |
| 0.5 % | 19,650 | 26, 1602, 3838, 9150, 4426, 608 | 18.6980 | +0.06 % | 38.9 |
| 0.2 % | 23,411 | 25, 1553, 3393, 11235, 6332, 829, 44 | 18.6421 | −0.24 % | 47.4 |
| **0 (V0)** | **26,713** | 25, 1514, 3171, 12131, 8604, 964, 304 | **18.6049** | **−0.44 %** | 54.4 |

Every row passes R2 on all its leaves. V0 needs no margin: the inner polygons leave it inside K at most points, and the
cover finds the room.

**R2 on V0, re-run from the stored binary64 boxes (`r2check.py`):**
- *Own cover:* 26,713 cells, max λ 0.9999996, 0 failing; q50/90/99 0.9872 / 0.9975 / 0.9996. Interval Cholesky passes on
  all 26,713 cells, with 0 disagreements against the Collatz–Wielandt certificate. 89.6 CPU-s with Cholesky (184.5 for
  the whole job, with the uniform covers and the lattice below).
- *V0x = V0 × 1.01 on the same cover:* max λ 0.990099 (= 1/1.01 to the print). The margin scales as it must (to 10⁻¹³),
  since λ is 1/s for rates × s (the scaling remark after Lemma 3).
- *Uniform depth 1:* 1,706 of 3,233 cells fail (max 1.2466). *Uniform depth 2:* 3,603 of 12,743 fail (max 1.1630). Prop.
  5 says this must happen.
- *The stub pointwise* on an 8 × 8 lattice per rectangle (49,855 points): max 0.997048 at (−8.9466, 0.5405), none above
  1. That is consistent with Lemma 2.
- *Negative control:* R1 on the same lattice has max 1.073846 at (−2.0228, 2.4350), with 333 points above 1.

### 4.3 Kelley on uniform covers (`r1ca.py --kelley`)

| | rounds: LP floor | rates' max λ per round | final scale | Φ | R2 on the cover | CPU-s |
|---|---|---|---|---|---|---|
| K1 (d1, knots n) | 20.28397, 20.40929, 20.41630, 20.42019 | 1.0244, 1.0022, 1.00052, 1.000048 | 1.000048 | 20.4212 | 3,233 pass, max 0.9999999 | 95.7 (selftest) |
| K1c (d1, knots c) | 20.18070, …, 20.30972 | | | 20.3109 | all pass | 100.2 |
| K2 (d2, knots n) | 19.18952, 19.32191, 19.32717, 19.32967 | 1.0207, 1.0076, 1.00069, 1.000051 | 1.000051 | 9.2843 + 10.0464 = 19.3306 | 12,743 pass | 361.2 (804 MB) |

At each round the cuts are added at the rates' own pairs, at the minimum of the PL rate over each failing cell's τ-range
(`pl_min`). The rates are then scaled by max(1, max λ)(1 + 10⁻⁷), so the final rates pass by construction. The scale
needed fell below 1.0001 within three rounds.

### 4.4 Floors

- Prop. 5 (tangent cuts on a fixed cover) gives the floors 20.42019 (d1, knots n), 20.30972 (d1, knots c) and 19.32967
  (d2, knots n).
- Prop. 6 (cuts at points, valid for every cover) gives, at the 7,109 V points with knots c:
  - the tangent floor 17.9469;
  - Kelley rounds 17.94688, 18.05383, **18.05933**, with the rates' max λ at the points 1.0258, 1.0040, 1.00019.
- So every knots-c rate for the B0 pair (ϑ₁, ϑ₂) that passes R2 on any cover has Φ ≥ 18.059 (FLOAT LP, at the 7,109 V
  points). V0 is 3.02 % above that.
- Negative control: the floor's rates × 0.999 × bound/objective fail at 572 points (max 1.0012).

### 4.5 VK: the floor's rates on a cover (`vk.py`)

The pointwise Kelley rates have stub sup 1.000088 on the 8 × 8 lattice (151 points above 1). Scaled by 1.000088 × 1.003,
they have Φ 18.1151 (−3.06 % against R1). Their adaptive cover **did not converge**:
- 150,000 cells were reached with 112,622 leaves at depths ≤ 5, of which 27,003 still failed (max 1.0260); 278.7 CPU-s.
- Read at other margins (λ scales as 1/s), the same tree fails at 14,468 leaves for a margin of 0.5 %, 7,947 at 1 %,
  3,028 at 1.5 %, 1,123 at 2 % and 0 at 3 %. At 3 %, Φ is V0's.

The exact optimum is tight at very many points, and the stub's corner enclosures need cells finer than depth 5 there. So
the 3.0 % between V0 and the floor was not reached with 150,000 cells; a middle way is untried (§11.3). No evaluator run
was spent on VK.

### 4.6 Tried and dropped

- **Outer polygons** (`!o`). The convex region bounded by extended chords contains K, so its LP value is a floor, but it
  is loose: VL4!o gives 17.0337 (−8.8 %), against the tangent floor 17.9469. The tent between rays at 10^0.4 is wide. It
  was replaced by tangent cuts (Lemma 4).
- **R1c with dual-driven splitting** (`r1ca.py`, knots n). Rounds 21.0429, 20.9749, 20.8894, 20.7975, 20.7312 at about 10
  CPU-s and 60 split cells per round: −0.09 of Φ per round. It was killed after round 4 as too slow for the queue. The V
  family reaches 18.60 for 54 CPU-s.
- **Lemma 7** (curvature: the chord suffices between constraint points with a margin) needs second-derivative enclosures
  that no package computes. It is recorded, not used.

## 5. (2, D_A) and the D* cases (FLOAT, computed)

**(2, D_A)**, VL4~kc (19,636 points, 196 CPU-s, 1,055 MB):
- node λ 0.993844; Φ 7.2823 + 8.1362 = 15.4185;
- *sup between the nodes*: lin 0.99401, geo 0.99397, **cubv 1.02246, cub 1.02246** (102 and 81 lattice points above 1).
  The worst points are (−2.0228, 2.0654), then (−2.9182, 2.1956) and (−2.8477, 2.1956);
- *own cover*: 23,324 leaves (depths 25, 1606, 3297, 10449, 7927, 20), max λ 0.999998, interval Cholesky on all 23,324,
  0 disagreements, q50/90/99 0.9892 / 0.9968 / 0.9996;
- *uniform depth 1*: 1,622 of 3,233 fail (max 1.1980); *depth 2*: 3,126 of 12,743 fail (max 1.0906);
- *stub 8 × 8*: max 0.994069 at (−9.3454, 3.4922), none above 1;
- *V0x on its own cover*: max 0.990097;
- *negative control*: R1 on the 8 × 8 lattice has max 1.118993, with 854 points above 1.

**The cubic excursion is V0's, not the data's alone.** R1c depth 2 at (2, D_A) has sup 0.98822 under every model, with no
cubic excursion. V0 is tight (λ ≈ 0.994) on stretches where the cubic-in-v interpolant of the evaluator's node data rises
2–3 % above the multilinear one between v-nodes: the worst point at the last u-column, the next ones at v = 2.1956,
u from −3.06 to −2.85.

Which interpolant is nearer the truth is not knowable from node floats. It is exactly what WP-D's cell enclosures will
decide. Two readings follow:
- if WP-D's enclosures are near the multilinear stub, V0 stands;
- if they are near the cubic models, V0c = V0 × 1.0225 is the candidate: sup ≤ 1 under all four on the lattice, Φ 15.765,
  −4.5 % against R1c depth 2.

V0c through the evaluator (r/phi_2A_V0c.npz, 111.3 CPU-s, 1,056 MB):
- log₁₀ f = −18.54961 and ϱ = −18.42857; the pair and x are unchanged (x 0.25);
- −0.0324 / −0.0324 against B0;
- **+0.1329 / +0.2420** against R1c depth 2.

So covering the cubic models costs 0.065 decades against V0, and V0c stays well above R1c depth 2 with or without its own
margin. With the margin the cost is about another 0.029, estimated from V0 → V0x.

**(1, D*) and (2, D*).** These use the vertex program V~kc without the lattice. At D_A the lattice added 0.007 % to Φ,
and leaving it out keeps the LP under 800 MB: VL4~kc took 1,055 MB at D_A, and D* has 1.8 times the cells. The knots are
[88, 70]; there are 13,031 points; R2 runs on an adaptive cover from uniform depth 1, as at D_A.

| | (1, D*) | (2, D*) |
|---|---|---|
| node λ | 0.991232 | 0.996900 |
| sup between the nodes: lin / geo / cubv / cub | 0.99763 / 0.99434 / **1.01209** / **1.00986** (10 / 9 points above 1, at u = −1.1554, v 2.29–2.39) | 0.99710 / 0.99708 / **1.02720** / **1.02432** (366 / 328 points, worst (−1.5442, 1.4265), interior) |
| R1c depth 2 under the four models (`wpe:c2p`) | 0.98859 in all four, none above 1 | 0.99200 in all four, none above 1 |
| Φ (Φ_o + Φ_i) | 19.7762 + 16.8355 = 36.6118 | 13.3119 + 13.2270 = 26.5389 |
| against R1 / R1m / R1c d1 / R1c d2 | −0.00 / −1.61 / −13.25 / −7.29 % | −0.66 / −2.58 / −13.04 / −7.97 % |
| own cover: leaves (made), depths | 50,239 (66,545), 31, 3488, 4086, 13763, 20428, 3343, 2179, 1534, 935, 452 (to depth 9) | 46,437 (61,476), 28, 3310, 4997, 13697, 17005, 7400 (to depth 5) |
| R2 on its own cover, interval Cholesky | max 0.99999988, 0 fail; Cholesky 50,239 pass, 0 disagree | max 0.999999, 0 fail; Cholesky 46,437 pass, 0 disagree |
| uniform depth 1 / depth 2 | 2,223 of 5,738 fail (max 1.2514) / 4,787 of 22,656 (max 1.1046) | 2,417 of 5,738 (max 1.2589) / 4,615 of 22,656 (max 1.1116) |
| stub 8 × 8 (90,131 points) | max 0.997630 at (−1.1554, 2.2924), none above 1 | max 0.997204 at (−9.4191, 0.5), none above 1 |
| V0x on its own cover | max 0.990099 | max 0.990098 |
| negative control: R1 on the 8 × 8 lattice | max 1.157561, 237 points above 1 | max 1.176162, 1,250 points above 1 |
| V0c (sup ≤ 1 under all four models) | V0 × 1.0121: Φ 37.0548 (+1.21 % over R1, −6.17 % vs R1c d2) | V0 × 1.0272: Φ 27.2607 (+2.04 % over R1, −5.46 % vs R1c d2); its cubic-in-v sup is 1.0000046 at one point, so × 1.02721 is needed (Φ 27.2610) |

At (1, D*) V0 needs cells down to depth 9, all in u ∈ [−1.15526, −1.15456], v ∈ [2.2944, 2.3029]: inside the grid
rectangle [−1.16229, −1.14844] × [2.26047, 2.38823], nine u-nodes before u* = −1.1, where τ₁ crosses the a_o knot
−1.13690579 and where the cubic excursion sits. So WP-D's enclosures must be fine there.

At (2, D*) the cubic excursion sits in the interior, at v = 1.4265 between v-nodes, and it is larger: 2.7 %.

Through the evaluator (§7 has the full table):
- (1, D*): V0 gives log₁₀ f = −25.93576. That is **+0.747** against B0 and **+0.625** against R1c depth 2, and equal to
  WPE's R1t (−25.93578) to 2 × 10⁻⁵: the cell certification costs nothing here.
- (2, D*): V0 gives −23.35794. That is **+0.319** against B0, **+0.478** against R1c depth 2 and +0.041 against R1t.
- A 1 % margin costs 0.0795 and 0.0540 decades. R1c's margin cost 0.0858 and 0.0588.
- In both cases x and the pair stay at B0's.

V0c at D* through the evaluator. In both cases x and the pair stay at B0's.
- (1, D*), V0 × 1.0121, Φ 37.0548: log₁₀ f = −26.03195 and ϱ = −25.86332. That is +0.6506 against B0, +0.5291 against R1c
  depth 2 and −0.0962 against V0 (200.5 CPU-s).
- (2, D*), V0 × 1.0272, Φ 27.2607: −23.50474 and −23.50183. That is +0.1722 against B0, +0.3307 against R1c depth 2 and
  −0.1468 against V0 (208.0 CPU-s). This scale leaves the cubic-in-v sup at 1.0000046 (one lattice point); at × 1.02721,
  which passes, f and ϱ are about 5 × 10⁻⁵ decades lower (estimated): +0.1721 against B0 and +0.3307 against R1c depth
  2.

The cost of V0c against V0 is the 1 %-margin cost times the percentage scale:
- 0.0795 × 1.21 = 0.0962 at (1, D*);
- 0.0540 × 2.72 = 0.1469 at (2, D*);
- 0.0290 × 2.25 = 0.0652 at (2, D_A), against 0.0652 measured.

So over this range f is linear in the scale of the rates (FLOAT). V0c stays well above both B0 and R1c depth 2 in every
case where it is needed. V0c's cells pass with max λ = V0's max / s, by the scaling remark after Lemma 3.

## 6. κ and κ′

def:tl5-wg-domains fixes κ, κ′ ∈ (0, 1/4], subject to κ′(v* − ½) < u* + 10 and κ(u* + 10) < v* − ½. The evaluator uses
κ = κ′ = 1/100. Its line 24 comments that the value is "fixed by def:tl5-wg-domains; priced only as a formula-level
estimate", with an environment switch `G0H_KAP`. The comment overstates the text, which pins no value (R-WPE m4), and
`G0H_KAP` sets κ and κ′ together.

**What κ moves in the rate test.** Three things:
- τ₁ and τ₂, where the rates are read;
- the tilt (a_o + κa_i, a_i + κ′a_o);
- the domain D^κ.

It does **not** move the stub's matrices. B4, Eo4 and Ei4 come from `g0/lemmaF.assemble`, which has no κ. The coupling
inputs mv, P0–P3 and Q11 come from `levelM_wpe.py` lines 160–180, which use no KAP (read). So the sweep below is
complete for the rate test at fixed evaluator data.

`kap.py 1A cells` (computed, FLOAT; 315.7 CPU-s, 470 MB). At each (κ, κ′) it reports:
- the node program (R1 at that κ) and the vertex program V~kc, both rebuilt with the knots, the domain and τ moved with
  κ;
- three **fixed** rates read at that κ: R1c depth 2, R1 and V0, all built at κ = 1/100. For these it gives the node λ and
  R2 on the uniform depth-1 cover of D^κ.

| κ, κ′ | nodes in D^κ | d1 cells | node program Φ (Φ_o + Φ_i) | vs κ = 1/100 | V~kc Φ | node λ, fixed rates R1c d2 / R1 / V0 |
|---|---|---|---|---|---|---|
| 1/400 | 849 | 3,405 | 9.3293 + 9.6605 = 18.9897 | +1.6 % | 18.9499 | 1.00400 / 1.14090 / 1.13700 |
| 1/200 | 836 | 3,336 | 18.8863 | +1.1 % | | 1.00026 / 1.07892 / 1.07211 |
| **1/100** | 811 | 3,233 | 9.2741 + 9.4130 = 18.6871 | 0 | 18.6036 | 0.99288 / 0.99878 / 0.99572 |
| 1/50 | 780 | 3,114 | 8.6044 + 9.7144 = 18.3188 | −2.0 % | | 0.99657 / 1.10844 / 1.06590 |
| 1/25 | 742 | 2,967 | 7.8747 + 10.0015 = 17.8762 | −4.3 % | 17.9131 | 1.18534 / 1.25714 / 1.25396 |
| 1/10 | 669 | 2,657 | 5.7422 + 10.6337 = 16.3759 | −12.4 % | | 1.45925 / 1.52757 / 1.52415 |
| 1/4 | 549 | 2,170 | 0.6109 + 8.8664 = 9.4773 | −49.3 % | 9.6085 | 1.97654 / 2.05146 / 2.06386 |
| κ 1/4, κ′ 1/100 | 561 | 2,228 | 0.6472 + 9.0492 = 9.6963 | −48.1 % | | 2.68135 / 2.77968 / 2.77488 |
| κ 1/100, κ′ 1/4 | 750 | 2,983 | 8.1605 + 7.3401 = 15.5005 | −17.1 % | | 0.94833 / 0.95190 / 0.94978 |

On the uniform depth-1 cover of D^κ, the fixed rates fail at every κ. They are depth-1 failures for all three, as at
κ = 1/100. R1c depth 2 fails 1,121 / 977 / 774 / 511 / 544 / 472 / 238 cells, with max λ 1.250, 1.176, 1.096, 1.166,
1.363, 1.652, 2.199 along the diagonal rows. The fewest failures are not at 1/100, but the smallest max λ is.

**The κ finding.**
1. **Rates are κ-specific.** Rates built at κ = κ′ = 1/100 lose their node slack when κ = κ′ moves either way: R1c
   depth 2 reaches node λ 1.004 at 1/400 and 1.185 at 1/25. Raising κ′ alone to 1/4 instead gives the three fixed rates
   more node slack (0.948, 0.952, 0.950), though R1c depth 2 still fails 12 depth-1 cells. A rate must be rebuilt at the
   κ it is used with. `cand.py`'s `^kap` switch and `ratetest.set_kappa` do that.
2. **φ falls as κ grows, and κ (not κ′) carries it.** The node program loses 2.0 % at 1/50, 4.3 % at 1/25, 12.4 % at
   1/10 and 49 % at 1/4, almost all in Φ_o.
   - Two things drive it. The tilt (a_o + κa_i)E_o lets a_i carry E_o's share, and D^κ shrinks (811 → 549 nodes).
   - With κ′ alone at 1/4, the loss is 17 %. With κ alone at 1/4, it is 48 %.
   - The vertex program follows the node program: 18.95, 18.60, 17.91 and 9.61 at 1/400, 1/100, 1/25 and 1/4.
3. **This does not mean a larger κ is better.**
   - D^κ is the set on which chapter 87's estimates are stated, and it shrinks.
   - κ_m = min(κ, κ′) is the tilt tolerance of def:tl5-wg-domains.
   - The evaluator's other budgets use κ throughout (below). Many of them grow as κ falls (c/κ, 1/κ), and some caps grow
     with κ.
   
   The net effect on f needs the evaluator re-run at the new κ with rates rebuilt there. This package changes no other
   package and did not do that. Choosing κ is the author's call under def:tl5-wg-domains.

**Evaluator quantities that use κ** (`ev/levelM_wpe.py`, md5 910f5f3e, read; KAP is line 24):

| line | quantity | how κ enters |
|---|---|---|
| 145 | `wpe_phi`: φ from the rates | φ is read at τ₁ = u + κ(v − ½), τ₂ = v + κ(u + 10), clipped at u* and 7/2 (one KAP for κ and κ′) |
| 317 | `dgam`, `Ddg` | dv + κ√du², the derivative along the tilted direction |
| 320 | `kk1` | 3 max(1, κ/c, κ²b²e^(2z)/((c + κ)Ω²)) |
| 322–332 | `SD_KG`, `SD_G1`, `SD_GT`, `SD_GL2`, `SD_KE1`, `SD_KPAR` | Sobolev constants: 1 + κ/c + …, (c + κ)/√c, √(2(c² + κ²)/c), κ²b²e^(2z), (1/c + 1/κ)/(4Ω²), 1/((c + κ)Ω²) |
| 337, 339 | `SD_KGTd` | 2 max(1, κ/c), or 1 + κ/c |
| 363–404 | the T_/D_ block | `_kt` = 1 + κ/c, `_a12` ∝ 1 − κ/c, `d2` = g/(2κΩ²), `KT_` = 1 + c/κ |
| 443 | `kk2` | (1/z̲ + max(1/c, 1/κ))/(2Ω²) |
| 477 | `s_th` | θ / ((√2 + ½) max((c + κ)/min(c, κ), (1 + κc)/(κc))) |
| 526 | `_dg` | ∂_v − κ∂_u |
| 676–690 | `c1coef`, `c2coef` | the caps on Σ₁, Σ₂ per unit ϑ: min(c, κ)/(c + κ), κc/(1 + κc) and variants |
| 883; 2543–2553 | `HMAX`, `smax_` | c_*κ/2 |
| 1050 | `k2p_` | max(1/c, 1/κ)/(2Ω²) |
| 1074 | `k0u_` (with `P20K0` = 1) | 1/(2Ω²(z̲ + κz)) |
| 1416 | `XS_` (with `P20K0` = 1) | as `k0u_` |
| 1634 | `Om_t` | 2Ω²√(1 + c/κ) |

The stub's inputs (𝔅, E_o, E_i, ℳ, ℱ, ℋ) are not among them.

## 7. Through the evaluator (FLOAT, computed)

WPE's evaluator was run with `WPE_PHI` set to the candidate's φ file: every pair carrying the same hat rates, WPE's
`mkpairs` rule. `WPE_PHIMODE=tau` was used throughout. The evaluator chooses its own pair and x. In every run below the
pair stayed the B0 record's:
- (1, D_A): ϑ₁ 0.005613, ϑ₂ 0.03;
- (2, D_A): ϑ₁ 0.001871, ϑ₂ 0.01;
- (1, D*): ϑ₁ 0.004297, ϑ₂ 0.1;
- (2, D*): ϑ₁ 0.001289, ϑ₂ 0.03.

The case line of `chainR.sh` fixes θ (0.6875, 0.75, 0.75, 0.875), ϑ₂, SB and the split list, so what the evaluator chose
was ϑ₁, between the φ file's two pairs (ϑ₁, ϑ₂) and (ϑ₂, ϑ₂), and x.

x stayed at B0's value (0.2, 0.25, 0.65, 0.45). At D_A, R1c depth 2 had raised it to 0.25 and 0.3.

At D_A every run with a φ file reads Φ_o at τ₁ clamped to u*, so it includes the strip [u_N, u*]: 0.0228 × a_o(u_N) =
0.171 for V0 at (1, D_A) and 0.122 at (2, D_A). B0's f and ϱ omit it (R-WPE m3). The deltas against B0 at D_A are
therefore net of about 0.035 and 0.025 decades of strip cost (estimated from the margin costs below); against R1c depth
2, whose φ carries the same strip, they are like for like.

| case | rates | Φ | log₁₀ f | log₁₀ ϱ | Δf / Δϱ vs B0 | Δf / Δϱ vs R1c d2 | x | CPU-s |
|---|---|---|---|---|---|---|---|---|
| (1, D_A) | B0 (WPE record) | — | −19.61018 | −19.46025 | 0 | +0.1948 / +0.3197 | 0.2 | |
| | R1t (WPE) | 18.6871 | −19.56786 | −19.41793 | +0.0423 | | 0.2 | |
| | R1c d2 (reproduced) | 19.9032 | −19.80495 | −19.77995 | −0.1948 / −0.3197 | 0 | 0.25 | 113.5 |
| | R1c d2 × 1.01 (WPE) | | −19.84432 | −19.81932 | −0.2341 / −0.3591 | −0.0394 | 0.25 | |
| | **V0** | 18.6049 | **−19.55312** | **−19.40319** | **+0.0571 / +0.0571** | **+0.2518 / +0.3768** | 0.2 | 111.1 |
| | V0x | 18.7910 | −19.58962 | −19.43969 | +0.0206 / +0.0206 | +0.2153 / +0.3403 | 0.2 | 105.7 |
| | K2 | 19.3306 | −19.69541 | −19.54548 | −0.0852 / −0.0852 | +0.1095 / +0.2345 | 0.2 | 112.3 |
| (2, D_A) | B0 (WPE record) | — | −18.51722 | −18.39618 | 0 | +0.1653 / +0.2744 | 0.25 | |
| | R1t (WPE) | 15.559 | −18.51531 | −18.39428 | +0.0019 | | 0.25 | |
| | R1c d2 (WPE) | 16.506 | −18.68249 | −18.67060 | −0.1653 / −0.2744 | 0 | 0.3 | |
| | R1c d2 × 1.01 (WPE) | | −18.71372 | −18.70183 | −0.1965 / −0.3057 | −0.0312 | 0.3 | |
| | **V0** | 15.4185 | **−18.48440** | **−18.36337** | **+0.0328 / +0.0328** | **+0.1981 / +0.3072** | 0.25 | 114.7 |
| | V0x | 15.5728 | −18.51336 | −18.39232 | +0.0039 / +0.0039 | +0.1691 / +0.2783 | 0.25 | 106.5 |
| | V0c = V0 × 1.0225 | 15.7654 | −18.54961 | −18.42857 | −0.0324 / −0.0324 | +0.1329 / +0.2420 | 0.25 | 111.3 |
| | K2 | 16.0705 | −18.60102 | −18.47998 | −0.0838 / −0.0838 | +0.0815 / +0.1906 | 0.25 | 106.9 |
| (1, D*) | B0 (WPE record) | — | −26.68258 | −26.51394 | 0 | −0.1215 / −0.1215 | 0.65 | |
| | R1t (WPE) | 36.612 | −25.93578 | −25.76715 | +0.7468 / +0.7468 | | 0.65 | |
| | R1c d2 (WPE) | 39.491 | −26.56107 | −26.39243 | +0.1215 / +0.1215 | 0 | 0.65 | |
| | R1c d2 × 1.01 (WPE) | | −26.64682 | −26.47818 | +0.0358 / +0.0358 | −0.0858 | 0.65 | |
| | **V0** | 36.6118 | **−25.93576** | **−25.76713** | **+0.7468 / +0.7468** | **+0.6253 / +0.6253** | 0.65 | 194.0 |
| | V0x | 36.9779 | −26.01526 | −25.84662 | +0.6673 / +0.6673 | +0.5458 / +0.5458 | 0.65 | 202.3 |
| | V0c = V0 × 1.0121 | 37.0548 | −26.03195 | −25.86332 | +0.6506 / +0.6506 | +0.5291 / +0.5291 | 0.65 | 200.5 |
| (2, D*) | B0 (WPE record) | — | −23.67693 | −23.67402 | 0 | +0.1585 / +0.1585 | 0.45 | |
| | R1t (WPE) | 26.715 | −23.39881 | −23.39590 | +0.2781 / +0.2781 | | 0.45 | |
| | R1c d2 (WPE) | 28.836 | −23.83546 | −23.83255 | −0.1585 / −0.1585 | 0 | 0.45 | |
| | R1c d2 × 1.01 (WPE) | | −23.89421 | −23.89130 | −0.2173 / −0.2173 | −0.0588 | 0.45 | |
| | **V0** | 26.5389 | **−23.35794** | **−23.35502** | **+0.3190 / +0.3190** | **+0.4775 / +0.4775** | 0.45 | 196.4 |
| | V0x | 26.8043 | −23.41191 | −23.40900 | +0.2650 / +0.2650 | +0.4236 / +0.4236 | 0.45 | 204.3 |
| | V0c = V0 × 1.0272 | 27.2607 | −23.50474 | −23.50183 | +0.1722 / +0.1722 | +0.3307 / +0.3307 | 0.45 | 208.0 |

Against R1c depth 2 with its own 1 % margin, V0x gains the following in f:
- **+0.2547** at (1, D_A);
- **+0.2004** at (2, D_A);
- **+0.6316** at (1, D*);
- **+0.4823** at (2, D*).

In ϱ the gains are +0.3796, +0.3095, +0.6316 and +0.4823.

The f gain tracks Φ. Per 1 % of Φ, f falls by the margin cost measured V0 → V0x: 0.0365, 0.0290, 0.0795 and 0.0540
decades. At D_A V0 also avoids the step in x that R1c depth 2 forced (0.2 → 0.25 and 0.25 → 0.3); at D* x does not move.
An evaluator run peaks at 1,056 MB at D_A and 1,846 MB at D* (maxrss, under the 2.5 GB limit).

## 8. The per-cell proof, and what WP-D's enclosures must satisfy

**What is shown.** For every candidate run through the evaluator, R2 passes on every cell of the candidate's own cover:

| rates | case | cover | cells | max λ (CW) | interval Cholesky |
|---|---|---|---|---|---|
| V0 | (1, D_A) | own | 26,713 | 0.9999996 | 26,713 pass, 0 disagree |
| V0x | (1, D_A) | V0's | 26,713 | 0.990099 | — (V0's pass implies it, by the scaling remark after Lemma 3) |
| K2 | (1, D_A) | uniform depth 2 | 12,743 | ≤ 1 (Kelley's final test) | — |
| V0 | (2, D_A) | own | 23,324 | 0.999998 | 23,324 pass, 0 disagree |
| V0x | (2, D_A) | V0's | 23,324 | 0.990097 | — |
| V0c | (2, D_A) | V0's | 23,324 | 0.977993 (= 0.999998 / 1.0225) | — (V0's pass implies it, by the scaling remark after Lemma 3) |
| K2 | (2, D_A) | uniform depth 2 | 12,743 | ≤ 1 (Kelley's final test) | — |
| V0 | (1, D*) | own | 50,239 | 0.99999988 | 50,239 pass, 0 disagree |
| V0x | (1, D*) | V0's | 50,239 | 0.990099 | — |
| V0c | (1, D*) | V0's | 50,239 | 0.988045 (= 0.99999988 / 1.0121) | — |
| V0 | (2, D*) | own | 46,437 | 0.999999 | 46,437 pass, 0 disagree |
| V0x | (2, D*) | V0's | 46,437 | 0.990098 | — |
| V0c | (2, D*) | V0's | 46,437 | 0.973519 (= 0.999999 / 1.0272) | — |

On uniform depths 1 and 2, as the brief asks, three tiers come out.
- **Passes depth 1, and so depth 2 (Lemma 3: depth-2 cells are children of depth-1 cells).** K1c, Φ 20.3109 at (1, D_A):
  +8.69 % over R1, against R1c depth 1's +12.61 %. No knots-c rate below 20.30972 can pass depth 1 (Prop. 5), and that is
  more than R1c depth 2's 19.9032. So at (1, D_A) **no rate on knots n or c at less φ than R1c depth 2 can pass the
  uniform depth-1 cover**. R1c depth 2 itself fails it: 774 of 3,233 cells, max λ 1.096 (§6, the κ = 1/100 row).
- **Passes depth 2.** K2, Φ 19.3306 at (1, D_A): +3.44 % over R1, against R1c depth 2's +6.51 %.
  - Through the evaluator: −0.085 against B0 and +0.110 against R1c depth 2; −0.142 against V0.
  - At (2, D_A): Φ 7.4507 + 8.6198 = 16.0705, +3.29 % over R1 and −2.64 % against R1c depth 2. Its floor is 16.07005
    (gap 0.0025 %). Four rounds, 339.7 CPU-s, 785 MB.
  - Through the evaluator at (2, D_A): −0.084 against B0, +0.081 / +0.191 against R1c depth 2, and −0.117 against V0
    (106.9 CPU-s).
- **Passes its own adaptive cover only.** V0, in all four cases. It fails uniform depth 1 (1,706, 1,622, 2,223 and 2,417
  cells) and depth 2 (3,603, 3,126, 4,787 and 4,615 cells). Prop. 5 requires this at (1, D_A) depth 1; elsewhere it is
  measured, since no knots-c floor was computed at depth 2 or in the other cases.

So the per-cell proof for V0 is on V0's own cover and on no uniform one. A pass on any cover is all that Lemma 2 needs.
If WP-D works on uniform depth 2 instead, K2 is the rate.

**What WP-D's enclosures must satisfy (Lemma 8).** For a cell piece write 𝔐̄ and Ē for the stub's upper-end matrix and
lower-end diagonal (R2's quantities), D for the diagonal at the rates' minimum over the cell's τ-ranges, and
G = D^(−1/2)𝔐̄D^(−1/2), with λ = λ_max(G) and ρ = λ_max(|G|). If WP-D's enclosures give 𝔐̄_P ≤ 𝔐̄ + δ|𝔐̄| entrywise and
Ē_P ≥ (1 − ε)Ē, and λ + δρ ≤ 1 − ε, the piece passes with WP-D's inputs.

Measured by `wpd.py` (FLOAT eigenvalues; a budget, not a certificate):

| | cells | min δ (ε = 0) | at the cell | q0.1 / 1 / 10 / 50 % of δ | min ε (δ = 0) | CPU-s |
|---|---|---|---|---|---|---|
| V0x, (1, D_A) | 26,713 | 1.000 % (ρ 0.9901) | u ∈ [−2.883, −2.848], v ∈ [2.340, 2.356] | 1.003 / 1.037 / 1.257 / 2.310 % | 0.990 % | 40.1 |
| V0x, (2, D_A) | 23,324 | 1.000 % (ρ 0.9901) | u ∈ [−7.063, −6.934], v ∈ [1.612, 1.644] | 1.003 / 1.043 / 1.324 / 2.101 % | 0.990 % | 33.1 |
| V0x, (1, D*) | 50,239 | 1.000 % (ρ 0.9924) | u ∈ [−1.1788, −1.1768], v ∈ [2.6188, 2.6339] | 1.003 / 1.021 / 1.162 / 2.042 % | 0.990 % | 60.7 |
| V0x, (2, D*) | 46,437 | 1.000 % (ρ 0.9901) | u ∈ [−5.234, −5.175], v ∈ [2.925, 2.938] | 1.004 / 1.045 / 1.301 / 2.202 % | 0.990 % | 57.2 |

Read as a requirement, WP-D's enclosures need the following.
1. **On V0x's cover**, every entry of WP-D's 𝔐̄ within 1.0 % (relative to |𝔐̄|) of the stub's upper end, and every Ē
   within 0.99 %. A combination is fine as long as λ + δρ ≤ 1 − ε. Half the cells allow 2.0–2.3 %.
   - The entries of 𝔐̄ are 𝔅's (degree 1 in the inputs) and √c Ω̂³ μ^(j−j′) C^Ξ_(jj′) (degree up to N + 1 = 5, by
     eq:tl5-hfxi-recursion with nonnegative coefficients).
   - So a uniform relative widening δ_in of the 43 input upper ends, with Ē unchanged, is enough when
     (1 + δ_in)⁵ ≤ 1.01, that is δ_in ≤ 0.199 %. This needs every entry of 𝔐̄ to be a sum of terms of one sign, and it
     is: the couplings enter only the rows 4j and 4j + 1, where 𝔅's diagonal is positive (minimum 6.2 × 10⁻⁴ on all four
     grids), and 𝔅's negative diagonal entries are the third and fourth. Measured at (1, D*) by R-WPE-K: widening every
     input's upper end by 0.199 % gives max λ 0.99624 on V0x's cover. The rates feel the m = 0 couplings and 𝔅 most
     (WPE §5.3), so this uniform figure is pessimistic.
2. **Enclosures on the cover's own cells.** These are binary64 boxes listed in the cover files' `boxes` and `depth`:
   - `r/cov_<case>_cand_<case>_VL4~kc_x1.npz` at D_A, to depths 6 and 5;
   - `r/cov_<case>_cand_<case>_V~kc_x1.npz` at D*, to depths 9 and 5.

   Coarser cells cannot be used. Finer ones can (Lemma 3) when WP-D's enclosure of a child lies inside its parent's:
   Lemma 3 is proved for nested enclosures such as the stub's, and an enclosure computed afresh on a child has to be
   intersected with the parent's to inherit the pass.
3. **The strip to u*.** As WPE §6 condition 1, the cover reaches u* and the stub's values there are a constant
   continuation, not a reading.
4. **The data model.** At (2, D_A), (1, D*) and (2, D*), the cubic models exceed V0 by 2.2 %, 1.2 % and 2.7 %. V0x's 1 %
   margin covers none of them, though (1, D*) misses by only 0.2 %. If WP-D's enclosures there are near the cubic
   interpolants, V0c is the rate to use, on the same cover. V0c has no slack left under the cubic models, so the width of
   WP-D's enclosures there would need a further margin (0.03 to 0.08 decades per 1 %, by §7's margin costs).

**Order of operations for the proved run.** Proceed in this order:
1. WP-D supplies enclosures on V0's cover, or on any refinement of it.
2. R2 (R-WPE's fixed test, unchanged) is run on them with the V0x rates, which are exact PL functions: `ko, ao, ki, ai`
   in the cover file, times 1.01.
3. If a cell fails, split it. The other cells' passes stand, and a passing cell keeps its pass under refinement when the
   children's enclosures are intersected with the parent's (Lemma 3).
4. If the rates must move, re-solve the pointwise program with WP-D's data at the points and certify again; the switch
   is in `cand.py`.

## 9. Selftests with negative controls (computed)

`t_wpek.py` (stdlib, numpy and scipy). Every group carries a negative control. What is tested is the code, not a bound.

| group | checks | negative control |
|---|---|---|
| outer polygons (`wk.outer_vertices`) | contain the boundary of K for x y ≥ 1, x + y ≥ 1, the corner {x ≥ 1, y ≥ 1}, x²y ≥ 1; empty when K holds the origin | the inner polygon is not outer for x y ≥ 1 |
| tangent cuts (Lemma 4) | random symmetric 6 × 6 matrices, 2 cells × 3 pieces, 9 slopes: no admissible pair of a 121 × 121 grid violates a cut; tight at the ray points to 1.4 × 10⁻¹⁵ | the cuts admit 92 inadmissible pairs; ray points moved inward violate their own cuts |
| `int_weights` (Φ as a linear form) | against a dense trapezoid, rel. error < 10⁻⁸ on five random PL rates (21 knots each) | a shifted end changes the value |
| `set_kappa` | default reproduces (1/100, 1/100); (1/20, 1/8) moves τ₁, τ₂ and the diagonal | after the reset τ₂ is the default |
| vertices (V) | 3,213 points, all on grid or knot lines and inside D^κ, no τ₂-knot crossing missed | random points are on no such line |
| R1 through `cand.py` | rates equal WPE's `r1/phi_1A_t.npz` (rel. diff 0); node λ 0.9987829; with chord rows at ε = 0, a_i concave on its knots; margin 1.01 gives node λ ≤ 1/1.01 | without the chord rows, R1 has 6 strict local minima in a_i |
| R1c through `r1ca.py` | d0 = dmax = 1 reproduces WPE's R1c depth 1 (rel. diff 0) and its R2 max 0.997078815 on 3,233 cells; the tangent-cut LP value 20.28397 ≤ the inner 21.04291 | rates scaled below the tangent floor fail R2 (max 1.0354); R1 fails R2 on depth 1 (max 1.2811, 1,748 cells) |
| Kelley (`t_wpek.py kelley`) | round 0 = the tangent floor 20.28397; floors nondecreasing; final rates pass R2 on all 3,233 cells (max 0.9999999); objective ≥ floor (gap 0.0048 %) | the final rates scaled below the floor fail (max 1.0010, 95 cells) |
| pointwise Kelley (`cand.py '!k'`, built in) | floors nondecreasing 17.94688 → 18.05933 | rates × 0.999 × floor/objective exceed 1 at 572 points (max 1.0012) |
| Lemma 8 (`t_wpek.py wpd`) | on 250 cells (3,750 pieces) of V0x's cover at (1, D_A): 𝔐̄ + 0.999δ|𝔐̄| passes everywhere (max 0.99999007); Ē short by 0.999(1 − λ) passes | 1.001δ fails on all 3,750 pieces, where 𝔐̄ ≥ 0 and the budget is exact; a shortfall of 1.001(1 − λ) fails everywhere (min 1.0000100) |

Results: quick 26 of 26, full 31 of 31 (99.6 CPU-s), kelley 5 of 5 (95.4 CPU-s), wpd 4 of 4 (5.9 CPU-s). Rerun on the
final code at the end (18:39–18:49): full 31 of 31 (98.5 CPU-s, 279 MB), kelley 5 of 5 (84.7 CPU-s), wpd 4 of 4
(5.3 CPU-s); logs `out/t_wpek_final_{full,kelley,wpd}.log`.

Not covered by the selftests: Lemmas 2 and 3 directly (R-WPE-K checked Lemma 3 in float on 15,563 children of V0's
(1, D_A) cover), the sliver split of `r2cover.kids`, the strip cells, the vertex set's τ₁-knot and knot–knot crossings,
`mkphi.py` and `kap.py`. The `wpd` group re-implements the budget rather than calling `wpd.py`; its checks hold by
Weyl's inequality and, for the controls, by Perron–Frobenius on pieces with 𝔐̄ ≥ 0.

Beyond the selftests, the measurements carry their own controls:
- **Interval Cholesky** cross-checks the CW certificate on every cell of all four own covers, with 0 disagreements.
- **R1 on the stub's 8 × 8 lattice** fails at 333, 854, 237 and 1,250 points, while every certified rate has 0.
- **V0 on the uniform covers** fails, as Prop. 5 requires.
- **V0x**'s max λ is 1/1.01 to the print, as the scaling remark after Lemma 3 requires.
- **The evaluator** reproduces WPE's R1c depth 2 record byte for byte.

## 10. Costs (CPU-seconds, measured)

Every job ran under the brief's preamble, at nice 19 and one at a time. Each job's CPU-seconds (user + system, the job
and its children) and its VmHWM are logged in `jobs.log`, and each evaluator run's in `ev/cpu.log`. `costs.py` sums
them.

**By group:**

| group | CPU-s | peak MB |
|---|---|---|
| pointwise programs (`cand.py`: R1 through cand, V, VL4, the knot variants, VK's pointwise Kelley) | 1,184.4 | 1,074 |
| four-model scans (`an7.py`) | 290.8 | 451 |
| adaptive covers (`r2cover.py`; `vk.py` 278.7 of it) | 716.3 | 263 |
| R2 re-runs with interval Cholesky (`r2check.py`) | 1,217.7 | 233 |
| Kelley on uniform covers (`r1ca.py`: K1c, K2 at (1, D_A) and (2, D_A)) | 801.1 | 804 |
| WP-D budget (`wpd.py`) | 191.1 | 188 |
| κ sweep (`kap.py`) | 315.7 | 470 |
| selftests (`t_wpek.py`, all runs) | 395.0 | 286 |
| φ files and the sign check | 4.9 | 66 |
| evaluator, 14 runs (R1c d2's reproduction; V0, V0x, V0c and K2) | 2,087.5 | 1,846 |
| evaluator, three first attempts that stopped for want of `ceq.py` | 79.2 | — |
| **total logged** | **7,283.7** | |

**By case:**

| | building and certifying | evaluator | total |
|---|---|---|---|
| (1, D_A) | 2,412.5 (includes VK 278.7 and the κ sweep 315.7) | 442.6 + 79.2 | 2,934.3 |
| (2, D_A) | 868.0 | 439.4 | 1,307.4 |
| (1, D*) | 737.5 | 596.8 | 1,334.3 |
| (2, D*) | 703.4 | 608.7 | 1,312.1 |
| selftests and the sign check | 395.6 | | 395.6 |

An evaluator run costs 106–115 CPU-s at D_A and 194–208 at D*. The largest single jobs were K2 at (1, D_A) and (2, D_A)
(361.2 and 339.7), the κ sweep (315.7) and the pointwise LP at (1, D_A) (292.6). No job exceeded 1,846 MB.

The total is a floor. Two things are not in it:
- one `r1ca.py` run at (1, D_A), which I stopped before it finished, so its CPU time was never written (a stopped
  `cand.py` run, `cand_1A_a`, rc −15 after 224.2 CPU-s, is logged and counted in the pointwise group);
- a few short foreground checks of under a second each.

Disk: `S/wpek/` is 14 MB at the end. The ray caches (20 MB), the VK cover (5.4 MB) and the covers at m = 0.2–2 % (3.3 MB)
were deleted when done; their summaries stay in `out/`.

## 11. What is left

1. **WP-D's enclosures on V0's cover**, then R2 with the V0x rates (§8). Everything here is FLOAT until then. The budget
   is 1.000 % in 𝔐̄ and 0.99 % in Ē at the tightest cell of each of the four cases, and 0.199 % per input if uniform.
2. **The data model between v-nodes**, in three cases. The cubic interpolants exceed V0 there and the multilinear stub
   does not:
   - (2, D_A): by 2.2 %, near u = −2.02, v ≈ 2.1;
   - (1, D*): by 1.2 %, at u = −1.1554, v 2.29–2.39;
   - (2, D*): by 2.7 %, at (−1.5442, 1.4265).

   WP-D's enclosures there decide between V0 and V0c.
3. **The 3.0 % between V0 and the floor.** The exact pointwise optimum (VK) needs covers far beyond 150,000 cells.
   - A middle way is not tried: Kelley cuts only where they buy Φ without forcing depth.
   - So is re-solving the pointwise program on WP-D's data with a margin chosen against WP-D's δ.
4. **Rigorous floors.** Props. 5 and 6 are exact as implications, but their values are float LPs. Rechecking the dual
   certificates in rational arithmetic would make "no rate below 18.059 passes any cover" a proved statement about the
   stub. It is not needed for admissibility.
5. **κ.** Rates rebuilt at another κ and the evaluator run with `G0H_KAP` at that κ would price κ end to end, for
   κ = κ′ (`G0H_KAP` sets both; a mixed pair needs a change to `levelM_wpe.py`). Whether
   D^κ may shrink is the author's decision under def:tl5-wg-domains; this package only measured the rate side.
6. **The leaf pieces.** The stub reads at the evaluator's x nodes. A proved provider encloses over each leaf piece (WPE
   §6 condition 2). That widening is part of WP-D's δ.
7. **If WP-D prefers uniform covers**, K2 (uniform depth 2) is the cheapest rate measured. Kelley on WP-D's own cells
   gives the exact optimum for any fixed cover in a few rounds (`r1ca.py --kelley`).
8. **What was measured at (1, D_A) only.** These were not repeated in the other three cases:
   - the φ decomposition of §2;
   - the pointwise floor and Prop. 6 (18.059);
   - K1c and the uniform depth-1 floor (Prop. 5);
   - the κ sweep of §6.

   K2 was run at (1, D_A) and (2, D_A), not at D*. At D* the uniform-cover tiers rest on V0's failure counts and on R1c
   depth 2's own pass. `r1ca.py <case> --d0 2 --kelley 12` would give K2 there. At D_A it took about 350 CPU-s and 800 MB
   per case. D*'s uniform depth 2 has 22,656 cells against 12,743, so expect roughly twice that; check VmHWM on a pilot.
9. **The depth at (1, D*).** V0's cover reaches depth 9 at u ≈ −1.155, v ≈ 2.29–2.30, nine u-nodes before u* = −1.1,
   where the cubic excursion also sits. WP-D's enclosures have to be computed on cells that small there, or V0 replaced
   there by a rate with more slack.

## 12. Files

Everything is under `S/wpek/`: 14 MB, 198 files and 10 symlinks `g0*` to the shared helper modules. md5s are given to
8 hex digits. **`S/wpek/MD5SUMS` lists the other 197 files with full md5s (md5 a3ac2ff2); `md5sum -c MD5SUMS` passes.**
A file cannot carry its own md5, so this report's md5 is given in the hand-back. Every program is stdlib + numpy + scipy
and is run as `python3 <file>` from `S/wpek/`; its usage is in its docstring.

**Programs written here:**

| file | md5 | what |
|---|---|---|
| `wk.py` | 867047d8 | core: reads WPE's evaluator dumps in place, the stub, τ, D^κ, rays, the polygons, tangent cuts, `int_weights` |
| `cand.py` | 9eb8a403 | pointwise programs: R1 / V / L4 / VL4, knots `~k`, margin `@`, polygons `!o/!t/!k` (pointwise Kelley), `^kap` |
| `r1ca.py` | 62bb4664 | cell LPs on uniform covers: WPE's R1c (default) and `--kelley` |
| `r2cover.py` | 275f800a | adaptive covers: R2 on depth d0, split every failing cell to dmax |
| `r2check.py` | 81c96bd9 | R2 re-run from stored binary64 boxes, interval Cholesky, uniform covers, the 8 × 8 lattice |
| `an7.py` | 4673d422 | R-WPE's four data models between the nodes (4 × 4 lattice per rectangle) |
| `wpd.py` | 67b6a263 | Lemma 8's budget per cell piece (§8) |
| `vk.py` | f828b710 | the pointwise Kelley rates on a cover (§4.5) |
| `kap.py` | d0fa6053 | the κ sweep (§6) |
| `chk_inputs.py` | cfac4f22 | the sign facts Lemma 2 uses, all four grids |
| `mkphi.py` | f90cbbb0 | a cover's or a candidate's rates → an evaluator φ file, with a scale |
| `t_wpek.py` | f85c3788 | the selftests of §9: modes `quick`, (full), `kelley`, `wpd` |
| `t_repro.py` | 3bce3167 | reproductions of WPE's R1 and R1c |
| `costs.py` | 68edb16a | the cost tables of §10 |
| `jr.py`, `job.sh`, `qcase.sh`, `q1.sh` … `q10.sh` | b86b7273, e0db101a, 9bd41850, … | job runner (VmHWM polling, 2,400 MB kill line), the queues as run |
| `ev/evq.sh`, `ev/rd.py` | d58b1c34, 885328dd | evaluator queue with the preamble and the free-memory check; levelV reader |

**Copies (changed only where stated):**

| file | md5 | from |
|---|---|---|
| `ratetest.py` | 82f7b04f | R-WPE's fixed R2 (a36621f0): library path, `dont_write_bytecode`, `set_kappa` appended |
| `ev/levelM_wpe.py` | 910f5f3e | WPE's evaluator, byte copy |
| `ev/ceq.py` | 4e52c6af | WPE's, byte copy |
| `ev/chainR.sh`, `ev/run1.sh`, `ev/runR.sh` | 1f206e80, 849dca33, 8e54d402 | WPE's chain scripts, output directory changed |
| `lib/slabg.py`, `phi.py`, `provider.py`, `ball.py` | 1b490b28, 82d0cd91, 1e8ab12f, 379625b6 | WPE's `lib/`, byte copies |

**Rates, covers and evaluator outputs:**

| file | md5 | what |
|---|---|---|
| `r/cand_1A_VL4~kc.npz`, `r/cand_2A_VL4~kc.npz` | d237b82a, a9dec608 | V0 at (1, D_A), (2, D_A): knots and values |
| `r/cand_1S_V~kc.npz`, `r/cand_2S_V~kc.npz` | 422ada8d, 0434b85a | V0 at (1, D*), (2, D*) |
| `r/cand_1A_V~kc!k.npz` | cd68c5c5 | the pointwise Kelley rates and their points; the floor (Prop. 6) is in `out/cand.log` |
| `r/cov_1A_cand_1A_VL4~kc_x1.npz` | a98a02cd | V0's cover at (1, D_A): boxes, depths, λ per cell, rates `ko, ao, ki, ai`, (κ, κ′) |
| `r/cov_2A_cand_2A_VL4~kc_x1.npz` | 6f0c937e | V0's cover at (2, D_A) |
| `r/cov_1S_cand_1S_V~kc_x1.npz` | 0bbfc204 | V0's cover at (1, D*) |
| `r/cov_2S_cand_2S_V~kc_x1.npz` | 1467339a | V0's cover at (2, D*) |
| `r/r1ca_1A_kel_d1_kc.npz`, `r/r1ca_1A_kel_d2_kn.npz`, `r/r1ca_2A_kel_d2_kn.npz` | e81004cb, 357c2c50, 9b931b42 | K1c; K2 at (1, D_A) and (2, D_A) |
| `r/phi_1A_{V0,V0x,K2}.npz` | 21164782, a5b2eb64, 4abf1e31 | evaluator φ files, (1, D_A) |
| `r/phi_2A_{V0,V0x,V0c,K2}.npz` | 583bd75a, ea0b3746, 5f2f5e25, 426467b6 | (2, D_A) |
| `r/phi_1S_{V0,V0x,V0c}.npz` | 1499e952, f1b3699f, 1abd64bc | (1, D*) |
| `r/phi_2S_{V0,V0x,V0c}.npz` | 6228d529, 8797172d, 8e40e95d | (2, D*) |
| `ev/levelV_s1_4_-2.0_vq_dDK_{R1c2p,V0,V0x,K2}.json` | 849faf0c, 6efe0228, 4db0b042, 7e937f02 | evaluator records, (1, D_A); R1c2p is the byte-identical reproduction |
| `ev/levelV_s2_4_-2.0_vq_dDK_{V0,V0x,V0c,K2}.json` | d25062b3, abd56074, e62a497c, 502b4f1d | (2, D_A) |
| `ev/levelV_s1_4_-1.1_vq_dDK_{V0,V0x,V0c}.json` | 44c29f33, 5d994684, 3c6dd0fe | (1, D*) |
| `ev/levelV_s2_4_-1.1_vq_dDK_{V0,V0x,V0c}.json` | f14acfae, fea1d17f, 2810afc9 | (2, D*) |

**Logs:** `jobs.log` (9b94285f) has every job's CPU-s and VmHWM; `ev/cpu.log` the evaluator runs; `out/` the per-program
logs and JSON summaries, among them `out/t_wpek_final_*.log` (§9), `out/kelley.log` (§4.3, §8), `out/kap.log` (§6),
`out/cov_*.json` (§4.2, including the deleted margin covers), `out/wpd_*.json` (§8). `NOTES.md` (d4d133d9) is the working
log, kept current.

The 1A evaluator records of V0 and V0x were written under WPE's names B0 and B0x and renamed. `ev/cpu.log` says so on
those two lines.
