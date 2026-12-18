# RR23 — Ch 27, 36-s17-null-infinity.md

- Unit: RR23 (Ch 27). File: research/warp-drive/paper/reader/chapters/36-s17-null-infinity.md,
  md5 d0a0f00b2ac0277e80e68380d2ab373f, lines 1–1953. The file has 1953 lines; UNITS.tsv gives 1–1954.
  The whole range was read.
- Cross-read only to check cited statements: 30-s11-myers-perry.md (def:iii-b-6-1, eq:iii-b-6-1/2/5, lem:iii-b-6-2/3,
  eq:iii-a1-1-2), 34-s15-linearised.md (sec:iii-f-1, eq:iii-f-2-1..3, lem:iii-f-3-1), 35-s16-iota-plus.md
  (eq:iii-g1-1-1, lem:iii-g1-1-1, def:iii-g1-1-2, thm:iii-g1-3-1, def:iii-g1-4-1, lem:iii-g1-4-2, eq:iii-g2-1-1,
  lem:iii-g2-2-4/6, thm:iii-g2-3-1, cor:iii-g2-3-2, lem:iii-g2-4-1).
- Outside literature: [Hin23a] read as arXiv 2302.13804v1 through a paper-reading service, queried only by its
  identifier and title: (1.1), (2.9)–(2.15), Remark 2.3, (3.3)–(3.8), Lemma 3.6, (3.15), Prop. 3.17 and its proof
  (p. 16), (3.22)–(3.25), Notation 3.22, Def. 3.27, Prop. 3.29 with A, B and (3.30)–(3.45), Lemma 3.33, (3.47),
  Remark 3.38. [Hin26] was not available, so comparisons with it are taken from the chapter.
- Start 2026-12-18 06:31:21 UTC (`date -u`); end 2026-12-18 06:56:13 UTC.
- Computation (sympy 1.14, exact rationals and symbols; Python 3.13; checks/ runs as is):
  - checks/abar.py: lem:iii-c-4-2 and prop:np-10-38 (1). Builds S̄ of eq:s17-sbar in the null frame for n = 3, 4, 5, 6
    and reads the 7×7 slot matrix. Lower triangular; diagonal eq:iii-c-4-3; eq:s17-abar; the general-n entries; the
    n = 3 values; Ā₇₄, Ā₇₆ = 0; no other entries.
  - checks/corner.py: eq:iii-c-1-4 and eq:iii-c-1-5, the Tangherlini variant with f/2, and x¹ ≤ 1 on U.
  - checks/np1064.py: prop:np-10-64 items (1)–(5), (7) and (8):
    - (1): r^k□r^(−k) for symbolic n; dr*/dr = 1/f; eq:s17-rstar through r⁻⁷.
    - (2): the Jacobian and the weight ρ^k.
    - (3): [L₀, W] − (div W)L₀ to all orders. Gives eq:s17-energy-form and the angular coefficient, and L − L₀ ∈ ρ_I·Diff.
    - (4): both matrices, π_CΥ eigenvalues, the G⁻¹ formula, and eq:s17-duality on the full fibre with η's inner product.
    - (5): R₁₁ on 𝕊² and 𝕊³ with T = dθ₁² − sin²θ₁dθ₂².
    - (7): the three bilinear parts in the frozen model with 2 and 3 angular directions.
    - (8): eq:s17-hin23a-38, plus a random sampling of the bound over m ∈ [10⁻⁶, 10³].
  - All checks pass. Everything else was checked by hand in full.

## Counts

M: 0   m: 0   n: 6

## Findings

**RR23-n1** (n). 36-s17-null-infinity.md:1401–1402, proof of lem:iii-g4-3-4, *The last step*:
"so Φ, and with it ℳR, is meromorphic on {Re λ < b + 1}, which contains {Re λ ≤ w(α)} for D small."
- What is wrong: Φ contains ℳ(PR) = −Σ a_j/(λ − z_j) + G. By eq:iii-g4-3-7, G is holomorphic only on {Re λ < w(α)}:
  it holds ℳ(r̂^(2−α)a′) with a′ ∈ H^(∞,ℓ_zf)_b. So nothing makes Φ meromorphic on {Re λ < b + 1} ⊋ {Re λ ≤ w(α)}.
- Why the step still holds: the shift to {Re λ = w(α)} needs only meromorphy on {Re λ < w(α)} and the (M1) bounds
  of G on the line. The last sentence of the proof uses these bounds. The N₁ term is holomorphic there since
  w(α) − 1 < b. The conclusion stands.
- Repair (patch RR23-n1): "…is meromorphic on {Re λ < w(α)}, as G is holomorphic there and w(α) < b + 1 for D small,
  and ℳ(r̂^(2−α)a′) has the bounds of (M1) up to {Re λ = w(α)}."

**RR23-n2** (n). 36-s17-null-infinity.md:1822–1823, prop:np-10-64 (7):
"At n = 3 they are independent of r, and they are twice the entries printed there, A(7, 1) = 2∂₁h_(ab),
B(7, 1) = 2ρ₀⁻¹∂₁²h_(ab), A(4, 7) = −½∂₁h_(ab) and B(4, 1) = 2ρ₀⁻¹∂₁²h₁₁".
- What is wrong: at n = 3 the values of L₂ are 4χ′f′ and 4χ″f (tf), −2χ′f′ (11, by contraction) and 4ζ″f (11).
  - The coefficients on ∂₁u are 2A(7, 1) = 4∂₁h and 2A(4, 7), which is twice.
  - The coefficients on u are 4∂₁²h = 2ρ₀B(7, 1) and 4∂₁²h₁₁ = 2ρ₀B(4, 1). These are not twice the printed
    2ρ₀⁻¹∂₁²h; they are twice the printed value times ρ₀.
- Evidence: [Hin23a] Def. 3.27 has L = 2ρ_Iρ⁻³P′ρ = ρ₀⁻¹·2r²P′r⁻¹ (ρ_I r = ρ₀⁻¹). (3.29a) carries
  +2A(ρ₀∂_ρ₀ − ρ_I∂_ρ_I) = 2Aρ₀⁻¹∂₁ and +2B. So 2r²P′r⁻¹ ∋ 2A∂₁ + 2ρ₀B.
  - The chapter's four values are right; checks/np1064.py (7) confirms them.
  - The r^(−1/2) at n = 4 is unaffected.
- Repair (patch RR23-n2): add "the B entries times ρ₀ (the operator L of [Hin23a] is ρ₀⁻¹ · 2r²P′r⁻¹ at n = 3, with A
  acting through ρ₀⁻¹∂₁)".

**RR23-n3** (n). 36-s17-null-infinity.md:1759:
"the Schwarzschild coordinate r* = r + 2m log(r − 2m) of [Hin23a, (1.1)]".
- What is wrong: in [Hin23a] (arXiv v1), (1.1) is the smallness condition on the initial data. The tortoise coordinate
  is defined in (3.4), in Definition 3.5; it is also stated in the text of Theorem 1.1. The other numbers this
  section cites match that numbering.
- Repair (patch RR23-n3): "(1.1)" → "(3.4)".

**RR23-n4** (n). 36-s17-null-infinity.md:1735, notation of sec:s17-exterior:
"The modified operators of [Hin23a, Definition 2.2, (2.4)–(2.5)] are, with c_C = c_Υ = r⁻¹dt near infinity,".
- What is wrong: the section uses γ_C, γ_Υ with the meaning and sign convention of [Hin23a], where γ_Υ ∈ (−1, 0)
  (Def. 3.27). Earlier the chapter fixed 0 < γ_Υ < 1/4 "throughout this chapter" (eq:iii-c-1-1), with the opposite
  sign convention: Ā has +γ_Υ at slot 5 where [Hin23a]'s A has −γ_Υ at 1a.
  - A reader carrying γ_Υ > 0 into prop:np-10-64 (4) reads the eigenvalues −U, −U, −2U as negative. In [Hin23a]
    they are the positive ones.
  - No statement depends on the sign: (4) is algebra for any real parameters, and (7) excludes the γ_Υ term.
- Repair (patch RR23-n4): say there that γ_C, γ_Υ are real parameters as in [Hin23a] (γ_Υ < 0), not those of
  sec:iii-f-1 and eq:iii-c-1-1.

**RR23-n5** (n). 36-s17-null-infinity.md:1747–1748:
"The conjugated operator of [Hin23a, Proposition 3.17] is L := 2ρ_Iρ^(−(2+k))P′ρ^k".
- What is wrong: Prop. 3.17 of [Hin23a] concerns L = ρ_Iρ⁻³□_(g_m)ρ for the scalar wave operator ((3.15), (3.20)).
  The operator 2ρ_Iρ⁻³P′ρ with P′ the linearised gauge-fixed Einstein operator is L_g of Definition 3.27. The two
  have the same principal part, as P′ ≡ ½□.
- Repair (patch RR23-n5): "Proposition 3.17" → "Definition 3.27". The density citation in (2), "proof of
  Proposition 3.17, p. 16", is correct as it stands.

**RR23-n6** (n). 36-s17-null-infinity.md:1810–1811, prop:np-10-64 (7):
"P(g) := Ric(g) − δ^*_(η,E_C)Υ(g; η), …, the operator of [Hin23a, (3.30)] but for its γ_Υ term".
- What is wrong: (3.30) of [Hin23a] is the expansion of the linearisation 2P′. The nonlinear operator, whose γ_Υ
  correction −(δ_(g_m,E_Υ) − δ_(g_m))G(g − g_m) is linear in g − g_m, is P_(E_C,E_Υ)(g) of Definition 3.27.
- Repair (patch RR23-n6): "(3.30)" → "Definition 3.27", with the line reflowed.

## Hardest steps checked and found right

- lem:iii-c-4-2 / prop:np-10-38 (1):
  - every slot formula, the triangular support and Ā₇₄ = 2(1 − e_Υ)γ_Υ;
  - the general-n entries, the n = 3 values, and agreement with eq:iii-f-3-1 multiplicities (sympy, n = 3..6).
- prop:iii-c-4-4 (Neumann series, normal form); cor:iii-c-5-3; rem:s17-no-radiation; prop:np-10-38 (2)–(4), including
  the no-outgoing-solution argument and the simple pole at λ_♯ with its exceptional term.
- lem:iii-g3-2-2 / prop:iii-g3-2-4 / cor:iii-g3-2-6:
  - λ_♯ − 3/2 − 2γ_Υ = −(1 + e_Υ)γ_Υ;
  - the residue sign, and the δ(v) computation with N_sf(λ) = −2∂_v(v∂_v + λ − 3/2 − S̄);
  - cor:iii-g3-3-1's log coefficient N(λ₀)u^(j₀) − (j₀ + 1)∂_λN u^(j₀+1).
- sec:iii-g4:
  - Π_μ = −res 𝒩⁻¹, the weight identities, c_μ, ψ_k = −(μ − k − 3/2 − S̄)φ_k, and the D^m(l_βg) induction;
  - the pairing argument with ε_ind and the partial fractions eq:iii-g4-3-10;
  - every phase factor (∓i)^(j−1), (∓i)^(j−2) of lem:iii-g4-4-3, and the s1 decomposition in prop:iii-g4-4-4;
  - prop:iii-g4-5-1's recursion signs.
- prop:np-10-64 all items:
  - r^k□r^(−k) and the tortoise series;
  - the b-density and the weight ρ^k;
  - the commutator to all orders. L₀ is the I⁺-model of L because P′ ≡ ½□;
  - the two matrices against [Hin23a] (2.11), block structure, eigenvalues, and duality with G⁻¹ = I − η tr/(n − 1);
  - R₁₁'s χ′² term;
  - the three bilinear parts, matched to [Hin23a] Prop. 3.29's A and B up to n2;
  - Sobolev indices against [Hin23a] (3.3) and Lemma 3.33;
  - eq:s17-hin23a-38 and the bound 2√m with f > ¾.
