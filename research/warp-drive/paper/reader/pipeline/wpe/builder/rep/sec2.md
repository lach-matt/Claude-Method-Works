## 2. The couplings in code (read and computed)

SCOPE-R's row R2 says the couplings are "not in any code". That is true of enclosures, not of floats. Three things exist.

1. **The evaluator's recursion is the text's recursion, with float inputs.** COMB27's `levelM_dz.py` (md5 38c26247)
   `couplings()` (lines 121–173) runs, per order s = m, `C[j][j−s] += C(j, s+1)·mv`, `C[j][j−1−s] += C(j, s+1)·(P2+P1)·w`
   (w = (2^(−1/2), 2^(−1/2), 1, 0)), `C[j][j−1−s][0-slot] += C(j, s+1)·(P3+P0)`, and `C[j][j′] += C(j, s+1)·Q11·C[j−1−s][j′]`.
   That is eq:tl5-hfxi-recursion with ℳ_(m,ϰ) ↔ `mv` (per component, P-HF's exact same-level norms `ex_mp`, `ex_mm`,
   `ex_mpar` times the growth ratio g_s), ℱ^D_m ↔ P2 + P1, ℱ^Y_m ↔ P3 + P0 (with lem:tl5-hfxi-couplings (c)'s 2^(−1/2) on ±),
   ℋ_m ↔ Q11 = π¹¹ times g_s. `bulkN()` (175–188) is eq:tl5-hf-bn, divided by (1 − ϑ) with ϑ = 0.01, which the rate
   computation multiplies back (1710), so the evaluator's rates are rates for 𝔅_N itself and `RATES = LP/(1 − t)` puts
   ϑ₁ = t1, ϑ₂ = t2 (A-APPC4 §1.2). **Checked (computed):** an independent implementation of eq:tl5-hfxi-recursion from the
   text (`r2/ratetest.py: couplings_up`), fed the evaluator's per-order inputs, reproduces its C to 2.4 × 10⁻¹⁵ relative at
   every node of (1, D_A), and 𝔅_N rebuilt from the dump reproduces the evaluator's ray rates to 3 × 10⁻¹⁵.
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
