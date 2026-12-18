# pipeline/: the code and small records of the proved evaluation for case (1, D_A)

Staged by PRESERVE on 2026-12-13 between 04:43 and 05:01 UTC from the session's scratchpad, on the author's standing
instruction that files are moved into the repository so that they can be used for verification, not deleted. The
scratchpad is lost when the container is reclaimed, and another session cannot see it.

Below, S is the scratchpad,
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad.
Every file here was copied with cp -p from the source named for its directory, never moved, and its md5 checked equal
to the source's after the copy. MD5SUMS beside this file lists every file of the tree (relative paths, this file
included, MD5SUMS itself not); check it with `md5sum -c MD5SUMS` from this directory.

## What the tree is

The jets pass on the assembled production case of (1, D_A) (store S/wpdp/runs/p1A, running since 2026-12-12 04:41 UTC,
patched at 18:28 UTC) and everything the post-passes, the provider and the aggregate H need after it: the frozen modules
installed or to be installed on p1A, the provider, the builders of WPF, WPP, WPE, WPE-K and WPH with their readers'
fixes, the production ĝ reader, the production configuration and the reference rerun's configuration. The run order is
in notes/reports/WP-GF.md §7 ("After DONE.json"), which supersedes the orders in R-WP-L4 §9 and the frozen modules'
READMEs where they differ.

The repository already holds rule/ (the rule's C++ build) and solver/ (the reference solver). Neither is duplicated
here; see "The two builds" below.

## The components

Files and bytes are of this tree. "Own list" is the component's own md5 list and how many of its entries verify here.

| dir | files | bytes | own list | version in force |
|---|---|---|---|---|
| wpd/ | 87 | 1,625,036 | orig_md5.txt 14/14 | wpd.py 15288c29 (installed 2026-12-12 18:28) |
| gf/wpgf/ | 85 | 462,044 | WP-GF App. A 7/7 | gffix 1e5294a6, patch 15288c29 and 042da6c7 |
| gf/rwpgf_code_fix/ | 6 | 91,947 | code_fix.md5 5/5 | supersede.py fea0d29d, rollback.sh 51d0a502 |
| l4/wpl4_patch/ | 6 | 176,554 | MD5SUMS 10/11 | letters6 82e9bb8c, phic_fast 1871c3b7 |
| l4/rwpl4_code_fix/ | 7 | 330,231 | R-WP-L4 table 3/3 | worker.sh bf878311 (base c0bb1c5a) |
| cplmod/ | 36 | 413,760 | PIN 19/21 (2 npz) | cplmod.py 2d86d7dd |
| cpf2/ | 75 | 641,162 | code.md5 72/74 (2 npz) | cpfmod2.py c097ac5a |
| cpf/ | 70 | 570,435 | code.md5 66/68 (2 npz) | cpfmod.py 58dc59e4 (fallback) |
| axmod/ | 9 | 85,567 | code.md5 7/7 | axmod.py f99b6236 |
| prov/ | 276 | 2,517,549 | code.md5 217/217 | storeprov 81e6e73f, hbind 318d04ce |
| wpf/code_fix/ | 109 | 935,459 | R-WPF 4/4 | wpfrun d803d977, wpfnodes f8cf1ad1 |
| wpf/builder/ | 247 | 2,585,582 | WPF §7 68/68 (16 npz) | builder's tree, records |
| wpp/code_fix/ | 14 | 213,999 | R-WPP 1/1 | wpp.py 616559af |
| wpp/builder/ | 106 | 1,838,519 | WPP §7 71/73 (8 npz) | builder's tree, records |
| wpe/code_fix/ | 8 | 28,979 | none | ratetest.py a36621f0 |
| wpe/builder/ | 157 | 1,975,126 | WPE §9 84/84 (24 npz) | builder's tree, records |
| wpek/ | 144 | 1,474,427 | MD5SUMS 143/197 (54 npz) | WPE-K as built (no fix needed) |
| wph/ | 94 | 2,495,623 | WPH §7 34/36 | validate.py 82199198, h.py f9c4165b |
| prodbg/rphig_code_fix/ | 65 | 522,395 | R-PHI-G 1/1 | prodbg.py 0cb8e30e, myghat.py 66d0db45 |
| prod-cfg/ | 117 | 443,077 | none here | s1A.cfg 19fcb095 (digest e725aa99…) |
| ref-cfg/ | 7 | 32,890 | none | s1C.cfg, solver/ at 9d0b8ae8 |

In all 1,725 files and 19,460,361 bytes, with this README and MD5SUMS beside them.

Every "(n npz)" entry is a .npz left out under the rule of this tree (no .npz stores). For cplmod/, cpf2/ and cpf/ the
two entries are G0's float interpolants appC_R528_264_40_48.npz (078cdcab) and appC2_R528_264_40_48.npz (793bdecf),
which the repository tracks at notes/parked/dn/ at the same md5s, as it does code/g0/jets.py (bd4c1e8a) and
code/g0/sources.py (44b8cb1b). To run any of those modules, copy the two from notes/parked/dn/ into its code/g0/.

### wpd/: the jets pass as p1A runs it

Source S/wpdp, without runs/ (the live store) and without code/g0/*.npz. Report notes/reports/WP-D.md (fixed copy by
R-WP-D) for the pass, §7 for the launcher and §9 for the files; notes/reports/WP-GF.md for the patch now running.

- wpd.py 15288c29: WP-GF's patch (gf/wpgf/patch/wpd_v1_gf.py, six hooks over v1), installed by rename on 2026-12-12 at
  18:28 UTC with nothing running (STATUS.md; R-WP-GF). It loads gf/gffix.py (1e5294a6) and gf/gphi_gf.py (f8d9d1b1)
  beside itself and refuses any other md5.
- wpd.py.v1 1477e3e6: R-WP-D's fixed wpd.py (byte-identical to S/rwpd/code_fix/wpd.py), kept beside the patched file as
  the rollback and the base of both patches. The cpf modules accept it; WP-CPF2's frozen fb70b41c accepts only it and
  c0bb1c5a.
- run/wpd_run.sh 5ddaf2fa and run/worker.sh dfb8bd63: R-WP-D's fixed launcher and worker (WP-D's own de7900bb and
  9320b86c are superseded). switch.sh is the script that handed the cores from the reference to the pass at column 19.
- code/: the engine (code/eng/: che 1ceccc22, tmk 2e5430af, ball 379625b6, cells 981202bf, bjet b574e018, cells3
  efc7b11c, letters acf54306, tm fce63af4, k3b e1793a79), prodbg.py 0cb8e30e (R-PHI-G), phic.py 22124672 (R-PHI-C),
  elements.py 3540b16c, elemfile.py 6150d0c5. All match gf/wpgf/orig_md5.txt, whose wpd.py line is wpd.py.v1 here.
  The engine is kept inside wpd/ rather than in a pipeline/eng/ of its own, because wpd.py loads it by relative path.
- ref/: WP-D's cost model and RIG-LIE2's points; ref/tB2/ is PHI-G's complete small case (layout 1A, three segments,
  under 1.1 MB) that WP-D §4.2 validates on. ref/cm/k3n_*.npz are symlinks into S/rig4l2 and were not followed.
- logs/: init.log (the case bound by digest e725aa99…, 2,880 level-0 cells in 96 chunks), selftest.log, switch.log.

### gf/: WP-GF's fix of the blend residue

gf/wpgf/ is from S/wpgf: fix/gf/ (gffix.py 1e5294a6 and gphi_gf.py f8d9d1b1, the two installed in wpd/gf/;
supersede.py 7498f6b1, superseded by R-WP-GF's fea0d29d; make_patch.py 361b4e4d; selftest_gf.py 229a32e4, 39 checks),
patch/ (wpd_v1_gf.py 15288c29, now wpd/wpd.py; wpd_l4_gf.py 042da6c7, to be installed after DONE.json; their diffs
e05cb1fa and 65ed7ed7), tests/, diag/ (without d5_residue.npz), NOTES.md, orig_md5.txt and run.sh. Left out: fix/code/
and fix/wpd.py (byte-identical to wpd/code/ and wpd/wpd.py.v1), orig/, ptree/, ptree_l4/ and srun/ (test trees and
scratch runs). gf/rwpgf_code_fix/ is S/rwpgf/code_fix without code/ (identical to wpd/code/): supersede.py fea0d29d,
which moved the 20 superseded chunks on 2026-12-12, rollback.sh 51d0a502, supersede.py.diff fb658c7b, and a copy of
wpd.py v1 so that code_fix.md5 verifies. Reports: notes/reports/WP-GF.md (fixed copy), notes/reviews/R-WP-GF.md.

### l4/: Λ₄, Λ^R₄ and 𝒞_f, to be installed after DONE.json

The install of WP-GF §7 step 4 puts in S/wpdp: wpd.py 042da6c7 (gf/wpgf/patch/wpd_l4_gf.py, which is R-WP-L4's
c0bb1c5a with WP-GF's hooks), run/worker.sh bf878311 (WP-L4's worker.sh.diff df0ff655 applied to dfb8bd63, as
l4/rwpl4_code_fix/wpdp/run/worker.sh holds it), and l4/letters6.py 82e9bb8c and l4/phic_fast.py 1871c3b7
(byte-identical to S/rphif/code_fix/phic.py, R-PHI-F's fixed phic). l4/wpl4_patch/ is S/wpl4/patch without its three
earlier rounds (old_v1/, old_wpd3/, old_wpd4/); its MD5SUMS names paths under S/wpl4, and ten of its eleven lines are
found here by md5, the eleventh being WP-L4's own patched wpd.py 0f8a467e, superseded and not staged.
l4/rwpl4_code_fix/ is the part of S/rwpl4/code_fix that is not a copy of wpd/: wpd.py.diff 5d55571a (against v1),
wpd.py.rwpl4-over-wpl4.diff 8aae52f7, the fixed wpd.py c0bb1c5a, run/ and l4/. Reports: notes/reports/WP-L4.md (fixed
copy), notes/reviews/R-WP-L4.md; the WP-L4 copy still names c0bb1c5a as the file to install, which WP-GF replaced by
042da6c7.

### cplmod/, cpf2/, cpf/, axmod/: the frozen post-pass modules

Each is the coordinator's frozen copy for p1A, kept whole but for the two g0 interpolants, with its README.txt stating
place, settings and checker lines.

- cplmod/ from S/cplmod_p1A (frozen 2026-12-12 09:38 UTC from WP-Z's S/wpz/run/code): cplmod.py 2d86d7dd, cpl.py
  a0a5a88b, seedr.py b97e2e71, cplcheck.py 30b26e93. The coupling addq runs first after DONE.json, under wpd.py
  15288c29. Reports WP-CPL.md, WP-Z.md; reviews R-WP-CPL.md, R-WP-CPL-correction.md, R-WP-Z.md.
- cpf2/ from S/cpfmod2gf_p1A: R-WP-CPF2's fixed cpfmod2.py c097ac5a (NAME cpf2), cpfcheck2.py 0d7786e5, cpfself2.py
  a1efe38b, vm.py fb6bcf6e; accepts wpd.py 1477e3e6, c0bb1c5a, 15288c29 and 042da6c7. Reports WP-CPF2.md,
  R-WP-CPF2.md (§3 for the command lines). WP-CPF2's own frozen copy (S/wpcpf2/cpfmod2_p1A, fb70b41c) refuses WP-GF's
  two wpd.py versions and is not staged.
- cpf/ from S/cpfmod_p1A: cpfmod.py 58dc59e4, the fallback, with R-WP-CPF's fixed selftest cpfself.py and the original
  as cpfself.py.orig. Reports WP-CPF.md, R-WP-CPF.md.
- axmod/ from S/axmod_p1A: axmod.py f99b6236 (a copy of axmod_c097.py, R-WP-AX's addendum), with WP-AX's builder module
  995444fe, R-WP-AX's fixed module 65a3c9af and both checkers. Reports WP-AX.md, R-WP-AX.md, R-WP-AX-addendum.md.

### prov/: the frozen provider and H's binding

From S/prov_p1A: WP-PROV's tree with R-WP-PROV's fixed code over it (prov/storeprov.py 81e6e73f, selftest.py e2bc9ffe,
planner.py e2e77798, rundigest.py a50d1114, adapters.py 9f31d490, job.sh 4d33b1e3, drun.sh 1f48977a), and the consumers
cons/wl2, cons/wpf, cons/wpe, cons/wpp and cons/wph (hbind.py 318d04ce, h_conv.py 0707b3a1). Run plan:
notes/reviews/R-WP-PROV.md §3, with P this directory. Left out: test/, p1Acopy/ and pilot/ (12 MB, 1.5 MB and 264 KB),
the selftest's fixtures, which are .npz stores (p1Acopy/ is a copy of 29 level-0 chunks of p1A, pilot/tB2b a pilot
store; prov/selftest.py rebuilds test/ from the other two), so storeprov's selftest cannot run from this tree alone;
also cons/wl2/pb and cons/wpf/pb's sup_s*_S_o2.npz and cons/wpf/out/wpfrun_s1_A_cells.npz, and the symlinks cons/*/ev,
cons/*/g0* and cons/wpp/sg. The README there says what is still to be made before the plan runs; WP-PROV2, still
running, makes it (see "To stage after hand-back").

### wpf/, wpp/, wpe/, wpek/, wph/: the builders and their readers' fixes

For each builder, code_fix/ is the reader's fixed code (in force) and builder/ is the builder's tree with its records,
both filtered to code and small records (.py, .sh, .md, .txt, .json, .cfg, .tsv, .diff, and logs and outputs under 200
KB). Left out throughout: the evaluator dumps and cell stores (.npz, about 1.0 GB for WPF, 86 MB for WPP, 62 MB for
WPE, 12 MB for WPE-K), pid files, empty .err files, and the symlinks g0 … g0k (into S/g0*, the G0 evaluation runs) and
ev (into S/wpf/ev).

- wpf/: report notes/reports/WPF.md (fixed copy by R-WPF), review R-WPF.md. code_fix/ is S/rwpf/code_fix, WPF's code
  with wpfrun.py d803d977, wpfnodes.py f8cf1ad1, selftest.py 2f6767ea and prov4.py f8625ee7 changed, as R-WPF states.
  builder/ is S/wpf; every non-npz entry of WPF §7 verifies (68 of 68).
- wpp/: report WPP.md (fixed copy by R-WPP), review R-WPP.md. code_fix/ is S/rwpp/code_fix (wpp.py 616559af). builder/
  is S/wpp, where wpp.py is now the fixed 616559af too and the builder's f00184d0 is kept as wpp.py.pre-rwpp; WPP §7
  verifies but for wpp.py (its line is wpp.py.pre-rwpp's) and NOTES.md (edited after the report).
- wpe/: report WPE.md (fixed copy by R-WPE), review R-WPE.md. code_fix/ is S/rwpe/code_fix: ratetest.py a36621f0 (the
  M1 repair of builder/r2/ratetest.py 8f9da6d1) with selftest_fix.py, chk_ratemin_fix.py, r2cmp.py and their logs.
  builder/ is S/wpe, with rep/files.tab and files2.tab; WPE §9 verifies (84 of 84 non-npz).
- wpek/: report WPE-K.md (fixed copy), review R-WPE-K.md (no code fix). S/wpek, with its MD5SUMS of 197 lines, all
  verifying here but the 54 .npz.
- wph/: report WPH.md, review R-WPH.md. S/rwph/code_fix/wph, which is S/wph with validate.py 82199198 (logarithm to
  60 digits) and its rerun (validate_fix.log 3bb4dfd6, validate_out.json); h.py f9c4165b and every other file of WPH §7
  verify. rec/ holds COMB27's four levelV_*_XSC.json records, which PORT-B's aleph.py also reads.

### prodbg/: the production ĝ and its independent reader

prodbg/rphig_code_fix/ is S/rphig/code_fix: prodbg.py 0cb8e30e (R-PHI-G's fixed module, the one in wpd/code/),
myghat.py 66d0db45 (the independent reader of case.txt, sharing no code with prodbg), prodfl.py, realcheck.py,
gres_prod.py, the tests t_*.py with their logs, code/ (the engine, phic.py 22124672 and fl/: gres5, lie5, lie5c, the
same as S/rphif/code_fix/fl/), s1A.cfg and tB2.cfg. Left out: ck*/ and ckp_*/ (checkpoint fixtures of .npy and .npz,
and two 2.66 MB json), gres_P1/ and gres_P2/ (.npz), tB2/ (byte-identical to wpd/ref/tB2/), and the code/g0 symlinks.
Reports PHI-G.md, PHI-F.md, PHI-C.md; reviews R-PHI-G.md, R-PHI-F.md, R-PHI-F-addendum.md, R-PHI-C.md. PHI-F's fixed
phic (1871c3b7) is l4/wpl4_patch/l4/phic_fast.py.

### prod-cfg/: the production configuration of (1, D_A) and its case directory

From S/prodprep: cfg/s1A.cfg (= run_s1A/s1A.cfg, md5 19fcb095; parameter digest e725aa99…, (N_o, N_i) = (9, 50) in
segments 1 to 5) and s1A_v1.cfg (before the change of 2026-12-06); prod/, the production scripts (seg_launch.sh,
seg_finish.sh with the move to the checkpoint branch, seg_wait.sh, auto_*.sh, hocheck.py, segcheck.py, ho_vs_ref.py,
restore_assemble.sh); run_s1A/, the segment logs, the check records check_00 … check_05 (check_00/ACCEPTED.md, the
relabelling record and the pre-relabel checksums), and the small part of the case directory out/: digests.txt
(c96e8a09…, the digests of case.txt's 20 blocks), the sha256 files of every element file and hand-off, and MOVED.md;
conv1/ (the 2026-12-06 measurement of the gain per outer step, and rehead.py and relabel.py); tests/; build/make.log;
costs.py, layouts.py, NOTES.md and BRIEF.md. Left out: case.txt (135.9 MB, sha256 51bac7e8…), the hand-offs, the
element files and the cells (all on the never-merged branch ccr-af9edcf6-checkpoint, head cbc0bcb), the built rule
binary, the scripts' .bak and .pre-move backups and the pid files. Reports PROD-PREP.md (§4 for the run), I-RULE.md.

### ref-cfg/: the reference rerun s1C_r

From S/bsolv: s1C_r/s1C.cfg (layout B, M = 184, n1tol 1e-62; switch.sh set its threads from 4 to 2 on 2026-12-12),
s1C_r/s1C.log as it stood at this copy (column 23 of 30 complete, checkpoint 2026-12-13 03:21 UTC; the run goes on, so
the live file will differ), s1C.log.aborted, s1B_r/s1B.cfg (from which s1C.cfg was made), s1B_r/postB.sh and
post_run.sh (the post-processing, dropped for s1C_r by the coordinator's C6), and bsolv's HANDOFF.md, whose entry of
2026-11-30 16:20 UTC defines the rerun. Left out: the coefficient file c_28_30_184.bin (3,545,064 bytes, md5 f08d95bb,
made by coef), the 2.1 GB checkpoint, and the binaries. Report notes/reports/B-SOLV.md.

## The two builds

- The reference solver: S/bsolv/solver_qd_fix (348,976 bytes, md5 e18185a4) is "the repository build of 9d0b8ae8"
  (bsolv/HANDOFF.md). git diff 9d0b8ae8 HEAD -- solver/ is empty on this branch, so solver/ is that source; build it as
  solver/README.md says ("Build").
- The rule: the production binary S/prodprep/run_s1A/build/rule (md5 d35075ff) was built from rule/ at 28489450
  (prod-cfg/NOTES.md, prod-cfg/build/make.log). git diff 28489450 HEAD -- rule/ solver/ is empty, so rule/ is that
  source; rule/README.md has the build.

Neither binary is staged; the md5 of a rebuild depends on the compiler and -march.

## What was left out, and why

- Anything under a runs/ directory: above all S/wpdp/runs/p1A, the live store (about 415 MB when S-DN measured it),
  which goes to the checkpoint branch by the pass's own finish and the fixed move when the pass ends (WP-D §7).
- .npz stores and other binary data: the evaluator dumps, cell stores and selftest fixtures named above, the production
  data (on the checkpoint branch), and the G0 interpolants (tracked at notes/parked/dn/).
- Files over 1 MB, logs over 200 KB, __pycache__, executables, pid files and editor backups.
- Superseded versions, where a later one is in force and staged: WP-D's wpd.py 4549e84f and launcher (S/wpd/),
  WP-L4's patched wpd.py 0f8a467e and its earlier patch rounds, WP-CPF2's frozen fb70b41c, the earlier coupling
  modules (cplmod 9b03fb52 in S/wpcpl, 2367c21d in S/cplrun), and the readers' working directories beyond code_fix/.
- External inputs the builders' float validations read and that this tree does not hold: S/comb27 (COMB27's
  evaluator directory, 18 MB, with encl_s1.npz and encl_s2.npz of 7.1 MB each), S/g0 … S/g0k (the G0 runs, 693 MB and
  more), S/irule/qdref/line15.npz (14.6 MB, the quad-double reference line that prod/seg_finish.sh's hand-off check
  reads) and S/rig4l2's k3n_*.npz (the cost model's). None is read by the jets pass or the frozen post-pass modules,
  beyond the two G0 interpolants.

## To stage after hand-back

These agents were still running at this copy; their directories were read, not staged. Each is to be staged when it
has handed back and its reader has confirmed it, the way this tree was made.

- S/wpprov2/ (WP-PROV2): the patched provider and the refine-named program; supersedes prov/ for the run plan.
- S/wpi/ (WP-I): S5 on the production's case.
- S/wpe2/ (WP-E2): the vertex bound in the couplings and E's per-cell driver.
- S/wpdn0/ and S/wpdn1/ (WP-DN0, WP-DN1): the data checks on N₀ and N₁ and (X), (T); with them S-DATA's S/sdata/ and
  R-S-DATA's S/rsdata/ (both handed back, 48 KB and 148 KB), which notes/reports/S-DN-DOUBLE-NULL.md §4 row A11 also
  lists.
- S/wpg1/ (WP-G1): G's per-cell adapter, the 𝔣 port and the upper ends from the store.
- S/wpf1/ and S/rwpf1/ (WP-F1 handed back by 04:23 UTC; its reader R-WP-F1 running): F's scale and constants.
- S/k3dec/ and S/rk3dec/ (K3-DEC handed back; its reader R-K3-DEC running): the K₃ decision at DONE.json.
- S/rpcont/ (R-P-CONT) and S/rsdn/ (R-S-DN): readers of P-CONT and S-DN.
- And, when p1A has finished: wpd.py, run/worker.sh and l4/ as S/wpdp holds them after the install of WP-GF §7 step 4
  (042da6c7, bf878311), and p1A's config.json, which records the engine md5s and the addq modules registered on it.

## How a fresh instance uses this tree

1. Check it: `md5sum -c MD5SUMS` here; then each component's own list as the table gives it (for example
   `cd prov && md5sum -c code.md5`; `cd cpf2/code && md5sum -c ../code.md5` after copying the two g0 interpolants in).
2. Restore before running anything. Many scripts carry absolute paths under S (S/wpdp, S/wpgf, S/wpprov, S/wpek,
   S/prodprep, S/comb27 and others), and the reports' command lines use them too. Copy each directory back to the source
   named for it above (wpd/ to S/wpdp, gf/wpgf/ to S/wpgf, cplmod/ to S/cplmod_p1A, prov/ to S/prov_p1A, wph/ to
   S/rwph/code_fix/wph and S/wph, and so on), restore code/g0's two .npz from notes/parked/dn/, and bring back the
   external inputs listed above from where their reports say they come from; or set S to the new location and edit the
   paths in a copy, never in these files.
3. Follow the reports for each run: the jets pass, WP-D §7 (launcher) with WP-GF §7 (the order after DONE.json, the
   installs, the checker lines); the coupling, R-WP-Z and cplmod/README.txt; ℱ, R-WP-CPF2 §3 and cpf2/README.txt; ax,
   R-WP-AX with axmod/README.txt; the provider and H, R-WP-PROV §3 and WPH §2.7 and §5; the production, PROD-PREP §4
   and I-RULE; the reference, bsolv's HANDOFF.md and B-SOLV.md. STATUS.md ("Running" and "The runs") records what has
   run.
4. The production data and p1A's store are not here: clone the branch ccr-af9edcf6-checkpoint on its own, never into a
   working clone (notes/reports/S-DN-DOUBLE-NULL.md §4), and check every part against its sha256.
