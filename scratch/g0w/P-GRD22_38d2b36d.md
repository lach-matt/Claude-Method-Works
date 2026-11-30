### The nonlinear terms of the recovery at the orders of their factors {#sec:tl5-hfpsi}

This section bounds the nonlinear terms of the recovery of second derivatives at the orders of their factors, at level
four and at the levels N ≥ 6, and uses the bound in two places. In the bounds of the second derivatives over a family of
words through the recovery ([[lem:tl5-hfp-words]], [[lem:tl5-hfu-fam]] and the lemmas that repeat their proofs), the
nonlinear terms 𝔑′_C of a word C, |C| ≤ N − 1, are bounded as in the proof of [[lem:tl5-hfz-words]] (b): each monomial
by its background norm, by 𝔰 for its low factors and, for its remaining factor, by 2μ^(−(|C|+1)/2) 𝒥_g or by the bound 𝔐
of the second derivatives of the words of length at most |C|. This gives 𝔵^z (2μ^(−(|C|+1)/2) 𝒥_g + 𝔐) for every pair
(J, B), C = JB, and the count (43n)^(1/2) of the pairs in the nonlinear parts of 𝔩_D(𝔚) and 𝔩_J(𝔚). The remaining factor
carries a word K of the letters of C that the background factors leave, |K| ≤ |C| − b if b letters are on the
background, and it needs only the weight of its own words: μ^(−|K|/2) 𝒥_g bounds it if it is Ψ_K or D̂Ψ_K, and if it is
D̂²Ψ_K the bound of the words of length |K| < |C|, with |K| ≤ |C| − b − 1 unless K carries every letter that the
background factors leave. So its bound carries the factor μ^((b+1)/2) against μ^(−(|C|+1)/2), except in the monomials
where it is a second derivative carrying all those letters, which have b ≥ 1 ([[lem:tl5-hfpsi-nl]]). These monomials
belong to the terms H₁^(λσ) D̂_λD̂_σ h and H₂^(λσ) D̂_λD̂_σ h of the second expansion, their other factors carrying no
letter, and their part of the count 𝔠^♮_n(ν′) is an explicit number 𝔠^(H)_n(ν′) ([[lem:tl5-hfpsi-count]]). With 𝔠^ψ_n :=
μ^(1/2) 𝔠^♮_n(μ) + (1 − μ^(1/2)) 𝔠^(H)_n(μ) in place of 𝔠^♮_n(μ) in the constant of the absorption, the nonlinear terms
are at most 𝔵^ψ μ^(−(|C|+1)/2) (2𝒥_g + X) + 𝔵^z P, where X and P are the parts with 𝒟_g and 𝒥_g and with ϱ of the bounds
of the shorter words and 𝔵^ψ ≤ 𝔵^z; the part with ϱ keeps 𝔵^z. So the numerators k₁^D 𝔵^z and 𝔵^z (k₁^p − k₁^D + 2) of
the nonlinear parts of 𝔩_D(𝔚) and 𝔩_J(𝔚), in all their forms, and 𝔵^z (k₁^(j,μ,p) + 2) in 𝔩(𝔙), take 𝔵^ψ in place of
𝔵^z, while the denominators 1 − 𝔵^z and the counts of the pairs stay. The same orders give the same gain in the
nonlinear terms of the bounds at a point, where the second derivatives at low levels are absorbed into 𝔰_g^(m): with
option (b) of [[def:tl5-hft-constants]] the factor (1 − 𝔵^z)⁻¹ in front of the maxima of these bounds becomes (1 −
𝔵^ψ)⁻¹, and at level four (1 − 𝔵^ψ_q)⁻¹, 𝔵^ψ_q formed with ν = μ^θ ([[lem:tl5-hfpsi-point]];
[[def:tl5-hfpsi-constants]], [[thm:tl5-hfpsi4]], [[thm:tl5-hfpsi]]). The closing conditions are
[[eq:tl5-hfpsi-closing4]] and [[eq:tl5-hfpsi-closing]]; every new constant is at most the one it replaces, and the
earlier closing conditions remain valid. The notation is that of [[sec:tl5-hfj]].

**Lemma {#lem:tl5-hfpsi-count}** (The monomials whose second derivative carries the letters.) Let h be as in
[[def:tl5-hfg-graded]], p a point with 𝔰(p) ≤ 𝔰_♭ and I a word with n := |I| ≤ N, and consider the monomials of ℒ^I N(h)
− H^(αβ) D̂_αD̂_β Ψ_I in the second expansion, with ν, b and q as in [[lem:tl5-hfs-quadratic]] (b). Call a monomial
exceptional if one of its solution factors is D̂²Ψ_K with |K| = n − b. Put b̄^♮_g(0) := 𝔤₀ and, for 1 ≤ k ≤ N, with A(k)
as in [[def:tl5-hfs-bounds]],

    b̄^♮_g(k) := Σ_(a∈A(k)) (k!/(a₁! ⋯ a_r!)) 𝔤₁^(r+1) Λ_(a₁) ⋯ Λ_(a_r),
    𝔠^(H)_n := Σ³_n λ^♮_(k₁) λ^♮_(k₂) − 1 + 𝔰_♭ (Σ⁴_n b̄^♮_g(k₁) λ^♮_(k₂) λ^♮_(k₃) − 𝔤₀),          {#eq:tl5-hfpsi-count}

the functions summed not depending on the last of their arguments, and for ν′ ∈ (0, 1] let 𝔠^(H)_n(ν′) be 𝔠^(H)_n formed
with ν′^(a/2) Λ_a in place of Λ_a for every a, as 𝔠^♮_n(ν′) is formed in [[def:tl5-hfs-bounds]]. Then every exceptional
monomial has b ≥ 1, its other solution factors carry no letter, and it is a monomial of H₁^(λσ) D̂_λD̂_σ h or of H₂^(λσ)
D̂_λD̂_σ h, with H₁ and H₂ as in the proof of [[lem:tl5-hfg-quadratic]]. For every ν′ ∈ (0, 1], the first sum over the
exceptional monomials and the second over the others,

    Σ ν ν′^(b/2) 𝔰(p)^(q−2) ≤ 𝔠^(H)_n(ν′),      Σ ν ν′^(b/2) 𝔰(p)^(q−2) ≤ 𝔠^♮_n(ν′) − 𝔠^(H)_n(ν′);

and 0 ≤ 𝔠^(H)_n(ν′) ≤ ν′^(1/2) 𝔠^(H)_n.

*Proof.* By (i)–(iv) of the proof of [[lem:tl5-hf-quadratic]] and by [[lem:tl5-hfs-quadratic]] (a), the expansions of
ℒ^K h, ℒ^K D̂h, ℒ^K g⁻¹ and ℒ^K ĝ⁻¹ have no solution factor that is a second derivative, and that of ℒ^K D̂²h has one
only in its term D̂²Ψ_K, its other monomials having one solution factor D̂Ψ_C or Ψ_C; and D̂²h occurs in N(h) only in
H^(λσ) D̂_λD̂_σ h, which the second expansion writes as H₁^(λσ) D̂_λD̂_σ h + H₂^(λσ) D̂_λD̂_σ h, with H₁ = −ĝ⁻¹ h ĝ⁻¹
and H₂ = g⁻¹ h ĝ⁻¹ h ĝ⁻¹. The solution factors of a monomial carry the n − b letters not on its background factors,
disjointly; so in an exceptional monomial the other solution factors carry no letter: the factors h of H₁ and H₂ are not
differentiated, and in the expansion of ℒ^(K₁) g⁻¹ of [[lem:tl5-hfs-quadratic]] (a) each block ℒ^(B_i) g contributes its
part ℒ^(B_i) ĝ. If b = 0 the monomial is H₁^(αβ) D̂_αD̂_β Ψ_I or H₂^(αβ) D̂_αD̂_β Ψ_I, which are subtracted; so b ≥ 1.
The proof of [[lem:tl5-hfs-quadratic]] (b) bounds the sum of [[eq:tl5-hfs-sum]] term by term: for each term of Q and of
R₃ and each distribution of the letters of I over its factors, by the product of the bounds of (a) for the expansions of
the factors, formed with ν′^(a/2) Λ_a and ν′^(a/2) Λ^R_a. Each of these bounds is a sum of nonnegative parts, one for
each kind of monomial of the expansion, so the product, multiplied out, is a sum of nonnegative parts, each bounding the
monomials of one choice of kinds, and 𝔠^♮_n(ν′) is the sum of all these parts, those of the subtracted monomials being
removed by the terms −1 and −𝔤₀. For H₁^(λσ) D̂_λD̂_σ h, with k₁, k₂, k₃ and k₄ letters on ĝ⁻¹, h, ĝ⁻¹ and D̂²h, the
product is (n!/(k₁! k₂! k₃! k₄!)) λ^♮_(k₁) λ^♮_(k₃) β₂^♮(k₄), in which the part 1 of β₂^♮(k₄) bounds D̂²Ψ_(K₄) and
β₂^♮(k₄) − 1 the other monomials of ℒ^(K₄) D̂²h. The exceptional monomials of this term are those with k₂ = 0 and the
factor D̂²Ψ_(K₄), the subtracted one apart, and their parts add up to Σ³_n λ^♮_(k₁) λ^♮_(k₂) − 1, the letters of ĝ⁻¹,
ĝ⁻¹ and D̂²h being counted by k₁, k₂ and k₃. The monomials of H₂^(λσ) D̂_λD̂_σ h have q ≥ 3 and their parts carry the
factor 𝔰_♭; with k₁, …, k₆ letters on g⁻¹, h, ĝ⁻¹, h, ĝ⁻¹ and D̂²h, the product is (n!/(k₁! ⋯ k₆!)) b^♮_g(k₁) λ^♮_(k₃)
λ^♮_(k₅) β₂^♮(k₆). For k₁ ≥ 1, b^♮_g(k₁) is the sum over a ∈ A(k₁) of (k₁!/(a₁! ⋯ a_r!)) 𝔤₁^(r+1) (Λ_(a₁) + 1) ⋯
(Λ_(a_r) + 1), and, multiplying out, the part Λ_(a₁) ⋯ Λ_(a_r) bounds the monomials in which every block is ℒ^(B_i) ĝ,
the other parts those with a block Ψ_(B_i); for k₁ = 0 the factor g⁻¹ carries no letter and its bound is b^♮_g(0) = 𝔤₀ =
b̄^♮_g(0). So the exceptional monomials of this term are those of the parts 𝔰_♭ (n!/(k₁! ⋯ k₆!)) b̄^♮_g(k₁) λ^♮_(k₃)
λ^♮_(k₅) with k₂ = k₄ = 0 and the part 1 of β₂^♮(k₆), the subtracted one apart, which add up to 𝔰_♭ (Σ⁴_n b̄^♮_g(k₁)
λ^♮_(k₂) λ^♮_(k₃) − 𝔤₀). As every part is nonnegative, the parts of the exceptional monomials add up to 𝔠^(H)_n(ν′) and
those of the others to 𝔠^♮_n(ν′) − 𝔠^(H)_n(ν′), which gives both inequalities. For the last claim, the terms that remain
in 𝔠^(H)_n(ν′) after the subtractions have k₁ + k₂ ≥ 1, respectively k₁ + k₂ + k₃ ≥ 1, and λ^♮_k(ν′) = ν′^(k/2) λ^♮_k
and b̄^♮_g(k) formed with ν′ is ν′^(k/2) b̄^♮_g(k) for k ≥ 1, as the a of their factors Λ_a add up to k; so each carries
a factor at most ν′^(1/2). ∎

**Lemma {#lem:tl5-hfpsi-nl}** (The nonlinear terms of the recovery at the orders of their factors.) In the setting of
[[lem:tl5-hfz-abs]], with 𝔰 ≤ 𝔰₁^v on Q(a, b), put, with 𝔠^(H)_n(μ) of [[lem:tl5-hfpsi-count]] and the maps 𝔔_CJ of
[[def:tl5-hf-coupling]],

    𝔠^ψ_n := μ^(1/2) 𝔠^♮_n(μ) + (1 − μ^(1/2)) 𝔠^(H)_n(μ),
    k₃^ψ := (8/5) max_(|C|≤N−1) (𝔠^ψ_(|C|) + Σ_(J≠C) μ^((|C|−|J|)/2) ‖𝔔_CJ‖ (𝔠^ψ_(|J|) + 1)),
    𝔵^ψ := 𝔰₁^v sup_(D^κ) (5/8) (1 − 𝔰₁^v)⁻¹ k₃^ψ,                                                     {#eq:tl5-hfpsi-x}

and let ω := 1 for the steps of [[lem:tl5-hfs-linfty]] and [[lem:tl5-hft-small]] (a), ω := μ for those of
[[lem:tl5-hft-small]] (b) and ω := ν for those of [[lem:tl5-hfq-theta]], so that the constant k₃ of the absorption in
the chosen set, of [[lem:tl5-hfy-abs]], is k₃^♮(ω) of [[lem:tl5-hft-small]] (b), with k₃^♮(1) = k₃^♮. Let q be a point
of Q(a, b), C a word with |C| ≤ N − 1, 𝔑′_C as in the proof of [[lem:tl5-hfz-words]] (b), and X, P ≥ 0 numbers such that
at q, for every word C′ with |C′| < |C|,

    |D̂²Ψ_(C′)| ≤ μ^(−(|C′|+1)/2) X + ω^((|C|−|C′|)/2) P.

Then at q

    (1 − 𝔰₁^v)⁻¹ |𝔑′_C| ≤ 𝔵^ψ μ^(−(|C|+1)/2) (2𝒥_g + X) + 𝔵^z P.                                      {#eq:tl5-hfpsi-nl}

Moreover 𝔠^ψ_n ≤ 𝔠^♮_n(μ), k₃^ψ ≤ k₃^♮(μ) ≤ k₃^♮(ω) and 𝔵^ψ ≤ 𝔵^z.

*Proof.* By [[def:tl5-hf-coupling]], 𝔑′_C = 𝔑_C + Σ_(J≠C) 𝔔_CJ (𝔑_J + H^(αβ) D̂_αD̂_βΨ_J), with 𝔑_J := ℒ^J N(h) − H^(αβ)
D̂_αD̂_βΨ_J and |J| < |C| for J ≠ C. At q, 𝔰 ≤ 𝔰₁^v ≤ 𝔰₀/2 ≤ 𝔰_♭. Take a monomial of some 𝔑_J, J = C or |J| < |C|, in
the second expansion, with background norm ν_m (with its coefficient, ν of [[eq:tl5-hfs-sum]]), b letters on its
background factors and q′ solution factors. As |J| ≤ N − 1, it has at most one high factor, by
[[lem:tl5-hfg-quadratic]]; let Φ be that factor if there is one and any solution factor otherwise. The other solution
factors are low quantities, so at q the monomial is at most ν_m 𝔰^(q′−1) |Φ|, as in the proof of
[[lem:tl5-hf-quadratic]]. The factor Φ carries a word K of letters with |K| ≤ |J| − b. If Φ is Ψ_K or D̂Ψ_K, then
μ^(|K|/2) |Φ| ≤ 𝒥_g, so |Φ| ≤ μ^((|C|−|J|+b+1)/2) μ^(−(|C|+1)/2) 𝒥_g. If Φ = D̂²Ψ_K with |K| < |J| − b, the hypothesis
applies, as |K| < |C|, and gives |Φ| ≤ μ^((|C|−|J|+b+1)/2) μ^(−(|C|+1)/2) X + ω^((|C|−|J|+b+1)/2) P. If Φ = D̂²Ψ_K
with |K| = |J| − b, the monomial is exceptional in the sense of [[lem:tl5-hfpsi-count]], so b ≥ 1 if J = C, and |K|
< |C| in either case; the hypothesis gives |Φ| ≤ μ^((|C|−|J|+b)/2) μ^(−(|C|+1)/2) X + ω^((|C|−|J|+b)/2) P. As μ ≤ ω ≤ 1,
in every case

    |Φ| ≤ μ^((|C|−|J|)/2) e μ^(b/2) μ^(−(|C|+1)/2) (2𝒥_g + X) + ω^((|C|−|J|)/2) ω^(b/2) P,

with e := μ^(1/2) for the monomials that are not exceptional and e := 1 for the exceptional ones. By
[[lem:tl5-hfpsi-count]] with ν′ = μ, the sum of ν_m 𝔰^(q′−2) e μ^(b/2) over the monomials of 𝔑_J is at most μ^(1/2)
(𝔠^♮_(|J|)(μ) − 𝔠^(H)_(|J|)(μ)) + 𝔠^(H)_(|J|)(μ) = 𝔠^ψ_(|J|), and by [[eq:tl5-hfs-sum]] with ν′ = ω that of ν_m 𝔰^(q′−2)
ω^(b/2) is at most 𝔠^♮_(|J|)(ω). For J ≠ C, |H| ≤ 𝔰 and the hypothesis bound |H^(αβ) D̂_αD̂_βΨ_J| by 𝔰 (μ^((|C|−|J|)/2)
μ^(−(|C|+1)/2) X + ω^((|C|−|J|)/2) P). Adding, with the norms ‖𝔔_CJ‖ and μ^((|C|−|J|)/2) ≤ ω^((|C|−|J|)/2), gives at q

    |𝔑′_C| ≤ 𝔰 (5/8) k₃^ψ μ^(−(|C|+1)/2) (2𝒥_g + X) + 𝔰 (5/8) k₃^♮(ω) P,

and 𝔰(q) ≤ 𝔰₁^v gives [[eq:tl5-hfpsi-nl]], as 𝔵^z = 𝔰₁^v sup (5/8) (1 − 𝔰₁^v)⁻¹ k₃^♮(ω) by [[def:tl5-hfz-constants]].
For the last claims, 𝔠^(H)_n(μ) ≤ 𝔠^♮_n(μ) by [[lem:tl5-hfpsi-count]], so 𝔠^ψ_n ≤ 𝔠^♮_n(μ) and k₃^ψ ≤ k₃^♮(μ); k₃^♮(·)
is nondecreasing and μ ≤ ω; and 𝔵^ψ ≤ 𝔵^z follows. ∎

**Lemma {#lem:tl5-hfpsi-point}** (The nonlinear terms of the bounds at a point.) In the setting of [[lem:tl5-hfpsi-nl]],
for ν′ ∈ (0, 1] let 𝔠^ψ_n(ν′), k₃^ψ(ν′) and 𝔵^ψ(ν′) be 𝔠^ψ_n, k₃^ψ and 𝔵^ψ of [[eq:tl5-hfpsi-x]] formed with ν′ in place
of μ, so that 𝔵^ψ(μ) = 𝔵^ψ, and at level four put 𝔵^ψ_q := 𝔵^ψ(ν), ν = μ^θ. Let p be a point with 𝔰 ≤ 𝔰₁^v on Q(τ₁(p),
τ₂(p)).

(a) In the step on second derivatives at low levels of [[lem:tl5-hft-small]] (b), in the forms that the later lemmas
give it, (1 − 𝔰₁^v)⁻¹ times the nonlinear terms of the bound of μ^((|B|+4)/2) |D̂²Ψ_B(p)| is at most 𝔵^ψ 𝔰_g^(m)(p),
for |B| ≤ m ≤ N − 4.

(b) At level four, in the argument with t of [[lem:tl5-hfq-theta]], the nonlinear part 𝔫_Φ of the bound of Φ =
D̂²Ψ_B, |B| ≤ N − 4, in its form with the factor (1 − 𝔰₁^v)⁻¹ of [[lem:tl5-hfz-abs]], satisfies 𝔫_Φ ≤ t 𝔵^ψ_q (a_Φ 𝔈 +
r_Φ ℜ).

Consequently the bounds at p of 𝔰_g^(m), 0 ≤ m ≤ N − 4, that [[lem:tl5-hft-small]] (b) gives, that of 𝔰_P through
[[lem:tl5-hfv-rec]] among them, hold with (1 − 𝔵^ψ)⁻¹ in place of the factor (1 − 𝔵^z)⁻¹ in front of their maxima, and
at level four [[eq:tl5-hfq-small]] holds with (1 − 𝔵^ψ_q)⁻¹ in place of (1 − 𝔵^z)⁻¹. Moreover 𝔵^ψ ≤ 𝔵^ψ_q ≤ 𝔵^z.

*Proof.* (a) In that step the bound of [[lem:tl5-hfz-rec]] for Ψ_B at p, multiplied by μ^((|B|+4)/2), has the nonlinear
terms (1 − 𝔰₁^v)⁻¹ μ^((|B|+4)/2) |𝔑′_B|, with 𝔑′_B = 𝔑_B + Σ_(J≠B) 𝔔_BJ (𝔑_J + H^(αβ) D̂_αD̂_βΨ_J) as in the proof of
[[lem:tl5-hfpsi-nl]]; the later forms of the step change only its linear terms. Take a monomial of 𝔑_J, J = B or |J|
< |B|, with ν_m, b and q′ as there, and let Φ be a solution factor of largest order o; the others are low quantities, at
most 𝔰. Its solution factors carry words K with |K| ≤ |J| − b, a second derivative among them with |K| ≤ |J| − b − 1
unless the monomial is exceptional; so if it is not, every solution factor has order at most |J| − b + 1, and if it is,
Φ is its factor D̂²Ψ_K with |K| = |J| − b, of order |J| − b + 2, its other solution factors carrying no letter and
having order at most 1; and b ≥ 1 if J = B. In both cases o ≤ |B| + 1 ≤ N − 3, so Φ is a quantity of 𝔰_g^(m) (a second
derivative D̂²Ψ_K having |K| ≤ |B| − 1 ≤ m), which enters 𝔰_g^(m) with the weight μ^((o+2)/2); hence μ^((|B|+4)/2) |Φ| ≤
μ^((|B|+2−o)/2) 𝔰_g^(m)(p) ≤ μ^((|B|−|J|)/2) e μ^(b/2) 𝔰_g^(m)(p), with e as in that proof. For J ≠ B, D̂²Ψ_J is a
quantity of 𝔰_g^(m) with the weight μ^((|J|+4)/2), and |H| ≤ 𝔰, so μ^((|B|+4)/2) |H^(αβ) D̂_αD̂_βΨ_J| ≤ 𝔰
μ^((|B|−|J|)/2) 𝔰_g^(m)(p). Adding as there, with [[lem:tl5-hfpsi-count]] for ν′ = μ, gives μ^((|B|+4)/2) |𝔑′_B| ≤ 𝔰
(5/8) k₃^ψ 𝔰_g^(m)(p), and 𝔰(p) ≤ 𝔰₁^v gives (a).

(b) In the proof of [[lem:tl5-hfq-theta]], a_Φ = μ^(−(|B|+4)/2) and r_Φ = ν^(−(|B|+4)/2), and the factor Φ′ of largest
order of a monomial of 𝔑′_B is a low quantity with |Φ′(p)| ≤ t (a_(Φ′) 𝔈 + r_(Φ′) ℜ), a_(Φ′) = μ^(−(o+2)/2) and r_(Φ′) =
ν^(−(o+2)/2), o its order. By the orders of (a), a_(Φ′) ≤ μ^((|B|−|J|)/2) e μ^(b/2) a_Φ and r_(Φ′) ≤ ν^((|B|−|J|)/2) e_ν
ν^(b/2) r_Φ, with e_ν := ν^(1/2) for the monomials that are not exceptional and e_ν := 1 for the others, and for the
terms H^(αβ) D̂_αD̂_βΨ_J the same holds with b = 0 and e = e_ν = 1. Adding with [[lem:tl5-hfpsi-count]] for ν′ = μ and
for ν′ = ν gives 𝔫_Φ ≤ t (1 − 𝔰₁^v)⁻¹ 𝔰 (5/8) (k₃^ψ a_Φ 𝔈 + k₃^ψ(ν) r_Φ ℜ), and k₃^ψ ≤ k₃^ψ(ν), as below, and 𝔰 ≤ 𝔰₁^v
give (b).

For the consequences: in the bound of 𝔰_g^(m)(p), the largest of the four bounds of that proof, only that of the second
derivatives at low levels has nonlinear terms, so by (a) 𝔰_g^(m)(p) ≤ M + 𝔵^ψ 𝔰_g^(m)(p), M the largest of the linear
bounds, and 𝔰_g^(m)(p) ≤ M/(1 − 𝔵^ψ), where [[lem:tl5-hfy-abs]] and [[lem:tl5-hfz-abs]] give (1 − 𝔵^z)⁻¹; and by (b), t
≤ 1 + 𝔵^ψ_q t, so t ≤ (1 − 𝔵^ψ_q)⁻¹ in place of (1 − 𝔵^z)⁻¹. Finally 𝔠^ψ_n(ν′) = 𝔠^(H)_n(ν′) + ν′^(1/2) (𝔠^♮_n(ν′) −
𝔠^(H)_n(ν′)) is nondecreasing in ν′, each term being a sum of nonnegative parts that carry factors ν′^(b/2), by
[[lem:tl5-hfpsi-count]]; so k₃^ψ(·) is nondecreasing, which with μ ≤ ν gives 𝔵^ψ ≤ 𝔵^ψ_q, and k₃^ψ(ν) ≤ k₃^♮(ν), the
constant of the absorption at level four, gives 𝔵^ψ_q ≤ 𝔵^z. ∎

**Definition {#def:tl5-hfpsi-constants}** (The constants with index ψ.) Let N = 4 or N ≥ 6, let υ, 𝔲₀, 𝔲₁, the families
of forms, 𝔫, the setting and the constants with index j be as in [[def:tl5-hfj-constants]], and 𝔵^ψ as in
[[eq:tl5-hfpsi-x]]. For a family 𝔚 of n distinct words of one length b ≤ N − 3 let 𝔩_D^ψ(𝔚) and 𝔩_J^ψ(𝔚) be 𝔩_D(𝔚) and
𝔩_J(𝔚) of [[def:tl5-hfp-constants]] with 𝔵^ψ in place of 𝔵^z in the numerators of their nonlinear parts,

    𝔩_D^ψ(𝔚) := k₁^D (1 + (43n)^(1/2) 𝔵^ψ/(1 − 𝔵^z)),
    𝔩_J^ψ(𝔚) := μ^(1/2) (k₁^D 𝔷′ + (1 − 𝔰₁^v)⁻¹ 𝔯_♯) + (1 − 𝔰₁^v)⁻¹ 𝔞_𝔄(𝔚)
                + (43n)^(1/2) 𝔵^ψ (k₁^p − k₁^D + 2)/(1 − 𝔵^z),

and for a family 𝔙 as in [[lem:tl5-hfu-fam]] let 𝔩^ψ(𝔙) be 𝔩(𝔙) there with n^(1/2) 𝔵^ψ (k₁^(j,μ,p) + 2)/(1 − 𝔵^z) as its
last term. The constants with index ψ are the constants with index j formed with 𝔩_D^ψ(𝔚), 𝔩_J^ψ(𝔚) and 𝔩^ψ(𝔙) in place
of 𝔩_D(𝔚), 𝔩_J(𝔚) and 𝔩(𝔙), and with the factors of [[lem:tl5-hfpsi-point]]: for N = 4 with (1 − 𝔵^ψ_q)⁻¹ in place of (1
− 𝔵^z)⁻¹ in front of the maxima of the bounds at a point, those defining C_P^v, C_(P,ϱ)^v and C_(P,0)^v and those of
[[eq:tl5-hfq-small]], as (1 − 𝔵^ψ)⁻¹ ≤ (1 − 𝔵^ψ_q)⁻¹, and for N ≥ 6 with option (b) of [[def:tl5-hft-constants]] with (1
− 𝔵^ψ)⁻¹ in place of (1 − 𝔵^z)⁻¹ in front of the maxima defining C_(∞,μ)^(m), C_((∞,ϱ),μ)^(m) and C_((∞,0),μ)^(m),
C_P^♮, C_(P,ϱ)^♮ and C_(P,0)^♮ among them (with option (a) these are unchanged); the functions 𝔩_D^ψ, 𝔩_J^ψ and 𝔩^ψ
enter in all the forms in which 𝔩_D, 𝔩_J and 𝔩 enter: with k₁^(D,r) and k₁^r in place of k₁^D and k₁^p
([[lem:tl5-hfr-face]]), with 43^(1/2) 𝔨_Γ/K_rec(p) or 43^(1/2) 𝔨_Γ^υ/K_♯^υ(p) in place of (43n)^(1/2) and with the norms
of their maps in place of 𝔞_𝔄(𝔚) ([[lem:tl5-hfk-fam]], [[lem:tl5-hfn-fam]], [[lem:tl5-hfr-fam]], [[lem:tl5-hfa-c1]],
[[lem:tl5-hfj-face]]), and in every constant formed from these: the first-order constants C₁^j(𝔚), C₁^j, C₁^(Γ,j),
C₁^(υ,j)(ΓB) and C₁^(υ,j), for N = 4 the numbers [𝔩(𝔙_Γ)]_t and [𝔩(𝔙₂)]_t of 𝔛^u_(2,t) and 𝔜^l_(1,t)
([[def:tl5-hfu-constants]], [[def:tl5-hfe-constants]]), and through them, for N = 4, 𝔨_rec^j, C_P^v, 𝔎, 𝔎^D, S_F, S_M, 𝔯
and 𝔰_*, and, for N ≥ 6, the 𝔨_rec^j(B) and 𝔐_j^(m), C_(∞,μ)^(m), C_P^♮, 𝔎, 𝔎^D, S_F, 𝔯 and 𝔰_*. Let C₁^ψ(𝔚), C₁^ψ,
C₁^(Γ,ψ), C₁^(υ,ψ)(ΓB), C₁^(υ,ψ), 𝔨_rec^ψ, 𝔨_rec^ψ(B) and 𝔐_ψ^(m) be C₁^j(𝔚), C₁^j, C₁^(Γ,j), C₁^(υ,j)(ΓB), C₁^(υ,j),
𝔨_rec^j, 𝔨_rec^j(B) and 𝔐_j^(m) so formed, let S_F^ψ, S_M^ψ, ε_M^ψ, 𝔯^ψ and ε^ψ be S_F^j, S_M^j, ε_M^j, 𝔯^j and ε^j so
formed, and put

    η_ψ := 1 − max(ϑ₁, ϑ₂) − 𝔯^ψ,      A_ψ := η_ψ^(−1/2) δ_w + η_ψ⁻¹ (ε^ψ + ε_M^ψ),      B_ψ := η_ψ⁻¹ (S_F^ψ + S_M^ψ).

For a number 𝔜 ≥ 0 let 𝔰_*^ψ[𝔜] be 𝔰_*^j[𝔜] formed with the constants with index ψ, and, when 4A_ψ B_ψ < 1, put

    Y_ψ := 2A_ψ/(1 + (1 − 4A_ψ B_ψ)^(1/2)),      𝔰_*^ψ := 𝔰_*^ψ[Y_ψ].                          {#eq:tl5-hfpsi-constants}

**Theorem {#thm:tl5-hfpsi4}** (Level four, with the nonlinear terms of the recovery at the orders of their factors.) Let
N = 4. In the setting of [[thm:tl5-hfj4]], with route (𝔰), a continuous function υ > 0 on D̄, positive continuous
functions 𝔲₀ and 𝔲₁ on D̄, two families of forms along the curves for each face, a continuous function 𝔫 on D̄ with
values in [0, 1] and the constants with index ψ of [[def:tl5-hfpsi-constants]], suppose: (a) η₀ < 𝔰₁^v; (b) the rates (1
− ϑ₁) a_o, (1 − ϑ₂) a_i are admissible for (𝔅_N, E_o^N, E_i^N); (c) η_ψ > 0, the closing condition

    4 A_ψ B_ψ = 4 η_ψ^(−3/2) (δ_w + η_ψ^(−1/2) (ε^ψ + ε_M^ψ)) (S_F^ψ + S_M^ψ) < 1,              {#eq:tl5-hfpsi-closing4}

and 𝔰_*^ψ < 𝔰₁^v. Then there is a solution g of the reduced problem on D^κ with Y_σ(g) ≤ Y_ψ for every σ ∈ [1/2, v*],
and the other conclusions of [[thm:tl5-hf4]] hold with 𝔰_*^ψ in place of 𝔰_*. Each constant with index ψ is at most the
one with index j it replaces, η_ψ ≥ η_j, A_ψ ≤ A_j, B_ψ ≤ B_j, Y_ψ ≤ Y_j and 𝔰_*^ψ ≤ 𝔰_*^j, and with 𝔵^z in place of 𝔵^ψ
and of 𝔵^ψ_q the constants with index ψ are those with index j; so the hypotheses of [[thm:tl5-hfj4]] imply these.

*Proof.* The proof of [[thm:tl5-hfj4]] applies with the constants with index ψ, ε^ψ, 𝔯^ψ, η_ψ, A_ψ, B_ψ, Y_ψ, 𝔰_*^ψ[𝔜]
and [[eq:tl5-hfpsi-closing4]] in place of those with index j, with two changes.

*The second derivatives over a family of words.* In the proof of [[lem:tl5-hfp-words]], at a point q of the face and for
a pair (J, B), C := JB, the nonlinear terms are bounded by (1 − 𝔰₁^v)⁻¹ |𝔑′_C| ≤ 𝔵^z (2μ^(−(|C|+1)/2) 𝒥_g + 𝔐), where
𝔐 = μ^(−(|C|+1)/2) X + P_C is the bound of the step for the second derivatives of the words of length at most |C|, with
X := (k₁^D 𝒟_g + (k₁^p − k₁^D + 2𝔵^z) 𝒥_g)/(1 − 𝔵^z) and its part with ϱ P_C = w_C k₂^z ϱ(p)/(1 − 𝔵^z), w_C the weight
of [[lem:tl5-hfu-fam]]. For a word C′ with |C′| < |C| the step gives, by [[lem:tl5-hfp-abs]] (b) with j = N −
1, |D̂²Ψ_(C′)| ≤ μ^(−(|C′|+1)/2) X + w_(C′) k₂^z ϱ(p)/(1 − 𝔵^z), and w_(C′) = ω^((|C|−|C′|)/2) w_C. So
[[lem:tl5-hfpsi-nl]] applies with X and P := P_C and gives (1 − 𝔰₁^v)⁻¹ |𝔑′_C| ≤ 𝔵^ψ μ^(−(|C|+1)/2) (2𝒥_g + X) + 𝔵^z
P_C. As 𝔬_J ≤ μ^((|C|+1)/2) and 2(1 − 𝔵^z) + 2𝔵^z = 2, 𝔬_J times the nonlinear terms and the residual is then at most
𝔵^ψ (k₁^D 𝒟_g + (k₁^p − k₁^D + 2) 𝒥_g)/(1 − 𝔵^z) + 𝔬_J P_C, the bound of that proof with 𝔵^ψ in place of 𝔵^z in its
first term; the rest of that proof holds as written and gives [[eq:tl5-hfp-words]] with 𝔩_D^ψ(𝔚) and 𝔩_J^ψ(𝔚). In the
same way, in the proof of [[lem:tl5-hfu-fam]] the bound 𝔐_C there, with its part X := (k₁^(j,μ,p) + 2𝔵^z) 𝒥_g/(1 − 𝔵^z),
gives [[eq:tl5-hfu-fam]] with 𝔩^ψ(𝔙). The proofs of [[lem:tl5-hfk-fam]] and [[lem:tl5-hfn-fam]] take these bounds for
one pair, which do not depend on Z, and multiply them by 43^(1/2) 𝔨_Γ in place of (43n)^(1/2); that of
[[lem:tl5-hfr-face]] (b) forms them in the same way from the bounds of (a) there, with k₁^(D,r) and k₁^r in place of
k₁^D and k₁^p, which have the form of the hypothesis of [[lem:tl5-hfpsi-nl]] with X formed with k₁^(D,r) and k₁^r; and
[[lem:tl5-hfr-fam]], [[lem:tl5-hfa-c1]], [[lem:tl5-hfj-face]], the products with no factor at a point and the steps of
the theorems form their constants from these functions in the same way for all their values. So every bound into which
𝔩_D(𝔚), 𝔩_J(𝔚), 𝔩(𝔙) or one of their forms enters holds with its form with index ψ.

*The bounds at a point.* By [[lem:tl5-hfpsi-point]], the bounds at p of 𝔰_g^(m), 𝔰_P among them, and of 𝔰 that the proof
of [[thm:tl5-hfj4]] forms through [[lem:tl5-hft-small]] (b), [[lem:tl5-hfq-theta]], [[lem:tl5-hfv-rec]] and their later
forms hold with (1 − 𝔵^ψ_q)⁻¹ in place of (1 − 𝔵^z)⁻¹ in front of their maxima, as (1 − 𝔵^ψ)⁻¹ ≤ (1 − 𝔵^ψ_q)⁻¹; the
constants formed from these bounds, among them 𝔰_* and, through the bound of 𝔰_P, 𝔎, 𝔎^D and S_F, are formed in the same
way for all values of this factor. With these two changes the proof of [[thm:tl5-hfj4]] gives the conclusions.

For the last claims, 𝔵^ψ ≤ 𝔵^ψ_q ≤ 𝔵^z by [[lem:tl5-hfpsi-nl]] and [[lem:tl5-hfpsi-point]], so (1 − 𝔵^ψ_q)⁻¹ ≤ (1 −
𝔵^z)⁻¹; the numerators enter 𝔩_D^ψ, 𝔩_J^ψ and 𝔩^ψ, in all their forms, with the nonnegative coefficients (43n)^(1/2)
k₁^D/(1 − 𝔵^z), (43n)^(1/2) (k₁^p − k₁^D + 2)/(1 − 𝔵^z) and n^(1/2) (k₁^(j,μ,p) + 2)/(1 − 𝔵^z), or these with k₁^(D,r),
k₁^r and the other counts, as k₁^p ≥ k₁^D and k₁^r ≥ k₁^(D,r); so each of these functions with index ψ is at most its
form with index j, and equal to it with 𝔵^z in place of 𝔵^ψ and of 𝔵^ψ_q. Every constant with index j is nondecreasing
in these functions and in the factors in front of the maxima, through maxima, minima, sums, products, integrals and
suprema with nonnegative coefficients; so each constant with index ψ is at most the one it replaces, η_ψ ≥ η_j, A_ψ ≤
A_j and B_ψ ≤ B_j, and Y_ψ ≤ Y_j and 𝔰_*^ψ ≤ 𝔰_*^j follow as in the proof of [[thm:tl5-hfj4]]. ∎

**Theorem {#thm:tl5-hfpsi}** (The levels N ≥ 6, with the nonlinear terms of the recovery at the orders of their
factors.) Let N ≥ 6. In the setting of [[thm:tl5-hfj]], with either route of [[eq:tl5-hff-routes]], a continuous
function υ on D̄ with values in [1/7, 7], positive continuous functions 𝔲₀ and 𝔲₁ on D̄, two families of forms along the
curves for each face, a continuous function 𝔫 on D̄ with values in [0, 1] and the constants with index ψ of
[[def:tl5-hfpsi-constants]], suppose: (a) η₀ < 𝔰₁^v; (b) the rates (1 − ϑ₁) a_o, (1 − ϑ₂) a_i are admissible for (𝔅_N,
E_o^N, E_i^N); (c) η_ψ > 0, the closing condition

    4 A_ψ B_ψ = 4 η_ψ^(−3/2) (δ_w + η_ψ^(−1/2) ε^ψ) S_F^ψ < 1,                                   {#eq:tl5-hfpsi-closing}

and 𝔰_*^ψ < 𝔰₁^v. Then there is a solution g of the reduced problem on D^κ with Y_σ(g) ≤ Y_ψ for every σ ∈ [1/2, v*],
and the other conclusions of [[thm:tl5-hf]] hold with 𝔰_*^ψ in place of 𝔰_*. Each constant with index ψ is at most the
one with index j it replaces, η_ψ ≥ η_j, A_ψ ≤ A_j, B_ψ ≤ B_j, Y_ψ ≤ Y_j and 𝔰_*^ψ ≤ 𝔰_*^j, and with 𝔵^z in place of 𝔵^ψ
the constants with index ψ are those with index j; so the hypotheses of [[thm:tl5-hfj]] imply these.

*Proof.* The proof of [[thm:tl5-hfj]] with the chosen route applies with the constants with index ψ, ε^ψ, 𝔯^ψ, η_ψ, A_ψ,
B_ψ, Y_ψ, 𝔰_*^ψ[𝔜] and [[eq:tl5-hfpsi-closing]] in place of those with index j, S_M and ε_M being 0 at N ≥ 6, with the
two changes of the proof of [[thm:tl5-hfpsi4]]. First, in the proofs of [[lem:tl5-hfp-words]], of [[lem:tl5-hfn-fam]]
and of [[lem:tl5-hfr-face]] (b), at every level and for each option, [[lem:tl5-hfpsi-nl]] gives the bound of the
nonlinear terms for one pair with 𝔵^ψ in place of 𝔵^z in its first term, so that the bounds over a family hold with
𝔩_D^ψ(𝔚), 𝔩_J^ψ(𝔚) and their forms, and the bounds at a point and on the faces formed from them, through
[[lem:tl5-hfr-low]] and 𝔐_j^(m), are formed in the same way for all values of these functions. Second, with option (b),
by [[lem:tl5-hfpsi-point]] (a) the bounds at p of 𝔰_g^(m), 0 ≤ m ≤ N − 4, formed through [[lem:tl5-hft-small]] (b) and
[[lem:tl5-hfr-low]], hold with (1 − 𝔵^ψ)⁻¹ in place of (1 − 𝔵^z)⁻¹ in front of their maxima, and so does the bound 𝔰 ≤
μ^(−N/2) 𝔰_g^(N−4) of 𝔰; with option (a) they are as there. The last claims follow as in the proof of
[[thm:tl5-hfpsi4]]. ∎

**Remark {#rem:tl5-hfpsi-what}** (What changes.) In the proof of [[lem:tl5-hfs-linfty]], and in the forms of it that the
later lemmas use, the factor of a nonlinear monomial that is not bounded by 𝔰 is H, Ψ_(C′) or D̂Ψ_(C′) with |C′| ≤ |C|,
bounded by 2μ^(−(|C|+1)/2) 𝒥_g, or a second derivative, bounded through the words of length |C|; the weights of the
background letters and of the couplings, μ^(b/2) and μ^((|C|−|J|)/2), are kept in k₃^♮(μ) and k₃^♮(ν). The factor
carries at most the |J| − b letters that the background factors leave, and a second derivative that does not carry all
of them at most |J| − b − 1; a jet Ψ_(C′) or D̂Ψ_(C′) needs only μ^(−|C′|/2) 𝒥_g, and a second derivative only the bound
of its own word; so every factor except the exceptional second derivatives gains the factor μ^(1/2) against the bound
used, in addition to μ^(b/2) and μ^((|C|−|J|)/2). The exceptional ones occur only with b ≥ 1, through the factors ℒ^K
ĝ⁻¹ of H₁ and H₂ and the background blocks of ℒ^K g⁻¹, and 𝔠^(H)_n(μ) ≤ μ^(1/2) 𝔠^(H)_n; the couplings 𝔔_CJ keep their
weights and the terms H^(αβ) D̂_αD̂_βΨ_J their count 1. So k₃^ψ is k₃^♮(μ) with the parts of the monomials that are not
exceptional multiplied by μ^(1/2), and 𝔵^ψ is formed from it as 𝔵^z from k₃^♮(ω). The count (43n)^(1/2) of the pairs is
kept: the bound of one pair does not depend on the pair, and its Euclidean norm over the 43n pairs is (43n)^(1/2) times
it. In the bounds at a point the step on second derivatives at low levels has the same monomials, and a factor of order
o enters 𝔰_g^(m) with the weight μ^((o+2)/2) against μ^((|B|+4)/2), with o ≤ |J| − b + 1 except in the exceptional
monomials, where o = |J| − b + 2; so the absorption of 𝔰_g^(m) carries 𝔵^ψ, and at level four the argument with t, whose
parts with ϱ and η₀ have the weights of ν, carries 𝔵^ψ_q. With option (a) the bound of 𝔰 at a point is formed without
weights ([[lem:tl5-hft-small]] (a)), and the factors are kept, also in front of C_P^♮, C_(P,ϱ)^♮ and C_(P,0)^♮. The
denominators 1 − 𝔵^z, which come from the bound (k₁ + 2𝔵^z)/(1 − 𝔵^z) of the second derivatives of the words of length
at most |C|, that bound itself, the parts with ϱ, the thresholds 𝔰₀ and 𝔰₁^v, the weights, the forms and the rates are
unchanged. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of [[thm:tl5-hfpsi4]] and [[thm:tl5-hfpsi]] are
established in this paper for no background at 10 l5.

### Placement

This part, the comparison and the crosswalk rows below are instructions and notes for merging; they are not chapter text.
Old texts are quoted exactly from chapters/87-ten-l5.md at HEAD d07578ff, where sec:tl5-hfj is merged (Section 57.35,
the chapter 9,163 lines, md5 431c1a7b); proofs/P-GRD21.md (sec:tl5-hfchi) is not merged and is not used. Line numbers
serve only to find the place.

*1. Where the section goes.* The section above, from its heading (label sec:tl5-hfpsi) through the last line of
[[rem:tl5-hfpsi-what]], is inserted at the end of [[ch:ten-l5]], after the last line of [[rem:tl5-hfj-what]] (line 9164,
as changed by item 2), with one blank line before it, as a sibling "###" section. No number already printed changes.

*2. The last sentence of [[rem:tl5-hfj-what]] (lines 9162–9163).* Old:

the thresholds 𝔰₀ and 𝔰₁^v and the rates are unchanged. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of
[[thm:tl5-hfj4]] and [[thm:tl5-hfj]] are established in this paper for no background at 10 l5.

New (one line added, of 116 characters; the two old lines are unchanged):

the thresholds 𝔰₀ and 𝔰₁^v and the rates are unchanged. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of
[[thm:tl5-hfj4]] and [[thm:tl5-hfj]] are established in this paper for no background at 10 l5.
[[sec:tl5-hfpsi]] bounds the nonlinear terms at the orders of their factors ([[thm:tl5-hfpsi4]], [[thm:tl5-hfpsi]]).

*3. Nothing else changes.* No earlier text is edited: the sites listed in the Comparison keep their texts, and the new
constants are defined in lem:tl5-hfpsi-count, lem:tl5-hfpsi-nl, lem:tl5-hfpsi-point and def:tl5-hfpsi-constants by
reference to them. Merged at HEAD d07578ff the section is Section 57.36, with Lemmas 57.282–57.284, Definition 57.285,
Theorems 57.286 and 57.287, Remark 57.288 and the displays (57.201)–(57.206), and the chapter has 9,468 lines, the
section at 87:9166–9468. If P-GRD21 is merged first, its section comes before this one: the pointer line of item 2 then
goes after P-GRD21's pointer line and the section after the last line of rem:tl5-hfchi-what, and these numbers shift by
its count; nothing in either section refers to the other.

### Comparison and the factors for the evaluation

Not chapter text. thm:tl5-hfpsi4 acts at N = 4 on thm:tl5-hfj4 (route (𝔰)); thm:tl5-hfpsi acts at N ≥ 6 on thm:tl5-hfj
(either route of eq:tl5-hff-routes, either option of def:tl5-hft-constants). Both keep every choice of sec:tl5-hfj (υ,
𝔲₀, 𝔲₁, 𝔲_M, 𝔶, the two families of forms per face, 𝔫) and take no new one: the change is a sharper bound of a fixed
term, used in two places, with 𝔵^ψ ≤ 𝔵^ψ_q ≤ 𝔵^z always.

**Containment.** With the same choices, each new theorem contains the one it extends, and through it every earlier
theorem at its levels in the range where that one contains it. Exactly where:
- the last claims of thm:tl5-hfpsi4 and thm:tl5-hfpsi and the last paragraphs of their proofs;
- 𝔵^ψ ≤ 𝔵^z (lem:tl5-hfpsi-nl): 𝔠^(H)_n(μ) ≤ 𝔠^♮_n(μ) (lem:tl5-hfpsi-count), so 𝔠^ψ_n ≤ 𝔠^♮_n(μ), k₃^ψ ≤ k₃^♮(μ) ≤
  k₃^♮(ω), the constant of the absorption of the chosen set; 𝔵^ψ ≤ 𝔵^ψ_q ≤ 𝔵^z (lem:tl5-hfpsi-point), 𝔠^ψ_n(·) being
  nondecreasing and k₃^ψ(ν) ≤ k₃^♮(ν); so (1 − 𝔵^ψ)⁻¹ ≤ (1 − 𝔵^ψ_q)⁻¹ ≤ (1 − 𝔵^z)⁻¹;
- the numerators: 𝔵^ψ enters 𝔩_D^ψ(𝔚), 𝔩_J^ψ(𝔚) and 𝔩^ψ(𝔙), in all their forms, with the nonnegative coefficients
  (43n)^(1/2) k₁^D/(1 − 𝔵^z), (43n)^(1/2) (k₁^p − k₁^D + 2)/(1 − 𝔵^z) and n^(1/2) (k₁^(j,μ,p) + 2)/(1 − 𝔵^z) (or these
  with k₁^(D,r), k₁^r and the counts 43^(1/2)𝔨_Γ/K_rec(p), 43^(1/2)𝔨_Γ^υ/K_♯^υ(p)); so each is at most its form with
  index j, and equal to it with 𝔵^z in place of 𝔵^ψ, and the factors with 𝔵^z in place of 𝔵^ψ and 𝔵^ψ_q;
- every constant with index j is nondecreasing in these functions (lem:tl5-hfr-face (d), lem:tl5-hfk-fam, the proof of
  thm:tl5-hfj4); Y_ψ ≤ Y_j, the smaller root being nondecreasing in A and in B; 𝔰_*^ψ ≤ 𝔰_*^j.

The reduction is by inequality, with equality when 𝔵^z is taken for 𝔵^ψ, which lem:tl5-hfpsi-nl allows as an upper
bound; the present closing conditions stay valid beside the new ones, as no earlier theorem is changed, and the
hypotheses of thm:tl5-hfj4 (N = 4) and thm:tl5-hfj (N ≥ 6) imply those of thm:tl5-hfpsi4 and thm:tl5-hfpsi. Both levels
are kept, with the routes and the υ ranges of sec:tl5-hfj.

**The letter ψ.** Section letters taken are none, 4, g, s, t, q, v, w, x, y, z, p, u, d, e, c, f, k, n, r, a and j; χ is
reserved by P-GRD21 (unmerged); l, h and ♯ are constant indices; b, i, m and o, free as section letters, are not free as
indices (b the length of the words of a family, i and o the indices of e_i, e_o, 𝔣₂^(i,j), 𝔣₂^(o,j), m the order in
𝔐^(m)); and ♭ and ♮ are taken (𝔰_♭, 𝔠^♮_n). Of the Greek letters, ψ is the only lowercase one, apart from the reserved χ
and omicron, that does not occur after the heading of sec:tl5-hf (87:3596): in 87 it occurs only at 87:207–3427 (the
angle of the Chebyshev nodes, T_k(cos ψ); the warp functions ψ ∈ {A, B}, with h_ψ and M_ψ, of prop:tl5-components,
87:866–915; ψ₁, ψ₂ at 87:1274–1286; the flow ψ_u at 87:1687–1696; the one-form ψ := div h − (1/2) d tr h at
87:2044–2047; and ψ(t), ψ̂_t and the maps ψ_t of lem:tl5-dn-family, 87:3265–3427), before that heading and more than
5,700 lines before this section. No 𝔠^ψ, k₃^ψ, 𝔵^ψ, 𝔩_D^ψ, 𝔩_J^ψ, 𝔩^ψ, η_ψ, A_ψ, B_ψ, Y_ψ, S_F^ψ, 𝔯^ψ, ε^ψ or 𝔰_*^ψ
occurs, and no b̄^♮_g or 𝔠^(H) (checked by grep). The labels are ASCII (prefix tl5-hfpsi, as tl5-hfchi for χ).
Near-clashes a reader may flag: the solution field Ψ (upper case) everywhere, beside the index; ψ_t of the earlier
sections; P-GRD21's proof-local ψ_t (unmerged, inside its own proofs); and A_ψ, B_ψ beside M_ψ, h_ψ with ψ ∈ {A, B} at
87:866. The exceptional count is 𝔠^(H)_n, named after the terms H₁^(λσ) D̂_λD̂_σ h and H₂^(λσ) D̂_λD̂_σ h to which its
monomials belong; the existing counts are 𝔠_n, 𝔠^g, 𝔠^Q, 𝔠^(3), 𝔠^⋆, 𝔠^♮, 𝔠^(2♮), 𝔠^(3♮), 𝔠^ϱ, 𝔠^M, 𝔠^Mq and 𝔠^D_n,
𝔠^(D,7)_n of sec:tl5-hfd (87:7144, the products of two first derivatives), and no 𝔠^(H) occurs; b̄^♮_g is the part of
b^♮_g of the monomials with background blocks only.

**Both constraints.** Level four: 𝔩_D^ψ, 𝔩_J^ψ enter C₁^ψ(𝔚), C₁^ψ, C₁^(Γ,ψ), C₁^(υ,ψ) and through them 𝔨_rec^ψ, so
C_P^v, the entries of 𝔰_* and 𝔎, 𝔎^D, S_F (the closing); 𝔩^ψ(𝔙_Γ), 𝔩^ψ(𝔙₂) enter 𝔛^u_(2,t) and 𝔜^l_(1,t), so S_M and 𝔯_M
(ε_M^u holds neither). Levels N ≥ 6: the C₁^ψ(𝔚_b) and C₁^(υ,ψ)(ΓB) enter 𝔐_ψ^(m) and 𝔨_rec^ψ(B), so C_(∞,μ)^(m), C_P^♮
and 𝔰_*, and 𝔎, 𝔎^D and S_F. The factors of lem:tl5-hfpsi-point, (1 − 𝔵^ψ)⁻¹ with option (b) at N ≥ 6 and (1 − 𝔵^ψ_q)⁻¹
at N = 4, stand in front of every entry of the bounds at a point, C_P⁰ among them, so they enter 𝔰_* (its parts with A,
ϱ and η₀) and, through C_P^v and C_P^♮, 𝔎, 𝔎^D and S_F, and 𝔯. The parts with ϱ and η₀ of the recovery, the zeroth-order
constants themselves (C_S^(f,j), C_S^(h,j)) and the thresholds are unchanged.

1. Scoped first as mathematics (sites at HEAD d07578ff).
   - What 𝔑′_C is, monomial by monomial. For a pair (J, B), C := JB, |C| ≤ N − 1, 𝔑′_C = 𝔑_C + Σ_(K≠C) 𝔔_CK (𝔑_K +
     H^(αβ) D̂_αD̂_βΨ_K), |K| < |C| (lem:tl5-hfz-words (b), 87:6513–6514; def:tl5-hf-coupling, 87:4077–4090). In the
     second expansion (lem:tl5-hfg-quadratic, 87:5094–5118; counts of lem:tl5-hfs-quadratic (a), (b), 87:5502–5528) the
     monomials of 𝔑_I, n := |I|, are those of four groups, the letters of I distributed over the factors: (i) 2𝔮̂ = Σ_m
     c_m 𝒯_m(ĝ⁻¹, ĝ⁻¹, D̂h, D̂h), Σ|c_m| = 16, whose monomials with no letter on the background are 𝒯_m(ĝ⁻¹, ĝ⁻¹,
     D̂Ψ_(I_S), D̂Ψ_(I_(S^c))), S the positions of the letters on the first factor D̂h; their count is 16 · 5 · 2^n;
     (ii) H₁^(λσ) D̂_λD̂_σ h, with the monomials ĝ⁻¹Ψ_(I_S)ĝ⁻¹ D̂²Ψ_(I_(S^c)), S ≠ ∅ (2^n − 1); (iii) 2𝔠(H₁)h, Ψ ⊗ R̂ ⊗
     Ψ (5 · 2^n Λ^R_0); (iv) R₃, with the factor 𝔰_♭. Letters on the background factors come with ν′^(a/2) Λ_a
     (𝔠^♮_n(ν′), def:tl5-hfs-bounds, 87:5446–5470). At the level-six optimum of seed 1 D_A (μ = 10⁻⁵, 𝔰_♭ = 10⁻⁴;
     computed) the largest values over the points are 𝔠^♮_5(μ) = 3,925, its part with no letter on the background 3,309,
     and its part of group (i) 2,568 of 2,731 at the median; the exceptional part 𝔠^(H)_5(μ) = 0.28.
   - Where the uniform bound loses. The bound of one pair is that of the absorption: each monomial at most its
     background norm times 𝔰^(q−1) times its remaining factor Φ, and Φ bounded by 2μ^(−(|C|+1)/2) 𝒥_g (Φ = H, Ψ_(C′),
     D̂Ψ_(C′), |C′| ≤ |C|) or by R_C, the bound of the words of length |C| (Φ = D̂²Ψ_(C′), |C′| ≤ |C| − 1): 87:5569–5572
     (lem:tl5-hfs-linfty), 87:5882–5887 (lem:tl5-hft-small (b), which keeps μ^(b/2) and μ^((|C|−|J|)/2) in k₃^♮(μ)),
     87:6037–6041 (lem:tl5-hfq-theta), used at 87:6522 (lem:tl5-hfz-words (b)), 87:6751–6754 (lem:tl5-hfp-words),
     87:6952–6956 (lem:tl5-hfu-fam), 87:7928–7930 (lem:tl5-hfk-fam), 87:8089–8091 (lem:tl5-hfn-fam) and 87:8358–8360
     (lem:tl5-hfr-face (b)). But Φ carries at most the |C| − b letters that the background leaves, and
     μ^(|C′|/2)|Ψ_(C′)| and μ^(|C′|/2)|D̂Ψ_(C′)| are at most 𝒥_g; a second derivative D̂²Ψ_(C′) has |C′| ≤ |C| − b − 1
     unless C′ carries all those letters. So every monomial gains μ^(1/2) beyond μ^(b/2) μ^((|C|−|J|)/2), except the
     exceptional ones, which have b ≥ 1 and are a small, explicit part of the count (lem:tl5-hfpsi-count). This is
     lem:tl5-hfpsi-nl; P-GRD19's finding (notes/reports/P-GRD19.md §(c): the weights 𝔬_J alone give 43^(1/2) at 𝔶 at s =
     1) stands, as 𝔬_J² = μ^(|C|+1) there: the gain is in the factors, not in the weights.
   - The same loss in the bounds at a point. In the step on second derivatives at low levels each factor of largest
     order o ≤ |B| + 1 "enters 𝔰_g^(m) with a weight at least μ^((|B|+4)/2)" (lem:tl5-hfg-linfty, 87:5190–5192; the same
     count in lem:tl5-hft-small (b), 87:5888, and a_(Φ′) ≤ μ^(b/2) a_Φ in lem:tl5-hfq-theta, 87:6055), while its weight
     is μ^((o+2)/2) ≥ μ^((|B|+3)/2); with μ^(b/2) and μ^((|B|−|J|)/2) kept, as at 87:5888 and 87:6055, the bound used is
     o ≤ |J| − b + 1, except in the exceptional monomials, where o = |J| − b + 2. This is lem:tl5-hfpsi-point; it acts
     on the factor 1/(1 − 𝔵^z) that lem:tl5-hfy-abs and lem:tl5-hfz-abs put in front of every entry of 𝔰_*
     (87:6365–6366, 87:6484–6486).
   - The question of the brief: Σ_(J,B) 𝔬_J² |𝔑′_(JB)|² against 43n times the square of the uniform bound. Materially
     smaller, by the square of 𝔵^ψ/𝔵^z in its part with 𝒥_g and 𝒟_g: 𝔵^ψ/𝔵^z = k₃^ψ/k₃^♮(ω) is 0.0032 / 0.0058 / 0.0011
     / 0.0020 at the level-six optima (μ = 10⁻⁵, 3 × 10⁻⁵, 10⁻⁶, 3 × 10⁻⁶; computed), that is 2 %, 5 %, 5 % and 18 %
     above μ^(1/2), the rest being the exceptional monomials (0.4–14.5 of k₃^ψ = 12–96) and the couplings (below 0.07).
     The exact constant proved: k₃^ψ of eq:tl5-hfpsi-x in place of k₃^♮(ω) in the numerators (lem:tl5-hfpsi-nl,
     def:tl5-hfpsi-constants); it replaces 𝔵^z at 87:6659–6660, 87:6934 and their forms.
   - The count of the pairs sharing a subword. For fixed positions S the map (J, B) ↦ (C_S, C_(S^c)) is injective; a
     monomial of group (i) with the factor of C_S taken in ℓ² over the pairs and the other at 𝔰 counts each C_S 6^(s₁)
     7^(s₂) times, s₁ and s₂ the letters of S^c in J and in B, and once when S^c is empty; the factor of C_S gains
     μ^((|S^c|+1)/2) as well. The monomials of group (ii), a factor at the point times the second derivatives of a
     subword, count each subword C_(S^c) 6^(s₁) 7^(s₂) times, s₁ and s₂ now the letters of S in J and in B, at least 6
     times as S ≠ ∅, and their second derivative gains μ^(|S|/2) ≤ μ^(1/2) against the bound used. So the count is
     smaller than 43n for the monomials that carry most letters on one factor, but after lem:tl5-hfpsi-nl the whole
     nonlinear part is small: (43n)^(1/2) 𝔵^ψ/(1 − 𝔵^z) is at most 0.004 (n = 1) and 0.08 (n = 343) at seed 1 D_A, level
     six (computed, against 1 for the leading term k₁^D in 𝔩_D). The upper figure of what a count of the pairs could
     still give is the difference between the numerators × 0 and the first change's figure (§3; computed): at most
     +0.002 at level six and +0.001 at level four. Not drafted.
   - Secondary item (P-GRD21's candidate (d), the direction-resolved first-order step): not priced. A price needs the
     split of the leading term of the recovery between its columns 0, j and 1 at the points of the faces (the columns 0
     and j bounded with 𝔨₁, column 1 with |∂_γ|² 𝔨₂′; notes/reports/P-GRD21.md §1 (d)), which no record holds (G0v's
     records keep 𝔩_D, 𝔩_J and their share of the integrand, not the columns), and so a new program part rather than a
     scaling; left open.
2. What was proved (the chapter text above).
   - lem:tl5-hfpsi-count: the exceptional monomials and their part 𝔠^(H)_n(ν′) of the count, for every ν′, with the rest
     𝔠^♮_n(ν′) − 𝔠^(H)_n(ν′); 𝔠^(H)_n(ν′) ≤ ν′^(1/2) 𝔠^(H)_n.
   - lem:tl5-hfpsi-nl: the nonlinear terms of the recovery of one word at a point, at the orders of their factors, under
     a bound of the second derivatives of the shorter words of the form of every step in use; 𝔵^ψ ≤ 𝔵^z.
   - lem:tl5-hfpsi-point: the same orders in the bounds at a point, (a) the step on second derivatives at low levels
     with the weights of option (b), 𝔰_P at level four among them, and (b) the argument with t at level four; the
     factors (1 − 𝔵^ψ)⁻¹ and (1 − 𝔵^ψ_q)⁻¹ in front of the maxima of these bounds.
   - def:tl5-hfpsi-constants, thm:tl5-hfpsi4 (N = 4, route (𝔰)) and thm:tl5-hfpsi (N ≥ 6, either route and option; the
     second change with option (b) only).

3. What it gives (computed). Assumptions:
   - every supremum at one point: each constant is the program's supremum over its grid points, at one of them, and each
     gain is that of a run at the parameters named; with other choices the supremum, the leading entry or the optimum
     may move, so the gains are figures of these runs and not bounds of the theorems at other choices; the upper figures
     below are bounds for this section's changes at these parameters only;
   - the runs are mine: a copy of P-GRD21's program (scratchpad/p21n/levelY.py, which with its switches off is G0v's
     program and reproduces G0v's headline, notes/reports/P-GRD21.md §3), built into scratchpad/p22n/levelZ.py with two
     switches, nice 19, two at a time, on G0v's three-value μ grids and headline settings (one family per face for each
     order of step, L per face, the face density, 𝔫 by the rule w = ½, G0u's 𝔲₀ and 𝔲₁ rules, 𝔶 at s = 1); with both
     switches off it gives G0v's headline (computed: every key of the rule record equal, largest difference 0, at level
     six and level four, seed 1 D_A);
   - the first switch multiplies the numerators of the nonlinear parts of 𝔩_D, 𝔩_J (all the forms the program forms from
     them) and of 𝔩(𝔙₂) by R(μ), the largest over the grids of 𝔰_♭ and θ of sup k₃^ψ/sup k₃, k₃ the constant of the
     absorption of the run (k₃^♮(μ) at level six, k₃^♮(ν) at level four), 𝔠^(H) formed from the program's Λ_k as its 𝔠^♮
     is; as the program's x is at least 𝔵^z, x R(μ) ≥ 𝔵^ψ, and the denominators keep x;
   - the second multiplies x in the factor 1/(1 − x) in front of the entries of C_P, of 𝔰_* and of the parts with ϱ and
     η₀ of these bounds by R(μ) at level six and by R_q(μ), formed with k₃^ψ(ν) in place of k₃^ψ, at level four;
   - order: seed 1 D_A / seed 2 D_A / seed 1 D* / seed 2 D*; gains on G0v's headline (§G0v.0): level six −28.006 /
     −25.762 / −36.850 / −32.345, level four −20.963 / −19.744 / −28.164 / −25.009.

   - The ratio R(μ) at the optimum μ of each case (computed): level six 0.0032 / 0.0058 / 0.0011 / 0.0020 at μ = 10⁻⁵ /
     3 × 10⁻⁵ / 10⁻⁶ / 3 × 10⁻⁶ (μ^(1/2) = 0.0032 / 0.0055 / 0.0010 / 0.0017); level four 0.0033 / 0.0062 / 0.0011 /
     0.0023, and R_q(μ), formed with the largest θ-weight of the grid, 0.058 / 0.077 / 0.034 / 0.044. The count 𝔠^♮_5(μ)
     is led by group (i), the products of two first derivatives, at all four (§1).
   - Through the theorems, both changes (computed), against G0v's headline at the same grids:
     - level six: −27.694 / −25.491 / −36.473 / −31.904, gains +0.312 / +0.271 / +0.376 / +0.441; of these the first
       change alone (the 𝔩) gives +0.231 / +0.191 / +0.331 / +0.376 and the factors of the bounds at a point the rest,
       +0.081 / +0.080 / +0.045 / +0.065. The optimum (μ, the pair, x, 𝔰₁^v) is G0v's in all four. 𝔰_* binds, the
       closing 3.98 / 3.26 / 5.97 / 5.37 away; in D_A C_P⁰ now leads 𝔰_*'s θ-weighted supremum, by 0.173 / 0.199 over
       the entry 𝔐^(2) (C₁ 0.239 / 0.250 below), and in D* the entry still leads C_P⁰, by 0.027 / 0.010 (C₁ 0.267 /
       0.329 below).
     - level four: −20.897 / −19.597 / −27.812 / −24.632, gains +0.066 / +0.148 / +0.351 / +0.376; the first change
       alone +0.037 / +0.112 / +0.288 / +0.314. In D_A C_P⁰ leads 𝔰_*'s θ-weighted supremum after the first change, by
       0.210 / 0.240 over 𝔨_rec, and the factors then lift every entry; the closing is 0.21 / 0.02 away. The optimum
       moves from G0v's at seed 1 D_A (θ = 3/4, x 0.07, the split 0.99; with the first change alone too) and at seed 2
       D_A (x 0.12, θ = 3/4, the split 0.99; the pair 0.0019 / 0.01 is G0v's). In D* 𝔨_rec leads 𝔰_*'s supremum, by
       0.005 / 0.001 over C_P⁰, the closing 0.60 / 0.48 away; the optimum moves at seed 1 D* (x 0.17, θ = 3/4, the pair
       0.0044 / 0.1, 𝔰_♭ = 10⁻⁴, the split 0.99), and at seed 2 D* to the end of its μ grid (3 × 10⁻⁶, G0u's μ; G0v's is
       10⁻⁵, inside the same grid), with 𝔰_♭ = 0.01, θ = 7/8 and the split 0.95; on a μ grid widened to 10⁻⁶ the first
       change gives the same target at the interior point 3 × 10⁻⁶ (−24.695; computed).
   - Upper figures at these parameters. For the first change, no 𝔵^ψ ≥ 0 does better than the numerators × 0 (computed,
     the first switch at R = 0): +0.231 / +0.191 / +0.331 / +0.378 at level six and +0.037 / +0.112 / +0.289 / +0.315 at
     level four, so the first change reaches it to 0.002 and 0.001. P-GRD21's prices of the parts of 𝔩_D and 𝔩_J × 0
     (record, notes/reports/P-GRD21.md §1 (b)) are +0.231 / +0.191 / +0.331 / +0.378 at level six and +0.037 / +0.088 /
     +0.289 / +0.315 at level four; the first change here also takes the nonlinear part of 𝔩(𝔙₂) at level four, which
     that price kept, hence more than it at level four seed 2 D_A. For the second change at the optimum of the first, no
     factor is below 1, so at most −log₁₀(1 − 𝔵^z) = 0.074 / 0.074 / 0.043 / 0.062 at level six and 0.031 / 0.021 /
     0.050 / 0.063 at level four where 𝔰_* sets the target (deduced, with 𝔵^z = 0.156 / 0.156 / 0.095 / 0.133 and 0.068
     / 0.047 / 0.109 / 0.135 there). Computed against these: +0.081 / +0.080 / +0.045 / +0.065 at level six, the program
     rounding x up to its grid (0.17 / 0.17 / 0.10 / 0.14), which adds up to 0.007; and +0.029 / +0.036 / +0.063 /
     +0.062 at level four, where at seed 2 D_A and seed 1 D* the optimum moves to a larger 𝔵^z (0.101 and 0.156), which
     the smaller factor makes cheaper, so that the figure at a fixed optimum is not a bound for a re-optimised one.
   - With the zeroth-order forms of sec:tl5-hfj as well (L₀ = 0.3 on every face, a choice that thm:tl5-hfj already
     allows and that G0v §G0v.1 found worth 0.000 / +0.001 on its headline at level four, and 0.000 / 0.000 at level
     six, where it ran L₀ = 0.1 only (its records); computed, level six, D_A): both changes +0.462 / +0.450 (−27.544 /
     −25.312), the first change with them +0.381 / +0.369; C_P⁰ then leads the entry by only 0.025 / 0.021, the closing
     3.90 / 3.11 away.

4. Found on the way, not drafted (what would be needed).
   - The recovery's own absorption. The bound of the second derivatives of one word, (k₁^D 𝒟_g + (k₁ − k₁^D + 2𝔵^z)
     𝒥_g)/(1 − 𝔵^z) (eq:tl5-hfs-m2, eq:tl5-hfq-m2 and the bounds of M_g^(j) in their forms with index p, lem:tl5-hfp-abs
     (b), 87:6688–6690), has the same nonlinear terms, and an induction over |C| with lem:tl5-hfpsi-nl would give it
     with 𝔵^ψ in its part with 𝒥_g and 𝒟_g, its part with ϱ keeping 𝔵^z. It enters 𝔨_A, λ_t^μ and λ_t^(μ,2) and the
     denominators 1 − 𝔵^z of the 𝔩, so the change would have to be followed through every site that lem:tl5-hfy-abs
     lists (87:6361–6366) and their later forms; not attempted. Priced (computed, a scaling, not a bound: 𝔵^ψ for 𝔵^z in
     𝔨_A, λ_t^μ and λ_t^(μ,2) on top of both changes): +0.000 at level six seed 1 D_A and at level four seed 2 D_A,
     where 𝔰_* binds, the closing 3.98 and 0.02 away.
   - The thresholds. 𝔰₁^v ≤ 𝔰₀/2 with 𝔰₀ := min(𝔰_♭, 1/(2 sup k₃)), so 𝔵 ≤ 1/4 (87:6357), and at the level-six optima in
     D_A 𝔰₁^v is 𝔰₀/2 (3.98 × 10⁻⁵ and 1.73 × 10⁻⁵; 𝔵^z = 0.156 at the cap 5/32 (1 − 𝔰₁^v)⁻¹; computed), the cap 𝔰_θ of
     the chosen pair (ϑ₁, ϑ₂) being 5.9 × 10⁻⁵ at seed 1; in D* the cap 𝔰_θ binds. As 𝔰_* < 𝔰₁^v binds at level six with
     the closing 3–6 decades away, the target there moves with log₁₀ 𝔰₁^v. What would be needed: every absorption that
     the thresholds serve (the recovery, its parts with ϱ, the bounds at a point, the steps of lem:tl5-hfs-linfty,
     lem:tl5-hft-small and lem:tl5-hfq-theta) at the orders of its factors, the parts with ϱ and η₀ included, which
     carry ω-weights with option (b) and at level four and gain ω^(1/2) there too, and with option (a) count only the
     monomials with a second-derivative factor; then a threshold formed with these counts. Its next caps are 𝔰_♭/2 (5.0
     × 10⁻⁵ at the optimum's 𝔰_♭ = 10⁻⁴), 𝔰_θ and c_* κ_m/2 = 1.9 × 10⁻³ (computed), the pair (ϑ₁, ϑ₂) costing η and the
     rates and 𝔰_♭ the counts; deduced, at seed 1 D_A at the pair of the optimum, at most log₁₀(5.0/3.98) = +0.10 at
     that 𝔰_♭, and log₁₀(5.9/3.98) = +0.17 with 𝔰_♭ ≥ 1.18 × 10⁻⁴, above the level-six grid of 𝔰_♭ (10⁻⁴, 10⁻⁶, 10⁻⁸).
     Not priced (the program ties x to 𝔰₁^v k₃ and caps it at 1/4).
   - The count of the pairs and the direction-resolved step: §1 above.

### Crosswalk rows

    sec:tl5-hfpsi	paper/reader/proofs/P-GRD22.md@PENDING:1	P-GRD22, section	new; at the end of ch:ten-l5, after rem:tl5-hfj-what; the nonlinear terms N'_C of the recovery bounded at the orders of their factors: every factor that is not a second derivative carrying all the letters left by the background gains mu^(1/2) against mu^(-(|C|+1)/2); x^psi <= x^z in the numerators of the nonlinear parts of l_D(W), l_J(W) (all forms) and l(V); the same orders in the bounds at a point: (1 - x^psi)^-1 (option b, N >= 6) and (1 - x^psi_q)^-1 (N = 4) in front of their maxima
    lem:tl5-hfpsi-count	paper/reader/proofs/P-GRD22.md@PENDING:29	P-GRD22, Lemma	the exceptional monomials (a factor D^2 Psi_K, |K| = n - b) are monomials of H_1 D^2 h and H_2 D^2 h with b >= 1 and the other factors letterless; their part of c^nat_n(nu') is c^(H)_n(nu'), the others' c^nat_n(nu') - c^(H)_n(nu'); c^(H)_n(nu') <= nu'^(1/2) c^(H)_n
    eq:tl5-hfpsi-count	paper/reader/proofs/P-GRD22.md@PENDING:36	P-GRD22, display	bbar^nat_g(k) = sum_a k!/a! g_1^(r+1) prod Lambda_(a_i); c^(H)_n = S^3_n lam lam - 1 + s_flat (S^4_n bbar_g lam lam - g_0)
    lem:tl5-hfpsi-nl	paper/reader/proofs/P-GRD22.md@PENDING:78	P-GRD22, Lemma	if |D^2 Psi_C'| <= mu^(-(|C'|+1)/2) X + omega^((|C|-|C'|)/2) P for |C'| < |C| (omega = 1, mu, nu by the step), then (1 - s_1^v)^-1 |N'_C| <= x^psi mu^(-(|C|+1)/2)(2 J_g + X) + x^z P; x^psi <= x^z
    eq:tl5-hfpsi-x	paper/reader/proofs/P-GRD22.md@PENDING:84	P-GRD22, display	c^psi_n = mu^(1/2) c^nat_n(mu) + (1 - mu^(1/2)) c^(H)_n(mu); k_3^psi = (8/5) max(c^psi + sum mu^((|C|-|J|)/2) |Q_CJ| (c^psi + 1)); x^psi = s_1^v sup (5/8)(1 - s_1^v)^-1 k_3^psi
    eq:tl5-hfpsi-nl	paper/reader/proofs/P-GRD22.md@PENDING:96	P-GRD22, display	new
    lem:tl5-hfpsi-point	paper/reader/proofs/P-GRD22.md@PENDING:127	P-GRD22, Lemma	the bounds at a point: in the step on second derivatives at low levels the nonlinear terms are at most x^psi s_g^(m)(p) (option b, and s_P at level four), and in the argument with t of lem:tl5-hfq-theta at most t x^psi_q (a E + r R); the factors (1 - x^z)^-1 in front of the maxima become (1 - x^psi)^-1 and (1 - x^psi_q)^-1; x^psi <= x^psi_q <= x^z
    def:tl5-hfpsi-constants	paper/reader/proofs/P-GRD22.md@PENDING:174	P-GRD22, Definition	constants with index psi: those with index j formed with l_D^psi(W), l_J^psi(W) (x^psi in the numerators of the nonlinear parts, the denominators 1 - x^z kept) and l^psi(V), in all their forms (k_1^(D,r), k_1^r; 43^(1/2) k_Gamma/K_rec, 43^(1/2) k_Gamma^u/K_#^u; the norms of their maps); the factors (1 - x^psi_q)^-1 at N = 4 and (1 - x^psi)^-1 at N >= 6 with option (b) in front of the maxima of the bounds at a point; eta_psi, A_psi, B_psi, Y_psi, s_*^psi
    eq:tl5-hfpsi-constants	paper/reader/proofs/P-GRD22.md@PENDING:205	P-GRD22, display	new
    thm:tl5-hfpsi4	paper/reader/proofs/P-GRD22.md@PENDING:207	P-GRD22, Theorem	N = 4: thm:tl5-hfj4 (route s) with the constants with index psi; Y_sigma <= Y_psi; each constant at most its index-j counterpart, equal with x^z in place of x^psi; the hypotheses of thm:tl5-hfj4 imply these
    eq:tl5-hfpsi-closing4	paper/reader/proofs/P-GRD22.md@PENDING:213	P-GRD22, display	closing condition at N = 4: 4 eta_psi^(-3/2)(delta_w + eta_psi^(-1/2)(eps^psi + eps_M^psi))(S_F^psi + S_M^psi) < 1
    thm:tl5-hfpsi	paper/reader/proofs/P-GRD22.md@PENDING:257	P-GRD22, Theorem	N >= 6: thm:tl5-hfj (either route, either option; the factors with option b) with the constants with index psi; Y_sigma <= Y_psi; each constant at most its index-j counterpart; the hypotheses of thm:tl5-hfj imply these
    eq:tl5-hfpsi-closing	paper/reader/proofs/P-GRD22.md@PENDING:264	P-GRD22, display	closing condition at N >= 6: 4 eta_psi^(-3/2)(delta_w + eta_psi^(-1/2) eps^psi) S_F^psi < 1
    rem:tl5-hfpsi-what	paper/reader/proofs/P-GRD22.md@PENDING:283	P-GRD22, Remark	what changes
