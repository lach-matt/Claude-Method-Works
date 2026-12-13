**Implemented, as two switches** (`patchT.py`; both on by default):
- **Switch 1, the face points (lem:tl5-hfr-face), both levels** (`G0T_FACE`). At every point q of the grid, K_rec^r(q) is
  the closed form of lem:tl5-hfr-rec (a), formed with |T(q)|, λ_M(q) and 𝔥 = HMAX (the code's bound of 𝔰₁^v in every row,
  as for 𝔨_♯; K_rec^r is nondecreasing in 𝔥). It takes the place of 𝔨_♯K_rec(q):
  - in k₁^D, so in 𝔩_D = k₁^D(1 + (43n)^½𝔵^z/(1 − 𝔵^z));
  - in the 𝔨_♯K_rec part of k₁^p, so in 𝔩_J's μ^½k₁^D𝔷′ and in its k₁^p − k₁^D (the M_g bounds enter the code only there).
  This forms every first-order constant C₁^r(𝔚) of the code: the one-word C₁, C₁(Γ), C₁(ΓB), the 𝔚_b of 𝔐_p, and the
  ω-scaled family constants of rounds 16 and 17. It reaches every site of the C₁ (the entry C₁, 𝔐_p, 𝔎, 𝔎^D, S_F, …).
- **Switch 2, the split at p (lem:tl5-hfr-rec (b), lem:tl5-hfr-fam, lem:tl5-hfr-low, eq:tl5-hfr-krec), both levels**
  (`G0T_SPLIT`). For υ on a grid, at each point p, with 𝔥 = HMAX:
  - 𝔨_T(υ)² = 𝔨_♯² − 3(1 − υ)𝔨_tr², 𝔨_R(υ)² = 𝔨_♯² + (υ⁻¹ − 1)𝔨_tr², 𝔨_tr² = (1 + 𝔥/√2)/(1 − 𝔥)²;
  - kind 1 takes K_♯^υ = max(𝔨_T|T|⁻¹, 𝔨_Rλ_M^(−½));
  - kinds 2 and 3 take 𝔨_Γ^υ = (𝔨_T²|T|⁻² + 6𝔨_R²λ_M⁻¹)^½: C₁^υ(ΓB) = K_♯^υ · C₁^r(ΓB) with s₂ = s₃ = ω^υ :=
    𝔨_Γ^υ/(√7K_♯^υ) on the nonlinear parts and the 𝔄 terms (G0s's construction with ω^υ for ω), ω^υ rounded up to the ω
    grid;
  - 𝔷₁^υ = 3(𝔨_T²|T|⁻²|D̂T|² + 6𝔨_R²λ_M⁻¹|D̂K|²)^½ and 𝔷₂^υ = 2𝔨_Γ^υ|D̂²Z| (the code's bounds of |D̂Z|, |D̂²Z|).
  - **Level 4:** 𝔨_rec^r = C₁^υ + 𝔷₁^υμ^½C₁^r + 𝔷₂^υμC_S^h + (1 − 𝔰₁^v)⁻¹μ𝔯_♯C_S^h. 𝔨_rec^(ϱ,r) = (𝔨_Γ^υ +
    𝔷₁^υμ^½)C_(1,ϱ)^l and 𝔨_rec^(0,r) = (𝔨_Γ^υ + 𝔷₁^υμ^½)C_(1,0)^p + 𝔷₂^υμC_(0,0)^h + (1 − 𝔰₁^v)⁻¹μ𝔯_♯C_(0,0)^h are
    formed with the same υ(p), and enter C_P^v, C_(P,ϱ)^v, C_(P,0)^v, 𝔎, 𝔎^D, S_F, 𝔯 and 𝔰_\* as the k ones did.
  - **Level 6:** 𝔨_rec^r(B) = C₁^υ(ΓB) + 𝔷₁^υμ^½C₁^r({B}) + 𝔷₂^υμC_S^f + (1 − 𝔰₁^v)⁻¹μ𝔯_♯C_S^f (C_S^h at B = ∅), and
    𝔐_r^(m) = max_B 𝔨_rec^r(B) + (1 − 𝔰₁^v)⁻¹α_𝔄^(m,μ)𝔐_p^(m), with 𝔐_p^(m) formed with the C₁^r(𝔚_b). 𝔐_r^(1) enters
    C_P^v (so 𝔎, 𝔎^D, S_F and the closing), 𝔐_r^(2) the term of 𝔰_\* with A. The parts with ϱ and η₀ are kept, as the
    theorem keeps them.

**Where υ is chosen** (def:tl5-hfr-constants: υ is any continuous function on D̄, with values in (0, ∞) at N = 4 and in
[1/7, 7] at N ≥ 6). υ may depend on the point, so I chose it **point by point**, on a log grid that holds 1 and both ends:
- level 6: [1/7, 7] in 49 values, steps of 7^(1/24) (factor 1.084);
- level 4: [7⁻³, 7³] = [0.0029, 343] in 145 values, the same steps.

One υ(p) serves the three kinds, the 𝔷 terms and, at level 6, both m (𝔐_r^(1) and 𝔐_r^(2) depend on υ only through
max_B 𝔨_rec^r(B), so one minimiser serves both). The rule:
- **level 6:** υ(p) minimises max_B 𝔨_rec^r(B) at p. This is optimal, since nothing else at p moves with υ.
- **level 4, `min` (the main run):** υ(p) minimises 𝔨_rec^r at p. 𝔨_rec^(ϱ,r) and 𝔨_rec^(0,r) then follow from that υ, and
  may rise (the writer's open item), which the rule then pays for.
- **level 4, `cap` (a variant):** the same minimum over only those υ with 𝔨_Γ^υ ≤ 𝔨_♯𝔨_Γ at p, so that 𝔨_rec^(ϱ,r) and
  𝔨_rec^(0,r) cannot rise. The better of the two per case is the level-4 figure.

A pointwise choice on the grid points stands for a continuous υ that takes those values there. All the code's constants
are suprema over the grid points, as with G0r's u₀(p) and G0s's ω(p).

**Interpretation choices** (state them with the figures):
- **The weights are kept.** 𝔲₁ (the code's (Y/X)^½ of the bracket of C₁^(U)(Γ)) and the three face-weight searches keep
  the brackets with 𝔨_♯K_rec, as the Remark says (weights unchanged). So switch 1 lowers every integrand pointwise at
  fixed weights, and every C₁^r(𝔚) ≤ C₁^l(𝔚) holds exactly (checked: §G0t.1). 𝔲₁ is a free positive function of the
  theorems, so re-forming it from the brackets with index r is admissible too. I ran it as a variant (`u1r`, §G0t.1); it
  is not counted in the headline.
- **Kinds 2 and 3 share ω^υ** (G0s's convention: 𝔞_𝔄^υ is the code's stacked-rows bound with the rows weighted by
  𝔨_T|T(p)|⁻¹ and 𝔨_Rλ_M(p)^(−½), so 𝔞_𝔄^υ/K_♯^υ = ω^υ times its count-7 form).
- **The ω grid** is G0s's (0.378 to 0.8, 18 values) with 0.85, 0.9 and 0.95 added, since ω^υ reaches 0.79–0.97 at small
  υ; ω^υ > 0.95 takes the count-7 constant itself (ω = 1). ω^υ ≤ 1 at every point (checked). The checks and switch 1
  alone run on G0s's grid.
- **𝔥 = HMAX** (2.0 × 10⁻⁴ in D_A, 4.5 × 10⁻⁵ in D\*, ≥ 𝔰₁^v in every row) in K_rec^r, 𝔨_T, 𝔨_R and 𝔨_tr, as the code does for 𝔨_♯. These are
  nondecreasing in 𝔥, so this is conservative.
- Not taken, as the text leaves them: the products (𝔨_A, λ_t, M_g through K1M), 𝔩(𝔙_Γ) and 𝔩(𝔙₂) in S_M at level 4,
  and the parts with ϱ and η₀ at level 6.

**Unchanged.** Everything else is G0s's: lever 3a and route (𝔯) of P-GRD15, η₀ at its largest admissible value, 𝔶 at
s = 1, Y_f through the closing margin, 𝔤₁ at the largest 𝔰_♭, the main grid, the ω-scaled kinds of rounds 16 and 17.

**Labels:**
- **computed**: floating point, mine; scripts under `scratchpad/g0t/` (§G0t.7);
- **deduced**: an argument or bookkeeping given here;
- **record**: G0s, P-GRD18 or its report or review, cited.
