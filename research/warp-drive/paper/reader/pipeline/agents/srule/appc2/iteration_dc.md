
#### The iteration in a cell {#sec:appc-iteration}

The fixed point of P is approached by outer steps, each of which forms the defect of P in the arithmetic of 𝔽 and
corrects it by sweeps of the linearised map in a shorter fixed-point arithmetic.

**Definition {#def:appc-iteration}** (The iteration.) Let B′ := 64, 𝔽′ := 2^(−B′) ℤ, and let ⊙′, ⊘′, ⟨·,·⟩′ and ⋆′ be the
operations of [[eq:appc-arith]] with B′ in place of B. For y ∈ 𝔽 put ȳ := ⌊y⌋_B′. In a cell with its N_o and N_i
(of its segment), start from G := B and carry out N_o outer steps; the cell's values are G after the last one. An
outer step is:

(i) the defect r := P(G) − G, formed in 𝔽 by [[def:appc-cell]]; if r = 0 the step leaves G unchanged, and otherwise ν
is the integer with 2^(−ν) ≤ max |r^F_abk| < 2^(1−ν), the maximum over all entries of r;

(ii) the scaled defect r̃ := ⌊2^ν r⌋_B′ entrywise, d := r̃, and then N_i times d := r̃ + I′(d), with I′ of (iv);

(iii) the update G := G + ⌊2^(−ν) d⌋_B entrywise.

(iv) The linearised map. For a family d in 𝔽′, I′(d) is formed in 𝔽′ from the jets J̄ := (J(G))‾ of the current G at
each node, each of the thirty-one numbers rounded down to 𝔽′, and from the cell's numbers of [[def:appc-grid]] and
[[def:appc-cell]], each rounded down to 𝔽′ (the matrices, h_ξ, h_v, 1 ⊘ h_ξ, 1 ⊘ h_v, e₂, e₃, e₄, 1 ⊘ e₂, 1 ⊘ e₃, u_ξ,
1 ⊘ u_ξ and the angular nodes; the rational constants q stand for ⌊q⌋_B′):
- the D-quantities Ḋ^F, Ḋ^F_x, Ḋ^F_xx, Ḋ^F_v, Ḋ^F_vx and Ḋ^F_u are those of (b) of [[def:appc-cell]] with d in place
  of G and the primed operations;
- the tangent jets are Ṙ := Ḋ^R, (R⁻¹)˙ := −(R̄⁻¹ ⊙′ R̄⁻¹ ⊙′ Ḋ^R), Ṡ := (Ḋ^m + x̄ ⊙′ Ḋ^m + Ḋ^n − x̄ ⊙′ Ḋ^n) ⊘′ 3,
  (e^S)˙ := ē^S ⊙′ Ṡ, (e^(−S))˙ := −(ē^(−S) ⊙′ Ṡ), (Ω²)˙ := Ω̄² ⊙′ (2 Ḋ^W), (Ω⁻²)˙ := −(Ω̄⁻² ⊙′ (2 Ḋ^W)), where R̄⁻¹,
  ē^(±S), Ω̄^(±2) are entries of J̄, and for each of the other twenty-four jets the corresponding Ḋ (for R_u it is
  Ḋ^R_u, for m_vx it is Ḋ^m_vx, and so on);
- the sequence of (c) is evaluated in 𝔽′ for pairs: each symbol carries a value ā and a tangent ȧ, the jets carry the
  values J̄ and the tangent jets, x and the rational constants carry tangent 0; a product a ⊙ b gives the value ā ⊙′ b̄
  and the tangent ȧ ⊙′ b̄ + ā ⊙′ ḃ, a sum or difference gives the sum or difference of values and of tangents, and a
  negation negates both;
- with the tangents Ẋ_F of the outputs, Ψ̇^F := ū_ξ ⊙′ Ẋ_F (F = R, m, n, W) and Φ̇ := Ẋ_s, and I′(d) is the right side of
  [[eq:appc-rule-int]] with Ψ̇, Φ̇ in place of Ψ, Φ, the primed operations and the rounded numbers.

In exact arithmetic I′ is the derivative of I at G, so an outer step is a Newton step whose linear system is solved
approximately by N_i sweeps; the scaling by 2^ν keeps the defect at full resolution in the shorter arithmetic. The
rounding of each outer step is fixed by (i)–(iv), so the iteration is part of the definition like every other step.
