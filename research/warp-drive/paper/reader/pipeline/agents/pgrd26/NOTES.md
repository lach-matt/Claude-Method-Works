# P-GRD26 notes (round 26 of the sharpening; writer)
Start 2026-12-05 ~13:20 UTC. HEAD 928c49a5 (branch ccr-af9edcf6-9a60sz). Chapter 87 11,410 lines, md5 b6e4459e (verified).
13:40 pgrd26/ set up from scopek/: levelK.py (c0793d46, kept as levelK_c0793d46.py), mkK.py, levelJ_f8fc0999.py, ceq.py, targets.py,
  prK.py, leafcmp.py, cmpH.py, prD.py, chkjoint.py, cases.sh, runK.sh, chainK.sh (G -> pgrd26), p25/ and base/ (records, copies).
  runK.sh: OMP/OPENBLAS/MKL threads 1, autogroup 10 then oom 800, nice 19, peak RSS (VmHWM) logged in runs.done.
  chainK.sh: waits for MemAvailable > 4,000 MB before each job.
  mkL.py: levelK.py -> df5cb01d = c0793d46 + P10x (P10 at every level x, per mu|x: least margin without products, with products,
  share taken), diagnostic only, inside try. All else identical (diff = 8 added lines).
13:29 chain 1 (bg bmlluggla; PIDs 7374 timeout, 7376 chainK; job 1 runK 7395, python 7396): _LA L4 s1 D_A, _LA L4 s2 D_A, _LU L6 s1 D_A (J+U). JT 2400, shell 5900, tool 99 min.

## Chain 1 results (L4 D_A, K4 = P + P' + X + J on the _ZSY settings; records _LA)
- s1 D_A -20.1442, +0.1524 on -20.2966; s_* binds, closing 0.012 away; k_rec leads C_P0 by 0.064; optimum moved
  x 0.08 -> 0.14, sb 1e-4 -> 3e-4, theta 0.75 -> 0.6875 (t1 0.00187, t2 0.01, split 0.99 unchanged). 12 min, 1052 MB.
- s2 D_A -19.0710, +0.2340 on -19.3050; closing binds, s_* 0.022 away; k_rec leads C_P0 by 0.166; theta 0.6875 -> 0.75,
  split 0.999 -> 0.99, x 0.12, t1 0.000561, t2 0.003, sb 1e-4 unchanged. 14 min, 1052 MB.
- Both = SCOPE-K's K figures (+0.1524 / +0.2340) to the printed digits.
- joint_over_text (k_dir^L / k_dir) 0.968-0.980, never > 1; R block never leads (the 2x2 block leads at every point).
- shsm s1: X1 -0.328/-0.227/-0.188, Y1 -0.787/-0.672/-0.515, X2 -0.293/-0.178/-0.035; s2: X1 -0.476/-0.371/-0.320,
  Y1 -0.758/-0.645/-0.461, X2 -0.287/-0.177/-0.042; new Y1 share 1.0; weights u 86.6-121.2 (s1), 52.3-86.6 (s2), i.e.
  round 25's free-choice weights are now admissible in products.
- Y' text new over eval old: max 10^0.168 (s1), 10^0.215 (s2): above the old factor by factor, admitted by the products
  (X1 ratio at most 10^-0.188 / 10^-0.320).
- P10x (Y half in the text's forms): s1 at x* 0.14 margin 0.368 without products, 0.586 with, share 1.0; min over x 0.348 /
  0.563. s2 at x* 0.12: 0.296 / 0.755; min over x 0.265 / 0.720. Positive without products: the Y half holds factor by
  factor in the text's forms at every face taken, at every level x.
- X1o_ in levelK.py is exactly the text's old X^u_1 (normalised by [k_2]^1/2), Ypt_o_ the text's old Y'^l at u_M, ypt_ the
  text's new Y'; so the Y' half of admissibility in products is tested in the text's forms (X1u bounds the text's X^L above).
- L6 s1 D_A J+U (_LU, SK_JNT=1 SK_ULO=0.11181, upsilon grid [0.11181, 7] with 0.11181 >= 9 - sqrt 79 = 0.1118056): -26.4984,
  +0.0022 on -26.5006 (= SCOPE-K's J +0.0014 + U +0.0008); s_* binds, closing 2.853 away; M2 leads C_P0 by 0.138; optimum unmoved;
  entries C_P0 20.185 (=), C_1 20.066 -> 20.065, M2 20.325 -> 20.323; ups at the sup 0.1215, share of points at the low end 0.878.
  16.6 min, 1052 MB.
- L4 D_A S_F / S_M (log10, S_F = v[23] - log10(8 sqrt 2)): s1 SF 14.273 -> 14.309, SM 14.385 -> 13.960 (first term X1Y1 14.350 ->
  13.858, X2Y2 13.279 -> 13.281), sum 14.634 -> 14.469; s2 SF 13.317 -> 13.316, SM 13.395 -> 12.752 (X1Y1 13.381 -> 12.689, X2Y2
  11.878), sum 13.659 -> 13.421. S_F now the larger part by 0.349 / 0.564. s1 at the evaluator's cap capv (7.50e-5, 2.25e-5) in both.
- targets L4 D_A (targets.py . _LA): (1, D_A) f/10 -21.144 rho/10 -20.772 (f stricter by 0.372; rho bound by eps);
  (2, D_A) f/10 -20.071 rho/10 -19.545 (by 0.526). Round 25: -21.297/-21.288, -20.305/-20.057.
14:13 chain 2 (bg bgihiwdr6): _LA L4 s1 D*, _LA L4 s2 D*, _LJ L6 s1 D_A (J alone).
- L4 s1 D* (_LA, mu 1e-06): -27.0235, +0.0095 on -27.0330 (= SCOPE-K's J figure at L4 s1 D*); s_* binds, closing 0.207 away
  (round 25: 0.119); optimum unmoved (x 0.65, th 0.75, split 0.95, sb 1e-3, s1 1.74e-4); k_rec leads C_1 by 0.297; entries C_P0 20.069 (=),
  C_1 20.114 -> 20.104, k_rec 20.411 -> 20.401. joint_over_text 0.847-0.980 (D* reaches lower). shsm X1 -0.367/-0.227/-0.104,
  Y1 -0.918/-0.706/-0.545, X2 -0.355/-0.038/-0.004; u 169-549; Y' text over old max 10^0.272. P10x at x* 0.401 / 0.507, min over x 0.399 / 0.505.
  targets f/10 -28.024 rho/10 -27.855. 28.6 min, peak RSS 1842 MB.
- L4 s1 D* S_F/S_M: SF 20.497 -> 20.488, SM 20.053 -> 19.531 (X1Y1 20.008 -> 19.358), sum 20.630 -> 20.533; closing 0.119 -> 0.207.
  = SCOPE-K's J run (-27.0235, +0.0095; its closing 0.117 away, mine 0.207 as P and X lower S_M).
- L4 s2 D* (_LA, mu 3e-06): -23.9093, +0.0065 on -23.9158; s_* binds, closing 0.362 away (0.239); optimum unmoved (x 0.8, th 0.8125,
  split 0.95, sb 1e-4, s1 4.92e-5 below cap 5.21e-5); k_rec leads C_1 by 0.348; C_P0 16.508 (=), C_1 16.579 -> 16.572, k_rec
  16.926 -> 16.919. SF 17.339 -> 17.333, SM 16.950 -> 16.122 (X1Y1 16.934 -> 16.003), sum 17.488 -> 17.359. joint_over_text
  0.893-0.980. shsm X1 -0.802/-0.358/-0.233, Y1 -0.904/-0.636/-0.556, X2 -0.353/-0.034/-0.004; u 102-464; Y' text over old 10^0.256.
  P10x at x* 0.387 / 0.659, min over x 0.375 / 0.654. targets f/10 -24.909 rho/10 -24.871. 29.8 min, 1843 MB.
  SCOPE-K did not run J at s2 D* (deduced upper ~0.010 on k_rec); measured k_rec -0.007.
- L6 s1 D_A J alone (_LJ): -26.49917, +0.0014 on -26.50056 (= SCOPE-K's J run -26.4992); M2 20.325 -> 20.324, C_1 20.066 -> 20.065;
  ups at the sup 1/7, share at the low end 0.941; s_* binds, closing 2.851; M2 leads C_P0 by 0.139. 15.9 min, 1052 MB.
  So J+U -26.49837 = J -26.49917 + U 0.0008: U on top of J +0.0008 (SCOPE-K's U alone on the base: +0.0008).
15:27 chain 3 (bg b4ril4ilf, JT 2700): _LU L6 s2 D_A, _LU L6 s1 D*. Chain 4 to follow: _LU L6 s2 D*.
- L6 s2 D_A J+U (_LU, mu 3e-05): -24.38174, +0.0046 on -24.38638; s_* binds, closing 2.174; M2 leads C_P0 by 0.242; optimum
  unmoved; C_P0 17.510 (=), C_1 17.485 -> 17.484, M2 17.757 -> 17.752. ups at the sup 0.11181 (the low end), share at the low
  end 0.840. 15.7 min, 1052 MB. SCOPE-K: U acts only at s1 D_A (ups interior 0.155 at s2 D_A), J here deduced ~0.0014; the gain
  0.0046 exceeds that, so U seems to act here too -> J alone at L6 s2 D_A (_LJ) added to chain 4 to split.
- L6 s1 D* J+U (_LU, mu 1e-06): -35.66981, +0.0089 on -35.67871 (= SCOPE-K's J run -35.6698: U adds nothing here); s_* binds,
  closing 5.259; M2 leads C_1 by 0.308; optimum unmoved; C_P0 27.145 (=), C_1 27.203 -> 27.193, M2 27.510 -> 27.501; ups at the
  sup 0.1822 (interior, as in the base), share at the low end 0.574. 29.8 min, 1842 MB.
16:12 chain 4 (bg bo9yea094, JT 2700): _LU L6 s2 D*, _LJ L6 s2 D_A (J alone).
- L6 s2 D* J+U (_LU, mu 3e-06): -30.95065, +0.0060 on -30.95669 (= SCOPE-K's J run -30.9507; U adds nothing); s_* binds, closing
  4.518; M2 leads C_1 by 0.359; optimum unmoved; C_P0 23.152 (=), C_1 23.219 -> 23.212, M2 23.577 -> 23.571; ups at the sup
  0.2143 (interior, as in the base), share at the low end 0.531. 31.0 min, 1842 MB.
- L6 s2 D_A J alone (_LJ): -24.38553, +0.0008 on -24.38638 (SCOPE-K deduced ~0.0014 "the same to the third decimal" as s1);
  M2 17.757 -> 17.756; ups at the sup 0.1549 (as the base), share at the low end 0.939. 13.1 min, 1052 MB.
  So J+U -24.38174: U on top of J +0.0038 at s2 D_A, where SCOPE-K deduced U cannot act (ups interior 0.155 at the sup in the
  base). With U the sup's ups is 0.11181, the new low end. Finding for item 4.
16:57 all chains done; no job of mine running.
17:05 final: P-GRD26.md md5 f180055a317339a37035d78d6727011b, 693 lines (chapter text 1-301, Placement 303, Comparison 364,
  Crosswalk rows 678); built by draft/build.py from sec.src, place.src, items12.src, item3.src (item3a + item3b), item4.src.
  HEAD 3e5a422e (adds notes/reports/RIG-LIE2.md only); fresh tree merged: chapter 11,713 lines, md5 7a84b9cb73e53ce7f10fe3b8bb73e1aa,
  pointer 87:11411, section 87:11413-11713; lint 62 files 5,496 labels 0 hits; assemble --check 0; in-memory [] 0; max resolved
  121 (paper), 120 (section), pointer 95. Copied once to proofs/P-GRD26.md (md5 identical).
