## WP-G1's R₀ bands and R-WP-G1's answer (the coordinator's two added questions)

The questions, sent during the review. First: WP-G1 (notes/reports/WP-G1.md, §3; md5 0dc97a23 when asked, d8a1c514 now,
since it carries R-WP-G1's corrections) finds G's row constant R₀ about 600 times its stub value on p1A's level-0 store,
all of it in v ∈ [1.74, 1.87] and [2.13, 2.26], u from −4.6 to −2.0, x pieces in [−0.25, 0.125]. Are those the hot cells
'thr' refines, or their neighbours, and must the rule at DONE.json test R₀ (or η₀^♯) after refinement? Second: do I agree
with R-WP-G1's answer (S/reader/reviews/R-WP-G1.md, 68563fab, §3 item 4 and §4), and should the rule carry an R₀/η₀^♯ test,
with what threshold?

**Where the bands are.** WP-G1's twelve top rectangles (S/wpg1/out/diag_store.json, 3f4896ac) are cells of the stub's
grid, with v edges 1.73953–1.86927 and 2.13073–2.26047. The level-0 σ rows are 0.17083 wide in v (cen.npz):

| element side | σ row | v | hot |
|---|---|---|---|
| (x,1) | 7 | [1.69583, 1.86667] | no |
| (x,1) | 8 | [1.86667, 2.03750] | yes (every cell) |
| (x,2) | 0 | [1.96250, 2.13333] | yes (every cell) |
| (x,2) | 1 | [2.13333, 2.30417] | no |

So each band rectangle lies across the boundary between a hot row and its neighbour: 0.127 of its 0.130 in v is in the
neighbour row (σ row 7 of (x,1), σ row 1 of (x,2)), and a sliver of 0.0026 is in the hot row. The blend strip itself is
[c − d, c + d] = [1.9625, 2.0375] (prodbg.py: c = 2, d = 3/80; the blend χ is a function of (v − (c − d))/(2d)), and
the hot rows are hot because each holds it whole in one σ-half. 1.8769 and 2.1231 are the edges of the two elements'
chart boxes (prodbg's VLAY), not of the strip.

**What G takes on such a rectangle.** WP-PROV2's store provider, which G uses (S/wpg1/code/vendor/prov/storeprov.py,
enclose_parts), gives each (rectangle, x piece) "the max (upper) … over the kept leaves meeting the piece". A leaf meets
the rectangle if it overlaps it at all, so the sliver brings the hot cell in, and its letters set the value.

**Measured (g1/band.py on K3-DEC's census.npz 0941c0d5, which carries each cell's u, v and letters; g1/band.json
f239aab1).** Each of the twelve rectangles meets exactly two kinds of level-0 cell: neighbour-row cells (k3 1,569–5,627,
0.41–1.48 L) over 0.127 of its height, and hot cells (k3 3.6·10⁵–1.25·10⁷) over the 0.0026 sliver:

| letter | hot over neighbour (decades) | WP-G1's store over stub, same rectangle | rest: neighbour over stub |
|---|---|---|---|
| L3 (Lk3) | 4.34–4.78 | 5.51–6.10 | 0.93–1.36 |
| LR3 | 4.31–4.83 | 5.20–5.77 | 0.7–1.0 |
| L2 (Lk2) | 2.86–3.43 | 3.72–4.25 | 0.7–0.9 |
| L1 (Lk1) | 1.37–1.91 | 2.11–2.62 | 0.60–0.84 |
| LR0 | 0.19–0.50 | 0.31–0.68 | 0.1–0.2 |

So most of the excess (60–80 % of it in decades, more at the higher orders) is the hot cell brought in by the sliver; the
rest is the neighbour cells' own level-0 enclosures, which no 'thr' refine touches (their largest k3 is 8,246.57, at
(2,2)). The rectangles are in (2,1) (x ≤ 0, u −3.8 to −2.0) and (1,2) (x ≥ 0, u −7.1 to −4.2). WP-G1's copy held c0–c68
only, so (2,2) and the end of (2,1)'s x ≥ 0 side fell back to the stub there. Why G's cells inside [1.86927, 2.13073],
which hold the strip, show no growth is not measured; a likely reason is that the stub's own letters are largest there,
so the ratio stays small.

**What 'thr' does to them.** 'thr' refines every hot leaf, bisecting it in t, σ and x (wpd.py bisect, l.146–157). At
level 1 the children that meet the slivers are the σ-halves away from the strip, (x,1) v [1.86667, 1.95208] and (x,2)
v [2.04792, 2.13333]: 0.0104 from the strip, holding no strip point. Their letters are min(own enclosure, parent's) (wpd.py
cmd_work l.567–570), so they can only fall, and they are hot again only if their own k3 is. So R-WP-G1's model B ("the
leaves G's hot cells meet no longer contain strip points") holds from the first refine, not from level 5 as R-WP-G1
estimates from the chart-box edges. @@LEV1@@

**Where R₀ and R_ρ enter the decision.** In the evaluator (levelM_pf7c.py 265be42a l.2765–2767),
η₀^♯ = min(𝔰₁/2, (r/2)/(R₀ + r_M0), 𝔰₁/e^les) and ϱ = min(rt1, rt2, rt3) with rt2 = log((r/2)/(R_ρ + r_Mρ)), over the
budget r. R_ρ is a term of ϱ_t itself; R₀ sets η₀^♯ where the middle term binds. The evaluator's R_ρ and R₀ are its own
tables (e['Rrho'], e['R0'], l.2706), which match the case file (1DA_form_cr1.json at θ 0.6875: R_rho 1.65172e15, R_0
2.35164e14; the rule's best record on my B run has R₀ ≈ 2.27e14). On that run the rule's best point has ϱ set by rt2
(by = 1) and η₀^♯ by the middle term, log₁₀ η₀^♯ = −17.66 at r = 0.001.

**Measured: R_ρ and R₀ scaled alone (run RBG).** S/rk3dec/code_fix/levelM_pf7c_rrow.py (8c6918a6) is the evaluator with
two factors, PF_RRHO and PF_RR0, applied to R_ρ and R₀ and to nothing else. On the B line (θ 0.6875, split 0.8, K₃
21,380.24) with both at 694, WP-G1's store-over-stub ratio of Φ (eval/levelV_s1_4_-2.0_vq_dDK_RBG.json ceb0af9a,
eval/xm_RB_RBG.txt 32b039bf):

- f is unchanged at all twelve x;
- ϱ_t falls by 2.77 decades at x 0.005, 2.74 at 0.2, 2.72 at 0.3 and 2.62 at 0.95, against log₁₀ 694 = 2.84;
- the rule's best point moves to r = 0.003, still with rt2 binding, and log₁₀ η₀^♯ falls from −17.66 to −20.03 (2.84 less
  log₁₀ 3, the larger r).

The evaluator's r list is {0.001, 0.003} (runR.sh, RB=0.001,0.003, the case row's r), so it cannot move r further; a
larger budget r would change the case row and was not run. So, as measured and as rt2's form gives (if R_ρ enters ϱ only
through rt2 and R₀ only through η₀^♯, as at l.2765–2767; I did not trace every use), **ϱ_t(q_ρ) ≥ ϱ_t(1) − log₁₀ q_ρ**:
the K₃-independent part of the margin falls by up to log₁₀ q_ρ, and K₃ does not change that.

**Which R_ρ the chain uses.** WP-G1 §4 item 4: `rowc.py hconv` writes G's R_ρ and R₀ into a copy of the case file, and
R-WP-G1 §5 runs H on that copy. So the ratio that counts is G's value against the case file's, not G's store against G's
stub. G's looseness on the stub is part of it (WP-G1 §3, all FLOAT):

| R_ρ, R₀ from G | q_ρ = R_ρ/1.65172e15 | q₀ = R₀/2.35164e14 | η₀^♯ middle term, r 0.001 |
|---|---|---|---|
| case file (H unchanged) | 1 | 1 | 2.13e-18 |
| stub, per cell | 3.54 (0.55 decade) | 4.68 | 4.54e-19 |
| stub, factored (what rowc carries) | 13.7 (1.14) | 7.87 | 2.70e-19 |
| level-0 store, factored (69 chunks) | 9,530 (3.98) | 5,467 | 3.89e-22 |
| level-0 store, per cell (69 chunks) | not run | 2,791 | 7.62e-22 |

**Answer.**

*The bands.* They are not the hot cells but the stub cells that straddle the hot rows' outer edges: 0.127 of each
rectangle's height is neighbour row, and the hot cell enters through a 0.0026 sliver because the store provider takes the
max over every leaf the piece meets. 'thr' refines the hot cells, so it removes the larger part (60–80 % in decades) at
its first refine, if the σ-halves' own enclosures fall as their geometry says they should. It leaves the neighbour rows'
own excess (0.9–1.4 decades at order 3, 0.6–0.8 at order 1, 0.1–0.2 at LR0) and G's own looseness on the stub. How much
of R₀'s 2.78–2.84 decades that leaves is not measured; scaling the residual letters as the total does gives very roughly
3–8 times G's stub (estimated). A would also refine the neighbour-row cells above 1.08 L (the band neighbours reach
k3 5,627, and (2,2)'s 8,247), so it would cut part of that residual too; by how much is not measured either.

*Where I agree with R-WP-G1.*
- The hot letters sit on the blend-strip σ rows, the same leaves as K3-DEC's hot leaves, and G meets them along a sliver
  of about 0.0026; 'thr' refines exactly those leaves. Measured here the same way (band.json). The count is 272 at the
  2,384 cells of K3-DEC §2 and 320 at complete level 0, not 288 (M1).
- η₀^♯'s middle term binds (on my B run as on the case row), and G's 4.7 times on the stub stays whatever the store does.
- A tighter K₃ tolerance is not the targeted remedy; the remedies are a named refinement driven by b₀ₒ (WP-PROV2 step 4)
  or a sharper G.

*Where I do not.*
- The strip edges are not 1.8769 and 2.1231 but 1.9625 and 2.0375. So model B's condition holds at level 1, not level 5;
  the leaves along the slivers stop being refined there. Model A's five levels of contraction do not apply to them.
- Model B's floor, "G's stub level", leaves out the neighbour rows' own excess, which I measure at 0.6–1.4 decades on
  the letters that drive R₀.
- Aligning G's cell edges at v 1.8667 and 2.1334 would only isolate a hot level-0 leaf in one thin G cell, which still
  takes its max. It helps only if G's integral weights a cell by its measure, and after 'thr' the leaves there are no
  longer the hot ones anyway.
- The test belongs on R_ρ first, not R₀, and its threshold is not "10 times the stub". R_ρ enters ϱ_t, the quantity the
  rule's margin is made of: at 694 times, ϱ_t fell 2.6–2.8 decades, beyond any margin B or A has. R₀ enters only η₀^♯,
  whose binding term does not depend on K₃, so it cannot decide between B and A; it matters only to η₀ ≤ η₀^♯
  (lem:appc-data), where S-DATA puts η₀ near 10⁻³¹ (estimated), 9 decades below η₀^♯ even on the level-0 store.

*Should the rule carry the test, and its threshold.* Yes, and on R_ρ as well as R₀. With q_ρ and q₀ G's values on a copy
of the store at DONE over the case file's, in the form H will take:

1. Item 1 reads ϱ_t with R_ρ times q_ρ. Without a rerun it holds if log₁₀ q_ρ ≤ m₁ − 0.5, m₁ being item 1's margin at
   q_ρ = 1. On the present inputs (F 2.3024, S 0.86, M 0.89): **q_ρ ≤ 2.1 at the front maximum and ≤ 1.4 at the floor
   −0.10 row under B; under A (M 0.17) ≤ 11 and ≤ 7.4.** A lower M from the H run multiplies each bound by 10^(0.89 − M).
   Past the bound, rerun the evaluator with q_ρ and q₀ (scrG.sh), which may recover up to 0.08 of log₁₀ q_ρ.
2. Item 2a: log₁₀ η₀^♯(q₀) ≥ log₁₀ η₀ + 0.5, with η₀ lem:appc-data's enclosure (S-DATA's estimate until it is computed),
   and η₀^♯(q₀) ≥ η₀^♯(1)/q₀. On S-DATA's estimate it holds for q₀ up to about 10¹³; it is a check, not a B/A criterion.

On G's present figures this matters before any store excess. G's stub alone gives q_ρ 3.54 per cell and 13.7 factored.
Per cell, B keeps the floor row only if the H run brings M to 0.49 or less (the front maximum, 0.67 or less), and A keeps
both rows. Factored, B never keeps the floor row, and A keeps it at no M either (0.40 at M = 0): the rule's exit applies
(change the row, or refine F and G). Add a residual of 3–8 times after 'thr' (q_ρ 11–28 per cell) and the floor row
passes for neither option unless the H run brings M to about 0, where B and A meet (bound 11). So the H run's M and
the choice between G's per-cell and factored R_ρ are now decisions that precede the K₃ decision, and both belong before
DONE. These figures are estimated: the stub values are FLOAT, the residual is not
measured, and the rule's margins rest on B₃'s estimate.
