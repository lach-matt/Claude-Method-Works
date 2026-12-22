# P-SLABTXT report

(The harness refused the writer's own write of this file; the coordinator saved it from the writer's hand-back.)

Files (S = the session scratchpad):
- Patched chapter: S/pslabtxt/87-ten-l5.md (md5 d880d6ab992549fbc398e5abfd69836f, 12056 lines).
- Patch: S/pslabtxt/PATCH.diff (md5 ac0e668020d79e085ae446d20f8f24ba; unified diff against chapters/87-ten-l5.md at
  md5 6a21e38a; `patch -p1` reproduces the patched chapter exactly).
- Notes: S/pslabtxt/NOTES.md.
- No P-APPC2.md copy or diff.

Base: chapters/87-ten-l5.md at md5 6a21e38a (12022 lines), and proofs/P-APPC2.md at md5 443c510e. Line numbers are those
of the base unless marked "patched".

## Summary

Both gaps are closed in chapter 87, and proofs/P-APPC2.md needs no change. The patch adds 40 lines and removes 6, in
four places.

**Gap 1 (finding m1).**
- The reader's sentence is added, reworded, at the end of the statement of lem:tl5-hfxi-choices.
- The proof applies lem:tl5-hfe-face (c) at each t with the constant function 𝔲_M(t). Every quantity it forms at t sees
  𝔲 only on Σ₁(t, v*), where a function of τ₁ alone is that constant.
- No limit argument is needed.
- The summary line at the head of sec:tl5-hfxi is changed to match.

**Gap 2 (finding m2).**
- The drafted clause does not cover the whole gap.
- I chose upper integrals: one paragraph directly after the proof of lem:tl5-hft-face. It defines the convention and
  proves the three properties the text uses.
- It also gives the one argument that needs a measurable split: route (𝔯), where a function that need not be measurable
  enters the face norms of 𝒮.
- lem:tl5-hft-face itself is unchanged. The proof of lem:tl5-hfxi-choices gets one sentence citing the new paragraph.

## Gap 1: 𝔲_M fixed per slab

### Uses checked

**Where 𝔲_M is defined and applied.**
- 7566–7582, def:tl5-hfe-constants. The hypothesis is "positive continuous". 𝔲_M enters only 𝔜^l_(1,t) and 𝔜′^l_(1,t),
  through 𝔱_(3,0)(t; 𝔲_M) and 𝔱_(3,1)(t; 𝔲_M). These replace 𝔜^u and 𝔜′^u in S_M^u and 𝔯_M^u (7587–7588).
- 7604–7613, thm:tl5-hfe: its hypothesis and its last claim (𝔲_M = 1).
- 7634–7638, the step "The products with no factor at a point". This is the only place 𝔲_M is applied:
  lem:tl5-hfe-face (c) with 𝔲 = 𝔲_M, face by face.
- 7460–7508, lem:tl5-hfe-face; part (c) is at 7476–7479 and its proof at 7502–7507.
  - Part (c) is per t: lem:tl5-hfu-face (7076–7097) works on Σ = Σ₁(t, b) ⊂ Σ₁(t, v*).
  - 𝔲 is used at points of Σ along the curves, and in the suprema over Σ₁(t, v*) that define 𝔱_(r,j)(t; 𝔲).
  - The term on S_t is [𝔳₀^(2r)]_t ∫_(S_t)|A|² dω, with no weight.
  - So 𝔲_M is only used where τ₁ = t. The reader's mention of the spheres S_a is harmless but not needed, so it is left
    out.

**Remarks and lists that mention 𝔲_M.**
- 7655–7674, rem:tl5-hfe-what: "Each weight is one function for all the faces" stays true.
- The "unchanged" lists at 7813, 8008, 8209, 8760, 8961, 9073–9074 and 9333–9334.
- 9532: index j re-forms [𝔩(𝔙₂)]_t inside 𝔜^l_(1,t); the 𝔱 factors are kept.
- 11008, rem:tl5-hfpi-what: the products keep their bound "through lem:tl5-hfe-face (c)".

**The ∘ option and the later indices.**
- 11143–11164, lem:tl5-hfomega-transport: uses 𝔲 ∈ U_Ω, not 𝔲_M.
- lem:tl5-hfomega-mixed: ∘ is defined at 11236, its bound is at 11277–11279, and (b) is at 11292–11295.
- lem:tl5-hflambda-mixed: 11512–11562, including 11556–11557.
- ℵ: 11904–11973.

**Summary line and carry-over chain.**
- 9911–9913, the summary line.
- 10252–10279, lem:tl5-hfxi-choices.
- lem:tl5-hfxi-theta (g): 10324–10325 and 10431–10442.
- The four what-remarks: 10987, 11373, 11674 and 11994.

The chain lem:tl5-hfxi-choices → lem:tl5-hfxi-theta (g) → the four what-remarks takes the lemma as a whole. 𝔲_M enters
later constants only through the two 𝔱 factors, so the new sentence reaches thm:tl5-hfaleph4 with no further change.

### The proof of lem:tl5-hfxi-choices, sentence by sentence

- **"The function υ …":** not affected.
- **"The weights … enter through … for the value 𝔲 there, … integrated along the curves and over the face":** still
  true. The curves lie in a face where τ₁ is constant, so the integrands along them are continuous.
- **"as factors of continuous functions under the suprema over the faces":** true, since 𝔲_M is constant on each face
  Σ₁(t, ·).
- **The choice of way in lem:tl5-hff-zero and its closed set:** its coefficients (7871–7880, with the choice at
  7905–7907) involve 𝔲₀ only. Not affected.
- **"The function 𝔫 …":** not affected.
- **"Of the continuity, … functions formed … on the curves, the leaves and the faces are continuous":** true. The step
  function 𝔲_M is constant on each of them.
- **"… the functions of the point formed with them are bounded":** for a step function with finitely many positive
  values, 𝔲_M and 𝔲_M⁻¹ are bounded, and the new text says so. This is why the statement keeps the restriction to
  finitely many intervals; the per-t argument alone would allow any positive function of τ₁.
- **"No step differentiates …":** true.
- **Integration over t:** the proof did not address it. With upper integrals it asks nothing of the integrands, and one
  sentence now says so.
- **"Finally, …":** not affected.

### The change and why

At each t, apply (c) with c = 𝔲_M(t), which is a positive continuous function. The inequality contains only
𝔱_(3,j)(t; c), and this equals 𝔱_(3,j)(t; 𝔲_M) because the suprema run over Σ₁(t, v*), where 𝔲_M = c. So 𝔜^l_(1,t),
𝔜′^l_(1,t) and the bound for ∘ are exactly those the definitions form with 𝔲_M.

The integrals over t still need gap 2's convention, because the integrands also carry 𝔳₀, which is free face by face.

I worded it as "these proofs hold as well with 𝔲_M …" inside lem:tl5-hfxi-choices, rather than changing the hypotheses of
def:tl5-hfe-constants and thm:tl5-hfe. That lemma is where the text already states what the theorems ask of the free
functions.

### New text (exact)

End of the statement of lem:tl5-hfxi-choices (patched 10283–10285; the first line is base line 10259 extended):

```
values at the vertices of the cells in these ranges. For N = 4 these proofs hold as well with 𝔲_M any positive function
of τ₁ alone that is constant on each of finitely many intervals: it is used only on the faces Σ₁(t, v*), on which
τ₁ = t, and there it is constant.
```

Proof of lem:tl5-hfxi-choices; new text inserted before "Finally" (patched 10303–10313):

```
step uses their continuity. No step differentiates these functions or bounds their differences. The integrals over t of
the functions of t formed with these functions are upper integrals (the paragraph after [[lem:tl5-hft-face]]), which ask
nothing of them. For N = 4, 𝔲_M enters only through [[lem:tl5-hfe-face]] (c), which the proof of [[thm:tl5-hfe]] applies
at each t with 𝔲 = 𝔲_M, and through the factors 𝔱_(3,0)(t; 𝔲_M) and 𝔱_(3,1)(t; 𝔲_M) of 𝔜^l_(1,t) and 𝔜′^l_(1,t), which
the later constants and the option ∘ of [[lem:tl5-hfomega-mixed]] keep unchanged; (c) at t, its proof and these two
suprema take 𝔲 only at the points of Σ₁(t, v*), the term on S_t carrying no weight. If 𝔲_M is a positive function of τ₁
alone that is constant on each of finitely many intervals, it equals on Σ₁(t, v*) its value 𝔲_M(t) at τ₁ = t; so (c) at
t holds with 𝔲_M, being (c) for the constant function 𝔲_M(t), and the two suprema are those formed with that constant.
And 𝔲_M and 𝔲_M⁻¹ are bounded, as they take finitely many values, which is what the bounds of the functions of the point
formed with 𝔲_M need. Finally, a function that is multilinear on a cell takes at each point of the cell a convex
combination of its values at the vertices, so it lies in every interval that contains these. ∎
```

Summary at the head of sec:tl5-hfxi (patched 9934–9937, replacing base 9911–9913, rewrapped):

```
on N ([[lem:tl5-hfxi-data]]). And of the functions υ, 𝔲₀, 𝔲₁, 𝔲_M and 𝔫 the theorems use their continuity and nothing
more, and for N = 4 the weight 𝔲_M may also be a function of τ₁ alone, constant on each of finitely many intervals
([[lem:tl5-hfxi-choices]]). Of these, the first, the fifth, the sixth and part (c) of the fourth name [[thm:tl5-hfpsi4]]
and [[thm:tl5-hfpsi]]; they hold for [[thm:tl5-hftheta4]] and [[thm:tl5-hftheta]] in the forms of
```

## Gap 2: measurability of the face brackets in t

### Uses checked

**prop:tl5-hf-linear (3917–3958).** 𝒮 (3930) is built from face norms and needs s to be measurable. Its proof
(3946–3953) applies Cauchy–Schwarz face by face, then integrates over t.

**The integrals over t of face suprema, level by level.**
- 4604–4626, def:tl5-hf-constants: S_F and 𝔯_w at 4616–4619, ε_w at 4611. prop:tl5-hf-bootstrap Step 3 (4675–4683)
  foliates by faces and bounds each by a supremum over the face times Y_s².
- 4990, def:tl5-hf4-constants. prop:tl5-hf4-bootstrap Step 2 (5022–5040) uses face Cauchy–Schwarz with brackets,
  integrates over [−10, a′] and then enlarges to [−10, u*].
- Further definitions and proofs:
  - index g: 5450–5465 and 5500–5515;
  - index s: 5829–5844 and 5868–5891;
  - index t: 6086;
  - index q: 6265–6269;
  - index w: 6443 and 6466 (6466 uses that 𝒮 is subadditive);
  - index z: 6735;
  - index u: 7153–7156;
  - index l: 7599;
  - index f, route (𝔯): 7932–7935 and 7970–7981, including the step "𝒮 is subadditive and positively homogeneous";
  - index Ω: 11241–11243, with integrands compared term by term at 11288–11295;
  - index Λ: 11525;
  - index ℵ: 11904–11973.
- Also lem:tl5-hfxi-residual (10156, 10187) and persistence (5119–5122).

**Which point functions can fail to be measurable.**
- k₂ (4487) and k₂^z (6620) are continuous. So every ε = 𝒮[…] has a measurable argument, except in route (𝔯). There,
  C_P⁰ and C_(P,0)⁰ (7926–7927) are built from the per-face numbers.
- The bulk coefficients (4612–4613, 5450, 5829–5830) multiply measurable solution quantities (𝔰, 𝔰_P, 𝔓) before the
  foliation. The point constants (C_∞, C_P^♮, 𝔎) enter only inside face suprema.
- A grep finds no Fubini, Tonelli, convergence theorem, Fatou, or Hölder or Cauchy–Schwarz in t anywhere in the chapter.

Measurability is needed for these integrals to be defined (and for s in prop:tl5-hf-linear). Beyond that, no proof uses
it: every use bounds an integral of a measurable function from above.

### Does the drafted clause suffice? Only in part.

- **lem:tl5-hft-face (c): yes.**
  - With Borel numbers θ(t) and a point function G(θ, q) that is jointly continuous, [G(θ(t), ·)]_t = H(θ(t), t), with H
    continuous. The faces move continuously in Hausdorff distance, and G is uniformly continuous on compacts.
  - So 𝔵_r(t), 𝔱_r(t), 𝔪(t) and [𝔳₀^(2r)]_t are Borel.
  - In the same way, the supremum over the moving faces of an upper (or lower) semicontinuous function is upper (or
    lower) semicontinuous in t. This covers 𝔣₂^(o,j).
  - The face norms of a measurable s are measurable in t by Tonelli.
- **lem:tl5-hft-face (a) and (b): no.**
  - There the numbers are fixed per face Σ₁(a, b), a two-parameter family. They enter C_S^E(p), then C_∞, C_P, 𝔎 at every
    later level, and so the S_F and 𝔯 integrands, as suprema over Σ₁(t, v*) and Σ₂(u*, t).
  - Asking for Borel numbers in (a, b) only makes C_S^E Borel in the point. The supremum of a Borel function over a
    moving compact set is in general only universally measurable, and proving even that needs the measurable projection
    theorem.
- **The forms fixed for each face in lem:tl5-hfj-face (b) (9146; lem:tl5-hfj-forms, 9108): no, for the same reason.**
- **Route (𝔯): no.** The clause does not make s^f measurable on Q, so the face norms in 𝒮[… C_P⁰ …] are still not
  covered.

### The change and why

Upper integrals are cleaner for the text as a whole:
- One paragraph covers every integral over t and every face norm, at every level.
- It needs no condition on any choice, and no change to lem:tl5-hft-face, prop:tl5-hf-linear or any definition.
- It matches the proved evaluation: a sum over slabs is the integral of a measurable step function lying above the
  integrand, so it bounds the upper integral by definition.

**What the paragraph proves.**
- (i) The upper integral is monotone (in the function and in the domain), positively homogeneous and subadditive.
- (ii) The integral of a measurable f ≤ F is at most the upper integral of F.
- (iii) Cauchy–Schwarz against a measurable factor, and Minkowski for the upper L² norm. Minkowski gives the
  subadditivity of 𝒮 used at 6466 and 7979.
- (i)–(iii) are proved from a least measurable majorant, which is the infimum of a minimising sequence.

**Route (𝔯) needs one more step.** Fubini fails for upper integrals (a Sierpiński set is a counterexample), so an upper
integral over Q cannot be iterated. Instead, the measurable bulk is split with the weights √e_o/(√e_o + √c √e_i) and
√c √e_i/(√e_o + √c √e_i). These depend only on the continuous densities, so they are measurable. Each part is then
bounded face by face by (iii) and in t by (ii).

**Placement.**
- The paragraph sits right after the proof of lem:tl5-hft-face, where choices made face by face first appear. Before
  that point, every integrand is a supremum of a continuous function over a continuously moving face, so it is
  continuous in t.
- It is cited as "the paragraph after [[lem:tl5-hft-face]]". The chapter already cites "the paragraph after
  [[lem:tl5-cip-shift]]" this way (577, 1920, 2879).
- The existing "In what follows …" paragraph now comes second; a grep confirms nothing cites it that way.
- No new label.

**Left unchanged.** The reader's clause is not added to lem:tl5-hft-face: with upper integrals it is unnecessary, and on
its own it would not suffice. The Borel condition on the options in lem:tl5-hfomega-mixed (11237) is kept; no proof needs
it any more, but it does no harm.

### New text (exact)

Inserted after the proof of lem:tl5-hft-face, before "In what follows, C_S, …" (patched 6016–6037):

```
The numbers α, β, ρ are fixed face by face, with no condition on how they vary with the face, and so are the forms of
[[lem:tl5-hfj-face]] (b); so a function of t formed with them, such as 𝔵_r(t) or a supremum over Σ₁(t, v*) of a function
of the point formed with C_S^E, need not be measurable. From here on the integral of a function F ≥ 0 over an interval
of t or over a face is its upper integral: the least integral, possibly +∞, of a measurable function G ≥ F. A least one
exists, as the infimum of a sequence of such functions whose integrals tend to the infimum of all of them is one. For a
measurable F it is the integral of F, as F is such a G and every such G has at least its integral. It has three
properties. (i) It is monotone in F and in the interval or the face, positively homogeneous and subadditive, as a
measurable G ≥ F is one on a smaller set as well and G₁ + G₂ ≥ F₁ + F₂ when G₁ ≥ F₁ and G₂ ≥ F₂. (ii) If f is measurable
and f ≤ F, then ∫ f ≤ ∫ F, as ∫ f ≤ ∫ G for every measurable G ≥ F. (iii) If f, g ≥ 0 are measurable and f ≤ F g, then
∫ f ≤ (∫ F²)^(1/2) (∫ g²)^(1/2); and (∫ (F₁ + F₂)²)^(1/2) ≤ (∫ F₁²)^(1/2) + (∫ F₂²)^(1/2) for F₁, F₂ ≥ 0. For let H, H₁
and H₂ be measurable functions at least F², F₁² and F₂² with the least integrals; then f ≤ H^(1/2) g and (F₁ + F₂)² ≤
(H₁^(1/2) + H₂^(1/2))², and the inequalities of Cauchy–Schwarz and of Minkowski for these measurable functions give
both. The proofs above and below use these integrals in no other way: at each t they bound the integral over a face of a
measurable function through suprema over the face and integrals over it of measurable functions, or through (iii), and
they integrate the bound over t by (ii) and expand it by (i); 𝒮 is monotone, subadditive and positively homogeneous by
(i) and (iii); and constants are compared through their integrands at each t, by (i). In the argument of the proof of
[[prop:tl5-hf-linear]] with a function s ≥ 0 that need not be measurable, as in route (𝔯) of [[def:tl5-hff-constants]],
the bulk is the integral of a measurable function whose positive part f satisfies f ≤ e^(−φ) 2Ω̂² s (√e_o + √c √e_i).
Then f is the sum of f √e_o/(√e_o + √c √e_i) and f √c √e_i/(√e_o + √c √e_i), both put 0 where e_o = e_i = 0, which are
measurable and at most e^(−φ) 2Ω̂² s √e_o and e^(−φ) 2Ω̂² s √c √e_i; and (iii) on the faces Σ₁(t, b′) and Σ₂(a′, t) and
(ii) in t bound their integrals by Y times the two terms of 𝒮, as there. So the statements above and below hold as
written with these integrals.
```

## P-APPC2

No change is needed.
- The appendix text (1–1288) forms its targets (1244–1250) from Θ_Ω, U_Ω (97 constant functions) and the option of
  least evaluated 𝔜^Λ_(o,t). It names neither 𝔲_M nor slabs, and does not describe the integrals.
- Its notes (1398–1406) already require the choice of options to be fixed at every t, with each option on a Borel set.
- When the proved evaluation's text is written, it should say that 𝔲_M and the options are fixed per τ₁-slab. Options
  fixed per slab are constant on intervals, so Borel, and the slab sums bound the upper integrals. That text is not part
  of this patch.

## Checks run

- **Lint:** I copied lint.py, all 62 chapters and OUTLINE.md into two temporary trees in the scratchpad, one with the
  base chapter and one with the patched chapter. `lint.py --chapters` reads only its own directory. Both runs gave
  "62 file(s), 5511 label(s) defined, 0 hit(s)", so the patch introduces no new lint hits. The temporary trees have since
  been deleted. git status is clean.
- **Own script over the 40 added lines:** the longest is 120 code points; no line starts with "+ ", "- ", "* ", "> ",
  "#", "=" or "|"; no file, program or process words.
- **Patch:** applying PATCH.diff with `patch -p1` to a copy of the base gives md5 d880d6ab…, the delivered chapter.

## What I did not check

- I did not reread every bootstrap proof from sec:tl5-hfq to sec:tl5-hfaleph line by line. They cite the proofs listed
  above. A grep shows their integrals over t occur only in those definitions and patterns, and no convergence theorem,
  Fubini, or inequality in t is used.
- I did not check whether any constant can be +∞ for an admissible choice. If one is, the hypotheses that bound it fail;
  this was already possible with per-face numbers in the base text.
- I did not check other chapters. A grep finds no mention of 𝔲_M or lem:tl5-hfxi-choices outside chapter 87. The proof
  reports P-GRD21, P-GRD25 and P-GRD26 do mention them; I did not read those, since the brief names only P-APPC2.
- I did not verify that S_t ⊂ Σ₁(t, v*); the new text does not rely on it.
