# R-WP-AX notes
Started 2026-12-12 15:36 UTC. HEAD f08bbee5. WP-AX.md ea7b691c ok, ch87 134adfed ok.
- 15:40 report read. md5s of code match §10. FINDING n/m: §4.1 says wpfrun.py e0406040, actual 5b973392 (§10 right).
  axself md5 5aef7edab... (brief's "5aef7edab" ok).
- 15:41 COORDINATOR ADDITION: WP-CPF2 revised F module (notes/reports/WP-CPF2.md @3c165f17; frozen S/wpcpf2/cpfmod2_p1A;
  cpfmod2.py fb70b41c). If confirmed, replaces cpfmod on p1A with NAME cpf2, WPCPF_MMAX=3, WPCPF_IMAX=0 (interior cells
  +inf at m>=1, only leaves finite m>=1), WPCPF_SPLIT=10.2,7.35,0,16,0.6,11 (split at m=0 on leaves with v<0.6, leaf takes
  min(own, largest sub-box)). Under items 7, 8 say: can ax read it (name, FD_m/FY_m at leaves, +inf at interior for m>=1,
  child∩parent there, pins on md5), what ax must change.
- Findings so far: (a) inf*0 in recursion: Hp_m=inf -> A_(j,0) inf via H_m*A_00 (A10 inf if H0 inf, A20 if H1, A30 if H2);
  "H'_2 not used" false in that case; still outward. (b) axcheck: one non-finite input skips ALL outward checks of the cell.
  (c) mid-run refusal in A happens after addq wrote config.json (registration) -> M3 partial.
- 15:51 pristine s1x verify: KeyError 'nchunk' (pilot's hand-made L01, before any ax). tB2 test started (cpl, cpf MMAX=3, ax under c0bb1c5a).
- 16:01 tB2 (fresh copy): cpl 2d86d7dd 38.5 CPU-s, cplcheck 0; cpf 58dc59e4 MMAX=3 FINE=3 BATCH=1 383.3 CPU-s (191.6/cell),
  cpfcheck 0; ax under patched wpd.py c0bb1c5a: 1 chunk, axcheck 0, verify (c0bb1c5a) 0 problems, resume 0 chunks.
- x-sweep factors (prec/xfac.py, max over evaluator nodes in each cell, no float): W1A_L0 itself KM 1.73 KAJ30 54.6 (WP-AX 1.47,
  38.7 at one node); x=-0.9375 L0 KM 2.87 KAJ 10=7.9,20=65,21=7.9,30=496,31=65,32=7.9. 2A L0: KM 8.32, KAJ30 535 (WP-AX 6.97, 362).
- V12KA128: window [0.5,0.5] holds 360 nodes (real); W equal to WP-Z base to 12 digits (tab.py). ok.
- code_fix/axmod.py 65a3c9af (accept cpf2 fb70b41c; skip H'A_00); code_fix/axcheck.py d551c32c (per-quantity finiteness).
- p1A letters: 44 chunks, median 21.2 s/cell (35 healthy chunks median 20.5, max 53.9); 9 with failed cells 57-178.

16:17 s1x test (fresh copy, 16 cells): cpf 58dc59e4 MMAX=2 504.9 CPU-s (30-32/cell), cpfcheck 0; ax 3 chunks 1.2 CPU-s VmHWM 52 MB; axcheck 0/16; verify KeyError nchunk (pilot plan, pre-existing, as pristine); resume 0 chunks. PASS.
16:18 mutations (runmut.py): round killed (rec+outward), sq7 killed (outward), fp killed (outward), noH killed (rec+outward); hp and maleph NOT killed by axself rec/outward (both PASS) -- killed only by axcheck-style per-cell checks. maleph mutation = M0/sqrt7 = the stub's own error. axself store test checks a pre-written store, so a module mutation is caught only when axcheck runs on a store the mutated module wrote. (n) finding.
16:21 axself on my copies: rec/outward/scalar/memory/store PASS (6 store controls caught); ineq needs cmp/cmpax.jsonl -> ran t_ineq via mut/ineq.py: PASS on my 2 points and on WP-AX's 16. So 6/6.
16:20 cmpax reproduction (2,A) W node (23,29,7) and v12 (23,0,13): bit-identical to WP-AX. Maleph true/stub 1.3111; v12 A20 63.4, A30 128.2, A31 60.6. 60.4 CPU-s, 400 MB.
16:24 s1x2 (cpf2 path): cpf2 fb70b41c MMAX=2 IMAX=0 SPLIT=... 128.3 CPU-s, cpfcheck2 0 problems (15 leaves, 1 interior, 12 inf values interior). Original axmod 995444fe REFUSED at import (rc 1, store unchanged incl. config). Fixed axmod 65a3c9af (NAME ax2, WPAX_CPF=cpf2): 3 chunks 1.0 CPU-s; orig axcheck 0 problems, fixed axcheck 0 problems; resume 0 chunks.
16:25 TAMPER control on s1x2 copy (cpf2): interior cell 936 A_1_0 x0.5 -> orig axcheck 0 problems, fixed 1 (named). Maleph x0.5 propagated into the 8 leaf children's Q (0.1417 < child M_0 0.1651, i.e. the leaves WPF reads hold a non-outward value) -> orig axcheck 0 problems, fixed 1. => M under cpf2.
16:25 axself store controls with code_fix/axcheck (mut/fixstore.py): 6/6 caught. Fixed axcheck on s1x, s1xf, tB2 (cpf stores): 0 problems.
16:25 started s2 test (cpl under v1, cpf MMAX=2 and ax under c0bb1c5a). s1 not run separately: s1x is s1 plus an L01 level.
16:38 s2 (agreed order: cpl under v1 97.2 CPU-s cplcheck 0; cpf MMAX=2 BATCH=1 under c0bb1c5a 505.1 CPU-s = 31.5/cell, cpfcheck 0; ax under c0bb1c5a 1.4 CPU-s; axcheck 0; verify 0 problems; resume 0). PASS.
16:39 next: myval enc on val/cells_r1.json (12 cells) -> val/enc_r1.json
16:40 NOTE: cplmod l.13/145 and cpfmod l.12: a failed cell is written +inf (upper). So orig axcheck's fin gate skips every outward check at failed cells on p1A even with cpf 58dc59e4 (and every interior cell with cpf2 IMAX=0). => M1 holds for cpf too (failed cells); fixed axcheck d551c32c covers it.
16:48 val: enc on 12 cells 248 CPU-s (cpl 37.3, cpf 210.8), VmHWM 826 MB; bit-identical to WP-AX's enc on the 4 shared level-0/3 cells, W1A_L1 to 9.4e-16. pts (centre + (+,+,+) corner 2^-16 in) on W1A_L0, v12_L3, axis+1_L3: all 6 contained, worst 1.031-1.42; W1A_L0 centre off-diag upper/true 628, Maleph 1.50. onept: WP-AX's W1A_L0 row reproduced to every printed digit (A_3_0 387.3272, Maleph 1.4039), 32 CPU-s.
16:48 xfac L1 across x (my enc): L1x-1.0000 KM 1.415 A30 26.81 A20 4.11; L1x-0.7500 1.110/4.637; L1x+0.9375 1.544/5.13; W1A_L1 1.197/1.258; four L1x cells have no node inside.
16:49 starting W runs: AXL0 (repro), MXL0 (W1A_L0 max over nodes), XSL0 (x-sweep max L0), XSL1 (L1 max across x, floored at 1)
16:59 coordinator addition 2 (16:58): WP-GF's wpd.py 15288c29 (v1+gf) and 042da6c7 (L4+gf). Built R/mods/wpdgf1, wpdgf4 (wpd.py copies, gf/ copies, code -> ../wpdlike/code, identical 17 files). axmod has no engine or wpd pin (only axmem pinned); GF addq calls gf_install after registration in prod mode and adds gf_md5 to the sidecar meta. Test planned on tB2g (prod) and s2g (prov) copies after the W runs.
16:59 W: AXL0 repro 11.935982519824 (= WP-AX); MXL0 (W1A_L0 max over its 12 nodes) +0.0161.
16:59 W: XSL0 (x-sweep max L0 uniform) +0.106233 (W cell unchanged), MXL0 +0.016147, AXL0 +0.007485 (base WP-Z 11.928497971430534).
17:02 W: XSL1 (L1 max across x, uniform) +0.000820 (W cell unchanged).
17:07 W: LOC1 (box = W1A_L0 at XSL1 factors, outside at XSL0 factors) +0.106233 = XSL0 exactly: WPF's W chart cell reads an 18-node block (t 2, sigma 3, x 3) reaching 6 level-0 store cells (1 t x 2 sigma x 3 x); 12 of 13,320 nodes inside W1A_L0. In the stub/factor model the outside nodes decide. Under a cell provider the chart cell reads its own store leaves, so the factor model is only a proxy. My wpfx/wpfrun.py now d299f105 (WPAX_BOX hook, off unless set); original kept as R/wpfrun_5b973392.py.orig.
17:08 runmut fix (fixed axmod 65a3c9af): rec PASS 2.7e-15, outward PASS, per-cell checks clean. mytest_gf: frozen axmod 995444fe under wpd.py 042da6c7 (tB2g4 prod, s2g4 prov) and 15288c29 (tB2g1): 1 chunk each, sidecar meta gains gf_md5 (1e5294a6 on prod, None on prov); orig+fixed axcheck 0; verify 0; resume 0. Fixed axmod on cpf store (tB2g4, NAME axf) under 042da6c7: fixed axcheck 0, verify 0; differs from frozen by 2.1e-16 relative.
17:19 DONE. Review written: S/reader/reviews/R-WP-AX.md md5 26c0139bc7a23c67ee0735d9e4e09195. Fixed copy R/WP-AX.fixed.md md5 11f3ccc9b45f40ae2c666348f7203163 (made by R/mkfixed.py from ea7b691c; 28 replacements, 41 marks). code_fix: axcheck d551c32c, axmod 65a3c9af, axmem 5c565352. Report committed at f08bbee5 (brief's HEAD); current HEAD b5e29e40, report unchanged. Verdict CONFIRMED WITH THE FIXED COPY AND FIXED CODE. Total about 3,200 CPU-s (3,175 logged), max VmHWM 882 MB, R 27 MB. Next: hand back.
17:23 COORDINATOR 17:23: add c097ac5a (R-WP-CPF2's fixed cpfmod2, frozen S/cpfmod2gf_p1A) to a copy -> code_fix/axmod_c097.py; test on fresh pilot under 042da6c7 with gf/; refusal of other F md5; addendum R-WP-AX-addendum.md
17:26 started mytest_c097 main (bg)
17:29 ADDENDUM done: code_fix/axmod_c097.py f99b6236 (65a3c9af + c097ac5a in _accepted cpf). tB2b fresh copy under 042da6c7+gf: cpf2 c097 MMAX3 81.1 CPU-s, cpfcheck2 0, cpl 31.2, cplcheck 0, ax 1 chunk, both axchecks 0, verify 0, resume 0. Refusals (995444fe, 65a3c9af, config other md5, meta other md5, cpl as F): rc1 unchanged; control rc0. Addendum S/reader/reviews/R-WP-AX-addendum.md md5 7f69dc47c22e17167f8cde0088d13b3e
