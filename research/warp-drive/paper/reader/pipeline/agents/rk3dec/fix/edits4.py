# R-K3-DEC: s_rho / s_eta0 edits to the fixed copy (after R-WP-F1 and run RBS)
p='K3-DEC.fixed.md'; t=open(p,encoding='utf-8').read()
E=[]
E.append(("""  multiplied by q_ρ and q₀ (S/rk3dec/code_fix/levelM_pf7c_rrow.py, PF_RRHO and PF_RR0; at 1 and 1 it is the evaluator
  run here). At (0.6875, 0.8) under B with q_ρ = q₀ = 1 the Bhighr run gives them. [R-K3-DEC]""",
"""  multiplied by q_ρ and q₀ and s_ρ by q_s (S/rk3dec/code_fix/levelM_pf7c_rs.py, PF_RRHO, PF_RR0 and PF_SRHO; at 1, 1
  and 1 it is the evaluator run here). At (0.6875, 0.8) under B with q_ρ = q₀ = q_s = 1 the Bhighr run gives them.
  [R-K3-DEC]"""))
E.append(("""  (factored by default, per cell if H is given per-cell rows). FLOAT.
""",
"""  (factored by default, per cell if H is given per-cell rows). FLOAT.
- q_s [R-K3-DEC, added after R-WP-F1]: the s_ρ H will take (F1c's cinf_k.json, R-WP-F1 l.463) over the evaluator's
  4.109·10⁹. R-WP-F1 gives 3.586·10¹⁰ with the k₁ the text prescribes, so q_s = 8.7 (FLOAT); an upper end of R per cell
  in PORT-B (about 175 CPU-s, R-WP-F1) would lower it. 1 if H keeps the stub.
- s_η0 [R-K3-DEC, added after R-WP-F1]: no producer yet (WP-F2 is building one); the case file's 3.328·10⁸ until then.
  It enters item 2a only.
"""))
E.append(("""1. ϱ_t(r) − log₁₀ B₃ − F − S − M ≥ 0.5, i.e. ϱ_t(r) + 23.92 − F − S − M ≥ 0.5.
""",
"""1. ϱ_t(r) − log₁₀ B₃ − F − S − M ≥ 0.5, i.e. ϱ_t(r) + 23.92 − F − S − M ≥ 0.5 (ϱ_t at q_ρ, q₀ and q_s [R-K3-DEC]).
"""))
E.append(("""2a. [R-K3-DEC] log₁₀ η₀^♯(q₀) ≥ log₁₀ η₀ + 0.5, with η₀ the enclosure of lem:appc-data (S-DATA's estimate, about 10⁻³¹,
   until it is computed) and η₀^♯(q₀) ≥ η₀^♯(1)/q₀ (2.13·10⁻¹⁸/q₀ at the case row). It holds for q₀ up to about 10¹³ on
   S-DATA's estimate. It is a check, not a B/A criterion: η₀^♯'s binding term does not depend on K₃.
""",
"""2a. [R-K3-DEC] log₁₀ η₀^♯ ≥ log₁₀ η₀ + 0.5, with η₀ the enclosure of lem:appc-data (S-DATA's estimate, about 10⁻³¹,
   until it is computed) and η₀^♯ = min(𝔰₁/2, (r/2)/(q₀R₀ + r_M0), 𝔰₁/(4 s_η0)). With the case file's s_η0 the middle
   term binds: η₀^♯ ≥ 2.13·10⁻¹⁸/q₀ at the case row whatever K₃, and 2a holds for q₀ up to about 10¹³. s_η0 has no
   producer yet, so 2a is read conditionally: it holds if also s_η0 ≤ 𝔰₁(r)/(4·10^0.5·η₀), about 3·10²³ at the front
   maximum on the B line (1.8·10²² at R-SCOPE-W's maxlev 𝔰₁); check that one inequality when WP-F2 gives s_η0. Items 1
   and 2 do not contain s_η0 (run RBS, s_η0 ×10⁵, left f and ϱ_t unchanged at every x), so the rule does not wait for
   WP-F2. If s_η0 exceeds q₀·𝔰₁(r)/(8.5·10⁻¹⁸) (4.4·10¹⁰ at the front maximum, 2.6·10¹² at the floor row, at q₀ = 1) the
   third term binds and η₀^♯ falls as 1/K₃, B's 0.72–0.75 decade below A's; if it exceeds the 2a bound, 2a becomes a K₃
   criterion and item 3 takes the loosest tolerance at which 2a holds as well.
"""))
E.append(("""gives M. After any retol, run G again on a new copy before reading the rule again: a retol refines more leaves, which can
only lower the store's part of q_ρ.
""",
"""gives M. After any retol, run G again on a new copy before reading the rule again: a retol refines more leaves, which can
only lower the store's part of q_ρ.

**s_ρ** [R-K3-DEC, after R-WP-F1]. s_ρ enters ϱ through rt3 = log(𝔰₁/(4 s_ρ)) (levelM_pf7c.py l.2767), which falls
with K₃ through 𝔰₁. At q_s = 8.7 on the B line (θ 11/16, split 0.8) f and ϱ_t are unchanged at all twelve x (computed,
S/rk3dec/eval run RBS): rt3 stays 3.18 decades above ϱ at x 0.95. rt3 contains neither r nor R_ρ, and q_ρ lowers only
rt2, by at most log₁₀ q_ρ, so the q_ρ bounds above stand for q_s ≤ 8.7 on that line: ϱ_t(q_ρ, q_s) ≥ ϱ_t(1, 1) −
log₁₀ q_ρ. At another θ (the θ 5/8 rows' 𝔰₁ is about 2.8 times smaller, estimated) or a larger q_s, rerun with q_s (§7
step 3).
"""))
E.append(("""   to 4,095. So if condition 1 fails even with M = max(0, 0.174 − g), no K₃ option saves the row: change the row or
   refine F and G instead.
""",
"""   to 4,095. So if condition 1 fails even with M = max(0, 0.174 − g), no K₃ option saves the row: change the row or
   refine F and G instead. [R-K3-DEC] Through q_ρ the remedy is per-cell rows for H or more refinement of the store;
   through q_s, PORT-B's upper end of R per cell.
"""))
E.append(("""  store digest equal before and after; SHA256SUMS verifies. The definitive values come from WP-G1 §6 at step 5.9.
""",
"""  store digest equal before and after; SHA256SUMS verifies. The definitive values come from WP-G1 §6 at step 5.9.
- q_s [R-K3-DEC]: s_ρ from F1c's cinf_k.json over 4.109·10⁹ (R-WP-F1's 3.586·10¹⁰ gives 8.7). s_η0: WP-F2's value
  once it exists; until then item 2a is read conditionally (§6).
"""))
E.append(("""- If the row's θ or K₃ differs from Bhighr's, or log₁₀ q_ρ is past §6's bound, rerun the evaluator in a copy: S/k3dec/eval/scr.sh
  with a table scaled to the k3at value (S/k3dec/tools/mktables.py), or S/rk3dec/eval/scrG.sh with q_ρ and q₀ as its
  fifth and sixth arguments: about 35 min wall, 4 CPU-min. [R-K3-DEC]
""",
"""- If the row's θ or K₃ differs from Bhighr's, or log₁₀ q_ρ is past §6's bound, or q_s is above 8.7, rerun the evaluator
  in a copy: S/k3dec/eval/scr.sh with a table scaled to the k3at value (S/k3dec/tools/mktables.py), or
  S/rk3dec/eval/scrS.sh with q_ρ, q₀, q_s and q_η (s_η0 over 3.328·10⁸; 1 until WP-F2) as its fifth to eighth arguments
  (code_fix/levelM_pf7c_rs.py): about 35 min wall, 4 CPU-min. [R-K3-DEC]
"""))
E.append(("""   which gives the full S_F and the M2 gap, and WP-G1 §6's G run with rowc, which gives the definitive q_ρ and q₀; then
   the rule of §6 again; then finish. [R-K3-DEC: G added]
""",
"""   which gives the full S_F and the M2 gap, and WP-G1 §6's G run with rowc, which gives the definitive q_ρ and q₀; q_s
   from F1c's cinf_k.json, and s_η0 from WP-F2 for item 2a if it has reported; then the rule of §6 again; then finish.
   Runs that evaluate Σ^Π on store cells need the clamped provider (R-WP-PROV2), or they fail closed (R-WP-F1).
   [R-K3-DEC: G, q_s, s_η0 and the clamp added]
"""))
E.append(("""   cell, 13.7 factored) remains whatever the store does.
""",
"""   cell, 13.7 factored) remains whatever the store does.
8. **s_ρ and s_η0** [R-K3-DEC, after R-WP-F1]. R-WP-F1 finds s_ρ = 3.586·10¹⁰ with the text's k₁, 8.7 times the
   evaluator's stub (FLOAT), and no producer for s_η0 (WP-F2 is building one). Neither moves the rule on the B line at
   θ 11/16: with s_ρ ×8.7 and s_η0 ×10⁵ together, f and ϱ_t are unchanged at all twelve x (computed, S/rk3dec/eval run
   RBS). s_η0 enters item 2a only, which is read conditionally until WP-F2 reports; s_ρ is read through q_s, and the
   θ 5/8 rows have not been run with it. Σ^Π on store cells needs the clamped provider (R-WP-PROV2).
"""))
for o,n in E:
    c=t.count(o); assert c==1,(c,o[:80]); t=t.replace(o,n)
open(p,'w',encoding='utf-8').write(t); print('fixed copy:',len(E),'edits')
