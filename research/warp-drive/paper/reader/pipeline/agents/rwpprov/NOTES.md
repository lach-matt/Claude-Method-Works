# R-WP-PROV notes (reader of WP-PROV)
Started 2026-12-12 21:42 UTC. Brief: S/brief_rwpprov.txt. Deliver S/reader/reviews/R-WP-PROV.md.
Work only in S/rwpprov/. Never touch S/wpdp/runs/p1A except read/copy complete chunks.

## Progress
- 21:42 setup. Copied S/wpprov (minus test/, out/wpf_*) to S/rwpprov/w; paths repointed scratchpad/wpprov -> scratchpad/rwpprov/w
  (sed over *.py, *.sh). Run things only from S/rwpprov/w.
- Read: report (3084ac02), storeprov.py (d14ad2d7) full, adapters.py full, e_run, wpfrun diff (hook only), wpp_e2e diff,
  h_conv, hbind, rundigest, drun/job, k3b, wpd.py refine/flags/write_level/bisect.
- Text: D^k = Dbar ∩ {tau1<=u*} ∩ {tau2<=v*}, Dbar=[-10,u*]x[1/2,v*]xS^3; kappa=kappa'=1/100 (P-APPC2 1276); u*=-2 (D_A), -11/10 (D*).
  => complement in Dbar is an up-set in (u,v); corner test OK. Layouts match P-APPC2 def:appc-layouts.
- FINDINGS so far (draft):
  * M? G (WPP) reads 17 per-cell inputs not in the inventory: k1mu, C1, krec, C1r, krecr, k2, C10, krec0, CP0, CP00, zfr,
    f0, f1, f2o, f2i (+xpsi, xpsiq listed). wpp.py INPUTS line 195-197; WPP.md 2.4 table: from WPF F5/F7/F8, PORT-B, 'not built'.
    In pure mode they come from the stub silently (SlabStore fallback, label FLOAT). Inventory's 'what keeps FLOAT' list incomplete.
  * m: job.sh exit status is always 0 (last line echo) -> drun.sh rc always 0; refusals don't propagate.
  * m: element_record background check vacuous if meta lacks 'background' (meta.get default = cfg's).
  * m: TOCTOU checked() then np.load (hash and load are two opens); cache per process; bracketed by drun digests for F,G,H only.
  * m: G pure mode labels store values FLOAT (fallback kept); F pure labels PROVED even on a pilot store.
  * m: 'final K3 may be up to 21,332' false if p1A stops at maxlev with hot leaves (wpd cmd_refine DONE 'maxlev reached');
    threshold is on k3 at s_b=1e-4 (k3b CASES), H's picked row K3 at s_flat=3e-4 (~0.1% higher on el (1,1)).
  * n: c00000-c00023 written by old engine 1477e3e6 (not 'under WP-GF's fixed engine'); WP-GF says still sound (loose).
  * superseded_gf/L00 holds old c00024-c00043 (complete, own .sha256): use for added damage test.
- 22:05 RUNS DONE (my copies, w/logs/r_*):
  * storeprov selftest: 61/61 ok, 1.7 CPU-s (r_selftest1.log).
  * E damaged stores tamper, md5, hole, interior: refusal counts, max lam, fails identical to WP-PROV's out/ (r_e_ref_*.log, out_r/).
  * E stub: 'fix 1A depth 1: 3233 cells, max lam 0.9970788149732, 0 fail' (6.9 CPU-s).
  * job.sh: logged 'rc' is ALWAYS 0 ($? taken after $(date) substitution) and job.sh exits 0; only CPURUN line has the real rc.
    Tested: bash -c 'false; echo "$(date) rc $?"' -> rc 0.  Failed cpurun (bad cmd) logged 'rc 0'.
  * p1Asnap (S/rwpprov/p1Asnap): 41 complete chunks c00000-c00040 + superseded c00024 copied 21:57Z.
    level-0 hot (k3_1A>=21332.03): el(1,1) 80/720 (11.1%), el(1,2) 64/520 (12.3%); k3 max 1.38e7 / 1.85e7; cpu/cell 20-23 s.
    c00000-23 wpd 1477e3e6 gf None; c00024-40 wpd 15288c29 gf 1e5294a6. Old vs new c00024: rel diff <= 3e-12 (L3, LR3).
  * F reruns (store, point) on w/p1Acopy started in background ~22:06Z: r_frun.sh -> logs r_wpf_p1A*.log, out_r/wpf_p1A*.
- K3/s1: s1 at K3=21332.03 -> 1.5001e-5 (7.76x); at level-0 K3 1.386e7 -> 2.31e-8 (~5,000x). DONE at maxlev w/ hot leaves allowed.
- 22:18 F store run: W entry_txtPi1L2 = 12.321921895471224 REPRODUCED (192 CPU-s, 441 MB). F point run in progress (task behd83995).
  code_fix written (S/rwpprov/code_fix/): prov/storeprov.py (load_checked read-once; element_record strict kind/element/mu/kmax/
  background/finite/>=0), prov/planner.py (no rmtree; refuse existing OUTDIR and OUTDIR ==/inside/containing store),
  prov/rundigest.py (empty .sha256 = incomplete), prov/selftest.py (TEST=S/rwpprov/cfx_test; section 16b 8 new checks),
  job.sh (rc), drun.sh (rc, missing output, exit nonzero). tests/dmg.py written, not run.
  TODO next (one at a time): mono.py on case files; hbind selftest; hdemo.sh; dmg.py w/prov then code_fix/prov;
  code_fix selftest (expect 69); planner guard test; mutants (checked no-op, up->min, float from_uv, skip chunk_sha binding;
  hbind set_id). Then md5s, review, handback.
- 22:21 F point run done (cells npz md5 ec0d7696 store, 0e5920d4 point = WP-PROV bit for bit): W entry_txtPi1L2 12.321921895471224 (same as store run), 205.8 CPU-s, 443 MB.
  fcmp store vs point: 38/41 identical; CrP, CrL, CrL2 changed at 256 cells, min -0.1419 dec. Matches WP-PROV fcmp_pt exactly.
  mono log (WP-PROV): 76 rows = 38 R_0 (dec>0) + 38 r_M0 (exact excess, dec 0.0 in float); 48 admissible at both, 28 at neither.
  WP-PROV hdemo: K3 refused on all rows (c00029 not in p1Acopy) so case K3 kept; G_rho (1,1) served; C_f refused; dSF 1.1339 gross.
  tests/mkmut.py written (4 storeprov mutants + hbind_noset).
- 22:24 DONE: mono rerun identical (76; 2.8 CPU-s). hbind selftest 23/23 (0.8 CPU-s). hdemo_r (O=out_r): pins -21.33/-21.48,
  refusals exit 3/3/1 as WP-PROV; set_ids differ from WP-PROV's only through file paths (hset embeds paths) -> n.
  dmg.py orig provider: old-chunk served (sound, values equal); 3 overlap cases refused plan; gphi-elem, gphi-nometa,
  gphi-kmax2 (Grho 2.0149 served vs true 10.5556!), gphi-inf, gphi-neg all SERVED; empty-sha refused; rundigest IndexError.
  dmg.py code_fix: all gphi damages refused; rundigest lists c00003 incomplete.  code_fix selftest 69/69 (run from
  S/rwpprov/cfx_run = copy of code_fix/prov + vendor symlink, because k3_sup imports ../vendor/k3b).
  planner hazard demonstrated: original planner.py RUN RUN on throwaway copy haz/run1 -> run deleted (8 KB left), rc 1.
  fixed planner refuses same/inside/existing; normal dry run byte-identical to WP-PROV plan_dry (L00/L01 md5 720ffa07/327bc50b).
  NEXT: mutants (tests/mkmut.py), then md5s, review, handback.
- 22:30 mutants: checked_noop 4 FAIL, up_takes_min 6 FAIL, from_uv_float 1 FAIL (outward), no_sha_binding 1 FAIL (binding);
  hbind_noset 2 FAIL. k3part rerun identical (K3 th0.6875 = 13,856,468.9). Level-0 non-hot k3 max: 2472.5 (1,1), 2568.3 (1,2)
  -> K3 bimodal; if p1A clears hot leaves, factor on s1 in [~0.9, 7.76]; if maxlev with hot, unbounded by 7.8.
  stub lambda (E): >0.9 at 1955/3233, >0.95 1090, >0.98 231, >0.99 70 -> E tight almost everywhere.
  p1A at 22:29Z: 44/96 L00 chunks, gphi el_1_1 only.  F stub rerun started (task bqlwbbnf0, r_fstub.sh, log r_wpf_stub.log).
  NEXT: write review S/reader/reviews/R-WP-PROV.md (+ fixed report), md5s, handback.
- 22:34 code_fix selftest.py paths now relative to provider home (PH = dirname(HERE)); staging S/rwpprov/cfx_run has prov copy +
  symlinks vendor, pilot, cons, p1Acopy -> w/. Must rerun code_fix selftest there after F stub (expect 69).
  G numbers from WP-PROV logs: SF_o stub 14.560788566205085, store 15.69463915381859 (+1.13385 gross), none/tamper
  14.567378110284375 -> net +1.127261. fwcells: 483/848 F cells above stub W; within 0.1/0.2/0.3 dec of top: 30/58/93.
  Writing review now.
- 22:39 F stub rerun: W 11.928497971430534, cells npz md5 361c953c = WP-PROV's (180.6 CPU-s, 430 MB).
  code_fix selftest (PH-relative paths) 69/69 in cfx_run (2.4 CPU-s). code_fix/prov/selftest.py md5 e2bc9ffe.
  planner R1 refusal (fixed planner, plan_fix store, --leaf 0,5): 'cell (0, 5) is not a leaf (R1)', no OUTDIR made.
  Review written S/reader/reviews/R-WP-PROV.md (addendum pending); fixed report S/rwpprov/WP-PROV.fixed.md md5 127b9df9
  (made by tests/mkfixed.py from 3084ac02). NEXT: finish addendum, md5 review, handback.
- 22:40 DONE. Review S/reader/reviews/R-WP-PROV.md md5 40d91d82 (400 lines). Verdict CONFIRMED WITH THE FIXED COPY AND
  FIXED CODE (not certification-ready). M1 planner rmtree, M2 element_record, M3 K3/7.8x. Handback next. No jobs running.
