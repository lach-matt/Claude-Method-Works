## 7. All changes together: provisional targets and slack (item 7)

**The runs (computed).** C7 puts the four changes into one full-rule run per case:
- K₃ floored at L(θ, s_b) (§2);
- 𝒞_f from 𝒢^Φ, element charts e (§4);
- all four slab switches, step, tau, opt and strip (§5);
- the finer x grid of §6 (mk6.py levels from the KF1 record: the default 31, the level xcap at which 𝔰₁ meets its cap
  on the KF1 row, and steps of 0.01 between the chosen level's neighbours).

Each was run twice, under levelM_pf5.py (C7) and levelM_pf7.py (C7p, which also records the (f, ϱ) Pareto front over
*every* row the rule evaluates at cr = 1, not only the best row per θ). The two give identical rule rows in all four
cases (computed). Also:
- **C7g** is C7 with seed 1's global chart g.
- **C7r** is C7 with K₃ *replaced* by L in (2, ·) (levelM_pf8.py, PF_K3SET), where floor and replacement differ (§1).
- **C7s1.02 and C7s1.08** are the slack: K₃ replaced by 1.08 L, and every face integral, 𝔯, ε, R_ϱ, R₀ and sup W
  multiplied by 1.02 or 1.08 per cell (PF_CELLF), x levels moved with K₃ (mk6r.py). In (1, ·), replacing by 1.08 L is
  the same as flooring at it, since 1.08 L exceeds the evaluator's K₃ at every (θ, s_b) there (§1's table: smallest
  L/K₃ 0.974).

**Which row is the target.** The rule's row maximises min(f, ϱ). In every case but (2, D_A)-with-C7r f binds there, so
the row's ϱ is incidental. The recorded front shows how much ϱ another row carries at the same rounded f, or at a
slightly lower one. Three rows are given:
- the rule row;
- the **same-floor row**: the largest ϱ among rows whose f/10 rounds down to the rule row's two decimals, as COMB27
  pinned (2, D*);
- the **next-floor row**: the same, one hundredth of f lower.
