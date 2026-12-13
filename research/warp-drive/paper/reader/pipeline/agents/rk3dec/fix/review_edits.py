# R-K3-DEC: edits to my own review draft (rule, procedure, files, jobs). usage: python3 -I review_edits.py FILE
import sys
P = sys.argv[1]; t = open(P, encoding='utf-8').read()
E = [
("""  first; then wait. (2,2) is due about 06:10–06:30 UTC today (estimated), long before DONE.
""",
"""  first; then wait. All four are in since (2,2)'s was written at 06:14:11 UTC; F = 2.3024.
"""),
("""- F = the largest log₁₀(2·grho_up6) of the four elements (PROVED, as stored).
- ϱ_t(r), f(r): the evaluator at the row r with a table scaled to K₃(θ_r) (FLOAT).
""",
"""- F = the largest log₁₀(2·grho_up6) of the four elements (PROVED, as stored): 2.3024, (2,1).
- q_ρ, q₀ = G's R_ρ and R₀ on a copy of the store at DONE, in the form H will take (factored unless H is given per-cell
  rows), over the case file's 1.65172e15 and 2.35164e14; 1 if H keeps the case file's (FLOAT).
- ϱ_t(r), f(r): the evaluator at the row r with a table scaled to K₃(θ_r) and R_ρ, R₀ times q_ρ, q₀
  (code_fix/levelM_pf7c_rrow.py; FLOAT).
"""),
("""**Keep B if both hold at r:**

1. ϱ_t(r) + 23.92 − F − S − M ≥ 0.5. On the present inputs: F ≤ 2.63 at the front maximum, F ≤ 2.45 at the floor −0.10
   row; (2,1)'s 2.3024 passes both (margins 0.83 and 0.65).
2. f(r) − S − M ≥ log₁₀(1.7·10⁻²⁹) + 0.5, the largest B^Ξ on record (R-SCOPE-W m3, estimated). It holds with 2.8 (front maximum) and
   4.6 (floor row) decades to spare.
""",
"""**Keep B if all hold at r:**

1. ϱ_t(r) + 23.92 − F − S − M ≥ 0.5, ϱ_t taken with q_ρ. At q_ρ = 1, on the present inputs: F ≤ 2.63 at the front
   maximum, F ≤ 2.45 at the floor −0.10 row; (2,1)'s 2.3024 passes both (margins m₁ 0.83 and 0.65). Since ϱ_t(q_ρ) ≥
   ϱ_t(1) − log₁₀ q_ρ (measured, run RBG), no rerun is needed if **log₁₀ q_ρ ≤ m₁ − 0.5: q_ρ ≤ 2.1 at the front maximum
   and ≤ 1.4 at the floor row under B; ≤ 11 and ≤ 7.4 under A** (M 0.17). A lower M from the H run multiplies each bound
   by 10^(0.89 − M). Past it, rerun with scrG.sh (step 3).
2. f(r) − S − M ≥ log₁₀(1.7·10⁻²⁹) + 0.5, the largest B^Ξ on record (R-SCOPE-W m3, estimated). It holds with 2.8 (front maximum) and
   4.6 (floor row) decades to spare. q_ρ and q₀ do not move f.
2a. log₁₀ η₀^♯(q₀) ≥ log₁₀ η₀ + 0.5, with η₀ lem:appc-data's enclosure (S-DATA's estimate, about 10⁻³¹, until it is
   computed) and η₀^♯(q₀) ≥ 2.13·10⁻¹⁸/q₀ at the case row. Holds for q₀ up to about 10¹³. A check, not a B/A criterion:
   η₀^♯'s binding term does not depend on K₃.

**G's present figures** (WP-G1 §3, FLOAT): on the stub alone q_ρ is 3.54 per cell and 13.7 factored. Per cell, B keeps
the floor row only if M ≤ 0.49 (the front maximum, M ≤ 0.67) and A keeps both. Factored, neither keeps the floor row at
any M, and item 3's exit applies. So two things come before the K₃ decision and should be settled before DONE: which
form of R_ρ H takes, and the H run that gives M.
"""),
("""**Provisional on S.** Hold finish until G has run on all four elements, then read the rule again with the full S_F.
""",
"""**Provisional on S, q_ρ and q₀.** Hold finish until G has run on all four elements and WP-G1 §6's G run has given the
definitive q_ρ and q₀, then read the rule again.
"""),
("""| 2 | 1 holds | `python3 -I S/rk3dec/code_fix/grho.py $RUN`; owner's `python3 $P/wpd.py verify $RUN`; refine.log `cases.1A.k3_upper`; `python3 $P/wpd.py k3at $RUN 1A --sb 3e-4 --mu 1e-5 --theta θ` for θ = 5/8, 11/16, 3/4 | nothing (verify's own log, if any) | grho.py exit 0; verify 0 problems; k3at finite; k3at at `--sb 1e-4 --theta 11/16` equal to refine.log's k3_upper and below 21,332.03 (wpd's selftest makes the same comparison) | — |
| 3 | 2 | the rule above; if the row or K₃ differ from Bhighr's, `eval/scr.sh` (a copy of S/k3dec/eval) with a table from S/k3dec/tools/mktables.py (35 min, 4 CPU-min) | eval outputs only | rule items 1, 2 | — |
""",
"""| 2 | 1 holds | `python3 -I S/rk3dec/code_fix/grho.py $RUN`; owner's `python3 $P/wpd.py verify $RUN`; refine.log `cases.1A.k3_upper`; `python3 $P/wpd.py k3at $RUN 1A --sb 3e-4 --mu 1e-5 --theta θ` for θ = 5/8, 11/16, 3/4 | nothing (verify's own log, if any) | grho.py exit 0; verify 0 problems; k3at finite; k3at at `--sb 1e-4 --theta 11/16` equal to refine.log's k3_upper and below 21,332.03 (wpd's selftest makes the same comparison) | — |
| 2g | 2 | q_ρ, q₀, provisional: copy config.json, levels/ and every chunk whose sha256 equals its .sha256 into a new directory outside S/wpdp (as S/wpg1/p1Acopy); in S/wpg1, diag_store.py on the copy (13 CPU-s) and G with NAMES=0,phi at K = 50 as WP-G1 §3's store run (300–400 CPU-s, 600–700 with per-cell R_ρ); q = G's value over the case file's, in the form rowc passes to H | the copy and G's outputs only, outside S/wpdp | store digest equal before and after; SHA256SUMS verifies | delete the copy and outputs |
| 3 | 2, 2g | the rule above; if the row or K₃ differ from Bhighr's, `eval/scr.sh` (a copy of S/k3dec/eval) with a table from S/k3dec/tools/mktables.py; if log₁₀ q_ρ is past item 1's bound, `eval/scrG.sh B θ split SUF q_ρ q₀` (a copy of S/rk3dec/eval with code_fix/levelM_pf7c_rrow.py) (each 35 min, 4 CPU-min) | eval outputs only | rule items 1, 2, 2a | — |
"""),
("""| 5.9 | 5.8 | the float budget check: R-WP-PROV's pass (its steps 1–7: digest, K₃ per row, 𝔰₁^Ξ, F, G, the H run), giving the full S_F and the M2 gap; then the rule again | R-WP-PROV's pass_k outputs, outside RUN | rule items 1, 2 | delete pass_k |
""",
"""| 5.9 | 5.8 | the float budget check: R-WP-PROV's pass (its steps 1–7: digest, K₃ per row, 𝔰₁^Ξ, F, G, the H run), giving the full S_F and the M2 gap, and WP-G1 §6's G run with rowc hconv, giving the definitive q_ρ, q₀; then the rule again | R-WP-PROV's pass_k and G's GO outputs, outside RUN | rule items 1, 2, 2a | delete pass_k, GO |
"""),
("""by any excess of F over 2.30 and of the full S_F over 0.86; against the case target, −21.0.
""",
"""by any excess of F over 2.30 and of the full S_F over 0.86, and by log₁₀ q_ρ once H takes G's R_ρ; against the case
target, −21.0.
"""),
("""DONE; (2,2)'s 𝒢^Φ, due today; an evaluator run at the k3at K₃ if the row is not (0.6875, 0.8); and, to replace M's worst
case, the H run with S_F and the k3at K₃ together, which no one has scheduled.
""",
"""DONE; an evaluator run at the k3at K₃ if the row is not (0.6875, 0.8); to replace M's worst case, the H run with S_F
and the k3at K₃ together, which no one has scheduled; and a decision on which form of G's R_ρ (per cell or factored) H
takes, which on G's present stub figures alone can settle item 1 before K₃ does.
"""),
("""| @@RBGJOB@@ |
""",
"""| eval/scrG.sh B 0.6875 0.8 RBG 694 694 (code_fix/levelM_pf7c_rrow.py 8c6918a6: R_ρ and R₀ ×694, K₃ 21,380.24) | about 4 CPU-min (34.4 min wall) | 1,056 MB | eval/levelV_s1_4_-2.0_vq_dDK_RBG.json ceb0af9a; eval/xm_RB_RBG.txt 32b039bf |
"""),
]
for a, b in E:
    n = t.count(a)
    if n != 1:
        sys.exit('edit not unique (%d): %r' % (n, a[:80]))
    t = t.replace(a, b)
open(P, 'w', encoding='utf-8').write(t); print('applied', len(E))
