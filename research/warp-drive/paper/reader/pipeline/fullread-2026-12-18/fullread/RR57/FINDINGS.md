# RR57 — Chapter 57, lines 3650–5601 of 87-ten-l5.md

## Header

- Unit: RR57, Ch 57, `87-ten-l5.md`, lines 3650–5601 (sections tl5-hf, tl5-hf-setting, identity, rates,
  commutation, sobolev, quadratic, bootstrap, tl5-hf4 with its products and bootstrap, and tl5-hfg).
  All lines of the unit were read and checked; no line was left unreached.
- Files and md5s (the versions read throughout):
  - `chapters/87-ten-l5.md` md5 102eaeba528380ac7603eeddbef2c08b (12093 lines). Unit 3650–5601. Read outside the
    unit only to check cited statements: 760–840 (eq:tl5-metric, def:tl5-residual, eq:tl5-radii,
    lem:tl5-connection), 1268–1300 (lem:tl5-cip-fields), 1700 (def:tl5-cip-development), 2023–2145
    (def:tl5-wg-background, eq:tl5-wg-khat, lem:tl5-wg-linear, lem:tl5-wg-norms), 2214 (def:tl5-wg-solution),
    2745 (thm:tl5-wg-data), 2857–2900 (lem:tl5-xt-seed-jets, lem:tl5-xt-order), 3259–3345 and 3425–3445
    (def:tl5-dn-slice, eq:tl5-dn-eps, thm:tl5-dn), 3546–3632 (lem:tl5-continuation, rem:tl5-beyond).
  - `STYLE.md` md5 991a0b238a9ae05b937fe81a2a2d67a4 (house style, for the patches).
  - `PAPER.md` md5 c20dcebef59a146fb1bcb7bf357dbc70 (not read).
  - Brief `BRIEF-RR.md` md5 0d7c848d6551a8aee25fcf8b6b5d3a4c.
- Start: Fri Dec 18 07:15:23 UTC 2026. End: Fri Dec 18 07:42:26 UTC 2026 (both by `date -u`; the session was
  continued once across a context break in between).
- Checked by computation (all scripts in `checks/`, each runnable as is, exit 0 on success):
  - `checks/counts.py` (Python fractions and sympy 1.14, exact): C_{S³}² = 1/12; 𝔭_r = 1 + 12r² + 144r⁴ as the
    largest coefficient of the tally in lem:tl5-hf-sobolev (and 2401 if the four-term rule is used for the first-order
    term, finding n2); m′_k = 2^(k+1) − 2, m_k = (7/3)(4^k − 1); 1320, 64680, 44394, 602, 621516, √621516 < 789; 98, 686,
    258, 86, 516 as multiples of 49, 343, 43; 8/5 = (6/5)(4/3); the word counts 43, 57, 8, 2801, 137257; the ordered
    Bell numbers; the expansion of ℒ^K g⁻¹ into r! S(k, r) terms with r factors ℒ^B g (total F_k), by simulating the
    Leibniz expansion; 𝔠^g_n ≤ 𝔠_n on random exact data and 𝔠^g_n = 𝔠_n when every Λ_k = Λ^R_k = Λ; the seed value
    𝔠^Q_n = (81 + 5|R̂|) 2^n − 1 (n ≤ 7); the closing algebra Y ≤ √2 δ + 2ε + 2SY² and 4A_gB_g.
  - `checks/products.py` (exhaustive enumeration, N = 4,…,9, n ≤ N, up to four solution factors): orders add up to at
    most n + 2; at most one high factor for N ≥ 5; the N = 4 two-high monomials are exactly those of 𝔭_M; the choice of
    Φ₂ and Φ₁ in lem:tl5-hfg-products gives eq:tl5-hfg-count, Φ₁ low, Φ₁ = D̂²Ψ_B only with q = 2, Φ₂ = Ψ_C,
    |C| ≥ N − 1, |B| ≤ m_P; (∗) applies to Φ₂; the μ-exponents; the low-level step of lem:tl5-hfg-linfty; the exact
    n + 3 of rem:tl5-hfg-powers.
  - `checks/geometry.py` (sympy, exact): |T| = 2√c Ω̂, the null pair, ch β = (1 + c)/(2√c) and the singular values
    c^(∓1/2) of lem:tl5-hf-khat; det of the (u, v, x) block = −4Ω̂⁴e^(2ζ); eq:tl5-hf-residual reproduces
    ρR̂ic = Σ f_ab θ^a θ^b identically for |x| < 1; the norms ρ⁻¹(1 + x)e^(−2P), ρ⁻¹(1 − x)e^(−2Q); K_ab(x) and
    K₁₂^♭ = ((1 + x)/2) dφ1.
  - Everything else was checked by hand derivation (python-flint, mpmath and numpy were not needed).

## Counts by grade

- M: 0
- m: 0
- n: 2

## Findings

### RR57-n1 (n) — 87-ten-l5.md:4348–4353

Quoted text:

> `    C_(S,0)(p)² := 6 C_(S³)² 𝔭₂ 𝔴(p)⁴ sup_(S_a) 𝔳⁴;`
>
> `the last term is zero if A = 0 on N₀ ∩ Q(a, b).`
>
> `where 𝔭₂ := 2353, ∂_γ := ∂_v − κ′ ∂_u, |D̂∂_γ| is the norm of the (1, 1)-tensor D̂∂_γ, and 𝔨₁ := 3 max(1, …`

What is wrong: in the statement of lem:tl5-hf-sobolev the sentence on the last term sits between the display and the
"where" clause that defines 𝔭₂, ∂_γ, |D̂∂_γ| and 𝔨₁, which appear in that display. The "where" clause therefore opens a
new paragraph in lower case after a full stop, cut off from the display it explains. No statement changes.

Evidence: lines 4348–4353 as quoted; the companion inequality eq:tl5-hf-cs-r (4372–4378) puts the same remark last.

Repair (local, in patches.json): move the sentence after the "where" clause.
old: `the last term is zero if A = 0 on N₀ ∩ Q(a, b).⏎⏎where 𝔭₂ := 2353, … κ′² b̂²⏎e^(2ζ)/((c + κ′) Ω̂²)).`
new: `where 𝔭₂ := 2353, … κ′² b̂²⏎e^(2ζ)/((c + κ′) Ω̂²)). The last term is zero if A = 0 on N₀ ∩ Q(a, b).`

### RR57-n2 (n) — 87-ten-l5.md:4361–4363

Quoted text:

> `B)_e| + 2|(ℒ_(K′)B)_e| + 4|B_e|; squaring with (x + y + z + w)² ≤ 4(x² + y² + z² + w²) and summing over the six K
> and the 36 pairs gives Σ_(VV′) 𝔈-integrand of B_(VV′) ≤ 𝔭₂ Σ_(|J|≤2) |ℒ^J B|²_e, with 𝔭₂ = 1 + 12·4 + 144·16.`

What is wrong: the only squaring rule named is the four-term one. Applied also to the first-order bound
|K(B_e)| ≤ |(ℒ_K B)_e| + 2|B_e| it gives 4|ℒ_K B|² + 16|B|² per rotation, and the coefficient of |B|² becomes
1 + 6·16 + 36·64 = 2401, not 2353. The stated 𝔭₂ = 1 + 12·4 + 144·16 = 2353 needs (x + y)² ≤ 2(x² + y²) on that term
(2·2² = 8 per rotation, 6·8 = 48 = 12·4). The value 2353 is right, and it is the largest coefficient of the tally
(the others are 194 for each |ℒ_K B|² and 4 for each |ℒ_(K′)ℒ_K B|²); likewise 𝔭_r = 1 + 12r² + 144r⁴ with the
two-term rule. Only the stated rule is incomplete; no constant changes.

Evidence: `checks/counts.py` (the tally for r = 2, 3, 4 with both rules).

Repair (local, in patches.json): name both rules.
old: `squaring with (x + y + z + w)² ≤ 4(x² + y² + z² + w²) and summing over the six K and the⏎36 pairs gives …`
new: `squaring with (x + y)² ≤ 2(x² + y²) and (x + y + z + w)² ≤ 4(x² + y² + z² + w²)⏎and summing over the six K
and the 36 pairs gives …` (reflowed over three lines, each under 120 characters).

## Seen and not reported (meaning-neutral or harmless)

- lem:tl5-hf-linfty and lem:tl5-hfg-linfty: the factor √2 in α_𝔄 is not needed, since the operator norms of the 𝔄_CJ
  are taken with (|D̂Ψ|² + |Ψ|²)^(1/2); the constant is larger than necessary, on the safe side.
- def:tl5-hf-constants, def:tl5-hf4-constants, def:tl5-hfg-constants: ϱ and η₀ are fixed as the values at the corner
  point, while 𝔰_* and 𝔰_(*,g) write C_(∞,ϱ)(p) ϱ(p), the function of lem:tl5-hf-linfty; ϱ(p) ≤ ϱ, and Step 1 of the
  bootstraps uses exactly ϱ(p), so the formula is valid as written.
- lem:tl5-hf-quadratic: the appeal to lem:tl5-wg-norms (a) for |H| ≤ 1/4 is unnecessary where 𝔰 already bounds |H|.

## Hardest steps checked and found right

1. lem:tl5-hf-residual (b): eq:tl5-hf-residual is an identity for ρR̂ic in the dual coframe (sympy), and the
   norms of the two singular tensors; (d), (e) by hand.
2. lem:tl5-hf-divergence and lem:tl5-hf-identity: every term of ℬ[Ψ], the volume form 2Ω̂² dμ du dv
   (e^(ζ+A+B) = R³/4, dω = dx dφ1 dφ2/4), the Stokes orientations and 2Ω̂² dφ(J).
3. lem:tl5-hf-recovery: the constants √3 + 8/3, 4/3 and (8/3)‖𝓡̂‖ + √2‖𝒞_(·1)‖, and K_rec through CCᵀ = M⁻¹.
4. lem:tl5-hf-reduced: 𝔠(ĝ⁻¹)h = −𝓡̂h and Σ_m |c_m| = 16; lem:tl5-hf-quadratic: m′_k, m_k, b_g with F_k and the
   2r + 1 factors of the telescoping sums, the four parts of 𝔠_n, and the count of high factors.
5. The Sobolev constants: C_{S³}² = 1/12, 𝔭₂ = 2353 and 𝔭_r, 𝔨₁, C_S, and the face Sobolev coefficients
   1 + 12r² + 144r⁴, 2 + 48r², 4 of lem:tl5-hf4-face.
6. lem:tl5-hf-linfty and lem:tl5-hf4-linfty: k₁, k₂ = (8/5)q₁, k₃, the M₂ absorption, C₁² (258 = 6·43),
   C_(1,ϱ)², C_(0,0)² = 86π² C_(S,0)², C_(1,0)² (516π²), and the factor 2 of C_∞.
7. lem:tl5-hf4-mixed and lem:tl5-hfg-mixed: 1320, 64680, 44394, 602, 621516, 789, 98π², 686π², 𝔛_t, 𝔜_t and the
   graded weights μ⁴, μ³, μ^(7/2).
8. prop:tl5-hf-bootstrap, prop:tl5-hf4-bootstrap and prop:tl5-hfg-bootstrap: 𝔞_o, 𝔞_i, 𝔞_(o,g), 𝔞_(i,g) term by term,
   the N = 4 product terms (98 = 2·49, the powers of μ in S_M, 𝔯_M, ε_M and their graded forms), and the closing
   algebra A + BY²; thm:tl5-hfg, thm:tl5-hf4g and the uses of persistence.
9. The graded section: 𝔠^g_n ≤ 𝔠_n, both expansions of hfg-quadratic (H₂ = g⁻¹hĝ⁻¹hĝ⁻¹, 2𝔮 − 2𝔮̂, λ₀ = 1,
   λ̂₀ = √5, the subtracted 1 and 𝔤₀), λ_k = Σ r! S(k, r) 5^((r+1)/2) Λ_k^r, the weights of 𝔰_g^(m), eq:tl5-hfg-m2,
   eq:tl5-hfg-linfty, eq:tl5-hfg-count and (∗), 𝔐^(m_P) = 57 and 8, and the seed value (81 + 5|R̂|) 2^n − 1.
10. lem:tl5-hf-khat, lem:tl5-hf-fields (a)–(c), the commutator lemma with eq:tl5-hf-lie-d and eq:tl5-hf-lie, the
    rates (positive semidefinite equivalence, tilt monotonicity, allocation) and prop:tl5-hf-linear.
