# R-P-SLABTXT: review of the P-SLABTXT patch to chapter 87

The reader is independent and read the patch line by line on 2026-12-06. The aim was to check whether it closes
R-SLAB-G's m1 and m2.

**Verdict: CONFIRMED WITH THE FIXED COPY.**

- The 𝔲_M sentence and its proof (gap 1) are sound. They need one qualifier (m2).
- The upper integral and its properties (i)–(iii) are correct as stated.
- The route (𝔯) split is correct.
- The coverage claim of the new paragraph is false. The paragraph says "The proofs above and below use these integrals in
  no other way … So the statements above and below hold as written". It is false once the bounds at the point Λ, Λ_k,
  Λ^R_k and λ_k are taken into account (M1). The text leaves these bounds as free as α, β and ρ.
- The fixed copy repairs this inside the new paragraph. It changes no statement, constant or hypothesis.

## 0. Inputs (hashes verified)

| Item | md5 | Note |
|---|---|---|
| base `chapters/87-ten-l5.md` | 6a21e38a | 12,022 lines |
| `PATCH.diff` | ac0e6680 | 40 lines added, 6 removed |
| patched chapter | d880d6ab | 12,056 lines; `patch -p1` on the base reproduces it byte for byte |
| report P-SLABTXT | c5cdf9ab | |
| `proofs/P-APPC2.md` | 443c510e | |

Line numbers below are patched-file lines. They equal the base lines up to 6015. After that the offsets are:

| Base line | Offset |
|---|---|
| > 6015 | +23 |
| > 9913 | +24 |
| > 10259 | +26 |
| > 10279 | +34 |

## 1. Findings

### M1: the bounds at the point make bulk integrands non-measurable, and the paragraph does not cover them

**Patched lines:** 6016–6018 (the diagnosis), 6018 ("From here on"), 6028–6037 (the coverage claim and the route split).

**What is wrong.**

**The bounds carry no measurability condition.**
- Λ ≥ 1 is "a bound at the point" for the background norms (def:tl5-hf-levels, 4417; def:tl5-hf4-levels, 4808).
- Λ_k, Λ^R_k and λ_k are numbers chosen "at a point" (def:tl5-hfg-graded, 5201–5205; reused in def:tl5-hfs-bounds,
  5619).
- None of them carries any condition on how it varies with the point. This is the freedom the paragraph names for α, β
  and ρ, one level down: point by point instead of face by face.

The text does impose measurability where it wants it:
- θ_ϰ and t_ϰλ are measurable (3892–3894);
- s is bounded measurable in prop:tl5-hf-linear (3921);
- the options are chosen on Borel sets (11271).

It imposes none on these bounds. So the following need not be measurable functions of the point:
- 𝔠_n, 𝔤_N, 𝔞_o and 𝔞_i (def:tl5-hf-constants, 4604–4615);
- 𝔤_(N,g), 𝔞_(o,g), 𝔤_(𝒥,s) and 𝔤_(ϱ,s);
- the ϱ-coefficients formed from 𝔠^ϱ.

Likewise [Λ]_t (lem:tl5-hf4-mixed, 4936), [𝔠₄]_t (4987), [𝔠^⋆₄]_t and [𝔠^M_i]_t (5838) need not be measurable
functions of t.

**Uses of integrals that are not covered.**

1. *Step 2 of prop:tl5-hf-bootstrap (4669–4673)* bounds the bulk by
   ∫ e^(−φ) (2Ω̂² (s_N[2R̂ic] + (1/4) 𝔤_N k₂ ϱ)(√e_o + √c √e_i) + 𝔰 (𝔞_o e_o + 𝔞_i e_i)) dμ du dv.
   - This is an integral over Q of a function that need not be measurable.
   - The paragraph defines upper integrals only over an interval of t or over a face.
   - Step 3 (4675–4683) applies prop:tl5-hf-linear to the first term, though that proposition assumes s measurable. It
     also foliates the second term by the faces. That is an iterated integral of a possibly non-measurable function.
   - Upper integrals over Q cannot be iterated. Under CH, Sierpiński's set S ⊂ [0, 1]² has countable vertical and
     co-countable horizontal sections. Its indicator has iterated upper integral 0 in one order, while its outer measure
     is 1.
   - The paragraph's own split covers a bulk whose positive part is at most e^(−φ) 2Ω̂² s (√e_o + √c √e_i) alone. This
     bulk carries the further terms 𝔰 𝔞_o e_o and 𝔰 𝔞_i e_i. Their coefficients differ and need not be measurable, so no
     split by Borel weights in e_o and e_i separates them.
   - The same holds in prop:tl5-hf4-bootstrap, prop:tl5-hfg-bootstrap (5513–5517), prop:tl5-hfs-bootstrap (5872–5893)
     and every proof that takes them over.
2. *Route (𝔯) itself.* In the proof of thm:tl5-hff (patched 7993–8008), "this part together with the forcing term" is
   only part of the bulk. The rest, with its e_o and e_i coefficients, goes through Step 3. Isolating a measurable
   function bounded by 2Ω̂² s^f (√e_o + √c √e_i) is therefore the same step as in item 1, which the paragraph does not
   give.
3. *S_M of def:tl5-hf4-constants (4985–4995)* integrates over t the product m_t, formed with [𝔠₄]_t and 𝔛_t (which
   contains [Λ]_t). This happens before 6016. "From here on" does not reach it, yet the paragraph then asserts that "the
   statements above … hold as written with these integrals".

So the two claims at 6028 and 6036–6037 are false claims about the text whenever the bounds at the point are chosen
non-measurably. The theorems allow that choice.

The gap is inherited from the base, which never addressed measurability. But the patch's paragraph now asserts that the
whole text is covered.

**Fix.** One alternative was rejected. Requiring the bounds at the point to be Borel would change three definitions and
the hypotheses of every theorem. That narrows the theorems, which the edition does not do (STYLE §1).

A reduction to the least bounds, which are continuous, is not available either. It would need every constant to be
nondecreasing in the bounds, and the text forms some constants from differences (𝔠^ϱ_n ≤ 𝔠^♮_n − 𝔠^D_n).

The fix extends the paragraph instead:
- it names the bounds at the point as a second source of non-measurability;
- it makes the convention reach back to [[sec:tl5-hf]];
- it replaces the route-(𝔯) sentence by the general split.

**How the general split works.**
- The positive part f of the bulk integrand satisfies f ≤ m + e^(−φ) (2Ω̂² s (√e_o + √c √e_i) + A_o e_o + A_i e_i).
- Here m is measurable: it is the level-four products 𝔑^M_I, integrated as they stand.
- The proofs bound A_o and A_i by their suprema a_o(t) over Σ₁(t, v*) and a_i(t) over Σ₂(u*, t). Step 3 of
  prop:tl5-hf-bootstrap does this at 4677, and so does every proof that foliates "as in Step 3".
- Measurable least majorants a_o′ and a_i′ make g := e^(−φ) (a_o′(τ₁) e_o + a_i′(τ₂) e_i) measurable and at least the A
  terms on Q(a′, b′). Each p ∈ Q(a′, b′) lies in Σ₁(τ₁(p), v*) and in Σ₂(u*, τ₂(p)).
- Then f ≤ m + min((f − m)⁺, g) + f′ with f′ := ((f − m)⁺ − g)⁺ ≤ e^(−φ) 2Ω̂² s (√e_o + √c √e_i).
- Tonelli bounds the integral of the middle term by Y² (∫ a_o + ∫ a_i). This uses e_o/(1 − κκ′) ≤ ε₁ and
  e_i/(1 − κκ′) ≤ ε₂.
- f′ is split exactly as the patch splits f.

This is precisely what Step 3 needs. It takes the integrals of a_o and a_i as upper integrals and expands them by (i).

**Exact replacement.** Replace patched lines 6016–6037 (the whole new paragraph) with the following 36 lines. The fixed
copy carries exactly these lines. The paragraph also contains the fixes of m1 and n1.

```
The numbers α, β, ρ are fixed face by face, with no condition on how they vary with the face, and so are the forms of
[[lem:tl5-hfj-face]] (b); so a function of t formed with them, such as 𝔵_r(t) or a supremum over Σ₁(t, v*) of a function
of the point formed with C_S^E, need not be measurable. Nor need the bounds at the point Λ of [[def:tl5-hf-levels]] and
[[def:tl5-hf4-levels]] and Λ_k, Λ^R_k and λ_k of [[def:tl5-hfg-graded]] be measurable functions of the point, as they
carry no condition on how they vary with it; so neither need the functions of the point formed with them, such as 𝔤_N,
𝔞_o and 𝔞_i of [[def:tl5-hf-constants]], nor the functions of t formed with these, such as [Λ]_t of
[[lem:tl5-hf4-mixed]]. In [[sec:tl5-hf]] and the sections after it the integral of a function F ≥ 0 over an interval of
t or over a face is its upper integral: the least integral, possibly +∞, of a measurable function G ≥ F with values in
[0, ∞]. A least one exists, as the infimum of a sequence of such functions whose integrals tend to the infimum of all of
them is one. For a measurable F it is the integral of F, as F is such a G and every such G has at least its integral. It
has three properties. (i) It is monotone in F and in the interval or the face, positively homogeneous and subadditive,
as a measurable G ≥ F is one on a smaller set as well, cG ≥ cF for every number c ≥ 0, and G₁ + G₂ ≥ F₁ + F₂ when G₁ ≥
F₁ and G₂ ≥ F₂. (ii) If f is measurable and f ≤ F, then ∫ f ≤ ∫ F, as ∫ f ≤ ∫ G for every measurable G ≥ F. (iii) If f,
g ≥ 0 are measurable and f ≤ F g, then ∫ f ≤ (∫ F²)^(1/2) (∫ g²)^(1/2); and (∫ (F₁ + F₂)²)^(1/2) ≤ (∫ F₁²)^(1/2) + (∫
F₂²)^(1/2) for F₁, F₂ ≥ 0. For let H, H₁ and H₂ be measurable functions at least F², F₁² and F₂² with the least
integrals; then f ≤ H^(1/2) g and (F₁ + F₂)² ≤ (H₁^(1/2) + H₂^(1/2))², and the inequalities of Cauchy–Schwarz and of
Minkowski for these measurable functions give both. Where the integrand need not be measurable, the proofs above and
below use these integrals in no other way: at each t they bound the integral over a face of a measurable function
through suprema over the face and integrals over it of measurable functions, or through (iii), and they integrate the
bound over t by (ii) and expand it by (i); 𝒮 is monotone, subadditive and positively homogeneous by (i) and (iii); and
constants are compared through their integrands at each t, by (i). The bulk of [[eq:tl5-hf-identity]] on Q(a′, b′) is
the integral of a measurable function. Where a proof above or below bounds that function at each point and integrates
the bound over Q(a′, b′) by the faces, as in the proof of [[prop:tl5-hf-linear]] and in Step 3 of the proof of
[[prop:tl5-hf-bootstrap]] and of the proofs that take it over, the positive part f of the function satisfies f ≤ m +
e^(−φ) (2Ω̂² s (√e_o + √c √e_i) + A_o e_o + A_i e_i). Here m ≥ 0 is measurable and is integrated as it stands, and s,
A_o, A_i ≥ 0 are functions of the point that need not be measurable, such as s_N[2R̂ic] + (1/4) 𝔤_N k₂ ϱ, 𝔰 𝔞_o and 𝔰
𝔞_i in that Step 3, formed with 𝔤_N, or s^f of the proof of [[thm:tl5-hff]] in route (𝔯), formed with C_P⁰; the proof
bounds A_o on Σ₁(t, b′) by its supremum a_o(t) over Σ₁(t, v*) and A_i on Σ₂(a′, t) by its supremum a_i(t) over Σ₂(u*,
t). Let a_o′ and a_i′ be measurable functions at least a_o and a_i with the least integrals, g := e^(−φ) (a_o′(τ₁) e_o +
a_i′(τ₂) e_i) and f′ := (f − m)⁺ − min((f − m)⁺, g). Then f ≤ m + min((f − m)⁺, g) + f′, and the three terms are
measurable. As e_o/(1 − κκ′) ≤ ε₁ and e_i/(1 − κκ′) ≤ ε₂, Tonelli's theorem bounds the integral of the second over Q(a′,
b′) by Y² (∫ a_o + ∫ a_i), with Y as in [[prop:tl5-hf-linear]], or Y_s(g) of [[def:tl5-hf-norm]]. The third is at most
e^(−φ) 2Ω̂² s (√e_o + √c √e_i), so it is the sum of f′ √e_o/(√e_o + √c √e_i) and f′ √c √e_i/(√e_o + √c √e_i), both put 0
where e_o = e_i = 0, which are measurable and at most e^(−φ) 2Ω̂² s √e_o and e^(−φ) 2Ω̂² s √c √e_i; and (iii) on the
faces Σ₁(t, b′) and Σ₂(a′, t) and (ii) in t bound their integrals by Y times the two terms of 𝒮, as in the proof of
[[prop:tl5-hf-linear]]. So the statements above and below hold as written with these integrals.
```

**Option for the coordinator.** The paragraph could instead move to the end of sec:tl5-hf-rates, just before
prop:tl5-hf-linear, and drop "In [[sec:tl5-hf]] and the sections after it". This review does not propose that move,
because it would move text across sections.

### m1: "in no other way" is literally false for measurable integrands

**Patched line:** 6028.

**What is wrong.** "The proofs above and below use these integrals in no other way" reads as a claim about every
integral over an interval of t or over a face. For a measurable integrand the proofs use these integrals in other ways
too:
- equality in the identity (eq:tl5-hf-identity, 3801);
- an equality by Fubini and a subtraction in the persistence argument (5122);
- continuity in (a, b) of the face integrals that gives continuity of Y_σ(g) (def:tl5-hf-norm, 4592–4602).

These uses are sound, since for measurable F the upper integral is the integral. The sentence only needs to say which
integrands it speaks of.

**Fix.** Replace "both. The proofs above and below use these integrals in no other way:" with "both. Where the integrand
need not be measurable, the proofs above and below use these integrals in no other way:". This change is included in
M1's replacement.

### m2: "constant on each of finitely many intervals" must say that the intervals cover τ₁

**Patched lines:** 9935 (the summary of sec:tl5-hfxi), 10283–10285 (the statement of lem:tl5-hfxi-choices) and
10309–10310 (its proof).

**What is wrong.** The text does not say that the intervals cover the values of τ₁. A positive function of τ₁ that is
constant on finitely many intervals and arbitrary elsewhere need not be bounded. The proof's sentence "𝔲_M and 𝔲_M⁻¹
are bounded, as they take finitely many values" (10311–10312) needs the cover. It is the only step that uses the
interval structure, because a function of τ₁ alone is already constant on each Σ₁(t, v*).

Endpoints are not an issue. A function of τ₁ has one value at each τ₁, and overlapping closed intervals force agreement.

**Fix (exact).** At all three places, after "constant on each of finitely many intervals" insert "that cover the values
of τ₁ on D̄".
- Line 9935 becomes "…constant on each of finitely many intervals" followed by "that cover the values of τ₁ on D̄
  ([[lem:tl5-hfxi-choices]]). Of these, …". The rest of the paragraph is rewrapped.
- Lines 10283–10285 become "…with 𝔲_M any positive function / of τ₁ alone that is constant on each of finitely many
  intervals that cover the values of τ₁ on D̄: it is used only on / the faces Σ₁(t, v*), on which τ₁ = t, and there it is
  constant."
- Lines 10309–10310 become "…If 𝔲_M is a positive function of τ₁ / alone that is constant on each of finitely many
  intervals that cover the values of τ₁ on D̄, it equals on Σ₁(t, v*) its / value 𝔲_M(t) at τ₁ = t; …". The rest of the
  proof is rewrapped.

D̄ is the domain on which def:tl5-hfe-constants places 𝔲_M.

### n1: the majorant's values, and the reason for homogeneity

**Patched lines:** 6019 and 6022–6023.

**What is wrong.**
- "a measurable function G ≥ F" should allow the value +∞. For an arbitrary F ≥ 0 a finite-valued measurable majorant
  need not exist. An example is F = n on the n-th of countably many disjoint sets of full outer measure. In that case "A
  least one exists" holds only if G may take +∞, since then G ≡ ∞ is one.
- Positive homogeneity in (i) is asserted without its one-line reason.

**Fix.**
- At 6019, "of a measurable function G ≥ F" becomes "of a measurable function G ≥ F with values in [0, ∞]".
- At 6022–6023, "as a measurable G ≥ F is one on a smaller set as well and G₁ + G₂ ≥ F₁ + F₂ when" becomes "as a
  measurable G ≥ F is one on a smaller set as well, cG ≥ cF for every number c ≥ 0, and G₁ + G₂ ≥ F₁ + F₂ when".

Both changes are included in M1's replacement.

## 2. What was checked and holds

### Patch application

The patch applies cleanly. Its result is d880d6ab, identical to the writer's copy. No constant, number or pin changes:
the removed lines are the summary sentence and the end of the proof of lem:tl5-hfxi-choices, re-set with the new
clauses.

### The upper integral

- **The definition.** The least majorant exists: the infimum of a minimising sequence is measurable, lies at least F and
  has the least integral. For measurable F the upper integral is the integral.
- **(i)** holds as stated.
  - Monotone in F.
  - Monotone in the domain, because a majorant restricts to a smaller set.
  - Positively homogeneous, including factor 0 with 0 · ∞ = 0 and +∞ values. The reason is missing (n1).
  - Subadditive.
- **(ii)** holds, including for signed f, since f ≤ f⁺ ≤ F.
- **(iii)** holds.
  - H^(1/2) ≥ F, because H ≥ F² and F ≥ 0.
  - f ≤ F g ≤ H^(1/2) g, with 0 · ∞ = 0 where g = 0.
  - Cauchy–Schwarz for the measurable H^(1/2) and g gives (∫ H)^(1/2) (∫ g²)^(1/2).
  - (H₁^(1/2) + H₂^(1/2))² is a measurable majorant of (F₁ + F₂)², so Minkowski holds for it.

### The coverage claim, tested at every integral named in the brief

| Site | Result |
|---|---|
| prop:tl5-hf-linear (3917–3958) | Covered by the split, for the s-term alone. |
| prop:tl5-hf-bootstrap Step 3 (4675–4683) | **Not covered** (M1). |
| prop:tl5-hf4-bootstrap Step 2 (5022–5040) | Covered once [·]_t functions are upper integrals, which needs the convention to reach back (M1, item 3). 𝔑^M is measurable; face norms are bounded through (iii) and suprema; the result is integrated in t by (ii). |
| Index w (6466, 6489) | Covered. ε^w = 𝒮[·]; subadditivity of 𝒮 comes from (i) and (iii). |
| Route (𝔯) (7957–7958, 7993–8008) | The split is correct for the s-term; the rest needs M1's general split. |
| Persistence (5119–5122) | Measurable integrands throughout; covered (m1). |
| lem:tl5-hfxi-residual (10145–10215) | Measurable: s_N[2R̂ic] continuous, 𝒢 upper semicontinuous; monotone. Covered. |
| Ω closing (11300–11330) | Comparisons through integrands at each t, by (i). The equality cases have equal integrands. Covered. |
| Λ closing (11590–11600) | Same as Ω. Covered. |
| ℵ closing (12000–12006) | "Nondecreasing … through integrals" by (i). Covered. |

**No use is a lower bound, a limit, a difference, additivity, or a change of variables of a non-measurable integrand.**
One small extension is needed. Integrals over subintervals [−10, a′] are bounded by those over [−10, u*], which uses
monotonicity in the domain.

### Continuity in a′

Continuity in a′ is not used:
- the constants integrate over the full ranges;
- the continuation uses continuity of Y_σ(g) in σ, which is a supremum of measurable face integrals.

### The route (𝔯) split

- **c > 0.** def:tl5-hf-frame gives c(u) = f(−u)/2 ∈ (0, 1/2).
- **The pieces sum to f.** f ≤ 0 where e_o = e_i = 0, so f = 0 there.
- **The pieces are measurable.** They are Borel functions of the continuous e_o and e_i, times a measurable f.
- **Face by face.** (iii) with F = e^(−φ/2) 2Ω̂² s, after (1 − κκ′), against e^(−φ/2) √e_o, together with
  Σ₁(t, b′) ⊂ Σ₁(t, b) and (ii) in t, gives Y times the first term of 𝒮. The second term follows likewise.
- **Fubini.** The failure of Fubini for upper integrals is real and is correctly avoided: the split happens before the
  foliation.

### The 𝔲_M sentence (10283–10285) and its proof (10303–10313)

- **Where 𝔲_M is used.** It appears only in def:tl5-hfe-constants (𝔜^l_(1,t) and 𝔜′^l_(1,t) at 7604–7605), in the
  proof of thm:tl5-hfe (7658–7659), in its last claim (𝔲_M = 1, 7671), in the "unchanged" lists (7836, 8031, 8232,
  8783, 8984, 9096, 9356), in sec:tl5-hfxi, and at 10468.
- **(c) of lem:tl5-hfe-face.** It holds for a positive continuous 𝔲, of which a constant is one. 𝔲 enters only through
  𝔱_(r,0)(t; 𝔲) and 𝔱_(r,1)(t; 𝔲), its suprema over Σ₁(t, v*). The term on S_t carries no weight, so
  S_t ⊂ Σ₁(t, v*) is not needed. Applying (c) with the constant 𝔲_M(t) at each t is valid.
- **The option ∘.**
  - In lem:tl5-hfomega-mixed (11270, 11311) ∘ takes 𝔜^l_(1,t) and 𝔜′^l_(1,t) and the bound of (c) at t.
  - Admissibility compares numbers at each t.
  - lem:tl5-hflambda-mixed (11555–11600) and the ℵ closing reach 𝔲_M only through 𝔜_(∘,t) and 𝔜′_(∘,t).
  - No continuity of 𝔲_M, and no value of it off Σ₁(t, v*), is used anywhere.
- **rem:tl5-hfe-what.** "Each weight is one function for all the faces" (7690) stays true.
- **Boundedness.** It suffices, given m2.
- **The summary.** Its ordinal list "the first, the fifth, the sixth and part (c) of the fourth" is unchanged and still
  correct; the new clause is part of the sixth fact.
- **A forward reference.** The proof of lem:tl5-hfxi-choices names the option ∘ of lem:tl5-hfomega-mixed. That lies
  beyond the lemma's stated scope (thm:tl5-hfpsi4 and what it rests on). The reference is harmless. It is what carries
  the clause, through lem:tl5-hfxi-theta (g) and the "what changes" remarks, to the level-four theorems the appendix
  uses. No finding is raised.

### Wider consistency

- No other chapter uses 𝔲_M, hft-face, hfxi-choices or upper integrals.
- P-APPC2 1205–1253 and 1398–1406 do not mention 𝔲_M. Their requirement that options be chosen on Borel sets is
  unchanged.
- The notes/reports versions of P-GRD21, P-GRD25 and P-GRD26 do not mention 𝔲_M.
- The proofs/ versions compare 𝔲 ≥ 𝔲_M point by point (P-GRD25 622) and list 𝔲_M as "unchanged" (P-GRD21 228, 262).
  Both remain consistent.

### Chapter-text rules

- In both the patch and the fixed diff, new lines are at most 120 code points.
- No wrapped line starts with "+ ", "- ", "* ", "> ", "#", "=" or "|".
- Labels are lowercase, and every reference resolves.
- There are no file or program names, no code and no process words.

### Lint

`python3 lint.py --chapters` ran in a temporary tree (since deleted) for the base, the patched and the fixed copies.
All three report "chapters: 62 file(s), 5511 label(s) defined, 0 hit(s)", identical.

## 3. Fixed copy

| File | md5 | Lines |
|---|---|---|
| `S/rpslabtxt/87-ten-l5.fixed.md` | a8686037e09c845c7c0ffd1c97fd0410 | 12,071 |
| `S/rpslabtxt/PATCH.fixed.diff` | 6b64cd4a0111caa0e6de99c0ccefb508 | — |

- The fixed copy is the patched chapter with M1 (which includes m1 and n1) and m2 applied.
- The diff is taken against the base, with `a/chapters/87-ten-l5.md` and `b/` paths. It adds 57 lines and removes 8.
  `patch -p1` on the base reproduces the fixed copy byte for byte.

## 4. Verdict

**CONFIRMED WITH THE FIXED COPY.**
- Gap 1 is closed by the patch, given m2.
- Gap 2 is closed only by the fixed paragraph. The patch's own paragraph leaves the bulk integrals formed with the bounds
  at the point uncovered (M1).
- The fixed copy changes no statement, constant or hypothesis, and lints clean.
