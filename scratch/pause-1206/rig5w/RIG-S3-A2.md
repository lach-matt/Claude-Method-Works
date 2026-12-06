# RIG-S3-A2: the letter-free items left by builder A (checkpoints)

Builder RIG-S3A2. Chapter 87 = `research/warp-drive/paper/reader/chapters/87-ten-l5.md`, md5 b6e4459e25082e3e641782b4d72aae68
at 934494d2 and unchanged at HEAD 09f84f32 (copy: `ch87_HEAD.md`; line numbers below are its lines). Engine as `BASE.md5`:
tmk.py 2e5430af, ball.py 379625b6, rhat.py 206050ee, bjet.py b574e018, cells.py 981202bf, cells3.py efc7b11c, che.py 3e46893e.
Builder A's files and JSON results are untouched; every new result has its own file name (suffix `_G`, `_Pi`, `sup_*`, `val_*`).

## 1 Item 1: 𝔷 with the Gram bound for the mixed rotations, and rule C rerun

**Definition (87:5226).** 𝔷 := max_(Z∈Γ) (|Z|² + 4|D̂Z|²)^(1/2), Γ = {T, K₁₂, K₃₄, K₁₃, K₁₄, K₂₃, K₂₄} (87:3980).

**The bound (tier2g.py).** In che's chart the four mixed rotations are K = Σ_s w_s Z_s with |w_s| = 1/4 and phases
e^(i s·φ) (K₁₃ = Σ_s Z_s/4 at φ = 0; the others are the real combinations). With G₀ = (⟨Z_s, Z_t⟩), H₀ = (⟨D̂Z_s, D̂Z_t⟩) at
φ = 0 and M₀ = G₀ + 4H₀, at any φ the Gram matrices are D*M₀D for a diagonal unitary D, so

    |K|² + 4|D̂K|² = w̄ᵀ D*M₀D w ≤ λ_max(M₀) |w|² = λ_max(M₀)/4,     |D̂K|² ≤ λ_max(H₀)/4,

valid for the chapter's quantity at every point and every angle. M₀ commutes with the Klein-four action of the half-turns,
so its eigenvectors are Hadamard vectors, which are exactly the coefficient vectors of K at the 16 orbit angles
φ ∈ {0, π/4, π/2, 3π/4}²: the bound is attained. tier2g.py encloses λ_max(M₀) from above (Weyl: λ_max(mid) + max_i Σ_j rad_ij,
with λ_max(mid) < ν certified by an outward interval Cholesky of the point matrix νI − mid; Gershgorin as the fallback)
and from below by the 16 orbit values (exact coefficients 0, ±1). 𝔷 is then max(the T, K₁₂, K₃₄ terms, the Gram bound),
the triangle bound |K| ≤ Σ|Z_s|/4 kept as a fallback (the minimum of the two is taken). The first version's interval
Cholesky of an interval matrix failed on 12–38 % of small cells (dependency); the Weyl + point-Cholesky version certifies
100 % (the earlier copy is `tier2g_v1.py`).

**Validation (val_g.py, seeds 1, 2; `val_g_s1.json`, `val_g_s2.json`).**
- 180 points per seed (x up to ±0.9995): the trace identity Σ_(a<b)|K_ab|² = R²(e^(−2(P+Q)) + e^(2P) + e^(2Q))
  (lem:tl5-hf-fields (a)) with the program's floats is contained in every enclosure (relative deviation ≤ 9·10⁻¹⁶);
  upper/lower of 𝔷 at a point ≤ 1 + 2·10⁻¹¹ (the bound is attained, to rounding); Cholesky certified on 100 %.
- Gram over triangle for 𝔷 at points: quantiles (0, .1, .5, .9, 1) 0.503 / 0.537 / 0.610 / 0.687 / 0.893 (seed 1),
  0.502 / 0.518 / 0.595 / 0.685 / 0.701 (seed 2); for max|D̂Z| 0.50–0.90 and 0.50–0.70.
- The program's own geometry (progfloat.py = g0's geom.py; |D̂K| from the rotation fields in (x, φ₁, φ₂)), 120 interior
  points × 24 random angles: 0 violations of the upper bounds of 𝔷, max|D̂Z| and |K|²; at the 16 orbit angles the
  program's value over the upper bound is 0.99999999998–1.0000000002 (float differencing), i.e. the bound is the value.
- Random cells of two sizes (12 each, 3×3×3 point grids inside): 0 containment violations for 𝔷, max|D̂Z|, Σ|D̂Z|², Σ|K|²;
  triangle over Gram on cells 1.43–1.92.
- **Finding.** The program's 𝔷 (levelJ.py:337, max((|T|² + 4|DT|²)^½, (Kmax² + 4·DZ1²)^½) with the record constant DZ1)
  is exceeded by the proved upper bound at 2 of 180 seed-1 points (ratio up to 1.022, at |x| = 0.5 and 0.9995), where the
  proved max|D̂Z| is 2.246–2.265 > DZ1 = 2.19: the record's DZ1 is below the true supremum (item 2 gives the proved sup).
  Seed 2: no exceedance (ratio 0.711–0.983). Elsewhere the proved 𝔷 is 0.61–0.96 of the program's.

**Rule C rerun (bnbW2.py = bnbW.py with tier2g in place of tier2; otherwise builder A's settings: rule C, Z0 = 6.7, face
grid 64×32×8, nref 12, maxcells 60000, maxbb 400000, tol 0.02; `qG1.log`, `qG2.log`).** W = sup over D^κ of
μ⁻² e^(φ/2) C_P^(0,Π)(p), the entry PROVED for the stated choices and (1 − 𝔵^Π_q)⁻¹ not included; **the rates are builder A's
FLOAT placeholder, so no W here is a proved value of the theorem's W**.

| case | builder A (triangle 𝔷) [L, U], gap | Gram 𝔷 [L, U], gap | U new/old | run |
|---|---|---|---|---|
| (1, D_A), μ = 10⁻⁵, y^h = 0.01 μ⁻² | [1.286835, 1.691010]·10¹², 31.4 % | [1.224948, 1.324220]·10¹², 8.1 % | 0.783 | stalled at level 5 (upper moved < 0.3 %), 623 s |
| (2, D*), μ = 3·10⁻⁶, y^h = 0.003 μ⁻² | [7.562594, 9.276170]·10¹⁴, 22.7 % | [7.761921, 7.911881]·10¹⁴, 1.9 % | 0.853 | complete (0 hot), 739 s |
| (1, D*), μ = 10⁻⁶, y^h = 0.001 μ⁻² | [1.521760, 2.390688]·10¹⁸, 57.1 % | [1.628990, 2.009401]·10¹⁸, 23.4 % | 0.841 | stopped: the next level would compute 1,039,336 cells > maxbb 400000, 571 s |
| (2, D_A), μ = 3·10⁻⁵, y^h = 0.03 μ⁻² | [3.083002, 4.207639]·10¹⁰, 36.5 % | [3.090298, 3.139908]·10¹⁰, 1.6 % | 0.746 | complete (0 hot), 692 s |

The lower bound L of each run is for that run's own stated choice: the per-piece form SEL is picked by scores that use
the face tables, so the tighter 𝔷 changes SEL, and the two runs bound W for different (equally admissible) choices. A
new L below the old one is therefore not a contradiction; the new choice can have the smaller true value. The upper
bounds compare directly (each is a proved upper bound of W for its own choice, and W's infimum over choices is below both).
Z0 was kept at 6.7 for comparability.

Two cases now close to 2 % (complete: no cell above L(1 + 0.02)); (1, D_A) stalls at 8.1 % (the upper bound moved by
less than 0.3 % in a level, so the remaining gap is not cell size but the face tables' and probes' slack), and (1, D*)
stops on the cell budget at 23.4 % (about 130,000 hot cells, whose children would be 1.04 million), so its gap is cell size. Result files (md5):
`W_s1_A_mu1e-05_P0_CZ6.7_y0.01_r12_G.json` 64c52928, `W_s2_S_mu3e-06_P0_CZ6.7_y0.003_r12_G.json` 9388a940,
`W_s1_S_mu1e-06_P0_CZ6.7_y0.001_r12_G.json` 16a35e0a, `W_s2_A_mu3e-05_P0_CZ6.7_y0.03_r12_G.json` f981e6b7; code tier2g.py
8fe6b2cd (unchanged since 08:50, before every run), bnbW2.py a7419a22, entry_p0.py c3f35333, cs.py d3caea63, face.py
38dd81b6, pw.py b9ab8029, phi.py 82d0cd91, runq2.sh 9ecf2c33; validation val_g.py cca6628f, progfloat.py 4942d178.

## 2 Items 2, 3, 4 and 6: the letter-free order-2 quantities, 𝔨_dir, 𝔨_𝒳, 𝔗, K_rec^r and the 𝔷^υ, λ̄_M, d_K², 𝔨_(γ∥)

HEAD is now 65d7cfdd; chapter 87 is still b6e4459e (same line numbers).

**Definitions used (87 at HEAD).**
- |D̂²Z|, Z ∈ Γ, with 𝔷₂ := 2 max_Z |D̂²Z| (87:4487, 87:6366-6367); 𝔷₁′ := 3(Σ_Γ|D̂Z|²)^½, 𝔷₂′ := 2(Σ_Γ|D̂²Z|²)^½,
  𝔷′ := (𝔷₁′² + 𝔷₂′²)^½ (87:6821).
- ‖𝓡̂‖ and ‖𝒞_(·1)‖: the operator norms on 𝒮_p of Ψ ↦ 𝓡̂Ψ and Ψ ↦ (𝒞_(M1)Ψ)_(M=0..4) (lem:tl5-hf-recovery, 87:4213-4222;
  𝓡̂ of lem:tl5-wg-linear (b), 𝒞_ab of def:tl5-hf-operators); 𝔯₀ := (8/3)‖𝓡̂‖ + √2‖𝒞_(·1)‖ (87:4485), 𝔯_♯ := 2‖𝓡̂‖ +
  ‖𝒞_(·1)‖ (87:6584).
- 𝔨_dir (eq:tl5-hfpi-kdir, 87:10698-10718) and 𝔨_𝒳² (the larger eigenvalue of 87:10715-10716), from eq:tl5-hfpi-dir
  (87:10654-10660); 𝔗(𝔶)² = (s²𝔶₀ + 6s𝔶₁ + 36)/43, s = 1, μ, ν (87:6841-6843).
- 𝔨_tr, 𝔨_T(υ), 𝔨_R(υ), K_♯^υ, K_rec^r = inf_υ K_♯^υ and its closed form, 𝔷₁^υ, 𝔷₂^υ (lem:tl5-hfr-rec, 87:8425-8444);
  𝔨_Γ^υ (lem:tl5-hfr-fam, 87:8550); 𝔨_rec^r := C₁^υ + 𝔷₁^υμ^½C₁^r + 𝔷₂^υμC_S^h + (1 − 𝔰₁^v)⁻¹μ𝔯_♯C_S^h (87:8640).
- Item 6 (87:11054-11055): λ̄_M = R² max(e^(−2(P+Q)), e^(2P), e^(2Q)) = max_(a<b)|K_ab|²; d_K² = Σ_(a<b)|D̂K_ab|²; 𝔨_(γ∥)(β, λ) of
  eq:tl5-hfomega-kgp (87:11055), the larger eigenvalue of [[β𝔨_γ, (βλ(𝔨_γ − 𝔨̃_γ)𝔨_∥)^½], [·, λ𝔨_∥]].

**Enclosures (code).** order2.py (d521eaee): order-2 TMK jets of che's axis-regular chart (cells3.py at order 2); the
mixed rotations through the Gram matrix of the D̂²Z_s exactly as item 1 (|D̂²K|² ≤ λ_max(⟨D̂²Z_s, D̂²Z_t⟩)/4, attained at
the 16 orbit points), the sums Σ_Γ exact (the four mixed K of che's CRE are orthogonal combinations); the operator norms in
a k-orthonormal real frame at φ = 0 (the norms are T²-invariant), σ_max(A) ≤ σ_max(mid) + (‖rad‖₁‖rad‖_∞)^½ with
σ_max(mid)² bounded by tier2g's Weyl/Cholesky bound, and a lower bound ‖Av‖ ≥ (Ball lower end), v the top right singular
vector of mid. lf3.py (93825935): items 3, 4 and 6 from pw.smooth's 0-jets and the tier2g/order2 enclosures; every formula
is nondecreasing in each enclosed ingredient (selftest), so uppers combine from uppers and lowers from lowers; the
item-4 quantities at h := 𝔰₁^v use k_♯(h), 𝔨_tr(h) nondecreasing in h, so a bound at h = 2·10⁻⁴ holds for every
𝔰₁^v ≤ 2·10⁻⁴. K_rec^r is the closed form of 87:8443-8444; υ₀(p), the equaliser 𝔨_T(υ)|T|⁻¹ = 𝔨_R(υ)λ_M^(−1/2), is a
continuous function of p and attains it. dzlo.py (a63ac2fa): a proved LOWER bound of max_Z|D̂Z| (|D̂T|, |D̂K₁₂|, |D̂K₃₄|
and the 16 orbit values of the mixed rotations, exact coefficients). 𝔗: exact rational arithmetic (lf3.T_frak).

**Validation against the program's floats** (val_o2.py 899c84ec: 72 points per seed with h = 10⁻⁴ differences, and
12 cells of two sizes with 3×3×3 point grids; val_o2b.py 5a61515b; val_o2c.py 850dd2af: 480 points per seed).
- Containment at every point, both seeds: ‖𝓡̂‖, ‖𝒞_(·1)‖, HS = |Riem|, |D̂T|, |D̂²T|, 𝔨_dir, 𝔨_𝒳, K_rec^r, λ̄_M,
  𝔨_(γ∥)(1, 1) and 𝔨_(γ∥)(3, 0.2) (72 + 480 points; relative deviation ≤ 4·10⁻⁸ for the norms, which come from a float
  SVD, ≤ 9·10⁻¹⁵ for the closed forms); frame orthonormality to 4·10⁻¹²; identities K_♯^1 = 𝔨_♯K_rec and K_♯^(υ₀) =
  K_rec^r to rounding at every point.
- Σ|D̂Z|², Σ|D̂K|², max|D̂²Z| against central differences of the program's rotation fields: contained at all 48 interior
  points of each seed. Σ|D̂²Z|² and Σ|D̂²K|²: 48/48 (seed 1); 47/48 (seed 2) at the 10⁻⁵ tolerance, the one point off by
  1.5·10⁻⁵. val_o2b settles it: the difference reference's deviation from the enclosure's centre is 2.36·10⁻⁴, 5.91·10⁻⁵,
  1.50·10⁻⁵, 3.96·10⁻⁶ at h₂ = 4, 2, 1, 0.5 ·10⁻⁴ (ratio ≈ 4 per halving, the O(h²) truncation), and the Richardson value
  from h₂ = 10⁻⁴, 2·10⁻⁴ deviates by 3.0·10⁻⁷ against an enclosure of relative width 1.9·10⁻⁹: the reference converges
  to the enclosure, so the miss was the difference quotient's truncation, not the enclosure.
- Cells: 0 violations over 28 names at both sizes. The order-2 widths are large on coarse cells (median relative width of
  ‖𝓡̂‖ 0.60-0.76 at dt = 1/32, 0.15-0.19 at dt = 1/128), so suprema of order-2 quantities need fine covers.

**Comparisons with the program at points** (ratio program/proved upper; < 1 means the program's number is below a proved
upper bound, i.e. not shown conservative; against the proved LOWER bound < 1 means provably too small).

| quantity | program | seed 1 (72 / 480 points) | seed 2 (72 / 480 points) |
|---|---|---|---|
| max_Z \|D̂²Z\| | DZ2 = HS·max(nX, Kmax), levelJ.py:90 | 1.003-3.31 / **0.753**-3.33 | 1.73-3.49 / 1.72-3.40 |
| 𝔷′ | levelJ.py:757 with ZT, DZ1, DZ2 | 1.37-4.12 / 1.44-3.83 | 1.29-3.59 / 1.28-3.63 |
| 𝔷₁′ | 3(ZT² + 6DZ1²)^½ | 1.18-1.91 | 1.13-1.53 |
| 𝔷₂′ | 2√7·DZ2 | 1.43-4.88 | 2.37-5.42 |

**Finding (PROVED, val_o2c).** At 3 of the 480 seed-1 points the program's DZ2 = HS·max(nX, Kmax) is below the proved
LOWER bound of max_Z|D̂²Z| (ratio down to 0.753): DZ2 is not an upper bound of |D̂²Z| pointwise. The program's 𝔷′ is
still above the proved upper bound of 𝔷′ at every one of the 1,104 points (its 𝔷₁′ part, formed with the record constants,
carries it). Locations and membership of D^κ: section 2b (val_o2d.py).

**Suprema over D^κ, order 1** (supbb.py 458c1ed6, tier2g at order 1, 16³ initial cover, tol 0.002, dzlo's lower bound
for max|D̂Z|; [L, U] PROVED: U the largest cell upper bound over a cover of D^κ, L a lower bound at a point provably in D^κ).

| case | \|D̂T\| (program ZT) | max_Z\|D̂Z\| (program DZ1) | 𝔷 | \|T\| |
|---|---|---|---|---|
| (1, D_A) | [0.324751, 0.325231] (1.41) | [2.13725, 2.13993] (2.19) | [12.0536, 12.0665] | [1.01024, 1.01125] |
| (2, D_A) | [0.191914, 0.192118] (0.93) | **[1.95695, 1.95824] (1.78)** | [12.0566, 12.0721] | [0.996357, 0.996363] |
| (1, D*) | [1.32496, 1.32790] (1.41) | **[2.51537, 2.51618] (2.19)** | [12.0439, 12.0667] | [1.02394, 1.02535] |
| (2, D*) | [0.922138, 0.924515] (0.93) | **[2.17268, 2.17948] (1.78)** | [12.0468, 12.0696] | [0.996351, 0.996940] |

Upper bounds over the same covers: Σ_Γ|D̂Z|² ≤ 14.742, 13.560, 22.580, 18.738; Σ_(a<b)|K_ab|² ≤ 413.10, 413.17, 413.11,
413.17; λ̄_M ≤ 137.72, 137.81, 137.72, 137.75; |D̂∂_γ| ≤ 0.43445, 0.33654, 1.4252, 0.84380 (same case order).

**Findings (PROVED).**
- The record constant DZ1 (levelJ.py:18, used at 99, 102, 291, 337, 739, 749, 757, 1118) is not a supremum of
  max_Z|D̂Z| over D^κ in three of the four cases: the proved lower bound exceeds it in (2, D_A) (1.957 > 1.78), (1, D*)
  (2.515 > 2.19) and (2, D*) (2.173 > 1.78). In (1, D_A) it holds (sup ≤ 2.140 < 2.19). val_o2c also finds proved
  lower bounds above DZ1 at 5 of 480 seed-1 and 15 of 480 seed-2 chart points (largest 2.321 and 1.976).
- ZT (levelJ.py:718) is a valid upper bound of |D̂T| in all four cases, with a thin margin in (2, D*) (U = 0.9245 < 0.93).
- The program's 𝔷₁′ = 3(ZT² + 6DZ1²)^½ is nevertheless a valid upper bound of 𝔷₁′ = 3(Σ|D̂Z|²)^½ over D^κ in all four
  cases: Σ|D̂Z|² ≤ 14.74, 22.58 (seed 1) against ZT² + 6DZ1² = 30.77, and ≤ 13.56, 18.74 (seed 2) against 19.875 (the
  (2, D*) margin is 6 %).

**𝔗 (Tfrak.json, PROVED: exact rationals, outward to doubles).** 𝔶₀ = μ⁻² (or y^h = the case's fraction of μ⁻²), 𝔶₁ = μ⁻¹:

| case (μ, y^h/μ⁻²) | 𝔗, s = 1, 𝔶₀ = μ⁻² | s = 1, 𝔶₀ = y^h | s = μ, 𝔶₀ = μ⁻² | s = μ, 𝔶₀ = y^h |
|---|---|---|---|---|
| (1, D_A) (10⁻⁵, 0.01) | 15250.31455 | 1529.554092 | 1 | 0.98842134 |
| (2, D_A) (3·10⁻⁵, 0.03) | 5083.743235 | 883.0887829 | 1 | 0.98865659 |
| (1, D*) (10⁻⁶, 0.001) | 152499.0278 | 4836.873957 | 1 | 0.98831546 |
| (2, D*) (3·10⁻⁶, 0.003) | 50833.31428 | 2792.570581 | 1 | 0.98833899 |

(s = ν: e.g. ν = 10⁻³ at μ = 10⁻⁶ gives 152.958 and 12.7917.)

**Item 4, the letter-free parts of 𝔨_rec.** K_rec^r(p), K_♯^υ, 𝔨_Γ^υ, 𝔷₁^υ, 𝔷₂^υ (lf3.item4 at υ = 1 and at υ₀(p)) and
𝔯_♯ are enclosed per cell and validated above. At the 144 val_o2 points: υ₀ ∈ [0.0040, 0.344]; at υ₀, 𝔨_Γ^υ is 1.08-1.64
times its υ = 1 value, 𝔷₁^υ 1.13-7.10 times and 𝔷₂^υ 1.06-5.98 times, while K_♯^υ falls from 𝔨_♯K_rec to K_rec^r. The
choice is free in the chapter (any υ > 0, the same υ in all four terms of 87:8640); the entry (item 5) takes υ₀(p), since
the 𝔷^υ terms carry μ^½ and μ. The program's lDJ (levelJ.py:884-892) uses K_rec^r too (K_ = KRR). The letters in
𝔨_rec are C₁^υ's 𝔞_𝔄^υ and α_𝔄, C_S^h's rates, and 𝔰₁^v.

**Item 6.** λ̄_M (= the program's Kmax²) and d_K² (order2 'sumDK2') are enclosed and contained at every point;
𝔨_(γ∥)(β, λ) (lf3.kgp) is contained at every point and is 0.78-0.92 of the triangle form β𝔨_γ + λ𝔨_∥ at (1, 1) and
0.57-0.81 at (3, 0.2).

### 2b Where the program's constants fail, and the order-2 suprema for (2, D*)

**val_o2d.py (87a3d515; val_o2d_s1.json 0bf36efa, val_o2d_s2.json 4b63288b).** The val_o2c points located, with
membership of D^κ (face.Domain.flags, 'sure' = provably inside):
- Program DZ2 below the proved LOWER bound of max_Z|D̂²Z| (seed 1; seed 2 has none):
  (t, σ, x) = (−0.1414, 0.2034, −0.9995), **in D_A** (and D*): DZ2 1.02788 < 1.04079;
  (0.7071, −0.1944, 0.98), in D* only: 2.03616 < 2.35191; (0.7071, −0.1944, 0.9995), in D* only: 1.78539 < 2.37113.
  So the program's DZ2 = HS·max(nX, Kmax) is provably not an upper bound of max_Z|D̂²Z| in both seed-1 cases. Its 𝔷′
  stays conservative at these points (above).
- Proved lower bound of max_Z|D̂Z| above DZ1: seed 1, 5 points, one in D* (2.2011 at (0.7071, 0.2034, −0.8)) and four
  outside both domains (t = 0.99); seed 2, 15 points, 5 in D_A (up to 1.8787) and 13 in D* (up to 1.9763). This agrees
  with the suprema of section 2.

**Order-2 suprema, (2, D*)** (supbb.py at order 2, 16 × 8 × 8 initial cover (8³ cells fail the chart's TMK range: the
log in t_of_u_jet), tol 0.05, 2,480 cells computed, 1,611 s; stopped on the cell budget, so the gaps are cell size;
`sup_s2_S_o2.json` 74dbaf01, table `sup_s2_S_o2.npz` 7cc54020, h = 2·10⁻⁴). PROVED enclosures of the suprema over D*:

| quantity | [L, U] |
|---|---|
| max_Z \|D̂²Z\| | [16.9707, 27.3468] |
| 𝔷′ | [42.8529, 66.8287] |
| ‖𝓡̂‖ | [9.47914, 55.3884] |
| ‖𝒞_(·1)‖ | [9.38468, 35.3096] |
| 𝔯_♯ | [28.3430, 146.086] |
| \|Riem\| (HS) | [18.3791, 32.5934] |
| \|D̂²T\| | [5.24920, 7.87903] |

All seven lower bounds sit at one point, (0.90625, −0.0625, 0.9375), the end of D* in t. Upper bounds over the final
cover (coarser; for the table): 𝔷₁′ ≤ 14.764, 𝔷₂′ ≤ 65.852, Σ|D̂K|² = d_K² ≤ 23.997, Σ|D̂²K|² ≤ 1022.0, 𝔷₁^(υ₀) ≤ 32.02,
𝔷₂^(υ₀) ≤ 160.42, K_rec^r ≤ 3.0916, 𝔨_Γ^(υ₀) ≤ 8.848. val_o2e.py (fcf2f652; val_o2e_s2_S.json 9738d47f): at that point the
program gives HS 18.37907 (the proved lower bound, to 9 digits), DZ2 30.03 and 𝔷′ 159.5, both above the proved lower
bounds there. The table is the lookup of 𝔷′, 𝔯_♯ and 𝔷^υ for item 5; seed 1's table (needed for (1, ·)) is not built
(about 30 minutes per table at this cover).

## 3 Item 5: EntryPi, the entry with index Π, with providers for the letters

**What it computes** (entry_pi2.py c598e160, on builder A's EntryP0: the same cover, per-piece forms SEL and face-table
machinery). Per cell C of the chart, an upper bound, valid at every point p of C ∩ D^κ, of

    E(p) = (1 − 𝔵^Π_q)⁻¹ max(g₁C_S^(h,Π), C_S^(f,Π), C₁^Π, 𝔨_rec^Π),     𝔵^Π_q = 𝔵^ψ_q + 𝔰₁(1 − 𝔵^ψ_q)

(def:tl5-hfpi-constants, 87:10914), with
- C₁^Π (eq:tl5-hfpi-c1, 87:10820-10829) at the families of one word, n = 1, with 𝔩^Θ (87:10833-10838) and 𝔩^Π (87:10779-10781),
  k₁^(D,r) = K_rec^r and k₁^r = K_rec^r(1 + μ^½𝔷′) + (1 − 𝔰₁^v)⁻¹(μ^½𝔯_♯ + α_𝔄^(N−1,μ)) (lem:tl5-hfr-face, 87:8501-8502), and
  𝔞_𝔄(𝔚) ≤ (43n/2)^½ α_𝔄^(N−1,μ) (87:6909); with that bound the integrand does not depend on the word, so C₁^Π = C₁^Π({B}).
- 𝔨_rec^Π = C₁^(υ,Π) + 𝔷₁^υμ^½C₁^Π + 𝔷₂^υμC_S^(h,Π) + (1 − 𝔰₁^v)⁻¹μ𝔯_♯C_S^(h,Π) (87:8640 with index Π through 87:10914), at
  υ = υ₀(p). At υ₀, 𝔨_T|T|⁻¹ = 𝔨_Rλ_M^(−1/2) = K_♯^(υ₀) = K_rec^r, so 𝔨_Γ^(υ₀) = √7 K_rec^r exactly and both weights of
  𝔞_𝔄^υ(Γ) are K_rec^r, 𝔞_𝔄^(υ₀)(Γ) = K_rec^r 𝔞_𝔄(Γ) ≤ K_rec^r (301/2)^½ α_𝔄; the replacements of 87:10838-10843 are then
  43^½ 𝔨_Γ^υ/K_♯^υ = 301^½ and 𝔞_𝔄(Γ), i.e. **C₁^(υ₀,Π)(Γ)(p) = K_rec^r(p) · C₁^Π[n = 7](p)**.
- The stated choices beyond builder A's: ℓ_γ = 0 (forms constant per face); 𝔲₁ := s_u((𝔨_dir + μ𝔨₂′)/(μ𝔨₂′))^½, a positive
  continuous function (s_u from a float scan over 2^−6 … 2^12; any value is valid; the runs picked 256); υ = υ₀(p);
  h = 2·10⁻⁴ for 𝔰₁^v in 𝔨_♯, 𝔨_tr (valid for every 𝔰₁^v ≤ 2·10⁻⁴, by monotonicity; RIG-LIE's four caps of 𝔰₁ are all below).
- Letter-free ingredients, all PROVED enclosures: ∂_γ, ∂_γ^1, 𝔨_dir, 𝔨_𝒳, K_rec^r (lf3.py), |D̂∂_γ| (tier2g), 𝔨₂′, 𝔨₂^j
  (cs.py's formulas), 𝔷′ and 𝔯_♯ at face points and 𝔷₁^(υ₀), 𝔷₂^(υ₀), 𝔯_♯ at p from the lookup table of section 2b (each
  query cell takes the maximum over the table cells it meets; valid at its points in D^κ, which the table covers).
- Every formula is nondecreasing in each ingredient (selftest, passed), so upper bounds compose.

**The provider interface** (how RIG-LIE plugs in). `Provider(name, status, source, scalar=(up, lo))` or
`Provider(name, status, source, cells=f)` with `f(bx) -> (up, lo)` arrays over cells (bx of shape (n, 3, 2) in che's
chart (t, σ, x)); `status` is 'PROVED' or 'FLOAT'. EntryPi takes `prov = dict(s1=…, xpsi=…, xpsiq=…, alphaA=…, varpi=…)`:
- `s1`: an upper bound of both 𝔰₁ and 𝔰₁^v (it enters (1 − 𝔰₁)⁻¹ in 𝔩^Θ, 𝔵^Π, 𝔵^Π_q and (1 − 𝔰₁^v)⁻¹ in k₁^r and 𝔨_rec);
  scalar. The tables additionally need 𝔰₁^v ≤ 2·10⁻⁴.
- `xpsi`, `xpsiq`: 𝔵^ψ and 𝔵^ψ_q; scalar.
- `alphaA`: α_𝔄^(N−1,μ), scalar or per cell; `varpi`: ϖ′ = 6(2μΛ₁)² + 36(4μΛ₁ + 2μ^(3/2)Λ₂)² (87:6480), scalar or per cell.
A run with proved letters is

    prov = dict(s1=Provider('s1', 'PROVED', src, scalar=(s_up, s_lo)), xpsi=…, xpsiq=…, alphaA=…, varpi=…)
    E = entry_pi2.EntryPi(bg, dom, (64, 32, 8), seed, mu_dec, sflat, prov, 'sup_s2_S_o2.npz', h='2e-4', rule='C', …)

or from the command line, bnbW3.py (c736b220) with ENTRY Pi; its stub options --alpha, --varpi, --xpsi build FLOAT
providers (stub_providers), and a PROVED run replaces that one call. **Status rule:** the entry's status is PROVED only if
every provider is PROVED, otherwise FLOAT; bnbW3 writes `status_providers` and `W_status` into the JSON and prints
"[W FLOAT: formed from FLOAT providers]" in the RESULT line. W is FLOAT in any case while the rates are builder A's FLOAT
placeholder (W_status says so). Per-cell `xpsi`, `xpsiq`, `s1` are not supported (scalars enter the face tables once).
**For the Ω constants**, `EntryPi.cs_upper(bx, tr)` returns the per-cell upper bounds of C_S^(f,Π) and C_S^(h,Π), which
bound C_S^(f,Ω) and C_S^(h,Ω).

**The wiring test, (2, D*), μ = 3·10⁻⁶, y^h = 0.003μ⁻², rule C, Z0 = 6.7, face 64×32×8, nref 12 (builder A's settings),
FLOAT stubs:** 𝔰₁ = 5.2066·10⁻⁵ (RIG-LIE's cap), 𝔵^ψ = 𝔵^ψ_q = 0.80 (G0x's 𝔵^z), α_𝔄 = 1, ϖ′ = 10⁻⁶ (stand-ins).
- Smoke run (maxbb 4,000; `W_s2_S_mu3e-06_Pi_smoke_maxbb4000.json` 9d12831f): level-0 lower bound 5.457264·10⁸ =
  5.0002 × the P0 run's level-0 1.091396·10⁸, i.e. the factor (1 − 𝔵^Π_q)⁻¹ at the stubs: the providers reach the entry.
- Full run (maxbb 400,000; `W_s2_S_mu3e-06_Pi_CZ6.7_y0.003_r12_G_a1.0_w1e-6.json` e6d401a7, copy `…_x0.8.json`; 1,509 s):
  **W ∈ [3.742688·10¹⁵, 7.600043·10¹⁶], FLOAT** (formed from FLOAT providers and FLOAT rates), stopped on the budget.
  The P0 run of section 1 (same case, same rates) gave [7.761921, 7.911881]·10¹⁴.
- Top-cell terms (the cell carrying the upper bound): C_S^(f,Π) 0.00466, g₁C_S^(h,Π) 0.00598, C₁^Π 0.0517,
  C₁^(υ₀,Π) 0.1382, 𝔨_rec^Π 0.1403, entry 0.7013 = 𝔨_rec^Π/(1 − 𝔵^Π_q); at p: K_rec^r 1.965, 𝔷₁^(υ₀) 22.7, 𝔷₂^(υ₀) 67.6, 𝔯_♯ 41.8.
  So 𝔨_rec^Π, through C₁^(υ₀,Π) = K_rec^r C₁^Π[n = 7], is the largest term, 23 times the C_S terms.
- The gap (19.3) is not cell size: the lower bound uses only C_P^(0,Π) (builder A's lower_point) divided by (1 − 𝔵^Π_q);
  no lower bound of C₁^Π or 𝔨_rec^Π is formed (that needs lower bounds of the face suprema). The upper bound is the number
  that matters for the theorem.
- At the stubs the 𝔩 factors carry (43n)^½ 𝔵^ψ/(1 − 𝔵^ψ) = 69.4 (n = 7, 𝔵^ψ = 0.8): 𝔵^ψ is the letter that decides the
  size of C₁^Π and 𝔨_rec^Π; the sensitivity run (𝔵^ψ = 𝔵^ψ_q = 0.12) is in section 3b.

### 3b Sensitivity to 𝔵^ψ

Same case and settings with 𝔵^ψ = 𝔵^ψ_q = 0.12 (a stand-in; the JSON's provider source string still names G0x's value,
which it is not for (2, D*)), maxbb 200,000 (`qPi2.log`; `W_s2_S_mu3e-06_Pi_CZ6.7_y0.003_r12_G_a1.0_w1e-6_x0.12.json`
22baa429; s_u = 16): **W ∈ [8.506110·10¹⁴, 4.502737·10¹⁵], FLOAT** (gap 4.29, budget). Top-cell terms: C_S^(f,Π) 0.00466,
g₁C_S^(h,Π) 0.00598, C₁^Π 0.0132, C₁^(υ₀,Π) 0.0360, 𝔨_rec^Π 0.0366, entry 0.04155. Against 𝔵^ψ = 0.8 the upper bound falls by
a factor 16.9 and 𝔨_rec^Π is still the largest term (6.1 times the C_S terms); the upper bound is 5.7 times the P0 run's
7.911881·10¹⁴ (which excludes (1 − 𝔵^Π_q)⁻¹). The canonical file name holds the 𝔵^ψ = 0.8 run (e6d401a7, identical to
`…_x0.8.json`).
