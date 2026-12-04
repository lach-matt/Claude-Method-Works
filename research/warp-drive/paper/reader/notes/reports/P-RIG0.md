# P-RIG0 report (S-RIG stage S0: what chapter 87 must state before a proved evaluation of the targets)

Writer P-RIG0. Rebased on HEAD 56924576 (lem:tl5-hf-residual merged; chapter 87 9,641 lines, md5 0061f4d3). File:
proofs/P-RIG0.md, **md5 8ce33c5e71f32a7ad5025b88f7408892, 481 lines**, copied once, not committed; no other
repository file touched. No computation run (only the three checks, under the coordinator's CPU prefix, nice 19).
Nothing read under method/, drive/, extracted/, recovered/.

**The section.** sec:tl5-hfxi, "The constants evaluated from bounds", at the end of chapter 87 after
rem:tl5-hfpsi-what, plus one pointer line appended to that remark. Merged at HEAD 56924576: Section 57.37, Lemma 57.291
(thresholds), Definition 57.292 (terms), Lemmas 57.293-57.297 (couplings, residual, rates, data, choices), Remark 57.298,
displays (57.209)-(57.211); chapter 10,034 lines (section 87:9644-10034). It changes no constant, hypothesis or closing
condition. Index Ξ (prefix tl5-hfxi): free in both senses (capital Ξ only at 87:1773-1794, before sec:tl5-hf; P-GRD23's
draft uses Θ).

Labels: sec:tl5-hfxi, lem:tl5-hfxi-thresholds, eq:tl5-hfxi-x, def:tl5-hfxi-terms, lem:tl5-hfxi-couplings,
eq:tl5-hfxi-recursion, lem:tl5-hfxi-residual, eq:tl5-hfxi-residual, lem:tl5-hfxi-rates, lem:tl5-hfxi-data,
lem:tl5-hfxi-choices, rem:tl5-hfxi-what.

## What each point became

1. **Thresholds from bounds: proved** (lem:tl5-hfxi-thresholds). (a) thm:tl5-hfpsi4 and thm:tl5-hfpsi hold with any
   𝔰₁^Ξ ∈ (0, 𝔰₁^v] in place of 𝔰₁^v and any 𝔵^(z,Ξ), 𝔵^(ψ,Ξ), 𝔵^(ψ,Ξ)_q ∈ [0, 1) at least 𝔰₁^Ξ sup (5/8)(1 − 𝔰₁^Ξ)⁻¹
   k₃, k₃^ψ, k₃^ψ(ν), used in every constant and hypothesis (𝔨_♯(𝔰₁^Ξ), 𝔥 = 𝔰₁^Ξ in the recovery lemmas, the factors
   (1 − 𝔰₁^Ξ)⁻¹, the factor 𝔰₁^Ξ of ϱ in the errors, the factors (1 − 𝔵)⁻¹). The proof classifies every use of 𝔰₁^v and
   of the 𝔵's in the chain thm:tl5-hfv … thm:tl5-hfpsi (all 192 occurrences of 𝔰₁^v in chapter 87 were inspected): (i)
   the hypothesis 𝔰 ≤ 𝔰₁^v on Q(a, b) through its consequences, |H| ≤ 𝔥 for lem:tl5-hfz/hfk/hfr-rec, the products k𝔰 ≤ 𝔵
   and k₂𝔰ϱ ≤ 𝔰₁^v k₂ϱ; (ii) Step 1 (η₀ < 𝔰₁^v, 𝔰_* < 𝔰₁^v, the choice of 𝔜 in thm:tl5-hfc) and |h| < c_*κ_m/2, |H| <
   𝔰_(θ,v), |H| ≤ 1/8 after it; (iii) numbers in the constants and the absorptions m ≤ ℓ + y m′, which hold with any
   larger 𝔵′ < 1, plus (1 − 𝔵^ψ)⁻¹ ≤ (1 − 𝔵^ψ_q)⁻¹, which survives because 𝔵^ψ ≤ 𝔵^ψ_q pointwise; (iv) only the
   comparison claims use 𝔰₁^v ≤ 1/16, 𝔵 ≤ 1/4. (b) From an upper bound k₃^Ξ ≥ sup k₃ and a lower bound 𝔰_θ^Ξ ≤ 𝔰_(θ,v):
   𝔰₁^Ξ := min(min(𝔰_♭, 1/(2k₃^Ξ))/2, c_*κ_m/2, 𝔰_θ^Ξ) ≤ 𝔰₁^v, and 𝔵^(·,Ξ) := (5/8)(1 − 𝔰₁^Ξ)⁻¹ 𝔰₁^Ξ × (bounds, capped
   by k₃^Ξ) are admissible and ≤ 1/6. (c) Every number through which 𝔰₁^Ξ enters is nondecreasing in it (𝔨_T, 𝔨_R
   checked by the identity 𝔨_♯² = 1 + 2𝔥(𝔥 + √2)/(1 − 𝔥)² + 4𝔨_tr²). **The other direction:** 𝔰₁^Ξ enters against the
   target only through η₀ < 𝔰₁^Ξ and 𝔰_*^ψ < 𝔰₁^Ξ (that is S-RIG's ε_* ∝ 𝔰₁^v and the η₀, ϱ caps); the statement handles
   it by forming everything with one 𝔰₁^Ξ, fixed first (rem:tl5-hfxi-what).

2. **The couplings: proved; the program's recursion is provable as it stands** (def:tl5-hfxi-terms,
   lem:tl5-hfxi-couplings). Inputs, per order m = |S| (0 ≤ m ≤ N − 1), at a point: the stacked norms over the 7^(m+1)
   words K of the maps v ↦ (𝔭²_K·ℛ^V v)_K (ℳ_(m,ϰ), per component ϰ), (D, Y) ↦ (𝔭²_K·(ℛ^D D + ℛ^Y Y) + 𝔭¹_K·D +
   𝔭⁰_K·Y)_K (ℱ_(m,ϰ)) and L ↦ (𝔭²_K·ℛ^L L)_K (ℋ_m), 𝔭_K = 𝔏_(Z₁)⋯𝔏_(Z_m)𝒦[π^(Z_(m+1))], ℛ_p = ℛ^V + ℛ^D + ℛ^Y + ℛ^L
   the H = 0 recovery map; and per-word maxima ℳ′_m, ℱ′_m, ℋ′_m. Recursion (eq:tl5-hfxi-recursion):
   ℭ^Ξ_(jj′ϰ) = Σ_m C(j, m+1)(δ_(j′,j−m) ℳ_(m,ϰ) + δ_(j′,j−1−m) ℱ_(m,ϰ) + ℋ_m ℭ^Ξ_(j−1−m,j′,ϰ)), 𝔮^Ξ likewise with ℋ_m,
   and the per-word 𝒜^Ξ, 𝒬^Ξ with the primed inputs. Proved: ℭ ≤ ℭ^Ξ, 𝔮 ≤ 𝔮^Ξ (so 𝔅_N and s_N bounded entrywise),
   Σ_(|J|=j′) ‖𝔄_IJ‖ ≤ 𝒜^Ξ_(jj′), Σ‖𝔔_IJ‖ ≤ 𝒬^Ξ_(jj′), hence α_𝔄^(j,ν′), q₁, the sums in every k₃, and 𝔞_𝔄(B), 𝔞_𝔄(𝔚),
   𝔞_𝔄(𝔙), 𝔞_𝔄^k through the text's existing bounds, plus the new 𝔞_𝔄^υ(ΓB) ≤ K_♯^υ(p) 𝔞_𝔄(ΓB). Key step: for a fixed
   term (k, S), I ↦ (K, J(k, S)) is a bijection, so a term acts on the families as one per-order map (Euclidean, no
   count); C(j, m+1) counts the terms. Also (c): component weights 2^(−1/2), 2^(−1/2), 1 (the program's w), and ℳ′_m ≤
   √7 max_K (Σ_Z ‖slot Z‖²)^(1/2). **How the program differs (not the recursion, its inputs):** for m ≥ 1 its inputs
   come from the growth model and the rotation proxy; its lower-order input uses DZ1 hard-coded and the Killing estimate
   of 𝔷₂; its m = 0 same-level norms (G0c exactm) are the stacked norms the lemma wants, but taken as a maximum over
   three phases of φ, not over the torus; its per-word same-level input is √7·cs_x, which is a bound of ℳ′_0 only if
   cs_x bounds (Σ_Z ‖slot Z‖²)^(1/2) per letter (to be checked when the inputs are computed); it uses the |H| ≤ 1/4
   recovery constants (√3 + 8/3, 8/3), larger than the H = 0 ones (√3 + 2, 2), so conservative.

3. **The conversion of f: proved, citing lem:tl5-hf-residual; its statement is enough** (lem:tl5-hfxi-residual). For a
   chart (t(u), (v − m′)/h′, x) on an open V (the element charts are of this form) and certificates B_(ab,β) of the chart
   derivatives of the eight f̃_ab, with the weighted certificate B^Ξ := max μ^(|β|/2) B_(ab,β): (a) μ^(k/2)|ℒ^J R̂ic| ≤
   𝒢_J(V) B^Ξ with the explicit constant eq:tl5-hfxi-residual (sum over the 8 r_q, U ⊂ {1..k}, |α| ≤ |U| of sup|a^U_α
   ℒ^(J∖U)𝒲_q| times the chain factors 𝒩_α (Faà di Bruno coefficients t_(ab) of t(u), weights μ^((α₁−b)/2)) or the
   Leibniz factors 𝒫^(i) for Δ₁, Δ₂, with the weights μ^((k−|α|)/2), μ^((k−|α|−1)/2)(α₃+1)⁻¹, and the top term 2 sup|a
   ρ⁻¹e^(−2P_i)|); (b) counts: 𝒢_(j′) = (Σ_(|J|=j′) 𝒢_J²)^(1/2) ≤ 7^(j′/2) max 𝒢_J, and s_N[2R̂ic] ≤ 2B^Ξ (Σ_j μ^j
   (Σ_(j′) 𝔮_(jj′) μ^(−j′/2) 𝒢_(j′))²)^(1/2) — the program's sigN with 𝒢_(j′) in place of 7^(j′/2)·√15√72R⁻⁴; (c) with
   cell targets B^Ξ_ℓ ≤ f e^(φ_ℓ/2): 𝒮[s_N[2R̂ic]] ≤ 2f 𝒮₀[𝒢], so 𝒞_f = 2𝒮₀[𝒢]; (d) with μ = 1 the bound of ϱ. Nothing
   more was needed from lem:tl5-hf-residual than (e), the chain rule and the Leibniz rule.

4. **The rates: proved; admissibility is pointwise in the form stated** (lem:tl5-hfxi-rates). The condition is at every
   p ∈ D^κ and monotone (nondecreasing in the entries of ℰ_o, ℰ_i and the rates, nonincreasing in those of 𝔐 on n ≥ 0),
   so entrywise upper bounds of 𝔐, lower bounds of ℰ_o, ℰ_i and of the rates on each cell, with the constant matrix 𝔘_ℓ
   positive semidefinite (equivalently copositive) or with the allocation of lem:tl5-hf-allocation on each cell, give
   admissible rates. For thm:tl5-hfpsi4 (b): 𝔐 = 𝔅_N, bounded through ℭ^Ξ; the rates (1 − ϑ₁)a_o, (1 − ϑ₂)a_i. No margin
   enters the statement; continuous (e.g. piecewise-linear) rates suffice.

5. **δ_w: restated as a separate budget, and bounded by the data on N** (lem:tl5-hfxi-data). (a) δ_w enters only A_ψ;
   with any δ^Ξ ≥ δ_w the hypotheses formed with δ^Ξ imply them as stated, with Y_ψ ≤ Y_ψ^Ξ and 𝔰_*^ψ ≤ 𝔰_*^(ψ,Ξ). So a
   proved target names its budget δ^Ξ, and δ_w ≤ δ^Ξ is a separate condition on the data (the program's δ_w ≤ ε is the
   choice δ^Ξ = ε^ψ + ε_M^ψ, which then has to be proved, not assumed). (b) δ_w² ≤ Σ μ^|I| (∫_(N₁) 2Ω̂²(c(1 +
   (√2 + ½)|H|)|D̂Ψ_I|² + z̲|Ψ_I|²) + ∫_(N₀) 2Ω̂²((1 + (√2 + ½)|H|)|D̂Ψ_I|² + z|Ψ_I|²)), Ψ_I = ℒ^I(G^♯ − ĝ), H on N. A
   bound of δ_w's value needs the data G^♯ (thm:tl5-wg-data) against ĝ on N, transverse derivatives included, which is
   outside the constants' evaluation.

6. **Continuity: nothing more is needed** (lem:tl5-hfxi-choices). υ, 𝔲₀, 𝔲₁, 𝔲_M, 𝔫 enter only through values at points
   (lem:tl5-hfr-rec/fam/low, lem:tl5-hfe-face, hfa-face, hfj-forms, hff-zero, hfj-conv) and through continuity of the
   functions formed from them (integrals along curves and faces, the closed set of lem:tl5-hff-zero); no derivative or
   modulus of continuity. Continuous piecewise-multilinear interpolants with node values in the ranges satisfy the
   hypotheses (convex combinations).

## Findings (not drafted)

- **ϱ_t in Appendix C.** P-APPC2's ϱ_t is a target for the unweighted derivatives (order ≤ 3) of the f̃_ab; the closing's
  ϱ bounds |ℒ^J(2R̂ic)|, |J| ≤ 3. lem:tl5-hfxi-residual (d) converts with the factor 2 max_J 𝒢_J (μ = 1); the program
  sets ϱ_t = ϱ/10 without it (levelG.py multiplies only the f conversion by ric). The table should state which it is.
- **B_ij in Appendix C** "the largest of the weighted certificates": read as B^Ξ (max over the eight f̃_ab, |β| ≤ 4, of
  μ^(|β|/2) B^(ab)_(ij,β)); the coordinator may want that sentence made explicit there.
- **The forms per face.** thm:tl5-hfpsi4 allows a family of forms for each face with no condition across faces; the
  constants integrate in t suprema over faces of functions that depend on the face's forms, so they presuppose
  measurability. With forms constant on finitely many cells (S-RIG §3.6) the integrands are piecewise continuous. Not
  part of the brief's point 6 and not drafted; a sentence could be added to the theorems' setting if wanted.

## Order with P-GRD23

Independent files (no cross-citation, no shared labels or symbols; Ξ here, Θ there). Proposed order: P-GRD23's section,
then this one last. Either merge order works; the pointer line (which names thm:tl5-hfpsi4 and thm:tl5-hfpsi explicitly)
goes in the closing remark of whichever section precedes sec:tl5-hfxi. def/couplings/residual/rates (a)(b) apply to
P-GRD23's theorems as they stand; thresholds, rates (c), data and choices are stated for thm:tl5-hfpsi4/hfpsi and would
need a sentence to extend (P-GRD23's draft takes 𝔰₁ freely under conditions containing sup k₃, replaceable by an upper
bound by the same argument).

## Checks (scratch tree at HEAD 56924576 with the section and pointer merged; scratchpad/prig0/tree)

- `python3 lint.py --chapters`: 62 files, 5,424 labels, 0 hits.
- `python3 assemble.py --check`: labels 5424, problems 0.
- in-memory check: `[] 0`.

## Crosswalk rows

    sec:tl5-hfxi    paper/reader/proofs/P-RIG0.md@PENDING:1 P-RIG0, section new; at the end of ch:ten-l5, after
    rem:tl5-hfpsi-what (after P-GRD23's section if that is merged); what an evaluation of the constants of
    thm:tl5-hfpsi4 and thm:tl5-hfpsi by upper bounds on cells needs; changes no constant lem:tl5-hfxi-thresholds
    paper/reader/proofs/P-RIG0.md@PENDING:17        P-RIG0, Lemma   thm:tl5-hfpsi4 and thm:tl5-hfpsi hold with any
    s_1^Xi in (0, s_1^v] in place of s_1^v and any x^(z,Xi), x^(psi,Xi), x^(psi,Xi)_q in [0,1) above s_1^Xi sup
    (5/8)(1-s_1^Xi)^-1 k_3, k_3^psi, k_3^psi(nu), used in every constant and hypothesis; from upper bounds k_3^Xi of sup
    k_3 and lower bounds of s_(theta,v): s_1^Xi = min(min(s_flat, 1/(2k_3^Xi))/2, c_* kappa_m/2, s_theta^Xi), x <= 1/6;
    every number through which s_1^Xi enters is nondecreasing in it eq:tl5-hfxi-x
    paper/reader/proofs/P-RIG0.md@PENDING:25        P-RIG0, display new; the absorption numbers from bounds
    def:tl5-hfxi-terms      paper/reader/proofs/P-RIG0.md@PENDING:106       P-RIG0, Definition      the terms of one
    commutator: p_K = L_(Z_1)...L_(Z_m) K[pi^(Z_(m+1))], R_p = R^V + R^D + R^Y + R^L; the stacked norms M_(m,kappa),
    F_(m,kappa), H_m over the words K of length m+1 and the per-word M'_m, F'_m, H'_m lem:tl5-hfxi-couplings
    paper/reader/proofs/P-RIG0.md@PENDING:128       P-RIG0, Lemma   C_(jj'kappa) <= C^Xi, q_(jj') <= q^Xi, sum_(|J|=j') ||A_IJ||
    <= A^Xi_(jj'), sum ||Q_IJ|| <= Q^Xi_(jj') by the recursion over the levels with the binomial counts C(j,
    m+1); hence B_N, s_N, alpha_A, q_1, the sums in k_3 and the norms a_A (a_A^upsilon <= K_sharp^upsilon a_A);
    component weights 2^(-1/2), 1 eq:tl5-hfxi-recursion   paper/reader/proofs/P-RIG0.md@PENDING:137       P-RIG0,
    display new; the recursion of the coupling bounds lem:tl5-hfxi-residual paper/reader/proofs/P-RIG0.md@PENDING:219
    P-RIG0, Lemma   mu^(k/2)|L^J Ric| <= G_J(V) B^Xi from the derivatives of the eight f~_ab in a chart (t(u),
    (v-m')/h', x), by lem:tl5-hf-residual (e), the chain rule and the Leibniz rule; G_(j') <= 7^(j'/2) max G_J;
    s_N[2Ric] <= 2 B^Xi G^q; with cell targets f e^(phi_l/2), S[s_N[2Ric]] <= 2f S_0[G]; with mu = 1 the bound of rho
    eq:tl5-hfxi-residual   paper/reader/proofs/P-RIG0.md@PENDING:236       P-RIG0, display new; the conversion constant
    of one word lem:tl5-hfxi-rates     paper/reader/proofs/P-RIG0.md@PENDING:290       P-RIG0, Lemma   admissibility is
    pointwise and monotone: entrywise upper bounds of M, lower bounds of E_o, E_i and lower bounds of the rates on the
    cells of a covering with the matrix condition (or the allocation of lem:tl5-hf-allocation) on each cell give
    admissible rates; for hypothesis (b) of thm:tl5-hfpsi4/thm:tl5-hfpsi with B_N bounded through C^Xi lem:tl5-hfxi-data
    paper/reader/proofs/P-RIG0.md@PENDING:324       P-RIG0, Lemma   delta_w as a budget: the hypotheses with delta^Xi >=
    delta_w in place of delta_w imply them as stated, Y_psi <= Y_psi^Xi, s_*^psi <= s_*^(psi,Xi); delta_w^2 bounded by
    integrals over N_1 and N_0 of |D Psi_I|^2, |Psi_I|^2 and |H| of the data lem:tl5-hfxi-choices
    paper/reader/proofs/P-RIG0.md@PENDING:349       P-RIG0, Lemma   upsilon, u_0, u_1, u_M and n enter only through
    their values at points and the continuity of what is formed from them; continuity and the ranges suffice; continuous
    piecewise multilinear functions fixed in advance satisfy them rem:tl5-hfxi-what
    paper/reader/proofs/P-RIG0.md@PENDING:376       P-RIG0, Remark  what the evaluation may use; s_1^Xi enters in the
    other direction only through eta_0 < s_1^Xi and s_*^psi < s_1^Xi
