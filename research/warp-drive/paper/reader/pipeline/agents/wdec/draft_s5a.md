### 5.1 The new choices, each behind a switch

Each switch's old setting is WPF's (PORT-B's), and with all of them old the copy reproduces WPF's W bit for bit (§1).

| switch | old (WPF / PORT-B) | new | what it is, and why the bound holds |
|---|---|---|---|
| QTOP, QLEV, QTOL, QMAX | 16, 3, 0, 8 | 32, 3, 0.002, 14 | the query: bisect the 32 highest query cells per level, at least 3 levels, and go on (up to 14) while the last two levels lowered log₁₀ W by 0.002 or more. Any set of query cells covering D^κ gives an upper bound (WPF's own loop, deeper). |
| O2 | off | `cov` (`covq`, `cov2`) | 𝔷′, 𝔯_♯, 𝔷₁^u, 𝔷₂^u enclosed on each cover cell by PORT-B's own order-2 theorem and code (supbb.py's ORDER 2: cells3 order-2 jets, order2.cell_bounds2, lf3.item4 at its equaliser, 𝔥 = 2·10⁻⁴), applied to the cover cell instead of read from the 2,240 cells of sup_s1_S_o2.npz; the value used is min(table, own). A source value reaches a cell only if the cell lies inside the source cell (`cov`), or the sources meeting it cover it in exact volume, all finite (`cov2`, the largest of them); a failed enclosure is +∞ and the table value stands. `covq` also encloses the query cells' own 𝔷₁^u, 𝔷₂^u, 𝔯_♯. Computed for the 9,817 cover cells with τ₁ ≥ u* − 0.15 (the rest keep the table). |
| ZETA0, YF | rule C, 0.01μ⁻² | ζ₀·rule C, 10⁻⁶μ⁻² | 𝔲₀ = ζ₀ 𝔲₀^C, ζ₀ the trilinear interpolant on the evaluator's node grid (24 × 37 × 15) with positive vertex values (2.43 to 7.32, median 2.95: the nodal optimum of the zeroth-order objective at t = 10⁻⁶ over rule C, clipped to [1/8, 8]), clamped outside the grid, saved before any constant is formed. On a cell, ζ₀ lies in [min, max] of the vertex values of the grid cells it meets (a trilinear interpolant is a convex combination of its vertex values); every term of PORT-B's zeroth-order integrand is u₀ or 1/u₀ times a nonnegative enclosed factor and nondecreasing in it, so the upper bound takes U(u₀^C X)·ζ_hi and U(X/u₀^C)/ζ_lo, outward-rounded. 𝔶₀^h = 10⁻⁶μ⁻² ∈ (0, μ⁻²]. |
| ZETA1 | PORT-B's s_u rule | ζ₁·that rule | the same construction for 𝔲₁ (vertex values 0.45 to 0.90, median 0.71: the nodal optimum of the n = 7 bracket, √(min(b_o, b_Π)/X), with the evaluator's letter-free parts); PORT-B's separate upper bounds of 𝔲₁ and 1/𝔲₁ become 𝔲₁^up ζ_hi and (1/𝔲₁)^up/ζ_lo. |
| SEL1 | the zeroth-order forms | `own` | a first-order form per piece of the face table, its own (lem:tl5-hfj-face (b): two families per face), chosen by a float scan among the candidates; any choice gives a valid table. |
| SEL0 | PORT-B's | `pi1` | the zeroth-order form per piece chosen on the third way's tables (If3/Ih3). |
| CANDS | 169 forms, step 0.5 | `fine` | PORT-B's 169 plus a grid of step 0.125 over the box of the forms in use, padded by 0.5 (2,374 on PORT-B's build, 1,850 on the ζ₀ build): the list the selections choose from. |
| COVER | own (64 × 32 × 8 grid, 12 refinement rounds) | a file's cells | the cells of the base build's cover, given to the build in place of its grid and refinement. The file's cells are the base build's cover cell for cell (selftest `cover`). This puts ζ₀'s build on the cells where the O2 values were computed. |
| ref_steps | none | k rounds | PORT-B's refine_ent (its refinement on the entry), one round per step, a query after each. |
| LEAF | WPF's (θ 0.6875, 𝔰₁ 1.16365·10⁻⁴) | `rc7cr` | RC7cr's rule-row leaf: 𝔵 0.17, 𝔰₁ 9.6907·10⁻⁵, 𝔵^ψ_q 0.00982948 (𝔥 = 2·10⁻⁴ is at or above both 𝔰₁). |

The ζ factors are admissible by lem:tl5-hfxi-choices (10296): fixed before the constants, continuous on D̄, multilinear on
finitely many closed cells with vertex values in range, one function for all faces and families of its steps (7710).
Their vertex values are FLOAT choices; only the enclosure has to be proved, and it is.
