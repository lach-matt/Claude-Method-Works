# R-W-DEC notes
Start 2026-12-11 ~13:05. HEAD 75f7db20, branch ccr-af9edcf6-9a60sz.
md5 W-DEC.md 43c6f89a OK; S/reader/reports/W-DEC.md 095a1954 OK; ch87 134adfed OK; levelM_dz 38c26247 OK.
S/wdec 1.3G (g0* symlinks to S/g0...). Free disk 3.7G.

## Session 2 (after context summary) -- findings so far (checks 1-3 done by reading/arith, no jobs yet)
C1 decomposition: wdnm_base.json + s2: anchors and 5 steps telescope exactly (sum 0.631408501). Chain sums 0.358033 first + 0.000131 zeroth. (2,D_A) total +0.864715, parts 0.065246/0.498977/0.069357/0.231135. PASS.
 - evend max |log10| 5.10e-8 (CSf,CSh,C1) -> report calls it "relative" (line 95): n.
 - from_evaluator one-at-a-time (saved, not reported): (1,D_A) t +0.080084, fam +0.010222, ingr1 +0.009673; (2,D_A) t +0.023250, fam +0.089258.
 - admissible path own: t->1e-6 +0.023753, u0 opt -0.083949 ((2,D_A) +0.030480, -0.096923) -> "<=1e-4 in every state" (145-148), summary 12-14 order-dependent: m.
 - ingr1 'ev' row = all 11 first-order ingredients; ev_lDd +0.003581 (HMAX vs leaf s1) not reported: m.
C2: zeta0/zeta1 admissible (lem hfxi-choices; one fn all faces 7710). SEL/CANDS by hfj-face(b). t=1e-6 in (0,mu^-2]. h=2e-4 by thresholds (c). LEAF rc7cr R22Q from WPF leaf theta .6875 at .75 -- verify rpflt.
 - o2_cover tolerance accepts shortfall <=1e-9 rel (docstring says errs toward table) -- only row z0c2: m.
C3: wdproved._u1 ZETA1 uses rup(.,1) = identity in binary64 -> not outward (PORT-B uses rup(.,2)). size ~1e-16 rel. Fix rup(.,2).
 - inherited (PORT-B/WPF) rup(g1*CSh,1), 1/rdn(1-xq,1): same identity, out of W-DEC scope, mention.
C6 hand: (2,1) 1.26-0.288=0.972; -0.27->0.70; -0.32->0.65; both 0.38. RC7cr 0.78-0.979*0.2949=0.491; -0.27->0.221; WITH WPE -0.320 -> 0.171; both -> -0.099 (NOT stated in report).
TODO: wdo2cov, wdself2, wdtargets reads; copy code -> S/rwdec/code; rerun wdself2; rerun z0cbR from cvbase cache (wdrun2 writes to WR.OUT -> must redirect); wdtargets rerun; write review.
13:16:41 start wdself2 rerun
- 13:20 wdself2 rerun in S/rwdec/code: ALL OK, cpu 98.8 s, maxrss 404 MB; every value equal to W-DEC's wdself2.json (zeta_range ctrl 1621, zeta_boxes 950, zeta0 6.7e-16/1440, o2_cells kid ctrl zp 12 z2u 16 but rsharp 0 z1u 0 -> control not sensitive for rsharp, z1u), o2_cover, cover (dup 4.77e-4).
  Not covered: ZETA1 (_u1 scaling + rounding, _z1range per piece), covq, refine_ent O2 inheritance, LEAF, terms2 override, SEL/CANDS, o2_cover tolerance direction.
- K_rec^r per cell admissible: ch87 8479 K_rec^r := inf_u K_sharp^u, formed at each point (8541); closed form 8486 in |T|, lambda_M, h.
- RC7cr leaf: rpflt NOTES 42 "R22/R22Q depend on (sb,th) only"; RC7cr row theta .75; W-DEC uses WPF dump's R22/R22Q (list maxima PF_R22/PF_R22Q per W-DEC NOTES 51) -> record's own values, FLOAT.
- (2,D_A) sec 6: "settles 0.127 above node floor" is the point floor (10.606428-10.479910); query 10.613070 is 0.133 above: n.
13:20:39 start z0cbR rerun (orig code copy)
- code_fix (S/rwdec/code_fix): symlinks to code/*.py except wdproved.py (patched): line 261 _u1 rup(.,1)->rup(.,2); lines 399-403 rup(g1*CSh3,1)->rup(.,2) (inherited WPF/PORT-B pattern; binds only where g1CSh leads). New test code_fix/wdself3.py (ZETA1 rounding; run on code and code_fix).
- Rounding analysis: rup(x,2) >= x + 1 ulp, rel margin >= 2^-52/1.5 = 1.33u. entry_txt: krec-led -> deficit <= u (1/z, product): covered. g1CSh-led: 3 roundings <= 1.5u: worst shortfall ~0.17u. ZETA1: u1*zh unrounded, <= 0.5u short unless downstream slack absorbs (not shown).
- RC7cr record lsupW 11.293769252927152 in rpflt/run/levelV_s1_4_-2.0_vq_dDK_RC7cr.json rule '1|-s' (th .75, x .17, s1 9.690654421936087e-05); WPF leaf lsupW 11.29708947026811 in RR5 json = WPF record: same normalisation. OK.
- 13:4x drafting review while z0cbR rerun runs (SEL0 pi1 63 forms, 240 s). Planned findings:
  M1 wdproved.py:261 ZETA1 rup(.,1) identity (+ 399-403 g1CSh rup(.,1), inherited) -> code_fix rup(.,2), wdself3 test.
  m1 order dependence (W-DEC.md 12-14,145-151,449,464); m2 ingr1 label / ev_lDd +0.0036 (31,131,446); m3 o2_cover tol (wdproved.py 76-77,90; W-DEC.md 270,328);
  m4 'proved' w/ FLOAT letters (367); m5 'each selftested' (18, 342-358): ZETA1/LEAF/covq/refine untested, kid ctrl blind rsharp,z1u;
  m6 rule-row margin everything counted -0.10 (20-22,409-414).
  n1 5.1e-8 log10 (95,426); n2 selftest CPU (344); n3 (2,D_A) 0.127 vs 0.133 (457); n4 'not cell width' (316-317); n5 LEAF theta (336,365); n6 -0.212 vs cov2 (288).
- WPF exact: s1 11.928497971430184, s2 10.711044631232388 (wpf/out/wpfrun_s*_A.json entry_txtPi1L2) = W-DEC def / s2_def2 bit for bit.
- 13:4x drafted review sections 1-4,7,8 in R-W-DEC.draft.md; copied W-DEC.md -> W-DEC.fixed.md (to edit). rerun so far: points 11.609141, REF1 11.605436 (= W-DEC)
- fixed copy edits done except {ALTZ1}/{ALTZ2} placeholders and verification of 'moves no printed digit' (pending fixed rerun). Rerun REF1-3 match W-DEC.
- 13:53 z0cbR rerun DONE: cpu 652 s, wall 1939 s, maxrss 760 MB; query 11.612093, points 11.609141, REF 11.605436/11.599899/11.596595/11.595850 x4, points 11.594024, covq 11.591370 (2832 cells) = W-DEC
- 13:55 wdself3 on code (W-DEC wdproved): FAIL, u1 violations 10025/20000, u1i 9947/20000 = the round-to-nearest control exactly; rup1_is_identity True. 0.4 CPU-s.
- 13:55 wdself3 on code_fix (rup(.,2)): OK, 0 / 0 violations, controls 10025 / 9947. 0.4 CPU-s.
- next: wdself2 in code_fix, then altorder s1 s2, wdtargets, fixed z0cbR rerun.
- 13:59 wdself2 in code_fix: ALL OK, every value as in code; 101 CPU-s, 403 MB
- 14:00 altorder s1 (first order first, from B): first -0.138686, zeroth -0.219478, end = E exactly; fam ev -0.008771 (g1CSh leads from fam on), t -0.149372, u0 opt -0.070104, g1 ev +0.00834; 5.8 CPU-s
- 14:01 altorder s2: first -0.325356, zeroth -0.173621 (of 0.498977), end = E exactly; fam ev -0.17167 (g1CSh leads), t (1e-4) -0.110367, u0 opt -0.063238, g1 +0.008513; 5.7 CPU-s
- 14:01 wdtargets rerun: identical to W-DEC's (wpf margin_a 0.971964, b 0.979019, allow 0.701964/0.709019; rc7cr 0.491313/0.498353, allow 0.221313/0.228353). With WPE 0.320: -0.0987 / -0.0916.
- 14:03 fixed z0cbR rerun started in code_fix (bg bgmmwhstf), log code_fix/out/z0cbR_fix.log; cache restored (saved after port(), before apply, so the ZETA1 path is live)
- 14:10 regraded: the FLOAT-labelled-PROVED finding (was m4) is M2 by the brief's own M list; renumbered m5->m4, m6->m5 in draft and fixed copy. m1 (order) stays m (changes no bound) but strengthened: reversed order gives zeroth 0.219 / first 0.139 at (1,D_A) (family 0.009), 0.174 / 0.325 at (2,D_A).
- draft placeholders left: FIXDELTA, FIXRUN, SEC9 (waiting for the fixed z0cbR run, bep1idqlg waiter)
- 14:39 fixed z0cbR rerun (code_fix): every W bit-identical (query, points, REF1-7, points after, covq 11.591370261246578, top_W, levels); at W cell CSh3_g1 and C1L2 +1 ulp (1.7e-16, 1.4e-16), krec and entry unchanged. 709.8 CPU-s, wall 2218 s, 763 MB, rc 0
- 14:50 review written: S/reader/reviews/R-W-DEC.md md5 c5ec9613 (= rwdec/R-W-DEC.draft.md); fixed copy W-DEC.fixed.md 4c82ff45; code_fix/wdproved.py 2aa481d8. Verdict CONFIRMED WITH THE FIXED COPY. Findings M1 M2 m1-m5 n1-n6. Handing back.
