# Second reading, batch G: RR16 and RR12

Second reader for batch G. Written Fri Dec 18 07:02 UTC 2026; the reading began at 06:46 UTC.
Sources read: 31-s12-mp-dynamics.md (md5 5a67db4f…, unchanged) and 27-s08-iota-normal.md (md5 b3c0e027…,
unchanged), in full at the finding sites with twenty lines or more around each. Every statement cited at those sites
was read, and so was every use of the labels in question in the other chapters (21-s02, 24-s05, 25-s06, 28-s09, 35-s16,
38-s19, 70). Paths below are relative to the paper's chapters/ directory.

---

## RR16 (Ch 22, 31-s12-mp-dynamics.md): CONFIRMED WITH CHANGES

patches.final.json differs from patches.json in two ways. RR16M1c gets one correction in wording. The file names are
given bare, as in the other units' final files. The other six patches are kept as they are.

### RR16-M1 (M): CONFIRMED, and the claim that no later result changes is CONFIRMED

- **The statement is false as written.** prop:vi-a-5-1 (31-s12:397–398) says that the trapped set is all outside the
  horizon. It is not.
  - Take the set {ξ_v = 2z₀, C = 4m}. On it G^(0)_(z₀) = 4f − 4 + 4m r⁻² = 0, and H_Gξ = 8m r⁻³ − f′ξ² = 0, so the
    set is invariant. Along it ṙ = 2u.
  - On {r < 2R₁} we have ψ′ = 1 and T_m′ = 0, so by lem:vi-a-0-1 (a), ξ_v = ξ_* + 2z₀. The set is therefore
    {ξ_* = 0, C = 4m}.
  - Outside ℋ the set equals {fξ_s = z₀u} = {φ_u = 0} on Σ. Inserting ξ_s = z₀u/f into G gives
    z₀²(u² − 1)/f + C r⁻² = (C − 4m) r⁻², because u² − 1 = −4m f r⁻².
  - Between the horizon and the photon sphere, r_h < r < r_ph, we have u < 0, so r decreases forward. The branch
    crosses ℋ on the regular root and continues inside.
  - Hence Γ̄_u ∩ {r ≤ r_h} = {ξ_* = 0, C = 4m} ∩ {r ≤ r_h}. This contradicts the statement, and the text at :412
    ("Inside the horizon no curve tends to Γ").
  - The converse holds too. A curve inside ℋ that tends to Γ backward must cross ℋ on the regular root, and outside
    it lies on the inner branch.
  - The referee's c04 and c06 checks confirm all of this. The backward integration from r = 0.8 (m = 1) reaches
    r → 1.41421356, with ξ_s → −4.8·10⁻¹³.
- **The grade is right.** The statement is false, so it is an M, even though nothing downstream fails.
- **Every use was tested.**
  - prop:vi-a-5-1 is cited only inside 31-s12, at :397, :478, :489, :1079 and :1125.
  - Γ̄_u and Γ̄_s are used in the following places:
    - 21-s02, in (H8), the kinds (A), (U) and (Γ) of the chain of prop:i-b-8-1, the adjoint step, and :1303;
    - 24-s05, in def:ii-b-5-1, lem:ii-b-5-2 and prop:ii-b-6-1, including the σ < 0 case;
    - 25-s06:675 and :1080;
    - 31-s12, in prop:vi-b1-4-1 (:1051–1131).
  - (H8) is quoted through thm:vi-a-6-1 at 32-s13:35, 34-s15:43, 35-s16:1423, 46-s27:1772, 65:43, 70:893 and 70:1610.
  - Each of these uses goes through (H8)'s own definition. That definition takes the global backward and forward
    trapped sets in Σ_(z₀) over {r > r₀ − 2δ₀}, so it already contains the interior branch (21-s02:159–170). The
    other uses go through (H8) (b), which only concerns a neighbourhood O ⊂ {r > r_h} of Γ.
  - Kind (U) of the chain handles every ϖ ∈ Γ̄_u ∖ Γ, interior points included.
  - prop:vi-b1-4-1 treats interior curves explicitly: "If the curve meets ℋ_b backward… its earlier part is an
    exterior curve". Its (b) concerns O only.
  - No use relies on Γ̄_u ⊂ {r > r_h}. (H8) (a) and (b) are proved correctly for the global sets.
  - The symbols written Γ̄ in 30-s11, 47-s28 and 61 are other objects.
- **The patches are correct.**
  - M1a and M1b are kept as they are.
  - M1d is kept as it is. The union in its (b) is now complete.
  - M1c is kept with one correction. Its sentence "outside ℋ it is the branch fξ_s = z₀u of {φ_u = 0} with r < r_ph"
    understates the set. Outside ℋ, the set {ξ_v = 2z₀, C = 4m} is all of {φ_u = 0} ∩ Σ: both branches and Γ, as
    computed above. The final text says "on {r_h < r < r_ph} it is the inner branch fξ_s = z₀u of {φ_u = 0}" and
    rewraps the following two lines. The argument that follows in M1c ("outside lies on that branch") is unchanged and
    right. M1c is five lines of a local proof, which is acceptable as a patch.

### RR16 n findings

- **n1: CONFIRMED.** The name ρ := |x| clashes with the chapter's ρ. The arithmetic holds:
  (8m₀ − 2m)|x|² − 8m₀m > 20m₀² − 12m₀² = 8m₀² > 0. The patch only renames the variable.
- **n2: CONFIRMED.** prop:vi-b1-2-2 (d) speaks of g̃_b for |b − b₀| < ε_Γ, and the source only has ε_Γ ≤ ε_R, not
  ε_Γ ≤ ε_H (ε_H is set at :583). Taking min(ε_R, ε_H) is right. ε_K and ε₈ (:1013, :1051) and ε_VI (:1146) inherit
  the bound, so nothing else changes.
- **n3: CONFIRMED.** On |η|² = 4m every orbit has the period π/(2√m) (c06), so "periodic" is true for the flow. The
  patch states the reason.

### Own findings (RR16)

None beyond the correction to M1c.

### Checks run (RR16)

- chkpatch on all 7 patches: occ = 1 and no line over 120 characters.
- c01 to c06, run at nice 19 on a single thread: all pass, with residuals 0 or below 10⁻²⁹.
  - c01 prints an unsimplified zero, −√2√(1/m) + √2/√m.
  - c04 and c06 test the interior invariant set by evaluating G and its Hamilton field, and by integrating backward.
    Both could fail, so they are real tests.
  - c05 checks the constant chain, with zero violations.

---

## RR12 (Ch 18, 27-s08-iota-normal.md): NOT CONFIRMED (an M is left open: REPAIR NEEDED)

The verdict follows the rule: M1 is real and its repair is longer than a patch, so this unit's M stays open until the
separate writer's repair is accepted. All three m findings and all four n findings are confirmed. The patches are kept
as they are, apart from two changes in patches.final.json:

- the two entries that shared the id RR12-m3 are renamed RR12-m3a (line 681) and RR12-m3b (line 896);
- file names stay bare.

### RR12-M1 (M): CONFIRMED as a gap; the grade stands

- **Where the gap is.** The proof of lem:ii-f-3-4 (c) (27-s08:963–967), and through it (e), :989, prop:ii-f-3-1 and
  prop:ii-f-4-3, says that 𝖻_+ is non-increasing along 𝖧 *on a neighbourhood* of the curves. It cites eq:ii-f-1-17,
  which is def:ii-c-2-4 (1) pulled back.
- **What the chapter assumes and what the citations give.**
  - The chapter takes 𝗌 to be any order admissible in the sense of def:ii-c-5-2 (27-s08:223).
  - Admissibility asks for ±𝖧𝗌 ≤ 0 only on ∂Σ^±: def:ii-c-2-4 (1) at 24-s05:834, and prop:ii-c-5-1 (2) at 24-s05:1152.
  - Its construction proves 𝖧χ ≥ 0 on ∂Σ⁺ only (24-s05:1269–1294).
- **What the proof needs.**
  - prop:ii-f-2-5 (27-s08:679–680) requires ς𝖧_z𝖻 ≤ 0 on a neighbourhood U_0 of the curve, for every z ∈ Z.
  - This requirement is real. (D7) puts −2χ̃(ς𝖧𝖻) log ρ_sf⁻¹ on the whole support of the commutant.
  - ch. s02 says the same itself: sec:i-b-1-4 asks for 𝖧^♮𝖻 ≤ 0 on a neighbourhood W of Σ (21-s02:120–125), and the
    remark after cor:i-b-4-6-prime (21-s02:874–877) says that a positive value off Σ on the support of a commutant
    "could not be absorbed".
- **Along o_sf the operator is P̃ = z⁻¹P with z = 1 + iy.**
  - Its field over sf is that of p_t = 2ξ + t((1 + 2R)ξ² + |η|²), with t = Re z⁻¹.
  - This field agrees with the z = 1 field on o_sf only. That is c09, and the chapter makes the same point for real z
    in rem:ii-f-families (:736–739).
- **I checked c09's algebra by hand.** For 𝖻 = cξ + (c − ε)Rξ² + ¼(2c + ε′)|η|², the quadratic part of 𝖧_t𝖻 is
  2R(c(1 − t) − ε)ξ² − (2c(1 − t) + ε′)|η|².
  - At t = 1 this is negative.
  - At t = 9/10 and η = 0 it is positive, off Σ_t.
  - On Σ_t it is negative.
  - So the example meets every property that is cited, and fails exactly where (D7) needs the sign.
- **Conclusion.** The gap is real as written, and M is the right grade: the cited hypotheses do not give a step of the
  proof of a proposition that later chapters use.

**Does another chapter already supply the neighbourhood sign? Partly, and only for the constructed order.**

- **38-s19, lem:iii-i-5-1 (C3), 38-s19:523–553.**
  - What it proves: for the order *built* in sec:ii-c-5-2, read over K⁺ (on Ω_ι), it proves 𝖧𝗌 ≤ 0 "on a thinner
    neighbourhood W ⊂ W_1 ∩ W_2 of Σ", for any defining symbol of Σ. It does this by checking that lem:ii-c-5-5 (a) and
    (c) hold off Σ, with the margins δ/8 and ϱ⁻¹. It also states that the forward-solution orders of ch. s09 come from
    the same construction.
  - Why it does not close M1:
    - s08 does not cite it, and s08 does not restrict 𝗌 to the constructed order.
    - The lemma covers neither the region near ℐ⁺ (Ω_I, through χ_I) nor the gluing region.
    - It covers the real field, not the field of P̃ for complex z.
  - So the referee's sentence "Nothing gives 𝖧𝖻_+ ≤ 0 off Σ_1" is too strong: s19 gives the sign over Ω_ι for the
    constructed order.
- **35-s16, lem:iii-g-4-2 (35-s16:746–760).** It builds its own 𝖻, non-increasing on a neighbourhood of Σ, for the
  problem near ι⁺ of ch. s16. So the reuse of steps (3)–(5) of lem:ii-f-3-4 at 35-s16:853 and :900 is not affected by
  M1. It does not repair s08.
- **The constructed order near o_sf.** This is my own reading, with fairly high confidence.
  - In sec:ii-c-5-2, 𝗌 = s_in − (s_in − s_out)χ, with χ = ψ₀(x_I)χ_I + (1 − ψ₀)χ_ι.
  - Near the zero section over sf (ξ̂ = η̂ = 0), every factor of χ_I and of χ_ι equals 1: φ(0) = 1, ψ(0) = 1, Ψ = 1
    where σ² ≥ 0.09|ν|², and ψ̃ = 1 for large r. So 𝗌 = s_out there.
  - Then 𝖻_+ is constant on a neighbourhood of o_sf, and 𝖧_z𝖻_+ = 0 there for every z. The second half of M1, the
    complex-z field along o_sf, does not arise for this order.
  - Near Σ_1 ∖ o_sf at z = 1, the sign margins of (C3) carry over to Ω_I:
    - near F_I, 𝖧ξ ≈ −ξ(2 − ξ) < 0, by eq:ii-f-3-10;
    - near F_K, where φ′ ≠ 0 close to Σ_1, |η|² ≈ −2ξ > Rξ², so 𝖧ξ > 0, by eq:ii-f-3-12;
    - in the gluing region, 𝖧⁰x_I = (ξ̂ − 1)x_I does not use Σ.
- **Assessment of the repair.** The repair looks like this:
  1. Restrict 𝗌 in s08 to the constructed order, up to added constants, which s19 says ch. s09 uses.
  2. Prove the neighbourhood sign as in s19 (C3), extended to Ω_I and the gluing region.
  3. Note that 𝗌 is constant near o_sf.

  This is the referee's route (a), made concrete. It is longer than a patch, so it is **REPAIR NEEDED**. It is left to
  the separate writer, and no patch for M1 is in patches.final.json.
- **What the repair must keep.**
  - Downstream, prop:ii-f-3-1 and prop:ii-f-4-3 are used at 28-s09:202 and 38-s19:1017 with orders of the constructed
    kind, so the restriction weakens nothing they rely on.
  - The use at 27-s08:1551 takes a constant fibre order at z = i, so it does not depend on M1.

### RR12 m findings

- **m1: CONFIRMED.** Step (2) of lem:ii-f-3-6 (27-s08:1086–1088) is wrong.
  - Write q = ρ_tf/ρ_sf < 1 on supp χ_tf. Then ρ_tfρ_sf^(2δ−1)/h^(2δ) = q^(1−δ)h^(−δ), which is unbounded.
  - c06 shows the printed bound h^(2δ) failing at h = 10⁻⁴ to 10⁻³², while h^δ holds.
  - The patch chain ρ_tf^(2δ)(ρ_tf/ρ_sf)^(1−2δ) ≤ ρ_tf^(2δ) ≤ (ρ_tfρ_sf)^δ = h^δ is right for δ ≤ ½.
  - eq:ii-f-3-16 already carries h^(δ_♭), so the lemma survives and m is the right grade.
  - Step (4)'s bound ρ_cfρ_tfρ_sf^(2δ) ≤ h^(2δ) is right and is untouched.
- **m2: CONFIRMED.** The classes in lem:ii-f-2-1 (c) are wrong.
  - R⁻¹ = ρ_cf⁻¹ρ_tf⁻¹, and ρ_cfR⁻¹ → ∞ along R = h → 0. So R⁻¹(iz + hR∂_R) ∉ ρ_cf⁻¹Diff¹ (27-s08:386).
  - Composed as operators, (iz + hR∂_R)∘(h + R) = (h + R)(iz + hR∂_R) + hR. So R⁻¹(iz + hR∂_R)(h + R) =
    ρ_cf⁻¹(iz + (h + R)V_1) + h, with the commutator term h included. Also hR∂_R + h(c + S_0) =
    (h + R)(V_1 + ρ_sf(c + S_0)).
  - S_0 = S(0, ·) is an endomorphism (27-s08:92; 22-s03:64), so ρ_sf(c + S_0) is of order 0.
  - The product therefore lies in ρ_cf⁻¹Diff² ⊂ ρ_cf⁻²Diff², and (c) holds.
  - c05 checks exactly this composed identity: its right side is ρ_cf⁻¹(iz + ρ_tfV_1 + ρ_cfh)W.
  - The patch text is correct.
- **m3: CONFIRMED.** The sentence that ℓ𝒜 is "part of 𝒫_1" fails as written for the second-order 𝒜.
  - (D3) (27-s08:569–570) puts 𝒫_1 ∈ Ψ^(𝐦−𝐞) and 𝒜 ∈ Ψ^(𝐦−𝐞_1). For that 𝒜, |ℓ| ≤ Ch and h ≤ 2ρ_sf give
    ℓ𝒜 ∈ Ψ^(𝐦−𝐞) globally.
  - At 896 and 965 the 𝒜 in question is h² Re N⁰(0) ∈ Ψ^𝐦 (lem:ii-f-3-2 (b), :756–757), which has differential order
    2. Then ℓ𝒜 lies in Ψ^(𝐦−𝐞) only at finite frequencies.
  - Every commutant in prop:ii-f-2-4 and prop:ii-f-2-5 is microsupported at finite frequencies, in a U_0 with compact
    closure, so nothing fails. m is the right grade.
  - Patch m3a is correct but heavy. Shrinking U_0 to finite frequencies keeps its hypothesis and weakens nothing in its
    conclusion. Patch m3b is correct.
  - Both patches also serve 35-s16:855–856, which puts "the term with 𝒜" into 𝒫_1 for |Im z| ≤ C_ϰh and cites
    prop:ii-f-2-5 "with the proofs given there".

### RR12 n findings

- **n1: CONFIRMED.** For ρ_K ∈ [½, 1], ρ_sf ∈ [h/(h + 1), h/(h + ½)], so 2ρ_sf ∈ [h, 4h]. The bound 2ρ_sf ≤ 2h needs
  h ≥ ½ (c05). Writing "4h" is right, and the half that is used later, h ≤ 2ρ_sf, is unchanged.
- **n2: CONFIRMED.** R∂_R = ((h + R)/h)V_1, so −2h²R⁻¹R∂_R(c + S_0) = −2h(1 + ĥ)V_1(c + S_0) = −2ĥR(1 + ĥ)V_1(…), with no
  i (c04).
- **n3: CONFIRMED.** At R = 0, G_(ι,z) = 2zξ + ξ² + |η|², with roots ξ_cħ ∈ {0, −2z} for both signs (c02). At z = −1
  the incoming set is at +2, matching eq:ii-f-1-14. Writing −2z is right.
- **n4: CONFIRMED.** Line 832 itself says that 𝖧 = h⁻¹H_g − 2g∂_ξ "on {p = 0} is eq:ii-f-1-15". And eq:ii-f-3-12 says
  that eq:ii-f-1-16 is the true field H_p, up to ρ′ ≈ ĥ. So eq:ii-f-1-15 is h⁻¹H. I checked this directly: with
  ζ = ξ/(hx_I), H_g = hG′(ξ)x_I∂_(x_I). The patch's "divided by h" and "h⁻¹H" describe the same normalisation, not a
  double division.

### Own findings (RR12)

- **RR12-r2 (n, no patch).** The FINDINGS.md wording of M1, "Nothing gives 𝖧𝖻_+ ≤ 0 off Σ_1", should be qualified:
  38-s19 lem:iii-i-5-1 (C3) gives the sign on a neighbourhood of Σ over Ω_ι for the constructed order. This bears on
  the repair, not on the text of 27-s08.
- No other slip was found in the twenty lines around each M and m site (:200–235, :370–390, :560–575, :638–700,
  :736–800, :826–846, :885–900, :955–990, :1045–1100).

### Checks run (RR12)

- chkpatch and my own checker on all 8 patches. Each old text occurs once, and every touched line is at most 119
  characters. All labels resolve, and there are no file names or code.
- c01 to c09, at nice 19 on a single thread: all pass.
  - c05 and c06 contain symbolic identities that would fail on a wrong formula. They also show the printed bounds
    failing, which is how they demonstrate m1, m2 and n1.
  - c09 is an exact example that could fail.
  - c07 and c08 check background identities. Most of these are symbolic, and their numerical asymptotics are at
    s = 60.

---

## Both units: patches applied to a temporary copy of P

- The copy is the chapters/ directory, assemble.py, lint.py and OUTLINE.md (the only inputs the two tools read),
  placed in S/fullread/R2-G/work/tmpP. An unpatched copy is beside it in work/baseP.
- All 15 final patches applied cleanly.
- On the patched copy, `assemble.py --check` reports "labels 5511, computations cited 0, problems 0" and exits 0.
  `lint.py --chapters` reports "62 file(s), 5511 label(s) defined, 0 hit(s)" and exits 0.
- Both outputs are identical to those of the unpatched copy.
- The diff touches only the 7 + 9 intended hunks.
- Nothing was run on P itself, and P is unchanged: the two chapter md5s are as above.

## Tools used

- Reading and searching: sed, grep and awk on P/chapters and on the referees' files.
- python3 with sympy, for the referees' checks c01–c06 (RR16) and c01–c09 (RR12).
- Small scripts of my own in S/fullread/R2-G/work: build_final.py writes the two final patch files, and
  apply_check.py checks and applies them to the copy.
- The paper's assemble.py --check and lint.py --chapters, on the copy only.
- No network and no subagents.
