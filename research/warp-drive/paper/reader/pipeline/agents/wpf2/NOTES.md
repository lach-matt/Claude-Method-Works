# WP-F2 notes (resume log)

Brief: S/brief_wpf2.txt. Task: PROVED upper bound on s_eta0 for (1, D_A) from the store, as a provider step.
Work only in S/wpf2/. Report -> S/reader/reports/WP-F2.md.

## Log
- 2026-12-13 06:54 UTC: started fresh (S/wpf2 empty). Created code/, out/.
- (findings from text trace, chapters/87 md5 102eaeba, P-APPC2 a0e95774 both checked)
  * s_eta0 = sup_p nu^-2 C_((inf,0),nu)(p) (87:6314-6315). WP-F1 form (fixed copy 4.2) = evaluator levelM_dz.py:1976:
    C_((inf,0),nu) = fx*max(C_P00, C10(nu), 4 k1(p) max(C00h, C00, C10(nu))), C_P00 = max(g1 C00h, C00) (87:7967-7972),
    k1 = ksharp*Krec(1+nu^.5 z') + (1-s1)^-1 nu^.5 rsharp (87:6865), fx = (1-x^psi_q)^-1 (87:9565).
  * Base forms 87:4348/4497-4505: C00^2 = 86pi^2*6*CS3^2*p2*w^4*sup_Sa v^4; C10^2 = 516pi^2 CS3^2 p3 w^6 sup_Sa v^6 (1+6L)^2,
    CS3^2 = 1/12 (87:4300), p_r = 1+12r^2+144r^4 (87:4371): p2 = 2353, p3 = 11773.
  * From index d (def:tl5-hfd-constants 87:7404-7408) on: C_(E,0)(y) replaces C_(E,r)(y) at every rank, with T(y)^2
    (87:6884-6888), and v0,w0 of per-face forms (lem:tl5-hft-face 87:5994-6003). So at Pi/aleph:
    C00^2 = 86pi^2 CE0(y)^2 T^2 w0^4 sup_Sa v0^4 ; C10(nu)^2 = 86pi^2 CE0(y)^2 T^2 w0^6 sup_Sa v0^6 (1+6 L2^nu)^2,
    L2^nu = max(nu L1, nu^1.5 L2) (87:5646); C00h same with y^h. p2/p3/CS3 absent there -> brief's dropped-p control
    applies only to a base-form variant. REPORT this.
  * One h0 per inequality (lem:tl5-hfe-face 87:7503-7540); index j (87:9205-9214): two families of forms per face
    (first order / zeroth order); eta0 parts incl. C00h use the family of the step. Omega/Lambda/aleph don't change Sa terms.
  * Choices left (report, don't make): 'merged' constants undefined (87:6060); forms per face; y0,y1,y0h; Lambda as a
    bound at the point; theta; x^psi_q (fx).
  * PORT-B entry_p0.py: y0 = mu^-2, y1 = mu^-1, y0h = y0*y0h_frac (CASES (1,A): 0.01); CE0f = ce0sq(y0,y1),
    CE0h = ce0sq(y0h,y1); cands = 13x13 offsets around medians; slabs (4*fg0 pieces in u), bgrid; SEL[k,j] per piece
    minimises zeroth-order score. Note ce0sq caches into provider's tree -> use own copy.
- 07:13 UTC: copied (cp only, from read-only dirs) into S/wpf2: prov/ = WP-PROV2 provider minus out/ logs/ (code.md5 50e9f35f
  checks clean); in/ = Job C cells wscan_cells_1_choice_cells.npz (40bd756f, 2636 cells), cinf_jobC_ksharp.npz (4877bbbd,
  per-cell k1_0nu), ksharp_jobC.npz (88f3bb08), su_choice.json (cf89f3e8); store/p70 (rundigest 58ae48a0.., 75 files =
  the cells' store digest). p70 holds L00 chunks 0..69 only; N0 (s = -1) leaves are in elements (1,1),(2,1) chunks 0-21,
  48-69, so p70 serves every S_a query; no cp from S/wpdp needed.
- Key facts: SEL/cands/slabs/bgrid are fixed in EntryP0.__init__ (letter-free, store-independent), refinement only
  changes FT tables/cover. cs3 installed (EP.CS=cs3, EP.T2=cs3.T2shim) as EntryPi3 does. DU2,RXX,BR2,D2,VQ,M11,M22
  (hence v0,w0) do not depend on tier2 -> cellbounds(tier=False) suffices for N0 cells and query cells.
  ce0sq reads pb/ce0_cache.json (keys for y0=1e10,y1=1e5 and y0h=1e8 present) -> no write. Own arb enclosure of
  C_(E,0)(y)^2 with tail bound used for the S_a constants.
- PLAN seta0.py: build P0 (EntryP0 w/ EntryPi3 TUPK/ARRK, same args as wscan: (64,32,8), mu 1e-05, sflat 3e-4, rule C,
  Z0 6.7, y0h 0.01, phi_sup wt.sup_arr from dump rates, nref 12, rtol .02, max 60000); check CSf/CSh on query cells ==
  cells file (exact) -> same SEL/forms as F. N0 cells: degenerate sigma=-1, t grid x x grid; v0 tables per (form c, slab k).
  Lambda per slab from store let:L1, let:L2 (Store.from_uv(u-slab, 1/2,1/2, -1,1)). k1 from cinf npz. s_eta0 in arb.
- 07:20 UTC: code/seta0.py written; selftest PASS (code md5 2aed3c09 at that time): T1 outward (ctl no_outward), T2a/b base
  C00/C10 vs exact rationals (ctl drop_p2/drop_p3), T3a own CE0 meets provider cache, T3b yh weight (ctl yh_half), T3c T
  factor (ctl drop_T), T4 cinf0 formula (ctl drop_4), T5a/b covers (ctl one cell removed), T6 N0 probe (ctl one_node),
  T7 bindings (wrong digest, other cells, s1 mismatch refused). Selftest cost 1.2 CPU-s, 75 MB.
  Smoke (tmp/smoke.py): Lambda on S_a from p70 served on all 256 slabs, L1 <= 3.81, L2 <= 39.0, Lambda_2^nu <= 1.39e-3;
  N0 tables 512x8 cells 2.2 CPU-s, probe ratio 0.9993 (<= 1, tight); k1 (arb) / cinf k1 = 1 - 1e-15.
- 07:21 UTC: started the full run (job.sh, log logs/run_p70.log, out/seta0_p70_jobC.*), background id brb5xi8m8.
- 07:24 UTC: stopped my own run brb5xi8m8 (3 min in, still in the EntryP0 build) to add two things before the long run:
  the output directory is made (drun.sh does not make it) and the bound is also computed at every theta row of WPH/1's
  case files (by_theta; only nu-dependent steps redone: T^2, Lambda_2^nu, k1 from cinf's nu-free Ksharp_Krec, zp, rsharp).
  Old log kept as logs/run_p70_killed.log; old code as tmp/seta0_2aed3c09.py.
- 07:26 UTC: selftest3 PASS on code md5 bfae4cf0 (1.2 CPU-s, 75 MB). ce0_cache.json md5 fc03efc7 before the run.
  07:26 UTC: full run restarted, background id bfxc4xo18, log logs/run_p70.log, out/seta0_p70_jobC.*.
- 07:24-07:30 UTC: wrote code/seta0_intake.py (H's intake: sets s_eta0 in a converted WPH/1 case file from drun's
  digests of the seta0 step; consumers block 'F2' for hbind --input F2). Its selftest NOT run (a job was running).
  Copied in/h.py (f9c4165b) and in/1DA_form_cr1.json (0bcdf1aa) for it.
- 07:34 UTC: coordinator: the author concluded the paper at its merged text; this work is closed as open work, to be
  kept for resumption. 07:35 UTC: stopped my run (PIDs 26728, 26724, 26723, 26714; it was at refinement level 4 of 12,
  74.1 CPU-s, VmHWM 390 MB; no output written). ce0_cache.json md5 still fc03efc7.
- 07:37 UTC: wrote NOTES-RESUME.md (the resume point), code.md5 (S/wpf2, everything small) and code/code.md5, and the
  PARTIAL report S/reader/reports/WP-F2.md. No job running.
