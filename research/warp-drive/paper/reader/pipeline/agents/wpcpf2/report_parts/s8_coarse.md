## 8. Coarse levels (R-WP-CPF m9)

### 8.1 What WPE reads at a leaf

WPE §6 (WPE.md l.611–627) reads, per cell of its cover of D^κ and per leaf piece in x, the **upper ends** of `F_m_k`
(m = 0..3, k ∈ {+, −, ∥, 0}: 16 names) or of `FD_m`, `FY_m` (8), through WP-D's provider. The provider encloses the
supremum over the cell times the piece by taking the largest value over the store's cells that meet them. In wpd.py
those are the cover's leaves: `k3at` takes `~marks[lev]`, the cells with no children in any later plan
(`refined_marks`, wpd.py l.641–652, l.853–884), and `verify` sums over the same set.

These values enter 𝔐̄_ℓ through eq:tl5-hfxi-recursion with nonnegative coefficients (C(j, m + 1) ≥ 1) times
√c Ω̂³ μ^(j − j′). So every one must be finite: a single +∞ makes 𝔐̄_ℓ infinite on that cell and the cell fails. How
large they are matters only at m = 0: WPE §5.3 measured that scaling all m ≥ 1 inputs by 3 moves λ_max by less than
0.001. In short, **at a leaf WPE needs all 16 (or 8) finite, and tight only at m = 0.**

### 8.2 The per-cell minimum with the coupling bound

lem:tl5-hfxi-couplings (c) (87:10098–10103) bounds ℱ_(m,±) ≤ 2^(−1/2) ℱ^D_m, ℱ_(m,∥) ≤ ℱ^D_m and ℱ_(m,0) ≤ ℱ^Y_m, and
the lemma allows "any numbers at least as large". `F_m_k` and the coupling bound are therefore two upper bounds of the
same number on the same cell, and WPE may take their minimum per cell. It buys nothing here, for two reasons:
- **the minimum is `F_m_k` everywhere measured.** WP-CPF's n4 measured `F_m_k` over the coupling bound at 0.115–0.80.
  On the two production cells of §3.2 the ratios are (computed, from res/prod_m3_b1.json):
  - F_0_p/(2^(−1/2) FD_0): 0.206 and 0.174;
  - F_0_m/(2^(−1/2) FD_0): 0.633 and 0.673;
  - F_0_par/FD_0: 0.662 and 0.682;
  - F_3_p/(2^(−1/2) FD_3): 0.395 and 0.389;
  - F_3_par/FD_3: 0.643 and 0.663;
- **it cannot repair a +∞.** FD_m and FY_m come from the same computation as F_m_k (FY_m is F_m_0, and FD_m is the norm
  of the D-column family of the same words). Where the module writes +∞ for an m it did not compute, FD_m and FY_m are
  +∞ too. No other source in the store gives a finite m ≥ 1 bound.

So **a level-0 leaf with +∞ at m ≥ 1 does not serve**, and neither does any leaf. +∞ is acceptable only on cells that
no reader reads: the interior cells.

### 8.3 What an interior cell's value buys a child through the meet

A child's value is min(Q_raw, Q_parent). The parent's value helps only where the parent's enclosure, over a box eight
times larger, is smaller than the child's own. Measured:

- **Production background, near v = ½** (`scripts/meetprod.py`, `res/meetprod_m1.json`, 153.5 CPU-s; computed). A
  chain from the level-0 cell of tB2b's element (2, 1) holding (t, σ, x) = (0.7442, −0.999, −0.048) down to level 4,
  each level's 8 children of the chain cell computed at m ≤ 1 (batch 1), and per child and quantity the ratio of the
  child's own upper end to its parent's. The largest over the 8 children:

  | level of the children | ℱ_(0,0) | ℱ_(0,−) | ℱ_(0,∥) | ℱ^D_0 | ℱ_(0,+) | ℱ_(1,0) | ℱ_(1,−) | ℱ^D_1 |
  |---|---|---|---|---|---|---|---|---|
  | 1 | 0.136 | 0.374 | 0.235 | 0.244 | 0.059 | 0.077 | 0.249 | 0.137 |
  | 2 | 0.528 | 0.849 | 0.636 | 0.649 | 0.090 | 0.323 | 0.904 | 0.549 |
  | 3 | 0.898 | 0.965 | 0.910 | 0.926 | 0.145 | 0.894 | 0.984 | 0.916 |
  | 4 | 0.966 | 0.991 | 0.953 | 0.976 | 0.241 | 0.993 | 0.996 | 0.970 |

  The parent never binds: 0 of 320 comparisons have a ratio above 1. The ratio rises towards 1 with the level, so at
  level 5 a parent may bind somewhere, but by at most the last few per cent, which is the m ≥ 1 margin WPE does not need
  (§8.1). A split child is tighter than its own unsplit upper end, so the meet buys it even less.
- **Provisional, s1x** (`scripts/meetstat.py`, `res/meetstat_s1x.json`; computed): the 8 level-1 children of cell 936
  against their parent in WP-CPF's frozen sidecars. Under `cpf` (m ≤ 2 everywhere) the child's own upper end over the
  parent's is at most 0.663 (median 0.181); the parent binds in 0 of 144 pairs. Under `cpf0` (FINE 0) the children's
  m = 1 values were left +∞ and all 48 m = 1 pairs take the parent's value, which is what FINE did by design and what
  R-WP-CPF found 5 to 112 times too large.

So an interior cell's value buys a child nothing measurable through the meet at any m.

### 8.4 What was built

The meet buys nothing measurable at m ≥ 1, and WPE reads only leaves. So the module takes **WPCPF_IMAX**, the largest m
computed on an interior cell:
- `IMAX = MMAX` is cpfmod's behaviour: every cell in full;
- `IMAX = 0` is the COARSE form, with m = 0 kept on interior cells for the meet;
- `IMAX = −1` is leaves only.

Above IMAX an interior cell's Q_raw is +∞, so its Q is its parent's Q, or +∞ on level 0. A child's Q is then its own
Q_raw, which is finite on a leaf. `cpfcheck2.py` accepts +∞ only on a cell flagged interior that is a parent in the
level plans, and only for m > IMAX. It refuses +∞ anywhere on a leaf.

A cell's class is read from the level plans when its chunk is processed, and a cell is interior only if the plans
already give it children. So the module saves the interior cost only for levels that exist when addq runs. On p1A that
means running it after the last refinement pass (§7). Run earlier, every cell is a leaf and is computed in full, which
is valid but costs what cpfmod costs.

**The saving.** Every refined cell has 8 children, so the interior cells are (N − 2,880)/8 of the N cells, at most an
eighth of all cells beyond level 0. The saving is therefore at most about 12 % of the cells.
- Leaves only saves those cells' whole cost. If p1A refines every level-0 cell at least once, the 2,880 level-0 cells
  are all interior, and leaves only saves their 2,880 × 45.5 = 131,000 CPU-s, about 36 CPU-h at m ≤ 3 (§7; it was
  124 CPU-h under cpfmod).
- IMAX = 0 keeps m = 0 there, at 3.75 CPU-s per cell.

**Recommendation: IMAX = 0, the COARSE form.** The meet was never seen to bind (§8.3), so IMAX = −1 would give the same
leaves. IMAX = 0 is kept because it is cheap and leaves every interior cell with a finite m = 0 record: a leaf whose
computation fails is written +∞ by design, and its m = 0 value is then its parent's rather than +∞. The difference is
k × 3.75 CPU-s for k interior cells: 2,880 × 3.75 s ≈ 3.0 CPU-h if every level-0 cell of p1A is refined (estimated),
under 1 % of the pass.
