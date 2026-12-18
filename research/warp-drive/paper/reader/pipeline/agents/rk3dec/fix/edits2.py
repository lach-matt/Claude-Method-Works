# R-K3-DEC: apply the fixed copy's edits, part 2 (sections 6-8). Blocks are replaced between unique anchors.
import sys
sys.dont_write_bytecode = True
P = sys.argv[1]
t = open(P, encoding='utf-8').read()
def one(old, new):
    global t
    assert t.count(old) == 1, old[:70]
    t = t.replace(old, new)
def block(start, end, new):
    global t
    i = t.index(start); assert t.count(start) == 1, start
    j = t.index(end, i); assert t.count(end) == 1, end
    t = t[:i] + new + t[j:]

one("""Intermediates do not change this, because the strip dominates
their cost too.""",
"""Intermediates cost less but not little:
tolerances of 0.25 and below cost most of A, and 0.8 about 36–43 % of it at c 16 (estimated) [R-K3-DEC].""")

RULE = """**Decision rule at DONE** [R-K3-DEC: replaces the rule first written here. Its threshold 2.77 took the M2 term as 0.75,
log₁₀(21,380/3,801), not the worst case 0.89 that the rule names; it named a row S5 may not have picked by DONE; it had no f
condition and no exit when no tolerance passes].

Read the rule only when all of these hold:

- (a) DONE.json has `complete: true` and the last refine.log line `hot: 0`; otherwise §7 step 1.
- (b) Both workers have exited and claims/ holds no directory c?????, refine_L?? or el_*_* (§7 step 0).
- (c) All four store/gphi/el_i_j.npz exist with sha256 equal to their .sha256. DONE.json can be written while worker 0 is
  still on 𝒢^Φ (2,2); then wait. Never read RUN/gphi/*.json: they are batch checkpoints, some superseded.
- (d) The owner's `wpd.py verify` reports no missing chunk.

Inputs:

- K₃(θ) at each candidate row's θ: `wpd.py k3at RUN 1A --sb 3e-4 --mu 1e-5 --theta θ` (PROVED about p1A's background, as
  stored).
- F, the largest of log₁₀(2·grho_up6) over the four elements' store/gphi records (PROVED, as stored). (2,1) gives 2.3024.
- ϱ_t(r) and f(r) at the row r, from the evaluator with a K₃ table scaled to K₃(θ_r) (FLOAT). At (0.6875, 0.8) under B
  the Bhighr run gives them.
- S, the S_F loss: 0.86 from WP-PROV's H run (outer face, element (1,1) only; partial, FLOAT, a lower end of the full
  loss), until G has run on all four elements.
- M, the M2 term: from an H run with S_F and the k3at K₃ together if it has been run; otherwise the worst case
  log₁₀(K₃(θ_r)/2,749.65), 0.89 at θ 11/16 (estimated).
- B₃ ≈ 1.2·10⁻²⁴, the certificate size (R-PREFLIGHT; estimated).

The row r is the row S5 has picked if S5 has finished. Otherwise every row S5 may still pick is checked and the worst
decides; by default that is the floor −0.10 ϱ_t row.

Keep B if, at r, both hold:

1. ϱ_t(r) − log₁₀ B₃ − F − S − M ≥ 0.5, i.e. ϱ_t(r) + 23.92 − F − S − M ≥ 0.5.
2. f(r) − S − M ≥ log₁₀ B^Ξ_max + 0.5, with B^Ξ_max the largest certificate estimate on record (about 1.7·10⁻²⁹ on the
   reference's strip, R-SCOPE-W m3; estimated).

On the present inputs (S 0.86, M 0.89), condition 1 holds for F ≤ 2.63 (𝒢^ρ ≤ about 214) at the front maximum (ϱ_t
−19.039) and for F ≤ 2.45 (𝒢^ρ ≤ about 140) at the floor −0.10 row (ϱ_t −19.221; B reaches it at x ≈ 0.3). (2,1) passes
both, at 0.83 and 0.65. Condition 2 holds with 3.3 decades to spare at the front maximum and 5.1 at the floor row.

The rule is provisional on S. The full S_F comes only from G on all four elements, after the post-passes (R-WP-PROV
steps 1 and 6). Hold finish (R-WP-GF §8 steps 3 and 9) until the rule has been read again with it. If it then fails,
retol after the post-passes as §7 says; R-WP-PROV's step 4 adds a level after the post-passes in the same way.

If B fails:

3. Retol only if some tolerance passes. Once a retol at tol completes, K₃(θ) ≤ (1 + tol)·L·ρ_θ, with ρ_θ the leaf's ratio
   k3(θ, 3·10⁻⁴)/k3(11/16, 10⁻⁴) (1.001–1.004 at θ 11/16, computed), and M becomes max(0, log₁₀(K₃/2,749.65) − g), with g
   the gap the H run measures (g = 0 without one). Take the loosest tol for which conditions 1 and 2 hold with that M.
   No tolerance takes K₃ below about L = 3,791 (the true sup on the record's provisional background), and 0.08 leaves up
   to 4,095. So if condition 1 fails even with M = max(0, 0.174 − g), no K₃ option saves the row: change the row or
   refine F and G instead.
4. Price it from §4.3 at the contraction c read where a retol runs: contraction.py over every level at DONE, strip
   kind, parents below ten times the threshold (the deepest 'thr' levels), c ≈ (1 − T/P)/(r − T/P), with r the median over
   those parents of the largest strip child's own k3 over the parent's k3, P the parent's k3 and T 2,450–3,100. Level 1
   alone gives c at 2 to 1,220 times the threshold, not in the retol's range. Choose A only if c ≥ 32 or the margin
   demands it.

"""
block("**Decision rule at DONE.** Keep B if all of these hold:", "## 7. Procedure at DONE.json", RULE)

PROC = """## 7. Procedure at DONE.json

[R-K3-DEC: revised. Step 0's claim check, step 2's 𝒢^ρ source, step 4's way of stopping, the order after the post-passes
and S5's tolerance were changed.] The paths are RUN = S/wpdp/runs/p1A and P = S/wpdp. The owner runs everything, with
the job rules (autogroup 10, oom_score_adj 800, nice, one thread, a free-memory check). Nothing touches RUN before
DONE.json exists.

**0. Workers exited, no claim held.**

- `pgrep -af '[w]orker.sh .*p1A'` and `pgrep -af '[w]pd.py .*p1A'` both empty. A read-only job on a copy whose path holds
  "p1A" also matches; that only delays.
- `find $RUN/claims -mindepth 1 -maxdepth 2 -type d \\( -name 'c?????' -o -name 'refine_L??' -o -name 'el_*_*' \\)` prints
  nothing. The empty directories claims/L00 and claims/gphi stay; they are not claims.
- No addq, retol or enable is running.

**1. Completion (R-WP-PROV step 1a), before any post-pass.**

- Read DONE.json and the last refine.log line. Require `complete: true` and `hot: 0`.
- Otherwise `python3 $P/wpd.py retol $RUN thr --maxlev <maxlev + 1>`, then `bash $P/run/wpd_run.sh resume $RUN 2`, and
  step 0 again at the next DONE.json; one level at a time until `hot: 0`. Each retol renames DONE.json to
  DONE.json.tol_thr, replacing an earlier file of that name (refine.log and config.json's tol_history keep the record),
  and removes claims/refine_L<last>.
- R-WP-PROV's table puts 1a after its step 1, the post-pass installs. It has to come first here: no retol may overlap an
  addq (R-WP-CPL M3).

**2. Inputs of the rule (§6).**

- 𝒢^ρ, read only, from the store's records:
  `python3 -I -c "import hashlib,json,math,sys,numpy as np; R=sys.argv[1]` and, per element e in 1_1 1_2 2_1 2_2, the file
  f = R/store/gphi/el_e.npz: assert sha256(f) equals the first field of f.sha256, then print
  json.loads(str(np.load(f)['meta']))['grho_up6'] and log₁₀ of twice it. A missing el_2_2.npz means wait.
- `python3 $P/wpd.py verify $RUN` (the owner's): no missing chunk.
- K₃ at the run's constants: refine.log `cases.1A.k3_upper` (PROVED, as stored).
- At each candidate row's θ: `python3 $P/wpd.py k3at $RUN 1A --sb 3e-4 --mu 1e-5 --theta 11/16`, and the same with 5/8
  and 3/4. It reads the store only.

**3. Decide (§6).**

- If the row's θ or K₃ differs from Bhighr's, rerun eval/scr.sh with a table scaled to the k3at value (tools/mktables.py):
  about 35 min wall, 4 CPU-min.
- Use the H run of §6 if it has been run; otherwise M's worst case.

**4. Retol, only if chosen. It must finish before any addq starts.**

- Workers have exited at DONE.json; otherwise `bash $P/run/wpd_run.sh stop $RUN`, then step 0.
- One level at a time: `python3 $P/wpd.py retol $RUN <tol> --maxlev <last level + 1>`, then
  `bash $P/run/wpd_run.sh resume $RUN 2`. The refine writes the next level and the workers compute it; the refine after
  it writes DONE.json with `complete: false` while leaves above (1 + tol) L remain, and the workers exit.
- At each such DONE.json read refine.log's line: `hot`, and so the size of the next level (8 × hot, less the children
  outside every D^κ). To go on, run the same retol with --maxlev one higher and resume.
- To stop: `python3 $P/wpd.py retol $RUN thr` (no --maxlev) and resume. Every leaf is already below the threshold and no
  chunk is pending, so the next refine writes `complete: true` and no new level.
- Stopping between levels costs nothing. Stopping inside a level saves nothing: its pending chunks are still handed out
  and computed before the next refine, and wpd has no removal.
- K₃ is sound either way: children never raise k3, so K₃ is the largest leaf.

**5. Post-passes, R-WP-GF §8 order.** No extension step is needed: addq walks every level, so the new leaves are covered.

1. Workers have exited.
2. cpl addq (S/cplmod_p1A, 15288c29) until it writes 0 chunks; cplcheck; verify.
3. Finish: hold it (§6: the rule is read again with the full S_F first).
4. 042da6c7 install, selftest 65/65, `enable --l4 0 --cf --cf-phic fast`, resume.
5. Verify.
6. cpf2 addq (S/cpfmod2gf_p1A, c097ac5a), detached, until 0 chunks; cpfcheck2; verify.
7. ax addq (S/axmod_p1A f99b6236, WPAX_CPF=cpf2); axcheck_fix, axcheck, verify.
8. K₃ needs no check.
9. G on all four elements and the rule of §6 with the full S_F; then finish.

Never run retol while a worker or an addq runs: retol and addq both write config.json without a lock (R-WP-CPL M3). If
the rule fails at item 9, retol after the post-passes, as R-WP-PROV's step 4 does for its levels: workers exited, no
addq running, step 4 above, then every addq again until each writes 0 chunks, with its check, and verify. Run finish
only after that.

**S5's timing.** S5 starts on the reference rerun's two cores when they free, about 14 Dec 19:00–21:00 UTC (30–125
CPU-h, R-SCOPE-W), without waiting for DONE. Its certificates are held against the element targets ϱ_ij = ϱ_t/(2𝒢^ρ_ij)
(eq:appc-target, P-APPC2). A tail tolerance on B^ϱ_ij must therefore sit below ϱ_t(r) − F − S − M: under B about −19.22
− 2.30 − 0.86 − 0.89 ≈ −23.3 at the floor −0.10 row with (2,1) binding (−23.1 at the front maximum), and lower by any
excess of the binding factor over 2.30 and of the full S_F over 0.86 (estimated). Against the case target instead of the
element's, the figure is about −21.0 at the floor row (the −20.8 first given here was the front maximum's). A tighter
K₃ later only relaxes it.

"""
block("## 7. Procedure at DONE.json", "## 8. What is left open", PROC)

one("""1. **The strip's contraction per level is unmeasured.** Level 1 should exist about 07:30–08:00 UTC (estimated);
   contraction.py reads it in seconds. Every cost in §4.3 scales with it.""",
"""1. **The strip's contraction per level is unmeasured.** Level 1 should exist about 07:30–08:00 UTC (estimated);
   contraction.py reads it in seconds. Every cost in §4.3 scales with it. [R-K3-DEC] Level 1 gives c at 2 to 1,220 times
   the threshold; a retol runs between 21,332 and about 4,100, which only the deepest 'thr' levels reach (§6, item 4).""")

one("""3. **(2,2).** 𝒢^ρ is still running, and 496 of its cells are unread. Its t row 4 may reach about 7,000–7,400 (estimated)
   and become the cover's maximum.""",
"""3. **(2,2).** 𝒢^ρ is still running, and 496 of its cells are unread. Its t row 4 may reach about 7,000–7,400 (estimated)
   and become the cover's maximum. [R-K3-DEC] At 04:58 UTC 400 are unread, and t row 4 σ row 1 gives 8,246.57 = 2.175 L
   (computed), the cover's largest non-hot value. 𝒢^Φ (2,2) was at batch 117 of 162 at 04:56 UTC at about 90 s a batch:
   done about 06:05 UTC (estimated), well before DONE.""")

open(P, 'w', encoding='utf-8').write(t)
print('ok')
