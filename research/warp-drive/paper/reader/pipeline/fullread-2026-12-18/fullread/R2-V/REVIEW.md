# R2-V — second reading of RR48 (Ch 53, 83-localised-data.md, lines 1695–3268)

## RR48: CONFIRMED WITH CHANGES

- The referee's findings all stand, with the referee's grades: m1 (m) and n1–n4 (n).
- The final patch set differs from patches.json in two ways:
  - the repair of RR48m1 is restated as exactly the hypothesis the proof uses;
  - two patches of my own are added (RR48-r2-1, RR48-r2-2).
- Two patches outside the unit, at 1210 and 1213, are in R2-V/xunit.json (RR48-x1, RR48-x2).
- **Times (date -u).** Start: Fri Dec 18 07:31:12 UTC 2026. Review written after 07:51:36 UTC.
- **Chapter.** The md5 of 83-localised-data.md was 68354adc351ffbe441295f0a5c702c6d throughout, the same as the referee's.
- **Read.**
  - The whole of 2440–3268.
  - 2100–2150, 2212–2262 and 2330–2352.
  - 1140–1300 (prop:loc-cone-formal, case (I), the reference states and A^μ_♭); 770–790; 3294–3302; 4461–4462.
  - In 81-class-system.md: 1420–1600 (lem:class-leaf, lem:class-volterra, the definition of a state), 1600–1940 (lem:class-leaf-states, lem:class-leaf-differences and its proof up to Step 5) and 2225–2249 (def:class-adapted).

## Per-finding verdicts

### RR48m1 (m), 2783–2784: CONFIRMED; repair MODIFIED

**The finding is right.**
- The lemma asks for "a smooth class solution". It is applied with ů = Ů:
  - when the balls are fixed about Ů at every axis point p ∈ 𝒰_2 in the slices τ_init ≤ s ≤ s* (2901–2903);
  - through those balls, in lem:loc-axis-past (3000–3001), lem:loc-axis-propagation (3034–3035) and lem:loc-axis-angle (3193–3194).
- 𝒰_2 ⊃ 𝒰^♯ contains points of P. There the background only extends g_e, since it solves eq:two-dust-limit on Q^♯ ∩ F alone (2465).
- The lemma is also applied with ů = U_1 (3087–3090, 3105), which solves the system on R′ only.
- The grade m is right:
  - no result changes;
  - the text itself says, for U_1, what the proofs use (3088–3090).

**What the proof uses of ů.**
- **Step (1).** It needs the bounds, on 𝔅′, of the C¹ norms of H_L[V] and the C² norms of γ3.
- **Through lem:class-leaf-differences**, it needs δ and the balls. That lemma's hypothesis is "a smooth state" (81:1779–1780).
  - Its proof uses of ů that it is smooth with p_A(∂_z) ≠ 0 on the axis (81:1813).
  - Steps 1–5 of (a) and (c) treat ů as a state (81:1837–1938).
- **Through def:class-adapted**, it needs C_L, which consists of constants of lem:class-volterra (81:2235–2236).
- **Steps (2)–(4)** concern the states of 𝔅′ only.
- **What is not used:**
  - no equation for ů;
  - not that its p_A are differentials of null phases;
  - not that Θ_A = div P_A.

  These enter only the last statement of lem:class-leaf-differences (81:1804–1808, 1827–1835), which this lemma does not use.
- **The paper's own remark agrees.** rem:loc-axis-constants (3237–3238) says the constant depends on bounds of the states in C² and on the lower bound of |p_A(∂_z)| at the axis.

**The referee's restated hypothesis.**
- It holds at every use:
  - for Ů on Q^♯: p_in = −dv and p_out = −du are null for g_e, Θ̊_A := div P̊_A by definition (1225–1227), and Ů is smooth;
  - for U_1 on 𝒪: by the hypotheses of lem:loc-axis-dependence (3063–3065).
- It is not exactly what the proof uses. Two of its clauses, the null phases and Θ_A = div P_A, are not used.
- The one property the proof does use beyond smoothness is p_A(∂_z) ≠ 0 on the axis, with a lower bound. The word "state" carries it (81:1591–1592; 83:2716–2718), and it holds at every use:
  - **For Ů.** Along a slice, v increases and u decreases with |y| (2949–2950), and z = ρ1 = |y| on axis 2. The bound is then uniform on the compact 𝒰_2.
  - **For U_1.** On {t = s}, |x| = e^(ṽ − μũ) increases with ṽ.

**Final repair.**
- RR48m1 now reads "let ů be a smooth G-invariant state near Σ_s, for instance a class solution". This is the hypothesis of lem:class-leaf-differences itself.
- The referee's version is also acceptable: it is sufficient, true at every use, and worded like 3088–3090. I chose the exact one because the purpose of the repair is to state what is used.
- With it, the parenthesis at 3088–3090 stays true; it is now unnecessary, but harmless.

**Downstream.**
- rem:loc-axis-constants (3237) still says "the ball 𝔅′ about a solution". That is my n RR48-r2-2.
- rem:loc-axis-scope (3252) says "on balls about a solution". I leave it:
  - there the balls are about the background's state, which is a solution on F;
  - the remark's point stands, namely that the balls are about a fixed reference near the data.

### RR48n1 (n), 2346: CONFIRMED

- The patch is right and changes nothing else.
- The referee's side remark is mistaken: that "corner circle" at 2145 is right "because ϑ runs over Y = ℝ/πℤ there".
  - Line 2145 is in the proof of lem:civp-large-data (a) (statement at 2102–2112), which works with ϑ ∈ (0, π/2).
  - Y := ℝ/πℤ is introduced only at 2257, in the proof of thm:civp-large.
  - The integral curves of D_3 in N_i start at u = u_c, on the set the lemma itself calls the corner sphere (2106–2107).
  - "Corner circle" also has a fixed meaning later in this chapter, S_c ∩ axis i (3323, 3353, 3359, 3363; cf. 740, 3264).
- See my RR48-r2-1.

### RR48n2 (n), 2888–2889: CONFIRMED

- 𝒰^♯ ⊂ {τ ≥ τ_init}, so 𝒰^♯ lies to the future of Σ_init. It lies to the past of Σ_(s*) and of the far cuts {u + κv = c}, {v + κu = c}, whose conormals are positive on future causal vectors.
- Only those later pieces are used as future faces:
  - lem:loc-axis-past (3002) uses B_0 := Σ_init ∩ 𝒰^♯;
  - lem:loc-axis-propagation (3037) uses the slice in Σ_(s*).
- **The same slip at 1210 and 1213** (case (I)/(II), region 𝒰 of eq:loc-cone-region, whose boundary includes Σ_init ∩ 𝒰): patched by RR48-x1 and RR48-x2 in R2-V/xunit.json.
  - "with 𝒰 to the future of Σ_init ∩ 𝒰 and to the past of the other pieces".
  - "with 𝒰 on the same sides".
  - The old strings do not overlap RR47's final patches, which sit at lines 48–49, 151–152 and 178–179. All twelve patches compose.
  - Line 3533 is left to RR49's referee.

### RR48n3 (n), 2896–2897: CONFIRMED

- The coarse set {|u| ≤ 2δ_e} ∪ {|v| ≤ 2δ_e} does not give the vanishing near Σ_init: the point u = 0, v = −0.9δ_c gives product 0.1δ_c² ≤ δ_c²/4.
- The full support of prop:loc-cone-formal (a) (1153–1154) does give it, with product ≥ 9δ_c²/16. lem:loc-axis-jets (c) keeps that support in (u, v) (2610–2611).
- **Corroboration.**
  - Case (I) at 1220–1221 states the vanishing where (u + δ_c)(v + δ_c) ≤ (3δ_c/4)².
  - The next unit uses Û = Ů on {τ0 ≤ ln(9δ_c²/16)} (3297–3298).

  Both need the full set.
- The new set still gives the other conclusion of the sentence, the smooth extension by 0: the inner edge of 𝒮 is at min(u, v) = δ_1 > 2δ_e.

### RR48n4 (n), 2899: CONFIRMED

- **Why no such χ_♭ exists.** Q1 ⊂ 𝔗(s* − 1) ⊂ 𝒰^♯ ⊂ 𝒰_2 = supp χ, while (u_1, v_1) ∉ 𝒮, since min(u_1, v_1) ≥ 2δ_1 > δ_1. So no χ_♭ that equals 1 on supp χ_𝒰 is supported in 𝒮.
- **The repair works.** With supp χ_♭ in the chart and in Q^♯, A^0_♭ stays positive definite:
  - dτ and ∂_τ are timelike for g_e wherever g_e is defined in the chart (2872–2875);
  - so, for the convex combination h⁻¹, h^(ττ) < 0 and the y-block is positive definite;
  - and P̄_A(τ) > 0.
- The same device appears at 4461–4462: "with χ_♭ supported in 𝒮′".
- **Downstream.** sec:loc-t5 keeps A^μ_♭ of this paragraph (3300), so the repair carries over there.

## My own findings

None at grades M or m.

- **RR48-r2-1 (n), 2145.**
  - **Text:** "Each integral curve of D_3 = ∂_u + b∂_ϑ in N_i starts on the corner circle".
  - **What is wrong.**
    - The set is the corner sphere, read in (u, ϑ) with ϑ ∈ (0, π/2). That is the lemma's own name for it at 2106–2107.
    - "Corner circle" means S_c ∩ axis later in the chapter.
  - **Repair:** "corner circle" → "corner sphere". The word has the same length, so the line is not rewrapped.
- **RR48-r2-2 (n), 3237.**
  - **Text:** rem:loc-axis-constants says "depends only on the ball 𝔅′ about a solution".
  - **What is wrong.** At its main use the ball is about Ů, which is not a solution on P. After RR48m1 the lemma asks for a smooth state.
  - **Repair:** "about a smooth state", rewrapped.
- **RR48-x1 and RR48-x2 (n), 1210 and 1213.** These are in RR47's unit; see n2 above.

**The local look.**
- **Around 2783 (2763–2803).**
  - I re-derived lem:loc-axis-leaf (ii):
    - θ_S = κ_A1 + p_A(ν)H_S − p_A(n) tr K_Σ|_(TΣ_S);
    - p_A(ν) = ±|p_A^Σ|.
  - I re-derived lem:loc-axis-leaf (iii):
    - dv(∇_XX) = −∇²v(X, X);
    - the screen trace equals □v, as ∇²v(P, ·) = 0;
    - so θ_S = □_Ĝ(−v) = Θ̂_in.
  - I re-derived lem:loc-axis-shear step (1):
    - the equation for ξ = ∂_(z0)h_V;
    - |∂_r ξ| ≤ Cr sup|ξ|.

  All are right.
- **The statements m1 cites** (lem:class-leaf-differences, def:class-adapted, lem:class-volterra and the definition of a state): nothing further.

## Checks run

**Tools.**
- Python 3.13.18.
- The referee's scripts use sympy 1.14.0, mpmath 1.3.0 and python-flint 0.9.0.
- My scripts use the standard library only.
- The paper's assemble.py and lint.py were run on copies only.
- Every job ran at nice 19, with the prefixes and limits of the brief, one at a time.

**The referee's scripts.**
- **axis_checks.py: ALL OK.**
  - Item 1 (symbolic identities, 20000 random parameter sets) and item 9 (the closures) are genuine tests.
  - Item 2, for n3, checks only the two numbers involved: 9/16 > 1/4, and the counterexample's product 0.1 ≤ 0.25. That arithmetic is all n3 needs.
  - "dτ(∂_τ) = 1" and "ratio constant along the ray" are tautologies and cannot fail.
  - The L² test of the average on four functions is evidence, not proof. The paper's argument is Minkowski's inequality.
- **rectangle_numbers.py: ALL OK.** These are exact rational inequalities, and genuine tests.
- **principal_check.py: ALL OK.** Every list and the ∂_v² cancellation pass. It would fail on a wrong coefficient.
- **frame_check.py: every residual 0.** It is a genuine symbolic test.
- **mkpatches.py: not run.** It writes RR48/patches.json, which is outside my write area. Its checks are repeated below.

**My scripts, in R2-V/checks/.**
- **build_final.py** builds RR48/patches.final.json and R2-V/xunit.json. For each patch it checks:
  - that the old text occurs exactly once;
  - that every new line has at most 120 characters;
  - that the new text triggers none of lint's forbidden patterns;
  - that every label reference resolves.

  It also checks that the old texts do not overlap RR47's final patches, and that RR47 final, RR48 final and the cross-unit patches compose.
- **apply_and_check.py** makes copies of assemble.py, lint.py, OUTLINE.md, STYLE.md and chapters/, in four versions:
  - unpatched;
  - with the referee's set;
  - with the final set;
  - with RR47 final, RR48 final and xunit together.

  On each copy, assemble.py --check reports 5511 labels and 0 problems, and lint.py --chapters reports 0 hits. No changed line has more than 120 characters.
  - My first version of RR48-x2 produced a 125-character line. I rewrapped it before the final run.

## Files

- **R2-V/REVIEW.md.** This review.
- **RR48/patches.final.json.**
  - Holds 7 patches: RR48m1 (modified), RR48n1–n4 (as the referee wrote them), RR48-r2-1 and RR48-r2-2.
  - md5 1a86b6ae9f5f5e80b8b49451df893042.
- **R2-V/xunit.json.**
  - Holds RR48-x1 and RR48-x2.
  - md5 ad3730b0b0f88503aceb00448f3fa59e.
- **R2-V/checks/.** build_final.py and apply_and_check.py.
- **R2-V/tmp-*/.** The patched copies.
