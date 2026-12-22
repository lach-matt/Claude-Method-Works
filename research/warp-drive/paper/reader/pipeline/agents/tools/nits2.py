import sys, re
root = sys.argv[1]
F81 = root + '/chapters/81-class-system.md'
R = []
R.append((F81,
"""([[thm:std-sy-extension]]), mollifying, averaging over G, which acts by isometries of ℝ⁴, and restricting; for a
family, likewise in (τ, x). Then Σ_(j≤m) ‖∂^j (W_(U_n) − W_U)‖ → 0 for every m with 𝒩_m(U) < ∞, so 𝒩_k(U_n) ≤ 2r″ for n""",
"""([[thm:std-sy-extension]]), mollifying, averaging over G, which acts by isometries of ℝ⁴, and restricting; for a
family, Stein's operator acts in x on each slice, so that it commutes with ∂_τ, the family is extended in τ past the
ends of its interval by a reflection of order k, and the mollification is in (τ, x). Then Σ_(j≤m) ‖∂^j (W_(U_n) −
W_U)‖ → 0 for every m with 𝒩_m(U) < ∞, so 𝒩_k(U_n) ≤ 2r″ for n"""))
R.append((F81,
"""[[eq:class-x]], and the closure of the Raychaudhuri equation at an axis, through σ². For a state with g⁻¹(du_A, du_A) =
0, p_A = du_A, Θ_A = □_g u_A and ∂_z u_A ≠ 0 near the axis, for instance a solution of the class system with p_A = du_A""",
"""[[eq:class-x]], and the closure of the Raychaudhuri equation at an axis, through σ². For a state with p_A = du_A and
Θ_A = □_g u_A near the axis, u_A a phase in the class with g⁻¹(du_A, du_A) = 0 and ∂_z u_A ≠ 0 there, for instance a
solution of the class system with p_A = du_A"""))
for f, old, new in R:
    t = open(f, encoding='utf-8').read(); n = t.count(old); i = t.find(old)
    ok = n == 1 and t[i-1] == '\n' and t[i+len(old)] == '\n'
    print('hits', n, 'wholeline', ok)
    if n == 1: open(f, 'w', encoding='utf-8').write(t.replace(old, new))
    for x in new.split('\n'):
        if len(x) > 121: print('  LONG', len(x))
        if re.match(r'^(\+ |- |\* |> |#|=|\|)', x): print('  BADSTART', x[:40])
