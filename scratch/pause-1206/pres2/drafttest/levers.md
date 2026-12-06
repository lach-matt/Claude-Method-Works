
**What each lever became.**
1. *The decomposition.* Taken, as far as it goes. In the k-orthonormal frame F^Φ = (E_+, E_−, e_x, e_1, e_2) each of the
   eight tensors 𝒲_q of eq:tl5-hf-residual has one component (𝒲_xx three diagonal ones), so at J = ∅ the decomposition
   is orthogonal and |R̂ic| is the root sum of squares of eq:tl5-hfphi-identity, exactly. For J ≠ ∅ the Lie derivatives
   spread each 𝒲_q over several components; the lemma bounds each component of ℒ^J R̂ic and takes the root sum of
   squares over the 25 slots (Minkowski gives back the old sum). The triangle inequality over U is avoidable: the terms
   with one (q, α) multiply the same ∂^α r_q and are added before the absolute value (c^(q,α)_MN). Across q and α it is
   not: the certificates bound each derivative of each f̃_ab separately and fix no sign, so a component's bound must
   add the terms. No frame makes the ℒ^J 𝒲_q orthogonal for all J at once.
2. *The frame factors.* Not artefacts: 2|T|⁻² = 1/(2cΩ̂²) on f̃_ll, |T|²/2 on f̃_nn, (√2/|T|)√w and (|T|/√2)√w on f̃_lx,
   f̃_nx are the k-lengths of l and n̂ against the unit vectors E_±, i.e. the closing's own norm, and the identity holds
   with equality. What was an artefact is that the triangle inequality over q attached the norm of each whole 𝒲_q to
   its term, and the old program's √15 ρ⁻¹, which leaves the factors out and is not a bound. The residual's
   components are taken in its own frame (l, n̂, e_x, e_1, e_2), where the factors are absent (the f̃_ab), and the
   conversion to the closing's frame is made once, slot by slot, with the exact factor: that is lem:tl5-hfphi-frame
   and the frame form of lem:tl5-hfphi-residual.
3. *The chart near u*.* No change of Appendix C's element charts is proposed. (i) Near u* the growth of t′ is
   cancelled: a T-letter brings c ê₃, so its u-derivative enters with c t′, and for Appendix C's charts (ξ = arsinh((u
   + 1)/a), t = (ξ − m_i)/h_i) c|t′| ≤ (1 + |u|)/(2u²h_i) ≤ 1/h_i on u ≤ −1; on the use intervals its largest values
   are 0.27, 0.58 (D_A), 0.33, 0.66 ((2, D*)) and 0.28, 0.66, 0.99 ((1, D*)), against 1/h_i of 0.76–1.65. With the
   chart factors taken at the point (n_α, p^(i)_γ) this is what the bound sees. (ii) A rescaled chart moves factors
   between the conversion and the certificates term by term (t → t/λ: t_(ab) → λ^(−b) t_(ab), B_(ab,β) → λ^(β₁)
   B_(ab,β)), so it changes nothing in a product B_(ab,β) n_α; it acts only through B^Ξ, the maximum over the orders of
   μ^(|β|/2) B_(ab,β), and can lower the bound only where those are unbalanced across orders. The remark states that
   the scales may be chosen per set after the certificates are known; the gain cannot be measured before the
   certificates are entered. (iii) What RIG-S1 read as growth with t′ (10^0.1 at u = −10 to 10^3.7 at u = −1.26) is
   the growth of ρ⁻¹ = √72/R⁴ and of 1/(2cΩ̂²) toward u*: the maximising words of 𝒢_J(1) at every node are (K13)^k,
   which carry no u-derivative. Measured below: the element charts raise 𝒢_j at small μ against RIG-S1's global chart
   (h = 2.25, h′ = 3/2), and leave the ϱ_t factor unchanged.
4. *The order of sups and products.* Taken twice. The chart factors, the a^U_α and the tensor factors are taken at one
   point and one supremum is taken of the whole expression (in eq:tl5-hfxi-residual each term is a product of
   suprema); and the squares over the words of one length are added at one point before the supremum (𝒢^Φ_(j′) of
   (b)), which lem:tl5-hfxi-residual takes word by word. The cells of (c) may be any open subsets of an element with
   its chart and certificate, so finer coverings bring the cell function toward the pointwise value.
5. *ϱ_t.* Stated on the f̃_ab with the factor, per element: ϱ_ij := ϱ_t/(2𝒢^ϱ_ij), 𝒢^ϱ_ij := max_(|J|≤3) 𝒢^Φ_J on the
   element's interior with its chart and μ = 1, ϱ_t staying one tenth of the bound of ϱ that the closing needs
   (lem:tl5-hfphi-residual (c), from (d) of lem:tl5-hfxi-residual, which takes the maximum over the cells of the
   products). The certificate B^ϱ_ij is then held directly against a number of its own element, and the elements away
   from u* get the larger allowance their own factor permits. A target on the converted quantity |ℒ^J(2R̂ic)| would
   need a certificate of that quantity, which Appendix C's elements do not produce: they certify chart derivatives of
   the f̃_ab. f is restated in the same way (2f 𝒮₀[𝒢] one tenth of the bound of 𝒮[s₄[2R̂ic]]), with its per-element
   form f_ij unchanged.
