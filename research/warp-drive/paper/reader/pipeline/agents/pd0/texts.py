# New texts for P-D0. Each entry: (id, title, chapter file, first line, last line, new text).
# Line numbers are those of chapters at HEAD edafc288 (71 md5 ef1085259abb5d8008f7300656235055).

CH71 = "71-explicit-constants.md"

D1 = r"""It gives 1.85753·10¹⁴ < N_Λ ≤ 909,507,124,095,312, k̄_0 = 3 and J_* = 15,000,015 ([[prop:is-count]]), and it raises the
lower bound for d_acc at every admissible choice of the weights, for the index sets as constructed, to 1.2250·10²⁷
([[cor:is-lower]]). Finally it removes the offset 𝔡₀ from the increments of Λ. With the memberships in the form that
[[sec:uc-index-sets]] gives them, an index set omitting 𝔡₀ exists if and only if one explicit family of coefficients c_b
vanishes at every b near b₀ ([[thm:is-d0]]); c_b vanishes at b₀, at every non-rotating b and on the image of ad_(A(b)),
it is fixed by one function of three variables ([[prop:is-cb-normal]]), and this paper does not determine it at a
rotating b ([[rem:is-cb-open]]). But the terms of ω̇_b(0, ·) at the exponents 2 + 𝔡₀ + ℕ₀ may be recorded relative to
the order 1, where the offset 1 + 𝔡₀ is present anyway, and every use of the memberships of ω̇_b(0, ·) and ġ^Υ_b(0, ·)
allows this ([[lem:is-flat-uses]]). So the index sets ℰ^φ_ind and ℰ^(ι,φ)_ind of [[def:is-flat-set]], which omit 𝔡₀,
serve whatever c_b is ([[thm:is-flat-serves]]); with them (G) holds exactly for ε_K < μ♭_Z, where
3.548125563·10⁻¹⁰ < μ♭_Z < 3.548125564·10⁻¹⁰, so for every ε_K < ε_Υ ([[def:iii-i10-1-3]]), and N_Λ ≤ 3,683,190,611
([[cor:is-flat]]). The choice of [[def:uc-choice]] takes them. Whether an admissible ℰ_ind can omit 𝔡₁ is not decided."""

D2 = r"""The index sets as constructed take the boundary spectrum at every type ([[cor:uc-two-offsets]] (b)). A smaller
index set serves wherever the coefficients at the omitted exponents vanish. Two symmetries give such vanishing. A term
may also be recorded relative to a lower order, at which its exponent is an offset that is present anyway; this removes
𝔡₀ whatever the coefficients c_b are ([[thm:is-flat-serves]])."""

D3 = r"""**Proposition {#prop:is-cb-normal}** (The coefficients c_b in normal form.) Fix the indicial solution of type s0 at
2 + 𝔡₀ in [[def:is-cb]], so that each c_b(Ȧ) is a real number, and for b = (m, A) near b₀ let X_b ∈ 𝔰𝔬(4) be the
matrix with c_b(W) = −tr(X_bW) for every W ∈ 𝔰𝔬(4). Then X_b ∈ ker ad_A, and X_((m,OAOᵀ)) = OX_((m,A))Oᵀ for every
O ∈ O(4). For A = a₁J₁₂ + a₂J₃₄,

    X_((m,A)) = 𝔠(m, a₁, a₂)J₁₂ + 𝔠(m, a₂, a₁)J₃₄,     𝔠(m, a₁, a₂) := ½c_((m,A))(J₁₂),               {#eq:is-cb-normal}

and 𝔠(m, −a₁, a₂) = −𝔠(m, a₁, a₂) = −𝔠(m, a₁, −a₂); in particular 𝔠(m, 0, a₂) = 0. So, for δ > 0, c_b vanishes on
ker ad_A for every b = (m, A) with |m − m₀| < δ and ‖A‖ < δ if and only if 𝔠(m, a₁, a₂) = 0 for all m, a₁ and a₂ with
max(|m − m₀|, |a₁|, |a₂|) < δ.

*Proof.* The metrics g_b, the operators and the 1-forms η_b(0, Ȧ) are real ((P3) of [[lem:iii-i15-1-1]]), and the
indicial solution may be chosen real; so c_b(Ȧ) is real, and it is linear in Ȧ ([[def:is-cb]]). ⟨X, Y⟩ := −tr(XY) is
an inner product on 𝔰𝔬(4), so X_b exists and is unique. ad_A is skew for it, as ⟨[A, X], Y⟩ = −⟨X, [A, Y]⟩; so
im ad_A is the orthogonal complement of ker ad_A, and, as c_b vanishes on im ad_A ([[thm:is-d0]] (c)), X_b ∈ ker ad_A.

*Equivariance.* Let O ∈ O(4) and φ_O(t, x) := (t, Ox). By [[lem:iii-e1-2-1]], φ_O*g_((m,OAOᵀ)) = g_((m,A)), and
differentiating in A gives φ_O*ġ_((m,OAOᵀ))(0, OWOᵀ) = ġ_((m,A))(0, W). φ_O* commutes with δ, G and δ* of corresponding
metrics, and it fixes t_*, c_Υ = ζ_∞(|x|)|x|⁻¹dt and c_(Υ,H) = −½χ(|x|)d|x| ([[sec:iii-d2-1]]); so it intertwines
η_((m,OAOᵀ))(0, OWOᵀ) with η_((m,A))(0, W) and (□^Υ_((m,OAOᵀ)))^(0) with (□^Υ_((m,A)))^(0), and it preserves the b-spaces
on which these are inverted. Hence φ_O*ω̇_((m,OAOᵀ))(0, OWOᵀ) = ω̇_((m,A))(0, W). The indicial solution of type s0 is
ρ^(2+𝔡₀) times a combination of dt_* and d|x| with constant coefficients, which φ_O* fixes; so
c_((m,OAOᵀ))(OWOᵀ) = c_((m,A))(W) for every W, that is tr(X_((m,OAOᵀ))OWOᵀ) = tr(X_((m,A))W), which is
X_((m,OAOᵀ)) = OX_((m,A))Oᵀ.

*The normal form.* Let A = a₁J₁₂ + a₂J₃₄. The rotations O = R(θ₁) ⊕ R(θ₂), by θ₁ in the (x¹, x²)-plane and by θ₂ in the
(x³, x⁴)-plane, have OAOᵀ = A, so X_((m,A)) = OX_((m,A))Oᵀ. In 2 × 2 blocks the off-diagonal block B of X_((m,A))
satisfies R(θ₁)BR(θ₂)ᵀ = B for all θ₁, θ₂, so B = 0 (take θ₂ = 0 and θ₁ = π), and the diagonal blocks are
antisymmetric; so X_((m,A)) = 𝔠₁J₁₂ + 𝔠₂J₃₄ with real 𝔠₁, 𝔠₂, and c_((m,A))(J₁₂) = −tr(X_((m,A))J₁₂) = 2𝔠₁, as
tr(J₁₂²) = −2 and tr(J₃₄J₁₂) = 0. The permutation P of the coordinates with x¹ ↔ x³ and x² ↔ x⁴ has PJ₁₂Pᵀ = J₃₄,
PJ₃₄Pᵀ = J₁₂ and PAPᵀ = a₂J₁₂ + a₁J₃₄, so equivariance gives 𝔠₂(m, a₁, a₂) = 𝔠₁(m, a₂, a₁). The reflections
Q₁ := diag(1, −1, 1, 1) and Q₂ := diag(1, 1, 1, −1) have Q₁J₁₂Q₁ᵀ = −J₁₂, Q₁J₃₄Q₁ᵀ = J₃₄, Q₂J₁₂Q₂ᵀ = J₁₂ and
Q₂J₃₄Q₂ᵀ = −J₃₄, so equivariance gives 𝔠₁(m, −a₁, a₂) = −𝔠₁(m, a₁, a₂) and 𝔠₁(m, a₁, −a₂) = 𝔠₁(m, a₁, a₂). With
𝔠 := 𝔠₁ this is [[eq:is-cb-normal]] and the symmetries.

*The equivalence.* Every A is OA′Oᵀ with O ∈ SO(4) and A′ = a₁J₁₂ + a₂J₃₄, max(|a₁|, |a₂|) = ‖A‖ ([[sec:iii-b-3-1]]),
and X_((m,A)) = OX_((m,A′))Oᵀ. As X_b ∈ ker ad_A and c_b(X_b) = −tr(X_b²) = ⟨X_b, X_b⟩, c_b vanishes on ker ad_A if and
only if X_b = 0, that is, by [[eq:is-cb-normal]], if and only if 𝔠(m, a₁, a₂) = 𝔠(m, a₂, a₁) = 0. ∎

**Remark {#rem:is-cb-open}** (What the coefficients c_b depend on, and what would decide them.) The coefficients c_b are
fixed by g_b, by □^Υ_b and by the decay of ω̇_b(0, Ȧ) ([[eq:iii-f3-2-1]]). The constraint damping E_C, the time function
t_* and the weight at which (□^Υ_b)^(0) is inverted ([[lem:iii-d1-5-1]]) do not enter them; the gauge parameters e_Υ,
γ_Υ and γ_(Υ,H) and the radial functions ζ_∞ and χ of c_Υ and c_(Υ,H) ([[sec:iii-d2-1]]) do. [[def:ec-point]] fixes e_Υ
and γ_Υ and leaves γ_(Υ,H), ζ_∞ and χ free, and at the computational point the invertibility of (□^Υ_b)^(0) for some
γ_(Υ,H), on which the definition of ω̇_b rests, is part of the condition (AP3) of [[rem:ec-point-outside]], which this
paper does not decide. By [[prop:is-cb-normal]], c_b = 0 near b₀ is the identity 𝔠 = 0 between functions of
(m, a₁, a₂), which no finite set of values decides, while one non-zero value of 𝔠 shows c_b ≠ 0 for the data at which it
is taken. To first order in a₁, 𝔠 is read from two radial boundary value problems on {r > r_h}, with regularity at the
horizon sphere and decay at infinity, posed at given ζ_∞, χ and parameters: the problem of vector type 1 that
ω̇_(b₀)(0, J₁₂) solves ([[prop:iii-f3-2-2]] (4)), and a problem of scalar type 0 for (□^Υ_(b₀))^(0), two equations of
second order whose indicial matrix at infinity is N_s0 (the upper left block of [[eq:s13-nsl]] at κ = 0), with right
side minus the scalar type 0 part of the
terms of first order in a₁ of η_((m₀,a₁J₁₂))(0, J₁₂) + (□^Υ_((m₀,a₁J₁₂)))^(0)ω̇_(b₀)(0, J₁₂); the coefficient of ρ^(2+𝔡₀)
of the second solution gives it. No statement of this paper solves these problems, and no bound of this chapter needs
them ([[thm:is-flat-serves]]).

**Definition {#def:is-flat-set}** (The index sets ℰ^φ_ind and ℰ^(ι,φ)_ind.) Let ℰ^φ_ind be the union, over the
constructions (c1)–(c6) of [[sec:is-ind]], of the index sets that [[lem:iii-a-1-4]] and [[lem:iii-a-1-5]] build when E(α)
and ord are taken from N(A, ·)⁻¹½(1 + φ) for the even constructions and from N(A, ·)⁻¹½(1 − φ) for the odd ones
([[lem:is-typed]]; the parities are those of the proof of [[thm:is-d0]] (b)), the right sides being recorded through
ℰ^φ_ind itself, each index set taken relative to the leading order of its construction as in [[sec:is-ind]], and with
the pairs at the offsets 𝔡₀ + ℕ₀ removed from the index sets of the rotation corrections and of ω̇_b(0, ·). It is the
index set ℰ′_ind of the proof of [[thm:is-d0]] (c). Let ℰ^(ι,φ)_ind be the index set of [[thm:iii-g2-4-2]] built in the
same way from the index sets of the states of its proof, and put

    ℰ_(𝔡₀) := {(𝔡₀ + j, l) : j ∈ ℕ₀, 0 ≤ l ≤ j}.                                                      {#eq:is-flat-d0}

**Lemma {#lem:is-flat-memberships}** (The memberships with ℰ^φ_ind.) At every b near b₀:

(a) every construction of the union ℰ_ind of [[sec:uc-index-sets]] other than ω̇_b(0, ·), and every tensor built from
such a construction, lies in the space that its construction asserts ([[prop:iii-d2-3-1]], [[prop:iii-d3-3-1]],
[[prop:iii-f3-2-2]]) with ℰ^φ_ind in place of ℰ_ind;

(b) for every Ȧ ∈ 𝔰𝔬(4),

    ω̇_b(0, Ȧ) ∈ 𝒜^((2,0)∪(2+(ℰ^φ_ind∪ℰ_(𝔡₀)))),     ġ^Υ_b(0, Ȧ) ∈ 𝒜^((3,0)∪(3+(ℰ^φ_ind∪ℰ_(𝔡₀))));     {#eq:is-flat-memb}

(c) 1 + ℰ_(𝔡₀) ⊂ ℰ^φ_ind; 𝔡₁ ∈ π_1ℰ^φ_ind ∩ π_1ℰ^(ι,φ)_ind and 𝔡₀ ∉ π_1(ℰ^φ_ind ∪ ℰ^(ι,φ)_ind); and
ℰ^φ_ind ∪ ℰ_(𝔡₀) ⊂ ℰ_ind and ℰ^(ι,φ)_ind ⊂ ℰ^ι_ind for ℰ_ind and ℰ^ι_ind as constructed. So
min Re ℰ^φ_ind = min Re ℰ^(ι,φ)_ind = 𝔡₁, the logarithmic orders of ℰ^φ_ind and ℰ^(ι,φ)_ind are at most those of ℰ_ind
and ℰ^ι_ind as constructed, and their exponents of real part at most 3/2 are among 1 and the numbers of [[eq:is-low]]
other than 𝔡₀.

*Proof.* (a) Each construction is even or odd at every b, and so is its right side ((P3) of [[lem:iii-i15-1-1]] and the
proof of [[thm:is-d0]] (b)); so [[lem:is-typed]] with ½(1 ± φ) puts it in the space built from the typed boundary
spectrum, whose index set, relative to its leading order, is part of ℰ^φ_ind. For the rotation corrections the
coefficients of ρ^(2+𝔡₀+j)(log ρ)^k vanish for all j, k ∈ ℕ₀ (proof of [[thm:is-d0]] (b) and (c): at j = 0 the
coefficient lies in the kernel of N(A, 2 + 𝔡₀), which is of type s0, and has no scalar type 0 part by
[[lem:is-rot-s0]]; at j ≥ 1 by comparing coefficients, 2 + 𝔡₀ + j being no root), so the removed pairs are not needed. A
tensor built from a construction carries its index set shifted by 1 ([[sec:is-ind]]).

(b) ω̇_b(0, Ȧ) is even, and [[lem:iii-f3-2-1]] with k = 2 and [[lem:is-typed]] give ω̇_b(0, Ȧ) ∈ 𝒜^((2,0)∪(2+E)), E its
typed index set relative to 2. The pairs of E at offsets outside 𝔡₀ + ℕ₀ lie in ℰ^φ_ind by [[def:is-flat-set]]. At the
offset 𝔡₀ + j, [[eq:is-l1]] with F = (2, 0) counts no point of F, as 2 + 𝔡₀ + j − i is not an integer, and no point of
the typed E(α) other than the 2 + 𝔡₀ + j − i, 0 ≤ i ≤ j: every root of real part above α > 0 lies in R
([[lem:is-roots]] (a)), and no element of R other than 2 + 𝔡₀ differs from 2 + 𝔡₀ by an integer, as
0 < d₂(l) < d₁(l) ≤ δ′₁ < 𝔡₀ < 1.34·10⁻⁶ for every l ≥ 1 and 𝔡₁ = d₂(1) ([[lem:is-roots]] (b)). So
ℓ̂_E(2 + 𝔡₀ + j) ≤ j + 1, the logarithmic order there is at most j, and E ⊂ ℰ^φ_ind ∪ ℰ_(𝔡₀). As
ġ^Υ_b(0, Ȧ) = ġ_b(0, Ȧ) + δ*_(g_b)ω̇_b(0, Ȧ), with ġ_b(0, Ȧ) ∈ ρ³C^∞ and δ*_(g_b) ∈ ρDiff¹_b (proof of
[[prop:iii-f3-2-2]] (1) and (2)), the second membership follows.

(c) ω̇_b(1, 0) is even, of leading order 1 ([[lem:iii-f3-2-1]] with k = 1), and its typed index set is part of ℰ^φ_ind,
with nothing removed. At 2 + 𝔡₀ + j, [[eq:is-l1]] with F = (1, 0) counts no point of F and the j + 1 points
2 + 𝔡₀ + j − i, 0 ≤ i ≤ j, of the typed E(α), which contains (2 + 𝔡₀, 0), 2 + 𝔡₀ being a root of the even type s0
([[lem:is-roots]] (b), (c)); so the logarithmic order there is j, (1 + 𝔡₀ + j, j) ∈ ℰ^φ_ind, and 1 + ℰ_(𝔡₀) ⊂ ℰ^φ_ind by
[[eq:s11-index-set]]. The translation corrections are odd, of leading order 2, and their typed E(α) contains
(2 + 𝔡₁, 0), 2 + 𝔡₁ being a root of the odd type s1; so 𝔡₁ ∈ π_1ℰ^φ_ind, and 𝔡₁ ∈ π_1ℰ^(ι,φ)_ind, as the translation
corrections enter the s1 terms of [[thm:iii-g2-4-2]]. By the proof of [[thm:is-d0]] (b), an offset 𝔡₀ arises only at the
root 2 + 𝔡₀, so only for an even construction, and only at the leading order 2, a leading order m ≤ 1 giving offsets
2 + 𝔡₀ − m + j ≥ 1 + 𝔡₀; the even constructions of leading order 2 are the rotation corrections and ω̇_b(0, ·), whose
pairs at 𝔡₀ + ℕ₀ are removed. So 𝔡₀ ∉ π_1ℰ^φ_ind. The states of the proof of [[thm:iii-g2-4-2]] are those of the table of
[[sec:iii-g2-1]] and the s1 and v1 terms (proof of [[prop:is-iota]]); none is ω̇_b(0, ·), and their offsets are offsets
of constructions of [[sec:is-ind]] other than ω̇_b(0, ·), integers, and numbers of real part at least 1 coming from the
physical states (proof of [[prop:is-logs]] (c)); so 𝔡₀ ∉ π_1ℰ^(ι,φ)_ind. The typed E(α) and the typed orders are at most
the untyped ones, and the rules [[eq:is-l1]] and [[lem:is-count]] (b) are monotone in E(α), ord and F; by induction over
the constructions each typed index set lies in the one as constructed, and removing pairs only shrinks it. By the count
of (b) with the untyped E(α), (𝔡₀ + j, j) lies in the index set of ω̇_b(0, ·) as constructed, so ℰ_(𝔡₀) ⊂ ℰ_ind. This
gives the inclusions, hence the bounds for the logarithmic orders. The least real parts and the exponents below 3/2
follow from the inclusions, from [[eq:is-low]], [[prop:is-iota]] and [[lem:uc-gaps]], and from
𝔡₁ ∈ π_1ℰ^φ_ind ∩ π_1ℰ^(ι,φ)_ind and 𝔡₀ ∉ π_1(ℰ^φ_ind ∪ ℰ^(ι,φ)_ind). ∎

**Lemma {#lem:is-flat-uses}** (The uses of the memberships of ω̇_b(0, ·) and ġ^Υ_b(0, ·).) Outside [[sec:is]], the
memberships of ω̇_b(0, Ȧ) and ġ^Υ_b(0, Ȧ) of [[prop:iii-f3-2-2]] (1), [[eq:iii-f3-2-2]] and [[eq:iii-f3-4-2]] are used in
[[rem:iii-f3-2-3]], [[prop:iii-f3-4-1]], [[sec:iii-f4-1]], [[lem:iii-f4-3-1]], [[lem:iii-f4-4-1]], [[sec:iii-h-1]],
[[rem:iii-h-2-6]], [[lem:iii-h-5-2]], [[lem:iii-i2-4-3]], (BP3) of [[sec:s20-setting]], [[sec:iii-i7-1]],
[[lem:iii-i11-1-1]], (P3) of [[lem:iii-i15-1-1]] and (iii) of [[sec:iii-i15-3]], and, through [[eq:iii-i7-1-1]], in
[[lem:iii-i7-2-2]], [[lem:iii-i7-4-1]], [[sec:iii-i15-2-8]], [[def:iii-i14-1-2]], [[lem:iii-i14-2-4]], [[lem:iii-j-2-1]],
[[prop:iii-j3-5-2]] and [[lem:gd-r3-5]]; and they are used there only through the following statements, each of which
holds with ℰ^φ_ind in place of ℰ_ind when ω̇_b(0, ·) and ġ^Υ_b(0, ·) are taken in the forms [[eq:is-flat-memb]]:

(i) for every ḃ ∈ 𝔟, ω̇_b(ḃ) ∈ 𝒜^((1,0)∪(1+ℰ_ind)) and ġ^Υ_b(ḃ) ∈ 𝒜^𝒢 with 𝒢 = (2, 0) ∪ (2 + ℰ_ind) ([[eq:iii-i7-1-1]]
at b₀ and, by (P3), at b);

(ii) r²ġ^Υ_b(0, Ȧ) ∈ 𝒜^(ℰ_col) with ℰ_col = ({(0, 0), (1, 0)} ∪ ℰ_ind ∪ (1 + ℰ_ind)) + ℕ₀ ([[lem:iii-i11-1-1]] and (iii)
of [[sec:iii-i15-3]]);

(iii) ω̇_b(0, Ȧ) and ġ^Υ_b(0, Ȧ) are polyhomogeneous with an index set of positive least real part, with weights 2 and 3
and leading terms at ρ² and ρ³ free of logarithms, the latter that of ġ_b(0, Ȧ) plus δ* of that of ω̇_b(0, Ȧ).

Moreover none of the states of the table of [[sec:iii-g2-1]], of the towers of [[def:iii-g2-2-5]] and of the rotation
rows of [[def:iii-i14-1-3]] is ω̇_b(0, ·) or ġ^Υ_b(0, ·) at a spin change outside im ad_(A(b)).

*Proof.* The list of uses is that of the citations of [[prop:iii-f3-2-2]] (1)–(2), [[eq:iii-f3-2-2]] and
[[eq:iii-f3-4-2]] and of the places that state the index sets of ġ_b(0, Ȧ) or ω̇_b(0, Ȧ). In [[rem:iii-f3-2-3]] the
membership of ω̇_b(0, W) gives D ∈ 𝒜^ϵ; in [[prop:iii-f3-4-1]] the states are smooth sections that are O(ρ²), and
ω′_π ∈ 𝒜^(β−1); in [[sec:iii-f4-1]], [[lem:iii-f4-3-1]] and [[lem:iii-f4-4-1]] they enter through their weights and
leading terms; in [[sec:iii-h-1]], [[rem:iii-h-2-6]], [[lem:iii-h-5-2]], [[lem:iii-i2-4-3]] and (BP3) through the weights
2 and 3 and the bounds in 𝒜^(q−δ). These are (iii). [[sec:iii-i7-1]], (P3) and the results that use
[[eq:iii-i7-1-1]] use (i), except [[prop:iii-j3-5-2]], which uses the weights, and [[lem:iii-i11-1-1]] and (iii) of
[[sec:iii-i15-3]] use (ii). Now take ℰ_ind := ℰ^φ_ind. (i): by [[lem:is-flat-memberships]] (a),
ω̇_b(1, 0) ∈ 𝒜^((1,0)∪(1+ℰ^φ_ind)) and ġ^Υ_b(1, 0) ∈ 𝒜^((2,0)∪(2+ℰ^φ_ind)); by [[eq:is-flat-memb]] and (c) there,
(2, 0) ∪ (2 + (ℰ^φ_ind ∪ ℰ_(𝔡₀))) ⊂ (1, 0) ∪ (1 + ℰ^φ_ind), as 2 + ℰ^φ_ind = 1 + (1 + ℰ^φ_ind) ⊂ 1 + ℰ^φ_ind and
2 + ℰ_(𝔡₀) = 1 + (1 + ℰ_(𝔡₀)) ⊂ 1 + ℰ^φ_ind, and likewise (3, 0) ∪ (3 + (ℰ^φ_ind ∪ ℰ_(𝔡₀))) ⊂ (2, 0) ∪ (2 + ℰ^φ_ind); so
(i) follows by linearity in ḃ. (ii): r²ġ^Υ_b(0, Ȧ) ∈ 𝒜^((1,0)∪(1+ℰ^φ_ind)∪(1+ℰ_(𝔡₀))), and 1 + ℰ_(𝔡₀) ⊂ ℰ^φ_ind lies in
the ℰ_col built from ℰ^φ_ind. (iii): min Re(ℰ^φ_ind ∪ ℰ_(𝔡₀)) = 𝔡₁ > 0, and in [[eq:is-flat-memb]] the orders 2 and 3
carry no logarithm and the next exponents have real part at least 2 + 𝔡₁ and 3 + 𝔡₁; the leading terms are those of
[[prop:iii-f3-2-2]]. Finally, the states of the table, the towers and the rotation rows are the constructions of
[[prop:iii-d2-3-1]], [[prop:iii-d3-3-1]] and [[prop:iii-f4-5-1]] and their symmetric gradients (proof of
[[lem:iii-i10-2-1]] (b), [[def:iii-i14-1-3]]); the rotation state is h_(b,v1)(V) = ½ġ^Υ_b(0, [A(b), A_V])
([[rem:iii-f3-2-3]]), at a spin change in im ad_(A(b)). ∎

**Theorem {#thm:is-flat-serves}** (Index sets without the offset 𝔡₀.) Whatever the coefficients c_b are, ℰ^φ_ind and
ℰ^(ι,φ)_ind may be taken for ℰ_ind and ℰ^ι_ind in [[sec:uc-index-sets]]: every proof of this paper that uses ℰ_ind and
ℰ^ι_ind holds with them, the memberships of ω̇_b(0, ·) and ġ^Υ_b(0, ·) being read in the forms [[eq:is-flat-memb]].
Let Λ^φ be the set that [[def:iii-i10-1-1]] builds from them, with the least ℰ^C_I and the least ℰ_++. Then Λ^φ ⊂ Λ, Λ
the set built from the index sets as constructed; the only increment of Λ^φ of real part below 1 is 𝔡₁; every increment
of real part at most 3/2 is a sum of the increments 𝔡₁, 1, 1 + δ′₁, 1 + δ₂, 1 + 𝔡₀ and 1 + 2𝔡₀; and k̄_0 = 3, l_* = 50,
η_0 = 𝔡₁ and J_* = 15,000,015 are admissible for them.

*Proof.* *The memberships.* ℰ_ind and ℰ^ι_ind enter the statements of this paper through memberships and lower bounds for
their real parts ([[sec:uc-index-sets]]). ℰ^φ_ind does not depend on b, and min Re ℰ^φ_ind = 𝔡₁ ≥ ε_Υ
([[lem:is-flat-memberships]] (c), [[lem:ec-gauge-gap]]). By [[lem:is-flat-memberships]] (a) every membership of
[[sec:uc-index-sets]] holds with ℰ^φ_ind except those of ω̇_b(0, ·) and ġ^Υ_b(0, ·); these hold in the forms
[[eq:is-flat-memb]], and by [[lem:is-flat-uses]] every statement that the other proofs draw from them holds with
ℰ^φ_ind. ℰ^(ι,φ)_ind is the index set of [[thm:iii-g2-4-2]] for the states of its proof, whose memberships hold with
ℰ^φ_ind by [[lem:is-flat-memberships]] (a) and [[lem:is-flat-uses]]; for a spin change Ȧ ∈ im ad_(A(b)), c_b(Ȧ) = 0
([[thm:is-d0]] (c)). The conditions on ℰ_+ ([[eq:iii-i7-1-2]], [[eq:iii-i8-1-1]], (H3)) are conditions on ℰ_+ alone, met
by the least index set of the proof of [[lem:iii-i10-1-2]] (b) built from ℰ^φ_ind and ℰ^(ι,φ)_ind. The constructions that
[[lem:iii-i10-1-2]] (c) summarises add elements of ℰ_ind to exponents through the memberships of the states, towers and
companions of [[sec:iii-g2-1]], [[def:iii-g2-2-5]] and [[def:iii-i14-1-3]] and of the corrections in
[[thm:iii-g2-4-2]], none of which is ω̇_b(0, ·) or ġ^Υ_b(0, ·) at a spin change outside im ad_(A(b)), and the states
ġ_b(ḃ) enter through 𝒢 and ℰ_col only ((i) and (ii) of [[lem:is-flat-uses]]), that is through the generators π_1𝒢 and
2 + π_1ℰ_col of [[def:iii-i10-1-1]]. So every exponent that they produce with real part at most 3 + ε_+ lies in Λ^φ, with
the logarithmic orders bounded as there.

*The increments.* The increments of Λ^φ are π_1(ℰ^φ_ind ∪ ℰ^(ι,φ)_ind) ∪ {1}. By [[lem:is-flat-memberships]] (c) those of
real part at most 3/2 are among 1, 𝔡₁, 1 + δ₂, 1 + 𝔡₁, 1 + δ′₁, 1 + 2𝔡₁, 1 + 𝔡₀, 1 + 𝔡₀ + 𝔡₁ and 1 + 2𝔡₀
([[eq:is-low]] without 𝔡₀), each a sum of the six numbers listed, and the only one below 1 is 𝔡₁. The six are
increments: 𝔡₁ and 1 + δ′₁ come from the translation corrections (roots 2 + 𝔡₁ and 3 + δ′₁ of type s1), 1 and 1 + δ₂
from the rotation corrections (roots 3 of types s0 and v1 and 3 + δ₂ of type s2), 1 + 𝔡₀ from ω̇_b(1, 0) and 1 + 2𝔡₀ from
the class μ_s0 = −1 − 𝔡₀, whose first step has the leading order 1 − 𝔡₀ (root 2 + 𝔡₀ in both); none of these offsets is
removed in [[def:is-flat-set]].

*Λ^φ ⊂ Λ and the numbers.* By [[lem:is-flat-memberships]] (c), ℰ^φ_ind ⊂ ℰ_ind and ℰ^(ι,φ)_ind ⊂ ℰ^ι_ind; so the sets 𝒢
and ℰ_col built from ℰ^φ_ind lie in those built from ℰ_ind, and the least ℰ_++, the closure of ℰ^♯_+ ∩ {Re < 2} under
fewer additions, lies in the one as constructed. The generators and increments of Λ^φ are therefore among those of Λ,
and Λ^φ ⊂ Λ. The logarithmic orders that l_* and k̄_0 bound ([[def:iii-i10-1-1]]) are at most those as constructed, and
the pole orders and multiplicities are unchanged; so k̄_0 = 3 and l_* = 50 remain admissible ([[prop:is-count]] (b),
[[cor:sp-lstar]]). η_0 is the least real part of the increments, 𝔡₁, and J_* = ⌈5/𝔡₁⌉ + 2 = 15,000,015
([[prop:is-count]] (c)). ∎

**Corollary {#cor:is-flat}** (The gap condition without 𝔡₀.) Take ℰ_ind := ℰ^φ_ind and ℰ^ι_ind := ℰ^(ι,φ)_ind
([[thm:is-flat-serves]]), and let Λ := Λ^φ. Then (G) holds if and only if ε_K < μ♭_Z, and (G⁺) if and only if
ε_+ < μ♭_Z, where μ♭_Z := (n + 1)𝔡₁ − y, with y := 3 − Re ι for the root ι of P_700 of positive imaginary part
([[lem:is-z3]]) and n := ⌊y/𝔡₁⌋ = 394194, satisfies

    3.548125563·10⁻¹⁰ < μ♭_Z < 3.548125564·10⁻¹⁰.

As [[def:iii-i10-1-3]] asks ε_K < ε_Υ, and ε_Υ < 1.46214·10⁻¹⁰ < μ♭_Z ([[lem:ec-gauge-gap]]), (G) then imposes
nothing beyond the other conditions of [[def:iii-i10-1-3]] and [[eq:iii-i9-1-1]]. For ε_+ ∈ (0, μ♭_Z),
1,283,560,912 ≤ N_Λ ≤ 3,683,190,611. On the part Λ_ℬ of Λ built from the generators other than 1 + 𝒵, (G) holds if and
only if ε_K < μ♭ := λ_♯ + 4470304𝔡₁ − 3 ∈ (5.0190·10⁻⁸, 5.0193·10⁻⁸) ([[prop:gap-sums]]).

*Proof.* The increments: by [[thm:is-flat-serves]], every increment of real part at most 3/2 is a sum of 𝔡₁, 1,
1 + δ′₁, 1 + δ₂, 1 + 𝔡₀ and 1 + 2𝔡₀, each of which is an increment, and the only increment of real part below 1 is 𝔡₁.
*The part Λ_ℬ.* As in [[thm:is-gap]], the targets are
y = 1.4901, 0.4901, 0.4901 − δ′₁, 0.4901 − δ₂, 0.4901 − 𝔡₀, 0.4901 − 2𝔡₀ (third window and λ_♯ + 1 + 𝔡₀ + ℕ₀𝔡₁ near
3), 1 − c and 1/2 − c, and the least excess is ⌈y/𝔡₁⌉𝔡₁ − y. By the column "frac" of the table of [[thm:is-gap]] and
the values 1470297.2661 and 1470293.2661 of y/𝔡₁ at 0.4901 − 𝔡₀ and 0.4901 − 2𝔡₀, (1 − frac)𝔡₁ is least at y = 1.4901,
where it is μ♭, and every other is above 1.3888·10⁻⁷. *The elements of Z₃.* The proof of [[prop:is-lambda]] uses of the
increments only those of real part below 1, here 𝔡₁ alone; so every element of Λ ∖ Λ_ℬ has real part greater
"""

# the rest of cor:is-flat is copied verbatim from HEAD lines 3724-3736 by the builder

D4 = r"""1.67472·10¹³ elements below 3 + ε_+. The index sets ℰ^φ_ind and ℰ^(ι,φ)_ind of [[def:is-flat-set]] omit 𝔡₀ whatever
the coefficients c_b of [[def:is-cb]] are ([[thm:is-flat-serves]]); with them (G) holds for every ε_K < μ♭_Z, so for
every ε_K < ε_Υ, and N_Λ ≤ 3,683,190,611 ([[cor:is-flat]]), and the choice of [[def:uc-choice]] takes them. Two things
are not determined by this paper: the coefficients c_b at a rotating b ([[prop:is-cb-normal]], [[rem:is-cb-open]]),
which no bound of this chapter uses, and whether an admissible ℰ_ind can omit 𝔡₁."""

D5 = r"""with ℰ_ind as constructed, (G) fails at every ε_K ≥ 1.6417·10⁻¹⁴ ([[cor:uc-two-offsets]]). The root
ι^Υ_(s0,2) = 2 + 𝔡₀ of (□^Υ_b)^(0) lies above the weights in (0, ι^Υ_(s1,2)) at which [[prop:iii-d2-3-1]] solves for the
corrections of the states, and these corrections start at the order (2, 0), so an index set in which they are recorded
relative to their leading orders keeps the offset 𝔡₀ wherever a term at that root has a nonzero coefficient. At b₀ the
operator commutes with the rotations, and the corrections of the states of types s1 and v1 do not meet the roots of
type s0. At a rotating b the metric couples the angular types at the order |x|⁻³ ([[eq:iii-d2-2-2]]), and ℰ_ind is one
index set serving at every b near b₀. Of the constructions of leading order 2 only ω̇_b(0, ·) can have such a term, with
the coefficients c_b of [[def:is-cb]] ([[thm:is-d0]]), which this paper does not determine at a rotating b. Recorded
relative to the order 1, as the terms of ω̇_b(1, 0) at the same root are, these terms need only the offsets
1 + 𝔡₀ + ℕ₀, and the index sets ℰ^φ_ind and ℰ^(ι,φ)_ind obtained so omit 𝔡₀ and serve whatever c_b is
([[thm:is-flat-serves]]). With them (G) holds for every ε_K < μ♭_Z, where μ♭_Z > ε_Υ ([[cor:is-flat]])."""

D6 = r"""**Definition {#def:uc-choice}** (An admissible choice.) At the computational point take ℰ_ind := ℰ^φ_ind and
ℰ^ι_ind := ℰ^(ι,φ)_ind ([[def:is-flat-set]], [[thm:is-flat-serves]]), ℰ^C_I the least index set satisfying (2)–(3) of
[[def:iii-c-3-1]], ℰ_++ the least choice in [[eq:iii-i8-1-1]], and

    ε_Υ := 1.4619·10⁻¹⁰,     ε_K := 9.99·10⁻¹⁴,     ε_+ := 9.995·10⁻¹⁴,     l_* := 50,     k̄_0 := 3."""

D7a = r"""    Δβ_0 := 0.999²ε_K = 9.97002999·10⁻¹⁴,     Δτ_0 := 0.999ε_Υ = 1.4604381·10⁻¹⁰.                      {#eq:uc-deltas}"""

D7b = r"""0 < ε_K < ε_+ < min(δ_♯, ε_ind), and 9.99·10⁻¹⁴ < 9.995·10⁻¹⁴ < 1.9413·10⁻⁸ < δ_50, while
δ_♯ = λ_♯ − 3/2 = 0.0099. *(G).* By [[cor:is-flat]], for the set Λ that [[def:iii-i10-1-1]] builds from the index sets
of [[def:uc-choice]], (G) holds if and only if ε_K < μ♭_Z, and μ♭_Z > 3.548125563·10⁻¹⁰ > 9.99·10⁻¹⁴ = ε_K. Also
ε_K < ε_Υ, as [[def:iii-i10-1-3]] asks. *(G⁺) and the exactness conditions.* By [[cor:is-flat]] and its proof, μ♭_Z is
the least excess above 3 of the real parts of the elements of Λ, and ε_+ = 9.995·10⁻¹⁴ < μ♭_Z; so no λ ∈ Λ has real
part in (3, 3 + ε_+], which is (G⁺) of"""

D7c = r"""δ₄ + ℓ_3 + 2ε < ε_g, where ℓ_3 = α − 4 − ε < ε_K; it exists, as ε_K + ε ≤ 9.99·10⁻¹⁴ + 1.4619·10⁻¹³ < ε_g. *α.* An
admissible α ≥ 3 is a number in (4 + ε_K − ε′_0, 4 + ε_K], ε′_0 = ½ min(ε_K, ε_+ − ε_K) = ½(ε_+ − ε_K) =
2.5·10⁻¹⁷, off a finite set ([[def:iii-i10-1-3]]), and (A_J), (Ex3) and (Ex4) exclude finitely many more"""

D8a = r"""**Lemma {#lem:uc-gaps}** (The least real parts of the increments.) For the index sets as constructed, and for those of
[[def:uc-choice]], min Re ℰ_ind = min Re ℰ^ι_ind = η_0 = 𝔡₁. Hence [[lem:ec-counts]] (d) and (e) hold with 𝔡₁ in place
of ε_Υ, and [[prop:ec-upper]] holds with"""

D8b = r"""*Proof.* By [[eq:is-low]] the least exponent of ℰ_ind is 𝔡₁; by [[prop:is-iota]] the exponents of ℰ^ι_ind of real part
at most 5 are those of ℰ_ind, the integers 1, …, 5 and numbers of real part greater than 3; so both least real parts
are 𝔡₁, and η_0 = 𝔡₁ ([[prop:is-count]] (c)). For ℰ^φ_ind and ℰ^(ι,φ)_ind both least real parts are 𝔡₁, and η_0 = 𝔡₁,
by [[lem:is-flat-memberships]] (c) and [[thm:is-flat-serves]]. The proof of [[lem:ec-counts]] (d) uses ε_Υ only as a
lower bound for"""

D9 = r"""**Lemma {#lem:uc-lambda}** (The numbers of [[def:iii-i10-1-1]].) At the choice of [[def:uc-choice]]:

(a) N_Λ = #(Λ ∩ {Re < 3 + ε_+}) is an integer with N_Λ ≤ 3,683,190,611 < N̄_Λ := 77,112,616,084;

(b) k̄_0 = 3, l_* = 50, η_0 = 𝔡₁ and J_* = 15,000,015, so that J′ := (J_* + 1)(l_* + 1) = 765,000,816;

(c) listed in an order of non-decreasing real part as λ_1, …, λ_(N_Λ), the elements of Λ ∩ {Re < 3 + ε_+} have n(λ_i) ≤
i − 1 and k̄(λ_i) ≤ k̄_0 + J′i ≤ k̄_max := k̄_0 + J′N̄_Λ = 58,991,214,228,154,724,547;

(d) d_Φ = 62N_Λ + 2 ≤ d̄_Φ := 62N̄_Λ + 2 = 4,780,982,197,210, and d_FM, d_Ψ ≤ 62N̄_Λ + 10 = 4,780,982,197,218.

*Proof.* (a) N_Λ ≤ 3,683,190,611 is [[cor:is-flat]], as ε_+ < μ♭_Z. N̄_Λ is taken larger, so that 4k̄_max + 24 exceeds
I_base + 22,119 ([[prop:uc-dependence]], [[eq:cs-iterations]]): with R_b = 10,030,060,100,152 ([[eq:uc-levels]]),
I_base + 22,119 = 235,964,856,912,243,213,665 < 235,964,856,912,618,898,212 = 4k̄_max + 24. (b) [[thm:is-flat-serves]]
gives that k̄_0 = 3, η_0 = 𝔡₁, J_* = 15,000,015 and l_* = 50 are admissible; and 15,000,016 · 51 = 765,000,816. (c) The
λ′ ∈ Λ with Re λ′ < Re λ_i lie in Λ ∩ {Re < 3 + ε_+} and come before λ_i in the list, so n(λ_i) ≤ i − 1; then
[[def:iii-i10-1-1]] gives k̄(λ_i) = k̄_0 + J′(n(λ_i) + 1) ≤ k̄_0 + J′i, and i ≤ N_Λ ≤ N̄_Λ. (d) is [[lem:uc-phi-loss]]
with (a), as 62 · 77,112,616,084 = 4,780,982,197,208. ∎"""

D10 = r"""(iii) N_Λ, k̄_0, l_*, J_* and the admissible ε_K (through (G)) are fixed by the exponents and logarithmic orders of the
index sets of [[sec:uc-index-sets]] and by the orders of the poles of N_ι⁺(L̄, ·)⁻¹ at real part at most 5. For the index
sets as constructed and the least ℰ^C_I, (G) holds exactly for ε_K < μ_Z, where 1.6747856·10⁻¹⁷ < μ_Z < 1.6747859·10⁻¹⁷
([[thm:is-gap]], [[eq:is-mu-z]]); N_Λ ≤ 909,507,124,095,312, k̄_0 = 3 is the least admissible bound and J_* = 15,000,015
([[prop:is-count]]); and l_* = 50 is admissible ([[cor:sp-lstar]]). For the index sets ℰ^φ_ind and ℰ^(ι,φ)_ind of
[[def:is-flat-set]], which omit 𝔡₀, (G) holds exactly for ε_K < μ♭_Z, where μ♭_Z > 3.548125563·10⁻¹⁰ > ε_Υ, and
N_Λ ≤ 3,683,190,611 ([[cor:is-flat]]); k̄_0 = 3, l_* = 50 and J_* = 15,000,015 are admissible for them
([[thm:is-flat-serves]]). Memberships and least real parts alone fix no admissible ε_K ([[prop:uc-no-eps]])."""

# (id, title, file, first, last, new); for P3 the new text is D3 + verbatim tail lines 3724..3736
D14 = r"""**Theorem {#thm:is-d0}** (When ℰ_ind can omit 𝔡₀ with the memberships as stated.) (a) For ℰ_ind as constructed,
𝔡₀ ∈ π_1ℰ_ind ([[cor:uc-two-offsets]] (b)), at every b."""

D15 = r"""and at every b with A = 0, and c_(m,OAOᵀ)(OȦOᵀ) = c_(m,A)(Ȧ) for O ∈ SO(4). This paper does not determine c_b at a
rotating b. With the memberships of ω̇_b(0, ·) and ġ^Υ_b(0, ·) read relative to the order 1, index sets that omit 𝔡₀
serve whatever c_b is ([[thm:is-flat-serves]])."""

D16 = r"""for any ε_K, ε_+ with 0 < ε_K < ε_+ < μ(h), the choice of [[def:uc-choice]] with these ε_K and ε_+ and with the
index sets as constructed, and that of [[def:cs-choices]], is admissible, and d_acc ≤ d_R ≤ D_acc, d_NM ≤ D_NM and
N_NM ≤ 21D_NM + 6, with D_acc and D_NM of"""


ENTRIES = [
    ("T1", "sec:is, the opening paragraph: its last part", CH71, 2911, 2919, D1),
    ("T2", "sec:is-smaller, the opening paragraph", CH71, 3632, 3633, D2),
    ("T3", "six new results before cor:is-flat, and cor:is-flat rewritten", CH71, 3715, 3749, None),
    ("T4", "rem:is-summary, its last part", CH71, 3770, 3774, D4),
    ("T5", "rem:uc-offset-d0, its second half", CH71, 2419, 2427, D5),
    ("T6", "def:uc-choice, the opening and the display eq:uc-choice", CH71, 2606, 2610, D6),
    ("T7", "lem:uc-admissible, the display eq:uc-deltas", CH71, 2627, 2627, D7a),
    ("T8", "lem:uc-admissible, proof: the constants, (G) and (G⁺)", CH71, 2633, 2638, D7b),
    ("T9", "lem:uc-admissible, proof: ε and α", CH71, 2648, 2650, D7c),
    ("T10", "lem:uc-gaps, statement", CH71, 2669, 2671, D8a),
    ("T11", "lem:uc-gaps, proof: the first sentences", CH71, 2675, 2677, D8b),
    ("T12", "lem:uc-lambda, statement and proof", CH71, 2685, 2700, D9),
    ("T13", "thm:uc-reduction (iii)", CH71, 2583, 2588, D10),
    ("T14", "thm:is-d0, the title and (a)", CH71, 3670, 3671, D14),
    ("T15", "thm:is-d0 (c), its last sentence", CH71, 3681, 3682, D15),
    ("T16", "thm:tr-transfer (iii)", CH71, 5587, 5588, D16),
]
