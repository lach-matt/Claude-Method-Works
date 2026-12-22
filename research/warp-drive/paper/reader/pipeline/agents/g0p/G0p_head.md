# G0p: the thirteenth sharpening (P-GRD13, the transport weights and the ϱ count) at the max-min points

Report only. I edited no repository file and committed nothing. Every run was launched from `scratchpad/g0p/` and ran
under `nice -n 19`, at most two at a time. I read nothing under method/, drive/, extracted/ or recovered/.

**What I evaluated.** P-GRD13 (sec:tl5-hfe) at levels 4 and 6, from the draft at 3b2784e4 (P-GRD13.md md5 f1467bc9).

**Replacements implemented** (lem:tl5-hfe-face, lem:tl5-hfe-rho, def:tl5-hfe-constants, thm:tl5-hfe):
- **𝔲₁, the first-order steps.**
  - C₁^(U,l), C₁^(D,l) and C₁^(J,l) take (𝔲₁ + 18𝔲₁⁻¹|D̂∂_γ|²) and 2𝔲₁⁻¹|∂_γ|², for every family 𝔚.
  - 𝔲₁ is one continuous function per (μ, 𝔵^z) row: the pointwise optimum (Y/X)^½ of C₁^(U,l)(Γ)'s bracket, as the
    Comparison proposes, floored at 1. The same 𝔲₁ serves C₁^(D,l), C₁^(J,l), every family (n = 1, 7, 49, 343) and
    C_(1,ϱ)^l.
  - C_(1,ϱ)^l is taken at its 𝔲₁ = 1 value. Since 𝔲₁ ≥ 1 that is an upper bound, and conservative.
  - A check scales 𝔲₁ by 2 and by ½ (§G0p.2).
- **𝔲₀, C_S^l.** 𝔲₀ = (Y/X)^½ pointwise, with X = 1/(2Ω̂²z̲) and Y = 8|D̂∂_γ|²X + 2𝔨₁, giving the bracket 2(XY)^½.
  C_(0,0) is unchanged, as the text has it.
- **𝔲_M, the Y₁ step of S_M.**
  - 𝔲_M is a constant on each face Σ₁(t, v\*), a function of τ₁: the best of 49 values from 0.1 to 10⁵ (1 among them)
    for μ𝔱_(3,0)(t; 𝔲) + 𝔱_(3,1)(t; 𝔲)[𝔩(𝔙₂)]_t².
  - The two suprema are formed from face4opt's per-point 𝔳₀⁶R⁻³.
  - 𝔜′^l₁ uses the same 𝔲_M.
- **The face weights α : β : ρ are re-optimised** for each constant's new face function.
  - C₁: per μ, one search with the new C₁^(U,l)(Γ) as its objective, besides G0o's two. Per face the best is taken,
    U on its own, D and J together.
  - C_S: one search with the new face function, besides the old weights applied to it, per face the better.
  - face4opt's weights (for 𝔵_r, 𝔱_r) are kept. Any choice is admissible.
- **𝔠^ϱ in ε's coefficient of ϱ.**
  - 𝔠^ϱ_n(ν′) = Σ⁴_n λ^♮_(k₁)λ^♮_(k₃) − 1 + 𝔰_♭(Σ⁶_n b^♮_g(k₁)λ^♮_(k₃)λ^♮_(k₅) − 𝔤₀) is computed pointwise. At Λ = 0 it
    reproduces the writer's table (𝔠^ϱ_n + 1 = 1, 2.0006, 4.0029, 8.0132, 16.070 at 𝔰_♭ = 10⁻⁴).
  - It replaces 𝔠^♮ in 𝔤^l_(ϱ,q) (argument ν) and 𝔤^l_(ϱ,t) (argument μ), with min of the two at level 4 and 𝔤^l_(ϱ,t)
    at level 6 (option (b)).
  - The parts with 𝒥_g (𝔎^D) keep their counts.

**Check** (computed): with P-GRD13 switched off (`G0P_L=0`) the code reproduces G0o, 10^−23.48 at level 4 and 10^−34.79
at level 6 (seed 1 D_A, μ = 10⁻⁵).

**Labels:**
- **computed**: floating point, mine; scripts under `scratchpad/g0p/` (§G0p.5);
- **deduced**: an argument or bookkeeping given here;
- **record**: G0o or P-GRD13, cited.
