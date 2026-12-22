## 6. What is left

1. **The proved inputs.** Every output here is labelled with its base's label, and on the evaluator's arrays that label
   is FLOAT. The products become bounds when their inputs are bounds:
   - the letters Λ_k, Λ^R_k and the couplings ℋ_m, from WP-D;
   - k₁^μ, C₁, C_(1,ϱ), C_(1,0), 𝔨_rec, 𝔨_rec^ϱ, 𝔨_rec^0 and k₂ with index ℵ, from WPF;
   - C_P⁰ and C_(P,0)⁰ per cell, from PORT-B's item 4, or C_S^h, C_S^f, C_(0,0)^h and C_(0,0) in text mode;
   - 𝔷, from PORT-B (G1); 𝔵^ψ and 𝔵^ψ_q per case, from WP-H with WP-D's k₃.

   The provider takes each through SLAB-G's interface and needs no change when they arrive.
2. **The rate factors 𝔣₀, 𝔣₁, 𝔣₂^o and 𝔣₂^i are not built** (§1.3). They are letter-free given ϰ₀, |T|, ‖𝒞_(·0)‖,
   z̲ and c. PORT-B encloses ϰ₀ per order-1 cell. What remains is the branch of 𝔣₂ (c/z̲² + 1/z̲ ≤ 2, 6397–6399) and the
   transcription. The evaluator's three later branches of 𝔣₂ (levelM_dz 661–698) are its own and would need a
   transcription of their own if a proved run is to use them.
3. **A decision for the closing: 𝔤₁ in C_P⁰.** The text's 𝔤₁ gives the smaller C_P⁰ (§4.4 (a)). A proved run should use
   it; the evaluator's 1.02 stays an upper bound and is not an error.
4. **The per-choice ratio behind 𝔵^ψ_q** is not in the evaluator's record (§4.4 (c)). Recording it would turn the bound
   of (c) into a measurement.
5. **The cost of the proved S_F is the fixed cost of a build, paid about once per refinement** (§5.3). SLAB-G's branch
   and bound asks for the children of one cell at a time, so the store's fills are small (about 4 cells). Batching
   refinements across slabs, or a cheaper count path for small batches, would cut it. Neither is built.
6. **The 𝔤's are offered but unused.** `gJs`, `grt`, `grq`, `grql` and `grhol` are provider names; SLAB-G's S_F and 𝔯_w
   do not take them. They enter the minimum of ε_(w,q) (7418–7419), which SLAB-G built but did not validate. If its ε
   asks for them, the store must keep them, and its builds are then full, not lean (the cost is in §5).
7. **SLAB-G's 𝔯, ε and ε_M** are not validated against the evaluator (SLAB-G §6). The end-to-end run here covers S_F
   and 𝔯_w only.
