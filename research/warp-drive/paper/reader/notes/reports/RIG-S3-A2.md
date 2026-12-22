# RIG-S3-A2: report of the second letter-free builder of stage S3 (W)

Builder RIG-S3A2, for the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum
Spacetimes". Chapter 87 = `research/warp-drive/paper/reader/chapters/87-ten-l5.md`, md5 b6e4459e25082e3e641782b4d72aae68
at the brief's HEAD 934494d2, at 09f84f32 and at today's HEAD 65d7cfdd (line numbers below are those of that text; copy
`rig5w/ch87_HEAD.md`). All work is under `S/rig5w/` (S = this session's scratchpad); no repository file was edited,
nothing was committed, builder A's files and JSON results are untouched (every new result has its own file name). The
checkpoints are `S/rig5w/RIG-S3-A2.md` §1 (item 1), §2 and §2b (items 2, 3, 4, 6), §3 (item 5) and §3b (the sensitivity
run).

Engine, as `rig5w/BASE.md5` (the RIG-AUD2-fixed files of rig3f/): tmk.py 2e5430af, ball.py 379625b6, rhat.py 206050ee,
with bjet.py b574e018, cells.py 981202bf, cells3.py efc7b11c, che.py 3e46893e.

**Status words.** PROVED: an outward-rounded interval enclosure (TMK/Ball arithmetic) of the chapter's quantity, for
every point stated; for a supremum, [L, U] with U the largest cell upper bound over a cover of D^κ and L a lower bound
at a point provably in D^κ. FLOAT: anything formed from a float or a placeholder: the program's numbers, the stub
letters, and **every W in this report**, since all of them are formed with builder A's FLOAT placeholder rates, and the
item-5 W also with FLOAT letters.

## 1 Summary

1. **Item 1 (done, PROVED bound).** The triangle bound for K₁₃-K₂₄ in 𝔷 is replaced by the Gram bound
   |K|² + 4|D̂K|² ≤ λ_max(G₀ + 4H₀)/4, valid at every angle and attained at the 16 orbit points (upper/lower ≤ 1 +
   2·10⁻¹¹). Rule C rerun in all four cases: the upper bound of W falls to 0.75-0.85 of builder A's; gaps 8.1 %, 1.9 %,
   23.4 %, 1.6 % (table in §2). The W figures are FLOAT (rates).
2. **Item 2 (PROVED enclosures).** |D̂²Z|, 𝔷′, ‖𝓡̂‖, ‖𝒞_(·1)‖, 𝔯_♯ are enclosed on cells (order2.py), validated against
   the program's floats at 1,104 points and on 24 cells, and their suprema over D* for seed 2 are enclosed. Order-1
   suprema (|D̂T|, max|D̂Z|, 𝔷, |T|) are enclosed in all four cases.
3. **Findings about the program's constants (PROVED).** DZ1 (levelJ.py:18) is not a supremum of max_Z|D̂Z| in three of
   the four cases; DZ2 = HS·max(nX, Kmax) (levelJ.py:90) is provably below max_Z|D̂²Z| at three seed-1 points, one in
   D_A; ZT (levelJ.py:718) holds in all four cases (thinly in (2, D*)); the program's 𝔷₁′ and 𝔷′ nevertheless stay above
   the proved bounds wherever tested and, for 𝔷₁′, over D^κ.
4. **Items 3, 4, 6 (PROVED enclosures).** 𝔨_dir, 𝔨_𝒳, 𝔗, K_rec^r, 𝔨_Γ^υ, 𝔷₁^υ, 𝔷₂^υ, λ̄_M, d_K², 𝔨_(γ∥) enclosed, each
   contained at every test point (relative deviation from the program ≤ 9·10⁻¹⁵ for the closed forms); 𝔗 exactly.
5. **Item 5 (wiring tested; W FLOAT).** EntryPi forms (1 − 𝔵^Π_q)⁻¹ max(g₁C_S^(h,Π), C_S^(f,Π), C₁^Π, 𝔨_rec^Π) with the
   letter-free parts PROVED and five providers for the letters. With FLOAT stubs on (2, D*): W ∈ [3.742688·10¹⁵,
   7.600043·10¹⁶], **FLOAT**; 𝔨_rec^Π (through C₁^(υ₀,Π) = K_rec^r C₁^Π[n = 7]) is the largest term, and 𝔵^ψ decides its
   size.

## 2 Item 1: 𝔷 with the Gram bound, rule C rerun

𝔷 := max_(Z∈Γ)(|Z|² + 4|D̂Z|²)^½ (87:5226), Γ = {T, K₁₂, K₃₄, K₁₃, K₁₄, K₂₃, K₂₄} (87:3980). In che's chart each mixed
rotation is K = Σ_s w_sZ_s with |w_s| = 1/4; with M₀ = G₀ + 4H₀ (the Gram matrices of the Z_s and D̂Z_s at φ = 0) the
Gram matrices at any φ are D*M₀D, D diagonal unitary, so |K|² + 4|D̂K|² ≤ λ_max(M₀)/4 at every point and angle; M₀
commutes with the Klein-four action, so the bound is attained at the 16 orbit angles. tier2g.py (8fe6b2cd) encloses
λ_max(M₀) from above by Weyl plus a certified point Cholesky (100 % certified; the first, interval-Cholesky version
failed on 12-38 % of small cells and is kept as tier2g_v1.py) and from below by the orbit values. Validation (val_g.py
cca6628f): the trace identity of lem:tl5-hf-fields (a) contained at 180 points per seed (deviation ≤ 9·10⁻¹⁶); 0
violations against the program's geometry over 120 points × 24 angles, and the program's value equals the bound at the
orbit angles (to 2·10⁻¹⁰); 0 violations on 24 cells. Gram/triangle for 𝔷 at points: 0.50-0.89.

| case | builder A (triangle) [L, U], gap | Gram 𝔷 [L, U], gap | U new/old | run | status |
|---|---|---|---|---|---|
| (1, D_A), μ = 10⁻⁵ | [1.286835, 1.691010]·10¹², 31.4 % | [1.224948, 1.324220]·10¹², 8.1 % | 0.783 | stalled (upper moved < 0.3 %/level) | FLOAT (rates) |
| (2, D*), μ = 3·10⁻⁶ | [7.562594, 9.276170]·10¹⁴, 22.7 % | [7.761921, 7.911881]·10¹⁴, 1.9 % | 0.853 | complete | FLOAT (rates) |
| (1, D*), μ = 10⁻⁶ | [1.521760, 2.390688]·10¹⁸, 57.1 % | [1.628990, 2.009401]·10¹⁸, 23.4 % | 0.841 | cell budget | FLOAT (rates) |
| (2, D_A), μ = 3·10⁻⁵ | [3.083002, 4.207639]·10¹⁰, 36.5 % | [3.090298, 3.139908]·10¹⁰, 1.6 % | 0.746 | complete | FLOAT (rates) |

W here is sup over D^κ of μ⁻²e^(φ/2)C_P^(0,Π) without (1 − 𝔵^Π_q)⁻¹; the entry is PROVED for the stated choices, and [L,
U] is a proved enclosure of the supremum of the function as formed with the placeholder rates, so as a value of the
theorem's W each figure is FLOAT. Each L is for its own run's per-piece choice SEL (picked by scores that use the face
tables), so an L below builder A's is not a contradiction; the U compare directly. Finding (PROVED): the program's 𝔷
(levelJ.py:337, with DZ1) is exceeded by the proved upper bound at 2 of 180 seed-1 points (ratio up to 1.022).

## 3 Item 2: the order-2 quantities

Definitions: max_Z|D̂²Z| with 𝔷₂ := 2 max_Z|D̂²Z| (87:4487, 6366-6367); 𝔷₁′, 𝔷₂′, 𝔷′ (87:6821); ‖𝓡̂‖, ‖𝒞_(·1)‖ the
operator norms on 𝒮_p of lem:tl5-hf-recovery (87:4213-4222); 𝔯₀ (87:4485), 𝔯_♯ := 2‖𝓡̂‖ + ‖𝒞_(·1)‖ (87:6584).

Method (order2.py d521eaee): order-2 TMK jets in che's axis-regular chart; the mixed rotations through the Gram matrix of
the D̂²Z_s as in item 1; the Σ_Γ exact; the operator norms in a k-orthonormal real frame at φ = 0 (T²-invariant), with
σ_max(A) ≤ σ_max(mid) + (‖rad‖₁‖rad‖_∞)^½, σ_max(mid)² bounded by tier2g's Weyl/Cholesky bound, and a lower bound from
the top singular vector of mid. dzlo.py (a63ac2fa) adds a proved lower bound of max_Z|D̂Z|.

Validation (val_o2.py 899c84ec, val_o2b.py 5a61515b, val_o2c.py 850dd2af): ‖𝓡̂‖, ‖𝒞_(·1)‖, |Riem|, |D̂T|, |D̂²T|
contained at all 72 + 480 points per seed; Σ|D̂Z|², Σ|D̂K|², max|D̂²Z| against central differences of the program's
rotation fields contained at all interior points; Σ|D̂²Z|², Σ|D̂²K|² at 48/48 (seed 1) and 47/48 (seed 2) at tolerance
10⁻⁵, the one miss (1.5·10⁻⁵) shown by val_o2b to be the differencing: the deviation falls as h² (2.36·10⁻⁴, 5.91·10⁻⁵,
1.50·10⁻⁵, 3.96·10⁻⁶ at h₂ = 4, 2, 1, 0.5 ·10⁻⁴) and the Richardson value deviates by 3.0·10⁻⁷; frame orthonormality to
4·10⁻¹²; 0 violations over 28 names on 24 cells. Order-2 widths are large on coarse cells (‖𝓡̂‖ median relative width
0.60-0.76 at dt = 1/32, 0.15-0.19 at dt = 1/128).

Comparison with the program (ratio program/proved upper at points; 72 / 480 points per seed):

| quantity | program | seed 1 | seed 2 |
|---|---|---|---|
| max_Z\|D̂²Z\| | DZ2 = HS·max(nX, Kmax) (levelJ.py:90) | 1.003-3.31 / 0.753-3.33 | 1.73-3.49 / 1.72-3.40 |
| 𝔷′ | levelJ.py:757 (ZT, DZ1, DZ2) | 1.37-4.12 / 1.44-3.83 | 1.29-3.59 / 1.28-3.63 |
| 𝔷₁′ | 3(ZT² + 6DZ1²)^½ | 1.18-1.91 | 1.13-1.53 |
| 𝔷₂′ | 2√7 DZ2 | 1.43-4.88 | 2.37-5.42 |

Suprema over D^κ, order 1 (supbb.py 458c1ed6, tier2g, 16³ cover, tol 0.002), all PROVED:

| case | \|D̂T\| (ZT) | max_Z\|D̂Z\| (DZ1) | 𝔷 | \|T\| |
|---|---|---|---|---|
| (1, D_A) | [0.324751, 0.325231] (1.41) | [2.13725, 2.13993] (2.19) | [12.0536, 12.0665] | [1.01024, 1.01125] |
| (2, D_A) | [0.191914, 0.192118] (0.93) | [1.95695, 1.95824] (1.78) | [12.0566, 12.0721] | [0.996357, 0.996363] |
| (1, D*) | [1.32496, 1.32790] (1.41) | [2.51537, 2.51618] (2.19) | [12.0439, 12.0667] | [1.02394, 1.02535] |
| (2, D*) | [0.922138, 0.924515] (0.93) | [2.17268, 2.17948] (1.78) | [12.0468, 12.0696] | [0.996351, 0.996940] |

Upper bounds over the same covers (PROVED), case order as above: Σ_Γ|D̂Z|² ≤ 14.742, 13.560, 22.580, 18.738;
Σ_(a<b)|K_ab|² ≤ 413.10, 413.17, 413.11, 413.17; λ̄_M ≤ 137.72, 137.81, 137.72, 137.75; |D̂∂_γ| ≤ 0.43445, 0.33654,
1.4252, 0.84380.

Suprema over D*, order 2, seed 2 (supbb.py at order 2, 16 × 8 × 8 cover, 2,480 cells, stopped on the cell budget, so the
gaps are cell size), PROVED: max_Z|D̂²Z| ∈ [16.9707, 27.3468]; 𝔷′ ∈ [42.8529, 66.8287]; ‖𝓡̂‖ ∈ [9.47914, 55.3884];
‖𝒞_(·1)‖ ∈ [9.38468, 35.3096]; 𝔯_♯ ∈ [28.3430, 146.086]; |Riem| ∈ [18.3791, 32.5934]; |D̂²T| ∈ [5.24920, 7.87903]. All
lower bounds sit at (t, σ, x) = (0.90625, −0.0625, 0.9375), the end of D* in t, where the program gives |Riem| 18.37907
(equal to the proved lower bound to 9 digits), DZ2 30.03 and 𝔷′ 159.5 (above the proved lower bounds). The per-cell
bounds are kept as the lookup table `sup_s2_S_o2.npz` (h = 2·10⁻⁴). Seed 1's table is not built (about 30 min).

**Findings (PROVED).**
- DZ1 (levelJ.py:18; used at 99, 102, 291, 337, 739, 749, 757, 1118) is not a supremum of max_Z|D̂Z| over D^κ in
  (2, D_A) (proved lower bound 1.95695 > 1.78), (1, D*) (2.51537 > 2.19) and (2, D*) (2.17268 > 1.78); it holds in
  (1, D_A) (sup ≤ 2.13993 < 2.19).
- DZ2 = HS·max(nX, Kmax) (levelJ.py:90) is below the proved lower bound of max_Z|D̂²Z| at (−0.1414, 0.2034, −0.9995), in
  D_A (1.02788 < 1.04079), and at (0.7071, −0.1944, 0.98) and (0.7071, −0.1944, 0.9995), in D* (2.03616 < 2.35191,
  1.78539 < 2.37113), all seed 1; seed 2 has none of 480 points.
- ZT (levelJ.py:718) bounds |D̂T| in all four cases; in (2, D*) by 0.6 % (U = 0.924515).
- The program's 𝔷₁′ = 3(ZT² + 6DZ1²)^½ bounds 𝔷₁′ over D^κ in all four cases (Σ|D̂Z|² ≤ 14.74, 22.58 against 30.77 for
  seed 1; ≤ 13.56, 18.74 against 19.875 for seed 2), and the program's 𝔷′ is above the proved upper bound of 𝔷′ at all
  1,104 test points (ratio ≥ 1.28). So the program's 𝔷′ was conservative where tested although two of its constants are
  not; over all of D* this is not shown.

## 4 Item 3: 𝔨_dir, 𝔨_𝒳 and 𝔗

𝔨_dir (eq:tl5-hfpi-kdir, 87:10698-10718) and 𝔨_𝒳² (the larger eigenvalue of 87:10715-10716), from ∂_γ^0, ∂_γ^1, ∂_γ^∥,
𝔨_γ, 𝔨̃_γ, 𝔨_(E₁), 𝔨_∥ (eq:tl5-hfpi-dir, 87:10654-10660), tr M⁻¹ and λ_M⁻¹, are enclosed by lf3.item3 (lf3.py 93825935)
from pw.smooth's 0-jets; both are contained at every test point, deviating from the program's floats (levelJ.py 245-255)
by at most 9·10⁻¹⁵ and 4.4·10⁻¹⁶. PROVED.

𝔗(𝔶)² = (s²𝔶₀ + 6s𝔶₁ + 36)/43, s = 1, μ or ν (87:6841-6843), with 𝔶₀ = μ⁻² or the case's y^h, 𝔶₁ = μ⁻¹; exact rationals
rounded outward (Tfrak.json), PROVED:

| case | s = 1, 𝔶₀ = μ⁻² | s = 1, 𝔶₀ = y^h | s = μ, 𝔶₀ = μ⁻² | s = μ, 𝔶₀ = y^h |
|---|---|---|---|---|
| (1, D_A), μ = 10⁻⁵, y^h = 0.01μ⁻² | 15250.31455 | 1529.554092 | 1 | 0.98842134 |
| (2, D_A), μ = 3·10⁻⁵, y^h = 0.03μ⁻² | 5083.743235 | 883.0887829 | 1 | 0.98865659 |
| (1, D*), μ = 10⁻⁶, y^h = 0.001μ⁻² | 152499.0278 | 4836.873957 | 1 | 0.98831546 |
| (2, D*), μ = 3·10⁻⁶, y^h = 0.003μ⁻² | 50833.31428 | 2792.570581 | 1 | 0.98833899 |

(s = ν = 10⁻³ at μ = 10⁻⁶: 152.958 and 12.7917.)

## 5 Item 4: the letter-free parts of 𝔨_rec

K_♯^υ, K_rec^r = inf_υ K_♯^υ (closed form 87:8443-8444, attained at the equaliser υ₀(p)), 𝔨_Γ^υ (87:8550), 𝔷₁^υ, 𝔷₂^υ
(87:8437) and 𝔯_♯ (87:6584), the parts of 𝔨_rec^r (87:8640) that carry no letter, are enclosed per cell (lf3.item4 with
order2.py), at υ = 1 and at υ₀(p), with h = 𝔰₁^v = 2·10⁻⁴: 𝔨_♯(h), 𝔨_tr(h) and every item-4 quantity are nondecreasing
in h, so the bounds hold for every 𝔰₁^v ≤ 2·10⁻⁴ (RIG-LIE's caps of 𝔰₁ are 0.22-1.74·10⁻⁴). PROVED; contained at every
test point, with K_♯^1 = 𝔨_♯K_rec and K_♯^(υ₀) = K_rec^r to rounding. υ₀ ∈ [0.0040, 0.344] at the test points; at υ₀,
𝔨_Γ^υ is 1.08-1.64 times its υ = 1 value, 𝔷₁^υ 1.13-7.10 times, 𝔷₂^υ 1.06-5.98 times, while K_♯^υ falls from 𝔨_♯K_rec to
K_rec^r (the chapter leaves υ free; item 5 takes υ₀, the 𝔷^υ terms carrying μ^½ and μ). Over D* (seed 2): K_rec^r ≤
3.0916, 𝔨_Γ^(υ₀) ≤ 8.848, 𝔷₁^(υ₀) ≤ 32.02, 𝔷₂^(υ₀) ≤ 160.42, 𝔯_♯ ≤ 146.09 (coarse cover; PROVED upper bounds). The
program's lDJ (levelJ.py:884-892) also uses K_rec^r.

## 6 Item 5: EntryPi with providers; the wiring test

entry_pi2.py (c598e160) extends builder A's EntryP0 to

    E(p) = (1 − 𝔵^Π_q)⁻¹ max(g₁C_S^(h,Π), C_S^(f,Π), C₁^Π, 𝔨_rec^Π),     𝔵^Π_q = 𝔵^ψ_q + 𝔰₁(1 − 𝔵^ψ_q)      (87:10914)

with C₁^Π (eq:tl5-hfpi-c1, 87:10820-10829), 𝔩^Θ (87:10833-10838), 𝔩^Π (87:10779-10781), k₁^(D,r) = K_rec^r and
k₁^r = K_rec^r(1 + μ^½𝔷′) + (1 − 𝔰₁^v)⁻¹(μ^½𝔯_♯ + α_𝔄^(N−1,μ)) (87:8501-8502), 𝔞_𝔄(𝔚) ≤ (43n/2)^½α_𝔄 (87:6909; with it
the integrand is the same for every word, so C₁^Π = C₁^Π({B})), and 𝔨_rec^Π = C₁^(υ,Π) + 𝔷₁^υμ^½C₁^Π + 𝔷₂^υμC_S^(h,Π) +
(1 − 𝔰₁^v)⁻¹μ𝔯_♯C_S^(h,Π) (87:8640 through 87:10914). At υ = υ₀(p) both weights equal K_rec^r, so 𝔨_Γ^(υ₀) = √7K_rec^r
and 𝔞_𝔄^(υ₀)(Γ) = K_rec^r𝔞_𝔄(Γ), and by 87:10838-10843 **C₁^(υ₀,Π)(Γ)(p) = K_rec^r(p)·C₁^Π[n = 7](p)**. Stated choices
beyond builder A's: ℓ_γ = 0; 𝔲₁ := s_u((𝔨_dir + μ𝔨₂′)/(μ𝔨₂′))^½ (positive, continuous; s_u = 256 by a float scan, any
value valid); υ = υ₀(p); h = 2·10⁻⁴. Every formula is nondecreasing in each ingredient (selftest passed), so upper
bounds compose.

**Providers.** `Provider(name, status, source, scalar=(up, lo))` or `cells=f`, f(bx) → (up, lo) per cell of che's chart;
status 'PROVED' or 'FLOAT'. The five: `s1` (an upper bound of 𝔰₁ and 𝔰₁^v; scalar), `xpsi` (𝔵^ψ; scalar), `xpsiq`
(𝔵^ψ_q; scalar), `alphaA` (α_𝔄^(N−1,μ); scalar or per cell), `varpi` (ϖ′ = 6(2μΛ₁)² + 36(4μΛ₁ + 2μ^(3/2)Λ₂)², 87:6480;
scalar or per cell). RIG-LIE plugs in by passing PROVED providers to `EntryPi(bg, dom, face_grid, seed, mu_dec, sflat,
prov, table, h='2e-4', …)` or by replacing the `stub_providers` call in bnbW3.py (c736b220). The entry is PROVED only if
every provider is; bnbW3 records `status_providers` and `W_status` in its JSON and prints "[W FLOAT: formed from FLOAT
providers]". W stays FLOAT while the rates are builder A's placeholder. `EntryPi.cs_upper` returns per-cell upper bounds
of C_S^(f,Π) and C_S^(h,Π), which bound C_S^(f,Ω) and C_S^(h,Ω).

**Wiring test, (2, D*), μ = 3·10⁻⁶, y^h = 0.003μ⁻², builder A's settings (rule C, Z0 = 6.7, face 64×32×8, nref 12),
stubs (all FLOAT):** 𝔰₁ = 5.2066·10⁻⁵ (RIG-LIE's cap), 𝔵^ψ = 𝔵^ψ_q = 0.80 (G0x's 𝔵^z), α_𝔄 = 1, ϖ′ = 10⁻⁶.

| run | W [L, U] | status | top-cell terms (C_S^f, g₁C_S^h, C₁^Π, C₁^(υ₀,Π), 𝔨_rec^Π, entry) |
|---|---|---|---|
| smoke, maxbb 4,000 | level 0: L = 5.457264·10⁸ = 5.0002 × the P0 level-0 L (the factor (1 − 𝔵^Π_q)⁻¹) | FLOAT | (level 0 cells inf, as in the P0 run) |
| full, maxbb 400,000, 1,509 s | [3.742688·10¹⁵, 7.600043·10¹⁶], gap 19.3 | **FLOAT** | 0.00466, 0.00598, 0.0517, 0.1382, 0.1403, 0.7013 |
| 𝔵^ψ = 𝔵^ψ_q = 0.12 (stand-in), maxbb 200,000, 1,399 s | [8.506110·10¹⁴, 4.502737·10¹⁵], gap 4.29 | **FLOAT** | 0.00466, 0.00598, 0.0132, 0.0360, 0.0366, 0.04155 |

At the top cell of the full run, K_rec^r = 1.965, 𝔷₁^(υ₀) = 22.7, 𝔷₂^(υ₀) = 67.6, 𝔯_♯ = 41.8: 𝔨_rec^Π, through
C₁^(υ₀,Π) = K_rec^r C₁^Π[n = 7], is 23 times the C_S terms. The 𝔩 factors carry (43n)^½𝔵^ψ/(1 − 𝔵^ψ) (69.4 at n = 7,
𝔵^ψ = 0.8), so 𝔵^ψ is the letter that decides C₁^Π and 𝔨_rec^Π. The gap is not cell size: the lower bound uses only
C_P^(0,Π)/(1 − 𝔵^Π_q); no lower bound of C₁^Π or 𝔨_rec^Π is formed. With 𝔵^ψ = 0.12 the upper bound falls by a factor
16.9, and 𝔨_rec^Π is still the largest term (6.1 times the C_S terms); that upper bound is 5.7 times the P0 run's
7.911881·10¹⁴ (which excludes (1 − 𝔵^Π_q)⁻¹). So once the letters are proved, W for (2, D*) is set by 𝔨_rec^Π, not by
C_S. The sensitivity JSON's provider source string still names G0x's value, which 0.12 is not for (2, D*); the value is
a stand-in.

## 7 Item 6

λ̄_M = R² max(e^(−2(P+Q)), e^(2P), e^(2Q)) (the program's Kmax²), d_K² = Σ_(a<b)|D̂K_ab|² and 𝔨_(γ∥)(β, λ)
(eq:tl5-hfomega-kgp, 87:11054-11055) are enclosed (lf3.py, order2.py) and contained at every test point; PROVED. Over
D^κ: λ̄_M ≤ 137.72, 137.81, 137.72, 137.75 (four cases), d_K² ≤ 23.997 ((2, D*), coarse cover). 𝔨_(γ∥) is 0.78-0.92 of
β𝔨_γ + λ𝔨_∥ at (1, 1) and 0.57-0.81 at (3, 0.2).

## 8 What is left for the letters

- 𝔵^ψ and 𝔵^ψ_q (scalars): they decide C₁^Π and 𝔨_rec^Π through (43n)^½𝔵^ψ/(1 − 𝔵^ψ), and the whole entry through
  (1 − 𝔵^Π_q)⁻¹. RIG-LIE holds no proved K₃ or 𝔵 yet.
- 𝔰₁ (and 𝔰₁^v), scalar: RIG-LIE's caps are conditional on a proved k₃^Ξ < K*; the lookup tables and K_rec^r need
  𝔰₁^v ≤ 2·10⁻⁴ (all four caps satisfy it).
- α_𝔄^(N−1,μ) and ϖ′ (Λ₁, Λ₂): not built anywhere yet; scalar or per-cell providers.
- The rates: builder A's g0c placeholder (FLOAT); no W can be PROVED until they are.
- Not letters, but needed for (1, ·) runs of item 5: seed 1's order-2 lookup table (`supbb.py 1 S 2 16 8 8 0.05 2600`,
  about 30 min). Tighter tables (more cells) would lower 𝔷′ and 𝔯_♯ in 𝔩_J and 𝔨_rec.

## 9 Files and md5 (8 hex digits; S/rig5w/)

Chapter and references: ch87_HEAD.md b6e4459e (= chapter 87 at 934494d2, 09f84f32, 65d7cfdd), BASE.md5 7a62c802,
S/pgrd25/levelJ.py f8fc0999 (read only).

Engine (= BASE.md5): tmk.py 2e5430af, ball.py 379625b6, rhat.py 206050ee, bjet.py b574e018, cells.py 981202bf,
cells3.py efc7b11c, che.py 3e46893e.

Builder A's code used, unchanged: entry_p0.py c3f35333, entry_pi.py 308d55fb, cs.py d3caea63, face.py 38dd81b6, pw.py
b9ab8029, phi.py 82d0cd91, bnbW.py 4f4adab4, rnew.py 669fb5d3, tier2.py 730c6045.

Mine (no code file changed after the runs that cite it): tier2g.py 8fe6b2cd (tier2g_v1.py f41efb3a, superseded),
order2.py d521eaee, dzlo.py a63ac2fa, lf3.py 93825935, supbb.py 458c1ed6, entry_pi2.py c598e160, bnbW2.py a7419a22,
bnbW3.py c736b220, progfloat.py 4942d178 (the program's float geometry, as g0's geom.py), val_g.py cca6628f, val_o2.py
899c84ec, val_o2b.py 5a61515b, val_o2c.py 850dd2af, val_o2d.py 87a3d515, val_o2e.py fcf2f652, summ2.py 56e541ca, runq2.sh
9ecf2c33, runc.sh c1cd11b0.

W results (every one FLOAT as a value of W): item 1: W_s1_A_mu1e-05_P0_CZ6.7_y0.01_r12_G.json 64c52928,
W_s2_S_mu3e-06_P0_CZ6.7_y0.003_r12_G.json 9388a940, W_s1_S_mu1e-06_P0_CZ6.7_y0.001_r12_G.json 16a35e0a,
W_s2_A_mu3e-05_P0_CZ6.7_y0.03_r12_G.json f981e6b7; item 5: W_s2_S_mu3e-06_Pi_CZ6.7_y0.003_r12_G_a1.0_w1e-6.json e6d401a7
(= …_x0.8.json), …_x0.12.json 22baa429, W_s2_S_mu3e-06_Pi_smoke_maxbb4000.json 9d12831f.

Suprema and lookup tables (PROVED): sup_s1_A_o1.json 49bbd32e (npz fe9cfe91), sup_s2_A_o1.json 1d8e4a0b (119889cf),
sup_s1_S_o1.json 655cdb7c (9a985661), sup_s2_S_o1.json f0d2aba8 (a948611e), sup_s2_S_o2.json 74dbaf01 (npz 7cc54020, the
item-5 table).

Validation: val_g_s1.json bda6e0b1, val_g_s2.json d854450f, val_o2_s1.json 49a4f90f, val_o2_s2.json 330345e7,
val_o2b_s2.json cb3fe3ea, val_o2c_s1.json dd5fa19b, val_o2c_s2.json d9387992, val_o2d_s1.json 0bf36efa, val_o2d_s2.json
4b63288b, val_o2e_s2_S.json 9738d47f, Tfrak.json d7c53d2d.

Logs: qG1.log 5eef5738, qG2.log 92c5781a (item 1), qV.log 062aa644 (val_o2, order-1 suprema: supbb.py SEED DOM 1 16 16 16
0.002 30000 --hot 256), qO2.log 2b3110bf (val_o2b, val_o2c; the two order-2 runs on an 8³ cover that failed, see below),
qO2b.log 06ecfe4f (order-2 table, val_o2d, smoke), qPi.log e66a3c83 (val_o2e, full run), qPi2.log 4673478a (sensitivity),
val_g_s1.log 142a4a81, val_g_s2.log c426889e.

Run notes: the first order-2 table runs (8³ cover) failed at once, every cell raising in the chart's TMK logarithm
(t_of_u_jet: range contains 0), so no file was written; 16 × 8 × 8 is the coarsest working cover. The order-1 D* runs and
the order-2 run stopped on their cell budgets; their [L, U] are proved as stated. Every job ran at nice 19 with the
brief's preamble, one at a time, each under 100 minutes, under runc.sh's 3 GB virtual-memory limit (the order-2
evaluation measured about 100 MB resident).
