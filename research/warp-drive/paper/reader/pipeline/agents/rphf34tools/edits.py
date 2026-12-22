import sys, json
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding="utf-8").read()
E = []
# m1
E.append(("*Proof.* Step 1 of the proof of [[prop:tl5-hf-bootstrap]] holds as written with N = 4, A_(w,4) in place of A_w and\n"
"[[lem:tl5-hf4-linfty]] in place of [[lem:tl5-hf-linfty]]: it gives 𝔰 ≤ 𝔰_* < 𝔰₁ ≤ 𝔰₀/2 on D^κ_s, |h|_k̂ < κ_m/2 and\n"
"θ_H ≤ ϑ.",
"*Proof.* The first paragraph and Step 1 of the proof of [[prop:tl5-hf-bootstrap]] hold as written with N = 4, A_(w,4)\n"
"in place of A_w and [[lem:tl5-hf4-linfty]] in place of [[lem:tl5-hf-linfty]]: g is vacuum and has on N ∩ D^κ_s the\n"
"derivatives of G^♯, so that the quantities on N₀ bounded by η₀ are those of g; and 𝔰 ≤ 𝔰_* < 𝔰₁ ≤ 𝔰₀/2 on D^κ_s, so\n"
"that |h|_k̂ < κ_m/2 and θ_H ≤ ϑ."))
# m2
E.append(("factor μ^(−N) = μ^(−4) of S_F, against μ^(−6), while S_M carries μ^(−2). On N₀ they involve the derivatives of\n"
"G^♯ − ĝ of order at most 4, through η₀ and the fluxes in δ_w, which vanish when G^♯ − ĝ vanishes together with its\n"
"partial derivatives of order at most 4 at the points of N₀. At the first stage of the problem at 10 l5, by",
"factor μ^(−N) = μ^(−4) of S_F, against μ^(−6), while S_M carries μ^(−2). On N₀ they involve the derivatives of\n"
"G^♯ − ĝ of order at most 4, through η₀ and the fluxes in δ_w, and of order 5 in the terms 𝔟 of δ_w, which carry the\n"
"factor H; all of these vanish when G^♯ − ĝ vanishes together with its partial derivatives of order at most 4 at the\n"
"points of N₀. At the first stage of the problem at 10 l5, by"))
# m3a
E.append(("order N. This section proves the same statement at level four, with N := 4 throughout. The results of [[sec:tl5-hf]]",
"order N. This section proves its counterpart at level four, with N := 4 throughout. The results of [[sec:tl5-hf]]"))
# m3b (placement item 2, new text)
E.append(("H² of a four-dimensional manifold does not embed in L^∞; so they give no bound of |D̂²h| at a point. [[sec:tl5-hf4]]\n"
"proves [[thm:tl5-hf]] at level four, where two kinds of products have no factor bounded at a point; it bounds them on\n"
"the faces by a Hölder inequality in mixed norms ([[thm:tl5-hf4]]).",
"H² of a four-dimensional manifold does not embed in L^∞; so they give no bound of |D̂²h| at a point. With another\n"
"bound of the products, [[sec:tl5-hf4]] proves the counterpart [[thm:tl5-hf4]] of [[thm:tl5-hf]] at level four, where two\n"
"kinds of products have no factor bounded at a point; it bounds them on the faces by a Hölder inequality in mixed norms."))
# n1
E.append(("such that Σ := Σ₁(t, b) is not empty, and let γ_ω(v) := (t − κ′(v − 1/2), v, ω), 1/2 ≤ v ≤ v_Σ, ω ∈ S³, be the curves\n"
"of the proof of [[lem:tl5-hf-sobolev]] that fill Σ, starting on the leaf S_t := {t} × {1/2} × S³ of N₀. Let φ be as in",
"such that Σ := Σ₁(t, b) is not empty, and let γ_ω(v) := (t − κ′(v − 1/2), v, ω), 1/2 ≤ v ≤ v_Σ, ω ∈ S³, with v_Σ the\n"
"largest value of v on Σ, be the curves of the proof of [[lem:tl5-hf-sobolev]] that fill Σ, with velocity\n"
"∂_γ := ∂_v − κ′∂_u, starting on the leaf S_t := {t} × {1/2} × S³ of N₀. Let φ be as in"))
# n2
E.append(("Then for every smooth covariant tensor field A of rank r ≤ 4 on Q(t, b):",
"Then for every smooth covariant tensor field A of rank r with 1 ≤ r ≤ 4 on Q(t, b):"))
# n3
E.append(("[[def:tl5-hf4-levels]] and the constants of [[lem:tl5-hf4-linfty]], ϱ and η₀ being those of [[lem:tl5-hf-linfty]] for a",
"[[def:tl5-hf4-levels]] and the constants of [[lem:tl5-hf4-linfty]], ϱ and η₀ being those of [[lem:tl5-hf4-linfty]] for a"))
E.append(("(|C| ≤ 3)) on N₀ ∩ Q(t, b). With the notation of [[lem:tl5-hf4-face]], 𝒥₁, k₁ and k₂ as in [[lem:tl5-hf-linfty]] and 𝔨₂",
"(|C| ≤ 3)) on N₀ ∩ Q(t, b). With the notation of [[lem:tl5-hf4-face]], 𝒥₁, k₁ and k₂ as in [[lem:tl5-hf4-linfty]] and 𝔨₂"))
# n5 + optional sentence
E.append(("5 on N₀⁺, and a background with the seed's jets there does not satisfy it. Level three is excluded by the count of\n"
"[[rem:tl5-hf-level]]: its face energies give no bound of |D̂²h| at a point, which the passage to the double-null gauge\n"
"needs.",
"5 on N₀⁺, and a background with the seed's jets there does not satisfy it. At level three the face energies give no\n"
"bound of |D̂²h| at a point ([[rem:tl5-hf-level]]), which the passage to the double-null gauge needs. As for\n"
"[[thm:tl5-hf]] ([[rem:tl5-beyond]]), the hypotheses of [[thm:tl5-hf4]] are established in this paper for no background\n"
"at 10 l5."))
# n6
E.append(("Λ now bounding the quantities of", "Λ here bounding the quantities of"))
for o, n in E:
    c = t.count(o)
    assert c == 1, (c, o[:60])
    t = t.replace(o, n)
# n4: rename in chapter text only
i = t.index("### Placement")
head, tail = t[:i], t[i:]
assert head.count("𝔵_t") == 4 and head.count("𝔶_t") == 4, (head.count("𝔵_t"), head.count("𝔶_t"))
head = head.replace("𝔵_t", "𝔛_t").replace("𝔶_t", "𝔜_t")
t = head + tail
open(dst, "w", encoding="utf-8").write(t)
L = t.split("\n")
print("over121:", [(k + 1, len(x)) for k, x in enumerate(L[:L.index("### Crosswalk rows")]) if len(x) > 121])
bad = [(k + 1, x[:20]) for k, x in enumerate(L[:L.index("### Placement")]) if x[:2] in ("+ ", "- ", "* ", "> ") or x[:1] in ("=", "|") or (x[:1] == "#" and "{#sec:" not in x)]
print("marker starts:", bad)
