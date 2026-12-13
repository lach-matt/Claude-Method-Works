p='review_draft.md'; t=open(p,encoding='utf-8').read()
E=[]
E.append(("""numbers below are those of notes/reports/K3-DEC.md. Written 13 Dec 2026, 04:30–@@END@@ UTC. S is the scratchpad.
""","""numbers below are those of notes/reports/K3-DEC.md. Written 13 Dec 2026, 04:30–07:45 UTC. S is the scratchpad.

**PARTIAL.** Stopped at the coordinator's request at 07:35 UTC: the author concluded the paper at its merged text at
07:34 UTC, and the K₃ decision is closed as open work. All eight checks of the brief and the coordinator's three added
questions were done and are answered below. Not reached: a last read-through of the review against the fixed copy;
updating the fixed copy's §1 summary for R-WP-F1 (its §6–§8 carry it); the θ 5/8 rows with s_ρ (not run); rt3 at the
front maximum, which the evaluator does not print. Read in part only: levelM_pf7c.py (265be42a) at the lines cited
(K₃ entry l.2424–2429, the row tables l.2706, s1 l.2671–2680, les and lrs l.2416–2422, η₀^♯ and rt1–rt3 l.2755–2790);
wpd.py (15288c29) at l.146–160, 390–412 and 685–733; R-WP-G1, WP-G1 and R-WP-F1 at the lines cited. Read in full:
K3-DEC's report, optcost.py, striptree2.py and contraction.py. Not read: chapters/87-ten-l5.md and proofs/P-APPC2.md
beyond grep lines, as the brief requires. No job of mine was running at the stop.
"""))
E.append(("""| tools/cpy.py, cpy2.py: copy complete chunks (sha256 checked before and after) | < 5 s | small | copy/ (82 L00 chunks, L00, three gphi records) |
| tools/cen.py: census and k3 recomputation, 80 then 82 chunks | about 40 s each | < 300 MB | cen.json 65984e49, cen.npz 4a0b0e42 (80-chunk run kept as cen_80.*) |""",
"""| tools/cpy.py, cpy2.py: copy complete chunks (sha256 checked before and after) | < 5 s | small | copy/ (all 96 L00 chunks, L00, L01 and its chunks c0 and c1, all four gphi records) |
| tools/cen.py: census and k3 recomputation, 80, 82 and 96 chunks | about 26–40 s each | < 300 MB | cen.json 97608634, cen.npz 597ca9c0 (2,880 cells; the 80- and 82-chunk runs kept as cen_80.*, cen_82.*) |"""))
E.append(("""| model/conv.py, striptree2_rk.py, optcost_rk.py (K3-DEC's model, my census) | 5.2 CPU-s | 111 MB | model/striptree2_rk.json 18ded7fa, optcost_rk.json 15aa9450 |""",
"""| eval/scrS.sh B 0.6875 0.8 RBS 1 1 8.7 1e5 (code_fix/levelM_pf7c_rs.py d00b16d0: s_ρ ×8.7, s_η0 ×10⁵, K₃ 21,380.24) | about 4 CPU-min (26.2 min wall) | about 1,056 MB | eval/levelV_s1_4_-2.0_vq_dDK_RBS.json c1f997a5; eval/xm_RB_RBS.txt ca4316ba |
| g1/lev1.py, g1/lev1b.py: level 1's first two chunks against their parents | < 2 s each | small | g1/lev1.json caddf483 |
| model/conv.py, striptree2_rk.py, optcost_rk.py (K3-DEC's model, my census of 2,880 cells) | about 30 CPU-s | 111 MB | model/census_rk.npz dffbf67b, striptree2_rk.json 4bf889d0, optcost_rk.json c8b0b918 (the 2,480-cell run kept as model/82_*) |"""))
E.append(("""| eval/scrG.sh (runs it), eval/scr.sh (a copy of K3-DEC's) | 2714a938, 6bd48042 |
| eval/K3_B.json; levelV RB, RL, RBG | 3dc806cd; 556a9ad6, 6b333af5, ceb0af9a |
| eval/xm_RC7cr_RB.txt, xm_RC7cr_RL.txt, xm_Bhighr_RB.txt, xm_RB_RBG.txt | 9f1fd0b4, 0deb189c, 8de3be81, 32b039bf |
| cen.json, cen.npz (2,480 cells) | 65984e49, 4a0b0e42 |""",
"""| code_fix/levelM_pf7c_rs.py (levelM_pf7c_rrow.py with PF_SRHO, PF_SETA0) | d00b16d06730fe010dff1138d24adc08 |
| eval/scrS.sh (runs it), eval/scrG.sh (runs rrow), eval/scr.sh (a copy of K3-DEC's) | 1d990693, 2714a938, 6bd48042 |
| eval/K3_B.json; levelV RB, RL, RBG, RBS | 3dc806cd; 556a9ad6, 6b333af5, ceb0af9a, c1f997a5 |
| eval/xm_RC7cr_RB.txt, xm_RC7cr_RL.txt, xm_Bhighr_RB.txt, xm_RB_RBG.txt, xm_RB_RBS.txt | 9f1fd0b4, 0deb189c, 8de3be81, 32b039bf, ca4316ba |
| cen.json, cen.npz (2,880 cells) | 97608634, 597ca9c0 |"""))
E.append(("""| g1/lev1.py, g1/lev1.json | db26e4a8, @@LEV1MD5@@ |
| model/conv.py, striptree2_rk.py, optcost_rk.py; striptree2_rk.json, optcost_rk.json | 9e75c3ab, 3d470997, da19927b; 18ded7fa, 15aa9450 |""",
"""| g1/lev1.py, g1/lev1b.py, g1/lev1.json | db26e4a8, 3d11f943, caddf483 |
| model/conv.py, striptree2_rk.py, optcost_rk.py; census_rk.npz, striptree2_rk.json, optcost_rk.json | 9e75c3ab, 3d470997, da19927b; dffbf67b, 4bf889d0, c8b0b918 |"""))
E.append(("""| fix/edits1.py, edits2.py, edits3.py (the scripted part""","""| fix/edits1.py, edits2.py, edits3.py, edits4.py (the scripted part"""))
E.append(("""| 7d226362, 4d1e527b, 965e1c9c |""","""| 7d226362, 4d1e527b, 965e1c9c, @@E4MD5@@ |"""))
for o,n in E:
    c=t.count(o); assert c==1,(c,o[:90]); t=t.replace(o,n)
open(p,'w',encoding='utf-8').write(t); print('ok',len(E))
f='K3-DEC.fixed.md'; u=open(f,encoding='utf-8').read()
o="**Fixed copy (R-K3-DEC, 13 Dec 2026, about 05:30 UTC).**"
assert u.count(o)==1
u=u.replace(o,"**Fixed copy (R-K3-DEC, 13 Dec 2026, 05:30–07:45 UTC; PARTIAL: §6–§8 carry R-WP-F1's s_ρ and s_η0, §1 does not).**")
open(f,'w',encoding='utf-8').write(u)
