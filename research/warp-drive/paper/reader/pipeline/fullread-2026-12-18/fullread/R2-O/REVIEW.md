# Second reading, batch O

Brief: BRIEF-RR2.md (md5 aa9d85e75675496d48db9b5e0c1b4ddc). Started 2026-12-18 07:17:25 UTC; this review written
2026-12-18 07:45:51 UTC. P is research/warp-drive/paper/reader/ and S is the session scratchpad. Line numbers refer to
P/chapters/ as it stands. 45-s26-exterior.md has md5 1fa105a6b446c54cf74acfc937e5e9a6 before and after this reading.
Nothing was written in the repository.

## RR31 (Ch 37, 45-s26-exterior.md): CONFIRMED WITH CHANGES

Referee's files: RR31/FINDINGS.md (md5 eea8f13a1eb084512154b37f30e528d1) and RR31/patches.json
(md5 6688cafaf2eba02ce7ea69ce4c560794, 4 entries). Output: RR31/patches.final.json
(md5 dd5ddd4cbbc28a83a0265d9a409e7b01, 4 entries). Of these, the two RR31-m1 entries and the RR31-m2 entry are
corrected. The RR31-n1 entry is kept as the referee wrote it. There are no RR31-r2 patches.

| finding | verdict | grade | patch |
|---|---|---|---|
| RR31-m1 | CONFIRMED | m (kept) | both entries corrected |
| RR31-m2 | CONFIRMED | m (kept) | corrected (keeps the printed count J) |
| RR31-n1 | CONFIRMED | n | kept; the referee's reason is inaccurate, the patch is right |

### RR31-m1: CONFIRMED, grade m

**The gap is real.** The statements claim every c < c_♯, but the proofs absorb for "c small".

- prop:iv-3-1 (45:355–363) is stated for Ω ⊂ {x_I < c}, c < c_♯ (45:345). c_♯ is fixed by three geometric conditions only (45:324–343).
- prop:iv1-2-2 (45:645–653) is stated for "Ω, Σ_in, Σ_fin as in [[sec:iv-3]]", so also for every c < c_♯.
- The proofs absorb several terms "for c small" or "for x_I small":
  - in prop:iv-3-1, at k = 0 (45:441–444) and in the induction (45:454);
  - in prop:iv1-2-2, at 45:682 (L̃_g), 45:703–704 (commutators and the x_Ia_i terms) and 45:726 (the ã-term, "absorbed near ℐ⁺").
- None of these thresholds is among the conditions defining c_♯. Each depends on k (or m), α₀, α_I and κ.
- Check D (below) makes this explicit at k = 0. Add a model error x_I·Y₀² to the operator. Its contribution to Q has Y₀²-coefficient −(4α₀ + 4α_Iκ − 4α_I − κ − 1)/2 times x_Iw². The coercive coefficient is 4|α_I|. So absorption needs c·|that coefficient| < 4|α_I|. The threshold tends to 0 as α_I → 0⁻, except on the line α₀ = (1 + κ)/4. It is not a geometric constant.

**Why the grade is m, not M.**

- The device the repair needs is already in the chapter. It glues the estimate near ℐ⁺ with prop:iv-4-1 and the compact-set estimate (rem:iv-4-2, 45:502–514).
- For the system's basic estimate the text already does this at 45:689–691: "Away from ℐ⁺, the argument of the proof of [[prop:iv-4-1]] applies to the system … [[rem:iv-4-2]] glues the pieces". The referee does not cite this.
- What is missing is the same step for the scalar proposition and for the commuted estimates at every order.
- prop:iv-4-1 itself needs ρ ≤ ρ₁ with ρ₁ small depending on δ (45:466–470), but it asks no smallness of x_I.

**The uniform statement is used downstream, so the repair is needed and not cosmetic.**

- R₀ is fixed once and depends on the c of lem:iv2-2-1. The text says that choice "does not involve r₀ (it is the smallness of x_I in [[prop:iv-3-1]] and [[prop:iv1-2-2]])" (45:121–126).
- lem:iv2-2-1 (45:1007–1011) fixes c "so small that [[prop:iv1-2-2]] holds on Ω_c". If the threshold depends on m, as the proofs give it, that c depends on the order. Then R₀ is not one radius for all orders.
- thm:iii-c1-2-1 and every k later need all orders at a fixed r₀.
- With the repair, prop:iv1-2-2 holds for every c < c_♯ with a constant depending on c. Then:
  - "so small" in lem:iv2-2-1 reduces to geometry (Ω_c ⊂ {x_I < c^(1/2)}, c^(1/2) < c_♯);
  - the parenthetical at 45:125–126 is true in substance;
  - Ch 38's "this is a smallness of x′_I, which involves no other choice" (46:653–655) becomes true.

**Uses checked.** Every use is covered by the repaired statement, with C depending on the fixed c:

- Ch 37:
  - lem:iv2-2-1 (45:1007);
  - lem:iv2-2-3 (45:1062–1099, including 1098–1099);
  - cor:iv2-4-1 (45:1529–1530);
  - the χ_I-space of 45:825;
  - thm:iii-c1-3-1 Step 1, where prop:iv1-2-2 enters through [[eq:iii-c1-2-2]] at raised weights α₁.
- Ch 38 (46-s27-nonlinear.md): 46:280–290, 46:640–670, 46:720–770.
- 65-harmonic-structure.md: 65:830–900. There c_1 is chosen per weight and "every condition on c_♮ … being an upper bound", which is consistent with either reading.
- No use needs the constant to be uniform in c. Each use fixes c first.

**Repair.** The referee's two patches are correct in substance. I corrected three imprecisions.

1. *First patch: "lies … near I₀".* The patch says Ω ∩ {x_I > c_k/2} "lies away from ℐ⁺ and so near I₀ inside a set {τ ≤ 1 − δ}". Only its part where ρ is small lies near I₀. The rest is compact. The patch's next clause already invokes the compact-set estimate, so this is a wording error, not a gap. The final text says which part is which.
2. *First patch: "no smallness of the domain".* The patch says prop:iv-4-1 uses "no smallness of the domain". That is false: prop:iv-4-1 needs ρ ≤ ρ₁ small. The point is that it uses no smallness of x_I, and the final text says so.
3. *Second patch.* It omitted the compact-set estimate. It also left the statement's constant list ("C depending on m, k, α₀, α_I and the classes", 45:653) without the dependence on c that the gluing introduces. prop:iv-3-1's statement already lists c. The final text adds both. It names the threshold c_m, says it depends on m, k, α₀, α_I, and points to the part *Every c < c_♯* of the proof of prop:iv-3-1. This uses the run-in style of "the part *Low orders* of that proof" at 45:1076.

Notes on the corrected patches:

- The forward reference to the tame form of the proof of lem:iv2-2-2 is the referee's. It is not circular: that proof cites prop:iv1-2-2's proof only for the remark at 45:689–691 (principal part scalar, first-order terms absorbed by e^(−Λτ)), not for its result.
- The order of solution is consistent:
  - {x_I > c_k/2} is the past side of the spacelike x_I⁻¹(c_k/2), because x_I decreases to 0 at ℐ⁺;
  - the second region starts at x_I⁻¹(c_k), which is spacelike by eq:iv-3-1.

The quotations from [Hin23a] in FINDINGS.md were not re-checked. No network was used, and they are not in any patch.

### RR31-m2: CONFIRMED, grade m

**The finding.** The hypotheses at 45:1546–1547 give ℓ₀ ∉ Re π₁ℰ₀, ℓ_I < ℓ₀, ℓ_I < 3/2 + (1 − e_C)(1 − v_C)γ_C and ℓ_I ∉ 3/2 + σ_Υ. They do not give ℓ_I ∉ Re π₁ℰ₀. So the parenthesis at 45:1621–1622, "which is not needed if α′ = ℓ_I, by the hypotheses", is wrong.

**The condition is needed.**

- The slot integrations of Step 2 apply lem:iii-a-3-2. Its hypothesis is Re(w + z) ≠ β for all (w, 0) ∈ E (30:1670–1671).
- Lowering ν cannot help once α′ = ℓ_I.
- Check A shows the hypothesis is not removable. With β = Re w, u = y^w log log(1/y) solves (w − y∂_y)u = y^w/log(1/y). The right side lies in y^w L²(dy/y), but y^(−w)u − c lies outside L²(dy/y) for every c. The control, β = w + ¼, is finite.

**Downstream: no result is affected.** Every application already has ℓ_I ∉ Re π₁ℰ₀, because ℰ₀ ⊂ ℰ_I^C:

- 46-s27-nonlinear.md row d2 (46:1815–1860), and (H4) of 41-s22-kerr-face.md (near 41:120) through prop:iii-i1-3-1 (38:1336–1338), require ℓ_I ∉ Re π₁ℰ_I^C;
- 63-own-data.md puts ℓ_I off the exclusion sets (63:200–300);
- the computational point of 71-explicit-constants.md (71:5472–5575) has ℰ₀ = {(j, 0)} and non-integer ℓ_I.

So the gap is in the theorem as stated, not in its uses.

**The δ-shift repair is right.**

- All hypotheses on ℓ_I are strict, so they survive a small δ.
- Re π₁ℰ₀ is discrete, with finitely many points below any bound.
- Slots (i)–(iv) need only ℓ_I + δ < 3/2 + (1 − e_C)(1 − v_C)γ_C and ℓ_I + δ < ℓ₀.
- The inclusion of classes holds by def:s11-b-analysis (5). The expansion there runs over Re z ≤ α_H. A term with real part in (ℓ_I, ℓ_I + δ] lies in the remainder at ℓ_I. A term at real part exactly ℓ_I is an expansion term at both weights. Check B confirms this: the term at Re z = α + 1/10 is finite (75000), and the control at Re z = α is infinite.

**Correction to the referee's patch.** The referee wrote "the count of repetitions below has ℓ_I + δ in place of ℓ_I". That changes the printed bound J ≤ 4(ℓ_I − ℓ^♭_I) + 1 (45:1658). The bound is quoted downstream in lem:uc-data-losses (iv) (71:5495) and used numerically at 71:5690 ("< 11 so J ≤ 10") and 71:5723 ("< 9 so J ≤ 8").

The final patch keeps the printed bound instead. It adds to the choice of δ that no integer lies in (4(ℓ_I − ℓ^♭_I) + 1, 4(ℓ_I + δ − ℓ^♭_I) + 1). This is enough:

- with steps ν > ¼, J − 1 steps stay below the target, so J < 4(ℓ_I + δ − ℓ^♭_I) + 1 strictly;
- with no integer in that open interval, J ≤ 4(ℓ_I − ℓ^♭_I) + 1;
- such a δ exists: δ < ¼ when the left end is an integer, and δ < (⌈y⌉ − y)/4 otherwise.

Check C confirms the bound over 3000 draws, and its control (δ = ½) violates it.

The final text also writes "run Step 2" for "run this step", and states why the class inclusion holds. 63:271 ("below ℓ_I") is unaffected in practice, since the shift is never triggered there.

### RR31-n1: CONFIRMED, patch kept

- At 45:680–682, γ′ < min(1, 2 min Re ℱ − 2, 2ℓ_I − 2) is right, because the part of L̃_g in x_I C^∞ gives only O(c).
- The referee's reason, that both exceed 1 in this chapter, is inaccurate. For ℱ = ⋃(3j/2, 0) of sec:iv2-0, 2 min Re ℱ − 2 = 1 exactly. The slip shows for ℱ = (2, 0), which 45:536 admits.
- Check E prints the range: it is > 1 for (min Re ℱ, ℓ_I) = (2, 7/4) and (2, 5/2), and exactly 1 for (3/2, 7/4).
- The patch is correct either way.

### Own findings

None graded in this unit. The corrections above belong to the referee's findings. The local look covered the 20 lines around 45:441–455, 45:680–730 and 45:1610–1630, and the cited statements: prop:iv-4-1, rem:iv-4-2, lem:iv2-2-1, lem:iv2-2-2, def:s11-b-analysis (5), lem:iii-a-1-2 and lem:iii-a-3-2. It found:

- the existing gluing at 45:689–691, which bears on the grade of m1;
- the missing c in the constant list of prop:iv1-2-2, now in the m1 patch;
- the need to keep ν > ¼ after "lower ν slightly". This is implicit in "ν > ¼" at 45:1658, so it is not a finding.
- The case ℓ_I ≤ ℓ^♭_I is covered by the same class inclusion, with J = 0. Not a finding.

Out of unit, ungraded, low confidence, for the reader of 46-s27-nonlinear.md (Ch 38):

- 46:287 decreases c "which nothing chosen before it depends on".
- But 45:121–126 makes R₀ depend on the c of lem:iv2-2-1, through the "r₀ large" clauses (lem:iv2-2-3, where prop:iv-4-1 is used with δ = c/8 and ρ₁ = ρ₁(δ)).
- If Ch 38's smaller c is fed back into lem:iv2-2-1, R₀ may need re-fixing.
- My own estimate suggests the τ′-bound is uniform in c once r₀ ≥ 4|C″| + 4, but prop:iv-4-1 as stated needs ρ₁(δ). I did not settle this.

### Patch mechanics and assembly

- **r2_patch_mechanics.py on RR31/patches.final.json against P/chapters:**
  - "patches 4, problems 0";
  - each old string occurs exactly once, and the old strings do not overlap;
  - the longest new lines are 109, 112, 109 and 110 characters (all ≤ 120);
  - no file or program names and no code in the new text;
  - every [[…]] resolves.
  - Its selftest reports all four negative controls: absent, twice, a 121-character line, a bad label.
- **The same on the referee's patches.json:** "patches 4, problems 0".
- **Copies of P**, each with assemble.py, lint.py, STYLE.md, OUTLINE.md and chapters/ (P has no computations/ directory). The two scripts were run only on these copies, never on P, and plain assemble.py was never run.

| copy | patched 45 md5 | assemble.py --check | lint.py --chapters |
|---|---|---|---|
| unpatched (R2-O/copy-base) | — | labels 5511, computations cited 0, problems 0 | 62 file(s), 5511 label(s) defined, 0 hit(s) |
| referee's patches (R2-O/copy-ref) | 8731950f67a0200cdb14b1b7825c010c | same | same |
| final patches (R2-O/copy-final) | 82bfa383bf932ca801b85ed836543cb0 | same | same |

- P's 45-s26-exterior.md md5 is unchanged, and git reports no change under P.
- Note: STYLE.md:56 allows source lines of 121 characters, and the chapter has many. The brief's limit of 120 was applied to new lines only.

### The referee's checks

All five were run and all pass, but several lines cannot fail:

- **c1_coordinates.py:** all True. Item (h) prints η(V, V) with a remark and is not a test.
- **c2_energy_identity.py:** all identities True. The "det of per-slot form" and "L1 norm" lines are prints that cannot fail. c2 does not test the m1 threshold; check D does.
- **c3_commutator_identity.py:** all True for l = 1 to 5.
- **c4_series_and_coords.py:** all True. Its "J <= 4(l_I - l_flat_I) + 1" line tests ⌈x⌉ ≤ x + 1, which cannot fail, so it is not evidence for the count.
- **c5_build_patches.py:** written to R2-O/c5-rebuilt.json so that RR31/patches.json was not overwritten. It reports "all ok: True", and its output is byte-identical to RR31/patches.json. Its "max line length after all patches: 121" comes from lines already in the chapter, not from the patches.

### My checks (S/fullread/R2-O/checks/)

- **r2_m2_borderline.py** (md5 333f863e57b5e8175ba9c7a0a054e8fa; sympy, exact rationals):
  - (A) the counterexample showing lem:iii-a-3-2's hypothesis is needed, with control;
  - (B) the class inclusion at Re z = α + 1/10, with control at Re z = α;
  - (C) the count J under the δ rule, 3000 draws, with a control that fails.
- **r2_m1_threshold.py** (md5 db79fc7b6b2b00def299b26a63103468):
  - (D) the m1 absorption threshold: the third-order terms cancel, and the Y₀²-coefficient is as stated above, with the control that Q ≡ 0 without the error term;
  - (E) the n1 range.
- **r2_patch_mechanics.py** (md5 f55c7685f03c6e394b8d858ea6db8ba8): the patch checks and their application to a copy, with a guard refusing P as the target, and the selftest above.
- **r2_build_final.py** (md5 7c5793441d3b7702a98f596d90f906fb): builds patches.final.json from patches.json, asserting new lines ≤ 120.

Tools: Python 3.13.18 and sympy 1.14.0, all run with python3 -I at nice 19, single-threaded, under the brief's limits. No network and no other services were used.
