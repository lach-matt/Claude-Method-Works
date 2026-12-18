import sys
src,dst=sys.argv[1],sys.argv[2]
t=open(src,encoding='utf-8').read()
FIX=[]
def fx(o,n): FIX.append((o,n))
# R1 (m1): s0^nat over D^kappa in the definition of the constants
fx("""    𝔰₁^♮ := min(𝔰₀^♮/2, c_* κ_m/2, 𝔰_θ),
""","""    𝔰₀^♮ := min(𝔰_♭, 1/(2 sup_(D^κ) k₃^♮)),      𝔰₁^♮ := min(𝔰₀^♮/2, c_* κ_m/2, 𝔰_θ),
""")
# R2 (m2, n1): opening, the products of bounds; four changes
fx("""Five changes are made, each a proved restatement. First, every background factor is bounded by a bound of its own order,
also inside the iterated Lie derivatives of ĝ⁻¹, of g⁻¹, of D̂h and of D̂²h, so that no power Λ_k^r of one bound occurs
([[def:tl5-hfs-bounds]], [[lem:tl5-hfs-quadratic]]). Second, the letters that a quadratic term of level n places on
""","""Four changes are made, each a proved restatement. First, every background factor is bounded by a bound of its own order,
also inside the iterated Lie derivatives of ĝ⁻¹, of g⁻¹, of D̂h and of D̂²h, so that in every product of bounds the
orders add up to at most the number of letters of the term ([[def:tl5-hfs-bounds]], [[lem:tl5-hfs-quadratic]]). Second,
the letters that a quadratic term of level n places on
""")
# R3 (m2, n2, n3): remark
fx("""the weights of the coupling 𝔒 of [[eq:tl5-hf-bn]]; no product of one bound Λ_k with itself occurs beyond those in
β₂^♮ and in b^♮_g, where the letters of the factors add up to at most k. The constant of the terms with ϱ, 𝔤_(ϱ,s), has
the weights μ^j of 𝔤_N of [[def:tl5-hf-constants]]. The recovery constant of the highest level enters 𝔎 through 𝔨_A
in the first entry and through C₁^♮ in the second, not as a product; it enters as k₁^μ, whose couplings 𝔄_CJ carry
the weights μ^((|C|+1−|J|)/2) ≤ μ^(1/2), as do its terms with 𝔯₀ and the fields Γ other than K_rec. At level four,
""","""the weights of the coupling 𝔒 of [[eq:tl5-hf-bn]]; a product of bounds Λ_(a₁) ⋯ Λ_(a_r) occurs only with a₁ + ⋯ + a_r
at most the number of letters of the term, against the powers Λ_k^r of [[def:tl5-hfg-graded]]. The constant of the term
with ϱ in ε_(w,s), 𝔤_(ϱ,s), has the weights μ^j of 𝔤_N of [[def:tl5-hf-constants]]; in 𝔯_(w,s), 𝔯_(M,s) and ε_(M,s), ϱ
carries μ^(−3/2) as in [[sec:tl5-hfg]]. The recovery constant of the highest level enters 𝔎 through 𝔨_A
in the first entry and through C₁^♮ in the second, not as a product; it enters as k₁^μ, whose couplings 𝔄_CJ carry
the weights μ^((|C|+1−|J|)/2) ≤ μ^(1/2), as do its terms with 𝔯₀ and with D̂Z and D̂²Z. At level four,
""")
# R4 (m3): opening, Fourth
fx("""before the Hölder inequality, which removes the word count and the coefficient 𝔠₄ from them ([[lem:tl5-hfs-mixed]]).
""","""before the Hölder inequality, which removes the word count and the coefficient 𝔠₄ from their terms of second order, the
terms of higher order keeping 49 𝔰_♭ 𝔠^(3♮)₄ ([[lem:tl5-hfs-quadratic]], [[lem:tl5-hfs-mixed]]).
""")
# R5 (n4): products, N_J = N^L_J
fx("""By [[eq:tl5-hfs-sum]] with ν′ = μ and with ν′ = 1 this gives the first inequality. For |J| < n, μ^(n/2) |𝔑_J| =
μ^((n−|J|)/2) μ^(|J|/2) |𝔑_J| is bounded by the first inequality for J, and in H^(αβ) D̂_αD̂_βΨ_J the factor D̂²Ψ_J is
""","""By [[eq:tl5-hfs-sum]] with ν′ = μ and with ν′ = 1 this gives the first inequality. For |J| < n, 𝔑_J = 𝔑^L_J, also for
N = 4 as |J| ≤ 3, and μ^(n/2) |𝔑_J| = μ^((n−|J|)/2) μ^(|J|/2) |𝔑_J| is bounded by the first inequality for J; in
H^(αβ) D̂_αD̂_βΨ_J the factor D̂²Ψ_J is
""")
# R6 (n5): placement item 1 line
fx("""of [[rem:tl5-hfg-powers]] (line 5423, as changed by item 2), with one blank line before it.""",
   """of [[rem:tl5-hfg-powers]] (line 5424 once item 2 is applied), with one blank line before it.""")

# C1 (Comparison, item 2): which terms with rho keep the weights
fx("""The ϱ-part keeps the merged
   weights μ^j (𝔤_(ϱ,s), the target ϱ of the merged set, m4); η₀ enters 𝔯 and 𝔰_* as in P-GRD.""",
"""The ϱ-part of ε_(w,s) keeps
   the merged weights μ^j (𝔤_(ϱ,s), the target ϱ of the merged set, m4); in 𝔯_(w,s), 𝔯_(M,s) and ε_(M,s), ϱ and η₀
   carry μ^(−3/2) as in P-GRD, and 𝔰_* is as in P-GRD.""")
# C2 (Comparison, item 5): the terms of higher order keep the count
fx("""At level 4 the products with no factor at a point have no count left: they
   are summed over the words exactly (lem:tl5-hfs-quadratic (c)), which also removes [𝔠^⋆₄]_t from S_M (proved).""",
"""At level 4 the terms of second order of the products with no factor at a
   point have no count left: they are summed over the words exactly (lem:tl5-hfs-quadratic (c)), which replaces
   49 [𝔠^⋆₄]_t in S_M by 480 and 4; the terms of higher order keep 49 𝔰_♭ [𝔠^(3♮)₄]_t (proved).""")

for o,n in FIX:
    c=t.count(o); assert c==1,(c,o[:60]); t=t.replace(o,n)
open(dst,'w',encoding='utf-8').write(t); print('applied',len(FIX))
