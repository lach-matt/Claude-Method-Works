# WP-CPF2: a faster ℱ module, the split near v = ½, and coarse levels

WP-CPF2, 2026-12-12 (work 12:18–15:45 UTC). Revised `addq` module for the ℱ_(m,ϰ) enclosures (m = 0..3;
ϰ ∈ {+, −, ∥, 0}) of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes", replacing
cpfmod 58dc59e4 (S/cpfmod_p1A) if confirmed. Labels: **PROVED** (with the inputs named), **computed** (run here, files
named), **FLOAT** (an engine centre value or the independent float, not an enclosure), **estimated** (arithmetic on
computed figures, or a judgement). S = the session scratchpad; every path below is under S/wpcpf2/ unless it says
otherwise.

## Summary

**The speed-up (A).** The frozen route spends 259 of its 284 profiled CPU-s per cell on per-word work: Lie brackets,
derivative loops and convolutions repeated for 781 words (§1). The new route (`cpfq.py`) does three things.
- It computes each word only once per orbit of the metric's two reflections z ↔ z̄ and φ₂ → −φ₂: 198 canonical words
  instead of 780. Every other word is read with exact signs and unchanged radii.
- It runs the derivative loops of many tensors as lanes of one call.
- It batches the frame contractions over words.

`cpf.family_bounds`, the recovery and the engine are called unchanged, and no frozen file is edited.

*Claim R*, that X[w] = d·X[can(w)] for every tensor of the ε-algebra at phase (0, 0), is **PROVED** from che's metric
form, `che.Chart.field_Z` and `cpl.frame`. The sign rule is also checked component by component on both charts, and a
control with a wrong sign is caught. Sign flips are exact in binary64 and the radii are carried unchanged, so every
upper end encloses the same quantity at every point, every radius and every rounding (§2: P-R, P-L, P-B).

Per production cell, frozen against new (computed): **m ≤ 3: 155.36 → 45.49 CPU-s (3.4×), VmHWM 890 → 365 MB; m ≤ 2:
23.28 → 8.22; m = 0: 3.46 → 3.75**. m = 0 gains nothing, because its cost is the frozen per-cell part. Against the frozen
sidecars on the pilot cells (§6.3, Appendix A, computed):
- every unsplit upper end is equal, tighter or looser by rounding only, within [−3.6, +2.2] × 10⁻¹⁵ relative;
- every upper end checked lies above the independent float: 675 checks on the pilot runs (§6.4) and 45 more in the
  selftest, none below.

**The split (B, R-WP-CPF M1).** `cpfsplit.py` cuts a leaf in σ, t and, at the axis, x, into sub-boxes whose ends are
exact rationals rounded outward. The leaf's value is min(own, largest sub-box upper end). *Claim S* (the sub-boxes cover
the leaf, so the maximum bounds it) is **PROVED** from `edges`, `sub_boxes` and §2's enclosure (§4.1). The selftest checks:
- the cover on 320 random leaves;
- the counts on 300;
- the split maximum against the float;
- isotony with the parent.

Its controls are caught: one sub-box left out, inward rounding, and the minimum in place of the maximum.

Measured on the production background at the store's level-5 leaf shape (2^−7.476, 2^−8.248, 2^−9) near v = ½
(computed against FLOAT):
- **Unsplit, the excess reaches 1.03 %** (x ≈ −0.048). It is over the budget only in the first four σ leaves above
  σ = −1 (v < 0.516). From v ≈ 0.52 it is under its band's 0.229 %, at v ≈ 0.68 it is 0.08 %, and in chart 2's band
  [3, 3.6) it is at most 0.80 % against 1.30 % (§4.4).
- **σ is what ℱ_(0,0) needs**: four σ parts give at most 0.072 % off the axis. t matters only for ℱ_(0,+), and the rule
  cuts t on every leaf coarser than 2^−7.35, as the brief asks.
- **The axis leaf x ∈ [−1, −0.996] is a separate case.** Its true δ_in lies in [0.197, 0.236] % unsplit, so it cannot be
  certified, and no σ or t cut helps. It is wide in the engine's ρ = √((1 + x)/2). Four x parts bring it to 0.039 %.
- At m ≥ 1 the unsplit leaves are already well inside what WPE tolerates (a factor of 3), so **the split is m = 0 only**.

**Recommended: `WPCPF_SPLIT=10.2,7.35,0,16,0.6,11` under the new NAME `cpf2`.**
- It splits leaves whose lower σ end lies at v < 0.6, about 3 % of a uniformly refined p1A.
- It cuts (4, 1, 1) at a level-5 leaf and (4, 1, 4) at a level-5 axis leaf.
- With the module's own counts at v = ½, ℱ_(0,0) is at most 0.072 % off the axis and 0.054 % at the axis leaves.
  Every measured leaf is under 0.199 % (§4.6).
- Cost: about +6 CPU-s per split leaf and +26 at an axis leaf, roughly +0.4 % of a pass (estimated).
- A level-0 or level-1 leaf near v = ½ cannot reach the budget by any split within 16 sub-boxes. That needs p1A's
  refinement to reach level 5 there.

**Coarse levels (C, R-WP-CPF m9)** (§8):
- **WPE reads only the cover's leaves**, the cells with no children (wpd.py's `refined_marks`). At a leaf it needs all
  16 (or 8) values finite, and tight only at m = 0.
- **A per-cell minimum with the coupling bound is allowed** (two upper bounds of the same number) **but buys nothing**.
  `F_m_k` is the smaller everywhere measured (0.17–0.68 of the coupling bound), and FD and FY are +∞ wherever F is.
- So **a level-0 leaf with +∞ at m ≥ 1 does not serve.**
- **Through the meet an interior cell's value bought a child nothing.** 0 of 320 child–parent comparisons on the
  production background, levels 1 to 4, ratios up to 0.996; 0 of 144 on s1x.

Built: **`WPCPF_IMAX`**. IMAX = MMAX is full, IMAX = 0 is the COARSE form (m = 0 on interior cells, everything on
leaves), and IMAX = −1 is leaves only. `cpfcheck2.py` accepts +∞ only on a cell that is a parent in the level plans, and
only above IMAX. Recommended: IMAX = 0, which costs 3.75 CPU-s per interior cell and keeps a finite m = 0 record there.

**Costs (§7).** p1A's level 0 alone at m ≤ 3: **124 → 36 CPU-h** (estimated). In general about
45.5 × (leaves) + 3.75 × (interior cells) + the window term, against 155.4 × (all cells). A 32-cell chunk is about
1,456 CPU-s, so a 100-minute pass now finishes a chunk unless the job gets under a quarter of a core.

**The module.** cpfmod2.py **fb70b41cc9df79489f84a386790cdbc2**; cpfq.py fa8bf462, cpfsplit.py f6bb0f21,
cpfcheck2.py 0342c86d, cpfself2.py ce4889dc (21 tests, all pass, every control caught). It has a PIN of 25 files,
binding of twelve fields per sidecar, memguard, and refusals at import before addq registers anything (m5). The findings
n8, n9, m5 and m6 are answered (§5). It was tested on copies of s1, s1x, s2, tB2 and tB2b under wpd.py 1477e3e6 and
c0bb1c5a:
- addq and cpfcheck2 return 0 on all ten runs;
- verify returns 0 on eight;
- s1x's verify fails on its stub level-1 chunk under both wpd.py, on an untouched copy as well, so the failure is the
  fixture's (§6.2).

The frozen copy for p1A is `cpfmod2_p1A/` (code.md5 000857d8; its quick selftest passes there).

**Where the addq goes on p1A.** The order of R-WP-CPF §2 is unchanged. The ℱ addq runs at step 5, after R-WP-L4 step 7's
worker exit, alone, then cpfcheck2, verify and finish. With IMAX < MMAX it should follow the last refinement pass. At
36 rather than 124 CPU-h, the earlier slot between steps 3 and 4 is cheaper than it was; that choice is the
coordinator's. The command lines are in §7.4.

**What is left (§10):**
- `cpf.family_bounds`: now 13.8 of the 45.5 CPU-s, with a batch penalty;
- the frozen per-cell part at m = 0;
- rank-2-only lanes;
- p1A's background memory (m8);
- wpd.py's registration before the first chunk;
- ℱ_(0,+) at the axis against the stub;
- the s1x stub;
- one stale code comment;
- refinement to level 5 near v = ½.
