## 2. The speed-up and its proof

The frozen route (cpfmod 58dc59e4, `cpfp.point_words`) computes the compact operators (P, a, B, c, G) of every complex
word of length k ≤ m + 1 over the five letters T, Z₊₊, Z₊₋, Z₋₊, Z₋₋: 781 words at m = 3 (the empty word and 5 + 25 + 125 + 625). For each word it runs the Lie
recursion (`letters.Words.get`), the derivative loops (`cpfp.dense012`), the covariant derivatives (`cov2`), the frame
change (`tocov`) and the ε-algebra (`cpfp.algebra`, 16 convolutions over the 2^k splits of each word). `cpf.family_bounds`
then reads the values of every word and forms the Gram and vertex bounds.

The new route (`code/cpfq.py`) changes three things and nothing else. The engine (tmk, bjet, che, letters, cells) and
`cpf.family_bounds` are called unchanged, and no file of the frozen code is edited.

### 2.1 (R) One word per orbit of the two reflections

**Claim R.** Let w be a complex word, can(w) = che.canon(w), and (f₁, f₂) the signs of the innermost letter of w that is
not T (che.canon's own rule; (1, 1) if there is none). Put d = (1, 1, 1, f₁, f₂) on the five indices of the stored frame
F̃ = (E₀, E₁, f₁, f₂, f₃). Then, for every tensor X of the ε-algebra (h, D̂h, D̂²h, Q, L, C, DQ, DL, DC, CC, ℛ^up, Ric,
ℛ_low, Γ, KQ, c, G₁, T₂, G₂, P, a, B, G) and every component,

  X[w]_(A B …) = d_A d_B ⋯ X[can(w)]_(A B …)   at every point of phase (0, 0),

exactly, in exact arithmetic.

**Proof.**
1. *Two isometries.* σ₁: φ₁ ↦ −φ₁ (in chart A, z ↦ z̄) and σ₂: φ₂ ↦ −φ₂. Every metric of che's form depends on φ₁ and φ₂
   only through dz dz̄, x = 2zz̄ − 1 and dφ₂², all three invariant, so σ₁*g = σ₂*g = g. Both fix every point of phase
   (0, 0). This holds for the provisional and the production ĝ alike: it is a property of the form, not of the numbers.
2. *The letters.* By `che.Chart.field_Z`, Z₍₊,s₂₎ has Z^z̄ = −2r₂, Z^f = s₂z/r₂, and Z₍₋,s₂₎ has Z^z = −2r₂, Z^f = s₂z̄/r₂,
   with e_f = i∂_(φ₂) and r₂ a function of invariant coordinates. σ₁ exchanges ∂_z and ∂_z̄ and z and z̄, so
   σ₁* Z₍s₁ s₂₎ = Z₍−s₁ s₂₎. σ₂ reverses e_f and nothing else, so σ₂* Z₍s₁ s₂₎ = Z₍s₁ −s₂₎. T is invariant.
3. *The words.* For an isometry σ, σ*(L_Y S) = L_(σ*Y)(σ*S) and σ*g = g. By induction on the length,
   σ*π^w = π^(σw), where σw applies σ to every letter. Every tensor of the ε-algebra of w is a natural expression in g,
   its connection and curvature and the π of the sub-words of w, with the sub-word structure carried letter by letter. So
   σ*X[w] = X[σw].
4. *At a fixed point.* At p = σ(p), (σ*X)(p) = dσ_p·X(p), with dσ_p acting on every slot. The frame of `cpl.frame` is
   E₀, E₁ (from T and the metric, invariant), f₁ = X₁/|X₁| with X₁ = ∂_z + ∂_z̄ (invariant), f₂ = X₂/|X₂| with
   X₂ = i(∂_z − ∂_z̄) (reversed by σ₁) and f₃ = X₃/|X₃| with X₃ = ∂_(φ₂) (reversed by σ₂), the norms taken with the
   invariant g. So in F̃, dσ₁ = diag(1, 1, 1, −1, 1) and dσ₂ = diag(1, 1, 1, 1, −1). For a diagonal ±1 map the
   contravariant and covariant transformation rules coincide.
5. che.canon(w) = σ₁^a σ₂^b w with (−1)^a = f₁ and (−1)^b = f₂: it multiplies every letter's signs by those of the
   innermost non-T letter, which makes that letter Z₊₊. Combining 3 and 4 gives X[can(w)] = d·X[w] componentwise, and
   d² = 1 gives the claim. ∎

The order of the letters in chart B is handled the same way by the engine. The sign pattern (the reflection of the
first sign of every letter reverses index 3, that of the second reverses index 4) was checked on both charts, for every
component of h, D̂h and D̂²h of all 31 words with k ≤ 2. The rule moved to index 2 disagrees by 0.49 (chart A) and 1.06
(chart B) (§3.1).

**How the route uses it.**
- Every quantity is computed and stored only at the canonical words: 2, 7, 32 and 157 of length 1 to 4, that is
  198 nonempty words of 780 at m = 3, plus the empty word.
- A word that is not canonical is read through `sgather`: the canonical word's Taylor model with every coefficient
  multiplied by the exact sign d_A d_B ⋯ and the radius unchanged.
- The Lie recursion stays on canonical words: dropping the outermost letter keeps the innermost non-T letter, so the
  parent of a canonical word is canonical (asserted when the plan is built).
- Each convolution (`conv_q`, `conv_seq_q`) evaluates cpfp.conv's formula for a canonical output word, reading its two
  sub-words through `sgather` whether or not they are canonical.
- The weights of QY = 2c·W_k + G·W_G contract the frame indices against weights that do not carry the sign. So QY
  is formed after the values have been filled to all 781 words, in chunks of 128 words, exactly as cpfp does.

**Validity (P-R).** A Taylor model (P, r) encloses f on the cell when |f(y) − P(y)| ≤ r at every point y of the cell.
Reversing the sign of every coefficient of P is exact in binary64, and the radius is unchanged, so (±P, r) encloses ±f.
By Claim R, `sgather` therefore returns an enclosure of X[w] at every point of the cell (every point of the cell has
phase 0). Every later operation is the frozen operation, applied to enclosures of the same functions:
- each convolution term, `smask`, the weights, `cpf.recovery` and `cpf.family_bounds` are TMK and Ball operations;
- TMK and Ball arithmetic encloses its result for any enclosing inputs (tmk.py's error model E1 to E4, unchanged).

So every output encloses the same quantity as before. No radius is dropped: radii are carried through `sgather`
unchanged, and every other radius is the engine's own. ∎

### 2.2 (L) Lanes along the cell axis

`cpfp.dense012` takes one rank-2 tensor at a time. For each component F_I with tag q it writes the value (times ρ^|q|),
the five first derivatives and the 25 second derivatives through `che.Chart.der(F, q, r, k₂)`. That function reads
nothing of the chart but `xp1` = 1 + x, and every operation in it is a BJet or TMK operation acting entrywise along the
last (cell) axis.

`cpfq.dense012_lanes` groups the components of all canonical words by (q, k₂) and concatenates their order-2 jets along
the cell axis (L lanes of nc cells). It calls `Chart.der` once per group on a stand-in object whose `xp1` is the chart's,
tiled L times, multiplies by ρ^|q| tiled the same way, and scatters the lanes back.

**Validity (P-L).** Each lane is the same function as before, and each operation is the same entrywise operation.
Two things can differ:
- BJet skips a coefficient pair only when a factor is identically zero on every lane. A pair that is zero on some lanes
  is now multiplied out, and gives exact zeros there.
- The term counts in the rounding bounds can grow.

Adding exact zeros to a floating sum leaves it exact, and a larger term count gives a larger γ_n, so both are covered by
tmk.py's E1 and E4. The output is an enclosure of the same quantities. Measured (§3.1): equal to the frozen per-tensor
result to 2.1 × 10⁻²¹ relative, radii equal to 2.2 × 10⁻¹⁶ relative. ∎

### 2.3 (B) The contractions batched over words

`cov2_w` and `tocov_w` are `Background0.cov2` and `cpfp.tocov` with the word as a free index of the same TK.einsum
calls, in chunks of 64 words. `point_vals_q` forms QY over chunks of 128 words. By E1 the bound holds for any summation
order, so the results are enclosures of the same quantities. ∎

### 2.4 What is not changed

The following run exactly as in cpfmod 58dc59e4:
- the jets (`cpl.jets_rho`, ĝ through prodbg in production);
- the frame and the recovery R90;
- the Gram and vertex bounds (`cpf.family_bounds` over `cpf.word_plan(m)`);
- the order N = max(5, m + 3) and K = 3;
- the batching of cells: every operation acts entrywise along the cell axis, as in cpfmod, so a batch changes what is
  computed together and not what is enclosed. cpfmod2 caps the batch at 1 for m ≥ 1 because `cpf.family_bounds` costs
  more per cell in a batch (§5), which is a cost choice.

The upper ends are therefore the frozen ones up to rounding-level differences in the radii (§3.2).
