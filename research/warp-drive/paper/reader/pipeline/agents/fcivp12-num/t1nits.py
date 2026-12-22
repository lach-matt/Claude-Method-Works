import sys
p='proofs/P-CIVP.md'
s=open(p,encoding='utf-8').read()
def rep(old,new,count=1):
    global s
    n=s.count(old)
    if n!=count: sys.exit('count %d for: %r'%(n,old[:80]))
    s=s.replace(old,new)
# nit 1
old1="""m_1 := 2m_0 + 6 = 12k + 42, the regularity index of this proposition, η ∈ (0, π/8] and Λ > 0. Let a background be given
on an open set 𝒪 of the (u, v)-plane, that is a round metric g_e = −2e^(2σ_e) du dv + R_e² dΩ₃², with σ_e and R_e smooth
on 𝒪 and R_e > 0, and profiles 𝒜(v), ℬ(u) ≥ 0, that solves [[eq:two-dust-limit]] on 𝒪 ∩ {u ≥ u_Q, v ≥ v_Q}, u_Q and v_Q
the least values of u and v on Q. Let Q ⊂ 𝒪 and d ∈ (0, 1] be such that the set Q′ of the points (u, v) with |u − u″| ≤
4d and |v − v″| ≤ 4d for some (u″, v″) ∈ Q is a compact subset of 𝒪. There is σ > 0, depending only on k, η, Λ, d and
"""
new1="""m_1 := 2m_0 + 6 = 12k + 42, the regularity index of this proposition, η ∈ (0, π/8] and Λ > 0. Let 𝒪 be an open set of
the (u, v)-plane, Q ⊂ 𝒪 and d ∈ (0, 1] such that the set Q′ of the points (u, v) with |u − u″| ≤ 4d and |v − v″| ≤ 4d for
some (u″, v″) ∈ Q is a compact subset of 𝒪, and u_Q, v_Q the least values of u and v on Q. Let a background be given on
𝒪, that is a round metric g_e = −2e^(2σ_e) du dv + R_e² dΩ₃², with σ_e and R_e smooth on 𝒪 and R_e > 0, and profiles
𝒜(v), ℬ(u) ≥ 0, that solves [[eq:two-dust-limit]] on 𝒪 ∩ {u ≥ u_Q, v ≥ v_Q}. There is σ > 0, depending only on k, η,
Λ, d and
"""
rep(old1,new1)
# nit 2
rep("(3.6 × 1.5)/ (3 × 25)","(3.6 × 1.5)/(3 × 25)")
# nit 3
rep("and to 0 on P ∩ G_*^+ is smooth there; extend it","and to 0 on P is smooth on G_* ∪ P; extend it")
# nit 4
rep("display; χ, χ̲, η, ζ,\n𝒱.","display; χ, χ̲, ϖ, ζ,\n𝒱.")
open(p,'w',encoding='utf-8').write(s)
print('ok')
