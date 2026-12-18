# RR08: findings

**Unit.** RR08, Ch 14: the standard estimates on the compactified spacetime, from the opening of the standard-estimates
section through the end of prop:ii-a-9-9.

**File.** P/chapters/23-s04-compactified.md, md5 498bf0726d3a50379d0ffb38d01b3489, lines 1415–2773 as listed in
UNITS.tsv. The file has 2772 lines, so the unit runs to its last line, 2772. Every line of 1415–2772 was read in order.

**Read only to check citations.** 23-s04-compactified.md lines 310–490 ((S1)–(S15)), 674–720 (eq:ii-a-4-1,
lem:ii-a-4-1) and 1042–1414 (sec:ii-a-8, the rules (R1)–(R3), lem:ii-a-8-2 to lem:ii-a-8-8). 20-s01-spectral-bounded.md
lines 560–640 (lem:i-a-3-2, def:i-a-cutoff, eq:i-a-3-6). 71-explicit-constants.md lines 940–1010 (prop:fwd-calculus).
25-s06-regularity.md lines 165–215, to see the later uses of lem:ii-a1-4-1 and lem:ii-a1-4-2. STYLE.md. I read no
notes, proofs, STATUS, OPEN-WORK or earlier reading, and used no pipeline program.

**Start.** Fri Dec 18 06:03:29 UTC 2026. **End.** Fri Dec 18 06:36:29 UTC 2026 (both `date -u`). An earlier
referee's directory for RR08 did not exist, so there was no partial work to reuse.

**Checked by computation.** All scripts are in checks/, run with python3 (sympy 1.14.0) and stdlib Fraction. Every
script ends with ALL PASS.
- c1_operator_identities.py (sympy noncommutative algebra, exact Gaussian-integer matrices, concrete differential
  operators on R²):
  - eq:ii-a1-4-1, and the failure of the pairing identity with Ǎ² in place of Ǎ*Ǎ;
  - the L_I identities of prop:ii-a1-5-3;
  - the Step 0 and Step 1 identities of lem:ii-a1-4-1;
  - the splitting identity in the proof of prop:ii-a1-2-4 (e), for J ≤ 4;
  - eq:ii-a-9-4 and eq:ii-a-9-5, for N ≤ 5;
  - [a_qP_q, V_j] in prop:ii-a-9-2;
  - the expansion of ad_(V_S)(ℓA) in prop:ii-a-9-8, for |S| ≤ 3 in every order;
  - eq:ii-a-9-11.
- c2_symbol_identities.py (sympy):
  - eq:ii-a1-2-1;
  - ρ_∞∂τ_t and 1 − τ_t ≤ min(1, Ktρ⁻¹) ≤ K(tρ⁻¹)^δ in lem:ii-a1-2-3, the inequality on an exact grid;
  - the Beta integrals and exponents of lem:ii-a1-2-5 (ii), for k ≤ 5;
  - its sharpness example, ∂_x²Q^(1/2) = c^(−1/2)⟨log ρ⟩^(1+2ν), and the τ-derivative through yf′(y);
  - in prop:ii-a1-5-3:
    - 𝖧_f(ǎ_ε²) with Q_ε and 𝗄_ε;
    - μ𝖧_f(ǎ²) = −b² − b_e² + e² and ǎ = zb;
    - μρ^(−2𝗄) = ρ^(−2𝗌), b_0⁻¹ on U′, ∂_z(χ_s²) and ∂_z(χ_e²);
    - the rescaling 2^(∓1/2) and the absorption of the L_I term.
- c3_margins_and_indices.py (exact rationals and integers, enumerated):
  - the support and uniformity margins of prop:ii-a1-5-3 (17δ/16, 7δ/16, 3δ_1/2, δ/8 and δ/16);
  - 𝗌_j − 1/2 + δ_0 ≤ 𝗌_(j−1), K ≥ K′ + sup|𝗌| + 1, and κ = τ/J < 1/4 for thm:ii-a1-5-4's τ and J;
  - the orders in the proof of prop:ii-a1-2-4 (e), and M = 200Θ + 98 = 𝔐(Θ) − 2;
  - the interpolation exponents of lem:ii-a-9-5;
  - the thresholds d_1, d̃ of prop:ii-a-9-6, with every index claim of its case k > d̃ over a range;
  - the index bookkeeping of prop:ii-a-9-8 (d = d̃ + 1) and prop:ii-a-9-9 (d = d̃ + 2).
- c4_make_patches.py writes and checks patches.json. Each old occurs once, and every patched line has at most 120
  characters. With --preview it writes the patched text to checks/patched-preview.md, never into the repository.

**Counts.** M: 1. m: 2. n: 3.

---

## RR08-M1 (M): lem:ii-a1-4-2 is false as stated, because no hypothesis puts supp b_ε where φ_0 = 1

**Where.** 23-s04-compactified.md:1965–1970 (statement) and :1985 (proof).

**Text as it stands.** The statement, lines 1967–1970:

> hypotheses of [[lem:ii-a1-4-1]] hold for (𝗌′, κ), for some localisers Φ_0, Φ_E as there, with K_1, supp φ_0 and
> supp φ_E inside U (near fibre infinity), with e_ε and φ_E supported in a closed set K_E(U) whose intersection with
> fibre infinity lies in U ∖ Γ, and with b_0 elliptic of order 𝗌′ on an open neighbourhood U′ of Γ: b_0⁻¹ ∈
> C^((M))_ν S̃^(−𝗌′) on U′ near fibre infinity.

The proof, line 1985:

> As φ_0 = 1 on supp b ⊃ U′_j ⊃ supp χ̃, the identity qbφ_0 = χ̃a = a of symbols is exact

**What is wrong.**
- The parametrix step of the proof needs φ_0 = 1 on supp b (b := b_0^((j))). This makes B_0^((j)) = Op(b)Φ_0 elliptic
  on U′_j, and it makes qbφ_0 equal to χ̃a, so that ‖G_ju‖_(𝗌_j) ≤ C(‖B_0^((j))u‖ + ‖χu‖_(−N)).
- The hypotheses give φ_0 = 1 only near K_1 (lem:ii-a1-4-1, lines 1883–1884), and K_1 is a closed set that carries
  ǎ_ε (lines 1876–1877).
- Nothing places b_ε in K_1 or in {φ_0 = 1}. Item (ii) of lem:ii-a1-4-1 (line 1881) asks only ǎ_ε = z_εb_ε, and z_ε may
  vanish.
- The lemma then fails. A sign condition on 𝖧𝗌 enters it only through (iii), and (iii) can hold trivially.

**Evidence (counterexample to the statement).**

*Degenerate data.* For every κ, 𝗌′ and U take:
- ǎ_ε = e_ε = z_ε = 0, with K_1 = K_E(U) = ∅ and φ_0 = φ_E = 0;
- b_ε := χ_∞ρ_∞^(−𝗌′)φ_εg, with g ∈ C^∞ of the compactified bundle equal to 1 near Γ.

These data satisfy every hypothesis:
- (i) and (ii) of lem:ii-a1-4-1 hold, ǎ_ε = z_εb_ε included.
- Ǎ_ε = B_ε = E_ε = 0, so (iii) reads 0 ≤ C_0‖w‖².
- b_0 = χ_∞ρ_∞^(−𝗌′)g is elliptic of order 𝗌′ near Γ.
- The support clauses hold vacuously.

So the hypotheses of lem:ii-a1-4-2 hold for any L of the form [[eq:ii-a1-1-2]], any 𝗌 and any τ.

*An L that refutes it.* Take the model of rem:ii-a1-hypotheses:
- L = D_t in one unit cell, so m = 1 and 𝖧 = ∂_t.
- Γ = {α}, with α ∈ Char(L) = {τ = 0} over t = 0.
- 𝗌 = s_0 + t near the bicharacteristic of α, so that 𝖧𝗌 = 1 > 0 there.
- τ = 1, and U_0 inside {|t| < 1/2}.

*Why the conclusion fails.* Fix any U_* and any closed K_E^* missing Γ.
- K_E^* meets the bicharacteristic of α only in {t ≤ −η}, for some η ∈ (0, 1/2).
- Choose E elliptic on K_E^* with WF′(E) meeting that line only in {t < −3η/4}.
- Let u := χ_η(t)v(x), with:
  - χ_η = 0 for t ≤ −η and χ_η = 1 for t ≥ −η/2;
  - v ∈ H^(s_0−η/4), with wave front set the ray of α and v ∉ H^(s_0) there.

Then each term on the right is finite:
- Lu = −iχ_η′v lives where 𝗌 ≤ s_0 − η/2, so GLu ∈ H^(𝗌−m+1).
- E sees u only where 𝗌 < s_0 − 3η/4, so Eu ∈ H^𝗌.
- On U_0, 𝗌 − τ ≤ s_0 − 1/2, so Gu ∈ H^(𝗌−τ).
- χu ∈ H^(−N).

But Bu ∉ H^𝗌 for every B elliptic at α. So no U_*, K_E^* makes [[eq:ii-a1-4-5]] hold, and the lemma is false as
written. Its proof breaks exactly at the quoted line: here B_0^((j)) = 0.

**Consequences.** None downstream that I could find.
- The only application in this chapter is through prop:ii-a1-5-3. Its line 2138 states "The symbols ǎ_ε, b_ε and
  b_(e,ε) are supported in the closed set K_1", and its φ_0 = 1 near a larger box. So the missing hypothesis holds
  there, and thm:ii-a1-5-4 stands.
- The later re-use, lem:ii-d-2-2 in Ch 25, rests on lem:ii-d-2-3. That lemma's symbols b_ε are "all supported in K_1"
  (25-s06-regularity.md:202–204), so it appears to satisfy the hypothesis too. I did not check this beyond that line.

**Repair (local; in patches.json).**
- Line 1969:
  - old: "infinity lies in U ∖ Γ, and with b_0 elliptic of order 𝗌′ on an open"
  - new: "infinity lies in U ∖ Γ, with b_ε supported in K_1 for every ε, and with b_0 elliptic of order 𝗌′ on an open"
- Line 1985:
  - old: "As φ_0 = 1 on supp b ⊃ U′_j ⊃ supp χ̃, the identity"
  - new: "As φ_0 = 1 near K_1 ⊃ supp b ⊃ U′_j ⊃ supp χ̃, the identity"

With b_0 supported in K_1 and elliptic on U′, we get U′ ⊂ supp b_0 ⊂ K_1 ⊂ {φ_0 = 1}, and the quoted step is exact.

---

## RR08-m1 (m): lem:ii-a1-4-1, Step 1 claims convergence of the [L, Φ] part but proves only boundedness

**Where.** 23-s04-compactified.md:1924–1926.

**Text as it stands.**

> The first term tends to Ǎ_εLv in H^((1−m)/2): T_t → I strongly on H^(𝗌−m+1), applied to ΦLu; the part
> with [L, Φ]u is handled as in Step 0, uniformly in t, with Φ_0T_t(I − Φ) and Φ_0T_tL(I − Φ) in place of
> Φ_0(I − Φ) and Φ_0L(I − Φ) ([[prop:ii-a1-2-4]] (e) with the expressions T_t and T_tL, τ_t being bounded in S̃⁰).

**What is wrong.** The cited argument shows that Ǎ_εT_t[L, Φ]χu is bounded in H^((1−m)/2) uniformly in t. The text
claims that it tends to Ǎ_ε[L, Φ]χu, and this is not shown.

**Evidence.** The identity Op(ǎ)Φ_0T_t[L, Φ] = Op(ǎ)(Φ_0T_t(I − Φ))L − Op(ǎ)(Φ_0T_tL(I − Φ)) holds exactly (c1, (3b)).
The differences from t = 0 are Φ_0(T_t − I)(I − Φ) and Φ_0(T_t − I)L(I − Φ), with T_t − I = Op(τ_t − 1), since Op(1) = I.
- The bound of prop:ii-a1-2-4 (e) is multilinear in the symbols. It therefore bounds these differences, in every order,
  by C times the norm of τ_t − 1 in S̃^δ.
- That norm tends to 0 by lem:ii-a1-2-3 (b).

So the claim is true; only the sentence that proves it is missing. Alternatively, weak convergence, which the bound
plus convergence in 𝒟′ already gives, suffices for the pairing, as the text argues for the [L, T_t] term.

**Repair (local; in patches.json).** Line 1926:
- old: "τ_t being bounded in S̃⁰). For the second,"
- new: "τ_t being bounded in S̃⁰). It also converges: (e) for the expressions T_t − I = Op(τ_t − 1) and (T_t − I)L
  bounds the differences by the norm of τ_t − 1 in S̃^δ, which tends to 0 ([[lem:ii-a1-2-3]] (b)). For the
  second,"

The new text is wrapped at 120 characters.

---

## RR08-m2 (m): thm:ii-a1-5-4 omits the points of WF′(B) ∩ Char(L) that lie in Ell(E) and are stationary for 𝖧

**Where.** 23-s04-compactified.md:2249–2250.

**Text as it stands.**

> 𝖧 ≠ 0 along the backward curve, for a stationary point outside Ell(E) would never reach it.

**What is wrong.** The argument excludes 𝖧(α) = 0 only for α ∉ Ell(E). Suppose α ∈ WF′(B) ∩ Char(L) ∩ Ell(E) with
𝖧(α) = 0. Then t_α = 0, the "curve" is the single point α, and prop:ii-a1-5-3 does not apply, as it requires 𝖧_f ≠ 0
on its curve (line 2075). Nothing in the hypotheses (A) and (B) excludes such points.

**Evidence.** The case is closed by the elliptic estimate for E. For B_α ∈ C^∞_b Ψ⁰_e3b carried by χ, elliptic at α and
microsupported in Ell(E) ∩ Ell(G), lem:ii-a-8-4 (c) (line 1194, with A = E) gives
‖B_αu‖_𝗌 ≤ C(‖Eu‖_𝗌 + ‖χu‖_(−N)), in the strong sense. These B_α enter the compactness argument like the others, and
they do not depend on L, so the perturbation paragraph is unaffected.

**Repair (local; in patches.json).**
- old: "𝖧 ≠ 0 along the backward curve,\nfor a stationary point outside Ell(E) would never reach it."
- new: "If α ∈ Ell(E), then ‖B_αu‖_𝗌 ≤ C(‖Eu‖_𝗌 + ‖χu‖_(−N)) by [[lem:ii-a-8-4]] (c), for any B_α ∈ C^∞_b Ψ⁰_e3b
  carried by χ, elliptic at α and microsupported in Ell(E) ∩ Ell(G); so let α ∉ Ell(E). Then 𝖧 ≠ 0 along the
  backward curve, for a stationary point outside Ell(E) would never reach it."

The new text is wrapped at 120 characters.

---

## RR08-n1 (n): lem:ii-a1-4-2 "takes" δ_0, which its hypotheses fix, and the condition it imposes is not the one needed

**Where.** 23-s04-compactified.md:1997.

**Text as it stands.**

> Take δ_0 ≤ 1/4 − κ, which is positive as J > 4τ, so that 𝗌_j − 1/2 + δ_0 ≤ 𝗌_(j−1).

**What is wrong.**
- δ_0 ∈ (0, 1/4] belongs to the data of lem:ii-a1-4-1 (iii), which the hypotheses of lem:ii-a1-4-2 supply. The proof
  cannot choose it.
- The needed inequality is equivalent to δ_0 ≤ 1/2 − κ, because 𝗌_j = 𝗌_(j−1) + κ. This holds automatically for
  δ_0 ≤ 1/4 and κ < 1/4.
- No conclusion changes. In prop:ii-a1-5-3, δ_0 can be any small number anyway.

**Evidence.** c3, (2a): over a grid of δ_0 ∈ (0, 1/4] and κ ∈ (0, 1/4), the inequality always holds. 120 grid pairs
violate the printed choice δ_0 ≤ 1/4 − κ, yet all of them are admissible.

**Repair (local; in patches.json).**
- old: "Take δ_0 ≤ 1/4 − κ, which is positive as J > 4τ, so that 𝗌_j − 1/2 + δ_0 ≤ 𝗌_(j−1)."
- new: "As δ_0 ≤ 1/4 and κ < 1/4 (J > 4τ), 𝗌_j − 1/2 + δ_0 = 𝗌_(j−1) + κ + δ_0 − 1/2 ≤ 𝗌_(j−1)."

---

## RR08-n2 (n): prop:ii-a-9-6, the bound for χD^(k−j)u is false as written

**Where.** 23-s04-compactified.md:2593.

**Text as it stands.**

> Also ‖χD^(k−j)u‖_(H^(𝗌_0)) ≤ C‖χu‖_((𝗌_0;k−j)), as in [[prop:ii-a-9-1]].

**What is wrong.**
- For general u this fails. Take χ vanishing to infinite order at the edge of its support. Then
  χVu = V(χu) − (Vχ)u, and Vχ/χ is unbounded.
- prop:ii-a-9-1 does not do this with χ. It uses (R3) with the inner cut-off χ_1 = h_♭(χ).
- The bound needed, and true, is for the function after the proof's replacement of u by χu:
  ‖χD^(k−j)(χu)‖_(H^(𝗌_0)) ≤ ‖D^(k−j)(χu)‖_(H^(𝗌_0)) ≤ C‖χu‖_((𝗌_0;k−j)). This follows from the definition of the
  norm and from lem:ii-a-8-4 (a) for multiplication by χ.
- No conclusion changes.

**Repair (local; in patches.json).**
- old: "Also ‖χD^(k−j)u‖_(H^(𝗌_0)) ≤ C‖χu‖_((𝗌_0;k−j)), as in [[prop:ii-a-9-1]]."
- new: "Also ‖χD^(k−j)(χu)‖_(H^(𝗌_0)) ≤ C‖χu‖_((𝗌_0;k−j)), by [[lem:ii-a-8-4]] (a), u having been\nreplaced by χu."

---

## RR08-n3 (n): prop:ii-a1-5-3 uses δ for two different numbers, and "δ_0 := δ" is ambiguous

**Where.** 23-s04-compactified.md:2198. The other meaning of δ appears at :2092 and :2202.

**Text as it stands.**
- Line 2092: "Choose δ ≤ δ′/2 and δ_1 so small that". This δ is the size of the box.
- Lines 2132 and 2174: "for every δ > 0" and "R_2 has order 2𝗌 − 1 + δ". This δ is the loss in the calculus.
- Line 2198: "with δ_0 := δ."

**What is wrong.**
- lem:ii-a1-4-1 needs δ_0 ∈ (0, 1/4]. The intended δ is the loss in the orders of the remainders, which can be taken
  in (0, 1/4] because the bounds hold for every δ > 0.
- A reader who takes the δ fixed at line 2092 gets δ_0 = the box size. Nothing makes that at most 1/4, and it is
  shrunk "for each U" (line 2202).
- No conclusion changes. The index M of prop:ii-a1-2-4 does not depend on δ, by prop:fwd-calculus.

**Repair (local; in patches.json).**
- old: "with δ_0 := δ. The other hypotheses of [[lem:ii-a1-4-1]]\nhold by the construction, …"
- new: "with δ_0 := δ; this δ is the loss in the orders of the remainders above, taken in (0, 1/4], not the size δ of the
  box. The other hypotheses of [[lem:ii-a1-4-1]] hold by the construction, …"

The new text is rewrapped at 120 characters. The exact strings are in patches.json.

---

## Hardest steps checked and found right

1. **prop:ii-a1-2-4 (e).**
   - The splitting B_1TB_2 = Σ_(j<J)(B_1(I − Y)T_jB_2 + B_1T_jYB_2) + B_1T_JB_2 (c1).
   - The order claims with J = ⌈sup μ⌉ + N + 1 and 𝗍′ = 𝗍 + N + ⌈sup μ⌉ + 1 (c3).
   - M = 200Θ + 98 against prop:fwd-calculus (𝔐 = 200T + 100; (e) for N ≤ T; μ in [−6T − 3, 6T + 3]).
2. **lem:ii-a1-2-5 (ii).**
   - The index ν + 1 through the Stieltjes formulas.
   - The Beta-integral exponents ∓1/2 − k.
   - The sharpness example; it does satisfy (ii) with index ν, because yf′(y) is bounded (c2).
3. **prop:ii-a1-5-3, the commutant.**
   - 𝖧_f(ǎ_ε²) with Q_ε.
   - The global positivity Q̃_ε ≥ C_z obtained through ζ.
   - The exact identities μ𝖧_f(ǎ²) = −b² − b_e² + e² and ǎ = zb, and μρ^(−2𝗄) = ρ^(−2𝗌).
   - The absorption of the L_I term: sup|λ_+z_ε| ≤ C_ΛC_z^(−1/2) and 4C_I(C_Λ² + 1)C_z⁻¹ ≤ 1/2 leave −(1/2)‖B_εw‖²,
     then the rescaling by 2^(∓1/2) (c2).
   - The support margins, and the uniformity margins 17δ/16, 7δ/16, 3δ_1/2, δ/8 and δ/16 (c3).
4. **eq:ii-a1-4-1.** Both identities, and the remark that Ǎ² in place of Ǎ*Ǎ would make the pairing identity false
   (c1). The C_ǎ identity itself holds for any X; it is the pairing that needs X = Ǎ*Ǎ.
5. **lem:ii-a1-4-1, Steps 0–3.**
   - The [L, Φ] identities.
   - The orders 𝗄 − 1 + 2δ of D_ε.
   - w_t ∈ H^(K′).
   - The limit at t → 0 by weak and strong convergence, apart from RR08-m1.
   - The final passage ε → 0 by weak lower semicontinuity.
6. **thm:ii-a1-3-1.**
   - The one-step identity eq:ii-a1-3-1 and the localisation display.
   - The iteration with δ = 1/2 and i = 2j, closing once J′/2 ≥ sup 𝗌 + N.
7. **thm:ii-a1-5-4 and (O).**
   - The injectivity argument, with t′_α below the least period.
   - The upper semicontinuity of α ↦ t_α, and the compactness of T.
   - In prop:ii-a-9-9, that the operators chosen by (O) give the hypotheses of (L4) for (B_1, E_1, G_1), (G_2, E, G)
     and (G_3, E, G).
8. **rem:ii-a1-hypotheses.** The counterexample to the weaker hypothesis of [Hin26c, Proposition 3.24] is correct.
9. **The tame estimates.**
   - eq:ii-a-9-4 and eq:ii-a-9-5, for N ≤ 5 (c1).
   - The interpolation of lem:ii-a-9-5: θ′ ≤ 1 − θ ⟺ |γ| ≤ K′ (c3).
   - The thresholds d_1 = s̄ + max(s̲, s̲_0) + 3 and d̃ = d_1 + max(s̲, s̲_0) + 3 of prop:ii-a-9-6 (c3).
10. **prop:ii-a-9-8 and prop:ii-a-9-9.**
    - d = d̃ + 1 against d = d̃ + 2. Peeling one letter off the coefficient in the first and two in the second keeps
      u at b-order ≤ k − 1, resp. (𝗌 + 1; k − 2) → (𝗌; k − 1) by lem:ii-a-8-4 (d).
    - The coefficient norms ‖V_(s_1)ℓ_q‖_((d_0;d̃)) ≤ C‖𝐋‖_((d_0;d)) and ‖ℓ‖_((d_0;d̃+2)) ≤ C‖𝐋‖_((d_0;d)).
    - The use of prop:ii-a-9-1, resp. prop:ii-a-9-2, at d̃ < d, resp. d̃ + 1 < d (c3).
    - The expansion of ad_(V_S)(ℓA) (c1).

No lines of the unit were left unread.
