import sys
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()
FIX = []
def fx(old, new):
    FIX.append((old, new))

# m1: products lemma hypothesis
fx("""**Lemma {#lem:tl5-hfg-products}** (The quadratic terms, graded.) In the setting of [[lem:tl5-hfg-linfty]] let I be a
word with n := |I| ≤ N, 𝔑_I := ℒ^I N(h) − H^(αβ) D̂_αD̂_βΨ_I, and 𝔑^L_I := 𝔑_I if N ≥ 5, 𝔑^L_I as in
[[lem:tl5-hfg-quadratic]] if N = 4. Put 𝔨_g := max(𝔷, 2k₁ + 2) and 𝔰_P := 𝔰_g^(m_P). Then at every point of Q(a, b)
""", """**Lemma {#lem:tl5-hfg-products}** (The quadratic terms, graded.) In the setting of [[lem:tl5-hfg-linfty]] suppose that
𝔰 ≤ 𝔰₀^⋆ on Q(a, b), and let I be a word with n := |I| ≤ N, 𝔑_I := ℒ^I N(h) − H^(αβ) D̂_αD̂_βΨ_I, and 𝔑^L_I := 𝔑_I
if N ≥ 5, 𝔑^L_I as in [[lem:tl5-hfg-quadratic]] if N = 4. Put 𝔨_g := max(𝔷, 2k₁ + 2) and 𝔰_P := 𝔰_g^(m_P). Then at
every point of Q(a, b)
""")
# m2: [c*_4]_t with the suprema of the Lambda^R_k too
fx("""Σ₁(t, v*) of the Λ_k and the λ_k,
""", """Σ₁(t, v*) of the Λ_k, the Λ^R_k and the λ_k,
""")
# m3: item 3, graded triple
fx("""factor μ^(−N) = μ^(−4) of S_F, against μ^(−6), while S_M carries μ^(−2); with the sharpened constants of
[[thm:tl5-hf4g]] both carry μ^(−3/2) ([[rem:tl5-hfg-powers]]). On N₀ they involve the derivatives of
""", """factor μ^(−N) = μ^(−4) of S_F, against μ^(−6), while S_M carries μ^(−2); with the constants of [[thm:tl5-hf4g]]
and the graded triple both carry μ^(−3/2) ([[rem:tl5-hfg-powers]]). On N₀ they involve the derivatives of
""")
# m4a: opening, Steps 2 and 3, and the weight of level j in g_N
fx("""the level where it is used ([[lem:tl5-hfg-quadratic]], [[lem:tl5-hfg-linfty]]). Second, in Step 2 of the proof of
[[prop:tl5-hf-bootstrap]] the low quantities are bounded through the unweighted face energy of level N, at the cost
μ^(−N/2), and the high factor through 𝒥₁, at the cost μ^(−N/2) again; here each factor is bounded by the energies of
the lowest level that controls it, and in every term of level n the two levels used add up to at most n + 3, so that
the factor becomes μ^(−3/2) at every level N ≥ 4 ([[lem:tl5-hfg-products]]). Third, the quadratic part of N(h) is
""", """the level where it is used ([[lem:tl5-hfg-quadratic]], [[lem:tl5-hfg-linfty]]). Second, in Steps 2 and 3 of the proof
of [[prop:tl5-hf-bootstrap]] the low quantities are bounded through the unweighted face energy of level N, at the cost
μ^(−N/2), and the high factor through 𝒥₁, at the cost μ^(−N/2) again, of which the weight of level j in 𝔤_N returns
μ^(j/2); here each factor is bounded by the energies of the lowest level that controls it, and in every term of level n
the two levels used add up to at most n + 3, so that the factor becomes μ^(−3/2) at every level N ≥ 4
([[lem:tl5-hfg-products]]). Third, the quadratic part of N(h) is
""")
# m4b: remark, the weights of g_N
fx("""and μ^(−2) in S_M of [[thm:tl5-hf]] and [[thm:tl5-hf4]]:
𝔤_(N,g), 𝔨_g, 𝔞_(o,g), 𝔞_(i,g), C_P, C_(P,ϱ), C_(P,0) and m_t^g do not depend on μ. The power is that of the count
""", """and μ^(−2) in S_M of [[thm:tl5-hf]] and [[thm:tl5-hf4]]: for given rates,
𝔤_(N,g), 𝔨_g, 𝔞_(o,g), 𝔞_(i,g), C_P, C_(P,ϱ), C_(P,0) and m_t^g do not depend on μ. If 𝔠^⋆_n = 𝔠_n, then 𝔤_(N,g) is the
value at μ = 1 of 𝔤_N of [[def:tl5-hf-constants]], and the weights μ^j of 𝔤_N give 𝔤_N ≤ 𝔤_(N,g) ≤ μ^(−N/2) 𝔤_N; so
ε_(w,g) ≥ ε_w, and in S_F and 𝔯_w these weights offset part of the powers μ^(−N) and μ^(−N/2). The power μ^(−3/2)
is that of the count
""")
# n1: Step 1 uses the first paragraph too
fx("""*Proof.* *Step 1.* As in Step 1 of the proof of [[prop:tl5-hf-bootstrap]], with 𝔰₀^⋆, 𝔰₁^⋆ and A_g in place of 𝔰₀,
𝔰₁ and A_w, and with [[eq:tl5-hfg-linfty]] for m = N − 4 and μ = 1 in place of [[eq:tl5-hf-linfty]]: if 𝔰 ≤ 𝔰₀^⋆ on
D^κ_σ and p ∈ D^κ_σ, then ℰ⁰_N(p) ≤ μ^(−N) e^(φ(p)) Y_σ(g)² ≤ 4μ^(−N) e^(φ(p)) A_g², so 𝔰(p) ≤ 𝔰_(*,g) < 𝔰₁^⋆ ≤
""", """*Proof.* *Step 1.* As in the first paragraph and Step 1 of the proof of [[prop:tl5-hf-bootstrap]], with 𝔰₀^⋆, 𝔰₁^⋆
and A_g in place of 𝔰₀, 𝔰₁ and A_w, and with [[eq:tl5-hfg-linfty]] for m = N − 4 and μ = 1 in place of
[[eq:tl5-hf-linfty]]: if 𝔰 ≤ 𝔰₀^⋆ on D^κ_σ and p ∈ D^κ_σ, then ℰ⁰_N(p) ≤ μ^(−N) e^(φ(p)) Y_σ(g)² ≤ 4μ^(−N) e^(φ(p)) A_g²,
so 𝔰(p) ≤ 𝔰_(*,g) < 𝔰₁^⋆ ≤
""")
# n4: the third k1
fx("""smallness constants C_∞^(N−4), C_(∞,ϱ)^(N−4) and C_(∞,0)^(N−4) contain k₁^(N−4) in place of the third k₁ of C_∞. The
background bounds enter graded: 𝔠^⋆_n through Λ_k, Λ^R_k and λ_k with k ≤ n, C₁^g, C_(1,0)^g and 𝔛_t^g through Λ₂ only.
""", """smallness constants C_∞^(N−4), C_(∞,ϱ)^(N−4) and C_(∞,0)^(N−4) contain k₁^(N−4) in place of the k₁ of the third entry
of C_∞. The background bounds enter graded: 𝔠^⋆_n through Λ_k, Λ^R_k and λ_k with k ≤ n, C₁^g, C_(1,0)^g and 𝔛_t^g
through Λ₂ only.
""")
# n7: C_(1,0)^g
fx("""C₁ and C_(1,0) of [[lem:tl5-hf-linfty]] with Λ₂ in place of Λ, and the Λ_k evaluated at the point of the supremum in
C₁^g; so k₁^(N−1) = k₁, 𝔐^(N−4) = 𝔐 and k₃^⋆ ≤ k₃ when 𝔠^⋆_n ≤ 𝔠_n. None of these constants depends on μ. If 𝔰 ≤
𝔰₀^⋆ := min(𝔰_♭, 1/(2 sup_(Q(a,b)) k₃^⋆)) on Q(a, b), a := τ₁(p), b := τ₂(p), then for every μ ∈ (0, 1], at every point
of Q(a, b)
""", """C₁ and C_(1,0) of [[lem:tl5-hf-linfty]] with Λ₂ in place of Λ, Λ₂ evaluated at the points of the suprema in C₁^g and
C_(1,0)^g; so k₁^(N−1) = k₁, 𝔐^(N−4) = 𝔐 and k₃^⋆ ≤ k₃ when 𝔠^⋆_n ≤ 𝔠_n. None of these constants depends on μ. If
𝔰 ≤ 𝔰₀^⋆ := min(𝔰_♭, 1/(2 sup_(Q(a,b)) k₃^⋆)) on Q(a, b), a := τ₁(p), b := τ₂(p), then for every μ ∈ (0, 1], at every
point of Q(a, b)
""")
# n8: hypotheses established for no background
fx("""the number of distributions of n letters over the two solution factors of each quadratic term, 2^n, times the norms of
its coefficients.
""", """the number of distributions of n letters over the two solution factors of each quadratic term, 2^n, times the norms of
its coefficients, less 1 for the subtracted term. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of
[[thm:tl5-hfg]] and [[thm:tl5-hf4g]] are established in this paper for no background at 10 l5.
""")

# n5: why s_(*,g) keeps mu^(-N/2)
fx("""smallness 𝔰_(*,g) < 𝔰₁^⋆ keeps the factor μ^(−N/2), as the recovery of second derivatives absorbs the ungraded 𝔰.
""", """smallness 𝔰_(*,g) < 𝔰₁^⋆ keeps the factor μ^(−N/2): it bounds the unweighted 𝔰, which the absorption in the recovery of
second derivatives and the hypothesis of [[lem:tl5-hfg-quadratic]] require, and whose quantities of order N − 2 are
bounded through the energies of level N only.
""")
# n3: lambda_t against lambda_k
fx("""in [[lem:tl5-hf4-mixed]], with 𝔰 ≤ 𝔰₀^⋆ on Q(t, b). With the notation of that lemma, 𝔍_g := ‖𝒥_g‖_Σ and
""", """in [[lem:tl5-hf4-mixed]], with 𝔰 ≤ 𝔰₀^⋆ on Q(t, b). With the notation of that lemma, whose λ_t = 2([k₁]_t + 1) is not
one of the bounds λ_k, 𝔍_g := ‖𝒥_g‖_Σ and
""")

# n6: item 2, the factor of S_F
fx("""N₀ of order at most N are close to those of G^♯. [[thm:tl5-hfg]] gives the conclusions of [[thm:tl5-hf]] under
sharpened constants, with graded background bounds and the factor μ^(−3/2) in place of μ^(−N) ([[sec:tl5-hfg]]).
""", """N₀ of order at most N are close to those of G^♯. [[thm:tl5-hfg]] gives the conclusions of [[thm:tl5-hf]] under
sharpened constants: graded background bounds, and μ^(−3/2) in place of the factor μ^(−N) of S_F ([[sec:tl5-hfg]]).
""")

for old, new in FIX:
    n = t.count(old)
    assert n == 1, (n, old[:60])
    t = t.replace(old, new)
open(dst, 'w', encoding='utf-8').write(t)
print('applied', len(FIX))
