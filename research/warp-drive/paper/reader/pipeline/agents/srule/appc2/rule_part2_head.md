#### The cell problem {#sec:appc-cells}

The unknowns of a cell are the numbers G^F_abk ∈ 𝔽 at its nodes, F ∈ {R, m, n, W, s}; they stand for
(F − F_s)/(v − 1/2)⁴, F_s the seed's field (zero for m, n and s). The cells are treated column by column, from i = 0
upward, and in each column row by row from j = 0 upward. Cell (i, j) receives a left edge L^F_bk (F ≠ s) and, for
j ≥ 1, a lower edge T^F_ak (all F) and lower values s_ak^bot:
- the left edge of cell (0, j) is the data of [[def:appc-rule-data]]; that of cell (i, j), i ≥ 1, is the right edge of
  cell (i − 1, j), resampled by [[def:appc-resample]] when cell (i − 1, j) belongs to another segment;
- the lower edge and the lower values of cell (i, j), j ≥ 1, are the top edge and the top values of cell (i, j − 1).

**Definition {#def:appc-cell}** (The cell map.) Let (i, j) be a cell with the notation of [[def:appc-grid]].

(a) The boundary term. In row 0, B^F_abk := L^F_bk for F ≠ s and B^s_abk := 0. In rows j ≥ 1,

    B^F_abk := (η₄ ⊙ T^F_ak + e₄ ⊙ L^F_bk − η₄ ⊙ T^F_0k) ⊘ e₄   (F ≠ s),
    B^s_abk := (η₄ ⊙ T^s_ak + (v_b − v^(j)) ⊙ s_ak^bot) ⊘ e₄,

with e₄ that of the node v_b.

(b) The jets. For a family G = (G^F_abk) put, for each node (a, b, k),

    G^F_v := (D_v ⋆_b G^F) ⊙ (1 ⊘ h_v),   G^F_ξ := (D_ξ ⋆_a G^F) ⊙ (1 ⊘ h_ξ)  (F = R, m, n),
    G^F_x := D¹ ⋆_k G^F,   G^F_xx := D² ⋆_k G^F  (F ≠ s),   G^F_vx := D¹ ⋆_k G^F_v,

and, with e₃, e₄ of the node v_b and u_ξ of [[eq:appc-rule-seed]] at (ξ_a, v_b),

    D^F := e₄ ⊙ G^F,   D^F_x := e₄ ⊙ G^F_x,   D^F_xx := e₄ ⊙ G^F_xx,   D^F_u := e₄ ⊙ G^F_ξ ⊙ (1 ⊘ u_ξ),
    D^F_v := 4 (e₃ ⊙ G^F) + e₄ ⊙ G^F_v,   D^F_vx := 4 (e₃ ⊙ G^F_x) + e₄ ⊙ G^F_vx,                   {#eq:appc-rule-d}

D^F_xx for F ≠ s and D^F_u for F = R, m, n. With the seed's values at (ξ_a, v_b) and x := x_k, the jets J(G) at the
node are the thirty-one numbers

    R := R_s + D^R,   R⁻¹ := 1 ⊘ R,   e^S := exp S,   e^(−S) := exp(−S),
    with S := (D^m + x ⊙ D^m + D^n − x ⊙ D^n) ⊘ 3,
    Ω² := Ω_s² ⊙ exp(2 D^W),   Ω⁻² := (1 ⊘ Ω_s²) ⊙ exp(−2 D^W),
    R_u := ∂_uR_s + D^R_u,   R_v := ∂_vR_s + D^R_v,   R_x := D^R_x,   R_xx := D^R_xx,   R_vx := D^R_vx,
    W_v := ∂_vW_s + D^W_v,   W_x := D^W_x,   W_xx := D^W_xx,   W_vx := D^W_vx,
    m := D^m,   m_u := D^m_u,   m_v := D^m_v,   m_x := D^m_x,   m_xx := D^m_xx,   m_vx := D^m_vx,
    n, n_u, n_v, n_x, n_xx, n_vx  likewise from D^n,      s := D^s,   s_v := D^s_v,   s_x := D^s_x,   s_vx := D^s_vx.

The names stand for the fields of [[eq:appc-seedform]], their derivatives, 1/R, e^(±S) and Ω^(±2); each is the
number just defined, not an exact value. J_s denotes the jets with every D
equal to 0.

(c) The right-hand side. For jets J and the node's x, the five numbers X(J) = (X_R, X_m, X_n, X_W, X_s) are given by
the following sequence of definitions, read from top to bottom, each line with the conventions of [[def:appc-arith]]: a
product a ⊙ b ⊙ c is (a ⊙ b) ⊙ c, a minus sign before a single symbol negates it, the sums are exact, and every rational
constant q stands for ⌊q⌋_B. The symbols t₀, …, t₂₂₅ and r₁, …, r₅ are local to one evaluation.

