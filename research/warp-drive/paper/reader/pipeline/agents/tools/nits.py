import sys, re
root = sys.argv[1]
F81 = root + '/chapters/81-class-system.md'
F83 = root + '/chapters/83-localised-data.md'
R = []
R.append((F81,
"""constant at most C, so there is r_2 ∈ (0, r_*/4] with |p_A^Σ| ≥ c M^(−1/2)/2 on 𝒰_(4r_2), where p_A(∂_z) then has the
constant sign ε. There H_L[U](x) = ℋ(x, W_U(x)), with ℋ a smooth function, the same for all states, on the set of (x,""",
"""constant at most C, and so has p_A(∂_z); so there is r_2 ∈ (0, r_*/4] with |p_A^Σ| ≥ c M^(−1/2)/2 and |p_A(∂_z)| ≥ c/2
on 𝒰_(4r_2), where p_A(∂_z) has the constant sign ε. There H_L[U](x) = ℋ(x, W_U(x)), with ℋ a smooth function, the
same for all states, on the set of (x,"""))
R.append((F81,
"""(r, 0)), G_U and G_(U′) the functions [[eq:class-leaf-g]] of the two states.""",
"""(r, 0)), G_U and G_(U′) the functions [[eq:class-leaf-g]] of the two states: by the mean value theorem where |U − U′| is
so small that the segment between W_U and W_(U′) lies in the set of Step 1, and elsewhere as both |G_U| and |G_(U′)| are
at most C (r + |q|); the same holds for the function 𝔖 of Step 6, which is bounded by C."""))
R.append((F81,
"""Θ_A := □ů_A; its leaves h̊ and its planar shear σ[ů] are those defined before [[lem:class-leaf-states]], as are the""",
"""Θ_A := □_g̊ ů_A; its leaves h̊ and its planar shear σ[ů] are those defined before [[lem:class-leaf-states]], as are the"""))
R.append((F81,
"""[[eq:class-leaf-s]] is 𝔤̂(r t, s, W_X(h, (r t, 0))) with 𝔤̂ smooth, the same for all states. Differentiating""",
"""[[eq:class-leaf-s]] is 𝔤̂(r t, h, s, W_X(h, (r t, 0))) with 𝔤̂ smooth, the same for all states. Differentiating"""))
R.append((F81,
"""*Step 5 (Transverse derivatives).* For X ∈ {U, ů}, 𝔤̂(r t, s_U, W_U(h_U, ·)) − 𝔤̂(r t, s_ů, W_ů(h_ů, ·)) = a_1 · (ω ∘
Λ_U) + a_2 δs + a_3 η at the point (r t, 0) of the leaves, with a_1, a_2, a_3 smooth functions of r t, s_U, s_ů, W_U ∘
Λ_U, W_ů ∘ Λ_U and W_ů ∘ Λ_ů, the last difference being (∫_0^1 ∂_z W_ů(h_ů + θη, ·) dθ) η; and |a_2| = |∂_s 𝔤̂| ≤ C_2""",
"""*Step 5 (Transverse derivatives).* 𝔤̂(r t, h_U, s_U, W_U(h_U, ·)) − 𝔤̂(r t, h_ů, s_ů, W_ů(h_ů, ·)) = a_1 · (ω ∘
Λ_U) + a_2 δs + a_3 η at the point (r t, 0) of the leaves, with a_1, a_2, a_3 smooth functions of r t, h_U, h_ů, s_U,
s_ů, W_U ∘ Λ_U, W_ů ∘ Λ_U, W_ů ∘ Λ_ů and ∫_0^1 ∂_z W_ů(h_ů + θη, ·) dθ, the factor of η in W_ů ∘ Λ_U − W_ů ∘ Λ_ů;
and |a_2| = |∂_s 𝔤̂| ≤ C_2"""))
R.append((F81,
"""6, and 𝒩_(a+3) ≤ 𝒩_(m−1) for n ≤ m + 1, m ≥ 7. So the L² norm of such a product is at most C, or C_m, times the L² norm""",
"""6, and 𝒩_(a+3) ≤ 𝒩_(m−1) for n ≤ m + 1 if a ≤ m − 4, the first bound serving if not. So the L² norm of such a
product is at most C, or C_m, times the L² norm"""))
R.append((F83,
"""so [[lem:class-leaf-differences]] (a) about Ů, which bounds σ_A[𝐔]² − σ_A[Ů]² = σ_A[𝐔]² in H^k, bounds it by C ‖Z‖_(H^k),
which gives (F1) and the linear bound; [[lem:class-leaf-differences]] (b), with""",
"""so [[lem:class-leaf-differences]] (a) about Ů bounds σ_A[𝐔]² = σ_A[𝐔]² − σ_A[Ů]² in H^k by C ‖Z‖_(H^k), with Moser's
estimate for the bounded factors, which gives (F1) and the linear bound; [[lem:class-leaf-differences]] (b), with"""))
for f, old, new in R:
    t = open(f, encoding='utf-8').read()
    n = t.count(old)
    i = t.find(old)
    ok = n == 1 and (i == 0 or t[i-1] == '\n') and t[i+len(old)] == '\n'
    print(f.split('/')[-1], 'hits', n, 'wholeline', ok, '|', old[:50].replace('\n',' '))
    if n == 1:
        t = t.replace(old, new); open(f, 'w', encoding='utf-8').write(t)
    for x in new.split('\n'):
        if len(x) > 121: print('   LONG', len(x), x[:40])
        if re.match(r'^(\+ |- |\* |> |#|=|\|)', x): print('   BADSTART', x[:40])
