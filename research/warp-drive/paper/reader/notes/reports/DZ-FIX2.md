# DZ-FIX2: the domain of DZ1 and ZT, D* with inputs valid at every grid point, pure Gram, and the port to levelL

S = the scratchpad. All work is in S/dzfix/. No repository file was edited and nothing was committed, and S/pgrd27/,
S/bsolv/, S/prodprep/ and S/rig4l2/ were not touched. The notes are in S/dzfix/NOTES.md. `python3 S/dzfix/table2.py`
prints every figure in §2 and §3 from the records, and `python3 S/dzfix/lzsy.py` prints every figure in §4.

Labels: **(computed)** means read from a run record or computed from the enclosures. **(deduced)** means read from
chapter 87 or argued from it.

## 0. Result

- **The text takes DZ1 and ZT at each point of D^κ, and nowhere else.** (deduced, §1)
  - Every form in which max|D̂Z| and |D̂T| enter is a function of the point, used at that point (𝔷, 𝔷₁, 𝔷₁′, 𝔷₁^k,
    𝔷₁^υ, ϰ₀, 𝔨_(f,θ)).
  - Suprema and face integrals come after those point functions are formed.
  - **So per-point use is allowed.**
  - The evaluation's set (u ≤ u*, all v and x) is a **proper superset** of D^κ. (deduced)
  - On the grid, 4,890 of D*'s 26,640 points and 1,155 of D_A's 13,320 lie surely outside D^κ, and 30 and 15 more
    straddle its boundary. (computed)
- **With DZ1 and ZT taken per point from the proved enclosures, valid at every grid point the evaluation looks at, all
  four D* pins still hold, with more room than in DZ-FIX.** (computed, §2)
  - (1, D*) moves +0.30252 against the pinned record. That is +0.15988 on top of DZ-FIX's full patch P.
  - (2, D*) moves +0.20226 at the pinned choice (+0.06989 on top of P).
  - (2, D*) re-optimised moves f +0.20305 and ρ +0.16709.
  - In D_A, where DZ-FIX's P was already valid at every grid point, the same patch adds +0.14751 and +0.10312.
  - The per-point values are well below the constants at most points: the median of max|D̂Z| over the set is 0.58
    (seed 1) and 0.65 (seed 2) of the D^κ supremum. That outweighs the 6 and 4 points where they exceed it.
- **Pure Gram adds little on top of the full patch, and nothing in D*.** (computed, §3)
  - (1, D_A): +0.0026 in f and +0.0018 in ρ, after re-choosing s_b.
  - (2, D_A): +0.0457.
  - (1, D*) and (2, D*): 0, to 1e-11, on top of PT.
  - Every target still holds.
- **The port is dzpatch.py.** (computed, §4)
  - It applies to levelL (4adf4f75) byte-reproducibly, giving levelL_dz.py f50425ca, and to levelK.
  - With every round-26/27 switch off, in the pins' configuration (ZSC), it reproduces the full-patch movement for
    (1, D_A) and (2, D_A) to every printed digit: +0.25595 and +0.11949, rule identical.
  - Round 26's level-four D_A records were run with SH_YCON = 1, the configuration called ZSY here. With every
    round-26/27 switch off, the same patch then moves:
    - (1, D_A) by +0.23936 (not +0.25595);
    - (2, D_A) by ρ +0.18784 and f +0.09890 (not +0.11949), with x re-chosen.
  - levelJ, patched by the same module, gives the identical rule in that configuration. So the difference is
    SH_YCON's, not the port's (§4).
  - With round 26's own switches on as well (seed 1, beyond the brief), the patch applies and runs, and moves (1, D_A)
    by +0.24378. The unpatched copy reproduces round 26's own record.

## 1. The domain (deduced, chapter 87 at HEAD 564c697e, 11,713 lines, md5 7a84b9cb)

**The set is D^κ, and nothing outside it.** (deduced)
- D^κ := D̄ ∩ {τ₁ ≤ u*} ∩ {τ₂ ≤ v*}, with τ₁ = u + κ′(v − 1/2) and τ₂ = v + κ(u + 10) (def:tl5-wg-domains,
  2110–2114).
- The corner regions are Q(a, b) := D̄ ∩ {τ₁ ≤ a} ∩ {τ₂ ≤ b}, with D^κ_s = Q(u*, s), and future faces
  Σ₁(a, b) = Q ∩ {τ₁ = a} and Σ₂(a, b) = Q ∩ {τ₂ = b}. On Q(a, b), u ≤ τ₁ ≤ a and v ≤ τ₂ ≤ b (def:tl5-hf-domains,
  3738–3744).

**Where the two inputs enter, and in what form.** Each is a function of the point p, used at p.
- max|D̂Z| (DZ1):
  - 𝔷 := max_(Z∈Γ)(|Z|² + 4|D̂Z|²)^(1/2) (def:tl5-hfg-graded, 5226).
  - 𝔷₁ := 3 max_Z |D̂Z| (lem:tl5-hfv-rec, 6366). Its proof bounds "each jet by its weighted bound at p" (6382).
  - 𝔷₁′ := 3(Σ_Z |D̂Z|²)^(1/2) (def:tl5-hfp-constants, 6821).
  - 𝔷₁^k := 3|(|D̂Z|)_Z|_Γ (lem:tl5-hfk-rec, 8042).
  - 𝔷₁^υ: "At each point p let 𝔷₁^υ … be as in [[lem:tl5-hfr-rec]]" (def:tl5-hfr-constants, 8632–8634).
- |D̂T| (ZT):
  - ϰ₀ := … + |D̂T| + … (def:tl5-hf-constants, 4613).
  - 𝔨_(f,θ) := μα max(…, 4(1 − θ)⁻¹(d_K² + |D̂T|²)𝔨₀^j) (lem:tl5-hfomega-rot, 11092). The inequality it serves holds
    "at every point" (11058).
  - The T-parts of 𝔷₁′, 𝔷₁^k and 𝔷₁^υ, through the six rotations and T (6821, 8042, 8634).
- The level-four constants with index Λ are formed point by point (rem:tl5-hflambda-what, 11700, for
  def:tl5-hfr-constants).
- In the evaluation (computed, from the code; see §5, caveat 3):
  - DZ1 feeds every one of these.
  - ZT feeds only 𝔷₁′, the υ split and 𝔷₁^k, at levels four and six.
  - The |D̂T| of ϰ₀ and of the SH balance (sh_w2's DT2_, beside DZ1's DD2_) is already the program's value at the
    point.

**How the closing reaches them.**
- S_F and 𝔯_w are integrals over t of sup_(Σ₁(t, v*)) and sup_(Σ₂(u*, t)) of point functions, with the functions
  "evaluated at the point of the supremum" (4616–4622; the same form at 5452–5458 and 5832–5837).
- The products use [f]_t, the supremum of f over Σ₁(t, v*), for f on D^κ (4867).
- 𝔰₀ and 𝔰_θ take sup_(D^κ) (4625–4626), and 𝔰_* is sup_(p∈D^κ) (4627).
- thm:tl5-hflambda4 (11609) closes through eq:tl5-hflambda-closing4 (4A_Λ B_Λ < 1, 11615) and 𝔰_*^Λ < 𝔰₁. Its proof
  (11626ff) states the monotonicity used here (11643–11647): every constant is nondecreasing in the first- and
  zeroth-order constants "through maxima, minima, sums, products, integrals and suprema with nonnegative coefficients";
  η is nonincreasing in 𝔯; and A and B are nonincreasing in η and nondecreasing in ε, ε_M, S_F and S_M.
- The faces Σ₁(t, v*), t ∈ [−10, u*], and Σ₂(u*, t), t ∈ [1/2, v*], lie in D^κ and sweep it.

**So the closing needs DZ1 and ZT at every point of D^κ, each at its own point, and at no point outside D^κ.** (deduced)

**Answers.**
- **The evaluation's set, u ≤ u* for all v and x, is a proper superset of D^κ.**
  - On D̄, u ≤ τ₁ (3744), so D^κ ⊂ D̄ ∩ {u ≤ u*}. The inclusion is proper, because the points with u ≤ u* < τ₁ or
    τ₂ > v* are kept. In effect the evaluation drops both tilts. (deduced)
  - On the grid, using S-RIG's face.Domain flags with κ = κ′ = 0.01, the value levelJ uses (computed):
    - D*: of 26,640 points, 21,720 are surely inside D^κ, 30 straddle its boundary and 4,890 are surely outside it.
    - D_A: of 13,320 points, 12,150 are surely inside, 15 straddle the boundary and 1,155 are surely outside.
- **Per-point use is allowed by the text's forms for both DZ1 and ZT.** (deduced) Every form above is a function of
  p used at p, and the suprema and integrals come after the point functions have been formed.
  - DZ-FIX's constants (the proved suprema over D^κ) are therefore valid wherever the text uses them.
  - They are not valid at the grid points outside D^κ that the evaluation also takes.
- **The evaluation's faces are not the text's faces.** (deduced, recorded and not settled)
  - levelJ's face operator is `face = lambda f: f.reshape(sh).max(axis=(1, 2))`, the maximum over one u-slice (all v
    and x), labelled "[f]_t over Sigma_1(t, v*)".
  - The text's Σ₁(t, v*) is the tilted surface τ₁ = t, whose points have u = t − κ′(v − 1/2) ≤ t.
  - Whether the evaluation's slice integrals bound the text's face integrals is the evaluation's own reading at
    κ′ = 0.01. The brief does not ask it and it is not settled here.
- **What per-point use buys.** (deduced)
  - With every input valid at every point the evaluation takes, the monotonicity above makes each constant formed over
    the superset at least the one formed over D^κ's grid points alone.
  - A closing that holds over the superset then holds over D^κ's grid points, within the evaluation's own
    discretisation and its reading of the faces.
  - DZ-FIX's figures did not have this property at the 6 (DZ1) and 8 (ZT) points in (1, D*) and the 4 (DZ1) points in
    (2, D*) where the enclosure exceeds the D^κ supremum.

## 2. D* with DZ1 and ZT valid at every grid point

**The patch PT.** PT is dz1pt, ztpt, dz2 and zfrmax.
- DZ1 and ZT are, at each grid point, the proved upper enclosures of max_Z |D̂Z| and |D̂T| on the point's thin box
  (≤ 2⁻²⁴ wide per axis, containing the point).
- They are used per point at every use site that carries a bound: all of ZT's 4, and all of DZ1's 13 except the SH
  candidate list (next point).
- Each site works elementwise over the same points as the per-point DZ2, |T| and |D̂T| it is combined with. The arrays
  are set after the program's `sub()`, so they are aligned with q and ex. The mapping check confirms the alignment at
  every point. (computed)
- DZ2 and 𝔷 are as in P.
- The SH balance's candidate list is a choice, not a bound, so it keeps P's constant. The set of choices is unchanged.

**Run settings.** Level four, at the pinned μ, c_*, choice and settings (ZSC, which reproduces SCOPE-H's ZS in D*).
The table has the form of DZ-FIX §1. A target holds if the new bound/10 is not stricter than the printed target.

| case | pinned ϱ_t / f | record ρ/10 / f/10 | new ρ/10 / f/10 | movement (against P) | new, rounded down | target |
|---|---|---|---|---|---|---|
| (1, D*) | −27.87 / −28.04 | −27.86434 / −28.03298 | −27.56183 / −27.73046 | +0.30252 (+0.15988) | −27.57 / −27.74 | holds |
| (2, D*), pinned choice | −24.88 / −24.92 | −24.87698 / −24.91580 | −24.67472 / −24.71354 | +0.20226 (+0.06989) | −24.68 / −24.72 | holds |
| (2, D*), re-optimised | (same) | (same) | −24.70989 / −24.71275 | ρ +0.16709, f +0.20305 (+0.06998) | −24.71 / −24.72 | holds |

All figures computed. Notes on the rows:
- **(1, D*):** the optimum does not move (θ 0.75, t2 0.1, r 0.001, s_b 0.001, μ 1e-6, split 0.95, x 0.65).
- **(2, D*), pinned choice:** this is the record's rule_th row at θ = 0.8125, with every discrete choice equal to the
  pinned one.
- **(2, D*), re-optimised:** the evaluation's rule (largest f) takes θ 0.875, split 0.9, x 0.45, as it did under P. The
  movement against P is taken against P's re-optimised value.

**The inputs per point** (computed, from encl_s{1,2}.npz over the evaluation's set, all 26,640 points in D*):

| | (1, D*) | (2, D*) |
|---|---|---|
| max\|D̂Z\|, range | 1.41421–2.55265 | 1.41421–2.19209 |
| max\|D̂Z\| over the D^κ supremum (2.51618; 2.17948): min / median / 90 % / max | 0.562 / 0.580 / 0.711 / 1.0145 | 0.649 / 0.649 / 0.720 / 1.0058 |
| points above the D^κ supremum | 6 | 4 |
| \|D̂T\|, range | 0.00114–1.41221 | 0.00086–0.92451 |
| \|D̂T\| over the D^κ supremum (1.32790; 0.92452): median / max | 0.10 / 1.0635 | 0.09 / 1.0000 |
| points above the D^κ supremum | 8 | 0 |
| 𝔷₁′ = 3(\|D̂T\|² + 6 max\|D̂Z\|²)^(1/2) per point over its constant form: median / max | 0.569 / 1.0003 | 0.644 / 1.0030 |

**D_A with the same patch, for the port** (computed; not asked). In D_A, P is already valid at every grid point: no
enclosure there exceeds the D^κ supremum (max|D̂Z| at most 2.11659 against 2.13993, and 1.94783 against 1.95824). PT
tightens it further:

| case | pinned ϱ_t / f | record ρ/10 / f/10 | PT ρ/10 / f/10 | movement (against P) | rounded down | target |
|---|---|---|---|---|---|---|
| (1, D_A) | −20.79 / −21.17 | −20.78804 / −21.16075 | −20.38458 / −20.75729 | +0.40346 (+0.14751) | −20.39 / −20.76 | holds |
| (2, D_A) | −20.14 / −20.18 | −20.13792 / −20.17133 | −19.91530 / −19.94871 | +0.22261 (+0.10312) | −19.92 / −19.95 | holds |

The optimum does not move in either case.

**What PT's figures are, and are not.**
- **A maximum over grid points is a sampled supremum of proved point values, not a proved supremum over the set.**
  This holds for the evaluation's own suprema in PT. It would hold equally for the constants dz1grid and ztgrid, the
  maximum of the pointwise upper enclosures over the evaluation's set, which dzpatch.py implements but which were not
  run (§5).
  - Each per-point value is proved at its grid point (on the thin box).
  - Nothing is proved between grid points.
- **DZ-FIX's constants (dz1, zt) are proved suprema over the continuum D^κ.** They hold between grid points, but fail
  at the grid points outside D^κ.
- **So PT is valid everywhere the evaluation looks**, which is what the brief asks, and is still a statement about the
  grid. (deduced)

## 3. The pure-Gram 𝔷 on top of the full patch

**The runs.** 𝔷 is replaced by the proved Gram bound at each grid point (zfr), in place of max(Gram, old form)
(zfrmax), with everything else as in the full patch:
- in D_A, on top of P (dz1, zt, dz2), which is valid at every grid point there;
- in D*, on top of PT (dz1pt, ztpt, dz2).

Each run cost 9 to 10 minutes in D_A and about 20 minutes in D*, under the 45-minute limit. Same pins and same form as
§2.

| case | full patch | full patch ρ/10 / f/10 | with pure Gram ρ/10 / f/10 | added by pure Gram | against the record | rounded down | target |
|---|---|---|---|---|---|---|---|
| (1, D_A) | P | −20.53209 / −20.90480 | −20.53032 / −20.90220 | ρ +0.00177, f +0.00261 | ρ +0.25772, f +0.25856 | −20.54 / −20.91 | holds |
| (2, D_A) | P | −20.01842 / −20.05183 | −19.97273 / −20.00614 | +0.04569 | +0.16519 | −19.98 / −20.01 | holds |
| (1, D*) | PT | −27.56183 / −27.73046 | −27.56183 / −27.73046 | 0 (ρ −6e-12) | +0.30252 | −27.57 / −27.74 | holds |
| (2, D*), pinned choice | PT | −24.67472 / −24.71354 | −24.67472 / −24.71354 | 0 (ρ −2e-13) | +0.20226 | −24.68 / −24.72 | holds |
| (2, D*), re-optimised | PT | −24.70989 / −24.71275 | −24.70989 / −24.71275 | 0 (ρ −1e-13) | ρ +0.16709, f +0.20305 | −24.71 / −24.72 | holds |

All figures computed. Notes on the rows:
- **(1, D_A):** the evaluation re-chooses s_b (1e-4 → 3e-4) at the same θ = 0.6875, so the record has no row at the old
  choice. The figure is the re-optimised one.
- **(2, D_A):** the optimum does not move.
- **(1, D*):** the optimum does not move, and the rule and every rule_th row agree with PT to 1.1e-10. Only
  diagnostic leaves differ.
- **(2, D*):** the same re-optimised choice as PT (θ 0.875, split 0.9, x 0.45), and every rule_th row agrees with PT to
  3.4e-12.

**Why the Gram tightening has little leverage.** (computed, from the records and the code)
- The old form over Gram (zfr_old_over_gram, quantiles 0 / 1 / 50 / 99 / 100 %) is:
  - 1.008 / 1.034 / 1.091 / 1.411 / 1.459 in (1, D_A);
  - 1.004 / 1.025 / 1.066 / 1.313 / 1.357 in (2, D_A);
  - 1.00002 / 1.0002 / 1.030 / 1.193 / 1.226 in (1, D*);
  - 0.9999999 / 0.9999999 / 1.024 / 1.155 / 1.195 in (2, D*).
  In D*, per-point DZ1 already brings the old form down to Gram, and in (2, D*) slightly below it at a few points (by
  ≤ 1.1e-7 relative; zfrmax raises those in PT).
- 𝔷 enters the evaluation only through μ𝔷²: in the SH balance (levelJ_dz2 line 339) and at level six (lines
  1330–1335). It also enters through kB = max(𝔷, g1) (line 1970).
- The gain is largest where μ is largest:
  - (2, D_A), μ = 3e-5: +0.046;
  - (1, D_A), μ = 1e-5: +0.003;
  - (1, D*), μ = 1e-6, and (2, D*), μ = 3e-6: nothing.
  This is consistent with the μ𝔷² route. (deduced)

## 4. The port

### 4.1 The module: S/dzfix/dzpatch.py (80bdeab0)

**Usage.** `python3 dzpatch.py SRC OUT [ENCL_DIR]`.
- It makes exact text replacements, eleven anchors in all. Each anchor must occur exactly once in SRC, or the module
  refuses with an AssertionError.
- So it applies unchanged to any descendant that keeps those lines, and says so when one does not.
- It knows three programs by md5 and checks any other anchor by anchor:
  - levelJ (pgrd25, f8fc0999), giving levelJ_dz2.py 3264e3f7;
  - levelL (SCOPE-L, 4adf4f75), giving levelL_dz.py f50425ca;
  - round 26's levelK (df5cb01d), giving 10916f81.
- Regenerating both outputs from their sources gives the same md5s. (computed)
- Every hunk is gated by the environment variable DZ_PATCH. Empty means the program runs exactly as before, apart from
  a diagnostic `dzfix` entry in the record and `[DZ]` print lines.

**Data.**
- Each run reads encl_s{1,2}.npz (8d96b812, 597f3ac6). These hold the thin-box enclosures at the 48 × 37 × 15 = 26,640
  grid points: boxes ≤ 2⁻²⁴ wide, from S-RIG's tier2g / order2, imported and not edited.
- On every run the patch asserts:
  - the grid shape and point count;
  - every grid point lies inside its box;
  - the program's own |T| and |D̂T| lie inside their enclosures, in both directions, at all 26,640 points;
  - every enclosure is finite.
  A later evaluation that changes the grid or the chart therefore stops rather than mis-reading the file.
- The constants DZ1_PRV and ZT_PRV are tied to κ = κ′ = 0.01 and to the two domains. The domain is chosen by
  u* < −1.5 (D_A at u* = −2.0, D* at u* = −1.1).

**Which inputs change, and how** (each switch is independent; at most one per group):

| input | where it is in the program | before | switch: after |
|---|---|---|---|
| DZ1 = max_Z \|D̂Z\| | module constant, 13 use sites (P2, the SH density, the old 𝔷, Kz, DZf, 𝔷₁′, the υ split, k_rec at levels four and six) | {1: 2.19, 2: 1.78} | **dz1**: the proved sup over D^κ per (seed, domain), set at the top of the u* loop. **dz1pt**: the proved enclosure at each point of the evaluation's set (array, set after `sub()`, so aligned with q and ex). **dz1grid**: the maximum of those (a sampled sup) |
| ZT = \|D̂T\| | constant at the level loop; 4 use sites (𝔷₁′, the υ split, 𝔷₁^k at levels four and six) | {1: 1.41, 2: 0.93} | **zt**, **ztpt**, **ztgrid**: likewise, with \|D̂T\| |
| DZ2 = max_Z \|D̂²Z\| | `couplings()` and the level loop (2 sites) | HS·max(nX, Kmax) | **dz2**: proved enclosure at the point. **dz2max**: max(that, the old) |
| 𝔷 (zfr) | after the u* set's quantities | max((nX² + 4\|D̂T\|²)^(1/2), (Kmax² + 4 DZ1²)^(1/2)) | **zfr**: the proved Gram bound at the point. **zfrmax**: max(that, the old form with DZ1 as set) |
| 𝔷₁′ | level loop | `math.sqrt` | `np.sqrt` when dz1pt or ztpt is on (arrays) |
| the SH candidate list (a choice) | SH balance | DZ1 | DZ1C: the dz1 constant whenever any DZ1 switch is on, so the set of choices never changes |

**Recommended switch sets** for a later evaluation:
- `dz1,zt,dz2,zfrmax` is DZ-FIX's P. It is valid on D^κ, and in D_A at every grid point too.
- `dz1pt,ztpt,dz2,zfrmax` is valid at every grid point in both domains, and depends on neither κ nor u*. It is the set
  to carry forward. Its D_A figures are in §2: +0.40346 and +0.22261 against the records.
- Replace zfrmax by zfr for pure Gram (§3).
- **No line of levelL's round-26 (SK_*) or SCOPE-L (SL_*) code uses DZ1, ZT, DZ2, zfr or ex['DT'] directly.**
  - Their use lines are textually identical between levelJ and levelL, with counts DZ1 16, DZ2 13, zfr 6, ZT 5 and
    ex['DT'] 4, and neither program holds another copy of the four old constants.
  - So a switch on either side consumes the patched values through the derived quantities (𝔷′, z1p, Kz, k_rec, …)
    and needs no further hunk. (computed, by text comparison)
  - A switch that adds a new use of the old constants would not be covered. The round-27 program (levelM, S/pgrd27/)
    was not read.

### 4.2 Test on a copy of levelL.py in S/dzfix/

| test | configuration | result (computed) |
|---|---|---|
| base | levelL_dz, DZ_PATCH empty, SK/SL off, ZSY (SH_YCON = 1): round 26's level-four D_A configuration with every switch off | rule, rule_th and levels identical to round 25's ZSY records (scopel/p25, fc631e0b and 4b6d9980). s1 f/10 −21.29665, ρ/10 −21.28806; s2 −20.30498 / −20.05652. Diagnostic leaves differ at the last bit only: 20 (s1) and 5 (s2) of 4,963, max abs 4.4e-16. These come from levelL's own code, not the patch, since DZ_PATCH is empty |
| port, pins' configuration | levelL_dz, P, SK/SL off, ZSC | rule identical to levelJ_dz's P in both seeds: (1, D_A) −20.53209 / −20.90480, movement +0.25595; (2, D_A) −20.01842 / −20.05183, +0.11949. **Reproduced to every printed digit.** Of 5,011 common leaves, 2 (s1) and 8 (s2) differ, all diagnostic, max rel 4.6e-16 |
| port, round 26's configuration with switches off | levelL_dz, P, SK/SL off, ZSY | (1, D_A): −21.04870 / −21.05729, movement **+0.23936** for f and ρ, optimum unchanged. (2, D_A): −19.86867 / −20.20608, movement **ρ +0.18784, f +0.09890**. The optimum moves in x only (0.12 → 0.10). The record's θ = 0.6875 row also takes x 0.10, so there is no row at the old choice |
| the same in levelJ | levelJ_dz2 (levelJ through the same module), P, ZSY | **rule identical to levelL's in both seeds**: (1, D_A) +0.23936; (2, D_A) ρ +0.18784, f +0.09890. Of 5,011 common leaves, 2 and 8 differ (patt, sd), max rel 4.6e-16 |
| base with round 26's switches on (beyond the brief) | levelL_dz, DZ_PATCH empty, ZSY + SK_YT, SK_YP, SK_X1 = 2, SK_JNT = 1 (round 26's LA configuration), s1 | rule identical to round 26's LA record (pgrd26, da4d202d): f/10 −21.14421, ρ/10 −20.77233. Of 5,043 common leaves, 42 differ, max rel 2.6e-12, all diagnostic apart from one sub-entry of the θ = 1 row at 1.8e-15 abs |
| port with round 26's switches on (beyond the brief) | the same with P, s1 | runs, and the assertions pass. (1, D_A) −20.52856 / −20.90043, movement **+0.24378**, optimum unchanged |

**Why the movements differ in ZSY, and why that is not the port.**
- Round 26's level-four D_A records (pgrd26 LA, da4d202d and e7bd312b) were run with SH_YCON = 1, and so is round
  25's ZSY. Appendix C's pins come from ZSC, which has SH_YCON = 0.
- SH_YCON (P-GRD25) keeps only those options of the SH balance whose part with ρ is at most the old one.
- The patched inputs reach that balance through 𝔷′ (DZP, in LP2_) and the candidate weights.
- So the same inputs move a different set of admissible options, and the movement differs. (deduced from the code)
- levelJ, patched by the same module and run in the same ZSY configuration, gives the same rule as levelL to every
  digit in both seeds. **So the ZSY movements are the configuration's, not the port's.** (computed)
- The ZSC movement is the one that bears on the pins, and the port reproduces it exactly. (computed)
- With round 26's own switches on as well, the patch applies and runs, and moves (1, D_A) by +0.24378 against round
  26's own record, which the unpatched copy reproduces. (computed; seed 1 only)

## 5. Caveats

1. **Everything is a statement about the grid.**
   - PT's inputs are proved at each of the 26,640 grid points (on boxes ≤ 2⁻²⁴ wide).
   - Every supremum the evaluation takes is a maximum over those points: a sampled supremum of proved point values,
     not a proved supremum over D^κ or over the evaluation's set.
   - DZ-FIX's dz1 and zt constants are the only inputs proved over a continuum (D^κ), and they fail at the grid points
     outside it.
2. **The evaluation's faces are u-slices, not the text's tilted faces τ₁ = t** (§1). Whether its face integrals bound
   the text's is not settled here.
3. **The approximant's |D̂T| is still used in three places, as the program's own value at the point:**
   - ϰ₀ (levelJ_dz2 line 372, the text's ϰ₀ at 4613);
   - DT2_ in the SH balance sh_w2 (line 338);
   - the old form of 𝔷 inside zfrmax (line 384).
   The value ex['DT'] lies inside the proved enclosure at every grid point, so it understates the proved upper end by
   at most the box's relative width: ≤ 3.0e-6 (s1) and ≤ 4.8e-6 (s2), median 2.3e-7 (computed). Like every other
   background quantity of the evaluation, it was not replaced. Under zfr (pure Gram) the third use is gone.
4. **The port is tied to the evaluation's grid and chart, and the constants also to κ and u*.**
   - The enclosures belong to the 48 × 37 × 15 grid and the chart (t, σ, x). A change of grid or chart trips the
     patch's assertions, and encl.py must then be rerun, about 26 minutes per seed.
   - The per-point switches (dz1pt, ztpt, dz2, zfr) do not depend on κ or u*.
   - The constants of dz1 and zt belong to κ = κ′ = 0.01 and u* = −2.0 / −1.1, and the domain is picked by
     u* < −1.5. A change of κ or u* is not caught by the assertions: those two constants would have to be re-proved.
   - The round-27 program in S/pgrd27/ was not read or tested. dzpatch.py's anchor check will say whether it applies.
5. **Not run:**
   - dz1grid / ztgrid in D*, the constant over the evaluation's set. It is implemented, but it is the brief's fallback
     for forms that do not allow per-point use, and the text's forms allow it.
   - level six;
   - round 24's cases;
   - PT and pure Gram with round-26/27 switches on, beyond the one check in §4.

## 6. Files (S/dzfix/)

- **Port module and programs:**
  - dzpatch.py (80bdeab0);
  - levelJ_dz2.py (3264e3f7, from levelJ_ref.py);
  - levelL_ref.py, a byte copy of S/scopel/levelL.py (4adf4f75);
  - levelL_dz.py (f50425ca).
- **Proved inputs, unchanged from DZ-FIX:** encl_s1.npz (8d96b812) and encl_s2.npz (597f3ac6), from encl.py.
- **Runners:**
  - runJ.sh (16014dcf; scopel/runL.sh's settings, with the program set by DZ_PY);
  - chainQ3.sh (a8595bd2: waits for > 4,000 MB available before each start);
  - popfit.py and queue.txt;
  - queue_dzfix2_dropped.txt (the dz1grid/ztgrid lines).
- **Records** (levelV_s{1,2}_4_{u}_vq_dDK_{tag}.json):
  - D*: ZSC_PT, ZSC_PTG.
  - D_A: ZSC_G, ZSC_PT, LZSC_P, LZSY_ref, LZSY_P, JZSY_P, LLA_ref (s1) and LLA_P (s1).
  - Their logs are j_*.log, and the run log is runs.done.
- **Comparison:**
  - table2.py (9f8d2dca): §2 and §3;
  - lzsy.py (0bf84676): §4;
  - cmpall.py (19ab884a): full leaf comparison, grouped.
- **Notes:** NOTES.md (DZ-FIX2 section) and draft_s1.md (§1's draft).
