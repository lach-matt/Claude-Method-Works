p="/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rsdata/S-DATA.fixed.md"
t=open(p,encoding='utf-8').read()
def rep(old,new):
    global t
    n=t.count(old)
    assert n==1,(n,old[:80])
    t=t.replace(old,new)

# 3.1 corner
rep("""with Π = 0 and Φ₄ = 𝔐(E₄) on S.""","""with Π = 0 and Φ₄ = ~~𝔐(E₄)~~ [R-S-DATA] 𝔐(E₄) − 3c(−10)Ω̂_s²(S)S₃(S) on S (LEMMAS.fixed D3 (c): Φ₄(S) = ∂_v⁴h(S) +
3c∂_u∂_v³h(S), and ∂_uΠ(S) = −Ω̂²S₃(S) from Π's equation with Π(S) = 0).""")

# 3.1 N1 bootstrap
rep("""The system is triangular in k. It is bounded
by Gronwall in the k-norm""","""The system is triangular in k. [R-S-DATA: for k = 1 it is not linear: Q's quadratic terms give 𝔮₁(Ξ₁)Ξ₁, so the
Gronwall is replaced by the continuity argument LEMMAS.fixed (7.3); for k ≥ 2 Ξ_k enters linearly with a coefficient
linear in Ξ₁, and 𝔞₁ needs the tangential derivatives of h on N₁.] It is bounded
by Gronwall in the k-norm""")

# 3.1 tiers
rep("""- Tier 2: a dedicated 1D enclosure on the edges, if tier 1's cell suprema are too coarse.

The conversion from the chart derivatives of f̃_ab to |ℒ^J R̂ic| is lem:tl5-hfxi-residual (d), but at order 4; it is
stated for order ≤ N − 1 = 3 (reader check).""","""- Tier 2: a dedicated 1D enclosure on the edges, if tier 1's cell suprema are too coarse.

[R-S-DATA] Tier 1 is sound (a cell supremum bounds its edge) but cannot serve η₀ on N₀. ∂_x²S₃ is of order 4 and enters
η₀ unweighted (η₀ carries no μ, §2), while a certificate of order 4 is guaranteed only to μ^(−2)f_ij: B^Ξ_ij =
max_α μ^(|α|/2)B^(ab)_(ij,α) ≤ f_ij (C:1253), about 10^(−10.6) on (1, D_A), ten decades above η₀^♯. So on N₀ tier 2 is
needed, and LEMMAS.fixed D3″ makes it cheap and independent of p1A: S₃, S₄ and their derivatives along N₀ are linear in
the rule's integers with the seed's coefficients, and are enclosed by direct interval evaluation. On the left edge
u = −10 (the sources of Ξ_k on N₁) tier 1 is adequate, because each word there carries in δ_w at least the weight
μ^(|α|/2) with which the certificates bound the derivatives it uses; direct evaluation on u = −10 is the alternative.

The conversion from the chart derivatives of f̃_ab to |ℒ^J R̂ic| is ~~lem:tl5-hfxi-residual (d), but at order 4; it is
stated for order ≤ N − 1 = 3 (reader check).~~ [R-S-DATA] lem:tl5-hfxi-residual (a), which is stated for any
|J| = k ≤ k₀ and with μ = 1, k₀ = 4 converts order 4; (d) only packages ϱ at order N − 1. No new statement is needed.""")

# 3.3 table row accuracy
rep("""| accuracy on N₀ | sets of tier 1 or tier 2 (§3.4) | as good as the interval hierarchy | — |""","""| accuracy on N₀ | ~~sets of tier 1 or tier 2 (§3.4)~~ [R-S-DATA] direct evaluation by LEMMAS.fixed D3″ (§3.1); tier 1 is too coarse at order 4 | as good as the interval hierarchy | — |""")

# 3.4
rep("""  ≲ 8·10⁻²¹. That is about 2.4 times ϱ_t = 3.4·10⁻²¹. So tier 1 passes only if the first-row cells' certificates sit
  about at or below ϱ_t, which is marginal.""","""  ≲ 8·10⁻²¹. That is about 2.4 times ϱ_t = 3.4·10⁻²¹. So tier 1 passes only if the first-row cells' certificates sit
  about at or below ϱ_t, which is marginal. [R-S-DATA: this budget omits two terms of Φ₄: the source Ω̂²𝔗₀[Π], which
  holds ∆̸Π and so ∂_x²S₃ (order 4), and the corner term 3c(−10)Ω̂_s²S₃(S). With the first, tier 1 fails by about ten
  decades (§3.1), not marginally. By LEMMAS.fixed D3″ the sources are of the size of the rule's errors in 𝒢^R and 𝒢^s,
  near the quantum (about 10⁻³¹ on the pilot, FLOAT), so the exact route passes with many decades to spare
  (estimated).]""")
rep("""  - The corner needs |𝔐(E₄)| ≲ 10⁻¹⁹.""","""  - The corner needs |𝔐(E₄)| ≲ 10⁻¹⁹ [R-S-DATA: and |3c(−10)Ω̂_s²S₃(S)| ≲ 10⁻¹⁹, given by D3″].""")

# 3.5
rep("""D1, D2, D3 with D3′, D4, D5, D6, D7, D8 and D9 (S/sdata/LEMMAS.md). Proposed placement:""","""D1, D2, D3 with D3′, D4, D5, D6, D7, D8 and D9 (S/sdata/LEMMAS.md) [R-S-DATA: as fixed in LEMMAS.fixed, with the new
D3″ (the sources on N₀ from the rule's integers) and the bootstrap (7.3)]. Proposed placement:""")
rep("""- D1–D5 as one lemma of Appendix C, "lem:appc-data", parts (a)–(c): the contact order, the transport and closed form on
  N₀, and the bound (4.1) of η₀ and the N₀ part of δ_w.""","""- D1–D5 as one lemma of Appendix C, "lem:appc-data", parts (a)–(c): the contact order, the transport and closed form on
  N₀, and the bound (4.1) of η₀ and the N₀ part of δ_w. [R-S-DATA: D3″ belongs with part (b).]""")

# 4 table
rep("""| N₀ edge enclosures, tier 1 | 0 | 0 | 0 | read from S5/p1A cell certificates |
| N₀ edge enclosures, tier 2 (if needed) | a few CPU-h | a few CPU-h | a few CPU-h | one row of cells, 1D in t, against S5's 3D cells |""","""| ~~N₀ edge enclosures, tier 1~~ | ~~0~~ | ~~0~~ | ~~0~~ | ~~read from S5/p1A cell certificates~~ [R-S-DATA: too coarse at order 4 for η₀ (§3.1)] |
| ~~N₀ edge enclosures, tier 2 (if needed)~~ [R-S-DATA] N₀ sources S₃, S₄ and their derivatives along N₀ (to order 3 in x for S₃, 1 for S₄) by LEMMAS.fixed D3″ | ≲ 1 CPU-h (estimated) | same | same | interval evaluation of polynomials in the first-row integers with the seed's coefficients; no p1A store |""")
rep("""| corner E₄ | < 0.01 CPU-h | same | same | 1D in x |""","""| corner E₄ [R-S-DATA: with S₃(S) and their x-derivatives] | < 0.01 CPU-h | same | same | 1D in x |""")
rep("""| N₁ ĝ side and Ξ₁…Ξ₄ by the defect method, left-edge residual jets | 5–25 CPU-h, ≤ 2 GB, ≤ 1 GB disk | same | same | ĝ's derivatives to order 6 on the left edges, as in S5's machinery |""","""| N₁ ĝ side and Ξ₁…Ξ₄ by the defect method [R-S-DATA: with the bootstrap (7.3) for Ξ₁], left-edge residual jets | 5–25 CPU-h, ≤ 2 GB, ≤ 1 GB disk | same | same | ĝ's derivatives to order 6 on the left edges, as in S5's machinery |""")

# 4 now / waits
rep("""- the defect solver, on the pilot stores (B-SOLV's s2A, as a read-only copy), with route D as the cross-check.""","""- the defect solver, on the pilot stores (B-SOLV's s2A, as a read-only copy), with route D as the cross-check.
- [R-S-DATA] the N₀ sources by LEMMAS.fixed D3″, and so η₀ itself (only its comparison with η₀^♯ waits);
- [R-S-DATA] ε₀, ε₁, K̄₁ and the comparison (9.1) for (X), (T), against κ_m = 1/100, once the N₁ development side is
  built (B4); it waits for neither K₃ nor a target.""")
rep("""**Waits for p1A** (DONE.json complete and refine.log's last hot empty, SCOPE-W §6 item 10): tier-1 edge bounds for
(1, D_A) and that case's left-edge cells.""","""**Waits for p1A** (DONE.json complete and refine.log's last hot empty, SCOPE-W §6 item 10): ~~tier-1 edge bounds for
(1, D_A) and~~ that case's left-edge cells [R-S-DATA: if tier 1 is chosen on u = −10; N₀ does not wait for p1A].""")
rep("""**Waits for K₃ and WP-I:** η₀^♯ and ε^♯, through 𝔰₁ and through R₀, r_M0, L_η.""","""**Waits for K₃ and ~~WP-I~~ [R-S-DATA] WP-G and WP-F:** η₀^♯ and ε^♯, through 𝔰₁ and through R₀, r_M0 (WP-G) and
L_η = 4s_η0 (WP-F).""")

open(p,'w',encoding='utf-8').write(t)
print("ok part2")
