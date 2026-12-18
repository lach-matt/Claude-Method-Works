# WPH notes (work package H of SCOPE-R: aggregate and re-pin)
Started 2026-12-06 19:3x. Briefs: S/brief_common2.txt, S/brief_wph.txt (read in full).
Repo read-only: /home/user/Claude-Method-Works/research/warp-drive/paper/reader (branch ccr-af9edcf6-9a60sz).
Chapter: chapters/87-ten-l5.md md5 134adfed (current); old 6a21e38a at 3c31e3f5. Shift: old>3747 +3; old>6015 +43..+57.
Report -> S/reader/reports/WPH.md

## Progress
- [ ] read SCOPE-R §1.1 T1-T5, A1, C1-C4, §5 row H, §6
- [ ] read P-APPC2 1205-1253, 1340-1410
- [ ] read PREFLIGHT §2 §9, R-PREFLIGHT
- [ ] chapter defs
- [ ] evaluator levelM_dz.py, levelV_*_XSC.json
- [x] SCOPE-R read (T5: eta0 = min(s1/2,(r/2)/(R0+rM0), s1/L_eta); C3; C4; H row; D1-D3)
- [x] P-APPC2 1205-1253 (eq:appc-target 1216 f_ij=f e^{phi_ij/2}, rho_ij = rho_t/(2 G^rho_ij)); 1348-1410 (rule: bound/10 rounded down 2 decimals, 1350; (2,D*) precedent 1360-1364: same-floor row taken)
- [x] PREFLIGHT §0-3, §9; R-PREFLIGHT: fl2(v)=floor(100v+1e-9)/100 (R-PREFLIGHT §3, myfront.py); rule row = first row of largest min(f,rho); same-floor row = largest rho among rows whose fl2(f) == fl2(f_rule). Offset = 4 list maxima HMAX(849), R22/R22Q(924-979), G1X(1378) vs per-row (87 old 9774-9782 -> new 9817-9825; 5620->5623).
- [x] evaluator target chain located: levelM_dz.py 2496-2610 (eta, Kc, Ka, lclose, leps_s, eta0, rt1-3, lf_, cvr, RBEST first-of-ties). Rule row 30 fields mapped (see summary in transcript; field 20 = log10(0.5*eps_cl/conv_s)).
- [x] chapter: aleph defs 11959-11991 (eta_aleph 11978, Y 11982, closing 11989, s*<s1 11991); hftheta-s1 9822; lem:tl5-hf-linfty 4482. R0,rM0,L_eta,R_rho,rMrho,L_rho,c_r,C_rho,c_epsM,epsbar NOT in chapter: they are S-RIG's names (S-RIG 71-79,154,196,274); P-APPC2 1358 r, c_r "evaluation's names where the text has none".
- [x] lem:tl5-hfxi-thresholds 9962 (s1^Xi from k3 upper bound and s_theta lower; x^(z,Xi) := (5/8)(1-s1)^-1 s1 k3^Xi 9984)
- [ ] NEXT: read lem:tl5-hfxi-data/theta/residual/choices (9940-10524), then write H.
- [x] read hfxi-residual 10165 (c: S[s_N] <= 2f S0[G] if B<=f e^{phi/2} 10196-10201; d: rho bound 10203), hfxi-data 10271 (a: budget delta^Xi >= delta_w, monotone 10274-10277), hfxi-theta 10336 (b: s1 <= min(s_b, c*k/2, s_theta^Xi), s1<8/(8+5k3^Xi) 10350-10357; x^(z,Xi) any in [x^z,1) 10430), rem 10499; hfphi-residual 10564 (b 10591, c 10600).
- [x] coefficient definitions found (base forms): r_w 4621-4622 (C_(inf,rho) rho + C_(inf,0) eta0 inside int sup) -> R_rho, R_0 = int sup a C; s_* 4629/5000/6314-6315 (nu^-2 sup C_rho rho + C_0 eta0) -> L = 4 x coefficient; r_M^u 7197-7198 (Y' rho, Y'' eta0) -> r_Mrho, r_M0; eps_M^u 7199 = rho eta0 x int(...) -> c_epsM; s_*^c[Y] linear in Y: 7808 ("a(p) Y with a(p)>=0") -> W. Route (r) N>=6 only (7974); all rule rows route 's'.
- [x] records: lf/lr fields are log10 f, log10 rho (bound, NOT /10); pins = fl2(field-1). rule_th per (cr,gk,th,s_) s_=1 only. same-floor over c_r=1 rule_th rows: (1,DA) th .625 -> -20.62/-20.27; (2,D*) th .8125 -> -24.70/-24.66 = P-APPC2 printed. (1,D*),(2,DA): same-floor = rule.
- [x] evaluator code 2496-2610 read; field 23 = log10(8 sqrt2 S_F); lsupW in rfd is log10 W; field 4 = log10 eta0; com/tl_ layout confirmed.
- FINDING cand: (2,D*) rule row xa = 0.45000000000000007 > xl 0.45 (float s1 at boundary; xl chosen with -1e-15 tolerance at 2521).
- NEXT: write S/wph/h.py (Interval/Fraction arithmetic, schema, A1, C3, C4, T5, targets, rule, exact fl2), conv.py (records->schema), selftest, validate.
- [x] h.py written (Interval over Fractions, PREC 320 bits; exact floor_100log10; budgets rounded down to 24 sig digits); conv.py (records -> cases/*.json, T5 given); validate.py.
- [x] VALIDATION RUN (computed): all 4 cases x c_r in {1, 0.1}: rule row = record's, same-floor row = record's (via fl2 on record floats), pins identical; P-APPC2 printed pins reproduced (1DA rule, 2Ds same-floor th .8125, 1Ds rule, 2DA rule). Max |H - record| in log10 fields <= 1.42e-14 (3-4 ulp at |x|~20). by field exact.
- FINDING (computed): exact check of (5/8)(1-s1)^-1 s1 K3 <= x_z fails by 1e-18..1.3e-16 on several rule_th rows, incl. (2,D*) optimum th .875 (not the printed th .8125 row). Printed rows (1DA .6875, 2Ds .8125, 1Ds .75, 2DA .75) pass. Attribution: evaluator float s1 + xl tolerance 1e-15 (levelM_dz.py 2521).
- A1 at targets holds (FLOAT) for all printed rows; at bounds 4AB <= 0.1 holds for c_r=1 rows.
- pin margins all >= 5e-4 decades: fl2's +1e-9 tolerance never acts in these records.
- NEXT: h_selftest.py with negative controls; then consider instrumented evaluator run for T5 (R0+rM0, les_) and non-circular inputs.
- [x] h_selftest.py: 41/41 pass incl. negative controls (rounding inversion, dropped S_M/c_epsM/r_M0, wrong row).
- RUNNING (started ~20:00, 2026-12-06): instrumented evaluator S/wph/ev/levelM_wph.py (levelM_dz.py + 3-line rfd['wph'] read-out of lSF lSM lsupW conv_s conv_r cvr Rrho rMr R0 rM0 eMc lrs les s1 eta0 r sp cr t1 t2) via S/wph/ev/chainH.sh, cwd S/wph, tag _vq_dDK_WPH, XSC env; four cases sequential; log S/wph/ev/runs.log, cpu S/wph/ev/cpu.log. Outputs S/wph/levelV_*_vq_dDK_WPH.json. Kill only its own PIDs if needed.
- NEXT: when done, compare its rows with the XSC records (should be identical in fields 0-28) and feed H with T5 'form' (R_0, r_M0, s_eta0 = exp(les)/4) and C_f = conv_s, C_rho_eps = cvr; check eta0 and every rt reproduced independently. Meanwhile write the report.
- 20:10 edits while the run goes (not yet re-run; run after the chain ends, one job at a time):
  h.py: parse_q holds an 'up' constant at its upper bound ({"hi": U}; a lower end is ignored) and a 'low' one at its lower bound
  (sound: every target/budget is monotone in each constant, see docstring); 'sweep' {r, sp, c_r} expands rows in the evaluator's
  loop order (r, c_r, sp). h_selftest.py: +2 checks (one-sided bounds; sweep picks the float evaluator's row). validate.py: signed
  ranges of H - record, printed-row data and P-APPC2's gaps (0.150/0.039/0.169/0.121; 2Ds 0.034/0.0016). validate_t5.py: new.
- S-RIG: repo copy md5 f1f9d928 (cited); S/reader/reports/S-RIG.md is a different file (1f7afda1), not cited. HEAD dfc504a6 now
  (04820483 -> dfc504a6 changed STATUS.md only).
- Report draft: S/wph/WPH.md (to copy to S/reader/reports/WPH.md at the end).
- 20:20 h.py: rule and same-floor now range over ADMISSIBLE rows by default (all 7 holds of A1 at the targets, incl. both s1
  checks); "rule_over": "all" gives the evaluator's rule. run_case computes A1 before the rule; output carries rule_row_all,
  rule_row_admissible, inadmissible_rows; targets carry label_numbers, label (incl. A1's: K3, cK, s_theta) and
  all_hypotheses_hold. validate.py/validate_t5.py set rule_over=all to reproduce records, and validate.py also reports the
  admissible rule and an s1 repair (s1 := min(s1, 8x/(8x+5K3)) exact) for F1 rows: pins should not move.
  Selftests added: inadmissible-row exclusion; no admissible row refused; FLOAT K3 -> targets FLOAT.
- careful: a stray `cat > /tmp/needs.txt` hung once (stdin); killed by its PID 22328, empty file removed. Never write to /tmp.

## 20:2x session 3 (after context reset)
- 1DA instrumented run ended 20:19:07: cpu 212.5 s (user 200.3, sys 12.2), maxrss 1056 MB, wall 1133 s (ev/cpu.log).
- quick.sh run 1 (20:19): selftest 1 FAIL (NEG inadmissible row: planted row 1 had C_f/2 only; f does not bind in
  BASE so min(f,rho) tied and row 0 won over all). validate ALL OK (8 cases exact). validate_t5: 1DA exact
  (both c_r), D* missing (runs pending). cost: 0.0037-0.0041 s/row (chain+A1x2+rule), 128-bit same rule/pins.
  Copies of run-1 logs in run1/.
- s1 repair in validate.py gave x_ok False: at s1 = 8x/(8x+5K3) exactly, outward rounding puts (5/8)s1K3/(1-s1).hi
  above x_z. Fixed: s1n = boundary*(1 - 2^-200).
- Fixed selftest: row 1 halves C_f, C_rho_eps, c_epsM, R_rho, r_Mrho, s_rho (f, rho double).
- Finding: (2,D*) c_r=1 admissible rule = th0.8125 = printed row (-24.66,-24.70); evaluator's rule th0.875 fails s1_x.
- chainH2 (2Ds, 1Ds, 2DA) started 20:19:32 (b3gp7gu0d, shell PID 23282). Waiter bpfb90ih0 reruns quick.sh after
  23282 exits (requick start/done in ev/runs.log); cpu_quick.log of run 1 moved to cpu_quick_1.log.
- 20:4x drafts written (to merge into WPH.md after the rerun): sec3.md (selftests), sec4.md (validation prose with
  placeholders ⟨TABLES⟩ ⟨CR01⟩ ⟨REPAIR⟩ ⟨T5⟩ ⟨FINDINGS⟩), sec5.md (costs: ⟨C1⟩ ⟨C2⟩ ⟨E1⟩), findings.md (⟨F1SIZE⟩ ⟨SSTAR⟩
  ⟨CR01⟩). mkreport.py formats validate_out.json + validate_t5_out.json into the §4 tables (sec4_tables_run1.md = run 1).
  validate.py now also records closing_4AB_hi_rule, sstar_over_s1_hi_rule, by_eps_rule, by_rho_rule; validate_t5.py
  records signed ranges. WPH.md: "Not checked" moved under §6, Files is §7, §6 items 7 (block merge) and 8 (⟨T5LEFT2⟩).
- New note N4: SCOPE-R's 87:line citations lag the chapter read (A1 11904-11934 vs 11959-11991; M5 10227 vs 10271).
- 20:51:33 2Ds instrumented run ended rc 0: cpu 360.6 s (user 337.6, sys 22.9), maxrss 1846 MB, wall 1920 s.
  1Ds started 20:51:33 with the chain's remaining timeout 3079 s. summary.md drafted.
- 2026-12-11 05:4x RESUME: machine restarted; prod PID 673, watcher 716, reference 650 (never signal). 1Ds run of 12-06 cut off (log -> ev/j_s1_-1.1.cut_20261206.log); 2DA never started. Rerunning 1Ds then 2DA, one at a time, via ev/chainH3.sh (= chainH2 with ev/cpu2.py: VmHWM polled every 2 s, kill own child if VmRSS>2500 MB).
- 1Ds rerun started 05:42:56 2026-12-11 (bg task bmkzwpb65, B=5700). Outputs S/wph/levelV_s1_4_-1.1_vq_dDK_WPH.json.
  PIDs: chainH3 sh 1679, timeout 1689, cpu2 1690, evaluator 1694 (own; kill only these).
- 05:5x repo HEAD now 573e1a34 (dfc504a6..573e1a34: STATUS.md and a new notes/reports/WPF.md, md5 3aeb1e5c, WPF interim).
- NEW FINDING cand F6 (interface W): evaluator's lsupW = LSUP[xl] + ln qm_ (levelM_dz.py 2557), qm_ = YQ max(q2,q3)
  (830-835) = sqrt(C2(RK(r),y0,y1)/C2(RK(r),1,1)), r=2,3 (808-813); same qm_ multiplies S_F (2542). WPF.md 61/134-135/552
  reads qm_ as "the nu^-2 terms of 6314" and leaves it OUT of W (its W 12.736 vs record lsupW 11.297 = 12.686 + log10 .0408).
  eps_* BINDS at every rule row (field 12 = log10(eps_cl/eps_*) = +0.7..+1.8), so W without qm_ would lower f's pin by
  |log10 qm_| (1.39 at 1DA, 1.64 at 1Ds). Text: y-weights enter W through the entry (C_S^f, C_S^h with C_(E,0)(y),
  87:7916-7920). H needs W, S_F, S_M in ONE normalisation. TODO: compute with H the pin shift with W/qm_ (field 26).
- 1Ds run VmHWM 1.89 GB at 3.7 min.
- 06:0x h.py: lab_rho = rho.lab alone (was weakest(rho, f): over-weakened rho when only C_f weak); selftest +2 (FLOAT C_f -> f FLOAT rho PROVED; FLOAT W -> both FLOAT). Backups run1/*.before_labfix_20261211. Not yet run.
- 06:1x h.py: s1_choice() (exact s1 generator, F1) + CLI 'h.py s1'; eps_s now uses policy share_Y (was hard-coded 4: an override would have been ignored; same value at default); output targets.choices exact p/q. validate.py repair uses s1_choice(...,12) (was boundary*(1-2^-200)). selftest group 11 (+4 checks). wnorm.py written (W/qm_ what-if). quick.sh += wnorm.py. None run yet (waiting for 1Ds).
- 06:2x h.py: case key 'provisional' {pin_rho_t, pin_f} -> targets.provisional (met, slack) for SCOPE-R D1's alternative; selftest group 12 (+3). Not run yet.
- F6 refined: LSUP (2265) formed before s_ loop (2539): WPF's W = evaluator's W at s_=0; C2 den y0+y1c+c^2 so q<=1. N4 dropped (SCOPE-R's lag is the brief's stated shift, not a finding).
- 06:01 (clock) coordinator: usage reset, continue. Correction: the '06:0x/06:1x/06:2x' stamps above were guesses; all those edits were made 05:45-06:00. Groups 11 and 12 ARE written in h_selftest.py (lines 322, 349), not yet run. 1Ds run PID 1694 at 18 min: VmHWM 1.89 GB, RSS 1.54 GB (cap 2.5 GB enforced by cpu2.py).
- 06:01:27 1Ds rerun ended rc 0: cpu 222.5 s (user 219.2 sys 3.2), VmHWM 1845 MB, wall 1120 s. g0_newer_after empty (nothing written in ../g0*). Next: quick.sh (selftest, validate, validate_t5, cost, wnorm), then 2DA.
- 06:03 quick.sh rerun: selftest 56/56 ok; validate ALL OK (8 cases); validate_t5 1DA/2Ds/1Ds OK (rows identical to XSC, eta0 by term 2 at rule rows), 2DA missing; wnorm done.
  CORRECTION to F6: eps_* binds only in D* (f12 = +1.000 2Ds, +0.716 1Ds at rule rows); in D_A the CLOSING binds, barely
  (f12 = -0.011 1DA, -0.009 2DA). W/qm_ pins (rho_t, f): 1DA (-21.61,-21.96) th0.625 vs (-20.47,-20.62); 2Ds (-26.22,-26.22)
  [adm th0.8125 (-26.18,-26.22)] vs (-24.70,-24.70); 1Ds (-29.17,-29.34) vs (-27.53,-27.70); 2DA (-20.31,-20.78) th0.6875 vs
  (-19.41,-19.53). W x 10^0.0499 at 1DA: (-20.27,-20.63) th0.625. Same with splits swept. Starting 2DA instrumented run next.
- 06:02:54 2DA run started (bg bbno3mv4a): chainH3 sh 8502, timeout 8515, cpu2 8516, evaluator 8523 (own). Output levelV_s2_4_-2.0_vq_dDK_WPH.json.
- 06:1x h.py: run_blocked(case, block) streams rule + same-floor over a whole grid keeping only candidate rows; run_case refactored through _row_result (same computation). selftest group 13 (+2). Backup run1/h.py.before_blocked_20261211. Not run yet (2DA running).
- sec48.md written (W normalisation what-if table); F6 numbers in it.
- 2026-12-11 06:10 UTC: 2DA instrumented run (PIDs 8502/8515/8516/8523, mine) still running, VmHWM ~1.08 GB at 7 min.
  Wrote mkfinal.py (assembles WPH_final.md from WPH.md + drafts + mkreport tables; formatting only). sec4.md §4.6 now
  names chainH2 (12-06: 1DA, 2Ds) and chainH3 (12-11: 1Ds, 2DA). Next: selftest (expect 61), validate_t5 (4 cases),
  mkreport, mkfinal, copy to S/reader/reports/WPH.md.
- 2026-12-11 06:13:38 UTC: 2DA instrumented run ended rc 0: cpu 116.3 s (user 114.3 sys 2.0), VmHWM 1056 MB, wall 644 s; g0_newer_after empty.
- 06:15 quick.sh: selftest 61/61 ok (1.0 CPU-s, 20 MB); validate ALL OK; validate_t5 ALL OK, all four cases (2DA rows identical to XSC,
  rule/same-floor/pins match at both c_r, eta0 by term 2); cost and wnorm unchanged. mkfinal.py -> WPH_final.md (no placeholders left).
  Copying to S/reader/reports/WPH.md.
- 06:2x (clock 06:15-06:35) Repository HEAD moved 573e1a34 -> 0b6d802d: WPF.md revised (958e18bf; qm_ corrected: part of W;
  (1, D_A) proved letter-free parts W = 11.928498, +0.6314 over record) and PHI-F.md (0c75dbcc) added. STATUS: "What this
  does to the margins is for WPH's aggregate." wnorm.py variant (c): the 1DA rule row alone (s1 1.16365e-4 = WPF's leaf),
  W x 10^0.0499 -> (-20.51, -20.66), printed pins missed by 0.036; W x 10^0.6314 -> (-21.09, -21.24), missed by 0.618;
  A1 holds at the lowered targets; best split stays 0.99. 5.3 CPU-s. F6 rewritten as withdrawn on WPF's side (interface
  rule remains: S_F, S_M with the same y). Template, summary, findings, sec48, sec5 updated; backups run1/*.before_wpfrev_20261211.
- 06:4x Final report assembled by mkfinal.py and copied to S/reader/reports/WPH.md (HEAD 0b6d802d, tree clean; nothing
  of mine running). Its md5 is in the hand-back. Handing back.
