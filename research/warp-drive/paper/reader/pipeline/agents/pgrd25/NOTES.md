# P-GRD25 notes (writer of round 25)

Start 2026-12-05. HEAD 96871520, branch ccr-af9edcf6-9a60sz. Chapter 87: 11,019 lines, md5 35af5ea3.
Task: SCOPE-H recommendations 1 and 2 (Z1 at both levels; S_M levers SMR, YCOL at level four), one section.
04:12 Evaluator copied: pgrd25/levelJ.py (md5 54f24f8c = scopeh's, with SH_CSTAR), runJ.sh and chainR.sh (G -> pgrd25), targets.py,
  cmpH.py, capcheck.py; base/ = round 24's records (_w5s); scope/ = the scope's records (for comparison only).
04:12 chain A (bg bzw97y5b6, timeout 94 min): L6 _ZC (SH_ROT=1 SH_CSTAR=0.375) s1 D_A 1e-5, s2 D_A 3e-5, s1 D* 1e-6, s2 D* 3e-6.

04:23 chain A failed: levelJ imports ceq (line 626) from its own directory; copied scopeh/ceq.py.
Killed chain A by exact PIDs (27810 timeout, 27811 chainR, 28866 levelJ). Relaunching.

## 04:37 chain A job 1 done
- L6 s1 u*=-2.0 _ZC (SH_ROT=1 SH_CSTAR=0.375): mm -26.50056 (identical to scope/ ZC record, -26.500563).
  Baseline with c_* at u*: scope/ C record -26.70968 -> gain +0.2091. (base/ w5s without c_*: -26.7064.)

## 04:50 evaluator change (levelJ.py 54f24f8c -> f8fc0999; the old copy kept as levelJ_54f24f8c.py)
- Finding: in the scope's ZSC record (s1 L4 -2.0) the Y_1 option chosen has u ~ 87-121 while u_M ~ 750-1000, so the
  evaluator's part with rho of Y_1, 7 sqrt([2|dg|^2 v^6 R^-3]/u) sig, is ~3x the old Y'^l_1: the unconstrained choice
  is NOT a pointwise minimum for r_M. The theorem holds for any choice (the bound holds option by option), but
  containment of r_M (and so eta, A, B) needs Y' <= Y'^l_1.
- Change, confined to the N = 4 SH_SM block (level six untouched): SH_YCON=1 (default 0) admits only the options whose
  evaluator part with rho is <= the old one (that bound is >= the text's, so such a choice is admissible in the text);
  PATT[mu]['shycon'] records, at x = XD, log10 max over faces of (new part with rho)/(old), in the evaluator's form and
  in the text's form (c_1 (dg^1)^2), and the share of faces with the new option. SH_YCON added to the env record.

## 05:05 coordinator's rule: oom_score_adj 800 on every evaluator job
- Set 800 on the running chain A processes (my own PIDs 29206, 29207, 29208, 1147, 1148, 1149; children inherit it).
- runJ.sh now writes 800 to its own oom_score_adj (and the autogroup) before nice -n 19 python3; chainR.sh writes it too
  (both edited with sed -i, a new inode, so the running shells are unaffected). Every later launch also starts with
  `echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj;`.
- Chain A job 2 (L6 s2 D_A -2.0): -24.3864 against -24.5201 (base w5s; c_* does not move this case): +0.1337, the scope's
  +0.134. NB the scope's case order in its gain tables is s1 D_A, s2 D_A, s1 D*, s2 D*; its target table is (1,D_A),
  (2,D*), (1,D*), (2,D_A).

## 05:35 section wrapped, merged on a scratch tree; chain B launched
- src_section.txt -> wrap.py -> sec_wrapped.txt (388 lines incl. heading; lines <= 120; 7 proofs, 7 QED). Fixed a
  tautology in the proof of lem rot (b): now "lambda_M |nabla Psi|^2 = lambda_M k_par (c+k') Om^2 |nabla Psi|^2, as
  k_par (c+k') Om^2 = 1". Split two long displays (transport; P_V on its own line).
- Pointer line shortened to 112 chars: "[[sec:tl5-hfomega]] sharpens the zeroth-order step and the products
  ([[thm:tl5-hfomega4]], [[thm:tl5-hfomega]])." (the longer "of level four" version was 126).
- HEAD now 3cd5e417 (R-RIG-AUD1 review note only); chapter 87 unchanged (md5 35af5ea3, 11019 lines).
- Merged (mtree/): lint --chapters 0 hits (5482 labels); assemble --check 0 problems; in-memory check [] 0.
  Section 57.41; Lemmas 57.319-57.323 (rot, zero, transport, fam, mixed); Definition 57.324; Theorems 57.325 (hfomega4),
  57.326 (hfomega); Remark 57.327; displays (57.229)-(57.236). Chapter 11,409 lines; pointer 87:11020, blank 11021,
  section 87:11022-11409 (388 lines).
- Chain B (ZSY: SH_ROT SH_SM SH_SMR SH_YCOL SH_YCON SH_CSTAR=0.375, level four, 4 cases) launched in background
  bjvok56do, waiting on chain A's chainR PID 29208, timeout 5900 s.

## 05:38 chain A done (level six, ZC = SH_ROT=1 SH_CSTAR=0.375), all four rc 0
- s1 D_A -26.50056 (= scope ZC to all digits) on -26.70968 (scope C record, c_* at u*): +0.2091 (on -26.7064 w/o c_*: +0.2059)
- s2 D_A -24.3864 on -24.5201: +0.1337;  s1 D* -35.6787 on -35.7435: +0.0648 (optimum moved: x 0.95->0.4, s1 1.31e-4 ->
  5.21e-5, t1 0.0043 -> 0.00129, t2 0.1 -> 0.03);  s2 D* -30.9567 on -30.9857: +0.0290 (optimum unmoved).
- s_* binds in all four; closing - s_* 2.851 / 2.174 / 5.260 / 4.518 decades (round 24: 2.892 / 2.252 / 4.875 / 4.534).
- a_CSh_sup (log10 C_S^h at its sup against C_S^l): -0.044 -> -0.424, -0.027 -> -0.455, -0.066 -> -0.540, -0.045 -> -0.603.
- Chain B started 05:37:32 (job 1: L4 s1 D_A ZSY).

## 05:46 chain B job 1 (L4 s1 D_A -2.0 1e-05, ZSY admissible), rc 0, 8.4 min
- -20.2966 on -20.5444: +0.2478 (scope's free ZS -20.161, +0.384: admissibility costs 0.136 here).
- closing binds, s_* 0.049 away (round 24: 0.010). Optimum unmoved (th 0.75, t1 0.00187, t2 0.01, sb 1e-4, x 0.08, s1 5.86e-5).
- log10 S_F 14.4662 -> 14.2725; S_M 14.6708 -> 14.3854 (S_M still larger, by 0.113). SMab (q1, q2 terms new; old):
  14.350, 13.279; 14.596, 13.872. With the old S_M at these params: -20.4798.
- shsm (log10 new/old over faces, min/med/max): X1 -0.296/-0.177/-0.028; Y1 -0.462/-0.343/-0.187; X2 -0.293/-0.178/-0.035;
  Y2 -0.575/-0.429/-0.402; Y1 new share 1.0; uY 768-1075.
- shycon: Yp_eval_over_old -0.0052 (<= 0), Yp_text_over_old -0.306, new_share 1.0.
- s1 D_A after (prD): k_rec leads s_*'s sup by 0.062 over C_P0 (C_P0 13.357 -> 13.008; C_1 12.838, k_rec 13.071 unmoved).

## 05:56 chain B job 2 (L4 s2 D_A -2.0 3e-05, ZSY), rc 0, 10.3 min
- -19.3050 on -19.4752: +0.1702 (scope free ZS -19.171, +0.304). Closing binds, s_* 0.058 away (round 24 0.015). Optimum
  unmoved (th 0.6875, t1 0.000561, t2 0.003, sb 1e-4, x 0.12, s1 1.42e-5). log10 S_F 13.3771 -> 13.3170; S_M 13.6395 ->
  13.3948 (S_M larger by 0.078). With the old S_M at these params -19.4549. k_rec leads by 0.167 over C_P0 (11.579 -> 11.198).
- shsm: X1 -0.268/-0.175/-0.018; Y1 -0.462/-0.272/-0.178; X2 -0.287/-0.177/-0.042; Y2 -0.542/-0.433/-0.402; uY 464-649.
- shycon: Yp_eval_over_old -0.021, Yp_text_over_old -0.322, new_share 1.0.

## 06:19 chain B job 3 (L4 s1 D* -1.1 1e-06, ZSY), rc 0, 23.1 min (machine load ~7.5; nice 19 gets ~23% CPU)
- -27.0330 on -27.1496: +0.1166 = the scope's free ZS figure to every printed digit (-27.032981): s_* binds (closing 0.119
  away; scope ZS 0.178), so the admissible choice costs nothing here. Optimum moved as in ZS: x 0.6 -> 0.65, s1 1.71e-4 ->
  1.74e-4, s_flat 3e-4 -> 1e-3. log10 S_F 20.4790 -> 20.4971; S_M 20.6372 -> 20.0528 (free ZS: 19.769). k_rec leads s_*'s
  sup by 0.297 over C_1 (C_P0 0.045 below C_1; C_P0 20.446 -> 20.069). With the old S_M at these params -27.1575.
- shsm: X1 -0.356/-0.029/-0.004; Y1 -0.497/-0.326/-0.182 (free ZS: -0.917/-0.707/-0.600); X2 -0.355/-0.038/-0.004;
  Y2 -1.246/-0.563/-0.413; uY 2488-5760 (free ZS: 169-649).
- shycon: Yp_eval_over_old -0.0052, Yp_text_over_old -0.306, new_share 1.0.
- Decision: the free choice is also a figure of thm:tl5-hfomega4 (it holds for every choice; the evaluator's 𝔜 and 𝔜′
  for the option it takes bound the text's), only without containment. Chain C, after chain B, with my copy and SH_YCON
  off: s1 D_A (should reproduce the scope's ZSC -20.16075) and s2 D_A (scope ZS -19.171). D*: admissible = free (s1).
  chainT.sh = chainR.sh with the per-job timeout JT (the load makes jobs ~2.5x slower than the 30-min cap allows for).

## 06:41 chain B job 4 (L4 s2 D* -1.1 3e-06, ZSY), rc 0, 22.2 min; chain B done. Chain C launched (bg b4y7u21hu)
- -23.9158 on -23.9515: +0.0357 = the scope's free ZS figure to every digit (-23.915800). s_* binds, closing 0.239 away
  (scope ZS 0.298; round 24 0.079). With the old S_M at these params the same -23.9158: the gain is Z1's through s_*.
  Optimum moved: x 0.85 -> 0.8, s1 5.21e-5 -> 4.92e-5, s_flat 3e-4 -> 1e-4, split 0.9 -> 0.95. log10 S_F 17.3638 ->
  17.3389; S_M 17.3550 -> 16.9499. k_rec leads by 0.347 over C_1 (C_P0 0.071 below C_1; C_P0 17.087 -> 16.508).
- shsm: X1 -0.345/-0.020/-0.004; Y1 -0.491/-0.324/-0.185; X2 -0.353/-0.034/-0.004; Y2 -1.052/-0.534/-0.407; uY 1503-3481.
- shycon: Yp_eval_over_old 0 (-5e-16: the constraint is met with equality at some face), Yp_text_over_old -0.301.
- L4 admissible (ZSY): -20.297 / -19.305 / -27.033 / -23.916, gains +0.248 / +0.170 / +0.117 / +0.036.
  Targets (1,D_A),(2,D*),(1,D*),(2,D_A): f/10 -21.297 / -24.916 / -28.033 / -20.305; rho/10 -21.288 / -24.877 / -27.864 / -20.057.
- Chain C: JT=2900 timeout 5900 chainT.sh none: _ZSC (SH_ROT SH_SM SH_SMR SH_YCOL SH_CSTAR=0.375, SH_YCON off) s1 D_A, s2 D_A.

## 06:54 chain C job 1 (L4 s1 D_A free, _ZSC with SH_YCON off), rc 0, 12.0 min
- -20.16075 = the scope's ZSC record: 4,958 common leaves, none differing; 5 leaves added (the shycon record, SH_YCON in env).
  So my copy f8fc0999 with SH_YCON off is the scope's evaluator on this case.

## 07:06 chain C job 2 (L4 s2 D_A free, _ZSC), rc 0, 12.0 min; chain C done. No job of mine running.
- -19.17133 (scope's ZS, run before SH_CSTAR: -19.17136; the 2,028 differing leaves are c_* = 3/8 exact against the old
  c_* (cK 0.001875 vs 0.001889)). Gain on round 24 with c_* (scope C record -19.47516): +0.3038.
- Free choice: Yp_eval_over_old +0.495 (s1) / +0.516 (s2), Yp_text_over_old +0.194 / +0.215: not admissible in either form.
- L4 free: -20.161 / -19.171 / -27.033 / -23.916, gains +0.384 / +0.304 / +0.117 / +0.036 (D*: = the admissible runs).
  Targets free (1,D_A),(2,D*),(1,D*),(2,D_A): f/10 -21.161 / -24.916 / -28.033 / -20.171; rho/10 -20.788 / -24.877 /
  -27.864 / -20.138.

## 07:20 assembled and copied
- Item 3 written (notes_cmp_3.txt), notes reflowed to <= 120 (wrapnotes.py; words checked unchanged; quoted chapter lines
  checked exact). HEAD now 71fce03d (three notes only); fresh tree there merged: lint 0 hits (62 files, 5,482 labels),
  assemble --check 0 problems, in-memory [] 0; merged chapter md5 3fb6278d, 11,409 lines; numbers as before.
- P-GRD25.md: 741 lines, md5 1174a9c78c6e08287f631d0e0d17bd29; section 1-388, Placement 390, Comparison 449, Crosswalk
  722; copied once to proofs/P-GRD25.md. No job of mine running.
