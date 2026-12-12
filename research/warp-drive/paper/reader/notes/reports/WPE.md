# WPE: the rates of work package E: admissibility for (𝔅_N, E_o^N, E_i^N), measured in float, with the proved test built

*Fixed copy (R-WPE, 2026-12-11): the corrections of review R-WPE (M1, m1–m6, n1–n7) applied to WPE.md md5 628e72d0. The
code repair of M1 is `S/rwpe/code_fix/ratetest.py`; the analyses cited for m1–m3 are in `S/rwpe/`.*

Builder WPE, 2026-12-06 to 2026-12-11, for the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency
Limits of Vacuum Spacetimes". The scope is work package E of SCOPE-R (`notes/reports/SCOPE-R.md` =
`S/reader/reports/SCOPE-R.md`, md5 3b66c0ee, rows R1–R3 at lines 140–142, WP table row E at line 483):
- the rates a_o, a_i of hypothesis (b) of thm:tl5-hfaleph4;
- the admissibility test for (𝔅_N, E_o^N, E_i^N) per cell;
- the float margin of the evaluator's rates.

S is the session scratchpad, and everything lives in `S/wpe/` (§9). No repository file was edited, added or committed,
and `assemble.py` was not run.

**Inputs read:**
- `chapters/87-ten-l5.md` (md5 134adfed, 12,077 lines; every line number below is of this version);
- the evaluator `S/comb27/levelM_dz.py` (md5 38c26247, copied to `S/wpe/ev/`, never run in place). Its helper modules and
  data in `S/g0`, `S/g0c` … `S/g0k` were read through symlinks with `PYTHONDONTWRITEBYTECODE=1`; nothing there is newer
  than this package's brief;
- RIG-S1's `S/rig/rigio.py` (md5 257e8db7; imported read-only for reading M2 with `PYTHONDONTWRITEBYTECODE=1`, so
  nothing was written there; nothing in `S/rig` is newer than this package's brief);
- R-SLAB-G's fixed `slabg.py`, `phi.py`, `provider.py` and `ball.py` from `S/rslabg/code_fix/` (byte copies in
  `S/wpe/lib/`);
- SCOPE-R's k3run C0 records (read only);
- `notes/reports/SLAB-G.md` (md5 f6bc1229) for the shape of this report.

Every figure is labelled. FLOAT means a reading of the evaluator's float data or of a stub built from it; such a reading
is never a bound. (computed) means run here. (read) means taken from a file. (estimated) means extrapolated from
measurements. **Nothing in this report is proved:** the test that will prove admissibility is built and selftested, but
its inputs, WP-D's enclosures, do not exist yet.

## Summary

**The risk, in plain words.**
- **At the nodes, the rate test passes in float in all four cases, with almost no margin, but only after the rates are
  re-solved as functions of τ (R1).** λ_max is 0.99878, 0.99540, 0.99635 and 0.99909 for (1, D_A), (2, D_A), (1, D*) and
  (2, D*), against SCOPE-R's 0.9995 / 0.998 (§5.2). A 1 % margin there asks the rates to rise 0.9, 0.5, 0.6 and 0.9 %.
- **The evaluator's own rates, read as the text reads them (at τ, with the tilt, on D^κ), fail at the nodes in three
  cases out of four.** λ_max is 1.067, 1.110, 0.999 and 1.112, and a 1 % margin needs them raised 7.7, 12.1, 0.9 and
  12.3 %. The worst nodes sit at the right end of the u-grid with v above 2.6, where τ₂ reads a_i beyond the node on the
  stretch where a_i falls. On the evaluator's own reading, at (u, v) without the tilt, the same rates pass with 0.4–0.7
  % of slack (λ 0.9946, 0.9939, 0.9956, 0.9934).
- **Between the nodes, the node-fitted rates fail in every case.** On the stub, which interpolates the evaluator's own
  node data, R1's rates reach λ = 1.049, 1.093, 1.146 and 1.176 at points between nodes (§5.4), so a 1 % margin would
  need them 6.0, 10.4, 15.7 and 18.8 % higher. The evaluator's rates reach 1.070, 1.110, 1.013 and 1.127. The τ-LP
  puts its knots at the v-nodes but constrains the rates at τ₂ = v_j + κ(u_i + 10), and it lowers the knots that enter
  the constraints only through interpolation weights; R1's a_i is a sawtooth, and the worst points sit next to its
  lowered knots. No cover, however fine, can pass such rates. Read this way, the test SCOPE-R row E describes (node
  rates from that LP, then a cell test) **fails in float in all four cases.** This is the package's main finding. Its
  direction survives every model of the data between nodes tried (R-WPE: multilinear, log-multilinear, cubic); its size
  does not, and only WP-D's enclosures will fix it. Fitting at the nodes as such is not the cause: on the stub, the
  evaluator's rates in the evaluator's own reading pass between the nodes as well as at them.
- **The remedy turns the failure into a cost.** Solve R1 on the cells of the cover (R1c, §5.6), with each cell's
  upper-bound matrix and the rates' exact minimum over its τ-range. R2 on the same cells then passes by construction: 0
  failing cells of 3,233 to 22,656 in every case at depths 1 and 2. What it costs is φ:
  - +12.6, +11.6, +15.3 and +14.2 % in the Φ ends (Σ wu·a_o + Σ wv·a_i) over R1 at depth 1;
  - +6.5, +6.1, +7.9 and +7.9 % at depth 2;
  - the excess halves with the cell side. A straight line through the two depths puts the limit at 0.4–1.6 % (estimated),
    and R1m, pointwise with a 1 % margin, costs 1.4–2.0 %.
- **What it costs the targets, through the evaluator (FLOAT, computed):**
  - R1 alone raises f by +0.042, +0.002, +0.747 and +0.278 decades. The text's τ-reading is cheaper than the evaluator's
    u-reading, and ϱ moves with f.
  - With the depth-2 R1c rates, f moves by **−0.195, −0.165, +0.122 and −0.159 decades** against the B0 records.
    ϱ moves by −0.320, −0.274, +0.122 and −0.159: in D_A the rule raises x one level and moves part of the loss onto ϱ,
    so ϱ − f falls from 0.150 to 0.025 and from 0.121 to 0.012.
  - A 1 % rate margin on top costs **0.039, 0.031, 0.086 and 0.059 decades** (measured with the rates × 1.01), against
    SCOPE-R's 0.031–0.059. (1, D*) is above that range.
  - So the price of a proved rate test is set by how small WP-D can make its cells and how tight its enclosures are. It
    is no longer a pass-or-fail question.
- **The headroom against wider couplings is small.** With R1's rates, the m = 0 couplings can rise 5.4, 9.3, 0.8 and 7.7
  % before the node test fails (§5.3). At (1, D*), 1 % more of the same-level coupling jℳ_(0,±) at level 4 breaks it.
  Every coupling enclosure wider than that moves the rates by 0.2–0.5 % per 1 % of excess.

**What was built and checked:**
1. **Transcription (§1).** def:tl5-hf-rates (87:3878–3892), eq:tl5-hf-bn (87:4268), the recursion
   eq:tl5-hfxi-recursion (87:10080) and lem:tl5-hfxi-rates (87:10237–10269) are written out with what a proved test
   needs per cell.
2. **Couplings in code (§2).** The evaluator has them as floats, and its recursion is the text's: an independent
   implementation reproduces them to 2.4 × 10⁻¹⁵. RIG-S1's mexact has ℳ and ℋ from jets; ℱ_(m,ϰ) is built from jets
   nowhere. I built no new floats, because the rates do not feel the m ≥ 1 inputs at all: scaling them by 3 moves λ by <
   0.001.
3. **R1 (§3.3, §5.5).** Exact PL rates in τ (Fractions of the LP's floats) for every pair of every case, through a
   patched evaluator whose control reproduces the baseline φ to 7 × 10⁻¹⁵.
4. **R2 (§3.4, §4, §5.4).** A per-cell certificate (Collatz–Wielandt with outward rounding, then diagonal dominance) with
   interval Cholesky as the cross-check, over SLAB-G's provider interface. The selftests are 18 checks with 0 failures,
   including negative controls with planted violations. With the FLOAT stub it reproduces step 3's λ_max at every node of
   every case, always from above, to ≤ 2.8 × 10⁻⁷ relative, and the two methods agree on every cell.
5. **R1c and R1m (§5.6).** The rates fitted to cells and to sub-lattices.

**What WP-D must hand over (§6).** Per cell of a cover of D^κ that reaches u*, and per leaf piece in x:
- outward upper enclosures of the ten entries of 𝔅, of √cΩ̂³, of ℳ_(m,ϰ), ℱ_(m,ϰ) and ℋ_m for m ≤ 3: 43 numbers, or 27
  in the reduced form of lem:tl5-hfxi-couplings (c);
- lower enclosures of the six nonzero diagonal entries of E_o and E_i (four distinct quantities).

Precision is needed in 𝔅 and the m = 0 couplings, ℱ_(0,ϰ) above all; the m ≥ 1 ones can be loose.

**Costs (§7, measured).**
- No job passed 1.9 GB after the repair. The evaluator peaks at 1.85 GB in D*; the stopped job's 4.25 GB was an unblocked
  cover, now blocked in 250s.
- The R2 test costs about 1.3 ms per cell, and R1c about 9 ms per cell plus the LP. The LP sets the memory, growing by
  about 2.7 kB per row, so one job under 2.5 GB holds about 1.06 million rows, or 39,000 cells, and WP-D's cover should
  be adaptive.
- Once WP-D's enclosures exist, WP-E is well under a core-hour per case, the LP at that size excepted (its CPU grows
  faster than linearly in the rows and was not timed near 40,000 cells).

## 1. The condition, transcribed (chapter 87, md5 134adfed; read)

**Where it is used.** thm:tl5-hfaleph4 (87:11984) hypothesis (b) (87:11987): "the rates (1 − ϑ₁) a_o, (1 − ϑ₂) a_i are
admissible for (𝔅_N, E_o^N, E_i^N)", N = 4. lem:tl5-hfv-close (87:6371, the sentence at 87:6383–6385) is where it is
consumed: with â_o := (1 − ϑ₁) a_o and â_i := (1 − ϑ₂) a_i admissible, the linear bulk ñᵀ𝔅_N ñ − 2Ω̂² dφ(J̃) is at most
0. The rates a_o, a_i themselves (not â) enter φ = Φ_o(τ₁) + Φ_i(τ₂), Φ_o(t) = ∫_(−10)^t a_o, Φ_i(t) = ∫_(1/2)^t a_i
(prop:tl5-hf-linear, 87:3920 ff.).

**Admissibility** (def:tl5-hf-rates, 87:3878–3892). For a function 𝔐 on D^κ with values in the symmetric m × m matrices
with nonnegative off-diagonal entries and nonnegative diagonal ℰ_o, ℰ_i: continuous a_o ≥ 0 on [−10, u*] and a_i ≥ 0 on
[1/2, v*] are admissible if at every p ∈ D^κ and every n ≥ 0

    nᵀ ((a_o + κ a_i) ℰ_o + (a_i + κ′ a_o) ℰ_i − 𝔐) n ≥ 0,   a_o = a_o(τ₁(p)), a_i = a_i(τ₂(p))   (eq:tl5-hf-admissible,
    87:3883–3884)

with τ₁ = u + κ′(v − 1/2), τ₂ = v + κ(u + 10), κ, κ′ ∈ (0, 1/4] free in the text with κ′(v* − ½) < u* + 10 and
κ(u* + 10) < v* − ½ (def:tl5-wg-domains, 87:2109–2114; the evaluator, and every figure here, use κ = κ′ = 1/100),
D^κ = {τ₁ ≤ u*, τ₂ ≤ v*}, v* = 7/2, u* = −2 (D_A) or
−11/10 (D*). The remark after it (87:3888–3892): as the off-diagonal entries of the matrix are nonpositive, the
condition is equivalent to positive semidefiniteness, and it is monotone in the tilt, so **nondecreasing** rates that
satisfy it with κ = κ′ = 0 at every point of D̄ satisfy it as stated (τ₁ ≥ u, τ₂ ≥ v).

**The evaluator's reading in the text** (rem:tl5-hf-weight, 87:3970–3975). φ need not be Φ_o(τ₁) + Φ_i(τ₂): any C¹
φ(τ₁, τ₂) ≥ 0 with ∂φ ≥ 0 satisfying eq:tl5-hf-admissible with (a_o, a_i) := ∂_τφ gives eq:tl5-hf-linear. For the
evaluator's φ = Φ_o(u) + Φ_i(v), ∂_τ₁φ = (a_o(u) − κ a_i(v))/(1 − κκ′) and ∂_τ₂φ = (a_i(v) − κ′ a_o(u))/(1 − κκ′), and
the tilted combinations are exactly a_o(u) and a_i(v): the condition becomes the untilted (u, v) reading (M0 of §5.2).
∂φ ≥ 0 holds at every node of D^κ in all four cases (computed by R-WPE). So for prop:tl5-hf-linear the text admits the
evaluator's reading. The remark is not stated for hypothesis (b) of thm:tl5-hfpsi4, thm:tl5-hfpsi and
thm:tl5-hfaleph4, which use the hat rates (1 − ϑ₁) a_o, (1 − ϑ₂) a_i with ϑ₁ ≠ ϑ₂ (lem:tl5-hfv-close); there
(1 − ϑ_k)∂_τkφ does not tilt back to (1 − ϑ₁) a_o(u). The τ-reading below is therefore the text's for hypothesis (b).
What would settle the question is a sentence of the author's extending rem:tl5-hf-weight to hypothesis (b), with the
hat rates for two different ϑ and what replaces Φ_o(u*) + Φ_i(v*) in the constants.

**The matrices** (def:tl5-hf-blocks, 87:3837–3846; def:tl5-hf-coupling, 87:4253–4272). 𝔅 = 2Ω̂²(𝔟_ϰλ), indices
(+, −, ∥, 0), 𝔟_ϰϰ the largest eigenvalue of ℬ_ϰϰ (either sign), 𝔟_ϰλ ≥ 0 the norm of ℬ_ϰλ;
E_o = diag(cΩ̂², 0, cΩ̂², 2Ω̂² z̲), E_i = diag(0, Ω̂², Ω̂², 2Ω̂² z). At level N, size 4(N + 1), indexed by (j, ϰ):

    𝔅_N = diag(𝔅, …, 𝔅) + 𝔒 + 𝔒ᵀ,   𝔒_((j,σ),(j′,ϰ)) = √c Ω̂³ μ^((j−j′)/2) ℭ_(jj′ϰ)  (σ ∈ {±}, j′ ≤ j)   (eq:tl5-hf-bn,
    87:4268)

the other entries of 𝔒 zero; E_o^N, E_i^N block diagonal with N + 1 copies. So the couplings sit only in the rows (j, +)
and (j, −) (and their transposed columns), against every component ϰ of every lower or equal level j′; the diagonal
entry ((j, ±), (j, ±)) carries 2√cΩ̂³ ℭ_(jj±).

**The couplings through ℭ^Ξ** (def:tl5-hfxi-terms 87:10052–10072; lem:tl5-hfxi-couplings 87:10074–10106).
ℳ_(m,ϰ), ℋ_m, ℱ_(m,ϰ) (0 ≤ m ≤ N − 1) are the operator norms at p of v ↦ (𝔭²_K·ℛ^V v)_K, L ↦ (𝔭²_K·ℛ^L L)_K and
(D, Y) ↦ (𝔭²_K·(ℛ^D D + ℛ^Y Y) + 𝔭¹_K·D + 𝔭⁰_K·Y)_K over the words K of length m + 1 (Euclidean norm of the family),
restricted to the ϰ-component for ℳ and ℱ; ℳ_(m,0) = 0. The recursion (eq:tl5-hfxi-recursion, 87:10080):

    ℭ^Ξ_(00ϰ) = 0;  ℭ^Ξ_(jj′ϰ) = Σ_(m=0)^(j−1) C(j, m+1) (δ_(j′,j−m) ℳ_(m,ϰ) + δ_(j′,j−1−m) ℱ_(m,ϰ) + ℋ_m ℭ^Ξ_(j−1−m,
    j′, ϰ))

(0 for j′ > j). (a) (87:10087): ℭ ≤ ℭ^Ξ, so 𝔅_N is entrywise at most the matrix of eq:tl5-hf-bn formed with ℭ^Ξ.
(c) (87:10101–10106): ℭ^Ξ is nondecreasing in each input, and ℳ_(m,±) ≤ 2^(−1/2) ℳ_m, ℳ_(m,∥) ≤ ℳ_m,
ℱ_(m,±) ≤ 2^(−1/2) ℱ^D_m, ℱ_(m,∥) ≤ ℱ^D_m, ℱ_(m,0) ≤ ℱ^Y_m. **Which norm enters where:** ℳ_(m,ϰ) enters
ℭ^Ξ_(j, j−m, ϰ) (the block m levels down the diagonal; m = 0 is the same-level coupling ℭ^Ξ_(jjϰ) = j ℳ_(0,ϰ));
ℱ_(m,ϰ) enters ℭ^Ξ_(j, j−1−m, ϰ); ℋ_m multiplies the lower levels' ℭ^Ξ_(j−1−m, j′, ϰ), so it reaches every j′ ≤ j − 1 −
m. At N = 4 the inputs are 3 × 4 ℳ, 4 × 4 ℱ (or 4 ℱ^D and 4 ℱ^Y) and 4 ℋ per point. ℳ′_m, ℱ′_m, ℋ′_m (𝒜^Ξ, 𝒬^Ξ) do not
enter the rates; 𝔮^Ξ enters s_N, not the rates.

**On cells** (lem:tl5-hfxi-rates, 87:10237–10269). For a cover 𝒰₁, …, 𝒰_L of D^κ and per cell: 𝔐̄_ℓ symmetric with
nonnegative off-diagonal entries ≥ 𝔐(p) entrywise, Ē_(o,ℓ) ≤ ℰ_o(p), Ē_(i,ℓ) ≤ ℰ_i(p), 0 ≤ α_ℓ ≤ a_o(τ₁(p)),
0 ≤ β_ℓ ≤ a_i(τ₂(p)) on 𝒰_ℓ ∩ D^κ. (a) 𝔘_ℓ := (α_ℓ + κβ_ℓ) Ē_(o,ℓ) + (β_ℓ + κ′α_ℓ) Ē_(i,ℓ) − 𝔐̄_ℓ positive
semidefinite for every ℓ ⇒ admissible. (b) the allocation of lem:tl5-hf-allocation (87:3894–3911) for the constant
matrices: d_ϰ = max(0, 𝔐̄_ϰϰ + Σ_λ 𝔐̄_ϰλ t_ϰλ) and α_ℓ, β_ℓ at least α_o, α_i of eq:tl5-hf-alpha (it drops the κ terms;
with θ free it is d_ϰ ≤ α_ℓ Ē_(o,ϰϰ) + β_ℓ Ē_(i,ϰϰ)). (c) for thm:tl5-hfpsi4/thm:tl5-hfpsi (and so for the identical
(b) of thm:tl5-hfaleph4): apply (a) with 𝔐 := 𝔅_N, ℰ := E^N and the rates (1 − ϑ₁) a_o, (1 − ϑ₂) a_i; 𝔐̄_ℓ may be
eq:tl5-hf-bn formed with upper bounds of the entries of 𝔅, of √cΩ̂³, and with ℭ^Ξ formed from upper bounds of the
numbers of def:tl5-hfxi-terms. The remark at 87:10518: lem:tl5-hfxi-rates has no margin in its statement.

**What a proved test therefore needs per cell** (deduced): upper bounds of the ten entries 𝔅_ϰλ (κ ≤ λ), of √cΩ̂³, of
ℳ_(m,ϰ) (or ℳ_m), ℱ_(m,ϰ) (or ℱ^D_m, ℱ^Y_m), ℋ_m for m ≤ 3; lower bounds of cΩ̂², Ω̂², 2Ω̂²z̲, 2Ω̂²z; the exact
minimum of the PL rates over the cell's τ-ranges; μ, ϑ₁, ϑ₂, κ exactly.

## 2. The couplings in code (read and computed)

SCOPE-R's row R2 says the couplings are "not in any code". That is true of enclosures, not of floats. Three things exist.

1. **The evaluator's recursion is the text's recursion, with float inputs.** COMB27's `levelM_dz.py` (md5 38c26247)
   `couplings()` (lines 121–173) runs, per order s = m, `C[j][j−s] += C(j, s+1)·mv`, `C[j][j−1−s] += C(j, s+1)·(P2+P1)·w`
   (w = (2^(−1/2), 2^(−1/2), 1, 0)), `C[j][j−1−s][0-slot] += C(j, s+1)·(P3+P0)`, and `C[j][j′] += C(j,
   s+1)·Q11·C[j−1−s][j′]`. That is eq:tl5-hfxi-recursion with ℳ_(m,ϰ) ↔ `mv` (per component, P-HF's exact same-level
   norms `ex_mp`, `ex_mm`, `ex_mpar` times the growth ratio g_s), ℱ^D_m ↔ P2 + P1, ℱ^Y_m ↔ P3 + P0 (with
   lem:tl5-hfxi-couplings (c)'s 2^(−1/2) on ±), ℋ_m ↔ Q11 = π¹¹ times g_s. `bulkN()` (175–188) is eq:tl5-hf-bn, divided
   by (1 − ϑ) with ϑ = 0.01, which the rate computation multiplies back (1710), so the evaluator's rates are rates for
   𝔅_N itself and `RATES = LP/(1 − t)` puts ϑ₁ = t1, ϑ₂ = t2 (A-APPC4 §1.2). **Checked (computed):** an independent
   implementation of eq:tl5-hfxi-recursion from the text (`r2/ratetest.py: couplings_up`), fed the evaluator's per-order
   inputs, reproduces its C to 2.4 × 10⁻¹⁵ relative at every node of (1, D_A), and 𝔅_N rebuilt from the dump reproduces
   the evaluator's ray rates to 3 × 10⁻¹⁵.
2. **RIG-S1's `rig/mexact.py`** computes ℳ_(m,ϰ), ℳ_m, ℳ′_m, ℋ_m, ℋ′_m for m ≤ 3 as the operator norms of
   def:tl5-hfxi-terms, from the order-five jets, on lattices, sampled over 16 phases of [0, π/4]² (FLOAT). Against the
   evaluator's growth-model inputs they are lower in the median (−0.08 to −0.18 decades) with sup ratios from −0.7 to
   +0.35 decades (RIG-S1 §4, read); m = 0 equals the evaluator's three-phase `exactm` to 10⁻⁵.
3. **ℱ_(m,ϰ) is built from jets nowhere.** It needs 𝔭¹_K, 𝔭⁰_K and the parts ℛ^D, ℛ^Y of the recovery map; the evaluator
   carries it only in its product form (P1, P0 from G0's column bounds; P2 = |π| g K_rec (√3 + 8/3) √7 · 3 DZ1 and
   P3 = |π| g (K_rec (√3 + 8/3) √7 · 2 DZ2 + r₀), DZ1 and DZ2 PROVED pointwise enclosures since DZ-FIX, the rest float).

**I did not build new coupling floats from the jets.** They exist for ℳ and ℋ (mexact), and step 3 measured which inputs
the rates feel (§5.3): scaling every m ≥ 1 input by 3 moves the node λ_max by less than 0.001 at (1, D_A), so the
growth-model inputs that mexact replaces do not matter for the rates; what the rates feel is the m = 0 cross-level
coupling, which is ℱ_(0,ϰ) (the product form) and ℋ_0 times the same-level ℳ_(0,ϰ). Building ℱ_(0,ϰ) from jets is the
operator-norm work SCOPE-R assigns to WP-D; it is the one input whose float value is a model rather than a sampled norm.

**How far the floats are from a bound** (deduced; no enclosure exists to measure against): every input is (i) a value at
the evaluator's 24–48 × 37 × 15 nodes, with nothing between them; (ii) for ℳ_(0,ϰ) and ℋ_0 a maximum over three (or 16)
phases, not a supremum over the torus; (iii) for ℱ_(0,ϰ) a product of norms whose domination of the operator norm is not
checked; (iv) not outward-rounded; and 𝔅 itself is `lemmaF.assemble` + `merge4` in float. The measured headroom (§5.3)
says how much of that distance the rates can absorb: at (1, D_A) the m = 0 cross-level couplings can rise about 5–7 %
before the node test fails, and all couplings together 0.8–9 % over the four cases.

## 3. Machinery and interfaces

All code is in S/wpe/, stdlib plus numpy and scipy (the LP only), and imports the R-SLAB-G copies of `slabg.py`,
`phi.py`, `provider.py` and `ball.py` (S/wpe/lib/, byte copies of S/rslabg/code_fix/; md5s in §9). Nothing under
S/comb27, S/rig*, S/rslabg or the repository was written.

### 3.1 The evaluator copy and its dump (`ev/levelM_wpe.py`)

`ev/levelM_wpe.py` is COMB27's `levelM_dz.py` (md5 38c26247, copied as `ev/levelM_ref.py`) with two environment-gated
patches, one ungated line that keeps a reference to the per-order inputs for the dump (`COUPL_PER[0] = per` in
`couplings()`), and a `WPE_EXIT` switch inside the dump branch; with neither variable set it is the reference program
(checked: B0 at (1, D_A) reproduces SCOPE-R's C0 to every printed digit, §5.1).

- `WPE_DUMP=1`: after the line that prints the rays and LPs, the run writes `wpe_<TAG>_4_<u*>_<mu>.npz` with the
  level-zero bulk 𝔅 (`B4`), the diagonals of E_o and E_i (`Eo4`, `Ei4`), Ω̂² and c, the couplings ℭ_(jj′ϰ) as the
  program formed them (`C`, shape (N + 1, N + 1, points, 4)), the per-order inputs (`mv_s`, `P1_s`, `P0_s`, `P2_s`,
  `P3_s`, `Q11_s`, `cs_s`, s = 0..3), μ, ϑ = THETA, κ, the node grids, the ray rates `ar0`, the LP rates of every pair
  (`ro_k`, `ri_k`) and the pair list. The run then continues unchanged.
- `WPE_PHI=<npz>`, `WPE_PHIMODE=tau|rect|u`: in the loop over PAIRS, φ is replaced by Φ_o + Φ_i formed exactly from PL
  rates given at the nodes (the R1 npz), read at τ₁ = u + κ′(v − ½) and τ₂ = v + κ(u + 10) (`tau`; with τ clamped at u*,
  v*, the rates constant beyond the last node), at unclamped τ (`rect`), or at u and v (`u`, the control: it must
  reproduce the baseline). Downstream the rates enter only through φ (lef = φ/2, ephi_t = φ[:, −1]/2), so this patch is
  all of R1's effect.

`ev/run1.sh` runs one case at COMB27's fixed choices (seed, u*, μ, θ, ϑ₂, SB, split; the q_dDK environment),
`ev/chainR.sh` runs several in sequence and writes CPU-seconds (RUSAGE_CHILDREN) and the peak resident size to
`ev/cpu.log`.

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

λ_max over the nodes is the factor by which the hat rates fall short (λ > 1) or have slack (λ < 1); restoring a 1 %
margin needs the rates multiplied by 1.01·λ_max. `margins.py` also scales every coupling by γ (𝔒 → γ𝔒) and `cdecomp.py`
finds by bisection the γ* at which λ_max reaches 1 when all, the same-level (ℭ_(jj)), the cross-level (ℭ_(jj′), j′ < j)
or the m ≥ 1 inputs alone are scaled, and reports the Perron vector at the worst node.

### 3.3 R1: the τ-rates as exact PL functions (`r1/build_r1.py`)

For every pair (t1, t2) of the run's PAIRS, the LP of `margins.tlp`: unknowns the rates at the u-nodes and v-nodes;
objective the evaluator's weights (wu/(1 − t1), wv/(1 − t2) for t1 ≠ t2, as in levelM_dz.py); constraints, at every node
p of D^κ, that the point (A_o + κA_i, A_i + κ′A_o), A_o = a_o(τ₁(p)), A_i = a_i(τ₂(p)) read by linear interpolation
(constant beyond the last node), lies above the inner polygon of the ray points (the evaluator's construction,
`lemmaF.lp_rates`); the variant `nt` is RIG-S1's `rigio.lp_rates_tilt` (the same without the κ terms). The rates
entering φ are the LP values divided by (1 − t), as the evaluator's. Output: `r1/phi_<case>_{t,nt,ev}.npz` for the
patched evaluator and `r1/rates_<case>.json`, the chosen pair's rates as Fractions (nodes and values, exactly the float
values), with Φ_o(u*) and Φ_i(v*) exact (phi.PLRate). The PL functions are exact rationals; what they are fitted to is
FLOAT (the evaluator's ray data).

### 3.3b R1m: τ-rates with a margin between the nodes (`m/r1m.py`)

The same LP with the constraint points separated from the rate nodes: the points are a SUB × SUB lattice per rectangle
of the evaluator's (u, v) grid (its nodes among them), clipped to D^κ, plus the strip from the last u node to u* where
the grid stops short (D_A). At each point the stub's multilinear interpolants (the inputs R2 reads) give 𝔅_N per x node
through `ratetest.mbar` (eq:tl5-hf-bn with eq:tl5-hfxi-recursion), the ray points are recomputed there
(λ_max(D^(−1/2)𝔅_N D^(−1/2)), D = E_o + tE_i, the 21 slopes of the evaluator, maximised over x), and the LP of §3.3
(rates PL on the evaluator's u- and v-nodes, read at τ, with the tilt) is solved with the ray points multiplied by
MARGIN, so that λ ≤ 1/MARGIN at every constraint point. Used here with SUB = 4 and MARGIN = 1.01:
`r1/phi_<case>_m4_1.01.npz` (the chosen pair replaced, the other pairs keeping the R1 rates) and
`m/r1m_<case>_m4_1.01.json`. FLOAT in what it is fitted to; the PL functions are exact.

### 3.4 R2: the per-cell test (`r2/ratetest.py`, `r2/stub.py`)

`RateTest(provider, N, μ, ϑ₁, ϑ₂, u*)` takes a provider of SLAB-G's interface (§2.4: `cell(name, C, ids)` returning
outward intervals per cell and leaf piece, `rates()` returning the two `phi.PLRate`) and a `slabg.Cells` cover of D^κ
(exact Fraction rectangles with their exact τ-ranges). Per cell ℓ and leaf piece:

1. 𝔐̄_ℓ is eq:tl5-hf-bn formed from the upper ends of the provider's `B_k_l`, `sqcO3` and the couplings, with
   μ^((j−j′)/2) rounded up from the exact μ and ℭ^Ξ formed by eq:tl5-hfxi-recursion (`couplings_up`) from upper ends of
   `M_m_k` (or `M_m` with lem:tl5-hfxi-couplings (c)'s 2^(−1/2), rounded up), `F_m_k` (or `FD_m`, `FY_m`) and `H_m`.
   This is lem:tl5-hfxi-rates (c). A negative off-diagonal upper end of 𝔅 is refused (the text's 𝔐 has nonnegative
   off-diagonals).
2. α_ℓ = (1 − ϑ₁)·min a_o over the cell's exact τ₁-range (exact, in Fractions: `rate_min_exact` of
   `S/rwpe/code_fix/ratetest.py`; `PLRate.rate_min`, which the first version called, rounds the range's ends to binary64
   and returned up to 1.3 × 10⁻¹⁵ relative above the minimum in about a fifth of the cells, R-WPE M1), rounded down;
   β_ℓ likewise;
   the diagonal D_ℓ = (α_ℓ + κβ_ℓ)Ē_o + (β_ℓ + κ′α_ℓ)Ē_i from the lower ends of `Eo_k`, `Ei_k` (clipped at 0), rounded
   down.
3. **The certificate.** x > 0 from the float Perron vector of D^(−1/2) 𝔐̄ D^(−1/2) (perturbed to be strictly positive);
   λ_ℓ = max_ϰ (𝔐̄x)_ϰ / (Dx)_ϰ with numerator rounded up and denominator down. λ_ℓ ≤ 1 implies 𝔐̄x ≤ Dx, so with
   X = diag(x) the matrix X(D − 𝔐̄)X has nonpositive off-diagonal entries and nonnegative row sums: it is diagonally
   dominant and PSD by Gershgorin, and so is D − 𝔐̄ = 𝔘_ℓ. That is lem:tl5-hfxi-rates (a). The number λ_ℓ is an upper
   bound of λ_max(D^(−1/2)𝔐̄D^(−1/2)) for every x > 0 (Collatz–Wielandt) and equal to it at the Perron vector, so the
   certificate loses nothing but rounding (measured: 9.3 × 10⁻¹¹ to 2.8 × 10⁻⁷ relative over the four cases, §5.4). With
   κ = κ′ = 0 the same inequality is the allocation of lem:tl5-hf-allocation with t_ϰλ = x_λ/x_ϰ and θ free
   (lem:tl5-hfxi-rates (b)).
4. **Cross-check:** interval Cholesky of D_lo − 𝔐̄ (`chol_iv`): every pivot's lower end > 0.
5. A cell passes when λ_ℓ ≤ 1 on every leaf piece. `cover()` splits failing cells (`Cells.children`) to a depth limit.
   Cells are processed in blocks of 250 (memory, §7).

**Memory.** The first validation run held every cell of a depth-four cover at once (19,382 cells × 15 leaf pieces × a 20
× 20 matrix, several copies) and peaked at 4.25 GB; it was stopped. `RateTest.test` now forms 𝔐̄ and D for blocks of 250
cells and frees them before the next block; `validate.py` runs its parts separately; every job runs through `jr.py`,
which reads VmHWM every second and kills the job (by its own PID) if its resident size passes 2,400 MB. Measured peaks
are in §7.

`stub.py` is the FLOAT provider: `provider.GridFloatProvider` on the evaluator's (u, v) nodes with leaf pieces in x, fed
from the dump (the names in §6, with values the program's own: `mv`, P2 + P1, P3 + P0, Q11 per order), multilinear
between nodes, and the rates as `PLRate`s through the given node values (the evaluator's RATES, or the R1 τ-rates). Its
readings are FLOAT and never a bound.

### 3.5 R1c: the rates fitted to the cells (`m/r1c.py`)

This is the design recommended for the proved run (§6). `r1c.py CASE DEPTH [MARGIN]`:
1. **The cover.** It takes the evaluator's grid rectangles clipped to D^κ, together with the column out to u* where the
   grid stops short, and refines every one uniformly DEPTH times (`slabg.grid_cells`, exact Fractions).
2. **The ray points.** Per cell and leaf piece, it reads the provider's upper ends into 𝔐̄_ℓ (`ratetest.mbar`, so exactly
   the matrix R2 certifies) and its lower ends into Ē_o, Ē_i (clipped at 0). It computes λ_max(D^(−1/2)𝔐̄_ℓD^(−1/2)),
   D = Ē_o + tĒ_i, over the evaluator's 21 slopes t and maximises over the pieces. Cells are taken in blocks of 250.
3. **The LP.** The unknowns are:
   - the hat rates at the evaluator's u- and v-nodes (PL, constant outside, read at τ);
   - per cell, two auxiliaries α_ℓ and β_ℓ.

   α_ℓ ≤ â_o(c) at every candidate c of the cell's exact τ₁-range: its two ends and the rate nodes inside, where the
   minimum of a PL function over an interval is attained. β_ℓ is bounded the same way in τ₂. Then
   (α_ℓ + κβ_ℓ, β_ℓ + κ′α_ℓ) must lie above MARGIN × (1 + 10⁻⁶) × the inner polygon of the cell's ray points. The
   objective is the evaluator's weights. The LP is always feasible, since its constraints are lower bounds on nonnegative
   unknowns.
4. **The check.** It divides by (1 − ϑ) as in §3.3 and runs `RateTest` (§3.4) on **the same cells** with the fitted
   rates. By construction that test must pass, and on the stub it did on every cell of every case (§5.6).
5. **The output.** `r1/phi_<case>_c<DEPTH>.npz`, with the chosen pair replaced and the other pair keeping the R1 rates,
   and `m/r1c_<case>_d<DEPTH>.json`, which carries the cell count, the rows, the R2 maximum, the Φ ends, the rate ratios
   to R1 and CPU-seconds by phase.

**Why it works.** The polygon is inside the admissible set: {(A, B) : AĒ_o + BĒ_i − 𝔐̄ ⪰ 0} is convex and closed upwards,
and the ray points lie on its boundary. The rates enter the test only through their minimum over the cell.

Two small tools sit beside it. `jr.py` is the job runner: nice 19, one BLAS thread, VmHWM read every second, kill at
2,400 MB, a line in `jobs.log`. `m/nodecheck.py` re-reads which nodes lie in D^κ in exact arithmetic.

## 4. Selftests with negative controls (computed)

`python3 r2/selftest.py` (log `r2/selftest.log`): **18 checks, 0 failures**, about 6 CPU-seconds.

| check | what it defends | result |
|---|---|---|
| certificate ≥ λ_max on 400 random 20 × 20 Metzler matrices | the Collatz–Wielandt direction (an underestimate would pass a failing cell) | PASS, min rel 0 |
| certificate = λ_max at the Perron vector | that the certificate loses nothing but rounding | PASS, max rel 1.7 × 10⁻⁹ |
| λ = 1.001 and 1.00001 (U not PSD, least eigenvalue −2 × 10⁻⁴, −2 × 10⁻⁶) | **negative control**: a matrix known not PSD must fail | PASS: both the certificate and the interval Cholesky refuse |
| λ = 0.999 and 0.99999 (U PSD) | the test is not vacuous | PASS: both accept |
| U = [[1, −2], [−2, 1]] | **negative control**, by hand | PASS: refused by both |
| U = [[2, −2], [−2, 2]] (PSD, singular) | outward rounding cannot certify a margin of 0 | λ = 1 + 7 × 10⁻¹⁶: not certified, as it should not be; Cholesky refuses too |
| ℭ^Ξ at N = 2 = the hand-expanded recursion | the recursion transcribed in code | PASS, rel 2.2 × 10⁻¹⁵, every entry rounded up (min difference ≥ 0) |
| ℭ^Ξ_(00ϰ) = 0, ℭ^Ξ_(jjϰ) = jℳ_(0,ϰ) | the two closed forms the text states | PASS |
| synthetic N = 0 and N = 1 problems, admissible | the cover passes what is admissible | PASS (max λ 0.74, 0.77) |
| the same with a planted rate drop at u = −6 | **planted rate violation must be caught**, and only there | PASS: 12 cells fail, all with u₀ ∈ [−7, −6] |
| the same with a planted bulk entry at (−4, 1.5) | a planted 𝔐 violation is caught locally | PASS: 4 cells fail, the four around the point |
| N = 1 with ℳ_(0,+) × 3000 at one node | a planted coupling is caught locally | PASS: 4 cells fail |
| a negative off-diagonal upper bound of 𝔅 | the hypothesis of def:tl5-hf-rates is enforced | refused (assertion) |

The recursion check's printed error varies between runs (1.8–2.2 × 10⁻¹⁵), because `RateTest.names` is a set iterated
in hash order. Not covered by these checks: ϑ ≠ 0; the reduced `M_m` and the per-component `F_m_k` paths of
`couplings_up` (the stub delivers the other two); the rate minimum over a τ-range that is not binary64 (added in
`S/rwpe/code_fix/selftest_fix.py`, with a negative control on which the old `rate_min` fails); the one-ulp column at
u = −10 that `grid_cells` adds; and R1c, which has no selftest.

On the evaluator's data the planted-violation control is §5's V2 itself: at the 35 (u, v) nodes where the evaluator's
rates read at τ fall short (M1), the certificate fails at exactly those nodes and the interval Cholesky agrees at all
810.

## 5. Validation against the evaluator, case by case (FLOAT throughout; computed)

### 5.1 The baselines

Each case was run once through `ev/levelM_wpe.py` at COMB27's fixed choices with the dump on (`WPE_DUMP=1`, no other
change). The runs reproduce the records the R1 differences are taken against:

| case | grid (u × v × x) | nodes in D^κ | pair (ϑ₁, ϑ₂) | log₁₀ f | log₁₀ ϱ | CPU-s | peak RSS |
|---|---|---|---|---|---|---|---|
| (1, D_A) | 24 × 37 × 15, u ≤ −2.0228 | 811 of 888 (810 exact) | (0.005613, 0.03) | −19.61018 | −19.46025 | 188.7 | 1,056 MB |
| (2, D_A) | 24 × 37 × 15, u ≤ −2.0228 | 811 of 888 (810 exact) | (0.001871, 0.01) | −18.51722 | −18.39618 | 172.9 | 1,056 MB |
| (1, D*) | 48 × 37 × 15, u ≤ −1.1 | 1,450 of 1,776 (1,449 exact) | (0.004297, 0.1) | −26.68258 | −26.51394 | 208.2 | 1,845 MB |
| (2, D*) | 48 × 37 × 15, u ≤ −1.1 | 1,450 of 1,776 (1,449 exact) | (0.001289, 0.03) | −23.67693 | −23.67402 | 206.3 | 1,846 MB |

(1, D_A) and (1, D*) equal SCOPE-R's k3run C0 records to every printed digit (read:
`S/scoper/k3run/levelV_s1_*_C0.json`). All four lie 0.007–0.016 decades above COMB27's XSC records (−19.61750,
−18.52882, −26.69710, −23.69334, read), because the fixed-choice option list changes the program's HMAX; that is a
difference of run set-up, not of the rates, and every R1 difference below is taken against these B0 runs on the same
code path. At (2, D*) the fixed-choice run's ϱ − f is 0.003 decades, not COMB27's 0.039. The node counts are
margins.py's, which admits τ ≤ bound + 10⁻¹²; in exact arithmetic one corner node, (−10, 7/2) in binary64, falls outside
D^κ in every case (§5.4).

### 5.2 The node margins (step 3)

λ is λ_max(D^(−1/2) 𝔅_N D^(−1/2)) at a node, maximised over the 15 x-nodes; the rates are the hat rates (1 − ϑ₁)a_o,
(1 − ϑ₂)a_i; λ ≤ 1 is admissibility at that node, and 1.01·λ_max − 1 is the rise of the rates that restores a 1 % margin.

| reading | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| M0: evaluator's rates, read at (u, v), no tilt (the evaluator's own constraint) | 0.99455 | 0.99389 | 0.99559 | 0.99344 |
| **M1: evaluator's rates read as the text reads them (τ, tilt, D^κ)** | **1.06674** | **1.11005** | 0.99916 | **1.11163** |
| nodes failing M1 | 35 of 811 | 32 of 811 | 0 of 1,450 | 43 of 1,450 |
| where M1 is largest (u, v) | (−2.379, 3.061) | (−2.0228, 2.634) | (−1.322, 2.750) | (−1.368, 2.634) |
| rise of the evaluator's rates for a 1 % margin | 7.7 % | 12.1 % | 0.9 % | 12.3 % |
| M1n: the same without the tilt | 1.08689 | 1.12935 | 1.02006 | 1.13510 |
| M2: RIG-S1's τ-LP (`rigio.lp_rates_tilt`, no tilt in the LP), read with the tilt | 0.98534 | 0.98328 | 0.98604 | 0.97606 |
| M2n: the same read without the tilt | 0.99874 | 0.99679 | 0.99891 | 0.99940 |
| **M3: the τ-LP with the tilt in its constraints (R1)** | **0.99878** | **0.99540** | **0.99635** | **0.99909** |
| where M3 is largest (u, v) | (−9.309, 0.551) | (−8.947, 3.477) | (−1.162, 2.388) | (−9.309, 0.500) |
| **rise of the R1 rates for a 1 % margin at the nodes** | **0.9 %** | **0.5 %** | **0.6 %** | **0.9 %** |

Against SCOPE-R's figures (RIG-S1: λ_max 0.9995 at (1, D_A) and 0.998 at (1, D*) for G0w's τ-LP): those were G0w's rates
on G0w's data, so they are a different set of rates on a different 𝔅_N; the comparable readings here are M2n (the same
LP construction, read the same way) at 0.99874 and 0.99891, and M3 (the LP the text's condition actually asks for) at
0.99878 and 0.99635. RIG-S1's "11.7 % at (1, D_A)" for G0w's node rates read at τ is the analogue of M1 here (7.7 %).

What the table says, plainly:
- **At the nodes, the text's condition passes only once the rates are re-solved on τ with the tilt.** Then it passes in
  all four cases with 0.1–0.5 % of slack. That is what an LP that binds by construction leaves: the slack comes from the
  21-ray inner polygon, not from any margin asked for. The smallest margin sits at the left edge, u ≈ −9.3, except at
  (1, D*), where it sits near u*.
- **The evaluator's own rates fail the text's reading in three cases out of four**, and the failure sits where the
  evaluator never looks: at (2, D_A) on its last u node, and in all three failing cases at u near the right end and v
  above 2.6. There τ₂ = v + (u + 10)/100 reads a_i up to 0.08 beyond the node, on the stretch where a_i falls: it peaks
  at v ≈ 1.87–2.0 and falls steeply on 2.5 ≤ v ≤ 3, to a fifth or less of its peak at v*.
- a_o is nondecreasing in every case, but a_i is not: its worst step falls by 23, 33, 28 and 41 %. So the remark after
  def:tl5-hf-rates (87:3888–3892), which would let rates checked at κ = 0 stand at κ > 0, does not apply to a_i.

### 5.3 Which couplings the rates feel (`m/cdecomp.py`)

With the rates held fixed, every coupling is scaled by γ (𝔒 → γ𝔒) and γ* is the factor at which the node λ_max reaches 1;
the same for the same-level couplings ℭ_(jj) alone, the cross-level ℭ_(jj′) (j′ < j) alone, and the m ≥ 1 inputs alone
(ℳ_(m,ϰ), ℱ_(m,ϰ), ℋ_m for m ≥ 1 scaled inside the recursion). γ* − 1 is the headroom a coupling enclosure can take
before the rates must move. (1, D_A) with 18 bisection steps, the others with 12 (relative resolution about 2 × 10⁻⁴).

| γ* (rates of M3, the R1 τ-rates) | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| all couplings | 1.054 | 1.093 | **1.008** | 1.077 |
| same-level only (ℭ_(jj) = jℳ_(0,ϰ)) | 1.213 | 1.808 | **1.010** | 1.167 |
| cross-level only (ℭ_(jj′), j′ < j) | 1.055 | 1.098 | 1.043 | 1.140 |
| m ≥ 1 inputs only | > 3 | > 3 | 2.16 | > 3 |
| the same with the evaluator's rates (M0), all | 1.066 | 1.071 | 1.009 | 1.074 |
| worst node at γ = 1.25 (u, v), Perron vector's leading components | (−2.02, 2.51): (3,+), (4,+), (3,0) | (−2.38, 2.00): (3,+), (4,+), (2,+) | (−1.16, 2.26): (4,+), (4,−), (3,+) | (−1.14, 2.39): (4,+), (3,+), (4,−) |

So: (i) the m ≥ 1 inputs, the ones the evaluator takes from its growth model and RIG-S1's mexact replaces, do not matter
for the rates (a factor 2–3 on all of them is needed to move the test); (ii) what decides it is the m = 0 couplings,
cross-level (ℱ_(0,ϰ), and ℋ₀ times ℳ_(0,ϰ)) in D_A and at (2, D*), and **the same-level couplings jℳ_(0,±) at level 4 at
(1, D*), where 1 % more of them breaks the node test** even with the re-solved rates; (iii) the headroom is 0.8 % to 9
%, so an enclosure of the m = 0 couplings that is wider than the float by more than that moves the rates, and the rates
then move by a fraction of the excess: from γ = 1.25 to 1.5, λ_max rises by 0.30, 0.25, 0.52 and 0.19 per unit of γ in
the four cases (computed, M3), so each 1 % of coupling enclosure beyond the headroom asks 0.2–0.5 % more rate.

### 5.4 R2 on the FLOAT stub: does it reproduce step 3, and what does it say between the nodes (`r2/validate.py`)

All of this is the rate test of §3.4 run on `stub.py` (the evaluator's dumped node values, interpolated multilinearly),
so every number is FLOAT. Four parts, each per case.

**V1, the recursion.** `couplings_up` (eq:tl5-hfxi-recursion written from the text, rounded up) fed the stub's per-order
node values equals the evaluator's dumped ℭ to 2.38–2.42 × 10⁻¹⁵ relative at every point of every case, never below it.

**V2, the node cells (the reproduction step 3 asks for).** A degenerate cell at every node of D^κ, read through the
provider, certified by §3.4's test:

| | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| node cells | 810 | 810 | 1,449 | 1,449 |
| evaluator's rates: certified max λ (= M1 of §5.2) | 1.066736 | 1.110048 | 0.999161 | 1.111632 |
| … cells passing (certificate / interval Cholesky) | 775 / 775 | 778 / 778 | 1,449 / 1,449 | 1,406 / 1,406 |
| R1 τ-rates: certified max λ (= M3) | 0.998783 | 0.995405 | 0.996354 | 0.999094 |
| … cells passing | 810 / 810 | 810 / 810 | 1,449 / 1,449 | 1,449 / 1,449 |
| certificate against eigh, relative | [2.8e-10, 1.7e-8] | [1.7e-10, 1.1e-8] | [9.3e-11, 2.8e-7] | [1.8e-10, 5.3e-8] |

The certificate reproduces step 3's λ_max in every case, always from above, and the interval Cholesky agrees with it
cell by cell (810, 810, 1,449, 1,449 agreements). The failing node cells of the evaluator's rates are exactly M1's
failing nodes (35, 32, 0, 43 (u, v) nodes, seen as 35, 32, 0, 43 failing node cells). One node in every case is in
margins.py's set (811, 1,450) and not in V2's (810, 1,449). It is the corner node (u, v) = (−9.999999999999998, 3.5),
the binary64 value of the grid's −10, at which τ₂ = v + κ(u + 10) exceeds v* = 7/2 by 1.8 × 10⁻¹⁷ in exact arithmetic of
its coordinates (`m/nodecheck.py`, computed). margins.py admits τ ≤ bound + 10⁻¹², while the cells clip D^κ exactly, so
the exact reading is the text's. The node is far from where any test binds.

**Base cells (one cell per grid rectangle, clipped to D^κ, with the column out to u* at D_A).** Far too coarse: λ_max
1.42 to 1.62 for every set of rates in every case, 530–970 cells failing of 846 or 1,485, because a cell takes every
entry at its own worst corner and the rates at their minimum over the cell's τ-range. Reading the x-leaf per interval
instead of per node ('intervals') adds 0.4 to 7 % more (1.53 against 1.52 at (1, D_A), 1.66 against 1.55 at (1, D*) for
the R1 rates).

**PT, between the nodes.** Degenerate cells at a 4 × 4 lattice per grid rectangle (12,526 points in D_A, 22,620 in D*;
the strip beyond D_A's last u node included and reported apart). This is the limit a cover approaches as its cells
shrink, on the stub's interpolated data:

| | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| **R1 τ-rates: sup λ** | **1.04929** | **1.09257** | **1.14583** | **1.17616** |
| at (u, v) | (−2.023, 2.451) | (−2.434, 2.451) | (−1.122, 2.196) | (−1.115, 1.772) |
| … at the nodes | 0.99878 | 0.99540 | 0.99635 | 0.99909 |
| … points failing (all off the nodes) | 86 | 226 | 62 | 324 |
| evaluator's rates: sup λ | 1.07007 | 1.11005 | 1.01257 | 1.12741 |
| strip beyond the last u node (D_A only; stub clamped) | 0.635 | 0.766 | — | — |

**This is the main finding of the package.** The τ-rates that pass at every node fail between the nodes by 4.9 to 17.6 %
on the stub's data, in every case, and in the half of D^κ where the program never looks: the failures sit at v-values
between v-nodes (2.4506 is the midpoint of the v-nodes 2.388 and 2.513), just past a knot of R1's a_i that the τ-LP
pushed below its neighbours, and near u* in D* where a_o rises steeply (a_o reaches 159 at (1, D*)). The τ-LP puts its
knots at the v-nodes but constrains the rates at τ₂ = v_j + κ(u_i + 10), so each knot enters the constraints only
through interpolation weights, and the objective lowers it as far as they allow: R1's a_i is a sawtooth (3 to 10 of its
35 interior knots are strict local minima, against 1 to 3 for the evaluator's a_i). At (1, D_A) the worst point reads
a_i at τ₂ = 2.530, next to the knot 2.513 whose value 2.579 lies 78 % below the chord of its neighbours 4.910 and
4.276 (R-WPE, computed). The same node values read along the data's own cells pass between the nodes in D_A, and the
evaluator's rates in the evaluator's reading pass between the nodes in every case, on the multilinear model. A per-cell
proof cannot pass R1 however fine the cover. The remedy is in the rates, not in the test. Fit the rates to the cells
themselves: R1c (§3.5, §5.6) takes each cell's upper-bound matrix and the rates' minimum over its τ-range, so R2 passes
on those cells by construction, and the failure becomes a cost in φ.

What these numbers are not: the stub's data between nodes are a multilinear model of the evaluator's node values, not the
functions the text defines. The real 𝔅, ℭ and E between two nodes may be smoother or rougher than that model; only WP-D's
enclosures will say. R-WPE re-derived the sup λ under four models of the data between nodes (multilinear, which
reproduces the table above, log-multilinear, cubic in v, cubic in both): R1 fails in every case under each (1.036–1.067,
1.086–1.141, 1.133–1.158, 1.153–1.207). So the direction of the finding does not depend on the model, and its size does.
It is a property of R1's knots, not of fitting at nodes: a requirement that is convex between two constraint points is
met by the chord.

### 5.5 R1: φ from the τ-rates, through the patched evaluator (step 4)

`ev/levelM_wpe.py` with `WPE_PHI=r1/phi_<case>_t.npz` and `WPE_PHIMODE=tau` forms φ = Φ_o(τ₁) + Φ_i(τ₂) exactly from the
R1 τ-rates (every pair of the run's PAIRS, each re-solved by the τ-LP with the tilt) in place of the evaluator's
trapezoid of its u-rates; nothing else in the run changes. The control (`r1/ucheck.py`): the same patch in mode `u` with
the evaluator's own rates reproduces the evaluator's φ at every node of every pair to 3.6 × 10⁻¹⁵ (2, D_A), 7.1 × 10⁻¹⁵
(1, D*), 3.6 × 10⁻¹⁵ (2, D*) and 3.6 × 10⁻¹⁵ (1, D_A), so the patch carries nothing but the rates.

| | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| Φ_o(u*), evaluator / R1 | 9.662 / 9.450 | 7.732 / 7.337 | 21.299 / 19.640 | 14.281 / 13.491 |
| Φ_i(v*), evaluator / R1 | 9.613 / 9.413 | 8.148 / 8.343 | 18.877 / 16.972 | 13.962 / 13.224 |
| the evaluator's φ at its top node, φ_tc (read) | 19.104 | 15.757 | 40.176 | 28.244 |
| φ_tc moves by: the strip [u_N, u*] that the τ-reading's clamp at u* adds, evaluator's rates (0.0228 a_o(u_N)) | +0.172 | +0.123 | 0 | 0 |
| φ_tc moves by: R1 (τ-reading, R1 rates) | −0.240 | −0.077 | −3.564 | −1.529 |
| … φ moves at other nodes, min / max | −0.385 / +0.094 | −0.322 / +0.204 | −3.564 / +0.275 | −1.529 / +0.274 |
| −Δφ_tc/(2 ln 10), decades (estimated) | +0.052 | +0.017 | +0.774 | +0.332 |
| **log₁₀ f: B0 → R1t (Δ)** | −19.61018 → −19.56786 (**+0.04232**) | −18.51722 → −18.51531 (**+0.00191**) | −26.68258 → −25.93578 (**+0.74680**) | −23.67693 → −23.39881 (**+0.27812**) |
| **log₁₀ ϱ: B0 → R1t (Δ)** | −19.46025 → −19.41793 (+0.04232) | −18.39618 → −18.39428 (+0.00190) | −26.51394 → −25.76715 (+0.74679) | −23.67402 → −23.39590 (+0.27812) |
| chosen pair (ϑ₁, ϑ₂), unchanged | (0.005613, 0.03) | (0.001871, 0.01) | (0.004297, 0.1) | (0.001289, 0.03) |
| evaluator run, CPU-s / peak | 105.1 / 1,056 MB | 107.8 / 1,056 MB | 211.2 / 1,846 MB | 216.4 / 1,846 MB |

**What R1 does to f, plainly (FLOAT, computed).** Every difference here is attributed to the evaluator's reading, which
rem:tl5-hf-weight admits for prop:tl5-hf-linear but no statement extends to hypothesis (b) (§1). In D_A part of every
difference is the strip: the evaluator's φ, and so its B0 f and ϱ, stops at the last u node, while the τ-reading
integrates the rate on to u* (+0.172 and +0.123 at the top node with the evaluator's rates, +0.176 and +0.121 with R1's,
about −0.037 and −0.027 decades of f, estimated), so the D_A gains below are net of that cost.
The evaluator reads its rates at (u, v) on the whole rectangle. The text reads them at (τ₁, τ₂) on D^κ, so the rates the
text asks for are **lower**: the requirement at a node p is met by the rate at τ₁(p) ≥ u, to the right of the node, where
the required rate is higher anyway. Re-solved that way:
- **R1 raises f in every case, by +0.042, +0.002, +0.747 and +0.278 decades.**
- ϱ rises by the same amount to 10⁻⁵, so ϱ − f does not change.
- The size follows the fall of φ at the evaluator's top node. −Δφ_tc/(2 ln 10) predicts 80–97 % of the measured change at
  (1, D_A), (1, D*) and (2, D*), where f follows φ_tc; at (2, D_A) φ rises elsewhere by up to 0.20 and takes most of the
  gain back.
- The large gain in D* comes from a_o near u*. The evaluator's a_o reaches 159 at (1, D*), and the τ-LP does not need the
  corner of the rectangle that D^κ cuts off (τ₁ > u* for u near u* and v > ½).

**These are not usable gains yet.** The R1 rates are exactly the ones that pass at every node and fail between nodes by
4.9 to 17.6 % on the stub's data (§5.4). What the targets get is R1t's figure **less** the cost of rates that hold
everywhere, and that is §5.6.

### 5.6 What a margin between the nodes costs: R1m and R1c

Two ways to make rates that hold between the nodes, both FLOAT in their inputs:

- **R1m** (§3.3b): the τ-LP constrained at a 4 × 4 lattice per grid rectangle (12,527 points in D_A, 22,621 in D*, the
  strip to u* included) with a 1 % margin. It is a pointwise statement: λ ≤ 1/1.01 on the lattice, nothing between.
- **R1c** (`m/r1c.py`): the τ-LP constrained on the **cells** of a uniform cover of depth d (the grid rectangles split d
  times), with the ray points of each cell's upper-bound matrix 𝔐̄_ℓ and lower bounds Ē, and the rates entering through
  their exact minimum over each cell's τ-range (per-cell auxiliaries α_ℓ ≤ a_o(c) at the candidate points c). R2 is then
  run on the same cells: **it passes on every cell by construction**, which is the design this package recommends for
  the proved run (§6). The cost is the price of the cell size.

| | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| Φ ends (Σ wu·a_o, Σ wv·a_i), R1 | 9.274 / 9.413 | 7.216 / 8.343 | 19.640 / 16.972 | 13.491 / 13.224 |
| R1m, 1 % margin on the lattice | 9.198 / 9.748 (+1.4 % in sum) | 7.364 / 8.443 (+1.6 %) | 20.161 / 17.051 (+1.6 %) | 13.579 / 13.664 (+2.0 %) |
| … node ratios to R1, a_o / a_i | [0.96, 1.01] / [0.92, 1.25] | [1.00, 1.04] / [0.87, 1.27] | [0.83, 1.34] / [0.95, 1.15] | [0.95, 1.31] / [0.90, 1.24] |
| R1c depth 1: cells / LP rows | 3,233 / 87,232 | 3,233 / 87,232 | 5,738 / 155,144 | 5,738 / 155,144 |
| … R2 on the same cells: max λ, cells failing | 0.99708, 0 | 0.99349, 0 | 0.999999, 0 | 0.99702, 0 |
| … Φ ends (+ % in sum against R1) | 10.255 / 10.788 (+12.6 %) | 8.219 / 9.138 (+11.6 %) | 22.902 / 19.304 (+15.3 %) | 15.236 / 15.283 (+14.2 %) |
| … node ratios to R1, a_o / a_i | [0.98, 1.18] / [0.97, 1.60] | [0.99, 1.27] / [0.89, 1.52] | [0.93, 1.46] / [1.01, 1.40] | [0.99, 1.41] / [0.90, 1.65] |
| R1c depth 2: cells / LP rows | 12,743 / 337,661 | 12,743 / 337,661 | 22,656 / 600,944 | 22,656 / 600,944 |
| … R2 on the same cells: max λ, cells failing | 0.99651, 0 | 0.99312, 0 | 0.99878, 0 | 0.99617, 0 |
| … Φ ends (+ % in sum against R1) | 9.844 / 10.059 (+6.5 %) | 7.876 / 8.630 (+6.1 %) | 21.332 / 18.159 (+7.9 %) | 14.412 / 14.424 (+7.9 %) |
| … node ratios to R1, a_o / a_i | [1.00, 1.30] / [0.94, 1.42] | [1.00, 1.20] / [0.87, 1.34] | [0.88, 1.41] / [1.00, 1.24] | [0.98, 1.37] / [0.88, 1.59] |
| excess at depth d, fitted as A + B·2^(−d) through depths 1 and 2: A (the limit) | 0.4 % | 0.6 % | 0.5 % | 1.6 % |
| … depth 3 / depth 4 (estimated) | 3.5 % / 1.9 % | 3.4 % / 2.0 % | 4.2 % / 2.3 % | 4.8 % / 3.2 % |
| **log₁₀ f, R1c depth 2 through the evaluator** (Δ against B0; against R1t) | −19.80495 (**−0.195**; −0.237) | −18.68249 (**−0.165**; −0.167) | −26.56107 (**+0.122**; −0.625) | −23.83546 (**−0.159**; −0.437) |
| **log₁₀ ϱ** (Δ against B0) | −19.77995 (**−0.320**) | −18.67060 (**−0.274**) | −26.39243 (**+0.122**) | −23.83255 (**−0.159**) |
| ϱ − f: B0 → R1c depth 2 | 0.150 → 0.025 | 0.121 → 0.012 | 0.169 → 0.169 | 0.003 → 0.003 |
| the rule's x (𝔰₁): B0 → R1c depth 2 | 0.2 → 0.25 (1.16 → 1.45 × 10⁻⁴) | 0.25 → 0.3 (4.87 → 5.85 × 10⁻⁵) | 0.65, unchanged | 0.45, unchanged |
| f lost per 1 % of Φ over R1, decades (computed from the two lines above) | 0.036 | 0.027 | 0.079 | 0.055 |
| evaluator run, CPU-s / peak | 109.3 / 1,056 MB | 108.8 / 1,056 MB | 217.1 / 1,846 MB | 214.9 / 1,846 MB |

**What the two say (FLOAT, computed).**

*R1c.* Rates that pass the cell test can always be had: the R1c LP is feasible at every depth, and R2 on its cells passes
on every cell of every case (0 failures in 3,233 to 22,656 cells; max λ 0.9931 to 0.999999). (1, D*) at depth 1
(max λ 0.9999990003) shows that the LP binds at its inflated target 1/(1 + 10⁻⁶): the rounding there takes 3.4 × 10⁻¹⁰
of the 10⁻⁶ allowance, which is sized by the certificate's over-read (up to 2.8 × 10⁻⁷, §5.4).

What it costs is φ:
- The Φ ends (Σ wu·a_o + Σ wv·a_i; in D_A short of u* by the strip, which moves no printed digit) rise over R1 by
  11.6–15.3 % at depth 1 and by 6.1–7.9 % at depth 2. The excess halves with the cell
  side in all four cases (ratios 0.52, 0.53, 0.51, 0.56), as it should when it comes from the variation of the data
  across a cell: a cell takes every entry at its worst corner and each rate at its minimum over the cell's τ-range.
- A straight line in the cell side through the two depths puts the limit at 0.4–1.6 %. Depths 3 and 4 would cost about
  3.4–4.8 % and 1.9–3.2 % (estimated), at 4 and 16 times depth 2's cells.
- Those are the costs on the stub's data, whose only variation within a cell is the multilinear interpolation of the
  evaluator's node values. WP-D's enclosures add their own width on top, and that is the part this package cannot
  measure.

*R1m.* R1m is a pointwise statement, λ ≤ 1/1.01 on its lattice of points. It is reported for the size of the limit, not
as a design: its 1 % margin costs only +1.4 to +2.0 % in Φ, which agrees with the R1c fit's limit plus the 1 %. I did
not check R1m off its lattice: pipe3, built for that, was not run. R1c makes the check unnecessary, because it is a cell
statement and holds between the points by construction.

*Through the evaluator (`ev/levelM_wpe.py` with `WPE_PHI=r1/phi_<case>_c2p.npz`, mode `tau`).* These are the targets'
float figures with rates that pass the cell test on every depth-2 cell of the stub:
- **f moves by −0.195, −0.165, +0.122 and −0.159 decades against the B0 records.** That is R1's gain (+0.042, +0.002,
  +0.747, +0.278) less the cost of the cells (−0.237, −0.167, −0.625, −0.437).
- **ϱ moves by −0.320, −0.274, +0.122 and −0.159.**
- In D_A the rule answers the larger φ by raising x one grid level (0.2 → 0.25 and 0.25 → 0.3). That raises 𝔰₁ and moves
  part of the loss from f to ϱ, through the (1 − 𝔵^z)⁻¹ cost SCOPE-R §1.2 describes. So ϱ − f there falls from 0.150 to
  0.025 and from 0.121 to 0.012. In D* x stays and ϱ follows f exactly.
- Per 1 % of Φ over R1, f loses 0.036, 0.027, 0.079 and 0.055 decades. SCOPE-R's 0.031–0.059 per 1 % of rate margin
  (S-RIG) holds in D_A and at (2, D*), and (1, D*) is above it, because its φ is twice as large. The direct measurement
  with the rates × 1.01 is in the next table.

**A run that measured nothing, kept as a warning.** The first depth-2 run at (1, D_A) used a file in which only the
fitted pair carried R1c's rates. The other pair of the run's PAIRS, (0.03, 0.03), kept the R1 rates, which fail between
nodes. The evaluator chose that pair (f −19.61634), so the figure belongs to rates that fail the cell test, and I
stopped the chain. `r1/mkpairs.py` now writes every pair with the fitted pair's hat rates, a_k = â/(1 − ϑ_k).
Admissibility is a property of the hat rates, so every pair passes the same cells, and all four runs above chose the
fitted pair 0. **Any rate file handed to the evaluator, or to the proved chain, must carry admissible rates for every
pair it offers**, since the choice among pairs follows φ and not admissibility.

*The cost of a 1 % margin, measured.* The R1c depth-2 rates were multiplied by 1.01 (`r1/scalephi.py`), which gives
λ ≤ 1/1.01 on every depth-2 cell, and run through the evaluator again (`R1c2px`):

| | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| log₁₀ f, rates × 1.01 (Δ against R1c depth 2) | −19.84432 (**−0.0394**) | −18.71372 (**−0.0312**) | −26.64682 (**−0.0858**) | −23.89421 (**−0.0588**) |
| log₁₀ ϱ (Δ) | −19.81932 (−0.0394) | −18.70183 (−0.0312) | −26.47818 (−0.0858) | −23.89130 (−0.0588) |
| the same against B0, f | −0.234 | −0.197 | +0.036 | −0.217 |
| evaluator run, CPU-s / peak | 107.6 / 1,056 MB | 117.7 / 1,056 MB | 229.0 / 1,846 MB | 217.7 / 1,846 MB |

**Each 1 % of rate margin costs 0.039, 0.031, 0.086 and 0.059 decades of f, and the same of ϱ.** In every case x and the
chosen pair stay. That agrees with SCOPE-R's 0.031–0.059 (S-RIG) in three cases, and is half as much again at (1, D*),
where φ is largest. It also agrees with the per-percent cost of the cells above, 0.036, 0.027, 0.079 and 0.055, which is
slightly lower. The cells raise the rates unevenly (node ratios to R1 from 0.87 to 1.65), so a percent of Φ at the ends
is not a percent everywhere.

## 6. What WP-D must hand over for R2

Through SLAB-G's provider interface (§2.4; `provider.cell(name, C, ids)` → `slabg.IV` of shape (n cells, m leaf pieces),
`prov.labels[name]`), for every cell of a cover of D^κ (`slabg.Cells`: exact Fraction rectangles [u₀, u₁] × [v₀, v₁]
clipped to D^κ) and every leaf piece, an outward enclosure of the point function over the cell times the piece. The rate
test reads the **upper ends** of the first group and the **lower ends** of the second:

| name | count | what it is (text) | used as |
|---|---|---|---|
| `B_k_l`, 0 ≤ k ≤ l ≤ 3 | 10 | the entries of 𝔅 = 2Ω̂²(𝔟_ϰλ): 2Ω̂² × the largest eigenvalue of ℬ_ϰϰ (either sign) on the diagonal, 2Ω̂² × ‖ℬ_ϰλ‖ ≥ 0 off it (def:tl5-hf-blocks, 87:3837) | upper |
| `sqcO3` | 1 | √c Ω̂³ (eq:tl5-hf-bn, 87:4268) | upper |
| `M_m_k`, m = 0..3, k ∈ {+, −, ∥} | 12 | ℳ_(m,ϰ) (def:tl5-hfxi-terms, 87:10052); or `M_m` (4) with lem:tl5-hfxi-couplings (c)'s 2^(−1/2) on ± | upper |
| `F_m_k`, m = 0..3, k ∈ {+, −, ∥, 0} | 16 | ℱ_(m,ϰ); or `FD_m`, `FY_m` (8) with (c)'s ℱ^D_m, ℱ^Y_m | upper |
| `H_m`, m = 0..3 | 4 | ℋ_m | upper |
| `Eo_k`, `Ei_k`, k = 0..3 | 8 | the diagonals of E_o = diag(cΩ̂², 0, cΩ̂², 2Ω̂²z̲), E_i = diag(0, Ω̂², Ω̂², 2Ω̂²z) (two are 0 by definition) | lower |

That is 43 upper enclosures per cell and piece in the per-component form (27 in the reduced form ℳ_m, ℱ^D_m, ℱ^Y_m)
and 6 lower ones. ℳ′_m, ℱ′_m, ℋ′_m, 𝒜^Ξ, 𝒬^Ξ and 𝔮^Ξ are **not** needed by the rate test. Everything else is exact and
not WP-D's: μ (`stub.MU_EXACT`), ϑ₁, ϑ₂ (the case's pair, as the Fractions of the floats the evaluator uses), κ = κ′ =
1/100, u*, v* = 7/2, and the rates. In the proved run the rates come from R1c on WP-D's cells; here they come from
`r1/rates_<case>.json` (R1) and the R1c npz files, read as `PLRate`s.

**The order of operations this package recommends.** Solve R1 on WP-D's cells, not on node floats: the LP of `m/r1c.py`
takes, per cell of the cover, the ray points of the cell's upper-bound matrix 𝔐̄_ℓ against the lower bounds Ē_(o,ℓ),
Ē_(i,ℓ), and the rates through their exact minimum over the cell's τ-ranges, which is linear in the node values (the
minimum of a PL function over an interval is attained at its ends or at a node inside, so α_ℓ ≤ a_o(c) at those few
points). The LP is always feasible (the constraints are lower bounds on nonnegative rates), and R2 run on the same cells
then passes by construction, up to the outward rounding the 10⁻⁶ allowance covers (§5.6). So **the cell test cannot
fail; what remains is how much φ it costs**. That cost depends on how tight WP-D's enclosures are and how small its
cells are, and it can be traded against cover size. On the stub it costs:
- in φ, +11.6–15.3 % over R1 at depth 1 and +6.1–7.9 % at depth 2, halving with the cell side;
- in f, against the B0 records at depth 2, −0.195, −0.165, +0.122 and −0.159 decades.

The next halving of the cell side, to depth 3, would recover about 0.11, 0.08, 0.29 and 0.17 decades of f (estimated
from §5.6's fit and the f lost per 1 % of Φ). So **WP-D's cover should be fine where the rates bind:** near the last
u-node in D_A, near u* in D*, and in v on 2.4 ≤ v ≤ 3. Every pair the evaluator may select must carry admissible hat
rates (§5.6); the same hat rates for all pairs, as `r1/mkpairs.py` writes, is the simplest way. The node LP of §3.3
should be kept only as a float pre-flight.

Three conditions on what is handed over:

1. **Coverage to u*.** The cover is of D^κ, and the evaluator's u-grid stops short of u*: at (1, D_A) the last node is
   −2.0228 and u* = −2, so a strip of width 0.023 in u (25 of the 846 grid cells at (1, D_A)) has no evaluator data at
   all; the stub continues the last node constantly there, which is not even a reading. WP-D's enclosures must reach u*.
   (In D* the grid reaches u* = −1.1; in D_A both seeds have the strip.)
2. **Cell enclosures, not node values.** The stub's 'nodes' leaf reading is a reading at the evaluator's x nodes; a
   proved provider must enclose the supremum over each leaf piece (the 'intervals' or 'whole' form). §5 shows what each
   reading costs on the stub.
3. **Where precision matters.** The rates feel the m = 0 couplings and 𝔅; they do not feel the m ≥ 1 inputs (scaling all
   of them by 3 moves the node λ_max by less than 0.001 at (1, D_A), §5.3). So loose enclosures of ℳ_m, ℱ_m, ℋ_m for m =
   1..3 cost nothing here, and tight ones of ℱ_(0,ϰ), ℳ_(0,ϰ), ℋ_0 are what decides the test. ℱ_(0,ϰ) is the input with
   no jets-based float at all today (§2).

## 7. Costs (measured, CPU-seconds; peaks are VmHWM or RUSAGE maxrss)

Every job ran at nice 19 with one BLAS thread, one at a time, beside production (PIDs 650, 673, 716, never touched). Wall
time was between about 1.8 and 6.7 times CPU time, depending on how much of the four cores production held. Costs below
are CPU. Peaks come from `jr.py` (VmHWM read every second, kill at 2,400 MB) or, for the evaluator, from
`RUSAGE_CHILDREN` maxrss. The logs are `jobs.log` and `ev/cpu.log`.

**The memory incident and its repair.** The first validation run, before the stop, built a depth-four cover of (1, D_A)
in one piece: 19,382 cells × 15 leaf pieces × a 20 × 20 matrix, in several copies. It peaked at 4.25 GB and I stopped
it. Since then:
- `RateTest.test`, `r1c.cell_rays` and `r1m.ray_points` work in blocks of 250 or 400 cells or points;
- `validate.py` runs its parts separately;
- every job except the evaluator runs under `jr.py`.

No job since has passed 1.9 GB, and every job's peak was checked on a pilot first: the R2 parts on (1, D_A), R1m at SUB
2, R1c at depth 1.

| job | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) | peak |
|---|---|---|---|---|---|
| evaluator B0 with the dump | 188.7 | 172.9 | 208.2 | 206.3 | 1,056 MB (D_A), 1,846 MB (D*) |
| evaluator R1t (φ from the R1 τ-rates) | 105.1 | 107.8 | 211.2 | 216.4 | 1,056 MB (D_A), 1,846 MB (D*) |
| evaluator R1c2p (φ from the R1c depth-2 rates, every pair) | 109.3 | 108.8 | 217.1 | 214.9 | 1,056 / 1,846 MB |
| evaluator R1c2px (the same × 1.01) | 107.6 | 117.7 | 229.0 | 217.7 | 1,056 / 1,846 MB |
| evaluator, the mixed-pair run (stopped, §5.6) | 106.6 | (stopped at start) | | | 1,056 MB |
| `margins.py` (M0–M3, γ scan) | 28.7 | 14.5 | 28.9 | 29.4 | 564 MB |
| `build_r1.py` (R1 rates, every pair) | 1–3 | 1.4 | 2.6 | 2.5 | 183 MB |
| `cdecomp.py` (γ*; (1, D_A) full, others light) | 154 | 54.9 | 120.1 | 99.7 | 437 MB |
| `validate.py` v1, v2, base, pt (SUB 4) | 18 + 36.3 | 46.2 | 79.0 | 81.7 | 327 MB |
| `r1m.py` SUB 4, margin 1.01 | 118.2 | 116.6 | 203.9 | 203.3 | 1,066 MB |
| `r1c.py` depth 1 (rays / LP / R2 test) | 35.5 (28.8 / 2.0 / 4.1) | 37.5 | 78.6 | 73.5 | 421 MB |
| `r1c.py` depth 2 (rays / LP / R2 test) | 147.9 (114.5 / 14.6 / 17.1) | 152.9 | 503.0 (196.0 / 276.3 / 27.8) | 474.1 | 1,341 MB |
| `ucheck.py` (the patch control) and `nodecheck.py` | 0.3 + 0.3 | 0.6 for all three | | | 120 MB |
| `r2/selftest.py` | about 6 | | | | — |

**Costs of the proved run (estimated, from these measurements).**
- **The R2 test costs about 1.3 ms of CPU per cell with 15 leaf pieces**, measured on the stub: 4.1 CPU-s for 3,233 cells
  at (1, D_A) depth 1, 17.1 CPU-s for 12,743 cells at depth 2 (1.34 ms) and 27.8 for 22,656 at (1, D*). The
  certificate is one float eigenvector, one interval mat-vec and an interval Cholesky per piece. So even 10⁵ cells per
  case cost a few minutes. A proved provider's `cell()` is WP-D's cost, not this package's.
- **R1 on the cells (R1c) costs about 9 ms per cell for the ray points, plus the LP.** The ray points are 21 slopes ×
  15 pieces × one 20 × 20 symmetric eigenvalue problem. The LP took:
  - 2.0 CPU-s at 87,232 rows (depth 1);
  - 14.6 CPU-s at 337,661 rows (depth 2, D_A);
  - 276 CPU-s at 600,944 rows (depth 2, D*).

  HiGHS grows faster than linearly in the rows. The LP sets the job's peak: 671 MB at 337,661 rows and 1,341 MB at
  600,944, 2.1 and 2.3 kB per row in total and 2.7 kB per row between the two. **Under the 2.5 GB limit a single LP
  therefore holds about 1.06 million rows, or 39,000 cells at 27 rows per cell** (estimated, on that slope). A uniform
  depth-3 cover (51,000 and 91,000 cells) does not fit in one job. WP-D's cover should be adaptive: fine only where the
  rates bind (§6). Failing that, the rows per cell can be cut by fewer candidate points, or the cells merged where their
  requirement is slack.
- **One evaluator run per case gives the float f and ϱ effect**, at 105–230 CPU-s and up to 1.85 GB.
- **Total for WP-E once WP-D's enclosures exist: under one core-hour per case (estimated), the LP at 40,000 cells
  excepted**, whose CPU was not measured near that size (2.0, 14.6 and 276 CPU-s at the three sizes run), against
  SCOPE-R's estimate of 2–10 core-hours for both seeds. The cost of WP-E is set by WP-D's cell count, not by its own
  arithmetic.

## 8. What is left

1. **The enclosures (WP-D).** These are the 43 upper and 6 lower enclosures per cell and leaf piece of §6, over a cover
   that reaches u*. Until they exist, every λ in this report is a stub reading, and none of them is a bound.
2. **R1 on WP-D's cells, then R2 on the same cells.** Both are built: `m/r1c.py` takes any provider, and the proved run
   is r1c with WP-D's provider in place of `stub.py`. R2's pass is by construction; what has to be measured is the φ the
   cell enclosures cost, run through the evaluator as in §5.6.
3. **The rates as Fractions for the proved run.** r1c writes the fitted rates as binary64 node values in the npz. R2
   reads them as the exact Fractions of those floats, so what passes is exactly those rates. The proved run should keep
   them in that exact form, as `r1/rates_<case>.json` does for R1, and hand the same Fractions to φ (`phi.PLRate`).
   Nothing in the test depends on the LP's own accuracy: the certificate is computed afresh from the rates as given.
4. **The margin the LP asks for.** r1c asks for a factor of 1 + 10⁻⁶ above the ray points. This allowance absorbs:
   - the certificate's over-read (up to 3 × 10⁻⁷ measured);
   - the rounding of κ;
   - the LP's tolerance.

   It is not a margin against the enclosures, because the enclosures are already inside the LP's data. If WP-D's
   enclosures come per cell with a known float slack, the LP should carry that factor instead.
5. **Not done here:**
   - covers with adaptive refinement of the R1c cells; r1c refines uniformly, while `ratetest.cover` refines adaptively
     but only tests;
   - the R1m points checked off their lattice (`pipe3.sh` is written and was not run; R1c makes it unnecessary);
   - an R1c cover finer than depth 2. Depth 3 does not fit one job's 2.5 GB as a single LP (§7), and an adaptive R1c is
     not written;
   - the evaluator runs with R1c at depth 1 (only the φ effect is measured there) and with R1m;
   - ℱ_(0,ϰ) from jets, which is WP-D's (§2).
6. **Questions for the text, none blocking:**
   - lem:tl5-hfxi-rates states no margin (87:10518 says so), so a pass with λ ≤ 1 exactly suffices and R1c uses that;
   - the remark at 87:3888–3892 cannot shorten the test, because a_i is not monotone;
   - the evaluator's u-grid stops short of u* in D_A, which the text's D^κ does not, so the strip is WP-D's to enclose.

## 9. Files (all in `S/wpe/`; md5 = first 8 hex digits, measured at assembly; sizes in bytes)

Code: `ev/` holds the evaluator copy and its run scripts, `m/` step 3 with R1m and R1c, `r1/` R1, `r2/` R2, `lib/` the
R-SLAB-G copies, and `jr.py` plus `pipe*.sh` are the job runner and the pipelines. Records: `jobs.log` and `ev/cpu.log`
hold the costs, and the `*.json` files hold the results quoted above. `r1/phi_*.npz` are the rate files handed to the
evaluator. The suffixes are:
- `t`: R1;
- `m4_1.01`: R1m;
- `c1`, `c2`: R1c at depth 1 and 2, fitted pair only;
- `c2p`: every pair carrying the fitted hat rates;
- `c2px1.01`: the same × 1.01.

The evaluator's dumps `ev/wpe_s*_4_*.npz` (20 MB each) and its per-run logs are in `ev/` and not listed. `NOTES.md` is
the working log.

| file | md5 | bytes |
|---|---|---|
| `ev/levelM_ref.py` | 38c26247 | 233661 |
| `ev/levelM_wpe.py` | 910f5f3e | 237315 |
| `ev/run1.sh` | 6cb2e394 | 837 |
| `ev/runR.sh` | ba4b2832 | 5376 |
| `ev/chainR.sh` | 479fe152 | 1042 |
| `ev/rd.py` | 885328dd | 406 |
| `m/wpelib.py` | cbc90c46 | 3461 |
| `m/margins.py` | 3c0a95cc | 9712 |
| `m/cdecomp.py` | 6bbe7838 | 4532 |
| `m/r1m.py` | b0f508cf | 8323 |
| `m/r1c.py` | 6045e23a | 8740 |
| `m/nodecheck.py` | 8363026e | 1092 |
| `r1/build_r1.py` | 0fe3f610 | 4341 |
| `r1/ucheck.py` | f8858df8 | 2176 |
| `r1/scalephi.py` | 0c14b7f1 | 677 |
| `r1/mkpairs.py` | 3f218107 | 997 |
| `r2/ratetest.py` | 8f9da6d1 | 10716 |
| (R-WPE) `S/rwpe/code_fix/ratetest.py`, the M1 repair | see R-WPE | |
| `r2/stub.py` | 6e6a6a18 | 3038 |
| `r2/selftest.py` | 0fa3a04b | 8146 |
| `r2/validate.py` | ef6631d7 | 10182 |
| `lib/slabg.py` | 1b490b28 | 17443 |
| `lib/phi.py` | 82d0cd91 | 7878 |
| `lib/provider.py` | 1e8ab12f | 9218 |
| `lib/ball.py` | 379625b6 | 15085 |
| `jr.py` | 7bab32e6 | 1939 |
| `pipe1.sh` | cb322d75 | 1484 |
| `pipe2.sh` | 76828d1c | 825 |
| `pipe3.sh` | c49421d4 | 1027 |
| `pipe4.sh` | 923d1ccd | 887 |
| `pipe5.sh` | dd6580c3 | 1629 |
| `r2/selftest.log` | e1d7c81d | 1782 |
| `jobs.log` | 27898251 | 3102 |
| `ev/cpu.log` | cae4196c | 1711 |
| `m/margins_1A.json` | 68d63392 | 5446 |
| `m/margins_1S.json` | 066dce8d | 5467 |
| `m/margins_2A.json` | c292d930 | 5446 |
| `m/margins_2S.json` | 170cbd71 | 5469 |
| `m/cdecomp_1A.json` | 564041c2 | 4220 |
| `m/cdecomp_1S.json` | cff9ed62 | 3520 |
| `m/cdecomp_2A.json` | c5cafe09 | 3450 |
| `m/cdecomp_2S.json` | dc6e0d6b | 3460 |
| `m/r1m_1A_m4_1.01.json` | c48a8400 | 1795 |
| `m/r1m_1S_m4_1.01.json` | a35e8409 | 2248 |
| `m/r1m_2A_m4_1.01.json` | 2e280baf | 1787 |
| `m/r1m_2S_m4_1.01.json` | 747429d5 | 2252 |
| `m/r1c_1A_d1.json` | d15d2b05 | 1974 |
| `m/r1c_1A_d2.json` | b26ccfe0 | 1962 |
| `m/r1c_1S_d1.json` | f3287b38 | 2425 |
| `m/r1c_1S_d2.json` | f42a9f48 | 2434 |
| `m/r1c_2A_d1.json` | 3ca1691c | 1974 |
| `m/r1c_2A_d2.json` | 875af0db | 1971 |
| `m/r1c_2S_d1.json` | e6034375 | 2440 |
| `m/r1c_2S_d2.json` | b78f2024 | 2434 |
| `m/nodecheck.log` | 1dfce9c7 | 238 |
| `r1/rates_1A.json` | fe152ae3 | 5228 |
| `r1/rates_1S.json` | 92c3e26d | 6978 |
| `r1/rates_2A.json` | 9cf88604 | 5246 |
| `r1/rates_2S.json` | f1618932 | 7003 |
| `r1/ucheck_1A.json` | 7c261977 | 999 |
| `r1/ucheck_2A_1S_2S.json` | 7cad4d54 | 2978 |
| `r1/phi_1A_t.npz` | b0d2b9f4 | 3200 |
| `r1/phi_1S_t.npz` | d28bec0f | 3776 |
| `r1/phi_2A_t.npz` | e78b469a | 3200 |
| `r1/phi_2S_t.npz` | 81796d92 | 3776 |
| `r1/phi_1A_m4_1.01.npz` | bd811104 | 3200 |
| `r1/phi_1S_m4_1.01.npz` | 5be2a74f | 3776 |
| `r1/phi_2A_m4_1.01.npz` | 10ddc95b | 3200 |
| `r1/phi_2S_m4_1.01.npz` | d6ebdd75 | 3776 |
| `r1/phi_1A_c1.npz` | d610909e | 3200 |
| `r1/phi_1A_c2.npz` | f2a36578 | 3200 |
| `r1/phi_1A_c2p.npz` | c10524fb | 3200 |
| `r1/phi_1A_c2px1.01.npz` | 9495d026 | 3200 |
| `r1/phi_1S_c1.npz` | af6c7147 | 3776 |
| `r1/phi_1S_c2.npz` | 2bb4e403 | 3776 |
| `r1/phi_1S_c2p.npz` | da9c6757 | 3776 |
| `r1/phi_1S_c2px1.01.npz` | c58c7608 | 3776 |
| `r1/phi_2A_c1.npz` | e56a09e4 | 3200 |
| `r1/phi_2A_c2.npz` | 179ed930 | 3200 |
| `r1/phi_2A_c2p.npz` | bd23803f | 3200 |
| `r1/phi_2A_c2px1.01.npz` | c0aae8cc | 3200 |
| `r1/phi_2S_c1.npz` | b4588afc | 3776 |
| `r1/phi_2S_c2.npz` | 5cedb9ad | 3776 |
| `r1/phi_2S_c2p.npz` | 8ba2b8e2 | 3776 |
| `r1/phi_2S_c2px1.01.npz` | fc8a2016 | 3776 |
| `r2/validate_1A_pt_evaluator_R1tau_sub4.json` | 77d0d1bb | 2951 |
| `r2/validate_1A_v1_v2_base.json` | 802ff0d4 | 2738 |
| `r2/validate_1S_v1_v2_base_pt_evaluator_R1tau_sub4.json` | 743b4edc | 5423 |
| `r2/validate_2A_v1_v2_base_pt_evaluator_R1tau_sub4.json` | 83e9f9c3 | 5515 |
| `r2/validate_2S_v1_v2_base_pt_evaluator_R1tau_sub4.json` | 551c1b95 | 5482 |
| `ev/levelV_s1_4_-1.1_vq_dDK_B0.json` | 678313a2 | 59032 |
| `ev/levelV_s1_4_-2.0_vq_dDK_B0.json` | 5a12801f | 59278 |
| `ev/levelV_s2_4_-1.1_vq_dDK_B0.json` | b2425dd9 | 58994 |
| `ev/levelV_s2_4_-2.0_vq_dDK_B0.json` | a25399c2 | 58960 |
| `ev/levelV_s1_4_-1.1_vq_dDK_R1t.json` | fc8e5b9f | 59032 |
| `ev/levelV_s1_4_-2.0_vq_dDK_R1t.json` | 5c4c61c7 | 59277 |
| `ev/levelV_s2_4_-1.1_vq_dDK_R1t.json` | 4d42768b | 58980 |
| `ev/levelV_s2_4_-2.0_vq_dDK_R1t.json` | 8ee4a99a | 59010 |
| `ev/levelV_s1_4_-2.0_vq_dDK_R1c2.json` | a1b14fc4 | 59164 |
| `ev/levelV_s1_4_-1.1_vq_dDK_R1c2p.json` | c5f78378 | 59026 |
| `ev/levelV_s1_4_-2.0_vq_dDK_R1c2p.json` | 849faf0c | 59244 |
| `ev/levelV_s2_4_-1.1_vq_dDK_R1c2p.json` | ce4030d4 | 58980 |
| `ev/levelV_s2_4_-2.0_vq_dDK_R1c2p.json` | 718cbc93 | 58953 |
| `ev/levelV_s1_4_-1.1_vq_dDK_R1c2px.json` | 9454bb06 | 59037 |
| `ev/levelV_s1_4_-2.0_vq_dDK_R1c2px.json` | d3717a06 | 59287 |
| `ev/levelV_s2_4_-1.1_vq_dDK_R1c2px.json` | 8b02eb63 | 58956 |
| `ev/levelV_s2_4_-2.0_vq_dDK_R1c2px.json` | 109a62cb | 58946 |
| `rep/assemble_wpe.sh` | 416a174e | 875 |
| `rep/files.sh` | 5e55e6ee | 1079 |
