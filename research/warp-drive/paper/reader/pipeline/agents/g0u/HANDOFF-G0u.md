# Handoff for G0u (the evaluator of P-GRD19 on top of G0t); started 2026-11-28 ~23:30

SP = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad. Work in SP/g0u.
Report to SP/reader/reports/G0u.md, copy in SP/g0u/, in G0t.md's form. Rules: nice 19, at most two jobs, no background
command past ~100 min, kill only by exact PID (bsolv jobs at nice 5 are not ours), no repo edits, nothing under method/,
drive/, extracted/, recovered/. Records are written by each job at its end (levelV_*.json; runs.done gets one line per job).

## Built
- `patchU.py` builds `levelU_tail.py` from g0t/levelT_tail.py; `levelU.py` = g0l/levelZ_head.py + g0t/levelT_mid.py +
  levelU_tail.py (ast-checked). ceq.py copied. Rebuild: `cd g0u; python3 patchU.py && cat ../g0l/levelZ_head.py
  ../g0t/levelT_mid.py levelU_tail.py > levelU.tmp && python3 -c "import ast;ast.parse(open('levelU.tmp').read())" && mv levelU.tmp levelU.py`
- Switches (all G0t's kept): G0U_A / G0U_B (routes; parts G0U_A1, A0, B1, B0), G0U_W1 / G0U_W0 ('reb' or a factor times
  G0t's weights), G0U_U1RF (u_1 bracket with index r, default 1), G0U_GEN (general path), prices G0U_SFS, G0U_KAP1/KAP0.
  Face-weight (h_0) searches keep G0t's targets in every run (so the check is exact); the new constants are extras there.
- Runner `runU.sh SEED N U* VARIANT [MU [DG]]`, scheduler `schedU.sh QUEUE` (two at a time). Variants: main chk chkg half rt2
  off offn A B A1 A0 B1 B0 c1k c1e c1kc1e cp0 allh sf c1ksf kapm kapx dg chkdg halfdg rt2dg dgo.

## State
- 23:45 smoke: jobs0.txt (chkg and main at L6 s1 D_A, mu 1e-5).
- 23:47 smoke done (kept in smoke/): chkg (routes off, G0t weights, general path) reproduces G0t exactly at L6 s1 D_A mu 1e-5
  (-28.319, entries 19.599 19.821 20.092); main at that mu -28.203 (+0.116).
- 23:49 started (one background command) jobsA.txt (main and chk, full mu grid, 16 jobs) then jobsB.txt (half full grid; chkg at
  G0t's optimum mu). Logs schedA.out, schedB.out; runs.done has one line per finished job.
- 00:00 L6 main done (computed): -28.203 / -26.186 / -36.972 / -32.735 (+0.116 / +0.123 / +0.085 / +0.088 on G0t), G0t's
  (mu, pair, x) at every case; entry M^(2) still leads, over C_1 by 0.285 / 0.275 / 0.382 / 0.367. C_P0 sup falls 0.04-0.06.
- 00:06 L4 main done (computed): -21.372 / -20.339 / -28.293 / -25.457 (+0.115 / +0.108 / +0.085 / +0.086), G0t's (mu, x).
- 00:11 launched jobsC1.txt (off, A, B, offn on 3-mu grids around the main optimum; made by mk3.py), waiting for jobsB to end.
  Next: jobsE (dg: chkdg, halfdg, rt2dg, dgo at G0t's optimum via `mkU.py _t ../g0t ...`, dg at the main optimum via
  `mkU.py _u . dg`), then prices D1 (c1k c1e c1kc1e cp0), D2 (allh kapm kapx; sf c1ksf at L4), then C2 (A1 A0 B1 B0).
- 00:30 CHECK PASSED (computed): chk (routes off, G0t weights) reproduces G0t exactly, all 8 cases, every rule key.
- 00:50 queue B done: half (containment) L6 -28.196 / -26.178 / -36.980 / -32.735 (+0.123 / +0.130 / +0.077 / +0.089), L4
  -21.369 / -20.337 / -28.300 / -25.457 (+0.118 / +0.111 / +0.079 / +0.085): no worse than G0t anywhere; better than reb in D_A.
  chkg (general path) = G0t. jobsC1 running (schedC1.out); jobsE (40 dg jobs incl. Art2dg) queued behind it (schedE.out).
  Then: jobsD1.txt, jobsD2.txt, jobsC2.txt (made), each its own background command.
- Main (reb) what binds (computed): L6 entry M^(2) leads s_*'s weighted sup over C_1 by 0.285/0.275/0.382/0.367, C_P0 0.429/
  0.614/0.480/0.776 below it; closing 3.28/2.65/4.91/4.43 away. L4 k_rec leads by 0.152 (next C_P0) / 0.264 (C_1) / 0.286 (C_P0)
  / 0.361 (C_1); s_* binds s1 D_A (closing 0.02), closing binds s2 D_A (s_* 0.31), s_* s1 D* (0.35), closing s2 D* (0.00).
- half: pointwise C_P0 rises by up to +0.001 dec at s1 D* (both levels) though every sup falls: the per-face choice of the
  face form by the face maximum (caveat). Sup falls of C_1 (c1U.py _u _uchk): one word 0.142/0.135/0.098/0.113 at L6 (= writer's
  rebalanced figures), Gamma 0.111/0.105/0.085/0.087, W_2 0.072/0.061/0.073/0.052.
- 01:15 'off' (routes off, reb weights, u_1 bracket with index r) reproduces G0t's u1r variant exactly (L6 -28.298/-26.285/
  -37.056/-32.817; L4 -21.467/-20.429/..): the u_0 rule adds nothing; main - off = the routes' own gain at rebalanced weights.
- 01:30 route A alone (reb) L6 +0.096/+0.099/+0.076/+0.081, L4 +0.095/+0.083/+0.076/+0.079; route B alone L6 +0.041/+0.048/
  +0.010/+0.013 (computed). Over 'off': A +0.075 everywhere (2^-1/4), B +0.006..+0.024, additive to 0.001.
- 01:34 launched the D1 waiter (prices c1k c1e c1kc1e cp0 after jobsE; schedD1.out). Still to launch: D2, then C2.
- 01:45 C1 done. offn (routes off, reb, u_1 bracket as G0t) = G0t exactly (all 8): the u_0 rule = G0t's in effect. jobsE
  running (started 01:42). jobsC2.txt cut to A1, B1 (first-order parts; zeroth-order part deduced as A - A1, B - B1).
- 02:00 dgo vs chkdg (op point, same point both, computed; full table in dg_main_vs_chk.txt): L6 C_1^(u,a)(GammaB) falls 0.116/
  0.122/0.085/0.088 = the entry's fall; one word 0.131/0.135/0.096/0.113; Gamma 0.101/0.105/0.085/0.087; W_2 0.063/0.061/0.072/
  0.052; C_P0 0.051/0.043/0.063/0.074. upsilon at op moves 1/7 -> 0.155/0.168 in D_A (off the bound), 0.182 -> 0.252 s2 D*.
- 02:15 E nearly done (dg_main_vs_chk.txt, dg_rt2_vs_chk.txt, dg_half_vs_chk.txt written by dgU.py). rt2 reproduces the
  writer's sup falls (0.105/0.099/0.084/0.082 L6). D1 waiter running (after E); D2 waiter launched (after D1, schedD2.out).
  C2 (A1, B1) still to launch after D2.
- 02:30 report parts written: G0u_head.md (@IMPL@ <- G0u_impl.md), G0u_body1.md (checks, §0, §1), G0u_body2.md (§2, §3),
  G0u_tail.md (§6 caveats). To write: G0u_prices.md (§4, from prU.py), G0u_item6.md (§5, item5U.py), files (§7); then assemble.
- 02:30 prices c1k (C_1^(u,a)(GammaB)/2) on the main: L6 +0.284/+0.275/+0.289/+0.289; L4 +0.157 (at mu 1e-5 = the 3-grid's END:
  rerun wider in a queue H) /+0.220/+0.286/+0.283. Item 6 and files parts written (G0u_item6.md, G0u_files.md).
- 03:05 D1 done (computed): L6 c1k +0.284/+0.275/+0.289/+0.289, c1e +0.006/+0.008/+0.003/+0.004, c1kc1e +0.295/+0.300/+0.294/
  +0.296, cp0 0; L4 c1k +0.157*/+0.220/+0.286/+0.283, c1e +0.004/+0.008/+0.003/+0.004, c1kc1e +0.159*/+0.237/+0.286/+0.290, cp0 0
  (* at mu 1e-5, the 3-grid's end: rerun on 1e-4..3e-6 in jobsH). D2 running (started 03:04); C2 waiter launched behind D2.
- 03:30 kapm (per-leaf, median ratio) L6 +0.150/+0.147/+0.206/+0.203, L4 +0.133*/+0.125/+0.206/+0.196; kapx (largest ratio)
  L6 +0.456/+0.519/+0.402/+0.569, L4 +0.422*/+0.452/+0.402/+0.541 (* mu 1e-5 at the grid end). jobsH.txt (c1k c1kc1e kapm kapx at
  L4 s1 D_A on 1e-4..3e-6) queued behind C2; the 3-value records copied to grid3/.
- 03:52 D2 done (computed). L4: allh +0.283*/+0.248/+0.301/+0.290; sf (S_F/2) +0.201*/+0.248/+0.000/+0.003; c1ksf +0.361*/+0.436/
  +0.286/+0.297; L6 allh = c1kc1e. (* L4 s1 D_A at mu 1e-5, the grid end: allh sf c1ksf appended to jobsH.txt.) C2 running.
  G0u_prices.md has the L6 table; @ALLH6@, @L4ROWS@, @L4TEXT@ placeholders to fill after jobsH.
- 04:17 C2 done: A1 = A, B1 = B to 0.001 (zeroth-order parts worth 0.000-0.001); body1 updated. jobsH running (schedH.out).
  After H: fill G0u_prices.md's @L4ROWS@ and @L4TEXT@ (L4 rows from prU.py with the H reruns for s1 D_A), run assemble.py.

## FINAL (04:35)
- All queues done (0, A, B, C1, E, D1, D2, C2, H); no job of mine is running. Report assembled by assemble.py:
  SP/reader/reports/G0u.md, copy SP/g0u/G0u.md. Parts: G0u_head/impl/body1/body2/prices/item6/tail/files.md.
