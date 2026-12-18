### 1.3 A different construction of the recovery entry (task 3; deduced, then computed)

**What the entry is.** At level four 𝔨_rec^r = C₁^υ + 𝔷₁^υ μ^(1/2) C₁^r + 𝔷₂^υ μ C_S^h + (1 − 𝔰₁^v)⁻¹ μ 𝔯_♯ C_S^h
(eq:tl5-hfr-krec, 87:8640–8643), which at its supremum is K_♯^υ C₁^(Γ) to 1.6 / 2.3 % at D\* and 0.4 / 1.4 % at D_A
(SCOPE-K §1.3, record). At level six 𝔐_r^(2) = max_B 𝔨_rec^r(B) + (1 − 𝔰₁^v)⁻¹ α_𝔄^(m,μ) 𝔐_p^(m) (eq:tl5-hfr-low,
87:8593–8594) is 𝔨_rec^r(∅) to about 1 % and so K_♯^υ C₁^r(Γ) to about 3 % (SCOPE-K §1.2, record). In every case the
first factor is K_♯^υ = max(𝔨_T(υ) |T|⁻¹, 𝔨_R(υ) λ_M^(−1/2)) of lem:tl5-hfr-rec (87:8430–8436), with T leading at the
supremum in all eight cases (records n18, T_leads_at_sup).

**Why the present construction is at its floor (deduced, with SCOPE-K §1.2).** The recovery of lem:tl5-hf-recovery
(87:4213–4249) reads the columns B ≠ 1 of D̂²Ψ(p) off the data (D̂ℒ_ZΨ)_(Z∈Γ): the column of E₀ through T with |T|⁻¹, the
columns of the f_j through the rotations with c^ab_j; the column of E₁ by symmetry from the row of E₁; and the entry (1,
1) from the equation through the trace of the four diagonal entries (rem:tl5-hfr-what, 87:8732–8740). For this data the
Hessian is determined, so the best constant is the norm of that linear map, and lem:tl5-hfz-rec's bound (87:6581–6612)
is attained at 𝔥 = 0 by diag(a, 4a, −a, −a, −a), with |D̂²Ψ|² = 5X; the split υ of lem:tl5-hfr-rec only distributes
this between T and the rotations, and is optimal where υ is interior. So **no construction from the same seven fields
and the same norms can lower K_♯^υ**: a different construction has to change the data.

**What a different construction would have to prove.** Two levers are left, both outside Γ:
- **(b) the entry (1, 1) without the trace.** A commutator field X with an E₁ component would give the column of E₁ as
  data, and with all four columns read off the data |D̂²Ψ| ≤ max(|T|⁻¹, λ_M^(−1/2), |X¹|⁻¹) X_full^(1/2): K_♯^υ would
  fall to K_rec, by the factor K_♯^υ/K_rec = 𝔨_T(υ) at 𝔥 ≈ 0, that is (2 + 3υ)^(1/2) (87:8740). But E₁ is reached by none
  of the seven fields (87:8734–8735), and a field with X¹ ≠ 0 is not among the Killing fields Γ is made of. It would have
  to prove:
  1. an energy estimate for ℒ_XΨ in which the commutator [L̂, ℒ_X] = −π^X · D̂²Ψ + ⋯ (π^X the deformation tensor) enters:
     a same-level second-order coupling of size |π^X| times the new recovery factor, carried into 𝔩₀ (87:6681) and so into
     the entry itself with the factor (1 − 𝔰₁^v)⁻¹. The construction gains only where this coupling is below (K_♯^υ −
     K_new) C₁, about 0.6 C₁ at the suprema;
  2. families over eight letters: 43 → 73 words with |J| ≤ 2, so every Schur factor grows by (73/43)^(1/2) = 1.30 unless
     Lemma A replaces it on the same-level part, and 𝔚_b grows from 7^b to 8^b words at level six;
  3. the recovery without the trace: the (1 − 𝔥)⁻¹ and 𝔯_♯ terms of eq:tl5-hfz-rec move from the entry (1, 1) to the
     energy of ℒ_XΨ.
- **(c) the column of E₀ without |T|⁻¹.** T leads at every supremum, and |T|⁻¹ exceeds λ_M^(−1/2) there by 0.290 decade
  at L4 and L6 s1 D\* (|T|⁻¹ = 1.516, λ_M^(−1/2) = 0.777, record n18), 0.258 at L6 s2 D\* and 0.455 / 0.463 at s1 / s2
  D_A. Reading the E₀ column with a factor at the rotations' level would need a field along E₀ of norm about λ_M^(1/2)
  rather than |T| = 2√c Ω̂, which is not Killing either, with the same three needs as (b).

I found no construction that meets these needs within the chapter's framework. **No construction found.**

**Upper figures (deduced from the leads; computed where marked).** Where 𝔰_\* binds and the closing is far, the figure
rises one for one with the decade the entry falls: J moved 𝔨_rec 0.0095 decade at L4 s1 D\* and the figure +0.0095, and
𝔐^(2) 0.0090 at L6 s1 D\* and the figure +0.0089 (SCOPE-K §1.3 and §2.3, record). So the upper figure of a construction
is the smaller of the decade it takes from the entry and the entry's lead over the next, less what the closing caps:

| case | lead over the next (record) | (b) alone: log 𝔨_T(υ), υ at the supremum | upper figure, (b) alone (deduced) | (b) and (c) (deduced) | entry removed (computed) |
|---|---|---|---|---|---|
| L6 s1 D_A | 0.140 over C_P⁰ | 0.193 (υ = 1/7) | 0.140 | 0.140 | +0.1386 |
| L6 s2 D_A | 0.247 over C_P⁰ | 0.196 (0.155) | 0.196 | 0.247 | not run; the lead |
| L6 s1 D\* | 0.307 over C₁ | 0.203 (0.182) | 0.203 | 0.307 | not run; the lead (one for one) |
| L6 s2 D\* | 0.358 over C₁ | 0.211 (0.214) | 0.211 | 0.358 | not run; the lead |
| L4 s1 D\* | 0.297 over C₁ | 0.203 (0.182) | 0.203; the closing is 0.207 away after K | at most 0.297 | +0.2975 (𝔰_\* binds through C₁; the closing 0.193 away) |
| L4 s2 D\* | 0.347 over C₁ | 0.211 (0.214) | at most 0.211 | at most 0.347 | +0.347 (deduced: the lead, under the closing's 0.362; not run) |
| L4 s1 D_A | 0.086 over C_P⁰ at 𝔰_\*'s supremum | 0.174 (0.075) | at most 0.086; the closing is 0.012 away | | +0.069 (the closing binds after it) |
| L4 s2 D_A | 0.241 over C_P⁰ | 0.175 (0.081) | at most 0.175; the closing binds | | +0.169 (the closing binds) |
