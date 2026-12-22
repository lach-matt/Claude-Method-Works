# R-PHI-C: a line-by-line reading of PHI-C (enclosures of 𝒢^Φ)

Reader: R-PHI-C, 2026-12-06. Branch ccr-af9edcf6-9a60sz at 4d69c51d (41e8dae9 at the end, a STATUS commit only). S =
`/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`. I edited no repository
file and committed nothing. All work is in `S/rphic/`, with a running log in `S/rphic/NOTES.md`.

**What I read.** The report `S/reader/reports/PHI-C.md` (md5 65b4cf43…; the repository's `notes/reports/PHI-C.md`,
md5 33b27eec, is the same text rewrapped: equal after whitespace normalisation). The code in `S/phic/`: `phic.py`
024b7312, `diag.py` 01da3886, `vcell.py` eadfed1b, `vdiag.py` 4c4912d1, `val.py` 12498d01, `t9`/`t11`/`t12`/`t13`, the
engine `eng/` (ball 379625b6, bjet b574e018, cells 981202bf, cells3 efc7b11c, che 1ceccc22, letters acf54306, tm
fce63af4, tmk 2e5430af) and `fl/gres5.py` 1b280829; every md5 matches the report (`S/rphic/md5_inputs.txt`). P-RES2's
report, code and lattice runs (`S/pres2/`: `gres3.py`, `gres5.py`, `sub2x.npz`, `g3s1/`, `g3s2b/`); RIG-LIE2,
R-RIG-AUD1/2; SCOPE-R (md5 3b66c0ee) §1, §3 and §5 row C; PROD-PREP (ae21afd3) §1 and §6; ch87 10509–10596, 10121–10175
and 4040–4057; P-APPC2 (443c510e) 1205–1253.

**What I ran** (one job at a time, nice 19, autogroup 10, one thread, under 2.5 GB, on a copy `S/rphic/code/` with the
builder's `fl/run_*` removed so that gres ran again): the selftest; three validation cells (seed 1 u*, seed 2 u* at both
μ with k = 4, seed 2 S2(0,1) on chart B); `vdiag` at the seed-1 u* node at both μ; the text's number against P-RES2's
lattice at P-RES2's (1, D*) maximum node (`pnodes.py`); a diagnostic of the t-width cliff (`fdiag.py`); the element
covers of all 14 elements (`chk_grid.py`); and, on a fixed copy `S/rphic/code_fix/`, the selftest (twice: as the code
forms ρ⁻¹ and with the remedy F3 names), t11, the covers again and an experiment on the cliff's cause (§5, §7).

## Verdict

**CONFIRMED WITH THE FIXED COPY** (`S/rphic/PHI-C.fixed.md`).

The enclosures are sound: I found no step that is not a bound, the selftest and every validation figure I re-ran
reproduce to the last printed digit, and both negative controls fail for the right reasons. The four findings are true
in substance. Three of them carry a wrong or unsupported statement (F1's remedy, F2's scope in the summary, F3's cause),
and the report does not prove the D4 × D4 reduction it relies on; none of these changes a bound. There is no M finding.

Two measurements here go beyond the report. F2's ×5.8 is a property of the validation cell's three x-nodes: on P-RES2's
own lattice the text's number at P-RES2's (1, D*) maximum is ×1.10 above P-RES2's printed figure (+0.042 decades), and at
the case μ P-RES2's figure is above the text. And F3's cliff is mostly the code's own TMK reciprocal of R⁴: forming ρ⁻¹
as √72 (R⁻¹)⁴, a one-line change that passes the selftest, takes the cliff at A(1,0) from ×155 to ×1.59 and at A(0,0)
from ×24,400 to ×4.62.

## Findings

**M** (an enclosure that is not a bound, a transcription that could lower a number, a false finding): **none.**

**m** (a gap or mislabel that does not change a bound):

| | where (PHI-C.md line, or file) | what is wrong | fix |
|---|---|---|---|
| m1 | F3, line 71 (and summary line 17); §4, line 253; §6 item 5, line 282 | "the background's 264 Chebyshev modes in t" is false: the background has 41 modes in t (degree 40; tensors (41, 49, 16); 264 is part of the file name). The stated cause (order-3 remainders meeting the modes; "not verified") misses the main one: ρ⁻¹ is a TMK reciprocal of R⁴, formed by two products, whose relative width reaches 0.93 at t half-width 2⁻⁴. With ρ⁻¹ = √72 (R⁻¹)⁴ the cliff at A(1,0) falls from ×155 to ×1.59 at k3, and at A(0,0) from ×24,400 to ×4.62 (§5). §6 item 5's remedy ("a higher Taylor-model order, using the letters' order-4 or order-5 jets") confuses the jet order N with the Taylor-model order K. | Say 41 (degree 40). State the measured cause and the one-line remedy, ρ⁻¹ = √72 (R⁻¹)⁴ (or the smaller of the two bounds per cell); keep the 2⁻⁵ rule, and §4's halving of the level-0 cells, until that is checked at u* and on chart B. Higher K needs jets built at K = 4 and `gphi_cells(K=4)`. |
| m2 | F1, line 69; §6 item 1, line 276 | "Production's ĝ is loaded by pointing `CL.APP[seed]` at its file, which has the same format and chart" is unsupported, and false as far as PROD-PREP shows: production's ĝ is per-element (four layout-B elements at (N_t, N_s) = (104, 136) for (1, D_A), a case chart of its own, 1.14 GB for segment 0's element file); `CL.Background` reads one global (41, 49, 16) tensor in `Chart(−10, −1.1, 0.5, 3.5)`. | Say a reader is needed that evaluates production's ĝ per element in its own chart, and that the timings are for the provisional background's degrees. |
| m3 | Summary, line 16; §6 item 10, line 285 | "At μ = 1, gres reports up to ×5.8 less than the text's definition gives" is stated as a property of gres. The ×5.8 is gres with p over the validation cell's three adjacent x-nodes. On P-RES2's lattice (9 x-nodes to ±0.985), at its (1, D*) maximum node, D2's shortfall is ×1.17 and P-RES2's printed figure is ×1.10 below the text (+0.042 decades); at μ = 10⁻⁶ P-RES2's float is above the text (§5). | Qualify as the body already does, and give the 9-node figures. |
| m4 | §2, line 117 | The reduction of the phase torus to [0, π/4]² through D4 × D4 and the words' orbits is used but only tested (selftest, k ≤ 2, nb = 1). | Carry the proof (§2 below). |
| m5 | §2, lines 123–134 | The report does not say what its selftest leaves out: stage 2 on chart B, μ < 1 and the low columns, k = 4, `p_tables` over the full x-range (the selftest passes p through `ptab=`), wide cells, `element_grid`, the jets path, the Klein check at k ≥ 3. | List them, with where each is covered instead (§3). |
| m6 | §6 item 3, line 278 | "Building ℒ^m𝒲_q only for m ≤ 1–2 where the weights are below 10⁻²" is not a bound: the words not built still enter 𝒴 with nonzero weight. And the saving is capped near 2.7× (stage 1's words are 280 of 440 s). | Replace the dropped words by a rigorous cheap bound (order-0 Ball evaluation, or a product bound on the letters' norms as gres's v0); state the cap, which leaves the 𝒞_f inputs at about 520 CPU-hours standalone. |

**n** (wording, or a robustness nit):

| | where | what | fix |
|---|---|---|---|
| n1 | lines 13, 200–203 | "the enclosure's own looseness is ×2.07": 2.07 is the enclosure over the text's value at one node of the cell, so it is an upper estimate of the looseness. | "at most ×2.07". |
| n2 | line 18 | "F4: cells must be no wider than 2⁻⁴ in σ and x": 2⁻³ was never run; 0.256 and 0.5 fail. | "half-widths of 0.256 and 0.5 fail; 2⁻⁴ is the widest tested". The body already says so. |
| n3 | lines 57–65 | D1 cites lines 35–41 (phases and orbit images) but the lattice comes from the grid file at line 28; D3–D9 carry no lines. | Lines in §1 below. |
| n4 | phic.py 1135–1136 | `element_cells` floors and ceils the float endpoints to the 2⁻²⁴ grid with no margin for the float error of `xi_to_t`. Measured margins are 5 × 10⁻⁹ to 6 × 10⁻⁸ in every element, 0 only where the endpoint is the chart's exact edge, and at u* the cover reaches 1 + 2⁻²⁴ in t (the computed end is 1 + 4.4 × 10⁻¹⁶), an over-cover that is harmless. | A comment; no code change (a clip to [−1, 1] I tried breaks the u* edge, §7). |
| n5 | phic.py 1073–1075 | `rhoP`'s conditional has two identical branches. | Collapse it (done in the copy). |
| n6 | line 12 | "×1.05–1.87 at k3": the k3 range at μ = 1 with t at 2⁻⁵ is ×1.14–1.87; 1.05 is k1's minimum. | "×1.14–1.87 at k3". |
| n7 | line 269 | "the element's bound is at least 8,374": true of a cover through t13's cells (σ half-width 2⁻⁵); the default `element_grid` takes σ at 2⁻⁴ and was not run. | Say "a cover through these cells". |
| n8 | phic.py 1042–1045 | The jets path checks the jets' order N but not their Taylor-model order K. A mismatch raises at the first product (tested, §7), so it is not silent. | One assertion (done in the copy). |
| n9 | line 287 | §6 item 11 says the validation table predates the final code. | My re-runs on the final code reproduce it exactly; the caveat can go. |

## 1. Transcription

**§1 of the report against the text.** I read ch87 10509–10596, 10121–10175 and 4040–4057 and P-APPC2 1205–1253 beside
§1, symbol by symbol. Every definition §1 states is the text's: n_α pointwise in (u, v) (10513); p^(i)_γ with the
supremum over all of −1 < x < 1 (10514); c^(q,α)_MN with the sum over U inside the absolute value, |U| ≥ |α| (10519);
the three forms of z, with min(α₃+1, 2) p_α/(1 ± x) at |α| = k (10521–10523); 𝒴 and 𝒢^Φ_J as a supremum over V × S³
(10525); the ρ⁻¹ slots at J = ∅ (10527–10528, closed form 10532); 𝒢^Φ_(j′) with the words added at a point before the
supremum (10539); part (c) at μ = 1 (10545). P-APPC2's three points are at the lines cited (1216–1222, 1219, 1251).

**phic.py against the text.** No departure that could lower a number.
- `n_sup` bounds n_α over the cell's whole u-ball (`xi_derivs_ball`), so it is at least the pointwise n_α at every point
  of the cell; the ξ-derivatives and the t_(ab) table agree with 10513.
- `p_tables` encloses ∂^δ e^(2P), ∂^δ e^(2Q) and ∂^δ e^(−2S) over the cell's (t, σ) box times 32 x-pieces covering the
  closed [−1, 1], poles included; `p_sup` forms 10514 from them. A supremum over the closed interval is at least the
  text's over the open one.
- `stage2t` adds the terms of one (q, α) over U before the absolute value (10519), applies the z of 10521–10523, puts
  ρ⁻¹ in the J = ∅ slots, and forms 𝒢^Φ_(k) by adding the words' squares at a point before bounding (10539).
- The top Δ terms cancel (1 ± x) against ρ⁻¹e^(−2P_i) (the report's D4), and chart B's slot swap (P ↔ Q) is consistent
  across `Side`, `stage2t` and `rhoP`.

**D1–D9 against gres5.py** (`fl/gres5.py`, 1b280829, the same file as `S/pres2/gres5.py`; P-RES2's lattice was run
with `gres3.py`, of which gres5 is gres3 plus v5, P-RES2 NOTES line 38):

| | gres5.py lines | report cites | which side gres errs on, against the text |
|---|---|---|---|
| D1 | lattice from the grid file, line 28 (P-RES2's `sub2x.npz`: 13 t × 10 v × 9 x); phases line 35 (NPH line 23: 16 phases); Klein images `_PERM` 36–37, `ORB` 41, applied 359–367 | 35–41 | low: a maximum over samples is at most the supremum |
| D2 | `Pal`, 218–228: `sx` is the maximum over the run's own x-nodes | 218–227 | low |
| D3 | v4/v4w 300–330 (|a|-weighted, the triangle inequality over U); v5/v5w 331–356 (the comment at 331: "v4 with the terms of one (q, alpha) added before the absolute value") | none | v4 high; v5 as the text |
| D4 | `GC4` with min(α₃+1, 2) = `np.where(A3 >= 1, 2, 1)`: 273, 308, 323, 351 | none | as the text |
| D5 | the 'A' and 'B' weights: 266–271, 313 | none | as the text |
| D6 | the J = ∅ slots: 324–325 (v4), 352–353 (v5); `CMUL` 74–75 | none | as the text |
| D7 | P-RES2's `levelS.py`, not gres5 | — | either side |
| D8 | `APP`, line 27 | none | either side (another function) |
| D9 | the real-word walk `VA` 184–186; `Ars` 287 | none | as the text at points |

## 2. Soundness

I read every step an enclosure passes through. **No step fails to bound.**

- **Stage 1.** The words ℒ^(J∖U)𝒲_q are formed in order-3 TMK arithmetic from TMK jets, outward rounded. `tlin`
  (216–228) reduces each to a first-order model: mid = c[0], linear part c[1:4], radius Σ|c[4:]| + rad. Valid:
  `tmk._tables` orders monomials by degree, so indices 1–3 are δt, δσ, δx, and every monomial of degree ≥ 2 is at most 1
  in modulus on [−1, 1]³.
- **The operators** A(Lv) = Y_L A(v) + Σ_r ζ_r A(v)[α − e_r] reproduce 4040–4057 for T and the four Z_±±, with K12 and
  K34 as i·m at the mode reached (`expand`, `expansion_matrix`).
- **n_α** over the cell's u-range, and **p^(i)** over 32 x-pieces with the poles, as in §1.
- **Stage 2** (`stage2t`, 816–1006): `_tmmul`, `_powtm` (remainder ½|p(p−1)|M₂X_h² + p M₁X_e, a valid Lagrange bound)
  and `_mulx` are valid first-order products; the phase factor's Taylor remainder bounds e^(i m·θ) on each box;
  `_lin_abs` (792) linearises |c| only where c keeps one sign on the box; G_J² ≤ q0 + 2Σ_j|q_j| + q2 + junk (991–993) and
  𝒢^Φ_(k)² ≤ W0 + 2Σ_j|Σ_J q_j| + W2 (1001–1002) bound a sum of squares of linear forms plus radii on w ∈ [−1, 1]⁵; the
  low columns (μ-power ≤ 10⁻², only when μ < 1) are bounded phase-free by the absolute sums of their coefficients.
- **The D4 × D4 reduction (m4) is valid**, by this argument, which the report should carry:
  1. The phase maps θ_i ↦ −θ_i and θ_i ↦ θ_i + π/2 are isometries of the S³ factor that fix u, v and x; the background
     does not depend on the phases.
  2. Each maps every letter to ± a letter. A reflection only changes signs (for θ₁: K23, K24, K12). A quarter turn in θ₁
     exchanges K13 ↔ K23 and K14 ↔ K24, in θ₂ K13 ↔ K14 and K23 ↔ K24, up to sign: `_PERM`'s permutations.
  3. The image of a word carries the product of its letters' signs, the same for every split J = U ∪ (J∖U), so the sign
     leaves the sum over U and the absolute value removes it.
  4. a^U_α is a coefficient of ∂^α in (u, v, x), which the maps fix; n and p depend on (u, v, x) only.
  5. The real frame maps to ± itself, and c is an absolute value, so each 𝒴_MN is unchanged.

  So G_J at the image point is G_(π(J)) at the original point: the maximum over words over the torus is the maximum over
  [0, π/4]² of the orbit maxima, which `word_orbits` takes. 𝒢^Φ_(k) needs no images, since the sum over all words of
  one length is invariant under the permutation.
- **Outward rounding.** Every float bound carries UR/ETA inflation (`rup`, `_up`, the (1 + nU) factors at 993 and
  1002). The float phase boxes leave ulp-wide gaps between neighbours, covered by the remainder slack.
- **element_grid / element_cells** (1127–1148). All 14 elements (`S/rphic/chk_grid.py`; `out/chk_grid_fix2.log` on the
  fixed copy, whose `element_cells` is the original's): every cover is contiguous and reaches U_ij in t and σ and all of
  [−1, 1] in x; the widest half-widths are t 0.0309, σ 0.0569, x 0.0625; the counts are 1,296 / 1,728 / 2,448 per
  element and 15,552 / 14,976 per seed, as reported. At u* (S1(2,·), S2(1,·)) the cover ends 2⁻²⁴ past t = 1, a harmless
  over-cover. On the missing margin, n4.
- **The jets path** (1039–1045). Truncating a jet by `BJet(v.c[:nidx], N)` is valid because `bjet.basis` is ordered by
  total degree (the order-3 basis is a prefix of the order-4 and order-5 bases). The jets' Taylor-model order is not
  checked (n8), but a mismatch raises.

## 3. Selftest

**Re-run** on my copy (`S/rphic/out/selftest_r.log`): PASS, 206 s wall, 112 CPU-s, 900 MB. Every figure is the
builder's: Gram deviation 0; Gmax ratios 1.0316 / 1.0628 / 1.0854 and Gw 1.0632 / 1.0950 / 1.1639 at k1–3; the phase
domain against the torus 4.09 × 10⁻¹⁶ (words) and 5.65 × 10⁻¹⁶ (root over the words).

**The negative controls fail for the right reasons.**
- `drop_epszb` (ε's z̄-component zeroed) fails the Gram check at 0.768: the frame stops being k-unitary.
- `drop_q5` (the q = 5 terms dropped) fails containment: Gmax falls below the float at every k (0.896 / 0.932 / 0.949),
  and Gw at k1 and k2 (0.933, 0.980). At k3 its Gw is still 1.05 above the float, so it is the Gmax check that catches
  it at every k.
- `diag.py` reproduces gres5's v5 at FIX_NODE to seven digits (builder's `out/diag_n16.log`: k1 1.3557487, k3
  12.376036), which pins the float side.

**What the selftest does not cover** (m5; each is covered elsewhere or by argument):
- stage 2 on chart B (only the Gram check runs there): validated at A(0,0), S1(1,1) and S2(0,1), x ∈ [0.5, 0.625], and
  re-run here at S2(0,1);
- μ < 1, k = 4 and the low-column path: validated at the case μ (table, t9), re-run here at seed 2 u*;
- `p_tables` over the full x-range: the selftest passes gres's p through `ptab=`, so the 32-piece supremum never runs
  in it; the validation cells run it;
- wide cells, `n_sup` over a wide u-range, `element_grid`/`element_cells`: validation table, t13, `chk_grid.py`;
- the jets path: t11;
- the Klein reduction at k = 3, 4: §2;
- containment is against float samples: it shows the bound is not below the floats, not that it is a bound. That rests
  on §2.

## 4. Validation

**The report's table is the builder's data.** I recomputed every ratio in §3 from `out/val_s1.json`, `val_s2.json` and
`val_s1b.json`; each row matches.

**Re-run, one cell per seed and one on chart B** (`S/rphic/plan_r1.json`, `plan_r2.json`; `out/vcell_r1.log`,
`vcell_r2.log`, `val_r1.json`, `val_r2.json`):

| cell (half-widths t/σ/x) | μ | 𝒢^Φ max, k1–k(top), enclosure | gres v5 (v4 at k4) | 𝒢^Φ_(top k): enclosure / gres | time |
|---|---|---|---|---|---|
| seed 1 S1(2,1) u*, 2⁻⁵/2⁻⁵/2⁻⁵ | 1 | 76.809 / 480.215 / 7,490.84 | 49.289 / 149.708 / 623.432 | 16,894.2 / 1,981.7 | gres 202 s, phic 74 s |
| seed 2 S2(1,0) u*, 2⁻⁵/2⁻⁵/2⁻⁵ | 1 | 136.803 / 371.906 / 1,603.97 | 130.145 / 341.003 / 1,412.36 | 4,288.30 / 3,201.53 | gres 184 s, phic 66 s |
| | 3e-6 | 133.773 / 267.691 / 545.974 / 1,093.53 | 127.801 / 250.486 / 491.278 / 1,014.93 | 5,163.05 / 3,908.50 (v4w) | phic 455 s |
| seed 2 S2(0,1), chart B, 2⁻⁵/2⁻⁴/2⁻⁴ | 1 | 0.35049 / 0.97845 / 4.33505 | 0.31802 / 0.80584 / 2.99136 | 15.4094 / 6.25384 | gres 183 s, phic 64 s |

Every figure reproduces to the last digit printed, the gres floats (v4 and v5, both μ) included. The seed-2 batch took
318 CPU-s and 1.16 GB.

**The float side is gres5 at the cell's own nodes.** `val.run_gres` writes the cell's 3 × 3 × 3 nodes to a `grid.npz`
and runs gres5 on it (9 (t, σ)-nodes in the element, 3 x-nodes each); the comparison takes gres's maximum over those
27 nodes. So the floats' p^(i) is a maximum over three x-nodes 0.031 apart, spanning 1/32 of the x-range: D2 in its
narrowest form. That is why the seed-1 u* cell is ×12 at μ = 1 while every other cell with t at 2⁻⁵ is within ×1.87
at k3 (F2).

## 5. The four findings

**F1 (the numbers depend on ĝ): true; its remedy is unsupported (m2).**
- True. 𝒢^Φ_J(V) is formed from the 𝒲_q, built from R, Ω, S, s, w and b of the approximant, and from p^(i), built from
  P, Q and S (10509–10525); P-APPC2 1209–1213 bounds the Lie derivatives of Ric(ĝ) "with suprema there of explicit
  functions of the fields' jets". So 𝒢^ϱ_ij needs ĝ, not only U_ij, and SCOPE-R §3 (357–358: "𝒢^ϱ_ij needs the element
  domains U_ij … not the production's values. So 𝒢^ϱ_ij belongs to L1/L2, not L5") is wrong on that point: 𝒢^ϱ_ij
  belongs where ĝ is fixed, beside the certificates in L5.
- Unsupported: "which has the same format and chart". `CL.Background` (eng/cells.py 135–140) reads one global Chebyshev
  tensor per field, (41, 49, 16), in `Chart(−10, −1.1, 0.5, 3.5)`. PROD-PREP §1 has, for (1, D_A), a configuration of
  its own (ξ_e = −3421/500, v_e = 7171/2000) with four layout-B elements at (N_t, N_s) = (104, 136), and §6 items 2–3 put
  segment 0's element file at 1.14 GB. Loading that needs a reader that evaluates ĝ per element in its own chart and a
  map from cells to elements, not a changed path; and the report's timings are for degrees (40, 48, 15), which
  production's elements do not share.

**F2 (gres understates the text at μ = 1): true as measured; stated too broadly (m3).**
- **Re-run.** `vdiag.py` at the seed-1 u* node (−1.1, 2.2136), x ∈ {−0.25, −0.21875, −0.1875}, from my own gres run
  (`out/vdiag_r1.log`, `vdiag_r1.json`; 355 s, 191 CPU-s, 1.12 GB). Every number is the builder's:

  | p taken as | μ | k1 | k2 | k3 | 𝒢^Φ_(3) |
  |---|---|---|---|---|---|
  | the text (41 x-samples of (−1, 1)) | 1 | 64.186 | 310.79 | 3,623.8 | 8,351.7 |
  | gres (the cell's 3 x-nodes) | 1 | 48.847 | 148.37 | 623.43 | 1,973.8 |
  | the text | 10⁻⁶ | 47.453 | 111.90 | 263.66 | 693.38 |
  | gres | 10⁻⁶ | 42.877 | 101.06 | 237.90 | 625.66 |

  ×5.81 at k3 and μ = 1 (×4.23 on 𝒢^Φ_(3)); ×1.108 at μ = 10⁻⁶. The "gres" row is gres5's v5 at the node (623.43).
- **The ×5.8 belongs to the validation's three x-nodes, not to gres as the repository ran it.** P-RES2 ran gres on
  `sub2x.npz`, whose 9 x-nodes reach ±0.985. I evaluated the node of P-RES2's lattice where its (1, D*) maximum sits,
  S1(2,1) at (−1.1, 2.2605), at all 9 x-nodes, with p over those 9 nodes and with p as the text takes it
  (`S/rphic/pnodes.py`, `out/pnodes.log`, `pnodes.json`; 909 s, 497 CPU-s, 1.71 GB; k ≤ 3, since k = 4 on 5 cells would
  pass 2.5 GB). The node is P-RES2's to 1.9 × 10⁻⁵ in σ (its v is 2.26047) and the element chart is the same
  (h 0.878, h′ 0.8543); k0 agrees to five digits.

  | | μ | k1 | k2 | k3 | 𝒢^Φ_(3) |
  |---|---|---|---|---|---|
  | the text (v5 grouping, 41 x-samples) | 1 | 68.276 | 365.21 | 5,092.8 | 9,690.4 |
  | gres's D2 (v5 grouping, p over the 9 nodes) | 1 | 66.981 | 338.77 | 4,353.3 | 8,583.9 |
  | P-RES2 as printed (gres3 v4/v4w, 9 nodes) | 1 | 67.592 | 356.33 | 4,626.5 | 9,776.0 |
  | the text | 10⁻⁶ | 48.442 | 113.60 | 267.16 | 707.09 |
  | gres's D2 | 10⁻⁶ | 48.331 | 113.34 | 266.54 | 705.45 |
  | P-RES2 as printed | 10⁻⁶ | 48.786 | 114.99 | 273.61 | 741.84 |

  At μ = 1 the text exceeds gres's 9-node p by ×1.17 at k3 (×1.08 at k2, ×1.02 at k1), not ×5.8. Against P-RES2's
  printed figure, which splits U by the triangle inequality (D3, ×1.063 here), the text is ×1.101 higher at k3:
  **+0.042 decades**. At μ = 10⁻⁶, D2 is ×1.002 and D3 wins: P-RES2's float is ×1.024 above the text on 𝒢^Φ max and
  ×1.049 on 𝒢^Φ_(3). The supremum of p over x lies far from the validation cell: the 9 nodes out to ±0.985 recover most
  of the gap and the 41 samples out to ±0.999 the rest. (𝒢^Φ's own maximum over the 9 nodes is at x = 0.)
- **"The enclosure's own looseness is ×2.07"** is an upper estimate (n1).

**F3 (the t-width cliff): real as the code stands; the stated cause is wrong, and the cliff is mostly the code's own
reciprocal of R⁴ (m1).**
- The figures stand: my run of the default code on the t12 cells (`out/exp_irho_code.log`) reproduces the builder's
  `out/t12_A10.json` to every digit (thin 31.26, iso4 4,840 at k3, ×155; iso5 ×1.25).
- "264 Chebyshev modes in t" is false: 41 modes (degree 40), tensors (41, 49, 16); 264 is in the file name.
- **Where the width goes.** `S/rphic/fdiag.py` (`out/fdiag.log`) takes the t12 cells at A(1,0), nested at the common
  corner, and the builder's A(0,0) cell:
  - **ρ⁻¹ is a TMK reciprocal of R⁴**, whose remainder is ρ^(K+1)/a^(K+2) (tmk.py 417–430). R itself varies by only
    10–13 % over the iso4 cells (its ρ/a about 0.12–0.15), but R⁴ formed by two TMK products has ρ/a 0.27 at iso5 and
    0.93 at iso4 (A(1,0)). ρ⁻¹'s bound grows from ×1.008 to ×2.03 of the thin cell's at A(1,0), and from ×1.62 to ×27.6
    at A(0,0); every 𝒲_q inherits it (×2.0–2.7 and ×27–32). At A(0,0) iso4, k0 (whose 𝒢^Φ_∅ is ρ⁻¹'s closed form) is
    ×27.7 of the thin cell's; the report's "even k0 is ×11" is the same cell against gres's floats.
  - **The background jets become mostly remainder.** At A(1,0), the remainder's share of each model's spread, by jet
    order 1 / 2 / 3: iso5 0.11 / 0.46 / 0.69, iso4 0.63 / 0.92 / 0.99. With t alone widened (σ, x at 2⁻⁷), order 1 goes
    from 0.099 at 2⁻⁵ to 0.825 at 2⁻⁴: ×8, the K = 3 scaling. At A(0,0): iso5 0.47 / 0.77 / 0.92, iso4 0.94 / 0.99 /
    1.00. The values (order 0) stay tight (≤ 0.09).
- **Which dominates: the reciprocal.** I formed ρ⁻¹ as √72 (R⁻¹)⁴, the reciprocal taken of R (`code_fix/phic.py` line
  86, under `PHIC_IRHO=rinv4`; the same quantity, rigorously enclosed either way), and re-ran the same six cells
  (`S/rphic/exp_irho.py`; `out/exp_irho_code.log`, `out/exp_irho_rinv4.log`). Ratio to the thin cell, k0 / k1 / k2 / k3:

  | cell | ρ⁻¹ as the code forms it | ρ⁻¹ = √72 (R⁻¹)⁴ |
  |---|---|---|
  | A(1,0) iso5 | 1.01 / 1.05 / 1.12 / 1.25 | 1.01 / 1.04 / 1.05 / 1.09 |
  | A(1,0) iso4 | 2.05 / 6.04 / 32.6 / 155 | 1.01 / 1.14 / 1.36 / 1.59 |
  | A(0,0) iso5 | 1.63 / 1.72 / 1.93 / 2.37 | 1.59 / 1.64 / 1.70 / 1.78 |
  | A(0,0) iso4 | 27.7 / 230 / 2,380 / 24,400 | 2.50 / 3.00 / 3.85 / 4.62 |

  At A(1,0) iso4, k3 falls from 4,840 to 49.73; at A(0,0) iso4 from 5,785 to 1.094, still above gres's floats at that
  validation cell's 27 nodes (k1 0.0736 > 0.0589, k2 0.244 > 0.148, k3 1.094 > 0.544). The thin cells are unchanged.
  So the cliff is mostly the reciprocal of R⁴; the jets' order-3 remainder is the residue (×1.59 and ×4.62 at iso4).
  The report's guess (order-3 remainders meeting the Chebyshev modes) names the residue and misses the cause.
- Consequences, measured at two cells only: with ρ⁻¹ = √72 (R⁻¹)⁴, t at 2⁻⁴ costs ×1.6–4.6 at k3 against the thin
  cell, against ×1.25–2.4 for the present code at 2⁻⁵, and every 2⁻⁵ cell tightens (k3 ×0.87 at A(1,0), ×0.75 at
  A(0,0)). F3's 2⁻⁵ rule, and §4's halving of the level-0 cells in t, may not be needed; that wants a check at u* and on
  chart B before it is relied on. Since both forms are bounds, the smaller of the two per cell is also a bound.
- §6 item 5's remedy conflates orders: the letters' "order-4 or order-5 jets" are jet orders N; they raise the Taylor
  order only if built at K = 4 (RIG-LIE2's K4 route) and passed with `gphi_cells(K=4)`. The measured remedy is the
  one-line change above.

**F4 (σ and x no wider than 2⁻⁴): the failure is real and loud; the summary overstates it (n2).** At σ half-width 0.256
and x half-width 0.5 the frame's enclosure stops at an assertion (`TMK recip: range contains 0`, tmk.py 419, in
`sD.recip`), so nothing wrong is returned silently. 2⁻³ was never run.

**Which repository figures rest on gres's floats, and how far each would move.**

| figure | rests on | how far it moves, on what I measured |
|---|---|---|
| P-RES2's ϱ_t factor, 2 max 𝒢_J(1): (1, D*) 3.966 | gres3 v4 at μ = 1, 9 x-nodes, lattice maximum 4,626.5 at S1(2,1) (−1.1, 2.2605) | the text at the same node is 5,092.8: **≥ 4.008, +0.042 decades** (a float lower estimate of the text there; the supremum over the element can only add) |
| (2, D*) 3.492 | gres3 v4, maximum 1,551.17 at S2(1,0) (−1.1, 0.5) (`g3s2b` chunk 60) | that node is a corner of the seed-2 u* validation cell, whose enclosure is 1,603.97: the text at the node moves it by **at most +0.015 decades** |
| (1, D_A), (2, D_A) 2.187 | gres3 v4 on `sub2xA` (maximum on the row u = −2) | not measured |
| P-RES2's per-element allowance excess (up to 1.86, 1.89, 3.06, 1.75 decades) | the same μ = 1 floats per element | as above at u*; elsewhere not measured. With the present enclosures in their place (t at 2⁻⁵), 𝒢^Φ max runs ×1.14–1.87 above gres's 3-node floats at k3, up to −0.27 decades on an element's allowance |
| P-RES2's 𝒞_f, log₁₀ rises 0.509 / 0.428 / 0.616 / 0.473 (v4w e, case μ); SCOPE-R §1 item 2 and row C, "every f pin falls by roughly 0.43–0.62 decades" | gres3 v4w at the case μ, interpolated by `levelS.py` (D7) | at the (1, D*) maximum node the text is ×0.953 of P-RES2's v4w at k3: D2 + D3 **lower** log 𝒞_f there by about 0.02 decades. k = 4 (the largest term) not measured. D1/D7 are unmeasured. Replacing the floats by the present enclosures (×1.08–1.45 on 𝒢^Φ_(k) at the case μ) raises log 𝒞_f by up to 0.16, so f falls up to 0.16 decades more |
| SCOPE-R §3 357–358, 𝒢^ϱ_ij at L1/L2 | not a float: a placement | wrong (F1); 𝒢^ϱ_ij needs production's ĝ |
| P-APPC2 1229–1253: ϱ_t and f per case | 7^(j′/2)√15ρ⁻¹, not gres; 𝒢^ϱ_ij pending | nothing here rests on gres's floats; P-APPC2 itself says f is to be re-formed |

## 6. Costs

**The arithmetic of §4 holds**, every line:
- 30,528 cells × 9–10 CPU-s = 76–85 CPU-hours; at 0.55 of a core, 140–155 wall-hours; 38–42 times two core-hours.
- 30,528 × 170 CPU-s = 1,441 CPU-hours.
- The cover: 15.8–19.7 k + 11.2–15.0 k = 27.0–34.7 k cells; × 8–9 CPU-s = 60–87 CPU-hours; × 170 CPU-s = 1,275–1,639
  CPU-hours; 170/20.6 = 8.25.
- Level 0: 4,080 cells per seed, of which 47–78 % are not refined (RIG-LIE2 §2.5: 22–53 % fail); halving those in t adds
  1,918–3,182 cells per seed, 8–16 CPU-hours for both seeds. With ρ⁻¹ = √72 (R⁻¹)⁴ (F3) the halving may not be needed,
  and element covers at t half-width 2⁻⁴ would need about half of the 30,528 cells; both want the check F3 names.
- Shared batches: 278/72 = 3.9 and 278/15 = 18.5 CPU-s per cell.

**The inputs are as measured.** One seed-1 cell at k ≤ 3 in a batch of one took 39.5 CPU-s here (phic only; gres runs
in its own process), against the report's 7–9 CPU-s per cell plus about 25 per batch; memory 771 MB against 772. The
seed-2 k ≤ 4 cell at 3 × 10⁻⁶ took about 240 CPU-s alone (455 s wall; by difference from its process's 318 CPU-s for
three cells), against the report's 145 per cell plus 70 per batch.

**"Own batches" holds.** At about 90 MB per cell against the letters' 25 MB, a shared 2 GB batch holds about 15–17
cells, the letters' per-cell overhead rises 4.7-fold, and sharing the jets saves under 1 CPU-s per cell (t11).

**The faster path (m6)** is not a bound as stated, and its saving is capped: the k ≤ 4 cell is 438–444 s, of which the
stage-1 words are 280 s and stage 2 96–101 s, so removing the words entirely gives at most about 2.7×. That takes 1,440
CPU-hours standalone to about 520, and the cover's 1,275–1,639 to about 460–600.

## 7. Code changes and re-runs

The changes are in a copy, `S/rphic/code_fix/` (from `S/rphic/code/`, itself byte-identical to `S/phic/`). Only
`phic.py` changes: md5 024b73121e97a2c8f1603d0de76572fe → 22124672fdf976e7f4e34412b41f5f84. `diff code/phic.py
code_fix/phic.py` shows exactly these three:

1. **Line 86, F3/m1:** under `PHIC_IRHO=rinv4`, ρ⁻¹ is formed as √72 (R⁻¹)⁴ (`iR = R.recip(); iR2 = mul(iR, iR);
   irho = smul(mul(iR2, iR2), math.sqrt(72.0))`) in place of `smul(mul(Rsq, Rsq).recip(), math.sqrt(72.0))`. It is the
   same quantity, enclosed by the same rigorous TMK operations; the default is unchanged. I left it as a switch, not the
   default, because I measured it at six cells only.
2. **After line 1044, n8:** `assert all(v.c.c.shape[0] == TK.kc() for v in Fj.values()), 'jets of another
   Taylor-model order than K'`.
3. **Lines 1073–1075, n5:** `rhoP`'s conditional with two equal branches collapsed to one expression.

I also tried a margin in `element_cells` for n4 (endpoints clipped to [−1, 1] after an outward nudge). It broke the u*
edge: the computed chart end is 1 + 4.4 × 10⁻¹⁶, the clip cut the cover 4.4 × 10⁻¹⁶ short of it (`out/chk_grid_fix.log`,
"t True False" at S1(2,·) and S2(1,·)), so I reverted it. n4 stays a note.

**Re-runs on the fixed copy** (each at nice 19, one thread, one at a time):

| test | result | against the original |
|---|---|---|
| `phic.py --selftest` (`out/selftest_fix.log`) | PASS, 244 s wall, 130 CPU-s, 921 MB | every figure identical to `out/selftest_r.log` and the builder's `selftest3.log` |
| `PHIC_IRHO=rinv4 phic.py --selftest` (`out/selftest_rinv4.log`) | PASS, 246 s wall, 130 CPU-s, 895 MB | every Gram, containment and negative-control figure identical to six digits (the thin cell sees no difference); the phase-domain check 2.69 × 10⁻¹⁶ against 4.09 × 10⁻¹⁶ |
| `t11.py` (`out/t11_fix.log`), the jets path with the n8 assertion | order 4 vs 3: 4.68 × 10⁻¹⁵; order 5 vs 3: 9.47 × 10⁻¹⁵; 213 s, 857 MB | identical to the builder's (`out/jobB.log`); the assertion holds on the correct path |
| `chk_grid.py` (`out/chk_grid_fix2.log`) | all 14 covers contiguous and complete; 1,296 / 1,728 / 2,448 cells; 15,552 and 14,976; u* edge margin 5.96 × 10⁻⁸ (2⁻²⁴) | identical to the original code |
| `exp_irho.py` default (`out/exp_irho_code.log`) | A(1,0): thin 31.26, iso4 4,840 at k3 | identical to the builder's `t12_A10.json`; A(0,0) iso4 identical to the validation table (5,785) |
| `exp_irho.py` rinv4 (`out/exp_irho_rinv4.log`) | the table in §5 (F3) | thin cells unchanged; every wider cell tighter |

**The jets-order mismatch fails loudly** (`S/rphic/tkmix.py`): a K = 4 TMK handed to K = 3 tables raises `ValueError`
(a reshape) in `mul` and `recip`; `add` and spread do not raise, but every jet passes through a product before it is
used. So n8 is a robustness nit, not a hole; the assertion only makes the message plain.

**Not changed:** `vcell.py`, `vdiag.py`, `val.py`, `t9`–`t13`, the engine and `fl/gres5.py`. My own instruments
(`pnodes.py`, `fdiag.py`, `chk_grid.py`, `tkmix.py`, `exp_irho.py`) are new files in `S/rphic/` and import the copy.

## 8. Files

All under `S/rphic/`: `NOTES.md`; `run.sh` (the job wrapper); `code/` (the copy re-run) and `code_fix/` (with
`phic.py` changed, md5 22124672fdf976e7f4e34412b41f5f84); `plan_r1.json`, `plan_r2.json`; `pnodes.py`, `fdiag.py`,
`chk_grid.py`, `tkmix.py`, `exp_irho.py`; `out/selftest_r.log`, `vcell_r1.log`, `vcell_r2.log`, `val_r1.json`,
`val_r2.json`, `vdiag_r1.log`, `vdiag_r1.json`, `pnodes.log`, `pnodes.json`, `fdiag.log`, `selftest_fix.log`,
`t11_fix.log`, `chk_grid_fix2.log`, `selftest_rinv4.log`, `exp_irho_code.log`, `exp_irho_code.json`,
`exp_irho_rinv4.log`, `exp_irho_rinv4.json`; `mkfixed.py` and `irho_text.txt` (which build the fixed copy from the
report by exact, once-only replacements); `PHI-C.fixed.md`. `out/chk_grid_fix.log` is the superseded run of the reverted
n4 margin.
