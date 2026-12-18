### 1.2 Level four: what bounds S_M, and what in it is wasted

**What bounds it (record).** S_M^l = μ^(−3/2) ∫ w_t (𝔠^Mq₁ 𝔛^u_(1,t) 𝔜^l_(1,t) + 𝔠^Mq₂ 𝔛^u_(2,t) 𝔜_(2,t)) [𝔨₂]_t dt
(def:tl5-hfu-constants and def:tl5-hfe-constants, 87:7136–7156 and 87:7566–7588; lem:tl5-hfu-mixed, 87:7158–7202).
Each product is the Hölder pair ⟦X⟧_(2,∞) ⟦Y⟧_(∞,2) of lem:tl5-hfs-mixed: 𝔛 is the leaf Sobolev step (sup over a leaf,
by the rotations ℒ^J), 𝔜 the transport along the curves (sup over v, by ∂_γ). Every factor is a coefficient of 𝔍_g,
and the factor [𝔨₂]_t is 𝔍_g² ≤ [𝔨₂]_t ℰ (eq:tl5-hfg-mixed), with 𝔨₂ = (1/z̲ + max(1/c, 1/κ′))/(2Ω̂²).

**What is wasted (deduced).** 𝒥_g² = Σ μ^|C| (|Ψ_C|² + |D̂Ψ_C|²) is converted to the energy in one step with 𝔨₂, the
sum of the zeroth-order weight 1/(2Ω̂²z̲) and the full first-order weight 𝔨₂′ = max(1/c, 1/κ′)/(2Ω̂²) ∝ 1/κ′. No factor
needs both:
1. **𝔜_(2,t), the transport of Ψ_B (|B| = 3, r = 2): a full gradient where a column suffices, and a sum where a maximum
   suffices.** The transport needs only D̂_(∂_γ)Ψ_B, and |D̂_(∂_γ)Ψ_B|² ≤ 𝔨_γ P₁ with 𝔨_γ ≈ 1.03 (lem:tl5-hfpi-dir (b));
   the zeroth-order part needs |Ψ_B|² ≤ 𝔨₀^j P₀. P₀ and P₁ are disjoint parts of ε₁, so the coefficient is the larger of
   𝔳₀⁴R⁻³ 𝔨₀^j (𝔲 + 8𝔲⁻¹|D̂∂_γ|²) and 𝔳₀⁴R⁻³ 2𝔲⁻¹ 𝔨_γ (or (𝔲 + 4|D̂∂_γ| + 4ℓ_γ) and 𝔲⁻¹, lem:tl5-hfpi-transport), with
   a weight 𝔲 per face that the text does not have here (𝔜_(2,t) = 𝔱₂(t)^(1/2) uses 𝔲 = 1 and the larger of the two
   coefficients 1 + 8|D̂∂_γ|² and 2|∂_γ|², both against 𝔨₂).
2. **𝔛^u_(1,t), the first part of 𝔜^l_(1,t), and 𝔛^u_(2,t): route B.** The leading terms of 𝔛^u_(1,t) (D̂Ψ_(JB)) and the
   first part of 𝔜^l_(1,t) (D̂Ψ_B) are first derivatives: 𝔨₂′ in place of 𝔨₂. In 𝔛^u_(2,t) the recovery's D-part
   𝔩_D(𝔙_Γ) goes with 𝒟_g (𝔨₂′) and its J-part and the remainders with 𝒥_g (𝔨_μ = max(𝔨₀^j, 𝔨₂′)), as in the first-order
   step's route B. 𝔨₂′/𝔨₂ = 0.25–0.92 (median 0.5) over the nodes of seed 1 D_A (computed).
3. **The second part of 𝔜^l_(1,t): the column step.** By lem:tl5-hfpi-transport with r = 3 the transport of A = D̂Ψ_B
   needs D̂_(∂_γ)D̂Ψ_B = D̂²Ψ_B(∂_γ, ·), the column, not |∂_γ|² |D̂²Ψ_B|². lem:tl5-hfpi-column and lem:tl5-hfpi-words for
   the family 𝔙₂ (the 49 words of length two, number μ^(3/2)) bound it by (𝔨_dir^(1/2) + 𝔩_D^Π √𝔨₂′ + 𝔩_J^Π √𝔨_μ)
   ℰ^(1/2) + (ϱ part) at each point, in place of |∂_γ| 𝔩(𝔙₂) [𝔨₂]^(1/2) ℰ^(1/2). The point products stay inside the
   transport integral, so the face supremum is of the product 𝔳₀⁶R⁻³ 𝔲⁻¹ (·)², not of the factors apart.
4. **𝔛^u_(2,t) cannot take the column step.** It is the (2,∞) norm of D̂²Ψ_Z: a supremum over the leaf by the leaf
   Sobolev inequality, whose derivatives are the rotations ℒ^J, with no transport along ∂_γ. Every slot of D̂²Ψ_(JZ) is
   needed, so neither 𝔨_dir nor the column enters; only route B (item 2) does. The same holds for 𝔛^u_(1,t).

**What the levers do (computed, ZS records at level four).** Over the faces, at the optimum μ, the factors fall by
(log10, minimum / median / maximum):

| | 𝔛^u_(1,t) | 𝔜^l_(1,t) | 𝔛^u_(2,t) | 𝔜_(2,t) |
|---|---|---|---|---|
| seed 1, D_A | −0.30 / −0.18 / −0.03 | −0.79 / −0.67 / −0.51 | −0.29 / −0.18 / −0.04 | −0.58 / −0.43 / −0.40 |
| seed 2, D_A | −0.27 / −0.18 / −0.02 | −0.76 / −0.64 / −0.46 | −0.29 / −0.18 / −0.04 | −0.54 / −0.43 / −0.40 |
| seed 1, D\* | −0.36 / −0.03 / −0.004 | −0.92 / −0.71 / −0.60 | −0.36 / −0.04 / −0.004 | −1.25 / −0.56 / −0.41 |
| seed 2, D\* | −0.34 / −0.02 / −0.004 | −0.90 / −0.63 / −0.55 | −0.35 / −0.03 / −0.004 | −1.05 / −0.53 / −0.41 |

The new 𝔜^l_(1,t) is the smaller one on every face; its weight 𝔲_M goes to 52–121 in D_A and 102–649 in D\* (grid 0.01–10⁵, 97 points; the old rule had 0.1–10⁵, 49).
In D_A S_M falls by 0.574 and 0.533 decade at the ZS optimum, both parts
alike (𝔛₁𝔜₁ by 0.570 and 0.530, 𝔛₂𝔜₂ by 0.594 and 0.567); in D\* by 0.869 and 0.651. Afterwards S_F is the larger part in
all four cases, by 0.180 / 0.205 / 0.728 / 0.636. In D\* the route-B factors 𝔛 fall little at the median (𝔨₂′/𝔨₂ is 0.19 / 0.87–0.91 / 0.98
there, against 0.25 / 0.44–0.45 / 0.88–0.92 in D_A) and the column carries the fall.
