## 10. What is left

- **`cpf.family_bounds` is untouched.** It is now 13.8 of the 45.5 CPU-s per cell at m ≤ 3 and is per cell, so (R)
  does not reach it. It also costs more per cell in a batch than alone (33.4 against 13.8 at m ≤ 3, computed), which is
  why CAP is 1 for m ≥ 1; the cause was not looked for. A version that used the reflections inside the Gram bounds, or
  that removed the batch penalty, is the next saving and would need its own proof.
- **The m = 0 cost is the frozen per-cell part.** At m = 0, che.Chart, cpl.P0, cpl.frame and cpf.recovery are 2.7 of
  the 3.75 CPU-s, and they are frozen code. The split's sub-boxes pay this each time (about 1.5 CPU-s per sub-box).
- **Lanes are rank 2 only**, and the Lie recursion itself is not laned. A rank-r version of `dense012_lanes` is
  direct but not written or tested.
- **p1A's background memory (m8) is not measured.** The pilot background peaks at 365 MB at m ≤ 3; the first p1A
  pass's VmHWM line is the measurement.
- **wpd.py registers the NAME before the first chunk.** Every refusal that can be decided at import now is (m5), but one
  raised while a chunk is computed leaves the registration in config.json, and verify then reports the chunks without
  the sidecar until a later pass completes them. Moving the registration needs a wpd.py edit, which the brief forbids.
- **ℱ_(0,+) against the stub's input is not computed.** At the unsplit axis leaf its upper end is 88 times its float
  (6.9 × 10⁻⁶ against 7.9 × 10⁻⁸), and the x cut takes it to 1.4–4.9 × 10⁻⁷; whether either is under the stub's
  ℱ_(0,+) input at the nodes is for whoever holds the stub.
- **The s1x fixture's L01 chunk is a stub** without meta or QN values, so `wpd.py verify` fails on s1x under both wpd.py
  whether or not cpf2 has run (§6.2). A full level-1 chunk would let verify cover the interior/leaf path end to end.
- **The window's lower edge is set from v = ½ only in chart 1.** The measurements cover chart 1 near σ = −1, v = 0.7 and
  v = 1.0, and chart 2 at v = 3.3 and v = 3.5 (§4.4). Other t than the leaf at t ≈ 0.744, and the elements (1, ·) whose
  level-5 t half-width is 2^−7.4, were not measured; the rule's targets are half-widths, so it treats them alike.
- **A code comment is stale.** cpfmod2.py's comment at CAP points to "report sec. 6"; the measurements are in §1, §5 and
  §7.1. Changing it would change the module's md5, so it was left.
- **Reaching the budget near v = ½ needs refinement as well as the split.** A level-0 leaf there cannot be brought to
  0.2 % by any split within MAXSUB 16; the measurements show the split does it at the level-5 leaf shape. Whether p1A's
  refinement reaches level 5 in that strip is p1A's, not this module's.
