# W-RR12: repair of RR12-M1 (Chapter 18, `27-s08-iota-normal.md`)

**Finding.** RR12-M1, grade M, REPAIR NEEDED. The proof of lem:ii-f-3-4 (c) and (e), which is carried into
prop:ii-f-3-1, uses prop:ii-f-2-5. That proposition asks for ς𝖧_z𝖻 ≤ 0 on a whole neighbourhood U_0 of the curve,
but the sf order 𝖻_+ is only known to be monotone on the characteristic set (def:ii-c-2-4 (1) and prop:ii-c-5-1,
pulled back as eq:ii-f-1-17). Along o_sf, moreover, the field of P̃ for z = 1 + iy is not the z = 1 field off o_sf.

The chapter text read is md5 `b3c0e02799f923bc7b0e28991131d57c`, 1680 lines, unchanged during this work. The
repository was not edited. Every check named here is in `W-RR12/checks/`.

---

## 1. Verdict

**The gap is real, and the lemma and the proposition are true.** The hypothesis of prop:ii-f-2-5 is never verified
for 𝖻_+, for three reasons.

1. **Off Σ, the sign is not given.** Admissibility fixes the sign of 𝖧𝖻_+ on Σ_1 only, and nothing in the chapter
   extends it. The two hypotheses really differ. c03 builds an order b′ = b + 10·R·p_1 that has the same restriction
   to Σ_1 as an admissible b, and is therefore admissible in the chapter's sense. Yet at a point off Σ_1 near o_sf
   (R = 1, ξ = 1/1000, η = 0, where p_1 = 2003/10⁶) it has H_1 b′ = 2009008099/(5·10¹⁰) ≈ 4.02·10⁻² > 0. So the
   neighbourhood hypothesis of prop:ii-f-2-5 fails for P at z = 1, for an order the chapter allows.
2. **Along o_sf, the field changes with z.** prop:ii-f-2-5 is applied to P̃ = z⁻¹P with c_z = z⁻¹, and there
   Re(z⁻¹G_(ι,z)) = G_(ι,1) − yℓσ(𝒜), so 𝖧_z = 𝖧 + (t − 1)H_(σ(𝒜))-term, with t − 1 = −yℓ. The difference
   −yℓ w_(𝐦−𝐞)⁻¹H_(σ(𝒜))𝖻 vanishes on o_sf but is of first order off it (c02 (c)). Take the order of c09, which
   has 𝖧𝖻 < 0 on a punctured neighbourhood of o_sf (c03 checks this). At z = 1 + i/3, at R = 1, η = 0 and
   ξ = ±1/1000, it gives H_t b = 1.818·10⁻⁷ and 1.782·10⁻⁷, both > 0. So even an order that is strictly monotone near
   o_sf for the z = 1 field breaks the hypothesis for P̃. This is what the finding means by "the field of P̃ for
   z = 1+iy differs from the z = 1 field off o_sf", and the second reader's c09 example shows it too.
3. **At ρ_sf > 0 the sign is not addressed.** This is minor. The commutant lives on a neighbourhood U_1 in the full
   phase space, and the log ρ_sf⁻¹ weight multiplies 𝖧𝖻 there, so the sign of 𝖧𝖻 at ρ_sf > 0 matters too. s02 handles
   the analogous decay-order term through f ≤ C_rρ. The transfer in prop:ii-f-2-3 (2) only says the term is "part of
   β", without that step.

The negative control in c03 shows the repair is not vacuous. At a point of Σ_1, the order −b has
H_1(−b) ≈ 9.90·10⁻⁷ > 0. There p_1 = 0, so no multiple of the symbol can absorb it, and the new condition
correctly fails for an order that is not monotone on Σ.

---

## 2. The repair (route B: weaken the hypothesis of prop:ii-f-2-5 to what is true)

### 2.1 The new hypothesis

In prop:ii-f-2-5, "ς𝖧_z𝖻 ≤ 0 on U_0" is replaced by the **monotonicity condition**

    ς𝖧_z𝖻 ≤ g_z Re(λ_z w_𝐦⁻¹ 𝐠_z) + ℓ r_z       on U_0, for z ∈ Z,

with these terms:

- U_0 ⊂ 𝒫_ι is a neighbourhood of γ([−T, 0]) whose closure is compact at finite frequencies. Since γ lies at
  finite frequencies, it can always be shrunk to such a U_0.
- 𝐠_z is the principal symbol of 𝐏, and λ_z ∈ ℂ.
- g_z and r_z are real and smooth near Ū_0, and all of these are continuous in z.
- r_z = 0 except in two cases:
  - |ℓ| ≤ Ch; or
  - case (B) holds with M̃ scalar, Ū_0 lies over a compact subset of (ι⁺)°, and
    r_z = Σ_(j,k) c_j M̃_(jk) Im σ(W_k) with c_j real, smooth and continuous in z.

When g_z = r_z = 0 this is the old hypothesis, so every existing application stays valid as it stands.

### 2.2 Proof (added to the proof of prop:ii-f-2-5)

The monotonicity enters the proof through one term only. That is the term 2(ς𝖧_z𝖻) log ρ_sf⁻¹ in the factor
multiplying w_(2𝐨)φ² in the principal symbol of ςC. The weights are constant (D7), so 𝖻 is the only order that
needs it. Write ς𝖧_z𝖻 = f_z + g_z Re(λ_z w_𝐦⁻¹𝐠_z) + ℓ r_z, so that f_z ≤ 0 on U_0. Take χ̃ and U_1 as in the
proof of prop:i-b-4-5.

**(1) The part f_z (the decay-order device of prop:i-b-4-5).**
- f_z is smooth and ≤ 0 on U_0 ⊂ {ρ_sf = 0}, so f_z ≤ C_f ρ_sf on Ū_1, uniformly in z.
- Write 2χ̃f_z log ρ_sf⁻¹ = −κ_b + 2χ̃C_fρ_sf log ρ_sf⁻¹, where κ_b := 2χ̃(C_fρ_sf − f_z) log ρ_sf⁻¹ ≥ 0.
- κ_b satisfies the hypotheses of lem:ii-f-2-2 (e), so it enters as a square, like κ_r in s02.
- The remainder is bounded, since ρ log ρ⁻¹ ≤ e⁻¹ (c04 (B)), so it goes into β.

**(2) The part g_z (absorbed by the 𝐏-term).**
- Let q := 2w_(2𝐨)w_𝐦⁻¹φ²g_z log ρ_sf⁻¹. Then q ∈ S^(2𝐨−𝐦+ϵ𝐞) for every ϵ > 0.
- Let T := ½(Op(q)λ_z𝐏 + (Op(q)λ_z𝐏)*). By lem:ii-f-2-2 (b) its principal symbol is q Re(λ_z𝐠_z), which is
  exactly the g_z-part of the term above.
- So ςC = −B*B + T + (rest), with errors of the existing remainder classes.
- Op(q)* maps H^(𝐨−(1−ϵ)𝐞) to H^(−𝐨+𝐦−𝐞), which is dual to H^(𝐨−𝐦+𝐞) (c04 (C)). Hence

      ⟨Tu,u⟩ = Re⟨λ_z𝐏u, Op(q)*u⟩ ≤ C‖G𝐏u‖²_(𝐨−𝐦+𝐞) + C‖Gu‖²_(𝐨−½𝐞) + C‖u‖²_(𝐨−K𝐞)     (ϵ ≤ ½).

- The 𝐏u-term of eq:ii-f-2-5 has one 𝐞 of room, and the logarithm costs ϵ of it.
- This is why a multiple of the symbol can be absorbed. The s02 remark that "a positive value of 𝖧𝖻 off the
  characteristic set … could not be absorbed" is true of a general function, not of one that vanishes on Σ to
  first order.

**(3) The part ℓ r_z.**
- **If |ℓ| ≤ Ch:** since h ≤ 2ρ_sf, |2ℓ r_z log ρ_sf⁻¹| ≤ 4C|r_z| ρ_sf log ρ_sf⁻¹. That is bounded, so it goes
  into β.
- **In case (B):**
  - Ū_0 lies over a compact subset of (ι⁺)°, where w_(𝐦−𝐞) ≍ ρ_sf (c04 (C)).
  - Since w_(2𝐨) = w_(𝐦−𝐞)w_𝐤² (D6, c04 (C)), the ℓ r_z part equals 2ℓǎ²Σ d_j M̃_(jk) Im σ(W_k), where
    d_j := χ̃w_(𝐦−𝐞)c_j log ρ_sf⁻¹.
  - That is the principal symbol of T_r := 2ℓ Re Σ (D_jǍ)*M̃_(jk)W_kǍ, with D_j := Op(i d_j) ∈ Ψ^(−(1−ϵ)𝐞) there.
  - Cauchy–Schwarz for the form M̃ ≥ 0 (c04 (A), with an indefinite negative control) gives

        ⟨T_r u,u⟩ ≤ ℓΣ⟨M̃_(jk)W_kǍu, W_jǍu⟩ + ℓΣ⟨M̃_(jk)D_kǍu, D_jǍu⟩.

  - The first sum is at most ½⟨F_B u,u⟩. Here F_B := 2ℓǍ(𝒜 − 𝒜_1)Ǎ is the absorbing term of case (B), which
    enters ςC with the sign −, and rem:i-b-4-7 (b) gives ⟨F_Bu,u⟩ ≥ 2ℓΣ⟨M̃W_kǍu, W_jǍu⟩. So half of F_B is left,
    with its sign. (In case (B), Im z ≥ 0, so ℓ ≥ 0.)
  - The second sum is ⟨R_D u,u⟩ with R_D ∈ Ψ^(2𝐨−𝐞+2ϵ𝐞). That is a remainder of the class
    Ψ^(2𝐨−θ𝐞+ϵ′𝐞) of prop:ii-f-2-3, with θ = 1 and ϵ′ = 2ϵ. (It even lies below 2𝐨 − ½𝐞 when ϵ ≤ ¼; c04 (C)
    checks both, with ϵ = ½ as a negative control.)
  - T_r has order 2𝐨 + ϵ𝐞, the order of C, one 𝐞 below F_B (c04 (C)).

None of (1)–(3) depends on the order, so the iteration (D5) and the chaining are unchanged.

### 2.3 Verification in lem:ii-f-3-4 (c)

- **𝖻_mid is constant**, so g = r = 0.
- **𝖻_+ near Σ_1.** eq:ii-f-1-17 gives 𝖧𝖻_+ ≤ 0 on Σ_1 only, where 𝖧 is the field of G_(ι,1).
  - Over sf at finite frequencies, G_(ι,1) is, in each fibre, the non-zero linear form −σ(Q_1) plus the positive
    definite form σ(𝒜) (lem:ii-f-3-2 (c)). Near F_K the linear form is 2ξ_cħ, near F_I it is −x_I²ξ.
  - So its fibre differential vanishes only at its minimum, where the value is −vᵀQ⁻¹v < 0. Explicitly that is
    −1/(1+2R) near F_K and −x_I²/(2+x_I²) near F_I (c01).
  - Hence p̂ := w_𝐦⁻¹G_(ι,1) is a defining function of Σ_1. c01's negative control shows that this fails, with
    critical value 0, when the quadratic part is indefinite.
  - Take a smooth retraction π of a neighbourhood of Σ_1 onto Σ_1. Hadamard's lemma gives
    𝖧𝖻_+ − (𝖧𝖻_+)∘π = g p̂, and (𝖧𝖻_+)∘π ≤ 0, so 𝖧𝖻_+ ≤ g p̂ near Σ_1. c03 checks this decomposition for b′.
- **For 𝐏 = P** (c_z = 1, Re z = 1): Re G_(ι,z) = G_(ι,1), so 𝖧_z = 𝖧, and the condition holds with g_z = g,
  λ_z = 1 and r_z = 0 (c01).
- **For 𝐏 = P̃ and z = 1 + iy** (also for y ∈ [ν, 1] in (e)):
  - Since Re z⁻¹ − 1 = −yℓ, Re(z⁻¹G_(ι,z)) = G_(ι,1) − yℓσ(𝒜). So 𝖧_z𝖻_+ = 𝖧𝖻_+ + ℓ r_z with
    r_z := −y w_(𝐦−𝐞)⁻¹H_(σ(𝒜))𝖻_+ (c01, c02 (b)).
  - Also Re(z·w_𝐦⁻¹z⁻¹G_(ι,z)) = p̂, so the g-part holds with λ_z = z (c01, c03).
  - σ(𝒜) vanishes to second order on o_sf, so r_z vanishes there (c02 (c), (d)).
  - Over a compact subset of (ι⁺)°, the symbols Im σ(W_k) span the fibre-linear functions. This is because R∂_R
    and the Z_a span the tangent space (c02 checks the S³ identity). M̃ is diagonal, scalar and positive. So
    Hadamard's lemma gives r_z = Σ c_j M̃_(jk) Im σ(W_k) with c_j smooth, which is the form (B) needs (c02 (d)).
  - c02 (e) is the negative control: a remainder with r_z ≠ 0 on o_sf has no such form.
  - For Im z < 0 the |ℓ| ≤ Ch clause applies, and any r_z is allowed.
  - On o_sf itself, 𝖧_z = 𝖧 = 2R∂_R for every z (c02 (c)).
- **(e)** uses the same verification. The y ∈ [ν, 1] and 𝒵^i ranges are covered: 𝒵^i carries the constant 𝖻_mid.
- **Adjoint** (proof of prop:ii-f-3-1).
  - The dual order −𝖻 − 1 with ς = −1 meets the condition with the same g_z and r_z and with λ_z conjugated,
    because −𝖧_z(−𝖻 − 1) = 𝖧_z𝖻, the principal symbol of 𝐏* is the conjugate one, and
    Re(λ̄ ḡ) = Re(λg) (c01).
  - ε_♭ς is unchanged, so case (B) and its absorbing term keep their sign.

### 2.4 The orders paragraph

Line 228 said 𝖻_± "is non-increasing along the future flow over sf". That is now stated "on the characteristic set
of G_(ι,±1) over sf (off it nothing is assumed)", which is what def:ii-c-2-4 (1) and prop:ii-c-5-1 actually give.
This makes the hypothesis visible where the orders are introduced, so the reader is not left to assume the
neighbourhood version.

---

## 3. The second reader's route (R2-G, REVIEW.md md5 ace7ed33…), and (C3)

**Route A** (R2-G). Restrict Ch 18 to the order constructed in s19, and extend lem:iii-i-5-1 (C3) to cover it.
(C3) gives 𝖧𝖻_+ ≤ 0 on a neighbourhood of Σ, but only over Ω_ι, only for that order and only for real z.

**Route B** (this repair). Weaken the hypothesis of prop:ii-f-2-5 to what the chapter can verify.

**Why B over A.**
- Route A would restrict prop:ii-f-3-1, prop:ii-f-4-3, prop:ii-f-6-2 and thm:ii-f-8-1, all of which are stated for
  any admissible order. thm:ii-f-8-1 is used in s09 (eleven citations), in s19 and in Ch 71.
- It would also need new proofs:
  - extend (C3) to Ω_I and to the gluing region;
  - extend (C3) to complex z, where issue 2 is not a question of the order at all, since the field moves;
  - show that the constructed 𝗌 is constant near o_sf.
- Route B is local to s08. It changes no statement except the hypothesis of prop:ii-f-2-5, which becomes weaker,
  and it needs no property of the construction.

**How route B meets (C3).**
- Where (C3) holds (the constructed order over Ω_ι), it is the new condition with g = r = 0, and prop:ii-f-2-5
  applies directly. So route B uses (C3) nowhere but contradicts nothing in it.
- (C3) stays valid, and is still needed, for s19's own purpose: the cone estimate 𝒪_c.
- R2-G observes that 𝗌 = s_out near o_sf for the constructed order. In that case the order is constant along the
  part of o_sf where issue 2 sits, so r = 0 there. The r-clause is needed only for a general admissible order. It
  costs nothing for the constructed one.

**Are the uses made with the constructed order?** Section 4 gives the full list. In short:
- The uses that reach s09, s19 and Ch 71 are, in practice, all at constructed orders: the orders of lem:ii-f1-2-3
  (built by the construction of sec:ii-c-5-2), the order (B4) in s19, their τ-dilation-invariant extensions
  𝗌_I and 𝗌_(♭,I) of sec:ii-f-7-2, and constants.
- The statements those uses go through do not say this. prop:ii-f-6-2 and thm:ii-f-8-1 are stated for any
  admissible order.
- **Not made with the constructed order:**
  - the z = i use at s08:1551, which has a constant order;
  - s16's lem:iii-g-4-5 and prop:iii-g-4-6, which use their own order (lem:iii-g-4-2) and prop:ii-f-2-5 directly.
- Under route B none of the uses needs the constructed order.

---

## 4. Every later use, and its status after the repair

Here "condition" means the monotonicity condition of §2.1, and "old hypothesis" means ς𝖧_z𝖻 ≤ 0 on U_0.

| Site | What it uses | Order | Status |
|---|---|---|---|
| s08:962–966 (lem:ii-f-3-4 (c)) | prop:ii-f-2-5 for P and P̃ | 𝖻_+, 𝖻_mid | **Repaired** (W-RR12-4); §2.3 |
| s08:969–978 (d) steps (2), (4), (5), (6) | prop:ii-f-2-5 as set up in (c) | as (c) | Valid. (c) now verifies the condition. (4) runs on curves in F_K with (A) and (D9), and has the same g and r = 0 |
| s08:988–990 (e) | prop:ii-f-2-5 for P̃ with (B) on o_sf | 𝖻_+ / 𝖻_mid on 𝒵^i | **Repaired** (W-RR12-5): "its monotonicity condition as in (c)" |
| s08:1045 (lem:ii-f-3-6) | "z as in lem:ii-f-3-4" | n/a | Unaffected; a z-range only |
| s08:1098 (proof of prop:ii-f-3-1) | lem:ii-f-3-4, lem:ii-f-3-5 | 𝖻 | Valid once (c) and (e) hold. lem:ii-f-3-5 brings in the s01 point of §5, outside this unit |
| s08:1110–1118 (adjoint, invertibility) | prop:ii-f-2-5 for 𝐏*, ς = −1 | −𝖻 − 1 | **Repaired** (W-RR12-6); §2.3 |
| s08:1204–1272 (prop:ii-f-4-3) | prop:ii-f-3-1 (k = 0); lem:ii-f-3-4 for the system c_zP^(k) | 𝖻 | Valid. Same principal symbol c_zG_(ι,z) Id, so the same g, λ and r. M̃ acts componentwise. P″ is lower order and enters β only |
| s08:1551 (index 0 at σ = i/h) | prop:ii-f-3-1 at z = i ∈ 𝒵^i | constant 𝖻_mid | Valid; 𝖧𝖻 = 0. Not a constructed order, and needs none |
| s09:89 ff. (prop:ii-f-6-2) and s09:105, 202, 244, 291, 346 | eq:ii-f-3-4, eq:ii-f-4-4 | any admissible 𝗌 | Valid as stated, for every admissible order |
| s09:686 ff. (thm:ii-f-8-1) and its uses in s09 (737, 839, 952, 954, 1168, 1443, 1497, 1718, 1751, 1827) | through prop:ii-f-6-2 | any admissible; applied at the orders of lem:ii-f1-2-3 (constructed) and 𝗌_I, 𝗌_(♭,I) | Valid |
| s19:677, 1013–1025 (thm:iii-h2-3-1), 1088, 1100 | prop:ii-f-3-1, prop:ii-f-6-2, thm:ii-f-8-1 | (B4), constructed | Valid. With route A this would be the one use for which (C3) suffices over Ω_ι |
| Ch 71:1186 | thm:ii-f-8-1 | its order | Valid |
| s16:851–857 (lem:iii-g-4-5), 884–904 (prop:iii-g-4-6 steps (2), (5), (6)) | prop:ii-f-2-5 directly, z ∈ 𝒵_h, \|Im z\| ≤ C_ϰh | 𝖻 of lem:iii-g-4-2, own construction | Valid. lem:iii-g-4-2 states the monotonicity on a neighbourhood of Σ, which is the condition with g = r = 0. The \|ℓ\| ≤ Ch clause covers z⁻¹P. Unchanged by the repair (lem:iii-g-4-2 itself not re-read here) |

**No use is broken. Every use of the old hypothesis is a use of the new condition**, because the new condition is
weaker and the conclusion eq:ii-f-2-5 is unchanged.

---

## 5. Related points outside this unit (reported, not patched)

**s01 has a gap of the same kind.**
- In def:i-a-admissible, (O2) gives the sign of 𝖧𝗄 on the characteristic set.
- prop:i-a-5-2 (d) asks for "𝖧_f𝗄_F ≤ 0 near γ".
- lem:i-a-7-1's constructed order is monotone on a neighbourhood, but thm:i-a-7-2 is applied in lem:ii-f-3-5 with
  𝗋 = 𝖻_♭|F_K, whose monotonicity comes from (O2) only.
- So it reaches prop:ii-f-3-1 through lem:ii-f-3-5 → thm:i-a-7-2.
- The same device closes it: steps (1) and (2) of §2.2 with the b-calculus in place of the semiclassical one (a
  multiple of the principal symbol absorbed through the P-term, the rest by f ≤ Cρ).
- It sits in another chapter and another finding's scope, so no patch is proposed.

**The s02 remark after cor:i-b-4-6-prime** (s02:874–877, "could not be absorbed") does not conflict with the repair.
It says a positive 𝖧𝖻 off Σ cannot be absorbed in general. The repaired condition admits off Σ only a multiple of
the symbol, plus in case (B) a part controlled by the absorbing term. No patch is needed.

---

## 6. Patches (`patches.json`, 6 patches, all in `27-s08-iota-normal.md`)

| id | Site | Change |
|---|---|---|
| W-RR12-1 | line 228, orders paragraph | 𝖻_± monotone "on the characteristic set of G_(ι,±1) over sf (off it nothing is assumed)" |
| W-RR12-2 | prop:ii-f-2-5, statement (line 680) | U_0 with compact closure at finite frequencies; the displayed monotonicity condition and its clauses on r_z; "(For g_z = r_z = 0 the condition is ς𝖧_z𝖻 ≤ 0.)" |
| W-RR12-3 | prop:ii-f-2-5, end of proof (lines 691–692) | steps (1)–(3) of §2.2 |
| W-RR12-4 | lem:ii-f-3-4 (c), lines 962–966 | the verification of §2.3 for P and P̃ |
| W-RR12-5 | lem:ii-f-3-4 (e), line 989 | "(its monotonicity condition as in (c))" |
| W-RR12-6 | proof of prop:ii-f-3-1, adjoint (lines 1111–1112) | the dual order meets the condition with ς = −1, λ_z conjugated |

**No overlap with RR12.** RR12/patches.final.json (md5 91d4e7cb…, ids m1, m2, m3a, m3b, n1–n4) and these six were
applied in that order to a copy of the chapters. Each of the 14 old strings occurred exactly once at its turn, so no
old string overlaps. W-RR12-2's old string ends at "Suppose Im 𝐏 =" (line 680), just before RR12-m3a's
"(then ℓ𝒜 ∈ Ψ^(𝐦−𝐞), …" on line 681, and the two read together coherently. m3a's "U_0 being taken at finite
frequencies" is now implied by W-RR12-2 for every case. It is harmless and both can stand.

On the patched copy:
- the edition's own assembly check gives labels 5511, problems 0;
- its lint gives 62 files, 0 hits;
- `chkpatch.py` gives 6 patches, 0 bad;
- every resulting line is ≤ 120 characters.

The text uses the chapter's notation and label forms only, with no file or program names.

---

## 7. Checks (`checks/`, all exact, sympy or `fractions`; all PASS)

- **c01_symbols.py:**
  - in both charts (F_K, F_I), G_z = zG′ + σ(𝒜), Re G_z = G_1 at Re z = 1,
    Re(z⁻¹G_z) = G_1 − yℓσ(𝒜), Re(z·z⁻¹G_z) = G_1, and Im(z⁻¹G_z) = −ℓσ(𝒜);
  - one fibre-critical point, at the values −1/(1+2R) and −1/(2+x_I²) (for G_1/x_I²); the general −vᵀQ⁻¹v;
  - o_sf ⊂ Σ_1 with ∂_ξG_1 ≠ 0 there;
  - the adjoint identities;
  - negative control: an indefinite Q gives critical value 0, so Σ is singular.
- **c02_field_difference.py:**
  - in the model, H(b; p_t) = H(b; p_1) + (t−1)H(b; σ(𝒜));
  - H(b; σ(𝒜)) vanishes on o_sf, with first-order part 2(1+2R)ξR∂_Rb + 2η∂_wb;
  - on o_sf the field is 2R∂_R for every t;
  - r = c_1M̃_11ω_1 + c_2M̃_22ω_2 with M̃ = diag(1+2R, 1) and polynomial c_k;
  - the Z_ij span TS³;
  - negative control: r_0 ≠ 0 on o_sf has no such form.
- **c03_condition_examples.py:**
  - issue 1: the admissible b′ breaks the old hypothesis off Σ_1, while it satisfies the new condition with smooth
    g = (f − f∘π)/p_1;
  - issue 2: the c09 order breaks the old hypothesis for P̃ at z = 1 + i/3, while H_t b = H_1 b + ℓr with r of the
    (B) form and λ_z = z;
  - negative control: −b fails on Σ_1 itself, so no g can exist.
- **c04_absorption_orders.py:**
  - sup_s(CsL − (c/2)s²/ρ) = C²ρL²/(2c) → 0;
  - negative control: a term r_0L with r_0 ≠ 0 is unbounded;
  - the matrix Cauchy–Schwarz inequality, with an indefinite negative control at −4;
  - ρ log ρ⁻¹ ≤ e⁻¹;
  - order bookkeeping: the sf part of 𝐤 is 𝖻+½, w_(𝐦−𝐞)w_𝐤² = w_(2𝐨), the mapping of Op(q)*, the orders of T,
    T_r, F_B and R_D;
  - R_D lies below 2𝐨 − ½𝐞 iff ϵ ≤ ¼, with the negative control ϵ = ½.
- **build_patches.py** builds `patches.json`, copying each old string from the chapter.
- **apply_check.py** applies RR12 final and then W-RR12 to a copy.

The checks test the symbol algebra, the model fields and the order bookkeeping exactly. The microlocal steps (the
calculus lemmas cited from lem:ii-f-2-2 and the s02 proof) are argued, not computed.

---

## 8. Confidence

- **The gap is real: high (≈ 95 %).** There is an explicit admissible order that breaks the hypothesis for P, and
  the P̃ field difference breaks it even for a strictly monotone order. The second reader reached the same verdict
  independently.
- **The repair is complete and correct: fairly high (≈ 80–85 %).** The algebra is checked exactly. The residual
  risks are in the operator-level bookkeeping:
  - that T and T_r enter ςC with errors of the existing remainder classes;
  - that M̃ "scalar" in lem:ii-f-3-2 (c) allows the Cauchy–Schwarz step componentwise in the ℂ^(N_E) ⊗ ℂ^J setting
    of prop:ii-f-4-3;
  - that the Im z < 0 range along o_sf is only the h-dependent strip |Im z| ≤ Ch, as the proof of (R2) and (d)
    state.
- **The later uses: high.** The new condition contains the old one, so no use can be broken by the change.

---

## 9. Files

All under `/tmp/claude-0/s/973586964190/scratchpad/fullread/W-RR12/`: `REPAIR.md`, `patches.json`,
`checks/c01_symbols.py`, `checks/c02_field_difference.py`, `checks/c03_condition_examples.py`,
`checks/c04_absorption_orders.py`, `checks/build_patches.py`, `checks/apply_check.py`. The md5s are in the hand-back.
`work/tmpP/` is a scratch copy of the chapters with both patch sets applied, and is not an output.
