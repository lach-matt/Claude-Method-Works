## WP-G1's R₀ bands (the coordinator's added question)

The question, sent during the review: WP-G1 (notes/reports/WP-G1.md, md5 0dc97a23, §3) finds G's row constant R₀ about 600
times its stub value on p1A's level-0 store, all of it in v ∈ [1.74, 1.87] and [2.13, 2.26], u from −4.6 to −2.0, x pieces
in [−0.25, 0.125]. Are those the hot cells 'thr' refines, or their neighbours, and must the rule at DONE.json test R₀ (or
η₀^♯) after refinement?

**Where the bands are.** WP-G1's twelve top rectangles (S/wpg1/out/diag_store.json, 3f4896ac) are cells of the stub's
grid, with v edges 1.73953–1.86927 and 2.13073–2.26047. The level-0 σ rows are 0.17083 wide in v (cen.npz):

| element side | σ row | v | hot |
|---|---|---|---|
| (x,1) | 7 | [1.69583, 1.86667] | no |
| (x,1) | 8 | [1.86667, 2.03750] | yes (all 160 cells) |
| (x,2) | 0 | [1.96250, 2.13333] | yes |
| (x,2) | 1 | [2.13333, 2.30417] | no |

So each band rectangle lies across the boundary between a hot row and its neighbour: 0.127 of its 0.130 in v is in the
neighbour row (σ row 7 of (x,1), σ row 1 of (x,2)), and a sliver of 0.0026 is in the hot row. The stub row between
them, [1.86927, 2.13073], holds the whole blend strip; there the stub's own values are large too, so the store-over-stub
ratio stays small.

**What G takes on such a rectangle.** WP-PROV2's store provider, which G uses (S/wpg1/code/vendor/prov/storeprov.py,
enclose_parts), gives each (rectangle, x piece) "the max (upper) … over the kept leaves meeting the piece". A leaf meets the
rectangle if it overlaps it at all, so the sliver brings the hot cell in, and its letters set the value.

**Measured (g1/band.py on K3-DEC's census.npz 0941c0d5, which carries each cell's u, v and letters; g1/band.json).** Each of
the twelve rectangles meets exactly two kinds of level-0 cell: neighbour-row cells (k3 1,569–5,627, 0.41–1.48 L) over
0.127 of its height, and hot cells (k3 3.6·10⁵–1.25·10⁷) over the 0.0026 sliver. The hot cell's letters stand above the
neighbour's by about 1.5 decades per order, the pattern WP-G1 reports:

| letter | hot over neighbour (decades) | WP-G1's store over stub, same rectangle | rest: neighbour over stub |
|---|---|---|---|
| L3 (Lk3) | 4.34–4.78 | 5.51–6.10 | 0.93–1.36 |
| LR3 | 4.31–4.83 | 5.20–5.77 | 0.7–1.0 |
| L2 (Lk2) | 2.86–3.43 | 3.72–4.25 | 0.7–0.9 |
| L1 (Lk1) | 1.37–1.91 | 2.11–2.62 | 0.60–0.84 |
| LR0 | 0.19–0.50 | 0.31–0.68 | 0.1–0.2 |

So most of the excess (60–80 % of it in decades, more at the higher orders) is the hot cell brought in by the sliver; the rest is the neighbour cells'
own level-0 enclosures. The elements are (2,1) (x ≤ 0, u −3.8 to −2.0) and (1,2) (x ≥ 0, u −7.1 to −4.2). WP-G1's copy
holds chunks c0–c68 only, so (2,2) and the end of (2,1)'s x ≥ 0 side fell back to the stub there; the complete level 0
adds (2,2)'s band, whose neighbour row holds the cover's largest non-hot k3 (8,246.57).

**What 'thr' does to them.** 'thr' refines every hot cell (k3 ≥ 21,332.03). After the first refine, the leaves that meet
the slivers are the hot cells' σ-halves away from the strip ((x,1): v [1.86667, 1.95208]; (x,2): [2.04792, 2.13333]), and
at each later level smaller boxes still. Their letters are min(own enclosure, parent's) (wpd.py cmd_work l.567–570), so they
can only fall. Whether they fall to the neighbour rows' size is not known until level 1 is written (about 07:30–08:00 UTC,
estimated); WP-G1 leaves it open too (§7 item 4, §8 item 5). The neighbour rows themselves are never refined by 'thr'
(their largest k3 is 8,246.57).

**Where R₀ and R_ρ enter the decision.** In the evaluator (levelM_pf7c.py 265be42a l.2765–2767),
η₀^♯ = min(𝔰₁/2, (r/2)/(R₀ + r_M0), 𝔰₁/e^les) and ϱ = min(rt1, rt2, rt3) with rt2 = log((r/2)/(R_ρ + r_Mρ)), over the
budget r. So R_ρ is a term of ϱ_t itself, and R₀ sets η₀^♯ wherever its middle term binds. On my B run the rule's best point
has its ϱ set by rt2 and its η₀^♯ by the middle term, with R₀ ≈ 2.27·10¹⁴, the record's value (levelV RB, "rule"). WP-G1's
store values come from the same letters (Φ, and with it R_ρ = C_(∞,ϱ)Φ, grow by the same 694 times as R₀ = C_(∞,0)Φ).

@@RBG@@

**Answer.** @@ANSWER@@
