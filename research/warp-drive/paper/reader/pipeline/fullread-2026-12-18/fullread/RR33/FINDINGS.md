# RR33: findings

Unit RR33: Chapter 39 and Chapter 40.

| file | md5 | lines read |
|---|---|---|
| P/chapters/47-s28-gluing.md | ff27c9de2bd6cbd8c60186085f543b21 | 1–832 (all) |
| P/chapters/48-s29-linear-stability.md | 30847a4051dcab40bbab19854b30d8bb | 1–782 (all) |

Start: Fri Dec 18 06:47:58 UTC 2026. End: Fri Dec 18 07:18:48 UTC 2026.

I read every line of the unit. Every [[label]] in both chapters resolves to a {#label}. I read the cited statements
where the proofs lean on them:

- Ch. 30 (30-s11-myers-perry.md): the Kerr–Schild Myers–Perry definition, lem:iii-b-3-1, -3-3, prop:iii-b-3-4,
  lem:s11-ks-domain, eq:iii-b-3-3, lem:iii-b-3-5, prop:iii-b-3-6, lem:iii-b-3-7, lem:iii-b-3-9;
- 61-after-shell.md: lem:after-shell-mp-data and rem:after-shell-bump;
- Appendix A (95-standard-results.md, lines 330–470): thm:std-cd-*;
- 60-settling-proof.md: sec:vii-0, lem:vii-1-1 and lem:vii-1-2;
- 46-s27-nonlinear.md: eq:vii-0-1, lem:vii-0-1, lem:iii-k-4-1 and prop:iii-k-1-2;
- 27-s08-iota-normal.md: lem:ii-f-1-3 and lem:ii-f-1-4;
- 03-theorems.md: thm:settling.

I checked [CD03] itself by its arXiv identifier gr-qc/0301073, reading the full text through a paper-text service.
These quotations and statements match the edition:

- (2.1), the constraint map, and (2.4), the formula for P*;
- Lemma 3.18, the Brouwer argument, whose statement and proof agree with lem:v-3-3;
- Theorem 8.1 and Remarks 8.2 and 8.4;
- (8.1), the parity condition (E.9) for finite Poincaré charges;
- (8.3), where β := min(α, 1) is printed;
- (8.5), where Theorem 5.6 is applied with s = t − 1 although its solution space puts δg in H^(s−n+2), so that
  δg ∈ H^t needs s = t + n − 2;
- (8.6) and (8.7), where R⁻¹ is printed;
- the statement of Theorem 5.6, with s ≥ n − 2.

I did not check the remark's claim that the proof of Theorem 5.6 uses s ≥ n − 1. The edition does not use Theorem 5.6.

**Checked by computation** (sympy 1.14.0, exact symbolic arithmetic; the scripts are in checks/):

- *checks/flux_identity.py.* The linear part of the flux identity [[eq:v-1-1]]: N(∂∂h − Δ tr h) − 2Yⁱ(∂_jK_ij − ∂_i tr K)
  equals the divergence of the vector of 𝔟_X, for generic symmetric h and K and every Killing pair (N affine; Y affine
  with an antisymmetric part). It also checks the scaling laws of [[lem:v-1-4]], ρ(c⁻¹K, c⁻²g) = c²ρ and
  J(c⁻¹K, c⁻²g) = cJ. Result: all true.
- *checks/charges.py.* The Jacobian D𝔮(p_m) of [[prop:v-2-3]], done exactly:
  - The script builds the Kerr–Schild Myers–Perry metric from the edition's definition and linearises it at
    (m, 0, 0, 0) in the directions m, w₁, w₂, A₁₂, A₁₃, A₃₄, c₁ and c₂.
  - It forms (δg, δK) on {t = 0} with K_ij = NΓ⁰_ij, which is [[eq:v-0-2]].
  - For all 15 basis elements of [[eq:v-0-4]] it takes the limit R → ∞ of the flux of 𝔟_X, by a series in 1/R and
    exact moments on 𝕊³.
  - Output: ∂𝔔_(e₀)/∂m = 6π²; base 𝔔_(e₀) = 6π²m; ∂𝔔_(e_l)/∂w_l = −6π²m; ∂𝔔_(e_ab)/∂A_ab = −4π²m;
    ∂𝔔_(e′_l)/∂c_l = −6π²m. Every other entry of these eight columns is exactly 0.
  - This includes a₁₂ = ∂𝔔_(e_l)/∂c = 0 and the block a₂₁ = ∂𝔔_(e′_l)/∂w_k = 0 that [[rem:s28-jacobian]] reports
    numerically. That block is in fact exactly zero at p_m.
  - The other seven directions follow from these by the coordinate permutations in O(4).
  - The output of the run over w₁, w₂, c₁, c₂, A₁₂, A₁₃, A₃₄ is in checks/charges_out.txt. The run over m and base was
    `python3 charges.py m base`.
- *checks/momentum_sign.py.* The sign of the ADM momentum, for finding m1:
  - The linearised Codazzi identity G₀ᵢ = ∂_jK_ij − ∂_i tr K holds for generic h with the chapter's K. Result: true.
  - The black hole of 𝒫_p*g^KS moves along y¹ = −y⁰ tanh w.
- *checks/make_patches.py.* Writes patches.json and checks it: each old string occurs exactly once, each new line is at
  most 120 characters, and the patched file has no line over 121.

**By hand.** Every other computation and estimate of both chapters, listed at the end.

## Counts

M: 0. m: 1. n: 0.

## Findings

### RR33-m1 (m): the sign of the ADM momentum, and the sign statements that follow from it

Where:

- 47-s28-gluing.md:149, and the same convention at :265, :278 and :293.

Text as it stands:

- 47-s28-gluing.md:148–149: "In ADM units (Newton's constant equal to one) the energy is 𝔔_(e₀)/16π and the momentum
  −𝔔_(e_l)/16π, as −2(K − (tr K)δ) is −2 times the momentum density, and similarly for the others."
- :265: "So a₁₁ = −6π²m; in ADM units the momentum per unit rapidity is the energy."
- :278: "c_J = −4π²m; in ADM units the angular momentum is (πm/4)A_ab, two thirds of the mass per unit spin."
- :292–293: "In ADM units its values are: energy 3πm/8, momentum per unit rapidity equal to the energy, angular momentum
  πm/4 per unit spin, centre of mass shifted by the translation."

**What is wrong.** With the chapter's own K ([[eq:v-0-2]], K = ∇n with n future directed), the ADM momentum is
**+𝔔_(e_l)/16π**. The minus sign belongs to the opposite convention for K (K = −∇n). The reason given,
"(K − (tr K)δ) is the momentum density", is likewise the opposite convention's.

**Evidence.** Two independent arguments give the same sign.

1. *Codazzi.* For K = ∇n, D^jK_ij − D_i tr K = G(n, e_i). This is checked in linearised form in
   checks/momentum_sign.py. Let G = 8πT and let jᵢ := −T(n, eᵢ) be the momentum density seen by the normal observer;
   for matter moving in +x¹, T^(01) > 0 and T₀₁ = −T^(01). Then [[eq:v-0-1]] gives J_i = −2G(n, e_i) = 16π j_i, just
   as ρ = 2G(n, n) = 16π T(n, n). The flux identity [[eq:v-1-1]] then gives 𝔔_(e_l) = ∫J_l = 16π P_l. This has the
   same sign as for the energy, not the opposite one.
2. *The chapter's own Jacobian.*
   - Under 𝒫_p(y) = Λ_w y with Λ_w = exp(wB₁), the black hole, which sits at x¹ = 0, satisfies
     sinh w · y⁰ + cosh w · y¹ = 0. So it moves with velocity −tanh w, and its physical momentum is −Ew + O(w²),
     with E = 3πm/8.
   - The chapter's a₁₁ = −6π²m, which checks/charges.py confirms exactly, gives 𝔔_(e₁) = −6π²m w. So the momentum is
     𝔔_(e₁)/16π = −(3πm/8)w = Ew_hole.
   - With the printed sign, −𝔔/16π, the momentum would point against the motion.
3. *Consequences for the other lines.*
   - Angular momentum. With the same normalisation the angular momentum about e_ab is 𝔔_(e_ab)/16π = −(πm/4)A_ab.
     This is consistent: A = aW₁₂ gives ℓ_A ∋ r(x¹dx¹ + x²dx²) + a(x²dx¹ − x¹dx²), the usual Kerr–Schild orientation
     with rotation along x¹∂₂ − x²∂₁ = −W₁₂x.
   - Centre of mass. 𝔔_(e′_l)/𝔔_(e₀) = −c_l, and the black hole sits at y = −c. The phrase "shifted by the translation"
     leaves the sign open.

**Effect.** These lines are interpretation only ("Only 𝔔 is used below"), and the magnitudes 3πm/8, πm/4 and "two
thirds" are right. No result changes.

**Repair** (local; four pairs in patches.json, all under id RR33-m1).

- "the momentum −𝔔_(e_l)/16π, as −2(K − (tr K)δ) is −2 times the momentum density, and similarly for the others."
  -> "the momentum 𝔔_(e_l)/16π, as ρ and J, with K as in [[eq:v-0-2]], are 16π times the energy and momentum
  densities, and similarly for the others."
- "So a₁₁ = −6π²m; in ADM units the momentum per unit rapidity is the energy."
  -> "So a₁₁ = −6π²m; in ADM units the momentum is −w times the energy to first order, the black hole moving with
  velocity −(tanh|w|)w/|w|."
- "c_J = −4π²m; in ADM units the angular momentum is (πm/4)A_ab, two thirds of the mass per unit spin."
  -> "c_J = −4π²m; in ADM units the angular momentum 𝔔_(e_ab)/16π is −(πm/4)A_ab, two thirds of the mass per unit spin
  in size."
- "per unit rapidity equal to the energy, angular momentum πm/4 per unit spin, centre of mass shifted by the
  translation." -> "−w times the energy, angular momentum πm/4 per unit spin in size, centre of mass at −c, to first
  order in (A, w, c)."

(Line breaks are as in patches.json.)

## Hardest steps checked and found right

**Chapter 39**

- [[lem:v-1-1]]: the traces and the third-derivative chain that make Y affine.
- [[lem:v-1-2]]: the integration by parts and the vanishing bulk terms (sympy).
- [[prop:v-1-3]]: the exponent 2 + d − 2α < 0 for d ≤ 1 and α > 3/2, the continuity in (a), and the O(4) covariance
  in (b).
- [[lem:v-1-4]]: the scaling, R^(−2−d) (sympy for the scaling of ρ and J).
- [[def:v-2-1]] and [[lem:v-2-2]]: the domain conditions on ε_P.
- [[prop:v-2-3]]:
  - the equivariance 𝒫_p ∘ Õ = Õ ∘ 𝒫_(p·O), and the Schur reduction to c_E, a₁₁, a₁₂, a₂₁, a₂₂ and c_J;
  - each entry, by hand and exactly by sympy, including c_E = 6π², a₁₁ = a₂₂ = −6π²m, a₁₂ = 0, c_J = −4π²m and the
    trace (4 − n) = 0;
  - the determinant 6π²(6π²m)⁸(4π²m)⁶.
- [[lem:s28-setting]] (e): the projection formula.
- [[lem:v-3-2]]:
  - (a): the lower bound (2C₁)⁻¹ with r_c ≤ (2C₁C₃)⁻¹;
  - (b);
  - (c): the argument that z_* ∈ B.
- [[lem:v-3-3]] against [CD03, Lemma 3.18].
- [[thm:v-3-1]]:
  - Steps 1–5, with order k = 3 and j = 7;
  - the scaling bounds R^(−α) and the Step 4 errors O(R^(3−2α));
  - the choice of r′(R) in Step 5.
- [[rem:v-3-4]]: f′ = 2χ_∞m₀/(|x|² − m₀) ∈ [0, ⅔], the coefficient −2m₀(δ − 3x̂ ⊗ x̂) and tr ∇²f = 2m₀r⁻³.
- [[lem:vii-2-1]]: (a)–(c), including the O(r⁻⁴) graph correction to the energy flux.
- 𝔎^G = span(e₀): the torus fixes only span(W₁₂, W₃₄), and the reflections reverse those.
- [[prop:vii-2-2]]:
  - Steps (1)–(7);
  - the one-dimensional obstruction;
  - the a priori bound |m − m₀| ≤ Cζ from 6π²|m − m₀| ≤ C(ζ + |m − m₀|)R⁻² + Cζ;
  - the error of Step (5), which is O(R⁻²) at d = 0 and so within the stated O(R⁻¹).
- [[cor:vii-2-3]]: J = k + 5, the weights (3R)^(k+6) and k − 2 ≥ d₁ + 3.

**Chapter 40**

- [[lem:viii-1-1]]: the construction of g_ε and its 1-jet O(ε²).
- [[prop:viii-1-2]]: the principal symbol ½g⁻¹(ζ, ζ) of δGδ*.
- [[thm:viii-2-2]]:
  - the exponent −(α − 2) + ε′ = −2 − ε_t;
  - the decomposition of Step 3;
  - the compactness of L′_p in Step 4 (C_♭t_* ≤ t^♭_*).
- [[cor:viii-2-3]]: the Haar projection Π.
- [[lem:s29-g-on-n]]: R_ν < 5R₁ < R₃ ≤ r_1, and the time orientation.
- [[lem:s29-slabs]].
- [[lem:ix-1-1]]: local finiteness.
- [[lem:ix-1-2]]:
  - g⁻¹(d(t + |x|), d(t + |x|)) = −4m₀|x|⁻²;
  - g⁻¹(d(t + |x|), dt_*) = −1 − ψ′ − 2m₀|x|⁻²(1 − ψ′);
  - the bound B_p and the compact set L_p.
- [[lem:ix-2-1]] (a)–(f):
  - the formula for DRic and the formula for 2L⁰;
  - δGδ*w = −½□w − ½Ric w;
  - Y^♭ = k(n, ·) + ½k(n, n)n^♭.
- [[thm:ix-2-2]]: Steps 0–3.
- [[cor:ix-2-3]]: the data of ℒ_(Z+V+V⁰)g.
- [[rem:ix-2-4]] (c).

No lines of the unit were left unread.
