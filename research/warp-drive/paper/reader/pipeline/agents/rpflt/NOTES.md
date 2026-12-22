# R-PREFLIGHT notes (independent reader)
Started 2026-12-06. Brief: S/brief_rpflt.txt. Deliver S/reader/reviews/R-PREFLIGHT.md (+ S/rpflt/PREFLIGHT.fixed.md if fixes).
## Progress
- [ ] read report
- HEAD now 34d24ea8 (PHI-G commit after 04c33b08); PREFLIGHT.md in repo unchanged since 04c33b08. Repo copy md5 34f3da35 (rewrapped), orig bace7eee.
- All §10 md5s match (checked). Diffs saved: rpflt/d_p1_pf5.diff, d_pf5_pf7.diff, d_pf7_pf8.diff.
- patch1: K3 floor = max(k3n.max, fac*L[th|sb]) enters s0 and PRE k3 only (CHECK other k3n uses!). G^Phi: conv_s=Snorm(sqrt(sum_j mu^j (sum qq mu^-j'/2 2G_j')^2)), G interp (t,s) in log via RGI w/ clip, replicated over x. Gm1 = max over j'<4 at mu=1.0 of Gmax (rho_t factor, recorded only).
- patch5: 'step' switch never referenced in code (slabs always on when PF_TAU nonempty). pf_sf tau: xmo_=min(u_end,(vv[-1]-vv)/KAP-10) (vst=vv[-1] not 7/2?) ; edges span [uu0,u_end] so tau>u* dropped. CHECK vs text/SLAB-G.
- 16:00 setup rpflt/run (copies pf7 04ddb396, pf5, mk6, pf.sh/runR.sh with path changed; symlinks g0..g0k in rpflt/). c7p.sh driver.
  Launched RC7p (1,D_A) full rule (bg task bo6d0v1v6, PT 5400). Next: R5 1A restricted, then RC7p 1S.
- SLAB-G finding: text's S_F at (1,D_A) ABOVE record by +0.054/+0.070 (phi(tau) +0.07..0.09; face slant -0.03; strip +0.014);
  PREFLIGHT (d) S_F -0.073 vs trapezoid at same row?! PREFLIGHT keeps evaluator phi(u,v) at nodes (no phi(tau)). INVESTIGATE.
- (1,D*) present f pin: with per-row constants (offset +0.0145) XF1's -27.70056 -> ~-27.686 > -27.70: "no finer x grid saves" true for x only.
- 16:10 sf/sfcheck.py: PREFLIGHT pf_sf on SLAB-G dump (1,D_A) XSC row reproduces dSF -0.0731 (m=4). Split: outer +0.0166, INNER -0.1178.
  sf/sfdirect.py (fine quadrature of text faces, evaluator weight): outer -0.0145, inner -0.0182 (linext) / -0.0213 (clamp) = SLAB-G Tuv.
  CAUSE: pf_taumax takes columns only at grid u-rows; tau1<=u* cut drops last row (-2.0228) for v>2.78 -> inner sup falls to
  row -2.05.. (a_o ~7.5 near u*) instead of the face's corner u=u*-k(v-1/2). Under-estimate ~0.10 decade on Sigma_2. => (d)'s
  +0.005 in (1,D_A) f is an artefact; correct tau face (eval weight) S_F -0.017; text's (phi(tau)) +0.06 (SLAB-G).
- 16:05 myfront.py (independent rule/front reader) on C7p/C7r/C7s records. 1A C7p rule -21.12201/-21.08148 (th .75 sb 3e-4 spl .99 x .25),
  same-floor(f>=-21.13) -21.12633/-20.36570 (th .625 t2 .03 x .45); f>=-21.18: -21.16929/-19.43547; f>=-21.23: -21.22578/-19.20356.
  2A C7p rule=same-floor -19.97478/-19.40240; C7r 2A rule -19.97038/-19.97078, same-floor -19.97514/-18.87902.
  1S C7p rule -28.30874/-28.04449, same-floor -28.30874/-28.03585, next -28.31909/-27.67421. 2S C7p rule=sf -25.12709/-25.00637; C7r 2S -24.97935/-24.99153.
  RC7p 1A relaunched 16:00:54 (pid 7791), load ~8 (another agent's rslabg job too).
- 16:20 Checked (all match records): §1 L/K3 table (KF1 k3floor), §2 rows & pin rows, §3 R0-R5 table and splits and offsets, §4 RGE/RGG,
  §5 T5 table, §6 XF1 rows, §7 C7/C7p/C7g/C7r/C7s rows, front table, chart-g slack rows (C7s fronts shifted; rule recomputed), §0 Δ table.
  §8 (1,D_A) margin arithmetic all reproduce; D* p arithmetic reproduces (p >= log(L3/q)+1-rho_ij, L3/q 1e27..2e28).
- NEW M3: x3.8 chart factor is already inside 2G^rho_ij (lem:tl5-hfphi-residual (a): n_alpha has t_(a1 b), h'^-a2; P-APPC2 1216-1219
  "with the element's chart t, sigma"); B-SOLV's x3.8 was for holding B^rho against rho_t directly. So "0.06" double counts.
- P-RES2 per-element factors are max over nodes of the USE SET (ana.py), seed-1 provisional background, chart A; (2,1) max on row u=-2.
  B-SOLV: layout B moves box ends only; use intervals unchanged. R-PHI-C: 2G^rho needs production's g-hat (F1); +0.042 at (1,D*) node; D_A not measured.
- P-APPC2 1350-1366: rule = bound/10 rounded down; (2,D*) precedent: same rounded f, looser rho_t row taken ("looser one as printed").
- PREFLIGHT cites neither SLAB-G (13:57) nor R-PHI-C (13:07), both committed before it (15:51).
- 16:25 built run/levelM_pf7c.py (md5 265be42a; mkpf7c.py; diff ../d_pf7_pf7c.diff): switches 'corner' (inner-face rows refined 5e-4 near u*)
  and 'tauw' (phi(tau1,tau2) at nodes). sf/sfcheck2.py on SLAB-G dumps, m=4: 1A S_F corner -0.0015, corner+tauw +0.0795 (direct tau +0.066);
  2A corner +0.0127, +tauw +0.088; 1S corner+tauw -0.024 (PREFLIGHT -0.793). => in 1A f ~0.07 below PREFLIGHT's (d).
- 16:30 D* corrected faces (sfcheck2, m=4): 1S S_F -0.024 (PF -0.793), 2S +0.004 (PF -0.385): "slack widens to 1.06/1.23" artefact.
  R5 queued after RC7p (bg bynk4os5k, r5.sh). Then C7c 1A (c7c.sh ... RC7c step,tau,opt,strip,corner,tauw), then RC7p 1S.
  HEAD now 8f5aa4a3. Review draft: rpflt/R-PREFLIGHT.draft.md (to be copied to S/reader/reviews/R-PREFLIGHT.md).
- Other findings: ulimit (n, line 8); "less than one decade" 1.09 (n, 437); Lambda3/q source is B-SOLV §12 item 5 not 12.L (n, 487);
  §9.7/§8 520-522: factors are node maxima over USE SET U_ij in chart A on provisional g-hat; layout B moves box ends only (m);
  C7r bolded as (2,.) target = best case of a tight cover (m).
- 16:35 drafts: part_item1.md, part_item2.md (offset; R22/R22Q depend on (sb,th) only, G1X on sb -> R2 = text's per-row), part_item3.md
  (placeholders RESULT_*), part_item4.md. CORRECTION: same-floor row is NOT robust either (1A slack same-floor -20.35 vs -20.56);
  the front a few hundredths below is. k3scan used ulimit -v, evaluator runs an RSS watcher (n line 8 confirmed).
  §7 line ~425 "G^Phi alone ... 0.473" is Δlog C_f; f change in (2,D*) is 0.457 (n).
- 16:26 RC7p 1A DONE (25 min): rule row and the 65-point front bit-identical to PREFLIGHT's C7p. RR5 started 16:26:03.
  Queued (bg chain): RC7c 1A (c7c.sh ... corner,tauw), then RC7s 1S (r7s.sh: restricted to th .8125, th2 .1, sb 1e-3,3e-4, spl .95,
  list maxima overridden to C7p's pflt values -> should equal full-rule rule and same-floor rows).
- 16:42 RR5 DONE: = XSC rule row field for field (and = pflt R5). RC7c chain next (bm1jrdwnh), then RC7s 1S.
- 17:42 RC7c slow (12 min CPU at 58 min wall, ~22% CPU); PT kill at 18:11:47. Fallback rc7cr.sh (restricted th .625,.6875,.75; spl .99,.9,.8; overrides) prepared.
- 17:52 stopped r7s waiter (buefmxsko) so r7s gets a fresh timeout after RC7c ends.
- 18:12 RC7c (full rule) KILLED at PT 90 min, no record (22% CPU under load 8). Running fallback rc7cr.sh (restricted), then r7s.sh; PT now 3300 s, outer 3500 s.
- 19:0x coordinator: ch87 now 134adfed (P-SLABTXT merged): upper-integral paragraph after lem:tl5-hft-face (faces Σ1(t,v*), Σ2(u*,t),
  sup a_o(t), a_i(t) -> consistent with M1), 𝔲_M per τ1-slab, α,β,ρ and forms fixed face by face (-> (b) per slab admissible).
  Cite 6a21e38a lines (git show 3c31e3f5:...). Shifts: 5620->5623, 9774->9817, 10121->10165, 10509->10564 (n_α 10513->10568), 11929->11984.
- 19:04 RC7cr DONE (52 min): restricted th .625/.6875/.75, th2 .03, sb 3e-4, spl .99/.9/.8, corner+tauw, list maxima set.
  rule -21.19323/-20.94121 [-21.20/-20.95] (th .75 spl .99 x .17): f -0.071 vs C7p rule (= face-integral estimate -0.0707);
  same-floor -21.19661/-20.25430 [-21.20/-20.26] (th .625 x .35); next -21.21/-20.25; floor-.05 -21.25/-19.37; floor-.10 -21.29/-19.23.
  (2,1) margins: rule 0.78 (was 0.64), same-floor 1.47, -0.05 2.36, -0.10 2.50. One matched front row (th .6875 spl .8 x .25) moved -0.032/-0.032.
  Full rule >= restricted (superset): full-rule f target >= -21.20. 19:05 launched r7s.sh (1S restricted reproduction), bwjppjsns.

## 19:20 P-APPC2 cites corrected (443c510e)
- targets "at the choice ... rounded down" 1349–1350; "chosen again by the evaluation's rule" 1355; "In three cases ... optimum" 1359;
  (2, D*) precedent 1361–1364; eq:appc-target 1216; 𝒢^ϱ_ij "with the element's chart t, σ" 1219–1221.
- Edited part_item1/3/4, part_findings (M3, m1, n6), fixcopy.py (3 new_str cites). Backups bak_*.
- RC7s at 14 min wall, 3:43 CPU, RSS 1.1 GB.

## 19:30 RC7s done; review assembled
- RC7s (1, D*) restricted, list maxima from KF1 1S: rc 0, 23.7 min, peak RSS 1,847 MB, record a09ea88e.
  Rule row = C7p 1S's, all 30 fields; same-floor −28.30874 / −28.03585 (s_b 3e-4, x 0.485348) bit for bit.
- Filled item 2 (device in D*), item 3 row, verdict bullet. fixcopy.py rebuilt: PREFLIGHT.fixed.md 553c79a4 (30 edits).
- assemble.py now lists record md5s. Review: S/reader/reviews/R-PREFLIGHT.md 73f0c794 (737 lines).
- Hand-back next.
- head: HEAD 4913123c; review re-assembled (see md5 in hand-back)
