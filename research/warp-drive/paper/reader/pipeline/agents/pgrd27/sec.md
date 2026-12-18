### The products of level four by kinds, and the couplings of one level in the Euclidean norm {#sec:tl5-hfaleph}

This section sharpens, at level four, the bound of the products over the words of one length, by the kinds of the two
factors chosen in each monomial, and, at level four and at the levels N ≥ 6, the part of the level of C of the couplings
in the recovery of a word C. In [[lem:tl5-hfs-products]] and [[lem:tl5-hfd-words]] every monomial other than those of
type D is bounded with 𝔓 = max(𝔨_A 𝔰_P⁰, 𝔨_B 𝔰_P), and those of type D with 𝔰_P. At level four 𝔰_P = 𝔰_g^(0) carries
μ² |D̂²h|, whose bound at a point is the only one with nonlinear terms, so the only one with a factor of absorption, and
the only one with the recovery entry 𝔨_rec ([[lem:tl5-hfv-rec]], [[lem:tl5-hfpsi-point]]). The chosen factor Φ₁ is a
second derivative only in the monomials Ψ_(I₂) D̂²h of the first sum of 𝔠^(2♮)_n with |I₂| ≥ N − 1; every other monomial
needs only the quantities of orders zero and one, which their linear bounds bound with C_P⁰ and C₁ and no factor. The
count is split as well, by the kinds of the two factors: two values, Φ₂ a first derivative with the factor 1, and Φ₂ a
value Ψ_C with the factor 𝔷, where [[lem:tl5-hfs-products]] gives each the larger 𝔓 ([[lem:tl5-hfaleph-kinds]]). In the
recovery of a word C the couplings of the level of C are terms of one commutator acting on the first derivatives of the
words of that length, and the proofs bound these jets through 𝒥_g and L_g, Euclidean norms over the words; so their part
is the norm of one map on the Euclidean family, at most |C| times a norm ℳ^ℵ formed in l² over Γ, where the proofs take
the sum of the norms of its blocks, and in the families of [[lem:tl5-hfz-words]], [[lem:tl5-hfp-words]] and
[[lem:tl5-hfu-fam]] that part needs no factor of Schur's test ([[lem:tl5-hfaleph-level]]). The changes enter 𝔎^D at
level four and the numbers k₁ at both levels, and through them every constant formed from these
([[def:tl5-hfaleph-constants]], [[thm:tl5-hfaleph4]], [[thm:tl5-hfaleph]]). The closing conditions are
[[eq:tl5-hfaleph-closing4]] and [[eq:tl5-hfaleph-closing]]; every new constant is at most the one of
[[sec:tl5-hflambda]] it replaces, for every choice of options, and the earlier closing conditions remain valid. The
notation is that of [[sec:tl5-hflambda]].

**Lemma {#lem:tl5-hfaleph-kinds}** (The products of level four by the kinds of their factors.) Let N = 4, let the
setting be that of [[lem:tl5-hfd-words]], with the notation of [[def:tl5-hfs-bounds]], [[lem:tl5-hfs-products]] and
[[lem:tl5-hfd-words]], and put

    𝔰_P′ := max(μ |H|, μ^((|B|+2)/2) |Ψ_B| (|B| ≤ N − 2), μ^((|B|+3)/2) |D̂Ψ_B| (|B| ≤ N − 3)),
    𝔓′ := max(𝔨_A 𝔰_P⁰, 𝔨_B 𝔰_P′),

so that 𝔰_P⁰ ≤ 𝔰_P′ ≤ 𝔰_P = max(𝔰_P′, μ² |D̂²h|) and 𝔓′ ≤ 𝔓. For integers a, b ≥ 0 let β₁^≤(a, b) and β₁^>(a, b) be the
sums 2 Σ_j C(b, j) Λ_j over the j with 1 ≤ j ≤ b and b − j ≤ a + 1, and over those with 1 ≤ j ≤ b and b − j > a + 1, so
that β₁^♮(b) = 1 + β₁^≤(a, b) + β₁^>(a, b). For 0 ≤ n ≤ N let 𝔠^(β)_n be the part of the first sum of 𝔠^(2♮)_n in
[[eq:tl5-hfs-cn]] over the k with k₂ ≥ N − 1 and k₄ = 0, so that 𝔠^(β)_n = 0 for n ≤ 2, 𝔠^(β)₃ = 1 and 𝔠^(β)₄ = 1 +
8λ^♮₁, and put

    𝔠^(o)_n := Σ⁴_n λ^♮_(k₁) λ^♮_(k₃) β₂^♮(k₄) − 1 − 𝔠^(β)_n + 𝔰_♭ 𝔠^(3♮)_n,
    𝔠^(v)_n := 5 Σ⁵_n λ^♮_(k₁) λ^♮_(k₃) Λ^R_(k₄) + 16 Σ⁴_n λ̂^♮_(k₁) λ̂^♮_(k₂) (β₁^♮(k₃) − 1)(β₁^♮(k₄) − 1),
    𝔠^(δ)_n := 16 Σ⁴_n λ̂^♮_(k₁) λ̂^♮_(k₂) (β₁^≤(k₃, k₄) + β₁^≤(k₄, k₃)),
    𝔠^(𝔷)_n := 16 Σ⁴_n λ̂^♮_(k₁) λ̂^♮_(k₂) (β₁^>(k₃, k₄) + β₁^>(k₄, k₃)).                              {#eq:tl5-hfaleph-counts}

For ν′ ∈ (0, 1] let these numbers be formed with ν′ as 𝔠^♮_n(ν′) is, so that 𝔠^(β)₄(ν′) = 1 + 8ν′^(1/2) λ^♮₁, and put

    𝔓^ℵ_n(ν′) := 𝔠^(β)_n(ν′) 𝔓 + 𝔠^(o)_n(ν′) 𝔓′ + 𝔠^(v)_n(ν′) 𝔨_B 𝔰_P⁰ + 𝔠^(δ)_n(ν′) 𝔰_P⁰ + 𝔠^(𝔷)_n(ν′) 𝔨_B 𝔰_P′.

Then:

(a) In the proof of [[lem:tl5-hfs-products]] a factor Φ₁ that is not a second derivative is a quantity of 𝔰_P′, and Φ₁
is a second derivative only in the monomials of the first sum of 𝔠^(2♮)_n with k₂ ≥ N − 1 and k₄ = 0, which have q = 2,
Φ₂ = Ψ_(I₂) and Φ₁ = D̂²h. In the proof of [[lem:tl5-hfd-words]] the factor Φ₁ = D̂Ψ_(I_P) of a monomial of type D is a
quantity of 𝔰_P′, so |Φ₁| ≤ μ^(−(k_P+3)/2) 𝔰_P′.

(b) The numbers of [[eq:tl5-hfaleph-counts]] and 𝔠^(β)_n(ν′) are nonnegative, and 𝔠^(β)_n(ν′) + 𝔠^(o)_n(ν′) +
𝔠^(v)_n(ν′) + 𝔠^(δ)_n(ν′) + 𝔠^(𝔷)_n(ν′) = 𝔠^♮_n(ν′) − 𝔠^D_n(ν′).

(c) At every point of Q(a, b), with 𝔡_n and 𝔡′_(j′) as in [[lem:tl5-hfd-words]] and the sums over the words of the
lengths shown,

    (Σ_(|I|=n) μ^n |𝔑^L_I|²)^(1/2) ≤ μ^(−3/2) (𝔠^(D,7)_n(μ) 𝔰_P′ + 7^(n/2) 𝔓^ℵ_n(μ)) 𝒥_g + 7^(n/2) 𝔡_n,
    (Σ_(|J|=j′) μ^n |ℒ^J N(h)|²)^(1/2) ≤ μ^((n−j′−3)/2) (𝔠^(D,7)_(j′)(μ) 𝔰_P′
        + 7^(j′/2) (𝔓^ℵ_(j′)(μ) + 𝔓′)) 𝒥_g + 7^(j′/2) 𝔡′_(j′)      (j′ < n).                         {#eq:tl5-hfaleph-words}

(d) 𝔓^ℵ_n(ν′) ≤ 𝔠^(β)_n(ν′) 𝔓 + (𝔠^♮_n(ν′) − 𝔠^D_n(ν′) − 𝔠^(β)_n(ν′)) 𝔓′ ≤ (𝔠^♮_n(ν′) − 𝔠^D_n(ν′)) 𝔓; so the right sides
of [[eq:tl5-hfaleph-words]] are at most those of [[eq:tl5-hfd-words]].

*Proof.* (a) In the second expansion of the proof of [[lem:tl5-hfg-quadratic]] the first sum of 𝔠^(2♮)_n runs over the
factors ĝ⁻¹, h, ĝ⁻¹ and D̂²h of H₁^(λσ) D̂_λD̂_σh, carrying k₁, …, k₄ letters, the second over the factors ĝ⁻¹, h, ĝ⁻¹, R̂
and h of the terms of 2𝔠(H₁)h, and the third over ĝ⁻¹, ĝ⁻¹, D̂h and D̂h of 2𝔮̂; these terms have q = 2, and those of
R₃, counted by 𝔠^(3♮)_n, have q ≥ 3 ([[lem:tl5-hfs-quadratic]] (b)). By the proof of [[lem:tl5-hfg-products]], Φ₁ =
D̂²Ψ_B only if q = 2, Φ₂ = Ψ_C with |C| ≥ N − 1 and |B| ≤ m_P = 0. A monomial with q = 2 and a second derivative comes
from the first sum, as the expansions of ℒ^K D̂h and of ℒ^K h carry none, and its factors are ℒ^(I₂)h = Ψ_(I₂) and a
term of ℒ^(I₄)D̂²h, whose only second derivative is the term D̂²Ψ_(I₄), the term 1 of β₂^♮(k₄)
([[lem:tl5-hfs-quadratic]] (a)); so C = I₂, k₂ = |C| ≥ N − 1 and k₄ = |B| = 0. Otherwise Φ₁ is low and not a second
derivative, so it is H, h, Ψ_B with |B| ≤ N − 2 or D̂Ψ_B with |B| ≤ N − 3, a quantity of 𝔰_P′ with the weight
μ^(ℓ_P(Φ₁)/2). In the proof of [[lem:tl5-hfd-words]], Φ₁ = D̂Ψ_(I_P) is low, so it is a quantity of 𝔰_P′ with the weight
μ^((k_P+3)/2).

(b) The third sum of 𝔠^(2♮)_n less 𝔠^D_n is 16 Σ⁴_n λ̂^♮_(k₁) λ̂^♮_(k₂) (β₁^♮(k₃) β₁^♮(k₄) − 1), and β₁^♮(k₃) β₁^♮(k₄) − 1
= (β₁^♮(k₃) − 1)(β₁^♮(k₄) − 1) + (β₁^♮(k₃) − 1) + (β₁^♮(k₄) − 1), with β₁^♮(k₃) − 1 = β₁^≤(k₄, k₃) + β₁^>(k₄, k₃) and
β₁^♮(k₄) − 1 = β₁^≤(k₃, k₄) + β₁^>(k₃, k₄). With the first sum less 1, split into 𝔠^(β)_n and the rest, the second sum
and 𝔰_♭ 𝔠^(3♮)_n this gives the identity; the forms with ν′ replace each Λ_a and Λ^R_a by ν′^(a/2) Λ_a and ν′^(a/2) Λ^R_a
on both sides. Each β₁^≤, β₁^> and β₁^♮ − 1 is nonnegative. The first sum less 1 and 𝔠^(β)_n is at least its term with k
= (0, 0, 0, n), which is not one of 𝔠^(β)_n, less 1, that is β₂^♮(n) − 1 ≥ 0, and 𝔠^(3♮)_n ≥ 0 likewise, its term with k
= (0, …, 0, n) being 𝔤₀ β₂^♮(n) ≥ 𝔤₀.

(c) Follow the proof of [[lem:tl5-hfd-words]]. The monomials of type D are bounded as there, with 𝔰_P′ in place of 𝔰_P
by (a); this gives μ^(−3/2) 𝔠^(D,7)_n(μ) 𝔰_P′ 𝒥_g. Each other monomial of 𝔑^L_I is bounded word by word as in the proof
of [[lem:tl5-hfs-products]]: μ^(n/2) times it is at most ν 𝔰^(q−2) (μ^(−3/2) μ^(b/2) f₂ f₁ 𝒥_g + μ^(n/2) 2k₂ 𝔰 ϱ(p)),
where |Φ₂| ≤ f₂ μ^(−ℓ_E(Φ₂)/2) 𝒥_g, plus 2k₂ ϱ(p) if Φ₂ is a second derivative, and |Φ₁| ≤ f₁ μ^(−ℓ_P(Φ₁)/2). By
the proof of (∗) of [[lem:tl5-hfg-products]] and by [[eq:tl5-hfs-m2]], as in the proof of [[lem:tl5-hfs-products]], f₂
may be 𝔨_A for a second derivative, 𝔷 for Ψ_C with |C| ≥ 1, 1 for h and for D̂Ψ_C, and 𝔨_B for H, with 1 ≤ 𝔨_B and 𝔷 ≤
𝔨_B; f₁ may be 𝔰_P⁰ for H, h and Ψ_B, 𝔰_P′ for D̂Ψ_B, and 𝔰_P for a second derivative. So f₂ f₁ is at most 𝔓 for the monomials of
𝔠^(β)_n, where Φ₂ = Ψ_(I₂) and Φ₁ = D̂²h; at most 𝔓′ for the other monomials of the first sum and for those of R₃,
where Φ₁ is not a second derivative by (a), and, if Φ₂ is one, Φ₁ carries no derivative D̂, as the solution factors
carry at most two, and is a quantity of 𝔰_P⁰; at most 𝔨_B 𝔰_P⁰ for those of the second sum and for those of the third
whose two solution factors are values, h or Ψ_C, the terms of (β₁^♮(k₃) − 1)(β₁^♮(k₄) − 1); and, for those of the third
with one factor D̂Ψ_K, the term 1 of β₁^♮(|K|), and the other a term Ψ_C of the expansion of ℒ^(K′) D̂h with |C| = |K′| −
j, j the letters on its coefficient ([[lem:tl5-hfs-quadratic]] (a)), at most 𝔰_P⁰ if |C| ≤ |K| + 1, with Φ₂ = D̂Ψ_K and
Φ₁ = Ψ_C, and at most 𝔨_B 𝔰_P′ if |C| > |K| + 1, with Φ₂ = Ψ_C and Φ₁ = D̂Ψ_K. These choices are those of the proof of
[[lem:tl5-hfg-products]]: a monomial of 𝔑^L_I has at most one high factor, so if one of D̂Ψ_K and Ψ_C is high it is the
one of larger order, D̂Ψ_K when the orders are equal. The sum of ν μ^(b/2) 𝔰^(q−2) over the monomials of each kind is at
most the part of 𝔠^♮_n(μ) that counts them, as in [[lem:tl5-hfs-quadratic]] (b): 𝔠^(β)_n(μ), 𝔠^(o)_n(μ), 𝔠^(v)_n(μ),
𝔠^(δ)_n(μ) and 𝔠^(𝔷)_n(μ), the terms of the expansion of ℒ^(K′) D̂h whose coefficient carries j letters having norms that add up to at most 2C(|K′|, j) Λ_j.
Minkowski's inequality over the monomials, with the parts with ϱ(p) as in [[lem:tl5-hfd-words]], and the Euclidean norm
over the 7^n words, at most 7^(n/2) times the largest, give the first inequality. For |J| = j′ < n the term
H^(αβ) D̂_αD̂_βΨ_J has Φ₁ = H, a quantity of 𝔰_P⁰, and Φ₂ = D̂²Ψ_J with f₂ = 𝔨_A, so it is bounded with 𝔨_A 𝔰_P⁰ ≤ 𝔓′,
and the second inequality follows as in the proof of [[lem:tl5-hfd-words]].

(d) As 𝔨_B ≥ 1, 𝔰_P⁰ ≤ 𝔨_B 𝔰_P⁰ ≤ 𝔨_B 𝔰_P′ ≤ 𝔓′; with (b) this gives the first inequality, and 𝔓′ ≤ 𝔓 the second. With
𝔰_P′ ≤ 𝔰_P the right sides of [[eq:tl5-hfaleph-words]] are at most those of [[eq:tl5-hfd-words]]. ∎

**Lemma {#lem:tl5-hfaleph-level}** (The couplings of one level in the Euclidean norm.) Let N ≥ 1 and p ∈ D̄, let 𝔄_IJ be
the maps of [[def:tl5-hf-coupling]] and 𝔭_K, ℛ^V and ℳ′₀ as in [[def:tl5-hfxi-terms]] at p, and let ℳ^ℵ be the largest
over Z′ ∈ Γ of the operator norms of the maps v ↦ 𝔭²_((Z′)) · ℛ^V v on the families v = (v_Z)_(Z∈Γ), normed by
(Σ_Z |v_Z|²)^(1/2), or any number at least as large. For a word C with |C| ≥ 1 let a_C^ℵ be the operator norm of the map
(ξ_J)_(|J|=|C|) ↦ Σ_(|J|=|C|) 𝔄_CJ ξ_J, from the families of jets of the words of length |C|, with the Euclidean norm of
the family formed with the norm (|D̂Ψ|² + |Ψ|²)^(1/2) on the jets, and a_∅^ℵ := 0; and for ν′ ∈ (0, 1] and 0 ≤ j ≤ N − 1
put

    α_𝔄^(j,ν′,ℵ) := √2 max_(|C|≤j) (ν′^(1/2) a_C^ℵ + Σ_(|J|<|C|) ν′^((|C|+1−|J|)/2) ‖𝔄_CJ‖).          {#eq:tl5-hfaleph-alpha}

Then at p:

(a) For C = (Z₁, …, Z_l), l ≥ 1, the map of a_C^ℵ is, up to its sign, ξ ↦ Σ_(k=1)^l 𝔭²_((Z_k)) · ℛ^V((D_(Z(C∖k)))_(Z∈Γ)),
where C∖k is the word C with its k-th letter deleted and D_J is the first member of the jet ξ_J. Hence a_C^ℵ ≤ l ℳ^ℵ and
a_C^ℵ ≤ Σ_(|J|=l) ‖𝔄_CJ‖. The largest norm ℳ^ℵ is at most ℳ′₀ and at most max_(Z′) (Σ_Z ‖v_Z ↦ 𝔭²_((Z′)) · ℛ^V v‖²)^(1/2),
the other members of v being 0. Moreover α_𝔄^(j,ν′,ℵ) ≤ α_𝔄^(j,ν′), and with the numbers 𝒜^Ξ_(ij′) of
[[lem:tl5-hfxi-couplings]]

    α_𝔄^(j,ν′,ℵ) ≤ √2 max_(i≤j) (ν′^(1/2) i ℳ^ℵ + Σ_(j′<i) ν′^((i+1−j′)/2) 𝒜^Ξ_(ij′)).

(b) The bounds that k₁^(j,ν′), k₁^(j,ν′,z), k₁^(j,ν′,p) and k₁^(j,ν′,r) give, for every j and ν′, and, for N ≥ 6, the
steps on second derivatives at low levels with 𝔐_n^(m) of [[eq:tl5-hfn-low]] and 𝔐_r^(m) of [[eq:tl5-hfr-low]], hold in
the forms that the later lemmas give them with α_𝔄^(j,ν′,ℵ) in place of α_𝔄^(j,ν′) in these numbers.

(c) Let 𝔉 be the map that defines 𝔞_𝔄(B) ([[def:tl5-hfz-constants]]), 𝔞_𝔄(𝔚) ([[def:tl5-hfp-constants]]) or 𝔞_𝔄(𝔙)
([[lem:tl5-hfu-fam]]), its rows indexed by r words C (C = JB, or C ∈ 𝔙) of lengths at most L, let m′ be a number such
that, for every word K′, at most m′ pairs (C, k) of a row C and a k ≤ |C| have C∖k = K′, and let α_𝔄^(<) := √2 max_C
Σ_(|K|<|C|) μ^((|C|+1−|K|)/2) ‖𝔄_CK‖, the maximum over the rows. Then

    ‖𝔉‖ ≤ μ^(1/2) ℳ^ℵ (L m′)^(1/2) + (r/2)^(1/2) α_𝔄^(<),                                             {#eq:tl5-hfaleph-family}

and one may take L = |B| + 2, r = 43 and m′ = 12 + |B| for 𝔞_𝔄(B); L = b + 2, r = 43n and m′ = 12 + b min(n, 7) for a
family 𝔚 of n words of length b; and L = j, r = n and m′ = j min(n, 7) for a family 𝔙 of n words of lengths at most j.
Moreover ‖𝔉‖ ≤ (r/2)^(1/2) α_𝔄^(j,μ,ℵ) if the rows have lengths at most j; so the bounds of 𝔞_𝔄(B), 𝔞_𝔄(𝔚) and 𝔞_𝔄(𝔙)
by α_𝔄^(N−1,μ) and α_𝔄^(j,μ) in [[lem:tl5-hfz-words]], [[lem:tl5-hfp-words]] and [[lem:tl5-hfu-fam]] hold with
α_𝔄^(N−1,μ,ℵ) and α_𝔄^(j,μ,ℵ) in their place.

*Proof.* (a) By the expression of L̂Ψ_I in the proof of [[lem:tl5-hfxi-couplings]], the jets of the words of length |C|
enter the maps 𝔄_CJ only through the terms (k, S) with S = ∅, for which the operator is 𝔭_((Z_k)) and J(k, ∅) = C∖k, and
there only through 𝔭²_((Z_k)) · ℛ^V((D̂Ψ_(Z(C∖k)))_Z); every other term acts on the jets of shorter words. This gives the
map. For each k the words Z(C∖k), Z ∈ Γ, are distinct, so the k-th term has the norm at most ℳ^ℵ on the Euclidean
family, and the triangle inequality over k gives a_C^ℵ ≤ l ℳ^ℵ; |Σ_J 𝔄_CJ ξ_J| ≤ Σ_J ‖𝔄_CJ‖ |ξ_J| gives the second bound.
For maps T_Z, |Σ_Z T_Z v_Z| ≤ Σ_Z ‖T_Z‖ |v_Z|, which is at most (Σ_Z ‖T_Z‖) max_Z |v_Z| and at most (Σ_Z ‖T_Z‖²)^(1/2)
(Σ_Z |v_Z|²)^(1/2); with max_Z |v_Z| ≤ (Σ_Z |v_Z|²)^(1/2) this gives the bounds of the largest norm. The bound by
α_𝔄^(j,ν′) follows from a_C^ℵ ≤ Σ_(|J|=|C|) ‖𝔄_CJ‖ and its definition in [[def:tl5-hfs-bounds]], and the last bound from
a_C^ℵ ≤ |C| ℳ^ℵ and Σ_(|J|=j′) ‖𝔄_CJ‖ ≤ 𝒜^Ξ_(|C|j′) ([[lem:tl5-hfxi-couplings]] (b)).

(b) In each of these bounds the couplings of a word C, |C| ≤ j, enter as |Σ_J 𝔄_CJ(D̂Ψ_J, Ψ_J)| times a weight w, the
proof bounds w |(D̂Ψ_J, Ψ_J)|, in each part of the bound, by ν′^((|C|+1−|J|)/2) Q with one number Q, and the terms are
added with the norms ‖𝔄_CJ‖. In each, ν′^(1/2) Q bounds the Euclidean norm of the family of the w (D̂Ψ_J, Ψ_J) with |J| =
|C| as well: Q is μ^(−(|C|+1)/2) 𝒥_g, up to the factor of the bound, in [[eq:tl5-hfs-m2]], [[eq:tl5-hfq-m2]] and their
forms, as the μ^|J| (|D̂Ψ_J|² + |Ψ_J|²) are terms of 𝒥_g²; and Q is L_g, or (2𝔐^(m))^(1/2) times the bound of one jet in
the parts with ϱ(p) and η₀(p), in the steps at low levels, as L_g is a Euclidean norm over the words of length at most m
+ 1, of which there are 𝔐^(m), and 𝔐_p^(m) bounds it in [[eq:tl5-hfn-low]] and [[eq:tl5-hfr-low]]. So the part of the
level of C is at most ν′^(1/2) a_C^ℵ Q, where the proofs take ν′^(1/2) Σ_(|J|=|C|) ‖𝔄_CJ‖ Q, the factor √2 being kept;
the rest of each proof holds as written.

(c) Write 𝔉 = 𝔉^= + 𝔉^<, 𝔉^= the part on the columns K with |K| = |C| and 𝔉^< the rest. The weight of 𝔄_CK in 𝔉 is at
most μ^((|C|+1−|K|)/2): it is μ^((|B|+3−|K|)/2) with |B| + 3 ≥ |JB| + 1, (𝔶_(|J|) μ^(b+3−|K|))^(1/2) with 𝔶_k ≤ μ^(k−2),
or 𝔬_C μ^(−|K|/2) with 𝔬_C² ≤ μ^(|C|+1); so it is at most μ^(1/2) for |K| = |C|. The row sums of the norms of the blocks
of 𝔉^< are at most 2^(−1/2) α_𝔄^(<), each term of a column sum is at most one of them, so the column sums are at most r
2^(−1/2) α_𝔄^(<), and Schur's bound, as in the proof of [[lem:tl5-hfz-words]] (a), gives ‖𝔉^<‖ ≤ (r/2)^(1/2) α_𝔄^(<). By
(a), the row C of 𝔉^= is ξ ↦ ±w_C Σ_k 𝔭²_((Z_k)) · ℛ^V((D_(Z(C∖k)))_Z) with w_C ≤ μ^(1/2) its weight at the level of C;
by the Cauchy–Schwarz inequality over its |C| ≤ L letters, |(𝔉^= ξ)_C|² ≤ μ (ℳ^ℵ)² L Σ_k Σ_Z |ξ_(Z(C∖k))|². Summing over
the rows, a jet ξ_K, K = ZK′, enters once for each pair (C, k) with C∖k = K′, as K determines Z and K′, so at most m′
times; hence ‖𝔉^=‖ ≤ μ^(1/2) ℳ^ℵ (L m′)^(1/2), and ‖𝔉‖ ≤ ‖𝔉^=‖ + ‖𝔉^<‖. For the counts, the rows JB have |JB| ≤ |B| + 2,
and C∖k = K′ either deletes a letter of J, and then K′ = J′B with J′ determined by K′, as the words B have one length, and
J is J′ with one of the six rotations put at one of its |J| ≤ 2 places, at most 12 pairs; or it deletes a letter of B,
and then K′ = JB′ with B is B′ with a letter put at one of its |B| places, at most |B| pairs for one word, and at most b
min(n, 7) for n words of length b, a place admitting at most seven letters and at most n words. For 𝔙, C is K′ with one
letter put at one of its |C| ≤ j places, at most j min(n, 7) pairs. The rows number 43, 43n and n. For the last bound,
the row C of 𝔉, as a map from the family to its component C, has the norm at most μ^(1/2) a_C^ℵ + Σ_(|K|<|C|)
μ^((|C|+1−|K|)/2) ‖𝔄_CK‖, its part on the columns of the level of C being the map of a_C^ℵ times a weight at most
μ^(1/2); this is at most 2^(−1/2) α_𝔄^(j,μ,ℵ), and the Euclidean norm over the r rows is at most r^(1/2) times the
largest. ∎

**Definition {#def:tl5-hfaleph-constants}** (The constants with index ℵ.) Let N = 4 or N ≥ 6, and let the data, Θ_Ω,
for N = 4 U_Ω and a choice of options, and the constants with index Λ be as in [[def:tl5-hflambda-constants]]. The
constants with index ℵ are the constants with index Λ formed, first, with α_𝔄^(j,ν′,ℵ) of [[eq:tl5-hfaleph-alpha]] in
place of α_𝔄^(j,ν′) in k₁^(j,ν′), k₁^(j,ν′,z), k₁^(j,ν′,p) and k₁^(j,ν′,r), for every j and ν′, and, for N ≥ 6, in
𝔐_n^(m) and 𝔐_r^(m), in the forms in which these enter the constants with index Λ, and in every constant formed from
these: for N = 4 among them 𝔨_A, the first-order constants, 𝔨_rec, C_P^v, 𝔎, 𝔎^D, S_F, S_M, 𝔯 and 𝔰_*, and for N ≥ 6
the first-order constants, the 𝔨_rec(B) and 𝔐^(m), C_(∞,μ)^(m), C_P^♮, 𝔎, 𝔎^D, S_F, 𝔯 and 𝔰_*. They are formed, second,
for N = 4, with 𝔎^ℵ in place of 𝔎^D wherever it enters, where, with C_P⁰ and C₁ the entries of C_P^v that bound the
quantities of orders zero and one, without the factor in front of its maximum, C_P′ := max(C_P⁰, C₁), 𝔎′ := max(C_P⁰
𝔨_A, C_P′ 𝔨_B), the counts of [[lem:tl5-hfaleph-kinds]] and 𝔠^(D,7) of [[lem:tl5-hfd-words]],

    𝔎^ℵ := (Σ_(j≤N) (Σ_(j′≤j) μ^((j−j′)/2) 𝔮_(jj′) (𝔠^(D,7)_(j′)(μ) C_P′ + 7^(j′/2) (𝔠^(β)_(j′)(μ) 𝔎
           + (𝔠^(o)_(j′)(μ) + 1) 𝔎′ + 𝔠^(v)_(j′)(μ) 𝔨_B C_P⁰ + 𝔠^(δ)_(j′)(μ) C_P⁰
           + 𝔠^(𝔷)_(j′)(μ) 𝔨_B C_P′)))²)^(1/2),                                                           {#eq:tl5-hfaleph-kd}

every number in its form with index ℵ, 𝔎^D_ϱ and 𝔎^D₀ being kept in their forms with index ℵ; for N ≥ 6, 𝔎^ℵ := 𝔎^D.
Let S_F^ℵ, 𝔯^ℵ and ε^ℵ be S_F^Λ, 𝔯^Λ and ε^Λ so formed, let S_M^ℵ and ε_M^ℵ be S_M^Λ and ε_M^Λ so formed for N = 4, and
S_M^ℵ = ε_M^ℵ := 0 for N ≥ 6, and put

    η_ℵ := 1 − max(ϑ₁, ϑ₂) − 𝔯^ℵ,      A_ℵ := η_ℵ^(−1/2) δ_w + η_ℵ⁻¹ (ε^ℵ + ε_M^ℵ),      B_ℵ := η_ℵ⁻¹ (S_F^ℵ + S_M^ℵ).

For a number 𝔜 ≥ 0 let 𝔰_*^ℵ[𝔜] be 𝔰_*^Λ[𝔜] formed with the constants with index ℵ, and, when 4A_ℵ B_ℵ < 1, put

    Y_ℵ := 2A_ℵ/(1 + (1 − 4A_ℵ B_ℵ)^(1/2)),      𝔰_*^ℵ := 𝔰_*^ℵ[Y_ℵ].                                {#eq:tl5-hfaleph-constants}

**Theorem {#thm:tl5-hfaleph4}** (Level four, with the products by kinds and the couplings of one level in the Euclidean
norm.) Let N = 4. In the setting of [[thm:tl5-hflambda4]], with the data named there and a choice of options as in
[[lem:tl5-hfomega-mixed]], and with the constants with index ℵ of [[def:tl5-hfaleph-constants]], suppose: (a) η₀ < 𝔰₁;
(b) the rates (1 − ϑ₁) a_o, (1 − ϑ₂) a_i are admissible for (𝔅_N, E_o^N, E_i^N); (c) η_ℵ > 0, the closing condition

    4 A_ℵ B_ℵ = 4 η_ℵ^(−3/2) (δ_w + η_ℵ^(−1/2) (ε^ℵ + ε_M^ℵ)) (S_F^ℵ + S_M^ℵ) < 1,                  {#eq:tl5-hfaleph-closing4}

and 𝔰_*^ℵ < 𝔰₁. Then there is a solution g of the reduced problem on D^κ with Y_σ(g) ≤ Y_ℵ for every σ ∈ [1/2, v*], and
the other conclusions of [[thm:tl5-hf4]] hold with 𝔰_*^ℵ in place of 𝔰_*. Each constant with index ℵ is at most the one
with index Λ it replaces, formed with the same choice of options, η_ℵ ≥ η_Λ, A_ℵ ≤ A_Λ, B_ℵ ≤ B_Λ, Y_ℵ ≤ Y_Λ and 𝔰_*^ℵ ≤
𝔰_*^Λ, with equality when α_𝔄^(j,ν′) is taken for α_𝔄^(j,ν′,ℵ) and 𝔎^D for 𝔎^ℵ; so the hypotheses of
[[thm:tl5-hflambda4]] imply these with the same choice, and so do, through it, those of [[thm:tl5-hfomega4]] for every
choice and those of [[thm:tl5-hfpi4]] for a choice admissible in products ([[lem:tl5-hflambda-mixed]]).

*Proof.* The proof of [[thm:tl5-hflambda4]] applies with the constants with index ℵ, ε^ℵ, 𝔯^ℵ, η_ℵ, A_ℵ, B_ℵ, Y_ℵ,
𝔰_*^ℵ[𝔜] and [[eq:tl5-hfaleph-closing4]] in place of those with index Λ, with two changes.

*The couplings of one level.* Wherever that proof, through those it repeats, takes a bound that k₁^(j,ν′),
k₁^(j,ν′,z), k₁^(j,ν′,p) or k₁^(j,ν′,r) gives, [[lem:tl5-hfaleph-level]] (b) gives it with α_𝔄^(j,ν′,ℵ) in place of
α_𝔄^(j,ν′), and the constants formed from these bounds are formed in the same way for all values of these numbers.

*The products.* In Step 2 of the proof of [[prop:tl5-hfs-bootstrap]], in the form of the proof of [[thm:tl5-hfd]], the
family over |I| = j of the nonlinear terms other than 𝔑^M_I is bounded by [[eq:tl5-hfaleph-words]] in place of
[[eq:tl5-hfd-words]]: its norm is at most μ^(−j/2) Σ_(j′≤j) μ^((j−j′)/2) 𝔮_(jj′) (𝔠^(D,7)_(j′)(μ) 𝔰_P′ + 7^(j′/2)
(𝔓^ℵ_(j′)(μ) + 𝔓′)) μ^(−3/2) 𝒥_g plus the part with ϱ that the proof uses. In Step 3, at each point, the quantities of
orders zero and one are bounded by the zeroth- and first-order steps, which have no nonlinear terms and so take no factor
of absorption ([[lem:tl5-hfpsi-point]]): 𝔰_P⁰ ≤ C_P⁰ e^(φ/2) Y_s plus a part with η₀ at most C_(P,0) η₀, and 𝔰_P′ ≤ C_P′
e^(φ/2) Y_s + C_(P,ϱ) ϱ + C_(P,0) η₀, the parts with ϱ and η₀ of these steps being at most those of 𝔰_P; so 𝔓′ ≤ 𝔎′
e^(φ/2) Y_s + 𝔎_ϱ ϱ + 𝔎₀ η₀, 𝔨_B 𝔰_P⁰ and 𝔰_P⁰ are at most 𝔨_B C_P⁰ e^(φ/2) Y_s + 𝔎₀ η₀ and C_P⁰ e^(φ/2) Y_s + 𝔎₀ η₀,
𝔨_B 𝔰_P′ ≤ 𝔨_B C_P′ e^(φ/2) Y_s + 𝔎_ϱ ϱ + 𝔎₀ η₀, and 𝔓 ≤ 𝔎 e^(φ/2) Y_s + 𝔎_ϱ ϱ + 𝔎₀ η₀. Minkowski's inequality in the
Euclidean norm over j gives the term with 𝔎^ℵ in place of that with 𝔎^D, and parts with ϱ and η₀ at most those with
𝔎^D_ϱ and 𝔎^D₀, as each coefficient of ϱ and of η₀ in the inner sum is at most the one the proof of [[thm:tl5-hfd]]
takes, by (b) of [[lem:tl5-hfaleph-kinds]]. With these two changes the proof of [[thm:tl5-hflambda4]] gives the
conclusions.

For the last claims, by [[lem:tl5-hfaleph-level]] (a) each of k₁^(j,ν′), k₁^(j,ν′,z), k₁^(j,ν′,p) and k₁^(j,ν′,r)
formed with α_𝔄^(j,ν′,ℵ) is at most the one formed with α_𝔄^(j,ν′). Every constant with index Λ is nondecreasing in these
numbers, through maxima, minima, sums, products, integrals and suprema with nonnegative coefficients, as in the proofs of
the last claims of [[thm:tl5-hflambda4]] and of the theorems it extends; and C_P′ ≤ C_P^v, as the factor in front of
the maximum of C_P^v is at least 1, so 𝔎′ ≤ 𝔎, and 𝔨_B C_P⁰, C_P⁰ and 𝔨_B C_P′ are at most 𝔎, as 𝔨_B ≥ 1. With
[[lem:tl5-hfaleph-kinds]] (b) each term of the inner sum of 𝔎^ℵ is at most the corresponding term of 𝔎^D formed with the
same numbers, so 𝔎^ℵ ≤ 𝔎^D, and 𝔎^D is nondecreasing in C_P and 𝔎. So each constant with index ℵ is at most the one with
index Λ it replaces, 𝔯^ℵ ≤ 𝔯^Λ, and the other inequalities follow as in the proof of [[thm:tl5-hflambda4]]. With
α_𝔄^(j,ν′) and 𝔎^D taken as stated the definitions are those of [[def:tl5-hflambda-constants]]. The last implications
are those of [[thm:tl5-hflambda4]]. ∎

**Theorem {#thm:tl5-hfaleph}** (The levels N ≥ 6, with the couplings of one level in the Euclidean norm.) Let N ≥ 6. In
the setting of [[thm:tl5-hflambda]], with the data named there, υ with values in [υ_Λ, 7], and with the constants with
index ℵ of [[def:tl5-hfaleph-constants]], suppose: (a) η₀ < 𝔰₁; (b) the rates (1 − ϑ₁) a_o, (1 − ϑ₂) a_i are admissible
for (𝔅_N, E_o^N, E_i^N); (c) η_ℵ > 0, the closing condition

    4 A_ℵ B_ℵ = 4 η_ℵ^(−3/2) (δ_w + η_ℵ^(−1/2) ε^ℵ) S_F^ℵ < 1,                                      {#eq:tl5-hfaleph-closing}

and 𝔰_*^ℵ < 𝔰₁. Then there is a solution g of the reduced problem on D^κ with Y_σ(g) ≤ Y_ℵ for every σ ∈ [1/2, v*], and
the other conclusions of [[thm:tl5-hf]] hold with 𝔰_*^ℵ in place of 𝔰_*. Each constant with index ℵ is at most the one
with index Λ it replaces, formed with the same υ, η_ℵ ≥ η_Λ, A_ℵ ≤ A_Λ, B_ℵ ≤ B_Λ, Y_ℵ ≤ Y_Λ and 𝔰_*^ℵ ≤ 𝔰_*^Λ, with
equality when α_𝔄^(j,ν′) is taken for α_𝔄^(j,ν′,ℵ); so the hypotheses of [[thm:tl5-hflambda]] imply these with the same
υ, and so do, through it, those of [[thm:tl5-hfomega]], whose υ has values in [1/7, 7].

*Proof.* The proof of [[thm:tl5-hflambda]] with the chosen route applies with the constants with index ℵ, ε^ℵ, 𝔯^ℵ, η_ℵ,
A_ℵ, B_ℵ, Y_ℵ, 𝔰_*^ℵ[𝔜] and [[eq:tl5-hfaleph-closing]] in place of those with index Λ, S_M and ε_M being 0 at N ≥ 6, with
the change of the couplings of one level of the proof of [[thm:tl5-hfaleph4]], at every level and for each option of
[[def:tl5-hft-constants]], the steps at low levels with 𝔐_n^(m) and 𝔐_r^(m) among them. The last claims follow as in the
proof of [[thm:tl5-hfaleph4]], with no products, the constants with index Λ being formed with the same υ. ∎

**Remark {#rem:tl5-hfaleph-what}** (What changes.) At level four the bound of the products over the words of one length
takes, for every monomial, the factor of Φ₂ and the quantity of Φ₁ of its kind, where [[lem:tl5-hfs-products]] takes
the larger 𝔓 for all of them and [[lem:tl5-hfd-words]] the quantity 𝔰_P for those of type D. Of the count 𝔠^♮_n − 𝔠^D_n
only 𝔠^(β)_n, at most 1 + 8μ^(1/2) λ^♮₁, has Φ₁ a second derivative and needs 𝔓; the others need the quantities of
orders zero and one, which carry neither the second derivative nor the recovery entry 𝔨_rec, so C_P′ ≤ C_P^v takes the
place of C_P^v there and in the monomials of type D, whose count 𝔠^(D,7) is the largest part of the count. Of the
monomials of the third sum with one factor D̂Ψ_K and the other a value, those whose value is of order at most |K| + 1
have Φ₂ = D̂Ψ_K with the factor 1 and Φ₁ a value, and the others Φ₂ a value with the factor 𝔷; and the monomials with two
values take 𝔨_B and a value. The coefficients of ϱ and η₀ change in no part beyond those of [[thm:tl5-hfd]], whose 𝔎^D_ϱ
and 𝔎^D₀ are kept. In the recovery of a word C the couplings of the level of C come only from the terms of the
substitution with one letter on the operator, 𝔭²_((Z_k)) · ℛ^V acting on the first derivatives of the words Z(C∖k); the
proofs bound the jets of each length through 𝒥_g or L_g, which bound their Euclidean family as well, so the part of that level of k₁ is ν′^(1/2) a_C^ℵ, with a_C^ℵ at most |C| ℳ^ℵ, where α_𝔄^(j,ν′) takes the sum of the norms of the blocks, which
[[lem:tl5-hfxi-couplings]] bounds by |C| ℳ′₀ with ℳ′₀ ≤ √7 times the norm in l² over Γ. In the families the same part
is a map from the Euclidean family of the columns, in which a column is reached by at most m′ pairs of a row and a
letter, so Schur's factor (r/2)^(1/2) stays only on the part of the levels below; these bounds sharpen the evaluation of
the norms 𝔞_𝔄(B), 𝔞_𝔄(𝔚) and 𝔞_𝔄(𝔙), which enter the constants as they are, and the constants change through the
numbers k₁ and, at N ≥ 6, 𝔐_n^(m) and 𝔐_r^(m) alone.
[[thm:tl5-hfaleph4]] holds for every choice of options, as [[thm:tl5-hflambda4]] does, and for every choice its
constants are at most those of [[thm:tl5-hflambda4]] with the same choice. The recursion of [[lem:tl5-hfxi-couplings]],
the counts 𝔠^♮_n, 𝔠^D_n and 𝔠^(D,7)_n, 𝔎^D_ϱ, 𝔎^D₀, the products 𝔑^M_I with S_M's coefficients, the zeroth-order
constants, the recovery at p except through k₁ and the first-order constants, the thresholds, the weights, the forms and
the rates are unchanged. [[lem:tl5-hfxi-theta]] holds for [[thm:tl5-hfaleph4]] and [[thm:tl5-hfaleph]] with the
constants with index ℵ in place of those with index Λ, Θ_Ω, U_Ω and the choice of options being fixed with the other
choices: α_𝔄^(j,ν′,ℵ) and the counts by kind involve neither 𝔰₁ nor 𝔵^z, 𝔵^ψ and 𝔵^ψ_q, 𝔰₁ enters k₁^(j,ν′,z),
k₁^(j,ν′,p) and k₁^(j,ν′,r) through (1 − 𝔰₁^v)⁻¹ as before, and C_P′ takes no factor of absorption, its entries C_P⁰ and C₁, and C_P^v, 𝔎 and 𝔎′, being formed with 𝔵^z, 𝔵^ψ and 𝔵^ψ_q as before; so these enter as [[rem:tl5-hflambda-what]] states, and (c), (d) and, for N ≥ 6, the proof of (g) hold as stated there. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of [[thm:tl5-hfaleph4]] and
[[thm:tl5-hfaleph]] are established in this paper for no background at 10 l5.
