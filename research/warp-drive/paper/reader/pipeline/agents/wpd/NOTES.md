# WP-D notes (jets pass)

2026-12-11 22:40 UTC. Reading done (SCOPE-R, RIG-LIE2 + code, PORT-B, WPE, WPE-K §3/§8, R-WPE-K, PHI-C/F/G heads, P-APPC2
sec:appc-norm, seg_finish.sh).  Code copied into code/: engine = rphig/code_fix/code/eng (che, tmk, ball, cells, bjet,
cells3, letters byte-identical to rig4l2's), phic.py 22124672, prodbg.py 0cb8e30e (R-PHI-G fixed copy), elements.py,
elemfile.py, k3b.py e1793a79; g0/ = sources.py + the two appC_R528 tables (private copies).

## Findings that change the plan
F1 (background). The text's constants are those of each case's production g-hat (S-RIG 5.2, PHI-C F1, P-APPC2
  sec:appc-norm).  RIG-LIE2's cover and every float a package used are on the provisional appC_R528 tables.  Production
  g-hat reaches the engine only through prodbg's dispatcher, on cells in an ELEMENT's chart, one case at a time.  So:
  - "one set of cells per seed" holds only on the provisional background (seed 1's two cases share appC_R528);
  - on production g-hat the cells are per case and per element; seed 1 has two different g-hats.
  The pass takes the background as a parameter (provisional table, or a prodbg Case) and writes its digest into every
  record.  Provisional run = a proof about the provisional background, FLOAT for the text.
F2 (couplings, aleph-1, B, E). No code anywhere encloses B (largest eigenvalues / block sups of the 2-jet forms of
  def:tl5-hf-blocks), E_o/E_i, M, F, H, M^aleph or A^Xi over a cell.  rig/mexact.py has float M, H at nodes from jets; F
  from jets is built nowhere; g0/lemmaF.assemble gives B in float.  Their reader (WPE-K Lemma 8) needs them on V0's
  (u, v) covers per case within 0.199 % of the stub's upper ends.  Not buildable in this package's time: a builder of its
  own.  The record reserves their fields.
F3 (WPP, WPF needs beyond k3b's letters). WPP wants Lk1-Lk4, LR0-LR4 (def:tl5-hfg-graded; Lk4, LR4 need jets of order
  6, beyond letters.py's words) and H0-H3 = the couplings H_m (not the letters H'_k).  WPF wants, per cell, M^aleph,
  A^Xi_(ij') x6 (+ a_C^aleph x3, A^Xi_(ii) x3 optional), Lambda_1, Lambda_2, K_rec or lower bounds of |T| and lambda_M,
  max|D Z|, max|D^2 Z|, r_0.  Of these the pass gives Lambda_1, Lambda_2 (and the rest of k3b's letters).

## Built (22:30-22:50)
- wpd.py: init (prov | prod), next (claims by atomic mkdir; even workers prefer G^rho elements, odd the letters), work
  (letters.cell_letters per batch, children intersected with the parent: q = min(q_raw, parent's q), record written by
  tmp+fsync+rename then .sha256), refine (children of every hot LEAF of every level: so a later tighter rule refines the
  whole cover; rule 'thr' = k3 > (8/cap-8)/5 or tol = k3 > (1+tol) L_ref), retol, verify, gphi (prodbg.gphi_element_prod
  unchanged, mu 1, |J| <= 3, PHI-C widths; checkpointed per batch), selftest (21 checks incl. negative controls).
- run/worker.sh, run/wpd_run.sh (init-prov, init-prod, start, status, stop, resume, finish, move[written, not run]).
- job.sh: the brief's job rules.  Note: /usr/bin/time is absent; CPU from the program (process_time) and VmHWM.
- Level 0 (prov): 16^3 = 4,096 cells over t in [-1, 1 + 2^-24 ...] x [-1,1]^2; all 4,096 may meet D^kappa(D*), 2,048
  D^kappa(D_A) (RIG-LIE2 said 4,080 for D*: a filter difference, not checked further).
- Pilot 1 (22:32): prov seed 1, level 0, chunk 234 = the 4 side-A cells at t in [-1/8, 0], sigma in [-3/8, -1/4],
  x in [-1, -1/2]: the first holds RIG-LIE2's point of L for (1, D_A) (-0.02794, -0.315, -1).

## Measured (22:44-22:58)
- Pilot 1 (prov s1, L00/c00234, 4 side-A cells, K3, batch 4): 210.9 CPU-s (52.7/cell), VmHWM 336 MB, jets 1.4 s wall of
  712 s.  validate (1A point): containment PASS, k3 upper 5624.45 = x1.468 of k3 at p (3830.47); letters/upp 1.30-2.99;
  neg control (low x 0.999) k3 3787.5 < L PASS.  verify 0 problems.  selftest 24/24.
- Cost model (ref/cm/runall.sh, FLOAT, RIG-LIE2's factors, 278 + 16.7/cell at K3, B 72): AS thr s1 15,832-19,672 cells
  90-112 core-h; s2 11,210-14,966 cells 64-86 core-h.  AS L1.08 (model's own node sup): s1 66-69k cells 378-394 core-h;
  s2 52.6-55.6k 301-317.  At the 1A point cell the model's level-0 factors predict k3 94k-166k; measured 5,624.
- tB2 prod pilot (element (2,1) of layout 1A, 720 cells at 2^-4 global; L00/c00100, 2 cells, batch 2): 187.7 CPU-s
  (93.8/cell), VmHWM 153 MB, jets 0.39 CPU-s for 2 cells, kept jets 96,153 B (48 KB/cell); k3_1A 4048.2.
- Store: 16.7-17.9 KB per chunk of 2-4 cells: ~0.59 KB/cell + ~15.5 KB/chunk.
- Added: progress (re-estimate from completed chunks), gphi --pilot, addq (a further per-cell quantity as a
  checksummed sidecar bound to the chunk's sha256; verify checks it).  chain2.sh started 22:58.

## Measured (23:00-23:30)
- G^rho pilot (tB2 (2,1), grid 9,9,8, batch 4, first batch): per-k (Gmax, Gw) bitwise equal to PHI-G's pilot
  (S/phig/cli_grho_tB2.log); 33.9 CPU-s for 4 cells, VmHWM 981 MB.
- Prov s2, L00/c00187 (16 side-B cells, batch 16): 312.2 CPU-s (19.5/cell), VmHWM 733 MB; wall shares R 36.5 %,
  G13 30.7 %, G2 28.1 %, H 2.6 %, P 1.8 %, jets 0.2 %.  Fit with pilot 1: ~177 CPU-s per batch side + ~8.4 per cell;
  ~33 MB per cell + ~0.2 GB.  -> launcher default chunk = batch = 32 (about 1.3 GB per worker).
- validate 2A: containment PASS, k3 17,245.38 = x1.970 of k3 at p; letters/upp 1.31-3.32; neg control PASS.
- Production 1A level 0 (layout 1A's 4 elements, counted on tB2): 2,880 cells.
- selftest 26/26 (adds addq and its negative control).
- Launcher, MOCK run (synthetic letters, --mock): 2 workers, stop in mid-chunk (nothing half-written, 0 processes
  left), resume (2 stale claims released), refine to maxlev, DONE (complete false: hot leaves at maxlev), finish
  (verify, tar, 95 MB parts, sha256 check).  All passed.
- Fixed: move clones with --reference-if-able + sparse checkout (origin's checkpoint tree is 1.23 GB) and rebases on
  GitHub's head before each push; alive() checks /proc/PID/cmdline is this run's worker.sh (pid reuse after restart);
  load_level supplies plev for old plans (pilot 1S chunk failed on it at the write: rerun 23:30).
- 23:36 validate 1S (L00/c00494, 208.2 CPU-s for 4 cells, 339 MB): containment PASS, but k3 upper 3,277,857 = x472 of
  k3 at p (letters up to x405, L3): the u* column of D* (t near 1, where the sinh chart stretches u) is far wider at
  level 0 than the cost model's worst (464k).  23:43 its 8 children (kids1S.py, 237.1 CPU-s, 464 MB): k3 x1.12-2.31
  of k3 at p; 6 of 8 above the 1S threshold 9,217, all 8 above 1.08 L: (1, D*) needs level 2-3 there.
