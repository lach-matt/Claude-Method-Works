# R-K3-DEC notes (reader of K3-DEC)
Started 2026-12-13 04:30 UTC. Brief: S/brief_rk3dec.txt. Deliver S/reader/reviews/R-K3-DEC.md.
## Status log
- 04:30 fresh start; created S/rk3dec/.
- 04:32 copied p1A complete files with my tools/cpy.py into S/rk3dec/copy (84 ok: levels/L00, L00 c00000-c00079, gphi el_1_1, el_1_2, el_2_1).
  chunks are ~28 KB each (not 6 MB). No L01, no refine.log, no DONE.json at 04:32. (2,2) = c72-c95, 8 of 24 chunks done.
- copied k3b.py (e1793a79) and ball.py (379625b6) into S/rk3dec/eng/ so nothing is imported from S/wpdp (no pycache there).
- wpd.py read (15288c29): is_hot thr = k3 >= threshold (l.688-691); tol: k3 > (1+tol)*lref. cmd_refine l.693-733: hot over
  leaf & may of EVERY level; k3_upper in refine.log = max k3 over leaf & may; DONE when nhot==0 or lev>=maxlev; children
  letters = min(raw, parent's) (cmd_work l.567-570). cmd_retol l.736-750. cmd_k3at l.884-913.
- blend strip (prodbg.py VLAY): v in [c-d, c+d] = [1.9625, 2.0375]; element v chart mv,hv = mid/half of VLAY box (l.339).
- 04:35 tools/cen.py (census, own) on 80 chunks / 2,416 cells: k3 recomputed = stored at 2,416/2,416 (incl. c79, new).
  (1,1) 2,472.46, (1,2) 2,568.33, (2,1) 6,788.56 L0/1791 (c58, side0, t4, s7) -- all confirm K3-DEC. Quantiles match §2.2.
  (2,2) NOW 256 cells (c72-79): non-hot max 5,661.64 at L0/2391 (c79, side0, t row 3, s row 1) -- was 4,153.10 at 224.
  (2,2) >1.08L 10 (was 1), >1.25L 3 (was 0), >1.5L 0 (5,661.64 < 5,686.88). Totals >1.08L 62, >1.25L 23, >1.5L 2, >1.8L 0.
  HOT = STRIP exactly, 272 = 80+80+80+32 (rows s8 of (x,1), s0 of (x,2)); at K3-DEC's 2,384 cells also 272 => report's
  "288 hot leaves" is wrong (false figure).
  R-SCOPE-P 34: c48-59 sha256 identical in S/rscopep/p1Acopy and mine; count >1.08L = 31; 34 iff threshold in
  [3,938.87, 4,018.38) = (1.0389..1.0599) L. 31 right. K3-DEC's interval "(3,938.9, 4,018.4]" has its brackets flipped (n).
  (2,2) t row 3 s1 / (2,1) t row 3 s7 = 5,661.64/4,994 = 1.134 (> K3-DEC's 1.04-1.08): (2,2) t row 4 may reach ~7,700.
- 04:41 incident checked: dmesg (uptime 100,923.58 at 04:41:11 -> boot 00:39:07 Dec 12) shows exactly 7 kills 02:21:45.7-02:22:02:
  6595 (1.15 GB, adj 800; = p1A w1 chunk L0/67, w1.log 02:21:45), 2066, 18116, 31907 (p1A w0 gphi (2,2), w0.log 02:21:58),
  2332, 6158, 9615 (adj 0, 11.5 GB). Matches K3-DEC's table. w0 resumed at batch 19 (batch 18 done at 1355 s; ~60 CPU-s lost);
  c00067 retried, complete 02:31:20. p1A loss ~8 CPU-min. wpi NOTES l.64 claims 31907 as its scan: wrong (31907 is p1A's
  gphi by w0.log time; wpi's scan is 2332 by start time 02:07). Not K3-DEC's error.
- G^rho from store/gphi meta: (1,1) 10.5557 ->1.3245, (1,2) 5.59207 ->1.0486, (2,1) 100.323 ->2.3024. (2,2) gphi running,
  batch 107/162 at 04:40, ~90 s/batch -> done ~06:05 UTC (estimate). Canonical record: store/gphi/el_i_j.npz meta grho_up6
  (report §7 step 2 says RUN/gphi/el_*.json "(the .gf files)": wrong place; (1,1) has no .gf.json).
- THRESHOLD 2.77 in rule (2): reproduced only with M2 = 0.75 (log10(21380/3801)); with the report's own worst case 0.89
  (vs 2,749.65) it is 2.63: 4.88135 - 0.86 - 0.89 - 0.5 = 2.631. => M finding.
- "288 hot leaves": census gives 272 (80+80+80+32) at 2,384 cells. => false figure.
- "Intermediate tolerances cost nearly as much as A" contradicted by §4.3: retol 4.0 = 3 % of A, 2.0 = 15-18 % at c16.
- striptree2 "passes A needs" = distinct depths refined, not wpd refine iterations (levels are iterations; children of a
  level-0 leaf refined under retol land in level last+1 with plev 0).
- 04:43 own evaluator copy S/rk3dec/eval (levelM_pf7c 265be42a, ceq 4e52c6af, mk6 d21aef7b, XL_r 4b688931; pf.sh e3a232ee, runR.sh
  d0cc0039, scr.sh 6bd48042; symlinks S/rk3dec/g0* -> S/g0* read only). Own table K3_B.json 3dc806cd (tools/mktab.py) = K3-DEC's
  Bhigh to 1.6e-9; at (0.6875,3e-4) 21,380.2378. L table copy L_1A.json 1ea52d1b.
  Ratio k3(th,3e-4)/k3(11/16,1e-4) over 2,416 cells: 11/16 hot 1.0010, non-hot 1.0023-1.0041 (K3-DEC "firm to 0.13 %": spread
  is 0.31 %); 5/8 hot 2.519-2.848, non-hot 1.015-1.660; 3/4 hot 0.357-0.428, non-hot 0.665-0.997.
- 04:44 STARTED background: eval/scr.sh B 0.6875 0.8 RB (task buuq21phl, timeout 5900). Next: control scr.sh L 0.6875 0.8 RL.
  Output: eval/levelV_s1_4_-2.0_vq_dDK_RB.json ; compare with tools/xmatch (K3-DEC's, copy) vs rpflt RC7cr json.
- 04:56 (after a context restart; job buuq21phl still running, pid 14191/14193)
  - optcost.py (da19927b) read in full: cost(n) = n*(20.5+12.7+45.5+0.002)/3600 CPU-h; wall n*(10.25+58.2+0.002)/86400. Spot
    checks of §4.3 (A c16: 33,832 -> 740 CPU-h, 26.8 d, 0.51 GB) reproduce. Side finding 9/18/70 days reproduces from
    striptree2's thr counts (13.5k/26.5k/103k cells x 58.2 s).
  - Geometry check (tools/geo.py on cen.npz): sigma grid is aligned so the strip edge sits on a row edge: (x,1) top row
    v [1.86667, 2.03750], strip in its upper sigma half only; (x,2) row 0 [1.96250, 2.13333], strip in lower half. Level-2
    quarters both overlap. striptree2's "4 over strip, 4 beside at level 1; all 8 from level 2" is RIGHT. No finding.
  - contraction.py (4f236cf4) read: prints per (elem, lev, kind) median of max child/parent. c ~ (1-T/P)/(ratio-T/P); at
    level 1 parents are 2-1,220x thr so it measures c at large excess, not the 21,332 -> 4,100 range retol needs.
  - wpd cmd_refine l.693-733 / cmd_retol l.736-750 re-read: refine at lev covers levels <= lev; DONE at nhot==0 or
    lev>=maxlev; retol: maxlev only raised, DONE.json -> DONE.json.tol_<old> (os.replace, overwrites), rm claims/refine_L<max>.
  - k3at args: run case --sb --mu --theta (l.1215-1216): report's command is valid.
  - claims/ now: L00/c00082 and gphi/el_2_2 (dirs L00, gphi persist) -> step 0's "no claims/L*" never true; use c????? check.
  - pgrep patterns match worker.sh / wpd.py lines (also match any path with p1A in it, e.g. copies: safe false positive).
  - R-WP-PROV table l.303-304: its step 1a has precondition step 1 (post-pass installs done); K3-DEC moves 1a before the
    post-passes, which agrees with R-WP-GF/R-WP-CPL (no retol once addq starts). Full S_F only from G (step 6), which needs
    step 1 = post-passes done -> full S_F lands 9-18 d after DONE, after the B/retol decision.
  - R-WP-PROV step 4 adds a level after post-passes and reruns every addq: so a later retol is a planned route, not a hazard,
    if done with workers stopped, no addq running, then all addq rerun (they skip done chunks). K3-DEC's "never ... after
    step 2 has begun" is stricter than the record and leaves no path if the full S_F fails B.
  - eq:appc-target (P-APPC2 l.1216): rho_ij = rho_t/(2 G^rho_ij). S5's certificates are held against rho_ij, so the tail
    tolerance must sit below rho_t - log10(2G_bind) - losses (about -23.1 at (2,1), front max, B worst), not -20.8, if the
    tolerance is on B^rho itself.
  - Level-0 timing: c00082 claimed 04:50 by w1 alone (w0 on gphi (2,2) to ~06:05). Remaining 400 cells; estimate level 0
    complete 06:45-07:30 UTC; level 1 (about 2,560 cells) complete about 14:00-15:30 UTC (estimated).
- 04:58 re-copied with tools/cpy2.py (b4e9f819; chunks and levels only -- cpy.py's earlier run also copied config.json and
  chunks.log, both readable files, into copy/; nothing else). 82 chunks c0-c81, 2,480 cells. cen.py rerun (cen.json 65984e49,
  cen.npz 4a0b0e42; the 80-chunk files kept as cen_80.*):
  - recomputed k3 = stored at 2,480/2,480; hot 280 = strip 280 (80,80,80,40).
  - (2,2) at 320 cells: NON-HOT MAX 8,246.57 at L0/2463 (c81, side 0, t row 4, sigma 1, x col 7) = 2.175 L. Above 1.08 L 29,
    1.25 L 19, 1.5 L 5, 1.8 L 3, 2 L 1. (2,2) sigma1 by t row 2938/3221/4153/5662/8247; ratio to (2,1) sigma7 1.069/1.038/
    1.076/1.134/1.215. K3-DEC's 7,000-7,400 (and my 7,700-8,100) too low. Totals non-hot: >L 106, >1.05L 87, >1.08L 81,
    >1.25L 39, >1.5L 7, >1.8L 3, >2L 1.
  - L = 3,791.25 is the proved lower end of the true sup: K3 >= L always, so rule (3)'s K3 <= 2,749.65*10^g needs g >= 0.14
    (>= 0.173 for A's 4,095). Rule (3) has no exit for small g.
- 05:11 status for a fresh instance:
  - Fixed copy S/rk3dec/K3-DEC.fixed.md made from notes/reports/K3-DEC.md by fix/edits1.py and fix/edits2.py (+ small python
    replacements logged here: fill sentence; grho.py pointer; gphi timing; f spare 2.8/4.6). Review draft: review_draft.md
    (placeholders @@...@@ for the rerun results, model rerun, md5s). code_fix/grho.py 5e904c93 (read-only G^rho reader).
  - Findings M1-M6, m1-m10, n1-n6 as in review_draft.md. Verdict planned: CONFIRMED WITH THE FIXED COPY.
  - gphi checkpoints: el_1_2.json 8, el_2_1.json 62, el_2_2.json 4 batches (pre-fix); el_2_2.gf.json 124/162 at 05:10 (~2 min
    per batch -> done ~06:10-06:30). cmd_next l.610-640: workers exit only when DONE.json and all four store/gphi complete;
    REFINE only when the last level has no pending chunk.
  - f room: f - S - M vs log10(1.7e-29)+0.5: spare 2.84 (front max, f -23.679) and 4.58 (floor, f -21.940).
  - Calendar A recomputed from striptree2.json: c16 35.9-45.7 d, c64 12.0-13.9 d, c8 110.1-154.4 d (report: 36-55, 14-20, 110-155).
  - Next: when buuq21phl ends -> xmatch RC7cr vs RB; then scr.sh L 0.6875 0.8 RL (control); then model rerun:
    model/conv.py cen.npz model/census_rk.npz; model/striptree2_rk.py; model/optcost_rk.py model/striptree2_rk.json model/optcost_rk.json
    (all under tools/j.sh); then finalize review -> S/reader/reviews/R-K3-DEC.md, hand back.

05:16 UTC  RB (buuq21phl, pid 14193) still running, 3:48 CPU at 32 min wall (contended). Finish-packs-store sentence added
to fixed §7 and review. mktables path made explicit (S/k3dec/tools/mktables.py). Next: xmatch RB vs RC7cr and Bhighr,
then scr.sh L (RL), then the model rerun, then fill placeholders and write S/reader/reviews/R-K3-DEC.md.

05:18 UTC  RB done 04:43:52-05:18:20 rc 0 peakRSS 1,056 MB, about 4.1-4.2 CPU-min (ps 4:06 at 34:15 wall). Output
levelV_s1_4_-2.0_vq_dDK_RB.json 556a9ad6. xmatch: RB = K3-DEC's Bhighr at all 12 x to 5 decimals (f and rho); vs RC7cr
d f -0.7501 at x 0.005/0.02/0.05/0.1/0.2 with rho identical; 0.6516 at the floor -0.10 rho (x 0.25 ref). Outputs
eval/xm_RC7cr_RB.txt, eval/xm_Bhighr_RB.txt. Started RL (scr.sh L 0.6875 0.8 RL, task btiqs6856) at about 05:19.

05:26 UTC  COORDINATOR ADDED A QUESTION (only change to the brief): WP-G1 (notes/reports/WP-G1.md 0dc97a23, §3) finds G's R_0
(and Phi, so R_rho) about 600x the stub on p1A's level-0 store, all in v [1.74,1.87] and [2.13,2.26], u -4.6..-2.0, x pieces
in [-0.25,0.125] (letters store/stub Lk3 +6.1 ...). Asked: are these the strip hot cells (or neighbours) that thr refines,
and must the DONE rule also test R_0 (or eta0#) after refinement, not only log10(2G^rho)? Answer goes in the review.
Found so far: the 12 top stub rectangles (S/wpg1/out/diag_store.json 3f4896ac) have v edges 1.73953-1.86927 and
2.13073-2.26047; the hot rows are (x,1) srow 8 v [1.86667, 2.0375] and (x,2) srow 0 v [1.9625, 2.13333], so each band
rectangle meets a hot row by a 0.0026 sliver, and WP-PROV2's storeprov.enclose_parts takes the MAX over every leaf meeting
the piece. Hypothesis: the inflation is the hot cell's letters through the sliver. Test: g1/band.py on K3-DEC's census.npz
(u, v, let) -- run after RL. Evaluator: rt2 = log((r/2)/(Rrho+rMr)) is a term of rho (rule best on RB has by=1, rt2 binding),
eta0 = min(s1/2, (r/2)/(R0+rM0), ...) has its middle term binding (R0 ~2.27e14 = record). So R_rho moves rho_t itself.
Wrote code_fix/levelM_pf7c_rrow.py (8c6918a6: PF_RRHO, PF_RR0 scale R_rho, R_0 alone) + eval/scrG.sh; plan one run
B line with both x600 (suffix RBG) after RL, band.py, model.

05:52 UTC  RL done 05:18:47-05:50:25 rc 0 peak 1,057 MB, about 4.2 CPU-min; levelV RL 6b333af5. xmatch RC7cr vs RL: identical f and
rho (5 decimals) at x 0.005/0.02/0.05/0.1/0.2/0.25 -> control passes; d f -0.7501 is K3 alone.
band.py (g1/band.py, out g1/band.json) on K3-DEC census: every one of WP-G1's 12 top rectangles meets one neighbour-row
cell per t (overlap 0.127 of 0.130 in v) and one HOT cell (overlap 0.0026 sliver). Hot over cold letters: L3/LR3 +4.3..4.8,
L2/LR2 +2.8..3.4, L1/LR1 +1.3..1.9, LR0 +0.2..0.5 decades = most of WP-G1's store/stub (L3 5.5..6.1); remainder (cold over
stub) about 1.3 (order 3), 0.75 (order 1), 0.2 (LR0). WP-G1's copy holds c0-c68 only ((2,2) and (2,1) c69-71 absent).
Model rerun on my census (model/census_rk.npz d2bbcc3a): striptree2_rk.json 18ded7fa (5.2 CPU-s, 111 MB), optcost_rk.json
15aa9450. A (0.08): c64 8,408-10,760 cells 184-235 CPU-h; c16 35,296-47,360, 772-1,035; c8 118,664-175,536, 2,594-3,838
(K3-DEC: 8,000-10,352/175-226; 33,800-46,100/740-1,007; 117,000-172,000/2,550-3,760): +1..5 %, no decision moves.
thr adds c64 5,704-5,736, c16 10,600-10,784, c8 23,760-24,272, c4 99,736-102,944 (not complete, 27,927-28,526).
Started RBG (scrG.sh B 0.6875 0.8 RBG 694 694; R_rho and R_0 x694, WP-G1's Phi ratio), task buv3ugkul.

06:33 UTC  RBG done 05:52:07-06:26:32 rc 0 peak 1,056 MB, about 4 CPU-min; levelV RBG ceb0af9a; xm_RB_RBG.txt 32b039bf.
R_rho and R_0 x694 (code_fix/levelM_pf7c_rrow.py 8c6918a6): f unchanged at all 12 x; rho_t falls 2.77 (x 0.005) ... 2.74
(x 0.2) ... 2.72 (x 0.3) ... 2.62 (x 0.95) decades, against log10 694 = 2.84. Rule record RBG: r 0.003, by 1 (rt2 binds),
log10 eta0# -20.03 (RB: r 0.001, -17.66): eta0# falls 2.38 = 2.84 - log10 3. The evaluator's r list is only {0.001, 0.003}
(runR.sh RB=0.001,0.003), so r cannot rise further; a wider r list would claw some back (not run).
grho.py on my copy with all four records (el_2_2 copied ~06:25, sha256 checked): (1,1) 1.3245, (1,2) 1.0486, (2,1) 2.3024,
(2,2) 48.6703 -> 1.9883 (written 06:14:11). F = 2.3024, (2,1) binds; (2,2) does not.
Live run 06:31: L00 92 of 96 chunks, c92/c93 claimed; no L01 yet.
R-WP-G1 (68563fab) read l.286-300, 360-420: it takes the strip edges as 1.8769/2.1231 (the VLAY chart boxes); the blend
strip is [1.9625, 2.0375]. diag_store.json gives no stub values for the strip rectangles, so my "stub large there" is a
likely reason, not measured. Plan: answer = carry q_rho into rho_t (decision-relevant; B's margins 0.65/0.83 tolerate
q_rho <= ~1.4/~2.1 at slope ~1, A's ~8/~12), eta0# as lem:appc-data's check (>10 decades to spare even at x694).

06:43 UTC  WP-G1.md is now d8a1c514 (carries R-WP-G1's corrections). Its §4 item 4: rowc.py hconv writes G's R_rho, R_0
into a copy of the case file and H runs on it (R-WP-G1 §5). So q must be G over the CASE FILE (1.65172e15, 2.35164e14),
not G store over G stub: stub per cell q_rho 3.54, q_0 4.68; factored 13.7, 7.87; L0 store factored 9,530, 5,467.
Bound: rho_t(q) >= rho_t(1) - log10 q (rt2's form; RBG measured 2.62-2.77 <= 2.84). B tolerates q_rho <= 2.1 (front max),
1.4 (floor) at M 0.89; A (M 0.17) 11, 7.4. G stub per cell alone: B keeps floor only if M <= 0.49; factored: neither at
any M. eta0# test (2a) non-binding (S-DATA eta0 ~1e-31). Wrote g1/section.md (into review), M7, fix/edits3.py (applied,
12 edits; fixed copy before it kept as fix/K3-DEC.fixed.pre3.md d0f2a3e3), fix/review_edits.py (9 edits on my draft).
Found edits1-3 do not reproduce the fixed copy alone (some hand edits after them): ship fix/K3-DEC.diff instead.
Wrote g1/lev1.py (db26e4a8) to test model B at level 1 on the first L01 chunk; waiter bovc68zmc (listing only) for
store/L01/c00000. Level 0 at 93/96 at 06:42.

07:02 UTC  COORDINATOR (third added question): R-WP-F1 (notes/reviews/R-WP-F1.md 3e10ab79): (a) s_rho 3.586e10 = 8.7x stub
4.109e9; (b) s_eta0 has no producer (WP-F2 started); eta0#'s third term s1/(4 s_eta0) binds if s_eta0 > 1.37e13 (model s1)
or > 2.71e9 (maxlev s1, R-SCOPE-W's 5,040x smaller); (c) Sigma^Pi NaN, clamp going into the provider. Asked: does the
DONE rule depend on s_eta0; if so wait or conditional? Code: eta0 enters rt1 only as eMc*eta0 in a denominator (l.2780;
RBG record eMc*eta0 6e-13 vs cr*cvr 8.8), f has no eta0, rt2/rt3 no eta0 -> items 1, 2 independent of s_eta0; it enters
2a only (eta0 <= eta0#), coupling to K3 once the third term binds (s1 ~ 1/K3). 2a fails only if s_eta0 > s1/(4*10^.5*eta0)
~3e23 (front max) / 1.8e22 (maxlev s1) with S-DATA eta0 ~1e-31. s_rho enters rt3 = log(s1/(4 s_rho)) (l.2768): slack
4.12 (x .95), 3.30 (x .3) decades on the B line; front max not recorded. Made code_fix/levelM_pf7c_rs.py (d00b16d0;
+PF_SRHO, PF_SETA0) and eval/scrS.sh (1d990693); started RBS = B line, s_rho x8.7, s_eta0 x1e5 (task buzwlqzta).
Before it: complete level 0 copied (96 chunks, 06:54) and census rerun (cen.json 97608634, cen.npz 597ca9c0; old kept as
cen_82.*): 320 hot, (2,2) max non-hot 8,246.57 stands; non-hot above L/1.05/1.08/1.25/1.5/1.8/2 L: 129/102/94/41/7/3/1.
Model rerun on 2,880 (census_rk dffbf67b, striptree2_rk.json 4bf889d0, optcost_rk.json c8b0b918; old kept as model/82_*):
A c64 8,200-10,448 cells 179-228 CPU-h, c16 33,888-45,792 741-1,001, c8 113,832-168,888 2,489-3,692 (within 3% of K3-DEC).
LEVEL 1 (L01 plan 2,560 cells, 80 chunks; c0, c1 complete 07:01, copied): g1/lev1.py (lev1.json caddf483): the 32 children
with no strip point have letters AT OR BELOW the neighbour row (L3 -0.27..-1.06, L1 -0.09..-0.22 decades), -5.3..-5.8
below the parent on L3; k3 1,269-1,326. Model B holds at level 1. Strip children: L3 +3.3..+3.8 over neighbour, k3
2,468-5,831, none hot. g1/lev1b.py (3d11f943): 8 (1,1) parents k3 47k-231k, max child 2,702-5,831, ratio 0.025-0.057,
max child ~ P^0.48 (so the largest parents' children may stay hot, estimated).

## 07:36 UTC: RBS result, stop
- RBS (scrS.sh B 0.6875 0.8 RBS 1 1 8.7 1e5) finished 07:28:49, rc 0: f and ϱ_t identical to RB at all 12 x. Rule
  record x 0.95: rt3 −16.5256 (3.18 above, was 4.12); log10 η₀^♯ −18.29 (third term binds, was −17.66); rt1 −19.4310
  unchanged. So items 1 and 2 do not depend on s_η0; s_ρ ×8.7 does not bind on the θ 11/16 B line.
- Section on s_η0/s_ρ/Σ^Π inserted in the review; rule edits (q_s, 2a conditional on s_η0, scrS.sh) in review and
  fixed copy (fix/edits4.py, fix/review_edits2.py).
- 07:35 coordinator: stop and hand back, author concluded the paper at 07:34. No job of mine running. Review marked
  PARTIAL, diff fix/K3-DEC.diff built and checked with patch.
