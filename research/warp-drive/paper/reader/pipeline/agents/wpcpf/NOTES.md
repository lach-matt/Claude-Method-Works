# WP-CPF notes
2026-12-12 03:09Z start. Working dir S/wpcpf only. Reader repo read-only.
03:22Z copied cplrun/code (cpl.py eng g0 ref prodbg phic elements elemfile selftest cplcheck) to S/wpcpf/code (read-only source left untouched).
Design: compact (P,a,b,C0) repr of p_K through the L recursion; RD/RY from DZ, D2Z, c^ab_j, C_A1, R-hat; per-word 15x90 mats, streaming gram; m<=2 at N=5; m=3 needs N=6.
F independent of z, z_ (built from pi^Z, g-hat, Gamma, frame only).
03:32Z resumed (2nd instance). Copy checked vs S/cplrun/code md5: all present files identical; added missing bfloat cplmod diag2 lfcmp mkfix optest pin prec* prodtest smoke val936 -> all 36 identical (src.md5).
03:48Z design E2 (replaces E1 detail): compact operator (P uu, a u, B uud, c ud slot, G uudd general) per complex word via che Lie
  derivatives (tensorial: L_W acts on each coefficient tensor), corrections with G1/G2 single-letter words; values at
  phase 0 -> frame -> real words via word_plan. R^D, R^Y from complex D^Z, D^2Z combined to real T,K13,K23,K12,K34,K14.
  Float: lie5 coordinate route (ad_Z recursion of coordinate operator from L^), independent.

## 04:15Z resumed (second instance, after context summary)
- f1 float (ffloat.py, seed 1, (-0.0625,-0.3125,-0.9375), mmax 1): F_0_p .266424 F_0_m 1.571435 F_0_par 1.816639 F_0_0 13.882308 FD_0 2.735466 F_1_p 1.326840 F_1_m 10.550493 F_1_par 12.970868 F_1_0 50.877279 FD_1 18.909046; q=7 equals q=0 to 1e-15 (P1).
- cpf.py centres at 2^-14 agree with the float to 7-9 digits for all ten numbers (m<=1). Chain validated for m<=1.
- profile (2 cells, N=5): Ops init 14.8 s, level0 2.7 s/letter, step 3.4 s/word; bjet __mul__ dominates (9077 calls/step).
- 04:29Z TMK enclosure (t2, mmax 1) contains the float at the centre at 2^-8..2^-14; F_0_0 excess over centre value 1.06/0.256/0.063/0.016 % (linear in h).
- K=1 TMK run: 105.8 s vs 172.9 s (K=3), same widths at 2^-14: cost is per-op Python overhead, not flops.
- stub comparison (cmpstub.py, s1 D_A, 30 nodes, FLOAT): true F_0_par/stubD 0.004-0.08 typically (up to 0.72 at v~0.5),
  F_0_0/(P3+P0) 0.10-0.33 near u*, v 1.6-2.5; but 0.9979-0.99994 at v ~ 0.5-0.6 (P0 ~ exact norm there).
- 04:40Z wrote cpfp.py: point route (eps-algebra / Faa di Bruno over sub-words, dense phase-0 data); t3 compares it with cpf recursion.
- 04:56Z t3: point route (cpfp) = recursion route (cpf.Ops) on all 30 complex words (m<=1): midpoints agree to 1e-15
  (P, a, B, QY), intervals overlap; CPU 7.5 s vs 137.5 s (2 cells). cpfp becomes the production route; cpf.Ops stays as
  the independent second construction (text's recursion), ffloat the third (coordinate ad).
- machine loaded (load ~6.9 on 4 cores): nice-19 jobs get ~20 % of a core; wall ~5x CPU.
- 05:04Z t4 (cpfp, TMK K=3, mmax 2, 4 cells 2^-8..2^-14 around (-0.0625,-0.3125,-0.9375), seed 1): CPU 58.0 s, VmHWM 1.64 GB (!);
  words 43.9 (P 14.5, dense 13.8, algebra 15.2), rec 8.3, gram 5.2. f2 float (ffloat, mmax 2) F_2_p 3.930009 F_2_m 36.452127
  F_2_par 44.864932 F_2_0 329.092034 FD_2 63.763175: all inside the TMK upper ends at every level (2^-14: 3.930818, 36.458190,
  44.871577, 329.171167, 63.773484). m<=2 chain validated at this cell.
- weights: cpl.EB has fl(2^-1/2); added cpf.wtein (radius + 4U |W| (S+rad)) at every Wk/WG/WB/WR contraction and
  cpf.weights_theta() (exact-rational proof of the entrywise relative error). Backup of the previous cpf.py: S/wpcpf/cpf.py.bak1.
- 05:20Z memory: algebra's conv chunked by output size only; one input (DC, 625 per word) made a 1.2 GB transient at
  4 cells. Fixed (chunk by the largest of inputs/output): algebra transient 1238 -> ~400 MB (tracemalloc, prof3).
- cpfmod: meet() pure function (selftest), _engine_check also holds already-loaded engine modules to the store record.
- cpfself.py written (weights, gram M1, meet, pin, refuse, bind, route, contain A/B, parity, phase; each with a control).
- 05:38Z t4 m=3 (N=6, 1 cell 2^-10, seed 1 centre (-0.0625,-0.3125,-0.9375)): CPU 168 s (P 40.8, dense 62.9, algebra 48.1,
  gram 9.5, rec 5.5), VmHWM 979 MB. F_3_p 35.4066 F_3_m 236.243 F_3_par 268.399 F_3_0 1765.45 FD_3 413.956 (TMK upper ends).
  m<=2 values at N=6 equal the N=5 ones to 1e-14. m=3 float check still to do (ffloat m=3 ~ 4 CPU-min).
- queues: q1 (stub vs truth, 4 cases x 120 nodes), q2 (stub at nodes nearest WPE's 4 tightest cells). val runs next
  (val.py at the four tightest cells: 1A (-0.300516,0.232) 1S (0.744248,0.417567) 2A (-0.819645,-0.248) 2S (-0.661715,0.621)).
- 06:03Z stub comparison (cmpstub.py, 120 nodes per case, ffloat m=0, FLOAT; logs/stub_*.log, code/stubreq.py):
  F_0_p r <= 0.021/0.028/0.047/0.071 (eps_req >= 1310 %); F_0_m r <= 0.764; F_0_par r <= 0.728 (eps_req >= 31 %);
  F_0_0 r up to 0.99999 at v = 0.5 (P3 -> 0 there; stub = P0 nearly exact): eps_req 0.200-0.203 %; v in [0.51,0.6) r0
  0.9945-0.9995; [0.6,0.8) <= 0.992; v >= 0.8 r0 <= 0.95, v >= 1.2 <= 0.70 (case s1 -2.0). So the uniform budget binds only
  for F_0_0 at v < ~0.8; elsewhere the slack is >= 5 % (F_0_0) and >= 31 % (the others).

## 06:17Z stub2 at WPE's four tightest cells (60 nodes each = 2x2 (u,v) dump nodes x 15 x, FLOAT, ~32 CPU-s each)
- min eps_req = 1.00199/r - 1 over nodes:
  - 1A: F_0_p 7231 %, F_0_m 902 %, F_0_par 984 %, F_0_0 137 %   (r0 max 0.422)
  - 1S: 2627 %, 1183 %, 1395 %, F_0_0 305 %   (r0 max 0.248)
  - 2A: 13129 %, 346 %, 377 %, F_0_0 37.8 %   (r0 max 0.727)
  - 2S: 7977 %, 256 %, 281 %, F_0_0 5.39 %    (r0 max 0.951)
- so at the tightest cells of WPE the binding requirement is F_0_0 at 2S, 5.4 % allowed excess; a 2^-8 cell (1.06 %) meets it.
- table of r by v-bin from stubv (stub case nodes, 06:03Z entry) shows r0 -> 1 only at v -> 0.5.
- valv (early v, s=-0.984375 i.e. v=0.523) started 06:15Z.

## 06:46Z f3 (ffloat m<=3 at the centre (-0.0625,-0.3125,-0.9375), seed 1): 208.4 CPU-s, VmHWM 412 MB
- F_3_p 34.8667, F_3_m 235.602, F_3_par 267.735, F_3_0 1761.05, FD_3 412.913; m<=2 identical to f2.
- t4_m3 TMK 2^-10 cell: 35.4066 / 236.243 / 268.399 / 1765.45 / 413.956: contained, excess 1.55 / 0.27 / 0.25 / 0.25 / 0.25 %.
## 06:28Z valv (early v, s=-0.984375, v=0.523, m=0, levels 6..12, 0.9h half-cube corners): contained (160 cells, 1760 point checks)
- TMK 54.4 CPU-s for 32 cells (1.7 per cell at m=0), float 76.7 CPU-s for 160 points (0.48 per point at m=0)
- excess vs sampled max much larger than mid-domain: F_0_0 2^-10 median 4.56 % max 6.60 %, 2^-12 median 1.15 % max 1.74 %
  (mid-domain t2: 0.256 % at 2^-10). excess vs centre 2^-12 2.5 %: the function varies fast here, the 4 half-cube corners
  miss the corner where the sup sits.  q5: same cells, float at the cells' own 8 corners (val.py VAL_FULL=1, TMK reused).
- q6 (seed 1: 1A, 1S) and q7 (seed 2: 2A, 2S) written: m<=1, levels 6,8,10, x in {-0.984375,-0.75,-0.5,-0.25,-0.046875,0.25,0.5,0.984375}, 8 corners. Start each only when the previous ends (100-min rule).

## 07:10Z vertex bound (cpf.VertexAcc, P-F7b) added; family_bounds returns min(Gram, vertex)
- why: aniso at early v showed the excess real (8-corner floats) and driven by sigma; F_0_m tight, F_0_0/F_0_par loose:
  the Gram bound's 2x2 compression loses ||b|| (first order) when the top eigenvalues of M^T M are close.
- vertex bound: ||L(delta)|| convex => max at 8 vertices; + ||hi||_2 (degree >= 2 + rad, Perron) + ||r||_F (vertex rounding).
- vv9 (early v, same cells, floats from vv8): contained (160 cells, 3360 checks); excess vs 8-corner max now quadratic:
  F_0_0 2^-8 0.76/1.47 %, 2^-10 0.052/0.102 %, 2^-12 0.0034/0.0066 % (median/max); worst k(0.199 %) over all m=0 = 10.14 (F_0_p)
  (was 15-16 with the Gram bound alone). TMK 55.2 CPU-s / 32 cells (vertex adds ~1 %).
- aniso 2S (-0.6617,0.621,-0.5) 2^-10 old code: F_0_0 0.005 %, F_0_p 0.29 %, F_0_par 0.12 %: tight already there.
- cpf.py backup before the vertex bound: S/wpcpf/cpf.py.bak2. PIN must be refreshed (pinf.py) before selftest/addq.

## 07:23Z selftest (with vertex) and t4v_m2
- cpfself: 73.1 CPU-s, VmHWM 347 MB; all PASS with controls caught EXCEPT parity: control NOT caught (flipping the e == 2
  sign changes nothing at m <= 1: agreement 1.35e-11 both ways). diagpar.py (m <= 2, 4 variants) queued in q10 to see
  which e occur and which variant bites; then fix the control (not the rule: the independent float agrees to 1.3e-11).
- t4v_m2 (vertex code, 4 cells 2^-8..2^-14, batch 4): 62.7 CPU-s, VmHWM 786 MB; all 15 contained vs the centre float
  f2; excess vs centre unchanged from the Gram-only run (it measures the function's own variation, linear in h):
  F_0_0 1.062/0.255/0.063/0.016 %, F_2_0 1.568/0.386/0.096/0.024 %, max at 2^-12 F_0_p 0.254 %.

## 07:50Z diagpar (m<=2 centre values, 4 variants of the reality rule): e met {0: 29988, 1: 54024, 2: 24288} mask entries;
- e2 -> +1, odd kept, e0 -> -1: every centre value unchanged to <= 1e-15. The odd entries are zero in the pre-signed
  values already; the signs are invisible to the family norms. So the selftest's parity control was vacuous; replaced by
  'reality': one word_plan coefficient x 1.1 must disagree with the float (> 1e-4). cpfself.py edited (not pinned).
- t4v_m3 (vertex): 163.8 CPU-s, VmHWM 978 MB; contained vs f3; excess F_3_p 1.44 % (Gram-only 1.55), F_3_par 0.20 (0.25).
- addqA: the six refusals all rc=1, store unchanged (snapshot md5). s1x addq running.

## 08:06Z addq part A done (logs/addq.log)
- refusals before any write (6 on s1 + settings mismatch on s1x): all rc=1, snapshot unchanged, VmHWM ~35 MB, 0.1-0.2 CPU-s.
- s1x addq cpf (m<=2, FINE=2, batch 8): 3 chunks / 16 cells, 222.7 CPU-s (12.0 / 15.8 / 13.9 CPU-s per cell by chunk),
  VmHWM 1.46 GB (docstring says about 1.3: report the measurement).
- cpfcheck s1x: 288 values, 144 isotony checks, 0 problems. control (one L01 child's F_0_0 x 1.5): rc=1, caught.
- resume: 0 chunks written. part B (cpf0 MMAX=1 FINE=0 on s1x; s1, s2, tB2; verify) running, then self2, aniso2.

## 08:35Z addq part B done
- cpf0 (s1x, MMAX=1, FINE=0): 3 chunks, 53.3 CPU-s, VmHWM 436 MB; per cell min/max/mean 1.72 (L01, m=0 only) / 4.95 / 3.27;
  cpfcheck 192 values, 96 isotony, 0 problems.
- s1 (2 chunks of 4, m<=2): 143.6 CPU-s, VmHWM 813 MB, per cell 16.6/19.0/17.8; cpfcheck 0 problems.
- s2 (1 chunk of 16, batch 8): 190.9 CPU-s, VmHWM 1.46 GB, 11.9 per cell; cpfcheck 0 problems.
- tB2 (production, 2 cells): 46.7 CPU-s, VmHWM 411 MB, 23.3 per cell; cpfcheck 0 problems.
- wpd.py verify: s1, s2, tB2 0 problems; s1x crashes (KeyError 'nchunk'): the fixture's fabricated level 1 (R-WP-CPL n5), not the module.
- sidecars: 43 arrays; 12,812 B for 4 cells, 14,156 for 8, 16,844 for 16, 12,268 for 2: ~11.7 KB + 336 B per cell;
  a 32-cell chunk ~22.5 KB; p1A level 0 (90 chunks) ~2.0 MB. cpf0 (m<=1): 31 arrays, 9,480 B for 4 cells.
- level-0 (2^-4) enclosures are far too wide: s1x cell 936 F_0_0 raw 81.7 (float at centre 13.88), cell 1976 (t=0.9375,
  next to u*) 94,104; children at 2^-5 15.4-20.4.

## 08:41Z self2: ALL PASS, every control caught (71.0 CPU-s, VmHWM 347 MB), incl. vertex and the new reality control
  (one word_plan coefficient x 1.1 moves a centre value by 8.5e-2).
- aniso2 (both bounds): early v 2^-10 cube: F_0_0 vertex 0.022 % (Gram 1.45 %), F_0_par 0.104 (15.2), F_0_p 0.178 (7.11);
  sigma refinement still helps most. 2S 2^-10 cube: F_0_p 0.007 % (Gram 0.286), F_0_par 0.006 (0.118), F_0_0 0.005 (0.005).
  (an_2S of 07:00 was the Gram bound alone.)
- q6 (val seed 1 tightest cells, m<=1, 8 corners) started 08:41Z; q7 after it.

## 08:56Z report sections s1-s9 drafted in report/ (s3, s4 wait on q6/q7 tables: TIGHTTABLES, TIGHTCONC, LEMCMAX/LEMCN; s6/s7/s9 wait on q12: PRODCOST, PRODM0, PRODFAC, PROD3, M3TEST)
- corrections found while writing: lemma (c) ratio is 0.812 at the mid point (F_0_m), not 0.79 (0.79 was the early-v max only);
  per-cell delta is shared over 5 inputs: (1+delta)^(1/5)-1 = 0.199 % at the tightest cells; stub r0 0.9891 at v in [3,3.6) for
  case (2,-2.0) -> eps_req 1.30 % there too (not only v < 0.8).
- FINE=0 is NOT acceptable at level 0 = 2^-4: s1x level-0 m>=1 raw values 26x (F_1_0) and 134x (F_2_0) the centre value; recommend FINE=MMAX.
- q12.sh written (production tB2b copy: cpfm0 MMAX=0, cpf3 MMAX=3 batch 1, cpfcheck, verify): start manually after q7 (timeout rule).

## 09:52Z q6 done (val/va_s1.json: TMK 160.8 CPU-s / 48 cells m<=1 = 3.35 per cell, VmHWM 609 MB; float 706 CPU-s)
- 17 containment failures, ALL at the k=6 cells touching the axis (x-centre +-0.984375), at corners val.py took 2^-30 inside x=+-1:
  the FLOAT breaks down there (axprobe.py, val/axprobe.json, 182 CPU-s): x = -1 + 2^-j converges smoothly to j = 22-24
  (F_0_0 6.81625, F_1_0 31.579), then F_1_0 228 at j=26, F_0_0 21041 at j=28, 42081 at j=30. Same corners moved 2^-12 / 2^-16
  inside: all contained (largest value/U 0.985). vafix.py -> val/va_s1x.json: 0 failures in 4960 checks.
- q7 was killed by me at 09:42 (my process) for the probe; val.py got env VAL_XCLAMP_J (default 30); q7 restarted 09:51Z with 16.
- m=1 k(0.199%) 11-13.4 in va_s1x is vs the centre only at 2^-8/2^-10 (m<=1 floats only at centre + 2^-6 corners): upper bound, variation-driven.
- lemma (c): F_1_m ratio 0.966 near the axis at 1S (still < 1).

## 10:45Z q7 and q12 done
- q7 (va_s2.json, 2A/2S, axis corners 2^-16): 0 failures / 4960; TMK 164.7 CPU-s / 48 cells, VmHWM 612 MB; float 659 CPU-s.
- tightk.py: every m=0 meets its own stub2 eps_req at 2^-6 except 1S F_0_0 (2^-6.39); 0.199 % of truth at 2^-8.55..9.21.
- q12 (tB2b production): cpfm0 3.46 CPU-s/cell, 124 MB, sidecar 5,988 B / 2 cells; cpf3 155.4 CPU-s/cell, 890 MB, 15,416 B / 2 cells;
  cpfcheck 0 problems both; verify tB2b 0 problems.
- report sections s0-s9 complete; next: filelist.py -> s10, assemble WP-CPF.md, try the repo write, hand back.

## 10:46Z report written: /home/user/Claude-Method-Works/research/warp-drive/paper/reader/notes/reports/WP-CPF.md
- md5 5f9a7ee21ab5c0d288a632ac59be9b43 (69,679 B), copy at S/wpcpf/report/WP-CPF.md (same md5); sections s0-s10 in report/.
- the write was allowed (WP-CPL.md is also there now; HEAD moved to 50f709bf by someone else). Nothing committed. Hand back next.
