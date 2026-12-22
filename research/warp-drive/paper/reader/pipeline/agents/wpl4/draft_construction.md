## Construction of Λ_4 and Λ^R_4 (draft section)

What def:tl5-hfg-graded (87:5204) asks, read: Λ_k bounds |ℒ^B π^Z|, |ℒ^B Γ′[π^Z]|, |ℒ^B D̂Γ′[π^Z]| and |D̂ℒ^B Γ′[π^Z]|
for |B| ≤ k − 1, Z ∈ Γ, and Λ_k is nondecreasing in k; Λ^R_k bounds |ℒ^B R̂| for |B| = k. So

  Λ_4 = max(Λ_3, L4x),  L4x = max over the four kinds of the |B| = 3 level,
  Λ^R_4 = the |B| = 4 level of R̂.

Steps, each outward:

1. Jets. C3.cell_jets_tmk_shared(bg, cells, 6): the Taylor-model jets of ĝ over the cell that letters.py takes at order 5,
   here at order 6. Same code, one order higher. Each coefficient is an enclosure over the cell.
2. Words. Built with the calls letters.py makes (che.Chart.lie, cov, gprime, riemann_up), in the same order on the same
   tensors. π^Z = ℒ_Z ĝ carries one derivative of ĝ; ℒ^B with |B| = 3 adds three; Γ′ one more; D̂ one more. So P, G1,
   G2, G3 words carry 4, 5, 6, 6 derivatives and ℒ^B R̂ with |B| = 4 carries 2 + 4 = 6. At N = 6 the G2, G3, R̂ words end
   as order-0 jets, P and G1 keep orders 2 and 1. What is normed is the order-0 coefficient: the value enclosure.
   Only the walk order differs from letters.py: the tree of needed suffixes is walked depth first and a tensor is dropped
   when its subtree is done (memory).
3. Norms. che.Chart.norm2 then sqrt(upper)·(1 + 4u) + η, letters.py's nval unchanged.
4. Real words. As letters.py, the triangle inequality over the complex expansion (che.expand_abs), valid at every point of
   the S^3 fibre. For the new levels (1,715 real words for each Z-kind, 2,401 for R̂, up to 256 complex terms each) the sum
   is one product of a nonnegative coefficient matrix with the nonnegative word values; every term is ≥ 0, so the relative
   rounding of a row is at most γ_n = nu/(1 − nu), n < 700, below 1e-12, covered by the factor 1 + 4e-12 on the maximum.
   A non-finite value gives +inf, never a small number.
5. Λ_4 = max(Λ_3, L4x) with Λ_3 the chunk's stored (already intersected) Λ_3: allowed because Λ_k is nondecreasing in k
   and the |B| ≤ 2 words are bounded by Λ_3.
6. Child ∩ parent. A parent's upper end bounds a sup over a set that contains the child, so min(child raw, parent) is an
   upper end. A level the run does not compute takes its parent's record (raw = +inf, so the min is the parent's value).
7. A failing batch is halved; a failing single cell gets +inf.
