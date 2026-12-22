# RIG-S3: the rigorous W, checkpoint C3a (dependency map, independent parts built, plan)

Stage S3 of S-RIG. The constants of the continuation theorem (chapter 87) are to be proved, not sampled. All work is
under S/rig5w/. Base: S/aud1/run_patched/ (rig3c with the audit's fixes), copied and md5-pinned in BASE.md5. Nothing in
rig2/, rig3c/, rig3f/, rig4l/ or aud1/ was edited, no repository file was touched, and nothing was committed.

**Line references.** Chapter = research/warp-drive/paper/reader/chapters/87-ten-l5.md at its last commit 37494e35
(2026-12-05), 11,019 lines. Every "87:n" below is a line of that file.

**Rigour vocabulary.**
- **PROVED**: an outward-rounded enclosure over a stated set.
- **FLOAT**: binary64 with no enclosure.
- **PLACEHOLDER**: a FLOAT stand-in for an ingredient that is not built yet.

## 0. Status at a glance

**Built and validated, all PROVED:**
- **φ**, exactly on cells, for given piecewise-linear rates.
- **τ-geometry and face tables**: D^κ, past faces Σ₁(a, b), and face tables (an upper bound of a face supremum over a
  τ₁-slab and a τ₂-threshold) plus proved lower bounds by probe cells.
- **21 letter-free pointwise ingredients** on cells (TMK, order 3) and at points (thin balls):
  - 0 containment failures in 2 × 150 points and 2 × 72 cells against the program's own float values;
  - no cancellation: the enclosure overstates the true variation by 1.00–1.02× on small cells;
  - |∂_γ| is the chapter's exact norm. The program's triangle bound is 0–11 % above it.
- **The round-24 assembly of the C_P^v entry** (`entry_pi.py`). It is per ingredient and nondecreasing in each one
  (selftested), so round 25's Ω formulas can replace it.
- **A branch-and-bound driver for W.** It was run end to end on a DEMO entry with PLACEHOLDER rates. The run tests the
  mechanism only. The number is not the chapter's W.

**Not built.**
- **Letter-free and buildable now:**
  - the forms (𝔳₀, 𝔴₀, ℓ_γ);
  - the Christoffel-level quantities (|D̂∂_γ|, |D̂Z|, |D̂²Z|, 𝔷, 𝔷′);
  - z and z̲;
  - 𝔨_dir;
  - C_(E,0)(𝔶);
  - from these, C_S^(f,Π), C_S^(h,Π) and C_P^(0,Π), the leading entry of W.
- **Needs RIG-LIE:** C₁^Π (n = 1, 7), C_(1,ϱ)^Π, 𝔨_rec, 𝔵, and the rates' verification.

**RIG-LIE.** `S/rig4l/RIG-LIE.md` appeared at 05:18 today as a draft with no numbers. It delivers:
- Λ₁–Λ₃, Λ^R₀–Λ^R₃ and ℋ′₀–ℋ′₂ per cell;
- k₃, k₃^ψ, k₃^ψ(ν) and the 𝔵 numbers.

Two classes of number the chapter also needs are **not** in its draft (§1, rows L3 and R2):
- ℳ′_m and ℱ′_m, for 𝔞_𝔄 in C₁^Π;
- ℳ_(m,ϰ), ℱ_(m,ϰ) and ℋ_m, for the couplings ℭ^Ξ in the rates' verification.

Its `che.py` (chart metric, Christoffels, covariant and Lie derivatives, k-norm, the Killing fields Z, all in the BJet
API) is exactly the engine the Christoffel-level ingredients need. I would copy it, not rewrite it.

## 1. Dependency map (C3a)

**Classes.**
- **ENC**: already enclosed in the base (the five fields' jets in TMK/Ball; |R̂| as in rig3c).
- **LF**: new and letter-free (algebraic in jets, u and x).
- **LIE**: needs RIG-LIE's letters or numbers.
- **NEW-L**: needs numbers of def:tl5-hfxi-terms that are not in RIG-LIE's draft.
- **FREE**: a free choice, i.e. exact data.
- **CASE**: case constants (μ, 𝔰_♭, θ, κ = κ′ = 1/100, u*, v* = 7/2, split, r).
- **AGG**: scalars of the aggregate chain (𝔰₁, 𝔵, η, …).

**Status.**
- **BUILT** = built and validated here.
- **NOW** = buildable now.
- **AFTER x** = waits for x.

### 1.1 Geometry and the weight

| # | ingredient | chapter | inputs | class | status |
|---|---|---|---|---|---|
| G1 | τ₁ = u + κ′(v − ½), τ₂ = v + κ(u + 10), D^κ = {τ₁ ≤ u*, τ₂ ≤ v*}, Σ₁(a, b) = {τ₁ = a, τ₂ ≤ b} ∩ D̄ | prop:tl5-hf-linear 87:3917, faces 87:3738 | u, v, κ, u*, v* | CASE | BUILT (face.py) |
| G2 | the rates a_o on [−10, u*], a_i on [½, v*] | def:tl5-hf-rates 87:3875 | free, continuous, ≥ 0 | FREE | PLACEHOLDER (g0c's cached node rates, read as functions of τ) |
| G3 | φ = Φ_o(τ₁) + Φ_i(τ₂), Φ_o = ∫_{−10}^{τ₁} a_o, Φ_i = ∫_{½}^{τ₂} a_i | prop:tl5-hf-linear 87:3917 | G2 | exact | BUILT (phi.py), PROVED for the given rates |

The rates are a choice. φ is exact for the choice. The proof obligation is that the choice is admissible (row R1).

### 1.2 Pointwise letter-free ingredients (pw.py)

| # | ingredient | chapter | class | status |
|---|---|---|---|---|
| P1 | c = (1 − u⁻²)/2, Ω̂², \|T\| = 2√c Ω̂ | def:tl5-hf-frame 87:3680 | LF | BUILT |
| P2 | λ_M, K_rec = max(\|T\|⁻¹, λ_M^(−½)) | eq:tl5-hf-lambda; lem:tl5-hf-recovery 87:4213 | LF | BUILT |
| P3 | 𝔨_Γ = (\|T\|⁻² + 6λ_M⁻¹)^½ | lem:tl5-hfk-rec 87:8035 | LF | BUILT |
| P4 | 𝔨₁ = 3 max(1, κ′/c, κ′²b̂²e^{2ζ}/((c + κ′)Ω̂²)) | lem:tl5-hf-sobolev 87:4349 | LF | BUILT |
| P5 | 𝔨_γ, 𝔨̃_γ, 𝔨_(E₁), 𝔨_∥ | eq:tl5-hfpi-dir 87:10659 | LF | BUILT |
| P6 | ∂_γ^0, ∂_γ^1; \|∂_γ\| = (2Ω̂²(c² + κ′²)/c + κ′²b̂²e^{2ζ})^½ | lem:tl5-hfpi-dir (a) 87:10654 | LF | BUILT (also the program's form, for comparison) |
| P7 | 𝔨₂′ = max(1/c, 1/κ′)/(2Ω̂²) | def:tl5-hfp-constants 87:6823 | LF | BUILT |
| P8 | R⁻³; levelJ's v², w² | levelJ.py:228–229 | LF | BUILT (program forms; the chapter's 𝔳₀, 𝔴₀ are row F1) |
| P9 | 𝔨_dir from 𝔨_T^γ, 𝔨_R^γ, 𝔨_ℓ, 𝔨_v, tr M⁻¹ | eq:tl5-hfpi-kdir 87:10718 | LF | NOW (0-jets only, like P1–P7) |

### 1.3 Christoffel-level ingredients (need first and second derivatives)

| # | ingredient | chapter | inputs | class | status |
|---|---|---|---|---|---|
| D1 | \|D̂∂_γ\| (in 𝔲₀^a = 𝔲₀ + 4\|D̂∂_γ\| + 4ℓ_γ and 𝔲₁^a = 𝔲₁ + 6\|D̂∂_γ\|) | lem:tl5-hfj-face 87:9146, lem:tl5-hfpi-c1 87:10816 | Christoffels (jets of order 1) | LF | NOW via che.py |
| D2 | \|Z\|, \|D̂Z\|, \|D̂²Z\| for Z ∈ Γ; 𝔷 = max_Z (\|Z\|² + 4\|D̂Z\|²)^½ | 87:5226 | jets to order 2 | LF | NOW via che.py |
| D3 | 𝔷₁′ = 3(Σ\|D̂Z\|²)^½, 𝔷₂′ = 2(Σ\|D̂²Z\|²)^½, 𝔷′ | 87:6821 | D2 | LF | NOW |
| D4 | the program's DZ1, DZ2, ZT (the 𝔷₁^υ, 𝔷₂^υ of 𝔨_rec) | lem:tl5-hfr-rec 87:8426 | D2 | LF | NOW |
| D5 | ‖𝓡̂‖, ‖𝒞_(·1)‖, hence 𝔯_♯ = 2‖𝓡̂‖ + ‖𝒞_(·1)‖ | lem:tl5-hf-recovery 87:4218, lem:tl5-hfz-rec 87:6584 | R̂ (ENC) and 𝒞 | LF | NOW (R̂ via che.riemann) |

Row D4 closes a proof gap in the program. There DZ1 and ZT are record constants and DZ2 is an estimate; none is an
enclosure.

### 1.4 The forms, the weights and the free functions

| # | ingredient | chapter | inputs | class | status |
|---|---|---|---|---|---|
| F1 | the forms α, β, ρ along the curves → 𝔳₀, 𝔴₀, ℓ_γ = max(0, −α′/α, −β′/β, −ρ′/ρ) | lem:tl5-hfj-forms 87:9108 | free forms (round 24's: levelJ's p21 lw, lww, lgam) and 1-jets | FREE + LF | NOW, once round 24's choice is transcribed (question Q1) |
| F2 | z, z̲ (zeroth-order weights) | def:tl5-hf-constants; program D0.weights (seed R_s) | closed form in the seed | LF | NOW |
| F3 | C_(E,0)(𝔶), 𝔗(𝔶), 𝔶₀^h | 87:7871–7878 and the Sobolev constants | numbers | exact | NOW |
| F4 | υ, 𝔲₀, 𝔲₁, 𝔲_M, 𝔫 | lem:tl5-hfxi-choices 87:10252 | continuity and ranges only; multilinear on cells allowed | FREE | NOW (program values: record keys u0, u1n) |
| F5 | k₀^j = 1/(2Ω̂²(z̲ + κ′z)), k₂^j = max(k₀^j, 𝔨₂′) | lem:tl5-hfj-face 87:9146 | F2, P7 | LF | NOW |

### 1.5 The constants and the aggregate

| # | ingredient | chapter | inputs | class | status |
|---|---|---|---|---|---|
| S1 | C_S^(f,Π), C_S^(h,Π): face suprema of the j-integrand with 𝔨_γ for 𝔨₁ | eq:tl5-hfa-cs 87:8917, lem:tl5-hfj-face (b) 87:9146, def:tl5-hfpi-constants 87:10914 | F1–F5, P5, P7, D1, D2 | LF | NOW, after D1, D2, F1–F5. Integrand assembled and selftested (entry_pi.integrand_CS); face-table machinery built |
| S2 | C_P^(0,Π) = max(𝔤₁C_S^(h,Π), C_S^(f,Π)), 𝔤₁ = 1 + 2𝔰_♭ | def:tl5-hfa-constants 87:8959, def:tl5-hfj-constants 87:9222 | S1, CASE | LF | NOW, after S1 |
| L1 | C₁^Π[𝔩_D, 𝔩_J; 𝔩_D^∂, 𝔩_J^∂], with 𝔟_o, 𝔟_Π, ϖ′; families n = 1 (C₁^Π) and n = 7 (C₁^(Γ,Π)) | eq:tl5-hfpi-c1 87:10829 | F1, F4, D1, P6, P7, F5, P9; ϖ′ from Λ₁, Λ₂ (87:6480); the 𝔩's (L2) | LIE | AFTER L2, LIE. Integrand assembled and selftested (entry_pi.integrand_C1) |
| L2 | 𝔩_D^Θ = k₁^(D,r)(1 + (43n)^½𝔵^ψ/(1 − 𝔵^ψ)); 𝔩_J^Θ = μ^½(k₁^(D,r)𝔷′ + (1 − 𝔰₁)⁻¹𝔯_♯) + (1 − 𝔰₁)⁻¹𝔞_𝔄(𝔚) + (43n)^½𝔵^ψ(k₁^r − k₁^(D,r) + 2)/(1 − 𝔵^ψ); 𝔩^Π likewise | 87:10831–10838 | k₁^(D,r), k₁^r (def:tl5-hftheta-constants 87:9852), D3, D5, AGG 𝔵^ψ, 𝔰₁, and 𝔞_𝔄 (L3) | LIE + NEW-L | AFTER L3 |
| L3 | 𝔞_𝔄(𝔚) ≤ (43n/2)^½ α_𝔄^(N−1,μ), α_𝔄 from 𝒜^Ξ | lem:tl5-hfxi-couplings (b) 87:10030 | ℳ′_m, ℱ′_m, ℋ′_m (def:tl5-hfxi-terms 87:10008) | NEW-L | RIG-LIE's draft gives ℋ′_m only (question Q6) |
| L4 | C_(1,ϱ)^Π: C_(1,ϱ)^j with s_Π² (s_Π = ∂_γ^1 on Σ^Π, \|∂_γ\| elsewhere) | 87:10839ff | as L1 | LIE | AFTER L1. Using \|∂_γ\| everywhere is a valid upper bound and drops only the improvement |
| K1 | 𝔨_rec^Π = C₁^υ + 𝔷₁^υ μ^½ C₁^r + 𝔷₂^υ μ C_S^h + (1 − 𝔰₁)⁻¹ μ 𝔯_♯ C_S^h | eq:tl5-hfr-krec 87:8643, lem:tl5-hfr-rec 87:8426, hfr-face 87:8497, hfr-fam 87:8546 | K_♯^υ, 𝔨_Γ^υ (P2, P3 and the KS/KT2R split), 𝔷^υ (D4), υ (F4), C₁^υ, C₁^r (L1 forms), S1, D5 | LIE | AFTER L1. Formula assembled (entry_pi.krec) |
| X1 | 𝔵^Π_q (C_P^v's factor), 𝔵^ψ (in L2) | lem:tl5-hfpsi-x 87:9422, lem:tl5-hfpsi-point 87:9465, lem:tl5-hfxi-thresholds 87:9918 | sup over D^κ of k₃^ψ(ν), and 𝔰₁ | LIE / AGG | from RIG-LIE's thresh.py (scalars) |
| E1 | entry(p) = (1 − 𝔵^Π_q)⁻¹ max(C_P^(0,Π), C₁^Π, 𝔨_rec^Π) | def:tl5-hfpi-constants 87:10914, base form lem:tl5-hfv-rec 87:6372 | S2, L1, K1, X1 | | BUILT as a formula (entry_pi.entry) |
| W | W = sup_(p∈D^κ) μ⁻² e^{φ(p)/2} entry(p) | the 𝔜-term of 𝔰_*^Π[𝔜] (eq:tl5-hfq-constants 87:6272; 𝔜/2 for A at 87:7748) | G3, E1 | | driver BUILT (bnbW.py), run on a DEMO entry |
| R1 | the rates verified on cells: 𝔘_ℓ = (α_ℓ + κβ_ℓ)Ē_o + (β_ℓ + κ′α_ℓ)Ē_i − 𝔐̄_ℓ ⪰ 0, or the allocation (b) | lem:tl5-hfxi-rates 87:10193 (c) | α_ℓ ≤ a_o(τ₁) and β_ℓ ≤ a_i(τ₂) on the cell (exact: phi.PLRate.rate_min); Ē_o, Ē_i lower bounds of E_o^N, E_i^N; 𝔐̄ from eq:tl5-hf-bn 87:4265 | LF + NEW-L | AFTER R2 |
| R2 | ℭ^Ξ_(jj′ϰ), by eq:tl5-hfxi-recursion | lem:tl5-hfxi-couplings 87:10030 | ℳ_(m,ϰ), ℱ_(m,ϰ), ℋ_m (operator norms of maps built from 𝔭_K and the recovery map ℛ_p, def:tl5-hfxi-terms 87:10008); √c Ω̂³ (LF); entries of 𝔅 | NEW-L | not in RIG-LIE's draft |
| A1 | 𝔰₁, η, K_c, K_a, ε_cl, ε_* = 𝔰₁(1 + √0.9)/(4K_aW), f = sp·min(ε_cl, ε_*)/𝒞_f | the aggregate chain | W, AGG | | ε_cl stays FLOAT at C3, as the brief says |

**Chapter versus program.** I followed the chapter wherever the two differ.
- **|∂_γ|.** The program uses |∂_v| + κ′|∂_u| (levelJ.py:227). The chapter has the exact norm (lem:tl5-hfpi-dir (a)).
  Measured at 343 points of seed 1, the exact norm is 0.90–1.00 × the program's (median 0.974). It enters C₁^Π through
  𝔟_o and L4.
- **Faces.** The program's faces are u-columns and v-nodes. The chapter's are τ-faces Σ₁(τ₁(p), τ₂(p)). face.py uses the
  τ-faces.
- **φ.** The program takes φ on the (u, v) rectangle. The chapter takes it in τ₁, τ₂. I read the cached node rates as
  functions of τ (rigio's tilt-1 reading) and interpolate them piecewise linearly.
- **c_*.** The program takes the grid minimum of c. The exact value is 3/8 in D_A and 21/242 in D*. SCOPE-H §2.5 measured
  that this does not move the targets.
- **z, z̲.** The program's zeroth-order weights use the seed R_s (D0.weights). F2 transcribes that closed form.
- **DZ1, DZ2, ZT.** These are constants in the program. D4 encloses them.
- **𝔰₁ (from RIG-LIE §4).** The printed lem:tl5-hfxi-thresholds (b) caps 𝔰₁ at 𝔰_♭/2 and 1/(4k₃^Ξ). thresholds.json's cap
  does not. ε_* is linear in 𝔰₁, so f under ε_* will be given under both rules.

## 2. What was built and how it was validated

**Engine and environment.**
- Every job ran under the brief's preamble (autogroup, oom_score_adj, nice 19, BLAS threads 1), one at a time.
- Peak memory was below 1 GB.

### 2.1 phi.py: the exact weight (PROVED)

- **PLRate** is a piecewise-linear rate, constant outside its nodes, with nodes and values as Fractions. Its cumulative
  integral is exact rational, rounded outward to binary64 (nextafter).
- **Weight** gives sup φ and inf φ over a τ-box, using that φ is monotone in τ₁ and τ₂. τ is clipped to u*, v*.
  exp(φ/2) is rounded outward by the factor (1 ± 4·2⁻⁵³).
- `rate_min` and `rate_max` over an interval are exact. They are the α_ℓ, β_ℓ of R1.
- **Selftest:** it agrees with rigio's float φ to 4.2 × 10⁻¹⁶ relative.

### 2.2 pw.py and val_pw.py: the letter-free pointwise ingredients (PROVED)

**Coverage.** 21 ingredients, P1–P8 of §1:
- every definition is in the module docstring with its chapter line;
- κ = 1/100 is carried as an exact enclosure;
- they need only the fields' 0-jets (`cells3.cell_jets_tmk_shared(bg, cells, 0)`, 0.0027 s per cell, 13× cheaper than
  order 2).

**Points.** A 6 × 5 × 5 tensor grid, x up to ±0.999.
- The program's floats (levelJ.py's formulas on g0's approximant) lie in the thin-ball enclosures at every point:
  150/150 for every ingredient, both seeds.
- Maximum relative deviation from the ball's centre: 8 × 10⁻¹⁶.
- The one exception is b2G = b̂²e^{2ζ} where s ≈ 0. There the relative error is 10⁻⁴ of an absolute value that is
  negligible, and the value is still contained.

**Cells.** 24 random cells at each of three sizes, both seeds. There were 0 violations: every one of 27 samples per cell
lies in the enclosure.

Width at the three cell sizes:

| cell (dt, dσ, dx) | over-ratio median (range over ingredients) | median relative width: \|T\|, 𝔨_Γ, \|∂_γ\|, v², R⁻³ |
|---|---|---|
| 1/16, 1/16, 1/4 | 1.02–1.42 | 1.9e-2, 4.6e-2, 1.9e-2, 1.7e-1, 2.3e-1 |
| 1/64, 1/64, 1/16 | 1.01–1.09 | 3.7e-3, 1.0e-2, 3.7e-3, 4.3e-2, 6.4e-2 |
| 1/256, 1/256, 1/64 | 1.00–1.02 | 8.1e-4, 2.3e-3, 8.1e-4, 8.6e-3, 1.4e-2 |

(The over-ratio is the enclosure width divided by the sampled variation. Seed 2 is the same to within 30 %.)

**Conditioning, measured as RIG-COND measured it.** Nothing cancels. The width is the variation of the ingredient over
the cell, and it shrinks linearly with the cell. Closed forms were used where a difference would appear: c via u⁻², and
\|∂_γ\| via 2Ω̂²(c² + κ′²)/c rather than the difference of the two null components.

### 2.3 face.py: D^κ, faces and face tables (PROVED)

- **τ ranges per chart cell.** τ₁, τ₂ are increasing in t and σ, so their ranges come from the corners, as ball
  enclosures.
- **D^κ filter:** each cell gets (may meet, surely inside).
- **FaceTable:**
  - FT[k, j] is the maximum of the cell upper bounds over the cells that meet the τ₁-slab k with τ₂lo ≤ b_j;
  - `upper(a_lo, a_hi, b_hi)` bounds sup over Σ₁(a, b) for every a ∈ [a_lo, a_hi] and b ≤ b_hi;
  - this is proved: the faces are nested in b and the cover is complete.
- **face_probe_cells** gives small cells whose τ₁-range contains [a_lo, a_hi], that lie in D̄ and have τ₂ ≤ b_lo. The
  lower end of f on such a cell is a proved lower bound of the face supremum, by the intermediate value theorem.

### 2.4 entry_pi.py: the round-24 assembly (formulas)

**What it holds.** These pieces are built on top of per-ingredient bounds:
- `integrand_CS` (f and h);
- `integrand_C1` (eq:tl5-hfpi-c1, transcribed term by term from 87:10816–10829);
- `krec` (eq:tl5-hfr-krec);
- `entry`: (1 − 𝔵)⁻¹ max(𝔤₁C_S^h, C_S^f, C₁, 𝔨_rec).

**Monotonicity.** Each piece is nondecreasing in every enclosed ingredient. So upper bounds in give an upper bound out.
The selftest checks this on 4,000 random draws per ingredient.

The free weights 𝔲₀, 𝔲₁ appear both as u and as u⁻¹. Each occurrence takes the vertex extreme that enlarges it.

**Round 25.** Replacing these four functions is the whole of a formula change.

### 2.5 bnbW.py: branch and bound for W (driver PROVED; demo entry, PLACEHOLDER rates)

**Method.**
- **Cell upper bound:** μ⁻² · e^{φsup/2} · E_up. φsup comes from phi.Weight over the cell's τ-box and E_up from face
  tables plus pointwise cell bounds. μ⁻² is rounded up, and each product is rounded outward.
- **Lower bound:** at a point of D^κ inside the argmax cell, from point enclosures and face probe cells.
- **Refinement:** cut in eight while the upper bound exceeds the lower bound × (1 + TOL).
- **Failed enclosures:** TMK reciprocals fail where c → 0 on wide cells near u = −1. They fall back recursively and the
  cell is refined.

**The demo entry.** E_demo(p) = 𝔨_Γ(p) · (sup over Σ₁ of v⁴R⁻³)^½. It has the shape of the real entry (a pointwise factor
times the root of a face supremum).

Results (64 × 32 × 8 face-table cover):

| case | φ_max/2 | W_demo enclosure | gap | time |
|---|---|---|---|---|
| (1, D_A), μ = 10⁻⁵ | 10.4144 | [2.636, 2.799] × 10¹⁵ | 6.2 % | 50 s |
| (2, D*), μ = 3 × 10⁻⁶ | 14.4245 | [7.216, 8.515] × 10¹⁸ | 18 % | 81 s |

φ_max/2 = 10.41 at (1, D_A) matches S-RIG's ≈ 10.4.

**Where the gaps come from.**
- The face table's resolution is fixed.
- The lower bound is taken at one point only.

Both are cured by refining the face table adaptively where its entry sets the bound, and by taking the lower bound at
several points (§3, item 5).

**What these numbers are.** They test the mechanism. They are not W: the entry is the demo's and the rates are the
program's floats.

## 3. Plan and cost for the rest

Estimates are deduced from the measured unit costs:
- 0-jets: 0.0027 s per cell;
- order-2 TMK jets: 0.035 s per cell (RIG-FAST promises 2–15× on these);
- a 16k-cell face table: 35–40 s at order 0;
- B&B levels: seconds each.

| # | item | depends on | effort | compute (per seed; deduced) |
|---|---|---|---|---|
| 1 | D1–D5: copy che.py; \|D̂∂_γ\|, \|Z\|, \|D̂Z\|, \|D̂²Z\|, 𝔷, 𝔷′, ‖𝓡̂‖, ‖𝒞_(·1)‖, DZ1/DZ2/ZT; validate against the program and against che's own float path | che.py (exists) | 1 day | order-2/3 jets on about 16k cells: 10–30 min |
| 2 | F1 (round 24's forms → 𝔳₀, 𝔴₀, ℓ_γ), F2 (z, z̲), F3 (C_(E,0), 𝔗, 𝔶₀^h), F5, P9 (𝔨_dir) | Q1 | ½–1 day | seconds to minutes |
| 3 | S1, S2: C_S^(f,Π), C_S^(h,Π), C_P^(0,Π) as adaptive face tables with probe lower bounds | 1, 2 | 1 day | 30–60 min per case |
| 4 | K1 with υ multilinear on cells (K_♯^υ, 𝔨_Γ^υ, 𝔷^υ; C₁^υ, C₁^r) | 1, 6 | ½ day | minutes |
| 5 | EntryPi in bnbW (round-swappable), adaptive face tables, multi-point lower bounds; W in D_A and D* with letter-dependent parts as marked FLOAT placeholders | 3 | ½ day | minutes to 1 h per case |
| 6 | L1–L4: C₁^Π (n = 1, 7) and C_(1,ϱ)^Π face tables, with ϖ′, 𝔵^ψ and 𝔞_𝔄 per cell | RIG-LIE letters; L3's ℳ′, ℱ′ | 1–2 days | order-5 jets: on RIG-LIE's coarse cover plus per-cell cheap letters, as RIG-LIE does |
| 7 | R2 then R1: ℳ_(m,ϰ), ℱ_(m,ϰ), ℋ_m per cell (che.py plus the recovery map ℛ_p), ℭ^Ξ by eq:tl5-hfxi-recursion, 𝔅 and √cΩ̂³ upper bounds, Ē_o, Ē_i lower bounds; the PSD test (Cholesky in interval arithmetic, or allocation (b)); refine failing cells | RIG-LIE (che, letters); new operator norms | 2–3 days | order-5 jets: hours per seed on the coarse-cover scheme |
| 8 | W proved and f proved under ε_* in the four cases (both 𝔰₁ rules); comparison with SCOPE-H §2.4 (f/10 = −21.544, −24.952, −28.150, −20.475 for (1, D_A), (2, D*), (1, D*), (2, D_A)) | 5, 6, 7, X1 | ½ day | 1–2 h for all four |

**Totals.**
- Without a split: 7–10 working days for the agent. Compute is a few hours per seed, inside the brief's limits (one job
  at a time, under 3 GB, each background command under 100 minutes; items 6–7 checkpoint per level).
- With the split below: about 4–5 days on the critical path.

## 4. Split recommendation

**Yes, it splits cleanly at the per-cell bound interface.** Every ingredient is delivered as `name → (upper, lower)`
arrays over a list of chart cells (pw.bounds' convention). entry_pi and bnbW consume them.

**Builder A (letter-free; can start now):**
- items 1–5: Christoffel-level quantities, the forms, weights and constants, C_S^(f,h) and C_P⁰;
- 𝔨_rec's letter-free parts;
- adaptive face tables and the B&B;
- delivers W with C_P⁰ PROVED and the letter-dependent entries as FLOAT placeholders. In D_A, C_P⁰ is the leading entry
  in the program's records.

**Builder B (letter-dependent; starts from RIG-LIE's che.py, letters.py and k3b.py):**
- items 6–7: the def:tl5-hfxi-terms operator norms (ℳ, ℱ, ℋ per ϰ; ℳ′, ℱ′);
- ℭ^Ξ and 𝔞_𝔄;
- the rates' verification;
- C₁^Π and C_(1,ϱ)^Π, using A's forms and D-rows.

**Who should do what.**
- If RIG-LIE's next draft covers ℳ′, ℱ′, ℳ_(m,ϰ), ℱ_(m,ϰ) and ℋ_m, B shrinks to assembly and verification.
- Otherwise B is the larger half and should be the one that knows che.py (RIG-LIE's author, or a builder briefed on it).
- Item 8 joins the two.

## 5. Questions recorded, not resolved

**Q1. Continuity of the forms in the face.** lem:tl5-hfj-forms (87:9108) and thm:tl5-hfpi4 take "two families of forms
along the curves for each face". Nothing is stated about how they vary with the face parameter a. A face table over a
τ₁-slab needs the forms bounded for every a in the slab.
- **Reading taken:** forms that are functions on D̄, restricted to each face. The lemma allows this, and for such forms
  the question disappears.
- **To settle:** whether round 24's forms (levelJ's p21) are of that kind, or depend on the face.

**Q2. W.** The brief defines W := sup μ⁻² e^{φ/2} C_P^v-entry(p). The chapter's 𝔰_(*,q) (87:6272) carries
2C_(∞,μ)^(0)(p) μ⁻² e^{φ/2} A_q.
- That coefficient becomes C_P^v from lem:tl5-hfv-rec (87:6372) on.
- 87:7748 puts 𝔜/2 for A.
- So W is the coefficient of 𝔜 in 𝔰_*^Π[𝔜], and the ν⁻² terms with ϱ(p), η₀ are the "other terms".

I took the brief's definition, with the index-Π C_P^v of def:tl5-hfpi-constants (87:10914).

**Q3. |∂_γ|.** The chapter's exact norm (used here) is up to 10 % below the program's triangle form (levelJ.py:227). This
lowers C₁^Π, through 𝔟_o and C_(1,ϱ), against the program.

**Q4. 𝔰₁.** RIG-LIE §4 records that the printed lemma's rule and thresholds.json's cap differ. ε_* is linear in 𝔰₁; both
will be carried.

**Q5. The rates.** The chapter needs a continuous choice. I read the program's node rates as functions of τ and
interpolate them piecewise linearly. φ is then exact. The choice is proved admissible only by R1.

**Q6. Numbers RIG-LIE's draft does not list.** C₁^Π needs 𝔞_𝔄, by lem:tl5-hfxi-couplings (b), which takes 𝒜^Ξ, which
takes ℳ′_m, ℱ′_m and ℋ′_m. The rates need ℭ^Ξ, which takes ℳ_(m,ϰ), ℱ_(m,ϰ) and ℋ_m.
- RIG-LIE §1 lists ℋ′_m alone, read as RIG-S1 read it.
- Whether RIG-LIE will deliver the rest decides the size of builder B.

## 6. Files

All under /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rig5w/:

**New code:**
- `phi.py`: the exact weight; selftest.
- `pw.py`: the 21 letter-free pointwise ingredients (cells and points; the program's floats for validation).
- `val_pw.py`: validation and conditioning. Usage: `val_pw.py SEED [K] [NCELL]`.
- `face.py`: τ-geometry, D^κ, FaceTable, probe cells.
- `entry_pi.py`: the round-24 assembly; monotonicity selftest.
- `bnbW.py`: branch and bound for W. Usage:
  `bnbW.py SEED DOM MU ENTRY NT NS NX TOL MAXLEV [--face NT,NS,NX] [--K k]`.

**Results:**
- `val_pw_s1_K3.json`, `val_pw_s2_K3.json`;
- `W_s1_A_mu1e-05_demo.json`, `W_s2_S_mu3e-06_demo.json`.

**Base, copied unchanged and md5-pinned in `BASE.md5`:**
- from aud1/run_patched: arbit.py, ball.py, bjet.py, cells.py, cells3.py, gen.py, rfrm.py, rnew.py, rhat.py, symR.py,
  tm.py, tmk.py, t_axis.py;
- `rigio_s1.py` (from rig/rigio.py).

**Reports:**
- `RIG-S3.md` (this file);
- a copy at
  /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/reader/reports/RIG-S3.md.
