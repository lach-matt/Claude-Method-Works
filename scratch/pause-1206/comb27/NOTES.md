# COMB27 notes (rounds 26/27 levers + DZ-FIX2's per-point proved inputs, level four all four cases; level six for the record)

Repo HEAD 142bb5f6 (branch ccr-af9edcf6-9a60sz). S/pgrd27, S/dzfix, S/scopel read only. Nothing in the repository edited.

## Build (2026-12-06)
- levelM_ref.py = byte copy of S/pgrd27/levelM.py (53d00325).
- dzpatch.py = byte copy of S/dzfix/dzpatch.py (80bdeab0); encl_s1.npz / encl_s2.npz byte copies (8d96b812 / 597f3ac6).
- Module check: my copy applied to S/scopel/levelL.py with ENCL_DIR = S/dzfix gives f50425ca = S/dzfix/levelL_dz.py
  byte for byte (output deleted after the check).
- `python3 dzpatch.py levelM_ref.py levelM_dz.py` (ENCL_DIR = comb27): every one of the eleven anchors occurs exactly
  once in levelM; no hunk needed porting. levelM_dz.py md5 38c26247.
- The 70 changed lines (diff levelM_ref -> levelM_dz) equal those of levelL_ref -> levelL_dz byte for byte once the
  embedded ENCL_DIR path is masked (dL.txt / dM.txt).
- Use counts in levelM_dz equal levelL_dz's: DZ1 22, DZ2 16, zfr 14, ZT 7, ex['DT'] 4, DZ1C 3; kB 10 against 8 (the two
  new uses are in round 27's P27 hunk, CPp_*kB and the V/Z kinds: a derived quantity, formed per point already).
  Round 27's hunks add no direct use of DZ1, ZT, DZ2, zfr or ex['DT'].
- runC.sh = pgrd27/runM.sh with G = comb27 and the program from C27_PY (default levelM_dz.py); settings unchanged.
- chainC.sh: one job at a time, waits for > 4000 MB available, budget 5700 s per chain, autogroup/oom prefix.
- 02:00 first check chain (pid 27293) failed at once: ceq.py (imported by the program from the working directory) had not
  been copied. Killed by exact PIDs (27297 27296 27293, then 27436 27433 27432 27431); logs moved to failed/.
  ceq.py copied from pgrd27 (identical to dzfix's). Relaunched.

## Check 1 (computed): levelM_dz, DZ_PATCH empty, round 27's _MA env, s1 D_A, mu 1e-5 -> _C1 (02:02:47-02:06:18, 1,054 MB)
- cmp27.py against S/pgrd27/levelV_s1_4_-2.0_vq_dDK_MA.json: 5,704 common leaves, 0 differ (exact equality), 0 only in
  the reference, 5 only in the new record, all diagnostic (dzfix/DZ1, DZ1_rec, ZT, dom, encl).
- f/10 -21.04387, rho/10 -20.89417 (f -20.0439 as log10 of the bound), choice th 0.6875 t1 0.005613 t2 0.03 r 0.001
  sb 3e-4 mu 1e-5 split 0.99 x 0.2: identical. PASS.

## Check 2 (computed): levelM_dz, every round-26/27 switch off, ZSC, DZ_PATCH=dz1pt,ztpt,dz2,zfrmax, s1 D_A -> _C2 (02:06-02:09)
- Against S/dzfix/levelV_s1_4_-2.0_vq_dDK_ZSC_PT.json (DZ-FIX2's PT, levelJ_dz2): rule, rule_th and levels identical
  (0 differing, 0 one-sided). f/10 -20.75729, rho/10 -20.38458, choice identical (th 0.6875 t1 0.001871 t2 0.01 r 0.001
  sb 1e-4 split 0.99 x 0.14), s_* binds, closing 0.013. PASS.
- Of 5,035 common leaves 5 differ: dzfix/encl (the path of the enclosure file: comb27's byte copy) and four n18
  diagnostics at the last bit (ent_over_k_*, max rel 1.4e-15). 123 leaves only in the new record: sh/4/stat/sk/p10x (116,
  P-GRD26's diagnostic block) and sl/env (7), both levelL/levelM record keys that levelJ does not write.
- Why zfrmax here: (1, D_A) has no DZ-FIX2 record with dz1pt,ztpt,dz2,zfr; ZSC_PT is the record the brief's figure
  (f/10 -20.75729) belongs to. The zfr branch is checked separately on (1, D*) against ZSC_PTG (_C2G).
- Extra check (computed): the same with DZ_PATCH=dz1pt,ztpt,dz2,zfr on s1 D* (mu 1e-6) -> _C2G (02:09-02:14, 1,846 MB),
  against S/dzfix/levelV_s1_4_-1.1_vq_dDK_ZSC_PTG.json: 5,035 common leaves, only dzfix/encl (the path) differs; rule
  identical, f/10 -27.73046, rho/10 -27.56183. PASS. Runs now take 3-5 minutes (the machine is lighter than in round 27).

## Main runs
- chain 2 (L4, 8 runs): _XSC (ZSC + every lever + PTG) and _XSY (ZSY + every lever + PTG), all four cases. envs.txt.
- chain 3 (queued behind chain 2's pid): level six _XLU (round 27's _LUA env + PTG) x4, then the factorial cells
  _LSC (levers alone, ZSC) x4, _PSC (patch alone with zfr, ZSC, D_A) x2, _PSY (patch alone, ZSY) x4.
- chain 3 relaunched (pid 30085) with a wait of at most 900 s and BUDGET 4800 s, so the whole background command stays under 100 minutes; the first queued copy (30036) killed by exact PID before it started anything.

## chain 2 results (computed; 02:14-02:46; 3-5 min per run, peak 1,055 MB D_A / 1,846 MB D*)
| case | XSC f/10 rho/10 | XSY f/10 rho/10 | choice (both) |
| (1, D_A) | -20.61750 / -20.46780 | -20.61765 / -20.46795 | th 0.6875 t1 0.005613 t2 0.03 r 0.001 sb 3e-4 split 0.99 x 0.2 |
| (2, D_A) | -19.52882 / -19.40808 | identical (record differs only in two env leaves) | th 0.75 t1 0.001871 t2 0.01 sb 1e-4 split 0.99 x 0.25 |
| (1, D*)  | -27.69710 / -27.52847 | identical | th 0.75 t1 0.004297 t2 0.1 sb 1e-3 split 0.95 x 0.65 |
| (2, D*)  | -24.69334 / -24.69048 | identical | th 0.875 t1 0.001289 t2 0.03 sb 1e-4 split 0.9 x 0.45 |
- ZSC is the better configuration in (1, D_A) by 1.5e-4 decade (f and rho); elsewhere the two are identical.
- D_A: the closing binds, s_* 0.011 / 0.009 away (k_rec leads s_* by 0.105 / 0.145 over C_P0); rho 0.150 / 0.121 above f.
- D*: s_* binds through k_rec (0.283 / 0.336 over C_1); the closing 0.716 / 1.000 away; at (2, D*) rho is 0.0029 above f.
- (1, D_A): rho falls 0.083 against DZ-FIX2's PT (-20.38458): the levers' choice (t2 0.01 -> 0.03, s_1 7.5e-5 -> 1.16e-4,
  x 0.14 -> 0.2) raises the rho route's c_v term (log10 cr*cvr 1.379 -> 1.602), so rho - f falls 0.373 -> 0.150. The rule
  maximises min(f, rho) = f.

## chain 3 results (computed; 02:46-03:3x)
- Level six _XLU (round 27's _LUA env + PTG), f/10 / rho/10, against _LUA:
  (1, D_A) -26.79381 / -25.78890 (+0.68063 / +0.02492); (2, D_A) -25.02685 / -24.43105 (+0.34884 / +0.04105);
  (1, D*) -36.13855 / -31.05282 (+0.49206 / -0.64809; choice moved t2 0.03 -> 0.1, x 0.4 -> 0.95);
  (2, D*) -31.61087 / -28.56834 (+0.32357 / +0.03164). s_* binds through M^(2) in all four (lead 0.174 / 0.214 over C_P0,
  0.288 / 0.344 over C_1); the closing 2.899 / 2.183 / 4.944 / 4.598 away. Peak 1,055 MB (D_A) / 1,846 MB (D*).
- _LSC (levers alone, ZSC): equal to round 27's _MA (ZSY) to <= 7e-5 at (1, D_A) and to every printed digit elsewhere.
- _PSC (patch alone with zfr, ZSC, D_A): (1, D_A) -20.75729 / -20.38542 (s_b re-chosen 1e-4 -> 3e-4; f equal to PT's),
  (2, D_A) -19.94371 / -19.91031.
- _PSY (patch alone, ZSY): (1, D_A) -20.90455 / -20.89596, (2, D_A) -20.11615 / -19.77875; D* pending at the time of writing.
- why27.py: the 2 x 2 at the optimum and at every theta row where all four cells share one choice. D*: at a fixed choice
  f moves exactly as -log10 k_rec (s_* binds through k_rec); interaction +0.0015 (1, D*) and +0.003 (2, D*). D_A: the
  closing binds, f moves with -log10(S_F + S_M) up to a lever-only offset (0.016 / 0.005); the interaction (+0.023 /
  -0.024 in f) sits in S_F (+0.047 / -0.036), S_M adds (-0.002 / -0.004). At (1, D_A)'s theta = 1 row (one choice, s_*
  binding) the interaction is +0.0016 and S_F's +0.006.
- chain R (chainR.sh, a fifth field PRE with runC.sh's restricted grids; queued behind chain 3): _B0 (base, levelM_dz,
  every switch off, DZ_PATCH empty, full grid, s1 D_A: should reproduce pgrd25's ZSC) and the base / patch alone at the
  combined optimum's (theta, t2, s_b, split): _BF / _PF at s1 D_A (0.6875, 0.03, 3e-4, 0.99) and s2 D_A (0.75, 0.01,
  1e-4, 0.99), s_1 and x re-chosen. With the levers alone (_LSC, whose rows at these theta carry the same t2, s_b and
  split) and _XSC, a 2 x 2 at one (theta, t2, s_b, split) in D_A.
- chain 3 finished 03:38:40. _PSY in D* equals DZ-FIX2's PTG to every printed digit, so the ZSY 2 x 2 in D* equals the
  ZSC one (+0.00152 / +0.00350 in f).
- chain R (03:38:45-03:52:08, BUDGET 2400, all rc 0, peak 1,055 MB):
  - _B0 reproduces the pins' record S/pgrd25/levelV_s1_4_-2.0_vq_dDK_ZSC.json: rule, rule_th and levels identical; 20 of
    4,963 common leaves differ (patt, sd, u1n diagnostics, <= 5.2e-14 relative), 128 only in the new record.
  - why27f.py (the D_A 2 x 2 at one (theta, theta2, s_b, split), s_1 and x re-chosen): f moves exactly as
    -log10(S_F + S_M) in every cell. (1, D_A): patch +0.43048, levers +0.19189, both +0.61819, interaction -0.00418
    (S_F +0.008, S_M -0.005); x 0.12 / 0.14 / 0.2 / 0.2. So seed 1's +0.023 at the optima is the choice's (re-choosing
    theta2 is worth 0.075 to the base and 0.048 to the patch alone). (2, D_A): +0.22944 / +0.45011 / +0.65339,
    interaction -0.02616 (S_F -0.038, S_M -0.006); x 0.09 / 0.09 / 0.3 / 0.25: an overlap in S_F remains.
- Report: S/reader/reports/COMB27.md. Every job of mine has ended; no process of mine is running.
