# RIG-S3, builder A: items 1–5 (letter-free), W with C_P⁰ proved

Continues `RIG-S3.md` (checkpoint C3a). Everything is under `S/rig5w/`. Nothing in rig2/, rig3c/, rig3f/, rig4l/, aud1/
or aud2/ was edited, and no repository file was touched.

**Bottom line.**
- C_P^(0,Π) = max(𝔤₁ C_S^(h,Π), C_S^(f,Π)) is built as a proved enclosure, and so is W_P0^♭ := sup over D^κ of
  μ⁻² e^{φ/2} C_P^(0,Π). Both hold for stated, admissible choices of forms, 𝔲₀ and 𝔶₀^h.
- W's other two entries are not built here. C₁^Π and 𝔨_rec^Π depend on the letters (builder B and RIG-LIE). The program's
  records hold them only as log ratios, so no FLOAT function of them could be formed either.
- What is proved is therefore a part of W: W ≥ W_P0^♭/(1 − 𝔵^Π_q) ≥ W_P0^♭. Here 𝔵 is a FLOAT placeholder.
- The rates are still the program's cached node rates, a FLOAT placeholder (as in C3a).

## 0. Results: W_P0^♭, proved for the stated choices (audited engine, FLOAT rates)

Engine md5s: tmk 2e5430af, ball 379625b6, bjet b574e018, cells 981202bf, cells3 efc7b11c; che 3e46893e.
- Cover: 64 × 32 × 8, with adaptive face tables (12 rounds, at most 60,000 cells).
- B&B: an 8 × 8 × 8 start, TOL 2 %. It stops at 400,000 cells to compute, or when the upper bound moves by less than
  0.3 % in a level.
- t = 𝔶₀^h/𝔶₀ is the program's choice for each μ.

| case | μ | 𝔲₀ rule | t | W_P0^♭ (proved, rates FLOAT) | gap | end | U/(1 − 𝔵), 𝔵 FLOAT | time |
|---|---|---|---|---|---|---|---|---|
| (1, D_A) | 1e-05 | A | 0.01 | [2.7306e+12, 2.8851e+12] | 5.7 % | stall/level cap | 3.136e+12 | 303 s |
| (1, D_A) | 1e-05 | C (Z₀ 6.7) | 0.01 | [1.2868e+12, 1.6910e+12] | 31.4 % | cell cap | 1.838e+12 | 609 s |
| (2, D*) | 3e-06 | A | 0.003 | [1.5209e+15, 1.5849e+15] | 4.2 % | stall/level cap | 1.057e+16 | 646 s |
| (2, D*) | 3e-06 | C (Z₀ 6.7) | 0.003 | [7.5626e+14, 9.2762e+14] | 22.7 % | cell cap | 6.184e+15 | 510 s |
| (1, D*) | 1e-06 | A | 0.001 | [4.4313e+18, 4.7871e+18] | 8.0 % | stall/level cap | 1.197e+19 | 296 s |
| (1, D*) | 1e-06 | C (Z₀ 6.7) | 0.001 | [1.5218e+18, 2.3907e+18] | 57.1 % | cell cap | 5.977e+18 | 522 s |
| (2, D_A) | 3e-05 | A | 0.03 | [4.6752e+10, 5.2189e+10] | 11.6 % | cell cap | 5.931e+10 | 479 s |
| (2, D_A) | 3e-05 | C (Z₀ 6.7) | 0.03 | [3.0830e+10, 4.2076e+10] | 36.5 % | cell cap | 4.781e+10 | 721 s |

- **Best proved upper bound per case** (rule C every time):
  - (1, D_A): W_P0^♭ ≤ 1.691 × 10¹²;
  - (2, D*): ≤ 9.276 × 10¹⁴;
  - (1, D*): ≤ 2.391 × 10¹⁸;
  - (2, D_A): ≤ 4.208 × 10¹⁰.
- With 𝔵 at its FLOAT placeholder (0.08, 0.85, 0.6, 0.12), the C_P⁰ part of W is at most U/(1 − 𝔵) as in the last
  column. W itself is at least L/(1 − 𝔵).
- **ε_* needs an upper bound on W, so the upper bounds are what counts.** The gaps measure how far the bound may sit
  above the function as defined.
- **The gaps differ by rule.**
  - Rule A: 4–12 %. What remains is 𝔷 and the probes, not cell size.
  - Rule C: 23–57 %. The gap is structural: 𝔷's upper bound for K13–K24 is the triangle bound (§4), and the lower bound
    sees only T, K12 and K34.
  - A Gram-matrix bound of K13–K24 would tighten rule C's upper bound itself.
- **Cells whose enclosure fails.** In D* the 8 × 8 × 8 start cells at the corner u = −1 fail their enclosure (a TMK
  reciprocal of a range that contains 0). They now get +∞ and are bisected. No such cell is left in any final result.
- **Comparison with C3a's demo entry** (𝔨_Γ·(sup v⁴R⁻³)^½, not a constant of the theorem): 2.6–2.8 × 10¹⁵ at (1, D_A) and
  7.2–8.5 × 10¹⁸ at (2, D*). The real C_P⁰ is about 10³–10⁴ times smaller, because C_(E,0) ≈ 0.009–0.016 and the
  integrands are O(0.1–1).

## 1. Engine and copies

| file | source | md5 | note |
|---|---|---|---|
| tmk.py | aud2/fix (RIG-AUD2 fixes m1, n1) | 2e5430af5691b58f4daf3991910caea9 | = rig3f/ now |
| ball.py | aud2/fix (n1) | 379625b6eb9f57ac736cd8fc5f3f0c2c | = rig3f/ now |
| rhat.py | aud2/fix (m2) | 206050ee30c68c0ba7f1c7d0db2e07fc | not on W's path |
| bjet.py, cells.py, cells3.py | rig3f (RIG-FAST) | b574e018…, 981202bf…, efc7b11c… | unchanged by RIG-AUD2 |
| che.py | rig4l (RIG-LIE) | 3e46893e1041410d897e850c7a34125d | one line changed, see below |

- The aud1 engine is kept in `base_aud1/` and the pre-RIG-AUD2 rig3f files in `pre_aud2/`. Every md5 is in `BASE.md5`.
- **RIG-AUD2 m1 does not touch W's path.** No file on the path (bnbW, phi, pw, face, cs, tier2, che, entry_p0, bjet,
  rnew) calls TMK.einsum. cells3 contracts with ball.einsum or BLAS products. The only TMK.einsum caller in rig5w/ is
  rhat.py, and nothing on the path imports it.
- **The headline numbers below were computed after the fixed files were installed.** The rule and 𝔶₀^h exploration in §4
  ran partly on the pre-audit files; it was only used to choose settings.
- val_pw (seed 1) on RIG-FAST: 150 of 150 points contained, no cell violations, widths equal to aud1's to 2.6e-11
  relative.
- **che.py's one change**, needed because RIG-FAST's bjet adds a fifth entry (PK) to `_PAIRS[M]`. The pairs, starts and
  counts mean the same:
  `PI, PJ, starts, cnt = BJ._PAIRS[M][:4]`

## 2. What was built (items 1–5)

| item | quantity | status | file |
|---|---|---|---|
| 1 | \|D̂∂_γ\|: the chapter's exact k-norm of D̂(∂_v − κ′∂_u), with the 2.1e-19 error of κ′ = 0.01 as a double | PROVED (cells) | tier2.py |
| 1 | the program's triangle form \|D̂∂_v\| + κ′\|D̂∂_u\|, for the record | PROVED upper | tier2.py |
| 1 | \|T\|, \|D̂T\| | PROVED (upper, lower) | tier2.py |
| 1 | 𝔷 = max over Γ of (\|Z\|² + 4\|D̂Z\|²)^½ (87:5226) | PROVED upper. Exact norms for T, K12, K34. K13–K24 by the triangle bound ¼Σ_s\|Z_s\| and ¼Σ_s\|D̂Z_s\|. Lower bound from T, K12, K34 | tier2.py |
| 1 | max over Γ of \|D̂Z\| (DZ1's role) | PROVED upper (triangle bound for K13–K24) | tier2.py |
| 1 | \|D̂²Z\|, 𝔷′, ‖𝓡̂‖, ‖𝒞_(·1)‖, DZ2, ZT | NOT BUILT (order-2 jets; needed for 𝔨_rec and 𝔯_♯) | – |
| 2 | forms: constant per face, ρ = 1, ℓ_γ = 0; 𝔳₀², 𝔴₀² from the block-diagonal k (eigenvalues of the (u, x) block) | PROVED (cells) | cs.form_v0w0 |
| 2 | z, z̲ (the program's seed weights, parameters taken as exact doubles) | PROVED (cells) | cs.cell_terms |
| 2 | C_(E,0)(𝔶)² for 𝔶₀ ≤ μ⁻², 𝔶₁ ≤ μ⁻¹, and C_(E,0)(𝔶^h)² | PROVED: partial sum to K = 2·10⁸ with an error bound, plus the integral tail | cs.ce0sq |
| 2 | 𝔨₀^j, 𝔨₂′ = 50/Ω² (asserted c ≥ κ′ on every cell), 𝔨₂^j | PROVED (cells) | cs.cell_terms |
| 2 | 𝔨_dir, 𝔗 | NOT BUILT | – |
| 3 | C_S^(f,Π), C_S^(h,Π), C_P^(0,Π): integrands on cells and adaptive face tables | PROVED for the stated choices | cs.py, entry_p0.py, face.py |
| 4 | 𝔨_rec letter-free parts (K_♯^υ, 𝔨_Γ^υ, 𝔷^υ) | NOT BUILT (needs the order-2 items of row 1) | – |
| 5 | EntryP0 in bnbW, branch and bound for W_P0^♭ | PROVED for the stated choices; rates FLOAT | bnbW.py |
| 5 | EntryPi (W itself) | NOT RUN: no provider for C₁^Π or 𝔨_rec^Π, proved or FLOAT | entry_pi.py (formulas) |

**Validation of tier 2** (val_t2.py; points on a tensor grid, plus random cells checked against the program's floats from
g0c's pointx.extra):
- Seed 1: the program's Ddv + κ′Ddu is contained at 180 of 180 points (deviation 3.4e-12), and DT at 180 of 180.
- Seed 1: no cell violations. Relative widths are 2.9 % (\|D̂∂_γ\|) and 7.4 % (\|D̂T\|) on 1/64 cells.
- Seed 2 (audited engine): 180 of 180 points for both (deviations 2.2e-12 and 9.1e-11); no cell violations; \|D̂∂_γ\| is
  0.90–1.00 × the triangle form; max \|D̂Z\| ≤ 3.15.
- The exact \|D̂∂_γ\| is 0.85–1.00 × the program's triangle form (median 0.994).

## 3. The construction of C_P^(0,Π) and its proof obligations

**Definitions.** The integrands are eq:tl5-hfa-cs (87:8913–8917) with lem:tl5-hfj-face (b) (87:9146) at index Π, with
𝔨₁ → 𝔨_γ:
- A = max(𝔲₀^a 𝔨₀^j, 𝔨_γ/𝔲₀);
- B₁ = 𝔨_γ/𝔲₀ + 6μ𝔷²𝔨₂′𝔲₀^a;
- C_S^(f): min(A, max(B₁, 7μ𝔷²𝔨₂^j𝔲₀^a));
- C_S^(h): min(A, max(B₁, 6μ𝔷²𝔨₂^j𝔲₀^a + 𝔶₀^hμ²A)), with C_(E,0)(𝔶^h);
- 𝔲₀^a = 𝔲₀ + 4\|D̂∂_γ\| (ℓ_γ = 0).

Each integrand is multiplied by 𝔳₀⁴R⁻³ under the supremum over Σ₁(τ₁(p), τ₂(p)), and by 𝔴₀(p)⁴C_(E,0)². Every formula is
nondecreasing in \|D̂∂_γ\| and 𝔷, which enter through their upper bounds.

**The choices** (each is an admissible instance; the reasons are in the chapter's own words):
- **Forms.** h₀ = e^{t₁}du² + e^{t₂}dv² + γ₀, constant on each face piece. (t₁, t₂) is chosen per piece (τ₁-slab k,
  τ₂-threshold j) from 169 candidates around the program's seed form. Such a form is a function of the face only, which
  lem:tl5-hfj-forms allows ("two families of forms along the curves for each face"). ρ = 1 loses nothing, because a
  common scale cancels in 𝔴₀⁴𝔳₀⁴.
- **𝔲₀.** It must be "a positive continuous function on D̄" (87:8910). It enters no constant but C_S (87:10265–10269,
  9067). Three closed forms of continuous functions were used, each enclosed on cells:
  - rule A: 𝔲₀ = (𝔨_γ/𝔨₀^j)^½ (balances A);
  - rule B: (𝔨_γ/(6μZ₀²𝔨₂′))^½;
  - rule C: (𝔨_γ/(μZ₀²(6𝔨₂′ + 7𝔨₀^j)))^½ (balances B₁ against 7μ𝔷²𝔨₂^j𝔲₀, within a factor 2 of the minimiser at 𝔷 = Z₀).
  - Z₀ = 6.7, the median of 𝔷's upper bound.
  - On the cover, rule C's 𝔲₀ has median 1.62. Round 24's program has u0_med 1.59 (its record rf).
- **𝔶.** 𝔶₀ is the largest double ≤ μ⁻² and 𝔶₁ the largest ≤ μ⁻¹. 𝔶₀^h = t·𝔶₀, with the program's t per μ (0.03, 0.01,
  0.003; 0.001 at μ = 10⁻⁶).
  - C_(E,0)(𝔶^h)/C_(E,0)(𝔶) = 1.2575 at μ = 10⁻⁵, t = 0.01. The program's rho is 1.25746.

**Face tables.**
- A cover of D^κ (64 × 32 × 8 chart cells) gives per-cell enclosures from order-1 TMK jets, tier 2 and the closed forms.
- FaceTable[k, j] is the maximum of the cell upper bounds of 𝔳₀⁴·I over the cells meeting slab k with τ₂lo ≤ b_j. So it
  bounds the supremum over Σ₁(a, b) for a in slab k and b ≤ b_j.
- **Adaptive refinement** (new). Float heuristics only decide where to bisect; every table stays an upper bound. Refined
  are the pieces whose bound μ⁻²e^{φ_sup/2}(CE0·W4·FT)^½ is within 2 % of the largest, and in them the cover cells within
  2 % of the table.
- The B&B's cell upper bound is
  μ⁻²·e^{φ_sup/2}·max over the pieces met of max((C_(E,0)(𝔶)² 𝔴₀⁴ FT^f)^½, 𝔤₁(C_(E,0)(𝔶^h)² 𝔴₀⁴ FT^h)^½),
  with 𝔴₀⁴ enclosed on the cell, φ exact, and every product rounded outward.

**Lower bound.** At a point p of D^κ:
- 𝔴₀(p)'s lower bound, times the lower bound of the face supremum from probe cells that provably meet Σ₁(τ₁(p), τ₂(p)).
  The probes are new: they sit on a grid and at the (v, x) of the 12 cover cells where the table is attained.
- 𝔷's lower bound uses T, K12 and K34 only. Where the integrand's 𝔷-terms matter (rule C), this, together with the
  triangle-bounded K13–K24 in the upper bound, leaves a gap that refining cells cannot close (§4).

**What "PROVED for the stated choices" means.**
- The upper bound is an outward-rounded enclosure, over every cell, of the function the chapter defines for these
  choices.
- The quantities it rests on are: the TMK/Ball arithmetic of RIG-FAST with RIG-AUD2's fixes; tier 2 through che.py; the
  closed forms; C_(E,0)'s series bound; and the exact φ of the given rates.
- Not proved:
  - the rates (FLOAT; never verified admissible here);
  - (1 − 𝔵^Π_q)⁻¹ (𝔵 FLOAT, letter-dependent);
  - C₁^Π and 𝔨_rec^Π (absent).

## 4. Choosing 𝔶₀^h and 𝔲₀ (case (1, D_A), seed 1, μ = 10⁻⁵)

All of these runs are for seed 1, D_A, μ = 10⁻⁵, 𝔰_♭ = 10⁻⁴, and FLOAT rates. They are proved enclosures, but the earlier
ones ran on the pre-audit engine, so they serve only to choose settings.

| 𝔲₀ rule | 𝔶₀^h/μ⁻² | face tables | engine | W_P0^♭ | gap | end |
|---|---|---|---|---|---|---|
| A | 1 | fixed 32×16×8 | pre-AUD2 | [4.822, 5.830] × 10¹² | 20.9 % | level cap 4 |
| A | 1 | fixed 64×32×8 | pre-AUD2 | [5.006, 5.601] × 10¹² | 11.9 % | stalled |
| A | 1 | adaptive (42,696 cells) | pre-AUD2 | [5.186, 5.287] × 10¹² | 1.9 % | complete |
| A | 0.01 | adaptive (20,543) | pre-AUD2 | [2.737, 2.901] × 10¹² | 6.0 % | level cap 7 |
| C, Z₀ = 6.7 | 0.01 | adaptive (21,214) | pre-AUD2 | [1.112, 1.685] × 10¹² at level 6 | 52 % | timeout at level 7; log only (qB.log) |
| C, Z₀ = 6.7 | 0.001 | adaptive (21,214) | fixed | [1.326, 1.746] × 10¹² | 32 % | cell cap |

- **The fixed tables stall because of their resolution.** I ran diagP0.py on the stalled run's argmax.
  - The binding piece is the last τ₁-slab and the last τ₂-threshold: the face of the corner (u*, v*).
  - There, 𝔴₀⁴ over the cell exceeds its value at the point by only 0.7 %.
  - The face table exceeds the probe lower bounds by 21 % (f) and 24 % (h).
  - Adaptive refinement cures this. The best piece bound falls by 6.4 %, and the B&B then completes at a 1.9 % gap.
- **𝔶₀^h.**
  - With t = 1 the h-integrand is A ("first way"), and 𝔤₁C_S^h leads by far (Ih max 1.30 against If max 0.31).
  - With t = 0.01, Ih = If on the cover and C_(E,0)(𝔶^h)²/C_(E,0)(𝔶)² = 1.581. W falls by a factor 1.8.
  - t = 0.001 is worse than 0.01 (upper bound 1.746 against 1.685 × 10¹²). That agrees with the program's t.
- **𝔲₀.**
  - Rule A has median 0.158 on the cover. Rule C has median 1.62, close to round 24's u0_med 1.59.
  - Rule C lowers If max from 0.31 to 0.12 and the proved upper bound from 2.90 to 1.69 × 10¹².
  - But its gap is structural: it is 𝔷, not cell size.
    - The upper bound needs 𝔷's upper bound. On seed 1, the triangle bound for K13–K24 exceeds the exact T/K12/K34 part
      by a median factor 1.69 (range 1.19–2.20; zdiag.py).
    - The lower bound has only T, K12 and K34, which give 0.39–0.69 of the upper bound.
    - Under rule C the 𝔷-terms carry the integrand, so refining cells does not move the lower bound. The B&B stops on its
      cell cap; the upper bound stands as proved.
  - **Remedy (not built).** Bound \|Σ_s c_s e^{iθ_s} Z_s\|² by λ_max(⟨Z_s, Z_t⟩)·Σ\|c_s\|² = λ_max/4, from enclosures of
    the 4 × 4 Gram matrix of the Z_s. This removes the triangle bound's factor of up to 2 where the Z_s are
    near-orthogonal, and tightens the upper bound, not just the gap.

## 5. Answers to the coordinator's questions, as applied

**Q1 (forms).** I checked round 24's forms against lem:tl5-hfj-forms (87:9108) and the program.
- The default path is constant (t₁, t₂) per face on a grid (GC −6..6, step 0.25, with GF refinement), with ρ = 1.
- With G0V_ONE=1 and G0V_L0, G0W_L0G = 0, 0.1, 0.3, 1, the program adds exponential v-profiles anchored at the face top
  v_b: the "weight exp(−L0(v_b − v)) on v0⁴, cost L0 in u_0^a" of levelJ.py:1247. These are chosen per face (record onef,
  L_frac).
- These are families per face. They are **not restrictions of a single function on D̄**, but the chapter allows such
  families ("two families of forms along the curves for each face").
- P21X (x-dependent forms, which the chapter does not allow) was off in round 24.
- The program's u0 is chosen pointwise (record u0; median 0.40 in the old run, 1.59 in round 24). Its continuity was not
  checked here.
- The forms used here are of the allowed kind: constant per face piece.

**Q3 (|∂_γ|).** The chapter's exact norm is used.
- The program uses the triangle forms Ddg = Ddv + κ′Ddu (levelJ.py:227) and dgam = dv + κ′√du2.
- zfr is formed with DZ1 (levelJ.py:337), a record constant (2.19 / 1.78, levelJ.py:18). ZT is also a record constant
  (1.41 / 0.93, levelJ.py:718) and DZ2 an estimate (levelJ.py:90).
- Tier 2 encloses 𝔷 and max \|D̂Z\| instead. The triangle bounds for K13–K24 make the latter an upper bound (≤ 3.83 on
  seed 1).

**Q4 (𝔰₁).** Recorded for C3's f, which is not computed in this step:
- 0 < 𝔰₁ ≤ min(𝔰_♭, c_*κ_m/2, 𝔰_θ^Ξ) and 𝔰₁ < 8/(8 + 5k₃^Ξ) (lem:tl5-hfxi-theta (b)), extended to thm:tl5-hfpi4 and
  thm:tl5-hfpi (87:11008–11017).
- Caps: (1, D*) 1.735535883185362319e-4; (2, D*) 5.206607649556086142e-5; D_A from thresholds.json.

**Q2, Q5.** W is the coefficient of 𝔜 in 𝔰_*^Π[𝔜] with the index-Π C_P^v. The rates are read as functions of τ; they are
admissible only once verified on every cell (not done).

## 6. The program's records and what they say about W

Round 24's records (`p24n/levelV_s*_4_*_vq_dDK_w5s.json`) do not carry absolute C_S, C₁, 𝔨_rec or W. They carry log₁₀
ratios against references inside the run. So W_P0 cannot be compared with a program number.
- Two ratios are informative:
  - zatt C1z_over_CS = +1.33 at μ = 10⁻⁵: the C₁ in use, against the run's own unrefined C_S (CS_E), at the supremum;
  - rf CSh_over_CSl = −0.60: round 24's C_S^h against its C_S^l reference.
- Read together, these suggest that **C₁ exceeds C_P⁰ by one to two orders of magnitude at the supremum**. If so, **W is
  set by C₁**, and W_P0^♭ is not the binding part. The reading is indicative only: unweighted suprema, different forms,
  references not pinned.
- That is the main caveat on these numbers. The binding entry of W is probably C₁^Π (letter-dependent; builder B).
- The program's choices agree with the ones made here where they meet:
  - C_S^h leads everywhere (hlead_frac 1.0);
  - t = 0.01 at μ = 10⁻⁵ with rho 1.2575;
  - u0 median 1.59.

## 7. Files (S/rig5w/)

- `tier2.py`, `val_t2.py`, `val_t2_s{1,2}.json`: item 1.
- `cs.py`: items 2–3 (ce0sq, cached in `ce0_cache.json` by exact key; cell_terms; form_v0w0).
- `entry_p0.py`: EntryP0 (face tables, per-piece forms, adaptive refinement, probes).
- `face.py`: adds face_probe_cells_vx.
- `bnbW.py`: ENTRY P0, with options --sflat --rule --Z0 --y0h --nref --rtol --maxcells --maxbb --stall.
- `runq.sh`: sequential runs under the job preamble.
- `diagP0.py`: gap diagnosis.
- Results: `W_s*_P0_*.json` and the logs `q*.log`.
- `BASE.md5`, `base_aud1/`, `pre_aud2/`.

## 8. Cost (measured, one job at a time, nice 19, ≤ 1.5 GB RSS)

| step | cost |
|---|---|
| C_(E,0)² enclosure (K = 2·10⁸) | 20–70 s per (𝔶₀, 𝔶₁), cached |
| cover, 16k cells (order-1 TMK jets, tier 2 through che, closed forms) | 66–151 s |
| 169-form selection | 8–32 s |
| adaptive face tables | 50–430 s, up to 52k cells |
| B&B | 30–250 s |
| a production run | 5–12 min |
| the 8 production runs | ~75 min |

## 9. What is left (for the merge with builder B)

- **C₁^Π and 𝔨_rec^Π providers.** These are letter-dependent and belong to builder B and RIG-LIE. entry_pi.py holds the
  formulas; EntryP0's interface (upper(bx, tr), lower_point, status) is the one to extend.
- **The order-2 Christoffel items:** \|D̂²Z\|, 𝔷′, ‖𝓡̂‖, ‖𝒞_(·1)‖, DZ2, ZT. Then 𝔨_dir and 𝔨_rec's letter-free parts.
- **The Gram-matrix bound for K13–K24.** It tightens 𝔷, which is rule C's slack.
- **The rates.** They are still the program's cached node rates and must be verified admissible on every cell.
- **f under ε_*** (C3), with the 𝔰₁ caps of §5. It needs all of W, not only W_P0^♭.
