"""R-WP-L4: the fixed copy of WP-L4's report, by exact replacements on the original (each old string occurs once)."""
import sys, hashlib
src, dst = sys.argv[1], sys.argv[2]
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
md5 = lambda f: hashlib.md5(open(f, 'rb').read()).hexdigest()
WPD = md5(S + '/rwpl4/code_fix/wpdp/wpd.py'); DIFF = md5(S + '/rwpl4/code_fix/wpd.py.diff')
INC = md5(S + '/rwpl4/code_fix/wpd.py.rwpl4-over-wpl4.diff')
t = open(src).read()
R = []
R.append(("Labels:\n",
"**R-WP-L4's fixed copy (2026-12-12).** Every change is marked [R-WP-L4]; the review is S/reader/reviews/R-WP-L4.md. The\n"
"patch to install is R-WP-L4's S/rwpl4/code_fix/wpd.py.diff (wpd.py %s), with WP-L4's worker.sh.diff and l4/ unchanged.\n\n"
"Labels:\n" % WPD))
R.append(("- 28 new selftest checks; every new claim has a negative control among them. R-WP-D's 34 checks print the same lines.\n",
"- 28 new selftest checks; every new claim has a negative control among them. R-WP-D's 34 checks print the same lines.\n"
"  [R-WP-L4] Two controls do not kill a wrong formula: a mutant with SAFE4 = 1.0 and one with L4 = L4x (no max with\n"
"  L3; the mock L4x is 40 × L3) each pass all 62. The fixed copy adds 3 checks for its fixes (65 in all).\n"))
R.append(("- Installing and enabling the patch in p1A. It started at 04:41 on v1, so this means stop, patch, enable, resume (§9).\n",
"- Installing and enabling the patch in p1A. [R-WP-L4] Not now: after p1A's v1 workers have exited on their own at\n"
"  DONE.json and after the coupling addq, with R-WP-L4's fixed wpd.py (§9).\n"))
R.append(("Cells of zero size could therefore gain at most about\n0.25 % of grq for (1, D_A) and 0.95 % for (2, D_A), and nothing on the K family (estimated, by linear interpolation of\nthe ×10 and ×100 runs).\n",
"Cells of zero size could therefore gain at most about\n0.26 % of grq for (1, D_A) and 0.99 % for (2, D_A), and nothing on the K family (estimated, by linear interpolation of\n"
"the ×10 and ×100 runs). [R-WP-L4: recomputed from meas/wppsens.json at ×17.2; the original said 0.25 % and 0.95 %. At\n"
"the 19.8× ratio against the smallest point value of §5.1 D they are 0.30 % and 1.15 %. The widths are one pilot chunk's on\n"
"the provisional background; production's level-0 widths were not measured. WP-D F4 measured level-0 k₃ widths of ×471\n"
"for D* near u*, where WPP is far less sensitive (grq +2.5 % at ×1000 for (1, D*), +0.9 % for (2, D*)). `--l4 all`\n"
"remains available.]\n"))
R.append(("The slope is WP-D's N = 5 slope-to-intercept ratio applied to the order-six\n    call. It agrees with the 12-cell job's lower bound of 72.\n",
"The slope is WP-D's N = 5 slope-to-intercept ratio applied to the order-six\n    call. [R-WP-L4] It is just below the 12-cell job's lower bound of 72 (that job ran partly under p1A's load); with\n"
"    slope 72 the 32-cell call costs about 109 CPU-s per cell, so read the upper end as \"about 107–109\".\n"))
R.append(("  - The run is DONE only when every chunk of every level has an L4 record.\n",
"  - The run is DONE only when every chunk of every level has an L4 record.\n"
"  - [R-WP-L4] So DONE.json, which refine still writes when the letters are done, no longer means the run is done, and\n"
"    the workers run on after it. In WP-L4's code verify did not count a pending L4 record or an unwritten C_f element as a\n"
"    problem even with DONE.json present, so `wpd_run.sh finish` would pack a partial set with \"verify: 0 problems\"\n"
"    (demonstrated on a copy). The fixed copy counts them as problems once DONE.json exists, as v1 does for 𝒢^ρ elements.\n"
"  - [R-WP-L4] The l4 job and verify hold each computed record to letters6.py's md5 as enable recorded it.\n"))
R.append(("  - Stage 2 is cellwise, so s2batch changes memory and cost, not the numbers. At tB2 element (2, 1), cell 0's Gmax_k from\n    the 12-cell batch with s2batch 1 is bitwise equal to the batch-1 run's for k = 0..4, and the batch's GJ_k and Gw_k\n    are ≥ the batch-1 values, as maxima over a batch containing that cell must be (computed).\n",
"  - [R-WP-L4] Stage 2 is cellwise, so every value is a bound whatever s2batch is; the values are not bitwise independent of\n"
"    it (R-PHI-F m2: None against 1 differs by 1 ulp at 4 of 24 values). At tB2 element (2, 1), cell 0's Gmax_k from the\n"
"    12-cell batch with s2batch 1 is bitwise equal to the batch-1 run's for k = 0..4; both ran stage 2 one cell at a\n"
"    time, so this shows the stage-1 batch did not change cell 0's numbers, not that s2batch does not. The batch's GJ_k\n"
"    and Gw_k are ≥ the batch-1 values, as maxima over a batch containing that cell must be (computed).\n"
"  - [R-WP-L4] A CF job refuses an environment that sets PHIC_* or PRODBG_* (switches that change phic's or prodbg's\n"
"    numbers, PRODBG_MUTANT among them), so the record's phic, md5 and s2batch name everything that sets its numbers.\n"))
R.append(("- The k = 0 margin is +1.08·10⁻⁹.\n- fast / adopted − 1 lies between +3.8·10⁻¹⁵ and +2.2·10⁻⁸; the fast phic is always the larger.\n",
"- The k = 0 margin is +1.08·10⁻⁹ absolute, 1.33·10⁻⁷ relative. [R-WP-L4]\n"
"- fast / adopted − 1 lies between +3.8·10⁻¹⁵ and +2.2·10⁻⁸ at these thin cells, where the fast phic is the larger.\n"
"  [R-WP-L4] It is not the larger on a production-width cell: at tB2 element (2, 1), cell 0 (the same cell, cells_md5\n"
"  3aedd476, in runs tB2 and tB2f), fast / adopted − 1 is −1.45 % to −2.83 % for GJ_k and Gmax_k and −1.45 % to −4.11 %\n"
"  for Gw_k, k = 0..4 (computed, from the two checkpoints). Both are bounds (R-PHI-F), so the fast one is the tighter there.\n"))
R.append(("  recorded as a limit of the test, not passed off as a control.\n",
"  recorded as a limit of the test, not passed off as a control. [R-WP-L4] The record now catches such an error\n"
"  instead: check_cf holds every record's μ to the case μ of k3b.CASES (k3b.py is in the engine set config.json pins), and\n"
"  enable refuses a --cf-mu below it. A μ above the case μ still passes: by monotonicity it is a bound, a looser one, and\n"
"  verify says the run's μ is an override.\n"))
R.append(("`python3 wpd.py selftest` on the patched copy prints \"selftest: 62 of 62 passed, 5.6 CPU-s\" (computed, logs/st6.log).\n",
"`python3 wpd.py selftest` on the patched copy prints \"selftest: 62 of 62 passed, 5.6 CPU-s\" (computed, logs/st6.log).\n"
"[R-WP-L4] The fixed copy prints \"selftest: 65 of 65 passed\" (S/rwpl4/logs/st_fix.log); its first 62 lines are these,\n"
"and checks 29–31 are listed after the 28 below.\n"))
R.append(("    with the adopted phic, the run names the fast one); it passes in its own run\n",
"    with the adopted phic, the run names the fast one); it passes in its own run\n"
"29. [R-WP-L4] with DONE.json present a pending Lambda_4 record is a problem for verify; negative controls: without\n"
"    DONE.json it is not, and with every record written verify passes\n"
"30. [R-WP-L4] enable records letters6.py's md5 and verify holds each computed record to it; negative control: a record\n"
"    naming another md5 fails\n"
"31. [R-WP-L4] a C_f record at μ 1e-7 in a 1S run whose cf μ was overridden to 1e-7 fails check_cf, and enable refuses\n"
"    that override; negative control: a record at 1e-5, above the case μ (a bound, looser), passes\n"))
R.append(("- A run without the config fields `l4` and `cf` behaves as v1.\n",
"- A run without the config fields `l4` and `cf` behaves as v1.\n"
"- [R-WP-L4] Superseded for installation by S/rwpl4/code_fix/wpd.py.diff (md5 %s), a diff against the same v1\n"
"  wpd.py that gives wpd.py %s; S/rwpl4/code_fix/wpd.py.rwpl4-over-wpl4.diff (md5 %s) shows the change from\n"
"  0f8a467e alone. worker.sh.diff, l4/letters6.py and l4/phic_fast.py are unchanged. wpd5/ref holds only finalpts.json,\n"
"  the one ref file wpd.py reads itself; it is byte-identical to S/wpdp/ref's.\n" % (DIFF, WPD, INC)))
R.append(("1. **Installing and enabling** the patch in p1A (§9) is the coordinator's step.\n",
"1. **Installing and enabling** the patch in p1A (§9) is the coordinator's step, after p1A's v1 workers exit. [R-WP-L4]\n"))
R.append(("   - The test cannot see a ×100 error in μ downward at that point (§5.2).\n",
"   - The test cannot see a ×100 error in μ downward at that point (§5.2). [R-WP-L4] check_cf now refuses a record below\n"
"     the case μ, so such an error cannot reach a record that verify passes.\n"))
R.append(("agrees with the adopted one to 2.2·10⁻⁸ and is always larger; it is R-PHI-F's fixed copy of PHI-F's code.",
"agrees with the adopted one to 2.2·10⁻⁸ at P1's thin cells, where it is the larger, and is 1.4–4.1 % below it on a\n"
"   production-width cell of tB2 element (2, 1) [R-WP-L4]; both are bounds. It is R-PHI-F's fixed copy of PHI-F's code."))
for old, new in R:
    n = t.count(old)
    assert n == 1, (n, old[:90])
    t = t.replace(old, new)
# section 9 replaced whole
a = t.index('## 9. Run instructions'); b = t.index('## 10. What is left')
t = t[:a] + open(S + '/rwpl4/sec9.md').read().replace('@WPD@', WPD) + '\n' + t[b:]
open(dst, 'w').write(t)
print('fixed copy written: %d replacements and section 9' % len(R))
