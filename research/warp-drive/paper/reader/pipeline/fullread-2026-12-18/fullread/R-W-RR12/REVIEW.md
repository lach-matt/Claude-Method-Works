# R-W-RR12: reading of the written repair of RR12-M1

Reader: independent reader of W-RR12, under BRIEF-RW12 (md5 fd8a415f) and BRIEF-RR2 (md5 aa9d85e7). Started
2026-12-18 07:28 UTC; this file was written at 08:00 UTC.

Inputs, all with the md5 the brief gives: RR12/patches.final.json (91d4e7cb), W-RR12/REPAIR.md (bde2df6f) and
W-RR12/patches.json (ce6039d3). The chapters were read in place and never written: 27-s08-iota-normal.md (b3c0e027),
20-s01-spectral-bounded.md (37499aa4) and 21-s02-spectral-high.md (e45967d8). The parts of s05, s09, s16, s19, s27
and Chapter 71 that the use-sites need were read too. Only the writer's c03 check was read, and none of the writer's
checks was run.

Grades are those of BRIEF-RR2: M breaks a proof or a statement; m is wrong as written but breaks no result; n is a
slip.

## 1. The gap

**CONFIRMED.**

The admissibility used for 𝖻_± gives the sign of 𝖧𝖻 on the characteristic set only: def:ii-c-2-4 (1) on ∂Σ^±, and
prop:ii-c-5-1 (2) on ∂Σ^± over Ω_*. The old prop:ii-f-2-5 asked for it on a neighbourhood U_0 of γ, and the
logarithm in (D7) needs it on the whole support of the commutant. The old text also had no step for ρ_sf > 0: the
f ≤ Cρ device of s02 exists there only for the decay order. Only s02 (sec:i-b-1-4) asks for a neighbourhood, and its
remark at lines 874–877 says that this is needed.

I recomputed by my own route rather than rerunning c03. In checks/c01_field_canonical.py I derived the field from
the canonical Hamilton field in (R, ω; ζ_R, ζ_ω), with ξ = hRζ_R/(h+R), η = hζ_ω/(h+R), rescaled by ρ′ = h/(h+R),
and took the limit ĥ → 0. That reproduces eq:ii-f-3-12 at t = 1, and for t = Re z⁻¹ it gives the same form with t on
the σ(𝒜) part. The field is linear in t, annihilates p_t and is tangent to sf. A negative control is included.

In checks/c02_gap_examples.py I used orders of my own:

- **P at z = 1.** If b_0 is monotone near o_sf, so is b_k := b_0 + kRp̂, where p̂ = 2ξ + (1+2R)ξ² + |η|². It meets
  every admissibility condition that b_0 meets, because 𝖧(Rp̂) = 0 on Σ_1. But 𝖧b_k > 0 at points off Σ_1
  arbitrarily near o_sf: the value is 4.0·10⁻³ at R = 1, ξ = 10⁻³, η = 0, and the same happens for every
  admissible b_0. So the old hypothesis is not implied by admissibility. The repaired condition holds exactly, since
  𝖧b_k − g p̂ = 𝖧b_0 with g = 2kR(1 + (1+2R)ξ).
- **P̃ at z = 1 + i**, where t = ℓ = ½, so ℓ is not O(h). Take b_0 = ξ + (4/5)Rξ² + (3/5)|η|². It decreases strictly
  to second order near o_sf for z = 1, both on Σ_1 and off it. Under the z = 1 + i field, however, its Rξ²
  coefficient is (8/5 − 2t)R > 0, so the old hypothesis fails for P̃ even with an order that is strictly monotone
  for P. The difference ℓr is r = −y𝖧_A b_0. It vanishes on o_sf and is a combination of the fibre-linear functions
  with polynomial coefficients, which is form (B).

The negative controls are that −b_0 increases on Σ_1, and that at t = 1 the coefficient is negative. The writer's
two issues are confirmed: monotone on Σ does not give monotone off Σ, and the field of P̃ is not the field for which
𝖻_+ is admissible.

## 2. The repaired statement and proof of prop:ii-f-2-5

**(a) The f ≤ Cρ_sf device: CONFIRMED.**

f_z is smooth near Ū_0, and f_z ≤ 0 on U_0 ⊂ sf, so f_z ≤ C_fρ_sf on Ū_1. Then
κ_b = 2χ̃(C_fρ_sf − f_z) log ρ_sf⁻¹ ≥ 0 has the logarithmic growth that lem:ii-f-2-2 (e) (lem:i-b-2-12) allows, and
the remainder 2χ̃C_fρ_sf log ρ_sf⁻¹ ≤ 2C_f/e is part of β. Only the values of g_z and r_z near sf matter, so any
smooth extension off sf will do.

**(b) The g-part T: CONFIRMED WITH CHANGES (n).**

- q = 2w_(2𝐨)w_𝐦⁻¹φ²g log ρ_sf⁻¹ lies in S^(2𝐨−𝐦+ϵ𝐞), and the principal symbol of T is q Re(λ𝐠), which is exactly
  the g-part of the log term.
- Op(q)* maps H^(𝐨−(1−ϵ)𝐞) to H^(−𝐨+𝐦−𝐞), the dual of the space of the G𝐏u norm. The cost is ‖Gu‖ at
  𝐨 − (1−ϵ)𝐞 ≤ 𝐨 − ½𝐞 for ϵ ≤ ½, which lies below the 𝐨 − ¼𝐞 of each iteration step. checks/c03_absorption.py
  verifies this exactly, with a control at ϵ = ¾.
- For u ∈ C_c^∞ there is no limiting issue.
- The one gap in the wording: lem:i-b-3-3 has no slot for T. Its J must have WF′ in Ell(P), and T is microsupported
  on Σ. So "T enters the decomposition beside −B*B" leaves the reader to carry ⟨Tu, u⟩ through the identity for
  ‖Bu‖². The amended W-RR12-3 says so in one clause.

**(c) The r-part: CONFIRMED WITH CHANGES (n).**

- **|ℓ| ≤ Ch case.** 2|ℓ||r| log ρ_sf⁻¹ ≤ 4C|r|ρ_sf log ρ_sf⁻¹, which is bounded, so it goes into β.
- **Case (B), the symbol.** With σ(D_j) = i d_j and d_j real, the principal symbol of 2ℓ Re (D_jǍ)*M̃_(jk)W_kǍ is
  2ℓǎ² Σ d_j M̃_(jk) Im σ(W_k). This needs M̃ to be real. A complex Hermitian M̃, which (B) of prop:ii-f-2-4 alone
  permits, gives Σ d_j Re(−iM̃_(jk)σ(W_k)) and makes the r_z of the condition non-real (c03, item 3, with a
  control). The application has M̃ = diag((1+2R)ρ_cf⁻², ρ_cf⁻², …), so nothing breaks, but the statement should say
  "M̃ real and scalar".
- **Case (B), the Cauchy–Schwarz step.** 2ℓ Re⟨M̃X, Y⟩ ≤ ℓ⟨M̃X, X⟩ + ℓ⟨M̃Y, Y⟩ needs M̃ ≥ 0 pointwise and ℓ ≥ 0.
  Case (B) has both, by (D3) and since Im z ≥ 0 there (c03, item 4, with an indefinite-M̃ control).
- **The absorbing term.** ⟨F_Bu, u⟩ ≥ 2ℓΣ⟨M̃W_kǍu, W_jǍu⟩ holds because 𝒜_0 ≥ 0 and the coefficients of 𝒜_1 vanish
  near the base of Ū_0, so half of F_B is left with its sign.
- **The orders.** D_j has order −(1−ϵ)𝐞 over the compact interior at finite frequencies, T_r has sf order 2𝖻 + ϵ,
  and R_D has sf order 2𝖻 − 1 + 2ϵ, which lies inside 2𝐨 − ½𝐞 for ϵ ≤ ¼ (c03, item 1).
- **Where M̃ ≥ 0 is used.** It is available everywhere it is used: in lem:ii-f-3-2 (c), M̃ is diagonal and positive.
  In prop:ii-f-4-3 Step 1 the system acts componentwise, so the form is M̃ ⊗ Id on 𝔢^(⊕7^k), and it is ≥ 0
  pointwise.

## 3. lem:ii-f-3-4 (c) and (e), and the adjoint in prop:ii-f-3-1

**CONFIRMED.**

- **The defining function.** Over sf at finite frequencies, G_(ι,1) is in each fibre a nonzero linear form plus a
  positive definite form. Its fibre differential vanishes only at the minimum, where it is negative: −1/(1+2R) near
  F_K, at ξ = −1/(1+2R), η = 0. So p̂ = w_𝐦⁻¹G_(ι,1) defines Σ_1.
- **Hadamard's lemma.** It gives 𝖧𝖻_+ ≤ g p̂ near Σ_1 for P, with λ = 1 and r = 0, because Re G_(ι,z) = G_(ι,1).
- **P̃.** Re z⁻¹ − 1 = −yℓ and Re(z·z⁻¹G_(ι,z)) = G_(ι,1). These give λ_z = z and r_z = −y w_(𝐦−𝐞)⁻¹H_(σ(𝒜))𝖻_+. The
  Hamilton field of the fibre-quadratic σ(𝒜) vanishes on o_sf, the Im σ(W_k) span the fibre-linear functions over
  the interior, and M̃ is invertible, so the coefficients are c_j = a_j/M̃_jj, which is form (B). For Im z < 0,
  |ℓ| ≤ Ch admits any r_z.
- **Restriction to compact subsets of (ι⁺)°.** This costs nothing: the ends of o_sf are covered by (R2) and (R4) on
  neighbourhoods of the radial sets, as in steps (5)–(7) of (d).
- **(e).** For y ∈ [ν, 1] it is the same with form (B).
- **The adjoint.** Re 𝐏* = Re 𝐏, so the field is the same. ε_♭ changes sign with ℓ unchanged, so ε_♭ς = 1 still
  holds. The dual order gives −𝖧(−𝖻 − 1) = 𝖧𝖻, and Re(λ̄ḡ) = Re(λg).

## 4. Later uses

The new hypothesis contains the old one (g = r = 0). The added requirement that U_0 have compact closure at finite
frequencies costs nothing, since every γ in the uses lies at finite frequencies and U_0 may be shrunk.

| Use | Verdict | Why |
|---|---|---|
| prop:ii-f-2-5 (s08 962–989, 1247) | CONFIRMED | Uses in (c), (e), prop:ii-f-3-1 and prop:ii-f-4-3. Sections 2 and 3 above. |
| prop:ii-f-2-5 (s16 851–904) | CONFIRMED | The 𝖻 of lem:iii-g-4-2 is monotone on a neighbourhood of Σ for the z = ±1 field, so g = 0 is allowed. For z⁻¹P with z ∈ 𝒵_h, \|ℓ\| ≤ C_ϰh, so any r_z is allowed. The old text left the O(h) field difference uncovered; the repaired one covers it. |
| lem:ii-f-3-4 (s08 1045, 1098, 1244; s16 900) | CONFIRMED | Statement unchanged; proof as in section 3. |
| prop:ii-f-3-1 (s08 1098–1272, 1551; s19 1017) | CONFIRMED, given section 5 | The statement is unchanged. At s08:1551, z = i with the constant 𝖻_mid. Through lem:ii-f-3-5 it needs the s01 repair of section 5. |
| prop:ii-f-4-3 (s08 1239; s09 202) | CONFIRMED | Componentwise M̃ ⊗ Id ≥ 0; statement unchanged. |
| prop:ii-f-6-2 (s08 1138; s09; s19 1018–1022) | CONFIRMED | Statement unchanged; it rests on prop:ii-f-3-1. |
| thm:ii-f-8-1 (s09; s19; Ch71 1186) | CONFIRMED | Statement unchanged. |
| lem:iii-g-4-5 (s16 894, 918; s27 1926) | CONFIRMED | s27 cites it only for tf-admissibility. |
| prop:iii-g-4-6 (s16 760, 957–979) | CONFIRMED | Its steps (2), (5) and (6) are covered as in the s16 row above. |

## 5. The s01 gap

**REAL, grade M. Patched: RW12-s01-1 to RW12-s01-3.**

prop:i-a-5-2 (d) asks for 𝖧_f𝗄_F ≤ 0 "near γ", and the proof needs it on the flow box O. If 𝖧_f𝗄 > 0 there,
Λ_ϱ = 2(𝖧_f𝗄) log ϱ → −∞, Q_ε ≥ C_z fails and the square root is lost. (O2), however, gives the sign on Σ^∂_(σ₀)
only, and the proof of thm:i-a-7-2 (1), step (D), says only "the order monotone by (O2)". So that theorem is not
proved for the orders it is stated for.

c02 (C2) gives an example. Take any (O2) order 𝗋_0 and set 𝗋_k := 𝗋_0 + kξg_(σ₀). Then 𝖧𝗋_k = 𝖧𝗋_0 + 2k|η|²g_(σ₀),
which equals 𝖧𝗋_0 on Σ^∂ and is positive off it for k large. With 𝗋_0 = −ξ, k = 200 and g_(σ₀) = 1/100, the value
is 1/2.

The orders built in lem:i-a-7-1 are not affected: 𝖧ξ = 2|η|² and 𝖧(ξ² + |η|²) = −4σ₀|η|² on the whole face, so they
are monotone on {χ_c = 1} (c02 (C1)).

The gap is load-bearing for the repaired chain. W-RR12-1 restricts the orders paragraph to the characteristic set, so
the 𝗋 = 𝖻_♭|F_K of lem:ii-f-3-5 is known monotone on Σ ∩ F_K only. lem:ii-f-3-5 passes through thm:i-c-4-3 (1) to
thm:i-a-7-2 (1), step (D), and so to prop:i-a-5-2 (d). That chain carries it into prop:ii-f-3-1. Before W-RR12, the
chain rested on the claim, unproved for 𝖻_+, that the order is monotone over all of sf. s16 avoids the problem for
its own order by proving monotonicity on a neighbourhood ("as eq:i-b-4-4 requires").

The same device closes it, in three patches:

- **RW12-s01-1 (the statement).** (d) now allows the second form: the sign on F ∩ {p = 0} near γ, provided
  d(w⁻¹p)|_F ≠ 0 on γ.
- **RW12-s01-2 (the proof).**
  - Retract O onto {p̂ = 0}. Hadamard's lemma gives 𝖧_f𝗄 = f_− + g̃p̂ with f_− ≤ 0, and f_− replaces 𝖧_f𝗄 in Q_ε.
  - The rest is the principal symbol of T_ε = ½(Op(q_ε)P + adjoint), with q_ε = 2μǎ_ε²g̃w⁻¹ log ϱ⁻¹ ∈ S^(2𝐬−𝐦+δ𝟏).
    The imaginary part only adds the lower-order commutator [Op(q_ε), P_I].
  - In Step 2 of lem:i-a-3-1, |⟨T_εv, v⟩| ≤ ‖ΦPu‖_(𝐬−𝐦+𝟏)‖Op(q_ε)^(∗h)v‖_(−𝐬+𝐦−𝟏). This is bounded by ‖GPu‖² and
    ‖v‖²_(𝐬−𝟏+δ𝟏) ≤ ‖v‖²_(𝐬−κ𝟏), which (e) with rem:i-a-3-3 already covers (c03, item 2).
  - The limit t → 0 is taken as in Step 1.
- **RW12-s01-3 (use (ii) of rem:i-a-5-2-uses).** It verifies dg_(σ₀) ≠ 0 on Σ^∂: the fibre gradient vanishes only
  at ξ = −σ₀, η = 0, where g_(σ₀) = −σ₀².

With (d) weakened, every other use of prop:i-a-5-2 holds unchanged:

- s01 (1297, 1310, and (B), (D), (D∗), (B∗) of thm:i-a-7-2);
- s03 391, 420, 470;
- s14 3254–3307;
- s16 338–505, where the orders are constant or monotone on a neighbourhood;
- s04's rem:ii-a1-hypotheses. It cites (d) as "the standard form", which remains the first alternative.

The c02 negative control shows that the device needs dp ≠ 0: for f = ξ − a and p = (ξ − a)², f/p is unbounded.

**The s02 remark at lines 874–877: CONFLICTS IN WORDING, grade n. Patched: RW12-s02-1.**

As a remark about the scheme of s02 it is true. But "could not be absorbed" is now false as a mathematical
statement, since s08 (repaired) and s01 (patched) absorb exactly such values when they are bounded by a multiple of
the symbol. RW12-s02-1 adds "by the commutator alone (one bounded by a multiple of the symbol of P can be, through P
itself, as in the proof of [[prop:i-a-5-2]])". No result depends on the remark, and the conflict does not touch the
substance of W-RR12.

## 6. Patches and the checks on the copy

R-W-RR12/patches.final.json holds 10 patches, applied after RR12/patches.final.json:

- **W-RR12-4, -5, -6:** unchanged.
- **W-RR12-1, amended (n):** "(off it nothing is assumed)" becomes "(off it no sign is assumed)". "Nothing" also
  disclaims the constancy near the radial sets and the thresholds that the same sentence goes on to state.
- **W-RR12-2, amended (n):** "M̃ scalar" becomes "M̃ real and scalar". Two lines are rewrapped.
- **W-RR12-3, amended (n):** T is carried as a further term of the identity for ‖Bu‖² in lem:i-b-3-3.
- **New:** RW12-s01-1, RW12-s01-2 and RW12-s01-3 (M), and RW12-s02-1 (n).

I applied RR12/patches.final.json (8 patches) and then this set (10) to a scratch copy (R-W-RR12/work/tmpP: chapters/,
assemble.py, lint.py, STYLE.md, OUTLINE.md). I removed the copy after the run; checks/apply_final.py rebuilds it.
The results:

- All 18 applied, each old string occurring exactly once at its turn.
- No created line is over 120 characters, no created wrapped line starts with "|", and no created line names a file
  or program. checks/apply_final.py tests this, with negative controls.
- `python3 assemble.py --check` gives "labels 5511, computations cited 0, problems 0".
- `python3 lint.py --chapters` gives "62 file(s), 5511 label(s) defined, 0 hit(s)". Both were run with python3.11.
- The chapters in P are unchanged (md5 as above).

I read the patched prop:ii-f-2-5 together with RR12-m3a, which sits next to it. They are consistent. The only side
effect is that m3a's "U_0 being taken at finite frequencies" is now redundant with W-RR12-2, which is harmless.

## Checks (checks/, python3 3.13 with sympy 1.14 unless noted)

- **c01_field_canonical.py:** the field from canonical coordinates. 9 PASS, with a negative control.
- **c02_gap_examples.py:** the gap for P and P̃, the s01 gap, and dg ≠ 0. All PASS, with negative controls.
- **c03_absorption.py:** the order bookkeeping for s08 and s01, why M̃ must be real, and the Cauchy–Schwarz step.
  Stdlib only. 14 PASS, with controls.
- **build_final.py** builds the patch set; **apply_final.py** applies and checks it (python3.11).

## Not examined (outside the brief; for the coordinator)

s04 rem:ii-a1-hypotheses says that thm:ii-a1-5-4 asks for 𝖧𝗌 ≤ 0 on a neighbourhood in phase space. The admissible 𝗌
of def:ii-c-2-4 (1) and prop:ii-c-5-1 (2) has the sign on ∂Σ^± only. The uses with "𝖧𝗌 ≤ 0" in s06 (P1), s07 (722,
1287) and s09 (543, 615) may therefore carry the same kind of gap at fibre infinity, unless those orders are built
monotone on a neighbourhood, as s19:551 does for its own. I did not check this.

## Overall

**CONFIRMED WITH CHANGES.**

- **Within s08 the repair is correct.** The weakened hypothesis is proved by the three devices, it is verified where
  used, and every later use still holds.
- **It is complete only with the s01 patch.** W-RR12-1 makes the s01 gap load-bearing, through lem:ii-f-3-5, and the
  writer reported that gap without patching it.
- **New findings by grade:** M 1 (the s01 gap, RW12-s01-1 to -3), m 0, n 4 (W-RR12-1, -2, -3 wording; RW12-s02-1).

Confidence: high (about 85%) on sections 1–4. About 75% on the s01 patch, whose proof paragraph modifies a
one-step lemma from inside a proposition, as W-RR12-3 does for s08.
