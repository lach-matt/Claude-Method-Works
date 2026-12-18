# R-WP-PROV2: review of WP-PROV2 (the provider copy prov_p1A2 and its run plan) — PARTIAL

Reader: R-WP-PROV2. Report read: `notes/reports/WP-PROV2.md` (796 lines, md5 18e0a7e448df8ba3313648a80f69390f, checked;
rewrapped from `S/reader/reports/WP-PROV2.md`, 8dece1a7, checked). Code read: `S/wpprov2/prov_p1A2` (`code.md5`
50e9f35fe28499eefe4fb4110c11c690, 240 files), in my copy `S/rwpprov2/w`. S below is
`/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`. Every figure here was
measured by me unless it says otherwise. Costs are CPU-seconds. Times are UTC, 2026-12-13.

## Verdict

**PARTIAL.** The coordinator stopped the work at 07:34 UTC (the author concluded the paper at its merged text; the
provider is closed as open work, to be preserved for a later resumption). I stopped my one running job, the clamped F
run, by its PIDs at 07:35, and wrote this from my notes. No verdict of CONFIRMED is given.

What stands on what I reached. The figures WP-PROV2 reports are true where I reran them: F on the stub (log₁₀ W
11.928497971430534), G on the p1A copy (S_F outer 15.69463915381859, inner 15.335546470780345) and W-L2's query through
the provider (11.73009857048117, from a fresh build) are each bit for bit at the dump's 𝔰₁, every numeric leaf compared.
The copy is what it says, every change against `S/prov_p1A` is accounted for, the engine binding of item 5 holds on the
live store's chunks, the s1 file is exact, and refine-named never loses a level or a chunk. But item 3, the binding of
F's and G's outputs into H, can be fooled three ways that I demonstrated and a fourth that I read, and R-WP-G1's M2 (G's
row constants bound to nothing) holds by reading. The run plan of §10 is not safe to run as written on p1A after
DONE.json: its step 1a joins the moment K3-DEC §7 step 1 runs with the moment after the post-passes and offers a retol
where K3-DEC forbids one, and its steps 6–9 cannot run until SLAB-G produces dumps at 𝔰₁^Ξ, which no step produces. §11
is the plan I would use; it is complete as text and untested. The fixed code is written and **untested in its final
form** (§12).

**Status of this review.**
- Read and checked: the report in full (796 lines); the copy against `code.md5` and against `S/prov_p1A` (check 1);
  `s1file.py`, the s1 readers of F, W-L2 and G, and SLAB-G's `_p23it` (check 2); `h_conv.py` and `hbind.py` in full,
  with bindings broken in a copy (check 3) and R-WP-G1's M2 by reading; `precheck.py`, `drun.sh`, refine-named's undo
  (check 4); `storeprov.py`'s engine rule against the live store's chunks c00000–c00084 in my copy (check 5); W-L2's
  records, its query rerun, the 0.634 gap (check 6); `contract.py` in full, quantiles recomputed (check 7);
  `refine_named.py` in full against wpd 042da6c7 (check 8); §10 against K3-DEC §7 and the post-DONE order (check 9);
  the report's md5s, counts and costs (check 10); R-WP-F1's m1 and run procedure, as the coordinator asked.
- Rerun bit for bit: F on the stub, G on the p1A copy, W-L2's query through the provider.
- Not reached: the tests of the fixed code in its final form (`tools/fixtests.sh` never ran); `t_rowc.py` and
  `test_clamp.py`, written and not run; the clamped F run on the p1A copy (stopped before Σ^Π or W was printed); the
  pilot's level 1 (not computed, as the brief said); a rerun of F through the p1A copy (WP-PROV2's F_p1A I checked
  against its logs and outputs only).

## 1. Findings

### M (six)

| # | file and line | what is wrong | fix |
|---|---|---|---|
| M1 | `cons/wph/h_conv.py` l. 141, 179–186 (WP-PROV2's 78dcf05e); `cons/wph/hbind.py` `bind` l. 84–151 (f15ced58); report §3 l. 214–215, 235–236 | With `--store`, `--F-base` and `--G-base` are accepted. The row's W (S_F) is then the hand case's value moved by F − F_base, not F's figure, and the base output is bound to nothing. hbind binds it. I ran it (`tools/t_bind.py` E, E2): with `--F-base` = F's own output the bound set records F's log10 W = 12.322 in its consumers block while H's row carries the hand W, log10 11.346; with another base file any W can be bound (8.346 bound). | With `--store`, refuse `--F-base`/`--G-base` (h_conv, fix 1); hbind refuses a consumer with a `base` (fixed hbind). |
| M2 | `cons/wph/hbind.py` `bind` l. 84–151 | hbind never compares the case file's rows with what h_conv wrote. I edited the rows' W to 1000 after h_conv, leaving the consumers block intact: BOUND (`t_bind.py` F). The case file is bound only by its sha256 into the set, and the set is made from it. | h_conv records its arguments (the hand case's path and sha256, scase, expect, s1, keys, G's K, φ-stub) in the provider block (fix 3); hbind redoes the conversion from them into a scratch file and refuses any difference (fixed hbind, `_reconv`). |
| M3 | `cons/wph/h_conv.py` l. 157, 170, 197, 214–217; report §3 l. 252 | A store conversion that the provider refuses still writes the case file with the provider block. On WP-PROV's tB2b pilot the provider refuses all 7 rows' K₃ ("D^κ is not inside the store's elements") and every 𝒢^ρ, 15 refusals; h_conv writes the case with the hand K₃ and hbind binds it (`tools/t_refusal.py`). hbind's selftest control "bound with F and G (store digest, both outputs' sha256 and values in the set)" is exactly such a set, so it does not show that served values reached H. | Any refusal of a served value (a row's K₃, an element's 𝒢^ρ, the store) is a refusal of the conversion and no case file is written; C_f refusals stay notes (fix 2). The selftests' positive controls run on served values through a fixture (`served_fixture`). |
| M4 | `cons/wph/h_conv.py` l. 118–119, 173–186 | The W and S_F labels are typed (`--W-label`, `--SF-label`, default FLOAT). With `--store` a typed `PROVED` would go into H's rows and the bound set, while F's output says FLOAT (its `status`). No run did this; the plan types no label. It is a binding that can be fooled into a FLOAT labelled proved. | With `--store` the label is the output's own (the first word of F's `status`; FLOAT for G, which records none); a typed label that differs is refused (fix 4). |
| M5 | report §10 step 1a (l. 663); `prov/precheck.py` l. 77–79 | Step 1a's precheck needs cpl, cpf2, ax registered and L4 on, which holds only after K3-DEC §7 step 5, the post-passes; yet K3-DEC §7 step 1 *is* "R-WP-PROV step 1a", run before any of them, where the same call reports NOT READY for the wrong reason. At the later moment the step's remedy for `complete: false` is "the owner runs `wpd.py retol` … and the workers go on", which K3-DEC forbids there ("Never run retol while an addq runs, nor after step 2 has begun", its step 5.2 being the cpl addq); and the only guard against an addq still walking the levels is "the owner says the workers have stopped" and precheck, which cannot see an addq (an addq takes no claim). Followed as written, the plan can lead to a retol while an addq writes sidecars: a hazard to the store. No run did this. | Two calls: at K3-DEC step 1 `precheck.py RUN --need '' --no-l4` (retol allowed, as K3-DEC says); after the post-passes the defaults, where NOT READY is a stop for the owner, never a retol. Fixed precheck scans `/proc` for any process naming RUN (`run_procs`) and says this in its message and docstring (an earlier version 18/18; the final one not rerun). §11 A0, C1. |
| M6 | `cons/wph/h_conv.py` l. 152 (78dcf05e, `C['consumers'] = cons`); `cons/wph/hbind.py` `bind` l. 84–151 (R-WP-G1's M2, checked and confirmed) | G's row constants R_ρ and R₀ reach H's case file through WP-G1's `rowc.py hconv`, which sets them into the rows at θ = 11/16 and records `consumers.rowc`. hbind binds the named inputs F and G and ignores every other consumers entry, so a set is BOUND with R_ρ and R₀ taken from a rowc.json that read another store and another 𝔰₁, from a G output that exists nowhere (by reading; `tools/t_rowc.py` (a) tests it and was not run before the stop). Applied before h_conv instead, the entry is dropped by l. 152 while the rows keep its values (by reading; `t_rowc.py` (b), not run). My fix of M2 refuses (a) on its own (the rows differ from h_conv's redone output), and so would refuse R-WP-G1's own procedure (its G6 binds `h_g.json`); hbind must therefore bind rowc. | Fixed hbind, fix (3): `--rowc ROWC.json` is a third bound input. A case file carrying `consumers.rowc` is refused without it; with it, rowc.json must be the file the case records (sha256), have read the set's store digest and 𝔰₁, its G output must still hash to its record and name the same store before and after, not moved, at the same 𝔰₁ (and its drun digests, if named, agree); the rows at its θ must hold its R_ρ and R₀; the case may differ from h_conv's redone output only there and in `consumers.rowc`; the set records it under `rowc`. Fixed h_conv, fix (5): a case that already carries a consumers or provider block is refused. Untested: written after the last test run. |

### m (twenty-three)

| # | file and line | what is wrong | fix |
|---|---|---|---|
| m1 | report §5 l. 360 | "23 chunks of 32 cells and c00023 with the last 8": 23·32 + 8 = 744, not 720. The chunks hold 32 cells each except c00011 and c00023, which hold 8 (22·32 + 2·8 = 720, ids 0–719). The brief's "768 cells, ids 0–767" is in neither the report nor the store. | "22 chunks of 32 cells and two of 8 (c00011, c00023)". |
| m2 | `prov/selftest.py` l. 483 | §19 pins `nch == 45`, the number of chunks in WP-PROV2's copy. On my copy of the live store (85 level-0 chunks) the selftest is 89/90 for that line alone, so plan step 0's "90 checks" fails on any later copy. | `nch >= 45` (code_fix, untested). |
| m3 | `prov/storeprov.py` l. 470–476; report §5 l. 329, 363 | `meta.engine == config.engine` is a copy check: wpd writes config's engine record into each chunk's meta: c00030, written by 15288c29 (`wpd_md5`), carries `wpd.py` 1477e3e6 in `meta.engine`, as c00000 does. It shows config was not changed under the chunk, not which code computed it; what binds is `meta.wpd_md5` (and `gf_md5`), which the provider does read. | Say so in the report and the code comment. |
| m4 | `drun.sh` l. 14–17 | The NAME test is a `case` glob, `pass_[0-9]*/[A-Za-z0-9_-]*`, whose `*`s match any characters, `/` and `..` included: `pass_1/a/../../escaped` is accepted and its digests land in `out/`, outside any pass directory (my `drun_test.sh`, last check). LOGNAME is not checked at all, so `../x.log` writes beside `logs/`. | Whole-string regexes `^pass_[0-9]+/[A-Za-z0-9_-]+$` and `^[A-Za-z0-9_][A-Za-z0-9_.-]*$` (code_fix, untested (`tools/drun_test_fix.sh` written, not run)). |
| m5 | `prov/refine_named.py` l. 234–249 | A refusal at l. 241 (plan read back differs) or a kill between `write_level` and the rename leaves `levels/Lnn.npz` beside DONE.json with no log record. wpd's `next` then prints WAIT for ever (DONE.json stands, so no letters job; no chunk of Lnn exists, so no L4 job), a rerun refuses ("already has files"), and `--undo` refuses ("the last refine-named record is not for L"). Nothing is lost, but the run is stuck until someone deletes files by hand. | Log `begin` before `write_level`; on a failure before DONE.json is set aside remove the plan this call wrote and log `aborted`; `--undo` of a `begin` removes the plan and the empty lock (code_fix, P11a–d) untested. |
| m6 | `prov/refine_named.py` selftest P5 (l. 387–390) | `snap` is computed and never compared, so "undo restores exactly" is not tested byte for byte. | Compare DONE.json against the set-aside file and config.json against its snapshot (code_fix P5). |
| m7 | report §9 l. 645, §12 l. 784 | "L4 is enabled for level 0 only, so level 1 has no L4 jobs" is false for wpd 042da6c7: `cmd_next`'s `next_l4` walks every level present and every chunk, and `l4done` needs an L4 record for each; a level outside `l4.levels` gets its records from the parents. | "Level 1 has L4 jobs; outside l4.levels they take the parents' records". |
| m8 | report §10 as a whole; step 4 (l. 669) | The plan never names K3-DEC §7 or the post-DONE order (couplings pass, Λ₄ with WP-L4, ℱ with cpf2, per-cell inputs, float budget check): there is no k3at or decision step, nothing that requires the post-passes finished in order before step 1a's defaults, and no float budget check (R-WP-CPF2 §D) anywhere. Step 4, refine-named, is a row of the pass between E and F with precondition "3; the owner", so nothing keeps it after the post-passes and that check; once run it moves the store, and steps 5–9 belong to pass k+1 (its own last cell says so). | §11: phases A and B before any provider step; refine-named outside the pass, after B7. |
| m9 | `prov/precheck.py` l. 77–79 | An addq takes no claim, so precheck reports READY while one runs; and "registered" is not "complete" (cmd_addq registers before it walks the levels). | A `/proc` scan for any process naming RUN (code_fix `run_procs`; asked alone for the live path, it sees p1A's workers 11211, 11213 and their wpd children) (an earlier version 18/18; the final one not rerun); completeness is the provider's census at step 1. |
| m10 | `prov/s1file.py` l. 101–124, 139, 166–167 | `make-h` records `--k3-source` and `--store-digest` but checks neither: the K₃ typed after `--` is never compared with the file, and the store digest is never compared with anything. H rechecks its hypotheses at the served K₃, so a K₃ typed too low makes H refuse rows rather than certify a wrong one; still, the file claims a binding it does not make. | `make-h` refuses a K₃ below the served K₃ of `--k3-source` and records it; `load_dict` checks it again (code_fix) untested. Compare the file's store digest with D_k by hand at step 2b. |
| m11 | `cons/wpf/wpfrun.py` l. 333 | F's `status` is the fixed string "FLOAT (aleph letters through the stub; …)" in store runs too. FLOAT is right; "through the stub" is not. | Name the source (stub, provider hybrid, provider pure). |
| m12 | `cons/wl2/wdrun2.py` l. 13, 96 | `vs_WPF` compares with the hard-coded stub F (`WPF_WS`, 11.928497971430184) in provider runs too, so the provider record's deep `vs_WPF` reads −0.240 where F through the provider gives −0.634. The report's table (§6) is right; the output field is not. | Read F's output of the same pass, or label the field "vs F on the stub". |
| m13 | `cons/wl2/wdrun2.py` `store_cache_key` l. 75–90 | The store-bound build key covers the store digest, case, pure, expect, s1, build tag and five code md5s, but not the input files (cover, ζ₀, ζ₁, selections) nor the PORT-B modules the build imports. A changed input under the same key would restore a stale build. | Add the inputs' sha256 and the imported modules' md5 to the key; at step 5b also compare the build's sha256 with the build record's. |
| m14 | report §10 steps 5b, 7–9 | W-L2's result (step 5b) is bound into nothing: h_conv and hbind read F's W, not W-L2's. | Say what 5b is for (a separate FLOAT figure beside F's) or bind it. |
| m15 | report §10 step 2b (l. 666) | K₃ is typed by hand; the s1 choice must use the largest served K₃ of the rows H may pick, and the row's own s_flat, c_K, s_θ. | §11 step C4. |
| m16 | report §10 step 2c (l. 667) | §12.1 says rightly what SLAB-G must change, but the table runs steps 6–9 as if 2c were a formality. With an h-run s1 the file is a 6-digit decimal rounded down and never equals the dump's 0.00011636501258745998, so G refuses; and the dump's s1 is admissible in H only for a served K₃ ≤ 2,749.6474763450733 (exactly the hand case's K₃ at θ = 11/16), while WP-PROV's K₃ over 29 level-0 chunks is already 13,856,468.9. So on p1A steps 6–9 cannot run until SLAB-G and the evaluator's wpp dump exist at 𝔰₁^Ξ. | §11: C8–C11 wait on C5. |
| m17 | report §10 conventions and steps 5–6 | `drun.sh` defaults `P` to `S/wpprov2/prov_p1A2` (l. 12); the commands do not set `WPPROV_HOME`. Run from an installed copy elsewhere, drun would hash with, and write into, WP-PROV2's directory. | Set `WPPROV_HOME=$P` on every drun call. |
| m18 | report §10 steps 5, 5b, 6 | They set `WPPROV_PURE=1`; every provider run of WP-PROV2 was hybrid. Pure is right after DONE.json (cover complete), but no run of the copy has shown it end to end. | Run E pure first (step 3 already does) and stop on any refusal. |
| m19 | `prov/contract.py` l. 157–168 | The point column takes the first m cells of the level in plan order, all from the first element(s), and compares with the value at the child's centre, which is at or below the box's supremum, so child/point overstates how loose the enclosure is. The report's wording ("the stored upper end is 1.11 to 1.23 times the float value at its centre") is right; the sample is not representative. | Sample spread over elements and chunks; keep the label FLOAT. |
| m20 | report §8, §12 | contract.py is not K3-DEC's instrument for the decision: it has no k₃ column and no strip/beside/interior split; K3-DEC's own `S/k3dec/tools/contraction.py` (4f236cf4) measures k₃ own/parent there. At K3-DEC §7 step 2 no sidecar exists yet, so the cpl and cpf2 columns can only come after the post-passes, and they have no point path. | Say so; use K3-DEC's tool for step 2, contract.py for the letters after level 1. |
| m21 | report §6 l. 424–426, 434–436 | The partial record `wdv_ad_wpf_part.json` (md5 d5605782) carries the figures only: no `status`, no `s1_used`, no store account (those go into the final `wdv_ad_wpf.json`, never written). The FLOAT label of §6's table is the build log's line, not the record's. | Write the label, s1 and account into the partial record too. |
| m22 | `cons/wpf/wpfrun.py` l. 156; `cons/wpp/wpp_e2e.py` l. 52, 59; `cons/wpf/fpass.py` l. 10; `cons/wpe/e_run.py` l. 43–45, 89; `cons/wl2/wdrun2.py` l. 81 | The store's case is `WPPROV_CASE`, default `1A`, and no consumer compares it with the case it computes: F takes `CASE = (SEED, DOM)` from its arguments (l. 294–295) and never checks it against the store's, so `wpfrun.py 2 A` on a store would be served case 1A's values. No figure on p1A is affected: 1A is its only case and every run was `1 A`. | Refuse a `WPPROV_CASE` other than the consumer's own case (F, G, E), or require it set. §11 sets it on every command. Not changed in code_fix. |
| m23 | `cons/wpf/wpfrun.py` `EntryAleph._bo_lo` l. 221–226 (R-WP-F1's m1, checked and confirmed) | ϖ′'s lower end on store-served cells is the store's 0 rounded outward, −1.5e-323, so `np.sqrt(2 * vp)` is NaN and Σ^Π fails closed there: through the p1A copy F proves Σ^Π on 82.6 % of 24,928 cover cells, on the stub on 100.0 %. Sound, since it fails closed, but F's store W is looser than the text requires. W-L2's copy (`cons/wl2/wpfrun.py` l. 224–229) has the same line, and WP-PROV2's own W-L2 build log shows it: `wpfrun.py:229: RuntimeWarning: invalid value` and Σ^Π on 82.6 % of 24,921 cells (`prov_p1A2/logs/pass_0_WL2_p1A_build.log`). | Clamp at 0, which ϖ′ = 6ρ₁′² + 36ρ₂′² ≥ 0 (87:6523) allows: `vp = np.maximum(…, 0.0)` (code_fix, wpfrun dd45c6a6, on the coordinator's decision). Untested: `tools/test_clamp.py` written, not run; the F run through the p1A copy with the clamp was stopped before it printed Σ^Π. |

### n (six)

| # | file and line | what is wrong | fix |
|---|---|---|---|
| n1 | report §5 l. 339, 365; `prov/storeprov.py` l. 70 | The 41-of-41 recomputation of c00000 is in WP-GF §5 (Tests), not §4.3 (the patched wpd.py). | Cite §5. |
| n2 | `prov/s1file.py` l. 139, 198 | A file with no `id` passes `load_dict` and then raises KeyError in `load`: a refusal by traceback. | Refuse it by name (code_fix). |
| n3 | `prov/s1file.py` l. 166–167 | An evaluator-dump source's sha256 is recorded and never rechecked; what binds the value is the consumer's comparison with its own dump. | Say so in the docstring. |
| n4 | `prov/refine_named.py` `r5_lines` l. 175–183 | R5's printed ax line omits `WPAX_RUN`, `WPAX_NAME` and `WPAX_CPF=cpf2`. ax refuses at import without them, so no wrong data can result. | Print them (code_fix). |
| n5 | report summary l. 29–63 | The report is long on process and short on what the coordinator must do next; the post-DONE order lives only in other reports. | §11 below. |
| n6 | `prov/refine_named.py` l. 144; `prov/precheck.py` l. 105 | Without `RN_TMP`, refine-named computes its scratch plan under the system `/tmp`; precheck's selftest makes its runs there too (both removed after). | Set `RN_TMP`/`TMPDIR` to a directory of the pass. |

## 2. Check 1: the copy

`cd S/wpprov2/prov_p1A2 && md5sum -c code.md5`: 240 of 240 OK. `S/prov_p1A/code.md5` (1eed1752): 217 of 217 OK. I
diffed the two trees file by file. Every change is one of: the path repoint by sed in `job.sh`, `drun.sh`, `eref`,
`grun`, `hdemo`; the README appended; the new files (`s1file.py`, `precheck.py`, `contract.py`, `refine_named.py` and
its `.7bac766f`, `test_contract_sides.py`, `vendor/d5_residue.npz`); the changed files (`storeprov.py`, `selftest.py`,
`planner.py`, `h_conv.py`, `hbind.py`, `wpf/wpfrun.py`, `wl2/wpfrun.py`, `wdproved.py`, `wdrun2.py`, `wpp_e2e.py`,
`drun.sh`); and the originals kept under their md5 prefixes. The intermediates `h_conv.621c5625`, `h_conv.ab028f2c`,
`hbind.533e79b3` and `wdrun2.wl2orig` came from `S/prov_p1A` (outside its code.md5). No path into `S/wpprov` remains.
§11's md5 table: 68 of 69 rows match; the 69th, `wpprov2/NOTES.md`, was appended after assembly, as its row says.

## 3. Check 2: the s1 file

**Exactness.** `s1file.py` holds s1 as p/q, hex, repr and the exact decimal, and `load_dict` refuses unless all four
are one binary64. `make-h` rounds H's exact rational down to the largest binary64 at or below it and `load_dict` checks
that bound both ways. The round trip is lossless. The `.sha256` binds the bytes; the id is a self-hash and binds nothing
a writer cannot recompute, which the report does not claim otherwise.

**The binding to its source.** For an h-run source the record is self-consistent and `h.s1_choice` is rerun on the
recorded arguments, so the value is bound to those arguments. The arguments are not bound to the store: m10. For an
evaluator-dump source nothing is rechecked; the consumer's comparison with its own dump is the binding (n3).

**The consumers read it.** F (`cons/wpf/wpfrun.py` 903f8356): `s1 = s1_of_run(st, 'F')`; F asserts `2e-4 >= s1` (l. 312)
and `for_consumer` refuses an s1 above HMAX 0.0007499894532733134. W-L2 (`cons/wl2/wpfrun.py`, `wdproved.py`): the file
replaces every leaf's s1 and the log says so per leaf (WP-PROV2's `wdrun2.log` shows it). G (`wpp_e2e.py` l. 70–87):
every dump's `k_s1` must equal the file's s1 exactly, else exit 3. A pure store run with no file is refused.

**Reruns.** F on the stub at the dump's 𝔰₁ (`runs/F_stub/`, `logs/F_stub.log`): log₁₀ W[entry_txtΠ₁L²] =
11.928497971430534 (0x1.7db64160b649ap+3), and all 132 numeric leaves equal those of
`wpprov/out/wpf_stub/wpfrun_s1_A.json` (d27b5327): bit for bit; F printed the s1 file's line, equal to the dump's k_s1;
Σ^Π proved on 100.0 % of 24,928 cover cells; 210.8 CPU-s, VmHWM 409 MB.

G on my copy of WP-PROV2's p1A copy at the dump's 𝔰₁, through drun (`w/out/pass_9/G_rr.json`, md5 aec31c82,
`w/logs/pass_9_G_rr.log`): rc 0, store digest d37aefc588d0a019… before and after, not moved; G printed `G s1 used:
8586222425339459/73786976294838206464 … equal to the dump's k_s1`; wpp SF_o = 15.69463915381859, SF_i =
15.335546470780345, ref SF_o = 14.563200166245483, and of the 852 leaves (651 numeric) of WP-PROV2's `G.json` (6d8f5442)
the only differences are the two CPU times and the two paths: bit for bit. 502.6 + 1.8 CPU-s, 369 MB.

**G at a new s1.** G forms nothing with s1; it reaches G only as `k_s1` inside SLAB-G's dump and the evaluator's wpp
dump, and `s1_check` requires both (l. 76) to equal the file's s1. So SLAB-G must take s1 as an input (read the s1 file
through `WPPROV_S1`, as F does), form its slab at that value, and write `k_s1` equal to 𝔰₁^Ξ as the same binary64; the
evaluator's wpp dump must carry the same `k_s1` or none. Until then the plan can run steps 1–5b at 𝔰₁^Ξ, but not G, and
so not h_conv, hbind or H's certificates: hbind with `--store` requires both inputs. The way round it, the dump's s1
everywhere, is closed on p1A: that s1 is admissible only for a served K₃ ≤ 8·0.2·(1 − s1)/(5·s1) = 2,749.6474763450733
(computed exactly), and the case's own row th0.6875 sits at exactly that K₃: the dump's s1 was made for it. Of SLAB-G's
code the report's §12.1 cites the place (`S/slabg/ev/levelM_sg.py`, `_p23it`, about l. 2527–2539: s1 = `S_S1M ·
min(s0/2, c*·κ/2, capv)`), which I checked; the same loop uses SLAB-G's own k₃ (`P['k3']`) for its x, and whether that
too must become the served K₃ is SLAB-G's question.

## 4. Check 3: h_conv and hbind

I broke the bindings in a copy (`tools/t_bind.py`, original code, 10/10 as predicted; `logs/t_bind.log`):
- an output byte changed after the run: refused by h_conv and by hbind;
- a wrong s1 (`--s1` other than the outputs', and `--s1-used` other than the set's): refused by both;
- a run with rc 1: refused;
- policy `delta = 1e-40`: refused at bind.
- **not refused**: M1 (`--F-base` with `--store`) and M2 (rows edited after h_conv); and M3 on the pilot.

**G's row constants (R-WP-G1's M2).** Checked against prov_p1A2: h_conv l. 152 sets `C['consumers'] = cons`, the {F, G}
it read, so an entry already in the case is dropped; hbind's `bind` walks the named `--input`s only and looks up
`consumers[name]` for each, so any other entry is never read. `tools/t_rowc.py` would show both on the original tree and
was not run before the stop. By reading, the finding holds; it is M6 here. hbind should bind rowc: it is the only route
by which G's R_ρ and R₀ enter H, they are store-read values like K₃ and 𝒢^ρ, and without a binding a BOUND set says
nothing about them. The fix is cheap and is in code_fix (M6's fix). On the fixed tree h_conv refuses (b) and hbind
refuses (a) without `--rowc`; that is what the code says, untested; hbind's selftest has eleven new checks, not run, for
it (the honest set bound with `--rowc`, nine refusals, the first of them an unbound rowc, and a rebind). R-WP-G1's G6
then runs with `--rowc` (§11 C9b, C10); its `bindcheck` still works on the fixed set, which keeps `conv`, `store` and
`s1`, and becomes redundant. What stays outside any binding: rowc's R values are checked against rowc.json, and
rowc.json against its G output's hash and store record; whether rowc formed R_ρ = C_(∞,ρ)·Φ correctly is R-WP-G1's
question.

**eps_sharp.** `bind` refuses unless the case's policy has `delta = 'eps_bar'` (l. 92–94) and the picked row's
`budgets.delta` and `targets.delta_budget` both equal its ε̄ (l. 130–131); then the set records
`eps_sharp_is = 'eps_bar (policy delta = eps_bar)'`. Under any other policy there is no set at all, stub or store; H's
own run is unaffected. That is as the report says.

**Fixed code** (`code_fix/cons/wph/h_conv.py`, `hbind.py`): fixes 1–4 above. `tools/t_bind2.py` on the fixed tree with
served values, on the version of 05:53 (fixes 1–3, before fixes 4–5 and the rowc binding): 10/10 — the honest set is
BOUND with each row's W = 10^F (rounded up two ulps), E and E2 are refused by h_conv, F (rows edited) is refused by
hbind ("the case file is not what h_conv writes from its recorded hand case, this store and these runs"), the policy
case is refused (`logs/t_bind_fix.log`). Selftests of an earlier version (fixes 1–3): h_conv 19/19, hbind 42/42 (05:53);
fixes 4–5 and the rowc binding came after and were not rerun.

## 5. Check 4: precheck, drun, undo

**precheck against wpd.** wpd's `cmd_refine` appends its record to `refine.log` and then writes DONE.json as the same
record plus `complete = (nhot == 0)`; `cmd_retol` renames DONE.json to `DONE.json.tol_<old>`. precheck's tests (DONE
parses, `complete: true`, `hot: 0`, last refine.log line equals DONE without `complete`, no held claim, plans match
their `.sha256`, DONE's level the last) are the right ones. Its gaps are M5 and m9. The fixed precheck's `/proc` scan
reads command lines only and signals nothing; it refuses on any process whose arguments name RUN or a path under it, so
a reader's `tail -f RUN/workers/…log` also makes it NOT READY. That errs on the safe side, and the reason names the
process. Its scan alone (`run_procs`, which reads `/proc` and nothing under RUN; precheck itself was not run there),
asked for the live p1A path, lists the two worker.sh processes (11211, 11213) and their wpd.py children, as it should.

**drun.** No overwrite: it refuses (exit 8) when any of the three digest files, the log or the OUTPUT exists, before
anything runs. Paths outside `pass_k/NAME`: m4 (NAME with `..`, LOGNAME unchecked) and m17 (`P` default). The command
itself writes where it is told (F's `WPF_OUT`, G's `WPP_OUT`, W-L2's `WPF_OUT` and, with `WD_STORE_CACHE`, a 229 MB pkl
beside its inputs), all under `$O` in the plan.

**Undo.** Steps 1a–3 and 5–9 write only files under `$O` (and logs), so deleting them restores exactly. Step 4's undo
(refine-named `--undo`) removes `levels/Lnn.npz` and its `.sha256` and renames the set-aside DONE.json back; the bytes
are the same file, so it is exact; it is refused once any chunk of Lnn exists, and wpd has no other removal, which the
report says. The untested part was P5 (m6) and the stuck state of m5.

## 6. Check 5: the engine binding

Read `storeprov.py` l. 60–100 and 430–520. A chunk is accepted if its `meta` wpd is 15288c29 or 042da6c7 with gffix
1e5294a6, or if it is wpd 1477e3e6 at level 0, not listed in `superseded_gf/superseded.tsv`, and every cell is
residue-free in WP-GF's census `d5_residue.npz` (md5 ab1e3bc7, plan sha256 pinned to p1A's `levels/L00.npz`).

Against the live store (my copy `S/rwpprov2/snap2`, 85 complete level-0 chunks taken at 05:25, every `.npz` checked
against its `.sha256`): c00000–c00023 are 24 chunks, ids 0–719, all element (1,1), all wpd 1477e3e6 with no gf, census
residue 0 on every cell, none in `superseded.tsv` (whose 20 rows are chunks 24–43). `storeprov.py check snap2`:
`L00 v1-residue-free` c00000–c00023, `L00 gf` c00024–c00084, no engine refusal; gphi (1,1) served without a gf block
(its 𝒢^Φ cover has no residue cell), (1,2) and (2,1) with one. The provider selftest with its damaged copies: 90/90 on
WP-PROV2's 45-chunk copy, 89/90 on the 85-chunk copy (m2), the fix not rerun before the stop. Accepting v1 there is
sound by WP-GF §1.3 (every stored v1 value is a valid looser bound) and §5's whole-chunk recomputation of c00000 (41 of
41 arrays bit for bit): on a residue-free cell gffix changes nothing. m1, m3, n1 are the faults found.

## 7. Check 6: W-L2 through the provider

**Rerun.** W-L2's `ad_wpf` variant through the provider on my copy of the p1A copy, hybrid, at the dump's 𝔰₁, with a
fresh build and no cache (`tools/wl2_query.sh`, `runs/WL2q/`), stopped by the script once the query's points line was
printed: the build printed `W-L2 s1 used: 8586222425339459/73786976294838206464 … equal to the dump's k_s1` and `status
FLOAT`, and Σ^Π on 82.6 % of 24,921 cover cells (with the `sqrt` warning of m23); query level 14 entry_txtΠ₁L² =
537153698656.6837, log₁₀ 11.73009857048117 (0x1.775cf7ad6255dp+3), and every query line, levels 0 to 14, and the points
line (11.668607 over 800 points) are identical to WP-PROV2's run from its cached build
(`prov_p1A2/logs/pass_0_WL2_p1A.log`): bit for bit, and the fresh build reproduces the cached one. Build 214 CPU-s,
about 240 CPU-s in all. Every other figure of §6's table I checked against WP-PROV2's records (`wdv_ad_wpf_part.json`
md5 d5605782, `wdv_ad_wpf_ref.json` md5 8a8c76cc, `wdrun2.log`): query 11.73009857048117, REF1 11.722616417712159,
points 11.668607345798353, points after REF 11.669844230623442, nodes after REF 11.633349963418835, deep
11.68821347544667; stub query 11.435774124039838, deep 11.406814498097589. The labels are FLOAT throughout (build
"status FLOAT", Σ^Π proved on 82.6 % of the cover cells); drun's record of the unfinished run says rc 241, no output,
not moved (md5 51071bcb), as reported.

**The 0.634 gap.** 12.321921895471224 − 11.68821347544667 = 0.6337 decades, and 0.5217 on the stub; computed right. It is
real and not an artefact of the provider: both figures read the same letters through the same provider at the same s1,
and W-L2 is a sharper FLOAT bound of the same W than F's (its own choices, cover and order 2), so it sits below F's. It
is not a bound statement and is not one of H's inputs (m14). What the final covq query adds cannot be predicted from
the stub: there it moved the figure by −0.004633 from deep (11.406814 → 11.402181); it changes the order-2 setting and
with it the floor, as the report says. It cannot close a 0.63-decade gap.

## 8. Check 7: contract.py

Read in full (259 lines). It opens chunks read-only after checking each `.sha256`, writes only its `--json` output, takes
no claim; `gf_install` and `TK.set_order` act in its own process. Read-only on any store: yes. I recomputed the
quantiles independently on my copy of `rwpd_s1` (`tools/q_l2.py`): L2 0.4807/0.5107/0.5417, L1 0.7077/0.7518/0.8013, L3
0.3292/0.3572/0.3885, LR0 0.4469/0.6600/0.9019, raw equal to stored; the report's table exactly. child/point is measured
at the child's centre, which is the right point for "how far above the float value is the stored upper end", with the
caveats of m19. For p1A's level 1 it is ready for the letters' child/parent and raw columns; it is not the K3-DEC
instrument (m20); for cpl and cpf2 it has child/parent of 1-d sidecar keys only, no raw and no point path, and those
sidecars exist only after the post-passes.

## 9. Check 8: refine-named

Read in full (443 lines) against wpd 042da6c7's `write_level`, `levels_present` and `cmd_next`. It checks before it
writes, writes the plan only through `write_level` (which writes `levels/Lnn.npz` and its `.sha256` atomically and
nothing else), reads it back and compares, then renames DONE.json aside, never deletes it. It refuses a level that has
files, a store with a claim held, a damaged chunk, a production store without `--live`. It cannot lose a level or a
chunk: no existing file is written or removed except DONE.json's rename and, on undo, its own plan. The R5 order: wpd's
`cmd_addq` writes config with `json.dumps(cfg, indent=1)` without `sort_keys`, so registration order survives in
`extras`, and P10 is a sound test of it (synthetic config). Faults: m5, m6, m7, n4.

**On p1A after DONE.json.** Safe for the store if run by the owner after the post-passes, with workers stopped and no
addq running (fixed precheck), `--dry-run` first. It must not run between K3-DEC §7 steps 1 and 5: its DONE.json rename
would make wpd's next hand out level n+1 while an addq walks the levels.

**What the pilot's level 1 must show** (not computed here, about 2,100 CPU-s): wpd's own workers compute the 8 children
(4 chunks) and REFINE writes a DONE.json at level 1, the old one still aside; WP-L4's L4 jobs at level 1 run (from the
parents, m7) and `l4done` holds; cpl, cpf2 and ax addq each walk level 1 in registration order to 0 chunks with their
checks; `wpd.py verify` reports 0 problems; `storeprov.py check` shows the cover complete with L01 leaves tiling their
parent and every role served; fixed precheck READY with L01 last; contract.py runs on it. How: `tools/postpass.sh` on
`S/wpprov2/pilot/pq` copied to a scratch directory, one job at a time.

## 10. Check 10: statements of fact

Checked against the files: every md5 of §11 (the NOTES.md row as its own text says); the selftest counts (s1file 19,
precheck 15, h_conv 14, hbind 37, refine_named 21, test_patch6 8, drun_test 8, provider 90 on the 45-chunk copy) all
reproduce in my copy; the costs quoted from logs (F 160–168, G 475.3 + 1.4, W-L2 build 177.7, refine_named 7.8, contract
point 226.0) match the logs; false: m1, m7; mislabels: m3, n1.

## 11. The run plan the coordinator should use on p1A after DONE.json

**Status: complete as text, untested; the fixed code it installs is untested in its final form (§12). Kept for a later
resumption.**

**Conventions.** `RUN = S/wpdp/runs/p1A`. `E = S/wpgf/patch` (wpd.py 042da6c7 and its engine tree). `H =
S/rwph/code_fix/wph`. `P` = a fresh install of the provider: `cp -r S/wpprov2/prov_p1A2 P`, then copy every file of
`S/rwpprov2/code_fix/` over it at the same relative path, check each against `S/rwpprov2/code_fix.md5`, and regenerate
`P/code.md5` (R-WP-PROV2 is the reader of that install). `k` = the pass number, `O = $P/out/pass_k`. `C` = a frozen
copy of `S/rwpf1/code_fix/` (R-WP-F1's run procedure), its md5s checked. In `P`, `cons/wpf/wpfrun.py` is dd45c6a6
(903f8356 with ϖ′'s lower end clamped at 0, the coordinator's decision on R-WP-F1's m1) and `drun.sh` is 0cbb06e3, so
R-WP-F1's precondition 1 (code.md5 50e9f35f, wpfrun 903f8356, drun 8343db35) is replaced by this install check. Every
job one at a time, nice 19, `free -m` above 4,000 MB, through `job.sh` or `drun.sh`, and every drun and job.sh call,
R-WP-F1's included, as `WPPROV_HOME=$P $P/drun.sh …` and `WPPROV_HOME=$P $P/job.sh …` (both default to WP-PROV2's
directory, m17), and `WPF1_PROV=$P` on every R-WP-F1 command (wscan and ksharp default to `../prov_p1A` beside C; F1-a,
F1-b and F1-c must import the same clamped wpfrun, or C7's bit-for-bit check against F1-a fails). WP-F2's s_η0 producer,
which reads prov_p1A2, should read `$P` for the same reason. The provider takes no claim and writes nothing under RUN.
Phases A and B are the owner's and run before any provider step; the provider reads nothing of RUN before B is finished.

**Phase A: K3-DEC §7 steps 0–4 (the owner).**

| step | precondition | command | check | writes | undo |
|---|---|---|---|---|---|
| A0 | K3-DEC §7 step 0: `pgrep -af '[w]orker.sh .*p1A'` and `pgrep -af '[w]pd.py .*p1A'` empty | `prov/precheck.py $RUN --need '' --no-l4 --json S/…/precheck_A0.json` (outside `$P/out`) | READY: DONE.json `complete: true`, `hot: 0`; refine.log's last line = DONE without `complete`; no claim held; no process names RUN; plans match `.sha256`; DONE's level the last. If NOT READY on `complete`: the owner runs `wpd.py retol RUN thr --maxlev 7`, resumes the workers, and A0 again. A retol is allowed here and at A3, never once B has begun | the json | delete |
| A1 | A0 READY | K3-DEC §7 step 2, read only: K₃ = refine.log's `cases.1A.k3_upper`; `wpd.py k3at $RUN 1A --sb 3e-4 --mu 1e-5 --theta 11/16`, and 5/8, 3/4; 𝒢^ρ of the four elements from `RUN/gphi/el_*` | as K3-DEC §7 | K3-DEC's files | — |
| A2 | A1 | K3-DEC §7 step 3: price and decide (B recommended), with the H run | the decision recorded | K3-DEC's files | — |
| A3 | A2 chose a retol | K3-DEC §7 step 4: `wpd_run.sh stop`, A0; `wpd.py retol $RUN <tol> --maxlev <last + 4>`; `wpd_run.sh resume $RUN 2`; its stop rule as written there; then A0 | DONE `complete: true` before any addq | RUN (the owner's) | none: wpd has no removal |

**Phase B: the post-passes, K3-DEC §7 step 5 (the owner), then R-WP-CPF2 §D.**

| step | precondition | command | check | writes | undo |
|---|---|---|---|---|---|
| B1 | A finished; workers exited | cpl addq with `S/cplmod_p1A`, repeated until it reports 0 chunks; `cplcheck`; `wpd.py verify RUN` | 0 problems | sidecars `.cpl`, config `extras` | none |
| B2 | B1 | optional finish (K3-DEC §7 5.3) | — | — | — |
| B3 | B1–B2 | install wpd 042da6c7 (`selftest` 65/65); `wpd.py enable RUN --l4 0 --cf --cf-phic fast`; resume the workers until DONE; `wpd.py verify RUN` | 0 problems, L4 and C_f complete | L4, C_f records, config | none |
| B4 | B3; workers exited | cpf2 addq with `S/cpfmod2gf_p1A` (c097ac5a, detached) to 0; `cpfcheck2`; `verify` | 0 problems | `.cpf2` | none |
| B5 | B4 | ax addq with `S/axmod_p1A` (f99b6236) under `WPAX_CPF=cpf2` (and `WPAX_RUN`, `WPAX_NAME`) to 0; `axcheck_fix`; `axcheck`; `verify` | 0 problems | `.ax` | none |
| B6 | B5 | finish (K₃ needs no check) | — | — | — |
| B7 | B6 | the float budget check, R-WP-CPF2 §D: FLOAT ℱ_(0,0) near v = ½ on the final leaves with v < 0.6, on a copy, by `splitmeas.py`'s method (about 40 CPU-s a leaf) | below 0.199 % | the copy | delete the copy |

No retol from here on, and no addq while any provider step runs.

**Phase C: the provider, pass k (the coordinator).**

| step | precondition | command | check | writes | undo |
|---|---|---|---|---|---|
| C0 | install `P` as above | `cd $P && md5sum -c code.md5`; `prov/selftest.py` with `WPPROV_P1ASNAP` = a copy of p1A's complete level-0 chunks; `cons/wph/hbind.py selftest`; `cons/wph/h_conv.py selftest`; `prov/s1file.py selftest`; `prov/precheck.py selftest`; `prov/refine_named.py --selftest $E SCRATCH`; the drun test against `$P/drun.sh` (my `tools/drun_test_fix.sh`, repointed); `tools/test_patch6.py`; `prov/contract.py selftest` and `test_contract_sides.py` as WP-PROV2 §10 step 0; my `tools/test_clamp.py $P` and `tools/t_rowc.py $P`; all with `TMPDIR` and `RN_TMP` in a scratch directory (n6) | all pass: the counts to be measured on the install; I did not reach them | `$P/test`, SCRATCH, logs | delete |
| C1 | B finished; workers exited; no addq | `mkdir $O`; `prov/precheck.py $RUN --json $O/precheck.json` (defaults: cpl, cpf2, ax registered, L4 on) | READY, and no process names RUN. NOT READY is a stop for the owner, never a retol | `$O/precheck.json` | `rm -r $O` |
| C2 | C1 | `prov/storeprov.py check $RUN > $O/check.json`; `prov/rundigest.py $RUN --out $O/digest.json` | cover complete; census only `served` for let, cpl, cpf, ax, l4; `engines`: every chunk `gf` or (level 0) `v1-residue-free`, `engine_refusals` empty; gphi 4/4, cf 4/4; `incomplete` empty. D_k := the digest | both files | delete |
| C3 | C2 | for each of H's 7 rows: `prov/storeprov.py k3 $RUN 1e-05 θ 0.0003 > $O/k3_θ.json`; then `rundigest.py $RUN --out $O/digest_C3.json` | every K₃ finite; digest = D_k | the files | delete |
| C4 | C3 | K₃* = the largest served K₃ of the rows H may pick (all 7 unless A2 fixed one), row* its row; `prov/s1file.py make-h $O/s1.json --case 1 A --k3-source $O/k3_θ*.json --store-digest D_k -- 0.2 K₃* <row*'s s_flat> <row*'s c_K> <row*'s s_θ> 6`; `prov/s1file.py show $O/s1.json` | fixed make-h accepts (K₃* ≥ the file's); `.sha256`, id, H run reproduced; the file's store digest = D_k (by eye) | `s1.json`, `.sha256` | delete |
| C5 | C4 | **SLAB-G and the evaluator's wpp dump at 𝔰₁^Ξ** (not yet possible: SLAB-G must read the s1 file and write `k_s1` = 𝔰₁^Ξ exactly) | `k_s1` of both dumps = the s1 file's binary64 | their dumps | delete |
| C6 | C2 | E as R-WP-PROV step 3: `e_run.py 1A 1 --prov store --pure`, then hybrid, depth 2, into `$O/e_*.json` | pure: no refusal, no fall-back | `$O/e_*.json` | delete |
| C6a | C4, B finished (every ℵ letter served, so PURE runs) | R-WP-F1's F1-a (the scan and `sufix.py choose`), as written there, with `WPPROV_HOME=$P` on the drun call | as there: `choose` exits 0, SHA_u recorded; drun rc 0, not moved, D_k; the log prints the s1 of `$O/s1.json` (untested so far) | `$O/F1a/`, `$O/F1a.*.json`, log | as there |
| C7 | C4, C6a; D_k | `cd $P/cons/wpf; WPPROV_HOME=$P $P/drun.sh $RUN pass_k/F $O/F/wpfrun_s1_A.json pass_k_F.log 5400 env WPF_OUT=$O/F WPPROV_STORE=$RUN WPPROV_CASE=1A WPPROV_PURE=1 WPPROV_ACCT=$O/F/acct.json WPPROV_S1=$O/s1.json python3 $C/sufix_run.py $O/F1a/su_choice.json SHA_u $P/cons/wpf/wpfrun.py 1 A` (R-WP-F1's F1-b; before a choice exists, `python3 wpfrun.py 1 A`) | rc 0, not moved, before = D_k; `output_sha256` = sha256 of `wpfrun_s1_A.json`; `fell_back` empty; F prints the s1 of `$O/s1.json`; `su2` is the choice and log10 W equals F1-a's line at it bit for bit; F's log says `Sigma^Pi proved on 100.0%` (expected with the clamp; not yet shown on a store, m23) | `$O/F/`, `$O/F.*.json`, log | delete |
| C7a | C7 | R-WP-F1's F1-c (cells at the choice, `ksharp.py`, `cinf.py store`, cinf's selftest), with `WPPROV_HOME=$P` on drun and job.sh | as there: the cells' W = F's bit for bit; cinf exits 0 with the ksharp source; s_ρ finite; md5s of `cinf_k.npz`, `cinf_k.json` recorded | `$O/F1c/`, `$O/F1c.*.json`, logs | as there |
| C7b | C7; inputs in `$O/WL2/` | W-L2 as WP-PROV2 §10 step 5b, split in two jobs, `WPPROV_HOME=$P` | as there, and the build's sha256 equal to the build record's; a separate FLOAT figure, read by nothing downstream | `$O/WL2/` (with the 229 MB pkl) | delete the results and the pkl |
| C8 | C5, C7a | `cd $P/cons/wpp; WPPROV_HOME=$P $P/drun.sh $RUN pass_k/G $O/G.json pass_k_G.log 5400 env WPP_RW=0 WPP_OUT=$O/G.json WPPROV_STORE=$RUN WPPROV_CASE=1A WPPROV_PURE=1 WPPROV_S1=$O/s1.json python3 wpp_e2e.py <wpp dump at 𝔰₁^Ξ> <SLAB-G dump at 𝔰₁^Ξ> 50` | rc 0, not moved, D_k; `output_sha256` = sha256 of `G.json`; G prints the s1; both dumps' `k_s1` equal it | `$O/G.json`, `$O/G.*.json`, log | delete |
| C9 | C7, C8 | fixed h_conv, no base, no label: `cons/wph/h_conv.py $H/cases/1DA_form_cr1.json $O/h.json --store $RUN --scase 1A --s1 <s1 p/q> --F $O/F.digests.json --G $O/G.digests.json`; `h.py run $O/h.json $O/h_res.json` (without C9b) | no refusal (any provider refusal writes no case); every row's K₃ PROVED from the store; 𝒢^ρ for all four elements; `provider.args` recorded; hypotheses hold at the picked row | `h.json`, `h.prov.json`, `h_res.json` | delete |
| C9b | C9; G's rows from R-WP-G1 §5 G4–G5 (its `rowc.json` with store digest D_k and 𝔰₁^Ξ) | R-WP-G1 G6: `rowc.py hconv $O/h.json $GO/out_0/rowc.json $O/h_g.json --store $GO/store --s1 $O/s1.json`; `h.py run $O/h_g.json $O/h_res.json` | rc 0; the row at θ = 11/16 holds rowc's R_ρ and R₀ | `h_g.json`, `h_res.json` | delete both; `h.json` stays |
| C10 | C9 (or C9b) | fixed hbind: `cons/wph/hbind.py bind $O/h.json $O/h_res.json --out $O/hset.json --store $RUN --input F=$O/F.digests.json --input G=$O/G.digests.json --s1-used F=<s1> --s1-used G=<s1>`; after C9b `$O/h_g.json` in place of `h.json` and `--rowc $GO/out_0/rowc.json` added (the fixed hbind refuses `h_g.json` without it) | BOUND; `reconv` equal; with C9b the set's `rowc` names that file, D_k and 𝔰₁^Ξ (R-WP-G1's `bindcheck` may follow; it is then redundant); D_k; s1 = 𝔰₁^Ξ; `eps_sharp_is` eps_bar; the case file's `provider.args.case.sha256` = the sha256 of `$H/cases/1DA_form_cr1.json` (21f8fda0647eb3d0…, md5 0bcdf1aa): the hand parameters (x_z, s_flat, c_K, s_θ, μ, θ) are the case's, which the set binds only through that hash | `hset.json` | delete |
| C11 | C10 | `cons/wph/hbind.py check $O/hset.json CERT --store $RUN`, per certificate; `rundigest.py $RUN --out $O/digest_end.json` | HOLDS, no NOTE; digest = D_k | — | — |

**R-WP-F1's F1-d.** W reaches H from F's digests (C9). s_ρ (`$O/F1c/cinf_k.json`) and WP-F2's s_η0 have no route into H's
case file that anything binds: set by hand after h_conv they would be bound by nothing in WP-PROV2's hbind (M6's shape),
and the fixed hbind refuses such a file (its rows differ from h_conv's redone output). Until a route exists (an h_conv
input like `--F`, or an hbind input like `--rowc`, checking the file's sha256, D_k, 𝔰₁^Ξ, the cells' md5 and the row's
value), H runs on the case's own s_ρ and s_η0, and the set binds them through the hand case's sha256. The same holds one
step back: rowc.py takes C_(∞,ρ) and C_(∞,0) from F1-c as typed numbers (`assemble --cinf-rho X:LABEL --cinf-0
X:LABEL`), so the fixed hbind binds rowc.json and the G output it read, but not `cinf_k.json`; R-WP-F1's "G's and H's
outputs record SHA_u and the md5 of cinf_k.npz beside D_k" is done by nothing yet, and the coordinator should record
both by hand at C9b until rowc reads cinf_k.json by path and hash.

**Step numbers.** WP-PROV2's §10 and R-WP-F1's procedure use WP-PROV2's numbers: I and 0 are C0; 1a is C1; 1 is C2; 2 is
C3; 2b is C4; 2c is C5; 3 is C6; F1-a is C6a; 5 (F1-b) is C7; F1-c is C7a; 5b is C7b; 6 is C8; 7 is C9 (and C9b); 8 is
C10; 9 is C11; 4 (refine-named) is outside the pass, below. WPPROV_CASE defaults to 1A in every consumer, which is p1A's
case, and every command here sets it.

If any digest differs from D_k anywhere in C3–C11, the pass is abandoned and redone from C1 as pass k+1. Until C5 is
possible, C1–C4, C6, C7 and C7b can run and C8–C11 wait (C9b too: G's rows need G runs on SLAB-G's slabs at 𝔰₁^Ξ,
R-WP-G1 §5).

**Refine-named (WP-PROV2's step 4).** Only the owner, only after phase B and B7, never between K3-DEC §7 steps 1 and 5:
`prov/planner.py $RUN $P/plans/pass_k --box …`; `prov/refine_named.py $E $RUN --from-plan $P/plans/pass_k/Lnn.npz --live
--dry-run`, then without `--dry-run`; the workers to DONE (L4 jobs included, m7); every addq in registration order (cpl,
cpf2, ax with its `WPAX_*` variables) to 0 with its check; `verify`; then C1 as pass k+1. Undo: `--undo Lnn`, only
before any chunk of Lnn exists (and, with the fixed program, after a killed call).

## 12. Fixed code and fixed copy

**Fixed code (incomplete)**, `S/rwpprov2/code_fix/`, at the paths of `prov_p1A2` (md5 list `S/rwpprov2/code_fix.md5`,
md5 499ff5c4245ba81a2e003a96e3728c23; unified diff against `prov_p1A2`, `S/rwpprov2/code_fix.diff`, md5
2e27eeaca2d1faf2d0e48b8fd323b089). Every file parses under python3 3.11. Installed over my copy as `S/rwpprov2/wfix`.
The final tests (`tools/fixtests.sh`) were queued behind the clamped F run and **never ran**: the work was stopped first.
So no file below is tested in its final form. What was run, and on which version:

| file | was | now | fixes | tested | complete? |
|---|---|---|---|---|---|
| `cons/wph/h_conv.py` | 78dcf05e | 103eecff | M1 (base refused with `--store`), M3 (a served-value refusal writes no case), M2 (arguments recorded in `provider.args`), M4 (label from the output), M6 (a case already carrying consumers or provider refused); `served_fixture` for the tests | an earlier version with fixes 1–3: selftest 19/19 and `tools/t_bind2.py` 10/10 (05:53); fixes 4–5 came after and were not run | written; untested in final form |
| `cons/wph/hbind.py` | f15ced58 | 78a31760 | M1 (a consumer with a base refused), M2 (`_reconv`: the conversion redone and compared), M6 (`--rowc`, `_rowc`, eleven new tests) | an earlier version with M1, M2: selftest 42/42 and `t_bind2` 10/10 (05:53); the rowc binding and its tests not run | written; untested in final form |
| `cons/wpf/wpfrun.py` | 903f8356 | dd45c6a6 | m23 (R-WP-F1's m1): ϖ′'s lower end clamped at 0 in `EntryAleph._bo_lo` | not run (test_clamp written; the F run stopped) | one line, written; untested |
| `drun.sh` | 8343db35 | 0cbb06e3 | m4: NAME and LOGNAME matched whole | not run (`drun_test_fix.sh` written) | written; untested |
| `prov/precheck.py` | 30dee784 | a2215b82 | M5, m9: `/proc` scan, the two moments in the message and docstring, 3 tests | an earlier version: selftest 18/18 (05:59); message and docstring edited after | written; untested in final form |
| `prov/refine_named.py` | ef85a4db | bf64bf39 | m5 (begin/aborted, undo of a begin, `RN_TEST_FAIL` test hook), m6 (P5 byte compare), n4 (ax variables printed), P11a–d | not run | written; untested |
| `prov/s1file.py` | 3bb6742b | 2aa7769a | m10 (K₃ against `--k3-source`, rechecked by `load_dict`), n2 (no id refused by name), 4 tests | not run | written; untested |
| `prov/selftest.py` | b39773dc | af29456b | m2: `nch >= 45` | not run | one character, written; untested |

**Tests on the original code** (all as WP-PROV2 reports): s1file 19/19, precheck 15/15, h_conv 14/14, hbind 37/37,
refine_named 21/21, test_patch6 8/8, drun_test 8/8, provider 90/90 on WP-PROV2's 45-chunk copy and 89/90 on my 85-chunk
copy of p1A (m2); `tools/t_bind.py` 10/10 as predicted (M1, M2 not refused), `tools/t_refusal.py` shows M3, and the
extra escape check of `drun_test.sh` fails on the original drun (m4).

**Written and not run:** `tools/fixtests.sh` (the affected tests on `wfix`, one at a time), `tools/t_rowc.py` (M6 on
both trees), `tools/test_clamp.py` (m23 on both trees). The clamped F run on the p1A copy (`wfix` drun
`pass_9/F_clamp`) was stopped at the coordinator's instruction before it printed Σ^Π or W; its before-digest file
and partial log stay in `wfix` and mean nothing.

**Fixed copy of the report**: `S/rwpprov2/WP-PROV2.fixed.md`, md5 53dcc581dd2773105163e9ca40a33f6a, made by
`S/rwpprov2/tools/make_fixed.py` from `notes/reports/WP-PROV2.md` (18e0a7e4): the report verbatim with each correction
in square brackets marked [R-WP-PROV2 …] beside what it corrects (23 of them), and a note at §10 that the review's §11
replaces its plan. Complete as a list of corrections for the findings above; where a note names fixed code it says the
code is untested.

## 13. The coordinator's three questions

**R-WP-G1's M2 holds** (by reading; my test of it was not run). h_conv l. 152 drops any consumers entry already in the
case, and hbind binds only the inputs named on its command line, so G's R_ρ and R₀, set by `rowc.py hconv`, can reach a
BOUND set unbound (§4). hbind should bind rowc; the fixed hbind does, with `--rowc` (M6), written and untested.
R-WP-G1's interim pair `rowc.py hconv` then `rowc.py bindcheck` keeps working beside it; with the fixed hbind the
bindcheck is redundant, and binding `h_g.json` without `--rowc` is refused.

**The ϖ′ clamp (R-WP-F1's m1) is applied, untested,** in `code_fix/cons/wpf/wpfrun.py` (dd45c6a6): `vp =
np.maximum(ϖ′_lo, 0.0)` in `EntryAleph._bo_lo`, the only place F uses ϖ′'s lower end (its upper end, used elsewhere, is
untouched). What it changes: no value the provider serves (storeprov hands out ϖ′ as before; the clamp is in the
consumer); in F, only Σ^Π's membership test and so the cover cells over which F's W is taken; on the stub nothing, since
every stub cell's lower end is already ≥ 0 (F on the stub proves Σ^Π on 100.0 % of the cells, and `np.maximum` is the
identity there; `tools/test_clamp.py`: written, not run). Through the p1A copy: not reached (the run was stopped before
it printed Σ^Π); R-WP-F1 expects Σ^Π on every cell, and F's W on the store will move, since the cells over which W is
taken change. W-L2's own copy of wpfrun (`cons/wl2/wpfrun.py`, 8639462e) keeps the unclamped line, so W-L2 on a store
still proves Σ^Π on fewer cells than it could; W-L2's figure is bound into nothing (m14), and I left it as it is.
Anything that imports `S/wpprov2/prov_p1A2/cons/wpf/wpfrun.py` directly (WP-F2's s_η0 producer reads prov_p1A2) gets the
unclamped code; it should read the install `P` of §11, as R-WP-F1's commands do through `WPF1_PROV=$P`.

**R-WP-F1's run procedure fits** (by reading) my §11 as C6a (F1-a), C7 (F1-b), C7a (F1-c), with these changes: its
precondition 1 (code.md5 50e9f35f, wpfrun 903f8356, drun 8343db35) becomes the install check of C0, since `P` now
carries the clamp and the fixed drun; every drun and job.sh call gets `WPPROV_HOME=$P` (both default to WP-PROV2's
directory, m17) and every command `WPF1_PROV=$P`; the fixed drun's whole-string NAME test accepts its names
(`pass_k/F1a`, `pass_k/F`, `pass_k/F1c`) and logs (`pass_k_F1a.log` and the like). Its step numbers are WP-PROV2's; the
map is at the end of §11. `WPPROV_CASE` defaults to 1A in every consumer and is compared with nothing (m22); it is p1A's
only case, so no figure moves, and §11 sets it on every command. F1-d does not fit as written: "H takes s_ρ from
cinf_k.json" has no route, and the fixed hbind refuses a case file edited by hand after h_conv (§11, note on F1-d).
WP-F2's s_η0, meant to run after F1-c, has the same want of a route; until one exists H runs on the case's own s_ρ and
s_η0. R-WP-F1's F1-d also asks that G's and H's outputs record SHA_u and the md5 of `cinf_k.npz`; nothing records them
yet (rowc takes C_(∞,ρ) and C_(∞,0) as typed numbers), so §11 has the coordinator record them by hand at C9b.
