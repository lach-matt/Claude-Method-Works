# R-WPE: review of WPE (package E, admissible rates for (𝔅_N, E_o^N, E_i^N))

Reader R-WPE, 2026-12-11, for the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of
Vacuum Spacetimes". Report read: `notes/reports/WPE.md` (md5 628e72d0, 890 lines) at HEAD 874bdc05, branch
ccr-af9edcf6-9a60sz. Text: `chapters/87-ten-l5.md` (md5 134adfed). S is the session scratchpad. All my work is in
`S/rwpe/` (notes in `S/rwpe/NOTES.md`); WPE's directory `S/wpe/` was only read, and every run used a copy of WPE's code
in `S/rwpe/w/` with paths rewritten, its dumps linked read-only. No repository file was edited and nothing was
committed. Every job ran at nice 19 with one BLAS thread, one at a time, under 2.5 GB.

## Verdict

**CONFIRMED WITH THE FIXED COPY.** Every figure I re-derived reproduces, apart from two estimates carried from rounded
inputs (m6): the 108 md5s of §9, the node margins of §5.2 (two cases re-run, JSON identical), the selftest, the four sup
λ between the nodes of §5.4, the R1c cell passes and their φ costs, and the evaluator's output for (1, D_A) with the R1c
depth-2 rates, re-run and identical to WPE's. The three main claims stand as statements about the stub: (i) the
evaluator's rates read at τ with the tilt fail at the nodes in three cases of four; (ii) the τ-LP rates R1 pass at the
nodes with almost no slack and fail between them in every case, and this survives every interpolation model I tried, so
row E's plan (that LP, then a cell test) cannot pass on any cover; (iii) rates fitted on cells (R1c) pass every cell by
construction at the cost reported. The per-cell test proves the text's condition given proved enclosures, **once one
defect is repaired**: R2 takes the rates' minimum over a binary64 rounding of each cell's exact τ-range, so its α_ℓ, β_ℓ
are not lower bounds in about a fifth of the cells (M1). The repair is in `S/rwpe/code_fix/ratetest.py`; it moves no
figure. The fixed copy `S/rwpe/WPE.fixed.md` carries that repair and the minor corrections below. Two of them change how
the main finding should be read, though not its numbers: the mechanism of the failures between nodes is not the one §5.4
gives (m2), and the text has a remark that offers the evaluator's own reading for prop:tl5-hf-linear, which §1 does not
mention (m1).

## Findings

Graded M (a quantity other than the text's, a test not proving what it claims, a false figure, FLOAT labelled PROVED),
m (a gap or mislabel that changes no bound), n (wording). Line numbers are of WPE.md (md5 628e72d0) unless a file is
named.

### M

**M1. R2's rate minima are taken over a rounded τ-range, so α_ℓ and β_ℓ are not proved lower bounds.**
`S/wpe/r2/ratetest.py` lines 166–167 (and its docstring, line 9); WPE.md line 277 ("exact, `PLRate.rate_min`"), §3.4.
`rates_on` calls `phi.PLRate.rate_min(*C.t1[i])`, and `rate_min` (`S/wpe/lib/phi.py` line 95) begins `lo = _fr(lo); hi =
_fr(hi)` with `_fr(x) = Fr(float(x))`. The cell's τ-ends are exact Fractions from slabg's exact clipping and are almost
never binary64, so the minimum is taken over a rounded interval; where the rate falls towards an end that rounds inward,
the result is above the minimum over the exact range. Measured on the (1, D_A) depth-1 R1c cover with the R1c depth-1
rates (`S/rwpe/chk_ratemin.py`, computed): the τ₁-ends are not binary64 in 3,231 cells of 3,233 and the τ₂-ends in
3,230; α_ℓ exceeds the exact (1 − ϑ₁)·min a_o in 724 cells and β_ℓ the exact (1 − ϑ₂)·min a_i in 641, by up to 1.28 ×
10⁻¹⁵ and 5.75 × 10⁻¹⁶ relative. Those cells violate the hypothesis 0 ≤ α_ℓ ≤ a_o(τ₁(p)) of lem:tl5-hfxi-rates
(87:10241), so R2 as written does not prove what §3.4 says it proves, although every other bound in it is rounded
outward. No verdict changes on the stub: the excess is nine orders below the smallest slack any pass leaves (1 −
0.9999990003 at (1, D*) depth 1). The selftest does not catch it (every synthetic τ-range in it is binary64). **Fix:**
take the minimum in Fractions, as `S/rwpe/code_fix/ratetest.py` does (`rate_min_exact`, three lines in `rates_on` and
the docstring changed). With it: WPE's selftest passes 18 of 18 and three new checks pass, among them a negative control
on which the old routine returns 0.33333333333333337 over [1/3, 2/3] for a = 1 − τ (`code_fix/selftest_fix.py`, 21 PASS,
0 failures); on the cover above no α_ℓ or β_ℓ exceeds the exact minimum (`code_fix/chk_ratemin_fix.py`: 0 cells in
either rate; α_ℓ differs from WPE's in 1,479 cells and β_ℓ in 1,449); and R2 on the same 3,233 cells gives max λ
0.9970788149732 and 0 failures with either routine, λ moving in 1,842 cells by at most 7.8 × 10⁻¹⁴; on the 5,738 cells
of (1, D*) depth 1, 0.9999990003437 and 0 failures with either, λ moving in 3,875 cells by at most 9.2 × 10⁻¹³
(`code_fix/r2cmp.py`, logs `r2cmp_1A_1.log` and `r2cmp_1S_1.log`; 9.8 and 16.0 CPU-s, under 150 MB). The same `_fr`
pattern is in `phi.Weight.sup` and `inf` (`phi.py` lines 113–121), which nothing in WPE calls; any later use of them for
a bound on cells must be handed Fractions.

### m

**m1. §1 does not mention rem:tl5-hf-weight, which offers the evaluator's reading; line 522 attributes every difference
to the evaluator.** Lines 99–158, 522–525; summary lines 36–40. rem:tl5-hf-weight (87:3970–3975) says φ need not be
Φ_o(τ₁) + Φ_i(τ₂): any C¹ φ(τ₁, τ₂) ≥ 0 with ∂φ ≥ 0 that satisfies eq:tl5-hf-admissible with (a_o, a_i) := ∂_τφ gives
eq:tl5-hf-linear. For the evaluator's φ = Φ_o(u) + Φ_i(v), the chain rule through τ₁ = u + κ′(v − ½), τ₂ = v + κ(u + 10)
gives ∂_τ₁φ = (a_o(u) − κ a_i(v))/(1 − κκ′) and ∂_τ₂φ = (a_i(v) − κ′ a_o(u))/(1 − κκ′), and the tilted combinations of
eq:tl5-hf-admissible are then exactly a_o(u) and a_i(v): the condition becomes the untilted (u, v) reading, WPE's M0.
The side conditions ∂φ ≥ 0 hold at every node of D^κ in all four cases (min of a_o − κa_i: 0.26, 0.26, 0.11, 0.11; of
a_i − κ′a_o: 0.78, 0.80, 0.072, 1.06; `S/rwpe/chk_misc.py`, computed), and M0 passes at every node (§5.2) and, on the
stub, everywhere between them (m2). So for prop:tl5-hf-linear the text itself admits the evaluator's reading. What it
does not do is say so for hypothesis (b) of thm:tl5-hfaleph4 (87:11987) and thm:tl5-hfpsi4, which ask for the rates
(1 − ϑ₁) a_o, (1 − ϑ₂) a_i with φ = Φ_o(τ₁) + Φ_i(τ₂), and lem:tl5-hfv-close (87:6371–6392) uses ϑ₁ ≠ ϑ₂: with the hat
rates (1 − ϑ_k)∂_τkφ the tilted combination is a_o(u)(1 − ϑ₁ − κκ′(1 − ϑ₂)) + κ a_i(v)(ϑ₁ − ϑ₂), over 1 − κκ′, which
is not (1 − ϑ₁) a_o(u). WPE's reading is therefore the one the theorems state, and the finding (i) stands, but "every
difference here is attributed to the evaluator, not to the text" is too strong. **Fix:** in §1, add rem:tl5-hf-weight
with the computation above, and say that the τ-reading is the text's for hypothesis (b) because the remark is stated
only for prop:tl5-hf-linear; at line 522 say "attributed to the evaluator's reading, which rem:tl5-hf-weight admits for
prop:tl5-hf-linear but no statement extends to hypothesis (b)". **The sentence that would settle it** is the author's:
rem:tl5-hf-weight extended to hypothesis (b) of thm:tl5-hfpsi4, thm:tl5-hfpsi and thm:tl5-hfaleph4, saying which hat
rates the general φ uses with two different ϑ and what replaces Φ_o(u*) + Φ_i(v*) in the theorems' constants (sup φ
over D^κ).

**m2. The failures between the nodes are not caused by a requirement that bends faster than a straight line; for R1
they come from the τ-LP's knots.** Lines 485–498 and summary lines 43–47 ("An LP constrained at the nodes leaves the
rates exactly as low as the nodes allow"; "rates fitted at sample points with no margin fail between them unless the
requirement happens to be linear there"). I re-derived the pointwise λ between the nodes with my own code
(`S/rwpe/an6.py`: the assembled inputs of 𝔅_N and E interpolated, λ by eigvalsh, max over the x nodes; FLOAT, computed)
under four data models (multilinear, log-multilinear, cubic spline in v, cubic spline in both) and three readings of
the rates. Multilinear with R1 at τ reproduces §5.4 to the printed digit and point count (1.04929, 1.09258, 1.14582,
1.17616; 86, 226, 62 and 324 points), and the evaluator's rates at τ reproduce 1.07007, 1.11005, 1.01257, 1.12741.
R1 fails between the nodes under every data model (sup λ 1.036–1.067, 1.086–1.141, 1.133–1.158, 1.153–1.207 over the
four models), so the direction of the finding does survive the model, as WPE says. The reason given does not:
- With the same R1 node values read along the data's own cells (multilinear in (u, v), with the tilt), no point between
  the nodes fails in D_A under the multilinear and log-multilinear models; sup λ equals the node value 0.99878 and
  0.99540. In D* this reading still fails (1.066, 1.099, near u*).
- With the evaluator's rates in the evaluator's own reading (a_o(u), a_i(v), no tilt), no point between the nodes fails
  in any case under the multilinear model (sup λ = the node maxima 0.99455, 0.99389, 0.99559, 0.99344), and the
  cubic models leave 1.000–1.023. So rates fitted at the nodes with 0.4–0.7 % slack do pass between them on the stub.
- R1's a_i is a sawtooth: 3 to 10 of its 35 interior knots are strict local minima (the evaluator's a_i has 1 to 3), and
  the worst points in (1, D_A), (2, D_A) and (1, D*) sit just past such a knot. At (1, D_A) the worst point
  (−2.0228, 2.4506) reads a_i at τ₂ = 2.530, next to the knot 2.513 whose value 2.579 lies between neighbours 4.910 and
  4.276, 78 % below their chord (`S/rwpe/an6loc.py`). The τ-LP puts its knots at the v-nodes but constrains the rates
  at τ₂ = v_j + κ(u_i + 10), so a knot enters every constraint only through interpolation weights and the objective
  pushes it down wherever the weights allow.
So the failure between nodes is a property of node-fitted rates read at τ against data sampled on a (u, v) grid (and,
in D*, of the steep rise near u*), not of fitting at nodes as such; a convex requirement would be met by the chords.
This changes no figure and leaves (ii) true of row E's plan, but it bears on the remedy: a node fit without the sawtooth
(knots and constraints aligned, or a smoothness term) has not been ruled out as cheaper than R1c. **Fix:** replace lines
487–490 and 497–498 with the mechanism and the evidence above (fixed copy).

**m3. The row "the τ-reading alone, evaluator's rates" (+0.172, +0.123) is the D_A strip, and the D_A deltas carry it.**
Line 513; lines 520–533; summary lines 56–60. At the evaluator's top node (u, v) = (−2.0228, 3.5) the patched φ reads
Φ_o at τ₁ clamped to u* = −2, while the evaluator's trapezoid stops at its last u node; the difference is the integral of
the constantly continued rate over the strip [−2.0228, −2], 0.0228 × a_o(−2.0228) = 0.0228 × 7.54 = 0.172 and
0.0228 × 5.40 = 0.123 exactly (zero in D*, where the grid reaches u*). It is the strip of condition 1 of §6, not the
τ-reading. The same strip is inside the R1 move (R1's own strip is 0.176 and 0.121), so the B0 → R1t gain of +0.042 at
(1, D_A) is R1's gain net of about −0.037 decades of strip cost (estimated as 0.172/(2 ln 10)), and the R1c depth-2
deltas in D_A carry it too. The evaluator's B0 f and ϱ in D_A omit it; that is S-RIG's known strip, but WPE.md never
says the B0 figures it compares against are short of u*. **Fix:** relabel the row "the strip [u_N, u*] that the
τ-reading's clamp at u* adds (0.0228 a_o(u_N))", and add a sentence after line 525 that the D_A deltas include it.

**m4. κ = κ′ = 1/100 is transcribed as the text's.** Line 114. def:tl5-wg-domains (87:2109–2114) fixes κ, κ′ ∈ (0, 1/4]
with κ′(v* − ½) < u* + 10 and κ(u* + 10) < v* − ½; 1/100 is the evaluator's choice (its `KAP`), and every λ in the report
is at that choice. The condition is monotone in the tilt, so the slack depends on it. **Fix:** "with κ, κ′ ∈ (0, 1/4]
free in the text (def:tl5-wg-domains, 87:2109–2114); the evaluator, and every figure here, use κ = κ′ = 1/100".

**m5. The selftest leaves four paths of R2 untested.** §4 (lines 332–354), `S/wpe/r2/selftest.py`. Re-run in a copy
(`S/rwpe/w/r2/selftest_rerun.log`): 18 PASS, and each negative control fails for the right reason (λ 1.001 and 1.00001
refused by both certificate and Cholesky; the 2 × 2 [[1, −2], [−2, 1]] refused; the planted rate drop at u = −6 caught in
the 12 cells over [−7, −6]; B_0_2 × 40 and M_(0,+) × 3000 caught at their node only; the negative off-diagonal refused).
Not covered: (a) ϑ ≠ 0 (every synthetic run uses Fr(0)); (b) the reduced `M_m` path and the per-component `F_m_k` path
of `couplings_up` (the stub delivers the other two, so whichever form WP-D hands over, one half has never run); (c) the
rate minimum over a τ-range that is not binary64 (M1 passes the selftest); (d) the one-ulp column at u = −10 that
`grid_cells` adds (the synthetic grid starts at −10 exactly); and R1c has no selftest. **Fix:** add the four (fixed copy
lists them; (c) is in `code_fix/selftest_fix.py`).

**m6. Two estimates are computed from rounded inputs.** Line 564: the depth-4 estimate at (1, D*) is 2.3 %, not 2.4 %
(A + B·2^(−d) through the unrounded excesses 15.2805 % and 7.8652 % gives A = 0.450, depth 3 4.158 %, depth 4 2.304 %).
Line 662: the depth-3 recovery at (2, D*) is 0.17 decades, not 0.18 (3.152 % × 0.0553). The other entries reproduce.
**Fix:** 2.3 % and 0.17.

### n

**n1.** Line 88: "the four nonzero diagonals of E_o and E_i". There are six nonzero diagonal entries (line 646 says "6
lower ones"), carrying four distinct quantities cΩ̂², Ω̂², 2Ω̂²z̲, 2Ω̂²z. **Fix:** "the six nonzero diagonal entries of
E_o and E_i (four distinct quantities)".

**n2.** Lines 575–576: "(1, D*) at depth 1 (max λ 0.999999) shows that the allowance of 10⁻⁶ is what the outward rounding
needs, and no more." The binding cell's λ, 0.9999990003437, exceeds the LP's target 1/(1 + 10⁻⁶) = 0.999999000001 by
3.4 × 10⁻¹⁰: it shows the LP binds at its own target and the rounding used a three-thousandth of the allowance. The
allowance is set by the certificate's over-read (up to 2.8 × 10⁻⁷, §5.4), as §8.4 says. **Fix:** "shows that the LP
binds at the inflated target; the rounding there takes 3.4 × 10⁻¹⁰ of the 10⁻⁶ allowance".

**n3.** Lines 664–665 ("Every pair offered to the evaluator must carry the same admissible hat rates") are stronger
than needed. 𝔅_N does not depend on ϑ, so admissibility is a property of the hat rates; hypothesis (b) is about the pair
the proof uses, and the text says nothing about a choice among pairs. What is needed is that the pair the evaluator
selects has admissible hat rates; writing the same hat rates for every pair (as `r1/mkpairs.py` does) is the simplest
way to ensure it, as lines 610–611 say correctly. **Fix:** "must carry admissible hat rates for every pair it may select
(the same hat rates for all pairs, as mkpairs.py writes, is the simplest way)".

**n4.** Lines 551–566 and 579 label the φ costs "Φ_o(u*) + Φ_i(v*)", but they are Σ wu·a_o + Σ wv·a_i, which in D_A
stops at the last u node. With Φ_o integrated to u* the depth-1 and depth-2 costs are 12.59 and 6.49 % at (1, D_A) and
11.59 and 6.12 % at (2, D_A) against the printed 12.6, 6.5, 11.6 and 6.1; no printed digit moves. **Fix:** label them
"Φ ends (Σ wu·a_o, Σ wv·a_i)" throughout, as line 551 already does.

**n5.** Lines 96–97 and 726–733: "about 2.2 kB per row" (lines 96 and 727) is the mean of the two runs' totals (2.08 and
2.34 kB); the growth between them is 2.67 kB per row, and on that slope 2.5 GB holds about 1.06 million rows (about
39,000 cells), not 1.1 million. The conclusion (a uniform depth-3 cover, 1.36 and 2.4 million rows, does not fit)
stands. The LP's CPU grew from 2.0 to 14.6 to 276 s over those runs, so "under one core-hour per case" (lines 97 and
732) rests on no LP timing near 40,000 cells. **Fix:** give the slope and say the core-hour estimate excludes the LP at
that size.

**n6.** §3.1, line 204: "two environment-gated patches and no other change". The diff (`S/rwpe/ev.diff`) also has one
ungated line, `COUPL_PER[0] = per` in `couplings()`, which only keeps a reference for the dump, and a `WPE_EXIT` switch
inside the dump branch. Neither changes a run. **Fix:** name both.

**n7.** `S/wpe/r2/selftest.py` line 114: the comment "positive off-diagonal entry refused" heads a check of a negative
one; and the recursion check's printed max relative error changes between runs (1.9 × 10⁻¹⁵ here, 2.2 × 10⁻¹⁵ in WPE's
log) because `RateTest.names` is a Python set, iterated in hash order. **Fix:** correct the comment; iterate a sorted
list.

## What I checked, item by item

**1. Transcription (§1).** I read def:tl5-hf-rates (87:3878–3892), def:tl5-hf-blocks (3837–3846), eq:tl5-hf-bn (4268),
prop:tl5-hf-linear and rem:tl5-hf-weight (3920–3975), lem:tl5-hfv-close (6371–6392), def:tl5-hfxi-terms,
lem:tl5-hfxi-couplings, lem:tl5-hfxi-rates (10052–10269), def:tl5-wg-domains (2109–2114) and thm:tl5-hfaleph4 (11984)
against §1, symbol by symbol. The transcription is right except κ (m4). The reading: hypothesis (b) states the rates at
τ₁(p), τ₂(p) with the tilt on D^κ, so WPE's reading is the theorems'; the evaluator's untilted (u, v) reading is
admitted by rem:tl5-hf-weight for prop:tl5-hf-linear only (m1). a_i is not monotone (the evaluator's falls by 23, 33,
28 and 41 % in one step; R1's by 47, 58, 30 and 52 %), so the remark at 3888–3892 cannot be used; a_o is nondecreasing
for the evaluator in every case and for R1 in D_A but not in D*. x is a coordinate of the point p (the text's D̄ is in
(u, v, x, φ1, φ2)), so testing per leaf piece is lem:tl5-hfxi-rates with 𝒰_ℓ = cell × piece.

**2. Couplings and the handover (§2, §6).** The 43 upper enclosures (27 reduced) and 6 lower ones are complete for
lem:tl5-hfxi-rates (c): 10 entries of 𝔅, √cΩ̂³, ℳ_(m,ϰ) (12), ℱ_(m,ϰ) (16), ℋ_m (4), and the six nonzero diagonal
entries of E. ℳ′_m, ℱ′_m, ℋ′_m enter 𝒜^Ξ and 𝒬^Ξ, and 𝔮^Ξ enters s_N; none enters 𝔐̄_ℓ, so they are rightly left
out. The cover reaches u*: `grid_cells(extend=True)` adds the column [u_N, up(u*)] (25 strip cells at (1, D_A), plus
36 cells of the one-ulp column at −10; in D* one sliver cell of width 9 × 10⁻¹⁷). The shortfall does move reported
figures: the evaluator's φ, and so its B0 f and ϱ in D_A, stops at the last u node, and the τ-mode runs add the strip
(m3). PREFLIGHT and S-RIG already treat the strip as an extrapolation; WPE should say its B0 baselines are short of it.

**3. R2 (§3.4).** Given outward enclosures, a pass implies the text's condition at every point of the cell: the
certificate gives x > 0 with 𝔐̄x ≤ Dx, so D − 𝔐̄ is a symmetric Z-matrix with a positive semi-solution and is PSD, which
is lem:tl5-hfxi-rates (a) with κ rounded down (monotone in the tilt). 𝔐̄ is formed from upper ends, rounded up after
every operation, with μ^((j−j′)/2) and 2^(−1/2) rounded up; Ē from lower ends rounded down and clipped at 0 (valid, as
the entries are nonnegative). 𝔐̄ can be non-symmetric by an ulp (rounding of 𝔐̄ + 𝔒 + 𝔒ᵀ); that is harmless, because the
entrywise minimum with its transpose is a symmetric upper bound that the same x certifies. The interval Cholesky
cross-check is valid by the same monotonicity. Leaf pieces are tested separately, which is the lemma (item 1). No node
value is read in place of a cell value in R2 itself; the stub's 'nodes' leaf reading is a reading at x nodes, which WPE
labels and condition 2 of §6 covers. The one gap is M1.

**4. Selftest.** Re-run in a copy: 18 PASS, 0 failures, each negative control failing for the right reason (m5 lists
them and what is not covered).

**5. Step 3 from the dumps.** `m/margins.py` re-run in the copy for (1, D_A) (15.2 CPU-s, 333 MB) and (1, D*) (29.9
CPU-s, 564 MB): both JSON outputs are identical to WPE's apart from timings. Under both readings: M0 0.9945531 and
0.9955935 (evaluator's reading), M1 1.0667356 (35 nodes above 1) and 0.9991611 (text's reading with the evaluator's
rates), M3 0.9987829 and 0.9963538; the γ scan matches WPE's notes. The evaluator was not re-run for this.

**6. R1 between the nodes.** The four sup λ reproduce exactly from my own code (m2), at the same points. The direction
does not depend on the stub: R1 fails under all four data models. It is not an artefact of multilinear interpolation:
log-multilinear gives smaller excesses, cubic larger. The maximising points lie just past a knot of R1's a_i that the LP
pushed below its neighbours, at v midway between v-nodes ((1, D_A) on the last u node, (2, D_A) at u = −2.43), and in D*
between the last u nodes next to u* where a_o rises steeply; the reason is the knot placement of the τ-LP (m2).

**7. R1c.** From WPE's saved records: R2 on the same cells passes every cell at depths 1 and 2 (0 of 3,233 to 22,656),
max λ as printed; the φ costs (+12.61, 11.56, 15.28, 14.24 % and +6.51, 6.09, 7.87, 7.94 %), the ratios (0.516, 0.527,
0.515, 0.557), the limits (0.41, 0.62, 0.45, 1.63 %) and the per-percent costs (0.036, 0.027, 0.079, 0.055) reproduce;
the depth-4 entry at (1, D*) does not (m6). With the repaired rate minima (M1), R2 on the depth-1 covers of (1, D_A) and
(1, D*) gives the same max λ and 0 failures (λ moves by at most 7.8 × 10⁻¹⁴ and 9.2 × 10⁻¹³). The mixed run is as §5.6
says: its record (`ev/levelV_s1_4_-2.0_vq_dDK_R1c2.json`) chose (ϑ₁, ϑ₂) = (0.03, 0.03) with log₁₀ f −19.61634, and pair
1 of `r1/phi_1A_c2.npz` is R1's rates exactly; in every `_c2p` file the hat rates are the same for every pair. The rule
on pairs is right in substance and stronger than needed (n3); the text does not state it, and it is needed in the
procedure, because the evaluator chooses among pairs by φ.

**8. Through the evaluator.** I re-ran the evaluator for (1, D_A) with the R1c depth-2 rates, in a copy
(`S/rwpe/w/ev2/`, `levelM_wpe.py` byte-identical to WPE's, mode `tau`, `WPE_PHI` set to `r1/phi_1A_c2p.npz`; five
minutes, peak 1,055 MB): the levelV JSON is identical to WPE's. From WPE's other saved levelV records (read,
`ev2/rd.py`): against B0, log₁₀ f moves by −0.195, −0.165, +0.122 and −0.159 and ϱ by −0.320, −0.274, +0.122 and
−0.159; in D_A x rises 0.2 → 0.25 and 0.25 → 0.3, 𝔰₁ from 1.16 to 1.45 × 10⁻⁴ and from 4.87 to 5.85 × 10⁻⁵, and ϱ − f
falls from 0.150 to 0.025 and from 0.121 to 0.012; in D* x and 𝔰₁ stay and ϱ follows f. The rates × 1.01 cost −0.0394,
−0.0312, −0.0858 and −0.0588 against R1c depth 2 (−0.234, −0.197, +0.036 and −0.217 against B0), and change neither x
nor the pair chosen. Every `_c2p` and `_c2px` run chose the same (ϑ₁, ϑ₂) as B0 in its case ((0.005613, 0.03),
(0.001871, 0.01), (0.004297, 0.1), (0.001289, 0.03)). R1t at (1, D_A) gives +0.04232. The D_A figures all include the
strip (m3); none of them is a proved figure, and WPE labels them FLOAT.

**9. LP memory.** 671 MB at 337,661 rows and 1,341 MB at 600,944 (WPE's jobs.log, read); 26.98 and 26.5 rows per cell;
depth-3 covers of 51,000 and 91,000 cells. The per-row figure and the capacity are slightly generous (n5); the
conclusion stands.

## Files

- `S/rwpe/NOTES.md` — my log.
- `S/rwpe/WPE.fixed.md` — WPE.md with M1, m1–m6 and n1–n7 applied (md5 0b33330ea279213b89fb265f87cf6968, 935 lines),
  built by `S/rwpe/mkfixed.py` (22 exact replacements, each asserted unique).
- `S/rwpe/code_fix/ratetest.py` — the M1 repair; `selftest_fix.py`, `chk_ratemin_fix.py`, `r2cmp.py` and their logs.
- `S/rwpe/an6.py`, `an6loc.py` and `an6_*.json`, `an6_*.log` — item 6.
- `S/rwpe/chk_ratemin.py`, `chk_misc.py` and logs — M1, items 1 and 2.
- `S/rwpe/w/` — the working copy of WPE's code (paths rewritten), with the re-run outputs of items 4, 5 and 8;
  `S/rwpe/w/ev2/` the evaluator copy.
