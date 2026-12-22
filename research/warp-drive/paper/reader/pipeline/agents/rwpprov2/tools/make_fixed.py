"""R-WP-PROV2: the reader's fixed copy of WP-PROV2's report: the report verbatim with each correction inserted in
square brackets beside the sentence it corrects.  Every anchor must occur exactly once."""
import sys
src, dst = sys.argv[1], sys.argv[2]
t = open(src).read()
def after(anchor, note):
    global t
    assert t.count(anchor) == 1, (anchor[:60], t.count(anchor))
    t = t.replace(anchor, anchor + note)
def sub(old, new):
    global t
    assert t.count(old) == 1, (old[:60], t.count(old))
    t = t.replace(old, new)
lines = t.split('\n')
head = ('> **Reader\'s fixed copy** (R-WP-PROV2, review `S/reader/reviews/R-WP-PROV2.md`, PARTIAL: the review was stopped before the fixed code was tested). The text is WP-PROV2\'s, unchanged '
        'except for corrections in square brackets marked [R-WP-PROV2 …] beside what they correct. The code they name is '
        'in `S/rwpprov2/code_fix/`; the run plan to use is the review\'s §11, which replaces §10 here.\n')
t = lines[0] + '\n\n' + head + '\n'.join(lines[1:])
after("and bind eps_sharp to ε̄ only under policy delta = eps_bar. Selftests: h_conv 14/14, hbind 37/37.",
      " [R-WP-PROV2 M1–M4, M6: the binding could be fooled — `--F-base`/`--G-base` with `--store` put the hand "
      "value into the row; rows edited after h_conv were bound; a conversion the provider refused still wrote and bound "
      "a case with hand K₃; the W label was typed; G's row constants set by rowc.py (consumers.rowc) were bound to "
      "nothing (R-WP-G1's M2). Fixed in code_fix (h_conv 103eecff, hbind 78a31760; hbind `--rowc`), untested in that final form.]")
after("drun writes only to `out/pass_k/` and never overwrites (8/8).",
      " [R-WP-PROV2 m4: a NAME with `..` and an unchecked LOGNAME could write outside; fixed, drun 0cbb06e3, untested.]")
after("`--F-base` / `--G-base` name a second output. Then the row's W or S_F moves by the difference of the two (in\n  decades), and `moved_by_dec` is recorded.",
      " [R-WP-PROV2 M1: with `--store` this put the hand case's value, moved by the difference to an unbound file, into "
      "the row, and hbind bound it (F's own output as base: H's row W stayed at the hand log10 11.346 while the set "
      "recorded F's 12.322). The fixed h_conv refuses a base with `--store`; the form is for the stub only.]")
after("- The case file gets a `consumers` block: per consumer, the digests path and sha256, the output path and sha256, the\n  key, the value and the s1.",
      "\n  [R-WP-PROV2 M4: the W and S_F labels were typed (`--W-label`, default FLOAT); the fixed h_conv takes them from "
      "the output with `--store` and refuses a typed one that differs. M2: the fixed h_conv also records its arguments in "
      "the provider block, so hbind can redo the conversion.]")
after("- n4: `set_id` is computed with every path field (`path`, `run`, `digests`, `output`, `given`) removed, so it depends\n  on content and sha256s only.",
      "\n- [R-WP-PROV2 M2: hbind did not compare the case file's rows with what h_conv writes: rows' W edited to 1000 after "
      "h_conv were BOUND. The fixed hbind redoes the conversion from the recorded arguments and refuses any difference.]")
after("eps_sharp bound as ε̄ under the default policy.",
      " [R-WP-PROV2 M3: that set was made on the tB2b pilot, whose provider refuses every row's K₃ and every 𝒢^ρ; h_conv "
      "wrote it with the hand K₃ all the same, so the control did not show served values reaching H. The fixed h_conv "
      "writes no case file on such a refusal, and the positive controls run on served values through a fixture.]")
after("- L4 is enabled (unless `--no-l4`).",
      "\n- [R-WP-PROV2 M5, m9: at K3-DEC §7 step 1 it runs as `--need '' --no-l4`; after the post-passes with the "
      "defaults. An addq takes no claim, so the fixed precheck also refuses while any process names RUN; and "
      "\"registered\" is not \"complete\" — the provider's census at step 1 is what shows the sidecars are there.]")
after("NAME must have the form `pass_K/…`, and the digests go\n  to `out/pass_K/NAME.{digests,before,after}.json`.",
      " [R-WP-PROV2 m4: the form was tested as a glob prefix, so `pass_1/a/../../escaped` was accepted and wrote into "
      "`out/`; LOGNAME was not tested. The fixed drun matches both whole: drun 0cbb06e3, untested. m17: drun's `P` defaults to this "
      "directory; set `WPPROV_HOME` on every call.]")
after("In both routes the chunk's `meta.engine` must equal the run's `config.engine`.",
      " [R-WP-PROV2 m3: wpd copies config's engine record into each chunk's meta, so this shows only that config was not "
      "changed under the chunk; what names the code that computed it is meta's wpd field.]")
sub("- §4.3 computes that the fix changes nothing on a cell with no residue neighbour. On p1A's c00000, recomputed whole,\n  41 of 41 stored arrays are bit for bit.",
    "- §4.3 computes that the fix changes nothing on a cell with no residue neighbour. On p1A's c00000, recomputed whole,\n  41 of 41 stored arrays are bit for bit [R-WP-PROV2 n1: that test is WP-GF §5's].")
sub("are 0–719, which is the whole of element (1,1): 23 chunks of 32 cells and c00023 with the last 8.",
    "are 0–719, which is the whole of element (1,1): 23 chunks of 32 cells and c00023 with the last 8 [R-WP-PROV2 m1: "
    "22 chunks of 32 cells and two of 8, c00011 and c00023; 22·32 + 2·8 = 720].")
sub("So all 24 are accepted under the stricter reading, and WP-GF §4.3's whole-chunk",
    "So all 24 are accepted under the stricter reading, and WP-GF §4.3's [R-WP-PROV2 n1: §5's] whole-chunk")
after("- The result records `build_cache` (path, sha256, key and what it is the key of).",
      "\n- [R-WP-PROV2 m13: the key leaves out the input files (cover, ζ₀, ζ₁, selections) and the PORT-B modules the "
      "build imports; compare the build's sha256 with its record as well.]")
after("against 0.522 decades on\n  the stub.",
      " [R-WP-PROV2 m12: the output field `vs_WPF` compares with the hard-coded stub F even in provider runs; this table "
      "is right, that field is not.]")
after("float path at the child's centre, at one child.",
      " [R-WP-PROV2 m19: the point column takes the first m cells in plan order; m20: contract.py has no k₃ column and "
      "no strip/beside/interior split, so it is not the instrument of K3-DEC's decision, which is K3-DEC's own "
      "`tools/contraction.py`.]")
sub("  (`l4.levels: [0]`), so level 1 has no L4 jobs.",
    "  (`l4.levels: [0]`), so level 1 has no L4 jobs [R-WP-PROV2 m7: false for wpd 042da6c7 — `next` hands out an L4 job "
    "for every chunk of every level present, and a level outside `l4.levels` takes its records from the parents].")
after("     are no L4 jobs at level 1.", " [R-WP-PROV2 m7: there are; see §9.]")
after("## 10. The run plan, updated (R-WP-PROV §3 with m2–m9 and m11 closed)",
      "\n\n[R-WP-PROV2: superseded by the review's §11. Faults of this table: step 1a joins K3-DEC §7 step 1 and the "
      "check after the post-passes and offers a retol K3-DEC forbids there, with no check that sees an addq (M5); the plan "
      "never names K3-DEC §7, the post-pass order or the float budget check, and step 4 sits inside the pass (m8); G's row "
      "constants are bound nowhere (M6); 2b types K₃ (m15); 2c blocks steps 6–9, "
      "which wait for SLAB-G and the evaluator's wpp dump at 𝔰₁^Ξ (m16); the drun calls do not set `WPPROV_HOME` (m17); "
      "5b's result is bound into nothing (m14); `WPPROV_CASE`'s default 1A is compared with no consumer's own case (m22; "
      "every command sets it); the post-DONE passes and the float budget check come before step 1a.]")
after("(the build log prints `status FLOAT`).",
      " [R-WP-PROV2 m21: the partial record itself carries no status, s1 or store account; the label is the log's.]")
after("(`prov/refine_named.py`; wpd.py unchanged at 042da6c7). Selftest 21/21.",
      " [R-WP-PROV2 m5, m6: a refusal or kill between `write_level` and the rename left the plan beside DONE.json with "
      "no log record, a state no command could leave; P5 never compared its snapshot. Fixed: refine_named bf64bf39, untested.]")
after("Damaged copies are refused (provider\n  selftest 90/90).",
      " [R-WP-PROV2 m2: §19 pins 45 chunks; on a later copy of p1A (85 chunks) it is 89/90 until the pin is `>= 45`.]")
after("for another case, or whose H run does not reproduce.",
      " [R-WP-PROV2 m10: `make-h` recorded `--k3-source` and `--store-digest` and checked neither; the fixed s1file "
      "refuses a K₃ below the served K₃ of `--k3-source` and `load_dict` checks it again. n2: a file with no id was "
      "refused by a KeyError; now by name.]")
after("Labels: every W and S_F value is FLOAT, the label each consumer prints for a hybrid or stub run.",
      " [R-WP-PROV2 m23 (R-WP-F1's m1): F_p1A proves Σ^Π on 82.6 % of 24,928 cover cells against 100.0 % on the stub, "
      "because ϖ′'s lower end arrives from the store as −1.5e-323 and its square root is NaN, so Σ^Π fails closed there. "
      "With ϖ′'s lower end clamped at 0 (code_fix wpfrun dd45c6a6, the coordinator's decision) Σ^Π should hold on every cell; that run was stopped before its result. m11: F's "
      "`status` says \"through the stub\" in store runs too.]")
open(dst, 'w').write(t)
print('written', dst)
