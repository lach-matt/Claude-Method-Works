# R-WP-Z notes
2026-12-12 07:56 UTC start. Brief S/brief_rwpz.txt read.
## 08:04 UTC reading done so far
- HEAD 6863f7a3, ch87 134adfed, report dfb354d9 = S/reader/reports/WP-Z.md 15e10b38 (content).
- Text: def:tl5-hf-current 3753 z,zb smooth positive fns of (u,v) on [-10,u*]x[1/2,v*]; rem 3868 div Z formula w/o b dx zb;
  lem:tl5-seed 512-571: dvR=f(R)/2, duR=-2e^{2W}=-f(R)/f(-u) (proof of (c)). Nothing found requiring weights on approximant R.
- G0: drive0.weights 8-13 = text formula; final.py 84-87 optimise on Rs=seed (appD source); final3 37,43 seed. 
- All 21 levelM* evaluator copies (comb27, wpe, wpek, rwpe, rwpek, wpf, wpp, wph, rwph, wdec, wl2 ev/ev7) use Rs=Fs['R'], Fs=S.seed.
- sources.seed: jets in (u,v) only (vars 0,1) -> d_x R = 0.
- seedr.py 22-76 == prodbg.py 596-650 byte for byte (diff). tmk/ball/bjet md5 same as wpdp/code/eng and wpz/wpf/pb.
- Broad search (e_o token, 249 non-clone files): APPROX_LR sites = WP-Z inventory + old trees wpcpl/code, rwpcpl/orig, rwpcpl/code_fix, portb (orig).
- cpl.py diff vs 39db23ad: only header, import seedr/WEIGHTS/TRACE, Rj line, TRACE append. cplmod diff: header + PIN (21 keys, +seedr, cpl new md5).
- bfloat/lfcmp diffs read: weights()/divz() added; lfcmp approx path now deriv_value instead of .d() (numerically same?).
- NOTE: every WP-Z test cell is side A (x<0); side B untested -> run own side-B containment.
## 08:12 UTC runs
- mine/dumpcheck.py (own bisection R_s, 0.5 CPU-s): WPE dumps' z, zb x-spread <= 3.9e-16; = seed weights to 8.9e-16; approx differs
  5.9/1.7 % (1A zb/z), 1.6/0.46 (2A), 34/8.3 (1S), 18/4.2 (2S). CONFIRMS WP-Z claim 2; R-WP-CPL M4 'same weights are WPE's' wrong.
- divz_ball k=16 rerun (11.5 CPU-s, 264 MB): identical to WP-Z's table. divz_float rerun (0.7): identical; dB33 rel = xterm.log of R-WP-CPL exactly.
- mine/sideb.py (41.8 CPU-s, 264 MB): side B (x=+0.5, +0.995) k=12: all fixed enclosures hold fixed bfloat at 27 pts, divZ holds rem. OK.
## 08:24 UTC item 7 (own fresh copy of rwpcpl/addq/s1x_clean at rwpz/run/pilot/s1x)
- mine/pintrace.py: cpl reads 16 files under CODE (cpl, seedr, eng x8, g0 jets/sources/2 npz, ref final3 x2); PIN 21 = those + elements,
  elemfile, eng/k3b, phic, prodbg (wpd.py-side, R-WP-CPL m1); all md5 hold. p1A engine record = fixed tree (13 code/ files OK).
- new cplb (trace.py, 8.3 CPU-s): engine modules from module dir; cplcheck new md5 0 problems rc0; old md5 1 problem rc1.
- old cplc (oldcode = copy of cplrun/code, 107 CPU-s, 640 MB): cplcheck new md5 -> 1 problem; old md5 -> 0; NO md5 -> 0 problems (!)
- new module under NAME cplc -> wpd.py refuses ('written by a module of md5 2367...'), config.json unchanged.
- verify on s1x fixture: KeyError nchunk (fixture partial; not meaningful).
- p1A: config has no extras, no DONE.json (read-only look at config.json).
## 08:46 UTC
- selftest on my copy (rwpz/wpz_selftest.py, CODE=rwpz/run/code): 30/30, 29.3 CPU-s, VmHWM 827 MB (logs/selftest.log)
- mutants (mine/mkmut.sh, mut/<n>/st.py): c2a Fv*(1+1e-5) -> C2 FAIL (caught); c2b Fv*(1+1e-9) -> C2 PASS (below cell resolution);
  c2c Fu*(1+1e-5) -> C2 FAIL; c5a cpl seed Rj*(1+1e-9) -> C5 FAIL [-1.14e-9,-1.13e-9]. C5 cannot see a seedr error (both sides use seed_jets).
- C9/C11 (mine/mut911.py): C9 catches a 2nd changed line; does NOT check logR's arguments (swap Vt,Ut passes; Rr.log() smuggled passes).
  Read all 10 diffs by eye: every added line is logR(Rr|S['R'], Ut, Vt), Ut,Vt the cell's own (callers pass F,Xt,Ut,Vt from cell_jets).
  C11 catches W+2e-6, a query level +1 cell, W cell moved. W-L2 stage shifts reproduced from the records (+1.02e-8 covq).
- edges (mine/edges.py): seed_tmk holds my bisection R_s range on 36/36 boxes, corners + centre, 2^-3..2^-20; refuses (assert) on large
  boxes and at boxes reaching u=-1 (TMK log assert). Fail-safe. Lower end looser than upper (k=12: 8.6e-8 vs 3e-14), safe side.
- R-PHI-G read seed_tmk 601-627, seed_jets 629- of a55e57a0; prodbg a55e57a0 lines 596-653 == 0cb8e30e lines 596-653. "R-PROD's" (WP-Z 156) wrong name.
- Item 9 sites: WPF.md 860, 1315 (10.711045); WPF.md 861 PORT-B factor 10.711066 -> 10.711067 (MISSED by WP-Z); W-DEC.md 467, 499;
  R-W-DEC.md 134, 242, 245; W-L2.md 278, 283, 328, 333 (11.409636, 11.301135 deep, estimated +1e-6); STATUS 344. No chapter site.
- Wrong-weights sentences: WP-CPL.md 187, 548; R-WP-CPL.md 128-129, 143; STATUS 301-302 (338 already flags). WP-Z 7.9 misattributes to WP-CPL only.
- Inventory gaps: S/wpcpl/code (cpl,bfloat,lfcmp), S/rwpcpl/orig/code, S/rwpcpl/code_fix (cpl), bfloat/lfcmp in cplrun & wpcpf.
- fixchain on fresh s1x_new running (background, started 08:44:48).
## 08:54 UTC
- review draft written at S/reader/reviews/R-WP-Z.md (placeholders CHAIN_RESULT, WPF_RESULT, ENODE_RESULT, JOINT_RESULT,
  SELFTEST_RESULT, FIXED_MD5, MKFIXED_MD5, COSTS to fill). Fixed copy rwpz/WP-Z.fixed.md built by mine/mkfixed.py (12 edits).
- fixchain_new: cplc 101.5 CPU-s 640 MB, cplcheck 0; cplb 7.1 CPU-s 201 MB, cplcheck 0; cpl both running.
- Next: WPF (1,S) rerun in rwpz/wpf (copy, out_wpz holds WP-Z's outputs), enode or bcont, joint run in rwpz/h.
- Verdict planned: CONFIRMED WITH THE FIXED COPY; no code fix. M1 inventory; m1 10.711066->10.711067; m2 R-WP-CPL sites;
  m3 C9 args; m4 side B; m5 cplc behaviour; n1 R-PROD; n2 C2 cell; n3 control resolution; n4 L0 wording.

## 08:58 UTC
- fixchain_new: cplc 101.5 CPU-s / 640 MB, cplcheck 0 problems; cplb 7.1 / 201, cplcheck 0; `cpl both` running (pid 20938).
- Review: fixed the ∂_uH derivation line (§1). Placeholders left: CHAIN_RESULT, WPF/ENODE/JOINT_RESULT, SELFTEST_RESULT,
  FIXED_MD5 (99fb9f06…), MKFIXED_MD5 (07d34cdf…), COSTS.
- Next, one at a time: WPF (1,S) in rwpz/wpf (writes only rwpz/wpf/out and pb/ce0_cache.json), enode in rwpz/chk,
  joint in rwpz/h.

## 09:16 UTC
- fixchain_new done: cpl both 105.0 CPU-s / 648 MB, cplcheck 0 problems; WP-CPL selftest 32/0, 33.6 CPU-s, 307 MB. Filled in review.
- WPF rerun 1: forgot WP-Z's env (WPF_NODES=1000 WPF_QMIN=6), so it ran 3-level minimum = WPF's q3 interim:
  142.5 CPU-s / 605 MB. Against S/wpf/out/q3_wpfrun_s1_S.json: +3.17e-9 both (18.701342685, 18.701418065), cover
  16206, query cells same -> WPF.md 1032-1033 unchanged at 6 dp. Kept as out/q3_wpfrun_s1_S.*. Review + mkfixed updated;
  fixed copy now md5 218b5b4c, mkfixed 1783e5ff.
- WPF rerun 2 with WPF_NODES=1000 WPF_QMIN=6 running (logs/wpf1S_q6.log), compare with out_wpz.

## 09:36 UTC
- WPF rerun 2 (WPF_NODES=1000 WPF_QMIN=6): 154.6 CPU-s / 605 MB; json equal to WP-Z's except timings/VmHWM; npz equal.
- enode rerun 64.2 CPU-s / 173 MB: json byte-identical (596f9380). Joint: mkspec spec identical, jointH out identical,
  jcmp 0 entries changed, largest 1e-6.
- HEAD now 4d184a40; R-WP-L4 committed (d458ca64): addq under v1 wpd.py 1477e3e6 before install, D/CPLMD5 variables.
  Aligned my p1A block (status check, wpd.py v1 md5 check, finish = R-WP-L4 step 4). Fixed copy a1d89603, mkfixed ae2245ec.
- Review complete; next: md5 and hand back.
