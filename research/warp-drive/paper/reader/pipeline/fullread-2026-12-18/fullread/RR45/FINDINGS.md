# RR45 — findings

**Unit.** RR45, Ch 51, 81-class-system.md, lines 1292–2537 (the file has 2536 lines; the unit runs to its end):
sec:class-axes (1292), sec:class-planar-shear (1394), sec:class-axes-stability (2227), cor:class-two-dust and
rem:class-scope.

**Files read (md5 at start; line numbers refer to these versions).**

| file | md5 | lines read |
|---|---|---|
| chapters/81-class-system.md | 71e1dd94224011717ea238b377a534eb | 1292–2536 in full; context 1–470, 1131–1291 |
| STYLE.md | 991a0b238a9ae05b937fe81a2a2d67a4 | in full |
| chapters/80-two-dusts.md | e5151c0c2863857cf900e2a2768a0e59 | 150–440 (context for cor:class-two-dust) |
| chapters/95-standard-results.md | 8060f7c5ec3f4d858cfd4281fd01d3e2 | statements of thm:std-bh-embedding, thm:std-bh17-embedding, thm:std-sy-extension |

Every cross-reference in lines 1292–2536 (64 labels) was resolved by grep in chapters/; all exist.
Nothing under notes/, proofs/, pipeline/, STATUS.md or OPEN-WORK.md was read.

**Times.** Start Fri Dec 18 06:59:22 UTC 2026; end Fri Dec 18 07:36:18 UTC 2026 (date -u).

**Checked by computation** (all scripts in checks/, runnable with python3; sympy 1.14, mpmath 1.3):

- checks/flat_model.py (sympy exact, mpmath for the rings): every integral and value of prop:class-flat-model (a), (b)
  (‖κ‖² = 2π/ε², ‖∇u_ε‖² = π, quotient √2/ε; I_ε ≥ √(2π) ε³/16, the closed form of R_ε, the two ring integrals and the
  quotient ≤ 1/ρ0 tending to 1/ρ0; ℓ for the Gaussian, 𝒜ℓ = κ, σ_pl = ℓ − 2𝒜ℓ, ‖σ_pl‖ = ‖ℓ‖, ‖ℓ‖² = 4π/ε²,
  ‖𝒜ℓ‖ = ‖ℓ‖/√2), and the flat values of rem:class-leaf-numerics (1/2, 1/(2√3) = 0.288675, √2/ε = 7.07, 14.14, 28.28,
  56.57).
- checks/leaf_algebra.py (sympy exact): lem:class-leaf (c) (|∇F|², ∇F, ν^r, ∂ν^r/∂h′ = −det₂^(1/2)/N_L³,
  √det γ3), lem:class-volterra (ν^r/a_L, E_L(0, z, p) = A3 p³/B3, G(0, z, p), ∂_p G at 0), eq:class-leaf-g and the
  identity det₂ − γ_zz N_L² = −(γ_z1 + γ_zz q)², eq:class-x and |χ̸ − ½ tr χ̸ γ̸| = |σ|/√2, the display of Step 10 of
  thm:class-stability, and the chart computations of the proof of cor:class-two-dust (inverse of the (v, R) block,
  R_v = e^ψ f/2 from nullity, du(∂_R|_τ) = (1 − R_v)/R_u, the outer boundary radius b(τ) and v = V + 1 + τ_end − τ on it).
- checks/hardy_constants.py (sympy exact): the Hardy-operator constants of lem:class-leaf-reference (b′)
  (‖T_2‖ ≤ R/2, |T_1 ω| ≤ r ‖ω‖/(3√2), ‖T_1‖ ≤ R²/(6√2) ≤ R², ‖ω‖ ≤ 2‖F‖, |δh| ≤ √2 r ‖F‖), the last term R²/2 of
  lem:class-leaf-states (c), the operator bounds 1 and 9δ² of Step 5 of lem:class-leaf-differences, the inequalities
  sampled exactly on eight polynomial weights, and the contraction and self-map constants of lem:class-volterra and of
  Steps 3–5 of lem:class-leaf-states.
- checks/m2_chain.py (sympy): the chain-rule term behind RR45-m2.
- checks/build_patches.py: builds patches.json from the chapter's exact text and checks that every old string occurs
  once, that no two overlap, and that every new line has at most 120 characters (the resulting source lines are at
  most 121, as the chapter's own).

**Counts.** M: 1. m: 2. n: 2.

---

## RR45-M1 (M) — 81-class-system.md:2478–2486, Step 10 of the proof of thm:class-stability

Quoted:

> Here σ_A[□_g u_A] is computed from U′ := U with Θ_A replaced by □_g u_A = div_g P_A. 𝒩_k(U) controls div_g P_A at the
> order k − 1 only, so U′ lies in the ball 𝔅′ of [[lem:class-leaf-differences]] (b), which bounds the middle term on 𝒰_δ
> by C ‖Δ_A‖_(L²(𝒰_(2δ))), the factor σ_A[Θ_A] + σ_A[□_g u_A] being bounded: the map of [[eq:class-leaf-volterra]] from
> H_L to σ_L is a Hardy-type average. Near an axis the energy of Δ_A is taken on 𝒯′_A, the tube for P_A of T_(τ0,U)(S_A)
> ∪ ({ρ2 ≤ δ1} ∩ Σ_τ0 ∩ Ω_U), δ1 > 0 fixed. [...] so for 2δ e^(L (τ1 − τ0)) ≤ δ1 every 𝒯′_A ∩ Σ_τ contains the points of
> {ρ2 < 2δ} near the axis, as the bound on 𝒰_δ needs.

**What is wrong.** The Gronwall argument for Δ_A is run on a set on which the closed equation for Δ_A does not hold.

1. The displayed equation for P_A(Δ_A) holds only where ζ_A = 1. Near the axes the source of (Aug3) is the partition of
   S_A^ax and S_A weighted by ζ_A, with (1 − ζ_A) S̊_A beside it: Step 6 (2375–2376) says "At a point x where S_A^ax is
   used, ζ_A(x) ≠ 0", and the subtraction of [[prop:class-augmented]] (d) needs ζ_A = 1. Where ζ_A < 1, P_A(Δ_A)
   carries the term (1 − ζ_A)(S̊_A − ·), which does not vanish with (D, Δ_A).
2. Step 6 makes ζ_(A′) = 0 on the sets 𝒰_(r_B) about the points where an adapted boundary B of another family meets an
   axis, and near the points where a non-adapted component meets an axis; and ζ_A is 1 only on a neighbourhood of
   𝒯̊_A. The base {ρ2 ≤ δ1} ∩ Σ_τ0 ∩ Ω_U of 𝒯′_A is a full neighbourhood of the axes in the first slice, so 𝒯′_A
   contains points with ζ_A = 0. In cor:class-two-dust this happens for the outgoing family at the point where the inner
   sphere {R = a} meets an axis on Σ_τ0. So the energy inequality on 𝒯′_A does not close, and Δ_A = 0 on 𝒯_A, which
   Step 10 must give (it is what makes the solution a solution of the class system, and the uniqueness paragraph uses
   it), is not proved as written.
3. Restricting the base to a neighbourhood of T_(τ0,U)(S_A) does not by itself help with the lemma cited: the bound of
   [[lem:class-leaf-differences]] (b) needs Δ_A on all of 𝒰_(2δ), so a set with edges near the axis is not closed for it.
   Step 6 itself announces the right set (2373–2374): "in Step 10 the energy of Δ_(A′) is taken on a set inside
   {ζ_(A′) = 1} that is a union of leaves of u_(A′)", and the chapter has the matching estimate,
   [[lem:class-leaf-states]] (c), on sets closed under arcs, in which only values on the arcs enter. Step 10 uses
   neither.

**Evidence.** Lines 2362–2391 (Step 6: ζ_(A′) = 0 on 𝒰_(r_B) at 2370; S_A^ax used only where ζ_A ≠ 0 at 2375–2376;
the promised union of leaves at 2373–2374), 270–283 and 301–335 ((Aug3) with ζ_A; the defect equation where ζ_A = 1), 1252 (off-axes Step 10 works on
𝒯_A ⊂ {ζ_A = 1}), 1632–1637 (lem:class-leaf-states (c)). The display at 2476 itself is right
(checks/leaf_algebra.py, "Step 10 display").

**Repair** (local, in patches.json; confidence about 85 % that it closes the step, the ingredients being in the
chapter). Take as energy set the P_A-tube of T_(τ0,U)(S_A) together with the leaves of u_A near the axis that come
within δ1 of it; for δ1 small the tube lies within C(δ1 + ε) of 𝒯̊_A, hence in {ζ_A = 1}. Since p_A = du_A and
ν_A = 0 by the first paragraph of the off-axes Step 10 (which uses no Δ_A), P_A(u_A) = 0 and the flow carries level
sets of u_A into level sets of u_A; the arcs of U′ are those level sets (last statement of
[[lem:class-leaf-differences]]); so each slice D of the tube near the axis is closed under the arcs of U′, and
[[lem:class-leaf-states]] (c), with U′ in place of U, bounds the middle term on D ∩ 𝒰_δ by C ‖Δ_A‖ on D ∩ 𝒰_(2δ).

old (2478–2485, from "Here σ_A[□_g u_A] is computed" to "With zero"):

> Here σ_A[□_g u_A] is computed from U′ := U with Θ_A replaced by □_g u_A = div_g P_A. 𝒩_k(U) controls div_g P_A at the
> order k − 1 only, so U′ lies in the ball 𝔅′ of [[lem:class-leaf-differences]] (b), which bounds the middle term on 𝒰_δ
> by C ‖Δ_A‖_(L²(𝒰_(2δ))), the factor σ_A[Θ_A] + σ_A[□_g u_A] being bounded: the map of [[eq:class-leaf-volterra]] from
> H_L to σ_L is a Hardy-type average. Near an axis the energy of Δ_A is taken on 𝒯′_A, the tube for P_A of T_(τ0,U)(S_A)
> ∪ ({ρ2 ≤ δ1} ∩ Σ_τ0 ∩ Ω_U), δ1 > 0 fixed. The axis {ρ2 = 0}, the zero set of K2, is invariant under the flow of P_A,
> since [P_A, K2] = 0; that flow being Lipschitz on the compact domain, ρ2 grows along it at most by a factor e^(L (τ
> − τ0)), so for 2δ e^(L (τ1 − τ0)) ≤ δ1 every 𝒯′_A ∩ Σ_τ contains the points of {ρ2 < 2δ} near the axis, as the bound on
> 𝒰_δ needs. Its lateral boundary is ruled by integral curves of P_A, so the transport has no flux through it. With zero

new:

> Here σ_A[□_g u_A] is computed from U′ := U with Θ_A replaced by □_g u_A = div_g P_A. 𝒩_k(U) controls div_g P_A at the
> order k − 1 only, so U′ lies in the ball 𝔅′ of [[lem:class-leaf-differences]], whose states have bounds (M, c), and the
> factor σ_A[Θ_A] + σ_A[□_g u_A] of the middle term is bounded on 𝒰_δ by (b) there. By the first paragraph of Step 10 of
> the proof of [[thm:class-stability-off-axes]], which holds here unchanged, p_A = du_A with u_A an eikonal, so P_A(u_A)
> = 0, and near the axis the arcs of U′ lie on the level sets of u_A ([[lem:class-leaf-differences]]). The equation above
> holds where ζ_A = 1, and ζ_A vanishes near some points of the axes (Step 6). Near an axis the energy of Δ_A is
> therefore taken on 𝒯′_A, the tube for P_A of T_(τ0,U)(S_A) ∪ L_A, where L_A is the union of the leaves of u_A in Σ_τ0 ∩
> Ω_U over the disc {|y| ≤ δ1} that come within δ1 of T_(τ0,U)(S_A), and δ1 > 0 is so small that 𝒯′_A, which lies within
> C (δ1 + ε) of 𝒯̊_A, lies in {ζ_A = 1}. The axis {ρ2 = 0}, the zero set of K2, is invariant under the flow of P_A, since
> [P_A, K2] = 0; that flow being Lipschitz on the compact domain, ρ2 changes along it at most by a factor e^(L |τ − τ0|),
> and it carries level sets of u_A into level sets of u_A. So for 2δ e^(L (τ1 − τ0)) ≤ δ1 the arc of U′ through every
> point of D := 𝒯′_A ∩ Σ_τ in 𝒰_δ lies in D, and [[lem:class-leaf-states]] (c), with U′ in place of U, bounds the middle
> term on D ∩ 𝒰_δ by C ‖Δ_A‖_(L²(D∩𝒰_(2δ))). The lateral boundary of 𝒯′_A is ruled by integral curves of P_A, so the
> transport has no flux through it. With zero

Points the author should confirm when applying it: that ζ_A can be taken equal to 1 on a neighbourhood of 𝒯̊_A that
contains the leaves of u_A through its points near the axis (Step 6 already requires the leaves used there to stay off
the lateral boundaries), and that the partition region where both S_A^ax and S_A are used is covered (there the
equation for Δ_A is the convex combination of the two defect equations, both linear in (Δ_A, D, ∂D), since the true
□_g u_A satisfies both forms by [[eq:class-x]]).

---

## RR45-m1 (m) — 81-class-system.md:2068–2070, lem:class-leaf-reference (o) Step 1

Quoted:

> [[lem:class-volterra]] applies at every z0 with |z0 − z(p)| ≤ r_1, r_1 ≤ r_*/2 depending only on these bounds and r_*,
> with one r0 and one C_0 for all such z0, since its constants are bounds over a neighbourhood of (z0, 0) that hold
> uniformly.

**What is wrong.** "These bounds" are the C² norms of g_V and the C¹ norms of p_V and Θ_V. The statement of
[[lem:class-volterra]] (1488–1490) gives constants depending on "bounds for A3, B3, C3, D3 and their derivatives of
order at most two". C3 = γ3(∂_z, ∂_(y1))/r and D3 = (γ3(∂_(y1), ∂_(y1)) − B3)/r² are quotients by r and r², so their C²
norms are bounded by the C³ and C⁴ norms of γ3, not by its C² norms. The dependence claimed in (o), and carried into
(a), (b) and (b′) (where 𝔐 bounds only the C³ norms of g), does not follow from the lemma cited.

**Evidence.** It does follow from Step 2 of the proof of [[lem:class-leaf-states]] (1652–1675): there G is written
through γ_zz, γ_z1, γ_11, γ_22 and their first derivatives, with C3 = ∂_(y2) γ3(∂_z, ∂_(y2)), so G, ∂_z G and ∂_q G
need only the C² norms of the metric, and the proof of [[lem:class-volterra]] uses of G nothing else
(eq:class-leaf-g checked in checks/leaf_algebra.py). So the claim is true and the reference incomplete.

**Repair** (local, in patches.json).
old: `such z0, since its constants are bounds over a neighbourhood of (z0, 0) that hold uniformly. Its proof provides C_1, C_2`
new:
> such z0, since its constants are bounds over a neighbourhood of (z0, 0) that hold uniformly; of the metric they need
> only the C² norms, G being written as in Step 2 of the proof of [[lem:class-leaf-states]] through the components of
> γ3 and their first derivatives, C3 among them. Its proof provides C_1, C_2

---

## RR45-m2 (m) — 81-class-system.md:2201–2202, lem:class-leaf-tame, proof (ii)

Quoted:

> So the derivatives of order at most five of s_X, h_X, ∂_y h_X, 𝔰_X and W_X ∘ Λ_X, of order at most four of ∂_y² h_X and of
> order at most six of g_X ∘ Λ_X are bounded on I × Q̂ by C

**What is wrong.** The hypothesis is ‖W − W̊‖_(C^5) ≤ r with W = (g, ∂g, p_A, Θ_A), so g is bounded in C^6 but p_A and
Θ_A only in C^5. A sixth derivative of g_X ∘ Λ_X in (t, z0) contains (∂_z g_X) ∘ Λ_X times a sixth derivative of h_X in
(t, z0), and h_X = z0 + |y|² ∫_0^1 θ s_X(θ|y|) dθ makes that a sixth (t, z0)-derivative of s_X, which needs sixth
derivatives of the integrand's arguments W_X (checks/m2_chain.py shows the two chain-rule terms). The text itself bounds
h_X only to order five. So the bound at order six is not proved and fails in general on the ball. Nothing uses it:
(iii) uses pointwise bounds for factors with a ≤ 4 derivatives, and order five holds (h_X to order five, g in C^6).

**Repair** (local, in patches.json).
old: `order at most six of g_X ∘ Λ_X are bounded on I × Q̂ by C`
new: `order at most five of g_X ∘ Λ_X are bounded on I × Q̂ by C`

---

## RR45-n1 (n) — 81-class-system.md:2065, lem:class-leaf-reference (o) Step 1

Quoted: "At an axis point the spatial part of p_V is p_V(∂_z) dz ([[lem:class-phase-axis]])".

**What is wrong.** [[lem:class-phase-axis]] is stated for the gradient of a phase in the class; p_V is an invariant
covector of a state that "need not solve any equation", with "no phase [...] involved" (2057–2058). The fact holds by the
lemma's invariance argument (as Step 1 of the proof of [[lem:class-leaf-states]] argues directly, and as line 2255 says,
"the argument of [[lem:class-phase-axis]] applies"), so nothing changes.

**Repair** (local, in patches.json).
old: `spatial part of p_V is p_V(∂_z) dz ([[lem:class-phase-axis]]), of γ3-length at least c`
new:
> spatial part of p_V is p_V(∂_z) dz, p_V being invariant (the argument of
> [[lem:class-phase-axis]]), of γ3-length at least c

---

## RR45-n2 (n) — 81-class-system.md:1681, lem:class-leaf-states, proof Step 3

Quoted: "here with |∂_z G| ≤ 2C_1 on R."

**What is wrong.** eq:class-leaf-g-bounds gives |∂_z G| ≤ C_1 (r + |q|), and on R = {r ≤ r_2, |q| ≤ 1} this is at most
(1 + r_2) C_1; r_2 ≤ r_*/4 ≤ ρ1(p)/16 need not be at most 1. The step uses the bound only for r ≤ r_0 ≤ 1 and
|q| ≤ δ_p ≤ 1, where it holds, so no conclusion changes.

**Repair** (local, in patches.json): "on R." → "on R ∩ {r ≤ 1}." (the line is rewrapped to stay within 121 characters).

---

## Hardest steps checked and found right

- prop:class-axis (a)–(d): the parity arguments, the limit of κ2 on the axis and its coefficient 1/(a_⊥ ρ2) + O(ρ2),
  the screen at the axis and eq:class-x (symbolic).
- prop:class-flat-model in full, including the ring quotient and the Ḣ^j bound for the dilation average (symbolic).
- lem:class-gauss; lem:class-leaf (a)–(c): the polar form of γ3, ellipticity, ∂ν^r/∂h′ = −det₂^(1/2)/N_L³, parities
  (symbolic for the algebra).
- lem:class-volterra: E_L(0, z, p) = A3 p³/B3, p(0) = 0, the contraction and the bound |h′| ≤ C_0 r.
- lem:class-planar-shear, lem:class-interior-regularity.
- lem:class-leaf-states Steps 1–7 and (a)–(c): eq:class-leaf-g, G(0, z, q), eq:class-leaf-g-bounds, the one-leaf
  contraction, two axis points with C_4 = (C_1 + C_2)(1 + C_0), the foliation and arcs in 𝒰_(5δ/4), the pointwise bound
  (b) and the arc-closed L² bound (c).
- lem:class-leaf-differences: the balls, eq:class-leaf-sup, the divergence and radial forms, eq:class-leaf-inverse,
  the rules (P) and (Q), eq:class-leaf-compose, the operator bounds 1 and 9δ² of Step 5, the induction of Step 6 with
  ρ_n = (3/2 + 3·2^(−n−2)) δ, Step 7 and (c).
- rem:class-leaf-numerics: the flat limits 1/2, 1/(2√3) and √2/ε against the printed quotients.
- lem:class-leaf-reference (o), (a), (b), (b′): uniformity in z0, the Volterra difference, the Hardy operators
  (‖𝒜‖ ≤ 1, ‖T_2‖ ≤ R/2, |T_1 ω| ≤ r‖ω‖/(3√2)), ‖ω‖ ≤ 2‖F‖, |δh| ≤ √2 r‖F‖, the dependence on 𝔐.
- lem:class-leaf-tame (i), (iii)–(vi); def:class-adapted (the bounds 16 C_L δ_B² ≤ 2δ_B and 4 C_L δ_B² ≤ δ_B/2, the
  maps T_(τ,U), the identity case at τ0).
- thm:class-stability: Steps 3, 6, 9, domain of dependence, existence, smoothness, uniqueness, and the display of
  Step 10 (the subtraction is exact; the set on which it is used is RR45-M1).
- cor:class-two-dust: R_v = e^ψ f/2 ≤ 1/2, du(∂_R|_τ) = (1 − R_v)/R_u < 0, {R = b(τ)} ∩ Σ_τ = {u = U_b(τ)} ∩ Σ_τ,
  v = V + 1 + τ_end − τ ≥ V + 1 > v_end + η on the outer boundary, (H1), (H2′), against eq:two-dust-chart,
  prop:two-dust-background (c), lem:two-dust-domain and eq:two-dust-omega.
- The uses of thm:std-bh-embedding (3·2 > 4 in ℝ⁴, 2·2 > 3 in ℝ³), thm:std-bh17-embedding (H¹ ⊂ L⁴ in ℝ³) and
  thm:std-sy-extension (Stein's operator on W^(k,∞) and H^n) are within their hypotheses.

No line of the unit was left unread.
