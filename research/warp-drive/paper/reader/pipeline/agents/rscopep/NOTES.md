# R-SCOPE-P notes (reader of SCOPE-P)
Started 2026-12-13 00:56 UTC. Brief: S/brief_rscopep.txt. Review -> S/reader/reviews/R-SCOPE-P.md
Rules: no runs against S/wpdp/runs/p1A; work only in S/rscopep; jobs nice19, 1 thread, <2.5GB.
## Progress
01:05 Read report (dabcc99f ok), its brief, scopep NOTES, R-SCOPE-W, SCOPE-W.fixed §0 §4, P-APPC2 1215-1330, W-L2 §6.2.
Candidates so far:
- 7.1 margin 0.964 = W-L2 V0x at PRESENT PIN'S LEAF (theta .6875, x .2); SCOPE-W plan picks front row from S5 margin
  (R-PREFLIGHT 0.51 rule / 1.20 same-floor / 2.09-2.23 front); SCOPE-P has no S5 in plan/calendar (S5 30-125 CPU-h on
  s1C_r's cores from 14 Dec, 4-12 GB) -> CPU conflict with M3-M5 and E run.
- 0.094 gap: = 0.1051-0.011 (evaluator XSC row); V0x row gives 0.0736-0.011 ~ 0.06 (pins -20.44 -> -20.50).
- 0.04/1%: W-L2 WPE-leaf rows (closing binds) also lose 0.04 V0->V0x, so cost is not via W only; "because W carries
  e^(phi/2)" wrong/incomplete; f_ij = f e^(phi_ij/2) (eq:appc-target) also carries phi.
- s1 enters also eta0# and rho# third term (eq:appc-budgets) - formula 7.1 only via eps_*.
- seam-hot row uses dS=1.6 (S_F) not log(S_F+S_M) (~1.2).
- post-passes ~100 CPU-h (SCOPE-P) vs 125-240 (SCOPE-W).
- p1A G^rho for (1,1),(1,2) +0.79,+0.73 dec vs layout A (R-SCOPE-W m4): binding element may change.
TODO: rate test scaling exactness (G rate-dependent?), P-F7b, lem:tl5-hfpi-c1, u1 elsewhere, WP-GF, RIG-LIE2, R-WP-PROV M3, rerun W hook, p1A chunks.
01:0x KEY (time not read; corrected): RIG-LIE2 proves K3 >= L=3,791.25 (1,D_A); PREFLIGHT/SCOPE-R: L=3,801.29 at rule row = x1.382 the case's
  2,749.65; SCOPE-R KL run: rho/10 -0.0945, f/10 -0.0010 (x rechosen 0.2->0.3). So Delta-s1=0 rows in 7.1 impossible,
  and s1 hits rho_t (not f) -> not via eps_* only (eq:appc-budgets 3rd term / eta0#). R-WP-PROV M3's 0.93 lower end
  also below L. WP-GF: 152 blend-strip hot cells genuine neighbour, k3 4.3e4-1.8e7, "refinement handles them".
01:06 Verified on S/scopep/p1Acopy: 1,400 cells (88 chunks of 32 + 8 of 8 per level index;
  96 chunks; (1,1) c0-23, (1,2) c24-47, (2,1) c48-71, (2,2) c72-95), 160 hot, k3 42,623.5-18,475,972.6, non-hot max
  2,568.33, median 1,383.1. Hot = (1,1) top sigma-row (s lo .684) + (1,2) bottom sigma-row (s lo -.8998), 5 t x 16 x
  each. SCOPE-P's census right.
- chapter 87 l.4619: S_F = mu^(-N/2)(outer + inner) = SUM of faces. Case 1DA_form_cr1 rule row: S_F 4.296e13,
  S_M 4.393e13 -> S_M share 50.6 % (not 62 %; 0.419 is WPH selftest ref_row). On 46-chunk copy S_F sum rise =
  1.238 dec (not 1.60) -> (S_F+S_M) rise ~0.96 -> seam-hot m ~ -0.1 at s=1.05 (not -0.7).
- p1A now at c00058 (01:02 UTC). Plan: copy c46-58, check (2,1) hot set, rerun F.
01:08 Copied p1A c00000-c00058 (59 chunks, sha ok) to rscopep/p1Acopy (config/levels/gphi el_1_1 from scopep copy).
  NEW: (2,1) 352 cells written: 32 hot (top sigma-row = (2,1)/(2,2) seam, k3 3.3e5-1.85e7), NON-HOT MAX 6,788.6
  (t .54-.90, s .47-.68, x -.125-0), smooth rise toward large t, sigma -> interior max no longer 2,568.
  p1A does not refine non-hot leaves -> final store K3 >= 6,788.6 (x2.47 case 2,749.65) unless retol.
  SCOPE-P M1 "retol to about 2,600 in the strip" is below RIG-LIE2's proved L 3,791 -> infeasible.
01:1x launched runF A46 (46-chunk copy, default scan) bg
01:12 (date read 01:12:05) F A46 running (PID 17978). s_u(p) text check: lem:tl5-hfpi-c1 (87:10882) "𝔲₁ a positive
  continuous function on D̄" OK; STRONGER citation is lem:tl5-hfxi-choices (87:10307): weights used only through
  point values + continuity; explicitly allows functions fixed before evaluation, continuous, multilinear on each of
  finitely many closed cells covering D̄. Carried to Θ by lem:tl5-hfxi-theta (g) (10390) and to Π by rem at 11076.
  So s_u(p) admissible, no text change; SCOPE-P cites only hfpi-c1 (n: add the stronger citation, and "fixed before").
01:2x K3 detail: stored k3_1A is at k3b.CASES (1,A): theta 11/16, mu 1e-5, sb 1e-4; recomputed by k3b from stored
  letters: leaf 1791 6788.56 (sb 1e-4), 6803.90 at case row's s_flat 3e-4. All 1800 copy leaves may_1A True.
  (2,1) non-hot leaves > case 2749.65: 99; > L 3791.25: 42; > 1.08L 4094: 34; > 5000: 7. p1A config tol='thr'
  (21332.03) -> these are never refined -> final store K3 >= 6788.6 (x2.47; 0.393 dec at fixed x_z 0.2).
  WP-D is_hot supports tol mode: k3 > (1+tol)*lref (RIG-LIE2 L) -> the right K3 retol, not "about 2,600" (< L).
  K3 cost route: SCOPE-R k3run: KL (x1.382) rho -0.0945, f -0.0010 (x re-chosen 0.2->0.3); K8 rho -0.061 (non-monotone,
  unexplained list dependence). (1,D*) KL x1.235 rho -0.147. So K3 hits rho (the (2,1) margin is a rho margin), not f.
  SCOPE-P routes Delta-s only through eps_* with W: wrong path. h.py costs ~1 CPU-s but cannot re-choose x_z (constants
  in case file formed at x_z by the evaluator) -> K3 effect needs evaluator (SCOPE-R route).
01:2x Checks: scopep 27 md5s in §10 all match. §1.4 table reproduced exactly from ebud_1A_V0x.npz (rho form,
  fine=B+O+E, coarse=M0,M1p,F0,F1p,H0,H1p; dc=(s-lam-df Rf)/Rc). 0.44/1.06 = e-form (1-lam)/sum e. Shares of tightest 10%
  reproduce. n: "sum of upper-end elasticities 1.00-1.33 (median 1.21)" is ebud's GROUP sum incl couplings; ebud2's
  per-name upper sum is exactly 1.00000-1.00002 (degree-1 homogeneous in B and sqcO3).
  E cost arithmetic checks (144/533/1543; 104/357/1000; 248/890/2543).
  n_x: aniso box K ((t,s) 2^-8, x 2^-4 = 16 pieces): B_0_3 vertex 0.38919 = +2.06% over max(A, p4_00+) (a lower bound
  of the box max); C ((t,s) 2^-10, x 2^-4): +1.04%. Fine tier budget at s=1.05 is 1% -> n_x=8 unsupported, 16
  marginal; honest n_x 16-32 -> E ~390-4,100, central ~1,400 CPU-h (s=1.05); s=1.10 fine 2% n_x 16 -> ~1,070.
  S_M 62% and 0.419: from h_selftest's synthetic ref_row (S_F 2.7e13, S_M 4.39e13), not the case (50.6%).
  m1 table: inputs match wpp.py INPUTS (15) + CP0, CP00; f0/f1 at 87:5825-5826 OK; f2o/f2i 87:6394-6399 OK, but
  f2 (fallback) and f2o/f2i carry Omega-hat (not listed) -> n. "worse branch" = f2 (>= both) - fine.
  def:tl5-hf-rates (87:3878): admissibility homogeneous in (a_o, a_i), E_o,E_i >= 0 -> s>=1 keeps admissible; PROVED ok.
01:24 F A46 done: W (entry_txtPi1L2) = 12.471567741961694 (reproduces SCOPE-P 12.471568), s_u 0.125/0.125, Sigma^Pi 70.0%,
  served 7,607, missing-leaf 42,625, 164 CPU-s, 435 MB. G lead leaves k3 check on 46-copy: 352-359, 712-719, 1008-1015,
  1368-1375 hot (9.7e5-1.85e7); 1016-23, 1376-83 cool 1.79e3-2.57e3; 936-43, 1296-1303 hot 1.1e5-8.9e5. Claims hold.
  p1A chunk times: c00050 23:44:55, c00060 01:17:56 -> 9.3 min/chunk lately; level 0 end ~06:30-07:00 13 Dec.
01:25 launching F B46su2 (s_u forced 2 on 46-copy).
01:3x wpd.py (15288c29) has cmd_retol: "after the threshold rule finished, tol 0.08", LREF 1A = 3791.25 -> refines every
  leaf with k3 > 4094.55 over the whole cover. WP-D §3.3/§5.4: retol 0.08 is the designed step; model estimate
  257-394 core-h letters (seed 1, overstated per WP-D l.279). wpd_run.sh has no retol call; not in SCOPE-P/SCOPE-W plans.
  R-WP-PROV m7/m8: refine-named not written; planner.py --leaf exists (code_fix). M4 needs the owner's level writer.
01:4x review draft written to rscopep/review_draft.md (placeholders @@...@@ for B, H runs, md5s)
01:36 tools/mkfixed.py written and tested (anchors checked against the original; uses tools/bfill.txt for run B's text,
  keys B_DW B_M2 B_M3 B_LEVER B_ANS B_LEV B_SUM6 B_SUM4). Next: B result -> bfill.txt -> mkfixed -> h/hruns.sh ->
  fill review_draft placeholders (calendar central 1-5 Jan, optimistic 24 Dec, totals central 1,100-1,450) -> copy
  review to S/reader/reviews/R-SCOPE-P.md -> md5s -> SubagentHandback once.
01:41 F B46su2 done (01:25:00-01:40:30): W (entry_txtPi1L2) = 11.928497971430534 at constant s_u = 2 = the stub's 11.928498
  to every printed digit, same W box ([-0.0539,-0.0234],[0.875,0.9375],[0.8125,0.875]); entry there 0.01943 -> 0.005565
  (factor 3.49). cell-over-evaluator-node C1 ratio max 1.99 (40/645 >1) at 0.125 -> 6.85 (160/645 >1) at 2: seam cells
  pay. 170 CPU-s, VmHWM 438 MB. RuntimeWarning sqrt line 207 appears in every run incl. SCOPE-P's own (not B's).
01:46 h/hruns.sh run (0.7 CPU-s): base rho_t -20.47 f -20.62 (th0.6875); wpprov (outer 1.1339) -21.33/-21.48 = WP-PROV
  reproduced; wpprov_sum (0.7522) -20.99/-21.14 (shift -0.52 not -0.86); sp46_outer -21.78/-21.93; sp46_sum
  -21.43/-21.58 (-0.96); sp46_sum_W0 same -21.43/-21.58 (closing binds, W irrelevant); sp46_W_only (W+0.543)
  -20.76/-21.12 at th0.625 (rho -0.29, f -0.50). Seam-hot row about -0.2 at s=1.05 before K3.
  Fixed copy built by tools/mkfixed.py (41 marks). Review filled by tools/fillreview.py -> rscopep/R-SCOPE-P.md, then
  copied to S/reader/reviews/R-SCOPE-P.md. Next: SubagentHandback.
01:46 review at S/reader/reviews/R-SCOPE-P.md md5 d28d24c34bf474c15473d3f148f437e2 (328 lines); fixed copy S/rscopep/SCOPE-P.fixed.md md5 b6a2bc16c7de42c503d414cdad71fdf8 (977 lines, 41 marks). Handing back.
