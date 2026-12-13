# R-K3-DEC: s_rho / s_eta0 edits to the review draft (after R-WP-F1 and run RBS)
p='review_draft.md'; t=open(p,encoding='utf-8').read()
E=[]
# verdict
E.append(("the census, k3 recomputed bit\nfor bit from the stored letters (now on 2,480 cells, including chunks K3-DEC did not read)",
          "the census, k3 recomputed bit\nfor bit from the stored letters (now on all 2,880 cells of level 0, including chunks K3-DEC did not read)"))
E.append(("""  H run brings the M2 term down (M7). This is the answer to the coordinator's added questions, in the section on WP-G1
  below.
""","""  H run brings the M2 term down (M7). This is the answer to the coordinator's added questions, in the section on WP-G1
  below.
- s_ρ and s_η0 (R-WP-F1; the coordinator's third question). Items 1 and 2 of the rule do not contain s_η0, and s_ρ at
  8.7 times the stub leaves f and ϱ_t unchanged on the θ 11/16 B line (measured, run RBS). s_η0 enters only the data
  check 2a, which can be read conditionally: the rule need not wait for WP-F2. Section on s_η0 below.
"""))
# check table
E.append(("| reproduced at 2,416 cells (c0–c79) and again at 2,480 (c0–c81); every figure",
          "| reproduced at 2,416 cells (c0–c79), at 2,480 (c0–c81) and on the complete level 0, 2,880 cells (c0–c95, 06:54 UTC); every figure"))
E.append(("| equal to stored k3_1A at 2,480 of 2,480 cells, bit for bit, including c79–c81, which K3-DEC did not read |",
          "| equal to stored k3_1A at 2,880 of 2,880 cells, bit for bit, including c79–c95, which K3-DEC did not read |"))
E.append(("| exactly: 280 = 80 + 80 + 80 + 40 at 2,480 cells,",
          "| exactly: 320 = 4 × 80 on the complete level 0 (280 = 80 + 80 + 80 + 40 at 2,480 cells),"))
E.append(("""| added: 𝒢^ρ with all four records |""",
"""| added: s_ρ and s_η0 in the evaluator (R-WP-F1) | run RBS (code_fix/levelM_pf7c_rs.py, s_ρ ×8.7 and s_η0 ×10⁵ on the B line): f and ϱ_t unchanged at all twelve x; rt3 3.18 decades above ϱ at x 0.95 (4.12 in RB); η₀^♯'s third term binds (−18.29 against −17.66), rt1 unchanged. Section on s_η0 |
| added: 𝒢^ρ with all four records |"""))
# M7
E.append(("""**M7. The rule's ϱ_t rests on the case file's row constants (l.355–359; §5's evaluator runs).**""",
          """**M7. The rule's ϱ_t rests on the case file's row constants and the evaluator's s_ρ (l.355–359; §5's evaluator runs).**"""))
E.append(("""0.65 at the floor row, give 0.33 and 0.15 decade before the 0.5 margin is touched. So the rule as written can keep B
(or choose A) where the chain's own ϱ_t leaves no 0.5 margin.
*Fix:* inputs q_ρ and q₀ (G's R_ρ and R₀ over the case file's, in the form H takes); item 1 read with q_ρ, without a
rerun if log₁₀ q_ρ ≤ m₁ − 0.5, else with code_fix/levelM_pf7c_rrow.py through eval/scrG.sh; item 2a for η₀^♯; a
provisional G run on a copy in step 2 and the definitive one at step 5.9.""",
"""0.65 at the floor row, give 0.33 and 0.15 decade before the 0.5 margin is touched. So the rule as written can keep B
(or choose A) where the chain's own ϱ_t leaves no 0.5 margin. s_ρ enters the same way through rt3 = log(𝔰₁/(4 s_ρ)),
and R-WP-F1 puts H's s_ρ at 8.7 times the evaluator's stub; on the θ 11/16 B line that does not bind (run RBS), but it
is an input the rule must carry.
*Fix:* inputs q_ρ and q₀ (G's R_ρ and R₀ over the case file's, in the form H takes) and q_s (H's s_ρ over the stub);
item 1 read with them, without a rerun if log₁₀ q_ρ ≤ m₁ − 0.5 and q_s ≤ 8.7 at θ 11/16, else with
code_fix/levelM_pf7c_rs.py through eval/scrS.sh; item 2a for η₀^♯, conditional on s_η0; a provisional G run on a copy
in step 2 and the definitive one at step 5.9."""))
# WP-G1 section
E.append(("""  whose binding term does not depend on K₃, so it cannot decide between B and A;""",
          """  whose binding term does not depend on K₃ (with the case file's s_η0; the next section takes s_η0 up), so it cannot
  decide between B and A;"""))
E.append(("""   and η₀^♯(q₀) ≥ η₀^♯(1)/q₀. On S-DATA's estimate it holds for q₀ up to about 10¹³; it is a check, not a B/A criterion.
""","""   and η₀^♯(q₀) ≥ η₀^♯(1)/q₀. On S-DATA's estimate it holds for q₀ up to about 10¹³; it is a check, not a B/A criterion,
   while s_η0 is the case file's (next section).
"""))
# rule inputs
E.append(("""- ϱ_t(r), f(r): the evaluator at the row r with a table scaled to K₃(θ_r) and R_ρ, R₀ times q_ρ, q₀
  (code_fix/levelM_pf7c_rrow.py; FLOAT).""",
"""- q_s = the s_ρ H will take (F1c's cinf_k.json, R-WP-F1 l.463) over the evaluator's 4.109·10⁹: 8.7 on R-WP-F1's
  3.586·10¹⁰ (FLOAT); lower if PORT-B's upper end of R per cell is run first; 1 if H keeps the stub.
- s_η0: no producer yet (WP-F2); the case file's 3.328·10⁸ until then. It enters item 2a only.
- ϱ_t(r), f(r): the evaluator at the row r with a table scaled to K₃(θ_r), R_ρ, R₀ times q_ρ, q₀ and s_ρ times q_s
  (code_fix/levelM_pf7c_rs.py; FLOAT)."""))
E.append(("""1. ϱ_t(r) + 23.92 − F − S − M ≥ 0.5, ϱ_t taken with q_ρ.""",
          """1. ϱ_t(r) + 23.92 − F − S − M ≥ 0.5, ϱ_t taken with q_ρ, q₀ and q_s."""))
E.append(("""   by 10^(0.89 − M). Past it, rerun with scrG.sh (step 3).
""","""   by 10^(0.89 − M). The bound stands for q_s ≤ 8.7 on the θ 11/16 line (run RBS; rt3 contains neither r nor R_ρ, so
   ϱ_t(q_ρ, q_s) ≥ ϱ_t(1, 1) − log₁₀ q_ρ there). Past it, or at another θ with q_s > 1, rerun with scrS.sh (step 3).
"""))
E.append(("""2a. log₁₀ η₀^♯(q₀) ≥ log₁₀ η₀ + 0.5, with η₀ lem:appc-data's enclosure (S-DATA's estimate, about 10⁻³¹, until it is
   computed) and η₀^♯(q₀) ≥ 2.13·10⁻¹⁸/q₀ at the case row. Holds for q₀ up to about 10¹³. A check, not a B/A criterion:
   η₀^♯'s binding term does not depend on K₃.
""","""2a. log₁₀ η₀^♯ ≥ log₁₀ η₀ + 0.5, with η₀ lem:appc-data's enclosure (S-DATA's estimate, about 10⁻³¹, until it is
   computed) and η₀^♯ = min(𝔰₁/2, (r/2)/(q₀R₀ + r_M0), 𝔰₁/(4 s_η0)). With the case file's s_η0 the middle term binds,
   η₀^♯ ≥ 2.13·10⁻¹⁸/q₀ whatever K₃, and 2a holds for q₀ up to about 10¹³. **Conditional on s_η0 ≤ 𝔰₁(r)/(4·10^0.5·η₀)**,
   about 3·10²³ at the front maximum on the B line (1.8·10²² at R-SCOPE-W's maxlev 𝔰₁): check that one inequality when
   WP-F2 gives s_η0. Above q₀·𝔰₁(r)/(8.5·10⁻¹⁸) (4.4·10¹⁰ at the front maximum, 2.6·10¹² at the floor row, q₀ = 1) the
   third term binds and η₀^♯ falls as 1/K₃; above the 2a bound, 2a becomes a K₃ criterion and item 3 takes the loosest
   tolerance at which it holds as well. Items 1 and 2 do not contain s_η0 (run RBS).
"""))
E.append(("""**Provisional on S, q_ρ and q₀.** Hold finish until G has run on all four elements and WP-G1 §6's G run has given the
definitive q_ρ and q₀, then read the rule again.""",
"""**Provisional on S, q_ρ, q₀, q_s and s_η0.** Hold finish until G has run on all four elements and WP-G1 §6's G run has
given the definitive q_ρ and q₀, then read the rule again with q_s from F1c's cinf_k.json. s_η0 closes 2a when WP-F2
reports; it does not hold up items 1 and 2."""))
E.append(("""   saves the row: change the row or refine F and G.
""","""   saves the row: change the row or refine F and G (through q_ρ: per-cell rows for H or more refinement of the store;
   through q_s: PORT-B's upper end of R per cell).
"""))
# procedure
E.append(("""q = G's value over the case file's, in the form rowc passes to H |""",
          """q = G's value over the case file's, in the form rowc passes to H; q_s = s_ρ of F1c's cinf_k.json over 4.109·10⁹; s_η0 from WP-F2 if it has reported |"""))
E.append(("""if log₁₀ q_ρ is past item 1's bound, `eval/scrG.sh B θ split SUF q_ρ q₀` (a copy of S/rk3dec/eval with code_fix/levelM_pf7c_rrow.py) (each 35 min, 4 CPU-min)""",
          """if log₁₀ q_ρ is past item 1's bound or q_s > 8.7, `eval/scrS.sh B θ split SUF q_ρ q₀ q_s q_η` (a copy of S/rk3dec/eval with code_fix/levelM_pf7c_rs.py; q_η = s_η0/3.328·10⁸, 1 until WP-F2) (each 35 min, 4 CPU-min)"""))
E.append(("""and WP-G1 §6's G run with rowc hconv, giving the definitive q_ρ, q₀; then the rule again |""",
          """and WP-G1 §6's G run with rowc hconv, giving the definitive q_ρ, q₀; q_s from F1c; s_η0 from WP-F2 for 2a; Σ^Π on store cells only with the clamped provider (R-WP-PROV2); then the rule again |"""))
E.append(("""and a decision on which form of G's R_ρ (per cell or factored) H
takes, which on G's present stub figures alone can settle item 1 before K₃ does.""",
"""and a decision on which form of G's R_ρ (per cell or factored) H
takes, which on G's present stub figures alone can settle item 1 before K₃ does. s_η0 from WP-F2 is not needed to read
items 1 and 2, only to close 2a."""))
for o,n in E:
    c=t.count(o); assert c==1,(c,o[:90]); t=t.replace(o,n)
open(p,'w',encoding='utf-8').write(t); print('review:',len(E),'edits')
