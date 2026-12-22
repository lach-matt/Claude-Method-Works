
*15. Optional: a form of the continuation lemma in finite regularity.* No result of this paper needs it, and it is not
to be placed unless a finite-regularity theory of the characteristic problem is added: its hypotheses (F1)–(F3) in
class C^k are established nowhere, [[thm:tl5-cip]] giving them for smooth data only ([[rem:tl5-cip-regularity]]). If it
is wanted, it follows [[lem:tl5-continuation]] in [[sec:tl5-beyond]]:

**Lemma {#lem:tl5-continuation-ck}** (Existence by continuity, in class C^k.) Let k ≥ 2, and let u*, v*, N₀, N₁, D and
D_s be as in [[lem:tl5-continuation]]. Let characteristic data in the gauge of class C^k be given on N₀ and N₁, as in
[[def:tl5-cip-data]] with components of class C^k on N₀ and on N₁, satisfying [[eq:tl5-cip-constraints]], and call a
solution on D_s a T²-invariant vacuum metric of the class on D_s, in the gauge, of class C^k, that induces the data.
Let y_σ(g), A and B be as in [[lem:tl5-continuation]], with (H1) and (H3) as there and

(H2_k) there is C such that every solution g on a D_s with y_σ(g) ≤ 2A for all σ ∈ [1/2, s] has its components and
their derivatives of order at most k + 1, and the components of g⁻¹, bounded by C on D_s, in a fixed finite atlas of
[−10, u*] × [1/2, v*] × S³ whose charts have convex images.

Suppose that (F1)–(F3) hold for solutions in this sense. Then there is a solution g on D, and y_σ(g) ≤ 2A for every
σ ∈ [1/2, v*].

*Proof.* The proof of [[lem:tl5-continuation]] applies word for word, with "smooth" replaced by "of class C^k",
except in the step "I is closed". There the g_n define a metric g of class C^k on D ∩ {v < s̄}, with y_σ(g) ≤ 2A for
σ < s̄. By (H2_k) and the mean value theorem on the convex chart images, the derivatives of order at most k of the
components of g are Lipschitz on D ∩ {v < s̄}, with constant a multiple of C, and the components of g⁻¹ are bounded;
so these derivatives are uniformly continuous there and extend continuously to D_(s̄), the extended components are of
class C^k, and the extended metric is nondegenerate, since the components of g⁻¹ extend as well. T²-invariance, the
form of the class in the gauge, the vacuum equations, which contain derivatives of order at most two ≤ k, and the
values on N are preserved under these limits, so the extension is a solution ḡ on D_(s̄), and y_σ(ḡ) ≤ 2A for
σ ≤ s̄ as in the smooth case. The rest of the proof is unchanged. ∎

The only change from [[lem:tl5-continuation]] is that (H2) asks for bounds of all orders and (H2_k) for bounds of order
k + 1; with k + 1 derivatives bounded, the limit is of class C^k, which is what a solution of class C^k needs.
