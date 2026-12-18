# R2-AB: second reading of batch AB

- **Unit:** RR58, Ch 57, chapter file 87-ten-l5.md, lines 5602–7295 (sections hfs to hfu).
- **Verdict for RR58: CONFIRMED WITH CHANGES.** The one finding stands, and so does its grade. The repair is correct
  and complete. The final patch keeps the referee's old string. Its new text adds a slip fix of my own, states the sign
  of |B| − |J|, and is rewrapped.
- **Written:** Fri Dec 18 08:03 UTC 2026 (from `date -u`).
- **Inputs, by md5:**
  - BRIEF-RR2.md aa9d85e7.
  - RR58/FINDINGS.md 90f8d82d.
  - RR58/patches.json 0bac10ad.
  - 87-ten-l5.md 102eaeba528380ac7603eeddbef2c08b, the version the referee read, unchanged.
  - STYLE.md 991a0b23.
- **Tools:**
  - The referee's five scripts ran under python3.13 (3.13.18) with sympy 1.14.0, python-flint 0.9.0 and mpmath 1.3.0.
  - My own check, assemble.py --check and lint.py --chapters ran under python3.11 (3.11.18), on temporary copies only.

## RR58

### RR58m1 (m), lem:tl5-hfq-theta, 87-ten-l5.md:6270–6272: CONFIRMED, grade m confirmed, repair kept with changes

**What I read.**
- The statement and the whole proof of lem:tl5-hfq-theta, 6233–6280.
- k₃^♮(μ) and the proofs of lem:tl5-hft-small (a) and (b), 6066–6106.
- eq:tl5-hfs-sum and lem:tl5-hfs-quadratic (b), 5656–5719.
- lem:tl5-hfs-linfty, 5721–5766.
- def:tl5-hf-coupling, 4252–4270, and lem:tl5-hf-linfty with k₃, 4482–4541.
- k₃^⋆, 5314.
- Every later use (listed below).

**The gap is real.**
- For Φ = D̂²Ψ_B, |B| ≤ N − 4, the nonlinear part 𝔫_Φ is the nonlinear term of the recovery. Its structure:
  - It is 𝔑′_B = 𝔑_B + Σ_(J≠B) 𝔔_BJ (𝔑_J + H^(αβ) D̂_αD̂_βΨ_J), with the factor 8/5.
  - This is the form in the proof of lem:tl5-hf-linfty at 4507–4509, in lem:tl5-hft-small (b) at 6098–6099, and
    written out at 9481 and 9526.
- In a coupled term the factor of largest order is one of two kinds:
  - in a monomial of 𝔑_J, a factor of order at most |J| − b + 2 (lem:tl5-hfs-quadratic (b), 5666–5667);
  - in the term H D̂²Ψ_J, the factor D̂²Ψ_J, of order |J| + 2, with b = 0.
- So a_(Φ′) ≤ μ^(−(|J|−b+4)/2) = μ^((b+|B|−|J|)/2) a_Φ, and likewise for r and ν.
- The text records only a_(Φ′) ≤ μ^(b/2) a_Φ and r_(Φ′) ≤ ν^(b/2) r_Φ (6270–6271). These are true, but summed with
  eq:tl5-hfs-sum they give the coupled terms with ‖𝔔_BJ‖ unweighted. The resulting constant is at least the B-term of
  k₃^♮(μ) as defined at 6074, and strictly larger when μ < 1 and some ‖𝔔_BJ‖ ≠ 0.
- So "gives 𝔫_Φ ≤ t 𝔰 (k₃^♮(μ) a_Φ 𝔈 + k₃^♮(ν) r_Φ ℜ)" (6272) does not follow from what is written.

**The grade is m.**
- The conclusion holds: the true bounds are the stronger ones, so nothing downstream breaks.
- The text does carry the weights elsewhere:
  - the induction for eq:tl5-hfq-m2 in the same proof (6256–6257);
  - lem:tl5-hft-small (b) (6101–6102);
  - rem:tl5-hfpsi-what (9667);
  - lem:tl5-hfpsi-point (b) (9539–9541), which restates this very step with a_(Φ′) ≤ μ^((|B|−|J|)/2) e μ^(b/2) a_Φ.
- None of these is cited by the proof of lem:tl5-hfq-theta, so the step as written is not repaired by them.
- They do corroborate the repair, exactly in its form.

**The sign of |B| − |J|.** It is positive for every coupling term the lemma covers.
- def:tl5-hf-coupling (4258) sums over |J| ≤ |I| with 𝔔_II the identity.
- The coupling lemma proves 𝔔_IJ′ = 0 for J′ ≠ I with |J′| ≥ |I| (10126–10128).
- The text states the same at 5497 and 9481.
- So |B| − |J| ≥ 1 for every 𝔔_BJ ≠ 0, J ≠ B, and the added factors are at most μ^(1/2) and ν^(1/2). They are gains.
- The same sign is what makes k₃^♮(·) nondecreasing, which the proof's first sentence uses (6249).

**The repair is enough.**
- With the added factors, the monomials of 𝔑_J sum by eq:tl5-hfs-sum (with ν′ = μ, and with ν′ = ν) to
  μ^((|B|−|J|)/2) 𝔠^♮_(|J|)(μ) a_Φ 𝔈 and ν^((|B|−|J|)/2) 𝔠^♮_(|J|)(ν) r_Φ ℜ, times t 𝔰.
- The term H D̂²Ψ_J, with |H| ≤ 𝔰, gives the count 1.
- Together with the factor 8/5 and the maximum over |C| ≤ N − 1, this is exactly t 𝔰 (k₃^♮(μ) a_Φ 𝔈 + k₃^♮(ν) r_Φ ℜ).
- The hypothesis 𝔰 ≤ 𝔰₀^q, with k₃^♮(μ) ≤ k₃^♮(ν), then gives (t/2)(a_Φ 𝔈 + r_Φ ℜ) as written.

**Later uses.** Neither the statement of lem:tl5-hfq-theta nor k₃^♮ changes: the repair adds a justification inside a
proof.
- Grep over chapters/: lem:tl5-hfq-theta, eq:tl5-hfq-m2, eq:tl5-hfq-small, 𝔰₀^q and k₃^♮ occur in 87-ten-l5.md only.
- The uses are at 6204, 6283–6299, 6303, 6324–6327, 6346, 6351, 6502, 6531, 6539, 6552, 6572–6591, 6689, 6702,
  6716, 6746, 6886, 6935, 6958, 7015, 7114, 7153, 7181, 7209, 7289, 7565–7567, 7594, 7764–7776, 8552, 9468–9505,
  9517–9552, 9624, 9667–9674, 9788, 9797, 9806, 9965, 10000 and 11944.
- The uses that depend on this step are the arguments with t:
  - lem:tl5-hfy-abs (6590–6591), with 𝔵 := 𝔰₁^v sup k₃^♮(ν) at level four;
  - lem:tl5-hfz-abs (6699–6702);
  - lem:tl5-hfpsi-point (b) and 9788.
- Each needs exactly the displayed bound with the weighted k₃^♮(μ) and k₃^♮(ν), which the repair supplies.
- No use relies on the weaker pointwise wording.

**The patch.** I keep the referee's old string and change the new text in three ways:
1. "b the letters on the background factors" becomes "b the number of letters on the background factors".
   - This is my finding RR58-r2-1 below. It lies inside the referee's old string, so it is folded into this entry
     rather than made a second, overlapping entry.
2. I add "where |J| < |B|", so that the reader sees that the further factors are at most 1. This answers the sign
   question at the site.
3. The lines are rewrapped to 91, 94, 92 and 80 characters, so that "With t :=" does not stand alone on a line.
- The referee's wording is otherwise kept.

### Own findings

**RR58-r2-1 (n), 87-ten-l5.md:6271.**
- "b the letters on the background factors": b is a number. Everywhere else the chapter writes "b the number of
  letters" (5667, 7901).
- The fix is in the final RR58m1 entry (see above).

**Remarks, not graded, no patch:**
- **The quotient t.** t := max_Φ |Φ(p)|/(a_Φ 𝔈 + r_Φ ℜ) (6271–6272) is undefined if ℰ_g(p) = ϱ(p) = η₀(p) = 0.
  - In that case the same steps give max_Φ |Φ(p)| ≤ (1/2) max_Φ |Φ(p)|, so the conclusion 𝔰(p) ≤ 0 still holds.
  - The text treats t as finite (9788). This is a convention, not an error.
- **The induction paragraph.** At 6256–6257 the paragraph says the couplings "carry μ^((|C|−|J|)/2) ≤ ν^((|C|−|J|)/2)".
  - The parts with ϱ in fact carry ν^((|C|−|J|)/2) directly, through R_(C′) and |C′| ≤ |J| − b. So the inequality
    is not the reason for them, but it is true, and the induction closes as the referee says.
- **An imprecision in FINDINGS.md.** It says that the unweighted constant "is larger than k₃^♮(μ) when μ < 1". It is
  at least that constant, and larger only when some coupling is nonzero. This does not affect the finding or the
  patch.
- Nothing else in 6250–6290, or in the cited statements (6066–6106, 5656–5719, 4252–4270), failed my reading.
  - The ν-weights of the first-order and η₀ steps (6264–6269) are right: Λ_a ≤ ν^(−(|B|+3)/2) ν^((1+a)/2) Λ_a needs
    a ≤ |B| + 2.
  - So is the H convention at 6261, and so is the ϱ replacement ℓ_E ≤ n − b + 1 (6275–6280).

### Patch checks (final set, 1 entry)

| Check | RR58m1 (referee) | RR58m1 (final) |
|---|---|---|
| old occurs exactly once in 87-ten-l5.md | yes, at 6271 | yes, the same old string |
| longest new line | 116 | 94 (resulting lines 91, 94, 92, 80) |
| file or program names, code, backticks, backslashes | none | none |
| label references [[...]] in new text | none | none |
| a wrapped line starting with a Markdown marker | none | none ("background", "of", "and") |

- **Overlap with other units.** RR55, RR56, RR57 and RR61 each have patches on 87-ten-l5.md, 9 in all.
  - They sit at lines 355, 2333, 2394, 4350, 4362, 11791, 11977, 12024 and 12068.
  - None of their old strings overlaps mine, and no new string contains another's old string.
  - In either order of application, every old string is still unique when its turn comes.
  - Not mine to judge, but noted: the four RR61 entries share the id RR61-n1.
- **Assemble and lint.** I copied assemble.py, lint.py, OUTLINE.md and chapters/ to S/fullread/R2-AB/tmp/base and to
  .../patched, and applied the final set to the second copy.
  - On both copies, assemble.py --check reports "labels 5511, computations cited 0, problems 0" (exit 0).
  - On both copies, lint.py --chapters reports "62 file(s), 5511 label(s) defined, 0 hit(s)" (exit 0).
  - The patched file has md5 d70b45c42ed7f1225201bc992cfadeb0.
  - Neither tool was run on P.

### The referee's checks

All five ran and passed under python3.13. Which lines are evidence:

**c5_hfq_theta_weights.py** (the only check for RR58m1).
- Line 21 checks the exponent μ^(−(|J|−b+4)/2)/μ^(−(|B|+4)/2) = μ^((b+|B|−|J|)/2).
  - It can fail: I changed the exponent to (b + |J| − |B|)/2 and the assertion fired.
  - But it tests only one line of arithmetic. The reading behind it is not tested: the order bound |J| − b + 2, the
    structure of 𝔫_Φ and the sign of |B| − |J|.
- Line 27 (val_needed = 1/100) cannot fail.
- So c5 is evidence for the arithmetic only. The finding rests on the reading above.

**c1_ksharp.py.**
- Evidence:
  - the arb bounds 𝔨_♯(1/4) < 3.3, 𝔨_♯(1/16) < 2.45, √5 < 2.24 and 𝔨_♯(1/4) < √3 + 8/3 (lines 23–28);
  - the derivative of (2 + √2𝔥)/(1 − 𝔥) (15–16);
  - g''(s), g(1) = 𝔨_♯², g(0), and the numerator of g(1) − g(0) (31–37), all against the referee's transcription of g;
  - the positivity of that numerator, by its endpoints as a concave quadratic (39);
  - the linear comparisons at 𝔥 = 0 and 1/4 (42–45), where endpoints suffice.
- Cannot fail: line 26; line 48 (1 + 𝔥/(1 − 𝔥) = 1/(1 − 𝔥)); the rational comparisons at 52–53 (16/15 against 8/5,
  and so on); line 55 (2/3 · 1/4 = 1/6); line 58 (an identity).
- The claim 𝔨_♯(𝔥)(1 − 4𝔥/3) ≤ √3 + 8/3 sits in a comment (46) and is not asserted.

**c2_leaf.py.**
- Evidence:
  - [J⁺, J⁻] = 0, Ω = 3 on ℝ⁴ and Ω = −2(ΣJ⁺² + ΣJ⁻²) (31–35);
  - C_(E,0)² = 1/12 through ζ(2) (40–41), given the reduction to m_(jj′)(0) = δ_(jj′), which is stated in a comment;
  - the polynomial identities (45–46);
  - C♯_(E,0)² ≤ 1/9 (55), an mpmath sum with a wide margin (0.0873 against 0.111) but no tail bound, so it is
    persuasive, not rigorous;
  - Σ e_j(2j + 1) = 5^r (69).
- Not a test:
  - the sign of [J₁, J₂] = −J₃ (25–28) is printed, not asserted, since either sign passes; it printed −1, which agrees
    with the text;
  - 6/12 = 1/2 and 4/3 = (2/9) · 6 (48–49) cannot fail;
  - 2/9 < 0.48² (47) is real but trivial;
  - the partial sums are orientation only, as the referee says.

**c3_counts.py.**
- Evidence:
  - β₂^♮(1) and β₂^♮(2), also with weights, against the referee's transcription of the definition;
  - the closed form 5·3^k − 3·2^k − 2 for k < 12;
  - the inequality against (7/3)(4^k − 1) for k < 400 (finitely many k; all k follow from (3/4)^k → 0, which is not
    in the script);
  - the hockey stick;
  - 6(2x)² + 36(6x)² = 1320x² (52), which matches the text's ϖ′ at 6523–6524;
  - the roots < 8 (60);
  - the identity 179Λ² + 442Λ + 42 (61).
- Cannot fail:
  - the 𝔠^Mq lines (41–44), where the referee's own expression is expanded against the text's: the counts
    "Σ|c_m| = 16" and "three monomials" are comments, not derivations;
  - the word counts (47–48);
  - 8 · 1320 ≤ 43 · 4 · 72 (63).

**c4_hfv_to_hfu.py.**
- Evidence:
  - the identities for A, and the Cauchy–Schwarz gap as an exact square;
  - the absorption solved for M;
  - the fixed-point identity R;
  - the identities of lem:tl5-hfp-words and lem:tl5-hfu-fam, the last with remainder w − 1;
  - the sums S of lem:tl5-hfu-mixed (61–62).
- Cannot fail:
  - the three 𝔗² identities (52): T2 is defined in the script as (y0 e0² + 6 y1 e1² + 36)/43, which is the text's
    definition at 6884–6886, so the check is circular;
  - 8√2, 16 and the limit 4 (21–22);
  - 4/3 (31);
  - line 58, √49 = 7 (67), and the two square identities (71, 74).
- Line 54 (𝔗 = 1 at the extreme weights) is a value check: real, but trivial.

### My check

**S/fullread/R2-AB/checks/rr58_c6_coupling_weights.py** (md5 72fb4f9fb396f411bce86df2d8254390), python3.11, exact
rationals.
- **Order profiles.** For N = 4 to 7, every |B| ≤ N − 4, every J with |J| ≤ |B| and every b ≤ |J|, it enumerates all
  order profiles of two or three solution factors with orders adding to at most |J| − b + 2. The term H D̂²Ψ_J is the
  profile (0, |J| + 2).
- **The bounds.** For each profile it verifies the following.
  - The factor of largest order satisfies the repaired bound a_(Φ′) ≤ μ^((b+|B|−|J|)/2) a_Φ, with equality attained,
    so the bound is sharp.
  - The text's bound μ^(b/2) holds, but is not sharp once |J| < |B| occurs.
  - A bound one half-power stronger fails: this is the negative control.
- **The sums.** On 200 random sets of background norms and couplings, it shows that:
  - summing with the repaired factors gives the B-term of k₃^♮ exactly (this part is bookkeeping);
  - summing with the text's factors gives a strictly larger constant whenever μ < 1 and a coupling is nonzero;
  - the B-term is nondecreasing in its argument.
- **The reading.** The structure of 𝔫_Φ and the order rule are taken from the text, as quoted above, and are not
  tested by the script.
- **Result:** all assertions passed.

### Final patch set

- **File:** S/fullread/RR58/patches.final.json, md5 263f7b9db5989ac500184ec95eb4fc51, 1 entry (RR58m1, corrected as
  above).
- **Contents:**
  - old: "b the letters on the background factors. With t :="
  - new, ⏎ marking a line break: "b the number of letters on the⏎background factors; in a term multiplied by a coupling
    𝔔_BJ, J ≠ B, where |J| < |B|, the order⏎of Φ′ is at most |J| − b + 2, and these bounds hold with the further factors
    μ^((|B|−|J|)/2)⏎and ν^((|B|−|J|)/2), which the couplings carry in k₃^♮(μ) and k₃^♮(ν). With t :="
- **Not included:** nothing was refuted. No REPAIR NEEDED.
