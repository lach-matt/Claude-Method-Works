# R-WPE-K: review of WPE-K (package E, rates that hold between the nodes)

Reader R-WPE-K, 2026-12-11, for the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of
Vacuum Spacetimes". Report read: `notes/reports/WPE-K.md` (md5 6c584e14, 903 lines) at HEAD bdbe175b, branch
ccr-af9edcf6-9a60sz. Text: `chapters/87-ten-l5.md` (md5 134adfed). S is the session scratchpad. All my work is in
`S/rwpek/` (notes in `S/rwpek/NOTES.md`). WPE-K's directory `S/wpek/` was only read: `md5sum -c MD5SUMS` there gives 197
OK, and MD5SUMS itself is a3ac2ff2 as §12 says. Every run used a copy of WPE-K's code in `S/rwpek/code/` with the
scratchpad path rewritten (a diff against `S/wpek/` modulo that substitution is empty), the helper modules `S/g0*`
linked, and WPE's case data read in place. No repository file was edited and nothing was committed. Every job began with
the brief's preamble and ran at nice 19 with one BLAS thread, one at a time, under 2.5 GB, through WPE-K's job runner
(`jr.py`: VmHWM polled, 2,400 MB kill line, start refused below 4,000 MB available); each is logged in
`S/rwpek/code/jobs.log`.

## Verdict

**CONFIRMED WITH THE FIXED COPY.** Every figure I re-derived reproduces: the 197 md5s of §12; R2 on V0's own covers at
(1, D_A) and (1, D*), re-run from the stored boxes with interval Cholesky, with records identical to WPE-K's (26,713
and 50,239 cells, 0 failing, 0 disagreements, depths 6 and 9), and the other two covers from their files; the sign
facts on all four grids; the evaluator run of V0 at (1, D_A), re-run and byte-identical to WPE-K's record (+0.0571
against B0, +0.2518 / +0.3768 against R1c depth 2, the pair and x B0's); the selftests (26 of 26, 4 of 4, 5 of 5);
K2's Φ and the Kelley rounds; the κ sweep; the four-model sups; the cost total; and V0 at (1, D_A) itself, rebuilt
from WPE-K's inputs into candidate and φ files byte-identical to the stored ones. The lemmas prove what they say about
the stub: a pass of R2 on a cell implies the text's condition at every point of the cell, with every rounding in the
safe direction and no node value standing in for a cell value in (u, v), and a pass survives refinement, which I also
measured in float. The floors are proved as implications, and their values are float LP optima, labelled so everywhere
but one sentence (m3).

One claim is false, by a small amount: V0c at (2, D*), scaled by 1.0272 from a five-digit print, misses the cubic-in-v
model by 4.6 × 10⁻⁶ at one lattice point (M1). 1.02721 passes, and the evaluator figures move by about 5 × 10⁻⁵ decades.
Two corrections change how results read, though not their numbers: the D_A deltas against B0 are net of the strip
[u_N, u*], which V0's φ carries and B0's does not, so V0's gain over B0 like for like is larger (m2); and §2's split
charges to the polygons a loss that R1 pays too, so R1c's excess over R1 is the uniform cover's (m5). Lemma 3 is proved
for nested enclosures such as the stub's, which matters for how WP-D's cells may be refined (m4), and the uniform 0.199 %
budget rests on a sign fact the report does not state, which holds (m7). The rest are labels and wording.

As the report itself says, nothing here proves admissibility for the text's 𝔅_N: every number is FLOAT until WP-D's
enclosures exist. On the stub, the result the brief cares most about stands: at (1, D_A) V0 passes R2 on its own cover,
has no excursion under any of the four data models, and through the evaluator gains on B0 with or without the 1 %
margin, where R1c depth 2 lost.

## Findings

Graded M (a quantity other than the text's, a test not proving what it claims, a false figure, FLOAT labelled PROVED),
m (a gap or mislabel that changes no bound), n (wording). Line numbers are of WPE-K.md (md5 6c584e14) unless a file is
named. The fixed copy `S/rwpek/WPE-K.fixed.md` carries every fix below.

### M

**M1. V0c at (2, D*) does not pass the cubic-in-v model: the scale 1.0272 is short of the 1.0272047 it has to cover.**
Lines 77–78 ("V0c is V0 scaled to pass all four models on the lattice"), 110, 494 ("V0c (sup 1 under all four
models)"), 641 and 673; brief item 4. WPE-K's own record `S/wpek/out/an7_2S_V~kc_sub4.json` has V0's sup under `cubv`
at 1.0272047 (366 lattice points above 1); lines 112 and 484 print it as 1.02720, and the scale was taken from that
print. Run here on V0 × 1.0272 (`S/rwpek/code/r/v0c_2S.npz`, equal to WPE-K's `r/phi_2S_V0c.npz` rates to 1.6 × 10⁻¹⁶
relative): lin 0.97070, geo 0.97068, **cubv 1.0000046 at one lattice point, (−1.5442, 1.4265)**, cub 0.99720
(`out/an7_2S_v0c_2S_sub4.json`; 38.0 CPU-s, 442 MB). So the claim that V0c passes all four models is false at (2, D*),
by 4.6 × 10⁻⁶. The other two scales are right: 1.0224598 / 1.0225 = 0.99996 at (2, D_A) and 1.0120939 / 1.0121 =
0.99999 at (1, D*). **Fix:** scale 1.02721. On V0 × 1.02721 (`r/v0c_2S_fix.npz`) cubv gives 0.99999 with no lattice
point above 1 and cub 0.99719 (21.0 CPU-s, 432 MB). Φ becomes 27.2610 (for 27.2607). By the report's own linear law
(0.0540 decades of f per 1 % of scale at (2, D*)), f and ϱ fall by about 5 × 10⁻⁵ decades (estimated): log₁₀ f ≈
−23.50479, +0.1721 against B0 (for +0.1722), +0.3307 against R1c depth 2 (unchanged at four places), cost against V0
0.1469 (for 0.1468). No conclusion moves. The fixed copy keeps the measured × 1.0272 run, states the shortfall and gives
the corrected scale with the estimate; a re-run of the evaluator at × 1.02721 (about 210 CPU-s) would replace the
estimate.

### m

**m1. The pair the evaluator kept is misreported: 0.6875, 0.75, 0.75 and 0.875 are θ, not ϑ₁.** Lines 602–607. In every
levelV record (and in `chainR.sh`'s case lines, the fourth field) these are the run's θ (`G0V_TH`, record field `th`).
The pair (ϑ₁, ϑ₂) the evaluator chose is (0.005613, 0.03), (0.001871, 0.01), (0.004297, 0.1) and (0.001289, 0.03); the
second entries are right. Read from the records, every run kept B0's ϑ₁ and ϑ₂ and B0's x, as the report says. It
should also say what was free: `run1.sh` fixes θ, ϑ₂, SB and the split list by the case line (WPE.md line 241), so
"the evaluator chooses its own pair" means it chose ϑ₁ between the φ file's two pairs (ϑ₁ and ϑ₂ itself) and chose x.
**Fix:** "ϑ₁ 0.005613, ϑ₂ 0.03" etc., and one sentence on what the case line fixes (fixed copy).

**m2. The D_A deltas against B0 carry the strip [u_N, u*], which B0 omits; the report does not say so.** Lines 40, 48,
118, 613–627, 643–652. With `WPE_PHIMODE=tau` the evaluator reads V0's φ at τ₁ clamped to u* = −2, and the φ of a PL
rate is continued constantly past its last knot (`wpe_phi`), so the V0, V0x, V0c and K2 runs include the integral over
[−2.0228, −2]: 0.0228 × a_o(u_N) = 0.0228 × 7.5105 = 0.171 at (1, D_A) and 0.122 at (2, D_A). B0's f and ϱ stop at the
last u node. This is R-WPE's m3, which WPE-K cites elsewhere (§8 item 3) but not where it compares with B0. Against
R1c depth 2 the comparison is like for like (WPE's R1c φ files carry the same strip). The strip costs about 0.035 and
0.025 decades (estimated: 0.033–0.037 and 0.023–0.026 by the report's margin costs or R-WPE's 1/(2 ln 10)), so V0's
gain over B0 at (1, D_A), measured like for like, would be about +0.09 rather than +0.057. The report's Φ column stops
at u_N throughout (it is the integral to the last u node), which is consistent with R1's and R1c's. **Fix:** one
sentence in the summary and in §7 (fixed copy).

**m3. Line 32 calls the floors proved.** "What is proved is (a) ... and (b) the floors of §4.4." The next sentence
says the floors are float LP values, and §3 (line 300) and §11.4 label them correctly, but read alone line 32 puts a
FLOAT number under "proved". What is proved is the implication of Props. 5 and 6 (any rate that passes R2 on a cover is
feasible for the LP); the values 20.42019, 20.30972, 19.32967 and 18.05933 are optima of HiGHS LPs with float cut
coefficients, not enclosures, and the feasibility of the rate's own pair also holds only up to the rounding of those
coefficients and of the candidate points `float(Fraction)` at the τ-ends. **Fix:** "(b) the implications behind the
floors of §4.4 (Props. 5 and 6); the floor values themselves are float LP optima" (fixed copy).

**m4. Lemma 3 is proved for the stub's corner enclosures and applied to WP-D's.** Lines 717 ("Finer ones can (Lemma
3)"), 728 ("Lemma 3: a pass is kept under refinement") and 100–101. The proof uses that a child box's enclosure lies
inside its parent's (𝔐̄_child ≤ 𝔐̄_parent, Ē_child ≥ Ē_parent). That holds for the stub, whose cell enclosure is the
range of four corner values of a multilinear function, and I measured it in float: on 3,895 leaves of V0's (1, D_A)
cover (the 2,000 tightest and a spread sample of the rest; 6 slivers, which cannot be split, left out), all 15,563
children pass with λ never above their parent's (child max 0.99833; `code/chk_refine.py`, 36.7 CPU-s). It does not
hold for enclosures in general: an enclosure computed afresh on a child (by interval arithmetic or a Taylor model,
say) need not lie inside the parent's, so a cell that passes on WP-D's data may have a child that fails. Line 728 is
not affected in substance (splitting a failing cell leaves the other cells' passes alone, without any lemma), but line
717 and the reading of §8's order of operations are. **Fix:** state that Lemma 3 applies to WP-D's enclosures when
they are inclusion-isotone, or when each child's enclosure is intersected with its parent's (fixed copy).

**m5. §2's split of R1c's cost attributes to the polygons what is common to R1 and R1c.** Lines 57–60 and 175–182; brief
item 7. The ratios are right: 21.0429 / 20.4212 = 1.0304, 19.9032 / 19.3306 = 1.0296, 18.6049 / 18.0593 = 1.0302, and
K1 / R1 = 1.0928, K2 / R1 = 1.0344, so R1c / R1 = (R1c / K)(K / R1) = 1.1261 and 1.0651. But R1 is itself an
inner-polygon solution at the nodes: the base of the comparison already pays the polygon loss. K / R1 compares an
exact-cell optimum with that inner-polygon node optimum, so "9.3 % and 3.4 % from the cover" is the cover's cost net of
R1's own polygon loss, and "3.0 % from the polygons" is a loss R1 pays as well. If R1's polygon factor is the ≈ 3.0 %
measured at every other resolution (it was not measured at the nodes), then R1c's whole excess over R1, 12.6 % at depth
1 and 6.5 % at depth 2, is the uniform cover's, and the polygons cost R1c nothing relative to R1 (estimated). The
practical conclusions stand: Kelley's cuts remove ≈ 3 % on any fixed cover, and an adaptive cover removes the rest.
**Fix:** reword lines 57–60 and 180–182 accordingly (fixed copy).

**m6. The depth-9 cells at (1, D*) are not "near u*, where the evaluator's last u-column ends".** Lines 496 and 835. In
V0's (1, D*) cover all depth-9 cells lie in u ∈ [−1.15526, −1.15456], v ∈ [2.2944, 2.3029], inside the grid rectangle
[−1.16229, −1.14844] × [2.26047, 2.38823], nine u-nodes before u* = −1.1 (the D* grid has 48 u-nodes and reaches u*).
τ₁ there is about −1.137 and crosses the a_o knot −1.13690579; it is the spot of the cubic excursion at (1, D*) (lines
484 and 810, u = −1.1554). So WP-D's enclosures must be fine at u ≈ −1.155, v ≈ 2.29–2.31, not at the last column.
**Fix:** state the location (fixed copy).

**m7. The uniform 0.199 % widening needs a fact the report does not state.** Lines 97–98 and 709–712. From "(1 +
δ_in)⁵ ≤ 1.01" to Lemma 8's hypothesis 𝔐̄_P ≤ 𝔐̄ + δ|𝔐̄| one needs every entry of 𝔐̄ to be a sum of terms of one sign,
so that widening each term by at most 1 % widens the entry by at most 1 % of its modulus. The diagonal entries 4j, 4j+1
(j ≥ 1) of 𝔐̄ are 𝔅's diagonal entry plus twice the coupling term (`ratetest.mbar`, lines 95–100), and 𝔅's diagonal can
be negative (−5.4 at (1, D*)). Had a negative 𝔅 entry met a positive coupling term, |𝔐̄| would be smaller than the
widening and the 0.199 % would not follow. It does follow, because 𝔅's negative diagonal entries are only ever the
third and fourth (minima over all four grids of B₀₀ and B₁₁ are 6.2 × 10⁻⁴; of B₂₂ −1.41 and B₃₃ −5.40 at (1, D*)), and
the couplings enter only rows 4j and 4j + 1. Measured at (1, D*), where the negative entries are largest
(`code/wabs.py`, 115.6 CPU-s): with W = blockdiag|𝔅̄| + couplings, λ_max(D^(−1/2)WD^(−1/2)) equals ρ on all 753,585
pieces to 2 × 10⁻¹⁵, the budget is 0.9996 % either way, and widening every input's upper end by 0.199 % directly gives
max λ 0.99624. So the figure stands; the argument needs the sign structure stated, and it holds with Ē unchanged (ε =
0). **Fix:** add both to §8 item 1 (fixed copy).

### n

**n1.** Line 229: the minima listed as those of "mv, P0–P3, Q11, √c Ω̂³, ... on all four grids" give P0–P3 as 1.15 ×
10⁻⁹, which is the D_A-seed-1 grids' minimum; over the four grids it is 2.67 × 10⁻¹¹ (`chk_inputs.py`, re-run
identical). No sign changes.

**n2.** Lines 224–227 and 236: "their range over a box is the range of their four corner values" and "the implication
is exact" are exact for the stub as a multilinear function; the stub's cell enclosure is that range in float plus two
outward ulp steps, and a value interpolated in float at an interior point can differ from the exact one by a few ulps.
Say "up to the rounding that the two ulp steps absorb".

**n3.** Lines 246–248, 393–394, 520, 662, 666 and 757: λ(s · rates) = λ/s is the scaling remark after Lemma 3, not
Lemma 3, and it is exact only up to rounding (R2 rounds α s and β s down): on 3,895 cells of (1, D_A), λ(1.01) − λ/1.01
lies in [−9.5 × 10⁻¹⁴, 8.5 × 10⁻¹⁴]. Write "by the scaling remark after Lemma 3 (to 10⁻¹³)".

**n4.** Lines 256–258: for t > 1/κ = 100 and t < κ′ = 1/100 (five slopes at each end of the 21), the ray point λ_t(1,
t) in tilted coordinates untilts to A < 0 or B < 0, outside the orthant where K_ℓ lives. The cut is still valid (the
first part of Lemma 4 holds for every x), but it does not touch K_ℓ there. "Supports K_ℓ at the ray point" holds for
the 11 middle slopes.

**n5.** Lines 180–181 and 267–271: on xy ≥ 1 with slopes 10^0.4 apart, the chord midpoint (xy = 1.054) is 2.66 % from K
and the tangent corner (0.949) 2.65 %, so moving "from one to the other" is 5.4 %, not 2.7 %. And the measured polygon
factor, 3.0 %, exceeds the model's 2.66 %, so the model does not account for it (K_ℓ is an intersection over 15 leaf
pieces, with kinks). Say "a pair may need up to 2.7 % to reach K from either; the measured 3.0 % is larger".

**n6.** Line 281: Φ_o(u_N) is not defined anywhere in the report; it is the integral of a_o from −10 to the last u
node, which excludes the strip to u* (see m2) and is also what the LP objective (`cand.py`, `int_weights(ko, −10,
u_N)`) minimises. Define it once in §1.

**n7.** Line 392: "184.5 CPU-s with Cholesky" is the whole job (own cover, uniform depths 1 and 2, the 8 × 8 lattice).
The own-cover R2 run alone was 89.6 CPU-s in WPE-K's log and 84.6 here.

**n8.** Line 420: the floor 18.059 holds for knots c, the B0 pair (ϑ₁, ϑ₂) and the 7,109 V points; a different pair
moves it. Say so beside the number.

**n9.** Lines 431–433: "reachable only with covers far larger than any WP-D can supply" rests on one adaptive cover of
the exact pointwise optimum; §11.3 itself lists an untried middle way. Say "not reached with 150,000 cells".

**n10.** Line 461 says the cubic excursion at (2, D_A) sits "at the last u-column". The worst lattice point is there
(−2.0228, 2.0654), but the next ones are at v = 2.1956, u from −3.06 to −2.85.

**n11.** Line 687 ("as Prop. 5 requires of any rate of its Φ"): Prop. 5's floors were computed only at (1, D_A), for
knots n at depths 1 and 2 and knots c at depth 1. For V0 (knots c) at depth 2, and in the other three cases, the uniform
failures are measured, not required by a computed floor.

**n12.** Lines 97–98 and 712: the minimum δ = 1.000 % and ε = 0.990 % are the 1 % margin itself (at V0's tightest cell,
λ = 0.9999996 / 1.01 and 𝔐̄ ≥ 0, so δ = 1/λ − 1); they are the same in all four cases by construction, not a
coincidence of the data. At (1, D*) the minimum is 0.9996 %, which still gives 0.199 %.

**n13.** Lines 112 and 484: the four-model sups at D_A are taken for u up to the last u node; the strip [u_N, u*] is not
scanned (the cubic models are not defined there). Say so in the table note.

**n14.** Lines 524–526: the evaluator's comment that κ is "fixed by def:tl5-wg-domains" overstates the text, which lets
the author fix κ, κ′ in (0, 1/4] under two inequalities and pins no value (R-WPE m4). The report's own reading two lines
earlier is right; mark the comment as the evaluator's.

**n15.** Line 820: `G0H_KAP` sets one value for both κ and κ′ (`levelM_wpe.py` line 24 and `wpe_phi`, line 145), so the
two mixed rows of the §6 table cannot be priced through the evaluator without a code change. Say so.

**n16.** `S/wpek/wpd.py` docstring cites "WPE-K.md, sec. 7" for the lemma; it is Lemma 8 of §3.

**n17.** §10: the pointwise-programs group includes a job `cand_1A_a` that ended with rc −15 (killed, 224.2 CPU-s) and is
not mentioned; the sum is right with it. Name it beside the stopped `r1ca.py` run of line 797.

**n18.** §9: the table states what each group checks, correctly, but not what is left out. The `wpd` checks are
identities of the eigenvalue computation (λ_max(G + cδ|G|) ≤ λ + cδρ is Weyl's inequality; the controls hold by
Perron–Frobenius on pieces with 𝔐̄ ≥ 0), and they re-implement the formula rather than call `wpd.py`. Lemmas 2 and 3
are not tested directly (I did Lemma 3, n3 above), nor the sliver split of `r2cover.kids`, the strip cells, the vertex
set's τ₁-knot and knot–knot crossings (the test covers τ₂-knot crossings only, as its row says), `mkphi.py` or `kap.py`.
Add a line saying so.

**n19.** Lines 85–86 and 560–562: "rates built at κ = 1/100 lose their slack when κ moves either way" holds along the
diagonal κ = κ′ and for κ alone. Raising κ′ alone to 1/4 gives the three fixed rates more node slack (node λ 0.948,
0.952, 0.950), and R1c depth 2 then fails only 12 depth-1 cells (max 1.057) against 774 at 1/100 (`kap_1A.json`). Say
"when κ = κ′ moves".

## The checks, item by item

**1. The program (§4.1, §4.2).** `cand.py` builds what §4.1 describes. The point set V (`cand.vertices`) is every
vertex of the arrangement of the grid lines (u = u_i, v = v_j, and u = u* at D_A, where the grid stops short) and the
knot lines (τ₁ = a knot of a_o or u*, τ₂ = a knot of a_i), inside D^κ: the nodes, the crossings of a knot line with a
grid line, the crossings of two knot lines, and the boundary points; L4 adds R1m's 4 × 4 lattice per rectangle and the
strip. The knots `c` are the evaluator's nodes plus, for a_i, v_j + κ(u_N + 10) and, for a_o, u_i + κ′(v* − ½), the
latter clipped at u_N, so a_o is constant on the strip. The objective is Φ_o to u_N plus Φ_i to v*, exact for PL rates
(`int_weights`). The stored files agree with each other and with the report: in all four cases the candidate's rates,
the cover file's rates and the evaluator φ file's non-hat rates are the same arrays; the knots are 47 + 70 at D_A and
88 + 70 at D*; Φ_o + Φ_i read from them are 9.0791 + 9.5258 = 18.6049, 7.2823 + 8.1362 = 15.4185, 19.7762 + 16.8355 =
36.6118 and 13.3119 + 13.2270 = 26.5389; the pair is B0's in each. Rebuilt here from WPE-K's inputs (`cand.py 1A
VL4~kc` in my copy, the ray cache computed afresh): the candidate file is byte-identical to WPE-K's
`r/cand_1A_VL4~kc.npz` (md5 d237b82a), and so is the φ file `r/phi_1A_VL4~kc.npz` (md5 21164782), which is also
`r/phi_1A_V0.npz`, the copy the evaluator reads, so the chain from WPE-K's inputs to the record of item 5 is closed.
The log line repeats WPE-K's: 19,636 points, 431,992 rows, knots 47 + 70, node λ 0.995724, Φ 9.0791 + 9.5258 =
18.6049, four strict local minima of a_i. Cost 198.8 CPU-s, 175.7 of them the rays, which WPE-K's run had cached;
1,056 MB.

**2. The lemmas (§3).** I read every proof.
- *Lemma 1* is right, and is the text's own remark (87:3888–3892).
- *Lemma 2* is right on the stub, and R2 implements its hypotheses with the rounding in the safe direction, which I
  checked in `ratetest.py`: 𝔐̄ is built from upper ends with every sum and product rounded up (`rup`), 𝔅's off-diagonal
  upper ends are asserted ≥ 0, the couplings are sums of products with nonnegative coefficients, μ's powers are rounded
  up; the diagonal is built from the lower ends of E_o, E_i clipped at 0 (the definition makes ℰ_o, ℰ_i nonnegative,
  87:3879–3880), with κ and κ′ rounded down and every product rounded down; α_ℓ, β_ℓ are (1 − ϑ) times the minimum of
  the PL rate over the cell's exact τ-range, rounded down (R-WPE's fix, `rate_min_exact`); λ_ℓ is the
  Collatz–Wielandt quotient at the float Perron vector, rounded up, and λ_ℓ ≤ 1 with x > 0 makes the symmetric
  Z-matrix D_ℓ − 𝔐̄_ℓ positive semidefinite. My diff of WPE-K's `ratetest.py` against R-WPE's fixed copy (a36621f0)
  shows only `dont_write_bytecode`, the library path and `set_kappa` appended, as §1 says. *Leaf pieces:* each x-piece is
  its own matrix and λ_ℓ is the maximum over them; the stub reads each piece at its x node, which is the stub's
  definition and is labelled as such (§11.6), so in x it is a node value by construction, and a proved provider must
  enclose over the piece. In (u, v) no node value stands in for a cell value: the cell enclosure is the range of the
  four corner values, the corners interpolated, with the clamp continuation on the strip and on the sliver [−10, u₀].
  *Sign facts:* `chk_inputs.py` re-run gives the report's log line for line and PASS on all four grids (0.6 CPU-s); the
  minima listed on line 229 mix grids (n1). 𝔅's diagonal is negative at (1, D_A) and (1, D*) only in its third and
  fourth entries; it enters 𝔐 with coefficient +1, so 𝔐 is still nondecreasing in every input.
- *Lemma 3* is right for the stub (nested corner ranges, nested exact τ-ranges, monotone rounding), and it holds in
  float: on 3,895 leaves of V0's (1, D_A) cover, 15,563 children, none with λ above its parent's (m4 for its use with
  WP-D's enclosures; n3 for the scaling remark).
- *Lemma 4* is right (n4: ten of the 21 ray points lie outside the orthant). *Prop. 5* and *Prop. 6* are right as
  implications, and their proofs use only Lemmas 2 and 4 and the exact minimum of a PL function; their values are float
  LP optima, labelled FLOAT on lines 33, 300 and 817, but not on line 32 (m3). *Lemma 7* is right and unused. *Lemma 8*
  is right: for n ≥ 0 the entrywise bound gives nᵀ(𝔐̄_P − 𝔐̄)n ≤ δnᵀ|𝔐̄|n, the two Rayleigh bounds hold for every n,
  and copositivity of a matrix with nonpositive off-diagonal entries is positive semidefiniteness by Lemma 1.

**3. Certification on the covers.** Re-run from the stored binary64 boxes with interval Cholesky (`r2check.py ... own 1
chol`): at (1, D_A) 26,713 cells, max λ 0.9999996214934226, 0 failing, Cholesky passes on all 26,713 with 0
disagreements, depth histogram 25, 1514, 3171, 12131, 8604, 964, 304 (84.6 CPU-s, 130 MB); at (1, D*) 50,239 cells, max
0.9999998798632583, 0 failing, Cholesky 50,239 and 0 disagreements, depths to 9 (153.8 CPU-s, 171 MB). Both records are
identical to WPE-K's (`out/r2_*_x1.json`, the `own` entry, apart from CPU time). The other two covers I checked from
their files: 23,324 cells to depth 5 at (2, D_A) and 46,437 to depth 5 at (2, D*), the stored λ maxima 0.9999981 and
0.9999993, and WPE-K's `r2.log` lines for the Cholesky passes and the uniform-cover and lattice counts match §4.2 and §5.
**Reach:** the cover does not inherit the evaluator's shortfall. `slabg.grid_cells(extend=True)` adds the column
[u_N, u*], so the D_A covers reach u = −2.0 (at (1, D_A) 166 cells lie on the strip, down to depth 4, max λ 0.99995);
the D* covers reach up(−1.1) = −1.0999999999999999 ≥ u*; all four reach v* = 3.5 and start at −10 and ½. What the strip
carries is the stub's constant continuation of the last u-column, not data, as §8 item 3 says; the reported Φ stops at
u_N (n6) and the four-model scans stop there too (n13).

**4. Between the nodes.** From WPE-K's an7 records: sups lin / geo / cubv / cub 0.99676 / 0.99663 / 0.99624 / 0.99624
at (1, D_A); 0.99401 / 0.99397 / 1.0224598 / 1.0224598 at (2, D_A) (102 and 81 points above 1); 0.99763 / 0.99434 /
1.0120939 / 1.0098643 at (1, D*) (10 and 9); 0.99710 / 0.99708 / 1.0272047 / 1.0243209 at (2, D*) (366 and 328); R1c
depth 2 below 1 under all four in every case. The scales: 1.0225 and 1.0121 cover the measured sups; 1.0272 does not
(M1, measured: cubv 1.0000046), and 1.02721 does. The `V0c` φ files are V0 times exactly 1.0225, 1.0121 and 1.0272.

*The reading.* "V0 stands if WP-D's enclosures sit near the multilinear stub" is right in direction but should be put
in the terms R2 will actually use. R2 on WP-D's data does not choose an interpolant; it takes enclosures, which must
contain the true inputs over each cell and leaf piece and therefore lie above any interpolant by their own width. The
question for the per-cell proof is Lemma 8's: whether WP-D's upper ends lie within about 1 % (V0x's margin) of the
stub's corner ranges at the tight cells. Where the true inputs rise between v-nodes as the cubic interpolants do (by 1 to
3 %), no enclosure can meet that budget, V0 and V0x fail there, and V0c is the starting point. But V0c has no slack left
under the cubic models (sup 0.99996, 0.99999 and, at 1.02721, 0.99999), so it too needs a margin for the enclosure's
width, at the report's own price of 0.03 to 0.08 decades per 1 %. The cubic models are other interpolants, not bounds,
so neither reading is settled by them. Once enclosures exist the course is §8's step 4: run R2 with WP-D's data, split
where needed with nested enclosures (m4), and re-solve the pointwise program with WP-D's upper ends at the points if the
rates must move. The places to watch are the ones the cubic models flag, and at (1, D*) that is also where V0's cover
went to depth 9 (m6).

**5. The evaluator.** Re-run here: V0 at (1, D_A) through a copy of the evaluator with WPE-K's chain scripts (suffix
B0, as WPE-K ran it): the levelV record is byte-identical to WPE-K's `ev/levelV_s1_4_-2.0_vq_dDK_V0.json` (md5
6efe0228): log₁₀ f −19.55312, ϱ −19.40319, θ 0.6875, ϑ₁ 0.005613, ϑ₂ 0.03, x 0.2; 110.0 CPU-s, 1,055 MB. From the
records (`S/wpek/ev/`, read through a copy of `rd.py`) every figure of §7 reproduces: at (1, D_A) V0 −19.55312 /
−19.40319, +0.0571 against B0 and +0.2518 / +0.3768 against R1c depth 2; V0x −19.58962, so the 1 % margin costs
0.0365; and the same for the other cases, V0x against R1c depth 2 × 1.01 (+0.2547, +0.2004, +0.6316, +0.4823) and the
V0c and K2 rows. In every record ϑ₁, ϑ₂ and x are B0's (m1 for how §7 labels them). The R1c depth-2 reproduction is
byte-identical to WPE's (md5 849faf0c). The renamed records are what they claim: `ev/runs.done` shows the `_B0` and
`_B0x` runs at (1, D_A) reading `r/phi_1A_B0.npz` and `r/phi_1A_B0x.npz`, which are the files now named
`phi_1A_V0.npz` and `phi_1A_V0x.npz`, and `cpu.log` notes the renaming. One small inconsistency:
`cpu_failed_noceq.log` records rc 0 for the three runs that stopped for want of `ceq.py`, while `runs.done` has rc 1;
`chainR.sh` logs `run1.sh`'s exit code, not the evaluator's. Their 79.2 CPU-s is right. The strip [u_N, u*] is in
every D_A delta against B0 (m2).

**6. Uniform covers.** K2's Φ is 19.3306 at (1, D_A) and 16.0705 at (2, D_A) (`r/r1ca_*.json`, `out/kelley.log`): +3.44 %
and +3.29 % over R1 (18.6871, 15.559), against R1c depth 2's +6.51 % and +6.09 % (19.9032, 16.506). The Kelley rounds,
floors (19.32967, 16.07005), final scales and the 12,743 passes match §4.3 and §8, and the final R2 is run on the scaled
rates, not inferred. K1 reproduces in the selftest (item 10).

**7. The split of R1c's cost.** The method is a ratio chain on fixed covers, R1c / R1 = (R1c / K)(K / R1), with K the
exact cell optimum by Kelley's cuts; every ratio checks. The attribution does not quite follow, because R1 is itself an
inner-polygon solution (m5).

**8. κ.** The stub's matrices do not depend on κ: B4, Eo4 and Ei4 come from `lemmaF.assemble`, the couplings from
`levelM_wpe.py` lines 160–180, q from the `cdb` file, the extra terms from `PX.extra` and GQ, GX from the growth file,
none with KAP. `out/kap.log` and `kap_1A.json` match the §6 table, its failure counts and maxima, and the node λ of the
three fixed rates. Φ falls as κ grows, and the mixed rows show κ, not κ′, carrying it (−48.1 % with κ alone at 1/4,
−17.1 % with κ′ alone). "Slack lost when κ moves either way" holds along the diagonal; raising κ′ alone gives the fixed
rates more node slack (n19). The list of evaluator lines using κ is complete apart from diagnostics (lines 350, 371,
1392) and the dump (1611, 1759).

*Does the text let the evaluator choose κ?* Yes, once. def:tl5-wg-domains (87:2110–2112) says "Fix κ, κ′ ∈ (0, 1/4]" with
κ′(v* − ½) < u* + 10 and κ(u* + 10) < v* − ½; at u* = −2 and −1.1 with v* = 7/2 every value in (0, 1/4] satisfies both,
so the text pins no value and the choice is free in that range (R-WPE m4; n14). It is a single choice for the whole
argument, so moving it moves, in the text: D^κ, on which the estimates and def:tl5-hf-rates are stated; τ₁, τ₂; the
tilt in eq:tl5-hf-admissible; κ_m = min(κ, κ′) in the tilt bound (H4) (87:3561) and in (T) and the conditions of
thm:tl5-xt, which are linear in κ_m (87:2772, 3114, 3122, 3145); and 𝔰₁ = min(𝔰₀/2, c_*κ_m/2, 𝔰_θ) (87:4628, and the
starred and natural variants at 5451 and 5828). prop:tl5-xt-seed (87:3218–3224) also ties κ_m to the background: the
seed itself fails (T) for κ_m ≤ 0.01967 at the first seed and ≤ 0.01100 at the second, so at κ_m = 1/100 it is not a
tilted background (the text's route uses ĝ_♮, for which cor:tl5-xt-data holds at every κ). In the evaluator, moving κ
means recomputing every quantity of §6's list, including `c1coef` and `c2coef`, which cap Σ₁, Σ₂ and so steer the pair
choice; rebuilding the rates at the new κ (they are κ-specific); redoing the cover and its certification, the four-model
scans and the Lemma 8 budget (τ-ranges and D^κ move); and having WP-D enclose on the new cells. κ ≠ κ′ needs a code
change (n15). The remark after def:tl5-hf-rates offers a κ-free route for nondecreasing rates admissible at κ = κ′ = 0
on D̄; V0's a_o is nondecreasing but its a_i is not (31 to 40 decreasing steps in each case), so that route is closed
to these rates.

**9. Lemma 8 and WP-D.** WPE-K's `wpd` records give the §8 table: minimum δ 1.0000 %, 1.0002 %, 0.9996 % and 1.0001 %
at (1, D_A), (2, D_A), (1, D*) and (2, D*) (ρ 0.9901, 0.9901, 0.9924, 0.9901), ε 0.990 %, the argmin boxes and the
quantiles as printed. The minima are the margin itself (n12). (1 + δ_in)⁵ ≤ 1 + δ gives δ_in ≤ 0.1992 % (0.1991 % at
(1, D*)), and the degree bound N + 1 = 5 holds: the coupling entries are √c Ω̂³ μ^(j−j′) times products of at most
four inputs. The argument needs a sign fact it does not state, which holds (m7, measured).

**10. Selftests.** Re-run in my copy: `quick` 26 of 26 (2.5 CPU-s), `wpd` 4 of 4 (5.7 CPU-s; max 0.999990066 over 3,750
pieces, control min 1.000010033), `kelley` 5 of 5 (86.5 CPU-s; rounds 20.28397, 20.40929, 20.41630, 20.42019, final max
0.9999999 on 3,233 cells, gap 0.0048 %, control max 1.0010 on 95 cells). Each negative control fails for the stated
reason: the inner polygon is not outer; the cuts are a relaxation (92 inadmissible pairs) and moved ray points violate
them; a shifted end changes `int_weights`; the κ reset restores τ₂; random points are on no line; R1 without chord rows
has 6 local minima; rates scaled below a tangent or Kelley floor fail R2, as Props. 5 and 6 say they must; and the
`wpd` controls fail because the budget is exact where 𝔐̄ ≥ 0. What is not covered is listed in n18.

**11. Costs.** `costs.py` re-run from WPE-K's `jobs.log` and `ev/cpu.log` gives 7,283.7 CPU-s and the group and case
sums of §10. Spot checks against `jobs.log`: K2 at (1, D_A) 361.2 and (2, D_A) 339.7, the κ sweep 315.7, the pointwise
LP 292.6, the evaluator runs 105.7–114.7 at D_A and 194.0–208.0 at D*, the largest VmHWM 1,846 MB at D*. My reruns
cost about the same: R2 own covers 84.6 and 153.8 (WPE-K 89.6 and 157.4), `kelley` 86.5 (84.7), `wpd` 5.7 (5.3), the
evaluator 110.0 (111.1).

## What I ran

Every job in `S/rwpek/code/` under the brief's preamble, one at a time; CPU-seconds (user + system, the job and its
children) and peak memory from `S/rwpek/code/jobs.log`.

| job | what | CPU-s | peak MB |
|---|---|---|---|
| `chk` | `chk_inputs.py`: the sign facts on all four grids | 0.6 | 100 |
| `r2own1A` | `r2check.py 1A` on V0's own cover, interval Cholesky | 84.6 | 130 |
| `r2own1S` | the same at (1, D*) | 153.8 | 171 |
| `an7v0c2S` | `an7.py 2S` on V0 × 1.0272, four models (M1) | 38.0 | 442 |
| `an7v0cfix` | `an7.py 2S` on V0 × 1.02721, cubic models (M1's fix) | 21.0 | 432 |
| `wabs1S` | `wabs.py 1S`: the uniform widening with W = \|𝔅̄\| + couplings, V0x (m7) | 115.6 | 196 |
| `refine1A` | `chk_refine.py 1A`: Lemma 3 and the scaling remark in float (m4, n3) | 36.7 | 144 |
| `tquick`, `twpd`, `tkelley` | `t_wpek.py quick`, `wpd`, `kelley` | 2.5, 5.7, 86.5 | 238, 238, 262 |
| `evV0_1A` | the evaluator on V0 at (1, D_A), as WPE-K ran it (suffix B0) | 110.0 | 1,055 |
| `cand1A` | `cand.py 1A VL4~kc`: V0 rebuilt from WPE-K's inputs | 198.8 | 1,056 |
| **total** | | **853.8** | |

Besides these, `costs.py` and a few reads of stored `.npz` and `.json` files ran in the foreground at nice 19, each under
a few seconds. No job came near the 2,400 MB kill line. `S/rwpek/` is 16 MB at the end.

## Files

All under `S/rwpek/`. No code change to WPE-K's programs was needed, so there is no `code_fix/`.

| file | what |
|---|---|
| `WPE-K.fixed.md` (md5 4c26b41f) | the fixed copy: WPE-K.md with every fix above applied, made by `tools/mkfixed.py`, which refuses to write unless each of its 42 replacements matches exactly |
| `NOTES.md` | the working log |
| `code/` | the copy of `S/wpek/` that every run used (paths rewritten, the `g0*` modules linked), with `jobs.log` |
| `code/chk_refine.py` | Lemma 3 and the scaling remark in float: children of sampled leaves against their parents (m4, n3) |
| `code/wabs.py` | the uniform widening against W = blockdiag\|𝔅̄\| + couplings, and directly (m7) |
| `code/r/v0c_2A.npz`, `v0c_1S.npz`, `v0c_2S.npz`, `v0c_2S_fix.npz` | V0 × 1.0225, × 1.0121, × 1.0272 and × 1.02721 (M1) |
| `code/out/r2_1A_…_x1.json`, `r2_1S_…_x1.json`, `r2.log` | the R2 re-runs (item 3) |
| `code/out/an7_2S_v0c_2S_sub4.json`, `an7_2S_v0c_2S_fix_sub4.json`, `an7.log` | the four-model scans of V0c at (2, D*) (M1) |
| `code/out/wabs_1S_x1.01.json`, `refine.log`, `t_quick.log`, `t_wpd.log`, `t_kelley.log`, `chk.log` | m7, m4, item 10, item 2 |
| `code/ev/levelV_s1_4_-2.0_vq_dDK_B0.json` | the evaluator re-run of V0 at (1, D_A), byte-identical to WPE-K's `ev/levelV_s1_4_-2.0_vq_dDK_V0.json` |
| `code/out/cand_rebuild.log`, `code/r/cand_1A_VL4~kc.npz`, `code/r/phi_1A_VL4~kc.npz` | V0 rebuilt at (1, D_A), byte-identical to WPE-K's files (item 1) |
| `tools/mkfixed.py`, `tools/rd.py`, `tools/cmp_cand.py` | the fixed-copy script; a copy of WPE-K's levelV reader; the key-by-key comparison of the rebuilt candidate |
