# R-WP-L4 notes
- 2026-12-12 06:41 UTC start. Brief read. Work in S/rwpl4 only.
- 06:50 patch -p0 of both diffs onto fresh copies of S/wpdp files (rwpl4/ptest/wpdp): wpd.py 0f8a467e, worker.sh bf878311 (match §8);
  code/ identical to S/wpdp/code. wpd5/ref holds only finalpts.json (S/wpdp/ref has more) -- "ref unchanged" is loose (n).
- selftest patched: 62/62, 6.6 CPU-s, 79 MB; v1 selftest 34/34; first 34 lines identical; v1 = st_fixorig.
- p1A (read only) at 06:44: L00 12 chunks; gphi el_1_1 batch 81/162 (115 CPU-s per 8-cell batch).
- Code reading so far: next_letters returns None once DONE.json exists (no re-refine). verify: pending l4 not counted as
  problem; cf 'not written' not counted (missing) -> finish packs partial L4/CF silently after DONE (finding).
- claims l4_Lnn/cNNNNN and cf/el_I_J released by resume's find (depth 2). worker.sh removes claim after each CF slice.
- cplmod _engine_check only code/ entries: patched wpd.py does not trip it.
- 06:55 (findings since 06:50, from checkpoints and JSONs, no new jobs):
  * s2batch bitwise claim reproduces on tB2f vs tB2f12b cell 0 (Gmax_k k=0..4 equal) but stage 2 saw 1 cell in both: same flaw as R-PHI-F m2.
  * tB2 el (2,1) cell 0: fast Gmax_k 1.4-2.8 % BELOW adopted (k=0..4). §10.5 "always larger, to 2.2e-8" false off vcf thin cells. Both bounds.
  * vcf k0 margin +1.08e-9 is absolute (relative 1.33e-7). Neg controls at xi[2] valid.
  * wppsens.json verified: x10 grq +0.0055 (2,D_A), +0.0014 (1,D_A); x100 0.061; x1000 0.653; K, Kp unmoved. FLOAT dump letters.
  * install: when='done' -> nothing differs until DONE.json; safer to install after p1A's workers exit, after cplmod addq.
- 07:26 checks done since 06:55:
  * v1 equivalence (eq/): mock prov run 4x4x4 under v1 and patched, one worker loop to DONE: same 12 jobs, 337 arrays
    bitwise equal, DONE.json equal; verify/progress output identical; on a copy of wpd/pilot/tB2: next 0/1, verify,
    progress identical. Only config engine['wpd.py'] differs (expected).
  * enable --l4 0 after DONE on a copy (eq/pe): next hands L4 jobs; with 8 of 9 pending verify says "0 problems", rc 0
    (finish would pack partial) -- demonstrated. Driven to DONE: L4 0 1..7, L4 1 0, DONE; verify 9 complete.
  * mutants (logs/mutants.log, 84.5 CPU-s): 13 mutants, 10 killed; survivors: SAFE4=1.0, L4=L4x (mock L4x=40*L3 so
    max is vacuous), real_level without out[bad]=inf (cmd_l4's isfinite->inf catches it: equivalent at the record).
  * f5_4.json values == stored s1 c00234 raw letters bitwise (22 keys x 4 cells); letters6 md5 unchanged since 01:50.
  * fast vs adopted at tB2 el (2,1) cell 0 (same cells_md5): fast below by 1.45-2.83 % (Gmax, GJ), 1.45-4.11 % (Gw).
  * costs: 50-107 and 43-88 reproduce from the two models; central slope 70 is BELOW the 12-cell job's lower bound 72
    (which ran under p1A load). CF 34 / 276 CPU-h, x8, x4.3, 39-61 h reproduce.
  * interpolation at x17.2: (1,D_A) 0.256 %, (2,D_A) 0.99 % (report: 0.25 %, 0.95 %); at x19.8: 0.30 %, 1.15 %.
  * env: phic_fast reads PHIC_ADY/IRHO/STACKQ/DEEP/S2ROWS, prodbg PRODBG_MUTANT; CF record names none.
  * weights: no read of z, z-under in letters6/diff/phic_fast (phic's z are G^Phi's own mu-weights).
  * code_fix/wpdp/wpd.py 5da26142 (fixes 1-4 + 3 selftest checks); selftest not yet run (full5_kept job running).
- 07:56 since 07:26:
  * fixed selftest 65/65 (8.6 CPU-s, 79 MB), 62 original lines identical; code_fix/wpdp/wpd.py now c0bb1c5a (docstring
    edit after 5da26142); wpd.py.diff 5d55571a (patch -p0 on fresh copy -> c0bb1c5a), incremental 8aae52f7.
  * val6lie, val6dense equal to WP-L4's JSONs; vcf P1 --xi 2 --phic fast PASS, bitwise equal at x=-0.125 (853 MB).
  * full5_kept (letters6 + letters.py) timed out at 1800 s wall (load); full5_kept6 (letters6 only) started 07:51:17.
  * p1A chunks: 564-680 CPU-s at 32 cells (17.6-21.3 /cell, 17 chunks); gphi batches 80-183 CPU-s (median 84).
  * M1 wording: K3 summary carrying no partial tag is right (K3 does not use Lambda_4) -- sentence rephrased.
  * fixed copy regenerated: WP-L4.fixed.md 35be0373 (15 replacements + section 9).
- 07:58 coordinator note: coupling module now WP-Z's S/wpz/run/code (cplmod 2d86d7dd, cpl a0a5a88b, seedr b97e2e71),
  under R-WP-Z. Install sequence now uses D and CPLMD5 variables (md5 check of $D/cplmod.py first). Read its
  _engine_check: same as 2367c21d (code/ entries only). Order does not depend on the module. Fixed copy regenerated
  dd5cccb1. assemble.py written (fills review placeholders).
- 08:18 full5_kept6: 2 cells, 22 keys, 0 differ, 300.0 CPU-s, 78 MB (1449 s wall). Review assembled by tools/assemble.py
  to S/reader/reviews/R-WP-L4.md. Hand-back next.
