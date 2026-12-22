# WP-PROV notes (resume file)
Started 2026-12-12 18:42 UTC. Work dir S/wpprov. Report to S/reader/reports/WP-PROV.md.
Reports read from repo notes/reports (repo copies differ from S/reader/reports copies; use repo).
## Progress
- 18:45 set up; reading reports.
- 18:50 Read WP-D, WPE (§2-3,6-8), WP-AX (§0-2,4-5), WP-CPL (§0-1,5-8), WP-Z summary, WP-CPF2 (§0,5,7,8), WP-L4 (§0-4,9),
  WP-GF summary, WPF (§0,2), W-L2 (§0,7), WPH (§0,2.3-2.6), WPP (§0,2), SLAB-G (§2,6). R-WP-AX-addendum.
  Key facts:
  * store coords: prov = global chart cells.CHART (g0/sources.Chart(-10,-1.1,.5,3.5), float a,xa,h);
    prod = element chart xi = m + h t, v = mv + hv s (exact rationals from LAYOUTS/VLAY boxes), u = (1/500) sinh(xi) - 1.
  * plan: common (xi,v,x) space; leaves map exactly (rational affine); consumer cells map outward (arb asinh).
  * leaves = cells with no children in later plans (wpd.refined_marks).
  * pilot with accepted md5s: S/rwpax/pilot/tB2b (prod 1A, el (2,1), 1 chunk c00100 = 2 cells of 720 planned;
    cpl 2d86d7dd, cpf2 c097ac5a, ax f99b6236; config engine wpd acca2d4e). s1x2 prov seed1 has L00+L01 with cpl 2367c21d,
    cpf2 fb70b41c, ax2 65a3c9af (older md5s). L4: S/rwpl4/eq/pe (prov mock?), S/wpl4/runs/tB2 (old format). No complete CF
    element record anywhere. gphi el records in S/wpgf/srun, S/rwpgf/srun2.
  * p1A at 18:47: 25 L00 chunks complete, gphi el_1_1 only.
- 19:00 consumer interfaces read:
  * F and W-L2: one hook, wpfrun.aleph_providers(st, cs) (S/wpz/wpf/wpfrun.py e7192353; W-L2 copy S/wpz/wl2/code/wpfrun.py
    62249a23; W-L2 runner S/rwl2/code_fix/wdrun2.py 4cd24773 calls WR.aleph_providers). Letters alphaA, aA1, aA7, varpi
    from wpf.py (4fd16db7) alpha_aleph / family_aleph / varpip on IV inputs. Store mode: per PORT-B chart box -> store
    Maleph, A_i_j' (i<=3, j'<=i), L1, L2 enclosures -> same formulas.
  * E (WPE): RateTest(prov,...) over SLAB-G Cells (u,v float boxes, C.dom.polygon); names B_k_l, Eo_k, Ei_k, sqcO3,
    M_m_k (k=0,1,2 = p,m,par), F_m_k (k=0..3 = p,m,par,0 !! store F_m_0 is kappa=0 = WPE k=3), H_m. stub: S/wpe/r2/stub.py.
  * G: rwpp/code_fix/wpp_e2e.py base_provider -> GridFloatProvider (Lk1-4, LR0-4, H0-3 = cpl H_m) -> WPPProvider ->
    IG.Assembly/S_F. cell() returns (n, m) per leaf piece; hybrid must use one x partition: store level-0 x pieces (16).
  * H: rwph/code_fix/wph/h.py (f9c4165b) WPH/1 case JSON: rows' K3, W, S_F, C_f; elements' G_rho.
  * store: refine drops kids outside every D^kappa -> leaves+dropped tile R_e; coverage is of Q cap D^kappa.
    cpf2 'cpf_interior' flag per cell; IMAX=0 -> +inf at m>=1 on interior cells.
  * case digest: sha256(case.txt) in case_dir/digests.txt ('case sha256 51bac7e8...' for p1A), param_digest e725aa99.
- next: write S/wpprov/prov/storeprov.py

## 19:15 UTC progress (after a context compaction)
- Written: prov/storeprov.py, prov/adapters.py, cons/wpf (wpfrun.py patched 1b716676, hook WPPROV_STORE/_CASE/_EXPECT/_PURE/_ACCT),
  cons/wpe/e_run.py (--prov stub|store, --pure), cons/wpp (wpp_e2e.py patched cd1e33fd, same env), cons/wph/h_conv.py,
  prov/selftest.py (on copies under S/wpprov/test/).  None of e_run, wpp, h_conv, selftest run yet.
- Running: WPF stub reproduction (task ba5q2pghi, log logs/wpf_stub_s1A.log), started 19:07:36; compare to
  S/wpz/wpf/out/wpfrun_s1_A.json entry_txtPi1L2 11.928497971430534.
- Queue (one at a time): selftest; E stub (e_run.py 1A 1 --prov stub; adopted max lam 0.9970788149732, 3233 cells);
  G stub (cd cons/wpp; WPP_RW=0 python3 wpp_e2e.py ev/... sg/... 50; adopted SF_o 14.560788566205085 SF_i 14.952204528161676);
  then store mode on tB2b (WPPROV_STORE=S/wpprov/pilot/tB2b WPPROV_EXPECT=tB2) for F, E, G; H via h_conv + h.py.

## 19:38 UTC  H monotonicity measured (mono.py, 2.5 CPU-s)
- cases 1DA_form_cr1, 2Ds_form_cr1, 1DA_form_cr0.1 (R-WPH h.py f9c4165b, imported). Each 'up' constant scaled 1/2 and 1/10.
- 76 violations, all rho_t, all in R_0 and r_M0 (eta0 decided by r/2/(R_0+r_M0)); largest 1.36e-10 decades
  (1DA_form_cr0.1 th0.75 R_0 x1/10). pin_rho unchanged in all 76. admissible at end -> admissible at truer: 76/76 (one row inadmissible at both).
- f_t, eta0 never violated. Fix by cap s1/2 in rt1 costs 0.82-1.89 decades (1DA_form_cr1) = worst case over unknown truths.
- Answer: literal claim false for rho_t in R_0, r_M0, s_eta0; validity (A1 at truths) holds since A1 monotone and checked at the ends.

## 19:49 UTC  E refusal demos done; G stub running
- E hybrid on test stores (each ~11-12 CPU-s, VmHWM 150 MB after the traceback fix; was 1,225):
  tamper: 0 served, checksum 1176; md5: cpl refused (md5 792), F served at 3 cells; interior: F refused (interior 256), cpl served;
  noside: cpl missing-leaf, F served; hole: 0 served (gap +294). With 0 served lam 1.0065278404690 (2 fail) vs native stub
  0.9970788149732: the stub re-read on the store's 16 x intervals instead of its 15 x nodes (partition effect, FLOAT).
- E pure on tB2b: REFUSED gap at first cell (0.9 CPU-s). e_run.py now 965de621 (rates FLOAT in pure; Refusal caught).
  E stub rerun after edit: same line 0.9970788149732, 0 fail.
- genuine pilot ratios log10(store/stub) at 3 served cells: F from md5 run (F_3_3 +1.27 ... F_0_0 -1.28), cpl from interior run
  (M_3_1 +1.03, B_1_3 +0.93, ... H_1 -0.14). Pilot background tB2 != stub's production: mixes background and width.
- copied p1A c00028 (sha ok) -> p1Acopy has c00000-c00028. p1A gphi: store/gphi/el_1_1.npz only (copied, sha cb1c89a1).
  gf checkpoints: (2,1) partial max G3 62.332 (61/162 batches) -> log10(2G) >= 2.0957 vs P-RES2's 2.187.
- G stub started 19:45 (task bwgodfhh2, log logs/g_stub.log). Next: G store p1Acopy, F store p1Acopy, H conv, planner, census.

## 20:16 UTC  G stub reproduced; G store p1A running
- G stub (wpp_e2e.py 25c19196, switch unset): ref and wpp SF_o/SF_i, nref, cells, stats all identical to S/wpp/out/e2e_s1_-2.0_K50_SF.json.
  640 CPU-s (contended), VmHWM 296 MB, wall 30 min.
- h_conv.py now 621c5625: W and S_F rounded up two ulps when exponentiated.
- cons/wl2: R-W-L2's fixed wdrun2.py 4cd24773 and wdself4.py copied in (orig kept as wdrun2.py.wl2orig).
- report drafts in S/wpprov/report/part{1,2,6,8,9}.md. Next after G store: F store p1A, H conv+run, k3part.py, planner dry run, check census.
- G store p1A started 20:16 (task b0r642lko, log logs/g_store_p1A.log).

## 20:25 UTC  coordinator note 2 (R-T-87 item 15): one H run, one s1 -- binding built, not yet run
- Read R-T-87 item 15 and P-APPC2 1232-1300 at 1d5f2e7e (read only). WPH sentence is at line 235.
- New: prov/rundigest.py 70f56960 (store digest over complete readable files; incomplete named and left out);
  h_conv.py ab028f2c (orig kept as h_conv.py.621c5625): digest before/after the read, REFUSED store-moved, 'provider' block;
  cons/wph/hbind.py 7dd38bfc (bind: re-runs h.py, store digest, --input digests; check: set_id, s1, four values exact;
  selftest with negative controls on a temp copy of tB2b); drun.sh ab5ad9c2 (digests before/after a consumer job).
- report/part8.md rewritten (8.1-8.5), part9.md has the rule and steps 8-9 (bind, check).
- p1Acopy files all predate G store start (latest mtime 19:40:53, c00028): G store read one state.
- Next, after G store ends: hbind selftest; F store p1A via drun.sh; h_conv/h.py/bind/check demo; k3part; planner; census.

## 20:50 UTC  G store p1A, F store p1A, H demo and binding done; F point-varpi running
- G store p1A: 498 CPU-s, 369 MB. served Lk1-3, LR0-3 at 17,777 of 170,416 (10.4%); SF_o 15.69463915381859 (+1.134 dec),
  SF_i 15.335546470780345 (+0.383) vs stub wpp. ratios store/stub med 0.35-1.48, max 6.4 dec. 60 traced, all same.
- hbind selftest: 20 checks, 0 failed (hbind.py 533e79b3). drun.sh ab5ad9c2.
- F store p1A via drun: 204 CPU-s, 437 MB; digest d37aefc5 before = after (32 files, 0 incomplete). varpi served 4,426 of
  25,128; W (entry_txtPi1L2) 12.321921895471224 vs 11.928497971430534: +0.3934 dec. 31 of 41 arrays moved at all 848 cells
  (Crj exactly x4). fpass.py: 120 of 120 inputs same as a fresh store read.
  FINDING: F reads varpi' both ways: up (entry_pi2 189) and LOWER (wpfrun _bo_lo, b_o for Sigma^Pi membership); the store
  gives [0,U] so the lower end is ~0. p1A never produces a lower end of Lambda_1, Lambda_2. Running WPPROV_VARPI_POINT=1
  (adapters.py now 9f31d490, selftest7 61/0) to separate the two readings.
- G.digests.json reconstructed from mtimes/ctimes (all <= 19:40:53) and F.before's digest; marked 'reconstructed'.
- hdemo (bash hdemo.sh dW dSF, 1.3 CPU-s): stub outputs identical (md5 20fbec1c both). p1A: K3 refused missing-leaf
  c00029 (all 7 rows), G_rho (1,1) served 10.555642475458704, others missing, C_f refused all 4. Pins -21.33/-21.48
  (from -20.47/-20.62), eps# 1.36e-16 -> 1.88e-17, eta0# unchanged; rows th0.875, th1.0 inadmissible. rho_11 2.21556926721e-23.
  Sets: stub 9626953f..., p1A 8d4bfcb1... (store d37aefc5); both HOLD at own targets; cross REFUSED mixed runs (exit 3);
  stub values re-held against p1A set FAIL (rho, f, delta_w OVER).

## 21:35 UTC  correction: wpp_e2e.py's md5 is 2255cebf (mtime 19:27, before the G stub run at 19:45); the
  '25c19196' written above at 20:16 was a transcription error. Report parts corrected.

## 21:38 UTC  G partition baseline, hbind final, hdemo rerun, report assembly
- G partition baseline (tamper store, nothing served; logs/g_none_tamper.log): 776.5 CPU-s, 332 MB. SF_o 14.567378110284375
  (+0.0066 dec over stub), SF_i 14.960583311485966 (+0.0084). So the store's own contribution is +1.127 / +0.375 dec.
- F point-varpi (WPPROV_VARPI_POINT=1): 203.8 CPU-s; W bit-identical 12.321921895471224; only CrP/CrL/CrL2 differ (256
  cells, at most -0.14 dec). The move in W is varpi's upper end (width of level-0 Lambda_1, Lambda_2).
- hbind.py now 318d04ce (s1_used in the set; --s1-used checked; tautological selftest check fixed): 23 checks, 0 failed
  (logs/hbind_self3.log, 1.0 CPU-s). h_conv.py 0707b3a1 (--s1 EXACT).
- hdemo rerun (1.2 CPU-s, logs/hdemo.log): sets stub c6ac3d88... (store none), p1A 5e3cd323... (store d37aefc5...);
  same s1; each holds at own targets (exit 0); cross REFUSED mixed runs (exit 3); stub values vs p1A set FAIL (exit 1).
- p1A listing 21:37 UTC: 39 of 96 level-0 chunks (33 at 20:26). About 5 per hour.
- Report assembled into S/reader/reports/WP-PROV.md from report/part{0,1,2,5,6,7,8,9,10,11,12}.md.
- 21:40 UTC correction in report parts 5 and 11: E's partition effect is 0.95 % (1.0065278404690 / 0.9970788149732),
  not 0.4 %. Report written: S/reader/reports/WP-PROV.md, md5 337d70e03cf81b4c84815297001a31ab (782 lines). No job running.
