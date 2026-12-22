# R-W-DEC: review of W-DEC

Reader R-W-DEC, 2026-12-11. Subject: notes/reports/W-DEC.md (md5 43c6f89a; the coordinator's rewrap of
S/reader/reports/W-DEC.md, 095a1954, content identical) under
/home/user/Claude-Method-Works/research/warp-drive/paper/reader/, HEAD 75f7db20. Line numbers are those of
notes/reports/W-DEC.md. S = the session scratchpad. Work in S/rwdec only; no repository file edited, nothing committed.
Every md5 in W-DEC's §8 was checked against S/wdec and matches, as do chapter 87 (134adfed) and levelM_dz.py (38c26247).

## Verdict

**CONFIRMED WITH THE FIXED COPY** (S/rwdec/W-DEC.fixed.md, with the code fix in S/rwdec/code_fix/).

The decomposition adds up exactly, every choice W-DEC makes or credits to the evaluator is one chapter 87 admits, the
selftests rerun clean, and the lowest W reproduces: 11.591370 at WPF's leaf, rerun here from W-DEC's cached build (651
CPU-s), every figure equal to W-DEC's to the last bit. Two major findings, both repaired without moving any figure. One
new bound is not outward-rounded (the ζ₁ factor on 𝔲₁, M1); the defect is at most half a unit in the last place, rerun
with the fix, every W is the same to the last bit, so the figure stands. And the lowest W is called a proved upper bound
with every factor enclosed (367), though the letters, couplings, rates and leaf scalars in it are FLOAT, as WPF said of
the same code (M2); it is proved in WPF's sense, and the fixed copy says so. Two conclusions need restating. The split
of the node part depends on the order of the switches: "all of the node part is first order" holds in the order W-DEC
switched, and switched first order first the zeroth-order choices take 0.219 of the 0.358 (m1). And the target table
stops short of the case the brief asked for (m5). **With everything counted, the margin at the rule row's leaf is
−0.10** (FLOAT; −0.09 on the one-for-one reading): RC7cr's 0.78, less 0.29 for the lowest W, 0.27 for R-PHI-C's
allowance and 0.320 for WPE's depth-2 rate cost, each added as a separate shift. Without R-PHI-C's allowance it is
+0.17.

## Findings

| # | grade | where | what is wrong | fix |
|---|---|---|---|---|
| M1 | M | S/wdec/wdproved.py 261 (EntryW._u1); also 399–403; W-DEC.md 330, 367 | The ζ₁ bounds are formed as `rup(u1 * zh, 1)` and `rup(u1i / zl, 1)`. `rup(x, 1) = x(1 + 2⁻⁵³) + 10⁻³⁰⁰`, and 1 + 2⁻⁵³ rounds to 1.0 in binary64, so for every normal x it returns x: the products are round-to-nearest, up to half an ulp below 𝔲₁^up ζ_hi and (1/𝔲₁)^up/ζ_lo. PORT-B's own `_u1` uses `rup(·, 2)`, which moves at least one ulp up. The same identity sits in `rup(self.g1 * o['CSh3'], 1)` at 399–403 (inherited from WPF's wpfrun.py 181 and PORT-B's terms2); there the outer `rup(·, 2)` covers two of the three roundings but not all three, and it can bind only where 𝔤₁C_S^h leads, which it does not at the lowest W. Size: ≤ 1.1·10⁻¹⁶ relative, far below any printed digit; but as written the ζ₁ factor is not an enclosure, and the report says every factor is one. | `rup(·, 2)` at both sites (S/rwdec/code_fix/wdproved.py, md5 2aa481d8). New test S/rwdec/code_fix/wdself3.py: on W-DEC's code the returned bound is below the exact product (Fraction arithmetic) at 10,025 of 20,000 samples for 𝔲₁ and 9,947 for 1/𝔲₁, exactly as many as plain round-to-nearest products, and `rup(x, 1) == x` at every sample (FAIL); on the fixed code 0 and 0 (OK); the plain-product control finds 10,025 and 9,947 in both runs. wdself2.py rerun on the fixed code: ALL OK, every value unchanged (101 CPU-s). The z0cbR final stage rerun on the fixed code gives every W to the last bit (§5). |
| M2 | M | W-DEC.md 4–5, 18, 367 | "Both are proved upper bounds: every factor is an outward-rounded enclosure over its cell." The letters, couplings and ϖ′ are WPF's ChartStub readings (the maximum over Gauss nodes per chart cell, labelled FLOAT), the rates are the evaluator's (FLOAT), and the leaf's 𝔰₁, 𝔵, 𝔵^ψ, 𝔵^ψ_q are record values (FLOAT providers in `set_leaf`). As WPF says of the same code (WPF.md 1369–1380), the result is not a bound on the text's W; W-DEC's report says the opposite and never names the letters as FLOAT, so FLOAT inputs stand under a PROVED label. "Proved" here can only mean WPF's sense: PORT-B's letter-free parts and W-DEC's choices enclosed, the letters, couplings, rates and leaf scalars FLOAT. No figure changes. | Say so at 4–5, 18 and 367 (done in the fixed copy). |
| m1 | m | W-DEC.md 12–14, 145–151, 449, 463–464 | "𝔲₀, t, the zeroth-order forms … move W by at most 10⁻⁴, because 𝔨_rec leads at the W node in every state" and "the node part of the rise is all first order" hold in the chain W-DEC ran (zeroth-order switches first, while PORT-B's first-order family keeps 𝔨_rec on top) and one at a time from PORT-B's base. They fail in the report's own admissible path (141–142: once the evaluator's first-order family is in, 𝔤₁C_S^h leads, and t = 10⁻⁶ moves W by +0.0238 and the 𝔲₀ optimum by −0.0839; at (2, D_A) +0.0305 and −0.0969), and from the evaluator's end (wdnm_base.json `from_evaluator`: t 10⁻⁶ → 0.01 alone +0.0801, more than the first-order family alone, +0.0102; at (2, D_A) +0.0233 against +0.0893). In the other order, first order first, the zeroth-order switches take 0.219 of the +0.358 at (1, D_A) (first order 0.139) and 0.174 of the +0.499 at (2, D_A) (first order 0.325) (§1 below; t and the 𝔲₀ optimum carry it, once the evaluator's first-order family has put 𝔤₁C_S^h on top). The sum is exact in every order; the split is not, because E is a maximum of four terms. So the order does change a conclusion the report draws (summary item 2), which the brief's check 1 asks about. It changes no bound, and §7 is not misdirected by it: the zeroth-order choices (ζ₀, t = 10⁻⁶) are already in the lowest W, and the lever ranking W-DEC acts on in §§4–5 was measured in the proved code, not taken from the split. | State the order; give the shares in both orders; replace "every state" by "every state of this chain"; read "all first order" as "first order in this order; first order first, the zeroth-order choices take 0.219 (0.174 at (2, D_A))" (done in the fixed copy). |
| m2 | m | W-DEC.md 31, 131, 435, 446 | The row "first-order letter-free parts: the coarse 𝔷′, 𝔯_♯ table" is the switch `ingr1 → ev`, which replaces all eleven first-order ingredients (wdnm.py 193). One at a time it splits into the 𝔩_J part (𝔷′ and 𝔯_♯; −0.1404, the figure §2.3 and §6 quote), the geometric part (+0.0000), and the 𝔩_D^Π part, the evaluator's b_Π formed with HMAX (`ev_lDd`, +0.0036 at (1, D_A), +0.0033 at (2, D_A)), which goes the other way and is reported nowhere. It is conservative on the evaluator's side and changes no conclusion, but HMAX's effect on the record is larger than §3's "≤ 3·10⁻⁴ through K_rec^r" (202–204) suggests. | Name the 𝔩_D^Π part (+0.0036, HMAX in b_Π, conservative) beside K's +0.0056 in §2.3 and §3. |
| m3 | m | S/wdec/wdproved.py 76–77, 90; W-DEC.md 270, 328 | `o2_cover` (`cov2`) accepts a box as covered when the sources' volume falls short of it by up to 10⁻⁹ relative (`abs(sum − qv) ≤ 1e-9 qv`), while its docstring says a shortfall reads as not covered. With dyadic coordinates the volumes are exact, so the tolerance matters only for a missing piece under 10⁻⁹ of the box; but then a box could take the maximum of the sources that meet it while part of it is in none. It enters only the `cov2` row (11.824470), not the lowest W, which uses containment (`cov`) on the base cover. | Compare the exact dyadic volumes with no tolerance, or require `sum ≥ qv`; correct the docstring and the "exact volume" wording at 328. |
| m4 | m | W-DEC.md 18–19, 342–358 | "each proved, behind a switch and selftested": the ζ₁ scaling in `_u1` (where M1 sits), the LEAF switch, `covq` on query cells and `refine_ent`'s inheritance of O2 values (a child takes its parent's value, valid since it lies inside) have no test. In `o2_cells` the octant control fires for 𝔷′ (12) and 𝔷₂^u (16) and for 𝔯_♯ and 𝔷₁^u not at all, so the test is not shown to see a wrong enclosure of those two. | List the gaps; add wdself3.py (ζ₁); give the control a case that moves 𝔯_♯ and 𝔷₁^u. |
| m5 | m | W-DEC.md 20–22, 405–414; S/wdec/wdtargets.py | WPE's depth-2 rate cost is added to element (2,1)'s margin at the present pin (0.65, 0.38) but not to the margin at the rule row's leaf, which the report leaves at 0.49 and 0.22. Added the same way it is 0.17, and with R-PHI-C's allowance as well **−0.10** (one for one: 0.18 and −0.09); a 1 % rate margin (WPE) costs a further 0.039. All FLOAT, and additive rather than measured jointly: WPE's rule also moves the leaf (𝔵 0.2 → 0.25), where W was not measured. | Add the two rows to §5.5 and to summary item 5, and say plainly that with every cost counted the rule row has no margin left on this reading; the joint run of §7 item 8 is what would settle it. |
| n1 | n | W-DEC.md 95, 426 | "5.1·10⁻⁸ (relative)", "2.2·10⁻⁸", "𝔨_rec to 2.3·10⁻⁹" are maxima of \|log₁₀ ratio\| (wdnm `evend_vs_evaluator_arrays`); 5.1·10⁻⁸ in log₁₀ is 1.2·10⁻⁷ relative. | "to 5.1·10⁻⁸ in log₁₀ (1.2·10⁻⁷ relative)". |
| n2 | n | W-DEC.md 344 | "all tests: CPU 30 s, 396 MB": 30 s is the first five tests; all seven take 99 CPU-s and 404 MB in my rerun (§5.4 says 103). | Give the total. |
| n3 | n | W-DEC.md 316–317 | "not cell width": both floors read the cover cells' tables, so the cover's piece width is inside them; what the gap excludes is query-cell width (query − point floor = 0.0018 after REF 4). | "not query-cell width". |
| n4 | n | W-DEC.md 336, 365 | The LEAF switch re-forms 𝔵, 𝔰₁, 𝔵^ψ, 𝔵^ψ_q and nothing else; RC7cr's row has θ = 0.75 against WPF's 0.6875. That is right (the letters are per μ; R22, R22Q are the list maxima, the same in the RC7cr record, W-DEC's NOTES 50–53), but the report does not say it. Between the leaves the record falls 0.0033, WPF's setting 0.0025 and the lowest W 0.0027. | Say θ is not switched and why. |
| n5 | n | W-DEC.md 457 | "the query then settles 0.127 above the node floor": 0.127 is the point floor's distance (10.606428); the query, 10.613070, is 0.133 above, and no refinement was run at (2, D_A). | "the query stands 0.133 above the node floor, the point floor 0.127". |
| n6 | n | W-DEC.md 288 | "−0.212 at once" is measured from the `cov2` row (11.824470); the COVER run used `cov`, whose row (11.836176) is 0.224 above it. On the base cover the two agree (selftest `o2_cover`). | Say which row. |

## 1. The decomposition (§2)

**Exactness.** From out/wdnm_base.json: proved 11.928497971430184, PORT-B's tables at the nodes 11.683421054090095,
PORT-B's nodal faces 11.636509185085059, the evaluator's choices with the text's φ 11.278345202360041, the same with
its own φ 11.187913660291201, the record 11.297089470268112. The five steps are −0.109175810, +0.090431542,
+0.358163983, +0.046911869 and +0.245076917, and they add to 0.631408501, which is proved minus record to the last
digit. The chain's fifteen switches add to the same +0.358164 (first order +0.358033, zeroth order +0.000131).
(2, D_A) adds to +0.864715 the same way (§7 below). The table at 26–39 and §2.2 reproduce.

**The node model.** With every switch at the evaluator's setting the model's C_S^f, C_S^h and C₁ match the evaluator's
node arrays to 5.10·10⁻⁸ and 𝔨_rec to 2.29·10⁻⁹, as maxima of |log₁₀ ratio| (n1), and the W is the same (difference 0);
at (2, D_A) 2.22·10⁻⁸ and 1.39·10⁻⁹. The validations of §2.1 are in the file as stated. At PORT-B's end the model's
11.683421 is PORT-B's own code at the nodes, and the proved copy reproduces WPF's W at both cases bit for bit (§3).

**Order.** The one-at-a-time figures of §2.3 (from PORT-B's base) and the cumulative ones of §2.2 differ because E is
the maximum of four terms: a switch that lowers a term that does not lead moves nothing until another switch has
brought that term to the top. The report reads the one-at-a-time figures correctly as a ranking from PORT-B's base
(the family, the letter-free parts, 𝔲₁: −0.147, −0.140, −0.034; in its chain 0.217, 0.105, 0.034). It does not read
the cumulative split correctly. The first-order family lowers 𝔨_rec and the zeroth-order choices lower 𝔤₁C_S^h; at
the W node W falls fully only when both are made, so whichever is switched second takes the joint part. W-DEC's chain
puts the zeroth-order switches first, while PORT-B's first-order family holds 𝔨_rec on top, so they get 0.0001 and the
family 0.217; switched the other way the family gets 0.009 and the zeroth-order choices 0.219. The same switches in
other states:

| state in which the zeroth-order switches are made | (1, D_A) | (2, D_A) |
|---|---|---|
| W-DEC's chain (zeroth order first, from PORT-B's base) | +0.000131 | +0.000259 |
| one at a time from PORT-B's base (largest single) | 0.0001 | 0.0002 |
| W-DEC's admissible path (after the evaluator's first-order family; 𝔤₁C_S^h leads): t, 𝔲₀ optimum, forms | +0.0238, −0.0839, −0.0000 | +0.0305, −0.0969, −0.0001 |
| one at a time from the evaluator's end: t back to PORT-B's | +0.0801 | +0.0233 |
| first order first, then zeroth order (my run, S/rwdec/out/altorder_s*.json): the zeroth-order share; first order | +0.219478 (t +0.149372, 𝔲₀ optimum +0.070104); +0.138686 | +0.173621 (t +0.110367, 𝔲₀ optimum +0.063238); +0.325356 |

The reversed run (scripts/altorder.py: W-DEC's own node model, wdnm.py, imported unchanged; from PORT-B's nodal base
11.636509, the first-order switches in W-DEC's order, then the zeroth-order ones) ends at the evaluator's nodal value
11.278345 exactly, as it must. At (1, D_A): 𝔲₁ optimum −0.033684, ingredients −0.104650, u1n +0.000080, the family
−0.008771 (𝔤₁C_S^h takes the lead from 𝔨_rec here, which is why the family, worth 0.217 in W-DEC's chain, is worth
0.009 in this one), K and z 0, 𝔤₁ to G1X +0.008340; then the 𝔲₀ optimum −0.070104, t −0.149372, the rest under
10⁻⁵, 𝔨_rec back on top after t. At (2, D_A) the family still takes 0.171670, so the first order keeps two thirds.
So "all of the node part is first order" (12, 148, 464) and "W by at most 10⁻⁴ … in every state" (145–148) are
statements about one order of switching (m1); in the other they are false at (1, D_A), where the zeroth order takes
61 % of the node part. What survives in every order: the sum is exact; the first-order family
and the coarse table are the largest first-order levers from PORT-B's base; and in the proved code, where W-DEC
measured the levers directly (§4.2), ζ₀ with t = 10⁻⁶ takes 𝔤₁C_S^h and C_S^f down by a third of a decade at the W cell
yet moves W only once the first-order parts are lowered with it. That is the same structure the order-dependence
shows, and nothing in §§4–5 relies on the split.

**A gap in the labels** (m2). The `ingr1 → ev` row nets the 𝔩_J part (𝔷′ and 𝔯_♯, −0.1404 one at a time) against the
𝔩_D^Π part, the evaluator's b_Π formed with HMAX (+0.0036; (2, D_A) +0.0033), which the report does not name.

## 2. Admissibility (§3)

Read in chapter 87: 5623 (𝔤₁ := 1 + 2𝔰_♭), 6627 (𝔯_♯ at p), 6864 (𝔷′ pointwise), 7609 and 7700–7720 (one weight
function for all faces and families of a step), 7913 and 7967 (𝔶₀^h ∈ (0, μ⁻²]), 8469–8508 (K_rec^r := inf over υ of
K_♯^υ, closed form 8486), 8541 (K_rec^r formed at each point), 8675–8690 (𝔷₁^υ, 𝔷₂^υ, 𝔨_rec^r formed at each point p),
8952 (𝔲₀ a positive continuous function on D̄), 9151 and 9189–9265 (forms; two families per face, the first-order one
non-constant at 𝔲₁^a + 6ℓ_γ), 9962–10010 (thresholds; (c) monotone in 𝔰₁^Ξ), 10285–10330 (lem:tl5-hfxi-choices),
11940–12010 (the ℵ constants and W).

| choice | admitted? | line |
|---|---|---|
| ζ₀·rule C for 𝔲₀ | yes. A clamped trilinear interpolant with positive vertex values (2.43–7.32) is positive, continuous, and multilinear on finitely many closed cells (the clamp is a constant extension), fixed in a file before any constant is formed; times rule C it is positive and continuous; the same function in cs and cs3, so in every way and on every face | 8952, 10296–10318, 7710 |
| ζ₁·s_u rule for 𝔲₁ | yes, on the same grounds; one function for the n = 1 and n = 7 brackets | 10296–10318, 7710 |
| 𝔶₀^h = 10⁻⁶μ⁻² | yes, one number in (0, μ⁻²]. It also changes C_(0,0)^h and the C_S^h in 𝔐, which are not in W | 7913, 7967 |
| SEL0 `pi1`, SEL1 `own`, CANDS `fine` | yes: constant forms per piece of PORT-B's table, from a finite list; two families per face; any member of the list gives a valid table, so the float heuristic needs no proof | 9189 (b), 11141 |
| 𝔥 = 2·10⁻⁴ ≥ 𝔰₁ at both leaves | yes, conservative by (c) | 9962–10005 |
| O2, `covq` | not a choice: 𝔷′, 𝔯_♯, 𝔷₁^υ, 𝔷₂^υ are pointwise quantities, so an enclosure on a cell (the cover cell, or the query cell for `covq`) bounds them there, and min(table, own) is a bound | 6627, 6864, 8675–8683 |
| the refined cover, COVER | not a choice: any cover of D^κ, and the query cells cover D^κ | — |
| LEAF `rc7cr` | not a choice: the stub's scalars at another leaf (FLOAT); 𝔥 still covers 𝔰₁ | n4 |

The evaluator's choices: I agree with §3's table line by line. 𝔲₀ (G0r), u1n, both families of forms with L, t = 10⁻⁶
are admissible values read only at nodes; HMAX ≥ 𝔰₁ and G1X ≥ 𝔤₁ are conservative. The weight φ(u, v) and the
maximum node outside D^κ are WPF's findings, not choices. No choice the text does not admit was found, by W-DEC or by
the evaluator.

## 3. Rigour (§5.1)

- **ζ₀.** The patched `cs.cell_terms` and `cs3.cell_terms` are PORT-B's (pb/cs.py 89–158, pb/cs3.py 48–123) line for
  line except the ζ factors: ζ_hi on every u₀ factor and 1/ζ_lo on every 1/u₀ factor, each rounded with
  x(1 + 2·2⁻⁵³) + 10⁻³⁰⁰, which moves at least one ulp up. Every term is u₀ or 1/u₀ times a nonnegative enclosed factor,
  so the substitution is monotone and the bound holds. `Zeta.range` takes the minimum and maximum vertex values of the
  grid cells a box meets, which bound a trilinear interpolant on the box (a convex combination of its vertex values);
  `range_boxes` maps chart boxes to (u, v) through PORT-B's `face.tau_ranges`.
- **ζ₁.** The same construction, but the scaled bounds are not rounded outward: M1.
- **O2.** `wdo2cov.f` is supbb's ORDER 2 evaluation verbatim (order-2 jets, `order2.cell_bounds2` with its remainder,
  `lf3.item4` at the equaliser, 𝔥 = 2·10⁻⁴); a failing single cell is +∞ and keeps the table. `o2_contain` uses exact
  comparisons. `refine_ent` hands a child its parent's values, which is valid because the child lies inside. `o2_cover`:
  m3.
- **terms2.** W-DEC's override repeats PORT-B's EntryPi3.terms2 rounding (portrun.py 177–225) and adds the O2 and
  `covq` minima; the inherited `rup(·, 1)` on 𝔤₁C_S^h is in M1.
- **Old settings.** `def` gives 11.928497971430184 and `s2_def2` 10.711044631232388, equal to the last bit to
  `entry_txtPi1L2` in S/wpf/out/wpfrun_s1_A.json and wpfrun_s2_A.json.
- **Labels.** In the code nothing FLOAT is labelled PROVED: the leaf scalars are FLOAT providers, the ζ vertex values
  are choices. In the text the lowest W is called a proved upper bound with every factor enclosed, which is too strong
  (M2).

## 4. Selftests (§5.2)

`wdself2.py` rerun in S/rwdec/code (a copy of S/wdec's code, inputs linked): **ALL OK**, 98.8 CPU-s, VmHWM 404 MB, every
value equal to W-DEC's wdself2.json and its two later files. Each negative control fails for the reason it should:

| test | result | control, and why it fails |
|---|---|---|
| zeta_range | 0 violations | the range of the box shifted by its width misses points of the box: 1,621 |
| zeta_boxes | 0 at 18,000 points | a neighbouring cover cell's range misses points: 950 |
| zeta0_cells | ζ₀ = 1 within 6.7·10⁻¹⁶, never below; 0 violations at 720 points | the range swapped (ζ_lo on u₀, ζ_hi on 1/u₀) is beaten at 1,440 points, so the test sees the side |
| o2_cells | 0 violations at 96 points | an octant's enclosure is beaten by points of the whole cell: 𝔷′ 12, 𝔷₂^u 16, but 𝔯_♯ 0 and 𝔷₁^u 0 |
| o2_contain | exact | an overlapping, not contained box: +∞ |
| o2_cover | synthetic max right; exact and equal to containment on the 9,817 sources; halves take the parent | half outside, a +∞ source, boxes widened past the cover: +∞ |
| cover | 24,921 cells identical, overlap 0 | a duplicated cell overlaps (4.8·10⁻⁴); a dropped cell is not identical |

Not covered: the ζ₁ scaling in `_u1` and its rounding (M1; S/rwdec/code_fix/wdself3.py now covers it); the LEAF
switch; `covq` on query cells (the same function as `o2_cells`, on other boxes); `refine_ent`'s O2 inheritance; the
`terms2` override against PORT-B's; a shortfall below o2_cover's tolerance (m3); the sensitivity of `o2_cells` to 𝔯_♯
and 𝔷₁^u (m4).

## 5. The lowest W (§4, §5.3)

**Rerun.** The final stage of z0cbR (every new choice on the base cover, seven refinement rounds, points, `covq`) was
run again in S/rwdec/code from W-DEC's cached build (out/build_s1_A_zeta0_t1e-06_yf1e-06_cvbase.pkl, linked, not
copied), under the job rules: 651.2 CPU-s by the run's own count (652.1 by RUSAGE; W-DEC's 690.9), wall 1,939 s, VmHWM
760 MB (W-DEC's 767), exit 0. Every figure is W-DEC's:

| step | W-DEC | rerun |
|---|---|---|
| query on the base cover (12 levels) | 11.61209320706091 | the same, to the last bit |
| point floor (best of the top 8 query cells) | 11.60914120206539 | the same, to the last bit |
| REF 1 (24,977 cells) | 11.605435679711126 | the same, to the last bit |
| REF 2 (25,311) | 11.599898710813902 | the same, to the last bit |
| REF 3 (26,987) | 11.596594727936822 | the same, to the last bit |
| REF 4, 5, 6, 7 (35,760; nothing hot after 4) | 11.59584959119535 | the same, to the last bit |
| point floor on the refined cover | 11.594023571519706 | the same, to the last bit |
| `covq` (2,832 query cells) | 11.591370261246578 | the same, to the last bit |
| at the W cell: 𝔨_rec, C₁^Γ, C₁, 𝔤₁C_S^h, C_S^f | 0.0025308, 0.0024556, 0.0015302, 0.0012868, 0.0009706 | the same, to the last bit |

The top query cells and their W (`top_W`, `top_boxes`) and every level of the `covq` query are equal as well.

**It settles.** Rounds 5–7 leave the cover at 35,760 cells and W at 11.595850 ("nothing hot" in each round's log); the
point floor on the refined cover is 11.594024, 0.0018 under the query; `covq` gives 11.591370 over 2,832 cells; the
node floor is 11.538899 (z0cb, node (22, 32, 14)), unchanged by the refinement. What remains above the node floor,
0.057, is where the maximum sits, not the query's cells: the top query cells and the best point lie in the corner
t ≈ −0.036, σ ≈ 0.941, x ≈ 0.9996, which the report places next to the record's maximum node (outside D^κ); the node
floor's node (22, 32, 14) is elsewhere; and the point floor in the corner cells is within 0.0018 of the query. At the W
cell 𝔨_rec leads (0.002531 in the record's normalisation), 97 % of it K_rec^r C₁^Γ; C₁ is 0.22 and 𝔤₁C_S^h 0.29 decades
below. The floors also read the cover's tables, so "not cell width" means not query-cell width (n3).

**RC7cr.** Not rerun (the same code with LEAF `rc7cr`, 673 CPU-s). From out/wdv_z0cbrc.json: query 11.609443, REF
11.602788, 11.597254, 11.593951, 11.593189 (35,739 cells), rounds 5–7 nothing, point floor 11.591274, `covq` 11.588716,
node floor 11.536153. The record 11.293769252927152 is the `lsupW` of rule row `1|-s` in
S/rpflt/run/levelV_s1_4_-2.0_vq_dDK_RC7cr.json (θ 0.75, 𝔵 0.17, 𝔰₁ 9.690654421936087·10⁻⁵), in the same normalisation
as WPF's record (the RR5 run's `lsupW` at WPF's leaf is 11.29708947026811, WPF's record exactly). So +0.294947 over its
record is right.

**With the M1 fix** (S/rwdec/code_fix, `rup(·, 2)` at both sites) the same final stage gives every figure of the table
above to the last bit (query, point floors, REF 1–7, `covq` 11.591370261246578 over 2,832 cells, the top cells and every
level). At the W cell 𝔤₁C_S^h and C₁ rise by one ulp each (1.7·10⁻¹⁶ and 1.4·10⁻¹⁶ relative), and 𝔨_rec, which leads, is
unchanged; 709.8 CPU-s, wall 2,218 s, VmHWM 763 MB, exit 0 (S/rwdec/code_fix/out/wdv_z0cbR.json). So M1 is a defect of
the enclosure and not of the figure.

## 6. The targets (§5.5)

`wdtargets.py 11.591370 11.588716` rerun in the copy gives W-DEC's figures to every printed digit (0.0 CPU-s): at WPF's
leaf Δ 0.294281, pins (−20.758036, −20.908036), margin 0.971964 [0.979019], after the allowance 0.701964 [0.709019]; at
RC7cr's leaf Δ 0.294947, margin 0.491313 [0.498353], after the allowance 0.221313 [0.228353]. The program has no WPE
term (m5). The relation: WPH.md 704–716 give, at the (1, D_A) rule row, slack (+0.0022, +0.0025) at the record,
(−0.0366, −0.0363) with W × 10^0.0499 and (−0.6181, −0.6178) with W × 10^0.6314. Reading (a), 0.618/0.6314 = 0.979
decades of target per decade of W, is the brief's; reading (b), one for one with an offset (slack = 0.0133 − Δ in ϱ_t,
0.0136 − Δ in f), fits WPH's two ε_*-rows exactly. Both are WPH's relation read two ways, FLOAT; they differ by 0.007 at
Δ = 0.294.

Every line of §5.5 reproduces: Δ = 0.294281 at WPF's leaf; pins −20.47 − 0.288 = −20.758 and −20.62 − 0.288 = −20.908,
printed −20.76 and −20.91; missed by 0.288 [0.281]; element (2,1) margin 1.26 − 0.288 = 0.97 [0.98], after R-PHI-C's
0.27 0.70 [0.71], with WPE's 0.320 0.65 [0.66], with both 0.38 [0.39]; the record and WPF columns likewise. At RC7cr's
leaf Δ = 0.294947 over its own record; margin 0.78 − 0.289 = 0.49 [0.50], after the allowance 0.22 [0.23].

How the costs combine: each is added as a separate shift in decades of ϱ, as W-DEC says (413). The report adds WPE's
cost at the present pin and not at the rule row (m5). Added there too:

| at the rule row's leaf (RC7cr) | ×0.979 | one for one |
|---|---|---|
| margin with the lowest W | 0.491 | 0.498 |
| — after R-PHI-C's 0.27 | 0.221 | 0.228 |
| — with WPE's 0.320 | 0.171 | 0.178 |
| — with both: **everything counted** | **−0.099** | **−0.092** |
| — and a 1 % rate margin (WPE, 0.039) | −0.138 | −0.131 |

**So with everything counted there is no margin left at the rule row's leaf: −0.10 decades on ϱ** (FLOAT, additive).
It turns on R-PHI-C's allowance, which PREFLIGHT gives as up to 0.27 and which was not measured in D_A: without it the
margin is +0.17. It also assumes WPE's cost carries over unchanged to the leaf RC7cr's rule picks, though WPE's own rule
moves (1, D_A)'s leaf to 𝔵 = 0.25, where W was not measured.

Still FLOAT: the letters and couplings (the stub, read from the evaluator), the rates (the evaluator's, not WPE's), the
leaf scalars 𝔰₁, 𝔵, 𝔵^ψ, 𝔵^ψ_q, WPH's relation from W to the targets, PREFLIGHT's margins 1.26 and 0.78, R-PHI-C's
allowance, WPE's cost, and the additivity of the three. Only W is proved, and in WPF's sense (M2).

## 7. (2, D_A) (§6)

From out/wdnm_s2_base.json: record 9.846329 (its maximum node is inside D^κ, so the first step is 0), text φ 9.911575
(+0.065246), PORT-B's nodal 10.410552 (+0.498977), tables 10.479910 (+0.069357), WPF's query 10.711045 (+0.231135),
total +0.864715, exact. The node part splits in the chain as first order +0.498718 (𝔲₁ 0.081901, ingredients 0.080542,
family 0.324975, K and u1n −0.001666, z 0.012967) and zeroth order +0.000259. The evaluator end matches its arrays to
2.2·10⁻⁸ in log₁₀ (𝔨_rec 1.4·10⁻⁹), and the copy reproduces WPF's 10.711044631232388 to the last bit with 𝔤₁ = 1.0002.

The cell part is 0.231 (WPF's query over the node floor). The deeper query (64 cells a level, 19 levels) takes 0.098 of
it; the query then stands 0.133 above the node floor and the point floor 0.127 (n5). "About a quarter decade in both"
(0.245 and 0.231) is right. "The same anatomy" is right in the chain's order, with m1's caveat: on the admissible path
the zeroth-order switches move W by +0.030 and −0.097 here, and switched first order first they take 0.174 of the +0.499
and the first order 0.325 (the family 0.172 before 𝔤₁C_S^h takes the lead, since 𝔨_rec stands further above it here).
The report says plainly that O2 and ζ₀ were not run at (2, D_A), so the claim that its residue would fall the same way
is a forecast, as it says.

## 8. What is left (§7)

All three levers the brief names are admissible:

- **A first-order family with L per face.** lem:tl5-hfj-face (b) (9189ff) gives each face a first-order family of its
  own, non-constant forms at the cost 𝔲₁^a + 6ℓ_γ (lem:tl5-hfj-forms, 9151). Admissible. Worth: at the nodes, from
  PORT-B's base, the evaluator's L alone −0.069 and its forms with L −0.147 (FLOAT; the proved run already has its own
  constant forms per piece through SEL1, so the L part is the relevant one). From the evaluator's end the family is
  worth only +0.010, and made before the zeroth-order choices only 0.009 (m1), so the figure depends on the state.
- **ζ₁ from the O2 values.** Any positive continuous function fixed before the constants is admissible
  (lem:tl5-hfxi-choices), and the letter-free parts do not depend on 𝔲₁, so building ζ₁ from their enclosures is not
  circular. The present ζ₁ is worth −0.034 on the lowest W (`covq` 11.625240 without it, 11.591370 with it); what a
  better one gives is not measured.
- **K_rec^r per cell.** K_rec^r is a pointwise quantity, inf over υ of K_♯^υ formed at each point (8479, 8541), with the
  closed form 8486 in |T|⁻¹, λ_M⁻¹ and 𝔥; a cell enclosure of that form bounds the text's quantity and involves no
  choice. PORT-B takes one number for D^κ. Worth: the ratio of that number to the corner's value; not measured.

All three act through 𝔨_rec at the corner, which is 97 % K_rec^r C₁^Γ at the lowest W. There 𝔨_rec is 0.002531, C₁
0.001530 (−0.22 decades) and 𝔤₁C_S^h 0.001287 (−0.29), so at that cell no first-order lever can take W down by more
than about 0.22 before C₁ leads (0.29 for a lever that also lowers C₁), and another cell may take over sooner. That is
a ceiling, not an estimate.

## 9. Files
All under S/rwdec (S = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad).
code/ is a copy of W-DEC's .py files (md5-identical) and pb/, with W-DEC's large inputs linked, not copied.

| file | md5 | what |
|---|---|---|
| W-DEC.fixed.md | 4c82ff45 | the fixed copy of the report; every change marked [R-W-DEC …] |
| code_fix/wdproved.py | 2aa481d8 | W-DEC's wdproved.py (937f1dcb) with `rup(·, 2)` at 261 and 399–403 (M1); the other .py are links to W-DEC's |
| code_fix/wdself3.py | 805043e9 | new test of the ζ₁ rounding in `EntryW._u1`, exact arithmetic, with a round-to-nearest control |
| code/out/wdself3_orig.log | 224670c9 | wdself3 on W-DEC's code: FAIL (10,025 and 9,947 of 20,000) |
| code_fix/wdself3_fix.log | c82be9b1 | wdself3 on the fixed code: OK |
| code/out/wdself2.json | dfe6dc01 | wdself2 rerun on W-DEC's code: ALL OK |
| code_fix/out/wdself2_fix.log | 78e9c05d | wdself2 rerun on the fixed code: ALL OK |
| code/out/wdv_z0cbR.json | c850b566 | z0cbR final stage rerun on W-DEC's code (equal to W-DEC's) |
| code/out/z0cbR_rerun.log | b2a3f5fd | its log |
| code_fix/out/wdv_z0cbR.json | 2b7313aa | z0cbR final stage on the fixed code |
| code_fix/out/z0cbR_fix.log | aa8e0d40 | its log |
| scripts/altorder.py | 85bb28a5 | the node decomposition first order first, with W-DEC's wdnm.py imported unchanged |
| out/altorder_s1.json | 97ae6a16 | its result at (1, D_A) |
| out/altorder_s2.json | 62bd940d | its result at (2, D_A) |
| out/wdtargets.log | 3979dfae | wdtargets.py 11.591370 11.588716 rerun |
| NOTES.md | — | running notes (appended after this review was written) |
