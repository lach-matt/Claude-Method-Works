# R-WP-CPL notes
2026-12-12 01:56 UTC start. Fresh dir. HEAD 34d94fec, report md5 c97fdb08, ch87 134adfed confirmed.
2026-12-12 02:10 UTC  findings so far (reading only, no jobs yet):
- md5s in report s10 all verified. P1,P2,P4,P6,P7,P8 read OK. P8 condition 3a^2-4ab+16b^2>=0 is sufficient (exact 16s^2-(a-8b)^2=15a^2).
- M cand: cpl.gram_top deviation radius Gr = 2*einsum(am,r)+r.r : off-diagonal not valid (needs am_i r_j + r_i am_j). fix in code_fix.
- M cand: s4 budget measured vs true max at x=-0.5, not vs stub upper end (WPE-K Lemma 8). "met at 2^-10" is FLOAT/est only.
- finding 2: text 87:3753 z,zb functions of (u,v); remark div Z formula right; evaluator weights depend on x through R -> report misattributes.
- store: addq writes config.json (registers extra) first; verify/finish refuse pack until every chunk has sidecar. run only after DONE, workers stopped.
- numpy 2.5.3 LinAlgError IS subclass of ValueError (so caught by cplmod halving). python3 here = 3.13.
- cplcheck: no check of expected quantity set; levels loaded without sha.
- selftest check 4 random eps 0.05, control too weak for gram_top bug.
02:20 UTC gram_top: gramtest.py -> 2x2 TMK [[1,0],[a d,0.5]] : cpl.gram_top 1.25 < sampled max 1.309 (a=.5): FAILS; fixed HOLDS. random eps .05-.5: neither fails (random can't see it).
 gramcmp (prec2 boxes seed1 k=4..16, seed2 precv pt k=8..12): fixed <= old except seed1 k=4 m=3 (+0.36% M_3_p). fixed tighter by up to 0.9% (M_0_par 2^-8).
 gramprod (8 p1A L00 cells, prod bg): fixed - old up to +0.38% (M_1_p/M_1_m, M_0?); so old values are below the valid bound at production level-0 cells. cpu 108 s.
02:33 xscan started (bg)
02:37 UTC done: selftest orig 30/30 (30.3 CPU-s); s3.1 row group reproduced (gramcmp old values = table); k(b) table, 30/34, 2^-11.4, 23/34@2^-9(interp) reproduced from precv logs; 408 rows min margin 2.7e-7 confirmed;
 146,713 confirmed (26713+50239+23324+46437); finding 3 numbers confirmed (M_3_p -0.341%, M_3 -0.183%, others <=0.0386%).
 addq test (addq/): store-like layout (wpd.py with its own code/) -> ALL engine modules loaded from cplmod's dir (trace). report s5 claim false. PIN omits prodbg, phic, elements, elemfile, g0 (p1A engine record has prodbg/phic/elements/elemfile; W copies match).
 fresh addq on s1x copy reproduces WP-CPL's cpl sidecars exactly (345 arrays); rerun "0 chunks written"; cplcheck 0 problems; wpd verify crashes on fixture (L01 lacks nchunk: fabricated level).
 mutants: cplcheck passes M_2 deleted, all bulk deleted, child lowered; KeyError on raw missing / child extra key.
 bindtest: md5-mismatched parent -> SystemExit; lowered parent (meta ok) propagates, cplcheck passes (inherent).
 code_fix: cpl.py 39db23ad (gram_top), cplmod.py 1f0b8438 (PIN+engine record check), cplcheck.py 30b26e93 (name set), selftest.py 41218e7a (2x2 control). fixrun/ = full tree.
02:40 xscan 2S k=10: M_0 0.691% at x=-0.75 (0.064 at -0.5); M_3 .324, M_2 .306 at -0.25; 7 quantities exceed .199 at some x; all 170 rows contain (min 3.4e-6)
02:45 cover sub-box counts (t,sigma) at 2^-8/9/10: 374,478 / 1,066,604 / 3,578,975 (vs 146,713 cells)
 fixprec (fixed gram_top, 240 coupling rows of s3.4): all contain, min margin 7.0e-5; k(.199%) M_0 9.45->9.07; none exceed .199 at k=10 at x=-0.5.
02:51 UTC  fixchain (module 1f0b8438): cplc/cplb/cpl 3 chunks each, reruns 0 written, cplcheck 0 problems, fixed selftest 32/32 (log kept as logs/fixchain_1f0b8438.log).
 mutants_fix (cplcheck 30b26e93 on fixture sidecars of 1f0b8438): every mutant flagged except child lowered (inherent).
 xterm (bfloat B_3_3 with/without b d_x zb): test pt 7.2e-7 abs 1.5e-6 rel (= report); 1A centre -7.4e-6 rel; 1S centre -3.2e-2 abs, -6.0e-3 rel; 2A 5e-11; 2S -2.8e-8. Finding 2's size understated ~4000x at 1S. Weights zb = exp(-e_o lR - l_u u - 10 l_u + k_o) from final3 (cpl.py:566): WPE's weights.
 fixed copy regenerated with the 1S figure in finding 2: md5 6f83312f (694 lines). (will change again: cplmod md5)
 NEW: addq execs the module, THEN registers NAME in config.json, THEN calls FUNC per chunk. cplmod's refusals (_ctx: env, NAME, engine check; locate; parent) run inside FUNC, i.e. after registration. Shown on s1x_clean (s1x_fresh had picked up cpl sidecars from my own earlier addq; s1x_clean = sidecars and extras removed): original 9b03fb52 with no env or a wrong WPCPL_RUN -> rc 1, config.json CHANGED (extras cpl, 0 sidecars) -> verify fails every chunk until completed. Fixed cplmod 2367c21d does the env / NAME / RUN / engine-record checks at import when loaded as wpd_extra_*: all four refused with config.json unchanged (logs/refuse.log).
 fixchain rerun with 2367c21d on fresh fixrun/pilot/s1x (copy of s1x_clean) started in bg.
02:59 UTC  fixchain with cplmod 2367c21d: cplc 91.1, cplb 6.1, cpl 95.0 CPU-s, reruns 0, cplcheck 0 problems x3, selftest 32/32 (30.1 CPU-s). xscanfix (fixed gram_top, 2S k=10): x=-0.75 M_0 0.691->0.361, M_3 .324->.303, M_0_par .388->.178, M_3_par .317->.300; x=-0.25 M_2 .306->.151, M_0 .216->.161; H_1 0.280 at -0.95 untouched (no eigen bound). all 68 rows contain (min 3.5e-6). 51.0 CPU-s.
03:02 UTC  review drafted (R-WP-CPL.draft.md); fixed copy d8ce7c51 (22 replacements, incl. xscanfix figures and truth-vs-model wording). Writing to S/reader/reviews/R-WP-CPL.md next.
03:03 UTC  review written: S/reader/reviews/R-WP-CPL.md md5 491a013a49877bd1899bc4a50e8de3a3. fixed copy d8ce7c51. Hand-back next.
