## 9. Coordination: what L2 and L9 need, and what the (F1)–(F3) writer should supply

Deduced throughout. proofs/P-F123.md was not read or edited.

### 9.1 The route's structure

- The wave-gauge route proves existence of a vacuum metric g on (almost all of) D in the gauge Υ(g, ĝ) = 0, by
  lem:tl5-continuation applied to the reduced problem.
- It then converts g to the double-null form of def:tl5-problem by a construction (L9).
- It never needs well-posedness of the characteristic problem in double-null gauge.

### 9.2 L2: the statements the reduced problem needs

1. **(R0) The reduced problem.**
   - The reduced equation Ric(g) − δ\*_gΥ(g, ĝ) = 0, with Υ^μ := g^{αβ}(Γ(g) − Γ(ĝ))^μ_{αβ}, is a quasilinear wave system
     for the components of g.
   - Its characteristic data on N₀ ∪ N₁ are the full components g_{μν} there. They are built (L1) from the free data
     of def:tl5-problem (W, P, Q of eq:cone-data, R of prop:cone-exact, the shift from Ric_vx = 0) by solving, along
     the generators, the constraint ODEs and the restriction of Υ = 0 (Rendall's method).
   - On N₀ these data are the seed's, and h = 0 there.
   - L1 must also give the transversal derivatives of order ≤ 3 on N₁, by transport along N₁. They enter the level-3
     data norm δ through Γ ∋ T.
2. **(F1_W) Local existence.**
   - Statement: for smooth data, corner-compatible to all orders, there is a smooth solution of the reduced equation on
     a neighbourhood of N₀ ∪ (N₁ ∩ {v ≤ s₁}) for some s₁ > 1/2.
   - Source: Rendall (1990) in four dimensions; [CTG23, §4] / [CCTW16] in all dimensions. This is exactly what
     thm:std-ctg-neighbourhood provides, *before* any of its three "further facts".
3. **(F2_W) Uniqueness.**
   - Statement: two smooth solutions on the same bootstrap domain D_s with the same data, and with |h| ≤ c₀κ (see
     (F*)), coincide.
   - Proof: an energy estimate for their difference, a linear wave system on the domain of dependence. This is standard
     and needs no uniqueness of maximal developments.
4. **(F3_W) Continuation.**
   - Statement: a smooth solution on D_s with s < v\* extends to some D_{s′}, s′ > s.
   - Proof: local existence for the reduced system near the future boundary of D_s.
     - With the tilted boundaries of (F\*) this is a mixed problem: Cauchy data on a spacelike piece and characteristic
       data on N₁ ∩ {v ≥ s}.
     - It reduces to a Cauchy problem by Rendall's extension of the characteristic data, plus finite propagation speed.
   - This is standard, but it is not literally [CTG23]'s statement (two null hypersurfaces). It must be written or
     cited separately.
5. **(F4_W) Constraint propagation and symmetry.**
   - If the data satisfy the characteristic constraints and Υ = 0 on N₀ ∪ N₁, then Υ ≡ 0 on the solution's domain,
     because Υ solves a homogeneous linear wave equation with vanishing characteristic data. So the solution is vacuum.
   - The T² action and the reflections φ_i ↦ −φ_i are isometries of ĝ and of the data, so by (F2_W) they are
     isometries of g; hence g − ĝ ∈ V.
6. **(F\*) The bootstrap domains must have future boundaries that are not timelike for g. This point is new relative to
   S-H123.**
   - In wave gauge relative to ĝ, the coordinate hypersurfaces {v = s} and {u = u\*} are null for ĝ but not for g:
     g^{uu} = −h(L, L)/(4Ω⁴) + O(h²), and the sign is unknown.
   - At top order, the energy flux of □_g through such a hypersurface contains an indefinite term
     O(|h|)|∇_L̲Ψ_I|² in the transversal derivative. The flux of that same hypersurface does not control this
     derivative, and no higher level does at |I| = 3.
   - Uniqueness on D_s = {v ≤ s} can also fail if {v = s} is timelike for g.
   - *Remedy.* Tilt the future boundaries by a small slope:
     D^κ_s := D̄ ∩ {u + κ′(v − 1/2) ≤ u\*} ∩ {v + κ(u + 10) ≤ s}.
     - These hypersurfaces are spacelike for ĝ, with |∇τ|²_ĝ = −κ/Ω² < 0 for τ = v + κu.
     - They stay spacelike for g if |h|_{C⁰} ≤ c₀ min(κ, κ′)Ω² for an explicit c₀.
     - Under the bootstrap, |h| ≤ C_S e^{φ*/2}·2A_w ≈ 10⁻⁶ or less at the numbers of §6, so κ = κ′ = 10⁻⁴ is ample.
   - The domains D^κ_s are lower sets in (u, v), so every characteristic rectangle in the past of a point of D^κ_s lies
     in D^κ_s. The fluxes through the tilted boundaries tend to the characteristic ones as κ → 0, so all constants of
     this report are their κ → 0 limits.
   - The existence region becomes D^κ := {u + κ′(v − 1/2) ≤ u\*, v + κ(u + 10) ≤ v\*}. It contains
     [−10, u\* − 3κ′] × [1/2, v\* − 9κ] × S³.
   - **lem:tl5-continuation must be restated with D_s := D^κ_s.** Its proof does not use the shape of D_s. (F1)–(F3)
     are then needed in that form.

### 9.3 L9: the statement the double-null conversion needs

Let g be a smooth vacuum metric on D^κ, T²×reflection-invariant, which agrees with the data on N₀ ∪ N₁ (so N₀ and N₁ are
g-null), with ‖g − ĝ‖_{C^{1,1}(D^κ)} ≤ ε₁ (in the frame of §2.1). L9 must show the following.

1. **(eikonal)** The function ũ, constant on the g-null hypersurfaces through the leaves S_{u,1/2} of N₀ (outgoing) with
   ũ = u on N₀, and the function ṽ, defined likewise from N₁ (ingoing) with ṽ = v on N₁, are smooth and have no
   caustics or crossings on a region containing D′ := [−10, u\* − η] × [1/2, v\* − η] × S³, with η ≤ C ε₁.
   - Ingredients: ODEs along null geodesics (the bicharacteristics of g^{αβ}∂_αũ∂_βũ = 0).
   - A Raychaudhuri bound on the expansions of the null congruences of g, from those of ĝ (bounded away from −∞ on D̄:
     the approximant's θ_leaf = 3∂_vR/R > 0 on D\*, computed) plus O(ε₁).
2. **(coordinates)**
   - Define x̃ and φ̃ to be constant along the outgoing null generators and equal to x and φ on N₀.
   - Then (ũ, ṽ, x̃, φ̃) is a diffeomorphism of a neighbourhood of D′ onto a region containing D′.
   - In these coordinates g has the form of the class in the gauge (eq:class-metric, with β from the generators'
     x-drift), and its fields R, P, Q, W, β are smooth.
3. **(data)** On N₀ ∪ N₁ the new coordinates coincide with the old (both hypersurfaces are g-null and the definitions
   restrict to the identity). So the converted g induces the data of def:tl5-problem and is a solution on D′.

**What L9 does not need.** L9 needs no uniqueness in double-null gauge and no well-posedness of the double-null
characteristic problem, because it is applied to a metric already known to exist.
- The obstruction the chapter names after lem:tl5-continuation is uniqueness, up to isometry, of the maximal
  development. It enters only if one wants the solution found to be *the* double-null solution: for uniqueness, or to
  identify it with a solution obtained otherwise.

### 9.4 Recommendation for the coordinator

- **Reusable from the double-null (F1)–(F3) writer.** The second of the chapter's three "further facts" ("double-null
  coordinates on that neighbourhood … cover a region D_{s′}") is, in substance, L9's items 1–2.
  - If that writer supplies it **for a given smooth T²×reflection-invariant metric g close to ĝ in C^{1,1}, with an
    explicit η in terms of ‖g − ĝ‖_{C^{1,1}} and the null expansions of ĝ**, it is exactly what L9 needs.
  - That is the one deliverable of the double-null writer on this route's critical path.
- **Not needed for the existence theorem by this route.** The first and third facts (extension of the symmetries to the
  development, and "a solution in the gauge is determined by its data"), i.e. double-null uniqueness. They are needed
  only for a uniqueness statement.
- **Needed and not yet assigned.** (F1_W)–(F4_W) in the tilted form (F\*), and the restatement of lem:tl5-continuation
  with D_s := D^κ_s.
  - (F1_W) is thm:std-ctg-neighbourhood as it stands.
  - (F2_W) and (F4_W) are short standard proofs.
  - (F3_W), the spacelike–null corner, is the one piece that must be cited or proved with care.
