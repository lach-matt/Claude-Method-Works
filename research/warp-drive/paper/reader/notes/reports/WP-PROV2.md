# WP-PROV2: R-WP-PROV's run-plan gaps closed in a new copy of the provider

> **Reader's fixed copy** (R-WP-PROV2, review `S/reader/reviews/R-WP-PROV2.md`, PARTIAL: the review was stopped before
the fixed code was tested). The text is WP-PROV2's, unchanged except for corrections in square brackets marked
[R-WP-PROV2 …] beside what they correct. The code they name is in `S/rwpprov2/code_fix/`; the run plan to use is the
review's §11, which replaces §10 here.

Work ran from 22:46Z on 2026-12-12 to 05:17Z on 2026-12-13 (UTC), when this report was assembled.

**Ground rules held.**
- No repository file was edited and nothing was committed. I read branch ccr-af9edcf6-9a60sz at 932f31a2.
- I wrote only under `S/wpprov2/`, plus this report. A running log is in `S/wpprov2/NOTES.md`.
- S = `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`.
- Nothing ran against `S/wpdp/runs/p1A`: no claim taken, no STOP touched, nothing written under `S/wpdp/`. From p1A I
  listed files and copied, into `S/wpprov2/p1Asnap`, its config, `chunks.log`, level-0 plan, 45 complete level-0
  chunks, gphi record of element (1,1), and `superseded_gf/` (the tsv and the 20 copies). Each chunk was checked: the
  `.npz`'s sha256 equals its `.sha256`.
- `S/prov_p1A` was not edited. Its `code.md5` still checks 217 of 217.
- Every compute job ran alone, at nice 19 with one thread, after `free -m` showed more than 4,000 MB available. The
  largest VmHWM was 888 MB, W-L2 through the provider, under the 2.5 GB limit.
- Reads and refusals of a few CPU-s ran beside the one compute job: prechecks, short selftests and G's refusal while
  the pilot's job ran, and later the comparison tools and the sidecar test (under 1 CPU-s each) while G and the point
  job ran.
- `S/wpprov2` is 25 MB at the end (the 229 MB build cache of item 6 was deleted after its run, its sha256 kept), under
  the 300 MB limit.
- No process of anyone else's was signalled. I stopped one process of my own: W-L2's run through the provider (§6).

**Labels.**
- PROVED: with its inputs named.
- computed: a run's output, exact or as printed.
- FLOAT: a floating-point figure without an enclosure.
- estimated: an extrapolation.

## Summary

- **Step 2c (m4, m5).** F, W-L2's final W and G read one exact s1 from a file (`prov/s1file.py`, schema
  `WPPROV-S1/1`: the value as p/q and a binary64, its `.sha256`, its id, and the digest of the H run it comes from).
  Each prints the exact s1 it used and records it.
  - At the s1 each consumer takes now, the figures reproduce bit for bit: F on the stub (11.928497971430534), F on the
    p1A copy (12.321921895471224), and W-L2 on the stub through its deep query (query 11.435774124039838, deep
    11.406814498097589, with every leaf of its REF steps, points and nodes). W-L2's final covq figure
    (11.402180695328438) is not yet reproduced: an outside memory-cgroup OOM killed the run inside that query, and a
    rerun did not fit here (§2).
  - G on the p1A copy, hybrid: SF_o 15.69463915381859 and SF_i 15.335546470780345, bit for bit, with all 644 numeric
    leaves of WP-PROV's G output, the provider's account among them. G on the stub was not run (about 640 CPU-s).
  - At another s1 (a real H run, 2.30939 × 10⁻⁸), F's W moves by −0.00131 decades and is labelled NOT equal to the
    dump. G refuses (exit 3), because SLAB-G's dump is at the old s1.
  - Step 5 now hashes F's W file and step 6's G output exists.
- **m3.** hbind and h_conv bind F's and G's output files by digest, rc and sha256, require `--input` and `--s1-used`,
  and bind eps_sharp to ε̄ only under policy delta = eps_bar. Selftests: h_conv 14/14, hbind 37/37. [R-WP-PROV2 M1–M4,
  M6: the binding could be fooled — `--F-base`/`--G-base` with `--store` put the hand value into the row; rows edited
  after h_conv were bound; a conversion the provider refused still wrote and bound a case with hand K₃; the W label was
  typed; G's row constants set by rowc.py (consumers.rowc) were bound to nothing (R-WP-G1's M2). Fixed in code_fix
  (h_conv 103eecff, hbind 78a31760; hbind `--rowc`), untested in that final form.]
- **m6, m2.** `prov/precheck.py` (15/15) checks DONE.json's complete flag and refine.log's last line before step 1.
  drun writes only to `out/pass_k/` and never overwrites (8/8). [R-WP-PROV2 m4: a NAME with `..` and an unchecked
  LOGNAME could write outside; fixed, drun 0cbb06e3, untested.] Every plan step has an undo.
- **m9.** Chunk engine records are bound. On the p1A copy, c00000–c00023 are v1 (1477e3e6), all residue-free and
  unsuperseded, so they are accepted; c00024–c00044 are gf. No chunk is refused. Damaged copies are refused (provider
  selftest 90/90). [R-WP-PROV2 m2: §19 pins 45 chunks; on a later copy of p1A (85 chunks) it is 89/90 until the pin is
  `>= 45`.]
- **m11.** W-L2's ad_wpf through the provider, on the p1A copy in hybrid mode, at `s1_dump.json`: query 11.730099,
  REF step 5 11.714308, deep 11.688213 (all FLOAT). F's W through the provider is 12.321921895471224. W-L2's deep figure
  stands 0.634 decades below F's, against 0.522 on the stub. The final covq query was not reached: at the 7 CPU-s a
  minute a nice-19 job got, it could not finish inside the job's limit, so I stopped my run inside it (§6).
- **n2, n3, n4.** The empty-`.sha256` fix holds. A parent with a +∞ letter can be named. set_id ignores paths.
- **Contraction tool** (`prov/contract.py`). Read only. It gives quantiles of child/parent (stored and raw) for Λ₁–Λ₃,
  Λ^R_0–Λ^R_3 and every cpl and cpf2 column, and child/point and parent/point against the engine's float path at the
  child's centre. It was tested on a real level 1, R-WP-D's s1 store, which wpd itself refined and computed: 6/6 with
  one point (226 CPU-s). Median child/parent there runs from 0.36 (Λ₃) to 0.79 (Λ^R_1). The cpl and cpf2 columns are
  tested on synthetic sidecars (6/6), because no store here has a computed level 1 with sidecars.
- **refine-named** (`prov/refine_named.py`; wpd.py unchanged at 042da6c7). Selftest 21/21. [R-WP-PROV2 m5, m6: a refusal
  or kill between `write_level` and the rename left the plan beside DONE.json with no log record, a state no command
  could leave; P5 never compared its snapshot. Fixed: refine_named bf64bf39, untested.] Run live on the pilot: it wrote
  level 1 through `wpd.write_level` and set DONE.json aside, and wpd's own `next` hands that level out. The pilot's pass
  0 had run end to end with the frozen post-passes. The level-1 chunks (about 2,100 CPU-s), their post-passes, the
  tiling check on the refined pilot and the contraction there were not run (§9, §12).

## 1. Item 1: the copy

`cp -a S/prov_p1A S/wpprov2/prov_p1A2` at 22:46:48Z on 2026-12-12; its `code.md5` checked 217 of 217 before any
change. The five scripts that named `S/wpprov` (`job.sh`, `drun.sh`, `grun.sh`, `eref.sh`, `cons/wph/hdemo.sh`) were
pointed at the copy by `sed`, so `job.sh` is 2d08820d where R-WP-PROV's fixed one is 4d33b1e3 (the path is the only
difference). Every later change is listed in §11 with the original's md5; an original changed here is kept beside it
as `FILE.<md5[:8]>`, and an original not kept here (`storeprov.py`, `selftest.py`, `README.txt`) is in `S/prov_p1A`.
`code.md5` is regenerated over the copy (§11).

## 2. Item 2 (step 2c; m4, m5): one exact 𝔰₁^Ξ in a file

**The file (`prov/s1file.py`, schema `WPPROV-S1/1`).** It is JSON, with a `.sha256` beside it in the form wpd writes
its own. Its fields:
- `case`, e.g. `[1, "A"]`.
- `s1`: the exact value as p/q. It is a binary64, because every consumer computes in binary64, so the consumers use
  exactly this number and hbind compares it exactly with H's set.
- `s1_hex`, `s1_repr` and `s1_dec` (the exact terminating decimal). A file whose four forms are not one binary64 is
  refused.
- `source`, which takes one of two kinds:
  - `h-run`. This is H's own `h.py s1 x_z K3 s_flat cK s_theta [digits]` run, with H's md5 (f9c4165b), argv, stdout
    and its sha256, H's exact number, and `run_digest`. That digest is the sha256 of the canonical
    {h_md5, argv, stdout}, which is "the digest of the H run it belongs to". s1 is the largest binary64 at or below
    H's number (`rounding: binary64-down`). Every condition of `h.s1_choice` is an upper bound on s1, so each still
    holds. On loading, H is rerun on the recorded arguments and each condition is rechecked exactly at s1.
  - `evaluator-dump`. This is the dump's `k_s1`, the value every consumer takes now, with the dump's path and sha256.
    It is not an H run. It exists to show that a consumer reading the file reproduces its adopted figures bit for bit.
- `store` (optional): the run digest of the store K₃ was read from.
- `id`: the sha256 of the canonical content without `id`. An edit after writing is refused.

**How each consumer reads it.** The consumers are changed by `tools/patch2c.py`, which makes exact, unique
replacements with each source md5 asserted. The originals are kept as `FILE.<md5[:8]>`.
- **F** (`cons/wpf/wpfrun.py` 708dc04b → 903f8356). `s1 = s1_of_run(st, 'F')` replaces `st.scal('k_s1')`. The
  output records `s1_exact`, `s1_hex` and the whole `s1_used` block. `WPF_OUT` sends the output to the pass's own
  directory.
- **W-L2's final W** (`cons/wl2/wpfrun.py` 37f736d7 → 8639462e, `wdproved.py` 2d0d9f3e → fb587137, `wdrun2.py`
  4cd24773 → 53350fa6). The same reader. In the proved route an s1 file replaces every leaf's own s1, and the log says
  so per leaf. The build cache is skipped when the run is a store run or uses an s1 other than the dump's, because the
  cache's tag names neither the letters nor s1. `wdv_ad_wpf.json` records `s1_used`, `store`, `store_pure` and
  `store_account` (served, fell back, refusals).
- **G** (`cons/wpp/wpp_e2e.py` 2255cebf → 30fd2b4b). G forms nothing with s1 itself: s1 reaches it only through
  SLAB-G's dump and the evaluator's. So `s1_check` reads the file and requires every dump's `k_s1` to equal the file's
  s1 exactly; otherwise G exits 3 and names the dump it needs. The result is written atomically to `WPP_OUT` (m5:
  step 6's OUTPUT now exists) and records `s1_used` with the dumps' `k_s1`.

In every consumer, `s1file.for_consumer` prints one line, for example:
`F s1 used: 8586222425339459/73786976294838206464 = 0.00011636501258745998 (0x1.e811fb19ff643p-14) from …/s1_dump.json
[sha256 9b9ca592…, id 1a1d68d1…, source evaluator-dump, H run —]; equal to the dump's k_s1`.

The reader refuses:
- an s1 above the evaluator's HMAX (0.000749989), because the dump's letters do not cover it;
- a pure store run (`WPPROV_PURE=1`) with no s1 file;
- a file off its `.sha256`, off its id, for another case, or whose H run does not reproduce. [R-WP-PROV2 m10: `make-h`
  recorded `--k3-source` and `--store-digest` and checked neither; the fixed s1file refuses a K₃ below the served K₃ of
  `--k3-source` and `load_dict` checks it again. n2: a file with no id was refused by a KeyError; now by name.]

**Tests.** `s1file.py selftest`: 19/19 (`prov_p1A2/logs/s1file_selftest.log`).

The checks that must pass:
- a dump file gives the dump's binary64 exactly, and its four forms agree;
- two real H runs, at K₃ = 2,750 and at K₃ = 13,856,468.9, each give s1 at or below H's printed number and above the
  next binary64 down;
- with no file, the dump's value is used and said so;
- the dump file is marked equal to the dump, and an H file is marked NOT equal.

The negative controls, each refused:
- another case;
- bytes changed under the `.sha256`;
- a changed value with a fresh `.sha256` but the old id;
- 1/3, which is not a binary64;
- an empty or missing `.sha256`;
- an H record whose stdout was changed;
- the next binary64 above the rounded-down value;
- arguments that do not give the recorded H run, and the same again with the run digest recomputed (h.s1_choice is
  rerun on the arguments);
- a pure run with no file;
- an s1 above the dump's HMAX.

**The files used.**
- `out/pass_0/s1_dump.json`, from the dump: md5 0baff117, sha256 9b9ca592…, id 1a1d68d1…. s1 =
  8586222425339459/73786976294838206464 = 0.00011636501258745998, the value every consumer takes now.
- `out/pass_0/s1_h_demo.json`, a real H run (`h.py s1 0.2 13856468.9 0.0003 0.001875 0.00022499683598199398 6`,
  H run 57ad86df…): md5 f51f8894, sha256 9413267b…, id 588fda12…. s1 = 6979702996399571/302231454903657293676544
  = 2.30939 × 10⁻⁸. Its K₃ = 13,856,468.9 is WP-PROV's K₃ over the 29 chunks the p1A copy holds. That is a lower bound
  on the full store's K₃, so this s1 is a demonstration of a moved s1, not 𝔰₁^Ξ (§12).

**Results.**

Each run below is compared by `tools/cmp2c.py` in two ways: its adopted figure by `float.hex`, and every numeric
leaf of its output against the adopted output file, with timings and memory left out.

| run | store, mode | s1 file | figure | value (hex) | adopted | verdict |
|---|---|---|---|---|---|---|
| F_stub | none (stub) | s1_dump | log10 W[entry_txtΠ₁L²] | 11.928497971430534 (0x1.7db64160b649ap+3) | 11.928497971430534 | **bit for bit**; 132 leaves of `wpprov/out/wpf_stub/wpfrun_s1_A.json` (d27b5327), 0 differ |
| F_p1A | p1A copy, hybrid, drun `pass_0/F` | s1_dump | log10 W[entry_txtΠ₁L²] | 12.321921895471224 (0x1.8a4d2f259d49ap+3) | 12.321921895471224 | **bit for bit**; 132 leaves of `wpprov/out/wpf_store_p1A/wpfrun_s1_A.json` (3f402fdf), 0 differ |
| F_s1h | p1A copy, hybrid, drun `pass_0/F_s1h` | s1_h_demo | log10 W[entry_txtΠ₁L²] | 12.32061193375534 (0x1.8a4273f545f7dp+3) | 12.321921895471224 | **moved** by −0.00130996 decades; 77 of 132 leaves differ |
| WL2 (run 1) | none (stub), W-L2's cached build | s1_dump | query.log10W | 11.435774124039838 (0x1.6df1dc9366368p+3) | 11.435774124039838 | **bit for bit** (from the partial record written before the final query) |
| WL2 (run 1) | " | s1_dump | deep.log10W | 11.406814498097589 (0x1.6d049fd69bc50p+3) | 11.406814498097589 | **bit for bit**; with every numeric leaf of ref (457), points (20), deep (59) and nodes (10) of `wl2/code/out/wdv_ad_wpf.json` (3a4c8acb), 0 differ |
| WL2 (run 1) | " | s1_dump | final_covq.log10W | — | 11.402180695328438 | not reached: the run was killed by the kernel's OOM killer at level 18 of 21 of the final query (below) |
| G_p1A | p1A copy, hybrid, drun `pass_0/G` | s1_dump | wpp.SF_o (log10 S_F, outer) | 15.69463915381859 (0x1.f63a7be40580bp+3) | 15.69463915381859 | **bit for bit**; with SF_i 15.335546470780345 and every numeric leaf of the JSON block in WP-PROV's `logs/g_store_p1A.log` (sha256 88e84cfd, the output its G.digests.json names): 644 compared, 0 differ (`tools/cmpg.py`) |
| G_s1h | p1A copy not reached | s1_h_demo | — | refused, exit 3 | — | **refused**: G needs SLAB-G's dump at that s1 (§12) |
| G_stub | none (stub) | s1_dump | wpp.SF_o | not run | 14.560788566205085 | not run: about 640 CPU-s, and G_p1A already shows the s1 file reproducing G bit for bit |

Labels: every W and S_F value is FLOAT, the label each consumer prints for a hybrid or stub run. [R-WP-PROV2 m23
(R-WP-F1's m1): F_p1A proves Σ^Π on 82.6 % of 24,928 cover cells against 100.0 % on the stub, because ϖ′'s lower end
arrives from the store as −1.5e-323 and its square root is NaN, so Σ^Π fails closed there. With ϖ′'s lower end clamped
at 0 (code_fix wpfrun dd45c6a6, the coordinator's decision) Σ^Π should hold on every cell; that run was stopped before
its result. m11: F's `status` says "through the stub" in store runs too.] A "bit for bit" verdict is computed: an exact
comparison of binary64s.

**How the moved run is labelled.** F_s1h printed `F s1 used: 6979702996399571/302231454903657293676544 = 2.30939e-08
(0x1.8cc00bdbcf5d3p-26) from …/s1_h_demo.json [sha256 9413267ba0d19d40, id 588fda120eab5dc2, source h-run, H run
57ad86df85f0f6fa]; NOT equal to the dump's k_s1 0.00011636501258745998`. Its output records `s1_exact`, `s1_hex` and
`s1_used` (path, sha256, id, source, run digest, `equal_to_dump: false`).
h_conv refuses to read the file unless `--s1` equals that `s1_exact`, and hbind refuses unless `--s1-used F` equals it.

**G through the provider** (`pass_0/G`, 03:39:31–04:43:04Z): rc 0, store digest d37aefc588d0a019 before and after,
`moved: false`, `output_sha256` 8c6a024e397772cc… = the sha256 of `out/pass_0/G.json`, which G wrote atomically
(md5 6d8f5442). G printed `G s1 used: 8586222425339459/73786976294838206464 = 0.00011636501258745998 … from
…/s1_dump.json […]; equal to the dump's k_s1`, and `G.json` records `s1_used` with SLAB-G's dump's `k_s1` beside it. The
644 leaves include the provider's account (`served_cell_pieces` 17,777 for each of Lk1–Lk3 and LR0–LR3, the fell-back
counts and 2,090,969 missing-leaf refusals), so G read exactly what WP-PROV's run read. 475.3 + 1.4 CPU-s, VmHWM 371 MB.

**drun records** (`out/pass_0/F.digests.json`, `F_s1h.digests.json`): rc 0, `moved: false`, `output_sha256` equal to the
sha256 of `wpfrun_s1_A.json` (973cad75… and 2cc65386…). The F runs took 160–168 CPU-s each, VmHWM 432–441 MB.

**W-L2's stub run was killed from outside.** It ran 01:10–02:21Z and was killed by signal 9 at 864.7 CPU-s, with its own
VmHWM at 881 MB. `dmesg` records a memory-cgroup OOM at that moment. The trigger was another agent's python3 (11.5 GB
anonymous RSS, oom_score_adj 0). The killer took the oom_score_adj-800 processes first (mine among them, as the brief's
setting intends) and then that process. The run had finished the query, the five REF steps, the points and the deep
query, and had written its partial record. The partial record reproduces the adopted output bit for bit, as the rows
above show. The kill came at level 18 of the final query's 21. The records are kept under `out/pass_0/WL2/*.run1.*`
and `logs/pass_0_WL2.run1_oomkilled.log`. I did not rerun it. A rerun from W-L2's cached build costs about 870 CPU-s,
and at the 7–14 CPU-s a minute a nice-19 job gets here that is 60 to 120 minutes, at or past the 100-minute limit. The
time went to item 6 and to G instead. So W-L2's final covq figure, 11.402180695328438, is **not yet reproduced** through
the s1 file; every figure before it is. What remains is one command, `tools/consumers2.sh WL2` (cost above). The run-1
records carry `.run1` in their names, so the rerun overwrites none of them.

**Output paths (m4, m5).**
- Step 5 now hashes F's own W file, `$O/F/wpfrun_s1_A.json`, through drun's OUTPUT argument, not the account file.
- Step 5b hashes `$O/WL2/wdv_ad_wpf.json`.
- Step 6's OUTPUT is `$O/G.json`, which G writes atomically.

The digests of every run here are under `out/pass_0/NAME.{digests,before,after}.json`.

## 3. Item 3 (m3): hbind and h_conv bind F's and G's output files

**Built.** `cons/wph/h_conv.py` (0707b3a1 → 78dcf05e) and `cons/wph/hbind.py` (318d04ce → f15ced58); originals kept
beside them under their md5 prefixes.

h_conv:
- `--F DIGESTS` and `--G DIGESTS` name drun's digests files. h_conv reads W from F's output
  (`log10W[entry_txtPi1L2]`; `--F-key` changes the key) and S_F from G's output (`steps[K].wpp.SF_o`, the last step by
  default). Each digests file must say `rc 0`, its `before` and `after` must be equal and not moved, `before` must be the
  store digest h_conv reads itself, and the output's sha256 must equal the digests' `output_sha256`.
- `--F-base` / `--G-base` name a second output. Then the row's W or S_F moves by the difference of the two (in
  decades), and `moved_by_dec` is recorded. [R-WP-PROV2 M1: with `--store` this put the hand case's value, moved by the
  difference to an unbound file, into the row, and hbind bound it (F's own output as base: H's row W stayed at the hand
  log10 11.346 while the set recorded F's 12.322). The fixed h_conv refuses a base with `--store`; the form is for the
  stub only.]
- With `--store`, a typed `--W`, `--SF`, `--dW` or `--dSF` is refused. So is a value given both from a file and by hand.
- `--s1` is required whenever a consumer file is named, and it must equal the s1 each consumer's output records
  (F's `s1_exact`, G's `s1_used.s1`), the base outputs included.
- The case file gets a `consumers` block: per consumer, the digests path and sha256, the output path and sha256, the
  key, the value and the s1.
  [R-WP-PROV2 M4: the W and S_F labels were typed (`--W-label`, default FLOAT); the fixed h_conv takes them from the
  output with `--store` and refuses a typed one that differs. M2: the fixed h_conv also records its arguments in the
  provider block, so hbind can redo the conversion.]

hbind:
- With `--store`, `--input F`, `--input G`, `--s1-used F` and `--s1-used G` are all required.
- Each input must say `rc 0`, its output must still hash to the recorded sha256, and it must be the very digests file
  and output the case's `consumers` block names.
- `--s1-used` must equal the set's s1 and the s1 that output records.
- `eps_sharp` is bound to ε̄ only when the case's policy has `delta = 'eps_bar'` and the picked row's
  `budgets.delta` and `delta_budget` both equal ε̄. Under any other policy bind refuses. The set records this as
  `targets.eps_sharp_is`.
- n4: `set_id` is computed with every path field (`path`, `run`, `digests`, `output`, `given`) removed, so it depends
  on content and sha256s only.
- [R-WP-PROV2 M2: hbind did not compare the case file's rows with what h_conv writes: rows' W edited to 1000 after
  h_conv were BOUND. The fixed hbind redoes the conversion from the recorded arguments and refuses any difference.]

**Tests.**
- `h_conv.py selftest`: 14/14 (`prov_p1A2/logs/h_conv_selftest.log`).
  - Must pass: W and S_F read from the output files, with the consumers block naming both sha256s; `--F-base` moves
    W by F − F_base; without a store, a bare output is read and hashed.
  - Refused: a typed W or dSF with `--store`; a bare output with `--store`; rc 1; a run whose store moved; a run that
    read another store state; an output changed after its run; `--s1` other than F's; no `--s1`; G formed at another
    s1; a G step at a K it did not run.
- `hbind.py selftest`: 37/37 (`prov_p1A2/logs/hbind_selftest.log`), on the stub and on a read-only copy of WP-PROV's
  tB2b pilot. The negative controls, each refused with its reason printed:
  - a store set with no inputs, with F only, with no `--s1-used`, or with G's missing;
  - the store moved during h_conv's read;
  - an input whose store moved;
  - an input with rc 1;
  - an input that is not the run h_conv read W from;
  - an output changed after the run;
  - a consumer that used another s1;
  - a typed s1 that is not the one the output records;
  - a case with policy `delta = 1e-40`;
  - binding after the store moved.
- The controls that must pass did: bound with F and G (store digest, both outputs' sha256 and values in the set), and
  eps_sharp bound as ε̄ under the default policy. [R-WP-PROV2 M3: that set was made on the tB2b pilot, whose provider
  refuses every row's K₃ and every 𝒢^ρ; h_conv wrote it with the hand K₃ all the same, so the control did not show
  served values reaching H. The fixed h_conv writes no case file on such a refusal, and the positive controls run on
  served values through a fixture.]

## 4. Item 4 (m6 and m2's follow-through)

**precheck (new, `prov/precheck.py`, read only).** It answers "how did the run finish?" before step 1, and exits 0
READY or 1 NOT READY with every reason printed. It checks:
- DONE.json says `complete: true` and `hot: 0`;
- refine.log's last line is DONE.json without `complete`, so a later REFINE (a new level) or a missing log is NOT
  READY;
- no claim is held (`claims/KIND/ITEM` and `claims/refine_Lnn` holding a file);
- every level plan matches its `.sha256`, and DONE's level is the last level;
- the registered extras include cpl, cpf2 and ax (`--need` changes the list);
- L4 is enabled (unless `--no-l4`).
- [R-WP-PROV2 M5, m9: at K3-DEC §7 step 1 it runs as `--need '' --no-l4`; after the post-passes with the defaults. An
  addq takes no claim, so the fixed precheck also refuses while any process names RUN; and "registered" is not
  "complete" — the provider's census at step 1 is what shows the sidecars are there.]

The STOP file is reported, not refused, because it is the owner's.

`precheck.py selftest`: 15/15 (`S/wpprov2/logs/precheck_selftest.log`). The synthetic runs are:
- a complete run (READY);
- `complete: false`; no DONE; a later REFINE line; no refine.log;
- a held chunk claim; a held refine claim; an empty claim directory (not held);
- a level past DONE; a plan off its `.sha256`;
- a missing install; L4 off, and L4 off with `--no-l4`;
- STOP;
- a complete level-1 run.

On the real trees: `p1Asnap` is NOT READY (no DONE, no refine.log, no installs: it is a chunk copy), and so is
`pilot/pq` mid-pass (claim `l4_L00/c00000` held; cpf2 and ax not yet registered). Its READY after pass 0 is in §9.

**drun (`drun.sh`, 83586c13 → 8343db35).**
- usage: `drun.sh RUN pass_K/NAME OUTPUT LOGNAME TIMEOUT cmd…`. NAME must have the form `pass_K/…`, and the digests go
  to `out/pass_K/NAME.{digests,before,after}.json`. [R-WP-PROV2 m4: the form was tested as a glob prefix, so
  `pass_1/a/../../escaped` was accepted and wrote into `out/`; LOGNAME was not tested. The fixed drun matches both
  whole: drun 0cbb06e3, untested. m17: drun's `P` defaults to this directory; set `WPPROV_HOME` on every call.]
- It refuses (exit 8, nothing run) when any of those, the log or OUTPUT already exists. So a rerun can never overwrite
  an earlier pass's digests or hash an earlier run's output.
- The rc and missing-output logic of R-WP-PROV's fix is kept.

`tools/drun_test.sh`: 8/8 (`S/wpprov2/logs/drun_test.log`). It covers:
- a good run;
- the same pass and name again (exit 8, digests untouched);
- an OUTPUT left by an earlier run;
- a NAME without `pass_K/`;
- an existing log name;
- a failed command (exit 4, recorded);
- rc 0 with no output (exit 1, `output_sha256` null);
- the store moved during the run (exit 1, `moved: true`).

**Undo.** Every step of the plan (§10) has one.
- Step 4, a new level in a live run, has none once a chunk of it is written. wpd has no removal.
- refine-named's `--undo LEV` works only before any chunk of LEV exists, and refuses otherwise.
- The provider's own files (`out/pass_k/`) are deleted per pass, and no pass writes into another's directory.

## 5. Item 5 (m9): engine binding

**What a chunk records.** Each chunk's `meta` carries:
- `engine`: the md5s of every engine file, wpd.py included;
- `wpd_md5`;
- `gf_md5`, when WP-GF's hooks were installed.

These fields are the chunk's engine record. Every chunk of p1A has one, so `superseded.tsv` and `chunks.log` are used
only as a cross-check: `superseded.tsv` lists the 20 copies WP-GF moved aside (c00024–c00043, all 1477e3e6). The
p1A copy `S/wpprov2/p1Asnap` holds all 45 complete level-0 chunks there were at copy time (c00000–c00044, each `.npz`
equal to its `.sha256`), plus `levels/`, `config.json`, `chunks.log`, the gphi record of element (1,1) and
`superseded_gf/` (the 20 superseded copies and the tsv).

**The rule (`storeprov.py`, `ENGINE` per background; WP-PROV2 block above `VENDOR`).** On p1A's background a letters
chunk is accepted in exactly two ways.

The `gf` route:
- `meta.wpd_md5` is 15288c29 or 042da6c7 (WP-GF's hooks), and `gf_md5` is 1e5294a6.

The `v1-residue-free` route:
- `meta.wpd_md5` is 1477e3e6 (v1, before the fix), and
- the chunk is at level 0, and
- it is not a copy listed in `superseded.tsv` (matched by level, chunk and sha256), and
- every one of its cells has 0 residue neighbours in WP-GF's census `d5_residue.npz`. The census is vendored with its
  md5 (ab1e3bc7) pinned, and it is bound to p1A's level-0 plan by the plan's sha256 (4202f8bf…).

In both routes the chunk's `meta.engine` must equal the run's `config.engine`. [R-WP-PROV2 m3: wpd copies config's
engine record into each chunk's meta, so this shows only that config was not changed under the chunk; what names the
code that computed it is meta's wpd field.] Anything else is refused with kind `engine`. The other records are bound
too:
- Sidecars (cpl, cpf, ax), L4 and C_f records of the production store must carry `gf_md5` 1e5294a6.
- A gphi record is accepted with WP-GF's `gf` block (gffix 1e5294a6), or without it only for an element whose 𝒢^Φ
  cover has no residue cell in the census. That is element (1,1).
- A pilot background, named only explicitly, has no WP-GF analysis. Its engine is reported, not bound.

**Why these two routes.** WP-GF has two results here.
- §1.3 PROVES that every finite value v1 wrote is a valid bound, given TMK's soundness and `phi_jet`'s exact
  constants. The residue only loosens it.
- §4.3 computes that the fix changes nothing on a cell with no residue neighbour. On p1A's c00000, recomputed whole,
  41 of 41 stored arrays are bit for bit [R-WP-PROV2 n1: that test is WP-GF §5's].

The rule accepts v1 where both hold: on residue-free level-0 cells, a v1 value is what the fixed engine writes. It
refuses v1 wherever only §1.3 holds. That covers residue cells, the copies WP-GF moved aside, and any level ≥ 1, where
a sub-box has no census and residue can appear on sub-boxes. This is the stricter of the two readings of "shows
sound". The looser one, §1.3 alone, would also serve a superseded copy. It is one entry in `ENGINE` if the owner
prefers it. On p1A as it stands the two readings serve the same chunks.

**Found on the p1A copy.** `storeprov.py check S/wpprov2/p1Asnap` (`logs/check_p1Asnap.json`). 0.19 CPU-s.
- The cover is complete over 2,880 level-0 leaves.
- Letters: 1,368 served, which is every cell of the 45 chunks held. The other 1,512 are `missing-leaf`, because they
  are not in the copy. The copy holds no sidecars, so cpl, cpf, ax and l4 are all `missing-leaf`.
- `engines`:
  - `L00 v1-residue-free wpd 1477e3e6`: 24 chunks, c00000–c00023;
  - `L00 gf wpd 15288c29 gf 1e5294a6`: 21 chunks, c00024–c00044.
- `engine_refusals` is empty.
- `engine_records`: gphi (1,1) is served with no `gf` block. Its element has no residue cell, so it needs none.

**What it found about chunks 0–23.**
- All 24 were written by v1 (wpd.py 1477e3e6) with no `gf_md5`, between 04:51 and 08:47Z on 2026-12-12. Their ids
  are 0–719, which is the whole of element (1,1): 23 chunks of 32 cells and c00023 with the last 8 [R-WP-PROV2 m1: 22
  chunks of 32 cells and two of 8, c00011 and c00023; 22·32 + 2·8 = 720].
- WP-GF's census gives element (1,1) 0 residue cells of 720.
- None is listed in `superseded.tsv`, whose 20 rows are c00024–c00043.
- Every one's `meta.engine` equals `config.engine`.

So all 24 are accepted under the stricter reading, and WP-GF §4.3's [R-WP-PROV2 n1: §5's] whole-chunk recomputation of
c00000 (41 of 41 arrays bit for bit) is the computed witness for that route. The chunks of element (1,2) now in the
store (c00024–c00044) are the gf rewrites. The v1 copies they replaced are refused wherever they appear (below).
1477e3e6 is therefore accepted for exactly c00000–c00023 and for no other chunk.

**Damaged copies** (provider selftest §19, 90/90). Each damage is refused with kind `engine`:
- p1A's superseded v1 copy of c00024 put back with its own `.sha256` (24 residue cells; listed in `superseded.tsv`).
  R-WP-PROV's own `old-chunk` damage was *served* by the frozen provider.
- The same with `superseded.tsv` removed: the census alone refuses it.
- c00030 relabelled as written by 1477e3e6: element (1,2) has residue cells.
- c00030 by 15288c29 without `gf_md5`.
- c00005 whose engine record differs from the run's (one file, k3b.py).
- c00005 by a wpd.py outside the accepted set (acca2d4e, the pilot's).
- c00005 recording no wpd.py.
- A level-1 chunk by 1477e3e6.
- With the census not as pinned, every v1 chunk.
- A gphi record of element (1,2) written before the fix.
- A cpl sidecar and an L4 record without `gf_md5`.

Each refusal has a control that passes: the same level-1 chunk by 15288c29 with gffix is served; gffix chunks are
still served under a bad census; the (1,2) gphi record with WP-GF's block is served; the sidecar and L4 record with
`gf_md5` are served.

## 6. Item 6 (m11): W-L2's final W through the provider

**The run.** `tools/consumers2.sh WL2_p1A_build WL2_p1A`. It runs `cons/wl2/wdrun2.py` on W-L2's adopted final variant
`ad_wpf`, with the inputs copied into `out/pass_0/WL2_p1A/`: `var1_ad_wpf.json`, `sel_ad_wpf.npz`,
`o2cov_s1_A_base.npz`, `zeta0_t1e-06.npz` and `zeta1_ev_lJ.npz`. The settings:
- through `drun.sh` as `pass_0/WL2_p1A_build` and `pass_0/WL2_p1A`, each bound to the p1A copy's digest;
- `WPPROV_STORE` = the p1A copy, case 1A, hybrid (`WPPROV_PURE` unset);
- s1 from `s1_dump.json`;
- its own build: a store run never uses W-L2's stub build cache.

**Why it ran in two jobs.** All four cores are taken by p1A's workers (nice 5) and the reference rerun, so a nice-19 job
of mine gets 7–14 CPU-s a minute. W-L2's run costs about 842 CPU-s with the stub's cached build, and a fresh build adds
about 180–280 CPU-s. As one job that is close to or past the 100-minute limit. So `tools/patch6.py` gives wdrun2.py an
optional store-bound build cache (53350fa6 → 818db39d):
- With `WD_STORE_CACHE=1`, a store run's build is cached under the sha256 of everything it depends on: the store
  digest (the digest drun records), the incomplete count, the case, pure or hybrid, `WPPROV_EXPECT`, the s1 file's id
  and exact value, the build tag, and the md5s of `wpfrun.py`, `wdproved.py`, `wdrun2.py`, `storeprov.py` and
  `adapters.py`.
- `WD_PHASE=build` stops after the build.
- The result records `build_cache` (path, sha256, key and what it is the key of).
- [R-WP-PROV2 m13: the key leaves out the input files (cover, ζ₀, ζ₁, selections) and the PORT-B modules the build
  imports; compare the build's sha256 with its record as well.]

`tools/test_patch6.py`: 8/8 (`prov_p1A2/logs/test_patch6.log`).
- The key is the same for the same inputs, and the same for an identical copy of the store (the digest is of content,
  not of path).
- It changes with another s1, with pure instead of hybrid, with one chunk made incomplete in a scratch copy, with
  another build tag, and with changed code.
- `WD_PHASE=build` without the cache is refused (exit 3) before any build.

Without `WD_STORE_CACHE` nothing changes.

**Phase 1** (`pass_0/WL2_p1A_build`, 02:22–02:44Z): rc 0, store digest d37aefc588d0a019 before and after. The build is
cached as `build_s1_A_zeta0_t1e-06_yf1e-06_cvbase__prov_746d0fac99b42842.pkl` (228,782,496 bytes, sha256 592f937d…),
taking 177.7 CPU-s with VmHWM 805 MB.

**Phase 2** (`pass_0/WL2_p1A`, 02:44:32–03:39:15Z). It restored the build from the store-bound cache (the log prints
`build restored from …__prov_746d0fac99b42842.pkl (24921 cover cells)`), then ran W-L2's query, the five REF steps, the
points and nodes, and the deep query. At 376.8 CPU-s it wrote its partial record
`out/pass_0/WL2_p1A/wdv_ad_wpf_part.json` (md5 d5605782, sha256 f5ddba2e9a41eb1b…), and `wdv_ad_wpf_ref.json` beside it
(md5 8a8c76cc).

I stopped it at 03:39:15Z, at 405 CPU-s, inside the final covq query. It was getting 7 CPU-s a minute (measured over one
minute at 03:37Z). The final query costs about 479 CPU-s by W-L2's own record, so it would have needed about 68 more
minutes, past the job's 5,900 s limit at 04:23Z, and the one job slot was needed for G. drun recorded rc 241 and NO
OUTPUT, with the store digest d37aefc588d0a019 before and after, so `moved: false` (`out/pass_0/WL2_p1A.digests.json`,
md5 51071bcb). The process was mine: wdrun2.py under my own drun.sh.

**The figures, through the provider beside the stub.** Every value is FLOAT, the label wpfrun prints for a hybrid run
(the build log prints `status FLOAT`). [R-WP-PROV2 m21: the partial record itself carries no status, s1 or store
account; the label is the log's.] The stub column is W-L2 run 1, which equals W-L2's adopted record bit for bit (item
2). Both runs read the s1 file `s1_dump.json` and print `W-L2 s1 used: 8586222425339459/73786976294838206464`.

| W-L2 ad_wpf figure (log10 W) | stub | p1A copy, hybrid | provider − stub | stub − F stub | provider − F p1A |
|---|---|---|---|---|---|
| query | 11.435774 | 11.730099 | +0.294324 | −0.492724 | −0.591823 |
| REF 1 (cover 24950 / 24966) | 11.441876 | 11.722616 | +0.280740 | −0.486622 | −0.599305 |
| REF 2 (cover 25004 / 25021) | 11.431354 | 11.722058 | +0.290704 | −0.497144 | −0.599864 |
| REF 3 (cover 25177 / 25319) | 11.418455 | 11.715433 | +0.296978 | −0.510043 | −0.606489 |
| REF 4 (cover 25846 / 25977) | 11.412204 | 11.714308 | +0.302105 | −0.516294 | −0.607614 |
| REF 5 (cover 28923 / 27462) | 11.411552 | 11.714308 | +0.302756 | −0.516946 | −0.607614 |
| points (floor) | 11.412880 | 11.668607 | +0.255727 | −0.515618 | −0.653315 |
| points after REF (floor) | 11.358767 | 11.669844 | +0.311077 | −0.569731 | −0.652078 |
| nodes after REF (floor) | 11.328491 | 11.633350 | +0.304859 | −0.600007 | −0.688572 |
| deep (QTOL 0.0005, QMAX 30) | 11.406814 | 11.688213 | +0.281399 | −0.521683 | −0.633708 |
| final covq | 11.402180695328438 (adopted; not reproduced here) | not reached | — | — | — |

The full binary64s through the provider: query 11.73009857048117 (0x1.775cf7ad6255dp+3), deep 11.68821347544667
(0x1.7605d84436b7ep+3).

**Beside F's W.** F through the provider on the same copy, at the same s1 file, gives log10 W = 12.321921895471224
(FLOAT; item 2, bit for bit with F's adopted store run). So:
- F's W rises by 0.393 decades from stub to provider (11.928497971430534 → 12.321921895471224);
- W-L2's figures rise by 0.256 to 0.311 decades;
- W-L2's deep query through the provider stands 0.634 decades below F's W through the provider, against 0.522 decades on
  the stub. [R-WP-PROV2 m12: the output field `vs_WPF` compares with the hard-coded stub F even in provider runs; this
  table is right, that field is not.]

All of that is computed, from FLOAT figures. "points" and "nodes" are W-L2's floors: by wdrun2's own definition no finer
query with this cover and these choices can take W below them, except that the points are a sample. Through the provider
the cover figure (deep 11.688213) sits 0.018 decades above the points floor after REF (11.669844).

**What this does not give.** W-L2's final W is its final covq query, and that was not reached here. I do not estimate
it: the covq query changes the order-2 setting, and with it the floor. Two things remain:
- a rerun of `WL2_p1A` with `WD_STORE_CACHE=1`, which restores the build from the cache in a few CPU-s and then needs
  about 377 CPU-s to the deep query and about 480 more for the final query, so about 860 CPU-s in all;
- at the rate a nice-19 job gets here, that does not fit one 100-minute job, so it needs a quieter machine or a split
  after the REF steps, which wdrun2 does not offer now.

The 229 MB cache was deleted after the run, with its sha256 592f937d… recorded. `WL2_p1A_build` rebuilds it in about 178
CPU-s, under the same key if nothing it depends on has changed.

## 7. Item 7 (n2, n3, n4)

- **n2** (rundigest on an empty `.sha256`). R-WP-PROV's `rundigest.py` (a50d1114) is installed unchanged. hbind's
  selftest checks the fix holds: an empty and a whitespace-only `.sha256` are each listed under `incomplete`, without
  a crash and with the digest unchanged, and `rundigest.py` exits 0 on that run. 3 checks of the 37.
- **n3** (the planner naming a parent whose stored letter is +∞). `prov/planner.py` (e2e77798 → 781c86bd) reads the
  parent's letters from the chunk (`parent_letters`): +∞ is kept, and NaN and −∞ are refused. The provider selftest's
  section 19 shows four things:
  - a p1A-copy parent with L2 = +∞ gives 8 children with `pq` L2 = +∞;
  - the other letters are as stored;
  - the original planner refuses the same parent (`quantity`), which is the negative control;
  - a NaN letter is still refused.
- **n4** (`set_id` independent of file paths). The set is hashed without its path fields. hbind's selftest binds once
  in place and once from another directory, with the store, case, H output and digests all copied: the set_id is the
  same. A changed sha256 changes it, and a changed path does not.

## 8. Item 8: the contraction tool

**Built: `prov/contract.py`, read only.** For every cell of every level L ≥ 1 (or `--level L`) it reports, per
quantity, the following columns. The quantities are the letters L1–L3 (Λ₁–Λ₃) and LR0–LR3 (Λ^R_0–Λ^R_3), plus every
1-d numeric key of the cpl and cpf2 sidecars when the run has them.
- `child_over_parent`: the child's stored upper end over its parent's. Stored letters are min(own, parent's), so this
  is ≤ 1.
- `child_raw_over_parent`: the chunk's `q_raw` over the parent's, which is the contraction itself.
- `child_over_point`, `child_raw_over_point`, `parent_over_point`: each over the point value at the child's centre
  (letters only).

Each column gets n, the non-finite count, and min, 10 %, 50 %, 90 % and max.

The point value comes from the engine's float path. It is wpd's own `letters.cell_letters`, the code wpd's workers
run, on the zero-width cell [c, c] after `gf_install` and `domain`, with the Taylor-model order set to 1. Order 0 fails
because `tmk.var` has no linear monomial at K = 0 (KeyError (1,0,0)). At zero width the linear terms vanish. The value
is therefore the float value at c with its rounding radius: FLOAT.

The engine files must equal the run's `config.engine`, as wpd's `work` requires. Otherwise the point column is refused
and the report says so; it is never guessed. Chunks are read only when their `.sha256` matches. Nothing is written into
the run and no claim is taken.

**Selftest** (`contract.py selftest WPD RUN [--max-points N]`). On a real store with a level 1 it checks:
- every letter's child/parent ≤ 1;
- the L2 median recomputed by hand;
- the point values lie at or below the children's upper ends (child/point ≥ 1), when points are asked.

The negative controls run on a copy: a damaged chunk is refused, an engine record that differs refuses the point
column (the stored ratios are still reported), and a run without level 1 is refused.

**On a real level 1.** The store is `S/wpprov2/rwpd_s1`, a copy of R-WP-D's harness store `S/rwpd/runs/s1`:
- mode prov, K = 3, N = 5, tol 0.47;
- level 0: the 4 cells of WP-D's pilot chunk L00/c00234;
- level 1: wpd's own REFINE split the one hot cell into 8 children, and wpd's own workers computed them in two chunks
  (`chunks.log`: L01/c00000 199.0 CPU-s, c00001 265.3 CPU-s).

So it is a real level 1, refined and computed by wpd itself. It is not p1A's engine and has no sidecars. The engine is
`S/wpprov2/eng_rwpd`: `S/wpd/wpd.py` (4549e84f) with the engine tree, every md5 equal to the run's `config.engine`, as
the point column requires.

**`contract.py selftest eng_rwpd rwpd_s1 --max-points 1`: 6/6** (`logs/contract_selftest_rwpd_s1_pts.log`, md5
4812bda8). The point at one child cost 226.0 CPU-s (VmHWM 210 MB). Without the point column the same selftest is 5/5 in
0.3 CPU-s (`logs/contract_selftest_rwpd_s1_nopts.log`).

The figures, over the 8 children of 1 parent. Ratios of stored values are computed. The point columns are FLOAT: the
point value is the engine's float path at the child's centre, at one child. [R-WP-PROV2 m19: the point column takes the
first m cells in plan order; m20: contract.py has no k₃ column and no strip/beside/interior split, so it is not the
instrument of K3-DEC's decision, which is K3-DEC's own `tools/contraction.py`.]

| letter | child/parent (stored): min / median / max | child/point | parent/point |
|---|---|---|---|
| Λ₁ (L1) | 0.7077 / 0.7518 / 0.8013 | 1.110 | 1.542 |
| Λ₂ (L2) | 0.4807 / 0.5107 / 0.5417 | 1.118 | 2.319 |
| Λ₃ (L3) | 0.3292 / 0.3572 / 0.3885 | 1.205 | 3.653 |
| Λ^R_0 (LR0) | 0.4469 / 0.6600 / 0.9019 | 1.893 | 4.235 |
| Λ^R_1 (LR1) | 0.7463 / 0.7935 / 0.8443 | 1.125 | 1.490 |
| Λ^R_2 (LR2) | 0.5605 / 0.5958 / 0.6327 | 1.125 | 2.000 |
| Λ^R_3 (LR3) | 0.3749 / 0.4141 / 0.4578 | 1.234 | 3.285 |

The raw ratios (`q_raw` over the parent) equal the stored ones at every child here: no child's own enclosure was above
its parent's, so min(own, parent) never bit. Read plainly:
- one bisection level takes Λ₃ to about 0.36 of its parent and Λ₁ to about 0.75;
- at the child measured, the stored upper end is 1.11 to 1.23 times the float value at its centre (1.89 for Λ^R_0),
  where the parent's was 1.49 to 4.24 times.

`child_raw_over_point` is reported for Λ₁–Λ₃ only, as the code stands; for Λ^R_k the raw and stored values are equal
here, so `child_over_point` carries it.

**The cpl and cpf2 columns.** rwpd_s1 has no sidecars, and no store here has a level 1 with them: the pilot's level 1
is planned but not computed (§9). So `prov/test_contract_sides.py` checks those columns on a scratch copy of rwpd_s1,
whose chunks get `.cpl` and `.cpf2` sidecars in the frozen modules' layout (`id`, `meta`, one value per cell, a
`.sha256`), with synthetic values chosen so the answer is known. **6/6** (`logs/test_contract_sides.log`, 0.2 CPU-s):
- cpl child/parent is exactly 0.5 at all 8 children, and cpf2 is exactly 0.25;
- the letters' ratios are unchanged by the sidecars;
- a column that is not one value per cell is left out;
- negative control: a sidecar off its `.sha256` is not read, and its chunk's 4 children count as non-finite, never as
  values;
- a run without sidecars reports letters only.

**Cost of the point column (estimated).** One point cost 226 CPU-s, about what a whole 4-cell chunk of the same engine
costs (199–265 CPU-s). So most of the cost is per call (jets and background), not per point, but how it grows with
more points in one element was not measured. On p1A at about 7 CPU-s a minute, a few points per element is the
practical size; `--max-points` sets it.

## 9. Item 9 (m7, m8): refine-named

**Built: `prov/refine_named.py`.** It is a separate program. It imports the run's wpd.py by path and uses wpd's own
`levels_present`, `refined_marks`, `read_level_store`, `bisect`, `flags`, `domain` and `write_level`. wpd.py is not
changed: the pilot's copy, `S/wpprov2/eng/wpd.py`, is 042da6c7 before and after.

The program checks first, and writes nothing on a refusal. It refuses when:
- wpd.py is not the run's recorded one (config `engine`, a `wpl4` entry) and not WP-GF's 15288c29;
- there is no DONE.json, or a claim is held;
- a plan or chunk is missing or fails its checksum;
- a registered extra or an L4 record is missing on any written chunk;
- the next level already has files;
- `--from-plan` gives a plan that is not what wpd writes for its parents;
- the store is production and `--live` is not given;
- a named cell is not a leaf, is named twice, or is out of range.

The rules are R1–R6 as R-WP-PROV corrected them:
- R1: only leaves.
- R2: wpd.bisect's children, kept by wpd.flags for some case of the run.
- R3: level max + 1; `plev`, `parent`, and `pq` from the parent's complete chunk, with +∞ allowed.
- R4: wpd.write_level, read back and compared with the plan computed in a scratch directory.
- R5: printed as lines for the owner, not run. The addq passes are listed in the order the extras were registered
  (cpl, cpf2, ax), because ax reads cpl and cpf2. The first version sorted them (ax, cpf2, cpl); P10 below catches
  that, and fails on that version.
- R6: DONE.json is renamed `DONE.json.named_Lnn_<time>` and **never restored**. Only `--undo` puts it back, and only
  before any chunk of the level exists. It refuses if wpd has written a DONE.json since.

Every action appends a JSON line to `RUN/refine_named.log`.

**Selftest: 21/21** (`prov_p1A2/logs/refine_named_selftest.log`, 7.8 CPU-s) on a mock prov store driven by wpd's own
`next`, `work` and `refine`. It checks:
- N1–N11 refusals: no DONE, claim held, cell outside, named twice, other wpd.py, production without `--live`, damaged
  chunk, plan not wpd's, no DONE while the level is unfinished, undo after chunks, a refined cell named again;
- P1–P9: dry run writes nothing; the planner's plan is written through write_level; DONE is set aside; `next` hands out
  the new level; undo before any chunk; again after undo; wpd's REFINE writes its own DONE with the old one kept aside;
  the provider's tiling check accepts the refined store; a +∞ parent is accepted;
- P10: R5's addq lines come in registration order. On `refine_named.py.7bac766f` P10 fails, which is the negative
  control (appended to the log).

**End to end on the pilot (not p1A).** This was done on the pilot `S/wpprov2/pilot/pq`, a scratch production store of
one cell: the tB2 plan's cell 200, element (2,1), chunk size 2. It runs on the engine tree `S/wpprov2/eng`, whose wpd.py
is WP-GF's `wpd_l4_gf.py` (042da6c7) and whose worker is WP-L4's, as WP-L4's MD5SUMS names them. Every step went through
`tools/postpass.sh`, which refuses any path under `S/wpdp` and runs the frozen modules read only from their own
directories.

- **Pass 0: done.** The long run was started once, at 23:01:27Z, and the other items were worked on while it ran.
  - wpd's own worker computed level 0 (262.7 CPU-s, VmHWM 124 MB), and wpd's REFINE wrote DONE.json `complete: true`.
  - The post-passes followed, in the order WP-GF, R-WP-CPF2 and R-WP-AX give for p1A, each repeated to 0 chunks and
    each checked:
    - cpl addq with `S/cplmod_p1A` (27.3 CPU-s; cplcheck 0 problems);
    - WP-L4's enable, then its L4 job, run by the worker (1,157.8 CPU-s for the one cell; VmHWM 105 MB; failed 0);
    - cpf2 addq with `S/cpfmod2gf_p1A` (40.1 CPU-s; cpfcheck2 0 problems, gf 1e5294a6, wpd 042da6c7);
    - ax addq with `S/axmod_p1A` (axcheck_fix and axcheck 0 problems);
    - then wpd verify (0 problems; L4 complete and consistent).
  - precheck: READY.
- **refine-named, live: done.** At 00:49:18Z, `--leaf 0,0` named the one cell (`logs/rn_live.log`).
  - wpd.write_level wrote `levels/L01.npz`: 8 children in 4 chunks, 0 dropped, sha256 385fbc5847d609af… (equal to
    its `.sha256`).
  - DONE.json was set aside as `DONE.json.named_L01_20261213T004918Z`.
  - precheck then said NOT READY (no DONE.json), as it must.
  - wpd's own `next` hands out level 1: it printed `WORK 1 0`. Because `next` also claims, I removed that claim
    directory at once; the pilot is mine.
  - The live run used the first version of the program, c80c4de7. Putting back the one R5 text line that changed in
    7bac766f gives c80c4de7 exactly (md5 measured), so that version differs from the current ef85a4db only in R5's
    printed text and order and in the P10 test. The plan-writing code is the same. Its printed R5 lines came in the old
    sorted order; the post-passes follow `postpass.sh`'s order regardless.
- **Level 1's chunks: not computed.** Level 1 is 8 children. A child costs about what the level-0 cell cost (262.7
  CPU-s), so the level is about 2,100 CPU-s of letters (estimated). At the 7–14 CPU-s a minute a nice-19 job got here
  that is 2.5 to 5 hours. Under the one-job rule it would also have kept the consumer runs of items 2 and 6 off the
  machine. So the run has not been taken past refine-named's level. The level-1 post-passes, the provider's tiling check
  on the refined pilot, and the contraction tool on it follow from that (§12). L4 is enabled for level 0 only
  (`l4.levels: [0]`), so level 1 has no L4 jobs [R-WP-PROV2 m7: false for wpd 042da6c7 — `next` hands out an L4 job for
  every chunk of every level present, and a level outside `l4.levels` takes its records from the parents].

## 10. The run plan, updated (R-WP-PROV §3 with m2–m9 and m11 closed)

[R-WP-PROV2: superseded by the review's §11. Faults of this table: step 1a joins K3-DEC §7 step 1 and the check after
the post-passes and offers a retol K3-DEC forbids there, with no check that sees an addq (M5); the plan never names
K3-DEC §7, the post-pass order or the float budget check, and step 4 sits inside the pass (m8); G's row constants are
bound nowhere (M6); 2b types K₃ (m15); 2c blocks steps 6–9, which wait for SLAB-G and the evaluator's wpp dump at 𝔰₁^Ξ
(m16); the drun calls do not set `WPPROV_HOME` (m17); 5b's result is bound into nothing (m14); `WPPROV_CASE`'s default
1A is compared with no consumer's own case (m22; every command sets it); the post-DONE passes and the float budget check
come before step 1a.]

**Conventions.**
- `RUN = S/wpdp/runs/p1A` (the owner's live store), `P = S/wpprov2/prov_p1A2` (or wherever it is installed),
  `H = S/rwph/code_fix/wph`, `E = S/wpgf/patch` (wpd.py 042da6c7 and its engine tree), `k` = the pass number, and
  `O = $P/out/pass_k`.
- Each pass has its own directory `O`, which must not exist when the pass starts. Digest names are `pass_k/NAME`, and
  drun refuses to overwrite any of them.
- Every command runs through `job.sh` or `drun.sh`, one at a time, with `free -m` above 4,000 MB.
- The provider takes no claim and writes nothing under RUN. The exception is step 4, which is the owner's.
- If any digest moves between steps 5 and 9, the pass is abandoned and repeated from step 1a as pass k+1.

| step | precondition | command | check | writes | undo |
|---|---|---|---|---|---|
| I | a reader accepts WP-PROV2's copy | run in place, or `cp -r $P DEST` and set `WPPROV_HOME=DEST` | `cd $P && md5sum -c code.md5`: every line OK | — (or DEST) | `rm -r DEST` |
| 0 | I | `prov/selftest.py` (with `WPPROV_P1ASNAP` = a copy of p1A's complete level-0 chunks); `cons/wph/hbind.py selftest`; `cons/wph/h_conv.py selftest`; `prov/s1file.py selftest`; `prov/precheck.py selftest`; `prov/refine_named.py --selftest $E SCRATCH`; `tools/drun_test.sh`; `tools/test_patch6.py`; `prov/contract.py selftest ENG1 RUN1 --max-points 1` (RUN1 a store with a computed level 1, ENG1 its own engine: here `S/wpprov2/rwpd_s1` and `eng_rwpd`, about 230 CPU-s); `prov/test_contract_sides.py RUN1 ENG1` | 90, 37, 14, 19, 15, 21, 8, 8, 6 and 6 checks with 0 failed | `$P/test`, SCRATCH, logs | `rm -r $P/test SCRATCH` |
| 1a | the owner says the workers have stopped | `mkdir $O` (refused if it exists); `prov/precheck.py $RUN --json $O/precheck.json` | READY, exit 0: DONE.json `complete: true`, `hot: 0`; refine.log's last line = DONE.json without `complete`; no claim held; plans match their `.sha256`; DONE's level is the last; cpl, cpf2, ax registered; L4 on. If NOT READY on `complete`, the owner runs `wpd.py retol RUN thr --maxlev N` and the workers go on: nothing below is run | `$O/precheck.json` | `rm -r $O` |
| 1 | 1a READY | `prov/storeprov.py check $RUN > $O/check.json`; `prov/rundigest.py $RUN --out $O/digest.json` | cover complete; census only `served` for let, cpl, cpf, ax, l4; `engines`: every chunk `gf` or (level 0 only) `v1-residue-free`, `engine_refusals` empty; gphi 4/4 and cf 4/4 served; `incomplete` empty. D_k := the digest | `check.json`, `digest.json` | delete both |
| 2 | 1 | `prov/storeprov.py k3 $RUN 1e-05 θ s_b > $O/k3_<row>.json` for every H row | finite; at (10⁻⁵, 11/16, 3·10⁻⁴), equal to the largest stored k3_1A and below 21,332.03 | `k3_*.json` | delete |
| 2b | 2 | `prov/s1file.py make-h $O/s1.json --case 1 A --k3-source $O/k3_sflat.json --store-digest D_k -- 0.2 K3 0.0003 0.001875 0.00022499683598199398 6` | `prov/s1file.py show $O/s1.json` loads it: `.sha256`, id, H-run digest, s1 = the largest binary64 ≤ H's 6-digit decimal, h.s1_choice rerun on the recorded arguments, h's conditions at s1 | `s1.json`, `s1.json.sha256` | delete both |
| 2c | 2b; SLAB-G's dump at s1^Ξ (**not produced: §12**) | none of its own: steps 5–6 pass `WPPROV_S1=$O/s1.json` | each consumer prints `NAME s1 used: p/q = … from $O/s1.json [sha256, id, H run …]; NOT equal to the dump's k_s1`; G exits 3 if SLAB-G's dump is not at that s1 | — | — |
| 3 | 1 | E as in R-WP-PROV: `e_run.py 1A 1 --prov store --pure`, then hybrid and depth 2, into `$O/e_*.json` | as R-WP-PROV step 3 | `$O/e_*.json` | delete |
| 4 | 3; **the owner** | `prov/planner.py $RUN $P/plans/pass_k --box …` (new directory); then the owner runs `prov/refine_named.py $E $RUN --from-plan $P/plans/pass_k/Lnn.npz --live --dry-run`, then the same without `--dry-run`; the workers; every registered addq in registration order (cpl, cpf2, ax), each repeated to 0 chunks, with its check (R5); WP-L4's jobs; then back to 1a as pass k+1 | planner: plan accepted by the tiling check. refine_named: the plan it writes is the planner's (`same_plan`); it prints the level, children, chunks and the DONE.json set aside, and logs to `RUN/refine_named.log`. After the level: precheck READY with the new level last | `$P/plans/pass_k`; in RUN: `levels/Lnn.npz`, `DONE.json.named_Lnn_<time>`, `refine_named.log`, then the workers' chunks | plan: delete. Level: `refine_named.py $E $RUN --undo Lnn`, **only before any chunk of Lnn exists** (it removes the plan and puts DONE.json back). After that there is no undo: wpd has no removal |
| 5 | 1–2c; D_k | `cd $P/cons/wpf; $P/drun.sh $RUN pass_k/F $O/F/wpfrun_s1_A.json pass_k_F.log 5400 env WPF_OUT=$O/F WPPROV_STORE=$RUN WPPROV_CASE=1A WPPROV_PURE=1 WPPROV_ACCT=$O/F/acct.json WPPROV_S1=$O/s1.json python3 wpfrun.py 1 A` | rc 0, `moved: false`, before = D_k; `output_sha256` is the sha256 of `wpfrun_s1_A.json` (F's W); `fell_back` empty; F prints s1 from `$O/s1.json` | `$O/F/`, `$O/F.{digests,before,after}.json`, `logs/pass_k_F.log` | delete them |
| 5b | 5; `$O/WL2/` holds W-L2's inputs (o2cov base, ζ₀, ζ₁, `sel_ad_wpf.npz`, `var1_ad_wpf.json`) | `cd $P/cons/wl2; $P/drun.sh $RUN pass_k/WL2 $O/WL2/wdv_ad_wpf.json pass_k_WL2.log 5900 env WPF_OUT=$O/WL2 WPPROV_STORE=$RUN WPPROV_CASE=1A WPPROV_PURE=1 WPPROV_S1=$O/s1.json python3 wdrun2.py $O/WL2/var1_ad_wpf.json` (fresh build: a store or an s1 not the dump's never uses W-L2's own build cache). If one job would pass 100 minutes, run it in two: first `pass_k/WL2_build` with OUTPUT `$O/WL2/wdv_ad_wpf_build.json` and `WD_STORE_CACHE=1 WD_PHASE=build` added, then `pass_k/WL2` as above with `WD_STORE_CACHE=1` added | rc 0, `moved: false`, D_k (both jobs, if split); `output_sha256` is the sha256 of `wdv_ad_wpf.json`; `store_account.fell_back` empty; s1 printed. If split: the result's `build_cache.key` equals the build record's, `build_cache.of.store_digest` = D_k and `of.s1_id` = the s1 file's id | `$O/WL2/` (results; if split also `build_*__prov_<key16>.pkl`, about 229 MB), `$O/WL2*.json` | delete the results, the pkl and the digests (keep the inputs) |
| 6 | 1–2c; D_k | `cd $P/cons/wpp; $P/drun.sh $RUN pass_k/G $O/G.json pass_k_G.log 5400 env WPP_RW=0 WPP_OUT=$O/G.json WPPROV_STORE=$RUN WPPROV_CASE=1A WPPROV_PURE=1 WPPROV_S1=$O/s1.json python3 wpp_e2e.py ev/wppdump_… sg/<SLAB-G's dump at s1^Ξ> 50` | rc 0, `moved: false`, D_k; `output_sha256` is the sha256 of `G.json` (G's S_F, written atomically); G prints s1; the dumps' k_s1 equal to it | `$O/G.json`, `$O/G.*.json` | delete |
| 7 | 5, 6 | `cons/wph/h_conv.py $H/cases/1DA_form_cr1.json $O/h.json --store $RUN --scase 1A --s1 <s1 p/q> --F $O/F.digests.json --G $O/G.digests.json`; `h.py run $O/h.json $O/h_res.json` | no `store-moved`; `consumers` block with both outputs' sha256, values and s1; K₃ served for every row; 𝒢^ρ for all four elements; the hypotheses hold at the picked row | `$O/h.json`, `h.prov.json`, `h_res.json` | delete |
| 8 | 7 | `cons/wph/hbind.py bind $O/h.json $O/h_res.json --out $O/hset.json --store $RUN --input F=$O/F.digests.json --input G=$O/G.digests.json --s1-used F=<s1> --s1-used G=<s1>` | BOUND; D_k; s1 = s1^Ξ; `eps_sharp_is` = eps_bar (policy delta eps_bar) | `$O/hset.json` | delete |
| 9 | 8 | `cons/wph/hbind.py check $O/hset.json CERT --store $RUN`, per certificate | HOLDS, no NOTE | — | — |

## 11. Files and md5s

Every md5 below was measured when this report was assembled (`tools/filelist.py`). `prov_p1A2/code.md5` was
regenerated over every program of the copy: 240 files, the `.py` and `.sh` files, the kept originals
(`FILE.<md5[:8]>`, `.wl2orig`), `README.txt` and `vendor/`. It leaves out `p1Acopy`, `pilot`, `test`, `out`,
`logs` and `__pycache__`. **code.md5's own md5 is 50e9f35fe28499eefe4fb4110c11c690.** `cd S/wpprov2/prov_p1A2 && md5sum
-c code.md5` checks every line (exit 0 at assembly).

| file (under S) | md5 | what | before |
|---|---|---|---|
| `wpprov2/prov_p1A2/prov/s1file.py` | 3bb6742b8bad8e38a4253a0b0f49868d | step 2c: the s1 file (new) | — |
| `wpprov2/prov_p1A2/prov/precheck.py` | 30dee784ca80bb669c5782de06b5a68e | m6: how the run finished, before step 1 (new) | — |
| `wpprov2/prov_p1A2/prov/contract.py` | 30ac33e137c85835da7d28420341a5d2 | item 8: contraction tool (new) | — |
| `wpprov2/prov_p1A2/prov/refine_named.py` | ef85a4dbe5f19114d3e12e5f5b17cae1 | item 9: refine-named (new) | c80c4de7, 7bac766f |
| `wpprov2/prov_p1A2/prov/storeprov.py` | 3fa407903b7e16d4c2aa5f4a57b0c172 | m9: engine binding; check reports engines | 81e6e73f (S/prov_p1A) |
| `wpprov2/prov_p1A2/prov/selftest.py` | b39773dc23f355aea7c37bf5d28f4b41 | section 19: engine and n3 tests | e2bc9ffe (S/prov_p1A) |
| `wpprov2/prov_p1A2/prov/planner.py` | 781c86bd5cd29f6f9d33ac54ceffedf5 | n3: +inf parent letters | e2e77798 |
| `wpprov2/prov_p1A2/prov/rundigest.py` | a50d1114e553c807dffb27e5b4127a7c | R-WP-PROV's, unchanged | a50d1114 |
| `wpprov2/prov_p1A2/vendor/d5_residue.npz` | ab1e3bc710247c8bbdba3cbc11670da2 | WP-GF's residue census (= S/wpgf/diag/d5_residue.npz) | — |
| `wpprov2/prov_p1A2/cons/wph/h_conv.py` | 78dcf05e5c140ae7fa79063c765e0629 | m3 | 0707b3a1 |
| `wpprov2/prov_p1A2/cons/wph/hbind.py` | f15ced58401112cd3013a1231969802e | m3, n4 | 318d04ce |
| `wpprov2/prov_p1A2/drun.sh` | 8343db353a779605d763b3dcf576344d | m6: pass_k, never overwrites | 83586c13 |
| `wpprov2/prov_p1A2/job.sh` | 2d08820dc749754ab345e6ac883ebf36 | path pointed at the copy | 4d33b1e3 (R-WP-PROV fix) |
| `wpprov2/prov_p1A2/cons/wpf/wpfrun.py` | 903f8356c5afaf8c388aacef948c2df7 | F reads the s1 file; WPF_OUT | 708dc04b |
| `wpprov2/prov_p1A2/cons/wl2/wpfrun.py` | 8639462ecec773eccdce30c00faa5074 | W-L2's reader of the s1 file; WPF_OUT | 37f736d7 |
| `wpprov2/prov_p1A2/cons/wl2/wdproved.py` | fb5871377e19faa0dca7f1379431885d | an s1 file replaces each leaf s1 | 2d0d9f3e |
| `wpprov2/prov_p1A2/cons/wl2/wdrun2.py` | 818db39ddc1bdd8709019393a262a071 | cache rules, s1 and store account recorded; store-bound cache | 4cd24773, 53350fa6 |
| `wpprov2/prov_p1A2/cons/wpp/wpp_e2e.py` | 30fd2b4b3ff91c6737e1fea875b3f91a | G: s1_check, WPP_OUT | 2255cebf |
| `wpprov2/prov_p1A2/README.txt` | bb7ff23ade66b8e410ec376b2262bd2c | WP-PROV2 paragraph appended | README.txt.prov_p1A |
| `wpprov2/prov_p1A2/code.md5` | 50e9f35fe28499eefe4fb4110c11c690 | every program of the copy | — |
| `wpprov2/tools/patch2c.py` | 8cfdf9edb07f16b2a8cf19344e1b6e9b | step 2c consumer edits (exact, md5-asserted) | — |
| `wpprov2/tools/patch6.py` | f2e53d9c89d8c32ef3903453ebe5d7aa | item 6: wdrun2's store-bound cache | — |
| `wpprov2/tools/test_patch6.py` | 1c60c433a0936f6f47ec52da7a77f0af | patch6's tests | — |
| `wpprov2/tools/consumers.sh` | 6909d71f3e71b2ee2e9ad681261efe7f | the consumer runs (F, G, WL2) | — |
| `wpprov2/tools/consumers2.sh` | 00d4da546295207da13e924296e9943c | the same with the split WL2_p1A steps | — |
| `wpprov2/tools/cmp2c.py` | f7283242483c6d4cb79a20fb6a45889f | bit-for-bit comparison with the adopted figures | — |
| `wpprov2/tools/drun_test.sh` | a169f2d1f66a3d5f905a865cd77eb6b6 | drun's tests | — |
| `wpprov2/tools/postpass.sh` | 478b851bb952a7d0993a045f21bd0ae7 | the pilot's worker and post-passes | — |
| `wpprov2/tools/cutl0.py` | a649019f43dc9c5992ca8dc4b81b0b28 | the pilot's one-cell level-0 plan | — |
| `wpprov2/tools/q1.sh` | da5647209713b2b0d73fcd0220eb9e1d | pilot steps (precheck, refine-named dry and live) | — |
| `wpprov2/tools/filelist.py` | 6c725985890bce2beb90c40b301494ea | this table and code.md5 | — |
| `wpprov2/tools/assemble.py` | 23a11c5265185595619903eead2e8fb3 | puts this report together | — |
| `wpprov2/tools/mkfiles.sh` | c7e2f03b4a56806aa32157b467b83b3d | section 11: code.md5, then this table | — |
| `wpprov2/tools/cmpg.py` | 7ce4c374ed0713547528e28147a8a55c | G against WP-PROV's adopted G output, every leaf | — |
| `wpprov2/prov_p1A2/prov/test_contract_sides.py` | 331c276b516578eb7898dd0b634f5f88 | contract's cpl and cpf2 columns (synthetic sidecars on a copy) | — |
| `wpprov2/eng/wpd.py` | 042da6c7cdcf7400e995ce37e05b01c0 | the pilot's wpd.py (= S/wpgf/patch/wpd_l4_gf.py) | — |
| `wpprov2/eng/run/worker.sh` | bf878311acd4ecb1282e448880646468 | the pilot's worker (WP-L4's) | — |
| `wpprov2/prov_p1A2/out/pass_0/s1_dump.json` | 0baff1171bf4cdbfbe1c0e8edbfa2802 | the s1 file at the dump value | — |
| `wpprov2/prov_p1A2/out/pass_0/s1_h_demo.json` | f51f8894eb8c3ce8789cf60493c83368 | the s1 file of a real H run (demonstration) | — |
| `wpprov2/NOTES.md` | a1f9991cd3d3fde4cbb0fa3fe49869d4 | notes, as at assembly (one line recording this report's md5 was appended after) | — |
| `wpprov2/prov_p1A2/out/pass_0/F/wpfrun_s1_A.json` | d3353e8dfc261f20fcc227cb0947fb2e | F through the provider, p1A copy, hybrid (step 5 output) | — |
| `wpprov2/prov_p1A2/out/pass_0/F.digests.json` | 1e0721fb9b343319766d64dea8817a2f | drun record of pass_0/F | — |
| `wpprov2/prov_p1A2/out/pass_0/F_s1h/wpfrun_s1_A.json` | fc0d78f03409840871f8b434593c8564 | F at the H-run s1 (moved) | — |
| `wpprov2/prov_p1A2/out/pass_0/F_s1h.digests.json` | c53aef95c4332de595423dedeecaabc1 | drun record of pass_0/F_s1h | — |
| `wpprov2/prov_p1A2/out/pass_0/F_stub/wpfrun_s1_A.json` | 134b4811d883751dac575694a340b226 | F on the stub | — |
| `wpprov2/prov_p1A2/out/pass_0/WL2/wdv_ad_wpf_part.run1.json` | 2af7542167d6668d1a45fad009729d9e | W-L2 stub run 1, partial record (OOM-killed in the final query) | — |
| `wpprov2/prov_p1A2/out/pass_0/WL2_p1A/wdv_ad_wpf_build.json` | a16b6cf5ba834df630287e80292e5437 | item 6 phase 1 record (build cache key and sha256) | — |
| `wpprov2/prov_p1A2/out/pass_0/WL2_p1A_build.digests.json` | 8e6b75faf5e72c8e4b72059fa8a7fd37 | drun record of pass_0/WL2_p1A_build | — |
| `wpprov2/prov_p1A2/out/pass_0/WL2_p1A/wdv_ad_wpf_part.json` | d56057821d2bbe0515624111841ccb48 | item 6: W-L2 through the provider, partial record | — |
| `wpprov2/prov_p1A2/out/pass_0/WL2_p1A.digests.json` | 51071bcbde957dee1da3df2dd2324c75 | drun record of pass_0/WL2_p1A (stopped in the final query) | — |
| `wpprov2/prov_p1A2/out/pass_0/G.json` | 6d8f54420abe8ffa26313ef5311e5e43 | G through the provider (step 6 output) | — |
| `wpprov2/prov_p1A2/out/pass_0/G.digests.json` | 36b0ebbdc1cb4963b9ffe74f30e042fc | drun record of pass_0/G | — |
| `wpprov2/prov_p1A2/out/pass_0/check_p1Asnap.json` | 0066fab463bc7715f9256f2c2c09e0b6 | item 5: storeprov check of the p1A chunk copy | — |
| `wpprov2/prov_p1A2/logs/selftest_prov_5.log` | 8f0b3fde866cd73e064a6c02a428d94b | provider selftest 90/90 | — |
| `wpprov2/prov_p1A2/logs/hbind_selftest.log` | 389fafd399c44bc231e0af7b37165e17 | hbind selftest 37/37 | — |
| `wpprov2/prov_p1A2/logs/h_conv_selftest.log` | 701869cb28ae111109a749557be4e88f | h_conv selftest 14/14 | — |
| `wpprov2/prov_p1A2/logs/s1file_selftest.log` | 8257d2a08bae1c17a905156445b35edc | s1file selftest 19/19 | — |
| `wpprov2/prov_p1A2/logs/refine_named_selftest.log` | 5f0fc16d1c7f9738d47776603226cd07 | refine-named selftest 21/21 and P10 negative control | — |
| `wpprov2/prov_p1A2/logs/test_patch6.log` | e6d135e251a71fd4eff4d88079577cb8 | patch6 tests 8/8 | — |
| `wpprov2/logs/precheck_selftest.log` | cb86fff46df8ae88b3c2dde75f295d3d | precheck selftest 15/15 | — |
| `wpprov2/logs/drun_test.log` | 25c8e5ca2713888d27a86077651163c7 | drun tests 8/8 | — |
| `wpprov2/logs/contract_selftest_rwpd_s1_nopts.log` | fbebae40d15feca9d93b201ba40b70fb | contract selftest, no point column | — |
| `wpprov2/logs/contract_selftest_rwpd_s1_pts.log` | 4812bda8f5abc6cc2649a50cf3fff114 | contract selftest with the point column | — |
| `wpprov2/logs/test_contract_sides.log` | db1eecf42449379ea80aa9aec243560b | contract sidecar test 6/6 | — |
| `wpprov2/logs/cmpg_G_p1A.log` | d25e7f4521b604635164def30299b733 | G through the provider: 644 leaves, 0 differ | — |
| `wpprov2/logs/rn_live.log` | be9e059595df00ded08b8f0b711f4c3a | refine-named live on the pilot | — |
| `wpprov2/pilot/pq/levels/L01.npz` | 882024550da383d29a0d9f91da88f8dd | the pilot's level 1, written by refine-named through wpd.write_level | — |
| `wpprov2/pilot/pq/refine_named.log` | 53ef783708f798330a8d9034bba35660 | refine-named's record on the pilot | — |
| `wpprov2/eng_rwpd/wpd.py` | 4549e84f8fab6e04c31b537c61fb194b | rwpd_s1's wpd.py (= S/wpd/wpd.py), for contract's point column | — |

## 12. What is left

1. **SLAB-G's dump at 𝔰₁^Ξ.** G forms nothing with s1. SLAB-G chooses s1 inside its own run (`S/slabg/ev/levelM_sg.py`,
   `_p23it`, lines 2527–2539: `S_S1M · min(s0/2, c*·κ/2, capv)`), and the dump G reads records it as `k_s1`, equal to
   the evaluator's. So G at a new s1 needs SLAB-G changed to take s1 from the file and then run, and the evaluator dump
   made at that s1. Neither is built here, because it is SLAB-G's code and not the provider's. Until then step 2c is
   complete for F, for W-L2 up to its final query (item 4), and for G at the dump's s1; at another s1, G's answer is a
   refusal: G exits 3 and names the dump it needs (§2). This is also why step 6 needs `sg/<SLAB-G's dump at s1^Ξ>`.
2. **𝔰₁^Ξ itself.** The H-route file here (`s1_h_demo.json`, 2.30939 × 10⁻⁸) uses WP-PROV's K₃ over the 29 chunks the
   p1A copy holds. That is a lower bound on the full store's K₃, so this file is a demonstration that the figures move
   and are labelled; it is not 𝔰₁^Ξ. The real file is made at step 2b, from step 2's K₃ on the complete store.
3. **The plan has not run on p1A.** p1A is live, and the brief forbids running anything against it. Every step was run
   on the p1A copy or on the pilot instead, as §2–§9 say.
4. **Consumer runs not made.** W-L2's final covq figure, twice, and G on the stub:
   - Through the provider (item 6): `tools/consumers2.sh WL2_p1A_build WL2_p1A` with its steps pointed at a new pass
     directory (drun refuses `pass_0/WL2_p1A` now, by design), about 178 + 860 CPU-s. Or a split after the REF steps,
     which wdrun2 does not offer.
   - On the stub through the s1 file (item 2): `tools/consumers2.sh WL2`, about 870 CPU-s, expected to give
     11.402180695328438 bit for bit as every earlier figure of that run did.
   - G on the stub: `tools/consumers2.sh G_stub`, about 640 CPU-s (adopted SF_o 14.560788566205085). G on the p1A copy
     already reproduces bit for bit through the s1 file.
5. **refine-named's end-to-end run past its own level.** On the pilot, refine-named wrote level 1 and set DONE.json
   aside (§9). These steps remain, in order, every one on the pilot (`W = S/wpprov2`):
   - `bash $W/tools/postpass.sh $W/pilot/pq work`, repeated until wpd's REFINE writes a new DONE.json. wpd's own
     workers compute the 4 chunks, about 2,100 CPU-s in all (estimated). The worker's timeout of 5,400 s loses at most
     the chunk in hand.
   - `postpass.sh … cpl`, `… cpf2`, `… ax`: the frozen modules' addq on level 1, each to 0 chunks, each checked. There
     are no L4 jobs at level 1. [R-WP-PROV2 m7: there are; see §9.]
   - `postpass.sh … checks` (wpd verify, progress);
   - `python3 $W/prov_p1A2/prov/storeprov.py check $W/pilot/pq --expect tB2`: the provider's tiling check on the
     refined store;
   - `prov/precheck.py $W/pilot/pq`: READY with levels [0, 1];
   - `prov/contract.py $W/eng $W/pilot/pq --json …`: the contraction of a level-1 child made by refine-named and wpd.
     That is also the first real test of contract's cpl and cpf2 columns: they are tested here only on synthetic
     sidecars (§8), and the point column on the pilot costs about 226 CPU-s per call (estimated from rwpd_s1).
6. **The looser engine reading.** The engine rule accepts v1 (1477e3e6) only on residue-free, unsuperseded level-0
   chunks. If the owner prefers WP-GF §1.3 alone ("every finite v1 value is a valid, looser bound"), that is one entry
   in `ENGINE`. On p1A as it stands both readings serve the same 24 chunks.
7. **R5's post-passes stay with the owner.** refine-named prints them; it does not run them on a live store.
