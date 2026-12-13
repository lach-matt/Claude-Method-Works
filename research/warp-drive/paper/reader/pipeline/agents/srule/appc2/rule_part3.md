#### Segments, resampling and the hand-off {#sec:appc-segments}

**Definition {#def:appc-resample}** (Resampling in angle.) Let L = (L_k)_(0≤k≤M) be values at the angular nodes of
degree M and M′ ≥ 1. The values of L at the angular nodes of degree M′ are

    L′_k′ := ⟨(ĉ(n k′, M′))_(0≤n≤M), (c_n)_(0≤n≤M)⟩   (0 ≤ k′ ≤ M′),   where   c := Ĉ^(x,M) ⋆_k L.

In exact arithmetic c are the Chebyshev coefficients of the polynomial of degree M through the values L, and L′ its
values at the nodes cos(πk′/M′), since T_n(cos(πk′/M′)) = cos(πnk′/M′).

When a cell of one segment receives its left edge from a cell of another segment, each field of the edge is resampled,
for each node v_b, from the M of the sending segment to the M of the receiving one.

**Definition {#def:appc-handoff}** (The hand-off state.) The hand-off state of a segment is the right edge of its last
column: the numbers G^F_(p_ξ b k) of the cells (i, j), 0 ≤ j < n_r, of that column, for F = R, m, n, W, before any
resampling. With the data of [[def:appc-rule-data]] for the cone u = −10 it determines the rule's values in all later
columns, since a cell uses nothing from the columns before it but its left edge. Its canonical string is formed as in
[[def:appc-canonical]]: for each row j, each F in the order R, m, n, W and each b in increasing order, one line made of
the word "edge", the numbers j and b, the letter of F, and the M + 1 integers 2^B G^F_(p_ξ b k), k = 0, …, M.

**Remark {#rem:appc-segments}** (Why segments.) The angular resolution the solution needs grows toward u*, most of all
for the first seed near the horizon, and the segments let each part of the region carry its own M. A segment's
hand-off state is the characteristic data on its last outgoing cone u = const for everything after it; together with
the element values of [[def:appc-element-values]] formed so far it is all an execution needs to continue, and its
digest ([[sec:appc-spot]]) lets an execution check itself at the end of each segment. The outcome of the rule does not
depend on how its execution is divided.

#### Values and coefficients on the elements {#sec:appc-rule-output}

**Definition {#def:appc-element-values}** (The element coefficients.) Let (i, j) be an element of the layout, with
ξ-box [m_i − h_i, m_i + h_i], v-box [m′_j − h′_j, m′_j + h′_j] and degrees N_t, N_s ([[sec:appc-parameters]]), and let
M_e be the largest M of the segments that contain a column whose cells contain one of the element's nodes below. The
nodes of the element are

    ξ_a := m_i − h_i ⊙ ĉ(a, N_t)  (0 ≤ a ≤ N_t),       v_b := m′_j − h′_j ⊙ ĉ(b, N_s)  (0 ≤ b ≤ N_s),

with m_i, h_i, m′_j, h′_j standing for their floors ⌊·⌋_B. The cell of a node (ξ_a, v_b) is (i_c, j_c), where i_c is the
least i with ξ_a ≤ ξ^(i+1), or n_c − 1 if there is none, and j_c the least j with v_b ≤ v^(j+1), or n_r − 1 if there is
none; so a node outside the grid (the first ξ-node of the first boxes lies below ξ̂₀) takes the nearest cell. In that
cell, with its local coordinates τ* := (ξ_a − ξ^(i_c)) ⊘ h_ξ − 1 and ς* := (v_b − v^(j_c)) ⊘ h_v − 1 and the Lagrange
bases ℓ^ξ of its ξ-nodes (Lobatto, degree p_ξ) and ℓ^v of its v-nodes (Radau or Lobatto, degree p_v), the value of a
field at (ξ_a, v_b, x_k), x_k an angular node of the cell's M, is

    Γ^F_abk := ⟨(ℓ^ξ_a′(τ*))_(a′), (⟨(ℓ^v_b′(ς*))_(b′), (G^F_(a′b′k))_(b′)⟩)_(a′)⟩,

the inner dot product over b′ formed for each a′ first. If the cell's M differs from M_e, the values Γ^F_ab· are
resampled from M to M_e by [[def:appc-resample]]. The coefficients of the element are

    C^F := Ĉ^(N_t) ⋆_a (Ĉ^(N_s) ⋆_b (Ĉ^(x,M_e) ⋆_k Γ^F)),       z^F_abk := ⌊10^p C^F_abk + 1/2⌋,       {#eq:appc-rule-z}

the transform in x first, then in σ, then in t, and p the quantum of the case. These are the integers p and z^(ij,F)_abk
of [[def:appc-approximant]]; I_(ij,F) is the set of (a, b, k) with z^F_abk ≠ 0, so the degrees of G^F_ij are at most
N_t, N_s and M_e.

#### The parameters {#sec:appc-parameters}

The parameters of the three cases are below [[pending:computational-appc-parameters]]. In every case B = 320, the counts
of [[def:appc-functions]] and [[def:appc-rule-seed]] are as stated there, and N_Ray := 40. The columns form the segments
listed, each with its angular degree M and its counts N_o and N_i of [[def:appc-iteration]].

    case       n_c × n_r   (p_ξ, p_v)   segments (columns: M)                          (N_o, N_i)   (N_t, N_s)    p
    (1, D_A)   32 × 30     (26, 39)     0–15, 16–23, 24–27, 28–29, 30, 31: M = 184     (9, 25)      (104, 136)    56
    (2, D*)    64 × 30     (28, 42)     0–31, 32–47, 48–55, 56–59, 60–61, 62, 63:      (10, 25)     (152, 184)    61
                                        M = 184
    (1, D*)    64 × 30     (30, 45)     0–31, 32–47: M = 200;                          (10, 25)     (136, 200)    64
                                        48–55, 56–59, 60–61, 62, 63: M = 328

For the case (2, D_A) the parameters of (1, D_A) serve, with M = 168 and p = 55.

#### Properties {#sec:appc-rule-properties}

**Remark {#rem:appc-rule-defined}** (Where the rule is defined.) Every quantity of the rule is an element of 𝔽 or of 𝔻
([[def:appc-short]]), a rational number held by integers, every operation of [[eq:appc-arith]] and [[eq:appc-short]] is
exact rational arithmetic followed by one rounding, and every loop has a fixed length; so the rule defines integers p
and z^(ij,F)_abk, and with them the approximant ĝ of [[def:appc-approximant]], as soon as no divisor vanishes, no
logarithm or square root meets a nonpositive argument and no rounding rd meets a number beyond the range of 𝔻. The
divisors and arguments that depend on the values the rule forms, and not on the parameters alone, are R_s + D^R, Ω_s²,
u_ξ and the arguments of the logarithms in [[def:appc-rule-seed]]; the others are the differences of nodes, h_ξ, h_v,
e₂, e₃, e₄ and η₄, fixed by the parameters. For the parameters of [[sec:appc-parameters]] all of them are nonzero, and
the arguments positive, at every step [[pending:computational-appc-parameters]].

**Remark {#rem:appc-rule}** (What the rule does not need.) The result of the rule does not depend on the order of the
summations in the dot products of [[eq:appc-arith]], which are exact before their one rounding; the order of every sum
in 𝔻 is fixed by [[def:appc-short]]. It does not depend on how the loops over nodes are distributed among processors or
on how the execution is divided into segments. It uses no rounding but those of [[eq:appc-arith]] and [[eq:appc-short]]
and no function but those of [[def:appc-functions]]. Its accuracy as an approximation plays no part in what follows; the
certificate of [[sec:appc-certification]] is a theorem about its exact output. With zero cone data (m = n = 0 on u =
−10) every G is 0 and every z is 0, since then B = 0 and P(0) = 0 exactly.

**Remark {#rem:appc-picard}** (The plain iteration.) Replacing [[def:appc-iteration]] by N_P plain steps G := P(G)
also defines a rule, with one arithmetic, a shorter statement, the same fixed points of P and other integers. The outer
steps of [[def:appc-iteration]] are used for the cost of carrying out the rule; nothing that follows depends on the
choice.
