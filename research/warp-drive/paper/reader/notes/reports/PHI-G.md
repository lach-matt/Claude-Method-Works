# PHI-G report: production's ĝ as the background of the 𝒢^Φ code

**[R-PHI-G] Reader's fixed copy.** This is PHI-G's report with the corrections of the review R-PHI-G
(`S/reader/reviews/R-PHI-G.md`) applied. Each changed passage is marked [R-PHI-G]; nothing else is changed. The original
is `S/reader/reports/PHI-G.md` (md5 06200aa761802dd67825daf8eb8d5779). R-PHI-G derived ĝ independently and found §1
exact; re-ran tests (a), (b), (c) and (b)'s negative control on the final module with identical output; tested the
enclosures against an evaluator that shares nothing with prodbg or prodfl, on thin cells and on the production's own
cover cells, with its negative control; re-checked segment 0's element file with its own reader; and found no enclosure
that is not a bound. The module the recipe of §7 now runs is the reader's fixed copy `S/rphig/code_fix/prodbg.py` (md5
0cb8e30e): it takes a NaN as +∞ in every maximum and says so, prints 𝒢^ρ rounded up, and binds case.txt to the
configuration through the hand-off digests.

**Ground rules held.** I edited no repository file and committed nothing. I read the branch ccr-af9edcf6-9a60sz at
6d084603, and the tree is clean. I did not read method/, drive/, extracted/ or recovered/. All work is in `S/phig/`,
with a running log in `S/phig/NOTES.md`.

Nothing under S/prodprep, S/bsolv, S/rphic, S/phic, S/portb, S/pflt or S/slabg was modified:
- phic and its engine were copied into `S/phig/code/`;
- segment 0's element file was read in place through a read-only memory map;
- s1A.cfg was copied.

The production `rule` process (PID 1265) and the reference run (PID 360) were not signalled. Every job ran under the job
rules: autogroup 10, oom_score_adj 800, nice 19, one thread, one job at a time, more than 4,000 MB available at start,
and under 2.5 GB resident. A watchdog would have ended the production-size runs at 2.4 GB; none reached it. No job of
mine is still running.

S = `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`.

## Summary

- **ĝ on U_ij, from the integers of case.txt and the seed (§1).** ĝ is the seed plus (v − 1/2)⁴ times a blend of element
  polynomials. The blend is G_ij plus, on the transition strips only, χψ-weighted differences G_i′j′ − G_ij of the
  neighbours' polynomials, each neighbour's polynomial in its own chart.
  - Each polynomial is Σ z 10⁻ᵖ T_a(t) T_b(σ) T_k(x), in the element's exact rational chart t = (ξ − m_i)/h_i, σ = (v −
    m′_j)/h′_j, with ξ = arsinh(500(u + 1)).
  - The conventions were confirmed exactly on a complete small case: a ↔ t increasing, b ↔ σ increasing, k ↔ x_k =
    cos(πk/M) decreasing, fields in the order R, m, n, W, s.
- **phic's interface cannot express ĝ.**
  - Every field reaches phic through one function, `cells3.cell_jets_tmk_shared`. It reads one Chebyshev tensor per
    field in one global binary64 chart.
  - ĝ has a transcendental seed, a non-polynomial partition of unity, exact rational element charts, and two polynomials
    in two charts on every strip.
  - `S/phig/prodbg.py` therefore supplies its own rigorous `cell_jets`, in the element's own chart, and installs a
    dispatcher in place of that one function, in memory. phic.py and eng/ are unchanged.
  - phic itself would need three changes (C1–C3, §2.4). None was made.
- **Tests on a complete small case pass (§3).** The case is rule's test config tB2: (1, D_A) on the production's own
  layout 1A (the same element boxes as s1A.cfg), with small degrees and three segments of different M, run and assembled
  here.
  - **(a)** The case integers interpolate rule's own node values to 0.093 of the rounding bound, checked exactly in arb.
    The enclosures contain rule's values and the full ĝ at 192 nodes, 100 of them on strips. They also contain the
    assemble step's spot values and the corner sums S1, S2 and S0 of all 20 blocks.
  - **(b)** All 20 jet coefficients of all five fields at 20 points lie inside the enclosures against both mpmath finite
    differences and a float evaluation by the definition's sum over all elements: 4,000 comparisons, 0 outside.
    [R-PHI-G] Both take the layout table and the integers from prodbg; an evaluator that shares nothing with prodbg
    (R-PHI-G's `myghat.py`) agrees on thin cells (800 values, 3,200 jet coefficients) and on the production's own cover
    cells (720 values and 14,400 jet coefficients in 36 cover cells), 0 outside. The negative control without the blend
    fails at every strip point.
  - **(c)** phic.gphi_cells on production's ĝ completes, and its 𝒢^Φ enclosures contain gres5's floats at both points
    tested, at ×1.00–1.08 on Gmax and ×1.00–1.18 on Gw.
- **Segment 0's real element file passes every check (§4).**
  - Its checksum matches.
  - Its header digest equals the configuration's digest (e725aa99…), computed here and by `rule params`, with identical
    canonical strings.
  - It holds 30,414 records, exactly the node ownership computed in arb: 87 ξ-nodes × 137 for the elements (1, ·) and 24
    × 137 for (2, ·).
  - Its values follow the conventions above and agree with PHI-C's provisional background to 3.4–5.8 digits (float).
    [R-PHI-G] (was 4–6)
- **At the production's sizes the module fits in memory, but costs more than PHI-C's rate (§5).** This was measured on
  synthetic coefficients of the production's shape, 105 × 137 × 185 per field.
  - Peak resident memory is 1.5–1.8 GB for batches of 8–12 cells. [R-PHI-G] The recipe's worst batch, 12 side-A cells
    meeting the corner, measured at production size with the synthetic amplitudes scaled by 10⁻⁶: 1.97 GB, above the
    interior batches' 1.5–1.8 (`S/rphig/code_fix/t_trace.py Csmall`); on tB2's own blocks 1.51 GB. With t_prof's
    amplitudes phic refuses that batch (`TMK pow: range reaches 0`): independent random neighbours make G′ − G_ij as
    large as the perturbation itself, so this set-up takes only interior batches through phic.
  - phic costs 17.6–21.8 CPU-s per interior cell, against PHI-C's 9–10 with the provisional table:
    - production's background takes 4.6–5.1 CPU-s of that;
    - phic's own work takes 13–15 CPU-s. [R-PHI-G] That is not production's ĝ: paired in one process, phic's own stages
      cost 12.5–13.9 CPU-s per cell on either background, and PHI-C's provisional cell costs 13.0–13.9 today;
      production's ĝ adds only its own calls, 4.8–5.3 per interior cell. Like for like an interior cell costs about 1.3
      times the provisional's (17.3–18.2 against 13.0–13.9), and these are today's rates (§5).
- **The element list depends on the tilt (§6).** It was decided in exact rational arithmetic.
  - At the program's tilt, κ = κ′ = 1/100, every element of every case needs targets.
  - At κ = κ′ = 1/4, three upper-row elements of the D* cases need none.
  - At PHI-C's cell widths the cell counts are 5,184 for (1, D_A), 9,792 for (2, D*) and 10,368 for (1, D*), which is
    25,344 in all. At PHI-C's 9–10 CPU-s per cell that is 63–70 CPU-hours. At the 18–23 CPU-s per cell measured here it
    is about 127–162 CPU-hours.
  - The D* rows are provisional.
- **Ready for the real case.txt (§7).** One command, repeated until it prints all four elements, runs 𝒢^ϱ_ij for (1,
  D_A) over the real case once `rule assemble` has written it.
  - It checkpoints after every batch.
  - It refuses to resume a checkpoint that another batch size, cover or case wrote. I found this hole and closed it
    while checking this report (§2.2). [R-PHI-G] It also refuses another element, μ, k-range, K, nb or method (R-PHI-G
    tried nine mismatches on the API and one on the command line: every one refused).

## 1. What ĝ is on U_ij (task 1)

**Sources.** `proofs/P-APPC2.md` (md5 443c510e) governs:
- eq:appc-regions;
- def:appc-layout and def:appc-layouts;
- eq:appc-fields and eq:appc-seedform;
- def:appc-pou and prop:appc-overlap;
- lem:tl5-seed of chapter 87.

`rule/rule.cpp` (md5 f262af7d) was checked against it: assemble, lines 508–580; setup_elements; and the element file,
lines 470–480.

**Charts.**
- a = 1/500 exactly. ξ = arsinh((u + 1)/a), so u = −1 + a sinh ξ, with u < −1 and ξ < 0.
- The ends are ξ₀ = −arsinh 4500 (u = −10), ξ_A = −arsinh 500 (u = −2) and ξ* = −arsinh 50 (u = −11/10). These values of
  u are exact.
- Element (i, j) is the box [m_i ± h_i] × [m′_j ± h′_j] in (ξ, v). m and h are the exact half-sum and half-difference of
  the box ends in P-APPC2's table.
- The element chart is t = (ξ − m_i)/h_i, σ = (v − m′_j)/h′_j, with x itself. So t(u) = (arsinh((u + 1)/a) − m_i)/h_i
  and u(t) = −1 + a sinh(m_i + h_i t).
- Layout 1A (and 2A):
  - m₁ = −4249/500, h₁ = 607/1000;
  - m₂ = −3743/500, h₂ = 161/250;
  - m′₁ = 26231/20000, h′₁ = 16231/20000;
  - m′₂ = 1707/625, h′₂ = 8543/10000.
- From element (i, j), a neighbour (i′, j′) is reached by the exact affine maps t′ = (m_i − m_i′)/h_i′ + (h_i/h_i′) t
  and σ′ = (m′_j − m′_j′)/h′_j′ + (h′_j/h′_j′) σ.

**The set U_ij.**
- U_ij = [c_(i−1) − d, c_i + d] × [c′_(j−1) − d′, c′_j + d′].
- The ends are fixed as follows: c₀ − d := ξ₀; c_(n_ξ) + d := the top (ξ_A or ξ*); c′₀ − d′ := 1/2; c′_(n_v) + d′ := 7/2.
- In v every layout has c′₁ = 2 and d′ = 3/80. So the v-ranges of U are [1/2, 163/80] and [157/80, 7/2].

**The fields.** With G^F_ij(t, σ, x) := Σ_(a ≤ N_t, b ≤ N_s, k ≤ M_e) z^(ij,F)_abk 10⁻ᵖ T_a(t) T_b(σ) T_k(x), each
evaluated in its own chart:

    R = R_s + (v − 1/2)⁴ Σ χ_i′ψ_j′ G^R_i′j′,   W = W_s + (v − 1/2)⁴ Σ χ_i′ψ_j′ G^W_i′j′,   F = (v − 1/2)⁴ Σ χ_i′ψ_j′
    G^F_i′j′

for F = m, n, s. P, Q and b follow by P-APPC2's formulas.

**The partition of unity.**
- Φ(s) = 1/(1 + e^g), with g = (1 − 2s)/(s(1 − s)), on (0, 1). Φ is 0 for s ≤ 0 and 1 for s ≥ 1.
- Φ_l(ξ) = Φ((ξ − c_l + d)/(2d)), with Φ₀ = 1 and Φ_(n_ξ) = 0. χ_i = Φ_(i−1) − Φ_i.
- ψ_j is formed in the same way in v, with c′ and d′.

On U_ij, Σχψ = 1. So by prop:appc-overlap, F = seed + (v − 1/2)⁴ P^F with

    P^F = G^F_ij + Σ_((i′,j′) ≠ (i,j)) χ_i′ψ_j′ (G^F_i′j′ − G^F_ij).

The sum is nonzero only on the strips |ξ − c_l| < d and |v − c′_l| < d′.

**The seed** (lem:tl5-seed). R_s > 1 solves 2R + log((R − 1)/(R + 1)) = v − 2u + log((u + 1)/(u − 1)). Its derivatives
are ∂_v R_s = f/2 and ∂_u R_s = −f/g, with f = 1 − R⁻² and g = 1 − u⁻². W_s = ½ log(f/(2g)).

**The integers** (rule.cpp assemble).
- **Order in case.txt.** One block per element in configuration order ((i, j) ascending), and per field in the order R,
  m, n, W, s.
  - Each block has a header line `block i j F p N_t N_s M_e`.
  - It is followed by lines `a b z_ab0 … z_abK`, one for each (a, b) with a nonzero coefficient, where K is the last
    nonzero k.
- **The coefficients.** z = ⌊10ᵖ C + 1/2⌋, where C is the Chebyshev–Lobatto interpolant of rule's node values Γ, formed
  with floored transforms in 2⁻³²⁰ℤ. M_e is the largest segment M over the element's ξ-nodes.
- **The nodes.** t_a = −cos(πa/N_t) and σ_b = −cos(πb/N_s), both increasing; x_k = cos(πk/M_e), which decreases. Γ is (F
  − F_seed)/(v − 1/2)⁴ for R and W, and F/(v − 1/2)⁴ for m, n and s.
- **digests.txt** carries:
  - per block: the sha256 of the block's text, the nonzero count, S1 = 10ᵖG(1,1,1), S2 = 10ᵖG(−1,−1,−1), S0 =
    10ᵖG(0,0,0), and z000, z100, z010, z001;
  - the case sha256;
  - the hand-off checksums;
  - spot values.
- **The parameter digest** is the sha256 of rule's canonical string of the configuration: rationals unreduced, "n/1" for
  integers. It appears in the element-file and hand-off headers, not in case.txt or digests.txt.
- **The node positions.** rule computes them in 2⁻³²⁰-rounded charts. That affects what Γ is, not what ĝ is: ĝ is the
  integers in the exact rational chart.

## 2. The module

**Files** (all in `S/phig/`):

| file | md5 | role |
|---|---|---|
| `prodbg.py` | a55e57a0ed71e7371b9dddfd8f9998a4 | the module: case parser with every digest check, ProdBackground, the dispatcher, element covers, the per-element driver, the command line |
| `elements.py` | 3540b16cd52a1c73b45d519331961795 | task 4: the element list in exact rationals, cell counts and costs |
| `realcheck.py` | be96d62fd953ffb2dafaa4dc246161b9 | float check of a case.txt against its element files |
| `elemfile.py` | 6150d0c5643e2d2feeed1332c9ac3c74 | read-only memory-mapped reader of rule's element files |
| `prodfl.py` | 736c426e01b4d5f13b41e485e6304c4e | float and mpmath evaluators of ĝ (tests only); [R-PHI-G] they take `LAYOUTS`, `VLAY` and `Case` from prodbg, so they do not check prodbg's transcription of the layout |
| `gres_prod.py` | ad50281bbc4c576c4f39772673d75bfd | gres5, unchanged, with its background source replaced by prodfl's float jets |
| `t_a.py`, `t_b.py`, `t_c.py` | fa4e2533, 3a4042eb, aa9b30ae | tests (a), (b), (c) of §3 |
| `t_elem.py` | 0f6f816d | segment 0's element file (§4) |
| `t_real.py`, `t_prof.py`, `t_stripfrac.py` | 3cd36892, 773be3a5, 9febeec8 | production-size cost and memory, strip fraction (§5) |
| `t_lazy.py`, `ck_test.sh` | 8a2246e7, 3c7e71c2 | the block store; the checkpoint guard (§2.2, §3) |
| `code/phic.py` | 22124672fdf976e7f4e34412b41f5f84 | phic, unchanged, copied from S/rphic/code_fix/ |
| [R-PHI-G] `S/rphig/code_fix/prodbg.py` | 0cb8e30eaf989b55a3b7b0cb1e7dcd11 | the reader's fixed module: the aggregation, the print and the command line's binding of case.txt (§2.2, §7); everything else is a55e57a0 line for line |

- `code/phic.py` is R-PHI-C's fixed copy of PHI-C's 024b7312. It differs from that file by:
  - an opt-in experiment (`PHIC_IRHO`), off by default;
  - the assertion n8;
  - the no-op simplification n5.
- `code/eng/` is identical to `S/rphic/code_fix/eng/`.

### 2.1 What phic uses of a background

All five fields reach phic through `C3.cell_jets_tmk_shared(bg, cells, N)`. It is called by:
- `gphi_cells`, with N = kmax;
- `p_tables`, on the 32 x-pieces of each (t, σ) box;
- `p_tables_x`;
- `_gram_check`, with N = 1.

It returns the jets in (u, v, x) of R, m, n, W and s, with order-K Taylor-model coefficients, and the cells' (Ut, Vt,
x). Inside it, the background's `dcoef`/`C`/`deg` and `CL.CHART` are read through `share_plan`.

Outside that function, phic touches the chart in three places:
- **n_sup** takes `chart_h` and `chart_hv` as floats, and `xi_derivs_ball` uses a = `CL.CHART.a`.
- **gphi_element** and its helpers (`element_cells`, `element_grid`, `xi_to_t`, `v_to_s`, `LAY`, `VUSE`, `HV`) build
  cells in the global chart from decimal floats.
- **side_of** and **ts_box_ids** read the cells' x and (t, σ) only to group them.

Everything else uses the returned u-jets.

### 2.2 The adapter

- `ProdBackground.cell_jets(cells, N)` takes cells as boxes in the element's own chart (t, σ, x), with endpoints on the
  2⁻²⁴ grid. It returns exactly what `cell_jets_tmk_shared` returns.
- `prodbg` replaces `C3.cell_jets_tmk_shared`, in this process only, by a dispatcher. For a ProdBackground the
  dispatcher calls `bg.cell_jets`; for anything else it calls the original.
- `chart_h` and `chart_hv` are passed as h_i and h′_j rounded down. n_sup uses 1/h, so rounding down only enlarges the
  bound.
- The element covers (`elem_grid`, `elem_cells`) are formed from U_ij in exact arithmetic, rounded outward to the 2⁻²⁴
  grid, in the element's chart. The widths are either PHI-C's (2⁻⁵, 2⁻⁴, 2⁻⁴) measured in phic's global chart (the
  default), or the same numbers in the element's chart.
- `gphi_element_prod` runs phic's own `gphi_cells` over the cover in side batches. It checkpoints each batch and resumes.
  - A checkpoint records the case sha256, the element, an md5 of the cover, the batch size and phic's parameters. A run
    that differs in any of them is refused rather than resumed, since batch numbers name cells only through the batch
    size and the cover.
  - An element counts as complete only when its finished batches cover every cell of the cover.
  - [R-PHI-G] The element's numbers are maxima over batches and over k. a55e57a0 took two of them with Python's `max`
    (lines 932–933), which drops a NaN that is not its first operand, so a cell whose bound came out NaN at k ≥ 1, or in
    a later batch's 𝒢^Φ_w, would have left a finite 𝒢^ρ that is not a bound. The fixed module maps NaN to +∞ before
    every maximum, reports such an element as `NO BOUND`, and refuses to aggregate a checkpoint with no finished batch.
    phic's own `gphi_element` (phic.py 1173, 1181) has the same pattern; it is not on this module's path.
  - I added this guard after the tests of §3. Before it, a resume with another `--batch` would have mapped finished
    batch numbers to the wrong cells and could still have reported the element complete.

### 2.3 Rigour of each piece

- **The integers.** z is exact. z 10⁻ᵖ becomes a Ball with mid z/10**p, which CPython rounds correctly, and radius 2⁻⁵² |mid|
  (1 + 2⁻⁵⁰), which covers one ulp. A relative radius is valid only in the normal range. Every nonzero |z 10⁻ᵖ| is
  at least 10⁻ᵖ, and p = 52 in s1A.cfg (30 in tB2), so it is far from the subnormal range.
- **The rationals.** m, h, 1/h, c − d, 1/(2d) and a become Balls of float(q), with the exact error |q − float(q)|
  rounded up.
- **The own polynomial.** The engine re-expands each Chebyshev mode to the cell in 300-bit arb, with the tails in the
  radius, and contracts with outward rounding (`share_plan`, `enclose_tmk_shared`). Derivatives come from
  `chebder_ball`.
- **A neighbour's polynomial.** The cell is mapped exactly into the neighbour's chart (t′ = α + βt, with α and β
  rational) and re-expanded in arb from the exact centre and half-width (`remat_q`).
- **The chain rule.** `bjet.compose_chart` is applied with the jets of t(u) and σ(v), formed in Ball jet arithmetic: ξ =
  −log(w + √(w² + 1)) with w = −500(u + 1).
- **The seed.** A Taylor-model Newton step for R_s with a mean-value enclosure: G′(R) = 2/f, so |R − R̃| ≤ |r|/2, and
  the hull of R̃ ± ρ is used. The jets come order by order from ∂_u R = −f/g and ∂_v R = f/2. W_s = ½ log(f/(2g)).
- **Φ.**
  - The closed form is used in Taylor-model arithmetic where the cell's s-range lies in [1/100, 99/100] and g varies by
    at most 1/2.
  - Elsewhere, constant Ball coefficients bound Φ^(k)/k! over the cell's range:
    - arb series on 9,800 pieces of [1/100, 99/100];
    - the Cauchy bound from the proof of lem:appc-pou near 0 and 1, with its s-dependent denominator;
    - monotonicity for k = 0;
    - 0 and 1 outside (0, 1).
- **The blend.** The neighbour terms are taken against G_ij itself. A bug found by test (a) took them against the
  running sum (§3).
- **Memory.** Ball tensors are built per use and not cached. Derivatives are generated depth first through the same
  `chebder_ball` chain, so at most N + 1 tensors are alive at once. With `--out`, the quotients are kept on disk, one
  `.npy` per block, and loaded when used. t_lazy compares the disk store with the in-memory case bitwise and finds them
  identical. t_a and t_b, rerun after these changes, reproduce their earlier output exactly, to the digits printed.

### 2.4 Changes phic itself would need (none made)

- **C1.** `cells3.cell_jets_tmk_shared` assumes one global tensor and chart. It needs a background hook such as
  `bg.cell_jets`, or this module's dispatcher.
- **C2.** `gphi_element`, `element_cells`, `element_grid`, `xi_to_t`, `v_to_s`, `LAY`, `VUSE` and `HV` build cells in
  the global chart from decimal floats. The element's chart needs exact rationals and cells in (t_el, σ_el), which
  `elem_cells` here provides.
- **C3.** `n_sup` takes h and h′ as floats, and `xi_derivs_ball`'s a is fl(1/500), bound at import.
  - Passing fl_down(h) covers the h side together with phic's (1 + 64U) factor: phic forms fl(1/h_down), which can round
    below 1/h by half a unit. [R-PHI-G]
  - a enters with a relative error of 0.1875 U (computed exactly: |fl(1/500) − 1/500| = 0.1875 U · 1/500). [R-PHI-G] Its
    relative effect on ξ⁽ᵏ⁾ (k ≤ 3) is at most 6a²/((u + 1)² + a²) ≤ 2.4 × 10⁻³ times that, below 10⁻³ U (on (1, D_A),
    where |u + 1| ≥ 1, below 10⁻⁵ U). With fl(1/h) and fl(1/h′) raised to at most the third power and at most three
    float additions of positive terms, n_sup's float parts come to about 12 U relative at k ≤ 3, inside the (1 + 64U)
    that phic applies (phic.py 403). (was: "phic covers it, if at all")
  - phic's own float operations in n_sup (μ^e, (1/h′)^k, the sums) are phic's item, not this module's.

## 3. Tests on a complete small case (tB2)

**The case.** `reader/rule/cfg/tB2.cfg` (md5 c7d91299) was copied to `S/phig/tB2.cfg`. It is (1, D_A) on layout 1A, 2 ×
2 elements, with (N_t, N_s) = (5, 6), three segments of M = 4, 6 and 8, and p = 30.
- Its seed, ξ_e, v_e and element boxes are those of the production's s1A.cfg. Only the discretisation (the degrees, the
  column and row counts, M, pxi and pv) and p are smaller. So the charts, use boxes, strips and covers tested are the
  production's own.
- `rule run` for the three segments and `rule assemble` took under 1 CPU-s together.
- Its case sha256 is 7e303156…, and its parameter digest is 1d280788…, equal to `rule params`.

**(a) Against rule's own values** (`t_a.py`, 10.4 CPU-s, PASS; rerun on the final module with identical output):
- **a1.** In arb at 300 bits, G_ij at every Chebyshev node minus rule's Γ from the element files is at worst 0.093 of
  the bound n_coef · ½ · 10⁻³⁰. This confirms the conventions of §1.
- **a2.** I built thin cells around 192 random nodes, 100 of them on strips. The enclosures contain:
  - the full ĝ in mpmath at 50 digits;
  - off the strips, the seed + (v − 1/2)⁴ Γ of rule's element files.

  There were 0 failures. The largest radii include the cell's own variation: R 3.5 × 10⁻⁷, the others about 1 × 10⁻⁸.
- **a3.** The assemble step's spot values Rs(ξ₀, 1/2) = 10.247560390164916882 and Rs(first node) = 10.262919482318069785
  equal mpmath to all digits printed. prodbg's seed enclosure contains both. S1, S2 and S0 lie inside the own-polynomial
  enclosures for all 20 blocks.
- **The blend bug.** This test found the bug where two overlapping neighbours accumulated G′ − P instead of G′ − G_ij.
  There were 66 failures in a2 before the fix and 0 after.

**(b) Derivatives** (`t_b.py`, 24 CPU-s, PASS; rerun on the final module with identical output). I took 20 points, five
per element: two interior, one on the ξ-strip, one on the v-strip and one at the corner. At each I checked every jet
coefficient of order up to 3 in (u, v, x), for all five fields:
- **b1.** Against mpmath central differences at steps 10⁻¹⁰ and 2 × 10⁻¹⁰, with tolerance the remainder plus 2|D_h −
  D_2h|: 2,000 comparisons, 0 outside, worst ratio 0.186.
- **b2.** Against prodfl's float jets, which use the definition's sum over all elements and not prodbg's overlap form:
  2,000 comparisons, 0 outside, worst ratio 0.005.
- **[R-PHI-G] b3.** prodfl takes the layout table, the v-layout and the parsed integers from prodbg (prodfl.py 23,
  29–32, 55–64, 169–174), so b1, b2 and a2's full ĝ do not check prodbg's transcription of c, d, c′, d′ or the boxes.
  R-PHI-G's `myghat.py` (own parser, own layout typed from def:appc-layouts, the seed in lem:tl5-seed's original form,
  mpmath at 90 digits) does: 800 values at 160 points and 3,200 jet coefficients at 32 points on thin cells, 0 outside,
  worst ratio 0.186 (`t_mine.py`); on the production's own cover cells at PHI-C's widths, 720 values at 144 points and
  14,400 jet coefficients in 36 cover cells (nine per element: corner, strip and interior), 0 outside, worst ratio 0.94
  (`t_wide.py`). Without the blend, the thin-cell test fails at every strip point and the cover-cell test at 22 of its
  28 strip and corner cells, none of its interior ones.

The Taylor-model remainders run from 10⁻¹⁴ in the interior to 6 × 10⁻¹⁰ at the corners. **Negative control:** with
`PRODBG_MUTANT=noblend`, which drops the neighbour terms, 1,200 of 2,000 fall outside: every strip point fails and every
interior point passes.

**(c) phic on production's ĝ** (`t_c.py`, PASS). phic.gphi_cells ran unchanged through the dispatcher at μ = 1, k ≤ 3,
with p taken as gres takes it (`p_tables_x`), on thin cells at the x-nodes {−0.25, −0.1875, −0.125}.
- The comparison is gres5, unchanged, with its background source replaced by prodfl's float jets of the same ĝ. Its
  variant v5 used NPH = 4.
- The points were P1, interior to (1, 1), and P2, on the ξ-strip of (2, 1).

| k | P1 Gmax ratio | P1 Gw ratio | P2 Gmax ratio | P2 Gw ratio |
|---|---|---|---|---|
| 0 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| 1 | 1.0316 | 1.0669 | 1.0316 | 1.0656 |
| 2 | 1.0625 | 1.1053 | 1.0625 | 1.1025 |
| 3 | 1.0835 | 1.1846 | 1.0835 | 1.1782 |

Every enclosure contains its float. phic took 59–61 CPU-s for the three cells, gres 16–25 CPU-s, and the peak memory was
0.82 GB.
- gres5 printed an all-NaN warning for its variant v1 in its own diagnostic line. The comparison uses only v5.
- [R-PHI-G] t_c rerun on the final module (a55e57a0) gives the same ratios to four decimals (phic 62.1 and 69.3 CPU-s,
  0.84 GB).

**The command line on tB2:**
- `prodbg.py check` checks the headers of three element files and three hand-offs against the configuration digest, and
  every digest of case.txt.
- `prodbg.py grho --elements "2,1" --batch 4 --batches 1` ran one batch of four strip cells in 81 CPU-s. It reported G^ρ
  ≥ 8.26732 over 4 of 1,296 cells, marked as partial. A rerun resumed from the checkpoint without recomputing. That
  number is the tiny test case's, not the paper's.
- **The checkpoint guard** (`ck_test.sh`, on the final module, into a new `--out`):
  - the same pilot gave the same line, apart from its CPU time (74 s);
  - the same command again resumed in 0.3 CPU-s;
  - the same command with `--batch 8` was refused with "written with batch = 4, this run has 8".
- `realcheck.py` on tB2: 40 nodes in three element files, with relative differences 10⁻¹⁶–10⁻¹⁵, the worst 4.9 × 10⁻¹²
  where Γ cancels (float).

## 4. Segment 0's real element file

`t_elem.py` read `S/prodprep/run_s1A/out/elem_00.bin` (1,124,559,907 bytes) through a read-only memory map. It took 5.3
CPU-s; the resident set reached 1.15 GB, of mapped file pages.

**Structure (PASS):**
- The sha256 34cf8d16… equals `elem_00.bin.sha256`.
- The header reads `case e725aa99… seg 0 records 30414`. That digest equals the one computed here from s1A.cfg's
  canonical string and the one `rule params` gives; the two canonical strings are identical.
- I computed node ownership exactly in arb at 300 bits: node a belongs to the first column with ξ_a ≤ XB[i+1], and
  segment 0 is columns 0–15. Elements (1, 1) and (1, 2) own ξ-nodes 0–86 (11,919 records each), and (2, 1) and (2, 2)
  own 0–23 (3,288 each). The file holds exactly these (a, b) sets.
- Every decision in segment 0 is clear. The only node at a boundary is the last node of (2, ·), at XB[32] = ξ_e (an
  exact tie: that node's ξ is m₂ + h₂ = −3421/500 = ξ_e; [R-PHI-G] was "difference below 2 × 10⁻¹¹⁹"), which belongs to
  column 31 either way.
- NXe = 185 = M + 1 everywhere. The order (e, a, b) is strictly increasing. There are no trailing bytes, and the longest
  value is 40 bytes.

**Values (float checks, labelled as such):**
- **4a. Decay.** I took one node line in each direction in element (1, 1): a = 40, b = 68 along x, and a = 40, k = 7
  along σ. The Chebyshev–Lobatto coefficients of Γ decay in the assumed node order:
  - along x, from |c₀| of 3 × 10⁻⁵ to 2 × 10⁻² down to at most 4.3 × 10⁻¹¹ at n = 20–39, then to the float floor
    (10⁻¹⁶–10⁻¹⁹) from n = 60;
  - along σ, to at most 3 × 10⁻¹⁴ at n = 20–39.

  A wrong node order or field interleave would not decay.
- **4b. Against PHI-C's provisional background** (`g0/appC_R528_264_40_48.npz`). I compared Γ with (F_prov − F_seed)/(v
  − 1/2)⁴ at six nodes across all four elements. max|ΔΓ|/max|Γ| lies between 1.6 × 10⁻⁶ and 3.6 × 10⁻⁴. The real file
  therefore holds the provisional background to 3.4–5.8 digits [R-PHI-G] (was 4–6) in the assumed field order, x order
  and normalisation. A swapped field or reversed x would differ at O(1).
- **check_00 holds no comparable values.** `S/prodprep/run_s1A/check_00/` holds the hand-off at column 16 against the
  quad-double line, plus the segment certificates. No element node lies on that line, so there was nothing there to
  spot-check element values against.

## 5. Production sizes (synthetic coefficients)

No real case.txt exists yet. To measure cost and memory, `t_real.py` and `t_prof.py` replaced tB2's blocks with tensors
of the production's shape, (N_t + 1, N_s + 1, M_e + 1) = (105, 137, 185) per field.
- The coefficients were A u 10^−(0.3a + 0.4b + 0.3k), with u uniform in (−1, 1), rounded to 0 below 10⁻⁵².
- The decay along x and σ is the one measured in §4. Along t it is assumed.
- Layout 1A was used, with 406 MB of quotients.
- The values and remainders of random data say nothing about the real case's tightness. Only the cost and memory carry
  over.

| run | cells | CPU-s | per cell | peak RSS |
|---|---|---|---|---|
| cell_jets, (1, 1) interior, PHI-C widths | 12 | 32.8 | 2.7 | 0.74 GB |
| cell_jets, (2, 1) strips and corner | 12 (28 strip evaluations) | 85.6 (blend 58.7) | 7.1 | 0.74 GB |
| phic.gphi_cells, μ = 1, k ≤ 3, the 12 interior cells | 12 | 262 | 21.8 | 1.52 GB |
| the same, one (t, σ) rectangle, side A | 8 | 161 (background 41) | 20.1 | 1.68 GB |
| the same, side B | 8 | 141 (background 37) | 17.6 | 1.79 GB |

The split in the last two rows:
- **The background.** It costs about 19 CPU-s per call of `cell_jets` almost whatever the number of cells. In each batch
  phic calls it once for the cells and once for the 32 p-table pieces of the rectangle.
- **phic's own stages.** They cost 13–15 CPU-s per cell. PHI-C measured 7–9 per cell plus 25 per batch-side, about 10–12
  per cell at 8 cells. [R-PHI-G] R-PHI-G traced it (`S/rphig/code_fix/t_trace.py AB`): in one process, one rectangle
  each, phic's own stages cost 12.95 and 13.89 CPU-s per cell (sides A, B) on PHI-C's provisional table and 12.93 and
  12.48 on production-size prodbg, stage by stage alike; the provisional table's calls cost 0.2–0.3 CPU-s per batch,
  production's 38.7–42.2. So the difference from PHI-C's 10–12 is the machine as it now is (CPU-s per unit of work rise
  when the other cores' jobs share caches and memory bandwidth), or the rectangle, not production's ĝ; PHI-C's rate
  measured today is 13–14. The 18–23 per cell below is today's rate and should fall, by up to about a quarter, on a
  quieter machine. (was: "I did not trace the difference. It may be load")

**Per-cell rate.** I take about 18–23 CPU-s per cell, central value 20:
- **Interior cells** cost 17.6–21.8.
- **Strip cells.** A neighbour's polynomial, like the own one, costs about 20 CPU-s per call almost whatever the number
  of cells: in the table's second row, three neighbour calls took 58.7 s. [R-PHI-G] (was "row B")
  - A strip side batch therefore pays about 40 CPU-s more, for its two calls (cells and p-table pieces), and about 120
    at the corner. [R-PHI-G] Measured by R-PHI-G on the recipe's corner batch (12 cells over two boxes, synthetic
    amplitudes × 10⁻⁶): background 252.8 CPU-s, phic's own 126.0; even if all of the 252.8 were surcharge, the element's
    average would rise by 0.2 CPU-s per cell, so 18–23 stands.
  - At PHI-C's widths, 17 of the 81 (t, σ) rectangles of each 1A element lie on a strip (21.0 % of the cells;
    `t_stripfrac.py`, float). One of them is the corner.
  - Averaged over an element, that is about 1.2 CPU-s per cell.

**Memory.**
- (1, D_A) fits: with the block store, the resident quotients are one or two blocks rather than 406 MB.
- The D* cases have tensors about twice as large, (153 or 137) × (185 or 201) × (up to 201). Their peak is estimated at
  2.0–2.3 GB at batch 12 and was not measured. Use `--batch 8` there. [R-PHI-G] For (1, D_A) the worst batch is now
  measured: 12 cells at the corner, 1.97 GB at production size (synthetic amplitudes × 10⁻⁶; above the 1.5–1.8 GB of the
  interior batches) and 1.51 GB on tB2, so `--batch 12` stands there. The D* estimate above was scaled from interior
  batches: the corner batch's peak is above theirs, so a D* corner batch of 12 could reach about 2.5 GB; `--batch 8`
  there stands, and a corner batch is to be measured on the pilot.

## 6. The elements that need targets, and their cost (task 4)

**Method** (`elements.py`, exact rationals).
- **Which elements meet the tilted domain.**
  - Chapter 87, def:tl5-wg-domains (line 2110): D^κ = D̄ ∩ {τ₁ ≤ u*} ∩ {τ₂ ≤ v*}, with τ₁ = u + κ′(v − 1/2), τ₂ = v +
    κ(u + 10) and D̄ = [−10, u*] × [1/2, v*]. Here u* = −2 (D_A) or −11/10 (D*), and v* = 7/2.
  - τ₁ and τ₂ do not decrease in u or v on D̄, so D^κ is a down-set of D̄. U_ij ⊂ D̄.
  - Hence U_ij meets D^κ exactly when its lower-left corner (u_lo, v_lo) lies in D^κ.
- **The corner in exact arithmetic.** u_lo = −10 exactly for i = 1. Otherwise u_lo = −1 + sinh(ξ_lo)/500 with ξ_lo
  rational, and it is bracketed by rationals: a partial Taylor sum of sinh from below, and an exponential series with
  its tail bound from above. Both admissibility conditions on κ were checked for κ = κ′ = 1/100 and 1/4 in both regions.
- **Thresholds.** Each element needs targets exactly when κ ≤ κ_ij := (v* − v_lo)/(u_lo + 10) and κ′ ≤ κ′_ij := (u* −
  u_lo)/(v_lo − 1/2).
  - The chapter leaves κ free in (0, 1/4].
  - The program uses κ = κ′ = 1/100 (R-RIG-AUD1 N5, DZ-FIX2).
- **φ_ij.**
  - φ = Φ_o(τ₁) + Φ_i(τ₂) does not decrease in u or v, so φ_ij = Φ_o(τ₁(corner)) + Φ_i(τ₂(corner)), and φ₁₁ = 0.
  - The rates a_o and a_i are the case's own and are fixed by no number in the text, so φ_ij itself is not computable
    here. The corner's τ values are in `elements.json`.
  - φ_ij ≥ 0 always, so f_ij ≥ f, and certifying B^Ξ_ij ≤ f is always sufficient.

| case | layout | need targets, κ = κ′ = 1/100 | need targets, κ = κ′ = 1/4 | thresholds κ_ij below 1/4 | cells per element (PHI-C widths) | cells (κ = 1/100) | CPU-h at 9–10 s/cell | CPU-h at 18–23 s/cell |
|---|---|---|---|---|---|---|---|---|
| (1, D_A) | 1A, 2 × 2 | all 4 | all 4 | none (lowest: (2, 2) at 0.2642) | 9 × 9 × 16 = 1,296 | 5,184 | 13.0–14.4 | 26–33 |
| (2, D*), provisional | 2S, 2 × 2 | all 4 | (1, 1), (1, 2), (2, 1) | (2, 2): 0.1938 | 17 × 9 × 16 = 2,448 | 9,792 (7,344 at 1/4) | 24.5–27.2 | 49–63 |
| (1, D*), provisional | 1S, 3 × 2 | all 6 | (1, 1), (1, 2), (2, 1), (3, 1) | (2, 2): 0.2253; (3, 2): 0.1806 | 12 × 9 × 16 = 1,728 | 10,368 (6,912 at 1/4) | 25.9–28.8 | 52–66 |
| three cases | | | | | | 25,344 | 63–70 | 127–162 |
| (2, D_A), provisional | 2A, as 1A | all 4 | all 4 | none | 1,296 | 5,184 | 13.0–14.4 | 26–33 |

Notes on the table:
- **κ′.** Every κ′_ij is above 1/4 (5.47, 6.09, 1.49, 1.42, 0.66, 0.264), so κ′ never decides.
- **The per-element counts** use phic's global chart at half-widths (2⁻⁵, 2⁻⁴, 2⁻⁴). They equal `phic.element_grid` for
  every element, and they reproduce PHI-C's 15,552 for seed 1 and 14,976 for seed 2.
- **Element-chart widths.** The same half-widths taken in each element's own chart give 6,960–7,936 cells per element:
  29,760, 29,760 and 44,144 for the three cases. That is 3.0–5.7 times as many per case. PHI-C validated the global
  widths (F3, F4), on the provisional background.
- **The D* rows are provisional.** Their layouts and counts are P-APPC2's provisional parameters (line 1309).

## 7. Ready for the real case.txt (a one-command recipe)

When segments 1–5 have ended and the production has run `rule assemble` for s1A, run the recipe below.
- OUT is the directory holding case.txt, digests.txt and the element files, presumably `S/prodprep/run_s1A/out`. It is
  only read.
- Everything is written under `S/rphig/grho_s1A/` and `S/rphig/grho_s1A.log`. [R-PHI-G] (was `S/phig/…`; the recipe runs
  the reader's fixed module in `S/rphig/code_fix/`, never with `python3 -O`, which would remove the case checks that are
  `assert`s; and a checkpoint is not to be resumed across a change of `prodbg.py` or `code/phic.py`, whose versions it
  does not record)
- `S/rphig/code_fix/s1A.cfg` [R-PHI-G] (a copy of `S/phig/s1A.cfg`) is my copy of the production's configuration. It has
  the same md5 as `S/prodprep/run_s1A/s1A.cfg` and `S/prodprep/cfg/s1A.cfg` (19fcb095).

```
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj;
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad;
OUT=$S/prodprep/run_s1A/out; cd $S/rphig/code_fix && [ "$(free -m | awk '/Mem:/{print $7}')" -gt 4000 ] &&
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 timeout 5900 nice -n 19 python3
prodbg.py grho --dir $OUT --cfg $S/rphig/code_fix/s1A.cfg --layout 1A --out $S/rphig/grho_s1A >> $S/rphig/grho_s1A.log
2>&1 ```

**What the command does:**
- It checks every element file's and hand-off's header digest against the configuration, and every digest of case.txt:
  block sha256s, nonzero counts, S1, S2, S0, the four z's and the case sha. [R-PHI-G] case.txt and digests.txt carry no
  parameter digest, so this alone binds case.txt to the configuration only by its sitting in the same directory, and not
  at all when --dir holds no element file or hand-off. The fixed module refuses such a --dir and requires digests.txt's
  hand-off sha256s to be the header digests of the hand-offs in --dir; `rule assemble` checked those hand-offs against
  the configuration before writing case.txt.
- On the first run only, it parses case.txt and writes the quotients to `grho_s1A/blocks/` and
  `grho_s1A/case_cache.npz`. Later runs load these, after checking the case sha against digests.txt.
- It runs phic over each element at μ = 1, k ≤ 3, at PHI-C's widths, in batches of 12 cells, checkpointing after each
  batch.

**How to run it:**
- Re-issue the same line until `grho_s1A.log` holds a line `element (i,j): G^rho <= … (rounded up; float …) over N of N
  cells` for (1,1), (1,2), (2,1) and (2,2). A line marked `PILOT, PARTIAL` is not an element's number. [R-PHI-G] Enter
  the rounded-up number: a55e57a0 printed `G^rho = %.6g`, rounded to nearest, which can lie below the bound
  (8.267321140779895 printed as 8.26732). A line marked `NO BOUND` means a cell's bound came out NaN or ∞: that element
  has no number until the cell is found and rerun.
- The 98-minute timeout ends a run, and the next one resumes from `grho_s1A/el_i_j_global.json`. A checkpoint written
  with another `--batch`, cover or case is refused, not resumed (§2.2).
- If a run is killed while it writes `case_cache.npz` on the first pass, delete that file. The next run then parses
  again. A damaged cache fails loudly; it is never read as data.
- The run needs about 26–33 CPU-hours in all.
  - At the share these jobs had beside production (about 0.2 of a core), that is 130–165 hours of wall time, or 88–112
    issues of the line. [R-PHI-G] (was 80–100: the timeout ends a run inside a batch, which is lost; at this share a
    12-cell batch takes about 20 minutes of wall time, so each 98-minute issue loses about 10 on average)
  - Once production's `rule` has finished, a job's share should be nearer one core: 26–33 hours, or 16–20 issues.

**Before the full run, the same line with:**
- `check` in place of `grho`, and without `--out`. It checks the digests and parses case.txt in memory, about 0.43 GB of
  quotients.
- Then `python3 realcheck.py $OUT $S/phig/s1A.cfg 1A` under the same prefix. This is a float spot check of the integers
  against every element file.
- `--batches 2` as a pilot. It writes into the same checkpoints, so the full run continues from it.
- Once more with `--chart element --batches 2`, to compare the two widths' tightness on production's ĝ. It uses its own
  checkpoints, `el_i_j_element.json`.

## 8. What I checked, and what I did not

**Checked:**
- §1 against P-APPC2 and rule.cpp, and exactly against rule's output on tB2 (a1).
- Every enclosure against independent evaluations:
  - mpmath at 50 digits;
  - rule's element files;
  - the assemble step's spot values and corner sums;
  - finite differences;
  - a float jet evaluation by the definition's sum over all elements (it shares prodbg's layout table and parser)
    [R-PHI-G];
  - [R-PHI-G] an evaluator that shares nothing with prodbg, by R-PHI-G (`myghat.py`), on thin cells and on the
    production's own cover cells;
  - gres5's floats through phic.
- One negative control that the tests must reject, and does.
- Segment 0's file: checksum, header and counts exactly; values in float.
- The element list in exact rationals; the cell counts against phic's own counter and PHI-C's totals.
- Cost and memory at the production's shape on synthetic data.
- That the memory changes and the block store leave the enclosures unchanged: bitwise for the block store (t_lazy); to
  the digits printed for t_a and t_b rerun on the final module.
- That the checkpoint guard refuses a resume with another batch size, and resumes the same run (§3). [R-PHI-G] R-PHI-G
  tried the case, the cover, the element, μ, kmax, K, nb, method and the batch size on the API, and the element on the
  command line: every one refused.

**Not checked:**
- **The real case.txt.** It does not exist yet. So nothing was checked against production's integers: neither the
  tightness of the enclosures on production's ĝ at PHI-C's widths, nor 𝒢^ϱ_ij itself.
- **rule_ref.py.** I did not run it. The reference values used were rule's own outputs: element files, spot values and
  digests.
- **gres coverage.** The comparison with gres covers two points on thin cells with NPH = 4. No float comparison was made
  at PHI-C's widths.
- **The D* cases' memory and cost.** These are estimates, and those layouts are provisional.
- [R-PHI-G] **The excess in phic's own stages** at production size (13–15 against 10–12 CPU-s per cell): traced by
  R-PHI-G. phic's own stages cost the same on either background (12.5–13.9 CPU-s per cell, paired in one process); the
  difference from PHI-C's 10–12 is the machine's present state or the rectangle, not production's ĝ
  (`S/rphig/code_fix/t_trace.py AB`).
- **phic's float items in n_sup (C3).** They are phic's and were not re-argued.
- **The rates and κ.** The rates a_o, a_i, and so the values φ_ij, are not fixed anywhere I read. Nor is the κ the paper
  will fix; I used the program's 1/100.
- **Parsing a production-size case.txt.** It is a one-time step of up to 53 million integers (20 blocks of 105 × 137 ×
  185). Its time and peak memory were not measured, because the synthetic runs replaced the parsed blocks rather than
  parsing a file of that size. The parser streams and holds one block (21 MB of quotients) at a time.
- **Wall time.** It was measured only at about 0.2 of a core, beside production.

## 9. What is left

1. **Run (1, D_A)** on the real case.txt with the recipe of §7 once it is assembled. This is about 26–33 CPU-hours.
   Enter 𝒢^ϱ_ij and ϱ_ij = ϱ_t/(2𝒢^ϱ_ij) with the certificates [[pending:computational-appc-targets]].
2. **Pilot the widths first.** Compare two batches at the global widths against two at the element's own widths on
   production's ĝ, and pick the cover from that. PHI-C's F3/F4 were measured on the provisional background. [R-PHI-G]
   The pilot of §7 (`--batches 2`: side A first, cells in index order) reaches the corner in (2, 2) only, the ξ-strip in
   (2, 1), the v-strip in (1, 2), and neither strip in (1, 1) (`S/rphig/code_fix/t_pilot_kinds.py`). On tB2 the corner
   batch's 𝒢^Φ_3 is 277 against 8.27 on the strip pilot, so the corner can set an element's number: read the comparison
   in (2, 2), or pilot a corner batch of each element.
3. **Cheaper runs.** None of these is needed for correctness:
   - share each rectangle's jets and p-tables between its two side batches (phic's `jets=` and `ptab=` arguments allow
     it). This saves about 2.4 CPU-s per cell of about 20;
   - truncate the coefficient tensors rigorously, with Markov's bound sup|T_n^(r)| = Π_(q<r)(n² − q²)/(2q + 1) on the
     dropped tail. A background call's cost is mostly work over the whole tensor: a call costs about the same for 8
     cells as for 32;
   - give one background call several rectangles, for the same reason;
   - trace phic's own excess. [R-PHI-G] Done by R-PHI-G: it is not production's ĝ (§5).
4. **The D* cases.** When their parameters are fixed:
   - rerun `elements.py` (the list depends on the layouts and on κ);
   - run with `--batch 8`;
   - measure memory on a pilot.

   (2, D_A) uses layout 1A, so its list and counts are those of (1, D_A).
5. **The tilt κ.** If the paper fixes κ, the element list follows from the thresholds in §6.
   - An upper-row element beyond the first column of a D* case drops out once κ exceeds its threshold: 0.1806 for (1,
     D*)'s (3, 2), 0.1938 for (2, D*)'s (2, 2), 0.2253 for (1, D*)'s (2, 2).
   - (1, D_A) keeps all four elements for every admissible κ.
6. **The changes phic would need, C1–C3,** if the adapter is to become part of phic rather than sit beside it.
