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
