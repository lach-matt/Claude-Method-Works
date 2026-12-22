# R-W-L2: review of W-L2

Reader R-W-L2, 2026-12-12. Subject: notes/reports/W-L2.md (md5 e4b58e56; the copy at S/reader/reports/W-L2.md,
7140bc1f, has the same content) under
/home/user/Claude-Method-Works/research/warp-drive/paper/reader/, branch ccr-af9edcf6-9a60sz, HEAD 98e973d1. Line
numbers are those of notes/reports/W-L2.md. S = the session scratchpad. Work in S/rwl2 only; no repository file edited,
nothing committed. Every md5 in W-L2's Files table was checked against S/wl2 and matches, as do chapter 87 (134adfed)
and R-WPH's fixed h.py (f9c4165b) and conv.py (da36e584), of which S/wl2/h holds byte-identical copies.

## Verdict

**CONFIRMED WITH THE FIXED COPY** (S/rwl2/W-L2.fixed.md; the code change is S/rwl2/code_fix/wdrun2.py).

Every W is the record's value, proved in WPF's sense on the inputs §7 names as FLOAT, and above its computed bound. The
cheapest `covq` final, rerun from its selection up, gives W 11.337278832701697 bit for bit, and the two finals rerun for
the floor test give theirs. Levers (a) and (d) are constructions the text admits and are proved where the report says;
(b) raises W and (c) has nothing to give; the joint run reproduces; the selftests pass with no blind control. Nothing
FLOAT is labelled PROVED. One finding is M, and it moves no bound: on the evaluator's rates the point floors after REF
were sampled away from W's cell, and the report's account of what is left above them (0.0434 as the cells' enclosure
width, and a contrast with the other rates) is wrong; at the queries' own top cells W is 0.0003 above its floor, on
those rates as on the others. One m: the (t, 𝔲₀) bound is proved only with the cover, the query cells and the
first-order choices held fixed, so the re-optimisation R-W-DEC m1 asked for is still not done. Five n. The fixed copy
carries M1, m1 and n1–n4; n5 is fixed in code_fix/wdself4.py, whose `covq` test gives the same result.

## Findings

| # | grade | where | what is wrong | fix |
|---|---|---|---|---|
| M1 | M | summary 2–3 (17–22); 69–71; §5 (284, 289–311); What is left 4–5 (466–473) | the point floors after REF were taken at REF 5's top eight cells only; on the evaluator's rates (and V0x at WPE's leaf) those are interior cells that do not hold W's cell, which in all ten finals is one cell at the x = 1 edge. So "0.0434 is the query's cell part (the width of the enclosures over the 4,554 query cells)" is false, the contrast drawn between the evaluator's rates and the others is an artefact of where the points were taken, and the floors are the refinement setting's, not `covq`'s. Taken at the deep and `covq` queries' own top cells, the floors are 0.000293 and 0.000298 below W at WPF's leaf, and the same at RC7cr's: each setting's W is at its floor on every rate set. No bound changes; the account of what remains of W does | the fixed copy's summary 2–3, §5 and What is left 4–5; the code change in code_fix/wdrun2.py (point floors at the deep and `covq` queries' own top cells) |
| m1 | m | summary 1 (15–16); §2.4 (158–165); §4.2 (248–251) | "re-optimising (t, 𝔲₀) cannot lower any of these W by more than 0.00166 decades, which is proved … so it was not run". The bound is proved only with the cover, the query cells and the first-order choices held fixed: `refine_ent`'s hot score (`_hot_fam1`, wdproved.py 302–309) and the query's splits use the whole entry, zeroth-order terms included, and FCANDS 'used' takes SEL0's forms into FAM1's scan, so a re-optimised run takes other paths the bound does not reach. Changes no bound; the re-optimisation R-W-DEC m1 asked for is not done | say what the bound holds for and that the re-run was not done (fixed copy) |
| n1 | n | §6.1, 340 | "continues each rate constantly past its last knot, as the text's φ does": the text only asks Φ_o ∈ C¹[−10, u*] and admissible rates on D^κ (3794, 3878); the continuation is a choice of rates, part of their FLOAT status | reworded in the fixed copy |
| n2 | n | §2.3, 140 | `Kr = Q['Krecr'][0]` is at wdproved.py 651, not 642 | 651 |
| n3 | n | §8, 451 | V0 cost split: the finals without `covq` are 560.6 CPU-s (561) and the two failed starts 1.8 (2), not 560 and 4; the row total 3,280 stands | 561, 2 |
| n4 | n | §4.3, 277; What is left 4, 468 | the lead of 𝔨_rec over 𝔤₁C_S^h at the `covq` W cells is 0.1089 to 0.1113 decades: "0.109 to 0.112" rounds the upper end up | 0.109 to 0.111 |
| n5 | n | wdself4.py 243 | the `wiring` dict compares `np.minimum(P0[k], ev[k])` with itself, is always true and is not reported; the real check is `wired` (249) | deleted in code_fix/wdself4.py (and the docstring's description of the check corrected); t_covq rerun: 0 violations, `wired`, control 12, as before |

## 1. Lever (a): the first-order family with L per face (check 1)

**Admissibility.** Chapter 87 names this family itself. In the paragraph before lem:tl5-hfj-forms (9125–9132): "a
fixed form times λ(v)², λ ≥ 1 decreasing to 1 at p, divides 𝔳₀^(2r) by λ^(2r), a weight along the curves, at the cost
−2r λ′/λ". lem:tl5-hfj-forms (9151) asks for α, β, ρ positive and C¹ on [1/2, v_p]; with α = α_c λ and α_c constant,
ℓ_γ = −λ′/λ = (L/6)(1 − κκ′). lem:tl5-hfj-face (b) lets the first-order steps use their own family face by face, and
6020 says the numbers are "fixed face by face, with no condition on how they vary with the face". The family depends on
the face only through (slab k of τ₁, fine interval i of τ₂(p)) and on v_p, which the face fixes, so it is a function of
the face. Where a face lies on a slab boundary the query takes the maximum over both slabs, which is valid with either
family. On a face τ₁ = a, u = a − κ′(v − 1/2) and τ₂ = v + κ(u + 10), so dτ₂ = (1 − κκ′) dv and
λ(v)⁻⁶ = exp(−L(τ₂(p) − τ₂(q))): the report's §2.1 (89–99) is right.

**The tables.** I read `_bf`, `_fgeom`, `_ftLw`, `_bracketsL`, `_fam1` and `_fam1_query` (wdproved.py 224–291, 345–394,
663–703) against §2.1 (106–123).
- Fine thresholds: `np.linspace(0.5, v*, JF·128 + 1)[1:-1]` and v* + 10⁻⁹, with the nesting asserted (229).
- Incidence: `ia` = first i with b′_i ≥ t2lo; `ib` = the number of b′ ≤ t2hi, capped at NI − 1, so TOP[k, i] takes every
  cell meeting slab k with t2lo ≤ b′_i ≤ … and t2hi ≥ b′_(i−1); slab membership is FaceTable's (t1hi ≥ A_k, t1lo ≤
  A_(k+1)). DEEP takes, per slab, the cells sorted by t2hi with t2hi < b′_(i−1) strictly (`searchsorted(..., 'left')`
  against b′_(i−1), −∞ at i = 0). The two sets together are every cell of the slab with t2lo ≤ b′_i, which is what the
  face of any p in the piece can meet.
- Decay: DEEP = max g·e^(L t2hi) times e^(−L b′_(i−1)), and the query multiplies by e^(−L(ℓ − b′_(i−1))) with
  ℓ = max(t2lo of the query cell, b′_(i−1)), capped at 1. That is g·e^(−L(ℓ − t2hi)), the decay from the right end of the
  cell to the left end of the point's range, as the proof in §2.1 requires.
- Rounding: L·t2hi rounded up (`yup`, 2U relative plus 10⁻³⁰⁰), L·b′ rounded down (`ydn`) before negation, `exp_up` =
  numpy exp × (1 + 2⁻⁴⁰), which is far above numpy's one-ulp error, each product `rup(·, 2)`; at the query the
  difference and the exponent are rounded down before exp and the factor capped at 1. Every step is outward.
- The L brackets: `_bracketsL` is `_br`'s construction (same J, same `_u1` with ζ₁, same `_ells`) with
  lgam = rup(L/6, 4) ≥ ℓ_γ, and entry_pi.integrand_C1 adds 6·lgam to 𝔲₁ + 6|D̂∂_γ| in the first term only, which is
  the text's 𝔲₁^a + 6ℓ_γ; v0 = 1 there because 𝔳₀⁶ is multiplied separately. At L = 0 it returns b1L2, b7L2, and the
  ident selftest confirms the L = 0 path reproduces SEL1 'own' bit for bit.
- The selection (per fine piece, minimising 𝔴₀⁶ max(F₁, K²F₇)) is a float heuristic among admissible choices.

The construction is admissible and the tables bound what §2.1 says they bound.

## 2. Lever (d): the row's own 𝔵^ψ, 𝔵^ψ_q (check 2)

The text forms 𝔵^ψ and 𝔵^ψ_q with the row's own numbers (𝔵^ψ_q := 𝔵^ψ(ν), ν = μ^θ, 9510; formed with the row's 𝔰₁,
9771), and PREFLIGHT item 3 (PREFLIGHT.md 69–70, 174–198) records that the evaluator's R22, R22Q are maxima over the
s_b × θ lists while the text takes the row's own. So the own values are the text's quantities and the list maxima were
upper values; no admission is needed. lem:tl5-hfxi-choices (10296–10318), which the report cites for ζ₁ (128), covers
the free functions υ, 𝔲₀, 𝔲₁, 𝔲_M and 𝔫, and is the right citation there, not here; the report does not cite it for
(d). The leaf values, read from the records:

| leaf | record row | θ | 𝔰₁ (field 13) | 𝔵 (field 22) | R₂₂ | R₂₂Q |
|---|---|---|---|---|---|---|
| rc7cr_own | RC7cr `1\|-\|0.75\|1` | 0.75 | 9.690654421936087·10⁻⁵ | 0.17 | 0.002124250760374875 (p22 ratio at θ 0.75) | 0.0284082164954036 (the record's single value) |
| rw1_own | RW1 `1\|-\|0.75\|1` | 0.75 | 1.1400574945162446·10⁻⁴ | 0.2 | the same p22 as RC7cr | the same |
| wpe_own (wpe) | R1c2p `1\|-\|0.6875\|1` | 0.6875 | 1.454520343523729·10⁻⁴ | 0.25 | 0.0016917370257622045 (B0 = R1c2p p22) | 0.019903782963504018 |
| wpf_own | B0 `1\|-\|0.6875\|1` (the stub's 𝔰₁, 𝔵) | 0.6875 | 1.1636501258745998·10⁻⁴ | 0.2 | as wpe_own | as wpe_own |

Every value equals the LEAVES entries in wdproved.py. RC7cr's record keeps R₂₂Q at 10⁻⁵ as one number; the report says
it is the maximum over the three θ, an upper value of the row's own (152), which is the conservative side. The ratios of
§4.1 (231–232: 1.95, 2.91, 1.55, 2.04) and the 𝔵^ψ_q values (228) recompute.

## 3. covq (check 3)

wdo2cov.evaluate (unchanged from R-W-DEC's copy) forms, for each query box, cells3's order-2 jets over the box,
O2.cell_bounds2 and lf3.item4 'opt', the same chain as the lookup table's construction, and splits a failing batch down
to single cells, a failing single cell taking +∞, so min(table, O2) falls back to the table. These are enclosures over
the box, not values at points. In terms2 (wdproved.py 647–651) 𝔨_rec is
`rup(rup(Kr·C1GL2, 2) + 𝔷₁^u μ^(1/2) C1L2 + 𝔷₂^u μ CSh3 + (1 − 𝔰₁)⁻¹ μ 𝔯_♯ CSh3, 8)`, eq:tl5-hfr-krec (8675–8686)
term by term, with μ^(1/2) and (1 − 𝔰₁)⁻¹ rounded up. The covq selftest rebuilds 𝔨_rec from min(table, evaluate) and
gets terms2's value bit for bit (`wired`). Its other "wiring" line (wdself4.py 243) compares min(P0, ev) with itself, is
always true and is not reported (n5).

## 4. Levers (b) and (c) (check 4)

(b): wdmkz2.py builds ζ₁ from the proved code's own first-order ingredients at the evaluator's nodes, with 𝔷′ and 𝔯_♯
lowered to the O2 enclosure of the source cell containing the node, one file per leaf, as W-L2's brief asked. It raises
W by 0.0308 and 0.0304 at the first query and 0.0273 and 0.0278 after REF 5 (b_wpf, b_rc7cr against z0cbR, z0cbrc);
every figure of §4.1 row (b) is the record's. ζ₁ is any positive continuous function fixed before the constants
(lem:tl5-hfxi-choices), so the lever is admissible; it does not pay.

(c): terms2 takes `Kr = Q['Krecr'][0]` per query cell (wdproved.py 651; the report says 642, n2), the closed form of
lf3.item4 (lf3.py 140–148, eq. 8443–8444) on the query cell's own jets via entry_pi2._krecr (235–246). (c) has nothing
to give.

## 5. The (t, 𝔲₀) bound and the lead (check 5)

The inequality is right as far as it goes. 𝔶₀^h and 𝔲₀ enter C_S^f and C_S^h only; C₁, C₁^Γ, 𝔨_rec's other terms, K,
𝔷′ and 𝔯_♯ carry neither. The table maxima are 𝔷₂^u 190.3536500445636 and 𝔯_♯ 297.92592453150985 (pb/sup_s1_S_o2.npz),
so the C_S^h part of 𝔨_rec is at most 4.89·10⁻³ C_S^h, and over the ten finals and their deep stages the share
4.89·10⁻³ 𝔤₁C_S^h/𝔨_rec at the W cell (an upper value, since 𝔤₁ = 1 + 2s_flat ≥ 1) is at most 0.00381, and
−log₁₀(1 − 0.00381) = 0.001656. With the cover, the query cells and the first-order choices held fixed, W cannot fall by
more than that, since W is at least the W cell's new entry. But that is not a re-optimisation: `refine_ent` (with FAM1,
`_hot_fam1`, wdproved.py 292–331) picks the pieces to refine by the whole weighted entry, zeroth-order terms (If3, Ih3
with C_(E,0)^f, C_(E,0)^h) included; the query splits its top cells by the whole entry; and FCANDS 'used' puts SEL0's
forms, which (t, 𝔲₀) choose, into FAM1's scan. A run with other (t, 𝔲₀) refines, splits and scans differently, and the
bound says nothing about that (m1). The lead of 𝔨_rec over 𝔤₁C_S^h at the W cell is log₁₀(0.0016435245/0.0012789485) =
0.1089 at WPF's leaf, and 0.1089 to 0.1113 over the ten `covq` finals (the report's 0.112 at 277 and 468 rounds 0.1113
up; n4).

## 6. The finals (checks 6 and 7)

**The rerun.** The cheapest final with `covq` is V0x at WPE's leaf (ad_wpe_V0x, 609 CPU-s in W-L2's log). I reran it
in a copy of S/wl2/code (cp -a, symlinks kept) with W-L2's code unchanged and one change of input: the SELFILE renamed
(sel_rr_wpe.npz), so that SEL0 and SEL1 were selected afresh rather than read back (W-L2's run read sel_ad_wpe.npz).
Above the build, which every W-L2 final restores from W-DEC's pickle
(wdec/out/build_s1_A_zeta0_t1e-06_yf1e-06_cvbase.pkl, reviewed by R-W-DEC), everything was recomputed: the leaf, O2 on
the cover, ζ₁, the 1,850 candidates, SEL0 (63 forms), SEL1 (65), the FAM1 tables (433 (form, L) pairs), five refinement
steps, the point and node floors, the deep query and the `covq` query. scripts/cmp_rr.py holds the two records side by
side (logs/cmp_rr_wpe_V0x.txt):

| stage | W-L2's record | rerun |
|---|---|---|
| first query | 11.368456177978981 | 11.368456177978981 |
| REF 1 / 2 / 3 | 11.379898449602157 / 11.364462838774916 / 11.354690232355555 | the same, bit for bit |
| REF 4 / 5 | 11.346109249037863 / 11.342205945719556 | the same |
| deep (QTOL 0.0005, QMAX 30; 17 levels, 3,696 cells) | 11.341896661027814 | the same |
| `covq` (3,600 cells) | 11.337278832701697 | 11.337278832701697 |
| least stage, printed | `covq`, 11.337279 | `covq`, 11.337279 |

The at_W components and the level histories are equal at every stage, the cover ends at 28,533 cells in both, and the
selection file is equal array by array (JF, LF, LG1, SEL, SEL1, SEL1F, ncands). The point and node floors are equal
except for their CPU times. The rerun took 778.9 CPU-s by the record's process time (779.7 by `time`; the fresh
selection is the 145 s more), 2,398 s wall on a loaded machine, VmHWM 878 MB. The W is confirmed to the last printed
digit, and the SELFILE read path gives what selection gives.

**The stored records.** Every stage of the ten finals (first, REF 1–5, deep, `covq`) was read from code/out/wdv_ad_*.json
(scripts/stages.py). In all ten the least stage is `covq`, and every figure of §4.1–§4.3 equals the record's value
rounded up at the sixth decimal; mkspec.py takes the least stage and rounds it up the same way (up6 = ⌈10⁶x + 10⁻⁶⌉/10⁶
≥ x + 10⁻¹²). Unrounded, the ten lowest W are 11.402180695328438, 11.402906095648673, 11.405018112386292 (evaluator's
rates), 11.578593558466103, 11.58145031686396, 11.58143097552396 (depth 2), 11.293679703249373, 11.296517120307229 (V0),
11.334441415643843, 11.337278832701697 (V0x). The shifts against the evaluator's rates are +0.176413, −0.108501 and
−0.067739 at both leaves. The one-at-a-time figures of §4.1 are rounded up as well (11.422679522 → 11.422680, and so
on).

**Rounding (check 7).** Every printed W is at least 10⁻¹² decades above the computed value; the float log₁₀, the last
rounding of the entry and the R-W-DEC M1-type gap the report names at 61–62 (1/rdn(1 − 𝔵^ψ_q, 1), the product before
rup(·, 2): at most about 2⁻⁵⁴ relative, 2·10⁻¹⁷ decades) are all far below that. Every printed W is above the computed
bound.

**The floors.** They are labelled FLOAT as floors (69–71, 284–285, §7), and each figure is the record's. What they are
floors of, and where they were sampled, is M1, which the test below settles.

**Where the floors were taken.** wdrun2.py takes the point floor after REF at `refs[-1]['top_boxes']`, REF 5's eight top
cells, and nowhere else; the deep and `covq` queries pop their top cells unused. In all ten finals the deep query's W
cell is one cell at the x = 1 edge of D^κ, t [−0.036268, −0.036030], s [0.942871, 0.943359], x [0.999512, 1] (the
records' at_W_box), and the `covq` W has the same zeroth-order components there (the test below finds the `covq` query's
top cells there too). REF 5's top eight cells hold that cell in six finals (WPE's depth-2 rates, V0, V0x at the present
pin) and not in four: the three on the evaluator's rates, whose REF 5 top cells are interior (t [−0.0539, −0.0387], one
to −0.0234; s 0.625 to 0.906; best point t −0.0493, s 0.9031, x 0.6531), and V0x at WPE's leaf (best point x 0.9516).
Those four floors are 0.048 (the evaluator's rates) and 0.0054 (V0x) below their deep W; the six are 0.0003 to 0.0007
below. So the report's contrast between the evaluator's rates and the others (summary 2–3, §5, What is left 4–5) is a
difference in where the points were taken, and its reading of 0.0434 as "the query's cell part (the width of the
enclosures over the 4,554 query cells at depth 21)" is not what that number is. Nor are the floors those of the `covq`
setting: they are taken with O2 'cov', the refinement setting's.

**The test.** code_fix/wdrun2.py keeps the deep and `covq` queries' top cells and, under two new variant switches
(points_deep, points_covq), runs the same point_sup at their first eight: at the deep stage with the refinement setting,
at the `covq` stage with O2 'covq', where each point takes its own order-2 enclosure. Nothing else changes, and the
stages are untouched. I ran the WPF-leaf final (var_pf_wpf.json = var1_ad_wpf.json with the two switches, W-L2's
SELFILE) and the RC7cr-leaf final (var_pf_rc7cr.json likewise). Every stage of both equals W-L2's record bit for bit
(logs/cmp_pf_wpf.txt, logs/cmp_pf_rc7cr.txt):

| | WPF's leaf | RC7cr's leaf |
|---|---|---|
| deep W (refinement setting) | 11.406814498097589 | 11.407537533308778 |
| its point floor at the deep query's top cells (425 points inside D^κ) | 11.406521510361992 (−0.000293) | 11.407244545365252 (−0.000293) |
| `covq` W, the lowest | 11.402180695328438 | 11.402906095648673 |
| its point floor at the `covq` query's top cells, each point its own O2 (425 points) | 11.401882440854564 (−0.000298) | 11.402607843641835 (−0.000298) |
| best point, both stages | (−0.036197, 0.942920, 0.999951) | the same |
| the report's floor after REF | 11.358767 (−0.043414 below `covq`) | 11.359495 (−0.043411) |
| CPU-s (process time), VmHWM | 898.7, 877 MB | 970.4, 878 MB |

On the evaluator's rates, as on the others, each setting's W is at its point floor to 0.0003, and the `covq` W is 0.0043
below the refinement setting's floor at the deep top cells (the others: 0.0040 to 0.0043). Of the lowest W's 0.0737 above
the node floor, 0.0734 lies between the nodes and the edge and 0.0003 is the cell part. The floors stay FLOAT as floors
(the points are a sample); the corrected figures are in the fixed copy's summary 2–3, §5 and What is left 4–5. The
point floors cost 0.2 CPU-s at the deep stage and 30 CPU-s at the `covq` stage (each point's O2).

## 7. The joint run (check 8)

h/h.py and h/conv.py are byte-identical to S/rwph/code_fix/wph/ (f9c4165b, da36e584), and so are wnorm.py and
validate.py. jointH.py reads each row through conv.row_case, replaces only W, runs H at the row's own split and with the
fifteen splits swept, applies R-WPH's F1, and computes margin = pin_ρ_t − 2.187 − log₁₀(1.2·10⁻²⁴) =
pin_ρ_t + 21.733819, the allowance as 0.27 more (PREFLIGHT 525–534 and 233, 560 give 10^2.187 and B3). out_final.json
(33 rows) against §6.2:
- every W, "over record", pin pair, binding (s_* or closing), margin and allowance margin in the three tables equals
  out_final's own-split row;
- with each record's own W, H reproduces the record's pin_ρ_t in all eleven cases (XSC, WB0x at 𝔵 0.2 and 0.25, WR1x,
  RC7cr, RW1, R1c2p, WV0 at both rows, WV0x at both rows), and out_check.json and out_rec2.json give §3's rows;
- own split and swept: the pins, f, ϱ, binding, admissibility, margins and provisional slacks are identical in every
  row; only the picked label (the swept pick is sp = 0.99, the row's own split) and the F1 count (1 against 15 on the
  𝔵 = 0.25 rows) differ, as §6.3 says;
- the deep-stage rows of §6.3 (the pins falling by at most 0.01) are as stated;
- the smallest margin is 0.2138 (RW1 on the depth-2 rates, with the allowance), 0.4138 on the evaluator's rates.
mkspec.py pairs each W with the row whose leaf it was computed at and asserts that the row is the record's rule row
where the table is rule_th.

## 8. The basis (check 9)

W includes the strip [u_N, u*] in every case: the proved code's D^κ reaches u* and phi.py holds each rate constant past
its last knot. The records: WPE's evaluator on its own rates stops at u_N (R-WPE m3), so XSC, B0 and WB0x omit the strip;
WPE's evaluator with a φ file in tau mode reads Φ_o at τ₁ clamped to u* (R-WPE-K m2), so WR1x, R1c2p, WV0 and WV0x
include it; pf7c's S_M^u runs to t_end = u* when PF_TAU holds 'strip' (levelM_pf7c.py 381–396), so RC7cr and RW1 include
it. The W comparisons (+0.1764, −0.1085, −0.0677) are like for like; V0 against WPE's depth-2 rates and against RC7cr
and RW1 is like for like in f and ϱ; V0 against the evaluator's rates at the present pin and WPE's leaf is not, and the
report says so (38–40, 340–352, 395–402). The +0.14 is labelled an estimate (402) built on R-WPE-K's 0.035, itself an
estimate. One sentence is wrong in its reason: the constant continuation is a choice of rates, not "the text's φ" (n1).

## 9. §7 and the labels (check 10)

§7 lists, in W, the letters, couplings and ϖ′, the rates, and the leaf scalars 𝔰₁, 𝔵, R₂₂, R₂₂Q (with 𝔵^ψ, 𝔵^ψ_q
following, and RC7cr's R₂₂Q as an upper value); beside W, the floors; in H, every record input, the targets, the pins and
margins; in the margin, 10^2.187, B3 and the allowance; and the three estimates. I found no FLOAT input missing (ζ₀ and
ζ₁ are admissible choices, the O2 cover and the lookup table are proved enclosures, μ and κ are fixed). Nothing FLOAT is
labelled PROVED. Two claims are labelled more strongly than they hold: the (t, 𝔲₀) bound, proved only for a fixed cover,
query cells and first-order choices (m1), and the floors' "cell part", a figure the floors do not support (M1); the
latter is labelled FLOAT but is wrong, not merely unproved.

## 10. Selftests (check 11)

wdself4.py rerun in the copy (all six tests): ALL OK, 202 CPU-s, VmHWM 565 MB, every count equal to W-L2's logs.

| test | result | controls, and whether each fails for the right reason |
|---|---|---|
| ident | 1,995 query cells, eleven terms2 outputs bit-identical; SEL1F = SEL1, TOP7 = FT7L2 | JF 2 changes 6 cells and raises none: the comparison is sensitive to the thresholds |
| fam1 | 159,304 pieces, 0 below the direct bound, 0 below in terms2; DEEP sets 22,927 pieces | DEEP decayed to b′_i: 22,927 below (every piece where DEEP decides); decay read at t2lo: 117,554; DEEP dropped: 22,927; terms2 with DEEP over-decayed one fine step: 8 query cells. Each is the error it names. The replaced control (control_extra_piece, 0 in W-L2's 15:16 run, FAIL) was blind; its replacement fires |
| zeta1 | 1,800 points, 0 violations either way | ζ_lo, ζ_hi swapped: 1,682 and 1,759 |
| covq | 10 cells × 4 points, 0 violations; `wired` | 𝔷's zeroed: 12 points beat the bound |
| leaf | 𝔰₁, 𝔵^ψ, 𝔵^ψ_q; b7 by hand; 𝔨_rec at the leaf's 𝔰₁ | WPF's b7 differs on 24,921 cells; WPF's 𝔰₁ changes 711 |
| leafown | four leaves; two read back from the records | list 𝔵^ψ b7 differs on 24,921 cells; the list factor misfits 660, 660, 661 and 662 cells |

No control is blind. Not covered by any test: the L > 0 bracket is checked only as ≥ the L = 0 one (`_direct` takes g
from `_bracketsL` itself), so 6·lgam's place in integrand_C1 rests on reading the code (§1 above); fam1 compares floats
to 10⁻¹³ relative, so the direction of every rounding in `_ftLw` and `_fam1_query` rests on reading too; covq is sampled
on 10 cells near u* only; the SELFILE read path and the seeding of SEL from another run have no test (the rerun above
covers it for one final); refine_ent's re-forming of the FAM1 tables has no test (an unrefined table stays a valid bound,
so this concerns tightness, not validity).

## 11. Costs (check 12)

logs/cpu.tsv has 42 rows summing to 11,133.5 CPU-s (11,134); the categories of §8 recompute to 895, 1,979, 2,522, 2,457,
3,280 and 2, and the peak is 1,057 MB (RW0, RW1). Inside the V0 row the parts are 209.6 (records), 2,507.9 (`covq`
finals), 560.6 (finals without `covq`) and 1.8 (failed starts), against the report's 560 and 4 (n3).

## 12. My runs

Every job under the brief's rules (autogroup 10, oom_score_adj 800, nice 19, one thread, no bytecode, one at a time,
started only with more than 4,000 MB available), through scripts/job.sh, CPU from bash `time`. Dates UTC.

| job | what | CPU-s | wall | VmHWM | when | available at start |
|---|---|---|---|---|---|---|
| self4 | wdself4.py, all six tests, in the copy | 202.0 | 356 s | 565 MB | 12-11 23:51–23:57 | 12,205 MB |
| rr_wpe_V0x | V0x at WPE's leaf from the selection up (fresh SELFILE), W-L2's code | 779.7 | 2,398 s | 878 MB | 23:57–00:37 | 12,361 MB |
| pf_wpf (first start) | killed at REF 1 by the container restart at about 00:39 | under 90 | under 100 s | – | 00:37–00:39 | 12,340 MB |
| pf_wpf | WPF-leaf final with code_fix/wdrun2.py (floors at the deep and `covq` top cells) | 900.0 | 1,210 s | 877 MB | 00:39–01:00 | 15,538 MB |
| pf_rc7cr | RC7cr-leaf final, the same | 971.5 | 1,793 s | 878 MB | 01:01–01:31 | 13,128 MB |
| self4_n5 | code_fix/wdself4.py, the `covq` test only (n5) | 27.4 | 44 s | 465 MB | 01:34–01:35 | 12,780 MB |
| reads | stages.py, cmp_rr.py, the share and lead sums, record and table reads | under 60 in all | | under 300 MB | | |

About 3,050 CPU-s in all; peak 878 MB; disk 27 MB under S/rwl2 (with code/, whose 20 symlinks to large inputs were kept
as links). No process I did not start was signalled.

## Files

S = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad. Everything of mine is
under S/rwl2 except this review.

| file | what it is | md5 |
|---|---|---|
| S/reader/reviews/R-W-L2.md | this review | (in the hand-back) |
| S/rwl2/W-L2.fixed.md | the fixed copy of notes/reports/W-L2.md (e4b58e56): M1, m1, n1–n4, each change labelled | ef71dcb5325bb2c33b5015ce29189c3f |
| S/rwl2/code_fix/wdrun2.py | W-L2's wdrun2.py (c284c4a4) with the point floors at the deep and `covq` queries' own top cells (switches points_deep, points_covq); run as S/rwl2/code/wdrun2_rwl2.py, the same file | 4cd247735c55bb13778f2757bcf37028 |
| S/rwl2/code_fix/wdself4.py | W-L2's wdself4.py (03a67c52) with the dead `wiring` line removed (n5); run as S/rwl2/code/wdself4_rwl2.py | 6cabefb443480b8b7902b5f68af92885 |
| S/rwl2/code/ | cp -a of S/wl2/code (symlinks kept) in which every run was made | – |
| S/rwl2/code/out/var_rr_wpe_V0x.json, var_pf_wpf.json, var_pf_rc7cr.json | the three variants | 59925f5fc5d5bc129bc7bbdbf89c2e80, f5c661b9d15211400ae7db5cca1892e0, 627734879ffee748b9a9f9f56575fb56 |
| S/rwl2/code/out/wdv_rr_wpe_V0x.json, wdv_pf_wpf.json, wdv_pf_rc7cr.json | the three records | cdaee7b1940026c8e7741dd70c807db2, 7e93416be01274aa9b42b0ba95c4238b, 715de936d977225af5e8ba5aec5fea6f |
| S/rwl2/code/out/sel_rr_wpe.npz | the fresh selection, equal to sel_ad_wpe.npz array by array | 7c97b71bf66ad95b4b8645f218f63913 |
| S/rwl2/scripts/stages.py, cmp_rr.py, fix_floors.py, job.sh | the stage reader, the record comparison, the M1 edits to the fixed copy, the job wrapper | 76f6bce6be9f3029b8a88a0d4de0e46a, c783689c20e2afd378d67c6939a0108e, aa581092919fd509811488ca7c039406, 0a280adf42e7072590037f50911d2110 |
| S/rwl2/logs/self4.log, rr_wpe_V0x.log, pf_wpf.log, pf_rc7cr.log | the runs (pf_wpf.lost1.log is the start the restart killed) | a18e84dbb6b8cbfc4152c70c339a11d1, cdb4c92688ca731989033d0e3f4de8cd, e744d5d4595d9aee992d33c29b14b805, 59dc0e1a1ba00b0c70a3b6373a085f1a |
| S/rwl2/logs/self4_n5.log | the `covq` selftest with the n5 fix | d9309730391c82147406d037a608c365 |
| S/rwl2/logs/cmp_rr_wpe_V0x.txt, cmp_pf_wpf.txt, cmp_pf_rc7cr.txt | the stage-by-stage comparisons with W-L2's records | 5772407ced002ea2f2fdbda60aced586, cd07622cf1674b99e439bb0cca35beca, b2a5c7cd2eeeec24f4c182bc56135b73 |
| S/rwl2/NOTES.md | the working notes | – |
