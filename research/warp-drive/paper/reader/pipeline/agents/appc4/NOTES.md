# A-APPC4 notes (started 2026-12-06)
- appc4 dir was empty at start; HEAD 1d0964c0.
- Read: A-APPC3 report, R-A-APPC3 review (fixed copy e2abed38 = current P-APPC2), COMB27 report.
- P-APPC2 sites: rates 1210; table 1237-1239; para 1241-1255; Placement params item ~1305-1335 (10^(-20.79)=1.6e-21; N_o,N_i sentence ~1333);
  targets item ~1336-1380; crosswalk sec:appc-outcomes row 1508; PENDING nums. params table 808-821; line 263 segments own counts; 717 def:appc-iteration.
- Verified (tab27 + own read): XSC figures as brief. c_*: D_A logs "c_* 0.375 (grid 0.3778)", D* logs "c_* 0.0867768595 (grid 0.0867768595)" = 21/242
  (evaluator c_* = min(grid min of c, SH_CSTAR)); D* used 21/242. OK, no stop.
- (2,D*) XSC rule_th '1|-|0.8125|1': f -23.694979 rho -23.656157 -> /10 -24.69498/-24.65616 -> -24.70/-24.66; choice th .8125 t1 .001289 t2 .03 r .001 sb 1e-4 mu 3e-6 split .95 x .8 eta .969
  optimum '1|-' th .875: -24.69334/-24.69048 -> -24.70/-24.70. Decision: pin (b) (pins' choice): same f printed, rho looser 0.04.
- Round 24 (2,D*) pair -24.75/-24.96 stricter in both than either new pair -> drop the alternative (thm:tl5-hfpi4 leaves appendix text).
- Evaluator option loop: in ZSC (SH_YCON off) no Y' test (SK_YP inert); SK_YT only makes the chosen option's Y' the text's form; SK_JNT=1 -> k_dir^L in Y (so chooses least evaluated Y^L_(o,t)); tie rule unchanged.
- thm:tl5-hfaleph4 has (a),(b),(c); (b) = rates item, same words. rem:tl5-hfaleph-what: lem:tl5-hfxi-theta holds with choice fixed; (c),(d),(g) as in rem:tl5-hflambda-what: (d) at level four only for a choice admissible in products.
- [after compaction] Admissibility in products (diagnostic level x=0.05): Y half holds by p10x all cases; Y' half not tested in ZSC;
  shycon Yp_text_over_old .241/.215/.272/.256 (1DA,2DA,1D*,2D*); X1 falls medians -.227/-.371/-.227/-.358, min mags .188/.32/.104/.233.
  D_A: excess of Y' below least fall of X1 -> suggests admissible in products there; not claimed. (2,D_A) ZSC == ZSY records.
- ZSY gives same printed targets in all four cases: may mention, no containment of hfpi4 claimed.
- Decided pins: (1,D_A) -20.47/-20.62; (2,D*) -24.66/-24.70 (th .8125); (1,D*) -27.53/-27.70; (2,D_A) -19.41/-19.53.
- NEXT: check f formation (G^Phi vs 7^(j/2)sqrt15/rho) in levelM_dz.py; then mk_appc4.py.
- G^Phi check DONE: levelM_dz.py 446 ric = 2*sqrt15*sqrt72/R^4; 1722 sigN uses (7/mu)^(jj/2); 1723 conv_s = Snorm(sigN*ric); f uses conv_s (2584).
  -> COMB27 forms f with 7^(j'/2) sqrt15 rho^-1 form, not G^Phi. Keep the sentence (re-formed with G^Phi later).
- Figures (records, f/10, rho/10): XSC (1DA) -20.61750/-20.46780 m .14970 th .6875 mu 1e-5 x .2; (2DA) -19.52882/-19.40808 m .12074 th .75 mu 3e-5 x .25;
  (1D*) -27.69710/-27.52847 m .16864 th .75 mu 1e-6 x .65; (2D*) th .8125: -24.69498/-24.65616 m .03882 (opt th .875 -24.69334/-24.69048 m .00286).
  Base (pins) records: 1DA -21.16075/-20.78804 th .6875 x .14; 2DA -20.17133/-20.13792 th .8125 x .06; 1D* -28.03298/-27.86434; 2D* -24.91580/-24.87698 th .8125 x .8 (= XSC th .8125 choice exactly).
  Looser (record-record) rho/f: 1DA .32024/.54325; 2DA .72984/.64251; 1D* .33587/.33588; 2D* .22082/.22082. XSY prints same in all four (1DA differs 1.5e-4 in digits).
- Segment 1 production (9,50) running: 8 cells so far (cols 16-18), last stored defect 3.6e-78..1.2e-72 (04:10 UTC).
- Crosswalk TSV rows exempt from the 120/121 limit (A-APPC3 did the same).
- HEAD moved to f484c1d8 (STATUS.md only). Source md5 still e2abed38.
- P10x (all 31 x in 0..0.95, XSC and XSY, all cases): min cx >= 0.324 (Y^L of taken option below a LOWER bound of Y_o by >=10^0.32),
  min cxp >= 0.516; new option taken at every face (share 1.0). -> Y half of adm. in products holds at every grid face, every level.
- shycon Yp_text_over_old (x=0.05): 1DA .2406, 2DA .2146, 1D* .2719, 2D* .2563. shsm X1 [min,med,max] log ratio: 1DA [-.328,-.227,-.188],
  2DA [-.476,-.371,-.320], 1D* [-.367,-.227,-.104], 2D* [-.802,-.358,-.233]. Only 2DA: max excess < least fall (pairing unknown) -> report only.
- weights u taken at x=.05 (yt/u quantiles min,med,max): 1DA 62-102, 2DA 44-62, 1D* 169-464 (ZSY 169-549), 2D* 102-332.
- Tie rule in levelM_dz 1922-1925: strict '<' (first u ascending, form 1 before 2), tk_ = Y1n < Y1u (o wins ties). Same as levelJ.
- SH_KEEP default '1' -> min with old way (n-3 of R-A-APPC3).
- sec:tl5-hfaleph = Section 57.43 (heading ordinals 40 hfpi, 41 hfomega, 42 hflambda, 43 hfaleph).
- Round-24 (2,D*) pair -24.74040/-24.95153: new (th .8125) looser by .08424 rho, .25655 f -> alternative withdrawn.
- Decision: do NOT claim element-wise containment vs old pins (rates changed); only case targets looser.
- conv16 recomputed: (11,25) after 8 steps 1.32e-62..1.71e-56 (ACCEPTED.md says 1e-58..1.7e-56: low end off); (11,50) 1.47e-77..9.64e-73.
- Built P-APPC2.new.md via mk_appc4.py; check_appc4.py PASS; tree lint 8 hits (all pending), assemble --check 0 problems.
- FINAL: P-APPC2.new.md md5 891d2aa060e89ff14caf84370793b81b, 1534 lines; appc4.diff 299 lines; lint 8 hits (all pending, all in 97-appc-test.md); assemble 0 problems.
- Next: write report S/reader/reports/A-APPC4.md and hand back.
report written 04:29 UTC; handing back
