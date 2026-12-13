## 4. Each lever's effect on W, at both leaves

Every figure in this section is log10 W, PROVED in WPF's sense (§1; FLOAT inputs: the letters, couplings and ϖ′, the
evaluator's rates, the leaf's 𝔰₁, 𝔵, 𝔵^ψ, 𝔵^ψ_q), rounded up at the sixth decimal. Differences are of the unrounded
values. "First" is the first query on the base cover (24,921 cells), "REF 5" the query after five rounds of cover
refinement; both use W-DEC's query settings (QTOP 32, QLEV 3, QTOL 0.002, QMAX 14), so they compare one to one with
W-DEC's z0cbR (WPF's leaf: 𝔵 0.2, 𝔰₁ 1.16365·10⁻⁴, θ 0.6875) and z0cbrc (RC7cr's rule row: 𝔵 0.17, 𝔰₁ 9.6907·10⁻⁵,
θ 0.75). W-DEC's refinement stalls after REF 4; its REF figure is the stalled one.

### 4.1 One lever at a time, on W-DEC's setting

| lever alone | WPF's leaf: first | REF 5 | RC7cr's leaf: first | REF 5 |
|---|---|---|---|---|
| none (W-DEC's z0cbR, z0cbrc) | 11.612094 | 11.595850 | 11.609443 | 11.593190 |
| (a) first-order family, L per face (FAM1 L, L ∈ {0, ¼, ½, 1, 2, 4, 8, 16}, JF 4) | 11.446918 (−0.165176) | 11.422680 (−0.173170) | 11.443513 (−0.165930) | 11.419385 (−0.173805) |
| (b) ζ₁ from the order-2 enclosures | 11.642874 (+0.030780) | 11.623151 (+0.027300) | 11.639824 (+0.030381) | 11.621035 (+0.027845) |
| (c) K_rec^r per cover cell | 0 (already per query cell, §2.3) | 0 | 0 | 0 |
| (d) the row's own 𝔵^ψ, 𝔵^ψ_q (LEAF wpf_own, rc7cr_own; first query only) | 11.603154 (−0.008940) | not run | 11.603765 (−0.005679) | not run |

(a) is the lever that moves W: 0.17 decades at both leaves, all of it in 𝔨_rec and C₁ (at W, 𝔨_rec falls from 0.00264
to 0.00189 at the first query). The chosen L is 0 on 36 % of the fine pieces and 16 on 0.7 %; its shares are in NOTES.

(b) raises W at both leaves by 0.03 decades at the first query and 0.028 after refinement. The new ζ₁ is the pointwise
optimum of the n = 7 bracket with the O2 enclosures put in, but only 375 of the 12,150 nodes lie in an O2 source cell,
and on the O2 cells it is further from the cell optimum than W-DEC's ζ₁: a FLOAT diagnostic (wdzcell.py) puts the
uniform scale c* = (B/A)^(1/2) that would minimise A c + B/c + C on each cover cell at a median 0.926 (n = 7 bracket) and
0.838 (n = 1) for W-DEC's ζ₁ and 0.867 and 0.778 for the new one. Against no ζ₁ at all (W-DEC's z0cbn1, REF 11.629776) the
new one still gains 0.0066. So (b) as specified is not a lever here, and the cumulative path keeps W-DEC's ζ₁.

(c) has nothing to give (§2.3).

(d) alone lowers W by 0.008940 at WPF's leaf and 0.005679 at RC7cr's at the first query (74 and 73 CPU-s). Of that, the
factor (1 − 𝔵^ψ_q)⁻¹ gives 0.003319 and 0.002188 (𝔵^ψ_q from 0.011564 to 0.003981, and from 0.009829 to 0.004829); the
rest comes through 𝔵^ψ in the first-order brackets.
(d) on (a): the row's own R₂₂, R₂₂Q lower W by 0.011144 (first) and 0.011127 (REF 5) at WPF's leaf, where the list
maxima overstate the row's R₂₂ by a factor 1.95 and R₂₂Q by 2.91, and by 0.007013 and 0.007108 at RC7cr's, where R₂₂ is
overstated by 1.55 and R₂₂Q by 2.04 (the record keeps R₂₂Q at θ 0.75 only as the maximum over its three θ).

### 4.2 Cumulatively

| step | WPF's leaf | RC7cr's leaf |
|---|---|---|
| W-DEC's lowest (its `covq` query on the refined cover) | 11.591371 | 11.588717 |
| (a), REF 5 | 11.422680 | 11.419385 |
| + (b) (rejected: it raises W) | 11.455245 (+0.032565 on (a)) | not run (one-at-a-time effect as at WPF's leaf) |
| + (c) | no change | no change |
| + (d), REF 5 | 11.411553 | 11.412277 |
| + the deep query (QTOL 0.0005, QMAX 30: 21 levels, 4,600 cells) | 11.406815 | 11.407538 |
| + `covq` at the deep setting (4,554 cells) | **11.402181** | **11.402907** |
| total against W-DEC's lowest | **−0.189190** | **−0.185810** |
| over the record's own W (11.297089, 11.293769; FLOAT) | +0.105092 | +0.109138 |

(t, 𝔲₀) were not re-optimised after any lever because §2.4 proves it cannot pay: at both lowest W the lead is 𝔨_rec
(0.0016435 and 0.0016449 in the record's normalisation) over 𝔤₁C_S^h (0.0012789), and the C_S^h part of 𝔨_rec is at most
4.89·10⁻³ C_S^h ≤ 4.89·10⁻³ 𝔤₁C_S^h (𝔤₁ = 1.02), a share of 0.0038 of 𝔨_rec. So no choice of (t, 𝔲₀) can lower either W
by more than 0.00166 decades.

## 5. What remains above the floors

| | WPF's leaf | RC7cr's leaf |
|---|---|---|
| lowest W (PROVED, FLOAT inputs named) | 11.402181 | 11.402907 |
| point floor after REF (max of the proved code at 950 points of the top query cells; FLOAT as a floor) | 11.358767 (W − 0.043414) | 11.359495 (W − 0.043411) |
| node floor after REF (the 12,150 evaluator nodes inside D^κ; FLOAT as a floor) | 11.328491 (W − 0.073690) | 11.329172 (W − 0.073734) |
| W-DEC's node floor (its setting) | 11.538899 | 11.536153 |

(a) and (d) lower the node floor itself (by 0.210 and 0.207 decades), so the lowest W now sits 0.137 and 0.133 decades
below W-DEC's node floors and 0.0737 above its own. Of that 0.0737, 0.0303 lies between the nodes and the best points
found in the top cells (the maximum between the nodes, FLOAT) and 0.0434 is the query's cell part (the width of the
enclosures over the 4,554 query cells at depth 21, FLOAT as a split). At the lowest W the zeroth-order term 𝔤₁C_S^h is 0.109 decades below 𝔨_rec, so first-order levers
alone can lower W by at most 0.109 decades at that cell before the zeroth order leads.
