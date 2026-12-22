# RR11 — referee findings

- Unit: RR11, Ch 17, chapters/26-s07-energy.md, lines 1–1526 (the file has 1525 lines; all read).
- File md5 at start and at end: 2a1fb9ba24ca49141801283b0550ea60 (unchanged).
- Start: Fri Dec 18 06:03:27 UTC 2026. End: Fri Dec 18 06:34:14 UTC 2026.
- Cited statements read elsewhere (read-only): 23-s04-compactified.md (sec:ii-a-7, lem:ii-a-7-1, def:ii-a-7-2,
  lem:ii-a-7-3), 24-s05-dynamics.md (sec:ii-b-7 incl. eq:ii-b-7-1/3/4, def:ii-b-7-1, lem:ii-b-7-2; lem:ii-c-3-2,
  def:ii-c-3-3, lem:ii-c-3-4, eq:ii-c-3-3, def:ii-c-3-5, lem:ii-c-4-1, prop:ii-c-5-1, eq:ii-c-5-1, lem:ii-c-5-4,
  sec:ii-c-5-2), 25-s06-regularity.md (sec:ii-d-1-1, eq:ii-d-1-2/3, thm:ii-d-1-2, rem:ii-d-1-3, sec:ii-d-2,
  eq:ii-d-3-1, lem:ii-d-3-4, prop:ii-d-3-5, prop:ii-d-3-6, thm:ii-d1-1-1, sec:ii-d1-2 condition (C), lem:ii-d1-2-1).
  Nothing under notes/, proofs/, STATUS, OPEN-WORK or pipeline/ was read or run.
- Computations (all in checks/, runnable with python3):
  - c01_current.py (sympy 1.14.0): K_X and T(X,V) of lem:ii-e-2-4 for the model, exact — both differences 0.
    (Script from the earlier partial run; read and re-run, output confirmed.)
  - c02_normalform.py (sympy): lem:ii-e-1-1 on Minkowski — remainder x⁵(−x f_xx + 3f_x)/4 = O(x⁴)Diff²_e,
    principal symbol x²ξz + x⁴η², G = x²ξz + x⁴η² + x⁴ξ²/4.
  - c03_timefunction.py (sympy): lem:ii-e-3-1 with ℓ = Ḡ_eb + d, d = −ε x′_I^(2ℓ_I)η_1²; exact h̃_F and a point of U_F
    where the claimed bound fails, for every κ (finding RR11-M1).
  - c04_room.py (exact rationals): room bookkeeping of lem:ii-e-3-3 (finding RR11-m1).
  - c05_patches.py: builds patches.json, checks each old string occurs once and new lines are ≤ 120 characters.
  - c06_seeley.py (mpmath 1.3.0, raised precision): Σ_l c_l 3^(lj) = (−1)^j, Σ_l c_l(−3^l)^q = 1, Σ|c_l|3^(l(j−1/2))
    finite, j ≤ 6, and the parity identity for j ≤ 20.
  - By hand (exact algebra): the remaining constants listed under "Checked and found right".

## Counts

M: 1   m: 3   n: 1

## Findings

### RR11-M1 (M) — lem:ii-e-3-1 is false on its stated set U_F; true once |η̂| is bounded

- Where: 26-s07-energy.md:535 (statement), :552 (proof step), used at :607–609.
- Text: "such that on U_F := {|ξ̂| ≤ 1/2, x′_I ≤ x_0, 1/2 ≤ t_* ≤ t̄} in ^(eb)S*M, for P with ε_P ≤ 1," and
  "the last term is x′_I^(2ℓ_I) times a function bounded by C_d t_* on the cosphere bundle."
- What is wrong: U_F bounds ξ̂ but not η̂, and it is meant to include points off the characteristic set (the
  paragraph after the lemma says "on and off the characteristic set"). With d := ℓ − Ḡ_eb ∈ x′_I^(2ℓ_I)C^(d_0−1)P^[2],
  t_*(ρ²d − ρ∂_σ d) is t_* x′_I^(2ℓ_I) times a quadratic polynomial in (ξ̂, η̂); its |η̂|² and ξ̂η̂ parts are unbounded
  on U_F, so the claimed bound by C_d t_* fails and so does h̃_F ≥ κℓ_I/2.
- Evidence (checks/c03_timefunction.py): with d = −ε x′_I^(2ℓ_I)η_1² (inside the class the proof uses; it is what
  an angular perturbation of the inverse metric of size ε x_I^(2ℓ_I) produces), the lemma's own formulas
  (𝖧t_* = −t_*ρ∂_σℓ, 𝖧x′_I = ρx′_I∂_ξℓ) give exactly
  h̃_F = 2κℓ_I(1 − ξ̂) − κℓ_I x′_I²ξ̂ − ε t_* η̂_1²,
  which is below κℓ_I/2 at ξ̂ = 0, t_* = 1 as soon as η̂_1² > 3κℓ_I/(2ε) — whatever κ is chosen (κ = 1, 10, 1000
  checked exactly). The text itself needs η̂ bounded: at :609 "supp Ψ lies in U_F ∩ {…}, which is compact" is
  only true if U_F bounds η̂.
- Consequence: none downstream. The lemma is used only on supp Ψ, where ψ(𝔐_R q) ≠ 0 with 𝔐_R ≥ 4 gives
  q = ξ̂² + |η̂|² < 1/4, so |η̂| < 1/2; there C_d exists (compact set) and the proof is correct. Graded M because the
  statement as printed is false.
- Repair (local, in patches.json, three entries): add "|η̂| ≤ 1/2" to U_F at :535; "bounded by C_d t_* on the
  cosphere bundle" → "bounded by C_d t_* on U_F" at :552; add "|η̂| ≤ 1/2," to the list at :607.

### RR11-m1 (m) — lem:ii-e-3-3: ω_0 := min(δ/2, η_0/4) leaves no room at the faces of Ω_2 and Ω_3

- Where: 26-s07-energy.md:727 (used in (a) and, "ω_0 as in (a)", in (b) at :755).
- Text: "    t_− := T_0 − ω_0/2,     t_+ := T_1 + δ/2,     ω_0 := min(δ/2, η_0/4),"
- What is wrong: prop:ii-e-3-2 (2) puts the kernels in 𝒦 × 𝒦 for a compact neighbourhood 𝒦 of
  ℐ⁺ ∩ {t_− − ω_0 ≤ t_* ≤ t_+ + ω_0}, and the proof of (a) needs kernels in U_2 × U_2 ("for operators with Schwartz
  kernels in U_2 × U_2 the microlocal estimates below see Pũ only through f"). When δ ≤ η_0/2, ω_0 = δ/2 and
  t_+ + ω_0 = T_1 + δ, which may be exactly the final face of Ω_2 (room "at least δ"); any neighbourhood of
  ℐ⁺ ∩ {t_* = T_1 + δ} leaves U_2, so GPũ = Gf is not available. In (b), t_− − ω_0 = T_0 − δ is the initial face of
  Ω_3, and 𝒦 is not inside V_3. The case δ ≤ η_0/2 is used: prop:ii-e-3-4 (i) takes δ small, and the nested slabs
  of prop:ii-e-4-4 have rooms 2^(−i−2)min(1, r_0 − r^♯).
- Evidence: checks/c04_room.py — room (a) and (b) are exactly 0 for δ = 1/32, 1/8, 1/4 (η_0 = 1/2) with the printed
  rule, δ/4 with min(δ/4, η_0/4); the other constraints (t_− − ω_0 ≥ 1 − η_0, the E_− kernel bound
  t_− + ω_0/8 = T_0 − 3ω_0/8, ω_0 ≤ 1, E_+ kernel in {t^♭ > T_1 + ω_0/8}) still hold.
- Repair (patches.json): "ω_0 := min(δ/2, η_0/4)" → "ω_0 := min(δ/4, η_0/4)".

### RR11-m2 (m) — lem:ii-e-3-3 (a): T_1 undefined, and χ_1 not supported below T_1 + δ/2

- Where: 26-s07-energy.md:714–715 (and :725–727).
- Text: "below; fix a cut-off χ_1 equal to 1 near Ω_1 and supported in U_2 ∩ {t^♭ > T_0 − ω_0/2}, and let all
  operators be"
- What is wrong: (a) is stated for general nested slabs, but its proof uses T_1 ("R_([T_0, T_1+δ/2])",
  "t_+ := T_1 + δ/2") without defining it; it must be the final time of Ω_1 (with the typical choice
  Ω_1 = Ω_(T_0,T_1−δ) ∩ {r ≥ r_0 + δ} of sec:ii-e-3-2, used in prop:ii-e-3-4 (i), it is T_1 − δ, not that slab's T_1).
  Moreover χ_1 may then be supported up to the final face T_1 + δ of Ω_2; at points of R over supp χ_1 with
  T_1 + δ/2 < t_* < T_1 + δ nothing in the proof controls ũ (B is elliptic only on R_([t_−,t_+]), WF′(E) ∩ R = ∅,
  and the propagation is along curves off R), so "jointly elliptic over supp χ_1" fails for such χ_1.
- Repair (patches.json): define T_1 and add the upper bound: "below, and T_1 the final time of Ω_1; fix a cut-off
  χ_1 … supported in U_2 ∩ {T_0 − ω_0/2 < t^♭ < T_1 + δ/2}, …".

### RR11-m3 (m) — prop:ii-e-5-6 (b): the operator on the room below {r = a}

- Where: 26-s07-energy.md:1389–1391.
- Text: "on the room below {r = a} used in the proof, P is replaced by the operator whose coefficients are the
  Seeley extensions across {r = a} of those on Ω^K_([a,b]) (as in [[lem:ii-e-1-2]]), which agrees with P on the
  r-slab."
- What is wrong: as worded, all coefficients (the stationary part too, as lem:ii-e-1-2 does across r_0) are
  Seeley-extended. The room has the fixed width δ_1 = (1/2)min(1, a − r^♯), and a Seeley extension of g_0 across
  {r = a} over that width need not keep dr timelike (an alternating sum Σc_l g_0(a + s/ε_l) is not controlled by
  continuity away from s = 0), nor is it O(ε_P)-close to P_0; the r-slab results on Ω″ (lem:ii-e-5-1 to
  prop:ii-e-5-4) need both. In lem:ii-e-1-2 this is harmless because r^♯ is chosen close to r_0 afterwards. The
  claim itself is true with the stationary part kept. Not used elsewhere: thm:ii-e-6-1 takes a = r_0, where the
  room operator is P^ext with lem:ii-e-1-2 (ii).
- Repair (patches.json): "P is replaced by P_0 plus the operator whose coefficients are the Seeley extensions across
  {r = a} of those of P − P_0 on Ω^K_([a,b]) (as in [[lem:ii-e-1-2]]); it agrees with P on the r-slab and differs
  from P_0 below it by O(ε_P), so that dr stays timelike there ([[lem:ii-e-1-2]] (iv))."

### RR11-n1 (n) — prop:ii-e-3-2 proof: "𝖧q ≤ −q near R" holds only on the characteristic set

- Where: 26-s07-energy.md:652.
- Text: "As 𝖧q ≤ −q and 𝖧x′_I ≤ −x′_I/2 near R ([[prop:ii-d-3-6]]), the factors ψ(𝔐_R q) and"
- What is wrong: by eq:ii-b-7-4 at x_I = 0, 𝖧⁰q = −(2ξ̂ + 2)|η̂|², which is 0 > −q at η̂ = 0, ξ̂ ≠ 0, points
  arbitrarily near R off the characteristic set. prop:ii-d-3-6 states 𝖧q ≤ −q on the characteristic set and, off it,
  𝖧q ≤ −(4𝔐_R)⁻¹ on supp ψ′(𝔐_R q) within the support of the other factors, which is what the sign argument uses.
  The conclusion stands.
- Repair (patches.json): "As 𝖧q ≤ −(4𝔐_R)⁻¹ on supp ψ′(𝔐_R q) within the support of the other factors (on the
  characteristic set 𝖧q ≤ −q) and 𝖧x′_I ≤ −x′_I/2 near R ([[prop:ii-d-3-6]]), …".

## Checked and found right (hardest steps)

- lem:ii-e-1-1: the normal form from eq:ii-c-3-3 (x′∂_x′ − 2ρ_+∂_ρ+ = 2t_*∂_t* at fixed r, x′⁻²ρ⁻² = t_* x_I⁻²);
  Minkowski check (c02). Fibre inner product: δ′ = (p̄_1 − 1/2 − α)/4 gives 12δ′, and 8δ′ with 2δ′.
- lem:ii-e-1-3: Seeley extension (c06), the bound Σ|c_l|ε_l^(1/2−j), support preservation, duality and density.
- sec:ii-e-2-1: H_G, the energy identity, K_(fX) = fK_X + T(X, ∇f), dominant energy, Poincaré lemma and its reverse
  form; lem:ii-e-2-4 K and T (c01 and by hand: −2c, −6 − cx², −2c − 4, (c − 2)x²/2).
- lem:ii-e-2-5: ḡ⁻¹(dt′, dt′) = −2α′r^(α′−1) + α′²r^(2α′−2) and its perturbation, ḡ(X_0, X_0) = r^(2c)(−1 − 4r),
  a = 12δ′, the AM-GM constants, (x∂_x)* = −x∂_x + 8 for x⁻⁹dx, 2(2β+1) = −2(2α+1); lem:ii-e-2-6 face signs;
  prop:ii-e-2-7 with a = 8δ′; the density term ½H_G log μ vanishing at R.
- lem:ii-e-3-1 algebra (𝖧t_* = −t_*ρ∂_σℓ, the ξ̂ identity, κ := 4C_d t̄/ℓ_I) on the bounded set.
- prop:ii-e-3-2: Q_ε = 4A⁻¹Re p_1 A − 2 − 4α ≥ 8δ′ at R; Q*_ε = 4Re p_1 − 4α − 2 (𝔭′ = −2Re p_1, 𝖧log W′ = −2,
  𝖧log w* = 2α + 2); signs and supports of the time-factor terms; E_± sets missing Γ.
- lem:ii-e-3-3: E_− kernel in {t^♭ ≤ T_0 − 3ω_0/8}, E_+ kernel in {t^♭ > T_1 + ω_0/8}, the ω-limit argument
  (𝖧t_* = t_*ξ̂ = 0 forces ξ̂ = η̂ = 0 on Σ over ℐ⁺).
- prop:ii-e-3-4 Steps 1–4; prop:ii-e-4-3 (weight shift, word lengths j − q + 1 ≤ j − 1, c_i ∈ {2, −2, 0});
  lem:s07-extension (C′ < 1/5, the reflection identity, the weight and density factors, κ choices);
  prop:ii-e-4-4 (indices (q′ − 2, j − q + q′ − 2), d = d̃ + 3, rooms summing below the margin).
- lem:ii-e-5-1: face signs (Y_rφ > 0 at t^♭ = T_0 and r = b, < 0 at r = a), K_X with X = e^(2Φr)w∇r and
  X_* = −e^(−2Φr)w⁻¹∇r, absorption of the first-order terms for Φ large; lem:ii-e-5-3 flow-out arguments;
  prop:ii-e-5-4 (iii) cut-off bookkeeping (δ_2 = (b − a⁺)/4).
- lem:ii-e-5-5: [P, t_*] = 2Σ_ν a^(t_*ν)∂_ν + b^(t_*) and the commutator formula; eq:ii-e-5-4 has the sign of
  the convention ad_X L = [X, L] of lem:ii-d1-2-1.
- prop:ii-e-5-6 (a), (b): uniqueness orders, weight α_K − 1 a priori, tame bound of [P, χ]u.
- thm:ii-e-6-1: the partition φ_A + φ_B + φ_C = 1 and the supports (χ = 1 on supp φ_B); hypotheses of
  prop:ii-e-4-3, prop:ii-e-4-4, thm:ii-d1-1-1 and prop:ii-e-5-6 at a = r_0, a⁺ = r_1^+, b = r^♮, T_0 = 1;
  the second weight condition matches prop:ii-d-3-5 (Q_ε = 4(α_I − α_+ − 1/2)).

Not checked: statements about the content of [Hin26c] (e.g. :1441–1444, :1471–1476, :1501–1503) were checked
for internal consistency only, not against the cited work. No lines were left unread.
