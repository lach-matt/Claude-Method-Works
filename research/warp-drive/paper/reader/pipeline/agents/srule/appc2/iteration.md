#### The iteration in a cell {#sec:appc-iteration}

The fixed point of P is approached by outer steps: each forms the defect of P in 𝔽 and corrects it by sweeps of the
linearised map in a short arithmetic whose rounding is relative.

**Definition {#def:appc-short}** (The short arithmetic.) Let 𝔻 be the set of the numbers 0 and ±m 2^e with integers
1 ≤ m < 2^53 and −1074 ≤ e ≤ 971. Each nonzero element of 𝔻 has exactly one such form with 2^52 ≤ m < 2^53, or with
e = −1074 and m < 2^52; m is its mantissa. For a real number y with |y| ≤ (2^53 − 1) 2^971, rd y is the element of 𝔻
nearest to y, and of two equally near the one with even mantissa; rd y is not defined for larger |y|. For x, y ∈ 𝔻 and
finite families a, g in 𝔻 of equal length n,

    x ⊕ y := rd(x + y),   x ⊖ y := rd(x − y),   x ⊗ y := rd(x y),   x ⊘_𝔻 y := rd(x/y),
    ⟨a, g⟩_𝔻 := ((⋯((a₁ ⊗ g₁) ⊕ (a₂ ⊗ g₂)) ⊕ ⋯) ⊕ (a_n ⊗ g_n)),                                          {#eq:appc-short}

the sum taken in the order of the index; A ⋆^𝔻_l g is formed from ⟨·,·⟩_𝔻 as A ⋆_l g from ⟨·,·⟩. Negation is exact.
A sum of more than two terms written in the rule is formed from the left, in the order written. These are the
operations of the binary64 format of the IEEE standard [[pending:ref-ieee-754]], with rounding to nearest and ties to
even, each operation rounded once.

**Definition {#def:appc-iteration}** (The iteration.) In a cell with the counts N_o and N_i of its segment, start from
G := B and carry out N_o outer steps; the cell's values are G after the last one. An outer step is:

(i) the defect r := P(G) − G, formed in 𝔽 by [[def:appc-cell]]; if r = 0 the step leaves G unchanged, and otherwise ν
is the integer with 2^(−ν) ≤ max |r^F_abk| < 2^(1−ν), the maximum over all entries of r;

(ii) the scaled defect r̃ := rd(2^ν r) entrywise, d := r̃, and then N_i times d := r̃ ⊕ I_𝔻(d) entrywise, with I_𝔻 of
(iv);

(iii) the update G := G + ⌊2^(−ν) d⌋_B entrywise (2^(−ν) d is a rational number).

(iv) The linearised map. For a family d in 𝔻, I_𝔻(d) is formed in 𝔻 by the operations of [[eq:appc-short]], from the
jets J̄ := rd J(G) of the current G at each node (each of the thirty-one numbers rounded by rd), and from the cell's
numbers of [[def:appc-grid]] and [[def:appc-cell]], each replaced by its rd (the matrices, h_ξ, h_v, 1 ⊘ h_ξ, 1 ⊘ h_v,
e₂, e₃, e₄, 1 ⊘ e₂, 1 ⊘ e₃, u_ξ, 1 ⊘ u_ξ and the angular nodes; a rational constant q stands for rd q):
- the D-quantities Ḋ^F, Ḋ^F_x, Ḋ^F_xx, Ḋ^F_v, Ḋ^F_vx and Ḋ^F_u are those of (b) of [[def:appc-cell]] with d in place
  of G, ⊗ in place of ⊙, ⊕ in place of +, ⊘_𝔻 in place of ⊘ and ⋆^𝔻 in place of ⋆ (the integer multiple 4(·) is 4 ⊗ (·));
- the tangent jets are Ṙ := Ḋ^R, (R⁻¹)˙ := −((R̄⁻¹ ⊗ R̄⁻¹) ⊗ Ḋ^R), Ṡ := (((Ḋ^m ⊕ (x̄ ⊗ Ḋ^m)) ⊕ Ḋ^n) ⊖ (x̄ ⊗ Ḋ^n)) ⊘_𝔻 3,
  (e^S)˙ := ē^S ⊗ Ṡ, (e^(−S))˙ := −(ē^(−S) ⊗ Ṡ), (Ω²)˙ := Ω̄² ⊗ (2 ⊗ Ḋ^W), (Ω⁻²)˙ := −(Ω̄⁻² ⊗ (2 ⊗ Ḋ^W)), where R̄⁻¹,
  ē^(±S), Ω̄^(±2) and x̄ are the rd of R⁻¹, e^(±S), Ω^(±2) and x, and for each of the other twenty-four jets the
  corresponding Ḋ (for R_u it is Ḋ^R_u, for m_vx it is Ḋ^m_vx, and so on);
- the sequence of (c) is evaluated in 𝔻 for pairs: each symbol carries a value ā and a tangent ȧ, the jets carry the
  values J̄ and the tangent jets, x and the rational constants carry tangent 0; a product a ⊙ b gives the value ā ⊗ b̄
  and the tangent (ȧ ⊗ b̄) ⊕ (ā ⊗ ḃ), a sum or difference of terms gives the values and the tangents summed with ⊕ and
  ⊖ from the left in the order written, and a negation negates both;
- with the tangents Ẋ_F of the outputs, Ψ̇^F := ū_ξ ⊗ Ẋ_F (F = R, m, n, W) and Φ̇ := Ẋ_s, and I_𝔻(d) is the right side
  of [[eq:appc-rule-int]] with Ψ̇, Φ̇ in place of Ψ, Φ, the operations of [[eq:appc-short]] in place of those of
  [[eq:appc-arith]], and the rounded numbers.

In exact arithmetic I_𝔻 is the derivative of I at G, so an outer step is a Newton step whose linear system is solved
approximately by N_i sweeps; the scaling by 2^ν places the defect where 𝔻 resolves it. The rounding of each outer step
is fixed by (i)–(iv), so the iteration is part of the definition like every other step.
