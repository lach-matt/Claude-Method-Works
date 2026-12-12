# WP-Z: the weights of the current as functions of (u, v), carried through every computation that uses them

[R-WP-Z fixed copy, 2026-12-12. The original is `notes/reports/WP-Z.md` (md5 dfb354d9). Every change below is marked
[R-WP-Z …] and is a finding of `S/reader/reviews/R-WP-Z.md` (M1, m1–m5, n1–n4). No figure of the original was found
wrong; one printed figure it missed is added (m1), its inventory is completed (M1), and the store's command lines are
given in full (§7, item 1).]

Builder WP-Z, 2026-12-12, for the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of
Vacuum Spacetimes". The author's ruling of 2026-12-12 is that the text stands: def:tl5-hf-current (87:3753, "Let z and z̲
be smooth positive functions of (u, v)") and the formula for div 𝒵 in rem:tl5-hf-blocks (87:3868), which has no
b̂ ∂_x z̲ term. The evaluation's weights become functions of (u, v). This package carries that through every computation
that builds or reads the weights, re-establishes the rates, and measures what changes.

S is the session scratchpad. Everything this package wrote is in `S/wpz/` (Files), apart from this report. No repository
file was edited, added or committed, the text was not changed, and no note about the change was added anywhere in the
paper. `assemble.py` was not run. Nothing in `method/`, `drive/`, `extracted/` or `recovered/` was read. No other
agent's directory was written to, and no process this package did not start was signalled. The brief names branch
ccr-af9edcf6-9a60sz at c9f10a22; HEAD was 3e719ed1 when this report was written, the tree clean, and
`chapters/87-ten-l5.md` unchanged (md5 134adfed, the version every report below cites).

**Inputs read:**
- `chapters/87-ten-l5.md`: def:tl5-hf-current (3753), rem:tl5-hf-blocks (3866–3868), lem:tl5-seed (512–530);
- `notes/reviews/R-WP-CPL.md` (M4, the x-term in B_3_3) and `notes/reports/WP-CPL.md`;
- `notes/reports/G0b.md`, `WPE.md`, `WPE-K.md`, `WPF.md`, `WPP.md`, `WPH.md`, `W-DEC.md` and `W-L2.md`;
- code, read only: R-WP-CPL's fixed tree `S/rwpcpl/fixrun/code` (cpl.py 39db23ad, cplmod.py 2367c21d, bfloat.py
  d59245cf), G0's `S/g0` (final3.py f60e15cc, drive0.py 9377ef7e, lemmaF.py 84c6c775, final3_s1.json 4207c2a6,
  final3_s2.json 8435ce31), COMB27's evaluator `S/comb27/levelM_dz.py` (38c26247), WPE's dumps `S/wpe/ev/`, PORT-B
  (`S/portb`), WPF (`S/wpf`), W-DEC (`S/wdec`), W-L2 (`S/wl2`) and R-WPH's `S/rwph/code_fix`.

**Labels.**
- **PROVED**: an outward-rounded enclosure (TMK, Ball or BJet arithmetic) of the named quantity on the named cell, with
  its inputs named. The inputs are always the production background's jets as `cells3.cell_jets_tmk_shared` encloses them
  and final3's six parameters; anything else is named where it enters.
- **computed**: run here, exact or a direct consequence of a run (an identity of code, a difference of two runs).
- **FLOAT**: a reading of float data (the evaluator's dumps, bfloat's values, G0's LP), or a figure built on FLOAT
  inputs (every W below has FLOAT letters; every pin and margin is FLOAT). A FLOAT figure is never a bound.
- **estimated**: extrapolated from measurements.

Times are CPU-seconds on a shared machine.

## Summary

1. **Where the weights live.** There are two families of code, and before this package they used different weights.
   - **The float evaluation** already builds z and z̲ on the seed radius R_s(u, v) of lem:tl5-seed: G0's LP, which chose
     the six parameters (`S/g0/final3.py` lines 24 and 43), COMB27's evaluator (`levelM_dz.py` lines 103 and 265–268),
     and every copy of it that WPE, WPE-K, WPF, WPP, WPH, W-DEC and W-L2 ran. WPE's dumps hold z and z̲ equal to the seed
     weights to 8.9·10⁻¹⁶ relative in all four cases (FLOAT, computed).
   - **The proved code** built them on the approximant's R, which depends on x: WP-CPL's `cpl.py` (39db23ad lines
     560–567), its float check `bfloat.py` and `lfcmp.py`, and PORT-B's letter-free parts (`cs.py` 98, `cs3.py` 87,
     `portrun.py` 64, `entry_pi2.py` 203), with copies in WPF, R-WPF, W-DEC, R-W-DEC, W-L2, R-W-L2, R-PORT-B and
     RIG5W, and W-DEC's and W-L2's `wdzeta.py` (113, 201) and `wdingr.py` (30).
   - R-WP-CPL's statement that cpl.py's weights "are WPE's" is not borne out: they differ from the evaluator's by up to
     1.7 % in z and 5.9 % in z̲ at (1, D_A), 0.46 % and 1.6 % at (2, D_A), 8.3 % and 34 % at (1, D*), and 4.2 % and
     18 % at (2, D*) (FLOAT, computed at every dump node).
2. **The weights chosen are the text's own: z and z̲ on the seed radius R_s(u, v)** (§2). They are what G0's LP optimised
   and what every float evaluator uses; R_s is real-analytic and greater than 1 on [−10, u*] × [½, 3.5] because
   u* ≤ −1.1 (lem:tl5-seed (a), (b)); and a reviewed TMK enclosure of it exists (`prodbg.seed_tmk`, `seed_jets`), copied
   verbatim. No other candidate was needed.
3. **div 𝒵 now equals the remark's formula** (§3). With z, z̲ independent of x the covariant divergence of 𝒵 is the
   remark's formula identically. In the code:
   - FLOAT at R-WP-CPL's five points: the covariant divergence from the Christoffels minus the remark's formula is at
     most 3.7·10⁻¹⁶ relative (computed);
   - PROVED on cells of half-width 2⁻¹², 2⁻¹⁶ and 2⁻²⁰ about the same five points: cpl.py's own div 𝒵 (its C.cov trace)
     minus the remark's formula in BJet arithmetic contains 0, with half-width 6.5·10⁻¹⁴ to 2.2·10⁻¹¹;
   - negative control: with the old weights the difference is b ∂_x z̲ exactly. It reproduces R-WP-CPL's M4 sizes to
     every printed digit (B_3_3: −7.36·10⁻⁶ relative at 1A, −6.00·10⁻³ at 1S, 5.2·10⁻¹¹ at 2A, −2.76·10⁻⁸ at 2S), and
     the Ball difference excludes 0 at all five points, (2, D_A) included.
4. **The six parameters do not change, and no LP was re-run** (§4). Because G0's LP already used these weights, its
   level-0 objective L0 at final3's parameters, recomputed with the (u, v) weights, equals final3's stored L0 with a
   difference of exactly 0 in all four cases (FLOAT). The rates are G0's, unchanged.
5. **The effect, case by case** (§5):
   - **The rates and every float figure built on them do not change**: WPE's node λ_max (0.99878, 0.99540, 0.99635,
     0.99909), its R1, R1m and R1c costs, WPE-K's V0 and V0x, κ and κ′, the records and WPH's pins on them. Their inputs
     were already the (u, v) weights.
   - **𝔅, Ē_o and Ē_i (WP-CPL's enclosures) change**, and they now enclose the quantities the rates were fitted to. At
     WPE's dump nodes (2⁻¹⁶ cells) the new lower ends of Ē_o, Ē_i lie 1.3·10⁻⁵ to 6.5·10⁻⁵ below the evaluator's values
     in every case; the old ones lay *above* them by up to 51.5 % (1S, x = 0.995), 22.6 % (2S), 6.3 % (1A) and 1.7 %
     (2A), and the old B_3_3 exceeded the new by up to 51 %. So the old enclosures were not enclosures of the evaluator's
     quantities, by far more than WPE-K Lemma 8's 1 % budget at the x = ±1 edges. At WP-CPL's test cells (2⁻¹² about
     its precv centres) the change is −4.9 % in B_3_3 at 1S, −0.27 % at 1A, −0.12 % at 2S and −0.02 % at 2A.
   - **WPF's W** (PORT-B's proved letter-free parts, FLOAT letters; computed) moves by +3.5·10⁻¹³, +1.05·10⁻⁶,
     +3.0·10⁻⁹ and −5.8·10⁻¹¹ decades at (1, D_A), (2, D_A), (1, D*) and (2, D*). At six decimals only (2, D_A) moves,
     10.711045 → 10.711046 [R-WP-Z m1: and, in the same case, WPF's PORT-B-factor row 10.711066 → 10.711067 (WPF.md
     861; log₁₀ of the records' `entry_Pi1L2`, 10.711065792 → 10.711066841)]. The letter-free parts move by up to 0.28,
     0.41, 0.40 and 0.11 % on single query cells, but at W's cell the lead is 𝔨_rec, which moves by 8·10⁻¹³ to 2.4·10⁻⁶
     relative there, and C_S^h, which moves most, sits 0.16 to 0.48 decades below it.
   - **W-L2's lowest W and the joint run**: W-L2's final setting, re-run with the fixed files at the present pin's leaf
     and the rule row's on the evaluator's rates (PROVED in W-L2's sense, on its FLOAT inputs), moves the lowest W by
     +1.02·10⁻⁸ decades at both (11.402180706 and 11.402906106), the deep query by +1.19·10⁻⁷ and every refinement
     stage by at most +2.9·10⁻⁷, with the same covers, query cells and W cell. Rounded up at the sixth decimal, as W-L2
     uses them, both are unchanged: 11.402181 and 11.402907. The eight finals not re-run are estimated by the same
     shift; of the 22 W the joint run uses, two deep-stage figures at WPE's leaf round up by 10⁻⁶ and none of the others
     moves. The joint run then gives W-L2's pins, bindings and margins in all 33 entries, at the own split and swept:
     margin 1.1638 (0.8938 after R-PHI-C's allowance) at the present pin, 0.6838 (0.4138) at the rule row on the
     evaluator's rates and 0.4838 (0.2138) on WPE's depth-2 rates (FLOAT). No conclusion of W-L2 changes.
6. **Fixed files** (§6). `cpl.py` a0a5a88b with the new `seedr.py` b97e2e71 and `cplmod.py` 2d86d7dd (PIN re-filled);
   `bfloat.py` 82da6350; `lfcmp.py` 1047510a; PORT-B's `cs.py` acf00538, `cs3.py` e1770974, `portrun.py` 73617f07,
   `entry_pi2.py` 00cf51e5 with the new `wz.py` f5b96843; W-L2's `wdzeta.py` 46ee11bd and `wdingr.py` 5ad1b58c. Each
   differs from its original only at the weights. WP-CPL's selftest passes (32 of 32), cplcheck finds 0 problems on the
   store-like chain, R-WP-CPL's gramtest and coupling-precision checks reproduce its results exactly, and the fixed
   enclosures hold the fixed bfloat at every test point. W-L2's zeta1 and covq selftests pass on the fixed W-L2 tree
   with W-L2's own figures. This package's selftest passes 30 of 30 checks, 13 of them negative controls that fail as
   they must.
7. **What must be rerun** (§7): any `cplb` or `cpl` extra of WP-D's store made with cplmod 2367c21d. WPF's four runs
   and W-L2's two finals on the evaluator's rates were re-run here: WPF's text changes only in (2, D_A)'s sixth decimal,
   and W-L2's printed W and pins stand. W-L2's eight other finals need re-running only if their W is wanted computed
   rather than estimated. Nothing in WPE, WPE-K, WPP or WPH is rerun; when WPE's per-cell test R2 or WPE-K's Lemma 8 is
   run on WP-D's enclosures, those must be the fixed module's.

## 1. Inventory: every site that builds or reads the weights

### 1.1 Sites that build z, z̲ (and their derivatives)

| site (md5) | what it computes | radius the weights used | figures that depend on it |
|---|---|---|---|
| `S/g0/drive0.py` 8–13 `weights` (9377ef7e), called by `final3.py` 24, 43 (f60e15cc) | z_L, z̲_L at the nodes, ∂_v z, ∂_u z̲ from R_v/R, R_u/R | R_s (`S.seed`) | the six parameters of final3_s{1,2}.json (G0b) |
| `S/comb27/levelM_dz.py` 103, 265–268 (38c26247) and its family (levelM_* of COMB27, WPE, WPE-K, R-WPE, WPF, WPP, WPH, W-DEC, W-L2) | the same, then lemmaF.assemble | R_s | every record and dump: WPE's λ, R1/R1m/R1c, WPE-K's V0/V0x, WPF's stub W, WPP's validation, WPH's pins, W-L2's records |
| `S/rwpcpl/fixrun/code/cpl.py` 560–567 (39db23ad) | zj, zbj as BJets on the cell; Z = z ê₄ + z̲ ê₃; div 𝒵 = C.cov(Z) traced; E_o, E_i diagonals; B_3_3 | approximant's R (x-dependent) | WP-CPL's 𝔅, Ē_o, Ē_i enclosures (the store's `cplb`/`cpl` extras) |
| `S/rwpcpl/fixrun/code/bfloat.py` 89–94 (d59245cf) | the independent float of the same | approximant's R | WP-CPL's containment checks |
| `S/rwpcpl/fixrun/code/lfcmp.py` 13–14 (0867e43d) | lemmaF's 5 × 5 bound beside the exact 4 × 4 | approximant's R | a consistency diagnostic only |
| PORT-B `cs.py` 98 (d3caea63), `cs3.py` 87 (b7b5fe90), `portrun.py` 64 (fd285353), `entry_pi2.py` 203 (c598e160) | z, z̲ as TMKs on a cell, then k₀ = 1/(2Ω²(z̲ + κ′z)), κ′ = 1/100, which enters C_S (the 𝔲₀ rule) and k₂ʲ = max(k₀, k₂ᵖ) in the C₁ and 𝔨_rec face terms | approximant's R | PORT-B's proved letter-free parts: WPF's proved W (§4.1a–4.5), W-DEC's and W-L2's proved W, W-L2's joint run |
| copies of those four files, identical md5: `S/wpf/pb`, `S/rwpf/code/pb`, `S/rwpf/code_fix/pb`, `S/wdec/pb`, `S/rwdec/code/pb`, `S/rwdec/code_fix/pb`, `S/wl2/code/pb`, `S/rwl2/code/pb`, `S/rportb/code`; `S/rig5w` (cs.py, entry_pi2.py) | the same | approximant's R | the same |
| `wdzeta.py` 113, 201 and `wdingr.py` 30 (c6466004, 4b6eef2c) in `S/wdec`, `S/rwdec/code(_fix)`, `S/wl2/code`, `S/rwl2/code` | z, z̲ for W-DEC's ζ and the 𝔲₀ ingredients | approximant's R | W-DEC's and W-L2's proved W |
| copies of cpl.py 39db23ad in `S/cplrun/code` and `S/wpcpf/code` (another package's) | as cpl.py | approximant's R | whatever reads cpl's bulk from them; WP-CPF's notes say its ℱ does not depend on z, z̲ |
| [R-WP-Z M1] WP-CPL's original tree `S/wpcpl/code` and R-WP-CPL's copy of it `S/rwpcpl/orig/code` (cpl.py 6ed29f61 559–566, cplmod.py 9b03fb52, bfloat.py d59245cf, lfcmp.py 0867e43d); R-WP-CPL's `S/rwpcpl/code_fix` (cpl.py 39db23ad 560–567, cplmod.py 2367c21d); the copies of bfloat.py d59245cf and lfcmp.py 0867e43d beside cpl.py in `S/cplrun/code` and `S/wpcpf/code` | as cpl.py, bfloat.py, lfcmp.py | approximant's R | WP-CPL's own printed enclosure and precision figures (WP-CPL §4, made with 6ed29f61 and R-WP-CPL's 39db23ad); nothing downstream. None of these trees may serve as the store's D |

The sweep that found these: every `.py` under S (depth 5, below 2 MB) with a weight line of the form `lR = Rr.log()`,
`lR = S['R'].log()` or `lR = Rj.log()`, and every reader of `final3_s*.json`. In PORT-B the other files that mention
z, z̲ (tier2, order2, tier2g) mean the complex coordinate z = ρe^(iφ), not the weights. The cached tables PORT-B reads
(`sup_s*_S_o2.npz` of supbb.py, `ce0_cache.json`) hold no weight.

### 1.2 Sites that read z, z̲, Ē_o, Ē_i, div 𝒵 or the parameters

| reader | what it reads | which weights it saw |
|---|---|---|
| `S/g0/lemmaF.py` `assemble` | z, z̲, ∂_v z, ∂_u z̲; forms 𝔅 with divL, divLb (the remark's formula) and Ē from z, z̲ | whatever it is handed: R_s in every evaluator |
| WPE's R2 (`S/rwpe/code_fix/ratetest.py` a36621f0) and WPE-K's Lemma 8 (`S/wpek/wpd.py` 67b6a263) | 𝔐̄ (𝔅's entries) and Ē's lower ends per cell, from the stub; later from WP-D's enclosures | the stub's: R_s. WP-D's enclosures were to come from cpl.py, on the approximant's R |
| SLAB-G/WPP provider | 𝔣₀, 𝔣₁, 𝔣₂ (z̲ and c), as inputs not built (WPP §1.3); C_S^h, C_S^f from PORT-B | evaluator's inputs: R_s; PORT-B's constants: approximant |
| PORT-B's k₀ (above) | z, z̲ | approximant's R |
| WP-D's store (`wpd.py addq … cpl`) | cplmod's `cplb`/`cpl` extras | the module's: approximant's R before this package |
| WP-L4's two job kinds (`notes/reports/WP-L4.md`, committed after the brief) | Λ_4, Λ^R_4 (jets of ĝ) and 𝒢^Φ_(k) | none: its report says nothing it builds reads z, z̲ (the z_(q,α) inside 𝒢^Φ are 𝒢^Φ's own) |
| `cpl.case_par`, `bfloat.par_of`, `cs.py` 45, `levelM_dz.py` 108, 266 | the six parameters from final3_s{1,2}.json, keys '-2.00' (D_A) and '-1.10' (D*) | the same file everywhere (final3_s2.json holds seed 1's parameters) |

The order-2 cover (`o2cov_s1_A_base.npz`) and W-L2's selection and ζ files (`sel_ad_*.npz`, `zeta0_t1e-06.npz`,
`zeta1_ev_lJ.npz`) are choices of cells and forms. A proved bound is valid for any such choice, so they were kept; they
were chosen on the old weights and may no longer be the best choices (What is left, item 4).

## 2. The weights chosen, and why

z = exp(−e_i log R_s − l_v v + l_v/2 + k_i), z̲ = exp(−e_o log R_s − l_u u − 10 l_u + k_o), with R_s(u, v) the seed
radius: F(R_s) = e^(v−2u)(u+1)/(u−1), F(R) = e^(2R)(R−1)/(R+1) (eq:tl5-seed-radius). On the cell, ∂_vR_s = f(R_s)/2 and
∂_uR_s = −f(R_s)/f(u), f(r) = 1 − r⁻² (lem:tl5-seed (b); the u-derivative by implicit differentiation).

Why R_s and not another (u, v) function:
- **It is the text's.** lem:tl5-seed defines it on all of D_seed, and the production background is R = R_s +
  (v − ½)⁴P_R, so R_s is the background's radius with its correction removed.
- **It is what the parameters were optimised for.** G0's LP built the weights on R_s (final3.py 24, 43). Any other
  (u, v) function would need the LP re-run in all four cases.
- **It is what every float evaluator uses** (§1.1), so the rates, the records and the dumps stay as they are, and the
  enclosures now enclose the evaluator's quantities.
- **It is smooth and bounded away from 1 on D̄.** For u ≤ −1 the right side of eq:tl5-seed-radius is ≥ 0, so R_s ≥ 1,
  with R_s = 1 only at u = −1; u* ≤ −1.1 keeps it strictly above 1, and R_s is real-analytic there (lem:tl5-seed (b)).
- **A reviewed rigorous implementation exists.** `prodbg.py` (0cb8e30e, R-PHI-G's fixed module [R-WP-Z n1: the original
  named an R-PROD, which does not exist; R-PHI-G read `seed_tmk` and `seed_jets` in a55e57a0, whose lines 596–653 are
  byte-identical to 0cb8e30e's]) encloses R_s on a cell as a TMK by a Newton step with outward rounding (`seed_tmk`) and
  as BJets with its (u, v) derivatives (`seed_jets`). WP-Z copies its three functions verbatim (lines 596–650) into
  `seedr.py`; selftest C1 checks the copy byte for byte.

How it enters the code: - **cpl.py.** `side_quantities` takes `Rj = SR.seed_jets(Ut, Vt, uj, N)[0]` in place of the
approximant's `F['R']` (or `Fs['R']` on side B). Everything after it (z, z̲, Z, C.cov(Z), the diagonals) is unchanged.
The covariant divergence is kept as the code's route, so §3's check is a check of the code against the remark, not an
assumption. `WPZ_WEIGHTS=approx` restores the old line for the identity checks. - **bfloat.py.** `geometry` adds R_s and
its derivatives from `sources.seed`; `weights` builds z, z̲ on it; `divz` returns the remark's formula, the covariant
divergence and b ∂_x z̲ separately. - **PORT-B.** Each of the four weight lines becomes `lR = wz.logR(Rr, Ut, Vt)`,
which is `seedr.seed_tmk(Ut, Vt)[0].log()` (the cell's own u and v); `WPZ_WEIGHTS=approx` gives back `Rr.log()` bit for
bit (selftest C9). - **W-L2.** The same one-line change at the three sites of wdzeta.py and wdingr.py.

## 3. The div 𝒵 check

**Why it holds.** With √|g| = e^(2W)R³/2 in the code's coordinates (so log √|g| = log(Ω̂²R³) − log 2) and
𝒵 = z ∂_v + z̲ (∂_u + b ∂_x), b = (1 − x²)s,

  div 𝒵 = z ∂_v log(Ω̂²R³) + z̲ (∂_u log(Ω̂²R³) + ∂_x b + b ∂_x log(Ω̂²R³)) + ∂_v z + ∂_u z̲ + b ∂_x z̲.

The last term is the only difference from rem:tl5-hf-blocks, and it vanishes identically when z̲ does not depend on x.

**FLOAT, computed** (`chk/divz_float.py`, 0.6 CPU-s, 78 MB): bfloat's covariant divergence (∂_μZ^μ + Γ^μ_(μν)Z^ν from
g0's metric jets) against the remark's formula (lemmaF's divL, divLb), at R-WP-CPL's five points.

| case | point (t, σ, x) | new: cov − rem (relative) | old: cov − rem | old: b ∂_x z̲ | old: residual | old: B_3_3 x-term, relative (R-WP-CPL M4) |
|---|---|---|---|---|---|---|
| 1A | (−0.03, −0.27, −0.9) | 0 | +6.226·10⁻⁷ | +6.226·10⁻⁷ | 6.9·10⁻¹⁸ | +1.512·10⁻⁶ |
| 1A | (−0.300516, 0.232, −0.5) | −2.0·10⁻¹⁶ | −1.323·10⁻⁶ | −1.323·10⁻⁶ | −2.0·10⁻¹⁷ | −7.356·10⁻⁶ (M4: −7.4·10⁻⁶) |
| 1S | (0.744248, 0.417567, −0.5) | ≤ 3.7·10⁻¹⁶ | −1.120·10⁻² | −1.120·10⁻² | 2.6·10⁻¹⁶ | −5.997·10⁻³ (M4: −6.0·10⁻³) |
| 2A | (−0.819645, −0.248, −0.5) | ≤ 3.7·10⁻¹⁶ | +2.462·10⁻¹² | +2.462·10⁻¹² | 9.2·10⁻²⁰ | +5.218·10⁻¹¹ (M4: 5·10⁻¹¹) |
| 2S | (−0.661715, 0.621, −0.5) | ≤ 3.7·10⁻¹⁶ | −2.415·10⁻⁹ | −2.415·10⁻⁹ | 3.6·10⁻¹⁷ | −2.758·10⁻⁸ (M4: −2.8·10⁻⁸) |

**PROVED on the cells** (`chk/divz_ball.py`; k = 16: 11.4 CPU-s, 264 MB; k = 12 and 20: 23.2 CPU-s). On the cell of
half-width 2⁻ᵏ about each point, D := cpl.py's own div 𝒵 (the C.cov trace inside `side_quantities`, recorded through
`cpl.TRACE`) minus the remark's formula evaluated in BJet arithmetic on the same jets. Inputs: the background's jets
(`cpl.jets_rho`), final3's parameters, `seedr.seed_jets`.

| case, point | new weights: D (k = 12 / 16 / 20) | contains 0 | old weights: D at k = 16 | contains 0 | contains bfloat's b ∂_x z̲ |
|---|---|---|---|---|---|
| 1A (−0.03, −0.27, −0.9) | ±2.0·10⁻¹² / ±5.4·10⁻¹³ / ±5.4·10⁻¹³ | yes | [6.2233, 6.2296]·10⁻⁷ | no | yes |
| 1A (−0.300516, 0.232, −0.5) | ±9.6·10⁻¹³ / ±3.1·10⁻¹³ / ±3.1·10⁻¹³ | yes | [−1.3240, −1.3225]·10⁻⁶ | no | yes |
| 1S (0.744248, 0.417567, −0.5) | ±2.2·10⁻¹¹ / ±4.0·10⁻¹² / ±4.0·10⁻¹² | yes | [−1.1205, −1.1203]·10⁻² | no | yes |
| 2A (−0.819645, −0.248, −0.5) | ±3.2·10⁻¹³ / ±6.5·10⁻¹⁴ / ±6.5·10⁻¹⁴ | yes | [2.3763, 2.5476]·10⁻¹² | no | yes |
| 2S (−0.661715, 0.621, −0.5) | ±3.0·10⁻¹³ / ±1.0·10⁻¹³ / ±1.0·10⁻¹³ | yes | [−2.4158, −2.4140]·10⁻⁹ | no | yes |

At every point and depth cpl.py's div 𝒵 enclosure also contains bfloat's float covariant divergence. The new weights pass
and the old fail at every point and depth, (2, D_A) included, where the old difference is 2.5·10⁻¹² and its enclosure
lies clear of 0 even at k = 12 ([2.09, 2.83]·10⁻¹²). The half-widths of the new D stop shrinking below 2⁻¹⁶: they are
the rounding of two routes, not a cell effect.

A third route agrees (computed, `lfcmp.py` fixed): lemmaF's B_3_3 (the remark's formula) equals bfloat's exact 4 × 4
B_3_3 to all printed digits with the new weights (5.129138 at the 1S point, 0.556914 at the first 1A point). With the
old weights the exact value is 5.393990 against lemmaF's 5.426335, and 0.558597 against 0.558596, where lemmaF's bound
falls below the exact value by the x-term.

## 4. The parameters

The six parameters (k_i, k_o, e_i, e_o, l_v, l_u) of final3_s1.json (final3_s2.json holds the same):

| domain | k_i | k_o | e_i | e_o | l_v | l_u |
|---|---|---|---|---|---|---|
| D_A ('-2.00') | 0.0074323045 | −0.0166415895 | 0.6430209877 | 2.3192557527 | −0.0215534979 | 0.0361361883 |
| D* ('-1.10') | 0.0077088477 | −0.0153823302 | 0.5119395062 | 2.4503849709 | −0.0221065844 | 0.0349954475 |

G0's LP objective L0 = (A + B)/ln 10 + log₁₀ 2 (lemmaF.lp_rates over the ray rates at D0.TS, max over x, assembled with
full = False), recomputed at these parameters (`chk/l0.py`, 49.8 CPU-s, 812 MB; FLOAT):

| case | final3's stored L0 | (u, v) weights on R_s | difference | old weights, true divergence | old weights, remark only |
|---|---|---|---|---|---|
| (1, D_A) | 6.7157255130 | 6.7157255130 | 0 | 6.715678 (−4.7·10⁻⁵) | 6.715679 |
| (1, D*) | 12.6711752573 | 12.6711752573 | 0 | 12.638890 (−0.0323) | 12.639025 |
| (2, D_A) | 6.0192533459 | 6.0192533459 | 0 | 6.019379 (+1.3·10⁻⁴) | 6.019379 |
| (2, D*) | 10.9816978395 | 10.9816978395 | 0 | 10.976410 (−0.0053) | 10.976409 |

The (u, v) weights reproduce final3's L0 bit for bit in all four cases, so final3 evaluated its objective on exactly
the weights the ruling asks for, and its search (final3.py 42, `D0.optimise`, Nelder–Mead, 40 evaluations) ran on them
too [R-WP-Z n4: the reproduction shows the plumbing, not that the parameters are optimal], and the parameters and the
LP's rates stand as they are. No LP was re-run: the condition for a re-run (rates no longer admissible, or clearly
worse) cannot arise when the rates are the same rates. The old weights would have given a different L0 (up to 0.032
decades lower at (1, D*)); that is the measure of how far WP-CPL's enclosures had moved from the parameters' own
problem. Selftest C8 repeats this for seed 1, with k_o + 0.01 as the control.

## 5. The effect, case by case

### 5.1 WPE: node margins and the R1, R1m and R1c rates

All FLOAT, read from WPE. None changes: WPE's figures are made from the evaluator's dumps, whose weights are the (u, v)
weights to 8.9·10⁻¹⁶ (computed, `chk/chk_dump.py`, 0.6 CPU-s), and from rates that G0's unchanged parameters produced.

| | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| dump weights against the seed weights (max rel., z / z̲) | 2.2·10⁻¹⁶ / 4.4·10⁻¹⁶ | 2.2·10⁻¹⁶ / 4.4·10⁻¹⁶ | 3.3·10⁻¹⁶ / 8.9·10⁻¹⁶ | 3.3·10⁻¹⁶ / 7.8·10⁻¹⁶ |
| dump weights against the old weights (max rel., z / z̲) | 1.7 % / 5.9 % | 0.46 % / 1.6 % | 8.3 % / 34 % | 4.2 % / 18 % |
| R/R_s over the dump nodes | [0.974, 1.0000006] | [0.9929, 1.000025] | [0.844, 1.0023] | [0.920, 1.00011] |
| node λ_max, R1 (old = new) | 0.99878 | 0.99540 | 0.99635 | 0.99909 |
| node λ_max, the evaluator's rates read at τ (old = new) | 1.067 | 1.110 | 0.999 | 1.112 |
| R1m, 1 % margin, Φ cost over R1 (old = new) | +1.4 % | +1.6 % | +1.6 % | +2.0 % |
| R1c depth 2, Φ cost over R1 (old = new) | +6.5 % | +6.1 % | +7.9 % | +7.9 % |
| R1c depth 2, log₁₀ f against B0 (old = new) | −0.195 | −0.165 | +0.122 | −0.159 |

No conclusion of WPE changes. What changes is the step WPE left to WP-D: R2 on WP-D's enclosures. With the old module
those enclosures would have been of another 𝔅 and Ē than the one R1c and V0 were fitted to (§5.3).

### 5.2 WPE-K: κ and κ′

All FLOAT, read from WPE-K, and none changes, for the same reason: V0 and V0x and the κ scan (`kap.py`) run on the
stub of the evaluator's data.

| | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| V0's Φ against R1 (old = new) | −0.44 % | −0.90 % | −0.00 % | −0.66 % |
| V0 through the evaluator, f against B0 (old = new) | +0.057 | +0.033 | +0.747 | +0.319 |
| 1 % rate margin (V0x), cost (old = new) | 0.037 | 0.029 | 0.080 | 0.054 |
| Lemma 8: tightest δ (ε = 0) / ε (δ = 0) on V0x's cover (old = new) | 1.000 % / 0.990 % | 1.000 % / 0.990 % | 1.000 % / 0.990 % | 1.000 % / 0.990 % |

κ = κ′ = 1/100: rates built there lose their slack when κ = κ′ moves either way (node λ 1.004 at 1/400, 1.185 at 1/25,
R1c depth 2, (1, D_A)), and raising κ′ alone gives them more. Unchanged: neither κ nor κ′ enters the weights. κ′ does
enter PORT-B's k₀ = 1/(2Ω²(z̲ + κ′z)) as before, now with the (u, v) weights.

What changes is whether WP-D's enclosures can meet Lemma 8. Lemma 8 needs 𝔐̄_P ≤ 𝔐̄ + δ|𝔐̄| and Ē_P ≥ (1 − ε)Ē with δ,
ε of about 1 %, where 𝔐̄ and Ē are the stub's, built on R_s. The old module's Ē_o and B_3_3 at the x = ±1 edges were
those of a different quantity, off by 22–52 % at 1S and 2S (§5.3). With the new module the gap is a few 10⁻⁵ at 2⁻¹⁶,
inside the budget.

### 5.3 𝔅, Ē_o and Ē_i

**At WP-CPL's test cells** (`chk/bcont.py`, 55 CPU-s, 187 MB). Cells of half-width 2⁻ᵏ, k = 8, 10 and 12, about the
centres of R-WP-CPL's precv logs. PROVED: the fixed cpl.py's enclosures (the ten B entries, Eo_3, Ei_3, T_lo, sqcO3)
hold the fixed bfloat's values at the 27 points centre + 0.9·2⁻ᵏ{−1, 0, 1}³, in every case and at every depth. Run with
`WPZ_WEIGHTS=approx`, the old route holds the old bfloat as well, which is the regression check. Negative control: the
new enclosures miss the old floats at every case's k = 12 cell (B_3_3 in all four; also B_0_3 and B_1_3 at 1A and 1S,
B_0_3 at 2S). The change of the enclosure's end (new against old, computed):

| case, centre (t, σ, x), k = 12 | B_3_3 | Eo_3 (lower end) | Ei_3 (lower end) | B_0_3 | B_1_3 | B_0_0 |
|---|---|---|---|---|---|---|
| 1A (−0.300516, 0.232, −0.5) | −0.266 % | −0.194 % | −0.054 % | −0.032 % | −0.021 % | 0 |
| 1S (0.744248, 0.417567, −0.5) | −4.91 % | −4.40 % | −0.93 % | −0.117 % | −0.95 % | 0 |
| 2A (−0.819645, −0.248, −0.5) | −0.020 % | −0.0024 % | −0.00067 % | −0.0004 % | −0.0001 % | 0 |
| 2S (−0.661715, 0.621, −0.5) | −0.121 % | −0.120 % | −0.025 % | −0.020 % | −0.009 % | 0 |

The figures at k = 8 and 10 differ from these by at most 0.03 percentage points. B_0_0, B_0_1, B_0_2, B_1_1, B_1_2,
B_2_2, B_2_3 and T_lo do not involve the weights and are unchanged.

**At WPE's dump nodes** (`chk/enode.py`, 60 CPU-s, 172 MB). Per case the four nodes where the old and new z̲ differ
most and four at random, on cells of half-width 2⁻¹⁶. PROVED for the enclosures; the dump values are FLOAT.

| | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| smallest R/R_s among the nodes | 0.9741 | 0.9929 | 0.8441 | 0.9202 |
| new lower end of Eo_3 below the dump's value, relative | 4.2–6.2·10⁻⁵ | 4.3–6.0·10⁻⁵ | 2.3–6.1·10⁻⁵ | 4.5–6.5·10⁻⁵ |
| new lower end of Ei_3 below the dump's value, relative | 1.5–1.9·10⁻⁵ | 1.5–1.9·10⁻⁵ | 1.3–4.6·10⁻⁵ | 1.4–3.5·10⁻⁵ |
| new lower ends hold the evaluator at every node | yes (8/8) | yes (8/8) | yes (8/8) | yes (8/8) |
| old lower end of Eo_3 *above* the dump's value, at most | 6.3 % | 1.7 % | 51.5 % | 22.6 % |
| old lower end of Ei_3 above the dump's value, at most | 1.7 % | 0.46 % | 9.1 % | 4.3 % |
| nodes where an old lower end lies above the evaluator | 7 of 8 | 6 of 8 | 7 of 8 | 7 of 8 |
| B_3_3, new against old upper end, lowest | −4.06 % | −1.11 % | −33.8 % | −27.3 % |

The largest changes sit at x = ±0.995, where the approximant's R falls furthest below R_s. An old lower end above the
evaluator's value is not a lower end of the evaluator's quantity, and an old upper end of B_3_3 51 % above the new
(1/(1 − 0.338)) is far outside Lemma 8's 1 %. Under the old module, WP-D's cell proof would have been a proof about
other matrices than the ones the rates were fitted on; under the new one the two agree to the enclosures' own width.

**Ē_o and Ē_i between the nodes** follow z and z̲ themselves: Ē_o, Ē_i are 2Ω²z̲ and 2Ω²z (Eo_3, Ei_3 in cpl.py), so
the change is (R/R_s)^(e_o) − 1 in Eo_3 and (R/R_s)^(e_i) − 1 in Ei_3, at most the dump-node figures above (FLOAT).

### 5.4 W as WPF computes it

WPF's run with the proved letter-free parts (`wpfrun.py`, PORT-B's EntryPi3 over entry_pi2), re-run with the fixed pb in
`S/wpz/wpf` at WPF's settings (1,000 nodes; three query levels in D_A and six in D*, WPF's final figures). Computed; the
letters are FLOAT, so as in WPF neither column is a bound on the text's W. log₁₀ W, record normalisation, text factor:

| case | WPF (old weights) | WP-Z (new) | change (decades) | at six decimals | cover cells, old → new | query cells and at_W cell | lead at W (𝔨_rec / 𝔤₁C_S^h) | CPU-s, VmHWM |
|---|---|---|---|---|---|---|---|---|
| (1, D_A) | 11.928497971430 | 11.928497971431 | +3.5·10⁻¹³ | 11.928498 | 24,921 → 24,928 | the same 848; same cell | 0.645 / 0.355 | 170, 428 MB |
| (2, D_A) | 10.711044631232 | 10.711045680119 | +1.049·10⁻⁶ | 10.711045 → **10.711046** | 47,313 → 47,341 | the same 848; same cell | 0.830 / 0.170 | 326, 432 MB |
| (1, D*), 6 levels | 18.624868610516 | 18.624868613529 | +3.0·10⁻⁹ | 18.624869 | 16,206, same | the same; same cell | 0.585 / 0.415 | 140, 593 MB |
| (2, D*), 6 levels | 15.343142100658 | 15.343142100600 | −5.8·10⁻¹¹ | 15.343142 | 33,288, same | the same; same cell | 0.758 / 0.242 | 245, 618 MB |

PORT-B's factor (entry_Pi1L2) moves by the same amounts. Per query cell, the change of each letter-free part (new
against old, relative, same boxes; `chk/wpfcmp.py`):

| case | C_S^h (CSh3) and the cell entry, max | C_S^f (CSf3), max | C₁, max | 𝔨_rec, max | smallest change |
|---|---|---|---|---|---|
| (1, D_A) | +0.28 % (entry +0.28 %) | +0.014 % | +2.5·10⁻⁵ | +2.8·10⁻⁵ | ≥ 0 in every part |
| (2, D_A) | +0.41 % (entry +0.037 %) | +0.015 % | +1.6·10⁻⁵ | +1.6·10⁻⁵ | ≥ 0 in the parts shown (the old-form C_S^f: −3.3·10⁻⁸) |
| (1, D*) | +0.40 % (entry +0.40 %) | +0.085 % | +1.7·10⁻⁵ | +2.1·10⁻⁵ | ≥ 0 in every part |
| (2, D*) | +0.11 % (entry +0.069 %) | +0.025 % | +2.1·10⁻⁵ | +2.3·10⁻⁵ | −1.8·10⁻⁶ (C_S), −4.5·10⁻¹⁰ (𝔨_rec) |

Why so little reaches W: z̲ ∝ R^(−e_o) with e_o ≈ 2.3–2.5, and R ≤ R_s at most points, so the new z̲ is smaller, k₀ is
larger and C_S grows. But at the cell that carries W the lead is 𝔨_rec, and 𝔤₁C_S^h sits below it by 0.157, 0.420, 0.272
and 0.480 decades in the four cases. 𝔨_rec holds C_S^h only with a small coefficient (W-L2 §2.4 puts that part at most
0.4 % of 𝔨_rec), so at W's cell C_S^h moves by +3.6·10⁻⁹, +0.37 %, +0.024 % and −1.1·10⁻⁶ while 𝔨_rec moves by
+8.1·10⁻¹³, +2.4·10⁻⁶, +6.9·10⁻⁹ and −1.3·10⁻¹⁰ (computed, from the runs' at_W records). The largest changes of C_S^h
are at x near −1 (1A: t ∈ [−0.63, −0.51], σ ∈ [0.75, 1], x ∈ [−1, −0.75]), far from W's cell. In (2, D*) R exceeds R_s
slightly at some points (R/R_s up to 1.00011), and there the letter-free parts fall by up to 1.8·10⁻⁶.

**No conclusion of WPF changes.** Its "proved minus stub" and "proved minus record" columns move by the same amounts,
at most 1.05·10⁻⁶ decades. WPF's other comparison, each query cell's proved value over the evaluator at the nodes inside
it (645, 663, 3,402 and 3,402 cells), stays below 1 at every cell in every case, with largest ratios 0.237, 0.521,
0.352 and 0.355 as before; its minimum, median and maximum move by at most 0.13 % (the median of the C_P0 ratio at
(1, D*)). The runs here also made a 1,000-node stage, but WPF's final outputs carry no node record to set beside it.

### 5.5 W as W-L2 computes it, and the joint run

**The finals re-run.** W-L2's final setting (W-L2 §4.3: levers (a) and (d), W-DEC's ζ₁, five rounds of refinement,
the deep query, then `covq` at the deep setting) was re-run in `S/wpz/wl2/code` with the fixed PORT-B files,
`wdzeta.py` and `wdingr.py`, on the evaluator's rates at two leaves: the present pin's (`wpf_own`) and the rule row's
(`rc7cr_own`, the row with the smallest margin). The cover file, the selection files and the ζ files are W-L2's (§1.2).
The build was redone with the fixed files (186 CPU-s) and reused for the second leaf. Each W is PROVED in W-L2's sense:
an outward-rounded supremum of the proved letter-free parts over the cover, with the letters, couplings and rates the
FLOAT inputs W-L2 §7 names. log₁₀ W in the record's normalisation (`chk/wl2cmp.py`):

| stage | present pin's leaf: W-L2 | WP-Z | change (decades) | rule row's leaf: W-L2 | WP-Z | change (decades) |
|---|---|---|---|---|---|---|
| first query | 11.435774124 | 11.435774246 | +1.22·10⁻⁷ | 11.436498960 | 11.436499082 | +1.22·10⁻⁷ |
| REF 1 | 11.441876184 | 11.441876293 | +1.09·10⁻⁷ | 11.442604275 | 11.442604384 | +1.09·10⁻⁷ |
| REF 2 | 11.431354214 | 11.431354324 | +1.10·10⁻⁷ | 11.432070554 | 11.432070665 | +1.10·10⁻⁷ |
| REF 3 | 11.418454913 | 11.418455028 | +1.15·10⁻⁷ | 11.419183425 | 11.419183540 | +1.15·10⁻⁷ |
| REF 4 | 11.412203695 | 11.412203941 | +2.46·10⁻⁷ | 11.412928208 | 11.412928454 | +2.46·10⁻⁷ |
| REF 5 | 11.411552171 | 11.411552463 | +2.91·10⁻⁷ | 11.412276363 | 11.412276654 | +2.91·10⁻⁷ |
| deep query (4,600 cells) | 11.406814498 | 11.406814617 | +1.19·10⁻⁷ | 11.407537533 | 11.407537652 | +1.19·10⁻⁷ |
| `covq` = lowest W (4,554 cells) | 11.402180695 | 11.402180706 | **+1.02·10⁻⁸** | 11.402906096 | 11.402906106 | **+1.02·10⁻⁸** |
| rounded up at the sixth decimal | 11.402181 | 11.402181 | none | 11.402907 | 11.402907 | none |
| CPU-s, VmHWM | 843 | 1,226 | | 834 | 1,032 | |

At every stage of both runs the cover (24,950 to 28,923 cells at the present pin's leaf, to 28,933 at the rule row's),
the query cells and the cell that carries W are W-L2's, and the 21 `covq` levels have W-L2's cell counts, each level's W
within 4.2·10⁻⁷ decades of W-L2's. The two leaves move by the same amounts to three digits at every stage. At W's cell
of the present pin's leaf the lead is still 𝔨_rec, 0.00164352 in the record's normalisation (+2.4·10⁻⁸ relative), over
𝔤₁C_S^h, which moves from 0.00127895 to 0.00128037 (+0.11 %, with C_S^f) and now sits 0.1084 decades below 𝔨_rec instead
of 0.1089; C₁ and C₁^Γ do not move. At the rule row's leaf the same holds: 𝔨_rec 0.00164487 (+2.4·10⁻⁸), 𝔤₁C_S^h
0.00128037 (+0.11 %), 0.1088 decades apart instead of 0.1093. The mechanism is §5.4's: C_S^h is the letter-free part the
weights move most, and it does not carry W.

**The other eight finals** (WPE's leaf on the evaluator's rates, and every final on WPE's depth-2 rates, on V0 and on
V0x) were not re-run; each costs 610 to 850 CPU-s and, at this machine's load, about 90 minutes. They are **estimated**
as W-L2's W plus the change measured at the same leaf on the evaluator's rates, and at WPE's leaf, which was not run on
any rates, plus the larger of the two measured changes. The ground is W-L2 §4.3's: the rates enter W only through the
weight e^(φ/2), which the (u, v) weights do not touch, and at a given leaf the entry at W is the same on every rate set.

**The joint run** (`h/jointH.py`, W-L2's copy of R-WPH's H, unchanged; spec made by `h/mkspec.py`, compared by
`h/jcmp.py`). Every W rounded up at the sixth decimal, as W-L2 does; all pins and margins FLOAT, as in W-L2.

| leaf, rates (record row) | W used (how) | W-L2's W | pins (ρ_t, f), binding | margin; with allowance | against W-L2 |
|---|---|---|---|---|---|
| present pin, evaluator's (XSC) | 11.402181 (computed) | 11.402181 | (−20.57, −20.72), s_* | 1.1638; 0.8938 | identical |
| present pin, evaluator's (WB0x, 𝔵 0.2) | 11.402181 (computed) | 11.402181 | (−20.57, −20.72), s_* | 1.1638; 0.8938 | identical |
| present pin, WPE's depth-2 (WR1x, 𝔵 0.2) | 11.578594 (estimated) | 11.578594 | (−20.74, −20.89), s_* | 0.9938; 0.7238 | identical |
| present pin, V0 (WV0) | 11.293680 (estimated) | 11.293680 | (−20.46, −20.61), s_* | 1.2738; 1.0038 | identical |
| present pin, V0x (WV0x) | 11.334442 (estimated) | 11.334442 | (−20.50, −20.65), s_* | 1.2338; 0.9638 | identical |
| rule row, evaluator's (RC7cr) | 11.402907 (computed) | 11.402907 | (−21.05, −21.31), s_* | **0.6838; 0.4138** | identical |
| rule row, WPE's depth-2 (RW1) | 11.581451 (estimated) | 11.581451 | (−21.25, −21.41), s_* | **0.4838; 0.2138** | identical |
| WPE's leaf, evaluator's (WB0x, 𝔵 0.25) | 11.405019 (estimated) | 11.405019 | (−20.60, −20.62), s_* | 1.1338; 0.8638 | identical |
| WPE's leaf, WPE's depth-2 (R1c2p) | 11.581431 (estimated) | 11.581431 | (−20.78, −20.81), closing | 0.9538; 0.6838 | identical |
| WPE's leaf, V0 (WV0, 𝔵 0.25) | 11.296518 (estimated) | 11.296518 | (−20.53, −20.56), closing | 1.2038; 0.9338 | identical |
| WPE's leaf, V0x (WV0x, 𝔵 0.25) | 11.337279 (estimated) | 11.337279 | (−20.57, −20.60), closing | 1.1638; 0.8938 | identical |

Every `covq`-stage W rounds up to W-L2's value, so in these eleven rows H's inputs are W-L2's bit for bit, and the run
repeats W-L2's outputs exactly (own split and swept; admissible, A1 at the targets, F1 as in W-L2). Of W-L2's eleven
deep-stage rows, two estimated W round up by 10⁻⁶ (WPE's leaf on the evaluator's rates, 11.409636 → 11.409637, and on
V0, 11.301135 → 11.301136). The first lowers ϱ and f by 1.0·10⁻⁶ decades; the second is bound by the closing ε and does
not move. No pin, binding or printed margin changes. The eleven rows with the record's own W repeat W-L2's exactly,
which checks that H and the records are as W-L2 ran them. The largest change anywhere in the joint run is 1.0·10⁻⁶
decades, in W, ϱ and f. How far that is from moving anything: in the rows bound by s_*, ϱ and f fall one for one with
log W, and the nearest pin lies 0.0016 decades above its rounding step (V0x at the present pin's leaf, deep stage;
0.0020 for the rule row on the evaluator's rates, `covq` stage), so W would have to rise more than a thousand times
the largest change measured here before a pin, and with it a margin, moved. The rows bound by the closing ε do not
depend on W at all (computed from `h/out_wpz.json`).

### 5.6 WPP and WPH

- **WPP** computes no W and no pin. Its P1–P4 forms, 𝔞 and 𝔟 are validated on the evaluator's FLOAT inputs, which do
  not change. In a proved run its provider takes C_S^h, C_S^f, C₁ and 𝔨_rec from PORT-B and WPF; those move per cell by
  the amounts of §5.4 (up to 0.41 % in C_S^h, 2.8·10⁻⁵ in 𝔨_rec). WPP's code needs no change. The rate factors 𝔣₀, 𝔣₁,
  𝔣₂, which read z̲ (WPP §1.3), are not built anywhere yet; when they are, they must use the (u, v) z̲.
- **WPH** pins on the records, whose W (lsupW) is the evaluator's and does not change. Its pins and margins stand.
  R-WPH's H with a proved W in place of the record's is W-L2's joint run (§5.5).

## 6. Fixed files

All in `S/wpz`. Each differs from its original at the weights only (selftest C9 checks this for the ten PORT-B and
W-L2 files: every removed line is the `lR = …` line and every added line calls `wz.logR`). Originals are read only and
untouched. [R-WP-Z m3: C9 does not read logR's arguments: an added line `logR(Rr, Vt, Ut)`, or one that brings
`Rr.log()` back on the same line, passes it. R-WP-Z read the ten diffs: every added line is
`lR = __import__('wz').logR(Rr, Ut, Vt)` or `…logR(S['R'], Ut, Vt)`, with Ut, Vt the cell's own u and v (every caller
passes `F, Xt, Ut, Vt` from `cell_jets_tmk_shared`).] [R-WP-Z m4: no check of this package runs cpl.py's side B (C2's
third point uses side B for seed_jets only). R-WP-Z ran it (`S/rwpz/mine/sideb.py`, 41.8 CPU-s, 264 MB): at k = 12
about the four precv centres moved to x = +0.5, and at x = 0.995 for 1S and 2S, the side-B enclosures (the ten B
entries, Eo_3, Ei_3, Eo_0, Ei_1, sqcO3, T_lo) hold the fixed bfloat at all 27 points, and cpl's side-B div 𝒵 holds
bfloat's remark value.]

| file | md5 | original (md5) | change |
|---|---|---|---|
| `run/code/cpl.py` | a0a5a88b3734ddcf7d2efe3b4babdece | R-WP-CPL's `fixrun/code/cpl.py` (39db23ad) | the weights on `seedr.seed_jets`; `WPZ_WEIGHTS=approx` restores the old; `cpl.TRACE` records div 𝒵 for the check |
| `run/code/seedr.py` | b97e2e716d1c553def8415204f4e8b90 | new: prodbg.py (0cb8e30e) lines 596–650 verbatim, with imports | R_s as TMK and BJets |
| `run/code/cplmod.py` | 2d86d7ddae457d524ffc2a8708bc6b09 | 2367c21d | PIN re-filled: cpl.py a0a5a88b, seedr.py b97e2e71 added; 21 files |
| `run/code/pin.py` | 2cc2291977dc23040639ce48fead74ba | 83ac8729 | keeps the PIN's keys and adds seedr.py, the final3 files and eng/*.py |
| `run/code/bfloat.py` | 82da6350792d186b0bdb6ac3ee8792a4 | d59245cf | R_s from `sources.seed`; `weights`, `divz`; the x-term only with the old weights |
| `run/code/lfcmp.py` | 1047510a9f4838f8b8f2a50d462bfcc1 | 0867e43d | R_s for the weights |
| `wpf/pb/cs.py` (and `wl2/code/pb/`) | acf00538f8f919b5d075183a81cf56cf | d3caea63 | line 98 |
| `wpf/pb/cs3.py` (and `wl2/code/pb/`) | e1770974a2b8bda4f170f8e951e187f9 | b7b5fe90 | line 87 |
| `wpf/pb/portrun.py` (and `wl2/code/pb/`) | 73617f076ad5cd0e4599156585d915a5 | fd285353 | line 64 |
| `wpf/pb/entry_pi2.py` (and `wl2/code/pb/`) | 00cf51e51fca596e41db6b491f2a2199 | c598e160 | line 203 |
| `wpf/pb/wz.py` (and `wl2/code/pb/`) | f5b968430cd8e63cac22ef3a6181a331 | new | `logR(Rr, Ut, Vt)`: log R_s over the cell, or `Rr.log()` with `WPZ_WEIGHTS=approx` |
| `wpf/pb/seedr.py` (and `wl2/code/pb/`) | b97e2e716d1c553def8415204f4e8b90 | new | as above |
| `wl2/code/wdzeta.py` | 46ee11bdb15b7a6ea37371b4cb8970f8 | c6466004 | lines 113 and 201 |
| `wl2/code/wdingr.py` | 5ad1b58c73afcc96adf9b2bcbf8afbba | 4b6eef2c | line 30 |

**Checks on the fixed module** (WP-CPL's own and R-WP-CPL's): - **WP-CPL's chain** (`fixchain.sh`; R-WP-CPL's, paths
moved): addq `cplc` couplings, `cplb` bulk and `cpl` both on a fresh copy of R-WP-CPL's s1x fixture under the store-like
wpd.py (101.7, 7.2 and 106.9 CPU-s; VmHWM 648 MB); cplcheck with the new cplmod md5: 0 problems, three times. -
**WP-CPL's selftest** (`selftest.py` on the fixed tree): 32 PASS, 0 FAIL (34.9 CPU-s, 306 MB), among them "containment:
26 bulk/weight/scalar enclosures hold the independent float at 9 points". - **R-WP-CPL's gramtest**
(`chk/gramtest_wpz.py`, 2.3 CPU-s): gram_top holds at a = 0.5, 0.2, 0.05 and 0.01, and falls below the sampled maximum
in 0 of 600 random trials. - **R-WP-CPL's coupling precision** (`chk/fixprec_wpz.py`, 121 CPU-s, 340 MB): all 240
coupling rows contain; the smallest margin is 7.035·10⁻⁵ at ('1S', 12, 'H_0'), identical to R-WP-CPL's. The couplings do
not involve the weights. - **𝔅's enclosures against bfloat at the test cells**: §5.3 (all hold).

**WP-Z's selftest** (`wpz_selftest.py`, md5 e77278f0fb3b0ccb740396cc8115e683; 28.7 CPU-s, 828 MB; 30 PASS of 30):

| check | claim | negative control (must fail, and does) |
|---|---|---|
| C1 | seedr.py's functions are prodbg.py 596–650 verbatim | a one-character change is caught |
| C2 | seed_jets encloses sources.seed's R, R_u, R_v on 2⁻²⁰ cells at 3 points; its ∂_xR is exactly 0 | the seed enclosure does not hold the approximant's R at the 1S node of largest change (R/R_s = 0.844); the approximant's jet has ∂_xR ≠ 0 [R-WP-Z n2: on the third cell, (0.5, 0.9, 0.3), not the 1S node's. n3: C2 catches a 10⁻⁵ relative error in R_u or R_v and not a 10⁻⁹ one (the cell's own variation); C5 cannot see a seed_jets error, since both its routes use seed_jets] |
| C3 | WPE's 1S dump z̲ = the seed z̲ at all 26,640 nodes (8.9·10⁻¹⁶) | the approximant's z̲ misses the dump by 34 % |
| C4 | FLOAT covariant div 𝒵 = remark's formula, 3 points, 10⁻¹⁴ | old weights: the difference is b ∂_x z̲ ≠ 0 |
| C5 | PROVED: cpl.py's div 𝒵 − remark contains 0 (1S, 2⁻¹⁶): [−3.96, 3.96]·10⁻¹² | old weights: [−1.1205, −1.1203]·10⁻², excludes 0 |
| C6 | the fixed bulk enclosures hold the fixed bfloat at 27 points (1S, 2⁻¹²) | they miss the old floats (3 of 12 entries) |
| C7 | new lower ends of Eo_3, Ei_3 ≤ WPE's dump at the 1S node of largest change, within 10⁻⁴ | the old lower end of Eo_3 lies 51.5 % above the dump |
| C8 | L0 at final3_s1's parameters with the (u, v) weights = final3's stored L0 exactly (D_A, D*) | k_o + 0.01 gives another L0 |
| C9 | the ten fixed PORT-B and W-L2 files differ only in the log R line; wz.logR('approx') is Rr.log() bit for bit; wz.logR('seed') encloses log R_s | the old log R does not enclose log R_s there |
| C10 | cplmod's PIN holds all 21 files | a PIN naming the old cpl.py md5 does not hold |
| C11 | the re-run records: WPF's four cases keep their W cell and query-level cell counts, W-L2's two finals their covers, W cell and `covq` cells; W moves by at most 1.1·10⁻⁶ (WPF) and 3·10⁻⁷ (W-L2, every stage) | the same comparison against another case's record fails (WPF 2A against 1A, W-L2's rule row against the present pin) [R-WP-Z n3: a gross control; R-WP-Z's perturbations, W + 2·10⁻⁶, one query level with one more cell, the W cell moved by one width, each fail it as they should] |
| C12 | every W of the joint run's spec is the rounded-up W of its source; the output has W-L2's pins, bindings, A1, F1 and printed margins in all 33 entries; H re-run on the rule row reproduces (−21.05, −21.31), margin 0.6838 | the rule row with W + 0.002 decades: pin_ρ_t falls to −21.06 |

## 7. What each downstream package must rerun

1. **WP-D (the store).** Any `cplb` or `cpl` extra made with cplmod 2367c21d (or 9b03fb52) holds the old weights and
   must be redone with the fixed module. Use R-WP-CPL's recipe (WP-CPL §5) with D a copy of `S/wpz/run/code` and the new
   md5 in cplcheck:
   `D=<a copy of S/wpz/run/code>  # cplmod.py 2d86d7ddae457d524ffc2a8708bc6b09, cpl.py a0a5a88b, seedr.py b97e2e71`;
   `python3 $D/cplcheck.py $R cpl 2d86d7ddae457d524ffc2a8708bc6b09`. A `cplc` (couplings only) extra is value-identical
   (fixprec, above), but its record names the old module md5. [R-WP-Z m5, measured on a fresh s1x copy: beside a new
   `cplb`, an old `cplc` fails `cplcheck … cplc 2d86d7dd…` (one problem: the registered md5) and passes only with the
   old md5 or with no md5 at all (cplcheck checks the md5 only when it is given); `wpd.py addq … cplc` with the new
   module is refused ("extra cplc was written by a module of md5 2367c21d…"), config.json unchanged; `wpd.py verify`
   does not read module md5s. So a store holding an old extra must have that extra removed (its config entry and
   sidecars) or the new module added under another name, and cplcheck must always be given the md5.] Redoing it costs
   about 100 CPU-s per s1x-sized store. On the long run's store the module's pass has not
   been made (STATUS, 07:46 UTC); when it is, at the time R-WP-CPL set (refinement done, workers stopped, before
   `finish`, one pass at a time), it must be the fixed module, and wherever the module's md5 is named (cplcheck's
   argument, the run's configuration) it becomes 2d86d7ddae457d524ffc2a8708bc6b09. `S/cplrun/code` and `S/wpcpf/code`
   hold the old cpl.py 39db23ad; WP-CPF's notes say its ℱ does not depend on z, z̲. [R-WP-Z: checked: cpf.py uses
   cpl.py's helpers (EB, PF, tein, gram_top, bulk_weights, word_plan, LETTER, to_frame), which are byte-identical in
   39db23ad and a0a5a88b, and never `side_quantities`; its z is D Z of the Killing fields.]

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
   `S/wpz/run/code`, CPLMD5 = 2d86d7ddae457d524ffc2a8708bc6b09.
2. **WPE and WPE-K.** Nothing to rerun. When R2 and Lemma 8 are run on WP-D's enclosures, they must be the fixed
   module's.
3. **PORT-B and every copy of its four files** (the list in §1.1). Replace them with the fixed copies (or apply the
   one-line change with `wz.py` and `seedr.py`). Any PORT-B output that went into a proved W must be recomputed, which
   WPF, W-DEC and W-L2 do by running.
4. **WPF.** Its proved W changes by at most 1.05·10⁻⁶ decades (§5.4), already rerun here. If WPF's text is kept, the
   printed changes are at (2, D_A): 10.711045 → 10.711046 (WPF.md 860, 1315), and [R-WP-Z m1] the PORT-B-factor row
   10.711066 → 10.711067 (WPF.md 861); the differences +0.7977 and +0.8647 do not change at four decimals. WPF's
   interim 4-level (1, D*) figures (WPF.md 1032–1033), 18.701343 and 18.701418, were not rerun here; R-WP-Z reran
   them (three query levels, as WPF's `out/q3_*`): +3.17·10⁻⁹ each, unchanged at six decimals, cover and query cells
   the same. The outputs are in `S/wpz/wpf/out/wpfrun_s{1,2}_{A,S}.json`.
5. **W-DEC.** Its proved W (lowest 11.591370) was made with the old pb, wdzeta.py and wdingr.py. W-L2 supersedes it at
   both leaves; if W-DEC's figures are to stand on their own they must be rerun with the fixed files. Not run here; the
   size is estimated by W-L2's (§5.5).
6. **W-L2.** Its finals on the evaluator's rates at the present pin's leaf and the rule row's were re-run
   here with the fixed files (§5.5; `S/wpz/wl2/code/out/wdv_ad_wpf.json` and `wdv_ad_rc7cr.json`). Every W that W-L2
   prints at six decimals stands, and so does its joint-run table. The other eight finals are estimated. To make them
   computed, run `wdrun2.py out/var1_<tag>.json` for ad_wpe, ad_wpf_c2p, ad_rw1_c2p, ad_wpe_c2p, ad_wpf_V0, ad_wpe_V0,
   ad_wpf_V0x and ad_wpe_V0x in a copy of `S/wpz/wl2/code`, with W-L2's variant and selection files from
   `S/wl2/code/out` and the rate files they name (about 5,400 CPU-s at W-L2's costs, plus about 190 for the build),
   then `h/mkspec.py` and `h/jointH.py`. W-L2's own tree (`S/wl2/code`) and R-W-L2's (`S/rwl2/code`) still hold the old
   files. W-L2's zeta1 and covq selftests pass on the fixed tree with W-L2's own figures: 0 of 1,800 and 0 of 40
   violations, controls 1,682, 1,759 and 12 (`wdself4.py zeta1 covq`, 59.9 CPU-s).
7. **WPH.** Nothing on the records. A re-pin with proved W is W-L2's joint run.
8. **WPP.** Nothing now. A proved run must take its C_S, C₁ and 𝔨_rec from the fixed PORT-B, and 𝔣₀, 𝔣₁, 𝔣₂ when built
   must use the (u, v) z̲.
9. **R-WP-CPL** [R-WP-Z m2: the original said "WP-CPL's report"] says the weights are WPE's (R-WP-CPL.md 143, M4 "Wider
   effect", and STATUS.md 301–302, which STATUS 338 already corrects), and WP-CPL's report, in R-WP-CPL's
   restatement, says "the evaluator's weights depend on x through R" (WP-CPL.md 187, 548; R-WP-CPL.md 128–129). Of
   the module R-WP-CPL reviewed, the x-dependent weights were cpl.py's, not the evaluator's, and not WPE's (§1); with
   the fixed module the weights are WPE's. A correction recorded beside R-WP-CPL, not a rerun. WP-CPL's §4 precision
   figures for the entries that carry the weights (B_0_3, B_1_3, B_3_3, Ē) describe the old module; the binding ones
   (B_0_2, B_1_2, B_2_2, B_2_3) do not involve the weights.

## 8. Costs

Every job ran one at a time through `job.sh` (nice 19, one thread, started only with more than 4,000 MB available, an
explicit timeout under 100 minutes), with CPU and VmHWM from `run/vm.py` (the runs' own VmHWM figures in §5.4 are 10 to
15 MB lower). Peak VmHWM 915 MB (W-L2's final at the present pin's leaf). Disk: about 250 MB at most, while W-L2's build
cache (229 MB) existed; 26 MB after it was deleted. The two W-L2 finals took 89 and 90 minutes of wall time each on a
machine loaded at about 7 on 4 cores.

| item | CPU-s | VmHWM |
|---|---|---|
| dump check, float div 𝒵 (`chk_dump`, `divz_float`) | 1.2 | 78 MB |
| Ball div 𝒵 at k = 12, 16, 20 (`divz_ball`; one failed start, 2.1) | 36.7 | 264 MB |
| WP-CPL's chain: addq `cplc`, `cplb`, `cpl` (cplcheck three times, under a second each, not timed) | 216.5 | 648 MB |
| WP-CPL's selftest | 34.9 | 306 MB |
| 𝔅 against bfloat at the test cells (`bcont`), at WPE's nodes (`enode`) | 115.2 | 187 MB |
| L0 at final3's parameters (`l0`) | 49.8 | 812 MB |
| R-WP-CPL's gramtest and coupling precision | 123.3 | 340 MB |
| lfcmp, two runs | 1.0 | 80 MB |
| WP-Z's selftest: two passing runs (28.6, 28.7) and two that failed before a fix (C2's ∂_x test, 27.0; a field name in C11, 28.6) | 112.9 | 835 MB |
| WPF's runs, four cases | 880.8 | 633 MB |
| W-L2's final at the present pin's leaf (build included) | 1,226.4 | 915 MB |
| W-L2's final at the rule row's leaf | 1,032.4 | 898 MB |
| W-L2's selftests zeta1 and covq on the fixed tree | 59.9 | 558 MB |
| the joint run | 2.7 | 18 MB |
| **total** | **3,893.7** | |

## What is left

1. **WP-D's store.** The fixed module was run on a fresh copy of R-WP-CPL's s1x fixture only. Any `cplb` or `cpl`
   extra in WP-D's own store must be redone by WP-D (§7, item 1); this package does not write in another agent's
   directory.
2. **W-DEC** was not rerun with the fixed files. W-L2 supersedes its W at both leaves, and W-L2's change (§5.5) is the
   estimate of W-DEC's.
3. **W-L2's other eight finals** (WPE's leaf on the evaluator's rates, and every final on WPE's depth-2 rates, V0 and
   V0x) are estimated from the two that were re-run, not computed. Each is a run of 610 to 850 CPU-s with the fixed
   files (§7, item 6); the build cache must be rebuilt first (about 190 CPU-s, 229 MB).
4. **Choices made on the old weights were kept**: the order-2 cover, W-L2's selection and ζ files, WPF's and W-L2's
   (t, 𝔲₀). A proved bound holds for any such choice, so the figures above are valid as they stand; whether a choice
   made on the new weights would lower W was not measured. W-L2 §2.4's bound limits what (t, 𝔲₀) can give on the same
   cover to 0.00166 decades.
5. **𝔣₀, 𝔣₁, 𝔣₂** (WPP §1.3) are built nowhere yet. They read z̲ and must use the (u, v) z̲ when they are built.
6. **W-L2 ran (1, D_A) only**; its (2, D_A) was not started (W-L2's What is left, item 1). WPF's (2, D_A) W moved most
   of the four cases (+1.05·10⁻⁶); a W-L2 run there must use the fixed files.
7. **WPE's R2 and WPE-K's Lemma 8 on proved enclosures** remain WP-D's step. §5.3 shows the fixed module's Ē lower ends
   below the evaluator's by a few 10⁻⁵ at 2⁻¹⁶ cells at 32 nodes; Lemma 8 over every cell of a cover was not run.
8. **Everything FLOAT stays FLOAT**: the rates, the letters, the couplings, the records' f and ϱ, and so every W, pin and
   margin above is a figure on FLOAT inputs, as in WPF and W-L2.

## Files

All under `S/wpz/` (26 MB). This report is `S/reader/reports/WP-Z.md`, identical to `S/wpz/WP-Z.md`. The fixed
modules and their md5s are in §6. The trees they sit in are copies, the rest of each unchanged:
- `run/code`: R-WP-CPL's `fixrun/code` with the fixed cpl.py, cplmod.py, pin.py, bfloat.py and lfcmp.py and the new
  seedr.py; `run/ref` is R-WP-CPL's reference tree, unchanged; `run/pilot/s1x` is the fresh copy of R-WP-CPL's s1x
  fixture the chain wrote to; `addq/wpdlike` is R-WP-CPL's store-like wpd.py;
- `wpf`: WPF's tree with `pb/` fixed (cs.py, cs3.py, portrun.py, entry_pi2.py, wz.py, seedr.py);
- `wl2/code`: W-L2's tree with `pb/` fixed the same way and the fixed wdzeta.py and wdingr.py; its `out/` links W-DEC's
  cover and ζ files and copies W-L2's selection and variant files. The build cache was deleted after the runs;
- `wl2/h`: W-L2's jointH.py, h.py and conv.py (unchanged copies, md5 b7a91fa0, f9c4165b, da36e584), W-L2's
  spec_final.json and out_final.json, and WP-Z's files below;
- `logs/`: one log per job, with start and end lines from `job.sh`.

| file | md5 | what |
|---|---|---|
| `NOTES.md` | 3e80f55493cd6bcf31417b5b7a18e3f3 | running notes, times UTC |
| `job.sh` | df731dc0cc10155031ca1577a60b3147 | the job wrapper: autogroup, oom score, nice 19, one thread, the 4,000 MB check, timeout, log lines |
| `run/vm.py` | b50e320c1df01ad822ea9a7d4fb211c1 | runs a script and prints its VmHWM and CPU-s |
| `wpz_selftest.py` | e77278f0fb3b0ccb740396cc8115e683 | WP-Z's selftest, C1 to C12 with their negative controls (§6) |
| `fixchain.sh` | 2c075d5338af7ace22777135b1cfebb1 | WP-CPL's chain on the fixed module (R-WP-CPL's, paths moved) |
| `chk/chk_dump.py` | 200a8cf1194b3ae83b76958a55c0ff65 | WPE's dump weights against the seed and the old weights |
| `chk/divz_float.py` | e48bd66957f29643cad4469c58e501a1 | FLOAT div 𝒵: covariant against the remark, at five points |
| `chk/divz_ball.py` | 89c817cfb76ed587f04beaaac33be09c | PROVED: cpl.py's div 𝒵 minus the remark, BJet, on 2⁻ᵏ cells |
| `chk/bcont.py` | f34e7958e82f3036228d50f0c8e2263b | the fixed enclosures hold the fixed bfloat at WP-CPL's test cells; old against new |
| `chk/enode.py` | bbd081fca1fff5369d151a2d24ddfb7a | new and old Ē lower ends and B_3_3 against WPE's dumps at 32 nodes |
| `chk/l0.py` | 57ad084872bd07a799a26158d4fa240e | G0's L0 at final3's parameters with the (u, v) weights |
| `chk/gramtest_wpz.py` | 6d5a2e7efcfaad3d49897e27ca67f92b | R-WP-CPL's gramtest on the fixed module |
| `chk/fixprec_wpz.py` | 9d21b3b1310838c2f29196c19c33b538 | R-WP-CPL's coupling-precision check on the fixed module |
| `chk/wpfcmp.py` | 71e15a2224ba50efa325afed9bc9e926 | a WPF case, new against old, cell by cell |
| `chk/wl2cmp.py` | 28b41b52ecd2694ae75cdf17a5d5834c | a W-L2 final, new against W-L2's, stage by stage |
| `chk/chk_dump.json` | 3470ca702db9ead61624c3bdf5ce1b9d | output |
| `chk/divz_float.json` | 674e7afe44954ee0b9c5a5833ce8b79b | output |
| `chk/divz_ball_16.json` | c290a02e32e544b1e214840c60a2bf24 | output |
| `chk/divz_ball_12_20.json` | 3eaaf0c27a8374eaf3fda32a359ee07d | output |
| `chk/bcont.json` | 74998a938c30e8dbb6a36a18e682e34a | output |
| `chk/enode.json` | 596f9380d88604e449f34ef219c3e5d6 | output |
| `chk/l0.json` | a109404a5133fa6daecbdc72673eec34 | output |
| `chk/wpfcmp_s1_A_s2_A_s1_S_s2_S.json` | ea96e0e0cee1037e55a46cfa6eb9077e | output |
| `wpf/runw1.sh` | 824e0beb007c7bdabf82c5c8ffa9a99e | one WPF case at WPF's settings through job.sh |
| `wpf/out/wpfrun_s1_A.json` | 7b6c15ca53a5f09d75f554217bb86f18 | WPF (1, D_A), fixed weights |
| `wpf/out/wpfrun_s2_A.json` | 11c0f9e91b34d769e77161c5b56a9ad8 | WPF (2, D_A) |
| `wpf/out/wpfrun_s1_S.json` | 13c909814489235108ed20f694fddc39 | WPF (1, D*), 6 levels |
| `wpf/out/wpfrun_s2_S.json` | 7a764e28ac54e09c5fea17dafc40b808 | WPF (2, D*), 6 levels |
| `wl2/code/out/wdv_ad_wpf.json` | 30ce9a5c9d59e19df1605e2e0f3d6103 | W-L2's final at the present pin's leaf, fixed weights |
| `wl2/code/out/wdv_ad_rc7cr.json` | a9da908fa181467f55aea2e848aebcb4 | W-L2's final at the rule row's leaf, fixed weights |
| `wl2/h/mkspec.py` | 65a27e53ff1874939a2bf7ef787ac94d | the joint run's spec with the new W (computed or estimated), rounded up at the sixth decimal |
| `wl2/h/jcmp.py` | e92d295cb580ccc25f270762dceb62ed | the joint run against W-L2's, entry by entry |
| `wl2/h/spec_wpz.json` | fb04b1b5baec01fd12352eb71e13c7be | the joint run's spec |
| `wl2/h/out_wpz.json` | 88f84cb619a326f1e7fc3ef21ec78d17 | the joint run's output |
