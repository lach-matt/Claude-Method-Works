# R-WP-CPL: review of WP-CPL (per-cell enclosures of the couplings and the bulk matrix)

Reader: R-WP-CPL. Written 2026-12-12, about 03:00 UTC (date -u).

Paths: S = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad, W = S/wpcpl
(the builder's directory, read only), R = S/rwpcpl (this reader's directory).

**Inputs.**
- The report: notes/reports/WP-CPL.md, md5 c97fdb083dfed01affd63fcc71c02661. Its byte copy is R/WP-CPL.orig.md;
  "orig N" below is a line of that copy.
- The chapter: chapters/87-ten-l5.md, md5 134adfed. It is the same at the report's commit 817ed4e0 and at HEAD 34d94fec.
- The code: every md5 in the report's §10 matches the file in W.
- Also read: S/wpdp/wpd.py 1477e3e6, S/wpdp/run/wpd_run.sh and S/wpdp/runs/p1A/config.json (read only); WPE.md,
  WPE-K.md, WPF.md, SCOPE-R.md and their reviews.

Labels follow the report: PROVED, computed, FLOAT, estimated.

**What this reader did not do.** Nothing in the repository was edited or committed. Nothing was written into S/wpdp or
any other agent's directory. No process this reader did not start was signalled. Every job ran through R/orig/job.sh,
one at a time, under the brief's rules (autogroup 10, oom_score_adj 800, nice 19, one thread, no bytecode, and more than
4,000 MB available, checked at the start). The largest VmHWM was 858 MB.

## Verdict

**CONFIRMED WITH THE FIXED COPY AND FIXED CODE.**

- **Fixed copy:** R/WP-CPL.fixed.md, md5 d8ce7c51ca644a46262664672b03f6f5. Every change is marked [R-WP-CPL].
- **Fixed code:** R/code_fix/, with a runnable tree in R/fixrun/code/:
  - cpl.py 39db23ad7f7c34be9c487ed82f1c7a49;
  - cplmod.py 2367c21d0bd60956f9c38361cfc93ad9;
  - cplcheck.py 30b26e93d62e885fcb62b73ab7ac4238;
  - selftest.py 41218e7a57daf37e3c811e520fb55e35.
- **Tests rerun with the fixed code:**
  - the selftest: 32 checks, 0 failed;
  - the 240 coupling rows of §3.4: all contain;
  - the whole addq chain on a fresh copy of the s1 fixture, under a store-like wpd.py, with reruns and cplcheck;
  - cplcheck against 11 mutant stores;
  - the module's refusals before addq registers its name;
  - the x-scan points that exceeded the budget.

With these fixes, P1–P8 hold. P5 holds with the corrected Gram radius. Each enclosure is an outward end at every point of
the cell for the quantity the fixed copy names, and every enclosure contains every value it was held against.

Three things are not confirmed, and the fixed copy says so:
1. The bulk matrix 𝔅 is enclosed for the evaluator's weights. Those weights lie outside the text's family (M4). This
   needs the author's ruling.
2. No figure in the report shows that WPE's budget is met (M2). The measurements are of the excess over the truth, at a
   single x. The budget is relative to the stub, and only R2 run with the enclosures can answer it.
3. ℱ_(m,ϰ) is not built, so the rates cannot be proved from this pass alone. The report says so itself.

## Findings

### M

**M1. gram_top's off-diagonal radius is not a bound, so P5 is not proved as implemented.**
- **Where:** W/code/cpl.py 6ed29f61, lines 369–370 (`Gr = 2*einsum(am, r) + einsum(r, r) + …`). The report labels P5
  PROVED at orig 144–154.
- **What is wrong:** the code uses the radius 2Σ_k|m_ki|r_kj + Σ_k r_ki r_kj for every entry (i, j) of G = YᵀY (Y = MQ,
  centre m, deviation r). That bounds |Y_ki Y_kj − m_ki m_kj| only on the diagonal. For i ≠ j the bound is
  Σ_k(|m_ki|r_kj + r_ki|m_kj| + r_ki r_kj).
- **Counterexample (computed, R/gramtest.py, logs/gramtest.log):** the Taylor model Y = [[1, 0], [aδ, 1/2]] on δ ∈ [−1,
  1] has G = [[1 + a²δ², aδ/2], [aδ/2, 1/4]]. The off-diagonal radius comes out 0, so gram_top returns 1 + a²:
  1.25 at a = 0.5, against the true maximum 1.309. It fails at every a in {0.5, 0.2, 0.05, 0.01}.
- **Effect at p1A's level 0 (computed, logs/gramprod.log):** at eight level-0 cells with the production background,
  read in place, the old ℳ values lie up to 0.38 % below the corrected bound (M_1_p, M_1_m). So they are not enclosures
  there.
- **Effect at the fine boxes of §3–§4 (logs/gramcmp.log, logs/fixprec.log):** the corrected bound is at or below the old
  value, except one row (+0.36 %, M_3_p, seed 1, 2^-4). All 240 coupling rows of §3.4 contain under the fix, with
  smallest margin 7.0e-5.
- **Why the selftest missed it:** check 4 (selftest.py lines 107–120) draws random matrices of spread 0.05, and
  random matrices do not show the bug. In 600 random trials with spread up to 0.5, neither version failed.
- **Fix:** code_fix/cpl.py 39db23ad (lines 369–371), and selftest check 4b on the 2×2 model, whose control is the old
  bound 1 + a². Fixed copy: §2 P5 and finding 10.

**M2. The budget claims measure something other than WPE's budget, at one x only, and "met at 2^-10" is not
established.**
- **Where:** orig 40–46 (§0), orig 271–335 (§4.1–§4.3).
- **The reference is wrong.** The report measures the excess of each enclosure over the largest of 27 sampled true
  values. WPE-K Lemma 8 (WPE-K.md 338–356, 731–775) states the budget as a widening of the stub's upper end 𝔐̄: 𝔐̄_P ≤
  𝔐̄ + δ|𝔐̄|. The stub is not the truth. For m ≥ 1 it is a growth model that differs from mexact by −0.7 to +0.35
  decades (WPE §2, WPE.md 196–199). Where the truth is more than 0.199 % above the model, no enclosure is within 0.199 %
  of the stub.
- **One x only.** The report measured at x = −0.5. This reader repeated precv.py at the 2S cell, half-width 2^-10, at
  four more values of x (logs/xscan_2S.log, cpl.py 6ed29f61, FLOAT):
  - M_0 is 0.691 % over the truth at x = −0.75, against 0.064 % at x = −0.5;
  - M_3 is 0.324 % over at x = −0.75, and M_2 0.306 % over at x = −0.25;
  - seven quantities exceed 0.199 % at some x;
  - all 170 rows contain (smallest margin 3.4e-6).
  - With the corrected gram_top (logs/xscanfix_2S.log): M_0 is 0.361 %, M_3 0.303 % and M_3_par 0.300 % over at
    x = −0.75, and M_2 0.151 % at −0.25. H_1 is 0.280 % at −0.95, unaffected, since no eigenvalue bound enters ℋ.
    All 68 rows contain (smallest margin 3.5e-6).
- **Label.** "Met at 2^-10 by 30 of 34" is a FLOAT measurement at x = −0.5 of the excess over the truth. As a statement
  that WPE's budget is met, it is unproved, and false at x = −0.75.
- **Two lesser points:**
  - "23 of 34 exceed at 2^-9" is a log-linear interpolation between the measured 2^-8, 2^-10 and 2^-12. It is not a
    measurement.
  - The 27 sampled points are not the box's corners. That does not weaken the excess in the direction used: the
    sampled maximum is at most the true one, so the excess over it is an upper bound on the overestimate (FLOAT,
    because mexact is). The containment rows are tests; the bound itself rests on P1–P8.
- **Fix:** fixed copy §0, §4.1–§4.3.

**M3. The report's command lines would put unproved values on the long run's store, under a name that can then take no
other module.**
- **Where:** orig 383–418 (§5).
- **The module.** The command lines run cplmod 9b03fb52, whose ℳ values are not proved (M1).
- **Registration comes first.** wpd.py addq imports the module, then registers NAME and the module's md5 in
  config.json (wpd.py 765–772), and only then computes the first chunk.
- **The registration is permanent.** addq refuses any other md5 under that NAME (wpd.py 769–770). verify then demands the
  extra on every complete chunk (check_extras, wpd.py 799–808), and `wpd_run.sh finish` packs nothing unless verify
  passes (wpd_run.sh 72–74). A store run with 9b03fb52 would carry its values under that NAME until someone hand-edits
  config.json.
- **cplmod refuses too late.** All of cplmod 9b03fb52's refusals happen inside FUNC, after the registration. This reader
  ran it with no environment, and with a WPCPL_RUN other than RUN, on a clean copy of the s1 fixture (logs/refuse.log).
  In both cases it exits with rc 1 and leaves config.json changed, the NAME registered and no sidecar written.
- **"Best run after DONE.json" is too weak.**
  - retol also writes config.json (wpd.py 712), so an addq during a retol can lose one of the two writes.
  - finish packs the store directory, sidecars included (wpd_run.sh 77), so addq must come before finish.
- **Fix:**
  - The fixed copy's §5 replaces the command lines.
  - cplmod 2367c21d makes its checks at import, when addq loads it as wpd_extra_NAME: the environment, WPCPL_NAME
    against NAME, WPCPL_RUN against RUN, and the store's engine record. config.json was byte-identical after each of the
    four refusals (logs/refuse.log).

**M4. 𝔅 is enclosed for weights outside the text's family, and the report blames the remark and understates the effect.**
- **Where:** §8 finding 2 (orig 469–472) and §2 P6 (orig 155–163). Brief item 3.
- **The text.** def:tl5-hf-current (87:3752–3753) reads "Let z and z̲ be smooth positive functions of (u, v)". For such
  weights the formula for div 𝒵 in rem:tl5-hf-blocks (87:3868) is exact: it has no b̂∂_x z̲ term because ∂_x z̲ = 0. The
  remark is right.
- **The weights in the code.** The evaluator's z̲ is read from ref/final3_s<seed>.json (cpl.py 558–569:
  z̲ = exp(−e_o log R − l_u u − 10 l_u + k_o)). It depends on x through R. So the departure is in the weights, not the
  remark. The enclosed 𝔅 is that of a weight outside def:tl5-hf-current, which is a different family under brief item 1.
- **Size.** The report gives 1.5e-6 relative in B_3_3. That is the size at its test point. This reader measured bfloat's
  B_3_3 with and without b̂∂_x z̲ at the four V0x tightest-cell centres (logs/xterm.log, FLOAT):

  | case | x-term in B_3_3, relative |
  |---|---|
  | 1A | −7.4e-6 |
  | 1S | −6.0e-3 (−3.2e-2 absolute) |
  | 2A | 5e-11 |
  | 2S | −2.8e-8 |

  At the 1S centre the effect is three times WPE's 0.199 % per input.
- **Wider effect.** The same weights are WPE's, so the ruling reaches WPE's own rates.
- **Fix:** the fixed copy restates finding 2 and P6. What settles it is the author's ruling. Either the weights become
  functions of (u, v), and 𝔅 is recomputed (bulk costs 0.2–0.8 CPU-s per cell), or the definition is widened and the
  remark gains b̂∂_x z̲. Until then the fixed copy names the 𝔅 enclosures as the evaluator's weights' quantity.

### m

**m1. The PIN and the module-loading claim of §5 are wrong, though no bound changes.**
- **Where:** orig 383–385; cplmod.py line 24.
- **What is wrong:** the report says "the engine modules that wpd.py already imported are the ones used". addq loads the
  module before wpd.py imports any engine module, and cpl.py puts its own directory first on sys.path. So every engine
  module is loaded from cplmod's directory, and so is the prodbg.py that wpd.py's Prod domain imports afterwards. This
  reader traced it with addq/trace.py (logs/addq_s1x_fresh.log). The PIN omits prodbg.py, phic.py, elements.py,
  elemfile.py and g0/. The files are byte-identical today, so no bound changes.
- **Fix:** cplmod 2367c21d pins them and holds every code/ entry of the store's engine record against its own directory
  at import. Fixed copy §5.

**m2. cplcheck does not check which quantities a sidecar carries.**
- **Where:** cplcheck.py 6fa4d77d, line 56.
- **What is wrong:** it checks only the keys that are present. Tested on mutant stores (logs/mutants.log):
  - it passes a sidecar with M_2 and M_2_raw deleted, and one with every bulk quantity of a `both` sidecar deleted;
  - it crashes (KeyError) on a Q without Q_raw, and on a child key the parent lacks.
- **Fix:** cplcheck 30b26e93 derives the expected names from the registered function and cpl_mmax, and reports anything
  missing or extra (logs/mutants_fix.log). It flags every mutant except a lowered child, which no reader-side check can
  see. Fixed copy finding 11.

**m3. Two negative controls of the selftest are weak.**
- **Where:** selftest.py 120 and 229.
- **What is wrong:**
  - Check 4's control ("the centre value alone") only shows that the sampled points vary, so it could not catch M1.
  - Check 8's binding control changes the computed digest, not the chunk file.
  - Both fail for a right reason, so this is a weakness, not an error.
- **Fix:** check 4b in selftest 41218e7a.

**m4. Finding 3's conclusion is limited to m = 3 by size; it holds for every m.**
- **Where:** orig 473–475.
- **The figures check (W/logs/final/prodtest.log):**
  - M_3_p −0.341 %, M_3 −0.183 %, M_3_m −0.178 %, M_3_par −0.144 %;
  - every other quantity within 0.0386 % (M_2_p).
- **What is wrong:** provisional enclosures enclose another background's quantities, and a FLOAT agreement at one point
  bounds nothing. So they cannot stand in for production enclosures at any m. At m = 3 the size does not matter to the
  rates, since γ* > 2 for the m ≥ 1 inputs (WPE §5.3).
- **Fix:** fixed copy §8 finding 3.

**m5. The affordability figure is low, not high.**
- **Where:** orig 354–357 (§4.4) and orig 52–54 (§0).
- **The count checks:** 146,713 = 26,713 + 50,239 + 23,324 + 46,437, from S/wpek/r/cov_*_x1.npz.
- **What is wrong:** "Even one sub-box per cover cell" is not a floor, because most cover cells are coarser than 2^-10.
  Mapped to WP-D's (t, σ) chart, the cover takes 374,478, 1,066,604 and 3,578,975 sub-boxes at half-width 2^-8, 2^-9
  and 2^-10 (computed). On the report's own basis (100 x-cells per sub-box, which was not measured, at 4 CPU-s each),
  a uniform 2^-10 costs about 4 × 10^5 CPU-h provisional, not 10^4–10^5.
- **The budget need not be uniform.** WPE and WPE-K allow each cover cell its own budget:
  - Lemma 8 holds cell by cell with each cell's own δ: 1.0 % at the tightest cells and 2.0–2.3 % at half of them, which
    is 0.2–0.46 % per input;
  - Lemma 3 survives refinement with nested enclosures (R-WPE-K m4).
- **Fix:** fixed copy §0 and §4.4.

**m6. "23 of 34 at 2^-9" is stated as a measurement but is an interpolation.**
- **Where:** orig 44, 326. See M2.
- **Fix:** relabelled estimated in the fixed copy.

### n

- **n1. P8 (orig 176–181).** Both derivative signs hold, and the stated sufficient condition holds. The exact
  identities are 4s² − (2a − b)² = 15b² and 16s² − (a − 8b)² = 15a², with s² = a² − ab + 4b². The proof could say so.
- **n2. Krec0 (cpl.py 516).** It wraps two or three roundings in one upr, so that step's margin is short by O(U²)
  relative. The next upr covers it, because s² ≥ 15a²/16 rules out cancellation, so the bound holds. Rounding each
  operation would make the proof read cleanly.
- **n3. The selftest's isotone() (selftest.py 136–150).** It reads every level-1 parent from L00, which is true of the
  fixture only.
- **n4. "All contain" (orig 185).** It holds at 2^-8 and 2^-12. The 2^-16 box does not hold the 27 points, and there
  the comparison is at the centre only. Scope it.
- **n5. The s1 fixture's fabricated level 1 (mkfix.py) has no `nchunk`.** So `wpd.py verify` crashes on it (KeyError)
  and was never part of "0 problems" there. Say so where the fixture is used.
- **n6. A wrong citation (orig 79).** The report cites K_rec^r at 87:8443–8444; the brief does the same. The closed form
  is lem:tl5-hfr-rec (a) at 87:8487–8488, with 𝔨_♯² = 5 and 𝔨_tr² = 1 at 𝔥 = 0. The 𝔥 = 0 form is printed at
  87:8783–8784, and the code's formula agrees with it.
- **n7. WPCPL_MMAX is not bound in a sidecar's meta.** A child pass with a larger WPCPL_MMAX than its parent stops on an
  uncaught KeyError. Keep the default; the fixed copy's §5 says so.
- **n8. The list in §9 (orig 495–496).** It omits 𝒜^Ξ_(ii) (3, optional in WPF §2.5) and WP-C's 𝒢^Φ, which SCOPE-R row
  D puts on the same cells. It also lists K_rec^r for 𝔥 > 0, which is not needed from this pass: WPF forms it from T_lo
  and lamM_lo, and PORT-B proves it letter-free.
- **n9. precneed.py line 14 floors negative overestimates at 1e-9.** That would hide a containment failure in the need
  table. None exists: all 408 rows contain.

## The checks, item by item

**1. The quantities.**
- **The couplings match the text:**
  - ℳ_(m,ϰ) is the operator norm of v ↦ (𝔭²_K · ℛ^V v)_K into the families over the words of length m + 1, in the
    Euclidean family norm, on families with only a ϰ-component, normed by (Σ_Z |ξ_ϰ[v_Z]|²)^(1/2) (87:10062–10069);
  - ℳ_m is the same map on all families, normed by (Σ_Z |v_Z|²)^(1/2) (87:10102–10104);
  - ℋ_m is the norm of the L-map;
  - after P1 and P3 the words are the 5·7^m real ones;
  - P4's column lists give mexact's four family norms to 1e-12 (the report's FLOAT check), and every coupling row
    this reader reproduced agrees with mexact's independent families.
- **The bulk blocks match the text:** the largest eigenvalue of the symmetric diagonal block on 𝒮_p (15 dimensions,
  45 for ∥), and the operator norm of each off-diagonal block in the frame norm, as def:tl5-hf-blocks gives them.
- **The scalars match the text:** Ē_o and Ē_i are the stated diagonals. K_rec^r at 𝔥 = 0 is the text's closed form (n6).
- **The one departure is the weights (M4).** No norm departs.

**2. P1–P8, line by line against the code.**
- P1, P2, P3, P4, P6 and P7 hold as written and as coded.
- P5 does not hold as coded (M1) and holds after the fix. The 1/(1 ∓ ε) step is right in both signs: σ_min(Q)² ≥ 1 − ε
  for λ′ ≥ 0, and σ_max(Q)² ≤ 1 + ε for λ′ < 0. The 2×2 reduction and the Gershgorin step are right.
- P8 holds (n1).
- P7's binding (cplmod `_parent_bound`) checks the parent's name, module md5, background and the parent chunk's sha256.
  It is provenance, not a check of values. A parent whose values were lowered, with its meta intact and its sha
  rewritten, is inherited by the child and passes cplcheck (logs/bindtest.log: M_0 = 0.15978 at every child). No check
  inside the store can see that, since the sha256 files can be rewritten. The protection is that only this module
  writes under the NAME.

**3. Finding 2.** See M4. The text defines z̲ at 87:3752–3753 as a function of (u, v). The remark's formula at 87:3868
is right for that family, and the evaluator's weights depart from it. The effect reaches 6.0e-3 relative in B_3_3 at
the 1S centre, not 1.5e-6.

**4. Independence and reruns.**
- **mexact and bfloat compute the algebra independently of cpl.py:**
  - mexact uses its own lie5/lie5c for the Lie derivatives, the recovery map and the families;
  - bfloat uses lemmaF for the blocks;
  - cpl.py uses che, letters and tm in Ball/TMK arithmetic.
  That independence is how the family-index error of finding 1 was caught.
- **They share two inputs with cpl.py:** the background (g0/sources.py and jets.py, md5-identical in both trees) and the
  weights (ref/final3_s<seed>.json). A departure in either survives every check. M4 is such a case: cpl and bfloat both
  use the true divergence of the same x-dependent weights.
- **The selftest, rerun in a copy:** 30 of 30 passed (30.3 CPU-s, VmHWM 306 MB, logs/selftest_orig.log). Each negative
  control fails for a right reason; two are weak (m3).
- **One row group of §3.1, rerun:** the old values reproduce exactly (M_0: 0.1444129, 0.1400089, 0.1398411; M_3:
  8.340447, 8.142677, 8.131467; the 124.5 % excess at 2^-4). This was gramcmp, 115.9 CPU-s.
- **One bulk check of §3.2, rerun:** bfloat's x-term at the test point is 7.18e-7 absolute and 1.51e-6 relative, as
  reported (logs/xterm.log, 0.5 CPU-s).

**5. Budgets.**
- **Against the precv logs:** precneed reproduces the k(b) table of §4.1 exactly, including 30 of 34 at 2^-10, all 34 at
  2^-11.36, and 408 rows with smallest margin 2.7e-7 (2A, 2^-12, sqcO3).
- **With the corrected gram_top:**
  - k(0.199 %) for M_0 is 9.07, against the report's 9.45;
  - no coupling exceeds 0.199 % at 2^-10 at x = −0.5;
  - at the 2S cell and 2^-8, M_0's excess falls from 4.0 % to 0.93 % (logs/fixprec.log).
- **The two caveats:**
  - x = −0.5 is not where the excess is largest (M2);
  - the 27 points are not corners, which does not weaken the excess as an upper bound on the overestimate (M2); it is
    FLOAT because mexact is.
- **Label:** "met at 2^-10" is a FLOAT measurement at one x of the excess over the truth. As a statement that WPE's
  budget is met, it is unproved, and false elsewhere in x (M2).

**6. Affordability.**
- **The count:** 146,713 checks.
- **The basis:** 100 x-cells per sub-box is not measured, and on that basis the figure is low (m5).
- **Per-cell budgets:** WPE and WPE-K allow them (m5).
- **The cheapest route** is WPE-K §8's: enclosures on V0x's cover cells; R2 run on them; only the failing cells split;
  the m ≥ 1 couplings left loose, since they enter with γ* > 2.
- **Its cost cannot be stated from the records.** It needs the number of x-cells per sub-box and the fraction of cells
  that fail at each level, and neither has been measured. It cannot run on proved inputs until ℱ_(m,ϰ) is built.
- **For scale:** p1A's level 0 alone costs about 10.2 CPU-h with `both` (estimated: 2,880 cells × the report's
  12.7 CPU-s per cell).

**7. Finding 3.** The 0.34 % checks against prodtest.log (−0.341 % for M_3_p). Provisional enclosures cannot stand in
for production ones at any m (m4).

**8. The modules on the long run's store.**
- **PIN against p1A's engine record:** the record lists code/elements.py, elemfile.py, eng/*, phic.py, prodbg.py and
  wpd.py. W's copies match every entry. The PIN covered cpl.py, eng/* and the weight files only (m1).
- **addq can never damage a chunk:** it reads chunks and writes only cNNNNN.NAME.npz with its .sha256, atomically
  (temporary file, rename, then sha).
- **addq does not write only sidecars:** it rewrites config.json before its first chunk (M3).
- **Prod.load writes nothing on p1A:** it reads case_cache.npz, which exists there, so the block cache is not written.
- **A fresh addq of `both`** on a copy of the s1 fixture, under a store-like wpd.py (wpd.py and code/ in their own
  directory, as in S/wpdp):
  - it wrote 3 chunks in 103.9 CPU-s, VmHWM 648 MB;
  - it reproduced WP-CPL's sidecars exactly: 345 arrays, meta equal;
  - the rerun printed "0 chunks written", and cplcheck reported 0 problems.
- **The parent binding:**
  - a parent sidecar naming another md5 stops addq with SystemExit;
  - a lowered parent with intact meta propagates to the child (inherent; see item 2).
- **cplcheck on mutants:** see m2.
- **The fixed chain** (cplmod 2367c21d over cpl.py 39db23ad, on a fresh copy of the fixture, under the store-like
  wpd.py; logs/fixchain.log):
  - the engine-record check passed;
  - `couplings`, `bulk` and `both` each wrote 3 chunks, in 91.1, 6.1 and 95.0 CPU-s;
  - each rerun wrote 0;
  - cplcheck 30b26e93 reported 0 problems for each;
  - the fixed selftest gave 32 checks, 0 failed.
- **The command lines of §5:** not safe as written (M3). The replacement is below.

**9. What is not built.**
- The report's §9 list matches the inputs of WPE, WPF and SCOPE-R, except n8.
- ℱ_(0,ϰ), WPE's tightest input, is missing, so the rates cannot be proved from this pass.
- WPE's 43 inputs per cell are 𝔅 10, √cΩ̂³ 1, ℳ_(m,ϰ) 12, ℱ_(m,ϰ) 16 and ℋ_m 4 (WPE.md 684–694). This pass builds 27
  of them; all 16 ℱ are missing.

**10. Costs.** All match the final logs:
- s1x: 82.0, 5.6 and 87.0 CPU-s for couplings, bulk and both; VmHWM 640, 201 and 648 MB.
- s2: 63.2, 5.1 and 67.5 CPU-s.
- tB2: 25.4, 1.8 and 27.7 CPU-s; VmHWM 203, 76 and 203 MB.
- The mock: 0.6 CPU-s, 129 MB.
- The 10.2 CPU-h and 15.9 CPU-h figures are correct arithmetic on their stated bases (estimated).
- The gram_top fix changes no cost measurably.

## Are the modules safe to run on the long run's store?

**cplmod 9b03fb52 (the report's §5) is not safe on S/wpdp/runs/p1A.** Do not run it there (M1, M3).

**The fixed module is safe on these conditions.** The module is cplmod 2367c21d over cpl.py 39db23ad, with the files of
R/fixrun/code. Run it only when all of the following hold:
- DONE.json exists in p1A;
- `wpd_run.sh status` shows no worker;
- no retol is pending or running;
- finish has not yet been run.

Run one addq per store at a time. Repeat the line until it prints "extra cpl: 0 chunks written". Then run cplcheck,
then verify, then finish. Use the job conventions of the brief:

```
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
R=$S/wpdp/runs/p1A
D=<a directory holding a copy of S/rwpcpl/fixrun/code>   # cplmod.py 2367c21d0bd60956f9c38361cfc93ad9, cpl.py 39db23ad
M=$D/cplmod.py
test -f $R/DONE.json || exit 1
WPCPL_RUN=$R WPCPL_NAME=cpl timeout 5900 nice -n 19 python3 $S/wpdp/wpd.py addq $R cpl $M both
#   repeat the same line until it prints "extra cpl: 0 chunks written"
python3 $D/cplcheck.py $R cpl 2367c21d0bd60956f9c38361cfc93ad9      # cplcheck.py 30b26e93
python3 $S/wpdp/wpd.py verify $R                                      # then wpd_run.sh finish
```

What the conditions guard against:
- If the import-time checks refuse, config.json is not touched (logs/refuse.log).
- If a pass stops after its first chunk, the extra stays registered, and finish refuses to pack until a rerun of the
  same line completes every chunk. Keep WPCPL_MMAX at its default (n7).
- The cost is about 10.2 CPU-h for p1A's level 0 (estimated), with VmHWM up to about 0.9 GB.
- This reader ran nothing on S/wpdp. Whether and when to run it there is the coordinator's decision.

## Files

All under R = S/rwpcpl.

| file | md5 | what |
|---|---|---|
| WP-CPL.fixed.md | d8ce7c51ca644a46262664672b03f6f5 | the fixed copy (by mkfixed.py, 22 replacements) |
| code_fix/cpl.py | 39db23ad7f7c34be9c487ed82f1c7a49 | gram_top's off-diagonal radius (M1) |
| code_fix/cplmod.py | 2367c21d0bd60956f9c38361cfc93ad9 | PIN of every file read; engine-record check; refusals at import (M3, m1) |
| code_fix/cplcheck.py | 30b26e93d62e885fcb62b73ab7ac4238 | the expected name set; no crash on a missing key (m2) |
| code_fix/selftest.py | 41218e7a57daf37e3c811e520fb55e35 | check 4b (M1, m3) |
| WP-CPL.orig.md | c97fdb083dfed01affd63fcc71c02661 | byte copy of the report |

**Instruments:**
- gramtest.py, gramcmp.py, gramprod.py and gramfix.py: M1;
- xterm.py: M4;
- xscan.sh (cpl.py 6ed29f61) and xscanfix.sh (fixrun/code): M2;
- fixprec.py: the 240 rows with the fix;
- addq/trace.py, addq/mutants.py, addq/mutants_fix.py, addq/bindtest.py and addq/refuse.py: item 8;
- fixchain.sh: the fixed chain;
- mkfixed.py: the fixed copy.

**Logs** are in R/logs/. Notes are in R/NOTES.md.

## Jobs run (CPU-s, VmHWM)

| job | CPU-s | VmHWM |
|---|---|---|
| selftest, original copy | 30.3 | 306 MB |
| gramtest | 1.8 | 48 MB |
| gramcmp (prec2 boxes, one precv point) | 115.9 | 391 MB |
| gramprod (8 of p1A's level-0 cells; production background read in place from S/prodprep, read only) | 108.4 | 858 MB |
| fresh addq, `both`, on the s1 copy (orig module) | 104.0 | 648 MB |
| mutants, bindtest | about 45 | under 650 MB |
| x-scan, 2S, four x | 97.6 | 251 MB |
| fixprec (240 coupling rows, fixed) | 109.3 | 340 MB |
| refusals (import only) | a few | small |
| fixed chain: cplc, cplb, cpl, cplcheck, selftest | about 223 | 648 MB |
| x-scan with the fix | 51.0 | 251 MB |
| xterm | 0.5 | 78 MB |
