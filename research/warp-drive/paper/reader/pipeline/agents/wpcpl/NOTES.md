# WP-CPL notes
2026-12-11 23:52 UTC start. Fresh dir. Brief: S/brief_wpcpl.txt
00:05 copied S/wpd/code (eng, prodbg, phic, elements, elemfile, g0) and wpd.py into S/wpcpl/ (byte copies).
Plan: (1) M_(m,k), H_m via che TMK words at phase 0 (family norms are T^2-invariant: proof in report), Gram + scaled
Gershgorin; (2) scalars sqcO3, |T|, lam_M, Eo/Ei (z, zb from D0.weights), K_rec^r; (3) B exact blocks; (4) F_0;
(5) addq modules + child∩parent via env WPCPL_RUN; (6) validation vs mexact/lemmaF floats; precision vs level.
00:30 (date -u) cpl.py written (TMK words at phase 0, rho-reparam, parity, reduced family columns, gram_top/sym_top/opnorm_top).
 smoke m=0 s1 c00234 box0: PASS 0.5 CPU-s; mexact m=0 points in cell all below enclosures (containment PASS at m=0).
 Fixed word_plan: complex words of all lengths <= m (K12/K34 add no letter). prec1 (seed1, (-0.03,-0.27,-0.9), k=4,8,12,
 m<=3, want=M): 19.2 CPU-s for 3 boxes, VmHWM 335 MB. M_0 0.2485/0.1287/0.1271; M_3 341/7.99/7.62; H_3 28.6/9.33/8.93.
 Disk only 3.9 GB free (91%): keep small.
NEXT: mexact at centre point; want=B debug; lemmaF compare; selftest; addq module; pilots; precision at V0x cells; report.
00:41 (date -u) Container restarted ~00:39; no job of mine was running (precB1 ended 00:38:37), nothing lost.
 Coordinator: reference run now PID 1399 (never signal); production run ended; prod case (1,D_A) at
 S/prodprep/run_s1A/out/case.txt (read only).
 FIXED family_cols bug: f_j is frame index 2+j (was 1+j). After fix M families equal mexact to 1e-12 at the centre.
 prec2 (k=4,8,12,16, m<=3, M, 1A): 20.6 CPU-s, 391 MB. Containment vs mexact 27 pts (k=12 box) and centre (k=16): all PASS.
 Rel width at k=16 ~1e-4; at k=12 0.13% over the centre (mostly true variation). Phase invariance confirmed (mexact diag1).
 B: precB1 1.6 CPU-s/3 boxes. bfloat.py = independent float of the exact 4x4 (geom/lemmaF geometry): k=16 enclosures
 contain the float for all 10 entries x 2 cases, Eo/Ei lower ends, sqcO3, T. lfcmp.py: exact <= lemmaF(full) except B_3_3
 equal up to the b d_x zb term (7e-7; R depends on x at 1e-3 so zb does).
00:56 (date -u) cplmod.py (addq: couplings, bulk; child∩parent via WPCPL_RUN/NAME + levels files). mkfix.py builds s1x
 (s1 + fabricated L01 = 8 bisections of cell 936). Ran addq on s1x, s2, tB2 (prod via prodbg): all rc 0, no failed cells.
 Costs: couplings 3.8-6.7 CPU-s/cell prov (640 MB), 11.7 prod tB2 (203 MB); bulk 0.2-0.5 prov, 0.8 prod.
 mock store unusable: WP-D engine's own t_of_u_jet fails at half-width >= 1/8 (all cells +inf, as designed).
 selftest.py: 21 checks 0 failed, 27 CPU-s, 306 MB. Pilot cell 936 holds mexact grid_t1 points (level-0 widths large: M_3 x88).
 Running runprec.sh (precv at the four V0x tightest cells, k=8,10,12) in background.
01:06 (date -u) Coordinator: reference rerun s1C_r is now PID 9455 (restarted 01:00 on 4 threads); 1399 gone. Never signal
 9455. My nice-19 jobs get less CPU: timeouts set generously (1800 s for the pilot addq jobs). precneed.py fixed to read
 the precv logs; k-needed table computed (B_0_2/B_1_2/B_2_3 need 2^-11.4; most others 2^-10). pin.py run: cplmod PIN
 filled (cpl.py 6ed29f61..., eng/*, final3_s1/s2). NEXT: fresh pilot copies, rebuild s1x, rerun 6 addq + selftest.
01:13 (date -u) Coordinator: the jets pass long run uses R-WP-D's fixed wpd.py (1477e3e6) at S/wpdp/runs/p1A (2,880 level-0
 cells, 96 chunks, prod:51bac7e8; never write there, never addq there; give command lines). n6: verify does not check an
 extra's module md5. Done: W/wpd.py is now the fixed copy (old kept as wpd_orig.py; addq identical). cplmod amended
 (md5 efdf126e): refuses a chunk spanning two elements; checks every parent sidecar's meta (NAME, own md5, background,
 parent chunk sha256) so it relies on neither verify nor addq's guard. cplcheck.py = reader-side check of an extra
 (md5, binding, Q<=Q_raw, isotony). selftest extended. p1A chunks are one element and one side (checked L00.npz, read only).
 Killed my own chain (first run, old module) and restarted runfinal.sh (adds cplcheck, prodtest on the real (1,D_A) case).
01:21 (date -u) Final chain (fixed wpd.py, cplmod efdf126e): s1x cplc 90.0 CPU-s/16 cells (7.0 L0, 4.1 L1 per cell, 640 MB),
 cplb 5.8 (201 MB); s2 cplc 68.0/16 (4.2/cell, 639 MB), cplb 5.3 (207 MB); tB2 cplc 26.1/2 (13.0/cell, 203 MB),
 cplb 1.7 (0.81/cell, 76 MB); mock cplb all +inf/0 (engine limit). cplcheck 0 problems on all 7. selftest 27/0 failed,
 31.1 CPU-s, 306 MB. prodtest (real (1,D_A) case, read in place) running. Report write as .md refused by the tool for a
 subagent: the whole report goes into the hand-back text (the brief's fallback).
01:35 (date -u) prodtest done (real (1,D_A) case parsed from case.txt in place, 6.4 CPU-s; whole run 432.8 CPU-s, VmHWM 870 MB):
 element (2,2) boxes at the 1DA tightest centre: excess over the 2^-16 value at element 2^-10 <= 0.60 % (B_2_3), at 2^-12
 <= 0.10 %; production vs provisional at 2^-16 agree to 0.04 % except m = 3 couplings (M_3 -0.18 %, M_3_p -0.34 %).
 p1A cost at 8 of its own level-0 cells, batch 8: couplings 11.9, bulk 8.0 CPU-s/cell (prod jets ~8 s/cell each pass).
 So added cplmod.both (one pass, one set of jets), cplmod md5 9b03fb52; selftest checks both == couplings u bulk.
 Rerunning the whole chain with fresh pilots (logs/final; older logs in logs/old/).
01:46 (date -u) Final chain done (cplmod 9b03fb52, wpd.py 1477e3e6): all addq rc 0, cplcheck 0 problems on 10 extras,
 selftest 30 checks 0 failed (31.5 CPU-s, 306 MB), val936 0 values below a point (L0 936 + 8 children).
 both == couplings u bulk exactly (372 arrays). Costs per cell: s1x cplc 6.5/3.7 (L0/L1), cplb 0.3-0.5, cpl 6.9/3.9;
 s2 3.9/0.26/4.2; tB2 12.6/0.83/13.8; VmHWM <= 648 MB. Writing the hand-back (report in its text). DONE except hand-back.
