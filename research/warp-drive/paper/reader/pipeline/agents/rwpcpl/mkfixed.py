"""R-WP-CPL: the fixed copy of WP-CPL.md, by exact replacements (each must match once)"""
import os, sys
R = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(R, 'WP-CPL.orig.md')).read()
REP = []
def rep(old, new):
    REP.append((old, new))

rep("""Figure labels: PROVED (with its inputs);""",
"""**Fixed copy by R-WP-CPL, 2026-12-12 (S/reader/reviews/R-WP-CPL.md).** Every change is marked [R-WP-CPL]. The code
changes are in S/rwpcpl/code_fix/ (cpl.py 39db23ad, cplmod.py 2367c21d, cplcheck.py 30b26e93, selftest.py 41218e7a); the
tests they affect were rerun there (S/rwpcpl/fixrun/, S/rwpcpl/logs/).

Figure labels: PROVED (with its inputs);""")

rep("""packaged as three WP-D `addq` functions in cplmod.py (md5 9b03fb52): `couplings`, `bulk` and `both` (one pass, one set
of jets).""",
"""packaged as three WP-D `addq` functions in cplmod.py: `couplings`, `bulk` and `both` (one pass, one set of jets).
[R-WP-CPL] The module as written (cplmod.py 9b03fb52 over cpl.py 6ed29f61) is not to be used: its gram_top bounds the
off-diagonal Gram entries with a radius that does not hold (§2 P5, finding 10), so its ℳ values are not proved. The
fixed module is code_fix/cplmod.py (2367c21d) over code_fix/cpl.py (39db23ad).""")

rep("""**Budgets.**
- WPE, 0.199 % per input at V0x's tightest cell (worst over the four cells):
  - met at half-width 2^-10 by 30 of the 34 quantities measured, and by all 34 at 2^-11.4;
  - at 2^-12 the largest excess over the sampled maximum is 0.089 % (FLOAT upper bound on the overestimate);
  - not met at WP-D's K₃ rule (maxlev 5, half-width 2^-9), where 23 of 34 exceed 0.199 %. Meeting it needs 1 to 3 levels
    beyond K₃, on V0x's own cells or their nested children.
- Ē lower ends (0.99 %): met at 2^-8 (worst 0.17 %).
- WPF and WPP state no per-cell budget.""",
"""**Budgets.** [R-WP-CPL] What was measured is each enclosure's excess over the largest of 27 sampled true values (mexact,
bfloat): FLOAT, on cube boxes at V0x's four tightest cells, at x = −0.5 only. WPE-K Lemma 8's budget is a widening
relative to the stub's upper end (the evaluator's inputs on the cell), not relative to the true maximum. So these
figures do not show that WPE's budget is met; they show how far each enclosure sits above the truth there.
- At x = −0.5: below 0.199 % at half-width 2^-10 for 30 of the 34 quantities, and for all 34 at 2^-11.4 (log-linear in
  k between the measured 2^-8, 2^-10, 2^-12). At 2^-12 the largest excess is 0.089 %. At 2^-9 (WP-D's maxlev 5), 23 of
  34 exceed 0.199 % by the same interpolation (estimated; 2^-9 was not measured).
- At other x it is larger. At the 2S cell and 2^-10: M_0 is 0.691 % over at x = −0.75 (0.064 % at x = −0.5), M_3 0.324 %
  there, and M_2 0.306 % at x = −0.25; seven quantities exceed 0.199 % at some x (R-WP-CPL's x-scan, FLOAT). With the
  corrected gram_top, M_0 is 0.361 %, M_3 0.303 % and M_3_par 0.300 % over at x = −0.75, and H_1, which no eigenvalue
  bound enters, 0.280 % at x = −0.95. So 2^-10 does not meet 0.199 % everywhere, with or without the correction.
- For the m ≥ 1 couplings the stub's inputs are the evaluator's growth model, which differs from the true norms by −0.7
  to +0.35 decades (WPE §2). Where the truth is more than 0.199 % above the model, no enclosure is within 0.199 % of the
  stub. The uniform budget is not their criterion: WPE §5.3 gives them γ* > 2.
- Whether WPE's test passes is answered only by R2 run with these enclosures (WPE-K §8). The uniform 0.199 % is a
  sufficient condition, not a requirement: Lemma 8 gives each cell its own δ, and Lemma 3 keeps a pass under refinement
  with nested (child ∩ parent) enclosures.
- Ē lower ends (0.99 %): within 0.17 % at 2^-8 at x = −0.5 (FLOAT).
- WPF and WPP state no per-cell budget.""")

rep("""- The full covers (146,713 cells over the four cases) need of order 10^4–10^5 CPU-h. That is unaffordable here by two to
  three orders of magnitude unless the refinement follows each cell's own budget, or the three loose bulk blocks get a
  tighter bound (§4.4).""",
"""- The full covers have 146,713 cells over the four cases (computed). [R-WP-CPL] Most cover cells are coarser than
  2^-10: mapped to WP-D's (t, σ) chart, covering them takes 374,478, 1,066,604 and 3,578,975 sub-boxes at half-width
  2^-8, 2^-9 and 2^-10 (computed from the cover boxes). At the report's basis (100 x-cells per sub-box, not measured; 4
  CPU-s each) uniform 2^-10 is about 4 × 10^5 CPU-h provisional, so the 10^4–10^5 CPU-h given before is low, not high.
  No uniform budget is affordable here. The route that could be is R2-driven refinement, cell by cell (§4.4).""")

rep("""**P5. Eigenvalue bounds.** PROVED. Input: the TMK entries enclose each entry at every point of the cell.""",
"""**P5. Eigenvalue bounds.** PROVED for sym_top and opnorm_top. For gram_top PROVED only with the corrected radius of
step 3 (cpl.py 39db23ad) [R-WP-CPL]. Input: the TMK entries enclose each entry at every point of the cell.""")

rep("""3. Write QᵀGQ = [[a, cᵀ], [c, D]], with a = |Aq₁|² formed as a TMK. Bound |c| ≤ β, and λ_max(D) ≤ γ by Gershgorin with
   Ball entries.""",
"""3. Write QᵀGQ = [[a, cᵀ], [c, D]], with a = |Aq₁|² formed as a TMK. Bound |c| ≤ β, and λ_max(D) ≤ γ by Gershgorin with
   Ball entries. For G = YᵀY (Y = AQ, centre m, deviation r) the entry (i, j) deviates from Σ_k m_ki m_kj by at most
   Σ_k (|m_ki| r_kj + r_ki |m_kj| + r_ki r_kj). [R-WP-CPL] cpl.py 6ed29f61 used 2Σ_k |m_ki| r_kj + r_ki r_kj, which is
   that bound on the diagonal only. On the 2×2 Taylor model [[1, 0], [aδ, 1/2]] it returns 1 + a² below the maximum over
   the cell (1.25 against 1.309 at a = 0.5); at eight of p1A's level-0 cells its ℳ values lie up to 0.38 % below the
   corrected bound (R-WP-CPL's gramtest.log, gramprod.log). Corrected in cpl.py 39db23ad.""")

rep("""div 𝒵 is the true divergence of 𝒵 = z ê₄ + z̲ ê₃, computed with the chart's covariant derivative. It therefore carries
b̂∂_x z̲, which the remark's formula omits (finding 2 in §8).""",
"""div 𝒵 is the true divergence of 𝒵 = z ê₄ + z̲ ê₃, computed with the chart's covariant derivative. It therefore carries
b̂∂_x z̲. [R-WP-CPL] The remark's formula (87:3868) has no such term because def:tl5-hf-current (87:3752–3753) takes z
and z̲ to be functions of (u, v). The evaluator's weights depend on x through R, so they lie outside that definition
(finding 2 in §8).""")

rep("""- ∂_a = 1 + (2a − b)/(2s) ≥ 0, since (2a − b)² ≤ 4s²;
- ∂_b = 2 + (8b − a)/(2s) ≥ 0, since 3a² − 4ab + 16b² ≥ 0.""",
"""- ∂_a = 1 + (2a − b)/(2s) ≥ 0, since 4s² − (2a − b)² = 15b² ≥ 0;
- ∂_b = 2 + (8b − a)/(2s) ≥ 0, since 16s² − (8b − a)² = 15a² ≥ 0. [R-WP-CPL: the condition stated before, 3a² − 4ab +
  16b² ≥ 0, is true but is not the one this step needs.]""")

rep("""half-width 2^-k, against mexact (FLOAT) at the 27 points centre ± 0.9·2^-12 (prec2.json, grid_c1). All contain. The
selftest also checks the 2^-16 box against the centre value, with controls lowered by 0.2 % and 0.05 % that miss.""",
"""half-width 2^-k, against mexact (FLOAT) at the 27 points centre ± 0.9·2^-12 (prec2.json, grid_c1). The 2^-8 and 2^-12
enclosures contain every point; the 2^-16 box does not hold those points, and the selftest checks it against the centre
value only, with controls lowered by 0.2 % and 0.05 % that miss. [R-WP-CPL] The values are cpl.py 6ed29f61's; R-WP-CPL
reproduced the coupling rows exactly. With the corrected gram_top they fall a little (M_0 at 2^-12: 0.1399998) and still
contain.""")

rep("""Caveats on these measurements:
- They were taken at x = −0.5 only; the x where each supremum is attained was not located.""",
"""Caveats on these measurements:
- [R-WP-CPL] The reference is the true sampled maximum, not the stub's upper end that Lemma 8's budget is relative to
  (see §4.2).
- They were taken at x = −0.5 only; the x where each supremum is attained was not located. [R-WP-CPL] At the 2S cell and
  2^-10 the excess moves with x (FLOAT, precv.py at the same (t, σ)):

  | x | M_0 | M_2 | M_3 | M_0_par | H_2 | B_0_2 | B_2_3 |
  |---|---|---|---|---|---|---|---|
  | −0.95 | 0.090 % | 0.104 % | 0.235 % | 0.086 % | 0.162 % | 0.179 % | 0.090 % |
  | −0.75 | 0.691 % | 0.117 % | 0.324 % | 0.388 % | 0.119 % | 0.175 % | 0.086 % |
  | −0.50 | 0.064 % | 0.121 % | 0.198 % | 0.068 % | 0.070 % | 0.165 % | 0.084 % |
  | −0.25 | 0.216 % | 0.306 % | 0.157 % | 0.178 % | 0.095 % | 0.138 % | 0.084 % |
  | −0.05 | 0.123 % | 0.303 % | 0.114 % | 0.119 % | 0.085 % | 0.113 % | 0.088 % |

  All 170 rows contain (smallest margin 3.4e-6). Seven quantities exceed 0.199 % at some x. These are cpl.py 6ed29f61's
  enclosures; with the corrected gram_top (39db23ad) the rows at x = −0.75 and −0.25 give M_0 0.361 % and 0.161 %, M_2
  0.151 % at −0.25, M_3 0.303 % and M_3_par 0.300 % at −0.75, M_0_par 0.178 % at −0.75, and leave ℋ and 𝔅 unchanged;
  all 68 contain (smallest margin 3.5e-6; R-WP-CPL's logs/xscanfix_2S.log).""")

rep("""**4.2 Each consumer.**
- WPE, uniform 0.199 %: met at 2^-10 by 30 of 34 quantities (the exceptions are B_0_2, B_1_2, B_2_3 and B_2_2); met by
  all at 2^-11.4; at 2^-9 (WP-D's maxlev 5), 23 of 34 exceed it.
- WPE cells with more than 2 % (0.398 % per input; half the cells): all quantities at 2^-9.4 except the three loose
  blocks, which need 2^-10.8.""",
"""**4.2 Each consumer.**
- [R-WP-CPL] WPE: Lemma 8's δ is relative to the stub's upper end, so none of the figures below says WPE's budget is
  met; R2 run with the enclosures says it. As excess over the sampled truth at x = −0.5 (FLOAT): below 0.199 % at
  2^-10 for 30 of 34 quantities (not B_0_2, B_1_2, B_2_3, B_2_2), for all at 2^-11.4; at 2^-9, 23 of 34 above it
  (interpolated). At other x the need is higher (§4.1). For the m ≥ 1 couplings the stub's inputs are a growth model
  that can lie below the truth (WPE §2), and the rates tolerate a factor above 2 in them (WPE §5.3).
- At 0.398 % per input (cells allowing 2 %; half the cells), at x = −0.5: all quantities at 2^-9.4 except the three
  loose blocks, which need 2^-10.8.""")

rep("""**4.3 Refinement beyond WP-D's K₃ rule.** K₃'s maxlev 5 stops at half-width 2^-9. The uniform budget needs 2^-10 for
most quantities and 2^-11.4 for the three loose blocks, i.e. levels 6 to 8.""",
"""**4.3 Refinement beyond WP-D's K₃ rule.** K₃'s maxlev 5 stops at half-width 2^-9. At x = −0.5 the uniform 0.199 %
needs 2^-10 for most quantities and 2^-11.4 for the three loose blocks, i.e. levels 6 to 8 [R-WP-CPL: as excess over
the truth; more where x raises it, e.g. M_0 at the 2S cell and x = −0.75].""")

rep("""- Full covers: 26,713 (1A) + 50,239 (1S) + 23,324 (2A) + 46,437 (2S) = 146,713 cells (computed; counted in
  S/wpek/r/cov_*_x1.npz). Even one sub-box per cover cell gives 146,713 × 100 × 4 CPU-s ≈ 1.6e4 CPU-h provisional, and
  about 3× that in production. That is 10^4–10^5 CPU-h, against a few hundred CPU-h available: unaffordable by two to
  three orders of magnitude.""",
"""- Full covers: 26,713 (1A) + 50,239 (1S) + 23,324 (2A) + 46,437 (2S) = 146,713 cells (computed; counted in
  S/wpek/r/cov_*_x1.npz). [R-WP-CPL] One sub-box per cover cell is not a floor: most cover cells are coarser than
  2^-10. Mapped to WP-D's (t, σ) chart (u ↦ t by the asinh chart, v ↦ σ = (2v − 4)/3), the four covers take 374,478,
  1,066,604 and 3,578,975 sub-boxes at half-width 2^-8, 2^-9 and 2^-10 (computed). At 100 x-cells and 4 CPU-s per
  sub-cell, uniform 2^-10 is about 4 × 10^5 CPU-h provisional and three times that in production; uniform 2^-8 about
  4 × 10^4. Against a few hundred CPU-h, no uniform budget is affordable, by more than the two to three orders given
  before.
- [R-WP-CPL] WPE and WPE-K do not require a uniform 0.199 %. Lemma 8 holds cell by cell with each cell's own δ (1.0 % at
  the tightest cells, 2.0–2.3 % at half of them, so 0.2 % to 0.46 % per input), and Lemma 3 keeps a pass under
  refinement with nested enclosures (R-WPE-K m4). The cheapest route is WPE-K §8's: enclosures on V0x's cover cells,
  R2 on them, splitting only the cells that fail, with the m ≥ 1 couplings left loose. Its cost is not known: it needs
  the number of x-cells per sub-box and the fraction of cells that fail at each level, neither measured. ℱ_(m,ϰ) is
  not built, so R2 cannot yet run on proved inputs at all.""")

rep("""- PIN, checked at import: the md5s of cpl.py, eng/*.py and the weight files. They equal p1A's config.json engine record.
  Under S/wpdp's wpd.py the engine modules that wpd.py already imported are the ones used, and they are byte-identical
  (checked).""",
"""- PIN, checked at import: the md5s of cpl.py, eng/*.py and the weight files. They equal p1A's config.json engine record.
  [R-WP-CPL] The statement that followed here was wrong. addq loads the module before wpd.py imports any engine module,
  and cpl.py puts its own directory first on sys.path, so every engine module, and the prodbg.py that wpd.py's own Prod
  domain imports afterwards, is loaded from the module's directory (traced: addq/trace.py, logs/addq_s1x_fresh.log). The
  copies there are byte-identical to S/wpdp/code and to p1A's engine record today, but PIN did not cover prodbg.py,
  phic.py, elements.py, elemfile.py or g0/. The fixed module pins them and holds every code/ entry of the store's engine
  record against its own directory, at import.
- [R-WP-CPL] addq imports the module, then registers the NAME in config.json, then calls FUNC on each chunk; cplmod
  9b03fb52 makes all its refusals inside FUNC, so a refusal (no environment, or a WPCPL_RUN other than RUN) left the NAME
  registered with no sidecar (S/rwpcpl/logs/refuse.log). The fixed module, when addq loads it, refuses at import, before
  that write, a missing environment, a WPCPL_NAME other than NAME, a WPCPL_RUN other than RUN and an engine-record
  mismatch; config.json was left byte-identical in all four (same log).
- [R-WP-CPL] addq does not write sidecars only: before its first chunk it rewrites config.json to register the extra.
  From then on verify, and so `wpd_run.sh finish`, refuses the store until every complete chunk carries the sidecar; a
  NAME once registered with a module md5 can never take another (addq refuses); and a retol running at the same moment
  can lose its write.""")

rep("""**Command lines for the long run's store.** I did not touch S/wpdp. Use the usual job conventions (autogroup 10,
oom_score_adj 800, nice 19, single-thread variables, PYTHONDONTWRITEBYTECODE=1):

```
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
R=$S/wpdp/runs/p1A
M=$S/wpcpl/code/cplmod.py                      # md5 9b03fb522b6060ca9cc8af74ecc2e913
# recommended in production: one pass, one set of jets
WPCPL_RUN=$R WPCPL_NAME=cpl timeout 5900 nice -n 19 python3 $S/wpdp/wpd.py addq $R cpl $M both
python3 $S/wpcpl/code/cplcheck.py $R cpl 9b03fb522b6060ca9cc8af74ecc2e913
# or apart (about 1.6 times the CPU in production):
WPCPL_RUN=$R WPCPL_NAME=cplc timeout 5900 nice -n 19 python3 $S/wpdp/wpd.py addq $R cplc $M couplings
WPCPL_RUN=$R WPCPL_NAME=cplb timeout 5900 nice -n 19 python3 $S/wpdp/wpd.py addq $R cplb $M bulk
python3 $S/wpcpl/code/cplcheck.py $R cplc 9b03fb522b6060ca9cc8af74ecc2e913
python3 $S/wpcpl/code/cplcheck.py $R cplb 9b03fb522b6060ca9cc8af74ecc2e913
```

- addq writes each chunk atomically and skips chunks already done. So repeat the same line under the timeout until it
  prints "0 chunks written". Run one addq per NAME at a time.
- Best run after the refinement finishes (DONE.json). If an earlier pass reaches a child chunk whose parent's sidecar
  does not exist yet, cplmod stops with SystemExit and writes nothing wrong; a later pass resumes.
- The same lines with R set to a pilot copy are what was tested (W/runfinal.sh).""",
"""**Command lines for the long run's store.** [R-WP-CPL: replaced.] Never run cplmod 9b03fb52 on p1A: it would register
its NAME with an md5 whose ℳ values are not proved, and that NAME could then take no other module. Use the fixed module,
and only when all of these hold: DONE.json exists in p1A; `wpd_run.sh status` shows no worker; no retol is pending; the
pack has not been made (finish packs the store directory, sidecars included, so addq goes before finish). Usual job
conventions (autogroup 10, oom_score_adj 800, nice 19, single-thread variables, PYTHONDONTWRITEBYTECODE=1, more than
4,000 MB available):

```
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
R=$S/wpdp/runs/p1A
D=<a directory holding a copy of S/rwpcpl/fixrun/code>   # cplmod.py 2367c21d0bd60956f9c38361cfc93ad9, cpl.py 39db23ad
M=$D/cplmod.py
test -f $R/DONE.json || exit 1
WPCPL_RUN=$R WPCPL_NAME=cpl timeout 5900 nice -n 19 python3 $S/wpdp/wpd.py addq $R cpl $M both
#   repeat the same line until it prints "extra cpl: 0 chunks written"
python3 $D/cplcheck.py $R cpl 2367c21d0bd60956f9c38361cfc93ad9      # cplcheck.py 30b26e93: also checks the name set
python3 $S/wpdp/wpd.py verify $R                                      # then wpd_run.sh finish
```

- addq writes each chunk atomically and skips chunks already done. One addq per store at a time.
- If a pass stops after its first chunk (a parent sidecar missing, the timeout, or any exception cplmod does not catch),
  the extra stays registered and finish refuses to pack until addq has completed every chunk; rerun the same line, with
  the same WPCPL_MMAX (the default), since a child pass with a larger one than its parent's stops on the missing key.
- The same lines with R set to a pilot copy were run by R-WP-CPL with the fixed module under a store-like wpd.py whose
  code directory is not the module's (S/rwpcpl/fixchain.sh, logs/fixchain.log).""")

rep("""## 6. Costs (computed, final chain with cplmod 9b03fb52)""",
"""## 6. Costs (computed, final chain with cplmod 9b03fb52)

[R-WP-CPL] The gram_top correction changes no cost measurably (couplings on the test boxes 28.7 against 30.4 CPU-s, and
28.5 against 28.2; s1x couplings 90.2 against 82.0 CPU-s on a shared machine).""")

rep("""| 4 | gram_top, sym_top and opnorm_top lie above the sampled maxima | the centre value alone |""",
"""| 4 | gram_top, sym_top and opnorm_top lie above the sampled maxima | the centre value alone |
| 4b [R-WP-CPL] | gram_top lies above the maximum of [[1, 0], [aδ, 1/2]] (a = 0.5, 0.05), where the off-diagonal radius decides (cpl.py 6ed29f61 fails it) | 1 + a², the one-sided radius's bound, is below that maximum |""")

rep("""2. z̲ depends on x through R (∂_xR = 3.4e-3 at the test point). So div 𝒵 carries b̂∂_x z̲, which the formula in
   rem:tl5-hf-blocks omits. The effect is 7e-7 absolute and 1.5e-6 relative in B_3_3 (FLOAT). The enclosures use the
   true divergence of the evaluator's weights. If the text means z̲ to depend on (u, v) only, the weights differ from
   the text at 1e-3 in ∂_xR. This is a question for the author.""",
"""2. [R-WP-CPL: restated.] The evaluator's z̲ depends on x through R (∂_xR = 3.4e-3 at the test point), so its div 𝒵
   carries b̂∂_x z̲. The text does not: def:tl5-hf-current (87:3752–3753) takes z and z̲ to be smooth positive functions
   of (u, v), and for those the formula in rem:tl5-hf-blocks (87:3868) is exact. So the departure is the weights', not
   the remark's. The enclosures use the true divergence of the evaluator's weights, which makes the enclosed 𝔅 that of
   weights outside the definition. The effect is 7e-7 absolute and 1.5e-6 relative in B_3_3 at the test point, but
   R-WP-CPL measured it at the four V0x centres (logs/xterm.log, FLOAT): 1.4e-6 absolute (7.4e-6 relative) at 1A,
   3.2e-2 absolute (6.0e-3 relative) at 1S, below 1e-8 relative at 2A and 2S. At the 1S centre it is 0.6 % of B_3_3,
   three times WPE's 0.199 % per input. Either the weights are made functions of (u, v), or the author widens the
   definition, and then the remark gains b̂∂_x z̲.""")

rep("""3. Production and provisional backgrounds differ in the m = 3 couplings by up to 0.34 % (M_3_p; M_3 by −0.18 %) at the
   1DA tightest centre. The 2^-16 widths are below 1e-4, so the difference is genuine. It exceeds WPE's 0.199 % per
   input, so provisional enclosures cannot stand in for production ones at m = 3. Elsewhere the two agree to 0.04 %.""",
"""3. Production and provisional backgrounds differ in the m = 3 couplings by up to 0.34 % (M_3_p; M_3 by −0.18 %) at the
   1DA tightest centre; elsewhere they agree to 0.04 % (FLOAT, one point). The 2^-16 widths are below 1e-4, so the
   difference is genuine. [R-WP-CPL] Provisional enclosures cannot stand in for production ones at any m: they enclose
   another background's quantities, and a FLOAT agreement at one point is not a bound on the difference. At m = 3 the
   size is beside the point for the rates, which tolerate a factor above 2 in the m ≥ 1 inputs (WPE §5.3).""")

rep("""(0.19795 against 0.20173; optest.log).
""",
"""(0.19795 against 0.20173; optest.log).
10. [R-WP-CPL] gram_top's off-diagonal radius was one-sided (2|m_ki| r_kj): not a bound for i ≠ j. On a 2×2 Taylor
    model it gives 1.25 against a maximum of 1.309; at p1A's level-0 cells the old ℳ values lie up to 0.38 % below the
    corrected bound; at the fine boxes of §3–§4 the corrected bound is lower than the old value (by up to 2.9 % at 2^-8,
    M_0 at the 2S cell) and every containment row still holds (240 rows, smallest margin 7.0e-5). The selftest's random matrices
    could not see it (0 of 600 trials up to spread 0.5). Fixed in cpl.py 39db23ad, with check 4b.
11. [R-WP-CPL] cplcheck 6fa4d77d passed sidecars with quantities deleted (M_2 and M_2_raw; every bulk quantity of a
    `both` sidecar) and crashed on a Q without Q_raw. cplcheck 30b26e93 checks the name set against the registered
    function.
""")

rep("""- WPF's and SCOPE-R's quantities: ℳ′, ℋ′, ℱ′, 𝒜^Ξ (6), ℳ^ℵ, a_C^ℵ, max|D̂Z|, max|D̂²Z| and 𝔯₀ (and so the ℵ1 row), plus
  K_rec^r for 𝔥 > 0.""",
"""- WPF's and SCOPE-R's quantities: ℳ′, ℋ′, ℱ′, 𝒜^Ξ (6), ℳ^ℵ, a_C^ℵ, max|D̂Z|, max|D̂²Z| and 𝔯₀ (and so the ℵ1 row).
  [R-WP-CPL] Also 𝒜^Ξ_(ii) (3, optional in WPF §2.5) and WP-C's 𝒢^Φ, which SCOPE-R row D puts on the same cells. K_rec^r
  for 𝔥 > 0 is not needed from WP-D: WPF forms it from T_lo and lamM_lo, and PORT-B proves it letter-free.""")

rep("""Older runs are in W/logs/old/.""",
"""[R-WP-CPL] Fixed code (S/rwpcpl/code_fix/; a runnable tree in S/rwpcpl/fixrun/code/):

| file | md5 |
|---|---|
| cpl.py | 39db23ad7f7c34be9c487ed82f1c7a49 |
| cplmod.py | 2367c21d0bd60956f9c38361cfc93ad9 |
| cplcheck.py | 30b26e93d62e885fcb62b73ab7ac4238 |
| selftest.py | 41218e7a57daf37e3c811e520fb55e35 |

Older runs are in W/logs/old/.""")

for old, new in REP:
    n = s.count(old)
    if n != 1:
        sys.exit('replacement matched %d times: %r' % (n, old[:80]))
    s = s.replace(old, new)
open(os.path.join(R, 'WP-CPL.fixed.md'), 'w').write(s)
print('fixed copy written,', len(REP), 'replacements')
