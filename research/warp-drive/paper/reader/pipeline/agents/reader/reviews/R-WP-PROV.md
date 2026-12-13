# R-WP-PROV: a line-by-line reading of WP-PROV (the provider between the jets-pass store and E, F, G, H)

Reader: R-WP-PROV. Report read: `research/warp-drive/paper/reader/notes/reports/WP-PROV.md`, md5 3084ac02f436a6ac9b89e72a21aec7cb,
786 lines. Code read in `S/wpprov/` (S = the session scratchpad), every md5 in the report's Files table matching
(storeprov d14ad2d7, adapters 9f31d490, selftest 22f5b9a0, planner 961fcfd1, k3part 47c0cad6, rundigest 70f56960,
h_conv 0707b3a1, hbind 318d04ce, mono cf0e37b6, job.sh 3c49c957, drun.sh ab5ad9c2, wpfrun 37f736d7, e_run 965de621,
wpp_e2e 2255cebf), and wpd.py 15288c29 read in place in `S/wpdp/` and never run.

Ground rules held. I edited no repository file, committed nothing, ran nothing against p1A and wrote nothing under
`S/wpdp/`. I listed p1A and copied its config, level-0 plan, 41 complete chunks (c00000–c00040, each `.npz` sha256
equal to its `.sha256`), its gphi record and one superseded chunk into `S/rwpprov/p1Asnap/` at 21:57 UTC. Every rerun
was made in my own copy `S/rwpprov/w/` (WP-PROV's tree with paths repointed), one job at a time, at nice 19, one
thread, autogroup 10, oom 800, with more than 4,000 MB free; the largest peak was 443 MB. My files total 66 MB. The
running log is `S/rwpprov/NOTES.md`.

## Verdict

**CONFIRMED WITH THE FIXED COPY AND FIXED CODE**, for what WP-PROV claims to have built and measured: the provider's
reading of the store, its proof (a)–(h), the connections to E, F, G and H, the refusals, the ϖ′ measurement, the
monotonicity measurement and the one-set binding. Every figure I reran reproduced to the last bit (the hbind set ids
differ only because they carry file paths, n4). Three findings are graded M, each fixed: the planner's unguarded
deletion (M1) and the under-bound per-element records (M2) in code (`S/rwpprov/code_fix/`), the K₃/𝔰₁ bound (M3) in
the text (`S/rwpprov/WP-PROV.fixed.md`). The m findings are fixed in code where they are code (m2, m10, n2) and in the
fixed copy otherwise.

It is **not** a certification plan yet. The end of §3 lists what is missing before certification is a matter of
running commands; the largest items are the refinement loop (E's part is not affordable on wpd's isotropic store),
the evaluator, W-L2 and SLAB-G dumps at the new 𝔰₁^Ξ, G's fifteen per-cell inputs that come from F and PORT-B, and the
row constants with no producer.

## 1. Findings

### M (a bound that does not hold, a test that proves less than claimed, a hazard, a plan step that can lose data)

**M1. `prov/planner.py` lines 106–107 delete OUTDIR without a guard; plan step 4 (report line 630) can delete the
live run.** `if os.path.exists(a.out): shutil.rmtree(a.out)`. With OUTDIR equal to the run, inside it, holding it, or
any existing directory (for example `$P/out`, which holds every result), the planner removes it. Demonstrated on a
throwaway copy of the p1A copy (`S/rwpprov/haz/run1`, 1.5 MB): `planner.py run1 run1 --box … --leaf 0,5` exited 1
after deleting everything but an empty `levels/` (8 KB left). Step 4 names the argument only as `OUTDIR`.
Fix: `code_fix/prov/planner.py` (e2e77798) refuses an existing OUTDIR and any OUTDIR that is, is inside, or holds the
store (by realpath), and deletes nothing. Tested: all three refused on a second copy, which was left intact; the
normal dry run writes `L00.npz`/`L01.npz` byte-identical to WP-PROV's `plan_dry` (md5 720ffa07, 327bc50b).

**M2. `prov/storeprov.py` lines 699–721, `element_record`, checks less than the report says, and what it misses lets a
wrong-direction 𝒢^ρ through labelled PROVED.** It checks the `.sha256`, then `meta.get('background', cfg)` (vacuous
when the key is absent), then NaN only. It does not check +∞, a negative value, `kind`, `element`, `mu` or `kmax`
(nor, for CF, the case μ). The report says the record's "finiteness" is checked (lines 211, 707) and lists the
background as a binding (line 158). `h_conv.py` line 94 labels whatever it returns PROVED. Run with my damage script
(`S/rwpprov/tests/dmg.py`, 1.2 CPU-s) on copies of p1Asnap, the shipped provider **served**:
- element (1,1)'s record placed as element (2,1)'s (valid `.sha256`): 𝒢^ρ 10.5556 served as (2,1)'s;
- a record whose meta has no `background` (or `kind`, `element`, `mu`, `kmax`): served;
- a record at kmax 2 (`Grho` = max over |J| ≤ 2): **2.0149 served against the true 10.5556**, a smaller upper end,
  which raises H's element target ρ_e = 10^pin/(2𝒢^ρ_e) by a factor of 5.2;
- 𝒢^ρ = +∞ and 𝒢^ρ = −1: served.

No current value is wrong: wpd's gphi pass writes the right meta, and p1A's (1,1) record carries kind `gphi`,
element [1, 1], μ 1.0, kmax 3. The finding is that the check the report relies on to replace P-RES2's 2.187 and
R-PHI-C's 0.27 does not bind the record to its element or its quantity. Fix: `code_fix/prov/storeprov.py` (81e6e73f)
requires `meta`, `background` equal to the config's, `kind`, `element` equal to the file's element, μ = 1 and
kmax = 3 for gphi, `mu_decimal` equal to the case μ (1e-05 for 1A) and kmax = 4 for CF, CF's `finite` flag, and every
value finite and ≥ 0. With it all five damages are refused (`binding` or `quantity`) and the real record is still
served (10.555642475458704, on p1Asnap and on WP-PROV's p1A copy). `code_fix/prov/selftest.py` (e2bc9ffe) adds
section 16b (a control and seven refusals) and gives the CF test records the meta wpd4 writes.

**M3. Report lines 470–474 (and 44, 696–698): "p1A refines while a leaf's K₃ exceeds 21,332.03, so its final K₃ can be
up to that, and 𝔰₁ … would then be about 7.8 times smaller" is not a bound.** wpd.py lines 722–725 write DONE.json
when no leaf is hot **or** when `lev >= maxlev` (5 for p1A), with `complete: false` and the message "maxlev reached
with N hot leaves"; `progress` (line 782) says K₃ must not then be read against the rule. In that case the final K₃ is
bounded only by the level-0 value: 13,856,468.9 at the picked row on element (1,1) alone (my k3part rerun), where
𝔰₁ = 8x^z/(8x^z + 5K₃) is about 5,040 times smaller than the case's; element (1,2)'s stored k3_1A reaches 1.848·10⁷.
Two smaller points: wpd's threshold is on k3 at s_b = 10⁻⁴ (`is_hot`, the stored `k3_1A`), while H reads K₃ at the
row's s_flat = 3·10⁻⁴, about 0.10 % higher on element (1,1) (13,856,468.9 against the stored maximum 13,842,285.6);
and if every hot leaf is cleared the factor is not "about 7.8" but anywhere from about 0.93 to 7.76 on the two
elements written so far, because the level-0 k3 is bimodal: the largest non-hot value is 2,472.5 on element (1,1) and
2,568.3 on (1,2) (in p1Asnap), below the case's 2,749.65, and the hot values start at the threshold. Fix (text, in
the fixed copy): state both cases, and add to the plan a check of DONE.json's `complete` and refine.log's last `hot` before K₃ is read (step 1a below).

### m (a gap or mislabel that changes no bound)

**m1. G's fifteen per-cell inputs are missing from the inventory (report §1.2, lines 100–113, and the bottom line,
lines 115–122).** `wpp.py` line 194, `INPUTS = ('k1mu', 'xpsi', 'xpsiq', 'zfr', 'C1', 'krec', 'C1r', 'krecr', 'k2',
'C10', 'krec0', 'f0', 'f1', 'f2o', 'f2i')`, and line 196, `ZEROTH_DIRECT = ('CP0', 'CP00')`. Only 𝔵^ψ and 𝔵^ψ_q appear
in §1.2. WP-PROV's own G run on the p1A copy shows all fifteen and CP0, CP00 under `fell_back_cell_pieces` at every one
of its 10,651 cells, that is, taken from the stub. They are labelled FLOAT, so no PROVED figure is wrong, but the
sentence "What keeps every final figure FLOAT is … the rates, the row constants of §1.2 …, the 𝒮₀ step, and WP-I's
B3" is incomplete: S_F stays FLOAT after every listed item is built. Fix: a row in §1.2 and a clause in the bottom line
(fixed copy).

**m2. `job.sh` line 10 always logs `rc 0`, and job.sh always exits 0, so `drun.sh` (lines 10, 22) always records and
returns 0.** `echo "end $(date -u +%FT%TZ) rc $?"` takes `$?` after the `$(date …)` substitution. Seen in my own
first selftest call, which failed with a FileNotFoundError and logged `end … rc 0`; only the CPURUN line carries the
real code. With drun, a failed consumer run still writes `NAME.digests.json` with `moved: false`, and line 17 hashes
whatever file sits at OUTPUT, possibly an earlier run's. Fix: `code_fix/job.sh` (4d33b1e3) keeps `rc=$?`, logs it and
exits with it; `code_fix/drun.sh` (1f48977a) records `rc` in the digests file and exits nonzero on a failed run, a
missing output or a moved digest. Both take `WPPROV_HOME` (default `S/wpprov`).

**m3. The binding in §8.4 (lines 572–590) is weaker than the text says.** In `hbind.py` (lines 144–145) `--input`
and `--s1-used` are optional, so a store-read set binds with no F or G digest at all; the plan's step 8 passes them,
but nothing requires it. W and S_F reach H by hand (`h_conv --W/--SF/--dW/--dSF`), so nothing ties the W that H used
to F's output file or its sha256, and bind does not read drun's `output_sha256`. `eps_sharp` is H's `delta_budget`
(hbind line 97), which is ε̄ only under the default policy (h.py line 597; every case file in `rwph/code_fix/wph/cases`
uses the default, so nothing is wrong today). Fix (stated in the fixed copy, not coded): with `--store`, require
`--input F`, `--input G` and both `--s1-used`; have h_conv read W and S_F from the output files named in those digests
and record their sha256; refuse in bind a digests file with `rc` ≠ 0 or an output sha256 that does not match; refuse a
case whose policy `delta` is not `eps_bar`, or record both and check δ_w ≤ min(ε̄, δ).

**m4. Plan step 5 "with F's leaf 𝔰₁ set to 𝔰₁^Ξ" (line 631) has no mechanism, and step 6 needs a dump nobody plans.**
`wpfrun.py` line 109 reads `s1 = st.scal('k_s1')` from the evaluator dump; there is no switch. F at 𝔰₁^Ξ needs the
evaluator (and W-L2) rerun at that 𝔰₁; G needs SLAB-G's dump at it (step 6 names `sg/<SLAB-G's dump at 𝔰₁^Ξ>`).
Neither run is a step or costed. Fix: a step 2c (below) and an entry in What is left.

**m5. Plan steps 5 and 6 hash the wrong files.** Step 6's OUTPUT `$P/out/g_p1A.log` does not exist (job.sh writes the
log to `$P/logs/g_p1A.log`), so `output_sha256` is null. Step 5 hashes the account file, not F's W
(`cons/wpf/out/wpfrun_s1_A.json`). Fix: name the consumers' result files.

**m6. The plan has no undo and does not check how p1A finished.** Step 4 writes a level into the live run, and wpd has
no command to remove one; drun overwrites `out/NAME.*.json` on every rerun; step 5's "save `out/` first" is the only
protection. Fix: per-pass output directories and names (F_k, G_k), the DONE.json check (M3), and the statement that
step 4 is irreversible and needs the owner.

**m7. R6's rationale (lines 497–498) is wrong, and "restored" would lose a record.** wpd's REFINE (lines 696–725)
refines the hot leaves of every level only while `nhot > 0` and `lev < maxlev`. When p1A ends complete, no child of a
named, non-hot leaf can be hot (children store min(own, parent's) letters and k3 rises with them); when it ends at
maxlev, the next REFINE writes DONE at once. The real reason DONE.json must be set aside is that `next` (lines
616–618) answers DONE and the workers stop. Restoring the old DONE.json afterwards would replace the record wpd writes
after the named level. wpd's own `retol` (lines 743–745) shows the right move: rename DONE.json aside and let wpd write
the next one.

**m8. `refine-named` inside wpd.py (lines 500–502, 693–695) would change wpd.py's md5.** The provider accepts L4
records only from the install that names wpd.py 042da6c7 (`ACCEPT['l4_wpd']`, storeprov line 48). A new subcommand in
that file moves the md5, so either ACCEPT is re-pinned with a reader's check, or the subcommand is a separate program
that imports wpd's `write_level`, `bisect` and `flags` and leaves wpd.py untouched. Nothing in wpd forbids a level
beyond maxlev written that way: `next` claims the new chunks, and the following REFINE writes DONE because
`lev >= maxlev`.

**m9. The inventory label "PROVED (WP-D's jets pass under WP-GF's fixed engine)" (line 77) is wrong for c00000–c00023.**
Those chunks carry wpd 1477e3e6 and no `gf_md5`; c00024 on were rewritten under 15288c29 and gf 1e5294a6. The provider
does not check the engine (my damage `old-chunk`: p1A's superseded c00024 put back with its own `.sha256` is served;
its values agree with the rewrite to ≤ 3·10⁻¹² relative). WP-GF says the old engine is sound and looser, so this is a
label. Fix: say which chunks are which, and that the engine is not checked.

**m10. Checksums are checked on one open and the bytes loaded on another, and results are cached once per process.**
`checked()` (line 114) hashes the file; `np.load` (lines 257, 411, 459, 470, 503, 511, 707) reopens it. A file replaced
between the two would be served under the old hash. drun and h_conv bracket F, G and H with digests, E has no bracket.
Fix: `code_fix/prov/storeprov.py` adds `load_checked`, which reads the bytes once, hashes them and loads from memory,
and uses the cached chunk ids instead of reloading the chunk in `_side` and `_l4`.

**m11. W-L2's final W through the provider was never run** (report line 709, What is left 9), although step 5 names
it. The connection is through the patched `wpfrun.py` that `wdrun2.py` imports; it is untested.

### n (wording)

- **n1.** "at least 1.386·10⁷" (line 470) and "at least 1.39·10⁷" (line 44): the value is 13,856,468.9, so a lower
  bound should read 1.385·10⁷.
- **n2.** `rundigest.py` raises IndexError (exit 1) on an empty `.sha256` instead of listing the file as incomplete.
  wpd writes `.sha256` atomically, so this needs a damaged run. Fixed in `code_fix/prov/rundigest.py` (a50d1114):
  listed under `incomplete`, digest unchanged.
- **n3.** The planner cannot name a parent with an infinite stored letter: `pq` comes from `value_at`, which refuses
  +∞. A failed cell cannot be refined by name.
- **n4.** A set's `set_id` depends on file paths (the set records them). My rerun of `hdemo.sh` gives sets c655647e…
  and 01fd3b0f… where WP-PROV has c6ac3d88… and 5e3cd323…, with every target identical. Stricter, harmless; worth a
  sentence in §8.4.
- **n5.** §8.2 line 559, "in all 76 instances the row admissible at the end is admissible at the truer constants": 48
  of the 76 are admissible at the end (and all 48 at the truer constants); 28 are admissible at neither. And 38 of
  the 76 (through r_M0) are exact excesses below binary64 resolution in decades (printed `dec` 0.0).
- **n6.** `hdemo.sh` moved S_F by the gross 1.1339 decades, while the summary quotes the net 1.127. The gross is the
  conservative choice; say so.

## 2. The nine checks

### CHECK 1. Inventory

Direction, key, level and status of every row of §1.1 agree with the code I read: letters L1–L3, LR0–LR3, H0–H2 upper
(stored as min(own, parent's)); couplings and ℋ_m from the cpl sidecar, upper; ℱ from cpf2, upper; ℳ^ℵ, 𝒜^Ξ from ax,
upper; Λ₄, Λ^R_4 from the L4 records; Eo_, Ei_, T_lo, lamM_lo lower; K₃ from the stored letters through k3b; 𝒢^ρ and
𝒞_f from per-element records. Values are read at leaves only: `_kept` meets the cover's cells, which are leaves and
holes, and a hole meeting the box inside D^κ is a refusal.

ϖ′, rerun: on my copy of WP-PROV's p1A copy, F with Λ₁, Λ₂ as [0, U] gives W `entry_txtPi1L2` = 12.321921895471224
(191.3 CPU-s, 441 MB) and with `WPPROV_VARPI_POINT=1` the same to the last bit (205.8 CPU-s, 443 MB). The two cell
files are byte-identical to WP-PROV's (md5 ec0d7696, 0e5920d4). `fcmp.py` gives 38 of 41 arrays identical and only
CrP, CrL, CrL2 changed, at 256 cells, by at most −0.1419 decades, exactly as reported. Lower end 0 is sound and does
not move W. Confirmed.

The (2,1) gphi record can replace P-RES2's 2.187 and R-PHI-C's 0.27: the record's `Grho` is the maximum over |J| ≤ 3
of 𝒢^Φ_J at μ = 1 over the element's chart, an upper end, which is the quantity P-RES2's float 10^2.187 stood for
(2𝒢^ρ_21), and R-PHI-C's 0.27 only covered the gap between that float and an enclosure. Confirmed, on two
conditions: the record must be bound to its element and quantity (M2, fixed), and (2,1)'s record is not yet written
(p1A has only el_1_1 at 22:29 UTC).

Gap: G's fifteen per-cell inputs (m1).

### CHECK 2. The proof (a)–(h)

- (a) Outward map. `from_uv` takes ξ = asinh((u + 1)/A) with arb and keeps the lower end of the lower corner and the
  upper end of the upper (`lo_fr`, `hi_fr`); `from_chart` takes the chart's binary64 constants as exact rationals and
  rounds u outward. A mutant with a float point map (`from_uv_float`) fails the selftest's outward check against a
  400-bit reference. Holds.
- (b) Tiling. `_structure` checks the level-0 product grid per element, that every child is wpd's bisection of its
  parent, that each cell is refined once and that no cell is repeated. My three new overlaps are refused (`plan`):
  child 3 twice with child 4 missing, child 3 widened to its parent's t range, and a level-0 box repeated. Holds.
- (c) Drop rule. D^κ's complement in D̄ is an up-set in (u, v) because τ₁ and τ₂ increase in both, so testing the
  cell's lower corner with a lower end of u is a proof; the float screen is used only to keep a cell, never to drop
  one. Holds.
- (d) Max over upper ends, min over lower ends, over closed boxes. Line 611; the meet uses closed intervals. The
  `up_takes_min` mutant fails six selftest checks. Holds.
- (e) Leaves only. Holds (above).
- (f) Bindings. Every chunk, sidecar, plan, L4 and per-element record is checked by `.sha256`; sidecars by module md5,
  name, `chunk_sha256` and background; L4 by kind, install md5s, mock, computed. They are checked once per process and
  cached, not on each read (m10). The `checked_noop` mutant fails four checks and `no_sha_binding` one. The
  per-element records were under-bound (M2).
- (g) No FLOAT upgrade. Store values are PROVED only in pure mode; hybrid is FLOAT; G's pure mode stays FLOAT because
  its fallback is kept, which is conservative. The one place a value could be labelled PROVED without the binding the
  text assumes was 𝒢^ρ (M2).
- (h) Directions. Adapters pass [0, U] for upper keys and [L, ∞) for lower keys (T_lo, lamM_lo, Eo_, Ei_); E uses the
  upper end of the couplings and ℱ and the lower end of Eo and Ei, with Eo_1 = Ei_0 = 0 exactly; F's varpip is
  monotone, so [0, U] gives both ends; G uses the upper end, or the lower end floored at 0. Holds.

### CHECK 3. Connections

Switch unset: E's stub run in my copy prints "fix 1A depth 1: 3233 cells, max lam 0.9970788149732, 0 fail" (6.9
CPU-s), as reported; F's stub run gives W `entry_txtPi1L2` = 11.928497971430534 and a cell file byte-identical to
WP-PROV's (md5 361c953c, 180.6 CPU-s, 430 MB). That the switch-unset output equals the unpatched consumer's rests on
WP-PROV's comparison and on the diffs against the consumers' originals, which I read: the hooks act only when the
switch is set. Switch set: E's four damaged runs, F's two p1A
runs and H's demo all went through the provider and reproduce WP-PROV's outputs. G was not rerun (500–780 CPU-s per
run); I checked its figures from WP-PROV's logs: SF_o 14.560788566205085 (stub), 15.69463915381859 (p1A copy),
14.567378110284375 (a store that serves nothing), so +1.1339 gross, +0.0066 of partition effect and +1.1273 net,
as the report says.

### CHECK 4. Refusals

Rerun four of the five damaged copies of the pilot (`tamper`, `md5`, `hole`, `interior`): the refusal counts
(checksum 1,176; md5 792; gap 2,143,110; interior 256), the maximum λ (1.0065278404690 for the first three,
5.0590898104693 for `interior`) and the fail counts are identical to WP-PROV's. New damages (`tests/dmg.py`): the three
overlaps are refused; the empty `.sha256` is refused (`checksum`) by the provider and crashes rundigest (n2); the five
per-element damages are served by the shipped provider (M2) and refused by the fixed one; p1A's superseded c00024 is
served (m9).

### CHECK 5. Selftests and negative controls

`prov/selftest.py`: 61 checks, 0 failed (1.7 CPU-s, 78 MB). `hbind.py selftest`: 23 checks, 0 failed (0.8 CPU-s).
The negative controls work: four mutants of storeprov in copies (`tests/mkmut.py`, `S/rwpprov/mut/`) fail their
checks (checksum not compared: 4 fail; upper ends taking the minimum: 6; a float point map for ξ: 1; the sidecar's
`chunk_sha256` binding skipped: 1), and hbind with the `set_id` comparison removed fails 2 (the certificate naming
another set; the stub's certificate against the store set). The fixed provider's selftest: 69 checks, 0 failed (2.4
CPU-s), run from `S/rwpprov/cfx_run/` (a copy of `code_fix/prov` beside links to `vendor/`, `pilot/`, `cons/` and
`p1Acopy/`, since `k3_sup` imports `../vendor/k3b`).

### CHECK 6. Resolution

- E's λ 4.45–4.95 at the pilot's three served cells: 4.9547, 4.7135, 4.4537 with the full store; 5.0591, 4.8220,
  4.5643 with the couplings only (my `interior` rerun: 5.0590898104693); 0.976, 0.977, 0.965 with ℱ only (WP-PROV's
  run, not repeated). The couplings decide it. Confirmed.
- F's +0.393 is ϖ′'s upper end (CHECK 1). Confirmed.
- G's +1.127 (net) confirmed from the logs (CHECK 3).
- K₃ ≥ 1.386·10⁷: 13,856,468.9 (n1). Threshold (8/cap − 8)/5 = 21,332.0333 with cap 7.499894532733134·10⁻⁵: the K₃
  at which 𝔰₁ = cap meets the x condition with x = 1; confirmed. "About 7.8× smaller": M3.
- Pins (−21.33, −21.48): reproduced (`hdemo_r.sh`, outputs in my `out_r/`), with K₃ refused at every row because the
  p1A copy lacks c00029 onward, so the case's K₃ stays (FLOAT), as the report says (lines 336–338); 𝒢^ρ served for
  (1,1) only; 𝒞_f refused.
- Planner rules R1–R5 agree with wpd (`bisect`/`snap_mid`, `write_level`'s chunking, `plev`/`parent`/`pq`, the may
  flags and the provider's drop proof); R6 does not (m7). The dry run reproduces byte for byte. Cost per refined leaf:
  8 children × (letters 20.5 + cpl 12.7 + cpf2 45.5) = 630 CPU-s, or with cpf at MMAX = 3 (155.4) 1,509, which is the
  planner's 630 and 1,500.
- refine-named: what it must do and what stands in the way are in m7 and m8.

### CHECK 7. H with ends

`mono.py` rerun on the three case files: 76 instances, `[('R_0', 'rho_t'), ('r_M0', 'rho_t')]`, 0 admissible at the
end and not at the truer constants, every line identical to WP-PROV's log (2.8 CPU-s). The count is right (each
instance is an exact excess of Fractions); 38 are through R₀ (largest 1.36·10⁻¹⁰ decades) and 38 through r_M0, below
binary64 resolution (n5). I read rundigest, drun.sh, h_conv and hbind in full. One store digest and one 𝔰₁ per set
hold as built, with the gaps of m3. hbind's demo: the two consistent checks hold (exit 0), the two mixed checks are
refused "mixed runs" (exit 3), the stub's values re-held against the p1A set fail rho, f and δ_w (exit 1). R-T-87
item 15: §8 meets its five points (non-monotone in R₀ + r_M0, L_η and 𝔰₁; sound by lem:appc-closing applied to one
set; one 𝔰₁; no mixing; re-hold after a new set).

### CHECK 8. Run plan

Section 3 below.

### CHECK 9. Costs and facts

Every md5 in the Files table matches. My CPU-s agree with the report's within noise: selftest 1.7 (1.9), hbind 0.8
(1.0), mono 2.8 (2.5), k3part 1.2 (1.4), hdemo 1.2 (1.2–1.4), F store 191.3 (205.6), F point 205.8 (203.8), F stub 180.6 (194.5), E damaged
11–12 (11–12), E stub 6.9 (6.8, 7.6). p1A's pace: 44 of 96 level-0 chunks at 22:29 UTC against 33 at 20:26 and 39 at
21:37, about five an hour, so level 0 ends near 09:00 UTC on 13 December (estimated), then the K₃ levels.

## 3. Run plan, after p1A's post-passes

Conventions: `RUN=S/wpdp/runs/p1A`, `P=S/wpprov`, `H=S/rwph/code_fix/wph`. Every command through the fixed `job.sh`
(or `drun.sh` for steps 5–6), one at a time, with `free -m` above 4,000 MB. The provider takes no claim and writes
nothing under RUN, except step 4, which is the owner's. Pass k uses `$P/out/pass_k/` and digest names `F_k`, `G_k`,
so no pass overwrites another.

| step | precondition | command | check | writes | undo |
|---|---|---|---|---|---|
| I | WP-PROV and a reader accept `code_fix/` | copy `code_fix/prov/*`, `job.sh`, `drun.sh` over `$P` | md5s as in §4; step 0 | `$P/prov`, `$P/*.sh` | restore the md5-named originals |
| 0 | — | `cd $P/prov; python3 selftest.py`; `python3 $P/cons/wph/hbind.py selftest` | 69 checks, 0 failed; 23, 0 | `$P/test`, logs | `rm -r $P/test` |
| 1 | DONE.json, the four installs (cpl addq; WP-L4 install with L4 and CF; cpf2 addq IMAX = 0; ax addq), gphi for all four elements, no worker holding a claim, the owner's agreement | `storeprov.py check $RUN`; `rundigest.py $RUN --out $P/out/pass_k/digest.json` | cover complete; census with no `missing-leaf`, `md5`, `binding`, `interior`; gphi 4/4, CF 4/4; `incomplete` empty | the digest file | delete it |
| 1a | step 1 | read `$RUN/DONE.json` and the last line of `$RUN/refine.log` | `complete: true`, `hot: 0`. If not: the owner runs `wpd.py retol RUN thr --maxlev N` and the workers go on; nothing below is run | nothing | — |
| 2 | 1a | `storeprov.py k3 $RUN 1e-05 θ s_b` for every H row | finite; at (10⁻⁵, 11/16, 10⁻⁴) equal to the maximum stored k3_1A and below 21,332.03 | log | — |
| 2b | 2 | `h.py s1 0.2 <K₃ at s_flat> 0.0003 0.001875 0.00022499683598199398 6` | an exact 𝔰₁^Ξ, written to `pass_k/s1.txt` with its sha256 | `s1.txt` | delete |
| 2c | 2b | **not built**: the evaluator dump, W-L2's leaf records and SLAB-G's dump at 𝔰₁^Ξ | F's `k_s1` and G's sg dump at 𝔰₁^Ξ | new dumps | delete |
| 3 | 1 | `e_run.py 1A 1 --prov store --pure`, then hybrid and depth 2 | no refusal; `passthrough_all_same`; λ labelled PROVED for the store's inputs. Expect λ > 1: the failing cells are step 4's input | `pass_k/e_*.json` | delete |
| 4 | 3, and the owner | fixed `planner.py $RUN $P/plans/pass_k --box …` (a new directory); then the owner's refine-named (not written; m7, m8), the workers, every addq, WP-L4 on the new level | plan accepted by the tiling check; after the level, back to step 1 with a new digest | `$P/plans/pass_k`; **a new level in RUN** | the plan: delete. The level: **none**, wpd has no removal; any set bound before it stays usable whole |
| 5 | 1–2c, digest D_k | `cd $P/cons/wpf; mv out out.pass_{k-1}` if present; `$P/drun.sh $RUN F_k $P/cons/wpf/out/wpfrun_s1_A.json pass_k_f.log 5400 env WPPROV_STORE=$RUN WPPROV_PURE=1 WPPROV_ACCT=… python3 wpfrun.py 1 A` at 𝔰₁^Ξ; W-L2's final the same way | `rc 0`, `moved: false`, digest D_k, `fell_back` empty, fpass 100 %, F prints 𝔰₁^Ξ | F's out, the digests | `mv` back |
| 6 | as 5 | `$P/drun.sh $RUN G_k <G's SF json> pass_k_g.log 5400 env … python3 wpp_e2e.py ev/… sg/<dump at 𝔰₁^Ξ> 50` | `rc 0`, `moved: false`, digest D_k, `passthrough_all_same`; S_F stays FLOAT while m1's inputs are the stub's | G's out, the digests | delete |
| 7 | 5, 6 | `h_conv.py $H/cases/1DA_form_cr1.json pass_k/h.json --store $RUN --s1 <𝔰₁^Ξ> --W <from F_k's output> --SF <from G_k's output>`; `h.py run pass_k/h.json pass_k/h_res.json` | not `store-moved`; digest D_k; K₃ served for every row; 𝒢^ρ for all four; hypotheses hold at the picked row | `pass_k/h*.json` | delete |
| 8 | 7 | `hbind.py bind … --store $RUN --input F=…F_k.digests.json --input G=…G_k.digests.json --s1-used F=<𝔰₁^Ξ> --s1-used G=<𝔰₁^Ξ> --out pass_k/hset.json` (all four options required by this plan) | BOUND; digest D_k; 𝔰₁ = 𝔰₁^Ξ | `hset.json` | delete |
| 9 | 8 | `hbind.py check pass_k/hset.json CERT --store $RUN` per certificate | HOLDS, no NOTE | — | — |

If any digest moves between steps 5 and 9, the pass is abandoned and repeated from step 1 as pass k+1.

What is missing before certification is a matter of running this plan:
1. p1A complete (`complete: true`), the four installs, and the gphi records of (1,2), (2,1), (2,2).
2. The refinement loop: refine-named (m7, m8) and its cost (§5), of which E's part is not affordable on this store.
3. Step 2c: the evaluator, W-L2 and SLAB-G at 𝔰₁^Ξ (m4).
4. G's fifteen per-cell inputs and CP0, CP00 (m1), F's and PORT-B's, today the stub's.
5. The row constants r_Mρ, r_M0, C_ρε, c_εM, s_ρ, s_η0 (no producer); R_ρ, R₀ on FLOAT inputs; the map from k₃^ψ to
   R₂₂, R₂₂Q.
6. The 𝒮₀ step for 𝒞_f; WP-I's B3; φ_ij wired into H's case files.
7. The rates: E must pass on proved inputs.
8. The code fixes installed and re-pinned, and m3's binding changes made in hbind and h_conv.
9. W-L2's final W run once through the provider (m11).

## 4. Fixed files

| file | md5 | what changed | tests rerun |
|---|---|---|---|
| `S/rwpprov/code_fix/prov/storeprov.py` | 81e6e73f0442d92250f70f2fade41d7d | `load_checked` (read once, hash, load from memory) used for plans, chunks, sidecars, L4 and per-element records; cached chunk ids; `element_record` binds background, kind, element, μ, kmax (CF: case μ, kmax 4, `finite`), refuses non-finite or negative; `ACCEPT['cf_mu']` | selftest 69/69; dmg.py all refused; the real record served |
| `S/rwpprov/code_fix/prov/selftest.py` | e2bc9ffee244cbe9d47d7da4009facc4 | section 16b (8 checks); CF test meta as wpd4 writes it; paths relative to the provider's home (`PH = dirname(HERE)`), so it runs unchanged once installed in `S/wpprov/prov` | 69/69 |
| `S/rwpprov/code_fix/prov/planner.py` | e2e77798666ea46017485bcaef832dfe | no rmtree; refuses an existing OUTDIR and one that is, is in or holds the store | the three refusals; dry run byte-identical |
| `S/rwpprov/code_fix/prov/rundigest.py` | a50d1114e553c807dffb27e5b4127a7c | an empty `.sha256` is incomplete, not a crash | dmg.py `empty-sha-dg` |
| `S/rwpprov/code_fix/prov/adapters.py` | 9f31d490b1a325e67bbc910c555028ae | unchanged copy | — |
| `S/rwpprov/code_fix/job.sh` | 4d33b1e345c22e25cf99b717fe1fa90a | real rc logged and returned; `WPPROV_HOME` | used for no run (my runs used the original, whose log line I read past) |
| `S/rwpprov/code_fix/drun.sh` | 1f48977a2ff1a037487e433e672a9adf | records rc; nonzero exit on a failed run, a missing output or a moved digest; `WPPROV_HOME` | not run against a store |
| `S/rwpprov/tests/dmg.py` | 4bc736c1903456baac76ff74c60f4cfd | the new damages | run on both providers |
| `S/rwpprov/tests/mkmut.py` | dc4e6399d2a362943fda3383f12f9e06 | the five mutants | run |
| `S/rwpprov/tests/mkfixed.py` | 4622626347a9a48957bc902288c767a4 | writes the fixed copy from the report (md5 asserted) by exact, unique replacements | run |
| `S/rwpprov/WP-PROV.fixed.md` | 127b9df915ceabc3fdd07a926d9906dc | the report with M2's, M3's, m1, m3, m4–m9, n1, n5, n6 corrected (20 places marked [R-WP-PROV]) and the plan's corrections, pointing to §3 here | — |

## 5. Refinement-loop cost (estimated)

Unit costs (WP-AX, measured): letters 20.5 CPU-s per cell, cpl 12.7, cpf2 45.5 (cpf at MMAX = 3: 155.4), ax about
0.002; a refined leaf (8 children, every addq the planner's R5 requires) 630 CPU-s with cpf2, 1,510 at MMAX = 3. One
level over all 2,880 level-0 leaves: 330–380 CPU-h (WP-AX, MMAX = 2) to about 1,200. This machine gives at most 96
CPU-h a day, and less while p1A runs.

- **E: not affordable on wpd's isotropic store; 10⁴ to 10⁶ CPU-h, central 10⁵.** At the stub, 1,955 of E's 3,233
  cells have λ > 0.9, 1,090 above 0.95, 231 above 0.98, 70 above 0.99, so E needs enclosures within a few per cent
  almost everywhere and within 1–2 % at a few hundred cells. WP-CPL measured (FLOAT) that the couplings come within
  0.199 % at half-width 2⁻¹⁰ at the tightest cells for 30 of 34 quantities and at 2⁻⁹ (p1A's level 5) for 23. Each
  isotropic level multiplies the cells under a region by 8: three levels everywhere is 1.47·10⁶ cells, about
  3·10⁴ CPU-h with cpf2; four levels about 2.6·10⁵; the tight cells need five to seven. WP-CPL's own figure for
  uniform 2⁻¹⁰ is 4·10⁵ CPU-h provisional, about three times that in production. Only an anisotropic, cell-by-cell
  route (WP-CPL's: about 210 CPU-h in production for V0x's four tightest cells, x adaptive) is in reach, and the
  number of cells it must reach is the open quantity.
- **F: 15 to 3,000 CPU-h, central about 350 (two levels under about 250 leaves).** W is decided on element (1,1) (720 level-0 leaves). With the store,
  483 of F's 848 cells exceed the stub's W, and 30, 58 and 93 lie within 0.1, 0.2 and 0.3 decades of the top
  (WP-PROV's `fwcells.log`). Under them lie roughly 100 to 500 level-0 leaves. The upper ends of Λ₁, Λ₂ must come
  down by about 10^0.39 ≈ 2.5 at the top cells. One level costs 17–90 CPU-h; a second, eight times more, 140–700; a
  third 1,100–5,600. One or two levels is the likely range if the letters tighten as the pilot's couplings did from
  level 0 to 1 (88× to 2–6× over the point value). p1A's own K₃ pass refines 80 of element (1,1)'s 720 leaves
  without cost to F.
- **G: 30 to 10⁵ CPU-h, central about 3·10³.** S_F rose 1.127 decades with one element of four served, and G's
  level-0 letters stand above the stub by medians of 0.35 (LR0) to 1.48 (Lk1) decades and 90th percentiles of 0.68
  to 5.69 (Lk3), over 17,777 served cell pieces (WP-PROV's G log, `log10_store_over_stub`). If S_F is decided by a
  few cells, G costs what F costs (30–300 CPU-h for one or two levels); if by many, one level over the whole store
  costs 330–1,200 CPU-h, two levels 3,000–11,000 and three 24,000–88,000.

**The one measurement that would narrow all three:** the per-level contraction of the stored upper ends, child against
parent and against the point value, for Λ₁, Λ₂, Λ₃, Λ^R_k and the cpl and cpf quantities. It sets the number of levels
each consumer needs, which is the exponent in every figure above. Most of it comes free: p1A's own K₃ pass will write
level 1 under its about 330 hot level-0 leaves (about 2,650 children), and reading their letters against their parents'
is read-only. Running cpl and cpf2 on a few of those level-1 chunks (about 30 CPU-minutes per chunk of 32 cells) adds
the couplings and ℱ. The hot leaves are where k3 is largest, so the contraction there may not match the leaves under
F's and G's top cells or E's tight cells; one planner level on about 20 named leaves under those cells (20 × 630 CPU-s,
3.5 CPU-h) closes that gap. WP-PROV names the same measurement (What is left 2); the free part is new.

## 6. Runs made for this review (all in `S/rwpprov/`, logs in `S/rwpprov/w/logs/r_*.log`, 2026-12-12)

| run | result | CPU-s | peak MB |
|---|---|---|---|
| provider selftest (shipped) | 61/61 | 1.7 | 78 |
| E stub, depth 1 | max λ 0.9970788149732, 0 fail | 6.9 | — |
| E on the damaged pilots `tamper`, `md5`, `hole`, `interior` | counts and λ identical to WP-PROV's | about 11–12 each | — |
| F on the p1A copy, store; with ϖ′ at the point; stub | W 12.321921895471224, the same, 11.928497971430534; cell files byte-identical to WP-PROV's | 191.3; 205.8; 180.6 | 441; 443; 430 |
| fcmp, store against point | 38/41 identical; CrP, CrL, CrL2 at 256 cells, ≥ −0.1419 dec | 0.1 | 32 |
| mono.py, three case files | 76, identical lines | 2.8 | 17 |
| hbind selftest | 23/23 | 0.8 | 51 |
| hdemo (outputs to `out_r/`) | pins (−21.33, −21.48); exits 0, 0, 3, 3, 1 | 1.2 | 52 |
| k3part, element (1,1) | identical to WP-PROV's except CPU fields | 1.2 | 49 |
| dmg.py, shipped provider; fixed provider | see CHECK 4 | 1.2; 0.9 | 57; 56 |
| fixed provider selftest | 69/69 | 2.4 | 82 |
| planner: shipped with OUTDIR = run (throwaway copy); fixed: three refusals, R1 refusal, dry run | run deleted; refused; refused; plan byte-identical | < 1 each | < 60 |
| mutants: checked_noop, up_takes_min, from_uv_float, no_sha_binding, hbind_noset | 4, 6, 1, 1, 2 checks fail | 1.5–1.6 each; 0.9 | 78; 51 |

Not rerun: G (500–780 CPU-s a run; checked from WP-PROV's logs), the `noside` damaged pilot, E on tB2b, W-L2's final.
