# R-NS06: an independent reading of N-S06 (Ch16, Step 6, prop:ii-d-3-6 below t_* = 1)

## Verdict

**CONFIRMED.** The gap is real (grade **m**), and the repair in N-S06's eleven patches is complete and correct as it
stands. **The patch set is unchanged:** no `patches.final.json` is delivered, so no apply/assemble/lint script is
needed. The notes below are all grade n. None needs a change, and none is a reason to touch the text.

Inputs, read as given:

- N-S06/FINDINGS.md, md5 dd116f091c71df730aa459eddecbc0c0.
- N-S06/patches.json, md5 5610c7f5f88f899b6e75f2ca95c9aaa5 (ten patches in 25-s06, one in 28-s09).

Text built here:

- `R-NS06/base` by `run_trial25.sh`: 82 lists, 474 applied, 0 conflicts, new lines >120: [], all of N-S06-1 to N-S06-11
  APPLIED. Log in `checks/trial25.log`.
- `R-NS06/base0` by `run_trial24.sh`: 81 lists, 463 applied, 0 conflicts. Log in `checks/trial24.log`.
- `diff -rq base0 base` reports only 25-s06-regularity.md (1777 → 1801 lines) and 28-s09-forward.md.
- Every new line is at most 120 characters, counted in characters. No new line that continues a paragraph begins with
  a forbidden character; the only matches, `**Proposition` and `*Step 6`, open paragraphs.
- No file names, program names or code were added to the chapter text.

Order of reading: first the patched statement and proof of prop:ii-d-3-6, then the paragraph after it, then both
Step 6s in base. After that base0, and only then FINDINGS.md. The findings below were reached before FINDINGS.md was
opened. They agree with it on every point it makes, and add the n notes.

## Point 1: the gap

**It is real.**

- In base0 both Step 6s take t_(*,−) := ½. With the old gaps the commutant Ψ then reaches
  {t_*^♭ ≥ ½ − 7/16 = 1/16}. Over ℐ⁺ (t^♭ = t_* there) this is t_* ∈ [1/16, 1).
- There P ∈ Diff²(Ω°) is not given, since Ω = cl{t_* ≥ 1}. P^ext of lem:ii-e-1-2 exists only on {t_* ≥ ½}, and the
  threshold margin (eq:ii-e-1-2 with 2δ′) is given only on t_* ∈ [1 − η_0, 1] with η_0 ≤ ½.
- So at t_(*,−) = ½ the positive commutator was formed with an operator that is either undefined or has no stated
  threshold margin on part of supp Ψ, and Q_ε ≥ 2c > 0 at R was unsupported there.

**u = 0 below t^♭ = 1 does not save it.** The commutator identity is symbolic: it is an identity in the operator
algebra, and Q_ε must be positive on R throughout supp Ψ, wherever u lives. The e_− term lies on R itself (q = x_I = 0
there), so it can be harmless only where u = 0, that is at t^♭ < 1. Hence supp Ψ must straddle t^♭ = 1, and Q_ε must
be positive on R across t^♭ = 1 and slightly below. That needs an operator below t_* = 1 whose p_1 keeps the threshold
margin there, which is exactly lem:ii-e-1-2 (iii). Cutting off the part of R where Q_ε could fail would need a positive
time gap below 1, which is the collar again.

**Taking t_(*,−) − ½ > 1 is not available.**

- B would then miss R ∩ {1 ≤ t^♭ < t_(*,−)}. R consists of radial points, fixed by the flow, so no other step reaches
  them.
- Step 1 controls finite times only away from R (𝒱_out), and the finite-t_(*,+) form is excluded by
  sec:s06-remarks (1).
- The e_− term would sit on R where u ≠ 0.

So the proposition has to be used down to t_(*,−) = 1, with the commutant reaching below 1. That is precisely where
the statement had no support. Grade **m**: the estimate is true and the fix is a few sentences with a citation the
paper already has (lem:ii-e-1-2), not a new argument.

[Hin26c] corroborates that the gap is inherited, not introduced. Its Proposition 7.9 is stated as "Let t_{*,0} ≤
t_{*,−} < t_{*,+} ≤ ∞", with cut-off scale 1/𝔐 internal to the proof. Its Step 1 of Proposition 7.1 applies it with
t_{*,−} = 0, and its Step 6 with t_{*,−} = t_{*,0}. Its commutant therefore also reaches below the initial surface,
with no statement about the operator there. This was read through the alphaXiv reader, since arxiv.org is refused by
the proxy here.

## Point 2: the scale ω_0

All gaps scale linearly in ω_0, and at ω_0 = 1 they are exactly the old ones:

| Gap | ω_0 = 1 |
|---|---|
| ω_0/2 (sets (1), (2)) | ½ |
| 3ω_0/8 (Γ, ψ_−) | ⅜ |
| ω_0/4 (property (4)) | ¼ |
| 7ω_0/16 (supp Ψ) | 7/16 |
| ω_0/8 (λ) | ⅛ |

The φ_E lower end is 15ω_0/32 at worst. Checked in exact arithmetic (`checks/supports.py`, §2).

With ω_0 = 1 the statement is the old one restricted to t_(*,−) > 3/2 − η_0, plus the P^ext proviso. In other words
it is the old statement with its unsupported range removed. The text does not claim it is identical to the old
statement, so nothing is misstated.

**The [Hin26c, Proposition 7.9] sentence is accurate.** "This is [Hin26c, Proposition 7.9] … with t_(*,+) = ∞ and
with property (4) in the form stated" matches Hintz's statement and sec:s06-remarks (1). "The scale ω_0 of the time
cut-off and the condition on t_(*,−) are added here" is also accurate: Hintz's statement has no scale parameter, and
his only condition is t_{*,0} ≤ t_{*,−}. As far as the pages read show, that is not defined in §7 (it appears again in
§10 as an initial time), and it is not the paper's condition.

- **n1:** A reader comparing the two might notice that Hintz does carry a lower bound. "A condition on t_(*,−) of its
  own" would pre-empt that. Optional; no change proposed.

## Point 3: P^ext in the collar

Each step was verified against Ch17 (26-s07) and Ch15 (24-s05).

- **Normal form.** lem:ii-e-1-2 (iii) gives eq:ii-e-1-1 near ℐ⁺ at t_* ∈ [½, 1]. At bounded times eq:ii-e-1-1 is the
  normal form of lem:ii-c-3-4, because the coordinate change in the proof of lem:ii-e-1-1 is invertible at bounded t_*.
  The citation "(proof of lem:ii-e-1-1)" is correct.
- **eq:ii-b-7-4** is an exact algebraic identity for the model field 𝖧⁰ in the normal-form coordinates, valid for any
  ρ_+. So 𝖧 = 0, ρ⁻¹𝖧ρ = 0, x_I⁻¹𝖧x_I = −1 and ρ_+⁻¹𝖧ρ_+ = −ξ̂ = 0 hold at R in the collar.
- **lem:ii-c-4-1** for P^ext follows from (ii): P^ext − P_0 is bounded by P − P_0.
- **lem:ii-d-3-4** (𝔭′ = −2 Re_(h_I) p_1 at R) uses only the normal form and the density, so it holds for P^ext.
- **h_I** is constructed on cl(ℐ⁺ ∩ Ω) with Re ≥ p̄_1 − δ′ and extended independently of x_I. It is the h_I of
  eq:ii-e-1-2 for the same δ′ = ¼(p̄_1 − ½ − α_I). lem:ii-e-1-2 (iii) then gives Re_(h_I) p_1 ≥ p̄_1 − 2δ′ on
  t_* ∈ [1 − η_0, 1], which is the sentence in the proof.
- **The orders.** The order 𝗌 continued by eq:ii-c-5-3 ("The order on the extension region") equals s_out near R for
  t_* ≥ ½, since χ_I is t_*-invariant and ψ_0(x_I) = 1 near x_I = 0. Step 6's "constant near ∂R_(ℐ⁺,out) (…, and below
  t_* = 1 as continued in (P2))" is therefore right, and the proposition's "constants s > s_0" are met.

## Point 4: the threshold

The arithmetic checks in `checks/supports.py` §5:

- At R in the collar, Q_ε ≥ 4(p̄_1 − 2δ′ − ½ − α_I) = 4(4δ′ − 2δ′) = 8δ′ =: 2c.
- Over Ω, 4(p̄_1 − δ′ − ½ − α_I) = 12δ′.
- c = 4δ′ > 0.

The rest of the proof uses c only through c > 0 and continuity near R on the compact closure of supp Ψ in M̃:

- ρ⁻¹𝖧ρ small near R;
- 𝖧q ≤ −q on the characteristic set and 𝖧q ≤ −(4𝔐_R)⁻¹ off it on supp ψ′;
- x_I⁻¹𝖧x_I ≤ −½.

All of these hold for P^ext by the same citations, so the proof closes. The same 8δ′ appears in Ch17 prop:ii-e-3-2 and
is what N-S06-11 writes into Ch19 lem:ii-f1-2-1 (b). The three are consistent.

## Point 5: supports, in exact arithmetic

`checks/supports.py` (Fractions; output `checks/supports.out`: PASS 0) checks the general statement over a grid of
admissible (t_(*,−), ω_0, η_0, λ):

- supp Ψ ⊂ {t^♭ ≥ t_(*,−) − 7ω_0/16}, which lies above 1 − η_0.
- The e_− support is strictly inside the φ_E time set.
- The φ_E set lies in {t^♭ > t_(*,−) − ω_0/2}, giving (1).
- Its part on R lies in {t^♭ < t_(*,−) − ω_0/4}, giving (4).
- Γ lies inside {ψ_− = 1}, and the φ_E set misses Γ.
- B is elliptic at R ∩ {t^♭ ≥ t_(*,−)}, giving (3).

For the uses (t_(*,−) = 1, ω_0 = η_0/2, λ ≤ η_0/16):

- The commutant lies in {t^♭ ≥ 1 − 7η_0/32}, and the φ_E set in {t^♭ ≥ 1 − 15η_0/64}.
- The e_− set lies in {t^♭ ≤ 1 − 3η_0/16}, and WF′(E) ∩ R in {t^♭ ≤ 1 − η_0/8}.
- **Kernel.** A base point with t^♭ ≤ 1 − 3η_0/16 and |t^♭ − t_*| < η_0/32 on K has t_* < 1 − 5η_0/32. A kernel within
  η_0/32 in t_* then gives t_* < 1 − η_0/8 at both ends, hence {t^♭ < 1}² by t^♭ ≤ t_* (lem:ii-c-3-2 (b),
  lem:ii-e-1-2 (iv)). These are exactly the figures in the new paragraph.

**The order −∞ change.**

- Re-quantising the e_−-part of E with a kernel close to the diagonal changes E by R ∈ Ψ^(−∞) with kernel in K × K.
- So ‖Eu‖ ≤ ‖E′u‖ + C‖χ̃u‖_(s_0), with χ̃ = 1 near K (sec:ii-a-8-3: truncating kernels changes the operator by a
  residual one).
- Since the pattern (6) only asks E to be elliptic on the set, E′ is as good as E.
- |t^♭ − t_*| → 0 at ℐ⁺ uniformly at bounded times (t^♭ − t_* = −t_*^(1+ℓ)x_I^(2ℓ)), so "K so close to ℐ⁺ at these
  times" is attainable. Shrinking K is allowed because (2) holds for every compact neighbourhood.

Ch17 line 764 ("as is done for E after prop:ii-d-3-6") now has a referent that does exactly what it says. In base0
that paragraph asserted the kernel property without the re-quantisation.

## Point 6: both Step 6s and the surrounding text

**Step 6 of sec:ii-d-5:**

- t_(*,−) := 1 and ω_0 := η_0/2, with "η_0 as in its condition for the α_I of eq:ii-d-1-3"; η_0 depends on α_I through
  δ′.
- P^ext u = Pu by (P2).
- B is elliptic on R ∩ {t^♭ ≥ 1}, which is all of R over Ω_*.
- The e_− part of E is handled by the paragraph after the proposition.
- The new "Over (ℐ⁺)°, it lies in {t_* < 1}, where u = 0, or its curve reaches {t_* = 1} backward" correctly covers
  E-points over ℐ⁺ now below t_* = 1 (t^♭ = t_* over ℐ⁺). Base0 had only the second alternative, which was enough when
  nothing lay below 1.
- V_(I,out) is a neighbourhood of R ∩ {t^♭ ≥ 1}.

**Conclusion of sec:ii-d-5.** "choosing 𝒱_out inside V_(I,out)" still works, since 𝒱_out is a neighbourhood of
∂R_(ℐ⁺,out) over supp χ ⊂ Ω_*, and all of that lies in {t^♭ ≥ 1}. Correct.

**Step 6 of sec:ii-d1-7.**

- The choices are the same.
- By (4), WF′(E) ∩ R lies over {t^♭ ≤ 1 − η_0/8}, where u = 0.
- (P2) controls u at every order there.
- The other backward curves behave as in Step 6 of sec:ii-d-5. Correct.

**Remark after eq:ii-d1-2-4** (lines 1306–1311):

- With t_(*,−) = 1 − a, the condition (1 − a) − η_0/4 > 1 − η_0 holds if and only if a < 3η_0/4. "3η_0/4" is right.
- At any such shift the commutant stays above 1 − η_0, and the e_− set stays below 1 (`supports.py` §4).
- Lowering t_(*,−) keeps (4) "as stated at the order k", since 1 − kδ′ − η_0/8 ≤ 1 − η_0/8.

**prop:ii-d1-3-2** (line 1496). "lem:ii-d1-3-1 holds for P^ext" is supported: the proof of its (b) uses only the normal
form of lem:ii-c-3-4 with (d_0; k) coefficients, and P^ext has these at t_* ∈ [½, 1] by lem:ii-e-1-2 (ii)–(iii). This
is the same argument as Ch17 lem:ii-e-4-2.

**sec:s06-remarks (1):** ω_0/4 in place of ¼, rewrapped. Correct, and its description of Hintz's reversed cut-offs and
of property (4) matches the Hin26c text read here.

**Ch19 lem:ii-f1-2-1 (b)** (N-S06-11): "= 12δ′_I over Ω (and ≥ 8δ′_I with 2δ′_I below t_* = 1, where it uses P^ext)".
Consistent with (a) of the same lemma, which already cites lem:ii-e-1-2 (iii) for 2δ′_I, and with prop:ii-e-3-2's 8δ′_I
two lines below.

## Point 7: order of choices, and circularity

The choices are made in this order: α_I, then δ′ = ¼(p̄_1 − ½ − α_I), then h_I (lem:ii-c-2-5 on cl(ℐ⁺ ∩ Ω)), then η_0
with lem:ii-e-1-2 (iii)–(iv) for that h_I and δ′, then t_(*,−) = 1, ω_0 = η_0/2, then λ, 𝔐_Σ, 𝔐_R, 𝔐 and K. All of
this happens before the commutator.

- **No loop.** lem:ii-e-1-1, eq:ii-e-1-1, eq:ii-e-1-2 and lem:ii-e-1-2 rest on the normal form (Ch15), Seeley's
  extension and continuity. None of them uses a Ch16 estimate.
- Ch17 sec:ii-e-1-3 mentions "the proof of prop:ii-d-3-6" only for the construction of h_I, not for an estimate.
- **Uniformity.** η_0 can be taken uniform for ε_P small, because (iii) follows from continuity of p_1 and (ii). This
  is the same uniformity Ch17 prop:ii-e-3-2 already needs, so Ch16's *Uniformity* paragraph is unaffected.

## Point 8: every later use

The labels were searched independently over the trial-25 tree; the result is in `checks/uses.txt`. t_(*,−),
V_(I,out) and sec:s06-remarks occur only in Ch16.

| Site | Use | Verdict |
|---|---|---|
| Ch16 311 | pattern's Γ "the part of R named there" | holds (Γ now uses 3ω_0/8) |
| Ch16 519–577 | statement and proof | repaired; checked above |
| Ch16 579–585 | paragraph after (uses, kernel) | correct (point 5) |
| Ch16 586–590 | same paragraph, Hin26c finite t_(*,+) text | unchanged, still true |
| Ch16 592 (rem:ii-d-3-7) | ii-d-3-1–3-6 for P + P̃, P̃ first order | holds (see below) |
| Ch16 695 | prop:ii-d-4-2 loss compared with ii-d-3-1–3-6 | unaffected |
| Ch16 1119–1130 | Step 6, sec:ii-d-5 | correct (point 6) |
| Ch16 1132–1136 | Conclusion (𝒱_out ⊂ V_(I,out)) | correct |
| Ch16 1139 | Uniformity list | unaffected (η_0 uniform) |
| Ch16 1309–1311 | remark, induction room 3η_0/4 | correct |
| Ch16 1410 (lem:ii-d1-2-5) | systems; eq:ii-d1-2-8 at Γ | holds (see below) |
| Ch16 1438, 1481 | L := W⁻¹P; statement of ii-d1-3-2 | holds below 1 via 1496 |
| Ch16 1496 | prop:ii-d1-3-2 for P^ext | correct |
| Ch16 1681–1682, 1691 | (R_k) replacement list | unaffected |
| Ch16 1712–1717 | Step 6, sec:ii-d1-7 | correct |
| Ch16 1725 | Uniformity (k) | unaffected |
| Ch16 1757, 1761, 1768 | sec:s06-remarks (1) | correct |
| Ch17 20, 566, 838 | "paragraph after", 𝖧t^♭ = t_*ξ̂ | still in that paragraph |
| Ch17 127 | h_I as in the proof | same construction |
| Ch17 529, 609, 621, 626, 656 | notation, η_t, Q_ε, factors | unaffected |
| Ch17 587, 589 | χ̃; eq:ii-e-3-2 as localised sink | unaffected |
| Ch17 764 | kernel re-quantisation "as for E" | now has its referent |
| Ch19 621, 631, 635 (lem:ii-f-7-7 (vi)) | sink for P^ε_+ at large t_* | holds (n2) |
| Ch19 1004, 1009 (lem:ii-f1-2-1) | 12δ′_I over Ω, 8δ′_I below 1 | correct (N-S06-11) |
| Ch19 1857 | ψ_− a function of t^♭, 𝖧t^♭ bounded | holds in the collar |
| Ch28 (38-s19) 1035 | radial estimates listed | unaffected |
| Ch49 1146 (R) | increment 1 at constant (s, s_0) | unchanged |
| Ch49 1159–1163 (G), (I) | (R) at (−10, −13) | unchanged |

Notes on some of these rows:

- **Ch16 1119–1130.** Ch16 Step 4 uses prop:ii-d-4-2 as a statement only.
- **rem:ii-d-3-7 and lem:ii-d1-2-5.** Both are reached through the label range ii-d-3-1–ii-d-3-6. With t_(*,−) = 1,
  Γ = cl(R ∩ {t^♭ ≥ 1 − 3η_0/16}) now reaches into the collar. So the sign condition eq:ii-d1-2-8 must hold there for
  the commuted systems built on P^ext, and the remark needs P̃ to be given on the collar. Both are supplied by the
  patched proof of prop:ii-d1-3-2 (line 1496). It puts lem:ii-d1-3-1 (b) on P^ext at t_* ∈ [½, 1]: the Q_(ij) have
  coefficients in x_I C^∞ + x_I^(2ℓ_I) C^((d_0;k−1)). Then (d) gives eq:ii-d1-2-8 at R with equality, since R lies over
  x_I = 0. Note that (b) is stated on Ω_I = Ω ∩ {x_I ≤ ε_I}, and the patch reads it on the collar as well; the proof
  of (b) is a computation in the normal form, so this is sound.
  - Beyond Γ, on supp Ψ ∩ R (down to 1 − 7η_0/32), the margin c = 4δ′ absorbs what continuity leaves, as in the
    unpatched proof, where Γ and supp Ψ also differed by λ/2.
  - The thresholds "calculated with σ_1(Im_h(P + P̃)) at R" keep the 2δ′ collar margin, because P̃'s contribution is
    non-positive by eq:ii-d1-2-8.
- **Ch19 lem:ii-f-7-7 (vi).** u is supported in τ ≤ τ_0, that is at t_* ≥ τ_0⁻¹ ≫ 1. The proposition is applied there
  with t_(*,−) of that size and ω_0 = 1, so the condition t_(*,−) − ½ > 1 − η_0 holds with any η_0 ∈ (0, ½], and
  nothing below t_* = 1 enters.
- **Ch19 1857.** Near ℐ⁺, t^♭ − t_* = −t_*^(1+ℓ)x_I^(2ℓ) is the same explicit function in the collar, and 𝖧 is the
  bounded field of P^ext.
- **Ch49.** P^ext's coefficients lie in the same C^((d_0;k)) class by lem:ii-e-1-2 (ii), t^♭ is smooth, and ω_0, λ are
  fixed numbers. No new site is created, and Ch17 prop:ii-e-3-2 already used P^ext under the same count. **d = 20,180
  stands**, and D_0 ≤ 20,104 is unchanged; Ch49 was not touched by N-S06.

## Point 9: the name η_0

**The scopes do not meet; no rename is needed.**

- **The local η_0.** It is bound in (b) "Constants" of the proof of prop:ii-d-4-2 (base lines 717–725: "η_0 ∈ (0,
  ν_min/10] with c_0 := β(ν_min − η_0) − ϑ_Γ − 2η_0 > 0"). It is used only in that proof's Step 0 (b) and eq:ii-d-4-3.
  It is not in the statement, and Step 4 of both inductions cites the statement only.
- **The new η_0.** It is bound in the hypothesis of prop:ii-d-3-6, as the collar width of lem:ii-e-1-2, and rebound
  in each Step 6 and in the remark. This is the same meaning η_0 has throughout Ch17 (lem:ii-e-1-2, prop:ii-e-3-2), so
  the name ties the hypothesis to its source.
- **n3:** A reader of Ch16 meets η_0 in two senses about 170 lines apart. Renaming the local one (say to η_Γ) would be
  harmless, but the brief allows a rename only if the scopes meet, and they do not. No change proposed.

## Grades

- **The gap:** m. The repair needs a few sentences, and the paper already holds the ingredient (lem:ii-e-1-2); it is
  not "REPAIR NEEDED" beyond N-S06.
- **n1:** "the condition on t_(*,−) … added here" against Hintz's own t_{*,0} ≤ t_{*,−}. Optional wording; no change.
- **n2:** in Ch19 lem:ii-f-7-7 (vi), applied by analogy to P^ε_+, the η_0/P^ext clause of the hypothesis is formally
  idle, because t_(*,−) ≫ 1. Harmless; no change.
- **n3:** η_0 in two non-overlapping scopes in Ch16 (point 9). No change.
- **n4 (pre-existing, not introduced by N-S06):** the remark at lines 1309–1311 uses δ′ for a small time shift, while
  the proof of prop:ii-d-3-6 uses δ′ for the threshold margin. The scopes are separate; no change.

## Confidence

- The gap is real: **92 %** (the writer said 90 %).
- The repair is correct and complete, with every later use holding: **88 %** (the writer said 85 %).

The residual doubt is in two places:

- the claim that every estimate of the pattern (6) is insensitive to P being P^ext on the collar, which was checked
  through the citations rather than by re-deriving the pattern;
- the uniformity of η_0 in ε_P, which rests on continuity in lem:ii-e-1-2 (iii).

## Files delivered (all under R-NS06/)

- `REVIEW.md`: this file.
- `checks/supports.py`, `checks/supports.out`: exact-arithmetic checks of points 2, 4 and 5 and of the remark's room.
- `checks/uses.txt`: the label search behind point 8.
- `checks/trial25.log`, `checks/trial24.log`: the two builds.

No `patches.final.json`, as the set is unchanged. `base/` and `base0/` are the built trees used for reading.
