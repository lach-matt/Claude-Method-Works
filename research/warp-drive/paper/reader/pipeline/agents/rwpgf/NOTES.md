# R-WP-GF notes
16:58 UTC 2026-12-12 start. Report notes/reports/WP-GF.md 457a8929 (568 lines); S/reader/reports/WP-GF.md 2c574c86. HEAD d9ee721e.
17:10 checked: gffix cell_jets_gf = prodbg cell_jets line for line + #GF lines (diff work/orig_cj.txt gf_cj.txt). phi_const uses same sT._hull3 as phi_jet (outward: c0 +- spread, then 2U|.|+ETA). TMK: x*(-1.0) adds 2U|c| (rupm mask) -> residue only from chi l=1 (a-b of two exact 1s is exact 0, rupz). chi_zero index mapping consistent with chi.
make_patch.py reproduces 15288c29 (6 hooks) from v1 and 042da6c7 (10 hooks) from c0bb1c5a (= patch -p0 of rwpl4 diff on v1, run from a dir with wpdp/). Diffs contain only the hooks.
Live run: wpd.py 1477e3e6, code identical to wpgf/fix/code (py files), STOP present 14:17, claims/L00 empty, claims/gphi el_1_2 el_2_1 el_2_2, 44 npz in L00.
17:11 diag_g (1,2) cell 128 reproduced (out/diag_g_12.out): residue (1,1) w 0+-2.22e-16 kept, image sigma' [2.486,2.697], G' jet centres to 1e19; F_R [-18.64,40.90], R^2 [-1425,1673], refused che.py:174 via phic.py:73 Chart. Fix: R^2 [110.1,137.6], gphi ok (cell Gmax3 0.124). 164 CPU-s.
Notes: K3 (verify) = max over leaf cells of k3 -> a loose cold kept residue cell could raise K3 (feeds s1 = x/(0.625K3+x)); check. G^rho_ij feeds rho_ij = rho_t/(2 G^rho_ij) (eq:appc-target; P-RES2 l.172) only; G0x: changes no constant or closing condition.
Hazard noted: R-WP-CPF2's latelevel.sh runs $S/wpdp/wpd.py addq (live file!) on its own runs -> plan step 3 must check no process anywhere uses $P/wpd.py (WP-GF checks only processes of RUN).
17:18 diag (2,1) cell 992 (out/diag_g_21.out, 314 CPU-s, 720 MB): residue (1,1),(1,2) w 0+-2.22e-16 kept; (1,2)'s G' centres to 4.5e20 at sigma' [-1.012,-0.812]; F_m rad 0.138; R^2 [9.45,11.33] ok; refused at phic.py:150 Side: sqrt input [2.888,20.73] -> sqrt hull [-4.231,11.104] (c0 3.436 spread 7.667) -> recip refused. Fix: 2 dropped, F rads 1e-4, gphi ok Gmax3 18.59. CONFIRMS the square-root claim.
Frozen modules: cplmod (no wpd pin; engine check code/ only) ACCEPTS. cpfmod 58dc59e4 (code/ + sys.modules check) ACCEPTS. cpfmod2 fb70b41c WPD_OK={1477e3e6,c0bb1c5a} -> REFUSES both 15288c29 and 042da6c7 at import (before config write); R-WP-CPF2 code_fix c097ac5a adds both (their notes 16:45-16:58). Report l.342 "the F module's PIN unaffected" true; but engine check refuses -> finding m (safe refusal; plan omits it).
Coupling/F route: cpl -> cells3.cell_jets_tmk_shared -> prodbg._dispatch -> bg.cell_jets (instance method lookup) -> gffix class patch takes effect. gffix._pb imports 'prodbg' from sys.modules (cplmod's copy, same md5) -> passes.
Other agents: rcpf2 scripts latelevel.sh/gftest.sh call $S/wpdp/wpd.py (live) on their own runs; none running at 17:15.
17:23 diag (2,2) cell 64 (out/diag_g_22.out, 337 CPU-s, 731 MB): residue (1,1),(2,1) w 0+-2.22e-16 kept; (2,1)'s G' centres to 7.1e28 at sigma' [1.644,1.855]; tmk exp overflow warning; F_R +-3.17e6, R^2 +-1.005e13 -> refused che.py:174 (phic.py:73 Chart). Fix: R^2 [25.2,30.5], gphi ok Gmax3 2.61. CONFIRMED.
Robust read: catches AssertionError only; split8 float midpoint, closed cover; merge max per word; depth 2 -> 64 sub-boxes; Refused at depth<=0 -> element not written, no +inf stands. gphi_cells per-cell bound depends only on the box (p_tables over full x for the (t,s) box; n_sup from U range) -> sub-box bounds valid. Sound.
axmod 995444fe: no wpd pin, no engine check (only axmem) -> ACCEPTS both (R-WP-AX tested 17:08). But its _accepted cpf set = {58dc59e4} (frozen) / +fb70b41c (R-WP-AX fix); cpfmod2 under GF needs R-WP-CPF2's c097ac5a -> axmod needs that md5 too (one line) if cpf2 from c097ac5a is used.
Scripts: scripts/rerun_g.py I J B orig|fix (vs live checkpoint record); scripts/cmp_chunk.py CH (srun vs live chunk).
17:31 census (out/census.out): exactly the report's table; independent TM-structure test agrees with gffix drop set everywhere; genuine-dropped 0.
store_an (out/store_an.out): 12 qualifying chunks = report list; 312 hot = 160 res + 152 non-res; 96 failed all residue; hot-res k3 >= 7.35e12; hot non-res 4.26e4-1.85e7; layout k=9t+s verified on L00.npz both sides. Residue-bearing chunks NOT superseded: 24,27,29,31,36,39,41,43 (240 residue cells, all cold, max k3 3184.63 at c39 pos 24 id 1200; (1,1) cold max 2472.46; overall cold residue max 3966.73 c32 pos 8, superseded). Sample 8 hot non-res ids [354,1297,208,641,286,1086,1011,1080]: residue 0, genuine >= 1 each.
rerun (1,1) b111 fix: bit-identical GJ/Gw/Gmax_cells, 109 CPU-s (stored 79.7 -> load), 1371 MB.
srun2 = scratch copy of config(run->srun2), case_cache, levels, store/L00 (44), gphi/*.json, chunks.log, claims (for supersede/seed/complete(1,1)/verify tests). gfcopy = copy of G/fix. gf4 = 042da6c7 tree (code->tree/code, ref->wpgf/ptree_l4/ref symlinks).

## 17:35 UTC chain2 step 2 result
- tree_gf/wpd.py work srun 0 11 (fixed, 15288c29, gf 1e5294a6): chunk 11, 8 cells, 0 residue; all 8 bit-identical in every array to the live chunk (v1). cpu 487.7 (stored 428.9), VmHWM 481 MB.
## 17:37 UTC b54 rerun under the fix (out/rerun_g_2_1_54_fix.out/.json)
- (2,1) b54 cells 864-871: Gmax 62.332138283969925 = stored; 436 floats: 426 equal, 10 lower (max rel 3.09e-16), 0 higher. 108.2 CPU-s, 1346 MB. Report's figures (426/436, <=3e-16, 94.0 CPU-s) CONFIRMED (cost differs by load).
- Checkpoints: (1,2) done 0-7 (redo 7 -> keeps 0-6), (2,1) done 0-61 (redo 53 -> keeps 0-52, 54-61), (2,2) done 0-3 (redo 3 -> keeps 0-2). Junk batches finite (no NaN/inf); junk = huge (674.33, 15755.6, 1.089e9).
- supersede.py: sha256 moved first then npz then ledger row: kill between -> npz stranded in store w/o sha256 -> pending -> worker overwrites -> original record lost (its sha256 sits in superseded_gf, no row). Store integrity holds; only the superseded record is lost. m.
## 17:47 UTC
- Policy A = policy B in G^rho exactly: kept max at residue-free b0 for (1,2) 0.34577 and (2,2) 5.98532 (bit-identical under fix), at b54 for (2,1) 62.3321 (equal under fix); fix <= v1 per word (nested) so max_A = max_B. G^rho is the only element value read downstream (no module reads GJ_/Gw_ from store/gphi; verify prints grho_up6).
- Element record meta.engine is cfg['engine'] (names wpd.py 1477e3e6) though written by 15288c29's cmd_gphi; no wpd_md5 in the element record (n).
- Frozen dirs: cplmod_p1A README says "under v1 wpd.py 1477e3e6" (stale under WP-GF's plan); cpfmod2gf_p1A (c097ac5a, accepts all four wpd.py); axmod_p1A/axmod.py f99b6236 accepts 58dc59e4, fb70b41c, c097ac5a. R-WP-AX tested cpl (cplcheck 0) + cpf2 c097 + ax under 042da6c7+gf on a pilot (their notes 17:29).
- No process runs $S/wpdp/wpd.py now; scripts naming it: rcpf2/scripts/{gftest,latelevel}.sh, rwpcpf2/scripts/modtest.sh, wpcpf2/scripts/{followup,pilot}.sh.
- Branch head now d982710f; WP-GF.md unchanged since d9ee721e.
- chain3 (bor1qpf8e) queued behind chain2; chain4.sh written (srun2 tests), to start after chain3.
## 17:49 UTC c36 rerun under the fix (out/work_c36.out)
- tree_gf/wpd.py work srun 0 36: 32 cells (8 non-res s0 incl. hot 1080, 1086; 24 residue), 687.4 CPU-s (stored 723.9), VmHWM 1153 MB, failed 0.
- 8 non-residue cells bit-identical in every array. 24 residue cells: every float array (L*, LR*, H*, lev_*, k3, psi, psinu) lower or equal on every cell, never higher; max rel decrease 2.2e-12 (L3/LR3), k3 lower by <= 8.4e-15 rel. So the standing cold residue cells are loose only at 1e-12..1e-15 here.
- chain2 done 17:47:45. chain3 started (letters 784 first).
## 17:54 UTC letters cell 784 (out/letters_784.out)
- v1 wpd.letters_cells on 784 (c26 pos 0, (1,2) s8 row): orig refuses "TMK recip: range contains 0" (53.0 CPU-s), all letters inf = stored. Fix: failed 0, k3 1060.145589670967 (report 1060.15), cold; L1 0.129 L2 1.72 L3 17.46. 276.8 CPU-s; job 330.0 CPU-s, 432 MB.
## 17:55 UTC jets6 784 N=6 (Lambda_4's route: cells3.cell_jets_tmk_shared) (out/jets6_784.out)
- orig: largest radius per field R 5.98e9, W 2.07e12, m 6.1e12, n 2.46e12, s 3.2e11 (value hulls straddle 0 for all). fix: 3.7e-4, 3.1e-4, 4.8e-4, 5.3e-4, 3.2e-5; R in [9.68, 11.73].
- every field: centres bit for bit (84 coefficients), every radius fix <= orig, all 84 strictly smaller. 110.2 CPU-s, 454 MB.
## 17:58 UTC C_f route, (1,2) cover cell 128, phic_fast (s2batch 1), case mu 1e-5, kmax 4 (out/cf_12_128_*.out)
- orig: REFUSED "TMK recip: range contains 0" at phic_fast.py:160 <- che.py:174 <- bjet.py:169 <- tmk.py:419 after 96.1 CPU-s (436 MB). So without the fix the CF elements fail as the report expected (now computed).
- fix (GF.install + Robust depth 2, as cmd_cf of 042da6c7): bounded whole (no halving/split), Gmax per k 0.00221, 0.00749, 0.0116, 0.0174, 0.0255; Gw_4 0.232. 83.7 CPU-s, 895 MB.
## 17:59 UTC selftests
- selftest_gf (gfcopy, on srun): 39 checks, 0 failed, 42.3 CPU-s, 263 MB; 14 negative controls (A,B,C,D,E,F x3 incl. "NaN bound",G x3,I,J,H) -> report's "13" is 14 (n2).
- tree_gf/wpd.py (15288c29) selftest: 34 of 34, 3.2 CPU-s.
- 17:59 gf4 (042da6c7) selftest 65 of 65, 8.0 CPU-s. chain4 started (waits for chain3).
## 18:12 UTC c39 rerun under the fix (out/work_c39.out)
- 32 residue cells, 676.5 CPU-s (stored 744.2), 1150 MB, failed 0. Every float array lower or equal on every cell (never higher). Positions 0-23 k3 equal to ~1e-5; positions 24-31 (cells 1200-1207) k3 3184.63 -> 1264.59, 2571.4 -> 1255.6, ... 2469.1 -> 1212.4 (ratio min 0.397). Letters L3/LR3 drop by up to ~100 %.
- So standing cold residue cells CAN be loose by 2.5x. Standing residue cells with k3 > 2472.46 ((1,1)'s cold max, non-residue, bit-identical under fix, a permanent leaf so K3 >= 2472.46): 1200 (3184.6), 1201 (2571.4) in c39; 847 (2580.6) in c27. Others <= 2469.1 (c39) / 2306 (c27) / 2009 (c31) / 1949 (c43).
- => m4: K3 can be inflated up to 3184.63/2472.46 = 1.288x by kept v1 residue cells. Fix: move c27 and c39 aside too at step 4 (~1,400 CPU-s to recompute, est.). After that every standing residue cell has k3 <= 2008.97 < 2472.46 <= K3, so none can set K3. Cannot be done after DONE.json via workers (cmd_next says DONE once DONE.json exists).
## 18:13 UTC K3 is protected, k3^psi(nu) is not
- RIG-LIE2 (reports/RIG-LIE2.md l.17-25): K3 >= L = 3791.25 for (1, D_A), PROVED; config lref 3791.25. Standing residue k3 max 3184.63 < L -> no standing cell can set K3. K3 cost zero.
- But verify also forms sup k3^psi(mu) and k3^psi(nu) (WP-D: they feed WPH's xi^psi, xi^psi_q; SCOPE-R T4) and the store's letters serve any (mu, theta, s_b). At the run's constants: standing residue psinu max 65.15 (c39 cell 1200; 29.3 under the fix), c27 cell 847 52.68, vs cold non-residue max 49.17 -> kept v1 residue letters can inflate sup k3^psi(nu) by up to 1.325x. psi: 4.271 < 4.375 (no).
- (1,2) b8 under fix (plain gphi_cells): max Gmax 0.219566 = report; 103.7 CPU-s, 1280 MB.
- Plan: code_fix supersede.py with --all-residue (any chunk with a residue cell and no gf_md5 qualifies) -> moves all 20 residue-bearing chunks; extra 8 chunks ~5,500 CPU-s (est. from c36 687, c39 677).
## 18:16 UTC (2,1) b62 under the fix: max GJ_3 31.0567 (= report), cell Gmax 18.59 .. 31.06; 143.3 CPU-s, 1316 MB.
## 18:17 UTC (2,2) b4 under the fix: max GJ_3 4.29682 (= report), 148.5 CPU-s, 1276 MB. All three failing batches (b8, b62, b4) complete under plain gphi_cells, no Robust. chain3 done.
## 18:19 UTC chain4 on srun2 (frozen supersede 7498f6b1, gphi_gf f8d9d1b1; out/sup_*.out, seed_*.out, complete_11.out, verify_*.out)
- list: 12 chunks [25,26,28,30,32,33,34,35,37,38,40,42], 360 cells, original 21,745 CPU-s (= report). 0.8 CPU-s.
- refusals: a claim dir c00025 -> "refused: chunks [25] are claimed" rc 1; a process named "python3 wpd.py work srun2 0 25" -> "refused: wpd.py work pid ... alive" rc 1. Both before any file moved.
- move: 44 -> 32 .sha256 in store, ledger 13 lines, 12 npz in superseded_gf/L00; list after: 0.
- rollback.sh: 12 restored, every sha256 matches, 44 again. BUT superseded_gf/L00 keeps the copies, so a second --move refuses ("already holds c00025.npz.sha256"), safe but not clean: rollback.sh revised to set the copies aside with the ledger, and to accept a bare .npz left by an interrupted move.
- seed: (1,2) keep redo 7 -> seeded 0-6 (residue 1-6), left 7; (2,1) redo 53 -> 0-52, 54-61; (2,2) redo 3 -> 0-2; a second seed refuses "exists: seeding happens once". Original checkpoints' md5s unchanged.
- complete (1,1): written from the checkpoint, G^rho 10.5557, cpu 15005.2, gf meta; 0.9 CPU-s.
- mixed store (v1 chunks + fixed c11, c36, c39 with wpd_md5 15288c29, gf_md5 1e5294a6): verify under 15288c29 and under v1: both "44 complete and consistent", 0 problems, K3 inf (the failed v1 cells, partial). progress same. status (2,1): WP-GF ckpt 61 batches max G 62.3321.
- correction to my draft: original (v1) chunk records DO carry wpd_md5 (1477e3e6, wpd.py l.552); only gf_md5 is new.
## 18:20 UTC chain5: code_fix supersede.py (fea0d29d) and revised rollback.sh on srun3 (RUN's 44 v1 chunks copied), out/cf_*.out
- default list: the same 12 (21,745 CPU-s); --all-residue: 20 [24..43], 616 cells, 27,493 CPU-s (extra 8 chunks 5,748 stored CPU-s).
- claim c00024 -> refused before anything moved.
- crash test (scripts/crash_sup.py: os.remove raises after its first call): store keeps c00024.npz bare (pending), its copy and checksum whole in superseded_gf with its ledger row, sha256 = row. Re-run moves the other 19 (c24 no longer complete, not listed). 20 rows, 20 copies all matching.
- rollback.sh (revised): 20 restored (the bare c24 overwritten), 44 sha256, every store npz byte-identical to RUN's; ledger and copies set aside in rolledback.<stamp>; a second --move --all-residue then works (20), second rollback again byte-identical to RUN. Default --move after: 12, as the frozen one.
- md5: code_fix/gf/supersede.py fea0d29d, diff fb658c7b, rollback.sh (see code_fix.md5).
## 18:23 UTC fixed copy updated (step 4 code_fix --all-residue, K3 note, §4.4 standing residue, §8, Appendix A rows); md5 1ee05268. Writing the final review.
## 18:26 UTC review written to S/reader/reviews/R-WP-GF.md (md5 910a5c8d); fixed copy 1ee05268; code_fix supersede fea0d29d, rollback 51d0a502. Verdict CONFIRMED WITH THE FIXED COPY AND THE FIXED CODE; policy A.
