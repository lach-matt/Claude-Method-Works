# WP-AX notes (resume file)
Brief: S/brief_wpax.txt. Report goes to S/reader/reports/WP-AX.md. Work only in S/wpax/.
Repo reader dir: /home/user/Claude-Method-Works/research/warp-drive/paper/reader/ (read only).

## Log
- 2026-12-12 10:51 UTC: started fresh. Reading phase.
- 2026-12-12 11:02 UTC: reading phase done (context was compacted once). Conclusions:
  * WPF reads only M^aleph and the 6 off-diagonal A^Xi_(ij') (i<=3, j'<i) per cell; a_C^aleph optional (else |C| M^aleph);
    A^Xi_(ii) only for plain alpha. r_0, max|DZ|, max|D2Z| enter only k1 (not at index aleph) -> not read by W.
  * Recursion for N=4 needs M'_{0,1,2}, F'_{0,1,2}, H'_{0,1} (H'_2 not needed):
    A11=M0 A10=F0; A22=2M0 A21=2F0+2H0M0+M1 A20=2H0F0+F1; A33=3M0 A32=3F0+6H0M0+3M1
    A31=3H0A21+3F1+3H1M0+M2 A30=3H0A20+3H1F0+F2.
  * PHASE: M', H', F', M^aleph, a_C^aleph are max over single words / sums over single Z -> NOT torus-phase invariant in
    general (T^2 rotates span{K13,K14,K23,K24}).  Family (Frobenius over all words) norms ARE invariant.  Route A uses
    phase-invariant bounds from proved family norms: H'_m <= H_m (WP-CPL); F'_m <= (FD_m^2+FY_m^2)^1/2 (WP-CPF);
    M'_m <= sqrt7 * M_m (lem (c)); M^aleph <= M_0 (or single-letter Frobenius max). Route B: per word with phase sup.
  * Evaluator stub: al[i][j'] from levelM_dz couplings(); M' ~ sqrt7 csup; NodeStub.M = max al[i][i]/(i sqrt7).
  * Precision-study hook: S/wpz/wpf/wpfrun.py node_letters(st) (aC, M, A).  Run: runw.sh (WPF_NODES=1000 WPF_QMIN).
  * wpf.alpha_aleph(j,nu,aC,A); family_aleph(mu,M,L,m',r,A,alpha) = min(mu^1/2 M (Lm')^1/2 + (r/2)^1/2 alpha_lt, (r/2)^1/2 alpha).
- 11:05 UTC: precision study set up. S/wpax/wpfx = copy of S/wpz/wpf (ev, g0* symlinks), wpfrun.py patched (md5 70416252):
  env WPAX_KM (M^aleph and a_C), WPAX_KA (off-diag A^Xi), WPAX_AC=iM (a_C -> |C|M), WPAX_TAG (output suffix). WPF_NODES=0.
  Queue driver S/wpax/runq.sh "SEED DOM QMIN KM KA AC TAG" (AC '-' = none), job wrapper S/wpax/job.sh, log logs/wpfx.log.
  Node sensitivity (wpfx/sens.py -> wpfx/out/sens.json, 6.5 CPU-s): letters ~linear in KA (factor 2 -> +0.24..0.29 dec median),
  KM factor 2 -> +0.02..0.21 dec median.  Batch 1 started 11:06 (bg): (1,A),(1,S) x {KA2, KM2}.
- 11:20 UTC: written (not yet run): code/axfloat.py (independent float, reuses ffloat 37a6b204 for p_K and R^D,R^Y; own R^V
  weights, rotation model for the phase sup, family norms, Route A), code/cmpax.py (true vs stub at evaluator nodes ->
  cmp/cmpax.jsonl), code/axmod.py (Route A addq, func A: reads cpl (M_m,H_m) + cpf (FD_m,FY_m) sidecars of the chunk, bound;
  writes Mp_m,Hp_m,Fp_m (m<=2), A_j_jp (j<=3), Maleph; PIN axmem.py), code/axmem.py, code/axcheck.py (exact checker),
  code/axself.py (selftest), axtest.sh (PART s1x|tB2|s1|s2|refuse).  mods/{cpl,cpf,wpdlike} = copies (md5-identical) of
  S/wpz/run/code (cplmod 2d86d7dd), S/wpcpf/code (cpfmod 58dc59e4), S/wpcpf/addq/wpdlike (wpd.py 1477e3e6).
  pilot/{s1,s2,tB2,s1x} = copies of the four pilots (s1x carries cpl/cplb/cplc by 2367c21d).
  Plan order after batch 1: axfloat timing -> cmpax -> axtest s1x, refuse, tB2, s1, s2 -> axself -> W batch 2.
- RESULT (1,A) KA=2: log10 W 11.943606 vs 11.928498 base (+0.0151 dec), 203 CPU-s, 817 s wall, 428 MB.
- 11:33 UTC: batch 1 ended (the two (1,S) runs skipped on purpose). RESULT (1,A) KM=2: 11.929070 (+0.00057 dec), 202 CPU-s,
  428 MB. So at (1,A): KA sensitivity ~0.050 dec/dec, KM ~0.0019 dec/dec at factor 2 (FLOAT).
  wpfrun.py now also takes WPAX_AC=0 (a_C^aleph = 0: floor, bounds what a_C^aleph could buy); md5 54b7094d.
  Proofs drafted in draft_proofs.md (P-AX1..7). Next: axfloat timing (job), then cmpax.
  Test-store plan: s1x = copy of S/wpcpf/pilot/s1x (has cpl 2367c21d + cpf 58dc59e4 m<=2, saves 223 CPU-s);
  s1, s2 = copies of S/wpcpf/pilot/{s1,s2} (cpf) + my cpl addq (2d86d7dd); tB2 = my pilot copy, cpl + cpf addqs.
- 11:50 UTC: axfloat timing: 37 CPU-s/point (mmax 2, ngrid 12, with phase check q=0,7: rotation model = lie5 direct to
  1.4e-13), 245 MB.  cmpax restarted 11:38 (bug fixed: cpu key) -> cmp/cmpax.jsonl, ~35 CPU-s/node.
  FIRST cmpax (1,A): at W nodes Route A (points) / stub = 0.09-0.27 off-diag, 1.05-1.06 diag, Maleph 1.06 (stub pessimistic
  ~10x on F'_0 there).  BUT at v=1/2 node (sigma=-1) true A20, A31 = 2.56x stub; random node (t -0.94, sigma 1) true A30 =
  7.5x stub: WPF's stub F'_1, F'_2 are below the true values at some nodes (FINDING; WP-CPF compared only m=0).
  Validation cells: val/wcells_s1.json (24 cells: W1A chain L0..L5, v12 chain L0..L5, x sweep L0, axis L3, W1S, WL2 x2 at
  L0,L3), val/wcells_s2.json (W2A, W2S at L0, L3); axval pts now takes explicit shared points (cached).
  Test stores made: pilot/s1xf, s1f, s2f (copies of S/wpcpf/pilot/*), s1xd (s1xf with a damaged cpf sha256). axtest.sh
  rewritten (PART s1xf|s1f|s2f|tB2|refuse). axself store test now uses pilot/s1xf.
  Plan: after cmpax -> batch 2 W runs: (1,A) KA10, (1,S) KA10, (1,A) AC0 [+ (2,A),(2,S) KA10 if time]; then axtest; axval.
- 12:12 UTC: cmpax done (16 nodes, cmp/cmpax.jsonl; table cmp/tab.py). At W nodes RA/stub off-diag max: 1A 0.19/0.27,
  2A 1.23/1.35, 1S 0.16/0.19, 2S 0.57/0.54; M^aleph RA/stub 1A 1.06, 2A 1.31 (true 1.31!), 1S 1.26/1.31 (true 1.21/1.28),
  2S 1.18/1.10 (true 1.00/1.10).  v=1/2 node (sigma=-1): off-diag true/stub up to 2.56 (1A), 128 (2A), 3.7 (1S), 18.6 (2S).
  rand: 7.5 (1A, v=3.5), 2.6 (1S, v=3.5).  Route A >= true everywhere (ineq test).
  axtest s1xf: ax 3 chunks 16 cells 1.0 CPU-s, VmHWM 52 MB, axcheck 0 problems, resume 0 chunks; verify FAILS on s1xf
  with KeyError 'nchunk' (the s1x fixture's hand-made L01 plan; WP-CPF verified only s1, s2, tB2) -> verify on s1f/s2f/tB2.
  axtest refuse: 11 of 11 rc 1, store unchanged.  axself: 6 of 6 pass, every control caught (isotony control fixed:
  raise x1e6, checker must name the problem). axmod md5 995444fe66510aab0f526104f014d42d.
  wpfrun.py: WPAX_VWIN=v0,v1 confines KM, KA to nodes with v in [v0,v1]; runq.sh takes 8th field VWIN.
  Batch 2 queued 12:13: (2,A) KA128 at v=0.5 row; (2,A) KM1.31 KA1.35; (1,A) KA10. Then axval, then optional W runs.
- 12:30 UTC: RESULT (2,A) KA=128 on the v=0.5 node row only (360 of 13,320 nodes; WPAX_VWIN=0.5,0.5): log10 W 10.711045680119
  = base to 12 digits (360 CPU-s, 1035 s wall, 427 MB). The stub's shortfall at v=1/2 does not reach W (FLOAT).
  Report pieces drafted: rep_head.md, draft_inv.md, draft_proofs.md, rep_routes.md, rep_nodes.md, rep_mod.md, rep_cost.md,
  draft_place.md. Next after batch 2: runval.sh (axval enc+pts, ngrid 8), axtest s1f s2f tB2, then optional W runs
  ((1,A) AC0; (1,S) KA10; Route-A-at-W runs per case).
- 12:32 UTC: rep_val1.md phase sentence corrected; rep_self.md (sec 7) written. Batch 2 run 2 ((2,A) KM1.31 KA1.35) running since 12:29:47.
- 13:00 UTC: RESULT (2,A) KM1.31 KA1.35 (uniform; Route A at the W node's ratio to the stub): log10 W 10.717156480689 (+0.006111 dec), 361 CPU-s, 430 MB. (1,A) KA10 now running (last of batch 2). Table: python3 wpfx/tab.py. axval.py now resumes pts (md5 732d9c92); runval.sh split: 'runval.sh enc' then 'runval.sh pts'. Plan: after KA10 -> axtest tB2, s2f, s1f (one bg command) -> runval enc -> runval pts -> anal. Machine: 4 cores, load 7, my jobs get ~20% of a core (CPU-s x5 = wall). rep_prec.md skeleton written.
- 13:02 UTC: CAUTION learned: never edit a running bash script (bash reads it by offset). runq.sh was edited while batch 2 ran and restored byte-exact (710 bytes) within a minute; the new version (9th field KAJ) is runq2.sh. wpfrun.py now has WPAX_KAJ='30=k,21=k' per-entry factors (md5 5b973392). Background bovgyr748: waits for batch 2's 'runq done', then axtest tB2, s2f, s1f.
- 13:16 UTC: RESULT (1,A) KA10: log10 W 11.974736024846 (+0.046238 dec), 188 CPU-s, 429 MB. Batch 2 done. axtest chain (tB2 s2f s1f) restarted 13:16 (first try: axtest.sh not executable).
- 13:36 UTC: axtest tB2/s2f/s1f ALL PASS: cplcheck, cpfcheck, axcheck 0 problems, wpd verify 0 problems, resume 0 chunks. tB2 (prod bg, 2 cells): cpl 29.6 CPU-s 203 MB, cpf 43.3 CPU-s 409 MB, ax 0.1 CPU-s 52 MB. s2f (16 cells): cpl 76.9 CPU-s 648 MB, ax 1.0 CPU-s. s1f (8 cells, 2 chunks): cpl 68.2 CPU-s 405 MB, ax 1.0 CPU-s. runval enc started 13:36 (bg br9e0xlcd).
- 13:42 UTC: enc s1 cpl done (71 CPU-s, 24 cells, 209 MB); enc s1 cpf running. Drafts: rep_mod {{TESTS}} filled, rep_cost filled, rep_val1 {{NODES}} filled, rep_left.md (sec 9, {{ACLEFT}} open), rep_prec.md (sec 4: {{PRECRUNS}}, {{PRECNEED2}}, {{PRECWIDTH}} open). val/kfac.py: enc/stub per entry at the W node of each W cell -> KM, KAJ for W runs (runq2.sh field 9). Plan: after enc -> kfac -> W runs (1,A),(2,A),(1,S) with L0 factors -> runval pts -> anal -> report.
- 14:20 UTC: enc s1 cpf done (458.5 CPU-s, 24 cells, 875 MB). kfac (enc/stub at W node): W1A L0 KM1.47 A30 38.7 A20,A31 6.7 others 1.4; L1 KM1.2 A30 1.26 rest<0.38; L2+ all<=0.26, KM 1.07-1.13. W1S L0 KM2.66 A30 3.0e4 A20 1448; L3 <=0.29, KM1.54. WL2 cells L0 A30 72-127 (vs (1,A) W-node stub), L3 <=0.37. Plan W runs (factors floored at 1): (1,A) L0, (1,A) L1, (2,A) L0/L3, (1,S) L3, (2,S).
- 14:24 UTC: enc s2 done (cpl 18.8, cpf 98.4 CPU-s for 4 cells). val/encall.py -> val/encall.txt (Route A upper ends on all 28 cells): W1A A30 by level 2.04e4, 663, 122, 100.6, 100.1, 99.4 (converged by L3); v12 A30 9845, 2978, 1054, 607, 131, 94.8 (slow, v=1/2 edge); W1S L0 A30 7.8e7, L3 672. Batch A W runs started 14:24 (bg bdq98lq5c): (1,A) L0 factors, (1,A) L1, (1,S) L3 KM1.54, (2,S) L3 KM1.32. Next batch B: (2,A) L3 (KM1.26, 30=1.411), (2,A) L0 (KM6.97, KAJ 10=7.25,20=45.04,21=7.364,30=362.5,31=45.8,32=7.475), (1,A) AC0; then runval pts.
- 14:31 UTC: RESULT (1,A) L0 factors: log10 W 11.935982519824 (+0.007485), 194 CPU-s. (A30 x38.7 matters little; KA2 uniform gave +0.0151.) Load lower now (runs ~6 min).
- 14:40 UTC: RESULT (1,A) L1 (KM1.2, A30 1.258): +0.000115 dec, 179 CPU-s. (1,S) L3 (KM1.54): +0.001341 dec, 153 CPU-s, 591 MB.
- 14:43 UTC: RESULT (2,S) L3 (KM1.32): +0.000082 dec, 243 CPU-s, 623 MB. Batch B started (bg): (2,A) L0, (2,A) L3, (1,A) WL2rc7-L0 factors, (1,A) AC0, (2,S) L0.
- 14:53 UTC: RESULT (2,A) L0 (KM6.97, A30 362, A20/A31 45, others 7.3): +0.013934 dec, 317 CPU-s.
- 15:01 UTC: RESULT (2,A) L3 (KM1.26, A30 1.411): +0.000101 dec, 312 CPU-s. (1,A) WL2rc7-L0 factors (KM2.45, A30 127, A20/A31 16.3, others 2.5): +0.026754, 173 CPU-s.
- 15:10 UTC: RESULT (1,A) AC0 (a_C^aleph = 0, floor): -0.000573 dec, 185 CPU-s. (2,S) L0 (KM2.09, A30 1161, A20/A31 ~240, others ~44): +0.253938 dec, 268 CPU-s. Batch B done. runval pts started (bg).
- 15:28 UTC: runval pts done: 40 rows, all contained (pts s1 711 CPU-s 502 MB; s2 58 CPU-s). Next: anal.py, sec 3.3, assemble report.
- 15:29 UTC: axself rerun on final code: 6 of 6 pass, all controls caught, 2.0 CPU-s, 40 MB. sec 3.3 written (rep_val3.md). Remaining: head summary, placement update, files list, assemble.

## FINAL (Sat Dec 12 15:33 UTC 2026)
- Report assembled from the rep_*/draft_* pieces (order: rep_head, draft_inv, draft_proofs 1-8, rep_routes as 2.1,
  "### 2.2 The proofs", draft_proofs 9-end, rep_val1, rep_val3, rep_prec, rep_mod, rep_cost, rep_self, draft_place,
  rep_left, rep_files) into wpax/WP-AX.assembled.md and copied to S/reader/reports/WP-AX.md.
  md5 362498ab359f4b61aced1fed03e33a64, 670 lines, 58,515 bytes; no "{{" left; every md5 in §10 checked against disk.
- Fixes made just before assembly: rep_prec.md "153–361 CPU-s"; draft_proofs.md pointer "§2.1".
- Module md5s: axmod 995444fe66510aab0f526104f014d42d, axmem 5c565352f0acfdf3010c01c14e66f4e5,
  axcheck 6814004274b6fd303ea334a0c1147e90, axself 5aef7edab1401cbad799a3c553ca8492.
- No job running. wpax 26 MB. Next and last step: SubagentHandback once. If a fresh instance finds this line and no
  hand-back was recorded, hand back with the summary in the report's §0.
