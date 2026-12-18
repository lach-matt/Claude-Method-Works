
**Checks** (computed).
- **With both P-GRD22 changes off and P-GRD21 off** (`chk`: G0v's headline settings, one family per face for each order of
  step, L per face from {0, 0.3, 1, 2, 3, 5, 10, 30}, the face density, 𝔫 by the rule w = ½, on G0v's three-value μ grids)
  the program reproduces G0v's headline **exactly in all eight cases**:
  - level 6: −28.006 / −25.762 / −36.850 / −32.345;
  - level 4: −20.963 / −19.744 / −28.164 / −25.009;
  and not only the targets: every numeric leaf of the record that G0v's record also holds (6,185 at level 6, 5,991 at level
  4: the rule keys, the leads of 𝔰_\*, the one family's records, C_S^f, C_S^h, the caps, 𝔫, 𝔲₀, 𝔲₁, …) equals G0v's
  `_vFKC_w5`, largest difference 0 (`cmpall.py`). The record adds only P-GRD21's diagnostics `p21` and P-GRD22's `p22`.
- **The containment** (`cz`: both changes switched on, `P22NL=1 P22T3=1`, with 𝔵^z in place of 𝔵^ψ and 𝔵^ψ_q, `G0W_XZ=1`)
  gives G0v's record again in every numeric leaf, all eight cases, difference 0: with 𝔵^z the new constants are exactly
  those with index j (the last claims of thm:tl5-hfpsi4 and thm:tl5-hfpsi).
- **The containment as inequalities** (`cmpineq.py`, the headline against `chk`): at every (μ, pair, x) of the records the
  three entries of 𝔰_\*'s θ-weighted supremum (C_P⁰, C₁, the entry) do not rise in any of the eight cases (576 points each), with one exception, at level 6 seed 1 D\*: C₁ by +0.0008 decade at
  one point (and, with the zeroth-order forms constant, the entry by +0.00002), which is 𝔲₁ re-formed on the new 𝔩 (G0u's rule, which minimises the family's bracket, not
  the one word's): at the same 𝔲₁ the constants are nondecreasing in the numerators; the targets rise in every case.
- **The writer's program is reproduced**: `levelZ_rebuilt.py` = `p22n/levelZ.py` byte for byte, and my `Z3` (both changes,
  the zeroth-order forms constant) gives the writer's `_vZ3_w5` records (§G0w.5).
