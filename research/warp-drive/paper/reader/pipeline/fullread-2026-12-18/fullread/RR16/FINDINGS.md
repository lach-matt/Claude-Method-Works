# RR16: findings

- **Unit:** RR16, Ch 22.
- **File:** research/warp-drive/paper/reader/chapters/31-s12-mp-dynamics.md
  - md5 5a67db4fd8c2b450b4c1dfbc55b0b9ca
  - lines 1–1151: 1150 lines and a trailing newline, all read in order
- **Cited statements read to check how they are used**, read only:
  - 30-s11-myers-perry.md, lines 570–870: def:iii-b-3-2, lem:iii-b-3-1, lem:iii-b-3-3, prop:iii-b-3-4, def:s11-parameters, lem:s11-ks-domain, eq:iii-b-3-3, lem:iii-b-3-5, prop:iii-b-3-6, eq:iii-b-3-6 and lem:iii-b-3-7;
  - 20-s01-spectral-bounded.md, lines 25–140: (H1)–(H5);
  - 21-s02-spectral-high.md, lines 30–200: (H6), lem:i-b-1-1, (H7) with (Γ.1)–(Γ.4), and (H8);
  - 24-s05-dynamics.md, lines 37–110: (K1)–(K4);
  - 98-references.md;
  - STYLE.md, md5 991a0b238a9ae05b937fe81a2a2d67a4.
- **Every cross-reference in the unit was resolved.** All of them are defined.
- **Start:** Fri Dec 18 06:18:41 UTC 2026.
- **End:** Fri Dec 18 06:44:04 UTC 2026.

## What was checked by computation, and with which tool

All the scripts are in checks/, and each one runs as it stands with python3.

- **c01_tangherlini.py** (sympy) checks the Tangherlini dynamics:
  - eq:vi-a-0-2 and the static symbol;
  - prop:np-10-17-ii (the formula for H_Gξ, and ∂_r(H_Gξ) at Γ);
  - prop:np-10-19-ii;
  - the exact rates of eq:vi-a-3-2 on Σ^s, and ν = 4(2m)^(−1/2) on Γ;
  - the bracket {φ₁, φ₂};
  - every intermediate identity of the proof of prop:vi-a-3-1;
  - 𝖧q = 2q(f′ − 2r⁻³q) for both signs of ξ;
  - f′(r_h) = 2m^(−1/2), which gives β₀, β and c in (H3).
- **c02_escape.py** (sympy) checks the escape function of lem:vi-a-5-2, for a = r² − 2m and for general a(r). It also checks the two roots at the horizon: the regular one tends to C/(2z₀r_h²) and the other one diverges.
- **c03_separation.py** (mpmath at 50 digits on 40 random points, plus sympy) builds the Kerr–Schild metric of def:iii-b-3-2 in spheroidal coordinates and checks:
  - H = m/ϱ² and |ℓ| = 1;
  - ϱ²g⁻¹(ν, ν) = 𝔄 + 𝔎, to about 3·10⁻²⁹;
  - α𝒢 = p̃² − ℛ;
  - g⁻¹(dr_A, dr_A) = Δ/(r²ϱ²), the formula for ∇r_A, and ℓ(∇r_A) = 1;
  - 𝒫 = uΠℛ, which is eq:vi-b1-1-1;
  - with sympy: 𝒫 and 𝒬 at A = 0 (eq:vi-b1-1-2), and ℛ, ℛ_c = C(m − C/4) and 𝒮 = (r + r_c)² at b₀;
  - the radial derivative of ℛ_c at C = 4m.
- **c04_gammabar_u_interior.py** (sympy and mpmath odefun) is the evidence for RR16M1.
  - In the ingoing chart, {ξ = 2z₀, C = 4m} is invariant, with G = 0 and H_Gξ = 0, and the future ṙ there is 2 − 4m r⁻².
  - On {r > r_h}, the same set is the branch fξ_s = z₀u.
  - Integrating backward from r = 0.8, inside r_h = 1 (m = 1), gives r → 1.41421356237 = r_ph with ξ_s → 0.
- **c05_constants.py** (fractions, sympy and sampling) checks the constants:
  - the ordering of the radii of def:s12-radii, exactly at r_♭ = ½R₁ and for sampled r_♭;
  - the bracket in lem:vi-a-1-1;
  - the bounds on the discriminant and on r₋;
  - the lower bound 3/4 for 𝒬;
  - 12·1.2 − 10 > 0;
  - the inequality eq:vi-b1-3-1, with no violation in 20000 samples.
- **c06_tstar_branch.py** (sympy) checks the repair of RR16M1.
  - On {r < 2R₁}, F′ = 2 − f⁻¹ and ξ_v = ξ_* + 2z₀.
  - On the branch fξ_s = z₀u, ξ_* = 0.
  - On {ξ_v = 2z₀, C = 4m}, G = H_Gξ = 0 and H_G r = 2z₀u.
  - The geodesic flow on {C = 4m} has one common period, which is the point of RR16n3.
- **mk_patches.py** builds patches.json from the chapter, which it only reads. It checks that the chapter's md5 is unchanged, that each old occurs exactly once, and that no touched line of the patched text is longer than 120 characters.

## Counts

| Grade | Count |
|---|---|
| M | 1 |
| m | 0 |
| n | 3 |

## Findings

### RR16M1 (M): the statement of prop:vi-a-5-1 misidentifies Γ̄_u, which also reaches inside the horizon

**Where:** 31-s12-mp-dynamics.md:398, with :412 and :458.

**Text, quoted exactly:**

- :397–398: "(H8) (a) and (b) hold at b₀ for z₀ ∈ {1, −1}, with
  Γ̄_u = {φ_u = 0} ∩ Σ^s ∩ {r > r_h}, Γ̄_s = {φ_s = 0} ∩ Σ^s ∩ {r > r_h}, and every neighbourhood O ⊂ {r > r_h} of Γ."
- :412: "Inside the horizon no curve tends to Γ, as shown below."
- :458: "(b) Γ̄_u is the union of Γ and the two branches of {φ_u = 0}, on each of which r is monotone."

**What is wrong.** Γ̄_u is the global backward trapped set of (H8), 21-s02-spectral-high.md:159–161: "the set of points of Σ_(z_0) whose maximal integral curve of the future field tends to Γ as t → −∞". Σ_(z₀) runs over T*{r > r₀ − 2δ₀}, so it reaches inside the horizon.

1. **The inner branch is ingoing.** Take the branch of {φ_u = 0} on which r_h < r < r_ph. There fξ_s = z₀u with u < 0, and ṙ = 2z₀fξ_s = 2u < 0.
2. **It is the regular root at C = 4m.** In the ingoing variables of the proof's horizon paragraph (:419–421), this branch is the regular root at C = 4m, which is ξ = 2z₀ for every r.
3. **It is invariant and reaches the interior.** That set is invariant: G^(0)_(z₀) = 4f − 4 + 4m r⁻² = 0 and H_(G^(0)_(z₀))ξ = 8m r⁻³ − f′ξ² = 0. By the proof's own horizon paragraph, the regular root crosses ℋ inward in finite parameter. So the curve continues to r < r_h.
4. **Its interior points are backward trapped.** Every point of this curve inside the horizon tends to Γ as t → −∞. So Γ̄_u ∩ {r ≤ r_h} = {ξ_* = 0, C = 4m} ∩ {r ≤ r_h}, which is not empty. The equality ξ_* = ξ_v − 2z₀ holds because ψ′ = 1 and T_m′ = 0 on {r < 2R₁}.
5. **Nothing else inside is backward trapped.** Conversely, an interior curve that tends to Γ backward must cross ℋ, so it lies on the regular root. Outside, it lies on this branch.
6. **Where the text goes wrong.** The equality stated for Γ̄_u is false. The sentence at :412 is true only forward, and the union at :458 omits the interior continuation.
7. **Γ̄_s is correct.** Inside the horizon, ṙ < 0 forward, so no curve tends forward to Γ.

**What is unaffected.**

- (H8) (a) is phrased with the global Γ̄_u, and the argument proves it correctly for that set. The closing sentence at :433–434 and the uniformity argument at :436–456 read correctly with the true Γ̄_u.
- (H8) (b) concerns only O ⊂ {r > r_h}.
- No other chapter uses the identification: 21-s02:1803–1810 and 24-s05:422 and :467–478 use Γ̄_u through the definition in (H8).
- The corresponding statement near b₀ (prop:vi-b1-4-1) does not repeat the error.

The grade is M because the statement of a proposition is false as written. No later result changes.

**Evidence:** checks/c04_gammabar_u_interior.py and checks/c06_tstar_branch.py. A backward integration from r = 0.8 with m = 1, inside r_h = 1, reaches r = 1.41421356237 = r_ph with ξ_v ≡ 2 and ξ_s → 0 (−4.8·10⁻¹³ at parameter −10).

**Repair (local; patches RR16M1a–d):**

- **:398** →
  "Γ̄_u ∩ {r > r_h} = {φ_u = 0} ∩ Σ^s ∩ {r > r_h}, Γ̄_s = {φ_s = 0} ∩ Σ^s ∩ {r > r_h}, and every neighbourhood
  O ⊂ {r > r_h} of Γ. Inside the horizon Γ̄_u ∩ {r ≤ r_h} = {ξ_* = 0, C = 4m} ∩ {r ≤ r_h}: the branch of {φ_u = 0}
  on which r < r_ph crosses ℋ and continues there."
- **:412**: "Inside the horizon no curve tends to Γ, as shown below." → "Inside the horizon no curve tends to Γ forward, and
  backward only the continuation of the inner branch of {φ_u = 0} does, as shown below."
- **:427**: after "in finite parameter.", insert the invariance computation above. Then add: "A curve inside that tends to Γ backward crosses ℋ, hence on the regular root, and outside lies on that branch; so Γ̄_u ∩ {r ≤ r_h} = {ξ_* = 0, C = 4m} ∩ {r ≤ r_h}."
- **:458**: "(b) Γ̄_u is the union of Γ and the two branches of {φ_u = 0}, on each of which r is monotone. So" → "(b) Γ̄_u is the union of Γ, the two branches of {φ_u = 0} and the continuation of the inner one inside ℋ, on each
  of which r is monotone. So"

### RR16n1 (n): ρ := |x| clashes with ρ = r⁻¹ in the same lemma

**Where:** 31-s12-mp-dynamics.md:241, inside the proof of lem:vi-a-1-1.

**Text, quoted exactly:** "χ_∞(ρ)(8m₀ρ⁻² − 2m(ρ² − m)⁻¹), ρ := |x| ([[eq:iii-b-3-3]], [[eq:iii-b-3-6]])."

**What is wrong.** The same lemma and proof use ρ²C^∞(X̄) at :233, :253 and :255, where ρ = r⁻¹ is the boundary-defining function of (K1). Reading :253–255 with ρ := |x| would turn decay into growth. Context resolves it, and no conclusion changes.

**Repair (patch RR16n1):** write |x| for ρ in lines 241–243 and drop ", ρ := |x|". The four new lines are in patches.json.

### RR16n2 (n): ε_Γ is not bounded by ε_H, yet the results built on it speak of g̃_b

**Where:** 31-s12-mp-dynamics.md:838.

**Text, quoted exactly:** "There is ε_Γ ∈ (0, ε_R] such that for |b − b₀| < ε_Γ:"

**What is wrong.**

- Three results are stated for g̃_b = Ψ_b^* g_b when |b − b₀| < ε_Γ, ε_K or ε₈: prop:vi-b1-2-2 (d) at :871, prop:vi-b1-3-4 at :1014 and prop:vi-b1-4-1 at :1052.
- But Ψ_b, and with it g̃_b, is defined only when |b − b₀| < ε_H (lem:vi-b-1-2, :583–584).
- ε_R comes from lem:vi-b1-1-1 and has no relation to ε_H.
- The theorem takes ε_VI := min(ε₁/2, ε₈) with ε₁ ≤ ε_H (:631, :1146), so no conclusion changes.

**Repair (patch RR16n2):** "(0, ε_R]" → "(0, min(ε_R, ε_H)]", with lines 838–840 reflowed.

### RR16n3 (n): periodic orbits alone do not bound the derivative of the flow

**Where:** 31-s12-mp-dynamics.md:366.

**Text, quoted exactly:** "Its orbits are periodic, so De^(s𝖵_s)|_(TΓ) is bounded uniformly in s"

**What is wrong.** A flow whose orbits are all periodic, but with periods that vary, shears, and its derivative grows linearly in s. The bound holds here for a reason the text omits. On Γ, |η|² = 4m is fixed, so every orbit of the round 𝕊³ geodesic flow has the same period, π/(2m^(1/2)) for H_C (c06). Some time-T map is therefore the identity on Γ.

**Repair (patch RR16n3):** "Its orbits are periodic, so" → "Its orbits are closed with one common period, as |η| is fixed on Γ, so the flow on Γ is periodic and", with lines 366–367 reflowed.

## Hardest steps checked and found right

- **Tangherlini dynamics:**
  - The exact rates of eq:vi-a-3-2 on all of Σ^s, the computation of H(fξ), Hφ₁ and Hφ₂, and ν on Γ.
  - The bracket {φ_u, φ_s} > 0, and prop:np-10-17-ii (c)–(d) and prop:np-10-19-ii.
  - 𝖧q = 2q(f′ − 2r⁻³q), which gives (H3) with β₀ = 2m^(−1/2), β = m^(1/2) and c = β₀.
- **The time function and decay:**
  - lem:vi-a-0-1, with G(dt_s, dt_*) = −f⁻¹.
  - β ∈ (−1, 1] in lem:vi-a-1-1 through T_m and ψ, the bracket bound 20m₀² − 12m₀², and the decay g_b − ḡ ∈ ρ²C^∞(X̄).
  - eq:s12-shift: F′ = 1 + m(r² − m)⁻¹ − 8m r⁻².
- **(H8) at b₀:** the three cases outside the horizon, the convergence at infinity to R_out and R_(z₀,in), and the roots at the horizon. Also the uniformity: 𝒜_out and 𝒜_in with the bounds |ξ_*| ≤ c₁(C + 1)r⁻², the invariance argument, 𝒰_H being backward invariant with exponential decay at a rate near β₀, and the covering argument.
- **The escape function**, lem:vi-a-5-2.
- **The horizon near b₀:**
  - the bounds on the discriminant and on r₋;
  - the identity eq:vi-b-1-2 that makes the horizon null;
  - lem:vi-b-1-2, the diffeomorphism Ψ_b that fixes the horizon;
  - (H3) and (H4) near b₀, including 𝖧_b r ≤ −½c′ by uniform continuity.
- **Separation near b₀:**
  - lem:s12-spheroidal (a)–(d), and lem:vi-b1-0-1 (a)–(d), including the frame formulas for 𝒯, 𝔎 and η(Y_rω);
  - 𝒫 = uΠℛ and 𝒬, and the constants of the convexity perturbation in lem:vi-b1-1-1;
  - the compactness in cor:vi-b1-1-2.
- **The trapped set near b₀:**
  - lem:vi-b1-2-1 at b₀: r_c² = C/2, ℛ_c = C(m₀ − C/4), 𝒮 = (r + r_c)²;
  - prop:vi-b1-2-2: the rates, the independence of dφ₊, dφ₋ and dℛ_c, the bracket 2α√𝒮, and ν at b₀.
- **The flow on Γ_b:**
  - lem:vi-b1-3-1;
  - lem:vi-b1-3-2: the singular sets Z₁ (2-tori) and Z₂, Z₂′ (circles), the singular levels, [X₀, Y_i] ∈ span X_j on the regular orbits, and the oscillators;
  - the reparametrisation in lem:vi-b1-3-3, and the contraction argument for the splitting in prop:vi-b1-3-4.
- **(H8) near b₀ and the theorem:**
  - prop:vi-b1-4-1: the limit sets at the horizon, the Lyapunov function L = q + (8c/β₀)ρ_∞ with 𝖧L ≥ ⅛β₀L, and dr timelike inside;
  - the choice of ε_VI in thm:vi-b1-5-1.

No lines were left unread.
