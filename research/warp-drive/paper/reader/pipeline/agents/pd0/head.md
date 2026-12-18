# P-D0: the coefficient c_b, the free choices, and the offset 𝔡₀

Proof file for the coordinator. Nothing in chapters/, crosswalk/ or elsewhere in the repository was edited; this is
the only file written there, and nothing was committed. Every old text in section 6 is copied from the chapters at
HEAD 99e16794 (P-TR merged; equal to the working tree for these files): chapter 71 md5
bb53f3e845095a3cd821bf51f8c12414; chapter 34 (read, not changed) md5 86555dcd5b63c36b3c3266b8c7e14a3d. Each old text
occurs once, as whole lines, and no two overlap. All sixteen texts were applied together to a scratch copy of the
reader directory: lint --chapters 0 hits, assemble --check 0 problems, and, in the scratch copy only, assemble
followed by lint --paper 0 hits (section 8).

Revised after the review R-P-D0 (no Major), which read this file at ace76b95:

- m1: new texts T14 and T15 qualify the title of thm:is-d0 and add one sentence to its (c) pointing to
  thm:is-flat-serves.
- m2: lem:iii-i7-4-1 added to the list of lem:is-flat-uses (T3) and to the audit of section 3.2.
- m3: new text T16 makes thm:tr-transfer (iii) take the index sets as constructed, so it stays true once T6 lands.
- n1, n2 and n3 in T3 (cor:is-flat proof, rem:is-cb-open); n4 in T5; n5 in section 7; n6 in section 5.
- m4: the list of sites in section 4 is replaced by a pointer to the chain's evaluation step, which handles them.
- The line numbers of section 6 are those of HEAD (the edafc288 numbers + 13 for T1–T13).

## 0. Outcome

- **The question asked (c_b at a rotating b): (d).** The paper cannot decide whether c_b vanishes. What is proved
  (new prop:is-cb-normal): by O(4)-equivariance, reflections included, c_b on ker ad_A is one real function
  𝔠(m, a₁, a₂) = ½c_((m,a₁J₁₂+a₂J₃₄))(J₁₂), odd in a₁ and even in a₂, with X_((m,A)) = 𝔠(m, a₁, a₂)J₁₂ +
  𝔠(m, a₂, a₁)J₃₄ in the normal form; so "c_b = 0 near b₀" is the single identity 𝔠 ≡ 0 (the two functions φ± of the
  earlier analysis are one function, by the reflections, which that analysis did not use). 𝔠 depends on γ_(Υ,H) and on
  the free radial functions ζ_∞ and χ of c_Υ and c_(Υ,H) (section 1), through the global inverse of (□^Υ_b)^(0). At the
  computational point that inverse is not even known to exist: its invertibility is part of (AP3), which
  rem:ec-point-outside lists as undecided. No finite computation of values can show 𝔠 ≡ 0; one certified non-zero
  value would show c_b ≢ 0 for the data at which it is taken (section 2.3 says which computation and its size). So
  neither (a) nor (b) can be established by the paper's means, and (c) cannot be established for every admissible
  choice either; (b) would need one function of three variables to vanish identically by the choice of one number and
  two functions of one variable.
- **The goal behind the question (drop 𝔡₀): dropped in full, by another route, whatever c_b is.** thm:is-d0 (c) is an
  "if and only if" only for the memberships in the form ω̇_b(0, Ȧ) ∈ 𝒜^((2,0)∪(2+ℰ_ind)), that is with the terms of
  ω̇_b(0, ·) recorded relative to its own leading order 2. The terms of ω̇_b(0, ·) at 2 + 𝔡₀ + ℕ₀ may instead be recorded
  relative to the order 1, where they are the offsets 1 + 𝔡₀ + ℕ₀ that ω̇_b(1, 0) contributes anyway (with the same
  logarithmic orders). Every use in the paper of the memberships of ω̇_b(0, ·) and ġ^Υ_b(0, ·) allows this: they are
  used only combined with the mass state (𝒢 = (2, 0) ∪ (2 + ℰ_ind), ω̇(ḃ) ∈ 𝒜^((1,0)∪(1+ℰ_ind))), through the column
  index set ℰ_col, and through their weights and leading terms (section 3, an audit of every citation). The rotation
  state never enters a formal solution, a tower or a row, where an offset becomes an increment of Λ. So the index set
  ℰ′_ind of the proof of thm:is-d0 (c) (here ℰ^φ_ind) serves unconditionally (new thm:is-flat-serves), and
  cor:is-flat holds without its hypothesis c_b = 0.
- **What it gives at h = 10⁻⁶, nothing else moved.** (G) holds exactly for ε_K < μ♭_Z, 3.548125563·10⁻¹⁰ < μ♭_Z
  < 3.548125564·10⁻¹⁰, which exceeds ε_Υ, so (G) costs nothing beyond ε_K < ε_Υ; and N_Λ ≤ 3,683,190,611 (against
  909,507,124,095,312). The chain as merged (prop:uc-dependence) asks ε_K < ε_+ < 10⁻¹³ and 4k̄_max + 24 > I_base +
  22,119. At the inputs below it gives **d_NM < 9.12529·10⁴³** (now 7.57245·10⁵⁵: a factor 8.3·10¹¹), N_NM <
  1.91631·10⁴⁵, K ≤ 22D_NM + 345 < 2.00757·10⁴⁵ (section 4). The second hypothesis is what forces N̄_Λ up to
  77,112,616,084; if the chain could drop it, N̄_Λ = 3,683,190,611 would give d_NM ≈ 2.08·10⁴¹, and if it could also
  allow ε_+ up to just below ε_Υ, about 1.5·10³⁸ (estimates from the same formulas, not drafted).
- **For S-HPT.** 𝔡₀ is dropped, so by that report's own sequence h should not be moved: at h = 10⁻⁶ the lattice in
  𝔡₁ alone has least excess μ♭_Z > ε_Υ.

**Inputs for the chain (exact).** ε_K = 9.99·10⁻¹⁴ = 999/10¹⁶, ε_+ = 9.995·10⁻¹⁴ = 9995/10¹⁷, N̄_Λ = 77,112,616,084
(the proved count is N_Λ ≤ 3,683,190,611; the larger integer is needed only for the inequality of prop:uc-dependence),
k̄_0 = 3, J_* = 15,000,015, l_* = 50, J′ = 765,000,816, ε_Υ = 1.4619·10⁻¹⁰ unchanged. Then Δβ_0 = 0.999²ε_K =
9.97002999·10⁻¹⁴ exactly, Δτ_0 = 1.4604381·10⁻¹⁰, ε′_0 = 2.5·10⁻¹⁷ < 0.001ε_K, η_0 = 𝔡₁.

## 1. The free choices of the paper, and which of them c_b depends on

- e_Υ, γ_Υ (z = 4e_Υγ_Υ², hence 𝔡₀, 𝔡₁): where it is made: def:iii-b-6-1, sec:iii-d2-1; at the computational point:
  fixed, 1/100 and 1/100 (def:ec-point); enters c_b: yes
- γ_(Υ,H) ∈ (0, ϵ₀]: where it is made: prop:iii-d1-4-1, sec:iii-d2-1; at the computational point: not fixed
  (rem:ec-point-outside); enters c_b: yes
- c_Υ = ζ_∞(|x|)|x|⁻¹dt: ζ_∞ = 1 for large |x|, otherwise free (support condition off U_Γ on {|x| < 5R₁}): where it is
  made: def:iii-b-6-1, sec:iii-d-1, sec:iii-d2-1; at the computational point: free; enters c_b: yes
- c_(Υ,H) = −½χ(|x|)d|x|: χ ∈ C_c^∞({|x| < 5R₁}), χ = 1 near r_h, support off U_Γ: where it is made: sec:iii-d1-1,
  lem:iii-d-5-1; at the computational point: free; enters c_b: yes
- trace weight 2/3 of E_Υ: where it is made: def:iii-b-6-1; at the computational point: forced (rem:s13-trace-weight:
  weight 1 puts the s0 root 2 into the gap); enters c_b: —
- E_C = (c_C, e_C, γ_C; v_C): where it is made: def:iii-b-6-1, ch 33; at the computational point: γ_C = 10⁶, (v_C, e_C) =
  (1/2, 1/102400); c_C free inside; enters c_b: no (ω̇_b uses only □^Υ_b and ġ_b)
- t_* = t − ψ(|x|): where it is made: eq:iii-b-3-6; at the computational point: fixed by its formula; enters c_b: no
  ((□^Υ_b)^(0) acts on stationary sections)
- weight α of the inverse of (□^Υ_b)^(0): where it is made: lem:iii-d1-5-1; at the computational point: any in the gap;
  enters c_b: no (lem:iii-d1-5-1)
- inner radius r_0: where it is made: chapter 32, opening; at the computational point: parameter; enters c_b: not
  examined; not needed
- Kerr–Schild family g_b and its parameters b = (m, A): where it is made: prop:iii-b-3-6; at the computational point:
  fixed; enters c_b: yes, through ġ_b(0, Ȧ)
- the basis ġ^Υ_b(ḃ) of the zero energy states: where it is made: prop:iii-f3-2-2, sec:iii-h-1; at the computational
  point: fixed; enters c_b: defines c_b
- index sets ℰ_ind, ℰ^ι_ind, ℰ_++, ℰ^C_I, ℰ_+: where it is made: sec:uc-index-sets, def:uc-choice; at the computational
  point: free as long as they serve; enters c_b: no — the route of section 3 uses this freedom
- weights, levels, orders, inner products, cut-offs: where it is made: def:uc-choice, def:cs-choices, ch 37–42; at the
  computational point: chosen; enters c_b: no

So the data on which c_b depends and which the paper leaves open are γ_(Υ,H), ζ_∞ and χ. rem:is-cb-open (new) states
this in the paper. Changing the family g_b by a smooth stationary diffeomorphism whose generator is decaying leaves c_b
unchanged (ġ_b changes by 2δ*V♭, ω̇_b by −2V♭, which has integer exponents); this is not placed in the paper.

## 2. The coefficient c_b

### 2.1 Why no symmetry or local quantity decides it

prop:is-cb-normal (section 6, T3) is the complete symmetry reduction: X_b ∈ ker ad_A from the vanishing on im ad_A;
the maximal torus of rotations in the two planes of A forces X_((m,A)) into the Cartan algebra span{J₁₂, J₃₄}; the
exchange of the planes and the two reflections diag(1, −1, 1, 1), diag(1, 1, 1, −1) give 𝔠₂(a₁, a₂) = 𝔠₁(a₂, a₁),
oddness in a₁ and evenness in a₂. Nothing further follows from symmetry: time reversal is not a symmetry of the
problem (the horizon regularity selects the future horizon, and c_Υ is odd under t ↦ −t), and every other isometry of
g_((m,A)) is used.

### 2.2 A numerical observation (guidance only; no proof uses it; not for the paper)

The natural way to decide c_b for small γ_(Υ,H) is the Schur complement of the proof of prop:iii-d1-4-1: the
unmodified operator has the cokernel ℓ_b (the horizon functional, ℓ_b(w) = ∮ w(K) dA over a horizon section, K the
horizon generator), and ℓ_b((□^Υ_b)^(0)u) = γ_(Υ,H)ℓ_b(2E_HGδ*u) when c_Υ vanishes near the horizon. So c_b would have a
term ℓ_b(η_b(0, Ȧ))/(4π²γ_(Υ,H)) times the ρ^(2+𝔡₀) coefficient of the kernel element W*, and if
ℓ_b(2δ_(g_b)G_(g_b)ġ_b(0, Ȧ)) were of first order in A, c_b ≠ 0 would follow for all small γ_(Υ,H). It is not. With
the exact Kerr–Schild Myers–Perry metric of def:iii-b-3-2, 50-digit finite differences and Gauss–Legendre quadrature
over the exact horizon r_A = r₊ (m = 1): ℓ_b(2δGġ_b(1, 0)) = −39.4784176043574 = −4π² at A = 0 and at A = 0.2J₁₂;
ℓ_b(2δGġ_b(0, J₁₂)) and ℓ_b(2δGġ_b(0, J₃₄)) are below 10⁻²⁰ in modulus at A = 0.1J₁₂, 0.2J₁₂ and 0.3J₁₂ + 0.1J₃₄;
the first-order integrand is −4cos 2η on the horizon sphere, a pure degree-2 harmonic. So the pairing appears to be
−4π²ṁ exactly, the 1/γ_(Υ,H) term of c_b vanishes, and small γ_(Υ,H) does not decide c_b at leading order: c_b stays a
bounded global connection coefficient.

### 2.3 The computation that would decide it, and its size

To show c_b ≢ 0 for one set of data it suffices to show 𝔠 ≠ 0 at one point, for instance its first-order coefficient
in a₁ at b₀. That needs, at fixed explicit ζ_∞, χ, γ_(Υ,H) (and e_Υ = γ_Υ = 1/100): (1) the vector type 1 radial
solution of (□^Υ_(b₀))^(0)ω = −η_(b₀)(0, J₁₂) (prop:iii-f3-2-2 (4): ω = r²B(r)V_i dz^i, one scalar second-order ODE on
r > r_h with the c_Υ and c_(Υ,H) terms, regular at the horizon, decaying); (2) the scalar type 0 part of the first-order
terms in a₁ of η_((m₀,a₁J₁₂))(0, J₁₂) + (□^Υ_((m₀,a₁J₁₂)))^(0)ω (explicit from the second-order Kerr–Schild expansion
and B); (3) the decaying solution, regular at the horizon, of the 2 × 2 second-order system of scalar type 0 with that
right side, and its coefficient of ρ^(2+𝔡₀) (roots 2 + 𝔡₀ and 3 at infinity, separated by about one power of ρ). Two
linear ODE boundary value problems with one regular singular point at r_h and one at infinity: a certified enclosure
with interval Taylor integration over a few thousand steps on [r_h, R] and matched asymptotic series at R. Before it,
(AP3) at the chosen data (invertibility of (□^Υ_b)^(σ) on the closed upper half plane) would have to be established,
which is itself undecided at the computational point and is the larger task (all frequencies and harmonics). Under
the no-code ruling the enclosure would have to be printed as written inequalities with tables. Showing c_b ≡ 0 is
beyond any finite computation; it would need an identity, and section 2.1 shows no symmetry gives one. None of this is
needed for the bound, by section 3.

## 3. Dropping 𝔡₀ whatever c_b is

### 3.1 The argument

1. thm:is-d0 (b), (c) give, unconditionally: with the boundary spectrum typed by parity (lem:is-typed), no
   construction other than ω̇_b(0, ·) has an offset 𝔡₀ relative to its leading order, and the rotation corrections have
   no term at 2 + 𝔡₀ + ℕ₀ (lem:is-rot-s0 and the comparison of coefficients). So ℰ^φ_ind (= the ℰ′_ind of that proof)
   serves every construction except ω̇_b(0, ·) and the tensors built from it.
2. ω̇_b(0, Ȧ)'s typed index set relative to 2 is ℰ^φ_ind plus pairs at 𝔡₀ + j of logarithmic order at most j
   (eq:is-l1: only the j + 1 points 2 + 𝔡₀ + j − i of the typed E(α) count). These form the index set
   ℰ_(𝔡₀) := {(𝔡₀ + j, l) : l ≤ j}. And 1 + ℰ_(𝔡₀) ⊂ ℰ^φ_ind: ω̇_b(1, 0) has the pairs (1 + 𝔡₀ + j, j) by the same count.
3. Hence ω̇_b(0, Ȧ) ∈ 𝒜^((2,0)∪(2+(ℰ^φ∪ℰ_(𝔡₀)))) ⊂ 𝒜^((1,0)∪(1+ℰ^φ)) and ġ^Υ_b(0, Ȧ) ∈ 𝒜^((3,0)∪(3+(ℰ^φ∪ℰ_(𝔡₀)))) ⊂
   𝒜^((2,0)∪(2+ℰ^φ)) = 𝒜^(𝒢^φ), and r²ġ^Υ_b(0, Ȧ) ∈ 𝒜^(ℰ^φ_col). The forms keep the leading orders 2 and 3 without
   logarithms and the next exponents at 2 + 𝔡₁, 3 + 𝔡₁.
4. Audit (section 3.2): these memberships are used only in those three ways. The increments of Λ arise where a state's
   correction, relative to the normalisation of a row or tower, is added to an exponent (thm:iii-g2-4-2, the towers
   of sec:iii-g2-1 and def:iii-g2-2-5, the rotation rows); ġ^Υ_b(0, ·) at a spin change outside im ad_(A(b)) is none of
   these (the v1 terms are h_(b,v1)(V) = ½ġ^Υ_b(0, [A, A_V]), where c_b vanishes); the parameter states enter only
   through 𝒢 and ℰ_col, i.e. as generators (chapter 42: "F_0(λ₀) vanishes unless λ₀ ∈ π_1𝒢", "the parameters
   p⃗_(≤0) enter at the u-exponents of 𝒢"). Note 3 + 𝔡₀ = 2 + (1 + 𝔡₀) ∈ π_1𝒢^φ, so the parameter terms' exponents stay
   generators.
5. So Λ^φ (increments π_1(ℰ^φ ∪ ℰ^(ι,φ)) ∪ {1}, 𝔡₀ not among them) serves, Λ^φ ⊂ Λ, and cor:is-flat's analysis (already
   in the chapter, from P-UB1) applies verbatim: μ♭_Z and 1,283,560,912 ≤ N_Λ ≤ 3,683,190,611.

Why the same device does not remove 𝔡₁: the translation corrections are among the states of the formal solutions at ι⁺
(the s1 terms of thm:iii-g2-4-2); their term at ρ^(2+𝔡₁), relative to the Minkowski translation, makes a remainder
at ϰ + 2 + 𝔡₁ and so a new exponent at ϰ + 𝔡₁: 𝔡₁ is a genuine increment. The rotation state ġ^Υ_b(0, ·) is a zero energy
parameter state and enters no such iteration.

### 3.2 The audit: every citation of the memberships of ω̇_b(0, ·) and ġ^Υ_b(0, ·)

Found by searching all chapters for prop:iii-f3-2-2, eq:iii-f3-2-1, eq:iii-f3-2-2, eq:iii-f3-4-2, prop:iii-f3-4-1,
rem:iii-f3-2-3, "ω̇", "Ȧ", "ġ_b(0", "ġ(0", "ġ_b(ḃ)", 𝒢 and ℰ_ind in chapters 32–46, 38a, 65, 71.

- 34:1255–1260, 1277: result: prop:iii-f3-2-2 (1), (2); what it uses: the statement itself; holds with ℰ^φ because:
  replaced by eq:is-flat-memb (lem:is-flat-memberships (b))
- 34:1299: result: rem:iii-f3-2-3, proof; what it uses: ω̇_b(0, W) decays: D ∈ 𝒜^ϵ; holds with ℰ^φ because: (iii):
  positive least real part
- 34:1450–1453, 1467–1468, 1506, 1536–1552: result: prop:iii-f3-4-1 (eq:iii-f3-4-2); what it uses: states smooth, O(ρ²),
  in the kernel; ω′_π ∈ 𝒜^(β−1); continuity in b; holds with ℰ^φ because: (iii)
- 34:1620–1621: result: sec:iii-f4-1; what it uses: weight 3 of ġ^Υ_b(0, Ȧ); holds with ℰ^φ because: (iii)
- 34:1752–1794: result: lem:iii-f4-3-1; what it uses: weights, excesses, leading term 2m|x|⁻⁴(dt̄ + d|x|) ⊗_s V(Ȧ); holds
  with ℰ^φ because: (iii): leading term unchanged, remainders of higher weight
- 34:1862–1873: result: lem:iii-f4-4-1; what it uses: leading term of ġ^Υ_b(0, Ȧ) independent of A; holds with ℰ^φ
  because: (iii)
- 37:84–90: result: sec:iii-h-1; what it uses: weights 2, 3; holds with ℰ^φ because: (iii)
- 37:297–301: result: rem:iii-h-2-6; what it uses: bounds in 𝒜^(3−δ); holds with ℰ^φ because: (iii)
- 37:628: result: lem:iii-h-5-2; what it uses: O(ρ³) of ġ(0, Ȧ); holds with ℰ^φ because: (iii)
- 38:1656: result: lem:iii-i2-4-3; what it uses: 𝒜^q, q = 3; holds with ℰ^φ because: (iii)
- 39:89–99: result: (BP3), sec:s20-setting; what it uses: 𝒜^(q−δ) with q = 3; holds with ℰ^φ because: (iii)
- 40:125–148, 282, 444, 532: result: sec:iii-i7-1 (eq:iii-i7-1-1), lem:iii-i7-2-2, sec:iii-i15-2-8, lem:iii-i7-4-1 (b)
  (ι⁺-order 2 of χ_K ġ_b(ḃ_j), χ_K h_b(Ṡ⁽⁰⁾_j)); what it uses: ω̇(ḃ) ∈ 𝒜^((1,0)∪(1+ℰ)), ġ(ḃ) ∈ 𝒜^𝒢; holds with ℰ^φ
  because: (i)
- 41:560–564: result: lem:iii-i11-1-1; what it uses: r²ġ_b(0, Ȧ) ∈ 𝒜^((1,0)∪(1+ℰ)) ⊂ ℰ_col; holds with ℰ^φ because: (ii)
- 42:154, 330–345, 676–690: result: def:iii-i14-1-2, lem:iii-i14-2-4, lem:iii-j-2-1; what it uses: ġ_b(ḃ) combined;
  ι⁺-exponents in 𝒢; ∂_b h_(b,rem); holds with ℰ^φ because: (i), b-independent index sets
- 43:995–998: result: prop:iii-j3-5-2; what it uses: ġ(b_rem) linear, weights; holds with ℰ^φ because: (iii)
- 44:548–562: result: (iii) of sec:iii-i15-3; what it uses: ℰ_col from (3,0)∪(3+ℰ) for ġ_b(0, Ȧ); holds with ℰ^φ because:
  (ii)
- 38a:61, 93–120: result: lem:iii-i15-1-1 (P3); what it uses: index sets of ġ_b (in 𝒢), smoothness, parity; holds with
  ℰ^φ because: (i)
- 65:678: result: lem:gd-r3-5; what it uses: h_tot ∈ 𝒜^𝒢; holds with ℰ^φ because: (i)
- 71 (sec:is, sec:uc-index-sets, cor:uc-two-offsets, thm:is-d0): result: statements about ℰ_ind as constructed; what it
  uses: unchanged; holds with ℰ^φ because: true as they stand

thm:iii-g2-4-2's ℰ^ι_ind collects the index sets of the states that enter u_(b,0) (proof of prop:is-iota: the table rows
and the s1 and v1 terms); ġ^Υ_b is not among them. The physical states (prop:iii-f4-5-1) have offsets at least 1
relative to −2.

### 3.3 The new and changed results (texts in section 6)

- prop:is-cb-normal, rem:is-cb-open (c_b: the reduction and the decision (d)).
- def:is-flat-set (ℰ^φ_ind, ℰ^(ι,φ)_ind, eq:is-flat-d0), lem:is-flat-memberships (eq:is-flat-memb), lem:is-flat-uses
  (the audit), thm:is-flat-serves (the index sets serve; Λ^φ ⊂ Λ; increments; k̄_0, l_*, η_0, J_* admissible).
- cor:is-flat: hypothesis c_b = 0 replaced by the index sets of thm:is-flat-serves; the proof's first sentence and
  "for ℰ′_ind" changed; everything else verbatim.
- def:uc-choice, lem:uc-admissible, lem:uc-gaps, lem:uc-lambda: the new choice; thm:uc-reduction (iii), sec:is
  opening, sec:is-smaller opening, rem:is-summary, rem:uc-offset-d0: the narrative.
- thm:is-d0 (T14, T15): the title says "with the memberships as stated", and (c) ends by pointing to
  thm:is-flat-serves; its "if and only if" concerns the memberships in their original form and is unchanged.
- thm:tr-transfer (iii) (T16): "and with the index sets as constructed", so that (iii) names one index set once
  def:uc-choice takes ℰ^φ_ind; at h other than 10⁻⁶ the paper does not prove thm:is-flat-serves, and (iii) is
  proved, as before, for the index sets as constructed.
- Unchanged and still true: cor:uc-two-offsets, cor:is-lower, thm:is-gap, prop:is-count, prop:is-lambda (all about
  the index sets as constructed); Λ^φ ⊂ Λ, so prop:is-lambda's "every element of real part at most 2.514 is real"
  holds for Λ^φ, which lem:cs-fourier (b) uses.

## 4. The new choice and what the chain gives

lem:uc-admissible's conditions at ε_K = 9.99·10⁻¹⁴, ε_+ = 9.995·10⁻¹⁴: eq:iii-i9-1-1 (ε_+ < δ_50 < δ_♯) yes; (G) and
(G⁺) by cor:is-flat (ε_+ < μ♭_Z); ε_K < ε_Υ; ε′_0 = ½(ε_+ − ε_K) = 2.5·10⁻¹⁷ < 0.001ε_K = 9.99·10⁻¹⁷, so
0.999ε_K ≤ α − 4 ≤ ε_K; Step 4 of prop:iii-i11-3-1: ε_K + ε ≤ 9.99·10⁻¹⁴ + 1.4619·10⁻¹³ < ε_g. prop:uc-dependence: ε_+ <
10⁻¹³ yes; 4k̄_max + 24 = 235,964,856,912,618,898,212 > 235,964,856,912,243,213,665 = I_base + 22,119 at N̄_Λ =
77,112,616,084 (and it fails at N̄_Λ = 77,112,616,083, and at the proved count 3,683,190,611 by a factor 21). The
formulas of prop:uc-dependence, evaluated in exact rational arithmetic (they reproduce the chapter's integers at the
present choice exactly), with D_e := 2.06834·10²³ ≥ F_1 = 2.0683343797…·10²³:

| quantity | value |
|---|---|
| L_<, L_>, R_b | 10,030,060,100,150, 10,030,060,100,152, 10,030,060,100,152 |
| N_ι | 2,274,483,427,581,842,436,178,649,809,456 |
| k̄_max, d̄_Φ | 58,991,214,228,154,724,547, 4,780,982,197,210 |
| C_lev | 4,548,966,855,163,684,872,434,412,235,525 |
| I_base, R_base | 235,964,856,912,243,191,546, 235,964,856,912,243,213,643 |
| T_12 | 4,548,966,855,399,649,729,381,299,963,589 |
| C_* | 13,646,900,934,872,993,882,693,355,228,178 |
| D′_* | 45,626,410,950,895,746,537,368,729,412,029,739,775,077,379 |
| D_acc | 45,626,410,950,904,844,471,104,575,139,346,875,130,945,114 < 4.56265·10⁴³ |
| D_NM | 91,252,821,901,800,591,008,473,304,551,381,395,888,219,703 < 9.12529·10⁴³ |
| 21D_NM + 6 | 1,916,309,259,937,812,411,177,939,395,579,009,313,652,613,769 < 1.91631·10⁴⁵ |
| 22D_NM + 345 | 2,007,562,081,839,613,002,186,412,700,130,390,709,540,833,811 < 2.00757·10⁴⁵ |
| 3R at the choice (prop:ec-rounds) | > 2.0538·10²³; D_e < 1.0071 · 3R |

These are guidance for the chain's own evaluation step, which produces the printed integers and changes every site
that quotes the bound or the choice: in chapter 71, in sec:tr (beyond T16) and in the chapters 00, 01, 03 and 90.
Those sites are not drafted here; their list at HEAD, including the ones P-TR added, is the review's (R-P-D0, m4) and
goes with that step. cor:is-lower stays true but no longer bounds the chosen index sets from below.

## 5. Merge notes

- T1–T16 are in chapter 71, pairwise disjoint, at HEAD line numbers; apply from the bottom up, or by matching the old
  texts, which are unique.
- T3 replaces cor:is-flat as a whole and inserts the six new results before it, after thm:is-d0; T14 and T15 change
  thm:is-d0 itself.
- T16 is outside the thirteen texts of the original file: it keeps thm:tr-transfer (iii) true after T6. The rest of
  sec:tr that would change if 𝔡₀ were dropped at other values of h too (the review's m3) needs a proof at h and is
  not drafted.
- T12 (lem:uc-lambda) fixes N̄_Λ = 77,112,616,084 so that prop:uc-dependence applies as merged. If the chain's
  inequality 4k̄_max + 24 > I_base + 22,119 is removed or replaced, T12 may take N̄_Λ := 3,683,190,611 and its (c), (d)
  become k̄_max = 2,817,643,822,898,538,579, d̄_Φ = 228,357,817,884 and 62N̄_Λ + 10 = 228,357,817,892.
- Symbols introduced: ℰ^φ_ind, ℰ^(ι,φ)_ind, Λ^φ, ℰ_(𝔡₀), 𝔠, X_b. None occurs in chapters 71, 34 or 40–46 before (the
  chapters' ℰ^♭ of prop:iii-i10-3-1 is a different set; 𝔠 occurs only in chapters 46, 63, 64, 82 and 87, unrelated).
