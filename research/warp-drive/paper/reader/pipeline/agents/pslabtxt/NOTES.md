# P-SLABTXT notes

Base: chapters/87-ten-l5.md md5 6a21e38a (12022 lines), proofs/P-APPC2.md md5 443c510e. Branch ccr-af9edcf6-9a60sz.

## Reading log
- Faces: Q(a,b), Σ₁(a,b) = Q(a,b) ∩ {τ₁ = a}, Σ₂(a,b) (def:tl5-hf-domains 3738). τ₁ = u + κ′(v − 1/2).
- prop:tl5-hf-linear (3917): s "bounded measurable" on Q; 𝒮 = ∫‖2Ω̂²s‖_(1,t) dt + ...: Fubini gives measurability in t.
- def:tl5-hf-constants (4604): S_F, 𝔯_w integrate t ↦ sup_(Σ₁(t,v*)) (𝔞_o C_∞ e^(φ/2)) etc.  C_∞(p) is formed with
  C_S(p) (sup over the face through p); with lem:tl5-hft-face (b) the numbers α,β,ρ are fixed per face Σ₁(τ₁(p),τ₂(p)).
- lem:tl5-hf4-face (4857): [f]_t = sup over Σ₁(t,v*); 𝔵_r, 𝔪, 𝔱_r.
- def:tl5-hf4-constants (4981): S_M, 𝔯_M, ε_M = dt-integrals of m_t [𝔨₂]_t etc.
- lem:tl5-hft-face (5991–5993): "numbers α, β, ρ fixed for each face Σ₁(a, b), in (c) the same for all the faces
  Σ₁(t, b) with one t".
- lem:tl5-hfe-face (7460): 𝔲 positive continuous on D̄; uses 𝔲 only on Σ₁(a,b) (a = τ₁(p)) and S_a? (S_a: no 𝔲 in
  the S_a term of eq:tl5-hfe-face -- check). (c) brackets over Σ₁(t,v*).
- lem:tl5-hfxi-choices (10252): statement + proof.

## Findings (second pass)
- S_a term of (c) of lem:tl5-hfe-face is [𝔳₀^(2r)]_t ∫_(S_t)|A|², no weight. (c) is per t (lem:tl5-hfu-face per t, b),
  Σ ⊂ Σ₁(t, v*), brackets over Σ₁(t, v*). So 𝔲_M is used only at points of Σ₁(t, v*).
- 𝔲_M uses: 7566 def, 7581-7582 𝔜^l, 𝔜′^l, 7605 thm hyp, 7635-7636 the only application ((c) with 𝔲 = 𝔲_M), 7648
  (𝔲 = 1 claim), "unchanged" at 7813, 8008, 8209, 8760, 8961, 9073-9074, 9333-9334, 9532; ∘ at 11236, 11277,
  11292-11293 (omega-mixed), 11556-11557 (lambda-mixed); 11008 (pi-what keeps (c)); summary 9911; choices 10252-10279;
  theta (g) 10324, 10431-10442; carried by rem pi/omega/lambda/aleph-what. lem:tl5-hfomega-transport uses U_Ω, not 𝔲_M.
- lem:tl5-hff-zero's closed set (7905-7907): only 𝔲₀ (and 𝔶), not 𝔲_M.
- Clean proof for gap 1: at each t apply (c) with the constant function 𝔲_M(t); brackets only see Σ₁(t, v*).
- Gap 2: the clause does not suffice. Other per-face choices: lem:tl5-hft-face (a)/(b) numbers per face Σ₁(a, b) (two
  parameters) enter C_S^E(p), hence C_∞, C_P, 𝔎 under the suprema of S_F, 𝔯 at every later level; forms per face of
  lem:tl5-hfj-face (b); route (𝔯) puts C_P⁰ (made with them) inside 𝒮's face norms. Sup over Σ₁(t, v*) of a Borel
  function of the point is only universally measurable (projection), so a Borel clause on the numbers does not give
  Borel brackets unless the point functions are jointly continuous in (numbers, point), which holds for (c) only.
- Upper integrals: every dt-use is an upper bound of the integral of a measurable function (bulk via Tonelli, face
  bounds via sup × measurable face integral, Cauchy–Schwarz per face). Checked: prop:tl5-hf-linear proof (3946-3953),
  prop:tl5-hf-bootstrap Step 3 (4675-4683), prop:tl5-hf4-bootstrap Step 2 (5027-5040), hfg (5500-5515), hfs Steps 2-3
  (5868-5891), persistence (5119-5122), thm:tl5-hff route (𝔯) (7970-7981), omega-mixed (b) (11288-11295).
- Bulk coefficients (𝔞_(o,s) etc.) multiply measurable solution quantities 𝔰, 𝔰_P, 𝔓 before foliation; the
  point constants (C_P^♮, 𝔎, C_∞) enter only inside suprema over faces after the foliation. So no Fubini for upper
  integrals is needed, except route (𝔯): s^f contains C_P⁰; split the measurable bulk by √e_o/(√e_o + √c √e_i).
- Fubini fails for upper integrals in general (Sierpiński set), so the convention must not rely on it.
- k₂, k₂^z continuous (4487, 6620): the other 𝒮 arguments are measurable.
- P-APPC2: appendix text 1–1288; targets 1244-1250 name Θ_Ω, U_Ω (97 constants) and the choice "least evaluated
  𝔜^Λ_(o,t)", not 𝔲_M, not slabs. No change required by these two gaps.

## Decision and patch
- Gap 1: the reader's sentence (adjusted: "these proofs hold as well with 𝔲_M ...", faces Σ₁(t, v*)) at the end of
  lem:tl5-hfxi-choices's statement; proof by applying (c) at each t with the constant function 𝔲_M(t); summary line
  at the head of sec:tl5-hfxi (base 9911-9913) brought in line. No limit argument needed.
- Gap 2: upper integrals, one paragraph right after the proof of lem:tl5-hft-face (before "In what follows"), cited as
  "the paragraph after [[lem:tl5-hft-face]]" (the text's own form, cf. lem:tl5-cip-shift). Properties (i)-(iii) with
  proofs; split for route (𝔯) because Fubini fails for upper integrals. lem:tl5-hft-face itself unchanged.
- P-APPC2 unchanged.
- Patched copy pslabtxt/87-ten-l5.md md5 d880d6ab…, 12056 lines; PATCH.diff applies with patch -p1 to the base.
- lint.py --chapters run on two temp trees (copies of lint.py, all chapters and OUTLINE.md under scratchpad): base 0
  hits, patched 0 hits. Own check of the 40 added lines: max length 120, no forbidden start, no forbidden word.
- Report write to reader/reports/P-SLABTXT.md refused by the harness (report files); full report given in the hand-back.
