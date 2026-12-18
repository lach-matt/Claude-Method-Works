# RR10: findings

## Header

- Unit: RR10, Chapter 16, `25-s06-regularity.md`, lines 1-1769 as listed in UNITS.tsv. By `wc -l` the file has
  1768 lines, and all of them were read in order.
- The unit file: `P/chapters/25-s06-regularity.md`, md5 2583b69b691c637050f806298336d81e.
- Other chapters read to check cited statements (md5, lines read):
  - `24-s05-dynamics.md`, abecb1c6d11d31d3ab4355fc1457ef14. Lines read:
    - 225-345: eq ii-b-3-2 to 3-4, def ii-b-3-1, lem ii-b-3-2 and 3-3.
    - 386-530: lem ii-b-4-2, eq ii-b-4-1, def ii-b-5-1, lem ii-b-5-2, prop ii-b-6-1, eq ii-b-7-1 to 7-4,
      def ii-b-7-1.
    - 576-640: prop ii-b-8-1 with its table, prop ii-b-8-2, rem ii-b-8-3.
    - 770-880: the [Hin26c, (5.7)] constant, eq ii-c-2-1, def ii-c-2-4, lem ii-c-2-5, lem ii-c-2-6.
    - 920-1170: lem ii-c-3-2, def ii-c-3-3 to 3-6, lem ii-c-3-4, prop ii-c-4-2, prop ii-c-5-1.
    - 1565-1720: lem ii-c1-3-1 to 3-3, eq ii-c1-3-1 to 3-3, prop ii-c1-3-4, rem s05-trapped-hypersurfaces.
  - `23-s04-compactified.md`, 498bf0726d3a50379d0ffb38d01b3489. Lines read:
    - 1859-2012: lem ii-a1-4-1, and lem ii-a1-4-2 with its proof.
    - 2226-2262: thm ii-a1-5-4.
    - 2563-2640: prop ii-a-9-6, cor ii-a-9-7.
  - `20-s01-spectral-bounded.md`, 37499aa40d743710c92a3076922886c2. Lines 85-110 and 140-175: (H3), eq i-a-1-3,
    eq i-a-1-5.
  - `21-s02-spectral-high.md`, e45967d8ccbbdebe011df02980dae224. Lines 132-180: (H7) with Γ.1-Γ.4 and β_Γ,
    eq i-b-1-4, (H8).
  - `71-explicit-constants.md`, d20a4a1cdd862000326dafc2955ba20c. Lines 466-520: lem fwd-orders, which gives
    inf 𝗌_0 = −13 and so N′ = 13.
  - `38-s19-forward-cone.md`, 98731dd841f9f16ad443bba00224aa8c. Lines 594-640: thm iii-i-5-3.
- Times by `date -u`:
  - Start: Fri Dec 18 06:03:25 UTC 2026.
  - End: Fri Dec 18 06:36:59 UTC 2026. Context was compacted once during the session. After it, Sections ii-d-2 to
    ii-d-4 and ii-d1-1 to ii-d1-6 were read through again in full.
- The 2026-12-13 partial work held only `checks/refs.txt`, a count of [[label]] references. It contains no findings
  and no scripts, and nothing in it was used as evidence.
- Computation: sympy 1.14.0 under Python 3.13.18, using exact symbolic algebra and rational arithmetic. The unit
  states no numerical bound that needs interval arithmetic: its constants are exact identities and inequalities on
  stated ranges, and these were checked symbolically. mpmath and flint were not needed. Every script is in `checks/`
  and prints ALL PASS:
  - `c01_conjugation.py` checks lem ii-d-1-1:
    - (b) the frame identities Im(A⁻¹MA) = A⁻¹(Im_h M)A and A⁻¹M^(*h)A = (A⁻¹MA)*, for n = 2, 3 with
      Gaussian-rational A;
    - (b) the symbol identity σ_1 Im(w⁻¹Lw) = σ_1 Im L − H log w, in a model;
    - (c) σ_1(Im_h(fP)) = fσ_1(Im_h P) + ½H_G f, and the W′ identities.
  - `c02_radial.py` checks the pattern and the radial point estimates:
    - pattern (3), that is eq ii-d-3-1, and the regulariser identity;
    - the rates at ∂R_(∂K⁺,in/out) and at ∂R_(ℐ⁺,in,+)/∂R_(ℐ⁺,out);
    - every Q_ε printed in props ii-d-3-1/2/3/5/6, including 4(α_I − α_+ − ½) and 12δ′;
    - the q-identities and inequalities 𝖧̄q ≥ 2q, ≤ −2q and 𝖧⁰q ≥ q, ≤ −q on their stated ranges;
    - 𝖧̄|η̂|² = −4(1 − ξ̂)|η̂|²;
    - the ψ_− arithmetic, 𝖧⁰t_* = t_*ξ̂, and eq ii-d-4-3.
  - `c03_scri.py` checks lem ii-d-3-4:
    - the Jacobian and the densities 2ρ_+⁻⁵x_I⁻⁸ in 4+1 and 2ρ_+⁻⁴x_I⁻⁶ in 3+1;
    - V_1 = 2t_*∂_(t_*) and V_2 = −2r∂_r;
    - the formal adjoints (x∂_x)* = −x∂_x + 8 and (ρ∂_ρ)* = −ρ∂_ρ + 5, and X_1* = −X_1 − 2;
    - X_2W = W(X_2 + 2) and X_1W = W(X_1 − 2);
    - the symmetry of P_s with the constant 3, with a failing control at 2, and the symmetry of the 3+1 operator;
    - σ_1(Im_h(Wp_1X_1)) = W(Re_h p_1)(ξ − 2σ) and σ_1(Im_h P_s) = ½𝖦⁻¹H𝖦, with matrices.
  - `c04_trapped.py` checks prop ii-d-4-2:
    - 𝖧 log w, the r^♭ formula, and ψψ′(y)y = −θ²|y|;
    - the nesting arithmetic of J_0 = 5, δ_2 and ε′ = 2^(J_0+3−j)δ_2, and the signs of the (1a) cut-offs;
    - the tails of Θ and the smoothness of Θ′^(1/2);
    - eq ii-d-4-8 region by region, and eq ii-d-4-9 with k_ε (κ = 2);
    - x_1x_2 = ã and 2Im⟨Φw, Aw⟩ = ⟨i[Φ, A]w, w⟩;
    - ΥΥ′ = 32(Θ̌θ_Θ)², 2FF′tw_s = e_3² − b_3², and 𝖧|ϕ^s|^(−2β);
    - the Step 4 limit as δ → 0 at β = 2/5, with the control that β = ½ does not close.
  - `c05_commutators.py` checks the commuted systems:
    - the expansion (F2) for q = 1 to 4, with noncommutative symbols and the sign L X^α = X^α L − [X^α, L];
    - the horizon coupling for k = 2, 3, 4: on the components (1,2,…,2) and (2,1,2,…,2) the Hermitian part is
      a·[[1, ½], [½, 0]] with determinant −a²/4, and the primed coupling is diag(j_α)·a;
    - Σ_(a<b) Ω_ab² = |y|²Δ − (y·∂)² − 2y·∂ in ℝ⁴, and the same identity with n − 2 in ℝ³;
    - (ρ_K X_1)² = ρ_K²X_1² − ρ_K²X_1;
    - the [2L, X] bookkeeping near ℐ⁺.
- Checked by hand against the cited statements:
  - every step of Section ii-d-5 against the table of prop ii-b-8-1, prop ii-b-6-1 (2), lem ii-b-5-2 (b),
    lem ii-b-3-3 (3)-(4), def ii-c-2-4 (3)-(6), thm ii-a1-5-4 and prop ii-c-4-2;
  - Section ii-d1-7;
  - the tame indices against prop ii-a-9-6 and cor ii-a-9-7;
  - the regularity counts against prop ii-c1-3-4.

## Counts by grade

M: 0. m: 0. n: 1.

## Findings

### RR10n1 (n), 25-s06-regularity.md:719

Text as it stands:

> (d) Half steps. Let J_0 := 5, the number of steps that [[lem:ii-a1-4-2]] takes for τ = 1 with κ ≤ ¼.

What is wrong: J_0 = 5 is correct, but the reason given for it is not, and the symbol κ is overloaded.

1. The step condition is stated with ≤ where the lemma needs <. The lemma's proof (23-s04-compactified.md, proof of
   lem ii-a1-4-2, "Take an integer J > 4τ, κ := τ/J < 1/4") needs J > 4τ, that is a step κ < ¼ strictly, because
   δ_0 ≤ ¼ − κ must be positive. Under "κ ≤ ¼" four steps would do for τ = 1, which contradicts J_0 = 5.
2. Three lines earlier, (c) fixes κ := 2 as the exponent of the regulariser φ_ε of this proof. Here κ instead names
   the iteration step τ/J of lem ii-a1-4-2, with no warning. Read naively, "κ ≤ ¼" contradicts "κ := 2".

The two are in fact different constants:
- The (1a) iteration uses the step 1/J_0 = ⅕, through lem ii-d-2-2 and the remark after lem ii-d-2-5.
- Steps 1b-4 use κ = 2 for Λ_ε and for the localised form of eq ii-d-2-1, which needs κ ≥ 2.

Nothing downstream changes: J_0 enters only through the powers 2^(J_0+k) in the nesting, which `c04` checks with
J_0 = 5. The slip is reported because it would mislead a reader who checks the step count.

Evidence: the proof of lem ii-a1-4-2 in 23-s04-compactified.md (lines 1976 and 1997): "Take an integer J > 4τ,
κ := τ/J < 1/4"; "Take δ_0 ≤ 1/4 − κ, which is positive as J > 4τ". Step 0 (c), 25-s06-regularity.md:713, reads
"The regulariser is φ_ε of [[sec:ii-d-2]] with κ := 2".

Repair (local, in patches.json):

- old: `the number of steps that [[lem:ii-a1-4-2]] takes for τ = 1 with κ ≤ ¼.`
- new: `the least integer above 4τ for τ = 1, the number of steps` / (line break)
  `[[lem:ii-a1-4-2]] takes, with step τ/J_0 = ⅕ < ¼ (not the regulariser exponent κ := 2 of (c)).`

## Candidates examined and not reported

- Prop ii-d-3-3, "A the frame of the inner product of [[lem:ii-c-2-5]], for which −A⁻¹𝔭′A ≥ ϑ_out". This holds by
  the definition eq ii-c-2-1, with ρ_∞ := −σ_3b⁻¹, which is the ρ of the proof, and W′⁻¹ = r². It is computed in
  that inner product, as def ii-c-2-4 states.
- Step 4 applies "every symbol z with |z| ≤ 1" to the symbols of E_2^ε and δ^βE_3^ε, which are bounded by
  constants rather than by 1. Scaling by those constants is trivial: they are independent of δ for E_2, and for
  δ^βE_3 since |ϕ^s|^(−β)e_3 ≤ Cδ^(−β) on its support. This changes no meaning.
- Lem ii-d1-3-1 says Δ_𝕊³ "is ±Σ Ω_ab²". It is exactly Σ Ω_ab² as the Laplace-Beltrami operator, and the ± only
  defers to the sign convention of lem ii-c-3-4. This changes no meaning.
- The remark after lem ii-d1-2-1, that the matrix with rows (1, ½), (½, 0) has determinant −¼, needs σ(−Q_11) to be
  purely imaginary. Lem ii-d1-4-1 (b) shows it is, and `c05` checks it. Indefiniteness would hold even without this.

## Hardest steps checked and found right

1. **The trapped set, prop ii-d-4-2, Steps 1-4.**
   - The damping equation [[eq:ii-d-4-4]]-[[eq:ii-d-4-5]] with r^♭ = iρ⁻¹ϕ^u(χ_1(1 − χ_1)w_u − 𝖧χ_1).
   - Q′_ε ≥ ½ν_min from [[eq:ii-d-4-3]]: 2(ν_min − ϑ_Γ) − 5η_0 > ν_min − 5η_0 ≥ ½ν_min for η_0 ≤ ν_min/10, and
     2c_0 + η_0 for the second inequality.
   - The commutator identity [[eq:ii-d-4-9]]-[[eq:ii-d-4-10]], signs and k_ε included.
   - The two applications of lem ii-d-2-5 with |q| ≤ (2/ν_min)^(1/2) and sup|q_1| ≤ (2R_3)^β c_0^(−1/2).
   - The covering in Step 4 by 𝒰_B, 𝒰_M and the E′- and P-elliptic sets.
   - The closing inequality 𝒩_ε ≤ C_9(δ^(1/2) + R_3^βδ^(1/2−β))(𝒩_ε + 𝒦) + C_δ𝒦, which closes exactly because
     β < ½. `c04` gives a control at β = ½.
2. **Lem ii-d-3-4 at ℐ⁺.**
   - The density 2ρ_+⁻⁵x_I⁻⁸ and the adjoints.
   - The exact symmetry of P_s, which needs the constant 3 = n − 1 and fails with 2.
   - 𝔭 = (Re_h p_1)(ξ̂ − 2) + ½𝖦⁻¹𝖧𝖦.
3. **Every Q_ε of the radial estimates**, including 4(s_ε + α_+ − α_K − ½(−1 + ϑ^3b_in)) at ∂K⁺ in,
   4(½(−1 + ϑ_out) + α_K − α_+ − s_ε) at ∂K⁺ out, 4(α_I − α_+ − ½) at ℐ⁺ in, and 12δ′ at ℐ⁺ out.
   - The directions of the thresholds: a lower bound at the incoming sets, an upper bound at ∂K⁺ out, met by every
     order of the iteration.
   - The time cut-off ψ_− of prop ii-d-3-6 and its property (4) with t_*^♭ ≤ t_(*,−) − ¼.
4. **The horizon red shift, lem ii-d1-4-1 (c).**
   - ρ(H_Gξ_0)/ξ_0 = −ρ̃⁻¹𝖧ρ̃ = −β_0 at ∂R_(ℋ⁺) on both components.
   - The diagonal coupling diag(j_α) of the primed system, against the indefinite unprimed coupling.
5. **The commuted system.**
   - Lem ii-d1-2-1, with the (F2) expansion.
   - The (F1) count in lem ii-d1-2-3, where q − 1 ≥ 1 + 𝔩 forces (C2) at the trapped set.
   - The tame indices of lem ii-d1-2-4: k′ = k − q + q′ − 2 − 𝔩, d = d̃ + 3, and d̃ + 1 + 𝔩 < d.
6. **Section ii-d-5, the flow arguments of Steps 1-6** against the table of prop ii-b-8-1 and the order conditions of
   def ii-c-2-4 (3)-(6). This includes the Step 3 critical-point argument from lem ii-b-3-3 (3)-(4).
7. **N′ = 13**, which agrees with inf 𝗌_0 = −13 in lem fwd-orders.

Lines not reached: none.
