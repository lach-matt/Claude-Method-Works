"""R-WP-Z: the fixed copy of WP-Z.md (orig md5 dfb354d9).  Each change is an exact replacement of a passage that must
occur once; every inserted passage is marked [R-WP-Z ...]."""
import hashlib, sys
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
src = open(S + '/rwpz/WP-Z.orig.md').read()
assert hashlib.md5(src.encode()).hexdigest().startswith('dfb354d9')
E = []
def rep(old, new):
    E.append((old, new))

# header
rep("""# WP-Z: the weights of the current as functions of (u, v), carried through every computation that uses them
""", """# WP-Z: the weights of the current as functions of (u, v), carried through every computation that uses them

[R-WP-Z fixed copy, 2026-12-12. The original is `notes/reports/WP-Z.md` (md5 dfb354d9). Every change below is marked
[R-WP-Z …] and is a finding of `S/reader/reviews/R-WP-Z.md` (M1, m1–m5, n1–n4). No figure of the original was found
wrong; one printed figure it missed is added (m1), its inventory is completed (M1), and the store's command lines are
given in full (§7, item 1).]
""")

# summary: WPF printed change (m1)
rep("""At six decimals only (2, D_A) moves,
     10.711045 → 10.711046.""", """At six decimals only (2, D_A) moves,
     10.711045 → 10.711046 [R-WP-Z m1: and, in the same case, WPF's PORT-B-factor row 10.711066 → 10.711067 (WPF.md
     861; log₁₀ of the records' `entry_Pi1L2`, 10.711065792 → 10.711066841)].""")

# inventory (M1)
rep("""| copies of cpl.py 39db23ad in `S/cplrun/code` and `S/wpcpf/code` (another package's) | as cpl.py | approximant's R | whatever reads cpl's bulk from them; WP-CPF's notes say its ℱ does not depend on z, z̲ |
""", """| copies of cpl.py 39db23ad in `S/cplrun/code` and `S/wpcpf/code` (another package's) | as cpl.py | approximant's R | whatever reads cpl's bulk from them; WP-CPF's notes say its ℱ does not depend on z, z̲ |
| [R-WP-Z M1] WP-CPL's original tree `S/wpcpl/code` and R-WP-CPL's copy of it `S/rwpcpl/orig/code` (cpl.py 6ed29f61 559–566, cplmod.py 9b03fb52, bfloat.py d59245cf, lfcmp.py 0867e43d); R-WP-CPL's `S/rwpcpl/code_fix` (cpl.py 39db23ad 560–567, cplmod.py 2367c21d); the copies of bfloat.py d59245cf and lfcmp.py 0867e43d beside cpl.py in `S/cplrun/code` and `S/wpcpf/code` | as cpl.py, bfloat.py, lfcmp.py | approximant's R | WP-CPL's own printed enclosure and precision figures (WP-CPL §4, made with 6ed29f61 and R-WP-CPL's 39db23ad); nothing downstream. None of these trees may serve as the store's D |
""")

# R-PHI-G (n1)
rep("""`prodbg.py` (0cb8e30e, R-PROD's)""", """`prodbg.py` (0cb8e30e, R-PHI-G's fixed module [R-WP-Z n1: the original named an
  R-PROD, which does not exist; R-PHI-G read `seed_tmk` and `seed_jets` in a55e57a0, whose lines 596–653 are
  byte-identical to 0cb8e30e's])""")

# L0 wording (n4)
rep("""The (u, v) weights reproduce final3's L0 bit for bit in all four cases, so G0 optimised exactly the weights the ruling
asks for,""", """The (u, v) weights reproduce final3's L0 bit for bit in all four cases, so final3 evaluated its objective on exactly
the weights the ruling asks for, and its search (final3.py 42, `D0.optimise`, Nelder–Mead, 40 evaluations) ran on them
too [R-WP-Z n4: the reproduction shows the plumbing, not that the parameters are optimal],""")

# fixed files: C9 scope (m3) and side B (m4)
rep("""All in `S/wpz`. Each differs from its original at the weights only (selftest C9 checks this for the ten PORT-B and
W-L2 files: every removed line is the `lR = …` line and every added line calls `wz.logR`). Originals are read only and
untouched.""", """All in `S/wpz`. Each differs from its original at the weights only (selftest C9 checks this for the ten PORT-B and
W-L2 files: every removed line is the `lR = …` line and every added line calls `wz.logR`). Originals are read only and
untouched. [R-WP-Z m3: C9 does not read logR's arguments: an added line `logR(Rr, Vt, Ut)`, or one that brings
`Rr.log()` back on the same line, passes it. R-WP-Z read the ten diffs: every added line is
`lR = __import__('wz').logR(Rr, Ut, Vt)` or `…logR(S['R'], Ut, Vt)`, with Ut, Vt the cell's own u and v (every caller
passes `F, Xt, Ut, Vt` from `cell_jets_tmk_shared`).] [R-WP-Z m4: no check of this package runs cpl.py's side B (C2's
third point uses side B for seed_jets only). R-WP-Z ran it (`S/rwpz/mine/sideb.py`, 41.8 CPU-s, 264 MB): at k = 12
about the four precv centres moved to x = +0.5, and at x = 0.995 for 1S and 2S, the side-B enclosures (the ten B
entries, Eo_3, Ei_3, Eo_0, Ei_1, sqcO3, T_lo) hold the fixed bfloat at all 27 points, and cpl's side-B div 𝒵 holds
bfloat's remark value.]""")

# selftest table notes (n2, n3)
rep("""| C2 | seed_jets encloses sources.seed's R, R_u, R_v on 2⁻²⁰ cells at 3 points; its ∂_xR is exactly 0 | the seed enclosure does not hold the approximant's R at the 1S node of largest change (R/R_s = 0.844); the approximant's jet has ∂_xR ≠ 0 |""",
    """| C2 | seed_jets encloses sources.seed's R, R_u, R_v on 2⁻²⁰ cells at 3 points; its ∂_xR is exactly 0 | the seed enclosure does not hold the approximant's R at the 1S node of largest change (R/R_s = 0.844); the approximant's jet has ∂_xR ≠ 0 [R-WP-Z n2: on the third cell, (0.5, 0.9, 0.3), not the 1S node's. n3: C2 catches a 10⁻⁵ relative error in R_u or R_v and not a 10⁻⁹ one (the cell's own variation); C5 cannot see a seed_jets error, since both its routes use seed_jets] |""")
rep("""| C11 | the re-run records: WPF's four cases keep their W cell and query-level cell counts, W-L2's two finals their covers, W cell and `covq` cells; W moves by at most 1.1·10⁻⁶ (WPF) and 3·10⁻⁷ (W-L2, every stage) | the same comparison against another case's record fails (WPF 2A against 1A, W-L2's rule row against the present pin) |""",
    """| C11 | the re-run records: WPF's four cases keep their W cell and query-level cell counts, W-L2's two finals their covers, W cell and `covq` cells; W moves by at most 1.1·10⁻⁶ (WPF) and 3·10⁻⁷ (W-L2, every stage) | the same comparison against another case's record fails (WPF 2A against 1A, W-L2's rule row against the present pin) [R-WP-Z n3: a gross control; R-WP-Z's perturbations, W + 2·10⁻⁶, one query level with one more cell, the W cell moved by one width, each fail it as they should] |""")

# section 7 item 1 (m5 and the command lines)
rep("""A `cplc` (couplings only) extra is value-identical
   (fixprec, above), but its record names the old module md5. Whether cplcheck accepts that alongside a new `cplb` is
   WP-D's call; redoing it costs about 100 CPU-s per s1x-sized store.""", """A `cplc` (couplings only) extra is value-identical
   (fixprec, above), but its record names the old module md5. [R-WP-Z m5, measured on a fresh s1x copy: beside a new
   `cplb`, an old `cplc` fails `cplcheck … cplc 2d86d7dd…` (one problem: the registered md5) and passes only with the
   old md5 or with no md5 at all (cplcheck checks the md5 only when it is given); `wpd.py addq … cplc` with the new
   module is refused ("extra cplc was written by a module of md5 2367c21d…"), config.json unchanged; `wpd.py verify`
   does not read module md5s. So a store holding an old extra must have that extra removed (its config entry and
   sidecars) or the new module added under another name, and cplcheck must always be given the md5.] Redoing it costs
   about 100 CPU-s per s1x-sized store.""")
rep("""`S/cplrun/code` and `S/wpcpf/code`
   hold the old cpl.py 39db23ad; WP-CPF's notes say its ℱ does not depend on z, z̲.""", """`S/cplrun/code` and `S/wpcpf/code`
   hold the old cpl.py 39db23ad; WP-CPF's notes say its ℱ does not depend on z, z̲. [R-WP-Z: checked: cpf.py uses cpl.py's
   helpers (EB, PF, tein, gram_top, bulk_weights, word_plan, LETTER, to_frame), which are byte-identical in 39db23ad and
   a0a5a88b, and never `side_quantities`; its z is D Z of the Killing fields.]

   [R-WP-Z] The pass on p1A, after its DONE.json, in R-WP-CPL's order (WP-CPL §5), every job with the brief's prefix
   (`echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj;`, nice 19, one BLAS thread,
   PYTHONDONTWRITEBYTECODE=1, only with more than 4,000 MB available), one addq per store at a time, with `wpd_run.sh
   status` showing no worker, no retol pending and the pack not made, and never `python3 -O`:

   ```
   S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad; R=$S/wpdp/runs/p1A
   D=<a new directory, kept for the life of the store>; mkdir -p $D && cp -a $S/wpz/run/code/. $D/
   M=$D/cplmod.py
   bash $S/wpdp/run/wpd_run.sh status $R      # no worker running; a "DONE:" line
   test -f $R/DONE.json || exit 1
   test "$(md5sum < $S/wpdp/wpd.py | cut -c1-32)" = 1477e3e67e2d9cec31da0fd2adf4995b || exit 1   # v1: before WP-L4's install
   test "$(md5sum < $M | cut -c1-32)" = 2d86d7ddae457d524ffc2a8708bc6b09 || exit 1   # cpl.py a0a5a88b, seedr.py b97e2e71
   WPCPL_RUN=$R WPCPL_NAME=cpl timeout 5900 nice -n 19 python3 $S/wpdp/wpd.py addq $R cpl $M both
   #   repeat until "extra cpl: 0 chunks written"
   python3 $D/cplcheck.py $R cpl 2d86d7ddae457d524ffc2a8708bc6b09
   python3 $S/wpdp/wpd.py verify $R      # then R-WP-L4's step 4 onwards (notes/reviews/R-WP-L4.md 88-126)
   ```

   The module's PIN (21 files) is checked when cplmod is loaded, so a copy that is not byte-exact refuses. The fixed
   module changes nothing in the order against WP-L4's patch: it differs from 2367c21d only in cpl.py, seedr.py and the
   PIN's entries for them, with the same engine entries and the same `_engine_check`; WP-L4 patches wpd.py, not the
   module. R-WP-L4 (notes/reviews/R-WP-L4.md 88–134) puts this addq after both workers exit at DONE.json and before
   WP-L4's install, under v1's wpd.py, and leaves D and CPLMD5 as variables; R-WP-Z confirms D = a copy of
   `S/wpz/run/code`, CPLMD5 = 2d86d7ddae457d524ffc2a8708bc6b09.""")

# section 7 item 4 (m1)
rep("""If WPF's text is kept, the
   only printed change is (2, D_A): 10.711045 → 10.711046, and its differences +0.7977 and +0.8647 do not change at four
   decimals.""", """If WPF's text is kept, the
   printed changes are at (2, D_A): 10.711045 → 10.711046 (WPF.md 860, 1315), and [R-WP-Z m1] the PORT-B-factor row
   10.711066 → 10.711067 (WPF.md 861); the differences +0.7977 and +0.8647 do not change at four decimals. WPF's
   interim 4-level (1, D*) figures (WPF.md 1032–1033), 18.701343 and 18.701418, were not rerun here; R-WP-Z reran
   them (three query levels, as WPF's `out/q3_*`): +3.17·10⁻⁹ each, unchanged at six decimals, cover and query cells
   the same.""")

# section 7 item 9 (m2)
rep("""9. **WP-CPL's report** says the weights are WPE's. With the fixed module that is now true; of the module it reviewed it
   was not (§1). That is a sentence for the reader of WP-CPL's report, not a rerun.""", """9. **R-WP-CPL** [R-WP-Z m2: the original said "WP-CPL's report"] says the weights are WPE's (R-WP-CPL.md 143, M4 "Wider
   effect", and STATUS.md 301–302, which STATUS 338 already corrects), and WP-CPL's report, in R-WP-CPL's
   restatement, says "the evaluator's weights depend on x through R" (WP-CPL.md 187, 548; R-WP-CPL.md 128–129). Of
   the module R-WP-CPL reviewed, the x-dependent weights were cpl.py's, not the evaluator's, and not WPE's (§1); with
   the fixed module the weights are WPE's. A correction recorded beside R-WP-CPL, not a rerun. WP-CPL's §4 precision
   figures for the entries that carry the weights (B_0_3, B_1_3, B_3_3, Ē) describe the old module; the binding ones
   (B_0_2, B_1_2, B_2_2, B_2_3) do not involve the weights.""")

out = src
for old, new in E:
    assert out.count(old) == 1, old[:80]
    out = out.replace(old, new)
open(S + '/rwpz/WP-Z.fixed.md', 'w').write(out)
print('edits', len(E), 'md5', hashlib.md5(out.encode()).hexdigest())
