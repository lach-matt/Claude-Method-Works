# APPC-PEND: Appendix C's six non-computational pending markers

Writer APPC-PEND. Base: branch ccr-af9edcf6-9a60sz, HEAD 28489450; proofs/P-APPC2.md md5 b9a9c802 (1,455 lines);
chapters/87-ten-l5.md md5 77b847b8 (9,468 lines). Only new repository file: proofs/P-APPCPEND.md. Nothing committed;
P-APPC2.md and every chapter file are unchanged (md5s rechecked). Notes: scratchpad/appcpend/NOTES.md.

Summary. Marker 3 (the rates) is closed by citations of existing definitions. Markers 1 and 2 were not proved in the
paper: lem:tl5-cip-axis exists but covers less than the appendix uses, and nothing relates the Lie derivatives of Ric(ĝ)
to f_ab. I wrote two lemmas for chapter 87 (lem:tl5-cip-fields, lem:tl5-hf-residual) in one proof file. Marker 2's
sentence, as printed, reads as a pointwise identity; what holds, and suffices, is a bound by suprema, which the lemma
proves and the edit states.
Marker 4: the identity cannot be given a written proof in full (it is about the specific 236-definition sequence), so
the note's alternative is taken. Markers 5 and 6: two bibliography entries, checked against the IEEE SA, IEEE Xplore,
Crossref and NIST CSRC catalogue pages.

## 1. The markers

### 1.1 [[pending:lem-tl5-cip-axis]] (P-APPC2 line 137, proof of lem:appc-approximant (a))

What the appendix uses: a metric of the class with smooth fields and R > 0 is smooth on 𝒪 × S³ including the axes
(because 2P + Q = (1 + x)m and P + 2Q = (1 − x)n vanish at x = −1, x = 1 and b = (1 − x²)s), is in double-null form,
and is invariant under the T² action and both reflections. 𝒪 is open in {ξ < 0} of the (ξ, v)-plane.

What the paper has: lem:tl5-cip-axis (87:1221–1266). (a) is the converse direction (a smooth G-invariant metric in
double-null form has fields smooth up to the axes). (b) shows only that the leaf metrics extend to S³, for one parameter
v ∈ J with ∂_v^j, j ≤ k. It does not cover the shift term (dx − (1 − x²)s du), i.e. the vector field (1 − x²)s∂_x,
nor two parameters (u, v), nor Lorentz signature, double-null form or invariance of the full metric. lem:tl5-cip-form (b)
(87:1187) has the converse "a smooth metric of the class in the gauge is G-invariant and in double-null form", but it
assumes smoothness. So the statement is not in the paper.

Written: **lem:tl5-cip-fields** (Metrics of the class with smooth fields), P-APPCPEND lines 6–57, for 87 right after
lem:tl5-cip-axis. Fields R > 0, P, Q, W and s smooth on an open subset of ℝ³ containing 𝒪 × [−1, 1], with P + 2Q = 0 at
x = 1 and 2P + Q = 0 at x = −1: the metric [[eq:tl5-metric]]-form on 𝒪 × {|x| < 1} extends to a smooth metric on
𝒪 × S³ that is G-invariant, Lorentzian and in double-null form, and is the gauge metric of [[sec:cone-constraint]] with
β = (1 − x²)s. The proof shows that the leaf metric and the shift vector field extend smoothly, in the charts with
z₂ = ξ¹ + iξ² near x = 1 and z₁ = ξ¹ + iξ² near x = −1 (shift = ∓(1 − ρ²)s times the radial field), and concludes by
[[lem:tl5-cip-form]] (a).

Line-by-line against the appendix: smoothness on 𝒪 × S³, axes included: yes (the approximant's fields are polynomials in
x times functions smooth on {ξ < 0}, so smooth on {ξ < 0} × ℝ; P + 2Q = (1 − x)n and 2P + Q = (1 + x)m vanish where
needed; b = (1 − x²)s is the lemma's β). Double-null form: yes. "The invariances": G = O(2) × O(2) contains the T²
rotations and both reflections: yes. The lemma is in (u, v), the appendix's 𝒪 in (ξ, v); u = −1 + a sinh ξ is a
diffeomorphism of {ξ < 0} onto {u < −1}, which the appendix's preceding sentence already invokes ("and the chart"). The
edit adds "in the coordinates (u, v)".

### 1.2 [[pending:lem-tl5-f3-residual]] (P-APPC2 line 1209, sec:appc-norm)

What the appendix uses: the Lie derivatives of Ric(ĝ) along the commutation fields Γ (T and the six rotations K_ab),
for words of length ≤ K, are controlled by the certified derivatives of order ≤ K of the regular residual components
f̃_ab (and the jets), so that the certificate bounds every residual quantity of the continuation argument.

What the paper has: in chapter 87 the residual enters only as |ℒ^J(2R̂ic)| in the norm of [[def:tl5-hf-frame]]: ϱ of
lem:tl5-hf-linfty (87:4306, |J| ≤ N − 1), s_N[2R̂ic] of eq:tl5-hf-sn (87:4104, |J| ≤ N), and the level-four forms
(lem:tl5-hf4-linfty, def:tl5-hf4-constants and the later ε's). No statement relates these to f_ab of def:tl5-residual
(87:791); the paragraph after thm:tl5-hf says the constants need "enclosures of … the residual Ric(ĝ)". (The brief's
gloss, "f_ab and its derivatives are combinations of the fields' derivatives and jets", is lem:appc-regular with
eq:tl5-chain, already in the appendix; the sentence itself cites the relation between ℒ^J Ric(ĝ) and the f̃_ab.)

Finding. The printed sentence ("are explicit combinations of these derivatives, of f_ab themselves and of the fields'
jets") reads as a pointwise identity, and in the sense the certificate needs it does not hold pointwise. Writing Ric(ĝ)
with tensors that are smooth through the axes needs, besides
f_ll, f_ln, f_nn, f_lx/√w, f_nx/√w and f_xx, the two quotients Δ₁/(1 + x) and Δ₂/(1 − x), where
Δ₁ = e^(2P) f̃_11 − e^(−2S) f̃_xx and Δ₂ = e^(2Q) f̃_22 − e^(−2S) f̃_xx (S = P + Q), multiplying (K₁₂^♭)² and (K₃₄^♭)²,
K₁₂^♭ = ((1 + x)/2) dφ1. Near the axes the quotients and their derivatives are not combinations, with coefficients
bounded there, of the values at the same point of the f̃_ab and their derivatives of the same order (they are polynomials
in the field jets, by the divisibility of marker 4, but that loses the residual's smallness); they are bounded by
suprema of one more x-derivative along x-segments to the axis. At top order the norm
|K₁₂^♭|² = (1 + x)e^(−2P)/(2R²) supplies the missing factor, so derivatives of order at most K of the eight f̃_ab (and
jets) do suffice. The certificate's order K is therefore enough, but the conclusion is a bound by suprema over U_ij (×
all x), not an identity at each point.

Written: **lem:tl5-hf-residual** (The residual along the commutation fields), P-APPCPEND lines 64–181, with
eq:tl5-hf-residual and eq:tl5-hf-residual-lie, for 87 in sec:tl5-hf-commutation after the paragraph that follows
lem:tl5-hf-fields. Hypothesis: the eight f̃_ab extend with all partial derivatives continuously to x = ±1. (a)
Δ₁ = 0 at x = −1, Δ₂ = 0 at x = 1 (from continuity of Ric(ĝ) at the axis). (b) The exact decomposition
R̂ic = Σ_q r_q 𝒲_q on {|x| < 1}, with smooth 𝒲_q and the norms of the last two. (c) The Leibniz expansion of ℒ^J R̂ic,
with the action of T and K_ab on functions of (u, v, x) stated. (d) The two segment inequalities for the quotients.
(e) The bound of sup over V × S³ of |ℒ^J R̂ic| by suprema over V × (−1, 1) of derivatives of order ≤ |J| of the f̃_ab
and of Δ₁, Δ₂ (Leibniz combinations of f̃_11, f̃_22, f̃_xx and e^(2P), e^(2Q), e^(−2S)). In the appendix the hypothesis
holds by lem:appc-regular (polynomial expressions in x and the jets). No new certified quantity is needed: the B for
f̃_11, f̃_22, f̃_xx and the jets bound the derivatives of Δ₁, Δ₂. Coverage: the edit replaces "are explicit combinations
of these derivatives, of f_ab themselves and of the fields' jets" by "are bounded on U_ij by explicit combinations of
the suprema over U_ij of these derivatives and of the fields' jets ([[lem:tl5-hf-residual]], whose hypothesis on the
f̃_ab holds by [[lem:appc-regular]])". The weight μ^(|I|/2) is a scalar factor. ✓.

Side result: (a) shows f̃_11 = f̃_xx at x = −1 and f̃_22 = f̃_xx at x = 1 for every metric of the class with smooth
fields, the vanishing behind the divisibility in marker 4.

### 1.3 [[pending:lem-tl5-l7-rates]] (P-APPC2 line 1210)

What the appendix uses: the weight φ of the weighted norm, to define φ_ij := min over U_ij of φ and the targets
f_ij = f e^(φ_ij/2), and the fact e^(−φ/2) ≤ e^(−φ_ij/2) on U_ij.

What the paper has (all chapter 87): admissible rates, def:tl5-hf-rates (3821); φ := Φ_o(τ₁) + Φ_i(τ₂) with
Φ_o(t) = ∫_(−10)^t a_o, Φ_i(t) = ∫_(1/2)^t a_i, prop:tl5-hf-linear (3863); the weighted norm, def:tl5-hf-norm (4419);
at level four, def:tl5-hf4-constants (4808), rates admissible for (𝔅₄, E_o⁴, E_i⁴); the theorem whose targets
sec:appc-outcomes uses, thm:tl5-hfpsi4 (9372), hypothesis (b) "(1 − ϑ₁) a_o, (1 − ϑ₂) a_i admissible for (𝔅_N, E_o^N,
E_i^N)", φ unchanged through the chain thm:tl5-hf4 → … → thm:tl5-hfj4 → thm:tl5-hfpsi4. Explicit admissible rates:
lem:tl5-hf-allocation (3837). No "certified rates lemma" exists, and none is needed: the appendix's use needs only that
φ is defined; its monotonicity is not used. Closed by citation:
[[prop:tl5-hf-linear]], [[def:tl5-hf-norm]], [[def:tl5-hf4-constants]], (b) of [[thm:tl5-hfpsi4]]. Which rates each
case uses, and their admissibility for that case's ĝ (hypothesis (b)), belong with the evaluation of the targets
([[pending:computational-appc-targets]]); that is a computational item, not a lemma.

Observation (outside the marker, not edited): φ is defined only on D̄ ∩ {τ₁ ≤ u*, τ₂ ≤ v*} (87:3738, Φ_o is defined on
[−10, u*]); for κ′ > 0, points of U_ij near u = u* with v > 1/2 have τ₁ > u*. The weighted norm only integrates over
D^κ, so the min in eq:appc-target should be over U_ij ∩ D^κ (or Φ_o extended); the argument after eq:appc-target is
unaffected.

### 1.4 [[pending:appc-evolution-identity]] (P-APPC2 line 696, rem:appc-rhs-origin)

Decision: not provable in full in writing under STYLE §1 (no step established only by a large computation is stated as
proved); the alternative of the note is taken: the remark is reduced to its last two sentences, with a clause from text
already in the appendix (sec:appc-rule's "the rule follows the characteristic initial value problem", and "they stand
for ∂_u∂_vR, …" after eq:appc-rhs) so that "this is why" has an antecedent.

Why. The structural part can be written: f̃_11 − f̃_xx and f̃_22 − f̃_xx vanish at x = −1 and x = 1 identically in the
jets (by lem:tl5-cip-fields and lem:tl5-hf-residual (a), and the algebraic independence of n and e^(2n/3)); the five
equations are affine in R_uv, m_uv, n_uv, W_uv and s_vv, with leading parts m_uv/Ω², n_uv/Ω²,
(R_uv/R − ((1 + x)m_uv + (1 − x)n_uv)/3)/Ω², −(W_uv + (3/2)R_uv/R)/Ω² and R s_vv/(8e^S Ω²) (read off eq:appc-regular),
whose 4 × 4 part has determinant −1/(Ω⁸R), and the solution has the form of the last five lines of (c). What cannot be
written is the remaining claim: that the 231 definitions t₀, …, t₂₂₅, r₁, …, r₅ of (c) compose, as polynomials, to
exactly those remainders. That is an expansion of hundreds of monomials per r_k with no written derivation.

Private check (not for the text; exact rational arithmetic, the printed sequence parsed from P-APPC2, the five equations
evaluated by the axis-regular scheme the solver uses): at 15 random exact points the five equations vanish exactly
with R_uv, m_uv, n_uv, W_uv, s_vv set to X_R, X_m, X_n, X_W, X_s; f̃_11 = f̃_xx at x = −1 and f̃_22 = f̃_xx at x = 1 at
20 random points. So the identity is very likely true and only unwritten. If preferred, the remark can instead keep the
structural part (affine form, determinant), which I can write; the identification of (c) itself would stay unwritten.

### 1.5 [[pending:ref-ieee-754]] (line 716) and 1.6 [[pending:ref-fips-180-4]] (line 871)

The bibliography is chapters/98-references.md ("## References", unnumbered, the last file). Format: "- [KEY] Authors,
*Title*, venue (year). doi:…", alphabetical by key, continuation lines indented by two spaces; titles in it are exempt
from the lint's word list (so "Floating-Point" is allowed there). Entries:

    - [IEEE19] Microprocessor Standards Committee of the IEEE Computer Society, *IEEE Standard for Floating-Point
      Arithmetic*, IEEE Std 754-2019 (revision of IEEE Std 754-2008), IEEE, Piscataway, NJ (2019).
      doi:10.1109/IEEESTD.2019.8766229

    - [NIST15] National Institute of Standards and Technology, *Secure Hash Standard (SHS)*, Federal Information
      Processing Standards Publication 180-4, U.S. Department of Commerce, Gaithersburg, MD (2015).
      doi:10.6028/NIST.FIPS.180-4

Verified: IEEE SA page standards.ieee.org/ieee/754/6210 (IEEE 754-2019, "IEEE Standard for Floating-Point Arithmetic",
Active Standard, superseding 754-2008, Board approval 2019-06-13, published 2019-07-22, C/MSC – Microprocessor
Standards Committee, IEEE Computer Society); IEEE Xplore document 8766229 (date of publication 22 July 2019,
DOI 10.1109/IEEESTD.2019.8766229, ISBN 978-1-5044-5924-2); Crossref record of the DOI (type standard, publisher IEEE,
publisher location Piscataway, NJ, USA, standards body "Microprocessor Standards Committee of the IEEE Computer
Society", approved 2019-06-13). NIST CSRC page csrc.nist.gov/pubs/fips/180-4/upd1/final ("Secure Hash Standard (SHS)",
FIPS 180-4, author National Institute of Standards and Technology, date published August 2015 (2015-08-04),
institution U.S. Department of Commerce, DOI 10.6028/NIST.FIPS.180-4; planning note of 2023-03-07: NIST has decided to
revise FIPS 180-4, no successor published), and its PDF title page (Information Technology Laboratory, NIST,
Gaithersburg, MD 20899-8900, August 2015). Page counts are not given: none was confirmed on a catalogue page.

Placement: [IEEE19] before "- [IK03]" (line 123, after the [HV24] entry); [NIST15] before "- [Poi02]" (line 157, after
the [MP86] entry). The citations are [IEEE19] and [NIST15], as the P-APPC2 note proposes.

## 2. The edits

### 2.1 proofs/P-APPC2.md, appendix text (exact old/new; each old occurs once)

**E1. marker 1, [[pending:lem-tl5-cip-axis]] — lines 136–139 (proof of lem:appc-approximant (a)).** Old:

    because 2P + Q = (1 + x)m and P + 2Q = (1 − x)n vanish at x = −1 and x = 1 and b = (1 − x²)s
    ([[pending:lem-tl5-cip-axis]]); its form is the double-null form, and the invariances hold for every metric of the
    class. (b) Each correction is (v − 1/2)^κ times a smooth function, and m, n, s vanish for the seed. (c) is the
    definition. ∎

New:

    because 2P + Q = (1 + x)m and P + 2Q = (1 − x)n vanish at x = −1 and x = 1 and b = (1 − x²)s
    ([[lem:tl5-cip-fields]], in the coordinates (u, v)); its form is the double-null form, and the invariances hold for
    every metric of the class. (b) Each correction is (v − 1/2)^κ times a smooth function, and m, n, s vanish for the
    seed. (c) is the definition. ∎

**E2. marker 4, [[pending:appc-evolution-identity]] — lines 693–698 (rem:appc-rhs-origin, reduced to its last two
sentences).** Old:

    **Remark {#rem:appc-rhs-origin}** (What the sequence evaluates.) In exact arithmetic, with exact jets of a metric of
    the class, X_R, X_m, X_n, X_W and X_s are the values of ∂_u∂_vR, ∂_u∂_vm, ∂_u∂_vn, ∂_u∂_vW and ∂_v²s determined by
    the five equations f̃_11 − f̃_xx = 0, f̃_22 − f̃_xx = 0, f̃_xx = 0, f̃_ln = 0 and f̃_lx = 0 of [[eq:appc-regular]],
    the first two divided by 1 + x and 1 − x, which divide them as polynomials [[pending:appc-evolution-identity]]. This
    is why a fixed point of the cell maps approximates the solution of the characteristic problem. Neither the
    definition of ĝ nor its certificate uses it.

New:

    **Remark {#rem:appc-rhs-origin}** (What the sequence evaluates.) The rule follows the characteristic problem through
    (c), whose outputs X_R, X_m, X_n, X_W and X_s stand for ∂_u∂_vR, ∂_u∂_vm, ∂_u∂_vn, ∂_u∂_vW and ∂_v²s; this is why a
    fixed point of the cell maps approximates the solution of the characteristic problem. Neither the definition of ĝ nor
    its certificate uses it.

**E3. marker 5, [[pending:ref-ieee-754]] — line 716 (def:appc-short).** Old:

    defined these are the operations of the binary64 format of the IEEE standard [[pending:ref-ieee-754]], with rounding
    to

New:

    defined these are the operations of the binary64 format of the IEEE standard [IEEE19], with rounding to

**E4. marker 6, [[pending:ref-fips-180-4]] — line 871 (def:appc-digest).** Old:

    of the Secure Hash Standard [[pending:ref-fips-180-4]] applied to the sequence of its character numbers, one byte per

New:

    of the Secure Hash Standard [NIST15] applied to the sequence of its character numbers, one byte per

**E5. markers 2 and 3, [[pending:lem-tl5-f3-residual]] and [[pending:lem-tl5-l7-rates]] — lines 1207–1211
(sec:appc-norm).** Old:

    every quantity that argument uses: the derivatives in (u, v, x) follow by [[eq:tl5-chain]] with the element's chart,
    and the Lie derivatives of Ric(ĝ) along the commutation fields of the level-K estimate, weighted by μ^(|I|/2), are
    explicit combinations of these derivatives, of f_ab themselves and of the fields' jets, as
    [[pending:lem-tl5-f3-residual]] states. With the weight φ of the weighted norm, whose rates are those of
    [[pending:lem-tl5-l7-rates]], the target of element (i, j) is

New:

    every quantity that argument uses: the derivatives in (u, v, x) follow by [[eq:tl5-chain]] with the element's chart,
    and the Lie derivatives of Ric(ĝ) along the commutation fields of the level-K estimate, weighted by μ^(|I|/2), are
    bounded on U_ij by explicit combinations of the suprema over U_ij of these derivatives and of the fields' jets
    ([[lem:tl5-hf-residual]], whose hypothesis on the f̃_ab holds by [[lem:appc-regular]]). With the weight φ of the
    weighted norm, φ = Φ_o(τ₁) + Φ_i(τ₂) of [[prop:tl5-hf-linear]] for its admissible rates a_o, a_i
    ([[def:tl5-hf-norm]]; at level four those of [[def:tl5-hf4-constants]] and (b) of [[thm:tl5-hfpsi4]]), the target of
    element (i, j) is

### 2.2 chapters/98-references.md (exact)

Old (line 123, first line of the entry; inserted before it):

    - [IK03] A. Ishibashi, H. Kodama, *Stability of higher-dimensional Schwarzschild black holes*, Prog. Theor. Phys. 110

New:

    - [IEEE19] Microprocessor Standards Committee of the IEEE Computer Society, *IEEE Standard for Floating-Point
      Arithmetic*, IEEE Std 754-2019 (revision of IEEE Std 754-2008), IEEE, Piscataway, NJ (2019).
      doi:10.1109/IEEESTD.2019.8766229
    - [IK03] A. Ishibashi, H. Kodama, *Stability of higher-dimensional Schwarzschild black holes*, Prog. Theor. Phys. 110

Old (line 157):

    - [Poi02] E. Poisson, *A reformulation of the Barrabès–Israel null-shell formalism*, preprint (2002).

New:

    - [NIST15] National Institute of Standards and Technology, *Secure Hash Standard (SHS)*, Federal Information
      Processing Standards Publication 180-4, U.S. Department of Commerce, Gaithersburg, MD (2015).
      doi:10.6028/NIST.FIPS.180-4
    - [Poi02] E. Poisson, *A reformulation of the Barrabès–Israel null-shell formalism*, preprint (2002).

### 2.3 Optional: P-APPC2's own Placement and crosswalk rows (not appendix text)

**P1. Placement item 2, its first two bullets (lines 1283–1288).** Old:

    - [[pending:lem-tl5-cip-axis]], [[pending:lem-tl5-f3-residual]] and [[pending:lem-tl5-l7-rates]]: as in the draft.
    - [[pending:appc-evolution-identity]] (in [[rem:appc-rhs-origin]]): the identity that the sequence of (c) of
      [[def:appc-cell]] evaluates, in exact arithmetic, the solution of the five equations named there for the five
      second derivatives. Neither the definition nor the certificate uses it; it needs a written derivation from
      [[eq:appc-regular]] (exact divisions by 1 ± x and the solution of a 4 × 4 system of determinant −1/(Ω⁸R)), or the
      remark can be reduced to its last two sentences.

New:

    - The axis lemma, the residual along the commutation fields and the rates are cited: [[lem:tl5-cip-fields]] and
      [[lem:tl5-hf-residual]] are new lemmas of chapter 87 (proof file P-APPCPEND, merged with or before this appendix),
      and the weight with its rates is that of [[prop:tl5-hf-linear]], [[def:tl5-hf-norm]], [[def:tl5-hf4-constants]]
      and (b) of [[thm:tl5-hfpsi4]]. [[rem:appc-rhs-origin]] is reduced to its last two sentences: the identity it
      stated has no written derivation of the sequence of (c) itself, and neither the definition nor the certificate
      uses it.

**P2. Placement item 2, its last two bullets (lines 1327–1332).** Old:

    - [[pending:ref-ieee-754]]: a bibliography entry for the IEEE standard, for example "[IEEE19] IEEE Standard for
      Floating-Point Arithmetic, IEEE Std 754-2019", cited as [IEEE19]. (A title quoted in the references is exempt from
      the word list of the lint; elsewhere the text says "binary64 format" and defines the arithmetic itself.)
    - [[pending:ref-fips-180-4]]: a bibliography entry for the Secure Hash Standard, for example "[NIST15] National
      Institute of Standards and Technology, *Secure Hash Standard (SHS)*, Federal Information Processing Standards
      Publication 180-4 (2015)", added to the references and cited as [NIST15].

New:

    - [IEEE19] and [NIST15] are cited; their entries are added to the references (item 3).

**P3. the crosswalk row of rem:appc-rhs-origin (line 1403).** Old:

        rem:appc-rhs-origin     paper/reader/proofs/P-APPC2.md@PENDING:693      P-APPC2, Remark the sequence is the
        axis-regular evolution system (pending identity); not used

New:

        rem:appc-rhs-origin     paper/reader/proofs/P-APPC2.md@PENDING:693      P-APPC2, Remark what the outputs of the
        sequence stand for; not used (the identity with the axis-regular evolution system not stated)

Crosswalk line numbers after E2 (−2 lines) and E5 (+1 line): the rows from sec:appc-iteration (700) through
eq:appc-certificate (1203) decrease by 2; eq:appc-target (1213), sec:appc-outcomes (1219) and sec:appc-spot (1236)
decrease by 1; the rows up to rem:appc-rhs-origin (693) are unchanged (checked by recomputing every label's line).
Placement item 3 of P-APPC2 should also say that the two entries of 2.2 are added to the references, and that
P-APPCPEND is merged with or before the appendix (its two labels are cited).

## 3. The new file

proofs/P-APPCPEND.md — md5 39b8b4214bae265a6c14c55c0496741e, 221 lines (drafted in scratchpad/appcpend/, copied once).
- Block 1 (lines 1–57): lem:tl5-cip-fields with proof; placement in sec:tl5-cip-form after lem:tl5-cip-axis (87:1266).
- Block 2 (lines 59–181): lem:tl5-hf-residual (a)–(e) with proof, eq:tl5-hf-residual, eq:tl5-hf-residual-lie, and a
  one-paragraph conclusion; placement in sec:tl5-hf-commutation after 87:3971, before lem:tl5-hf-commutator.
- Placement (5 items) and Crosswalk rows (4 rows, line numbers checked against the file).
- Numbers: results of 87 after the insertion points move by one (after Block 1) and two (after Block 2), displays by two
  after Block 2; no section number changes; no chapter text is edited. (In the scratch build: Lemma 57.46 and
  Lemma 57.126.) If renumbering is unwelcome, Block 1 could become a part (c) of lem:tl5-cip-axis instead (not drafted).

## 4. Checks

- Form: every chapter-text line of P-APPCPEND ≤ 121 characters (crosswalk TSV rows excepted, as in the other proof
  files); no wrapped line starts with "+ ", "- ", "* ", "> ", "#", "=" or "|"; labels lowercase; no file or program
  names, code or AI language in the blocks.
- Baseline (copy of HEAD's chapters): lint --chapters 0 hits; assemble --check 5408 labels, 0 problems.
- Scratch tree with both blocks merged into chapter 87, Appendix C placed as 97-approximant.md with edits E1–E5, and the
  two entries in 98-references.md: `lint.py --chapters`: 7 hits, all the computational pending markers of Appendix C
  (computational-appc-parameters ×2, -1a, -2d, -1d, -targets, -spot); `assemble.py --check`: 5502 labels, 0 problems;
  the in-memory check: problems [], 14 hits = those 7 markers, each as "pending" and as "unresolved symbolic label"; no
  line over 121 characters after labels resolve. Plain assemble.py was not run.
- Private, not for the text: (b) of lem:tl5-hf-residual checked numerically at 5 random points (largest error
  7 × 10⁻¹⁵); marker 4's identity at random exact points (1.4).
- Not read: method/, drive/, extracted/, recovered/. No solver process touched; scripts at nice 19.
