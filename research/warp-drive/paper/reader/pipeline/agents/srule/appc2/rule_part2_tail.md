
(d) The map. For a family G put, at each node, with J := J(G) and u_ξ at (ξ_a, v_b),

    Ψ^F := u_ξ ⊙ (X_F(J) − X_F(J_s))   (F = R, m, n, W),       Φ := X_s(J) − X_s(J_s),

and define I(G) by

    row 0:        I^F := h_ξ ⊙ (Q_ξ ⋆_a (W ⋆_b (Ψ^F ⊙ (1 ⊘ e₃)))),      I^s := V ⋆_b (Φ ⊙ (1 ⊘ e₂)),
    rows j ≥ 1:   I^F := (h_ξ ⊙ h_v ⊙ (Q_ξ ⋆_a (Q_v ⋆_b Ψ^F))) ⊘ e₄,     I^s := (h_v ⊙ h_v ⊙ (QQ_v ⋆_b Φ)) ⊘ e₄,
                                                                                                      {#eq:appc-rule-int}

for F = R, m, n, W, the factors e₂, e₃, e₄ being those of the node v_b of the entry. The cell map is
P(G) := B + I(G).

(e) The edges. When the cell's values G are fixed ([[def:appc-iteration]]), its right edge is G^F_(p_ξ b k) for
F = R, m, n, W, its top edge is G^F_(a p_v k) for all F, and its top values are

    s_ak^top := s_ak^bot + h_v ⊙ ⟨((Q_v)_(p_v b))_b, (Φ_abk)_b⟩,

with s^bot := 0 in row 0 and Φ that of the last evaluation of P in [[def:appc-iteration]].

In exact arithmetic I is the Goursat integration of the cell: the double integral of Ψ in ξ and v and the double integral
of Φ in v, in the form that divides nothing by (v − 1/2)⁴ near N₀, since W and V are the operators
q ↦ σ⁻⁴ ∫_0^σ s³ q and φ ↦ σ⁻⁴ ∫_0^σ (σ − s) s² φ on the interpolating polynomials. A fixed point of P solves the
collocation equations of the cell, and B carries the data of its left and lower edges.

**Remark {#rem:appc-rhs-origin}** (What the sequence evaluates.) In exact arithmetic, with exact jets of a metric of the
class, X_R, X_m, X_n, X_W and X_s are the values of ∂_u∂_vR, ∂_u∂_vm, ∂_u∂_vn, ∂_u∂_vW and ∂_v²s determined by the five
equations f̃_11 − f̃_xx = 0, f̃_22 − f̃_xx = 0, f̃_xx = 0, f̃_ln = 0 and f̃_lx = 0 of [[eq:appc-regular]], the first two
divided by 1 + x and 1 − x, which divide them as polynomials [[pending:appc-evolution-identity]]. This is why a fixed
point of the cell maps approximates the solution of the characteristic problem. Neither the definition of ĝ nor its
certificate uses it.
