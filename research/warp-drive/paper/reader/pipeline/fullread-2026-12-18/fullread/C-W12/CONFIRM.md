# C-W12: confirming read of the RR12-M1 repair

Inputs: RR12/patches.final.json (md5 91d4e7cb…), then R-W-RR12/patches.final.json (md5 4e61ea1d…, 10 patches),
and R-W-RR12/REVIEW.md (md5 57a9f2af…). I applied both sets in that order to a scratch copy of chapters/
(work/tmpP) and read the patched text. The repository chapters are unchanged: 27-s08 b3c0e027…, 20-s01 37499aa4…,
21-s02 e45967d8…. I edited nothing in the repository.

## Verdicts

| Part | Verdict |
|---|---|
| Ch 18 repair (W-RR12-1…6: prop:ii-f-2-5, lem:ii-f-3-4 (c)/(e), the adjoint in the proof of prop:ii-f-3-1) | **CONFIRMED WITH CHANGES** |
| s01 patches (RW12-s01-1…3), with the s02 remark (RW12-s02-1) | **CONFIRMED** |

The mathematics of the repair is right, and it covers every place the gap mattered. The three changes are all
n-level. (1) One sentence in W-RR12-4 is false at F_I as worded. (2) (D7) still states the old sign claim that the
repair removed from prop:ii-f-2-5. (3) The gloss in lem:ii-f-3-5 still asserts full monotonicity. None of them changes
an argument. The corrected set is C-W12/patches.final.json: R-W-RR12's ten patches, with W-RR12-4 amended and two
new patches. It replaces R-W-RR12/patches.final.json.

## 1. What had to be shown

RR12-M1 found three defects in the old prop:ii-f-2-5:
- **(i)** the sign of ς𝖧𝖻 was needed on a neighbourhood U_0, but admissibility gives it only on the characteristic
  set (def:ii-c-2-4 (1), prop:ii-c-5-1 (2), and eq:ii-f-1-17 pulled back);
- **(ii)** the field of P̃ = z⁻¹P at z = 1 + iy is not the field at z = 1, off o_sf;
- **(iii)** nothing handled ρ_sf > 0, where (D7) puts −2χ̃(ς𝖧𝖻) log ρ_sf⁻¹ on the whole support of the commutant.

The repair has to supply a hypothesis that the sources do give, and a proof under it.

## 2. prop:ii-f-2-5 as patched (W-RR12-2, W-RR12-3): correct

1. **Statement.** The monotonicity condition ς𝖧_z𝖻 ≤ g_z Re(λ_zw_𝐦⁻¹𝐠_z) + ℓr_z is weaker than the old one. Setting
   g = r = 0 gives the old condition back. The added requirement that U_0 ⊂ 𝒫_ι have compact closure at finite
   frequencies costs nothing: γ lies at finite frequencies and is compact, and a smaller U_0 only weakens what is
   asked of 𝖻 and of G.
2. **Device (1).** f_z := ς𝖧_z𝖻 − g_z Re(…) − ℓr_z is smooth near 𝒫_ι and ≤ 0 on U_0 ⊂ {ρ_sf = 0}, so f_z ≤ C_fρ_sf
   on Ū_1. This is s02's decay-order device (f_r ≤ C_rρ, κ_r ≥ 0) with ρ_sf in place of ρ. κ_b ≥ 0 meets
   lem:ii-f-2-2 (e), and the rest is bounded, since ρ log ρ⁻¹ ≤ e⁻¹ (c02 (d)). This closes defect (iii) inside the
   proposition.
3. **Device (2).** q = 2w_(2𝐨)w_𝐦⁻¹φ²g_z log ρ_sf⁻¹ ∈ S^(2𝐨−𝐦+ϵ𝐞), and T = ½(Op(q)λ𝐏 + adj).
   - The principal symbol of T is q Re(λ𝐠). That is exactly the g-part of the factor w_(2𝐨)φ²·2(ς𝖧_z𝖻) log ρ_sf⁻¹
     in the symbol of ςC from s02's Step 1.
   - The error of T lies in the remainder class.
   - The bound runs ⟨Tu,u⟩ = Re⟨λ𝐏u, Op(q)*u⟩ ≤ ‖G𝐏u‖_(𝐨−𝐦+𝐞)‖Gu‖_(𝐨−(1−ϵ)𝐞) + residual.
   - The mapping Op(q)*: H^(𝐨−(1−ϵ)𝐞) → H^(−𝐨+𝐦−𝐞) checks componentwise (c02 (g)). With ϵ ≤ ½, the last norm is
     ≤ ‖Gu‖_(𝐨−½𝐞), which the iteration carries.
   - T is bounded from above, which is the sign the ‖Bu‖² identity needs: a positive term of ςC is added to ‖Bu‖².
4. **Device (3).**
   - **|ℓ| ≤ Ch.** Use h ≤ 2ρ_sf. Since ρ_sf = h/(h + ρ_K) ≥ h/2 for h, ρ_K ≤ 1 (c02 (d)), the term is bounded and
     goes into β.
   - **Case (B), the symbol.** The term is the principal symbol of T_r = 2ℓ Re Σ(D_jǍ)*M̃_(jk)W_kǍ. That requires
     σ((D_j)*M̃W_k) = d_jM̃ Im σ(W_k). This holds exactly when M̃ is real; complex M̃ gives an imaginary symbol (c02 (b)).
   - **Case (B), the bound.** Cauchy–Schwarz for the form needs M̃ ≥ 0; an indefinite M̃ fails it (c02 (a)). It also
     needs ℓ ≥ 0. Case (B) is used only for Im z ≥ 0, and (D3) has ℓ ∈ [0, 2].
   - **Absorption.** The W-sum is ≤ ½⟨F_Bu,u⟩ by rem:i-b-4-7 (b), so ½F_B is left with its absorbing sign.
   - **Remainder.** R_D has sf order 2𝖻 − 1 + 2ϵ there, which equals that of Ψ^(2𝐨−𝐞+2ϵ𝐞) (c02 (g)). Over a compact
     subset of (ι⁺)° at finite frequencies, only the sf order counts, and w_(𝐦−𝐞) ≍ ρ_sf.
   - **Order.** "Which lies in Ψ^(−(1−ϵ)𝐞) there" reads correctly as referring to D_j.
5. **Iteration and chaining.** None of (1)–(3) depends on the order, so (D5) and the chaining are untouched.

R-W-RR12's two n-points hold where they are used. ⟨Tu,u⟩ is carried through the identity of lem:i-b-3-3 as one more
term. M̃ is real, M̃ ≥ 0 and ℓ ≥ 0 at every use: in lem:ii-f-3-4 (c)/(e) through lem:ii-f-3-2 (c), and componentwise in
prop:ii-f-4-3 as M̃ ⊗ Id.

## 3. What lem:ii-f-3-4 (c)/(e) supply (W-RR12-4, W-RR12-5): correct, one wording fix

1. **𝖧𝖻_+ ≤ g p̂ near Σ_1.** Hadamard's lemma with a retraction onto Σ_1 gives this from the sign on Σ_1, once p̂ is a
   defining function of Σ_1. The example b_k = b_0 + kRp̂ separates the two hypotheses (c01 (d)):
   - 𝖧b_k − 𝖧b_0 = g p̂ with g = 2kR(1 + (1+2R)ξ), exactly;
   - 𝖧b_k > 0 off Σ_1 near o_sf (4.018·10⁻³ at R = 1, ξ = 10⁻³, η = 0, k = 1);
   - so the old hypothesis fails and the new one holds.
2. **For P.** z ∈ 𝒵⁺_h has Re z = 1, and G is affine in z with real coefficients. So Re G_(ι,z) = G_(ι,1), 𝖧_z = 𝖧,
   λ = 1 and r = 0.
3. **For P̃ at z = 1 + iy.**
   - Re z⁻¹ − 1 = −yℓ and Im z⁻¹ = −ℓ with ℓ = y/(1+y²).
   - Re(z⁻¹G_z) = G_1 − yℓσ(𝒜), Re(z·z⁻¹G_z) = G_1, and Im(z⁻¹G_z) = −ℓσ(𝒜). All three hold exactly in both charts
     (c01 (a)–(b)), and the charts agree on their overlap.
   - So λ_z = z and r_z = −yw_(𝐦−𝐞)⁻¹H_(σ(𝒜))𝖻_+.
   - r_z vanishes on o_sf, because σ(𝒜) is quadratic in the fibre.
   - Hadamard's lemma writes r_z = Σ c_jM̃_(jk) Im σ(W_k). This is solvable because M̃ is diagonal and positive there,
     hence invertible. A singular M̃ would not do (c02 (c)).
   - For Im z < 0, the |ℓ| ≤ Ch case allows any r_z.
4. **Segments of o_sf.** Only segments over compact subsets of (ι⁺)° are asked of (B). The ends are inside the
   neighbourhoods of R_(cf,out) (R4) and R_(ℐ⁺,out) (R2), so assembly steps (6) and (7) still cover o_sf.
5. **𝒵^i.** The order is the constant 𝖻_mid, so the condition is trivial.
6. **Wording at F_I.** The sentence "G_(ι,1) is in each fibre the linear form −σ(Q_1) (… −x_I²ξ near F_I), which is not
   0, plus the positive definite form σ(𝒜) …, so its fibre differential vanishes only at its minimum, where
   G_(ι,1) < 0" is false at x_I = 0. There G_(ι,1) = x_I²[…] vanishes identically in the fibre (c01 (c), negative
   control). That matters, because the curves of (d)(2) lie over sf° ∪ F_I°. The conclusion that p̂ is a defining
   function is true, because w_𝐦 carries ρ_0f² ≍ x_I² (eq:ii-f-2-1, eq:ii-f-2-2):
   - near F_K, p̂ is a positive function times 2ξ_cħ + σ(𝒜), with critical value −1/(1+2R);
   - near F_I, p̂ is a positive function times −ξ + x_I⁻²σ(𝒜), with critical value −1/(2+x_I²) (c01 (c)).

   **Change:** W-RR12-4 is amended to state it this way. Nothing else in the patch changes, except the rewrapping of
   the paragraph.

## 4. The adjoint and the systems (W-RR12-6, prop:ii-f-4-3): correct

- **The adjoint.** For 𝐏* with ς = −1, −𝖧_z(−𝖻 − 1) = 𝖧_z𝖻. The principal symbol of 𝐏* is the conjugate of 𝐠, so
  Re(λ̄ ḡ) = Re(λg). Im 𝐏* = −Im 𝐏 flips ε_♭ and keeps ℓ. So the same g_z and r_z serve, with λ̄_z.
- **prop:ii-f-4-3.**
  - Its Step 1 uses lem:ii-f-3-4 for c_zP^(k).
  - The principal symbol there is G Id, scalar, so the condition and T are unchanged.
  - P″ ∈ Ψ^(𝐦−𝐞) enters only β and 𝒫_1.
  - Case (B) holds componentwise: 𝒜 ⊗ Id, with M̃ ⊗ Id real, scalar and ≥ 0.

## 5. (D7) still states the old claim (new patch C-W12-1)

prop:ii-f-2-3 transfers prop:i-b-4-5 "with the proofs given there" under (D1)–(D9). (D7) says the term built from 𝖻
"becomes −2χ̃(ς𝖧𝖻) log ρ_sf⁻¹ ≥ 0". That is defect (iii) as printed. By (D1), U_0 ⊂ 𝒫_ι, and χ̃ lives on the total
space, where ρ_sf > 0. R-W-RR12/REVIEW.md §1 names this, and W-RR12-3 repairs it inside prop:ii-f-2-5 only. The
proof of prop:ii-f-2-5 opens with "[[prop:i-b-4-5]] … under the dictionary", so a reader meets (D7)'s
unconditional "≥ 0" and then a proposition that allows ς𝖧_z𝖻 > 0 off Σ_1.

**Change:** (D7) now builds the term by the decay-order device: ς𝖧𝖻 ≤ C_bρ_sf on Ū_1, and
κ_b := 2χ̃(C_bρ_sf − ς𝖧𝖻) log ρ_sf⁻¹ ≥ 0, with a bounded rest in β. It ends by noting that prop:ii-f-2-5 applies the
same device to a part of ς𝖧_z𝖻. The transferred prop:i-b-4-5 is consumed only through prop:ii-f-2-5 (I grepped every
chapter), so no argument moves; the dictionary simply stops asserting what it cannot.

## 6. lem:ii-f-3-5 still asserts full monotonicity (new patch C-W12-2)

The order is "admissible … in the sense of [[sec:i-a-1-4]]: non-increasing along the boundary flow … and constant
near R_in, R_out". After W-RR12-1, the orders paragraph gives the sign only on the characteristic set ("off it no sign
is assumed"). (O2) of def:i-a-admissible asks for nothing more, but the gloss says more than either.

**Change:** the gloss now reads "… on its characteristic set, which is what (O2) of [[def:i-a-admissible]] asks …".
The lemma's use of thm:i-a-7-2 (1) then rests on (O2) alone, and the s01 patches make that use valid (§7). This is
where the two halves of the repair meet.

## 7. s01 (RW12-s01-1…3) and s02 (RW12-s02-1): confirmed

1. **(d) is weakened.** It now holds in its old form, or holds only on F ∩ {p = 0} when d(w⁻¹p)|_F ≠ 0 on γ. The old
   proof stands for the first form, so every earlier use still holds.
2. **The second-form proof.**
   - Shrinking δ and δ₁ gives a retraction of O onto {p̂ = 0}. A defining function suffices, and 𝖧_f p̂ = 0 on
     {p = 0} makes dp̂ transverse to γ's flow-out.
   - Hadamard's lemma gives 𝖧_f𝗄 = f_− + g̃p̂, with f_− = (𝖧_f𝗄)∘π ≤ 0 (c02 (f) exactly, on an example).
   - Putting f_− into Q_ε and Λ_ϱ leaves the old construction intact. The new term is 2μǎ²g̃p̂ log ϱ⁻¹ = q_εp, with
     q_ε ∈ S^(2𝐬−𝐦+δ𝟏).
   - T_ε = ½(Op(q_ε)P + adj) has principal symbol q_εp Id. The cross term is ½i[Op(q_ε), P_I], one order lower even
     when P_I^abs is of top order.
   - The bound runs through Op(q_ε)^(∗h): H^(𝐬−𝟏+δ𝟏) → H^(−𝐬+𝐦−𝟏) (c02 (g)), and so through (e) of lem:i-a-3-1
     read with rem:i-a-3-3. For fixed ε, the limit t → 0 is as in Step 1.
3. **No circularity.** The proof cites only lem:i-a-3-1, rem:i-a-3-3 and eq:i-a-3-1, which come before it and do not
   use it.
4. **RW12-s01-3.** (O2) gives the second form at the boundary face. g_(σ₀) = 2σ₀ξ + ξ² + |η|² has fibre differential
   zero only at ξ = −σ₀, η = 0, where g = −σ₀² ≠ 0, using σ₀ ≠ 0 from def:i-a-admissible. The case σ₀ = 0 fails, as
   the negative control shows (c01 (e)).
5. **thm:i-a-7-2.** Its proof uses prop:i-a-5-2 in use (ii), at step (D) ("the order monotone by (O2)") and at (D*)
   (the backward field, where the dual order is minus the order). Both are covered.
6. **s02.** RW12-s02-1 qualifies the remark after cor:i-b-4-6-prime correctly. A term bounded by a multiple of the
   symbol of P is absorbed through P, as in prop:i-a-5-2. Nothing else in s02 changes.

## 8. Later uses

I grepped every chapter, including 00-front, 01-introduction, 03-theorems, 90-scope and 95/96. None of those five
cites any of the changed labels, and their statements depend only on statements that are unchanged. So they still
hold.

| Result changed | Where used | Still holds as used? |
|---|---|---|
| prop:ii-f-2-5 (weaker hypothesis) | s08 lem:ii-f-3-3 (R3)/(R4) proofs (the \|ℓ\| ≤ Ch microlocal clause); lem:ii-f-3-4 (c), (d)(2), (4), (6), (e); prop:ii-f-4-3 Step 1 | Yes; each now has its condition stated |
| | s16 lem:iii-g-4-5, prop:iii-g-4-6 (2), (5), (6) | Yes. 𝖻 of lem:iii-g-4-2 is non-increasing on a neighbourhood of Σ, so g = r = 0 works. z⁻¹P has \|ℓ\| ≤ C_ϰh, so any r_z is allowed |
| lem:ii-f-3-4 (proof (c)/(e)) | s08 (d), (e), adjoint, prop:ii-f-4-3; s16 l.900 ("steps (3)–(5)") | Yes. The statement is unchanged and the step numbering is unchanged |
| prop:ii-f-3-1 | s08; s19 l.1017 | Yes. The statement is unchanged; the adjoint now rests on W-RR12-6 |
| prop:ii-f-4-3 | s09 l.202 | Yes. The statement is unchanged |
| lem:ii-f-3-5 (C-W12-2 gloss) | s16 lem:iii-g-4-2, lem:iii-g-4-5 | Yes. s16 supplies (O2)-admissibility, which is exactly what the gloss now says |
| orders paragraph (W-RR12-1) | lem:ii-f-3-4 (c), lem:ii-f-3-5, the adjoint, l.1065 (constant shift) | Yes, each as repaired |
| (D7) (C-W12-1) | prop:ii-f-2-3 (transfer of prop:i-b-4-5, lem:i-b-5-1), prop:ii-f-2-5 | Yes. In lem:i-b-5-1, 𝖻 is constant near the radial sets |
| prop:i-a-5-2 (d), second form added | s02 remark (patched) | Yes |
| | s03 ll.391, 420, 470 (fibre infinity, constant order) | Yes, first form |
| | s16 ll.338, 387, 405, 505 (fibre infinity or constant order) | Yes, first form |
| | s14 ll.3254, 3259, 3282, 3303 (with rem (ii), along Char_σ) | Yes, and these need the second form. def:iv6-0-2 asks for σ𝖧ℓ ≤ 0 on Char_σ only. Its G_σ = (ξ − σ)² + \|η\|² − 1 is g_σ with ξ ↦ −ξ, with one critical point, where G = −1 (c01 (e2)) |
| | s04 l.2289, citing (d) as "the standard form of the hypothesis" | Yes, as a citation of its first form. The remark's counterexample concerns localisation near WF′(B), not the restriction to Char, so the second form does not touch it. No change proposed |
| rem:i-a-5-2-uses (ii) | s01 thm:i-a-7-2 (D)/(D*); s14 (3×) | Yes |
| thm:i-a-7-2 (proof completed, statement unchanged) | s01, s02, s03, s08 (lem:ii-f-3-5, prop:ii-f-4-3), s10, s13, s14, s15, s18, s19, s20, 66, 70 (about 92 citations) | Yes. They use the statement |
| lem:i-a-7-1 | not changed | Not applicable |

## 9. Overlap with other units

The only patch files under fullread/ and pubaudit/ that name 20-s01, 21-s02 or 27-s08 are:
- RR04/patches.json: two on 20-s01, still pending;
- RR05/patches.json and RR05/patches.final.json: on 21-s02, pending;
- W-RR12/patches.json and RR12/patches.json, which are superseded;
- pubaudit/front/work/literal.json, which is an inventory, not patches.

pubaudit/front-c/27-s08 differs from the repository only in two headings (lines 1096 and 1664), and no patch here
touches them.

checks/overlap.py tested the following, and all passed:
- RR12 and then the C-W12 set apply with every old string occurring exactly once, both to the repository text and to
  front-c's copy;
- no pending foreign old string intersects any of our spans;
- foreign-then-ours and ours-then-foreign give byte-identical text;
- a fabricated overlapping patch is detected (negative control).

A scan of every JSON patch file found no old string from these chapters filed under another file name.

## 10. Computation

All checks are exact: sympy 1.14.0 under python 3.13.18. No floating point carries a conclusion.
- **checks/c01_symbols.py.** Symbol identities in both charts; the defining-function claims, with two negative controls
  (G at x_I = 0, and an indefinite form); tangency and the b_k example; g_(σ₀); and the constraint-damping chapter's
  G_σ. 28 PASS.
- **checks/c02_forms.py.** Cauchy–Schwarz (indefinite M fails), realness (complex M fails), Hadamard solvability
  (singular M fails), ρ log ρ⁻¹ ≤ e⁻¹, h ≤ 2ρ_sf, device (1) (f > 0 at ρ = 0 fails), the retraction, and the order
  bookkeeping. 17 PASS.
- **checks/build_patches.py** builds the corrected set. **checks/apply_cw12.py** applies RR12 and then C-W12, checking
  occurrence, the 120-character limit, forbidden wrapped-line starts (| = - + * > − and "N."), and that no file or
  program names enter the text. It has four negative controls, and all 20 patches pass.
- chkpatch.py: 12 patches, 0 bad.
- On the patched copy, assemble --check and lint --chapters (python3.11) report labels 5511, problems 0; 62 files,
  0 hits.
- The full log is checks/RESULTS.txt.

## 11. The corrected set

C-W12/patches.final.json has 12 patches. Every old string occurs once after RR12's set is applied.
- W-RR12-1, -2, -3, -5, -6, RW12-s01-1, -2, -3 and RW12-s02-1 are byte-identical to R-W-RR12's.
- W-RR12-4 has the same old string. Its new text replaces the sentence on the defining function (§3) and rewraps the
  paragraph.
- C-W12-1 (27-s08, (D7)) is new: §5.
- C-W12-2 (27-s08, lem:ii-f-3-5) is new: §6.

## Confidence

- **Ch 18 repair:** about 88 %. The algebra and the order bookkeeping are checked exactly. What remains is the level of
  rigour already accepted for the transfer: Ū_1 ∩ {ρ_sf = 0} ⊂ U_0, and the remainder class at finite frequencies over
  compact sets.
- **s01 patches:** about 85 %. The weak point is the same: the extension off F of f_− and g̃ "as z and y are extended",
  which I accept at the level of the surrounding proof.
- **Later uses:** about 90 %.
