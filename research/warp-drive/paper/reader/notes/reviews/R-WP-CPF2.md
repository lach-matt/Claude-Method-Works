# R-WP-CPF2: review of WP-CPF2's revised ℱ module (cpfmod2)

R-WP-CPF2, 2026-12-12, work from 15:41 to 17:21 UTC. Independent reader of the WP-CPF2 report and the code under it.

- Report: `research/warp-drive/paper/reader/notes/reports/WP-CPF2.md`, md5 ad0d60e3bc3327a07bbaf398d31cc463, 1106 lines.
  Line numbers below are the report's unless a file is named.
- Code reviewed: the frozen copy S/wpcpf2/cpfmod2_p1A (code.md5 000857d8), with cpfmod2.py fb70b41c, cpfcheck2.py
  0342c86d, cpfq.py fa8bf462, cpfsplit.py f6bb0f21, cpfself2.py ce4889dc, vm.py fb6bcf6e.
- WP-GF material, read for the coordinator's 16:58 addition: `notes/reports/WP-GF.md` md5 457a8929 (commit d9ee721e);
  S/wpgf/patch/wpd_v1_gf.py 15288c29, wpd_l4_gf.py 042da6c7, gf/gffix.py 1e5294a6, gf/gphi_gf.py f8d9d1b1.
- Everything I ran was on my own copies under S/rcpf2/ (R below). Nothing was run on S/wpdp/runs/p1A. Of p1A I read
  only levels/L00.npz (md5 720ffa07, the only level there: 2,880 cells). No repository file was edited.
- Labels as in the report: **PROVED**, **computed** (run here, files named), **FLOAT** (centre values, not an
  enclosure), **estimated**. Each job ran under the brief's job conventions (R/job.sh, md5 1acec5dd), one at a time.
  Its CPU-s and VmHWM are in its log under R/logs/.

## Verdict

**CONFIRMED WITH THE FIXED COPY AND THE FIXED CODE.**

No M finding. The mathematics stands: Claim R, the lanes and the batching, Claim S and the split, and the IMAX rule
give sound upper ends. I reproduced the speed-up, the budget table of §4.2, the pilot behaviour, the selftest (21 of
21, every control caught) and the frozen copy's md5s. Seven m findings and nine n findings follow.

The fixed code is needed because of one m finding (m1). WP-GF's fix replaces p1A's wpd.py with 15288c29 and then
042da6c7. cpfmod2 fb70b41c refuses both at import. The refusal is safe (nothing is written), but it blocks the ℱ pass.
The report's §7.3 and §7.4 say the opposite ("cpfmod2 accepts both"), and WP-GF.md l.342 repeats it. The fix is one
line (WPD_OK). R/code_fix makes that change and also closes a hole in the same check (m2). If p1A were to keep
1477e3e6 or c0bb1c5a, the frozen copy fb70b41c would run as the report says. The fixed code accepts all four wpd.py and
gives the same values bit for bit (tested), so I recommend it in either case.

**cpf2 replaces the frozen cpfmod 58dc59e4 on p1A**, as the fixed freeze (cpfmod2.py c097ac5a). Its addq goes at
R-WP-CPF §2 step 5: after the 042da6c7 install and R-WP-L4 step 7's worker exit, after the last refinement pass, and
alone. cpfcheck2 and verify follow, then finish. The command lines are in §3. WP-AX's ax addq, proposed for after the
ℱ addq, refuses a cpf2 store until axmod is extended (m6).

## 1. Findings

### M

None.

### m

**m1. cpfmod2 refuses WP-GF's wpd.py, while the report says the engine check passes on p1A.**
cpfmod2.py l.36 (`WPD_OK` holds only 1477e3e6 and c0bb1c5a) and l.122–127 (the check of the running wpd.py). Report
§7.3 l.788–790 ("The engine check passes on p1A as cpfmod's does … cpfmod2 accepts both 1477e3e6 and c0bb1c5a"), §7.4
l.820 (`md5sum $P/wpd.py  # 1477e3e6... or c0bb1c5a...: cpfmod2 accepts both`). WP-GF.md l.342 says "cpfmod's
_engine_check and the ℱ module's PIN are unaffected". That is true of cpfmod 58dc59e4, which has no wpd.py check, and
false of cpfmod2. WP-GF.md l.535 expects `md5sum $P/wpd.py` to read 042da6c7 at the ℱ addq.
What happens (computed, R/scripts/gftest.sh, R/logs/gftest.log, on fresh copies of tB2b):
- PIN: passes. The 25 PINned files are all under code/, and WP-GF leaves S/wpdp/code unchanged.
- Code and loaded-module check: passes. gffix.py is loaded from $P/gf/, not from code/. It replaces
  `ProdBackground.cell_jets` at run time, in cmd_addq after the module import, so the check does not see it.
- wpd.py check: **refuses** 15288c29 and 042da6c7 at import, before addq writes config.json (config.json md5
  unchanged in both runs). Under 1477e3e6 the same module runs.
Fix: add the two md5s to WPD_OK, one line. R/code_fix/cpfmod2.py (c097ac5a) does this, and also adds WPD_GF and
GF_JETS (1e5294a6) for cpfcheck2 (m2). Correct §7.3, §7.4 and the freeze's README.txt l.6 ("so the engine check passes
on p1A as cpfmod's"), and tell WP-GF that their l.342 does not hold for cpfmod2.

**m2. The wpd.py check is skipped when the running script is not called `wpd.py`, and cpfcheck2 accepts the result.**
cpfmod2.py l.91–96: `_wpd_running` returns a path only if `os.path.basename(f) == 'wpd.py'`, and otherwise None.
l.122–127 then skips the check, and F writes `cpf_wpd = −1`. cpfcheck2.py (all 127 lines) never reads cpf_wpd or the
meta's gf_md5.
Computed (gftest): WP-GF's own file S/wpgf/patch/wpd_v1_gf.py (15288c29), run under its own name, passes the import
check, the addq runs, the sidecars carry cpf_wpd −1 and gf_md5 1e5294a6, and cpfcheck2 returns 0. The same bytes named
wpd.py are refused (m1). So the check depends on the file name, not the content, and the gate after the pass does not
see the difference.
Fix (R/code_fix, tested):
- cpfmod2.py: when the module is loaded as `wpd_extra_*`, identify the runner by sys.argv[0] (or `__main__.__file__`)
  whatever its name, and refuse if it cannot be identified.
- cpfcheck2.py (0d7786e5):
  - refuses unless the cpfmod2.py beside it has the MODULE_MD5 given;
  - requires every sidecar's cpf_wpd to be the store's recorded wpd.py or one of WPD_OK;
  - on a production, non-mock store under a WPD_GF wpd.py, requires the meta's gf_md5 to be GF_JETS;
  - reports a run whose sidecars carry more than one gf_md5;
  - prints wpd and gf_md5 in its JSON summary.
- cpfself2.py (a1efe38b): a new refuse case, 'runner not named wpd.py, not on record'. Run against the frozen
  fb70b41c it fails (the module loads), so the control works.

**m3. The selftest checks Claim R only for words of length ≤ 2. A wrong sign on one length-3 or length-4 word passes
21 of 21.**
cpfself2.py l.76–95 (`t_sym_lanes_route`, `mm = 1` at l.81). symA and symB check 31 words (k ≤ 2), and route checks the
compact values at m ≤ 1 (report §6.1 table, l.630–632). Production at m ≤ 3 uses words up to length 4. No selftest
covers length 3 or 4. The builder's symtest.py also stops at m ≤ 1 (l.250–255).
The report's §3.2 comparison of m ≤ 3 upper ends against the frozen module (l.276–295) is a check, but it is not part
of the selftest that guards the freeze.
Computed (R/scripts/mut_tests.py, R/res/mut_tests_all.json):
- a flipped sign on one length-2 word is caught by sym and route on both charts;
- Plan(2) has no length-3 or length-4 word, so a flipped sign there is never tested;
- the outermost-first sign rule in place of the innermost-first rule is not caught at k ≤ 2, because at length 2 the
  two rules act identically. They differ by at most 1.5 × 10⁻¹⁵ relative on words of 0.1 to 1.0 of the maximum
  (R/tmp/dbg_outer2.py).
At k ≤ 4 the same chart A (R/scripts/sym4.py, R/res/sym4.json, 125.7 CPU-s, VmHWM 639 MB):
- Claim R holds to 1.9 × 10⁻¹⁶, and the intervals overlap;
- a flipped length-3 word [0,0,3] is caught at 0.157, a flipped length-4 word at 0.939, and the outermost rule at
  0.913.
The code is right; the production test of item 1 (§2.1) confirms that at m ≤ 3. This is a coverage gap.
Fix: R/code_fix/cpfself2.py adds `t_sym4` (chart A, k ≤ 4, with the two flip controls) to the full selftest. Full
selftest: 22 of 22 PASS, every control caught, 263.4 CPU-s, VmHWM 669 MB (R/logs/self2_fix_full.log). Quick selftest:
`"all_pass": true`, 2.9 CPU-s (R/logs/self2_fix_quick.log).

**m4. "WPE reads only the cover's leaves" is stated as a fact about WPE. It is a requirement on a provider that does
not exist yet.**
Report l.65, §8.1 l.845–848, §8.4 l.905. cpfcheck2.py l.4 ("so no reader of leaves reads it"). WPE.md (98e9ef30) §6,
l.673–719, defines the provider interface `provider.cell(name, C, ids)`: enclosures over every cell of a cover of
D^κ × the leaf piece. Condition 3 asks only that m = 0 be tight. WPE §8 says no proved provider exists yet. WPE-K
excludes coarser cells. wpd.py's `k3at` does take `~marks[lev]` (leaves only), but that is wpd.py's own K3 reader, not
WPE's provider.
Under IMAX 0, interior cells carry +∞ at m ≥ 1. That is harmless only if the provider reads leaves, or takes the
smallest bound over a cell's ancestors and descendants rather than the largest over every cell that meets the region.
No bound changes today, because nothing reads cpf2 yet.
Fix: state it as a requirement handed to the provider's builder: read only leaves (cells with no children in any
later plan), or treat +∞ on an interior cell as no information. Repeat it in the freeze's README.

**m5. The budget is measured on tB2's ĝ, labelled "the production background", and the leaves measured are not p1A's.**
Report l.44 ("Measured on the production background at the store's level-5 leaf shape"), §4.2 l.359–363, §4.4, and the
Summary. tB2 and tB2b are PHI-G's small test case of (1, D_A) (1.1 MB), read through the production code path
(prodbg). They are not p1A's ĝ. §4.2 itself says the leaves are tB2b's element (2, 1) with p1A's level-0 half-widths.
p1A has level 0 only, and its refinement near v = ½ is driven by K3, not by ℱ's budget. The report itself says a level
0 to 4 leaf there cannot reach the budget by any split of ≤ 16 sub-boxes (l.61–62, l.762–764).
So "every leaf I measured" does not cover the leaves p1A will have. This is a tightness question (condition 3), not a
soundness one: no bound changes.
Fix: write "the production code path (prodbg) on tB2's ĝ" wherever "production background" stands. Add that p1A's
leaves near v = ½ are unknown until refinement ends. Add the check of §3 step D: a FLOAT spot check of ℱ_(0,0) on p1A's
final leaves with v < 0.6, by the method of splitmeas.py, about 40 CPU-s per leaf.

**m6. The report does not say that WP-AX's module accepts only cpfmod 58dc59e4 as its ℱ input.**
Report §7.3 l.783–786 replaces cpfmod by cpfmod2 without naming consumers. §9 (l.933–990) treats WP-AX only as a user
of the interface ("I read nothing under S/wpax/").
S/wpax/code/axmod.py (995444fe):
- l.51–56: `_accepted()['cpf']` = {58dc59e4};
- l.66: the NAME comes from WPAX_CPF, default `cpf`;
- l.82–83: each sidecar's module_md5 must be accepted;
- l.111: the prescan refuses a store whose extra has another md5.
With cpf2 in the ℱ slot, WP-AX's addq (proposed for right after it) refuses at prescan.
IMAX 0 is not an M finding for ax. ax reads every complete chunk, interior cells included. But it maps non-finite
input to +∞ (l.159, l.185, l.293). axcheck.py skips its finite-value checks on a cell whose inputs are not all finite
(l.84–108), and the child meet takes min(raw, parent) (l.122), so a +∞ parent costs a child nothing. ax's interior
outputs that come from m ≥ 1 become +∞. That is sound under the same leaf requirement as m4. I checked this by reading,
not by running: ax refuses cpf2 by md5.
Fix: tell WP-AX and R-WP-AX. Add c097ac5a to `_accepted()['cpf']` (an axmod edit: new md5, re-reviewed) and run ax
with WPAX_CPF=cpf2. If WP-AX wants finite interior values, run cpf2 with WPCPF_IMAX=3 instead. That costs about 41.7
CPU-s more per interior cell (45.49 − 3.75).

**m7. "The new upper ends are the frozen ones to rounding" is stated as following from the proof. It is a measured
property of the cells tried, and it fails at an axis cell.**
Report l.29, l.244 ("The upper ends are therefore the frozen ones up to rounding-level differences"), l.293, l.308–309,
l.697 ("the largest looser difference anywhere is 2.2 × 10⁻¹⁵"), l.722.
Computed (R/scripts/symprod.py, R/res/symprod_m3.json, 424 CPU-s, VmHWM 1.11 GB): two tB2b cells at m ≤ 3, both
routes.
- Cell A (level-0 box 148): new minus frozen lies in [−1.1 × 10⁻¹⁴, +6.7 × 10⁻¹⁶] relative.
- Cell B (axis box t ∈ [0, 0.03125], σ ∈ [−1, −0.96875], x ∈ [0.96875, 1]): new is looser by 2.3 × 10⁻⁹ on FD_2,
  7.3 × 10⁻¹¹ on FD_3 and 1.4 × 10⁻¹¹ on F_2_0.
The word radii of the two routes differ by up to 1.1 × 10⁻¹² relative at cell B, and a quantity with small midpoint and
large radius magnifies that difference.
Both routes are enclosures by their own proofs (Claim R with P-L and P-B for the new one), so no bound changes. But
"to rounding" is neither proved nor general.
Fix: say that each new upper end is an enclosure by its own proof, and give the measured differences as measurements,
with the cell B figure.

### n

**n1.** l.88 and §6.2 l.671–674: the "untouched copy" (runs/s1x_untouched_*) was made from S/wpcpf2/pilot/s1x, the
fixture after the nchunk edit (L01 md5 5e744615), not from the original (S/wpcpf/pilot/s1x, L01 82a50b60).
- On the original, verify fails earlier: KeyError 'nchunk' at wpd.py l.897 (`cmd_verify` reads `P['nchunk']`).
- On the edited copy it fails at l.904 ('meta'), as the report says.
Both are faults of the fixture's stub level-1 chunk. The conclusion "the fixture's, not the module's" stands (§2.6).
Fix: say which copy, and give both failures.

**n2.** m6 of the report, l.615–617 and l.676–678: "which made the module's level-plan reader raise KeyError
'nchunk'". cpfmod2's reader (cpfmod2.py l.171–181) reads 'chunk', not 'nchunk'. Run on the original fixture, cpfmod2
returns 0 and cpfcheck2 returns 0 (§2.6). The readers of nchunk are wpd.py's own cmd_refine (l.729) and cmd_verify
(l.897). The edit was not needed for the module. Fix the attribution.

**n3.** §4.1 l.336–337: "`cover(box, subs)` re-checks steps 1–2 exactly in rationals for the sub-boxes actually
produced" reads as a run-time check. cpfmod2 never calls cover. Only the selftest runs it, on 320 random leaves. At run
time the module relies on the proof, and `edges` asserts the two ends (cpfsplit.py l.55). Fix the wording.

**n4.** §8.1 l.845: "WPE.md l.611–627". In WPE.md 98e9ef30, §6 is at l.673–719. In the earlier 874bdc05 it began at
l.629. Fix the citation and name the WPE.md md5.

**n5.** cpfcheck2 is the acceptance gate of §7.4, but no test runs it. cpfself2 never calls cpfcheck2.
Computed (R/scripts/check_mut.py, R/res/check_mut.json, on the s1x pilot): each of these mutations is caught:
- a leaf +∞ at m = MMAX;
- an interior +∞ at m = 0 ≤ IMAX;
- an interior finite Q_raw above IMAX;
- a leaf flagged interior;
- a child met by the maximum.
The fixed cpfcheck2 also catches cpf_wpd −1 and a mixed gf_md5 (R/res/check_mut_fix.json). On a copy of the tB2b run
made under 042da6c7, it catches a dropped or foreign gf_md5 (R/tmp/gfneg.py, R/logs/gfneg.log).
Fix: add these as selftest cases.

**n6.** Writes in the freeze directory D outside code/. The freeze's README.txt l.9 says "nothing else here is to be
written" apart from addq.log, but:
- the selftest writes and removes temporary stores in D (cpfself2.py l.336, l.385, l.411: `mkdtemp(dir=HERE/..)`);
- a run without PYTHONDONTWRITEBYTECODE leaves `__pycache__` in code/, which breaks §7.4 A's `find . -type f` check
  against code.md5.
That happened to me once, at 15:57, and removing the directory restored INTACT. The job conventions set the variable.
Fix: say both beside step A, or exclude `__pycache__` from the check.

**n7.** l.70–71 and §8.3: "Through the meet an interior cell's value bought a child nothing" was measured with
parents that were not split.
Computed (R/scripts/latelevel.sh, R/logs/latelevel.log, code_fix, 287 CPU-s): s1x, with the addq run before L01
existed and rerun after.
- c00234[0] was then a parent that had been computed as a split leaf. Its meet lowered 7 of 96 child m = 0 values, to
  a ratio of 0.886.
- The report's 0 of 144 (no split parent) reproduces on the frozen s1x cpf L01: child raw/parent 0.078 to 0.663, none
  lowered.
On p1A this matters only if refinement continues after the pass. Fix: add the qualifier.

**n8.** §7.2 / §8 of the brief: the 36 CPU-h (2,880 × 45.49 s = 131,011 s = 36.4 CPU-h; frozen 2,880 × 155.36 s =
124.3 CPU-h) is a per-cell figure on tB2's ĝ times p1A's level-0 count. p1A's own per-cell CPU and memory are
unmeasured. The report says so for memory (m8, l.768–770). My pilots: 39.6 CPU-s per cell, VmHWM 365 MB (v4), and
40.6 CPU-s, 360 MB (042da6c7). Fix: label the 36 CPU-h estimated, tB2-based.

**n9.** l.836–838: for a leaf written +∞, remove its sidecar and rerun. On p1A without the GF fix, the blend-strip
cells fail deterministically: WP-GF.md, cell 784 has radius 5547 unfixed against 3.7 × 10⁻⁴ fixed. A rerun gives +∞
again. Fix: say that the remedy for such a leaf is the GF wpd.py, and that a rerun under the same wpd.py repeats the
result.

## 2. The checks of the brief, item by item

### 2.1 Claim R (item 1)

I re-read the argument from cpfq.py (Plan l.39–81, `sgather`, `fill`) and che.canon:
- the sign rule is innermost-first, `[w[-1]] + reversed(w[:-1])`, as che.canon orders the word;
- d is a product of per-letter signs over the five frame components, so it is a sign for every component and every
  order;
- sgather copies the canonical entry's midpoint and radius, multiplied by d.
Given exact z ↔ z̄ and φ₂ → −φ₂ symmetry of the background on the cell and torus, the reflected word's exact value is d
times the canonical one, and the canonical radius bounds it (P-R). R-WP-CPL's M1 does not arise: the radius used for a
reflected word is the radius of the canonical word's own enclosure of the same exact number up to sign.
**Computed on the production code path** (prodbg on tB2b's ĝ, M = 3, frozen route word by word against the new route;
R/res/symprod_m3.json). At cell A and at cell B (the axis box above), all 582 non-canonical words of lengths 1 to 4:
- h, D̂h, D̂²h midpoints agree to ≤ 1.45 × 10⁻¹⁵ relative;
- 0 sign disagreements in about 7 million coefficients per cell (coefficients above 10⁻¹⁰ of the maximum);
- radius ratios 1 ± 1.2 × 10⁻¹²;
- every interval pair overlaps;
- for at least 525 of the 582 words the sign matters (an unsigned copy is off by a median 1.1 to 1.5).
If the symmetry held only approximately, the high-order coefficients would show it. They do not, so I find Claim R
exact on the production path at m ≤ 3. Upper ends: m7.

### 2.2 Lanes and batching (item 2)

Each lane carries the same interval operations, with the same outward rounding, as cpfp.dense012 on one rank-2 tensor.
lanesA/B: midpoints equal, radii within 1.3 × 10⁻²³. P-B only groups cells. So each new value is an outward enclosure
on its own, not "close to" the frozen one. The new-against-frozen differences come from the frozen route: it computes
each non-canonical word along its own path through the engine (with z and z̄ exchanged), so its rounding differs
(l.269–271), while the new route copies the canonical word's value and radius with its sign.
Computed:
- tB2b v4 against the frozen cpf3: 48 values, 30 tighter, 10 looser, 8 equal, relative [−1.92, +1.49] × 10⁻¹⁵
  (R/logs/pilot_tB2b_v4.log);
- s1x v1 against the frozen cpf on the original fixture: own (unsplit) values in [−5.55, +1.33] × 10⁻¹⁵. The tighter
  end is at L01 cells 6 and 7, F_1_0, own values of split leaves, a row the report's table l.693 covers;
- cell B of §2.1 is looser by up to 2.3 × 10⁻⁹ (m7).

### 2.3 Claim S and the split (item 3)

The proof (l.318–334) holds:
- the cut points are exact rationals rounded outward;
- `edges` asserts that the outer ends are the leaf's (cpfsplit.py l.55);
- the union of the products covers the leaf, including x cuts at axis leaves;
- min(own, largest sub-box) is an upper end.
The selftest's cover, counts and split controls are caught (21 of 21 run, §2.7). In cpfmod2 the split is applied to
leaves only, at m ≤ MS, and the parent meet follows (l.371–421).
The fields of 10.2,7.35,0,16,0.6,11:
- aS: σ half-width per part ≤ 2^−10.2;
- aT: t half-width ≤ 2^−7.35;
- MS = 0: the split computes m = 0 only;
- MAXSUB = 16: at most 16 sub-boxes, the largest exponent lowered first;
- VMAX = 0.6: split only where v < 0.6 at the leaf's lower σ end;
- aX = 11: x half-width ≤ 2^−11 at axis leaves.
A level-5 leaf gets (4, 1, 1) off the axis and (4, 1, 4) at it.
Splitting at m = 0 only follows WPE §6 condition 3 (m ≥ 1 may be loose). The settings go into every sidecar.
Computed (R/scripts/resume.sh, R/logs/resume_s1x.log):
- a resume under another VMAX, another IMAX, or SPLIT none is refused at import, naming the field; config.json md5
  unchanged (53750ff9);
- the same settings give "0 chunks written";
- a removed L01 sidecar is recomputed bitwise equal (42 arrays, apart from cpf_cpu), cpfcheck2 0.

### 2.4 The budget (item 4)

Computed (R/scripts/splitrep.py, R/res/splitrep.json, 378.6 CPU-s, VmHWM 300 MB): FLOAT reference, 9 points per leaf,
U / max FLOAT − 1 for ℱ_(0,0) in %, tB2b's ĝ at the level-5 leaf shape from p1A's L00 half-widths. §4.2 reproduces to
every printed digit at t ∈ [0.7407, 0.7519], element (2, 1):

| leaf | unsplit | split |
|---|---|---|
| x ≈ −0.048 | 1.033 | 0.072 |
| axis x = −1 | 0.237 | 0.241 at (4,1,1); 0.040 at (4,1,4) |
| axis x = +1 | 0.719 | 0.144; 0.054 at (4,1,4) |
| x ≈ −0.75 | 0.157 | 0.023 |
| x ≈ −0.5 | 0.452 | 0.053 |

I extended the sample to other t rows and to element (1, 1):
- (2,1) at t ≈ 0: 0.931 / 0.065;
- (2,1) at t ≈ −0.85: 0.841 / 0.059;
- (1,1) at t ≈ 0.744: 0.840 / 0.059;
- (1,1) at t ≈ 0, axis −1: 0.207 / 0.204 / 0.038 at (4,1,4);
- (1,1) at t ≈ −0.95, axis +1: 0.480 / 0.101 / 0.039.
The split value is at most 0.072 % everywhere (budget 0.199 %). The labels are right (FLOAT against an upper end).
"Every leaf I measured" does not cover p1A's leaves (m5). On tB2's ĝ, the threshold v < 0.6 covers the band the report
finds over budget unsplit (v < 0.516) with margin. I did not re-measure 0.52 ≤ v < 0.6 myself.

### 2.5 Coarse levels and consumers (item 5)

- **WPE**: no provider exists; see m4.
- **ax**: m6. It reads interior cells and turns +∞ into +∞ soundly, so it is not M.
- **verify**: cmd_verify and check_extras read sidecar completeness, ids and hashes, not values
  (wpd.py 1477e3e6: check_extras l.799, cmd_verify l.885–930). Under IMAX 0, verify returns 0 on the tB2b pilots
  under c0bb1c5a and 042da6c7.
- **Meet counts**: the 0 of 144 reproduces (n7). I did not rerun the 320.
- **cpfcheck2's acceptance rule** (+∞ only at interior cells above IMAX, with Q_raw = +∞): its mutations are caught
  (n5).

### 2.6 Module and store safety (item 6)

I read cpfmod2.py, cpfq.py, cpfsplit.py, cpfcheck2.py and pinf2.py in full.
**Refusals at import, before any write (R-WP-CPF m5).** True under all four wpd.py:
- cmd_addq imports the module before it writes the config.json extras entry: 1477e3e6 l.756–796; c0bb1c5a l.1208, the
  same plus a refusal of the name `l4`;
- under GF (15288c29: cmd_addq l.786, `domain(cfg)` l.803, `gf_install(cfg)` l.804; 042da6c7 alike), the fix is
  installed after the import.
Each import-time refusal I triggered left config.json unchanged. Run-time refusals (memguard exit 86, a raising cell)
come after registration, as l.612–614 says.
**PIN**: the 25 files match.
**Binding**: the twelve fields are bound (the selftest's bind test). Atomic sidecars and resume: §2.3.
**Engine check**: m1, m2.
**Pilots** on fresh copies of the original S/wpcpf/pilot fixtures, frozen code unless stated:
- s1x v1, MMAX 1, IMAX 0, SPLIT 10.2,7.35,0,16,1.5,11 (wide window to exercise the split): addq rc 0 (3 chunks,
  232.9 CPU-s, VmHWM 418 MB); cpfcheck2 0 (16 cells, 15 leaves, 1 interior, 6 +∞ at the interior cell); verify rc 1,
  KeyError 'nchunk' at wpd.py l.897.
  **The s1x verify failure is the fixture's**: the original level-1 plan has no nchunk, and its level-1 chunk is a stub
  with no meta. Neither wpd.py can verify that fixture's level 1, with or without the module (n1, n2).
- tB2b v4 (c0bb1c5a, store record acca2d4e), MMAX 3, IMAX 0, SPLIT …,0.6,11: 39.6 CPU-s per cell, VmHWM 365 MB;
  verify 0, cpfcheck2 0.
- code_fix: s1x v1 gives all 42 arrays bitwise equal to the frozen run (apart from cpf_cpu and meta); tB2b v4 MMAX 0
  verify 0, cpfcheck2 0. gftest_fix: all four wpd.py run, cpf_wpd recorded (also under another file name), gf_md5
  1e5294a6 under GF, cpfcheck2 0.
- **Pilot under 042da6c7** (R/gf4: wpd.py 042da6c7, gf/ as WP-GF installs it; code_fix; the coordinator's request):
  tB2b MMAX 3, IMAX 0, SPLIT …,0.6,11: 40.6 CPU-s per cell, VmHWM 360 MB, verify 0, cpfcheck2 0 (wpd 042da6c7, gf_md5
  1e5294a6). Its values are 5 × 10⁻¹⁵ to 3.6 × 10⁻¹⁴ tighter than under v4: the GF jets on cells outside the blend
  strip (R/logs/pilot_tB2b_fix_gf4.log).

### 2.7 Selftest (item 7)

Full cpfself2 on my copy: 21 of 21 PASS, every control caught, 168.9 CPU-s, VmHWM 455 MB (R/logs/self2_full.log).
Controls sampled by mutation of my copy:
- **Reflection**: one length-2 word flipped is caught by sym and route, on both charts. A wrong d on one word of length
  3 or 4 is caught by nothing (m3).
- **The split's cover**: one sub-box left out is caught.
- **Inward rounding**: caught (mut_tests: `dn, up = ou, od`). Rounding to nearest is not caught, but nearest still
  gives a valid cover here, so that is not a fault.
- **IMAX's +∞ acceptance**: caught (check_mut, n5).
- **gram2 and vertex2**: unchanged from cpfself 94fc807d; their controls are caught.

### 2.8 Costs (item 8)

The m ≤ 3 per-cell figure reproduces at 39.6 to 40.6 CPU-s per cell on tB2b (report 45.49, measured under other load).
The 36 CPU-h: n8. p1A's levels hold 2,880 level-0 cells now. The final N depends on refinement.

### 2.9 Frozen copy (item 9)

S/wpcpf2/cpfmod2_p1A/code against code.md5 (000857d8): INTACT. Every md5 in §11 matches. Every file shared with
S/cpfmod_p1A is byte-identical.

### 2.10 The order on p1A (item 10)

- **Replace**: yes, cpf2 replaces cpfmod 58dc59e4 in the ℱ slot, under NAME cpf2, as the fixed freeze. If cpf has
  already run, cpf2 can run beside it. WPE and ax then read whichever NAME the coordinator names.
- **Earlier**: possible between steps 3 and 4 (wpd.py 15288c29 then; the fixed code accepts it, the frozen does not).
  The levels are final at DONE.json unless retol runs. But the pass would delay the L4/CF workers by its wall time:
  36 CPU-h is 1.5 days on an idle core, and 6 to 10 days at the 15 to 25 % of a core a nice-19 job got under load
  (l.766–767). I would keep it at step 5 unless WPE needs ℱ before Λ₄ and C_f. That choice is the coordinator's.
- **DONE.json at maxlev 5 with hot leaves, or no level 5 near v = ½**:
  - The ℱ addq does not depend on hot or cold. It computes every cell of every plan, `test -f DONE.json` passes, and
    the enclosures are sound.
  - Hot leaves are a K3 matter for R-WP-L4 and WP-D, not ℱ's.
  - The budget is another matter. Where the leaves near v = ½ are coarser than level 5, ℱ_(0,0) is over budget even
    split (at level 0 the split tightens 56–76 %, l.762–764).
  - What must happen then: run step D's FLOAT check after the pass. If a leaf with v < 0.6 is over 0.199 %, refinement
    there must be extended. That is a wpd.py operation (retol, or a forced refinement of those cells), WP-D's and the
    coordinator's.
  - Then rerun the same addq line. It computes only the chunks without a cpf2 sidecar: tested with a level added after
    a pass (n7, 1 chunk written, cpfcheck2 0). Then cpfcheck2 and verify again.
  - cpfcheck2 does not check the budget.
- **Command lines**: §3.

### 2.11 Statements of fact (item 11)

These hold against the files:
- every md5 in the report (§11, §7.4);
- the PIN list;
- the selftest's counts and times, within load;
- the figures of §4.2.
The ones that do not: n1, n2, n4, m1 (the engine-check sentence), m5 (the label), m7.

## 3. The command lines

Under the brief's job conventions, with S, P, RUN as in R-WP-CPF §2.

**Freeze** (once, by the coordinator; I may not write outside S/reader/reviews and S/rcpf2). D is a new directory:
```
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
P=$S/wpdp; RUN=$P/runs/p1A
D=$S/cpfmod2gf_p1A; F=$D/code
SPLIT=10.2,7.35,0,16,0.6,11
test ! -e $D && mkdir -p $D && cp -a $S/rcpf2/code_fix $F && cp $S/rcpf2/vm.py $D/ && cp $S/rcpf2/code_fix.md5 $D/code.md5
md5sum $D/code.md5                       # 6a4eabc7267dfb547a62d261ea3d7dc8
```

**A. Any time: check the freeze.**
```
(cd $F && find . -type f | sort | xargs md5sum) | diff - $D/code.md5 && echo "frozen copy intact"
md5sum $F/cpfmod2.py $F/cpfcheck2.py $F/cpfq.py $F/cpfsplit.py $F/cpfself2.py $D/vm.py
#   c097ac5a65143d1109d0bce12a11d4bf 0d7786e5fb4df67c029e2f54ba0efb3d fa8bf462b6c6d4310d7a1d4876071366
#   f6bb0f21fe10b9895be3e0060f365310 a1efe38bd4f28e416c46fba9828d0520 fb6bcf6e8931f6a10e40ff4d51bf8527
python3 $F/cpfself2.py quick | tail -1   # "all_pass": true, about 3 CPU-s (writes and removes a temporary store in $D)
#   the full selftest, python3 $F/cpfself2.py, is 22 tests, about 260 CPU-s, VmHWM 670 MB
```

**B. At R-WP-CPF §2 step 5.** This comes after the install of 042da6c7 (R-WP-L4 §9 step 5 as WP-GF changes it), after
R-WP-L4 step 7's worker exit, and after the last refinement pass:
```
bash $P/run/wpd_run.sh status $RUN       # no worker running; a "DONE:" line
test -f $RUN/DONE.json || exit 1
md5sum $P/wpd.py $P/gf/gffix.py          # 042da6c7cdcf7400e995ce37e05b01c0 (15288c29... if run before the L4 install)
                                         # 1e5294a6cd539fb42718318bf71e1f88
python3 -c "import numpy as np,glob; print(sum(len(np.load(f)['box']) for f in sorted(glob.glob('$RUN/levels/L??.npz'))))"
#   N, the cells over all levels: about 45.5 x (leaves) + 3.75 x (interior cells) CPU-s on tB2's figures
python3 -c "import json;print(sorted(json.load(open('$RUN/config.json')).get('extras',{})))"   # no cpf2 yet
free -m | awk '/^Mem:/ {exit !($7 > 4000)}' || exit 1
WPCPF_RUN=$RUN WPCPF_NAME=cpf2 WPCPF_MMAX=3 WPCPF_IMAX=0 WPCPF_SPLIT=$SPLIT WPCPF_MEMCAP_MB=2400 \
  timeout 43200 nice -n 19 python3 $D/vm.py $P/wpd.py addq $RUN cpf2 $F/cpfmod2.py F >> $D/addq.log 2>&1
#   repeat this line (after the free check) until the log ends "extra cpf2: 0 chunks written";
#   a killed pass prints no such line. Exit 86 is memguard: nothing half-written; rerun unchanged.
#   Read the first pass's "[vm] VmHWM" line (p1A's memory is unmeasured).
python3 $F/cpfcheck2.py $RUN cpf2 c097ac5a65143d1109d0bce12a11d4bf 3 0 $SPLIT
#   rc 0, "problems": [], "wpd": ["042da6c7..."] (one entry), "gf_md5": ["1e5294a6cd539fb42718318bf71e1f88"]
python3 $P/wpd.py verify $RUN            # "verify: 0 problems"
```

**C. Then R-WP-L4 step 7's finish:** `bash $P/run/wpd_run.sh finish $RUN`.

**D. After the pass (m5): the budget near v = ½.** This is a FLOAT check of ℱ_(0,0) on p1A's final leaves with
v < 0.6, by the method of S/wpcpf2/scripts/splitmeas.py, about 40 CPU-s per leaf, run on a copy and never on RUN. If a
leaf is over 0.199 %, see §2.10.

**Without WP-GF** (p1A keeping 1477e3e6 or c0bb1c5a), the same lines with the fixed freeze work unchanged except for
the md5sum line. Or use the report's §7.4 lines with the frozen copy S/wpcpf2/cpfmod2_p1A (fb70b41c, cpfcheck2 argument
fb70b41cc9df79489f84a386790cdbc2).

Never change NAME, MMAX, IMAX or SPLIT between passes. The same line serves a later level.

## 4. Files

All under R = S/rcpf2:
- **Fixed code**: code_fix/ (the frozen code with three files changed): cpfmod2.py c097ac5a65143d1109d0bce12a11d4bf,
  cpfcheck2.py 0d7786e5fb4df67c029e2f54ba0efb3d, cpfself2.py a1efe38bd4f28e416c46fba9828d0520. Its md5 list is
  code_fix.md5 (6a4eabc7267dfb547a62d261ea3d7dc8, the format of code.md5) and the diff is code_fix.diff
  (8868bb1b2c9d8a91ea31c0a57fb54a1e).
- **Fixed report copy**: WP-CPF2.fixed.md, md5 7dce912e005293881972b4e52261de3e: the report unchanged, with 24 reader
  notes inserted as quoted blocks marked `[R-WP-CPF2: …]` (made by scripts/mkfixed.py, 13732a1d, which checks the
  original's md5).
- **Scripts** (scripts/): symprod.py, splitrep.py, mut_tests.py, check_mut.py, sym4.py, gftest.sh, resume.sh,
  latelevel.sh, pilot.sh, sidesum.py; tmp/gfneg.py, dbg_outer2.py.
- **Results** (res/): symprod_m3.json, splitrep.json, mut_tests_all.json, sym4.json, check_mut.json,
  check_mut_fix.json.
- **Logs** for every job: logs/.
- **Notes**: NOTES.md.
