# R-W-NS04: independent reading of W-NS04's repair of N-S04-M1 (thm:ii-a1-5-4 (B), second form)

Reader: R-W-NS04, 2026-12-18. Inputs read and checked by md5: N-S04/FINDINGS.md (80124b38ce81e742e5834a4f95799c34),
R2-AF/REVIEW.md (d46cc41ab045e6b59d259bb75597e0a4), W-NS04/REPAIR.md (67f5794d9c5eb1a76f2c6c3809311724),
W-NS04/patches.json (973cbfd0d4c1cbb400ca93d17188d822), the brief (175455fa593e6bf547e31d95231e2914).
Text read as the merge prints it: `base/` built by `merge/run_trialNS.sh` (76 lists, 383 applied, 0 conflicts;
checks/merge-base.log; `merge/check.sh` on it: assemble problems 0, lint 0 hits, checks/check-base.log). Line numbers
below are those of `base/` unless marked "final" (the tree built with this reader's set, `final/`).

## Summary

- **The gap is real (N-S04-M1, M, confirmed).** Every source the uses cite gives the sign on ∂Σ^± (on Char) only,
  and the first-form proof needs it on a full neighbourhood: where 𝖧_f𝗄 > 0 off Char the last term of Q_ε tends to
  −∞ at fibre infinity and no C_z absorbs it. Own model below and check k01.
- **The second form is correct.** Every step checks: the identity for 𝖧, the lower bound |dℓ_∞| ≥ c_ℓ up to the
  faces, the retraction and the Hadamard split with f_− ≤ 0, the symbols and orders of υ, q_ε, Υ_ε, the absorption
  in Steps 1 and 2 of lem:ii-a1-4-1 (δ ≤ ½ holds automatically, δ ∈ (0, 1/4]), lem:ii-a1-4-2 at the orders 𝗌_j, and
  the perturbation clause including Char(L′) missing the box. The three residual steps close by short written
  arguments (below); what remains is n-level imprecision, no patch.
- **One use was missed (m), patched.** The proof of prop:ii-a-9-9 (s04:2832) still chooses "U ⊂ Ell(G) a neighbourhood
  of T on which 𝖧𝗌 ≤ 0", which need not exist under the second form; prop:ii-a-9-9 is stated "under the hypotheses of
  (L4)", so it inherits the second form, and s06 (P1_k) and Chapter 49 (D11) use it in that form. One clause closes
  it (R-W-NS04-1).
- **R2-AF's tentative n is real and pre-existing (n), patched.** s06: near ℐ⁺ the segments that end in {t_*^♭ < 1}
  leave Ω itself (Ω = cl{t_* ≥ 1}, and t^♭ = t_* on ℐ⁺), where Chapter 16 gives neither P nor the sign; the
  extension Chapter 17 already has (lem:ii-e-1-2 and *The order on the extension region*) closes it (R-W-NS04-2).
  s07: the r-slab order asks the sign "over it", but the backward curves of lem:ii-e-5-3 leave the r-slab across its
  initial faces before entering Ell(E) (R-W-NS04-3). Both are vacuous for the constructed admissible orders on the
  r-slabs (constant s_in there), not for the s06 segments near ℐ⁺, where the order varies.
- **Chapter 49 stands**: the (D5) list and orders are right, the increment stays 2, d = 20,180, and every order the
  second form adds lies in [−71, 71] (symbols) and [−51, 38] (Sobolev), N ≤ 63, at all parameter sets (k05).
- **patches.final.json**: W-NS04's 17 patches verbatim plus R-W-NS04-1..3 (20 in all). Applied in the merge order:
  76 lists, 387 applied, 0 conflicts, no new line over 120; assemble problems 0, lint 0 hits.
- **Confidence: about 90 %** that the repaired text (W-NS04 + these three) is correct at the level of the paper's
  other proofs; the residue is prose-level precision listed under (b), none of which hides a false step I could find.

## (a) Is the gap real?

Yes. Model (k01, exact): L = D_t on T*ℝ², m = 1, 𝖧 = ∂_t, and 𝗌 = s_0 + k t τ̂ with τ̂ = τ/|ζ|, k > 0. Then
𝖧𝗌 = kτ̂: zero on Char = {τ̂ = 0}, so 𝗌 satisfies the second form (and is constant along every characteristic
segment), but 𝖧𝗌 > 0 at points arbitrarily close to Char, so no neighbourhood of a segment carries the first form.
In the commutant of prop:ii-a1-5-3, the last term of Q_ε is 2(𝖧_f𝗄) log ρ_∞ = 2kτ̂ log ρ_∞ → −∞ along every ray
with τ̂ > 0 (k01 G4); Q̃_ε ≥ C_z, on which b_ε, z_ε and the positivity paragraph rest, then fails for every C_z.
The sources supply exactly this kind of sign and no more: def:ii-c-2-4 (1) and prop:ii-c-5-1 (2) (±𝖧_G𝗌 ≤ 0 on
∂Σ^± over Ω_*), the slab orders of s07 (on ∂Σ^±), and lem:ii-f-7-3 (b) (along the future null-bicharacteristic flow,
s09:404, which lives on Char). Admissible orders vary in the fibre variables near ℐ⁺ (ψ_0(x_I)χ_I(ξ̂, |η̂|², …)), so
off Char 𝖧𝗌 has no sign in general. The first form is also not invariant under L ↦ aL (a > 0), which s06 uses
(L′ = (W/W′)L), while the second form is (on Char, H_(aℓ) = aH_ℓ); W-NS04-6 says so correctly. Controls: for
𝗌 = s_0 − kt the first form holds and the log term is favourable (N1, N3); for 𝗌 = s_0 + kt (the remark's example)
𝖧𝗌 = k > 0 on Char and both forms fail (N2).

## (b) The steps of the second form (W-NS04-2, s04:2241–2302)

| Step | Verdict |
|---|---|
| 𝖧 = ρ_∞⁻¹H_(ℓ_∞) − mℓ_∞ρ_∞⁻²H_(ρ_∞), from H_(ρ^mℓ) = ρ^mH_ℓ + mℓρ^(m−1)H_ρ | Correct (k02, exact at m = 1, 2, 3 with x-dependent ℓ and ρ; sign and power controls fail). |
| Chart coefficients of 𝖧 ≤ C_ρ(\|dℓ_∞\| + \|ℓ_∞\|) | Correct: ρ⁻¹H_(ℓ_∞) is linear in dℓ_∞ with bounded factors; ρ⁻²H_ρ is a fixed degree-0 field. |
| \|dℓ_∞\| ≥ c_ℓ where \|ℓ_∞\| ≤ c_ℓ, uniformly up to the faces | Correct; residual step 1 below. From 2C_ρc_ℓ ≤ C_ρ(\|dℓ_∞\| + \|ℓ_∞\|) one gets \|dℓ_∞\| ≥ c_ℓ. |
| 𝖵 = chart gradient / squared length, patched; 𝖵ℓ_∞ = 1; \|𝖵\| ≤ C/c_ℓ; d_0 − 1 derivatives | Correct (each chart's lower bound holds in every chart, so each local field is defined; the partition sums to 1). |
| Retraction exp(−sℓ_∞(p)𝖵)p, length < d_ℓ, ℓ_∞ = (1 − s)ℓ_∞(p), end point in Char ∩ 𝒩 | Correct: speed \|ℓ_∞(p)\|\|𝖵\| ≤ Cη_ℓ/c_ℓ < d_ℓ; continuation inside the 4-box, where \|dℓ_∞\| ≥ c_ℓ > c_ℓ/2 along the curve (\|ℓ_∞\| ≤ \|ℓ_∞(p)\| < η_ℓ ≤ c_ℓ). k03 H2–H4 on a curved model. |
| Hadamard: F(p) − F(end) = ℓ_∞(p)∫(𝖵F)(c(s))ds; F = f_− + g̃ℓ_∞; f_− ≤ 0 on K_3 | Correct: d/ds F(c(s)) = −ℓ_∞(p)(𝖵F)(c(s)); ψ ≥ 0 even, supported in (−1, 1), 1 on [−½, ½] (s04:2101), so ψ_ℓ > 0 only where the retraction is defined and \|ℓ_∞\| ≥ η_ℓ/2 on supp(1 − ψ_ℓ). k03 H5–H7 exact, with controls (wrong direction gives f_− > 0; F/ℓ_∞ alone unbounded; dropping f_− breaks the split). |
| Regularity: f_− has d_0 − 1, g̃ has d_0 − 2 | Correct: 𝖵F has d_0 − 2, the flow of a C^(d_0−1) field is C^(d_0−1) in (time, point), F/ℓ_∞ is d_0 − 1 on supp(1 − ψ_ℓ). |
| f_− in Q_ε and λ; new W ⊂ K_3; ζλ ≥ 0 | Correct: W ⊂ {z ∈ (−3δ, T + 3δ), \|y\| < 3δ_1} ⊂ K_3, so f_− ≤ 0 on supp ζ and log ρ_∞ < 0. |
| Extra term: 𝖧_f(ǎ²) gains 2ǎ²g̃ℓ_∞ log ρ_∞⁻¹; ςH_ℓ(ǎ²) = −b² − b_e² + e² + q_εℓ; υ = 2ζg̃ρ_∞ log ρ_∞⁻¹ | Correct, sign included (k01 G7–G8: μρ^m = ρ). ζ = 1 on supp ǎ_ε (the 2-box). |
| υ ∈ C^((d_0−2))_1 S̃^(−1+δ); q_ε order 2𝗌 − m + δ; q_εℓ and Υ_ε order 2𝗌 + δ; Op(q_εℓ) − Υ_ε order 2𝗌 − 1 + δ | Correct (k04 O1–O5, O12). R2-AF's correction holds; FINDINGS' 2𝗄 − m + δ agrees only at m = 1 (k04 N1). (b), (c) of prop:ii-a1-2-4 suffice: no commutator cancellation is needed, so no new (f) expression. |
| Modified (iii): + Re⟨Op(υ)Ǎ_εLw, Ǎ_εw⟩ | Correct: ⟨Υ_εw, w⟩ = ⟨Op(υ)Ǎ_εLw, Ǎ_εw⟩. |
| Step 1 limit | Correct: Op(υ)^* has order −1 + δ ≤ 0, so Op(υ)^*Ǎ_εw_t → Op(υ)^*Ǎ_εv strongly in H^((m−1)/2) (Step 1's strong convergence), against Ǎ_εLw_t → Ǎ_εLv weakly in H^((1−m)/2) (s04:1945–1960). |
| Step 2 bound and δ ≤ ½ | Correct: H^(𝗌−1+δ) → H^((m−1)/2−1+δ) → H^((m−1)/2) (k04 O6–O8); eq:ii-a1-4-4 bounds ‖Ǎ_εLv‖_((1−m)/2) uniformly in ε; 𝗌 − 1 + δ ≤ 𝗌 − ½ + δ_0 iff δ ≤ ½ + δ_0, and δ ∈ (0, 1/4] by the choice in the positivity paragraph (s04:2207), so the condition is automatic (k04 O9, N2). |
| lem:ii-a1-4-2 at the orders 𝗌_j | Correct: 𝗌_j = 𝗌 − τ + jκ differ from 𝗌 by constants, so F and the split are the same; at each step ‖v‖_(𝗌_j−1+δ) is controlled as ‖v‖_(𝗌_j−1/2+δ_0) is. |
| Perturbation clause | Correct: coefficient ≥ C_ρc_ℓ on the 4-box gives \|dℓ′_∞\| ≥ c_ℓ/2 where \|ℓ′_∞\| ≤ c_ℓ/2; with c_ℓ/2, η_ℓ/2 the length bound is the same Cη_ℓ/c_ℓ < d_ℓ (k04 O13); f′_− ≤ 0 on the same K_3 by the hypothesis on Char(L′) ∩ 𝒩; ǎ′ (built with z′, y′) lies in the 2-box of 𝖧, where ζ = 1. If Char(L′) misses the 4-box and some p ∈ K_3 had \|ℓ′_∞(p)\| < η_ℓ/2, its retraction would end in Char(L′) inside the 4-box: contradiction; so ψ′_ℓ = 0 on K_3, f′_− = 0, g̃′ = F′/ℓ′_∞. |

**The three residual steps.**

1. *b-frame lower bound at the faces.* 𝖧 is continuous on ᵉ³ᵇS*M̃ over supp χ (s04:2451–2454) and nonzero on the
   compact set γ([0, T]); in a local b-frame (e_i) its coefficients h^i are continuous up to the faces, so near each
   point of γ some \|h^i\| ≥ c > 0, and finitely many such neighbourhoods give one c. In a ρℬ chart (log coordinates
   at the faces) each coordinate field is ∂_j = Σ_i A_ij e_i with \|A_ij\| ≤ A uniformly; for 𝖧 = Σ_j H^j∂_j,
   h = AH, so max_j\|H^j\| ≥ max_i\|h^i\|/(nA) ≥ c/(nA) =: 2C_ρc_ℓ. Only this direction of the frame relation is
   needed, and it is the one W-NS04 cites (k06: exact on 2,000 random cases; controls show that a non-log chart and
   the reverse relation alone both fail). Closed.
2. *Uniform Lipschitz bounds for z and y.* The symbols are functions over the interior with bounds uniform in the
   ρℬ charts; lem:ii-a1-5-2 gives z, y with d_0 − 1 derivatives bounded in those charts on O. A retraction curve from
   an interior point stays in the interior (the faces are at infinite distance in the charts and 𝖵 is bounded), so
   only the interior bounds are used. A curve from p ∈ K_3 that left the 4-box would first meet its boundary, where
   z or y differs from its value at p by at least δ or δ_1, which costs length at least min(δ, δ_1)/C. So
   d_ℓ := min(δ, δ_1)/C works. Closed. Imprecision (n, no patch): the text says f_− and g̃ are defined "on K_3", which
   includes face points; only K_3 ∩ M̃° and the homogeneous extension are used.
3. *Curve length across charts.* Take the metric Σ_β θ_β g_β (g_β the Euclidean metric of the chart β, θ_β the
   uniformly smooth partition): by bounded geometry it is uniformly equivalent to every g_β on the support of θ_β,
   so the bounds \|𝖵\| ≤ C/c_ℓ and \|dz\|, \|dy\| ≤ C hold in it with changed constants, and "length" is its length.
   Closed. Imprecision (n, no patch): the metric is not named.

## (c) Every later use

Census of [[thm:ii-a1-5-4]], [[prop:ii-a1-5-3]], [[lem:ii-a1-4-1]], [[lem:ii-a1-4-2]], [[prop:ii-a-9-2]],
[[prop:ii-a-9-9]] in all 62 chapter files (front matter, 01-introduction, 03-theorems, 90-scope, 95, 96 included):
they occur only in s04, s06, s07, s09 and Chapter 49 (71-explicit-constants). No statement elsewhere.

| Site (base) | Content | Verdict |
|---|---|---|
| s04:27, 490, 1433, 1575 | method, no sharp Gårding, the hypotheses via the remark, the two statements | Structural; fine. |
| s04:2090–2093 (W-1) | prop:ii-a1-5-3 statement with the second form | Correct. |
| s04:2241–2302 (W-2) | the second form | Correct; see (b). |
| s04:2315–2316 (W-3) | (B) with the second form | Correct. |
| s04:2335–2357 (W-4) | proof of the theorem: perturbed curves, prop:ii-a1-5-3 in its second form for L and L′ | Correct; "(B) holds on a neighbourhood of γ_α" (2336) is form-neutral. |
| s04:2359–2367 (W-5) | the index: g̃ d_0 − 2; orders −1 + δ, 2𝗌 − m + δ, 2𝗌 + δ; count unchanged | Correct. |
| s04:2369–2378 (W-6) | the remark | Correct, including the invariance under L ↦ aL and "the example fails both forms". |
| s04:2425–2427 (W-7) | (O) | Correct: the segments from WF′(B′) ∩ Char lie in K_U ⊂ U. |
| s04:2462–2470 (W-8, W-9) | (L4) and its perturbation clause | Correct. |
| s04:2528–2600 | prop:ii-a-9-2 "under the hypotheses of (L4)"; L^((1)) has principal symbol ℓ Id; B_1, E_1, G_1 by (O) | Correct in both forms. |
| **s04:2832** | proof of prop:ii-a-9-9: "U ⊂ Ell(G) a neighbourhood of T on which 𝖧𝗌 ≤ 0" | **First form only: m, patched (R-W-NS04-1).** Under the second form such U need not exist; U := 𝒩 ∩ Ell(G) with the sign at the points of Char(L) in U is what (O) needs. |
| s04:2593, 2865–2867 | indices; prop:ii-a-9-2 at d̃ + 1; local uniformity | Fine. |
| s06:13–14, 167–279, 720, 807, 844, 1027 | lem:ii-a1-4-1/4-2 in the radial, trapped and threshold estimates, with their own commutants | Unaffected: the lemma's printed statement is unchanged; the modified (iii) lives in the proof of prop:ii-a1-5-3. |
| s06:212 | "as in the paragraph on the commutator" of prop:ii-a1-5-3 | Unchanged paragraph; fine. |
| s06:303 | ψ of sec:ii-a1-5-2 | Unchanged; fine. |
| s06:1046–1051 (W-10) | (P1): sign at the points of the characteristic set near the segment; orders non-increasing on ∂Σ⁺ by prop:ii-c-5-1 (2) | Correct: Char(W⁻¹P) = Σ and on ∂Σ⁺ the rescaled fields of s06 are positive multiples of 𝖧 on Char. Incomplete at the initial face (tentative n, (e)): patched by R-W-NS04-2. |
| s06:1115 (W-11) | uniformity: (B) in its second form for each P of the ball | Correct: prop:ii-c-5-1 (2) is stated for every g in its ball. |
| s06:1641–1645 (W-12), 1698–1715 | (P1_k): prop:ii-a-9-2, -9-9 with the hypotheses of the theorem | Correct once R-W-NS04-1 is in (prop:ii-a-9-9's proof). "(P2), (P3) are unchanged" carries R-W-NS04-2. |
| s07:663 | lem:ii-a1-4-1 with ς = −1 | Unaffected. |
| s07:727 (N-S04-n1) | ±𝖧𝗌 ≤ 0 on ∂Σ^± | Correct; second form. Below T_0 = 1 the extension paragraph (674–690) supplies the sign. |
| s07:1292 (W-13) | r-slabs, "the second form of its (B)" | Correct with the r-slab definition repaired (R-W-NS04-3). |
| s09:404, 413–420 | lem:ii-f-7-3 (b): "non-increasing along the future null-bicharacteristic flow"; proof gives ±𝖧_G𝗌 ≤ 0 on ∂Σ^± | **Yes, it is stated on the null-bicharacteristic flow, which lies in Char: it gives the second form and no more.** |
| s09:546–548 | interior upgrade for P_+ "with 𝗌′ non-increasing along the future flow (lem:ii-f-7-3 (b))" | Correct under the second form; no patch needed. |
| s09:612–619 | (ii) for P^ε_+, dual metric g_χ⁻¹ + k_ε with k_ε small and supported in {τ ≤ 2ε, R ≥ 1}: lem:ii-f-7-3 (b) applies to each | Correct; uniformity in ε through the perturbation clause (c_ℓ/2, η_ℓ/2). |
| Ch49:1106–1123 (W-14, W-15) | (D5) list: υ (−1 + δ), q_ε (2𝗌_j − m + δ), q_εℓ (2𝗌_j + δ), Sobolev 𝗌_j − 1 + δ | Correct and inside the ranges. The Sobolev order (m − 1)/2 − 1 + δ of Step 2 is not listed but lies in [−σ_* − N − m − 2, K′] (n, no patch). |
| Ch49:1129–1133 (W-17) | proof: "with its paragraph on the second form" | Correct. |
| Ch49:1143 | s09 applies the theorem to smooth P_+, P^ε_+, P_0 only | Unaffected. |
| Ch49:1195 (F2) | (f) expressions of prop:ii-a1-5-3 | No new (f) expression: Op(q_εℓ) − Υ_ε uses (b), (c) only. |
| Ch49:1227–1232 (W-16) | increment of (D5) stays 2 | Correct: g̃ has d_0 − 2, as the commutant symbols; f_− has d_0 − 1. |
| Ch49:1236–1240 | d = 20,104 + 49 + 10 + 11 + 1 + 5 = 20,180 | Correct (k05 D1–D3). |
| Ch49:1205–1225 | boxes | At all twelve (D5) sets of the proof and the two (R) pairs (W-NS04's 13 counted (R) once), every old and new order lies in [−71, 71] and [−51, 38], N ≤ 63; the printed τ and σ_* agree (k05). |

## (d) R2-AF's six items

1. lem:ii-a1-4-1 (iii) with the extra term and the t → 0 limit: covered (W-2, Step 1 and Step 2 additions).
2. Perturbation clause, perturbed curve not characteristic, box missing Char(L′): covered (W-2, last sentences).
3. Order of q_ε (2𝗌 − m + δ) and of the added operator (2𝗌 + δ): covered. W-NS04 uses Υ_ε = Ǎ^*Op(υ)ǍL in place of
   R2-AF's ½(Op(q)L + L^*Op(q)^*); it factors through Ǎ_εLv, which is what eq:ii-a1-4-4 bounds, and avoids L^*.
4. dℓ_∞ ≠ 0 on Char over the box including the faces: covered (b-frame argument; residual step 1).
5. Wording at the sites: s06 (P1) and (P1_k) (W-10, W-12), s07:722 (n1), s07:1287 (W-13) covered; s09:543 and 615
   need no change, as lem:ii-f-7-3 (b) is already a statement on the characteristic flow.
6. Other restatements of (B): (O), (L4) twice, the uniformity, the remark covered (W-4, W-6..W-9); prop:ii-a-9-2 takes
   the hypotheses of (L4). **One was missed**: the proof of prop:ii-a-9-9 (s04:2832); added as R-W-NS04-1.

## (e) R2-AF's tentative n

Real, pre-existing and independent of the route (the first form needs the same sign there). Two parts:

- **s06.** (P2) controls u in {t_*^♭ < 1}, so the segments of Steps 1–6 must end strictly inside it; a neighbourhood
  of each crosses {t_*^♭ = 1} and leaves Ω_*. Over M° away from ℐ⁺ this stays in Ω, where P is given and (per R2-AF)
  the proof of prop:ii-c-5-1 gives the sign. Near ℐ⁺ it does not: Ω = cl{t_* ≥ 1} (s04:66, t_* = t − r) and
  t^♭ = t_* on ℐ⁺, so the neighbourhood reaches {t_* < 1}, where Chapter 16 defines neither P nor the sign. R2-AF's
  suggested "over Ω" would therefore not suffice. Chapter 17 already treats exactly this collar (lem:ii-e-1-2: P^ext
  on {r ≥ r^♯, t_* ≥ 1/2}, P^ext = P on Ω, dt^♭ past timelike on the collar; *The order on the extension region*,
  674–690: the admissible order by its own formula is a slab order on {t_* ≥ 1/2} outside Ω_*). Neither depends on
  Chapter 16, so a forward reference is not circular. The segments stay in {r ≥ r_1} (dr future timelike on
  {r_0 ≤ r ≤ r^♮}, so r increases backward) and enter Ell(E) inside the collar ⊂ {t_* > 1/2}. **Patch R-W-NS04-2**,
  in (P2), carried into the b-regular proof by "(P2), (P3) are unchanged".
- **s07 r-slabs.** "A slab order on an r-slab … over it": lem:ii-e-5-3's backward curves reach {r > b} or
  {t^♭ < T_0} and must enter Ell(E) there, outside the r-slab. **Patch R-W-NS04-3**: "over it and near its initial
  faces", with the justification for admissible orders extended below {t^♭ = 1} by the same paragraph. For the
  constructed orders this is vacuous (they equal s_in near r ≤ r^♮ + δ_♮ < r_h + 1 at t_* ≥ 1/2); for a general slab
  order it is needed. The comparison remark at s07:1450–1451 ("admissible orders are slab orders by prop:ii-c-5-1 (2)")
  is left as it is (n).

## (f) Grades

| Id | Where | Grade | Status |
|---|---|---|---|
| N-S04-M1 | thm:ii-a1-5-4 (B) | M | Confirmed; repaired by W-NS04-1..17 with R-W-NS04-1. No REPAIR NEEDED left. |
| R-W-NS04-a | s04:2832, proof of prop:ii-a-9-9 | m | First form left in a proof the second form passes through; R-W-NS04-1 (one clause). |
| R-W-NS04-b | s06 (P2), initial face near ℐ⁺ | n (pre-existing; R2-AF's tentative n, confirmed) | R-W-NS04-2. |
| R-W-NS04-c | s07:1255, r-slab order | n (pre-existing; vacuous for the constructed orders) | R-W-NS04-3. |
| R-W-NS04-d | s04 second form: "on K_3" includes face points; the length metric is not named | n | No patch; arguments above. |
| R-W-NS04-e | Ch49 (D5) list omits the Sobolev order (m − 1)/2 − 1 + δ | n | No patch; inside the stated range. |
| R-W-NS04-f | s07:1450–1451 remark cites prop:ii-c-5-1 (2) only | n | No patch. |

## Changes: patches.final.json (replaces W-NS04/patches.json)

W-NS04-1..17 verbatim (checked equal, k07 P1), then:

- **R-W-NS04-1** (23-s04-compactified.md, proof of prop:ii-a-9-9): "a neighbourhood of T on which 𝖧𝗌 ≤ 0. Apply (O)
  to U" → "a neighbourhood of T with 𝖧𝗌 ≤ 0 on U, or, in the / second form, at the points of Char(L) in U. Apply (O)
  to U" (final 2832–2833).
- **R-W-NS04-2** (25-s06-regularity.md, (P2) of sec:ii-d-5), after "u is controlled at every order there.": "A backward
  segment of (P1) that ends there crosses {t_*^♭ = 1}, and a neighbourhood of it leaves Ω_*, near ℐ⁺ also Ω, where
  P is not given. There P is replaced by P^ext of [[lem:ii-e-1-2]]: it agrees with P on Ω, so that P^ext u = Pu, u
  being supported in Ω_*, and t_*^♭ decreases along its backward flow across the collar below {t_*^♭ = 1} (its
  (iv)). The orders 𝗌 and 𝗌 + 1 are continued by their own formula [[eq:ii-c-5-3]], which keeps the sign of (P1) on
  {t_* ≥ 1/2} (*The order on the extension region* in [[sec:ii-e-3-2]])." (final 1052–1057). It takes the choice of
  ε_ι that the Chapter 17 paragraph makes, a parameter of the construction of prop:ii-c-5-1.
- **R-W-NS04-3** (26-s07-energy.md, sec:ii-e-5-3): "… with ±𝖧𝗌 ≤ 0 on ∂Σ^± over it and near its initial faces,
  across which the backward curves of [[lem:ii-e-5-3]] leave it. Admissible order functions are slab orders on the
  r-slabs inside Ω_*, by [[prop:ii-c-5-1]] (2), and below {t^♭ = 1} by *The order on the extension region* in
  [[sec:ii-e-3-2]]; so are constants." (final 1260–1263).

Each "old" occurs once in the unpatched chapter and was applied at its turn (k07 U, T). House rules: every added line
≤ 120 characters, no wrapped line starting with | = - + * > or "N.", no file or program names (k07 R, with controls).

## Checks (checks/)

| File | Result | What it checks |
|---|---|---|
| apply_and_check.sh | apply rc 0: 76 lists, 387 applied, 0 conflicts, no new line > 120; assemble problems 0; lint 0 hits | the final set in merge order (R-W-NS04/patches.final.json in W-NS04's slot), then merge/check.sh |
| k01_gap.py | 13 PASS, 0 FAIL | the gap model; the split in it; the extra term's sign; controls |
| k02_identity.py | 11 PASS, 0 FAIL | 𝖧 = ρ⁻¹H_(ℓ_∞) − mℓ_∞ρ⁻²H_ρ at m = 1, 2, 3; controls |
| k03_hadamard.py | 15 PASS, 0 FAIL | retraction, Hadamard split and f_− ≤ 0 on a curved model where the first form fails; controls |
| k04_orders.py | 20 PASS, 0 FAIL | orders of υ, q_ε, Υ_ε; Step 2 mappings; δ ≤ ½; μρ^m = ρ; perturbed length; controls |
| k05_box.py | 21 PASS, 0 FAIL | Chapter 49 boxes at every parameter set, printed τ and σ_*, D_0, d = 20,180; controls |
| k06_frame.py | 5 PASS, 0 FAIL | the one-way frame bound; controls (non-log chart, reverse relation) |
| k07_patches.py | 60 PASS, 0 FAIL | the set: verbatim carry-over, uniqueness, applied at turn, house rules; controls |
| run_all.sh, RESULTS.txt | all rc 0 | runs everything above |

All Python checks run with `python3 -I` (3.13, sympy 1.14). For reference, W-NS04's c01–c05 were also run after mine:
11, 12, 5, 20, 9 PASS, 0 FAIL (checks/wns04-*.out); c06 was not run, as it writes outside this directory.
