
**Checks** (computed).
- **With every round-23 switch off and P-GRD21 off** (`chk`: G0w's headline settings, at G0w's optimum μ) the program
  reproduces G0w's headline **exactly in all eight cases**:
  - level 6: −27.544 / −25.312 / −36.473 / −31.904 (−27.5441 / −25.3125 / −36.4731 / −31.9036);
  - level 4: −20.749 / −19.566 / −27.812 / −24.632 (−20.7489 / −19.5655 / −27.8124 / −24.6323);
  and not only the targets. Against G0w's `_vH_w5` (`cmpall.py`, `cmpdiff.py`): at level 6 seed 1 D_A and level 4 seed 1
  and seed 2 D_A every numeric leaf the two records share is equal (2,536 / 3,107 / 3,107, largest difference 0); in the
  other five the only leaves that differ are the bests of the rule's route-(𝔰) and θ-indexed sub-keys, which in G0w's
  records come from the other μ of its grids (my runs hold one μ), and at level 4 seed 2 D\* also the face weights'
  candidate `TSW[1]`, which the program optimises at the middle μ of the run's grid (§G0x.6); no constant at any optimum
  moves. The record adds only my recorded quantities (`caps.c1new`, …) and nothing else.
- **The containment** (`cz`: all four changes switched on, `P23TH P23FREE P23SB P23REC`, with `G0X_CZ=1`: 𝔰₁ = 𝔰₁^v,
  𝔵^z in X^Θ, the old quasilinear factors) gives `chk`'s record again **in every numeric leaf, all eight cases, difference
  0** (2,556 / 2,556 / 2,574 / 2,574 at level 6, 3,147 / 3,147 / 3,165 / 3,165 at level 4; so G0w's headline again,
  exactly): with those three choices the constants of P-GRD23 are P-GRD22's, as def:tl5-hftheta-constants and the last
  claims of thm:tl5-hftheta4 and thm:tl5-hftheta say.
- **The old choice is admissible in the new definition** in all eight cases (the `cz` records, which carry the least
  factors): 𝔰₁^v ≤ min(𝔰_♭, c_\*κ_m/2, 𝔰_(θ,Θ)) with 𝔰_(θ,Θ) from the least factors, and 𝔵^z < 1 (0.07–0.16). The least
  factors are 3.90 (c₁) and 3.83–3.84 (c₂) times the old ones in every case, so 𝔰_(θ,Θ) is 3.83 times G0w's 𝔰_θ at a
  fixed ϑ₂ (+0.583 decade).
- **The containment as inequalities** (P-GRD23 87:165, 87:220: with 𝔰₁ = 𝔰₁^v each constant with index Θ is at most the
  one with index ψ it replaces). `cmpineq.py`, the constants of the runs with the round-23 switches on against `chk`'s at
  the points (μ, pair, x) the records share (for `B` and `D` 96: the six pairs with ϑ₁ = ϑ₂, whose keys do not move when
  the program rebalances ϑ₁ = ϑ₂c₂/c₁, times 16 x levels; for `A` 192): the three entries of 𝔰_\*'s θ-weighted supremum
  fall or stay, except for two rises, both the program's uniform bounds and not the theorem's constants:
  - **C_P⁰ by 0.0008 decade at level 6 in every run on the widened 𝔰_♭ grid**, the thresholds alone (`A`) included: the
    program's 𝔤₁ = 1 + 2 max 𝔰_♭ over the run's grid (`levelX.py` line 1118), and the widened level-6 grid reaches 10⁻³
    against G0w's 10⁻⁴ (log₁₀(1.002/1.0002) = 0.0008, deduced); at level 4 both grids reach 10⁻² and C_P⁰ does not rise;
  - **C₁ by 0.0002 and the entry by 0.0005, only with the least factors** (`D`, `B`; not `A`): the program puts one bound
    h on 𝔰₁ into 𝔨_♯(h), (1 − h)⁻¹ and 𝔨_tr for every row, HMAX = min(c_\*κ_m/2, the largest cap over the pairs)
    (`levelX.py` line 652), and the least factors raise it 3.8-fold (7.6 × 10⁻⁴ against 2.0 × 10⁻⁴ at level 6 seed 1 D_A,
    records `krr.HMAX`) whichever 𝔰₁ a row takes; with h the row's own 𝔰₁ the rise is nil at 𝔰₁ = 𝔰₁^v (deduced).
  Both are conservative; together they cost the new optimum at most about 0.001 decade (deduced), and they are why P-GRD22
  on the widened grids (`A`'s mode v) is G0w's headline less 0.001 at level 6 (§G0x.4). Every target rises.
