# R-WP-G1 notes (reader of WP-G1)
Started 2026-12-13 05:20 UTC. Brief: S/brief_rwpg1.txt. Deliver S/reader/reviews/R-WP-G1.md.
## Progress log
- 05:20 started; dir empty.
- 05:35 read report (0dc97a23 == S/reader/reports 0abb174d in words), brief_wpg1, wpg1/NOTES (25fbbd2f). code.md5 a49ca925 holds (97 files);
  data SOURCE.md5.check holds; all out/ md5s match report section 9.
- Text checked: 87 md5 102eaeba. 5824-5837 def:tl5-hfs-constants (f0,f1,f2; b_(o,s); r_(w,s)); 6394-6408 lem:tl5-hfv-conv;
  6413-6415 C_(P,rho)^v etc.; 7404-7416 def:tl5-hfd (K^D_rho, K^D_0 'formed in the same way'); 9238-9262 lem:tl5-hfj-conv
  (n continuous on D-bar in [0,1]; k_i uses z not zb); 9271-9272 is def:tl5-hfj-constants (not 'the closing').
  P-APPC2 1235-1248: eq:appc-split c_r^eta >= coefficient of eta0 in r^aleph; eta0# = min(s1/2, r/(2 c_r^eta), s1/(4 c_s^eta)).
- fport.py read in full: interval ops OK; branch pick OK; fjport OK (n=zb/c: below-branch exact k_o=1/c).
- weights.py: z_L -> zI (z), z_Lb -> zbI (z-underbar): mapping correct.
- wpp.py KDf(CP,K)=sqrt(sum_j (aD_j CP + bD_j K)^2): homogeneous deg 1 jointly. K0 = max(CP00*kA, CPz*kB); CPz = fx*max(CP00,C10,krec0) >= CP00.
  => K0 condition holds wherever kA <= fx*kB (G-side only!). Dump: d_kA in [2.30,2.72], kB in [3.36,12.06].
- TODO: m1 c_iv uses polygon float vertices with only 2 nextafter steps (check polygon exactness); S5 cover volume 3.906340 vs 3.906427 (sampling only);
  stub x = 15 Gauss nodes as points but m1 labels f2o/f2i/zfr PROVED.
- 05:55 copied wpg1/code -> rwpg1/code_orig, wpg1/data -> rwpg1/data (md5 OK). Launched K=3 stub smoke rerun (bg b3kj9c320)
  -> rwpg1/out/smoke_stub_K3_rerun.json, log rwpg1/logs/smoke_K3.log. Compare with wpg1/out/smoke_stub_K3.json (3a977f2a):
  rho R 1.1924738530216062e16, 0 R 1.6559047423079675e15, phi R 54915723246861.484.
- Findings so far (draft):
  M? S7 f0/f1 check circular (kap, C0 backed out of f0,f1 by the 5825 formula), NC1 never runs fport -> tests do not prove the port's f0/f1.
  m: S8 includes 45 of 600 cells outside D^kappa (nobox 675) served the base's own value -> vacuous there.
  m: c0prod docstring 'b=1 reproduces PORT-B C1 (checked in selftest)': not checked (true by code inspection).
  m: K0 condition: CPz = fx*max(CP00,..) >= CP00 so K0 holds where kA <= kB (G-side); dump kA/kB <= 0.773 (d_kA). But k1mu,xpsi do
     NOT drop out: needed to prove the condition. Alternative w/o condition: Minkowski KDf(C,max(a,b)) <= KDf(C,b)+KDf(0,a).
  m: r_M0/R0 <1e-6 only for G's inflated R0; case file rows give 3.1e-6 (theta .6875) up to 1.9e-5 (theta 1).
  m: Phi is theta-independent; hconv sets only theta 0.6875 row (F's C(theta) would let all rows be set).
  m: run_g1.sh: no guard against live store path; copy step is a comment; no external expected-digest binding; CINF typed by hand.
  rowc: store-based glab capped at MIXED -> PROVED unreachable even on a pure store; R_0 label ignores the K0 condition.
- 05:35 UTC (date -u) CORRECTION: the '05:35'/'05:55' times above were not from date -u; the smoke rerun actually started 05:32:04 UTC
  (bg task b3kj9c320, PID 10903). Context was compacted at about 05:33; resumed from these notes.
- Item 4 data read (diag_store.json): hot cells at v in [1.74,1.87] and [2.13,2.26], letters store/stub log10 Lk1 2.6, Lk2 4.2, Lk3 6.1, LR3 5.8;
  hyb/pcs max 3.67 dec; pcs/nodes max 0.029 dec. store_account refusals engine 63232, missing-leaf 62430.
- 05:46 UTC smoke K3 rerun DONE (rc 0, final code g1run 11b429e3/m1 b2c56e4c; recorded run used g1run 5434b3cc/m1 d65ebfee):
  rho/0/phi R equal bit for bit (hex equal); m1_stats equal except the new cpu key; compare block equal. 71.1 CPU-s, 528 s wall,
  VmHWM 294. out/smoke_stub_K3_rerun.json c4c4622a.
- f0/f1 are NOT served in any G run (no C0 table): m1_serve = zfr,f2o,f2i. So S7/NC1 weakness changes no figure (latent for C0 table).
- K0: PORT-B o1 zfr LOWER end min over all 19,833 boxes = 3.2247 > max node kA 2.72; CP00 <= CPz structural (fx>=1);
  so K0 holds wherever kA <= 3.2247; cheap proof route needs kA upper ends (k1mu, xpsi) per cell. aD_j, bD_j > 0 at all nodes.
- h_conv (WP-PROV2 78dcf05e) line 152 'C[consumers] = cons' REPLACES the consumers block -> consumers.rowc dropped; hbind binds
  only F,G. Report hook 4's 'for h_conv to bind like its other consumers' is false.
- Store copy analysis (my copy rwpg1/p1Acopy_r, 2.7 MB): hot letters (L3 ~1e8, k3 ~1.8e7) are on the STRIP rows (x,1) row 8
  v in [1.8667,2.0375], (x,2) row 0 v in [1.9625,2.1334]; G's hot cells v [1.7395,1.8693] and [2.1307,2.2605] overlap these by
  ~0.0026 in v. Element (2,2) (u in [-4.41,-1.94], v>1.877) is ABSENT from the copy -> fell back to stub; full store may be larger.
- Case row th0.6875: r=0.001, s_eta0 3.328e8, s1 1.1637e-4 -> eta0# terms 5.8e-5, 2.13e-18 (binding), 8.7e-14.
- 05:51 UTC code_fix/test_fport_exact.py (exact rational transcription of 5825-5826, 6394-6399, 9238-9244 + 7 mutations of fport.py
  run as code): on code_orig ALL PASS (3200 pts/400 boxes, branch -1:2, 0:337, 1:61; dominated 255), all 7 mutations caught,
  3.0 CPU-s; out/fport_exact_orig.json.
- BREAK B (brk_f0: fport f0 without 1/c): ORIGINAL selftest ALL PASS (incl. NC1) -> gap demonstrated. log logs/selftest_brk_f0.log
- BREAK A (brk_min: m1 nT_up reduced by min over boxes): ORIGINAL selftest ALL PASS -> box reduction untested (S8 tiny cells meet
  1 box; S9 child<=parent survives because c tightening). log logs/selftest_brk_min.log. CPU so far ~92 s.
- NEXT: build code_fix (full copy of code_orig + changes): m1 red_last + effective_labels; selftest S8 effective, S8b box-lookup
  enclosure + NC5 (min), S11 exact port + NC1' (mutated port); rowc K0 label + store-PROVED rule + moved-store control;
  run_g1.sh live guard, EXPECT_DIGEST, ulimit, fatal fall-back check; copy_store.sh; k0check.py. Then rerun tests, K3 e2e on
  rwpg1/p1Acopy_r (digest f10569a9...).
- 05:58 UTC code_fix built (m1, g1run, selftest, rowc, run_g1.sh patched; k0check.py, copy_store.sh new; code.md5 regenerated 100 lines). fixed selftest ALL PASS 17.6 CPU-s (S8 555 cells/45 dropped, S8b 40 cells all multi-box, S11, NC1p/NC5/NC6 caught) [before S8b rng split]; rowc fix selftest 10/10; orig rowc controls: s1+1ulp refused, moved store (c00068 removed, digest 162854f5) refused by assemble and hconv; guards T1-T5 refuse; copy_store digest f10569a9 = WP-G1's. Launching e2e K3 run_g1.sh (code_fix) -> ctl/e2e_K3.
- 06:04 UTC e2e K3 (code_fix run_g1.sh) done rc 0: 0 R 3.1207074728862444e18, phi 1.8080649983404413e17 = WP-G1 postpass bit for bit; rowc rows identical except R_0 condition_label FLOAT/condition_src added; SHA256SUMS OK; post-G NOT CLEAN (7 letters 8203 pieces each); post-G snippet rc 1 without ALLOW_FALLBACK (-> exit 4), 0 with. .part checkpoint left in OUT (also in WP-G1's). Now: rerun fixed selftest after S8b rng split -> out/selftest_fix2.json, logs/selftest_fix2.log
- 06:14 UTC fixed selftest after S8b rng split: ALL PASS 16.2 CPU-s, S9/S10 equal to original (0.036/1.97/5.95), out/selftest_fix2.json 0228cd4f.
  Added rowc.py bindcheck (hset/conv/rowc[/h]) + 3 selftest checks -> rowc selftest 13/13 (rowc d73256cb). Added c0table.py resume src check
  and m1.BoxTable C0 src check (o1 md5); tested: good table loads, forged src refused by both. Fixed selftest rerun ALL PASS 16.9 CPU-s
  (out/selftest_fix3.json e0f95b04). code.md5 regenerated dfd341fe (100 lines OK). code_fix.diff written. e2e K3 used m1 49f24822/rowc 52b6ef70
  (later changes off its path). NEXT: write review S/reader/reviews/R-WP-G1.md, fixed report rwpg1/WP-G1.fixed.md, hand back.
- 06:20 UTC review written S/reader/reviews/R-WP-G1.md (md5 68563fab); fixed report rwpg1/WP-G1.fixed.md 66ad31dd; code_fix code.md5 dfd341fe. Verdict CONFIRMED WITH THE FIXED COPY AND FIXED CODE. Handing back.
