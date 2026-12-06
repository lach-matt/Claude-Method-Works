## 3. Machinery and interfaces

All code is in S/wpe/, stdlib plus numpy and scipy (the LP only), and imports the R-SLAB-G copies of `slabg.py`, `phi.py`,
`provider.py` and `ball.py` (S/wpe/lib/, byte copies of S/rslabg/code_fix/; md5s in §8). Nothing under S/comb27, S/rig*,
S/rslabg or the repository was written.

### 3.1 The evaluator copy and its dump (`ev/levelM_wpe.py`)

`ev/levelM_wpe.py` is COMB27's `levelM_dz.py` (md5 38c26247, copied as `ev/levelM_ref.py`) with two environment-gated patches
and no other change; with neither variable set it is the reference program (checked: B0 at (1, D_A) reproduces SCOPE-R's
C0 to every printed digit, §5.1).

- `WPE_DUMP=1`: after the line that prints the rays and LPs, the run writes `wpe_<TAG>_4_<u*>_<mu>.npz` with the level-zero
  bulk 𝔅 (`B4`), the diagonals of E_o and E_i (`Eo4`, `Ei4`), Ω̂² and c, the couplings ℭ_(jj′ϰ) as the program formed them
  (`C`, shape (N + 1, N + 1, points, 4)), the per-order inputs (`mv_s`, `P1_s`, `P0_s`, `P2_s`, `P3_s`, `Q11_s`, `cs_s`,
  s = 0..3), μ, ϑ = THETA, κ, the node grids, the ray rates `ar0`, the LP rates of every pair (`ro_k`, `ri_k`) and the pair
  list. The run then continues unchanged.
- `WPE_PHI=<npz>`, `WPE_PHIMODE=tau|rect|u`: in the loop over PAIRS, φ is replaced by Φ_o + Φ_i formed exactly from PL rates
  given at the nodes (the R1 npz), read at τ₁ = u + κ′(v − ½) and τ₂ = v + κ(u + 10) (`tau`; with τ clamped at u*, v*, the
  rates constant beyond the last node), at unclamped τ (`rect`), or at u and v (`u`, the control: it must reproduce the
  baseline). Downstream the rates enter only through φ (lef = φ/2, ephi_t = φ[:, −1]/2), so this patch is all of R1's effect.

`ev/run1.sh` runs one case at COMB27's fixed choices (seed, u*, μ, θ, ϑ₂, SB, split; the q_dDK environment), `ev/chainR.sh`
runs several in sequence and writes CPU-seconds (RUSAGE_CHILDREN) and the peak resident size to `ev/cpu.log`.

### 3.2 Step 3: the float margins (`m/wpelib.py`, `m/margins.py`, `m/cdecomp.py`)

`wpelib.load(case)` reads a dump and the chosen pair; `bulkN` rebuilds 𝔅_N from 𝔅, √cΩ̂³, μ and ℭ by eq:tl5-hf-bn;
`lam` returns λ_max(D^(−1/2) 𝔅_N D^(−1/2)) per point, D = (â_o + κâ_i)E_o^N + (â_i + κ′â_o)E_i^N, which is ≤ 1 exactly
when the matrix of eq:tl5-hf-admissible is PSD (the off-diagonal entries of 𝔅_N are ≥ 0 and D > 0). The readings:

| reading | rates | read at | tilt | points |
|---|---|---|---|---|
| M0 | evaluator's RATES of the chosen pair | u, v | no | all nodes (the evaluator's own LP constraint set) |
| M1 | the same | τ₁, τ₂ | yes | the nodes of D^κ (the text's condition) |
| M1n | the same | τ₁, τ₂ | no | the nodes of D^κ |
| M2 / M2n | `rigio.lp_rates_tilt` (RIG-S1's τ-LP, no tilt in its constraints) | τ₁, τ₂ | yes / no | the nodes of D^κ |
| M3 | `margins.tlp`: the τ-LP with the tilt in its constraints (the R1 rates) | τ₁, τ₂ | yes | the nodes of D^κ |

λ_max over the nodes is the factor by which the hat rates fall short (λ > 1) or have slack (λ < 1); restoring a 1 % margin
needs the rates multiplied by 1.01·λ_max. `margins.py` also scales every coupling by γ (𝔒 → γ𝔒) and `cdecomp.py` finds by
bisection the γ* at which λ_max reaches 1 when all, the same-level (ℭ_(jj)), the cross-level (ℭ_(jj′), j′ < j) or the
m ≥ 1 inputs alone are scaled, and reports the Perron vector at the worst node.

### 3.3 R1: the τ-rates as exact PL functions (`r1/build_r1.py`)

For every pair (t1, t2) of the run's PAIRS, the LP of `margins.tlp`: unknowns the rates at the u-nodes and v-nodes; objective
the evaluator's weights (wu/(1 − t1), wv/(1 − t2) for t1 ≠ t2, as in levelM_dz.py); constraints, at every node p of D^κ, that
the point (A_o + κA_i, A_i + κ′A_o), A_o = a_o(τ₁(p)), A_i = a_i(τ₂(p)) read by linear interpolation (constant beyond the
last node), lies above the inner polygon of the ray points (the evaluator's construction, `lemmaF.lp_rates`); the variant
`nt` is RIG-S1's `rigio.lp_rates_tilt` (the same without the κ terms). The rates entering φ are the LP values divided by
(1 − t), as the evaluator's. Output: `r1/phi_<case>_{t,nt,ev}.npz` for the patched evaluator and `r1/rates_<case>.json`,
the chosen pair's rates as Fractions (nodes and values, exactly the float values), with Φ_o(u*) and Φ_i(v*) exact
(phi.PLRate). The PL functions are exact rationals; what they are fitted to is FLOAT (the evaluator's ray data).

### 3.4 R2: the per-cell test (`r2/ratetest.py`, `r2/stub.py`)

`RateTest(provider, N, μ, ϑ₁, ϑ₂, u*)` takes a provider of SLAB-G's interface (§2.4: `cell(name, C, ids)` returning outward
intervals per cell and leaf piece, `rates()` returning the two `phi.PLRate`) and a `slabg.Cells` cover of D^κ (exact
Fraction rectangles with their exact τ-ranges). Per cell ℓ and leaf piece:

1. 𝔐̄_ℓ is eq:tl5-hf-bn formed from the upper ends of the provider's `B_k_l`, `sqcO3` and the couplings, with μ^((j−j′)/2)
   rounded up from the exact μ and ℭ^Ξ formed by eq:tl5-hfxi-recursion (`couplings_up`) from upper ends of `M_m_k` (or
   `M_m` with lem:tl5-hfxi-couplings (c)'s 2^(−1/2), rounded up), `F_m_k` (or `FD_m`, `FY_m`) and `H_m`. This is
   lem:tl5-hfxi-rates (c). A negative off-diagonal upper end of 𝔅 is refused (the text's 𝔐 has nonnegative off-diagonals).
2. α_ℓ = (1 − ϑ₁)·min a_o over the cell's exact τ₁-range (exact, `PLRate.rate_min`), rounded down; β_ℓ likewise;
   the diagonal D_ℓ = (α_ℓ + κβ_ℓ)Ē_o + (β_ℓ + κ′α_ℓ)Ē_i from the lower ends of `Eo_k`, `Ei_k` (clipped at 0), rounded down.
3. **The certificate.** x > 0 from the float Perron vector of D^(−1/2) 𝔐̄ D^(−1/2) (perturbed to be strictly positive);
   λ_ℓ = max_ϰ (𝔐̄x)_ϰ / (Dx)_ϰ with numerator rounded up and denominator down. λ_ℓ ≤ 1 implies 𝔐̄x ≤ Dx, so with
   X = diag(x) the matrix X(D − 𝔐̄)X has nonpositive off-diagonal entries and nonnegative row sums: it is diagonally
   dominant and PSD by Gershgorin, and so is D − 𝔐̄ = 𝔘_ℓ. That is lem:tl5-hfxi-rates (a). The number λ_ℓ is an upper
   bound of λ_max(D^(−1/2)𝔐̄D^(−1/2)) for every x > 0 (Collatz–Wielandt) and equal to it at the Perron vector, so the
   certificate loses nothing but rounding (measured: 2.9 × 10⁻¹⁰ to 1.7 × 10⁻⁸ relative, §5). With κ = κ′ = 0 the same
   inequality is the allocation of lem:tl5-hf-allocation with t_ϰλ = x_λ/x_ϰ and θ free (lem:tl5-hfxi-rates (b)).
4. **Cross-check:** interval Cholesky of D_lo − 𝔐̄ (`chol_iv`): every pivot's lower end > 0.
5. A cell passes when λ_ℓ ≤ 1 on every leaf piece. `cover()` splits failing cells (`Cells.children`) to a depth limit.
   Cells are processed in blocks of 250 (memory, §7).

`stub.py` is the FLOAT provider: `provider.GridFloatProvider` on the evaluator's (u, v) nodes with leaf pieces in x, fed
from the dump (the names in §6, with values the program's own: `mv`, P2 + P1, P3 + P0, Q11 per order), multilinear between
nodes, and the rates as `PLRate`s through the given node values (the evaluator's RATES, or the R1 τ-rates). Its readings are
FLOAT and never a bound.
