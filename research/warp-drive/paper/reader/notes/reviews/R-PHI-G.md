# R-PHI-G: an independent reading of PHI-G (production's ĝ as the background of the 𝒢^Φ code)

Reader: R-PHI-G, 2026-12-06. Branch ccr-af9edcf6-9a60sz at 34d24ea8 (3c31e3f5 at the end; none of the files read here
changed). S = `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`. I edited
no repository file and committed nothing. All work is in `S/rphig/`, with a running log in `S/rphig/NOTES.md`. The author
of PHI-G is referred to as they.

**What I read.** The report `S/reader/reports/PHI-G.md` (md5 06200aa7, 392 lines; the repository's
`notes/reports/PHI-G.md`, md5 47ef93ff, is the same text rewrapped: equal after whitespace normalisation). Line numbers
below are the original's. The code in `S/phig/` (read only): `prodbg.py` a55e57a0 (every md5 of the report's file table
matches), `prodfl.py`, `elements.py`, `elemfile.py`, `realcheck.py`, `gres_prod.py`, the tests and their logs, and
`code/` (`phic.py` 22124672, `eng/` identical to `S/rphic/code_fix/eng/`). PHI-C's report and R-PHI-C's review
(`notes/reports/PHI-C.md` 86566a5b, `notes/reviews/R-PHI-C.md` 967635c4). `reader/rule/rule.cpp` (f262af7d),
`README.md` (f7352d40), `cfg/tB2.cfg` (c7d91299). `S/prodprep/run_s1A/s1A.cfg` (19fcb095) and `out/elem_00.bin` with
its `.sha256` (memory-mapped read only, never copied). `proofs/P-APPC2.md` (443c510e): eq:appc-seedform (110–113),
def:appc-pou, def:appc-layouts, the rule's output (750–900), the overlap and the targets (1140–1300).
`chapters/87-ten-l5.md` (6a21e38a): lem:tl5-seed, def:tl5-wg-domains (2108–2118), prop:tl5-xt-seed (3218–3250).

**What I ran** (one job at a time, nice 19, autogroup 10, oom_score_adj 800, one thread, under 2.5 GB, more than 4,000 MB
available at each start, on a copy `S/rphig/code_fix/` of `S/phig/`): my own build of `rule` (reproducing tB2
byte-for-byte and the s1A digest); tests (a), (b), (c) and (b)'s negative control on PHI-G's final module; an
independent evaluator of ĝ and two tests of the enclosures against it, on thin cells and on the production's own cover
cells, each with its negative control; my own reader of
segment 0's element file; the checkpoint guard on tB2 under nine mismatches, and the command line under one; the printed
line and the binding of case.txt end to end; a paired trace of phic's own stages, provisional against production-size
background, and the recipe's worst batch on three sets of blocks; which cells the pilot reaches; and, on the fixed
module, the checkpoint and command-line tests again.

## Verdict

**CONFIRMED WITH THE FIXED COPY.** No M.

- ĝ is the appendix's, symbol by symbol (§1). Every piece of prodbg is a bound, and the dispatcher is phic's only route
  to a background; C1–C3 are correct and complete (§2).
- Tests (a), (b), (c) and (b)'s negative control reproduce PHI-G's logs on the final module. An evaluator that shares
  nothing with prodbg or prodfl agrees with prodbg's enclosures on thin cells and on the production's own cover cells,
  0 outside in 1,520 value and 17,600 jet comparisons, and both its negative controls fail on the strips (§3).
- Segment 0's element file passes my own reader exactly: sha256, header digest = `rule params`, 30,414 records = node
  ownership (§3).
- The checkpoint guard refuses every mismatch tried and counts an element complete only when every cell is covered (§4).
- The element list at the program's κ drops nothing; φ ≥ 0, so B ≤ f suffices; the cell counts reproduce (§5). The cost
  arithmetic holds (§6): phic's own stages cost the same on either background, so production's ĝ adds only its own
  calls (m6); the recipe's worst batch, 12 cells at the corner, moves the element's average by at most 0.2 CPU-s per
  cell, and it fits, peaking at 1.97 GB at production size, above the 1.5–1.8 printed (m5).

What needed fixing is what the driver and the command line report, not the enclosures: a NaN that Python's `max` drops
(m1), a 𝒢^ρ printed rounded to nearest (m2), and case.txt bound to the configuration only by sitting beside the files
that carry the digest (m3). The fixed module `S/rphig/code_fix/prodbg.py` (md5 0cb8e30eaf989b55a3b7b0cb1e7dcd11) repairs
all three; the checkpoint, command-line and (a), (b) tests pass on it; and the fixed copy `S/rphig/PHI-G.fixed.md` points
§7's recipe at it. m4–m6 are gaps in the report that I closed by measurement; n1–n10 are wording. With the fixed module
the recipe can be run once `rule assemble` has written case.txt.

## Findings

No M. Grades as the brief defines them: M an enclosure that is not a bound, a ĝ that is not the appendix's, a test that
does not test what it says, or an element list that drops an element needing targets; m a gap or mislabel that does not
change a bound; n wording. Report lines are the original's (`S/reader/reports/PHI-G.md`, 06200aa7); code lines are
`S/phig/prodbg.py` a55e57a0 unless named.

| # | grade | where | what is wrong | fix |
|---|---|---|---|---|
| m1 | m | prodbg.py 932–933 (also phic.py 1173, 1181) | The element's 𝒢^Φ_w is a Python `max` over batches and 𝒢^ρ a Python `max` over k. Python's `max` keeps its running value when compared with NaN, so a NaN that is not the first operand is dropped: a cell whose bound came out NaN at k ≥ 1, or in a later batch's 𝒢^Φ_w, leaves a finite 𝒢^ρ that is not a bound (§4, case 6: one NaN among the k = 3 bounds and a55e57a0 reports 𝒢^ρ = 2.99957, below the other cells' finite k = 3 bounds of up to 3.99996; case 7: a NaN 𝒢^Φ_w is reported as 4.0; the command line prints the same). No run produced a NaN, and phic's `upper()` maps NaN to ∞, but numpy's einsum turns ∞·0 back into NaN, so it is not excluded. | Map NaN to +∞ before every maximum, carry `finite`, print `NO BOUND` (fixed module); cases 6 and 7 now give ∞ and the command line prints `NO BOUND`. phic's `gphi_element` needs the same if it is ever used for a number. |
| m2 | m | prodbg.py 983–985; report 227, 332 | The command line prints a complete element's 𝒢^ρ as `= %.6g`, rounded to nearest, and §7 tells the reader to take that line as the element's number: the printed value can lie below the bound by half a unit in the sixth digit (PHI-G's pilot: 8.267321140779895 printed 8.26732). | Print the bound rounded up, with the float beside it; §7 of the fixed copy names that line; through the command line a55e57a0 printed `G^rho = 3.99996` for 3.99996338171663 and the fixed module prints `G^rho <= 3.99997 (rounded up; float 3.99996338171663)`. |
| m3 | m | prodbg.py 956–964; report 105, 327 | case.txt and digests.txt carry no parameter digest; the command line checks the digests of the element files and hand-offs in `--dir` only, so case.txt is bound to the configuration only by sitting beside them, and not at all if `--dir` holds none (the loop is empty and `check` passes). | Refuse a `--dir` without element files or hand-offs, and require digests.txt's `handoff s sha256` lines to equal the hand-offs' header digests (rule assemble checked those hand-offs against the configuration, rule.cpp `read_handoff`). Tried: a55e57a0 accepts a digests.txt whose hand-off digest was altered and a `--dir` with no element file or hand-off; the fixed module refuses both and accepts tB2. |
| m4 | m | report 26, 118, 206, 354 | "an independent float evaluation": prodfl imports prodbg's `LAYOUTS`, `VLAY` and `Case` (prodfl.py 23, 29–32, 55–64, 169–174), so a2's full ĝ, b1 and b2 share prodbg's transcription of the layout and its parser, and no test of PHI-G's checks c, d, c′, d′ or the boxes against the text. Not M: §3 describes b2 accurately (line 206), and the shared part is right. | Say so; closed here by `myghat.py`, which shares nothing (t_mine and t_wide PASS; their negative controls FAIL at every strip point). |
| m5 | m | report 34, 283 | §5 gives "1.5–1.8 GB for batches of 8–12 cells" from interior batches: t_prof's phic rows are interior, and its strip and corner row is `cell_jets` alone (0.74 GB). The recipe's worst batch, 12 side-A cells meeting the corner, where phic carries the corner's Taylor models through `Side` and stage 2, was not measured, and PHI-G's synthetic set-up cannot measure it: phic refuses that batch on t_prof's blocks (`TMK pow: range reaches 0`, an artefact of independent random neighbours, §6). Measured at production size with the synthetic amplitudes × 10⁻⁶ it peaks at 1.97 GB, above the 1.5–1.8 printed (1.51 GB on tB2); it fits, so not M, but the figure is not the worst batch's. | Give the measured worst batch and say that the synthetic blocks take only interior batches through phic (fixed copy: Summary and §5). `--batch 12` stands for (1, D_A). The D* estimate (2.0–2.3 GB at batch 12) is scaled from interior batches, so a D* corner batch of 12 could reach about 2.5 GB: keep `--batch 8` there and measure a corner batch on the pilot. |
| m6 | m | report 37, 272, 368 | phic's own 13–15 CPU-s per cell "against PHI-C's 10–12" is left untraced with a guess (load), and the Summary sets 17.6–21.8 per interior cell "against PHI-C's 9–10" (line 35), which reads as production's ĝ doubling the cost. Paired in one process (§6), phic's own stages cost 12.5–13.9 per cell on either background, stage by stage; production's ĝ adds only its own calls, 4.8–5.3 per interior cell; and PHI-C's provisional cell costs 13.0–13.9 today. Like for like the ratio is about 1.3, and 18–23 per cell is the present machine's rate. | Say so (fixed copy: Summary, §5, §8). The estimates stand as today's; they should fall, by up to about a quarter, on a quieter machine. |
| n1 | n | report 32, 251 | "4–6 digits": relative differences 1.6 × 10⁻⁶ to 3.6 × 10⁻⁴ are 3.4–5.8 digits. | "3.4–5.8 digits". |
| n2 | n | report 242 | "difference below 2 × 10⁻¹¹⁹": it is an exact tie. The last node of (2, ·) is ξ = m₂ + h₂ = −3421/500 = ξ_e = XB[32]; the rule "first column with ξ_a ≤ XB[i+1]" puts it in column 31, as the report says. t_elem's printed −2.893 × 10⁻⁸⁹ is the lower end of a ball about 0. | "an exact tie". |
| n3 | n | report 183–184 | "Passing fl_down(h) covers the h side" holds only with phic's (1 + 64U): phic forms fl(1/h_down), which can round below 1/h. "phic covers it, if at all" can be settled: a's error reaches ξ⁽ᵏ⁾ (k ≤ 3) times at most 6a²/((u + 1)² + a²) ≤ 2.4 × 10⁻³, below 10⁻³ U, and with fl(1/h), fl(1/h′) to at most the third power and three additions n_sup's float parts come to about 12 U, inside 64 U (phic.py 403). | The fixed copy says this. |
| n4 | n | report 223 | "t_c … was not rerun": I reran it on a55e57a0; the ratios are identical to four decimals. | Drop the caveat. |
| n5 | n | report 276 | "in row B": no row is named B; it is the table's second row. | "the table's second row". |
| n6 | n | prodbg.py 929–933 | With no finished batch (`--batches 0`, or a first batch killed), the aggregation fails with numpy's "zero-size array" instead of a message. | A message (fixed module). |
| n7 | n | prodbg.py 905–906 | The checkpoint carries no version of prodbg or phic: a resume after a change mixes batches of two versions without a word. Harmless for the fixed module (the per-batch records are the same; the aggregation is recomputed on every run). | Add the md5s of prodbg.py and phic.py to the metadata before the production run starts, or state the rule in §7. |
| n8 | n | prodbg.py 317–363, 460, 622 | The case-side checks of `Case`, the Cauchy-bound precondition and the seed's branch guard are `assert`s, removed by `python3 -O`. | The fixed copy's §7 says never to run with -O (or make them `raise`). |
| n9 | n | report 336 | "80–100 issues": the driver has no wall budget, so each 98-minute issue loses its batch in progress, about 10 minutes on average at 0.2 of a core: about 88–112 issues. | "88–112", or add a budget. |
| n10 | n | report 377 (§9 item 2) | "Pilot the widths first … two batches": the pilot of §7 (`--batches 2`: side A first, cells in index order) reaches the corner in (2, 2) only, the ξ-strip in (2, 1), the v-strip in (1, 2), and neither strip in (1, 1) (`t_pilot_kinds.py`). On tB2 the corner batch's 𝒢^Φ_3 is 277 against the strip pilot's 8.27, so the corner can set an element's number, and a comparison of widths read on (1, 1) would not see it. | Say which cells the pilot reaches and read the comparison in (2, 2), or pilot a corner batch of each element (fixed copy, §9 item 2). |

## 1. ĝ derived independently (check 1)

I derived ĝ on U_ij from P-APPC2 and chapter 87 alone and typed it into an evaluator that
shares no code with prodbg or prodfl (`code_fix/myghat.py`: its own case.txt parser, its own layout table typed from
def:appc-layouts, its own partition, the seed in the original form of lem:tl5-seed, its own Chebyshev sums; mpmath at
90 digits). Symbol by symbol against PHI-G §1 (lines 47–106):

| item | the text | PHI-G §1 | agree |
|---|---|---|---|
| chart | ξ = arsinh((u + 1)/a), a = 1/500; t = (ξ − m_i)/h_i, σ = (v − m′_j)/h′_j, x itself (eq:appc-element) | lines 59, 62 | yes |
| ends | ξ₀ = −arsinh 4500 (u = −10), ξ_A = −arsinh 500 (u = −2), ξ* = −arsinh 50 (u = −11/10) | line 60 | yes |
| layout 1A | c₁ = −801/100, d = 11/200; boxes [−1821/200, −7891/1000], [−813/100, −3421/500]; c′₁ = 2, d′ = 3/80; [1/2, 21231/10000], [18769/10000, 7171/2000] (def:appc-layouts) | m, h, m′, h′ at lines 64–67 | yes: m₁ = −4249/500, h₁ = 607/1000, m₂ = −3743/500, h₂ = 161/250, m′₁ = 26231/20000, h′₁ = 16231/20000, m′₂ = 1707/625, h′₂ = 8543/10000, by hand and by the assertion in `t_mine.py` |
| U_ij | [c_(i−1) − d, c_i + d] × [c′_(j−1) − d′, c′_j + d′], outer ends ξ₀, the top, 1/2, 7/2; v-ranges [1/2, 163/80], [157/80, 7/2] | lines 71–73 | yes |
| fields | R = R_s + (v − ½)⁴ Σχψ G^R, W likewise, F = (v − ½)⁴ Σχψ G^F (eq:appc-seedform, κ = 4 the contact order, lines 110–113) | lines 75–79 | yes |
| G^F_ij | Σ z 10⁻ᵖ T_a(t) T_b(σ) T_k(x), each in its own chart (eq:appc-fields) | line 75 | yes |
| Φ | e^(−1/s)/(e^(−1/s) + e^(−1/(1−s))) = 1/(1 + e^g), g = 1/s − 1/(1 − s) = (1 − 2s)/(s(1 − s)); Φ_l = Φ((ξ − c_l + d)/(2d)), Φ₀ = 1, Φ_n = 0, χ_i = Φ_(i−1) − Φ_i (def:appc-pou) | lines 82–84 | yes |
| blend | Σχψ ≡ 1, so P = G_ij + Σ_(≠) χψ (G′ − G_ij) everywhere, nonzero only on the strips (prop:appc-overlap, eq:appc-delta 1168) | lines 86–90 | yes |
| seed | e^(2R)(R − 1)/(R + 1) = e^(v−2u)(u + 1)/(u − 1); G(R) = 2R + log((R − 1)/(R + 1)) has G′ = 2/f, so ∂_vR = f/2, ∂_uR = (−2/g)/(2/f) = −f/g; e^(2W) = (R + 1)²u²e^(v−2u−2R)/(2R²(u − 1)²), which with the radius equation is f/(2g) | line 92 | yes (myghat uses the original form of W; the tests agree with prodbg's f/(2g) to the last digit) |
| integers | z = ⌊10ᵖC + ½⌋; case.txt block order and line format (rule.cpp 508–580) | lines 95–106 | yes; a1 below confirms the node conventions exactly |

There is no discrepancy, so no M under check 1.

## 2. Rigour of each piece (check 2)

I read `prodbg.py` (a55e57a0) in full. Each piece is a bound:

- **Integer → Ball** (`coef_ball`, 305; `parse_case`, 231–302). CPython's int/int true division is correctly rounded, so
  |z/10ᵖ − mid| ≤ 2⁻⁵³|mid|(1 + 2⁻⁵³), and the radius |mid| 2⁻⁵² (1 + 2⁻⁵⁰), rounded to nearest, is at least twice that.
  Every nonzero |z 10⁻ᵖ| ≥ 10⁻⁵² is normal. z = 0 gives the exact Ball 0.
- **Rationals** (`qball`, 81–87): mid = float(q), radius nextafter(|Fr(mid) − q|, +∞). Exact. `fl_down` (90) is the
  largest float ≤ q.
- **Charts** (`cell_jets`, 772–790; `chart_jets`, 721–727; `use_box_chart`, 841–851). ξ = m + h t and U = −1 + a sinh ξ
  in Taylor-model arithmetic from Balls of the exact rationals; the u-jets of ξ as −log(w + √(w² + 1)), w = −500(u + 1)
  > 0, in Ball-jet arithmetic; t, σ from them with Balls of 1/h, 1/h′. The neighbour map t′ = α + βt is exact in
  rationals (`poly_other`, 753–770). The cover is rounded outward to the 2⁻²⁴ grid, the t-ends through arb.
- **fl(1/500) at 0.1875 U.** prodbg itself uses the exact A_Q = 1/500 (78). The 0.1875 U is phic's `xi_derivs_ball`
  default a (phic.py 370): |fl(1/500) − 1/500| = 3/16 · 2⁻⁵³ · 1/500 exactly (I checked it in rationals). It enters ξ⁽ᵏ⁾
  relatively at most 6a²/((u + 1)² + a²) times that (the factor is 1, 3 and about 6 for k = 1, 2, 3), so below 10⁻⁵ U on
  (1, D_A), where |u + 1| ≥ 1, and below 10⁻³ U on D*, where |u + 1| ≥ 1/10. With fl(1/h) and fl(1/h′) (one rounding
  each, raised to at most the third power) and at most three float additions of positive terms, n_sup's float parts come
  to about 12 U relative at k ≤ 3, inside the 64 U phic adds (phic.py 403). So C3's "if at all" (line 184) can be
  replaced by this bound, and line 183's "passing fl_down(h) covers the h side" holds with that factor, not by itself:
  fl(1/h_down) can round below 1/h (n3).
- **Chebyshev evaluation and derivatives.** The own polynomial goes through the engine's `share_plan` and
  `enclose_tmk_shared` with a shape proxy (`poly_own`, 729–751), the derivatives through `chebder_ball` depth first
  (`deriv_iter`, 691–707). A neighbour's polynomial is re-expanded at the exact rational centre and half-width
  (`remat_q`, 373–414) and contracted by `enclose_list_B` (416–451), which mirror `cells.remat` and
  `cells3.enclose_tmk_list` line for line.
- **The seed** (`seed_tmk`, 601–627; `seed_jets`, 629–689). One Taylor-model Newton step for G(R) = H with a mean-value
  enclosure: G′ = 2/f ≥ 2 on R > 1, so |R − R̃| ≤ |G(R̃) − H|/2, and the hull of R̃ ± ρ is taken; the slope interval
  [f(X_lo)/2, f(X_hi)/2] is valid because f increases. The assertion X_lo > 1 (622) guards the branch. Higher jets come
  order by order from ∂_uR = −f/g, ∂_vR = f/2, and W_s = ½ log(f/(2g)).
- **χ and ψ** (`_cauchy` 453, `phi_table` 469, `phi_coef_bounds` 500, `phi_jet` 550). The closed form in Taylor-model
  arithmetic only where the cell's s-range lies in [1/100, 99/100] and g varies by at most ½; elsewhere constant Ball
  coefficients from the union of: an arb series on 9,800 pieces of [1/100, 99/100]; the Cauchy bound of lem:appc-pou's
  proof near 0 and 1, which I checked is monotone in s′ (numerator increasing while k < 2/(3s′), denominator decreasing),
  as the code's assertion 3 s k < 2 (460) requires; monotonicity for k = 0; 0 and 1 outside (0, 1). The float bounds
  0.01 and 0.99 overlap the table's rational ends on the safe side. The branch where the cell's range is a single
  point (lo = hi) is unreachable from a cell of positive width (n, not listed).
- **The jets** (`compose_chart` with the jets of t(u), σ(v)) and the blend (803–833): P starts as G_ij, each neighbour
  adds w·(G′ − G_ij) against the copy G0 kept apart (825–828), never against the running sum.
- **The dispatcher is the only route.** phic reaches a background only through `C3.cell_jets_tmk_shared`, looked up as a
  module attribute at every call: `gphi_cells` (phic.py 1043), `p_tables` (413), `p_tables_x` (1190), `_gram_check`
  (1213), and `letters.py` (180). `install()` (884) rebinds that attribute; `_dispatch` (878) sends a ProdBackground to
  `bg.cell_jets` and anything else to the original. `CL.CHART` is read outside it only in `xi_derivs_ball`'s default a
  (C3), `xi_to_t`/`v_to_s` and the element helpers (C2), none of them on prodbg's path. My paired trace (§6) times every
  call through the attribute and sees all of the background's work there.
- **C1–C3 are correct and complete.** C1 (the hook), C2 (the global-chart element helpers) and C3 (n_sup's float h, h′
  and a) are the only places where phic assumes the global chart; `side_of` and `ts_box_ids` read the cells' x and
  (t, σ) only to group them, which is chart-free.

What the tests do not reach, I checked by reading: the wide cells of the production's covers, whose partition argument
runs across 0 and 1 (§3, test w, closes this by measurement); the NaN handling of the driver (m1); the printed number
(m2); and the command line's binding of case.txt (m3).

## 3. The tests re-run (check 3)

**My own build of rule.** I built `reader/rule/` into `S/rphig/build/` and ran tB2 myself (`rule run` for the three
segments, then `rule assemble`, into `code_fix/tB2/`). The case sha256 is 7e303156…, as PHI-G's. elem_00 to elem_02,
handoff_00 and digests.txt are byte-identical to PHI-G's, and `rule params` gives the parameter digest 1d280788…. Every
test below reads that directory.

**PHI-G's tests on the final module** (`prodbg.py` a55e57a0; logs `code_fix/t_*_r.log`):

| test | result | against PHI-G's log |
|---|---|---|
| (a) `t_a.py` | PASS: a1 worst 0.093 of the rounding bound; a2 0 failures at 192 nodes (100 on strips); a3 spot values and all 60 corner sums inside | identical to `t_a3.log` apart from the CPU lines |
| (b) `t_b.py` | PASS: b1 and b2 2,000 comparisons each, 0 outside, worst 0.186 and 0.005 | identical to `t_b3.log` |
| (b) with `PRODBG_MUTANT=noblend` | FAIL: b1 1,200 and b2 1,194 of 2,000 outside, every strip point, no interior point | identical to `t_b_mutant.log` |
| (c) `t_c.py` | PASS: P1 and P2 ratios 1.0000, 1.0316/1.0669, 1.0625/1.1053, 1.0835/1.1846 and 1.0000, 1.0316/1.0656, 1.0625/1.1025, 1.0835/1.1782; phic 62.1 and 69.3 CPU-s; 0.84 GB | the same four decimals as the report's table (lines 214–219) |

So the caveat of line 223 (t_c not rerun after the memory changes) can go (n4).

**Do they test what they say?** (a) and (c) do. (b) does as §3 states it (line 206: prodfl's float jets use the
definition's sum over all elements, not prodbg's overlap form), but the Summary's "an independent float evaluation"
(line 26) and §8's (line 354) overstate it: prodfl imports prodbg's layout table, its v-layout and its case parser
(`prodfl.py` 23, 29–32, 55–64, 169–174), and so does a2's "full ĝ in mpmath". A wrong c, d, c′ or d′ in `LAYOUTS` would
move prodbg and prodfl together and pass a2, b1 and b2; a1 is chart-free and does not see it either (m4). I closed this
by measurement with an evaluator that shares nothing with either:

- **(i) `t_mine.py`** against `myghat.py` (its own case parser, its own layout table typed from def:appc-layouts, its own
  partition and Chebyshev sums, and the seed in lem:tl5-seed's original form e^(2W) = (R + 1)²u²e^(v−2u−2R)/(2R²(u −
  1)²), not f/(2g); mpmath at 90 digits). On thin cells: 800 values at 160 points (89 of them on strips or corners) and
  3,200 jet coefficients (|α| ≤ 3, five fields) at 32 points, by central differences at h = 10⁻¹⁸ and 2 × 10⁻¹⁸ with
  tolerance 2|D_h − D_2h| + 10⁻³⁰: 0 outside, worst ratio 0.186. prodbg's m, h, m′, h′ equal mine exactly. **Negative
  control** (`noblend`): 299 of 800 values and 2,397 of 3,200 coefficients outside, all of them on the 24 strip and
  corner points, none on the 8 interior points. 42 CPU-s.
- **(w) `t_wide.py`** on the production's own cover cells. PHI-G's tests use thin cells; the run uses cells at PHI-C's
  widths, which in the element chart are 0.21 wide in t and σ and whose partition argument runs across 0 and 1 (so χψ
  comes from the constant-coefficient branch of `phi_coef_bounds`, not the closed form). For each of the four tB2
  elements I took the cover (`elem_grid(chart='global')`, 1,296 cells), three cells meeting the corner, two meeting only
  the ξ-strip, two only the v-strip and two interior cells, and at each cell's centre and three random points compared
  myghat's values and all 20 jet coefficients × 5 fields with the Taylor model's range over the cell. **PASS**: 720
  values at 144 points in 36 cover cells and 14,400 jet coefficients, 0 outside; the worst |mine − centre| / (half-width +
  tol) is 0.939, so the ranges are close to tight somewhere, as a range over a wide cell should be. 105 CPU-s.
  **Negative control** (`noblend`): FAIL, 302 of the 14,400 coefficients outside (worst ratio 341), in 22 of the 28
  strip and corner cells (10 of 12 corner, 5 of 8 ξ-strip, 7 of 8 v-strip) and none of the 8 interior cells; no value
  falls outside, because on a cell this wide the value ranges are wider than G′ − G_ij on tB2. So on the production's
  own cells the blend is checked through the jets, less sharply than on thin cells, where (i) catches it at every strip
  point.

**Segment 0's element file** (`t_elem_mine.py`, my own reader written from rule.cpp 470–478 and `put_int` 167–170;
nothing of `elemfile.py` or `t_elem.py`; the file memory-mapped read only and never copied). Results:

- **sha256** 34cf8d16443ad2cd… of the 1,124,559,907 bytes, streamed through the map, equals `elem_00.bin.sha256`.
- **Header** `RULEEL2` / `case e725aa99f65f83b33d2b6c4a37959f6fbbbc1eb420905c6a7e4b46acfb963d13 seg 0 records 30414`;
  that digest is what my build's `rule params S/prodprep/run_s1A/s1A.cfg` prints.
- **Ownership**, computed from rule.cpp's setup_elements in mpmath at 100 digits (node ξ_a = m − h cos(πa/N_t) belongs
  to the first column i with ξ_a ≤ XB[i+1]; segment 0 is columns 0–15): (1, 1) and (1, 2) own a = 0–86, (2, 1) and (2,
  2) a = 0–23. The file holds 30,414 records, 11,919, 11,919, 3,288 and 3,288 by element, with exactly those (a, b)
  sets; NXe = 185 throughout; (e, a, b) strictly increasing; no trailing bytes; the longest value 40 bytes. The only
  boundary decisions are exact ties, a = 104 of (2, ·) at XB[32] (n2); every other comparison is clear by at least 2.9 ×
  10⁻⁴.
- **Values (float)**, at 12 nodes of my own choosing (seeded, three per element): Γ against (F_prov − F_seed)/(v − ½)⁴
  of PHI-C's provisional table. At 9 nodes max_k|ΔΓ|/max_k|Γ| is 3 × 10⁻⁷ to 3.6 × 10⁻⁴ over the fields, which matches
  the report's 1.6 × 10⁻⁶ to 3.6 × 10⁻⁴. At three nodes of (1, 1) near v = ½ (v − ½ = 0.13, 0.31, 0.036) Γ_R and Γ_W
  differ by 10⁻³ to 2 × 10⁴ relative (Γ_s by up to 4 × 10⁻³); there Γ_R is as small as 10⁻⁷ and (v − ½)⁴ as small as 1.7
  × 10⁻⁶, and the fields themselves agree to 4.5 × 10⁻⁹ absolute (`t_elem_diag.py`), so it is the quotient that is
  ill-conditioned, not the file that disagrees. The report's six nodes (`t_elem.log`, all at v ≥ 1.31) avoid that
  region; its conclusion stands, and its "4–6 digits" is 3.4–5.8 (n1).
- 8.6 CPU-s; resident 1.14 GB, of mapped file pages, as PHI-G's.

## 4. The checkpoint guard (check 4)

**What it binds.** `gphi_element_prod` (prodbg.py 892–939) writes, beside the finished batches, `n`, `batch`, `mu`,
`kmax`, `K`, `nb`, `method`, `case` (the case sha256), `el` and `cells_md5` (an md5 of the cover's float endpoints), and
refuses any run whose value of any of them differs (905–911). An element is complete only when the union of the finished
batches' recorded cells is the whole cover, `covered == set(range(len(cells)))` (937), not when every batch number is
present. The checkpoint's file name carries the element and the chart. So a mismatch of case, cover, batch size or
parameters cannot be resumed, and nothing short of every cell is reported complete.

**Tried, on the API** (`code_fix/t_ck_mine.py`: tB2, element (2, 1), batch 4, hand-written checkpoints with the run's own
metadata and made-up numbers, the driver called with `max_batches=0` so that it only checks and aggregates):

| case | a55e57a0 | fixed module |
|---|---|---|
| 1. every batch, every cell | complete, 1,296 of 1,296 | the same |
| 2. one cell dropped from batch 5's record | not complete, 1,295 of 1,296 | the same |
| 3. another case sha | refused (`case`) | the same |
| 4. the same cells, two swapped (another cover order) | refused (`cells_md5`) | the same |
| 5a–g. μ 0.5; kmax 2; K 4; nb 8; method `cover`; element (2, 2) with (2, 1)'s checkpoint; batch 3 | each refused, naming the field | the same |
| 6. a NaN in one cell's k = 3 bound (batch 7) | complete, **𝒢^ρ 2.99957**: the k = 3 maximum is NaN and Python's `max` drops it, so the element reports less than the other cells' finite k = 3 bounds (3.99996) | 𝒢^ρ = ∞ |
| 7. a NaN 𝒢^Φ_w in batch 7, k = 3 | 𝒢^Φ_w(3) = **4.0**, the NaN dropped | 𝒢^Φ_w(3) = ∞ |
| 8. no finished batch | numpy's "zero-size array to reduction operation maximum" | "element (2,1): no finished batch to report" |

So the guard refuses every mismatch the brief names (case, cover, batch size, parameters) and also the element, and
completeness is by cells (case 2). What it does not do is the aggregation: m1 (cases 6, 7) and n6 (case 8).

**Tried, on the command line** (PHI-G's own pilot checkpoint `el_2_1_global.json`, copied to `code_fix/ck_real/`):

- **Resume.** `prodbg.py grho --elements "2,1" --batch 4 --batches 1` on tB2 with PHI-G's checkpoint resumes without
  computing (the whole job 5 CPU-s) and prints `PILOT, PARTIAL: G^rho >= 8.26732` (a55e57a0) or `>= 8.267321140779895`
  (fixed).
- **The one mismatch tried:** the same checkpoint copied to `el_2_2_global.json` and `--elements "2,2"`: refused by both,
  `checkpoint … was written with el = [2, 1], this run has [2, 2]`, exit 1. (PHI-G tried another `--batch` the same way.)
- **The printed line of a complete element** (`t_cli_print.py`: case 1's and case 6's checkpoints through the command
  line, nothing computed): a55e57a0 prints `G^rho = 3.99996` for a bound of 3.99996338171663, below it (m2), and
  `G^rho = 2.99957` with the NaN (m1); the fixed module prints `G^rho <= 3.99997 (rounded up; float 3.99996338171663)`
  and `NO BOUND (a cell gave NaN or inf): G^rho <= inf`.
- **The binding of case.txt** (`t_cli_mine.sh`, `prodbg.py check`): on tB2 both accept. With digests.txt's hand-off 1
  digest altered (case.txt, its sha and every block digest unchanged, the element files and hand-offs those of the
  configuration), a55e57a0 accepts (exit 0) and the fixed module refuses (exit 1, naming both digest sets). With a
  `--dir` holding only case.txt and digests.txt, a55e57a0 accepts (exit 0: its header loop is empty) and the fixed module
  refuses (exit 1) (m3).
- t_a and t_b on the fixed module: PASS with the same numbers (its changes touch only the driver's aggregation and the
  command line).

**What it does not bind** (n7, n8). The checkpoint carries no version of prodbg or phic, so a resume after either is
changed mixes batches of two versions without a word; and the case-side checks in `Case` (317–363) and the seed's branch
guard (622) are `assert`s, which `python3 -O` removes. Neither bites the recipe as written (no change of code mid-run,
no -O); the fixed copy's §7 says both.

## 5. The elements that need targets (check 5)

**Which κ, κ′ the text fixes.** None numerically. Chapter 87's def:tl5-wg-domains (2110–2111) fixes κ, κ′ ∈ (0, 1/4] with
κ′(v* − 1/2) < u* + 10 and κ(u* + 10) < v* − 1/2, and κ_m := min(κ, κ′) is also the tolerance of a tilted metric (2116).
For D_A (u* = −2, v* = 7/2) the side conditions read κ′ < 8/3, κ < 3/8; for D* (u* = −11/10) κ′ < 89/30, κ < 30/89; so
the admissible set is (0, 1/4]² in both. P-APPC2 (1216–1221) takes φ_ij over U_ij ∩ D^κ and says an element with no
point of U_ij in D^κ needs no targets. The value 0.01 is the program's (DZ-FIX2 line 92; R-RIG-AUD1 N5, line 123), as
PHI-G says (line 295). prop:tl5-xt-seed (3218–3250) shows the seed itself fails (T) for κ_m ≤ 0.01967 (first seed);
that is about the seed as a background, not about ĝ, and does not fix κ.

**The list at κ = κ′ = 1/100, recomputed.** D^κ is a down-set of D̄ (τ₁, τ₂ increase in u and v), so U_ij meets it
exactly when its lower-left corner (u_lo, v_lo) does: κ ≤ κ_ij := (v* − v_lo)/(u_lo + 10) and κ′ ≤ κ′_ij :=
(u* − u_lo)/(v_lo − 1/2). I recomputed every threshold: 1A (2, 2) 0.2642 (u_lo = −1 − sinh(8.065)/500 = −4.181,
v_lo = 157/80); 2S (2, 2) 0.1938; 1S (2, 2) 0.2253 and (3, 2) 0.1806; every other κ_ij is infinite or above 1/4; the
κ′_ij are 5.47, 6.09, 1.49, 1.42, 0.66 and 0.264, all above 1/4. At 1/100 every element of every case needs targets; the
command line's default (`elements.need_targets`, κ = κ′ = 1/100) is therefore the full list and drops nothing; and (1,
D_A) keeps all four elements for every admissible κ. No element that needs targets is dropped.

**"φ ≥ 0, so B ≤ f suffices."** True. By prop:tl5-hf-linear φ = Φ_o(τ₁) + Φ_i(τ₂) with Φ_o, Φ_i ≥ 0 for τ₁ ≥ −10,
τ₂ ≥ 1/2, which hold on D^κ; so φ_ij ≥ 0, f_ij = f e^(φ_ij/2) ≥ f, and B^Ξ_ij ≤ f implies B^Ξ_ij ≤ f_ij. ϱ_ij =
ϱ_t/(2𝒢^ϱ_ij) does not involve φ.

**Cell counts at PHI-C's widths.** I recomputed them with `phic.element_grid` and `prodbg.elem_grid(chart='global')`:
9 × 9 × 16 = 1,296 per 1A element, 17 × 9 × 16 = 2,448 per 2S element, 12 × 9 × 16 = 1,728 per 1S element: 5,184,
9,792 and 10,368, 25,344 in all; seed 1's 5,184 + 10,368 = 15,552 and seed 2's 9,792 + 5,184 = 14,976 are PHI-C's totals.

## 6. Costs (check 6)

**The arithmetic.** I recomputed every figure of §5 and §6 from the report's own measurements. Interior cells 17.6–21.8
CPU-s (the table's last three rows: 262/12, 161/8, 141/8); production's background 41/8 = 5.1 and 37/8 = 4.6; strip
surcharge, from the table's second row (three neighbour calls 58.7 s, so about 20 per call, two calls per side batch):
16 strip rectangles × 2 sides × 40 + 1 corner × 2 × 120 = 1,520 CPU-s per 1,296-cell element, 1.2 per cell; 17 of 81
rectangles is 21.0 %. So 18–23 per cell holds as PHI-G derives it. The totals: 5,184 × 9–10 = 13.0–14.4 h and × 18–23 =
25.9–33.1 h; 9,792 → 24.5–27.2 and 49.0–62.6 h; 10,368 → 25.9–28.8 and 51.8–66.2 h; 25,344 → 63.4–70.4 and 126.7–161.9 h.
All as printed. Wall time at 0.2 of a core: 130–165 h, as printed.

**What the comparison with PHI-C compares.** PHI-C's 9–10 CPU-s per cell, and the 7–9 per cell plus 25 per batch-side
that gives 10–12 at 8 cells (PHI-C.md 335), are phic's whole cost on the provisional background, its background calls
included; PHI-G's 13–15 is phic's work with production's background calls taken out (report lines 37, 272). The trace
below shows the inclusion does not matter (the provisional table's calls cost 0.2–0.3 CPU-s per batch), and it settles
PHI-G's guess.

**Traced** (`code_fix/t_trace.py AB`: in one process, so under one load, phic's `gphi_cells` on one (t, σ) rectangle of
PHI-C's A(0, 0) on the provisional table `cells.Background(1)`, then on one rectangle of (1, 1) on prodbg's synthetic
production-size blocks (105 × 137 × 185, t_prof's construction), side A then side B, μ = 1, k ≤ 3, nb = 4, K = 3; the
background's own call and phic's stages timed exclusively by wrappers):

| run (one process, μ = 1, k ≤ 3) | cells | CPU-s | per cell | background calls | phic's own | per cell | stage 1 | stage 2t | peak |
|---|---|---|---|---|---|---|---|---|---|
| provisional (PHI-C), A(0, 0) rectangle 39, side A | 8 | 103.9 | 13.0 | 0.3 | 103.6 | **12.95** | 43.1 | 60.3 | 1.31 GB |
| provisional, side B | 8 | 111.4 | 13.9 | 0.2 | 111.1 | **13.89** | 51.0 | 59.8 | 1.34 GB |
| production-size prodbg, (1, 1) rectangle 39, side A | 8 | 145.6 | 18.2 | 42.2 | 103.4 | **12.93** | 44.7 | 58.4 | 1.73 GB |
| production-size prodbg, side B | 8 | 138.6 | 17.3 | 38.7 | 99.8 | **12.48** | 45.7 | 53.8 | 1.73 GB |

(n_sup, p_sup, p_tables' own work and Side's constructor are below 0.4 CPU-s together; the whole job took 501 CPU-s in
2,429 s of wall time, 0.21 of a core.)

**What it shows.** phic's own stages cost the same with either background, 12.5–13.9 CPU-s per cell, and stage by stage
(stage 1 43–51, stage 2t 54–60 per side batch). Production's ĝ adds exactly its own calls, 4.8–5.3 CPU-s per interior
cell, and nothing to phic. So the excess over PHI-C's 10–12 is not production's ĝ: run today, in the same process,
PHI-C's own provisional cell costs 13.0–13.9. It is the machine as it now is (CPU-s per unit of work rise when the other
cores' jobs share the caches and the memory bus, so "load" can move CPU time, not only wall time), or the rectangle
measured; PHI-G's guess was right in kind. Two consequences for §5 and §6: like for like, production's interior cell
costs about 1.3 times the provisional's (17.3–18.2 against 13.0–13.9), not twice (17.6–21.8 against 9–10, line 35); and
the 18–23 CPU-s per cell, so 26–33 CPU-hours for (1, D_A), is today's rate — it holds while production and the reference
solve run, and should fall, by up to about a quarter (PHI-C's 10–12 against today's 13–14), if the machine returns to
the state PHI-C measured in (m6).

**The worst batch** (`code_fix/t_trace.py C`, `Creal`, `Csmall`: the recipe's own batch of 12 side-A cells of (1, 1) that
meets the corner rectangle most, batch 53 at `--batch 12`, on three sets of blocks):

| blocks | cells | CPU-s | per cell | background calls | phic's own | peak | result |
|---|---|---|---|---|---|---|---|
| synthetic, t_prof's amplitudes | 12 (8 in corner rectangles) | 251 when stopped | — | — | — | 0.83 GB | **refused** by phic: `TMK pow: range reaches 0` in `Side` (phic.py 144, √D of the frame) |
| tB2 as rule wrote it | 12 (8) | 151.1 | 12.6 | 3.1 | 148.0 | 1.51 GB | completes; 𝒢^Φ_3 up to 277 |
| synthetic, amplitudes × 10⁻⁶ | 12 (8) | 378.8 | 31.56 | 252.8 | 126.0 | 1.97 GB | completes; 𝒢^Φ_3 up to 5.11 |

**Why the first refused.** The synthetic blocks give each element its own random polynomial, so on a strip G′ − G_ij is
as large as the perturbation itself, where real interpolants of one function differ by their interpolation error. A
cover cell at PHI-C's widths is wider than the strip, so χψ is enclosed by constant bounds over the whole of (0, 1),
which grow fast with the order (the third Taylor coefficient in the element chart carries (h₁/2d)³ ≈ 170 on top of Φ‴'s
own size); multiplied by that G′ − G_ij, the corner's Taylor models lose the positivity phic asserts. With tB2's own
interpolants the same batch completes, and so does the production-size one with the synthetic amplitudes scaled by 10⁻⁶.
So PHI-G's synthetic set-up cannot take a strip or corner batch through phic (its phic rows are interior; its strip and
corner row is `cell_jets` alone, which is fine), and the recipe's worst batch, measured at production size, fits in 1.97
GB (m5).

**What tB2's corner shows about tightness.** On tB2 the corner batch's 𝒢^Φ_3 reaches 277, against 8.27 on PHI-G's strip
pilot of tB2 and 2.0–2.3 on interior cells of the provisional and synthetic backgrounds: on tB2 the corner sets the
element's number, through the same constant bounds times tB2's coarse interpolants (degrees 5 × 6). On the synthetic
blocks scaled by 10⁻⁶, where Γ and so G′ − G_ij are negligible, the same batch gives 5.1, against 2.26 on interior
rectangle 39 of t_prof's blocks; that difference is the cells' place as well as the blend, and I did not separate the
two. On production's ĝ, G′ − G_ij should be many orders below tB2's, but nothing has measured it. §9's pilot (`--batches
2`) runs each element's first two side-A batches: in index order these hold (2, 2)'s corner rectangle, (2, 1)'s ξ-strip
and (1, 2)'s v-strip, and nothing of either strip for (1, 1). So the pilot does reach a corner, in (2, 2) only, and the
comparison of the two widths is to be read there (n10).

**What the worst batch costs.** On the synthetic blocks scaled by 10⁻⁶ the corner batch costs 378.8 CPU-s, 31.56 per
cell: phic's own stages 126.0 (stage 1 44.5, stage 2t 81.2) and the background 252.8, where an interior rectangle's
batch takes 39–42 (the paired trace); the background's cost does not depend on the amplitudes, and its blend at the
corner is the expensive part (one `cell_jets` call spent 155 CPU-s in the blend). §6's arithmetic allows 120 per corner
side batch; even if all of the 252.8 were surcharge, the element's average would rise by 2 × (252.8 − 120)/1,296 = 0.20
CPU-s per cell, so 18–23 stands. At 0.2 of a core the batch took 33 minutes of wall time (n9). Its peak, 1.97 GB, is
above §5's 1.5–1.8 (m5). On tB2's blocks, which are small, the background takes 3.1 and phic's own stages 148.0 (stage 1
51.3, stage 2t 96.2).

**The recipe of §7.** It is right in what it runs: the job prefix, nice 19, one thread, PYTHONDONTWRITEBYTECODE, the
free-memory test and a timeout of 5,900 s (98 min, under 100); `--cfg` is a copy with the production's md5 (19fcb095);
the default element list is `elements.need_targets` at κ = κ′ = 1/100, which is all four (§5). Three things change in
the fixed copy: it runs the fixed module (m1–m3), it reads the element's number from the rounded-up line (m2), and the
issue count is 88–112, not 80–100 (n9): the driver has no wall budget (prodbg.py 912–929), so the timeout ends each run
inside a batch, and at 0.2 of a core a 12-cell batch takes about 20 minutes of wall time, so each 98-minute issue loses
about 10 on average (more for the corner batches). A budget (stop before a batch that would not finish) would recover
it; I did not add one.

## 7. Files

All under `S/rphig/` (S as above). `code_fix/` is a copy of `S/phig/` with my own run of tB2 in `code_fix/tB2/`; `orig/`
holds a55e57a0 for the before-and-after runs; `build/` my build of `rule`.

| file | md5 | what it is |
|---|---|---|
| `code_fix/prodbg.py` | 0cb8e30eaf989b55a3b7b0cb1e7dcd11 | the fixed module: prodbg a55e57a0 with the aggregation (NaN as +∞, `finite`, a message for an empty checkpoint), the rounded-up print and the binding of case.txt (m1–m3, n6); generated from a55e57a0 by `stage/mkpatch.py` |
| `stage/mkpatch.py` | 7de99085705a3f27947c51022608b85a | writes the fixed module from a55e57a0 (every replacement asserted to match once) |
| `code_fix/myghat.py` | 66d0db453ef427db61c8e7843d11c967 | ĝ by the text alone: own parser, own layout table, own partition, the seed in its original form, mpmath at 90 digits; values and finite-difference jets |
| `code_fix/t_mine.py` | aa3c8c6364ae8578cea2c57b93058ded | test (i): thin cells against myghat, values and jets; `mutant` = no blend |
| `code_fix/t_wide.py` | decdf9da4466916961a1c06d25d08a1b | test (w): the production's own cover cells against myghat; `mutant` = no blend |
| `code_fix/t_elem_mine.py` | fb48627ffb1d1b04d60ba1fea208c687 | segment 0's element file with my own reader (mmap, read only) |
| `code_fix/t_elem_diag.py` | 9dca15ebbf5840224c241c19b0cd35de | t_elem_mine with the absolute sizes printed in part 4 |
| `code_fix/t_ck_mine.py` | 91748504acadd2dccfa6b1eeb8468ef7 | the checkpoint guard and aggregation on hand-written checkpoints (cases 1–8) |
| `code_fix/t_cli_mine.sh` | d6983caf73e94ffd56d9045061b79994 | the command line's binding of case.txt (tB2, an altered hand-off digest, a bare directory) |
| `code_fix/t_cli_print.py` | d05798a6db18e7aeb43a4399f5aa01c2 | the printed line of a complete element through the command line (cases 1 and 6) |
| `code_fix/job_ck.sh` | 0c194c41b338ef7f43f8c25a053ab727 | runs the four above for one module |
| `code_fix/t_trace.py` | 90a4cf0914b949e0bd7b297a4a4ca6ab | the paired trace of phic's stages (AB) and the worst batch: on t_prof's synthetic blocks (C, refused by phic), on tB2's own (Creal) and on the synthetic blocks with amplitudes × 10⁻⁶ (Csmall) |
| `code_fix/t_pilot_kinds.py` | 9a4edcc4707e08572fd6ea107e7c5e93 | which cells the recipe's pilot (`--batches 2`) reaches in each element |
| `mkfixed.py` | 2c596a9bf3d2228311790e4898e01f99 | writes PHI-G.fixed.md from the original (every replacement asserted to match once) |

Logs, in `code_fix/`: `t_a_r.log`, `t_b_r.log`, `t_b_mutant_r.log`, `t_c_r.log`, `t_mine.log`, `t_mine_mutant.log`,
`t_wide.log`, `t_wide_mutant.log`, `t_elem_mine.log`, `t_elem_diag.log`, `job_ck_orig.log`, `job_ck_fix.log`,
`t_cli_print.log`, `t_trace_AB.log`, `t_trace_C.log`, `t_trace_Creal.log`, `t_trace_Csmall.log`, `t_pilot_kinds.log`.
The running notes are `S/rphig/NOTES.md`.
