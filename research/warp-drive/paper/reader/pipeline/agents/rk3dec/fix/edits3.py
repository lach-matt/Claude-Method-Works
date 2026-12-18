# R-K3-DEC: third set of edits to K3-DEC.fixed.md -- G's row constants (the coordinator's added questions on WP-G1 and
# R-WP-G1), and (2,2)'s 𝒢^Φ record, written 06:14:11 UTC.
# usage: python3 -I edits3.py FIXED.md   (in place; every old string must occur exactly once)
import sys
P = sys.argv[1]
t = open(P, encoding='utf-8').read()
E = [
("""(PROVED, as stored). (2,1) gives 2.3024.
""",
"""(PROVED, as stored). (2,1) gives 2.3024. [R-K3-DEC] With (2,2)'s record, written 06:14:11 UTC (grho_up6 48.6703,
  1.9883), all four are in and F = 2.3024 (computed, grho.py on a copy).
"""),
("""- B₃ ≈ 1.2·10⁻²⁴, the certificate size (R-PREFLIGHT; estimated).
""",
"""- B₃ ≈ 1.2·10⁻²⁴, the certificate size (R-PREFLIGHT; estimated).
- q_ρ and q₀ [R-K3-DEC, added after WP-G1's report]: the row constants R_ρ and R₀ as H will take them, over the case
  file's (1DA_form_cr1.json at θ 0.6875: R_rho 1.65172e15, R_0 2.35164e14), which the evaluator's own tables match. 1 if H
  keeps the case file's; G's on a copy of the store if `rowc.py hconv` feeds H (WP-G1 §4 item 4), in the form rowc passes
  (factored by default, per cell if H is given per-cell rows). FLOAT.
"""),
("""- ϱ_t(r) and f(r) at the row r, from the evaluator with a K₃ table scaled to K₃(θ_r) (FLOAT). At (0.6875, 0.8) under B
  the Bhighr run gives them.
""",
"""- ϱ_t(r) and f(r) at the row r, from the evaluator with a K₃ table scaled to K₃(θ_r) (FLOAT), and with R_ρ and R₀
  multiplied by q_ρ and q₀ (S/rk3dec/code_fix/levelM_pf7c_rrow.py, PF_RRHO and PF_RR0; at 1 and 1 it is the evaluator
  run here). At (0.6875, 0.8) under B with q_ρ = q₀ = 1 the Bhighr run gives them. [R-K3-DEC]
"""),
("""2. f(r) − S − M ≥ log₁₀ B^Ξ_max + 0.5, with B^Ξ_max the largest certificate estimate on record (about 1.7·10⁻²⁹ on the
   reference's strip, R-SCOPE-W m3; estimated).
""",
"""2. f(r) − S − M ≥ log₁₀ B^Ξ_max + 0.5, with B^Ξ_max the largest certificate estimate on record (about 1.7·10⁻²⁹ on the
   reference's strip, R-SCOPE-W m3; estimated).
2a. [R-K3-DEC] log₁₀ η₀^♯(q₀) ≥ log₁₀ η₀ + 0.5, with η₀ the enclosure of lem:appc-data (S-DATA's estimate, about 10⁻³¹,
   until it is computed) and η₀^♯(q₀) ≥ η₀^♯(1)/q₀ (2.13·10⁻¹⁸/q₀ at the case row). It holds for q₀ up to about 10¹³ on
   S-DATA's estimate. It is a check, not a B/A criterion: η₀^♯'s binding term does not depend on K₃.
"""),
("""If B fails:
""",
"""**G's row constants** [R-K3-DEC, after WP-G1's report and R-WP-G1]. ϱ_t(r) falls by at most log₁₀ q_ρ and f does not
move (measured on the B line: 2.62–2.77 decades at q_ρ = q₀ = 694, against log₁₀ 694 = 2.84; S/rk3dec/eval, run RBG). So
item 1 holds without a rerun if log₁₀ q_ρ ≤ m₁ − 0.5, m₁ being item 1's margin at q_ρ = 1. On the present inputs:
q_ρ ≤ 2.1 at the front maximum and ≤ 1.4 at the floor −0.10 row under B; ≤ 11 and ≤ 7.4 under A (M 0.17). A lower M
from the H run multiplies each bound by 10^(0.89 − M). Past the bound, rerun the evaluator with q_ρ and q₀ (§7 step 3).
G's stub alone gives q_ρ 3.54 per cell and 13.7 factored (WP-G1 §3, FLOAT), before any excess of the store. Per cell, B
keeps the floor row only if M ≤ 0.49 (the front maximum, M ≤ 0.67) and A keeps both; factored, neither option keeps the
floor row at any M, and item 3's exit applies. So decide, before DONE, which form of R_ρ H takes, and run the H run that
gives M.

If B fails:
"""),
("""- At each candidate row's θ: `python3 $P/wpd.py k3at $RUN 1A --sb 3e-4 --mu 1e-5 --theta 11/16`, and the same with 5/8
  and 3/4. It reads the store only. Check: the same command at `--sb 1e-4 --theta 11/16` equals refine.log's k3_upper and
  is below 21,332.03 (wpd's selftest makes the same comparison).
""",
"""- At each candidate row's θ: `python3 $P/wpd.py k3at $RUN 1A --sb 3e-4 --mu 1e-5 --theta 11/16`, and the same with 5/8
  and 3/4. It reads the store only. Check: the same command at `--sb 1e-4 --theta 11/16` equals refine.log's k3_upper and
  is below 21,332.03 (wpd's selftest makes the same comparison).
- q_ρ and q₀ [R-K3-DEC], provisional: copy RUN's config.json, levels/ and every chunk whose sha256 equals its .sha256
  into a new directory outside S/wpdp (as S/wpg1/p1Acopy was made); never point G at RUN. In S/wpg1, diag_store.py on
  the copy (13 CPU-s: where any excess sits) and G with NAMES=0,phi at K = 50, as WP-G1 §3's store run (300–400 CPU-s;
  600–700 with the per-cell R_ρ). q_ρ = R_ρ/1.65172e15 and q₀ = R₀/2.35164e14 in the form rowc passes to H. Check: the
  store digest equal before and after; SHA256SUMS verifies. The definitive values come from WP-G1 §6 at step 5.9.
"""),
("""- If the row's θ or K₃ differs from Bhighr's, rerun S/k3dec/eval/scr.sh, in a copy, with a table scaled to the k3at value (S/k3dec/tools/mktables.py):
  about 35 min wall, 4 CPU-min.
""",
"""- If the row's θ or K₃ differs from Bhighr's, or log₁₀ q_ρ is past §6's bound, rerun the evaluator in a copy: S/k3dec/eval/scr.sh
  with a table scaled to the k3at value (S/k3dec/tools/mktables.py), or S/rk3dec/eval/scrG.sh with q_ρ and q₀ as its
  fifth and sixth arguments: about 35 min wall, 4 CPU-min. [R-K3-DEC]
"""),
("""   which gives the full S_F and the M2 gap; then the rule of §6 again; then finish.
""",
"""   which gives the full S_F and the M2 gap, and WP-G1 §6's G run with rowc, which gives the definitive q_ρ and q₀; then
   the rule of §6 again; then finish. [R-K3-DEC: G added]
"""),
("""excess of the binding factor over 2.30 and of the full S_F over 0.86 (estimated).""",
"""excess of the binding factor over 2.30 and of the full S_F over 0.86, and by log₁₀ q_ρ once H takes G's R_ρ
(estimated)."""),
("""   done about 06:10–06:30 UTC (estimated), well before DONE.
""",
"""   done about 06:10–06:30 UTC (estimated), well before DONE. [R-K3-DEC] Written 06:14:11 UTC: grho_up6 48.6703,
   log₁₀(2·grho_up6) 1.9883, below (2,1)'s 2.3024 (computed).
"""),
("""6. **Recorded, not repaired:** R-SCOPE-P's 34 against 31; SCOPE-W's post-pass days against the serial recipe's 9–70.
""",
"""6. **Recorded, not repaired:** R-SCOPE-P's 34 against 31; SCOPE-W's post-pass days against the serial recipe's 9–70.
7. **G's row constants** [R-K3-DEC]. On the level-0 store WP-G1 finds R₀ and Φ (so R_ρ) about 600–700 times the stub's,
   in two bands of G's grid that straddle the hot rows' outer edges (v [1.74, 1.87] and [2.13, 2.26]). 0.127 of each band
   cell is neighbour row; the hot leaf enters through a 0.0026 sliver, since the store provider takes the max over every
   leaf a piece meets. 'thr' refines those leaves, and at level 1 the children along the slivers hold no strip point (the
   strip is [1.9625, 2.0375]). How far R₀ and R_ρ fall after 'thr' is not measured: the neighbour rows keep 0.6–1.4
   decades of their own excess on the letters, so very roughly 3–8 times G's stub may remain (estimated). G's own
   looseness on the stub (q_ρ 3.54 per cell, 13.7 factored) remains whatever the store does.
"""),
("""- The letters are about one seventh of each wall figure; serial addq is the rest. At MMAX 3, multiply by about 2.4.
""",
"""- The letters are about one seventh of each wall figure; serial addq is the rest. At MMAX 3, multiply by about 2.4.
- [R-K3-DEC] Rerun on 2,480 level-0 cells (c0–c81, (2,2) at 320; S/rk3dec/model/optcost_rk.json 15aa9450): A takes
  8,408–10,760 cells and 184–235 CPU-h at c 64, 35,296–47,360 and 772–1,035 at c 16, 118,664–175,536 and 2,594–3,838 at
  c 8; every other cell of the table moves by 0.5–5 % the same way. No decision moves.
"""),
]
for a, b in E:
    n = t.count(a)
    if n != 1:
        sys.exit('edit not unique (%d): %r' % (n, a[:80]))
    t = t.replace(a, b)
open(P, 'w', encoding='utf-8').write(t)
print('applied', len(E))
