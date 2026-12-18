# WP-Z notes
2026-12-12 03:29 UTC start. Task: make z, z_ functions of (u,v) (author ruling 2026-12-12), carry through all computations.
## 03:45 findings so far
- G0's LP (S/g0/final.py -> final2/final3) built z, zb with the SEED radius Rs = sources.seed(U,V,X)['R'] (function of (u,v)),
  derivs Rsu, Rsv; lemmaF.assemble uses the remark's div Z formula (no b d_x zb). Params final3_s{1,2}.json came from
  D0.optimise (Nelder-Mead, 40 fevals, par0=[0.008,-0.015,2.844,2.153,-0.016,0.033]) on appC_R528 (seed1) in final.py.
- Every float evaluator levelM_*.py (comb27 dz, wpe, wpek, rwpek, rwpe ev2, wpf, wpp, wph, wdec, wl2) uses Fs=S.seed -> (u,v) weights already.
- x-dependent weights (approximant R): WP-CPL cpl.py l.560-567 (Rj = F['R'] / reflected), bfloat.py l.89-97, lfcmp.py;
  PORT-B pb code: wpf/pb/cs.py l.98-100, cs3.py 87-89, entry_pi2.py 203-205, portrun.py 64-66 (copies in rwpf, wdec, rwdec, wl2, rwl2).
  pb uses z,zb for k0j = 1/(2 Om^2 (zb + kap z)) in C_S, C_1 face terms (not div Z).
## 03:38 chk/chk_dump.py (FLOAT, 0.6 CPU-s, 65 MB): WPE dumps' weights = seed-radius weights to <=8.9e-16 rel in all 4 cases;
 vs approximant-R weights they differ by up to (z, zb): 1A 1.7%, 5.9%; 2A 0.46%, 1.6%; 1S 8.3%, 34%; 2S 4.2%, 18%.
 R/R_s in [0.974,1.0000006] 1A; [0.9929,1.000025] 2A; [0.844,1.0023] 1S; [0.920,1.00011] 2S.
 => float evaluator (WPE, WPE-K, WPF stub, WPP, WPH records) ALREADY uses (u,v) weights with seed radius.
 Departure only in WP-CPL (cpl.py/bfloat/lfcmp) and PORT-B pb (cs/cs3/entry_pi2/portrun, wdzeta) -> proved letter-free parts.
 Plan: fixed cpl.py uses prodbg.seed_jets (rigorous TMK seed R, PHI-G) for Rj; bfloat uses sources.seed.
## 03:45 UTC fixed code + div Z float check
- run/code/seedr.py b97e2e71: prodbg.py l.596-650 verbatim (_Gfun, seed_tmk, seed_jets) + imports.
- run/code/cpl.py a0a5a88b: WEIGHTS env WPZ_WEIGHTS ('seed' default, 'approx' = WP-CPL negative control), Rj = SR.seed_jets(Ut,Vt,uj,N)[0]; TRACE hook.
- run/code/cplmod.py 2d86d7dd: PIN re-filled (cpl.py new md5, + seedr.py); pin.py keeps old keys + seedr.
- run/code/bfloat.py: weights() seed|approx, divz() remark vs Christoffel covariant; geometry adds Rs (sources.seed), trG, bx.
- chk/divz_float.py (FLOAT, 0.6 CPU-s, 78 MB): seed: cov-rem <= 3.7e-16 rel at 5 pts; approx: cov-rem = b dx zb (resid<=2.6e-16),
  dB33 reproduces xterm.log exactly (1.512e-06, -7.356e-06, -5.997e-03, 5.218e-11, -2.758e-08).
## 03:46 UTC chk/divz_ball.py k=16 (11.4 CPU-s, 264 MB): cpl's own C.cov trace (TRACE) minus remark formula (BJet, L=2W+3logR):
 seed: D in +-[6.5e-14 .. 4.0e-12] contains 0 at all 5; approx: D excludes 0 and contains bfloat's b dx zb at all 5 (incl. 2A 2.46e-12).
## 03:54 UTC fixchain.sh (fresh s1x_clean copy at run/pilot/s1x, addq cplc/cplb/cpl with fixed cplmod 2d86d7dd, cplcheck, selftest):
 addq 101.7/7.2/106.9 CPU-s (VmHWM 648 MB); cplcheck 0 problems x3; WP-CPL selftest 32 PASS, 0 FAIL (34.9 CPU-s, 306 MB).
 pb fixes: wpz/wpf/pb (cs, cs3, portrun, entry_pi2 -> wz.logR, seedr.py copy); wpz/wl2/code same + wdzeta(2), wdingr(1).
## 03:58 UTC chk/bcont.py (55 CPU-s): fixed cpl B/Eo/Ei/T/sqcO3 enclosures hold fixed bfloat at 27 pts x 4 precv cells x k=8,10,12 (new and old routes);
 1S new encl. miss old floats (neg ctl). Change at precv cells (k=12): B_3_3 -0.27% 1A, -4.9% 1S, -0.020% 2A, -0.12% 2S; Eo_3 -0.19/-4.4/-0.0024/-0.12%.
 chk/enode.py (60 CPU-s): new Eo_3/Ei_3 lower ends <= WPE dump values at 32 nodes (gap 1.3e-5..6.5e-5, k=16); OLD lower ends ABOVE the dump
 values (not lower ends of the evaluator's quantity) by up to 51% (Eo_3, 1S x=.995), 23% 2S, 6.3% 1A, 1.7% 2A; B_3_3 new/old-1 down to -34%.
## 04:05 UTC l0.py (49.8 CPU-s, 812 MB): L0 seed weights = final3 stored L0 exactly (diff 0) in 1A 1S 2A 2S -> params unchanged, no LP rerun.
 old (approx, true div) L0: 1A 6.715678 (-4.7e-5), 1S 12.638890 (-0.0323), 2A 6.019379 (+1.3e-4), 2S 10.976410 (-0.0053).
 gramtest_wpz: fixed cpl.gram_top HOLDS all. fixprec_wpz (121 CPU-s): 240 coupling rows contain, margin 7.035e-05 = R-WP-CPL's (couplings untouched).
 divz_ball k=12,20: same pattern (seed D contains 0 width <=2.2e-11; approx D excludes 0, contains b dx zb).
 Next: WPF wpfrun x4 in wpz/wpf (pb fixed), then W-L2 finals ad_wpf, ad_rc7cr (+ad_wpe) in wpz/wl2, then jointH.

## 04:16Z WPF (1, D_A) with fixed pb: done (170 CPU-s, 428 MB)
log10W entry_txtPi1L2 11.928497971430534 (WPF 11.928497971430184; +3.5e-13). Same 848 query boxes. Per-cell max |rel| change:
CSh3/CP0_txt/entry_txtPi1L2 2.78e-3 (box t[-0.63,-0.51] s[0.75,1] x[-1,-0.75]), CSf 2.5e-5, C1 2.5e-5, krec 2.8e-5; all
changes >= 0 (new k0 larger since R_s >= R). At the sup cell krec leads (k2p > k0 there), change 8e-13. cover cells 24921 -> 24928.
Next: runw1.sh 2 A 3, then 1 S 6, 2 S 6; selftest between.

## 04:24Z WPF (2, D_A) done (326 CPU-s, 432 MB): log10W txtPi1L2 10.711045680118893 vs WPF 10.711044631232388 (+1.049e-6;
rounded up 10.711046 vs 10.711045). Same 848 query boxes, same at_W box, lead krec 0.830 (same). Per-cell max rel:
CSh3 4.1e-3, entry 3.7e-4, CSf 2.6e-5, C1 1.6e-5, krec 1.6e-5. cover 47313 -> 47341.
selftest wpz_selftest.py: 24 checks, 24 passed (after fixing C2's d_x test: TMK lower/upper floor +-2e-300; now tests
c == 0 and rad == 0, with the approximant's d_x R != 0 as control). Next: WPF 1 S 6.

## 04:31Z WPF (1, D*) 6 levels done (140 CPU-s, 593 MB): log10W 18.624868614 vs 18.624868611 (+3.0e-9). Same cover 16206,
same boxes, same at_W, lead same. Per-cell max rel change CSh3/entry 4.0e-3, CSf3 8.5e-4, krec 2.1e-5. All >= 0.
lfcmp.py fixed (1047510a): R_s for 'seed'. chk/wpfcmp.py compares a case. 2S running (started 04:29Z).
HEAD now 5b948d8b (brief c9f10a22); chapter 87 md5 134adfed; tree clean.

## 04:37Z WPF (2, D*) 6 levels done (245 CPU-s, 618 MB): log10W 15.343142101 (dW -5.8e-11). Same cover 33288, boxes, at_W,
lead. Per-cell rel change min -1.8e-6 (R_s < R at some 2S points), max CSh3 1.13e-3, entry 6.9e-4.
WPF summary: dW = +3.5e-13 (1A), +1.049e-6 (2A), +3.0e-9 (1S), -5.8e-11 (2S); printed 6-decimal W moves only at 2A:
10.711045 -> 10.711046.
lfcmp (fixed) at 1S (0.744,0.418,-0.5) and 1A (-0.03,-0.27,-0.9): seed: lemmaF B_3_3 = exact (5.129138, 0.556914);
approx: exact 5.393990 vs lemmaF 5.426335; 0.558597 vs 0.558596 (lemmaF below exact: the x-term).
04:37Z W-L2 ad_wpf final started (wl2/code, log logs/wl2.log).

## 05:55Z W-L2 ad_wpf final still running (covq level 15 of 20 at 05:54Z; timeout ~06:11:30Z). Part record vs W-L2 original:
first query +1.22e-7, REF1..5 +1.09e-7..+2.91e-7, points +1.25e-7, deep +1.19e-7 decades (6-decimal values unchanged:
deep 11.406815). Same covers at every REF (24950..28923), same deep at_W box, deep cells 4600. covq levels 0-15 same cell
counts as original, differences <= 4.2e-7 decades. Original costs: 842 CPU-s, 2677 s wall; mine ~4x wall at load 7.
Plan: if ad_wpf finishes, run ad_rc7cr (timeout 5940 s); then mkspec + jointH; fill report.

## 06:06Z W-L2 ad_wpf final DONE (1226 CPU-s, 5330 s wall, VmHWM 894 MB). wl2cmp: covq 11.402180706 vs 11.402180695 (+1.02e-8),
deep 11.406814617 vs 11.406814498 (+1.19e-7); REF1-5 +1.1e-7..+2.9e-7; same at_W boxes, same cells (4554, 4600), same covers.
Rounded up at 6 decimals: 11.402181 / 11.406815, unchanged. Started ad_rc7cr (log logs/wl2rc.log, timeout 5900 s) at 06:06Z.
WPF cell_over_evaluator_nodes: all below 1 both, stats move <= 0.13 % (CP0 median 1S).

## 06:40Z rc7cr at deep (11.407538, same covers as W-L2 to REF5 28933). Waiting for covq (~07:40Z). Report: 5.5 drafted with
placeholders, costs table, What is left filled; mkfiles.py (Files table), wl2/h/jcmp.py (joint-run compare) written;
mkspec now uses the largest measured shift for leaves not run. After rc7cr: wdself4 zeta1 covq; then mkspec+jointH.

## 07:51Z rc7cr DONE (1032 CPU-s, 898 MB, 5390 s wall): covq 11.402906106 vs 11.402906096 (+1.02e-8), deep +1.19e-7, REF
+1.1e-7..+2.9e-7, same covers/boxes/cells. Same shifts as ad_wpf to 3 digits. wdself4 zeta1 covq on fixed tree: ALL OK
(0/1800, ctl 1682/1759; covq 0 viol, ctl 12), 59.9 CPU-s. mkspec (largest shift for unrun leaves) + jointH (2.7 CPU-s):
0 of 33 entries change pins/binding/A1/F1/printed margins; two estimated deep W (WPE leaf ev, V0) round up 1e-6; nearest
s_* pin 0.0016 decades from its step. Build cache deleted, orig/ removed; S/wpz 26 MB. Selftest extended with C11
(records) and C12 (joint run): 30/30 PASS (28.7 CPU-s), md5 e77278f0. Report filled; next: copy to S/reader/reports, hand back.

## 07:53Z Final: report written to S/reader/reports/WP-Z.md (identical to S/wpz/WP-Z.md; md5 in the hand-back). HEAD 3e719ed1,
chapter 87 134adfed unchanged. Nothing of mine is running. Total 3,893.7 CPU-s; S/wpz 26 MB.
