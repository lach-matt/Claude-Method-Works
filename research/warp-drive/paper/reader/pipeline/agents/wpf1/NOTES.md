# WP-F1 notes (resume file)

Brief: S/brief_wpf1.txt. Report goes to S/reader/reports/WP-F1.md. Code S/wpf1/code/, outputs S/wpf1/out/.

## Log
- 2026-12-13 02:11 UTC: started fresh; created wpf1/{code,out,store}.
- 2026-12-13 02:19 UTC (after a context restart): findings so far, from reading only (no job run yet):
  * W = sup mu^-2 e^{phi/2} E with E key 'entry_txtPi1L2'. W depends on s_u only through portrun.EntryPi3._scan
    -> self.su2 (u1 rule with k_dir^Lambda), via FT1L2/FT7L2/FTrL2 (C1L2, krec_Pi1L2). entry_pi2.EntryPi.su (FT1/FT7)
    does not enter W. The cover (EntryP0.__init__) is built before any scan: independent of s_u.
  * Hook points: portrun.EntryPi3._scan(I,kd_u,e7) -> float s_u; portrun.EntryPi3._u1(I,kd,su) -> (u1_up, u1inv_up);
    EntryAleph(...,su=) kwarg (wpfrun_r.py RSP_SU pattern, rscopep).
  * Text: lem:tl5-hfxi-choices 87:10307-10318 (admissible u-functions: fixed before constants, continuous on Dbar,
    multilinear on finitely many closed cells, positive vertex values); lem:tl5-hfpi-c1 87:10882 (u1 positive continuous).
  * C_inf family traced (see summary in report draft): base 4484-4506; graded eq:tl5-hfg-cinf 5309-5317;
    mu-forms 5719-5734; nu-forms 6243 (eq:tl5-hfq-small); s_* def 6297-6315; v-index 6409-6436; abs 6571-6582;
    z 6656-6686; c 7761-7786; f 7967-7972; a 8875-8891; j 9189-9212; psi 9555-9575 (fx=(1-x^psi_q)^-1 also for nu-forms);
    Theta 9824-9827; Pi 10882-10983; Lambda 11651-11705; aleph 11961-11965 (alpha^(0,.,aleph)=0).
  * C_(1,rho)^Pi carries u1^{-1}: s_rho depends on the s_u choice.
  * Evaluator (S/comb27/levelM_dz.py 38c26247) 1973-1978: CSN[th] = (fx*max(C1rx_, fn*C1rx_+k2),
    fx*max(CP00v, C10v, fn*max(C00mx,C10v))), nu=mu**th, fn=K1M[nu][0]*4; 2248: s_rho = nu^-2 max CSN[0].
- 2026-12-13 02:30 UTC: copied frozen provider to wpf1/prov_p1A (code.md5 1eed1752 verified, test/ excluded); stores:
  wpf1/store/p1Acopy46 (48 npz sha ok) and wpf1/store/p1A_0225 (67 complete chunks c00000-c00066 + levels + gphi el_1_1,
  el_1_2, el_2_1, all sha ok). rscopep/w's Python equals prov_p1A's (5 shell scripts differ only).
  code/sufix.py (s_u hook + const/seam forms + cell enclosure; selftest PASS, 0.3 CPU-s), code/job1.sh (wrapper),
  code/wscan.py (build E once, port+query per s_u). Started wscan c46 (bg b733gh3aj): log out/logs/wscan_c46.log,
  results out/wscan_c46.jsonl (resumable per candidate).
  Evaluator facts for cinf: f_PON=1 in the (1,DA) dump, so lrs = CSNt[th] at t = TLEV-rounded q3*T_nu (levelM 1978,
  2541, 2559; YQ 830-835), les = log(4 nu^-2 max CSN[1]) + log(qm*T_nu). WPH record (wph/cases/1DA_form_cr1.json, row
  th0.6875): lrs 23.522774023544, les 21.009443347719 (s_rho = e^lrs/4, s_eta0 = e^les/4). T(y)^2 :=
  (nu^2 y0 + 6 nu y1 + 36)/43 for lem:tl5-hfq-theta steps (87:6884-6886). q1 is a function (87:4486), the store has no q1.
- 2026-12-13 02:45 UTC: code/cinf.py written (C_inf family at (0,4,aleph), s_rho/s_eta0, cpv_rho for G, store driver
  over wscan cells). Selftest PASS (out/cinf_selftest.json; 0.8 CPU-s): lrs 23.52277402354433 and les 21.00944334771929
  reproduced exactly from the WPF dump (PON t-level 0.3162 = first TLEV >= q3 T_nu, T_nu 6.07822); 4 negative controls
  caught (no t-level, T_mu, k1 at mu, no k2) + drop-1/(1-x) control. Stub s_rho 4.10914e9, s_eta0 3.32832e8 (FLOAT).
  Text checks: I(a,b) <= 2pi^2 (b-1/2) sup R^3 (4367, 3744: v <= tau2 <= b); C_(S,0) 4348; C_(P,rho)^v 6415;
  x^z = s1 sup k3^z (6662) and H's s1 file takes x_z as argument (wpprov2 s1file.py), so with an H s1, x^z = x_z;
  with the dump s1 1.16365e-4 and the store k3 max 1.854e7 (67 chunks) s1 sup k3^z ~ 1.3e3 > 1: the pair is inconsistent.
  wscan.py edited after c46 started (launch copy old/wscan_c39d8203.py): WR.CASE for WP-PROV2's s1 hook, meta
  (s1, store rundigest, md5s) and table z'/r_sharp in the saved cells.
- 2026-12-13 03:08 UTC: wscan c46 DONE (284 CPU-s, build 163, VmHWM 439 MB). auto reproduces log10 W 12.471567741961694
  bit for bit (code.md5 1eed1752). Least W over 2^k: s_u = 4, log10 W 11.916035 (2: 11.928498). W's max off the
  data-defined seam set at every s_u (W_seam/W_off <= 0.402). Seam form (0.125 on seam, 2 off, band 2): 11.928498.
- 03:50 UTC: wscan p70 (store/p1A_b, 70 complete chunks copied 02:54, rundigest 58ae48a0..., 75 files) DONE (300 CPU-s,
  build 171, VmHWM 440 MB). Sigma^Pi proved on 22.0% of cover cells (c46: 70.0%). Least W: s_u = 0.125 (= PORT-B's
  auto), log10 W 12.692573; 4 gives 13.309424; seam form (0.125 on 28 seam cells, 4 off) 13.155435. Choice frozen:
  out/su_choice.json sha256 75806bf7... (const 0.125, provisional). cinf (CREF 8): s_rho 2.918e10 at 0.125 (FLOAT),
  5.216e9 at 4, 7.347e9 at 2; stub 4.109e9. Store max k3_1A 1.854e7 (70 chunks).
- 03:51 UTC: sufix_run.py test (F's wpfrun main with the choice file on p70) started; my copy's cons/wpf/out moved to
  out.copied_from_prov_p1A first. sufix.choose added (selftest rerun PASS); a test call wrote /dev/null.sha256 (my
  file, 71 bytes), removed at once.
- 04:20 UTC: sufix_run test PASS: F's wpfrun main with su_choice.json (sha256 75806bf7...) on p70 gives log10 W
  12.692572821115485, bit for bit the scan's 0.125 line; 211 CPU-s, 412 MB, wall 1765 s. Output in my copy
  prov_p1A/cons/wpf/out/wpfrun_s1_A.json (md5 173d095b).
- 04:21 UTC: report written to S/reader/reports/WP-F1.md; code/code.md5 and out/out.md5 written; code/__pycache__
  removed. Total about 800 CPU-s. Nothing running. Next (if resumed): the production pass of report section 7 after
  p1A's DONE.json; a producer of C_(0,0), C_(0,0)^h, C_(1,0)(nu) for s_eta0.
