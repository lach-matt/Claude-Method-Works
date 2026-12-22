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
`F s1 used: 8586222425339459/73786976294838206464 = 0.00011636501258745998 (0x1.e811fb19ff643p-14) from …/s1_dump.json [sha256 9b9ca592…, id 1a1d68d1…, source evaluator-dump, H run —]; equal to the dump's k_s1`.

The reader refuses:
- an s1 above the evaluator's HMAX (0.000749989), because the dump's letters do not cover it;
- a pure store run (`WPPROV_PURE=1`) with no s1 file;
- a file off its `.sha256`, off its id, for another case, or whose H run does not reproduce.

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

Labels: every W and S_F value is FLOAT, the label each consumer prints for a hybrid or stub run. A "bit for bit" verdict
is computed: an exact comparison of binary64s.

**How the moved run is labelled.** F_s1h printed `F s1 used: 6979702996399571/302231454903657293676544 = 2.30939e-08
(0x1.8cc00bdbcf5d3p-26) from …/s1_h_demo.json [sha256 9413267ba0d19d40, id 588fda120eab5dc2, source h-run, H run
57ad86df85f0f6fa]; NOT equal to the dump's k_s1 0.00011636501258745998`. Its output records `s1_exact`, `s1_hex` and
`s1_used` (path, sha256, id, source, run digest, `equal_to_dump: false`).
h_conv refuses to read the file unless `--s1` equals that `s1_exact`, and hbind refuses unless `--s1-used F` equals it.

**G through the provider** (`pass_0/G`, 03:39:31–04:43:04Z): rc 0, store digest d37aefc588d0a019 before and after,
`moved: false`, `output_sha256` 8c6a024e397772cc… = the sha256 of `out/pass_0/G.json`, which G wrote atomically
(md5 6d8f5442). G printed `G s1 used: 8586222425339459/73786976294838206464 = 0.00011636501258745998 … from …/s1_dump.json
[…]; equal to the dump's k_s1`, and `G.json` records `s1_used` with SLAB-G's dump's `k_s1` beside it. The 644 leaves
include the provider's account (`served_cell_pieces` 17,777 for each of Lk1–Lk3 and LR0–LR3, the fell-back counts and
2,090,969 missing-leaf refusals), so G read exactly what WP-PROV's run read. 475.3 + 1.4 CPU-s, VmHWM 371 MB.

**drun records** (`out/pass_0/F.digests.json`, `F_s1h.digests.json`): rc 0, `moved: false`, `output_sha256` equal to the
sha256 of `wpfrun_s1_A.json` (973cad75… and 2cc65386…). The F runs took 160–168 CPU-s each, VmHWM 432–441 MB.

**W-L2's stub run was killed from outside.** It ran 01:10–02:21Z and was killed by signal 9 at 864.7 CPU-s, with its own
VmHWM at 881 MB. `dmesg` records a memory-cgroup OOM at that moment. The trigger was another agent's python3 (11.5 GB
anonymous RSS, oom_score_adj 0). The killer took the oom_score_adj-800 processes first (mine among them, as the brief's
setting intends) and then that process. The run had finished the query, the five REF steps, the points and the deep
query, and had written its partial record. The partial record reproduces the adopted output bit for bit, as the rows
above show. The kill came at level 18 of the final query's 21. The records are kept under `out/pass_0/WL2/*.run1.*`
and `logs/pass_0_WL2.run1_oomkilled.log`. I did not rerun it. A rerun from W-L2's cached build costs about 870 CPU-s, and at the 7–14 CPU-s a minute a nice-19
job gets here that is 60 to 120 minutes, at or past the 100-minute limit. The time went to item 6 and to G instead. So W-L2's
final covq figure, 11.402180695328438, is **not yet reproduced** through the s1 file; every figure before it is. What
remains is one command, `tools/consumers2.sh WL2` (cost above). The run-1 records carry `.run1` in their names, so the
rerun overwrites none of them.

**Output paths (m4, m5).**
- Step 5 now hashes F's own W file, `$O/F/wpfrun_s1_A.json`, through drun's OUTPUT argument, not the account file.
- Step 5b hashes `$O/WL2/wdv_ad_wpf.json`.
- Step 6's OUTPUT is `$O/G.json`, which G writes atomically.

The digests of every run here are under `out/pass_0/NAME.{digests,before,after}.json`.
