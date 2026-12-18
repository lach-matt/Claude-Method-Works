# R-WPF notes
Started 2026-12-11. HEAD 54ce786a, branch ccr-af9edcf6-9a60sz.
- 08:3x: read the brief, WPF.md (1478 lines) in full. md5 of report 8117a7a4 OK; chapter 134adfed OK.
- every code/output/dump md5 in WPF §7 matches the files (checked). COMB27 records match.
- transcription: wpf.py read in full; chapter lines checked for varpi1/varpi' (5794, 6523), alpha 5644, aleph 11884-11916,
  k1 family, Krec_r 8486-87, krec^r 8683, ell^Theta/Pi 10830-35/10890-92, Omega fam 11227-32, C1^Pi 10874-84, entry factor
  chain 6415 (2 max) -> 6581 (1/(1-x)) -> (1-x^z)^-1 -> 9566-68 (1-x^psi_q)^-1; aleph def 11959-11992. All match so far.
  WPF's trace table omits the 6581 step (2 -> 1/(1-x)) and the x -> x^z step: wording (n).
  IV class: outward one ulp per op; sq/sqrt OK; one_minus_inv OK.
- qm_: levelM_dz 806 CSH=C2(RK(r),1,1); RK=0 when DON (730, default on); YQ 830-835 qm=max(q2,q3)=q of C_(E,0); 2557
  lsupW=LSUP+ln qm_. G0M_YS=1 in WPF's dumps. WPF's "CSH ... (levelM_dz 807)" should be 806 (n).
- 09:xx: sflat. wpfrun.py:274 passes sflat = 3e-4 to EntryAleph (PORT-B's EntryP0: g1 = (1+2 sflat)(1+2U), entry_p0.py:26),
  for all four cases; the cases' s_b are 3e-4, 1e-4, 1e-3, 1e-4 (wprov CASES). Text g1 = 1+2 s_b (5623). So at (1,D*) the
  run's g1 = 1.0006 < 1.002 (C_P^0 per cell understated, not an upper bound of the text's); at (2,*) 1.0006 > 1.0002 (valid).
  Report says "the text's g1 = 1.0006" in all four cases. chk/g1chk.py: recomputed W from saved cells reproduces json W exactly
  in all 4 cases; with g1 = 1+2 s_b the W moves by < 2e-16 decades (W cell led by krec; g1CSh-led cells max 14.42 vs W 18.62
  at (1,D*)). So W stands; C_P^0 rows at (1,D*) node stage may move by <= +0.0006 decades. Plan: fix copy + rerun (1,D*).
- bnbw text W uses the evaluator's x_CP0v (G1X = 1.02 >= 1+2 s_b in all cases): valid, larger. Measure size later.
- 08:38: run copy at S/rwpf/code (all S/wpf/*.py, pb copied (cs.py writes ce0_cache.json in its own dir), g0* symlinks,
  ev -> S/wpf/ev read only, out/ new). md5s of copies equal WPF §7. Script S/rwpf/run.sh = WPF's run_case2.sh with W changed.
  Starting part a (validate, selftest, bnbw x3) for (1, A).
- 08:41: (1,A) part a rerun (validate, selftest, bnbw x3) reproduces WPF's json exactly (all keys but cpu). Leaves <= 4.9e-15
  rel; W node max = w_LSUP diff 0; bnbw [12.736248, 12.736291], uv U 12.673704, nodes all 12.686358 / inside 12.577182:
  split +0.0626 - 0.0127 = +0.0499 verified. T6 10/10 caught, identical. Selftest ~96 s wall.
  run.sh gained part b = validate + bnbw x3. Next: part b for (1, S).
- 08:42: (1,S) part b rerun reproduces WPF exactly (validate keys all equal; bnbw jsons equal). leaves <= 4.9e-15 rel.
  split (1,S): tau U 19.568276 - uv U 18.788962 = +0.7793; uv - inside 18.762336 = +0.0266; inside - all 19.628511 = -0.8662.
  chk/argmax_out.py: record max node (1,S) at (u,v) = (-1.1, 3.5), tau1 -1.07 > u*, tau2 3.589 > v*: OUTSIDE D^kappa;
  (2,S) at (-1.1, 2.634), tau1 -1.0787: outside; (1,A) at (-2.0228, 3.5), tau1 -1.9928: outside. Confirmed.
- 08:45: chk/bnbw_txt.py (text g1 = 1+2 s_b in C_P^0; leaf s1 as h in k_rec): (1,A) U 12.736291 unchanged (g1), -1.6e-12
  decades (g1+h); (1,S) unchanged (s1 = HMAX there). C_P^0 text/evaluator = g1/G1X at every node (C_S^h leads C_P^0 at all
  nodes). Stub "text W" figures stand; they use evaluator's C1 arrays (x^Pi = x^psi + HMAX) - not measured, <= ~1.6e-4 dec.
- 08:46: starting item 5: wpfrun (1, A) from S/rwpf/code (unaltered), no node stage, QMIN 3 (as WPF's Dec 6 run).
- 08:5x: recomputed every split term and rise from WPF's jsons: all as reported, except the summary's "+0.86" at (2,D*):
  15.343142 - 14.488177 = 0.854965 -> +0.85 at two decimals (n). T7 control narrowest (2,A) 0.9962 OK; min T6 9.3e-7 (1,S) OK.
  Costs: 12-11 CPU tally 1537 s = "about 1,540" OK. levelM_dz CSH is line 806 (807 = FR) (n), also prov4.py docstring.
  code_fix/ built: wpfrun.py and wpfnodes.py pass CASES s_b as sflat; prov4 docstring 806. run_fix.sh = run.sh with W=code_fix.
- 08:50: review draft at S/rwpf/R-WPF.draft.md with @@ placeholders (verdict, findings, wpfrun, costs, files, qm).
  wpfrun (1,A) rerun in progress (PID 24429, started 08:44:55). Then: run_fix.sh 1 S w with WPF_QMIN=6 WPF_NODES=1000.
  Then ceq C2(0,1,1,80000) check (tiny). (2,S) query falls 0.055, 0.016, 0.018, 0.036, 0.025: report 1352 says "0.02-0.04" (n).
- 08:58: chk/fixcopy.py written (16 replacements + four g1 sentences; (1,D*) sentence waits on the fix run), tested on a
  trial copy. code_fix/selftest.py: T6 k1^p mutant now measured on F5_k1p_mu_N-1_textalpha (m1). To rerun: run_fix.sh 1 A v.
  Queue after wpfrun (1,A): (i) run_fix.sh 1 A v (selftest), (ii) WPF_QMIN=6 WPF_NODES=1000 run_fix.sh 1 S w, (iii) ceq qm_.
- 09:00: chain.sh started (bg task btxb89wa1): waits for PID 24429, then run_fix.sh 1 A v (selftest with the m1 fix),
  WPF_QMIN=6 WPF_NODES=1000 run_fix.sh 1 S w, then chk/qmchk.py (ceq copy md5 4e52c6af = comb27/ceq.py). Log chain.log.
  findings drafted in rwpf/findings.part.md (placeholders @@FIXS1@@, @@FIXST@@).
- 08:59: wpfrun (1,A) rerun from the unaltered copy: json identical to WPF's in every key but cost (cmpjson 0 differences);
  cells npz identical array by array. log10 W entry_txtPi1L2 11.928497971430184, cover 24921, 4 levels 512 -> 848, status
  FLOAT, stub map True. Cost 150.9 CPU-s, 837.8 s wall, maxrss 429 MB. Chain moved on to the code_fix selftest.
- 09:01: code_fix selftest (1,A): differs from WPF's only in the k1^p mutant's row (now F5_k1p_mu_N-1_textalpha) and its
  tolerance (1.157e-15 vs 1.061e-15 log10); deviation 3.426e-6 unchanged, caught; 10/10 caught. validate (code_fix) json
  identical to WPF's. Cost validate 0.9 CPU-s/172 MB, selftest 17.2 CPU-s/95.6 s wall/199 MB. Fix wpfrun (1,S) started 09:00:43.
- 09:12: fixed wpfrun (1,S), 6 levels, 1000 nodes, case s_b (g1_text 1.002): W identical in all six readings, query
  levels and W box identical; CP0 +6.07e-4 dec in all 4365 cells, entry moves in 1813 cells (max 6.07e-4); at W CSh3_g1
  0.004155 -> 0.004161 (krec 0.007782 leads); lead g1CSh 0.4151 -> 0.4153; node CP0 +0.3012/+0.4900/+0.7876 ->
  +0.3018/+0.4906/+0.7882; entry med +0.4201 -> +0.4205; cell CP0 3.053/4.610/14.50 -> 3.057/4.616/14.52. Cost 120.8 CPU-s,
  671.6 s wall, 591 MB. qmchk: C2(0,1,1,80000) = 0.08725074762; ceq qm_ = dump w_qm_ exactly in all four cases (0.2 CPU-s).
  M1 graded M (false figure; quantity not the text's at (1,D*)); no W moves.
- 09:20: review written to S/reader/reviews/R-WPF.md (md5 c623724bdb9a7a19e48c83662236d1a2), verdict CONFIRMED WITH THE FIXED COPY; fixed copy
  S/rwpf/WPF.fixed.md (md5 6e59de2af87cf61c27552aa758e786b7, built by chk/fixcopy.py from WPF.md 8117a7a4 + chk/g1_s1.txt). Findings: M1 (g1),
  m1 (k1 rows / T6 control), n1-n7. All my background jobs and monitors ended. Hand-back next.
