"""R-WP-PROV: writes S/rwpprov/WP-PROV.fixed.md from the report (3084ac02) by exact replacements, each asserted unique."""
import hashlib, sys
SRC = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/notes/reports/WP-PROV.md'
OUT = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpprov/WP-PROV.fixed.md'
t = open(SRC, encoding='utf-8').read()
assert hashlib.md5(t.encode()).hexdigest() == '3084ac02f436a6ac9b89e72a21aec7cb'
R = []
R.append(("# WP-PROV report: the provider between the jets-pass store and E, F, G and H\n",
"# WP-PROV report: the provider between the jets-pass store and E, F, G and H\n\n"
"> Fixed copy by R-WP-PROV (2026-12-12), from the report at md5 3084ac02. Every change is marked [R-WP-PROV] and "
"follows the review `S/reader/reviews/R-WP-PROV.md`; the code fixes it refers to are in `S/rwpprov/code_fix/`.\n"))
R.append(("over element (1,1)'s level 0 is at least 1.39·10⁷ against the case's 2,750",
"over element (1,1)'s level 0 is at least 1.385·10⁷ [R-WP-PROV: 13,856,468.9] against the case's 2,750"))
R.append(("| upper | PROVED (WP-D's jets pass under WP-GF's fixed engine), about the production background |",
"| upper | PROVED (WP-D's jets pass), about the production background. [R-WP-PROV] p1A's chunks c00000–c00023 were written "
"by wpd 1477e3e6 before WP-GF's fix (no `gf_md5`), sound but looser by WP-GF; c00024 on by 15288c29 with gf 1e5294a6. "
"The provider does not check the engine |"))
R.append(("| the point and node floors beside W | W-L2 | floors, not inputs | — | — |\n",
"| the point and node floors beside W | W-L2 | floors, not inputs | — | — |\n"
"| [R-WP-PROV] G's per-cell inputs `k1mu`, `zfr`, `C1`, `krec`, `C1r`, `krecr`, `k2`, `C10`, `krec0`, `f0`, `f1`, `f2o`, "
"`f2i` (with `xpsi`, `xpsiq` above: wpp.py `INPUTS`, line 194) and `CP0`, `CP00` (`ZEROTH_DIRECT`, line 196) | G (S_F) | "
"WPF's F5/F7/F8 and PORT-B per WPP §2.4; on the p1A copy all of them fell back to the stub at every one of G's 10,651 "
"cells (`fell_back_cell_pieces`) | not costed | no: the stub's values, labelled FLOAT |\n"))
R.append(("What keeps every final figure FLOAT is outside the store: the rates (E's own test decides them), the row constants of\n"
"§1.2 that G and F do not yet form, the 𝒮₀ step, and WP-I's B3.",
"What keeps every final figure FLOAT is outside the store: the rates (E's own test decides them), the row constants of\n"
"§1.2 that G and F do not yet form, G's fifteen per-cell inputs and CP0, CP00 from F and PORT-B [R-WP-PROV], the 𝒮₀ "
"step, and WP-I's B3."))
R.append(("| gphi, CF records | `.sha256`; `meta.background`; CF: `phic_md5` accepted | checksum, binding, md5 |",
"| gphi, CF records | `.sha256`; `meta.background`; CF: `phic_md5` accepted. [R-WP-PROV] As shipped the background test "
"passes a record with no `background` key, and only NaN is refused; the fixed provider also requires `kind`, `element` "
"equal to the file's, μ = 1 and kmax = 3 (gphi), the case μ and kmax = 4 and `finite` (CF), and finite nonnegative values "
"| checksum, binding, md5, quantity |"))
R.append(("(only its checksum, background and finiteness; see What",
"(only its checksum, its background when the key is present, and NaN [R-WP-PROV: +∞, negative values, the element, kind, "
"μ and kmax were not checked; fixed in `code_fix/prov/storeprov.py`]; see What"))
R.append(("store runs (FLOAT, rounded up two binary64 steps).",
"store runs (FLOAT, rounded up two binary64 steps; [R-WP-PROV] S_F by the gross 1.1339 decades, partition effect "
"included, the conservative choice against the net 1.127)."))
R.append(("refused: another background (`binding`), NaN (`quantity`), wrong `.sha256` (`checksum`) |",
"refused: another background (`binding`), NaN (`quantity`), wrong `.sha256` (`checksum`). [R-WP-PROV] Served by the "
"shipped provider: the record under another element's name, a record with no background, kmax 2 (2.0149 for 10.5556), "
"+∞, −1; all refused by the fixed provider's section 16b |"))
R.append(("  1.386·10⁷ (`out/k3part.json`; a partial maximum, so the whole-domain value is at least this)",
"  1.385·10⁷ (13,856,468.9; `out/k3part.json`; a partial maximum, so the whole-domain value is at least this)"))
R.append(("  which allows K₃ up to about 2,750. p1A refines while a leaf's K₃ exceeds 21,332.03, so its final K₃ can be up to that,\n"
"  and 𝔰₁ = 8x^z/(8x^z + 5K₃) would then be about 7.8 times smaller.",
"  which allows K₃ up to about 2,750. p1A refines while a leaf's k3 at s_b = 10⁻⁴ exceeds 21,332.03, to maxlev 5.\n"
"  [R-WP-PROV] If it ends with no hot leaf (DONE.json `complete: true`), K₃ at s_b is below 21,332.03 (about 0.1 % more\n"
"  at H's s_flat = 3·10⁻⁴), and 𝔰₁ = 8x^z/(8x^z + 5K₃) is between about 0.93 and 7.76 times smaller than the case's (the\n"
"  largest non-hot level-0 k3 is 2,472.5 on element (1,1) and 2,568.3 on (1,2)). If it ends at maxlev with hot leaves\n"
"  (`complete: false`, which wpd allows), there is no such bound: K₃ can stay near the level-0 1.386·10⁷ and 𝔰₁ about\n"
"  5,040 times smaller. DONE.json's `complete` must be read before K₃ (§9, step 1a)."))
R.append(("- **R6** every plan and record gets its `.sha256`, and DONE.json is set aside and restored, so wpd's own refine never\n"
"  runs over a named level (its K₃ rule would refine every hot leaf again).",
"- **R6** every plan and record gets its `.sha256`, and DONE.json is set aside as wpd's own `retol` does (renamed, never\n"
"  restored), because while it is present `next` answers DONE and the workers stop. [R-WP-PROV] The earlier rationale\n"
"  was wrong: wpd's REFINE refines only while hot leaves remain and `lev < maxlev`; after a complete run no child of a\n"
"  non-hot leaf is hot, and after a maxlev stop the next REFINE writes DONE at once. Restoring the old DONE.json would\n"
"  overwrite the record wpd writes after the named level."))
R.append(("change to wpd.py, which is not mine to make.",
"change to wpd.py, which is not mine to make. [R-WP-PROV] Inside wpd.py it changes the file's md5, which the provider's\n"
"`ACCEPT['l4_wpd']` (042da6c7) pins; a separate program importing wpd's `write_level`, `bisect` and `flags` avoids that.\n"
"Nothing in wpd forbids a level beyond maxlev written so."))
R.append(("measured (in all 76 instances the row admissible at the end is admissible at the truer constants)",
"measured (in all 76 instances the row admissible at the end is admissible at the truer constants; [R-WP-PROV] 48 of the\n"
"76 are admissible at the end, all 48 also at the truer constants, and 28 at neither; the 38 through r_M0 are exact\n"
"excesses below binary64 resolution in decades)"))
R.append(("  certificate is held again against that set.\n",
"  certificate is held again against that set.\n"
"- [R-WP-PROV] As shipped, `--input` and `--s1-used` are optional, W and S_F reach h_conv by hand (`--W/--SF/--dW/--dSF`)\n"
"  and are not tied to F's and G's output files, bind does not read drun's `output_sha256`, and job.sh/drun.sh always\n"
"  return 0. The plan below therefore requires all four options, takes W and S_F from the named output files, and uses\n"
"  the fixed job.sh and drun.sh, which record and return the real exit code. `eps_sharp` is H's `delta_budget`, which is\n"
"  ε̄ only under the default policy (every case file uses it); a case with another `delta` should be refused. A\n"
"  `set_id` also depends on the files' paths, so the same content bound from another directory gets another id.\n"))
R.append(("| step | command | check that must hold | cost (CPU-s) |\n",
"[R-WP-PROV] Corrections to the table below (the full plan with preconditions, writes and undo is in the review's §3):\n"
"(i) after step 1, step **1a**: DONE.json `complete: true` and refine.log's last `hot: 0`, else the owner runs\n"
"`wpd.py retol RUN thr --maxlev N` and nothing below is run; (ii) step **2c**, not built: the evaluator, W-L2's leaf\n"
"records and SLAB-G's dump at 𝔰₁^Ξ, without which step 5 cannot set F's 𝔰₁ (`wpfrun.py` line 109 reads `k_s1` from the\n"
"dump) and step 6 has no dump; (iii) step 4's OUTDIR must be a new directory outside the run: the shipped planner\n"
"deleted an existing OUTDIR (demonstrated on a copy), the fixed planner refuses it; step 4 writes a level into the live\n"
"run and cannot be undone; (iv) step 5 hashes F's W file (`cons/wpf/out/wpfrun_s1_A.json`), not the account; step 6's\n"
"OUTPUT must be G's result file (`$P/out/g_p1A.log` does not exist); (v) every pass writes to its own `out/pass_k/` with\n"
"digest names `F_k`, `G_k`.\n\n"
"| step | command | check that must hold | cost (CPU-s) |\n"))
for a, b in R:
    n = t.count(a)
    if n != 1:
        sys.exit('not unique (%d): %r' % (n, a[:80]))
    t = t.replace(a, b)
# What is left 3, 4, 8
R2 = [("   K₃ rule does not refine every hot leaf again (§7.5, R6). It is a change to wpd.py and is not mine to make.",
"   workers can claim the new level (§7.5, R6, as corrected). It is a change to wpd.py and is not mine to make.\n"
"   [R-WP-PROV] Better as a separate program, so that wpd.py's md5 (pinned through the L4 install) does not move."),
("   threshold is 21,332.03), so 𝔰₁^Ξ will be smaller, by up to about 7.8 times,",
"   threshold is 21,332.03), so 𝔰₁^Ξ will be smaller, by up to about 7.8 times if p1A ends with no hot leaf and by much\n"
"   more if it stops at maxlev with hot leaves [R-WP-PROV; §7.4],"),
("8. **The gphi engine's md5.** The provider checks a gphi record's checksum, background and finiteness, but not the md5",
"8. **The gphi engine's md5.** The provider checks a gphi record's checksum, background and finiteness [R-WP-PROV: as\n"
"   shipped, the background only when present and NaN only; fixed in `code_fix/`], but not the md5")]
for a, b in R2:
    n = t.count(a)
    if n != 1:
        sys.exit('not unique (%d): %r' % (n, a[:80]))
    t = t.replace(a, b)
ITEMS = ("11. [R-WP-PROV] **G's fifteen per-cell inputs** and CP0, CP00 come from F and PORT-B and are the stub's today "
"(§1.2); S_F stays FLOAT until they are formed.\n"
"12. [R-WP-PROV] **The code fixes**: `code_fix/prov/planner.py` (no deletion), `storeprov.py` (records bound to element and "
"quantity; read once), `rundigest.py`, `selftest.py` (69 checks), `job.sh`, `drun.sh` (real exit codes), to be accepted "
"and installed before §9 is run.\n")
assert t.count("\n## Files\n") == 1
t = t.replace("\n## Files\n", "\n" + ITEMS + "\n## Files\n")
open(OUT, 'w', encoding='utf-8').write(t)
print('written', OUT, hashlib.md5(t.encode()).hexdigest())
