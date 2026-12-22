## 1. Inventory

Every quantity is a function of the point p; a cell is a (t, σ, x) box of WP-D's grid times the torus T² (P-F1).
The text is def:tl5-hfxi-terms (87:10052–10072), third map, and lem:tl5-hfxi-couplings (c) (87:10098–10103).

| quantity | text | consumer | end | precision the consumer needs, and why | jets and order | norm |
|---|---|---|---|---|---|---|
| ℱ_(m,ϰ), ϰ ∈ {+, −, ∥, 0}, m = 0..3 (16): `F_m_p`, `F_m_m`, `F_m_par`, `F_m_0` | def:tl5-hfxi-terms 87:10052 | WPE (ℭ^Ξ through eq:tl5-hfxi-recursion; WPE §2, §5.3) | upper | 0.199 % of the stub's upper end, uniform (WPE-K Lemma 8: (1 + δ)⁵ ≤ 1.01), or the cell's own δ (1.0 % at the tightest cells, 2.0–2.3 % at half of them). WPE §5.3: the rates feel only m = 0; the m ≥ 1 inputs need a factor 2–3 to move the test | π^B of every sub-word B of K and their D̂, D̂² (order m + 3: N = 5 for m ≤ 2, N = 6 for m = 3); D̂Z, D̂²Z of T, K₁₃, K₂₃, K₁₂, K₃₄, K₁₄; R̂ | operator norm of (D, Y) ↦ (𝔭²_K·(ℛ^D D + ℛ^Y Y) + 𝔭¹_K·D + 𝔭⁰_K·Y)_K into the families over the 5·7^m real words of length m + 1, Euclidean; on jets with only a ϰ-component, normed by \|ξ_ϰ\| |
| ℱ^D_m, ℱ^Y_m, m = 0..3 (8): `FD_m`, `FY_m` | lem:tl5-hfxi-couplings (c) | WPE, reduced form | upper | as above | as above | the same map on (D, 0) normed by \|D\| (ℱ^D), on (0, Y) normed by \|Y\| (ℱ^Y) |

**Which WPE reads.** WPE.md §8 accepts either `F_m_k` (16) or `FD_m`, `FY_m` (8). The module writes both; WPE should read
`F_m_k`. They are the numbers (a) of lem:tl5-hfxi-couplings takes, and the reduced form is only an upper bound through
(c): ℱ_(m,±) ≤ 2^(−1/2)ℱ^D_m and ℱ_(m,∥) ≤ ℱ^D_m, with ℱ_(m,0) = ℱ^Y_m exactly (a jet with only a 0-component is (0, Y)
and |ξ₀| = |Y|; the module writes `FY_m` equal to `F_m_0`). At the test cell of §3 the reduced form loses a factor 7.3
on ℱ_(0,+) (0.266 against 2^(−1/2)·2.735 = 1.934) and 1.5 on ℱ_(0,∥) (1.817 against 2.735) (FLOAT). The stub's
product form is the reduced form (ℱ^D ↔ P2 + P1, ℱ^Y ↔ P3 + P0, with 2^(−1/2) on ±).

**Weights.** z and z̲ are functions of (u, v) (the author's ruling); ℱ does not contain them. It is built from ĝ, Γ,
the frame, π^Z and its Lie derivatives, Γ′[π] and the curvature only.
