# RR29 findings

Unit: RR29 (Ch 34 and Ch 35 of the reader's edition).

| file | md5 | lines read |
|---|---|---|
| chapters/42-s23-augmentation.md | 3ac97a4542307532b4415abe32871913 | 1-1049 (the file has 1048 newline-terminated lines; all read) |
| chapters/43-s24-tame.md | 89da882f77c317bd97fe1f7729d92d19 | 1-1123 (the file has 1122 newline-terminated lines; all read) |

Start: Fri Dec 18 06:41:55 UTC 2026 (date -u). End: Fri Dec 18 06:56:53 UTC 2026 (date -u).

## What was checked, and how

Both files read in full, every proof line by line. Cited statements opened and held against their use: sec:iii-i8-1,
lem:iii-i8-3-1/3-2, prop:iii-i8-4-1 (hypotheses α ∈ (2, min(a_K, 3)), steps < a_K − 2); sec:iii-i9-1, eq:iii-i9-1-1,
def:iii-i9-gap, def:iii-i9-2-1, lem:iii-i9-2-2 (κ_ν = Re λ + 4 for v1, (e) the m_ν weights), lem:iii-i9-2-4/5/6,
eq:iii-i9-2-5; sec:iii-i10-1, def:iii-i10-1-1 (Λ), lem:iii-i10-1-2, def:iii-i10-1-3 ((G), admissibility, ε′_0),
lem:iii-i10-2-1; sec:iii-i11-1 (constants and exclusion set), lem:iii-i11-2-1; sec:iii-i12-1, lem:iii-i12-2-2 (Taylor
form), thm:iii-i12-3-1; sec:iii-i13-1, def:iii-i13-1-1/1-2, lem:iii-i13-1-3; the table of roots def:iii-g2-table-1-1
(k_μ ≥ 2 + μ in every row); eq:iii-g4-4-2, prop:iii-g4-4-4, prop:iii-g4-5-1; prop:iii-f1-2-3 (no root with real part in
(0, 1]); prop:iii-h-3-2; lem:ii-g-4-1 (Moser product, d > D/2).

By computation (python3 3.13.18 with sympy 1.14.0; checks/rr29_checks.py, 132,019 assertions, all pass):

- Part A, exact rationals: 4000 random admissible tuples (δ_♯ ∈ (0, ¼), λ_♯ = 3/2 + δ_♯, ε_+ < min(δ_♯, ε_ind),
  ε_K < ε_+, α ∈ (4, 4 + ε_K], δ_+ < ε_+ − ε_K, η_E ≥ δ_+, η_2 ∈ (ε_+ − δ_+, ε_+), small ε) against every inequality
  the unit states between constants: 3 + η_2 + η_E > 3 + ε_+; 2 + ε_K ≥ α − 2; rotation-row K⁺-weight
  Re λ + 1 − ε > α − 2 and κ_ν − ε > α; β′_+ + 2 + λ_♯ − ε > w_+; 4 + λ_♯ − ε > w_+; 2λ_♯ + 2 > w_+;
  2λ_♯ > 3 + ε_+; 2α − 4 > α; 5 + η_2 + η_E > w_+; α + 3 > w_+ > α + 1; the (A_J) range inside (0, 3); Step 4′ with
  δ′ = ½ min(ε_K, α − 4); η_2 := ε_+ − 3ε admissible, τ_3 = 1 + ε_+ − 5ε, τ_3 > 1 + ℓ_3, 2 + ε_+ − 5ε > α − 2,
  α − 2 − ε > 2, ℓ_3 > 0; the hypotheses q ∈ (2, 3), q′ ∈ (q, 5] of lem:iii-i11-2-1 with q − 2, q′ − 2 ∈ (0, 1);
  |θ − ½| = α − 4 for β = α, α − 1, α − 2 (43:765-766); the level-3 weight ℓ_3 + 1 − ε_+ ∈ (1 − ε_+, 1); slopes of τ_i.
- Part B, symbolic: L(f(t)u) = f Lu + f′L_1u + f″L_2u for a general second-order operator in three variables with
  L_1 = [L, t], L_2 = ½[[L, t], t]; from it the formula of 42:251 and the b_rem formula of 42:254; the Taylor form
  a(t − τ) + τa′(t − τ) = a(t) − τ²∫_0^1 s a″(t − sτ) ds; sup_(0<R<1) R^ε|log R|^k = (k/(eε))^k (critical point, value,
  numerical sup); the two integrals of lem:iii-j3-4-2; c_s1 = λ₀(λ₀ − 1) and c_v1 = −λ₀ of lem:iii-j-2-2; and that the
  switch min(τ(ε), 2 − δ) is constant for small ε when τ(0) > 2 − δ (finding n2).

checks/make_patches.py writes patches.json and asserts that each old string occurs exactly once and every new line has
at most 120 characters.

## Counts

M: 0. m: 0. n: 2.

## Findings

### RR29-n1 (n) — 42-s23-augmentation.md:345

Quoted: "and those of S_rem, b_rem, of ι⁺-order (α + 3)−."

What is wrong: the sentence parallels the clause before it, which gives the ι⁺-order of the conormal parts of
∂_b h_(b,rem)(q) and then the weight of their image under L ("of ι⁺-order (3 + η_2 + η_E)− … which L maps to the weight
(5 + η_2 + η_E)−"). Read the same way, it gives the S_rem, b_rem parts the ι⁺-order (α + 3)−. Their order is (α + 1)−:
h^(≤1)_(b,s1)(S_rem) and ġ_b(b_rem) have ι⁺-order (α + 1)− (proof of lem:iii-i14-2-2 (a), 42:240-241; also 42:680 and
42:1002), and a b-derivative does not change it (h_(b,s1) ∈ 𝒜³ smoothly in b). (α + 3)− is the weight of the image
under L.

Evidence: 42:240-241 "h^(≤1)_(b₀,s1)(S_rem) has … ι⁺-order (α + 1)− … ġ(b_rem) has … ι⁺-order (α + 1)−"; 42:680
"S_rem, b_rem give (α + 1)−), which L_(0,p⃗_(≤0)) maps to the weight (5 + …". The order matters here: α + 1 ≤ 5 + ε_K
< w_+, so the parts themselves are below w_+ and only their image under L, of weight (α + 3)− > w_+, meets the bound
(checked in Part A). The conclusion of lem:iii-i14-2-4 (c) stands.

Repair (patches.json): "of ι⁺-order (α + 1)− (the proof of [[lem:iii-i14-2-2]] (a)), which L maps to the weight
(α + 3)− > w_+."

### RR29-n2 (n) — 42-s23-augmentation.md:369

Quoted: "each is affine in ε with nonzero slope, so it crosses each of the finitely many thresholds at most once."

What is wrong: the list just before it includes "the switch α_τ = min(τ, 2 − δ) (δ fixed independent of ε)". That is
not affine in ε with nonzero slope: where τ(0) > 2 − δ it is constant near ε = 0, and where τ(0) = 2 − δ it is only
piecewise affine. The conclusion survives. τ_i(ε) = 1 + η_2 + iε_ind − (2 + i)ε has slope −(2 + i) ≠ 0, so the switch is
monotone in ε. A monotone function crosses each of finitely many thresholds at most once, and a constant switch crosses
none. So ε̄ exists as claimed, and lem:iii-i14-2-5 (independence of the decomposition from ε) stands.

Evidence: checks/rr29_checks.py B7 (the switch is constant for small ε when τ(0) > 2 − δ) and the slope check in Part A.

Repair (patches.json): "each is affine in ε with nonzero slope, except the switch, the minimum of such a function and a
constant; so each is monotone in ε and crosses each of the finitely many thresholds at most once."

## Hardest steps checked and found right

- lem:iii-i14-2-4 (c): the K⁺-order of the b-derivative of the augmentation. First-kind products reach (α − 2)− + 2 = α−.
  Second-kind products reach (2α − 4)− > α. A v1 coefficient at an exponent z ∈ ℳ would give only (α − 2 + Re z)− < α,
  which is why those are carried by the rotation rows. The Re z = 2 square gives K⁺-order 4.
- lem:iii-i14-2-2 (b): L_b h^(≤1)_(b,s1)(S) = S″(L_2h + L_1h̆) + S‴L_2h̆, exact for a second-order operator given
  L_b h = 0 and L_b h̆ = −L_1h (sympy).
- thm:iii-i14-3-1, Steps 2–4′:
  - The rows R_q u ∈ 𝒴^0_2(β) for β < β_k + α − 4, and min(β_k − 2, λ_♯ − 1) + a_K > β_(k+1).
  - Rotation rows are never new rows, since Re λ + 1 ≥ 5/2 + δ_♯ > α − 2. The base-point identity is
    u = u_F − Σ m_ν(W_ν).
  - The coefficients are unique modulo O(t_*^(−3−δ′)): the derivative is triangular in the log power with diagonal
    −λ ≠ 0 at rate Re λ + 1 ≤ 3. Every other contribution clears 3 + δ′.
  - C^rot has derivative −id.
- Step 1 against prop:iii-i8-4-1, with a_K = a′_K < α − 2. rem:iii-i14-3-2 (2) holds with a_K = α − ε.
- lem:iii-j1-1-1: under (G⁺) the level-2 solve does not depend on η_2 ∈ (η^0_2, ε_+).
  - The L²-b-weight μ_2 − 2 stays in (0, 1), where prop:iii-f1-2-3 (a) has no root.
  - Its right-hand side's exponents exceed 2 + ε_+.
  - η_2 := ε_+ − 3ε gives τ_3 = 1 + ε_+ − 5ε. Every use of τ_3 is as a lower bound and holds.
  - τ_i(ε) = 1 + ε_+ + iε_ind − (5 + i)ε.
- lem:iii-j-1-2: K_ι(λ) ≤ 2l_* + 1 and j ≤ 2l_* < k̄(λ). lem:iii-j-2-1: the quadratic exponents are ≥ 2λ_♯ > 3 + ε_+.
- lem:iii-j-2-2: c_s1 = λ₀(λ₀ − 1) and c_v1 = −λ₀ agree with lem:iii-i10-2-1 (c). The K⁺-order is ≥ Re λ₀ + 3 by
  k_μ ≥ 2 + μ, checked over every row of the table of roots.
- (A_J): ℓ_K(λ₀) ∈ (α − 3 − ε_+, α − λ_♯] ⊂ (0, 3). The density claim holds because finitely many values are excluded.
- Tame calculus (43, sec:iii-j2-1–2):
  - (k + 1)δ ≤ 1 gives ⌈kδ⌉ ≤ 1, so the loss is at most ℓ + 1.
  - ‖h_(b,rem)(q)‖_m ≤ C‖q‖_(m+3). The stated k_μ ≤ 3 is a safe overestimate: the maximum on ℛ′ is 2.
  - lem:ii-g-4-1 applies with d = 3 > 5/2.
- cor:iii-j3-3-2 (graft at the exact K⁺-weight):
  - Choice of circle and J = [ℓ_K − 3δ, ℓ_K + δ] with 4δ ≤ 1.
  - −μ + k_μ + 1 ≥ 3 and Re λ + 3 − α ≥ 3 − ℓ_K − δ > 0.
  - rem:iii-j3-3-1's sharp constant (k/(eε))^k.
- prop:iii-j3-4-3:
  - At levels 0–1, a root at real part 2 + ε_+ or 1 + ε_+ is excluded by 1 + 𝒵 ⊂ Λ and (Ex1).
  - eq:iii-g4-4-2 at ℓ_zf = α − 2 and α − 3 matches (Ex4).
  - The level-3 weight lies in (1 − ε_+, 1).
- lem:iii-j3-4-2, lem:iii-j3-4-4 and lem:iii-j3-4-7:
  - The integrals.
  - The θ-weighted Taylor form, with 4 max(r, 1) ≤ t/2.
  - The change of variables s = t/r and the scaling r^(−1−j).
- 43:765-766: |θ − ½| = α − 4 ≥ ε_K − ε′_0 > 0. It rests on admissibility's α > 4 + ε_K − ε′_0 (def:iii-i10-1-3).
