### 5.2 Selftests, each with a negative control

`wdself2.py` (all tests: CPU 30 s, 396 MB; the O2-cover pair 5.4 s; `cover` 67 s, 304 MB; all OK):

| test | checks | result | negative control |
|---|---|---|---|
| zeta_range | Zeta.range against the interpolant at random points of random boxes | 0 violations | the range of the box shifted by its own width: 1,621 violations |
| zeta_boxes | Zeta.range on 3,000 chart boxes of PORT-B's cover, mapped to (u, v) | 0 violations at 18,000 points | a neighbouring cell's range: 950 |
| zeta0_cells | the patched cell bounds: ζ₀ off is PORT-B's function object; ζ₀ = 1 is within 6.7·10⁻¹⁶ of If3, Ih3 and never below; with a strongly varying ζ₀ the cell bounds dominate the float integrand at u₀ = ζ₀(p)u₀^C(p) | 0 violations at 720 points of 120 cells | the range swapped (ζ_lo on u₀, ζ_hi on 1/u₀): 1,440 |
| o2_cells | wdo2cov's per-cell enclosures of 𝔷′, 𝔯_♯, 𝔷₁^u, 𝔷₂^u dominate the same code's thin enclosures at random points | 0 violations at 96 points of 24 cells | one octant's enclosure against the whole cell: 12 (𝔷′), 16 (𝔷₂^u) |
| o2_contain | a value reaches exactly the boxes inside its source | exact | an overlapping, not contained box: +∞ |
| o2_cover | `cov2`: the largest over covering sources | synthetic max right; exact on the 9,817 sources; equal to o2_contain there; the 8 halves of 64 sources take the parent's value | half outside the sources, or a source with +∞: +∞; boxes widened past the cover: +∞ |
| cover | the COVER file's cells are the base build's cover cell for cell, and meet pairwise in zero volume | 24,921 cells identical; overlap volume 0 | one duplicated cell: overlap > 0; one dropped cell: not identical |

Regressions: every switch old reproduces WPF bit for bit, from a fresh build and from the cache; the node pass
(`nodes`) on WPF's setting gives 11.683421 at node (23, 24, 14), equal to wdnm's independent P at the nodes; `defrc`
reruns WPF's setting at RC7cr's leaf (11.925994).

### 5.3 The lowest proved W at (1, D_A)

| leaf | setting | W | over its record | against WPF's setting at that leaf |
|---|---|---|---|---|
| WPF's (θ 0.6875, 𝔰₁ 1.16365·10⁻⁴) | every new choice on the base cover, 4 rounds of refinement, `covq` | **11.591370** | **+0.294281** (record 11.297089) | −0.337128 (11.928498) |
| RC7cr's rule row (𝔵 0.17, 𝔰₁ 9.6907·10⁻⁵) | the same | **11.588716** | **+0.294947** (RC7cr's record 11.293769) | −0.337278 (11.925994) |

Both are proved upper bounds: every factor is an outward-rounded enclosure over its cell, every choice is admissible
(§3, §5.1), and the query's cells cover D^κ. The floors beside them (FLOAT as floors): point floor 11.594024 and
11.591274 on the refined covers before `covq`; node floor 11.538899 and 11.536153. The lead at W is 𝔨_rec at the
corner (0.002531 and 0.002520 in the record's normalisation, 97 % K_rec^r C₁^Γ); 𝔤₁C_S^h is 0.00129 and C_S^f 0.00097.

Of WPF's +0.631409 the new choices take back 0.337128, and what is left over the record (+0.294281) is, by §2: the
record's out-of-domain node and the text's weight (−0.109 + 0.090 = −0.019 net), the part of PORT-B's first-order
choices the new ones do not reach (the first-order family's forms and L, §7), and the maximum between the nodes.

### 5.4 Costs

| item | CPU-s | wall s | peak memory |
|---|---|---|---|
| the evaluator at (1, D_A) with the dump (the ζ vertex values need its nodes) | 119 | 695 | 1,043 MB |
| base build (PORT-B's cover, 24,921 cells) with the node pass | 248 | 1,456 | 623 MB |
| O2 on the 9,817 cover cells with τ₁ ≥ u* − 0.15 (0.085 CPU-s a cell) | 837 | 4,571 | 262 MB |
| the ζ files | 5 | 27 | 420 MB |
| the COVER build with ζ₀ and the first query (z0cb) | 356 | 1,072 | 765 MB |
| the lowest W at one leaf from the cached build: forms (SEL0, SEL1) ~260, query 4, points, 7 refinement rounds + queries ~210, `covq` ~315 | 691 (WPF's leaf), 673 (RC7cr's) | 2,068, 1,457 | 767, 792 MB |
| selftests | 103 | | 396 MB |

From nothing, one leaf costs about 2,250 CPU-s (the O2 step is 37 % of it), a second leaf 673 more; peak memory
1,043 MB (the evaluator), 792 MB in the proved runs. The whole cover with O2 on every one of its 24,921 cells would
take about 2,100 CPU-s for the O2 step instead of 837, and the refined cover (35,760 cells) about 3,000; neither
changes W, which the query already bounds over all of D^κ.

### 5.5 What the lowest W does to the targets (FLOAT; the evaluator's rates)

By WPH's relation (0.6314 decades of W cost 0.618 of each target, ×0.979; WPH.md 704–716), with every other input the
evaluator's, the letters the stub's, and the **evaluator's rates**. WPH's two ε_*-rows also fit a one-for-one fall
with an offset (slack 0.0133 − Δ in ϱ_t, 0.0136 − Δ in f); the two readings differ by ≤ 0.007 here, and the second is
given in brackets.

| | record | WPF's proved W | lowest proved W |
|---|---|---|---|
| W at WPF's leaf (Δ over the record) | 11.297089 (0) | 11.928498 (+0.6314) | 11.591370 (+0.2943) |
| (1, D_A) pins ϱ_t / f | −20.47 / −20.62 | −21.09 / −21.24 | **−20.76 / −20.91** |
| printed pins missed by | met (+0.002) | 0.618 | **0.288 [0.281]** |
| element (2,1) margin | 1.26 | 0.64 | **0.97 [0.98]** |
| — after R-PHI-C's 0.27 | 0.99 | 0.37 | **0.70 [0.71]** |
| — with WPE's depth-2 rate cost (ϱ −0.320), added | 0.94 | 0.32 | **0.65 [0.66]** |
| — with both | 0.67 | 0.05 | **0.38 [0.39]** |
| W at RC7cr's leaf (Δ over RC7cr's record) | 11.293769 (0) | 11.925994 (+0.6322) | 11.588716 (+0.2949) |
| RC7cr rule-row margin on ϱ (PREFLIGHT) | 0.78 | 0.16 | **0.49 [0.50]** |
| — after the 0.27 allowance | 0.51 | −0.11 | **0.22 [0.23]** |

WPE's cost is added as a separate shift (not measured jointly with W), and its depth-2 rule also raises (1, D_A)'s 𝔵 from
0.2 to 0.25 (𝔰₁ 1.45·10⁻⁴, WPE.md 568), a leaf where W was not measured here (𝔥 = 2·10⁻⁴ still covers it).
