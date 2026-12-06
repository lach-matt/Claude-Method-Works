# R2-P-SLABTXT: confirming review of the R-P-SLABTXT fixed copy of chapter 87

The reader is a second, independent confirming reader. They read the fixed copy of R-P-SLABTXT on 2026-12-06: the
rewritten paragraph after the proof of lem:tl5-hft-face sentence by sentence, every site it claims to cover, and the
three m2 sites.

**Verdict: CONFIRMED WITH THE FIXED COPY (this review's, `87-ten-l5.fixed2.md`).**

- M1's premise holds. Nothing in the chapter makes Λ, Λ_k, Λ^R_k or λ_k measurable.
- The rewritten paragraph is correct. This includes:
  - the definition and (i)–(iii);
  - "in no other way", tested at every bootstrap and constant site in the table of §2;
  - the general split.
- Three defects remain. None changes a statement, hypothesis, constant or pin.
  - **m1 (placement).** The convention now governs about 2,370 lines that come before it. Nothing at those first uses
    points to it. Fix: a two-line pointer where the faces are defined. The paragraph stays where it is.
  - **m2.** "The three terms are measurable" gives no reason why a_o′(τ₁) and a_i′(τ₂) are measurable. A Lebesgue
    measurable function composed with a continuous map need not be measurable. Fix: one clause; no Borel condition is
    needed.
  - **n1.** The intervals of a_o′, a_i′ and of ∫ a_o, ∫ a_i are not named.
- R-P-SLABTXT's m2 ("that cover the values of τ₁ on D̄") is right at all three places, and D̄ is the right set.
- The fixed copy is otherwise the original patch plus m2.
- Lint is clean on both the fixed copy and fixed2.

## 0. Inputs (hashes verified)

| Item | md5 | Note |
|---|---|---|
| base `chapters/87-ten-l5.md` | 6a21e38a | 12,022 lines |
| `rpslabtxt/PATCH.fixed.diff` | 6b64cd4a | `patch -p1` on the base reproduces the fixed copy byte for byte |
| fixed copy `rpslabtxt/87-ten-l5.fixed.md` | a8686037 | 12,071 lines |
| original `pslabtxt/PATCH.diff` = `rpslabtxt/PATCH.diff` | ac0e6680 | |
| review R-P-SLABTXT (scratch original) | 06d0a54b | the `notes/reviews` copy is b05c8d4c, the same text rewrapped (checked by diff) |
| **this review's fixed copy `r2pslabtxt/87-ten-l5.fixed2.md`** | **134adfed** (134adfeddb17371127ff36352828e239) | 12,077 lines |
| **`r2pslabtxt/PATCH.fixed2.diff`** (against the base) | **57aaec92** (57aaec9297f235926ffa8c0f22bec211) | 5 hunks; `patch -p1` on the base reproduces fixed2 |

Line numbers below are fixed-copy (a8686037) lines unless marked otherwise.

## 1. Findings

### m1: the convention reaches back to sec:tl5-hf, but nothing there says so

**Lines.**
- 6022: "In [[sec:tl5-hf]] and the sections after it".
- The first uses it governs:
  - 4604–4626: ε_w, S_F and 𝔯_w integrate over t functions formed with 𝔤_N, 𝔞_o and 𝔞_i.
  - 4669–4683: Steps 2 and 3 of the proof of prop:tl5-hf-bootstrap.
  - 4985–4991: S_M, 𝔯_M and ε_M integrate m_t, which is formed with [𝔠₄]_t and [Λ]_t.

**What is wrong.**
- The paragraph sits after the proof of lem:tl5-hft-face (6016). The writer chose that place because choices made face
  by face first appear there. That reason covered the original scope, "From here on".
- M1's repair makes the convention reach back to sec:tl5-hf (3650). The writer's reason does not cover this reach-back.
  - The first integral over t of a function that need not be measurable is at 4604–4626, about 1,400 lines earlier.
  - The first bulk that needs the split is at 4669–4683.
- Nothing in sec:tl5-hf, nor anywhere before 6016, points to the convention.
  - The only pointer to the paragraph is at 10318 (proof of lem:tl5-hfxi-choices), which comes after it.
  - A reader of def:tl5-hf-constants or of Step 3 meets these integrals with no notice of what they mean. Read as
    Lebesgue integrals, they are undefined.

**Grade.** m, not M. The paragraph states the reach-back explicitly, so the text as a whole is complete. Only the order
is defective.

**Placement recommendation.** Keep the paragraph where it is and add a pointer where the convention starts.
- Moving the whole paragraph is worse. Placed just before prop:tl5-hf-linear (R-P-SLABTXT's coordinator option), ten of
  its twelve distinct references would point forward:
  - def:tl5-hf-levels, def:tl5-hf-norm, def:tl5-hf-constants and prop:tl5-hf-bootstrap;
  - def:tl5-hf4-levels and lem:tl5-hf4-mixed;
  - def:tl5-hfg-graded;
  - thm:tl5-hff and lem:tl5-hfj-face;
  - and prop:tl5-hf-linear itself.

  So would its examples: 𝔵_r(t), C_S^E and route (𝔯). The pointer at 10318 would also have to change.
- The pointer gives the reader the convention where it begins. The argument stays after the objects it names, where
  lem:tl5-hfxi-choices already points.
- The pointer goes right after def:tl5-hf-domains, where Q(a, b) and the faces are first defined and the parameter of
  the faces first appears. The first face integral comes after it (eq:tl5-hf-identity, 3801).

**Exact replacement.** After fixed line 3746,

```
If p ∈ Q(a, b), then Q(τ₁(p), τ₂(p)) ⊂ Q(a, b); and Q(a′, b′) ⊂ Q(a, b) for a′ ≤ a, b′ ≤ b.
```

insert one blank line and the following two lines. The blank line before `#### The energy identity` is kept.

```
The integral of a function F ≥ 0 over an interval of t, the parameter of the faces Σ₁(t, b) and Σ₂(a, t), or over a face
is its upper integral, which is the integral of F when F is measurable (the paragraph after [[lem:tl5-hft-face]]).
```

This sentence states no new convention. It is the paragraph's own convention, in the paragraph's own words ("over an
interval of t or over a face"), placed where the paragraph says the convention starts.

### m2: "the three terms are measurable" omits why a_o′(τ₁) and a_i′(τ₂) are measurable

**Lines.** 6045–6046: "Then f ≤ m + min((f − m)⁺, g) + f′, and the three terms are measurable."

**What is wrong.**
- The claim is true, but the step it needs is not given.
  - a_o′ is a Lebesgue measurable function of one variable.
  - a_o′(τ₁) is that function composed with τ₁ : Q(a′, b′) → ℝ.
  - A Lebesgue measurable function composed with a continuous map need not be measurable.
- This is the step the brief asked about. The second term min((f − m)⁺, g) and f′ inherit their measurability from g.
- A Borel condition is **not** needed, on a_o′ or on anything else.
  - The measure on Q(a′, b′) is dμ du dv = R³ dω du dv. In the chart (τ₁, τ₂, x, φ1, φ2), with dω = dx dφ1 dφ2/4 and
    du dv = dτ₁ dτ₂/(1 − κκ′), it has the continuous positive density R³/(4(1 − κκ′)).
  - So by Tonelli's theorem τ₁⁻¹(Z) ∩ Q(a′, b′) is null for every null set Z of numbers.
  - A Lebesgue measurable set is a Borel set together with a null set. So τ₁ pulls Lebesgue measurable sets back to
    measurable ones, and a_o′(τ₁) is measurable; likewise a_i′(τ₂).
  - This is the coordinate system the paragraph already uses for its Tonelli step. The proof of prop:tl5-hf-linear
    uses it too: "In the coordinates (τ₁, τ₂), du dv = dτ₁ dτ₂/(1 − κκ′)".

**Exact replacement.** In the sentence at 6045–6046, replace

```
Then f ≤ m + min((f − m)⁺, g) + f′, and the three terms are measurable.
```

by

```
Then f ≤ m + min((f − m)⁺, g) + f′, and the three terms are measurable, as a_o′(τ₁) and a_i′(τ₂) are: in the
coordinates (τ₁, τ₂) and those of S³ the measure dμ du dv has a continuous density, so by Tonelli's theorem the points
of Q(a′, b′) at which τ₁ lies in a null set of numbers form a null set, and likewise for τ₂.
```

(rewrapped with the rest of the paragraph; see the full tail under n1).

### n1: the intervals of a_o′, a_i′ and of ∫ a_o, ∫ a_i are not named

**Lines.** 6044 ("measurable functions at least a_o and a_i with the least integrals") and 6047 ("Y² (∫ a_o + ∫ a_i)").

**What is wrong.**
- The bound is right, but it holds only for the right intervals, and the text does not name them.
- On Q(a′, b′) the values satisfy −10 ≤ u ≤ τ₁ ≤ a′ ≤ u* and 1/2 ≤ v ≤ τ₂ ≤ b′ ≤ v* (def:tl5-hf-domains). So a_o′ must
  be the least majorant on an interval that contains [−10, a′], and likewise a_i′ for [1/2, b′].
- The constants that Step 3 expands ∫ a_o into (S_F, 𝔯_w and their successors) integrate over [−10, u*] and [1/2, v*].
- Naming [−10, u*] and [1/2, v*] covers every Q(a′, b′) in the proof of prop:tl5-hf-linear and in the bootstraps.
- The base writes Step 3's "∫ dt sup" with no limits either, so this is optional.

**Exact replacement.**
- At 6044: "measurable functions at least a_o and a_i with the least integrals" becomes "measurable functions on
  [−10, u*] and [1/2, v*] at least a_o and a_i with the least integrals".
- At 6047: "Y² (∫ a_o + ∫ a_i)" becomes "Y² (∫_(−10)^(u*) a_o + ∫_(1/2)^(v*) a_i)".

**Full replacement for fixed lines 6044–6051, carrying m2 and n1.** These are the lines of fixed2. Line 6043 still ends
with "over Σ₂(u*,".

```
t). Let a_o′ and a_i′ be measurable functions on [−10, u*] and [1/2, v*] at least a_o and a_i with the least integrals,
g := e^(−φ) (a_o′(τ₁) e_o + a_i′(τ₂) e_i) and f′ := (f − m)⁺ − min((f − m)⁺, g). Then f ≤ m + min((f − m)⁺, g) + f′, and
the three terms are measurable, as a_o′(τ₁) and a_i′(τ₂) are: in the coordinates (τ₁, τ₂) and those of S³ the measure dμ
du dv has a continuous density, so by Tonelli's theorem the points of Q(a′, b′) at which τ₁ lies in a null set of
numbers form a null set, and likewise for τ₂. As e_o/(1 − κκ′) ≤ ε₁ and e_i/(1 − κκ′) ≤ ε₂, Tonelli's theorem bounds the
integral of the second over Q(a′, b′) by Y² (∫_(−10)^(u*) a_o + ∫_(1/2)^(v*) a_i), with Y as in [[prop:tl5-hf-linear]],
or Y_s(g) of [[def:tl5-hf-norm]]. The third is at most e^(−φ) 2Ω̂² s (√e_o + √c √e_i), so it is the sum of f′
√e_o/(√e_o + √c √e_i) and f′ √c √e_i/(√e_o + √c √e_i), both put 0 where e_o = e_i = 0, which are measurable and at most
e^(−φ) 2Ω̂² s √e_o and e^(−φ) 2Ω̂² s √c √e_i; and (iii) on the faces Σ₁(t, b′) and Σ₂(a′, t) and (ii) in t bound their
integrals by Y times the two terms of 𝒮, as in the proof of [[prop:tl5-hf-linear]]. So the statements above and below
hold as written with these integrals.
```

## 2. What was checked and holds

### Apply, and nothing else moves

- `patch -p1` of PATCH.fixed.diff on the base gives a8686037. Every changed line was read in context.
- The fixed copy has four hunks:
  - the paragraph, 6016–6051;
  - the summary of sec:tl5-hfxi, 9948–9954;
  - the end of the statement of lem:tl5-hfxi-choices, 10297–10299;
  - its proof, 10317–10328.
- A word-level diff of the patched copy against the fixed copy shows that the last three hunks differ only by the
  insertion "that cover the values of τ₁ on D̄", at three places.
- Only one paragraph changed. Its old route-(𝔯) sentence cited "route (𝔯) of [[def:tl5-hff-constants]]"; the
  rewrite cites "s^f of the proof of [[thm:tl5-hff]] in route (𝔯), formed with C_P⁰", which is where s^f is formed
  (8013–8017).
- No statement, hypothesis, constant or pin changes.
- fixed2 differs from the fixed copy only by m1's two-line insertion (plus a blank line) and by the eight-line tail of
  the paragraph, which became eleven lines.

### M1's premise

- Λ ≥ 1 is "a bound at the point" (4417, 4808). Λ_k, Λ^R_k and λ_k are "numbers" chosen "at a point" (5201–5205).
- None of them carries a condition on how it varies with the point.
- "measurab" occurs only at the following places:
  - θ_ϰ and t_ϰλ (3892, 3894);
  - s in prop:tl5-hf-linear (3921);
  - the paragraph;
  - 𝒟 and s in lem:tl5-hfpi (10898–10905), both face-level and both measurable.
- "Borel" occurs only for the options (11176, 11286).
- So nothing makes the bounds measurable, and the premise holds.
- The diagnoses are accurate:
  - 𝔠_n is formed with Λ (eq:tl5-hf-cn), 𝔤_N with 𝔠_(j′), and 𝔞_o, 𝔞_i with 𝔤_N (4615–4617).
  - [Λ]_t is a supremum over Σ₁(t, v*), the bracket of lem:tl5-hf4-face, and enters 𝔛_t (4936).

### The definition and (i)–(iii)

- **Existence of a least majorant.** The pointwise infimum of a minimising sequence of measurable G ≥ F with values in
  [0, ∞] is measurable, is at least F, and has the least integral.
- **Measurable F.** For measurable F the upper integral is the integral.
- **(i).** Each property follows from the reason given.
  - Monotone in the domain: restrict G.
  - Homogeneous: cG ≥ cF gives ≤, and 1/c gives the reverse; c = 0 is 0 · ∞ = 0.
  - Subadditive: G₁ + G₂.
- **(ii).** Immediate.
- **(iii).** F ≤ H^(1/2) gives f ≤ H^(1/2) g, and Cauchy–Schwarz then gives the first inequality. (H₁^(1/2) +
  H₂^(1/2))² is a measurable majorant of (F₁ + F₂)², and Minkowski gives the second. Both hold with values +∞, under
  0 · ∞ = 0.
- **𝒮.** It is monotone, subadditive and homogeneous: (iii) on each face, then (i) in t.

### The general split, step by step

- **The bulk integrand is measurable.**
  - The integrand of eq:tl5-hf-identity is e^(−φ)(2Ω̂² div J̃ − 2Ω̂² dφ(J̃)), summed over I with the weights.
  - It is continuous: J̃ = J − 𝔟 is C¹ (the identity's proof uses only that, 4650), and φ is C¹, as the rates are
    continuous (prop:tl5-hf-linear, def:tl5-hf-rates).
  - The paragraph asserts this without reason. Continuity is immediate from the stated regularity, so no finding is
    raised.
- **The form f ≤ m + e^(−φ)(2Ω̂² s(√e_o + √c √e_i) + A_o e_o + A_i e_i) at every covered site:**

| Site | m | s | A_o | A_i |
|---|---|---|---|---|
| proof of prop:tl5-hf-linear (3946) | 0 | s (measurable) | 0 | 0 |
| prop:tl5-hf-bootstrap Steps 2–3 (4669–4677) | 0 | s_N[2R̂ic] + (1/4) 𝔤_N k₂ ϱ | 𝔰 𝔞_o | 𝔰 𝔞_i |
| prop:tl5-hf4-bootstrap (5024–5042) | e^(−φ) μ⁴ Σ_(\|I\|=4) 2Ω̂² \|𝔑^M_I\| (√e_o[Ψ_I] + √c √e_i[Ψ_I]), continuous | as hf | as hf | as hf |
| prop:tl5-hfg-bootstrap (5513–5519) | as hf4 | s_N + (1/4) 𝔤_(N,g) k₂ ϱ | μ^(−3/2) 𝔰_P 𝔞_(o,g) | μ^(−3/2) 𝔰_P 𝔞_(i,g) |
| prop:tl5-hfs-bootstrap (5875–5886) | as hf4 | s_N + (1/4) 𝔤_(ϱ,s) k₂ ϱ | μ^(−3/2)(𝔣₂ 𝔤_(𝒥,s) 𝔓 + 𝔣₀ 𝔰_P) | μ^(−3/2)(𝔣₂ 𝔤_(𝒥,s) 𝔓 + 𝔣₁ 𝔰_P) |
| hft option (b), hfq (6323) | as hfs | either bound of the terms with ϱ, chosen per family (𝔤_(ϱ,q)) | as hfs | as hfs |
| hfv (6447–6451) | as hfs | as hfs | 𝔣₂^o in place of 𝔣₂ | 𝔣₂^i in place of 𝔣₂ |
| hfw (6492–6498) | as hfs | adds 2 𝔰₁^v 𝔤_ϱ^v k₂ ϱ | as hfv | as hfv |
| hfd, hfe (7440–7445, 7678) | as hfs | as hfw | through 𝔰_P ≤ C_P e^(φ/2) Y_s + … | likewise |
| hff route (𝔯) (8008–8017) | as hfs | s^f = s_N[2R̂ic] + s₀^f + Y_s s₁^f, with C_P⁰ | as hfe | as hfe |
| hfj (9304–9309) | as hfs | as before | 𝔣₂^(o,j), formed with 𝔫 at each point | 𝔣₂^(i,j) |
| hfΩ, hfΛ, hfℵ (11387, 11683, 11999–12008) | products on the faces with the options o_t | as before | through 𝔰_P⁰, 𝔰_P′, 𝔓 | likewise |

  - Each non-measurable factor is a function of the point under the supremum of a face, or one of the constants.
  - Each measurable m is integrated as it stands. It is foliated by Tonelli and bounded face by face, through suprema
    and the face lemmas.
  - No site has a bulk term of another shape. In particular, no term is a product √e_o √e_i with a non-measurable
    coefficient, and no non-measurable factor multiplies |Ψ|² outside e_o and e_i. hfj takes the parts with |Ψ|² into
    e_o and e_i (9361–9366).
- **The supremum bounds.**
  - For p ∈ Q(a′, b′) ⊂ Q(u*, v*), we have τ₁(p) ≤ a′ ≤ u* and τ₂(p) ≤ b′ ≤ v*. So p ∈ Σ₁(τ₁(p), v*) and
    p ∈ Σ₂(u*, τ₂(p)).
  - Hence A_o(p) ≤ a_o(τ₁(p)) ≤ a_o′(τ₁(p)), and likewise for A_i.
- **The f′ identity.**
  - f is finite and m ≥ 0, so (f − m)⁺ is finite, and f′ = ((f − m)⁺ − g)⁺ ∈ [0, ∞).
  - f′ = 0 where g = +∞. Where a_o′(τ₁) = +∞ and e_o = 0, g takes 0 · ∞ = 0, and the bound still holds there because
    A_o e_o = 0.
  - Then f ≤ m + (f − m)⁺ = m + min((f − m)⁺, g) + f′.
  - (f − m)⁺ ≤ e^(−φ) 2Ω̂² s(…) + g, which gives f′ ≤ e^(−φ) 2Ω̂² s(…).
- **The Tonelli step.**
  - ∫_Q e^(−φ) a_o′(τ₁) e_o dμ du dv = ∫ a_o′(t) ∫_(Σ₁(t,b′)) e^(−φ) e_o dμ dτ₂/(1 − κκ′) dt.
  - The inner integral is ≤ ∫_(Σ₁(t,b′)) e^(−φ) ε₁ ≤ ℰ(t, b′) ≤ Y², or Y_s², with the weights μ^|I| in e_o and ε₁.
  - So the whole is ≤ Y² ∫ a_o′, and ∫ a_o′ equals the upper ∫ a_o for the least majorant.
  - The factor 1 − κκ′ and the weight e^(−φ) are placed as in the proof of prop:tl5-hf-linear (3946–3950).
- **The third piece.**
  - The two quotients are measurable and sum to f′. Where e_o = e_i = 0 we have f′ = 0, so putting them 0 there is
    consistent.
  - On Σ₁(t, b′), (iii) with F = e^(−φ/2) 2Ω̂² s and g = e^(−φ/2) √e_o reproduces the Cauchy–Schwarz line of the proof
    of prop:tl5-hf-linear. The face measure dμ dτ₂/(1 − κκ′) is as in ‖·‖_(1,t).
  - The face integral is a measurable function of t (Tonelli). (ii) then integrates its bound ‖2Ω̂² s‖_(1,t) Y, and
    (i) takes Y out.
  - This is the argument of prop:tl5-hf-linear, not its statement, which asks for s bounded and measurable.
- **Uses of prop:tl5-hf-linear.**
  - Its statement is used with a measurable s in:
    - cor:tl5-hf-level0 (|L̂Ψ|);
    - prop:tl5-hf-linear-n (s_N[𝔤], continuous, as the 𝔮_(jj′) are operator norms of continuous maps);
    - the persistence lemmas (4714, 5123).
  - Its argument is used with a non-measurable s at:
    - Step 3 of prop:tl5-hf-bootstrap (4675) and the proofs that take it over;
    - hfw (6498);
    - route (𝔯) (8015).

  All of these are covered.

### "In no other way"

- **Continuation.** The continuation argument (proof of thm:tl5-hf, 4751–4757) uses the continuity of Y_σ in σ, not of
  any constant. The constants are numbers formed at u* and v*.
- **Comparisons of constants.** These are made through the integrands at each t: "each constant with index l is the
  one with index d" (7649), the last claims of hfj, hfΛ and hfΩ (S_M^Λ ≤ S_M^Ω ≤ S_M^Π), and lem:tl5-hfxi-choices.
  Each is (i), or equality of the same integrand.
- **Options.** The options of lem:tl5-hfomega-mixed are assigned on Borel sets (11286). S_M^Ω is the upper integral of
  the function so formed, and it is compared through its integrand. The Borel condition is harmless and is not needed.
- **sec:tl5-hfxi.** The source bound (lem:tl5-hfxi-source (c), 10223–10226) integrates face norms of s_N[2R̂ic]
  (continuous) and of 𝒢 (upper semicontinuous). These are measurable integrands.
- **The persistence lemmas.** They use constants only (Λ there is a number), and they integrate measurable functions.
  Their Fubini equality and their subtraction (5122) are on measurable functions, as the paragraph's qualifier "Where
  the integrand need not be measurable" now allows.
- No use of these integrals of another kind was found.

### R-P-SLABTXT's m2: "that cover the values of τ₁ on D̄" (9949–9950, 10298–10299, 10323)

- D̄ = [−10, u*] × [1/2, v*] × S³ (2015). def:tl5-hfe-constants takes 𝔲_M on D̄ (7603), and lem:tl5-hfxi-choices asks
  for continuity on D̄ (10294).
- A function of τ₁ alone defined on D̄ is defined on τ₁(D̄). So covering τ₁(D̄) is exactly the domain requirement.
- With finitely many intervals, 𝔲_M takes finitely many values. That gives the bounds on 𝔲_M and 𝔲_M⁻¹ which the proof
  uses (10325).
- Every step function of τ₁ satisfies the hypothesis, through a partition into intervals, half-open where needed.
- The three wordings are identical.
- Measurability of 𝔲_M is not needed, because the integrals over t of functions formed with it are upper integrals.

### Rules and lint

- **New lines.**
  - All new lines of fixed2 are at most 120 code points.
  - No wrapped line starts with "+ ", "- ", "* ", "> ", "#", "=" or "|". The wrap of the tail was rechecked for "+ √c".
  - No file or program names, code, process words or AI language appear.
- **Labels and references.** Labels are lowercase. Every reference in the added lines resolves: 22 distinct labels,
  all defined in the chapter.
- **Lint.** `python3 lint.py --chapters` was run in temporary copies (lint.py, OUTLINE.md and chapters/) under
  `r2pslabtxt/`, which were deleted afterwards:
  - with the fixed copy: "chapters: 62 file(s), 5511 label(s) defined, 0 hit(s)";
  - with fixed2: the same.

## 3. Observations, no change asked

- **Inherited from the base.** Step 3 of prop:tl5-hf-bootstrap takes sup over Σ₁(t, v*) of 𝔰 𝔞_o (4677). Here 𝔰 is a
  function of the solution, defined on D^κ_s, and s may be below v*.
  - The proof bounds 𝔰 at once by C_∞ μ^(−N/2) e^(φ/2) Y_s + …, a function defined on all of D^κ, so the supremum is
    of that bound.
  - The paragraph's "its supremum a_o(t) over Σ₁(t, v*)" repeats the base's wording.
  - The split needs only a_o(t) ≥ A_o on Σ₁(t, b′), b′ ≤ s, which holds either way.
- **The 0 · ∞ = 0 convention.** It is used tacitly, as in all of measure theory: in g where a_o′ = +∞ and e_o = 0, and
  in Y² ∫ a_o when Y = 0. Every statement then holds.
- **What the 𝔲_M hypothesis needs.** The interval structure is stronger than the proof needs. Any positive function of
  τ₁ alone with finitely many values would do. The stronger hypothesis is harmless.

## 4. Files

- Review: `S/reader/reviews/R2-P-SLABTXT.md`.
- Fixed copy: `S/r2pslabtxt/87-ten-l5.fixed2.md`, md5 134adfeddb17371127ff36352828e239, 12,077 lines.
- Diff against the base: `S/r2pslabtxt/PATCH.fixed2.diff`, md5 57aaec9297f235926ffa8c0f22bec211. Its paths are
  `a/chapters/87-ten-l5.md` and `b/chapters/87-ten-l5.md`.
  - It has 5 hunks: the pointer (base 3745), the paragraph, and the three m2 sites.
  - It adds 63 lines and removes 9.

Here S is the session scratchpad.
