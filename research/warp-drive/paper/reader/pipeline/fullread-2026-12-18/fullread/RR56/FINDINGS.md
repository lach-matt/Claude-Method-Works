# RR56 — findings

- **Unit:** RR56, Chapter 57: sections sec:tl5-wg (from line 2001), sec:tl5-xt, sec:tl5-dn and sec:tl5-beyond,
  up to just before sec:tl5-hf.
- **File:** `87-ten-l5.md`, md5 `102eaeba528380ac7603eeddbef2c08b`, lines 2001–3649 (read in full, in order).
  Read for context, not refereed: lines 25–36, 118–207, 429, 482–500, 1092–1137, 1173–1222, 1333–1452, 1492–1621,
  1698–1816 and 1912–2000 of the same file; 95-standard-results.md:277 (thm:std-cbcm-reduced);
  27-s08-iota-normal.md:244 (lem:ii-f-1-3); 03-theorems.md:49–55 (rem:envelope-regularity).
- **Start:** Fri Dec 18 07:12:09 UTC 2026. **End:** Fri Dec 18 07:35:48 UTC 2026 (by `date -u`; the session was
  interrupted and resumed in between, so the interval is not the working time).
- **Checked by computation:**
  - `checks/xt_numbers.py` (python-flint 0.9.0, arb balls at 200 bits): every printed number of lem:tl5-xt-rx,
    lem:tl5-xt-k1, thm:tl5-xt and prop:tl5-xt-seed. This covers the brackets for r_s and r_e (and for r at v = 9/4 and
    v = 2) by sign changes of v(r) from eq:cone-v. It covers f(r_s), f(r_e), e₋², e₊², e₋, e₊/e₋, 2ℓ², 2ℓ, X̄ and X̄′
    at both seeds, along the printed chain and also unrounded. It also covers φ̄, 𝔭̄, Θ̄, 𝔣̄, e^(2φ̄/3), ζ̄, the
    K₁ totals, c_R, 4.996 and 20.9, and the bounds 0.01967 and 0.01100. A step that only multiplies or adds decimals
    is checked in exact rationals. Result: 0 failures. The tightest margins are 1.6 × 10⁻⁸ (X̄′ ≤ 0.014940),
    2 × 10⁻⁷ (e₊/e₋ ≤ 1.001142 via the printed ratio) and 1 × 10⁻¹⁰ (X̄/r_s² ≤ 0.00024659).
  - `checks/algebra.py` (sympy 1.14.0), with the following parts:
    - the identities of lem:tl5-xt-rx (w in terms of p and q, p′, q′, p′² + q′²);
    - those of lem:tl5-xt-k1 (h′, max |h′| = (2/3)^(3/2), h((1+x)² + (1−x)²)^(1/2) = 2, P, Q, P_x, P(x = 1) = (4/3)m);
    - env: the C³ but not C⁴ joins, with a fourth-derivative jump of 8π⁴/27, and env(9/4) = (7 + 4√3)/16;
    - the quadratic of lem:tl5-continuation;
    - the covector of lem:tl5-dn-family (d);
    - the Chebyshev product identity of rem:tl5-constants;
    - the constants of lem:tl5-wg-domains (b);
    - the explicit examples behind n1 and n2.
  - By hand:
    - the remaining proofs, line by line;
    - lem:tl5-wg-linear (b) (Palatini variation and commutator) and lem:tl5-wg-tension (transport equation);
    - lem:tl5-xt-gauge (b) (det g and Υ of g′) and lem:tl5-xt-rho (a), (b);
    - the scalar curvature formula, checked on the round S³;
    - the seed's ∂_uR = −2e^(2W), by implicit differentiation of eq:tl5-seed-lapse.

**Counts:** M 0, m 0, n 2.

## Findings

### RR56-n1 (n) — 87-ten-l5.md:2333

Quoted: "Z := −G⁻¹(dt)/G⁻¹(dt, dt) satisfies dt(Z) = 1"

What is wrong: dt(G⁻¹(dt)) = G⁻¹(dt, dt) by definition, so for Z as written dt(Z) = −1, not 1. The chart is then built
with ∂_τ = Z and is said to have τ = t − t(q); with the minus sign the flow coordinate is −(t − t(q)). The sign is a
slip: without it, dt(Z) = 1, Z is still G-orthogonal to the levels of t, and G(Z, Z) = 1/G⁻¹(dt, dt) < 0, as the proof
then uses. The time orientation of τ matters later, because the Cauchy problem is posed at τ = −ε and solved on
(−2ε, ε), to the past of N. With the sign corrected, every later step stands as written.

Evidence: `checks/algebra.py` computes, for an explicit Lorentzian G on ℝ⁵ with dt timelike, dt(Z) = −1 with the
minus sign and +1 without it.

Repair (local): "Z := −G⁻¹(dt)/G⁻¹(dt, dt) satisfies dt(Z) = 1" → "Z := G⁻¹(dt)/G⁻¹(dt, dt) satisfies dt(Z) = 1".

### RR56-n2 (n) — 87-ten-l5.md:2394

Quoted: "let K(c, y) be the future directed null normal of 𝒮_c with dv(K) = 1 that equals ∂_v at points of 𝒮_(−10) ⊂ N₁"

What is wrong: the hypotheses of lem:tl5-wg-nullfn do not make ∂_v future directed. They ask that the tangent spaces
of N₁ be degenerate with kernel ∂_v, and that du(V) ≥ 0 for every future directed causal V on N₁. Here is an example
that meets both:

- G = du dv + dv du + dy² (add a round factor for the other directions), with T := ∂_u − ∂_v future directed;
- G on span(∂_v, ∂_y) is diag(0, 1), and ∇u = ∂_v;
- du(V) = G(∂_v, V) ≥ 0 for every future directed causal V;
- but G(∂_v, T) = 1 > 0, so ∂_v is past directed.

So the K of the proof need not exist. The proof never uses the orientation of K. The properties of ũ come from
dũ(∂_u) = 1 at q, from dũ = ϱ du on U ∩ N₁ and from the hypothesis du(V) ≥ 0. The adjective can therefore be dropped.
No result is affected: wherever the lemma is applied, G is tilted, and then ∂_v is future directed by
lem:tl5-wg-domains (c).

Evidence: `checks/algebra.py` (part n2) checks the example. It finds G(∂_v, T) = 1, the degenerate form on TN₁, and
du(V) ≥ 0 on 20,000 sampled future directed causal vectors.

Repair (local): "let K(c, y) be the future directed null normal of 𝒮_c" → "let K(c, y) be the null normal of 𝒮_c".

## Hardest steps checked and found right

- lem:tl5-wg-linear (b): the linearisation −½(□̂h + 2𝓡̂h). This takes the Palatini variation, the commutator with the
  curvature convention, the symmetry of the Riem·h term, and the derivative of Υ, which equals ψ = div h − ½ d tr h.
- prop:tl5-wg-local, Steps 1–7:
  - the corner u = u*, v = 1/2, where τ₁ − u* ≤ (u − u*)(1 − κκ′) ≤ 0;
  - the Borel sums and (P1)–(P3);
  - the cone 𝒞, with r₀/2 − 3C_c ε ≥ r₀/8 once ε ≤ r₀/(16C_c);
  - the uniqueness step: the hypotheses of lem:ii-f-1-3 hold in Steps 4 and 6, and the compactness of Step 7.
- lem:tl5-wg-lchart (1)–(5) and lem:tl5-wg-tension (a), (b), recomputed in full (dv(∇′_A∂_B) = (e^(−2W)/2)χ̲_AB, …).
- thm:tl5-wg-data:
  - the gluing with ϖ and the Grönwall bound f′ ≤ K₀f + Y₀;
  - det = 1 + dv(ξ), with |dv(ξ)| ≤ |ξ|/(√2Ω̂);
  - (W1)–(W4) and the formula for G^♯⁻¹.
- lem:tl5-xt-seed-jets (b): δ∂_v⁴γ_(φ1φ1) = (4λπ⁴/81) r_s^(1/2)(1 + x)h(x)(2(1 + x)c₀ − (1 − x)s₀).
- lem:tl5-xt-gauge (b), (c): det g = −4e^(4W) det γ, the Υ formula, and |ν| ≤ (3/2)|G||D̂h′|.
- lem:tl5-xt-rho (a), (b), including the identity 6∂_u∂_vR/R + 12∂_uR∂_vR/R² and the scalar curvature in x.
- All printed numbers of lem:tl5-xt-rx, lem:tl5-xt-k1, thm:tl5-xt and prop:tl5-xt-seed (see above). Two points in
  prop:tl5-xt-seed are on the safe side: r/R is bounded using the larger r in the numerator, and R ≥ r − (r − R) is
  bounded with the smaller r.
- lem:tl5-dn-family (a)–(d):
  - L ≥ 1 and the strict growth of the Grönwall bound;
  - the initial term 2(Λ₀′M₁ + Λ₀)ε of η₁;
  - the contraction T_w with constant Ĵ⁻η₁ ≤ 1/2 on A, where the first components stay in [r₀ − η₀, r₁ − η₀];
  - the bounds |a_t| ≤ η₂, which uses η₀ < ρ ≤ 1, and λ > 0 through the bracket ≥ 1/2.
- thm:tl5-dn:
  - injectivity through the isotropy groups;
  - invertibility at the axes through the real scalar on the z₂-plane;
  - the monotone V with ∂_vV ≥ λ(1 − 2η₂^in η₀^out);
  - the inclusions u* − η ≤ u_m − η₀^out and v* − η ≤ v_m − 3η₀^in;
  - dũ = λ du on N₁ (a_t = a_z = 0 there), giving f < 0;
  - the transfer of (a)–(c) of def:tl5-cip-development through Ψ.
- lem:tl5-continuation:
  - q(2A) and q(1/(2B)), and the nonempty, open and closed argument;
  - the limit metric: tilt is a closed condition, Lorentzian by lem:tl5-wg-norms (b);
  - agreement with rem:tl5-wg-continuation.
- rem:tl5-beyond and rem:tl5-constants: the quoted bounds 3.73 × 10⁻⁵ and 5.0 × 10⁻⁴ match prop:tl5-points and
  prop:tl5-boxes-second; 10⁻⁶⁸/G follows from 4 × 10^66.9 G ε_r < 1; and the regularity claim for env holds.

Not checked by computation: the figures F² ≈ 10^138, 10^66.9 and 10^1916 of rem:tl5-constants. These are numerical
observations on a computed solution, which the remark says no proof uses, and recomputing them needs programs the
brief excludes.

All lines of the unit were reached.
