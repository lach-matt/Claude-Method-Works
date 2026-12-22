# SLAB-G notes (started 2026-12-06)
- brief: $S/brief_slabg.txt ; report goes to $S/reader/reports/SLAB-G.md
- status 08:05: sources read (SCOPE-R, ch87 level-4 defs, COMB27, levelM_dz face/SM code, rig5w phi.py face.py, PORT-B items 4-5).
## Plan
1. transcription (TRANSCRIPTION.md here, folded into report)
2. slabg.py core: Fraction geometry tau1=u+kp(v-1/2), tau2=v+k(u+10), k=kp=1/100; exact cell-slab incidence;
   per-slab max of per-cell upper bounds, B&B via provider.refine; options per slab least-ub, o-circle wins ties;
   Fraction sums rounded up. providers: label FLOAT/PROVED; GridFloatProvider = multilinear interpolant of evaluator values.
3. selftest closed form + negative controls (wrong incidence, sign)
4. dump patch of a COPY of levelM_dz.py in $S/slabg/ev/ (symlink ../g0..g0k), run 4 cases restricted to record optima
5. validate leaf by leaf; cost/slack.
## Record optima (XSC, rule 1|-)
(1,DA): th .6875 t1 .005613 t2 .03 r .001 sb 3e-4 mu 1e-5 split .99 s1 1.1637e-4 eta .969 xl .2 lSF 14.6867 lSM 13.6428 SFoi [14.4983,14.8679]
(2,DA): th .75 t1 .001871 t2 .01 r .001 sb 1e-4 mu 3e-5 split .99 s1 4.872e-5 eta .989 xl .25 lSF 13.6226 lSM 12.5754
(1,D*): th .75 t1 .004297 t2 .1 r .001 sb 1e-3 mu 1e-6 split .95 s1 1.7355e-4 eta .899 xa .6151 xl .65 lSF 20.5726 lSM 19.2260
(2,D*): th .875 t1 .001289 t2 .03 r .001 sb 1e-4 mu 3e-6 split .9 s1 5.0123e-5 eta .969 xl .45 lSF 17.3905 lSM 15.9340
(lSF includes +log(8 sqrt2); natural-log /LN -> log10 values)
## Evaluator facts (levelM_dz.py 38c26247)
- 2519 lSF = -1.5 log mu + logadd(logtrap_u(max_{v,x}(log ao + phi/2)), logtrap_v(max_{u,x}(log ai+phi/2)))
- 2547 lSM = -1.5 log mu + logtrap_u(phi(u,v*)/2 + log(q3u SMu0 + q4u SMu1)); SMu=(wS cMq1 X1u Y1u, wS cMq2 X2u Y2), wS=Om_t mt kk2t
- phi = Phio(u)+Phii(v) cumulative trapezoid of rates ao, ai on u,v nodes (text: Phi(tau1)+Phi(tau2), larger)
- options: SH_UGS 97 weights x 2 forms, strict < keeps first, o-circle wins ties (1867-1960)
- 08:20 launched ev/chainD.sh (4 dump runs, pid 2030); outputs ev/sgdump_*.npz, ev/levelV_*_SG.json
- 08:30 restricted runs (G0V_TH etc.) do NOT reproduce XSC leaves (2,DA: lSF 13.6132 vs 13.6226; likely LP rates depend on the PAIRS set);
  moved to ev/restricted/. Relaunched chainD.sh on FULL grids with SLABG_SEL=t2,sb,th,xl,s filter (dump only the record key).
- grid facts (2,DA): nu=24 rows u in [-10, -2.0228] (u*=-2: gap 0.0228 not in evaluator's trapezoid), nv=37 v in [0.5,3.5], nx=15
- code: slabg.py (geometry, IV, SlabMax B&B), provider.py (GridFloatProvider, FuncProvider), integrals.py (S_F, S_M), selftest.py
- 08:25 TRANSCRIPTION.md drafted (lines verified); validate.py written (not yet run)
- 08:24 (2,DA) full-grid SG json == comb27 XSC json on every key (exact reproduction); dump t1=0.00187086 is the record's
- 08:35 (1,DA), (1,D*) SG json == XSC json too. Wrote: integrals.py r_w, r_M (+eps_M), Lines/face_sq_up/S_norm (depth sub-grid);
  validate_r.py (needs dump2); ev/mkpatch2.py -> levelM_sg2.py (b736011e) adds SGR (Ao,Ai,fx,ra,rb,b0o,b0i,f0..), SGC conv_r f,
  writes sgdump2_*; ev/chainE.sh (runs2.log). selftest t_Snorm added. Report parts rep_1 (transcription), rep_2 (machinery), rep_6 (left).
  Next: chain1 case 4 -> selftest -> validate.py x4 -> chainE -> validate_r x4 -> report.
- 09:05 selftest run 1: incidence_shift control too weak at 512 slabs (cells span ~20 slabs) -> now 8 slabs; S_M options test
  ran >10 min (flat brackets refined to dmax in every slab) -> SlabMax patience=12 (stop after 12 refinements without
  rtol gain). Re-running selftest (bbxolpakm). runval.sh written (SCRIPT/PFX/KS env); uv mode only middle K.
- 09:12 fixes: integrals imports down; TIE=1e-12 relative for o-circle ties (rounding paths differ by ulps); Cells.splittable
  (D* extension column of width 2e-16: -1.1f < -11/10); Lines per-slab face extent top_k (concave min, exact) -> h_jk.
  selftest rerun (b52h1jq7f).
- 09:17 selftest passed 41/41 (selftest_final.log, 167 s). master.sh launched (pid 11721): runval -> chainE -> runval(validate_r)
- 09:29 selftest.py t_SF/t_negative rewritten: integrand e^(+-0.3u), exact by face-end max + Simpson (factoring made const-integrand controls blind). rerun selftest -> selftest_fac.log
- 09:35 selftest 45/45 PASS (selftest_fac3.log, 124 s): S_F/negatives on e^(+-u), wrong-kappa control now patches slabg.tau1 + refines (twin positive control), S-norm control uses wint_neg. rep_2 updated for factoring.
- 09:37 timing K=50 (2,D_A): S_F 2.9 s, S_M 51 s (was 476), SF_o 13.553 vs T_tau 13.480 vs E 13.420. validate.py saves per K, order tau50,tau200,uv200,tau800. runval (TMO 1300/case) launched alone; chainE + validate_r after.
- 09:54 S_M fix: Y2 options were never refined (base-cell min) -> per slab least option refined; o-circle t30 refined where chosen. (2,DA) SM_B slack K50 .119->.078, K200 .076->.037; SM_A .024 at K200. BallProvider + t_ball added: selftest 49/49 (selftest_fac4.log). validate.py seq: tau50 FM, tau200 FM, uv200 F, tau800 F, tau800 M (S_M at 800 last). runvalA (D_A cases) launched TMO 2700.
- 11:06 runvalA done (D_A uniform K 50/200/800). diag_fac (1,DA) K200: 70% of S_M in last 8 slabs; per-slab B/T .05-.13 there, Y2 factor worst (.05). Added Slabs.by_density (equal mass of mix/L+(1-mix)e^(Phi/2)): K=50 mix .2 cuts SF_o .053->.011, SM_A .161->.042, SM_B .200->.088. Added decomposed refined brackets (9) so every option has a refined bound per slab (selection over all 194 by refined bounds). integrals_pre_dec.py = before.
- 11:20 SlabMax stall rule: a refinement counts toward patience only if the popped cell was not loose (slabg_pre_stall.py = before). Small effect.
- 11:35 FOUND the S_M option excess: GridFloatProvider.cell took each point function's range over the whole leaf (all x nodes),
  so a bracket of several factors multiplied maxima attained at different x (Y2 option brackets 3 % above their sampled
  max at the top slabs of (1,D_A), and the 'loose' test could never be met by (u,v) refinement). Now provider.cell returns
  (n, m) per x node (leaf='nodes', default; 'intervals' and 'whole' kept), integrals.leafmax takes the max over the leaf
  AFTER the bracket is formed. Y2: log10 B/maxT +0.03..0.04 -> +0.0012..0.0018, chosen option = best single option in
  every top slab. diag_bb: dmax 6->10 changes option brackets by only 0.2 %. Backups provider_pre_leaf.py, integrals_pre_leaf.py.
- 11:40 validate.py: slabs by_density (env MIX, default 0.2; MIX>=1 uniform) for S1 (Phi_o) and S2 (Phi_i); output
  *_valw.json (VALSFX); the uniform runs stay in *_val.json as the reference (validate_pre_dens.py = before).
  selftest rerun -> selftest_leaf.log.
- 12:00 selftest 49/49 PASS with the leaf fix (selftest_leaf.log, 463 s: S_M constant test refines the 9 decomposed brackets);
  t_leaf added (2 checks, `selftest.py leaf`, selftest_leafonly.log). rep_2, rep_3 updated (backups rep_2_pre, rep_3_pre).
- 12:08 runvalW (2,D_A) done (rc 124 = S_M at 800 cut, as planned): weighted K200: SF_o +.0075 SF_i +.0141 SM_A +.0111 SM_B +.0090
  vs Ttau; K800 SF +.0052/+.0047. S_M K200 838 s. Σ₂ slack is WORSE weighted than uniform at K50 (+.045 vs +.038): the
  Σ₂ bracket carries e^(Phi_o(tau1)/2), so e^(Phi_i/2)-mass is the wrong density there -> diag_mix.py (S_F mix sweep).
- next: (1,D_A) running till ~12:31; then D* pair: CASES D*, KS "50 200 800", SMKMAX=200 (new env: no S_M at 800), TMO 2900,
  one bg command; then rundiag.sh (diag_mix all cases, diag_smu K50 uniform vs weighted for D_A). rep_4_disc.md drafted.
- 12:45 (1,D_A) weighted done: K200 SF +.0040/+.0043, SM +.0153/+.0149; K800 SF +.0023/+.0017. S_M K200 1218 s.
- 12:55 (1,D*) K50: S_M B-Ttau = -0.057 (NEGATIVE): the T quadrature on uniform t (500 pts, spacing .018) is too coarse in D*,
  whose evaluator grid clusters at u* (last du 5e-4; a_o up to 159, integrand e-folds over ~0.013): the trapezoid
  overestimates. (ii) and (iii) are -0.6/+0.6 for S_F in D*: the slanted face loses ~1.4 decades of e^(Phi_o(u)/2) in the
  evaluator's weight and the tau argument restores it (real, not an error). FIX: validate.tgrid = uniform + every
  evaluator node interval cut in NSUB=16; T_SF/T_SM chunked (validate_pre_tgrid.py = before); retroT.py rewrites T in each
  valw json at NSUB 8 and 16 (T_err = their difference, T_lin = old). runB.sh: (2,D*) validation then retroT x4.
- integrals.S_M(use_dec=False): selection on base-cell bounds only (cost study, diag_smu NODEC=1).
- 13:34 all four cases validated (weighted, K 50/200/800, S_M at 50/200): every B - Ttau >= +0.0017 with the refined T
  (T_err <= 9e-5). D*: text smaller than E on every leaf ((ii) face part -0.30..-0.75 on S_F restored by (iii) +0.29..+0.73;
  S_M face -0.07..-0.18); B < E on 7/8 D* leaves, allowed. retroT also wrote T_rows (the (ii) split). rundiag launched 13:35.
  Report parts: rep_0 (header), rep_4_cases, rep_4_disc (rewritten for 4 cases), rep_5 (costs/slack; <<HISTORY>>,<<MIXTEXT>>
  pending diag), assemble.py -> S/reader/reports/SLAB-G.md.

## 2026-12-06, final
- Report reviewed: §3 heading split, (ii) strip range on S_M corrected to +0.016..+0.034 (was +0.017), files table adds retroT.py, runvalW.sh, assemble.py, diag_w.py, diag_fac3_s1A.log.
- Report assembled last; its md5 is printed by assemble.py and given in the handback. The NOTES.md md5 in §7 is as of that assembly.
- Not done: 𝔯, ε, ε_M validation against the evaluator (ev/chainE.sh then validate_r.py), Σ₂ mix 0.5, decompose only 𝔜₂'s brackets.
