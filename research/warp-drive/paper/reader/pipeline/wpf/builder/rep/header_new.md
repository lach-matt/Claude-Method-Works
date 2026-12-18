**Changes since the interim report (bf5932cc, 2026-12-06).** The work was stopped twice (the hand-back of 2026-12-06 and
the usage pause) and resumed on 2026-12-11; every case is now in.
- **(1, D_A):** the run with the proved letter-free parts finished, and its node stage was rerun (§4.1a).
- **(2, D_A), (1, D*), (2, D*)** were run end to end: the evaluator dump, the leaf validation, 𝔨_rec and W against the
  record, the branch and bound, the selftests and the proved-parts run with its node stage (§4.2–4.4). §4.5 sets the four
  cases side by side, and §3.2 the selftests.
- **A correction:** the interim report read the evaluator's qm_ as the ν⁻² terms, outside W. It is the leaf factor
  C_(E,0)(𝔶)/C_(E,0)(1,1) and part of W (§4.1a). The sentences that said otherwise are corrected.
- A working note's −0.81 decades for the proved-parts shift compared two normalisations and is withdrawn: the proved parts
  raise W in every case.
- A counting slip in §2.5 is corrected: WP-D's couplings are 7 numbers per cell (10 with the optional a_C^ℵ), 9 or 12 with
  Λ₁ and Λ₂; the interim report said 10 or 13 (12 or 15), counting a_C^ℵ in both figures.
- `wpfrun.py` gained a node stage and a setting for the least number of query levels, and `prov4.py` was added (§2.4).
