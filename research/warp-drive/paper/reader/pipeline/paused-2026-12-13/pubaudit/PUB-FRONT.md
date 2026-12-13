# PUB-FRONT — audit of the abstract, introduction, theorem chapter and scope chapter

Paper: *Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes*, reader's edition, chapters
as at 2026-12-13. Chapter sources are in research/warp-drive/paper/reader/chapters/; file:line refers to them.
Rendered numbers come from an in-memory assembly that is byte-identical to PAPER.md.

Grades: **M** means a claim stronger than proved, a wrong number, or a wrong reference that misleads. **m** means
imprecise or inconsistent, but not misleading. **n** means style.

**Totals: M 0, m 8, n 8.** Every finding except n8 is fixed in a copy in S/pubaudit/front/. With those copies the paper
assembles with 0 problems and the same 5,511 labels, and lint reports 0 style hits on them.

## 1. Findings

| # | Gr | file:line | Text as it stands | Evidence | Replacement (as applied in the fixed copy) |
|---|---|---|---|---|---|
| m1 | m | 00-front.md:38–39; 01-introduction.md:158–160; 03-theorems.md:402–404 | "existence holding where the solution is the seed and on a strip beyond it" (intro and theorem chapter: "…and on a strip beyond it whose width is not estimated") | Existence beyond the seed is proved only when u* < u₀, i.e. only when the ingoing data cone C₀ = {v = 0, −10 ≤ u ≤ u*} is short enough. See thm:ten-l5 (b), 87-ten-l5.md:589–595 (the condition at 592); lem:tl5-seed (a), 87:521–523, with −0.7698 < u₀ < −0.7697; rem:tl5-beyond 87:3620. The scope chapter states the condition (90-scope.md:251–253); the other three omit it. | Abstract: "…existence holding where the solution is the seed and, when the ingoing data cone is short enough, on a strip beyond it whose width is not estimated." Intro and theorem chapter: "…where the solution is the seed and, when the ingoing data cone is short enough, on a strip beyond it whose width is not estimated ([[thm:ten-l5]])". |
| m2 | m | 90-scope.md:260–263 | "the continuation lemma … needs an a priori estimate on a whole region, the axes included, and a closing condition, and the residual bounds proved hold at points and on boxes of a region not of that form" | This reads as if the a priori estimate were not addressed. It is proved, conditionally, for solutions close to an explicit background: thm:tl5-hf 87:4734 (with the closing condition eq:tl5-hf-closing 87:4745), thm:tl5-hf4 87:5141, and the December sharpenings to thm:tl5-hfaleph4 87:12000 and thm:tl5-hfaleph 87:12046. What is missing is that its hypotheses are verified for no background: rem:tl5-beyond 87:3623–3632 and the last sentence of 57.43, 87:12092–12093. | "…and a closing condition. For solutions close to an explicit background that estimate is proved, under hypotheses that are explicit inequalities on the background, its residual and the data, the closing condition among them ([[thm:tl5-hf]], [[thm:tl5-hf4]], and with sharper constants [[thm:tl5-hfaleph4]], [[thm:tl5-hfaleph]]); these hypotheses are established for no background at 10 l5, the residual bounds proved holding at points and on boxes of a region not of that form ([[lem:tl5-continuation]], [[rem:tl5-beyond]])." |
| m3 | m | 01-introduction.md:158–160; 03-theorems.md:402–404 | The 10 l5 summary names only thm:ten-l5. | The larger part of chapter 57, including all of sections 57.21–57.43 added in December, proves conditional existence close to an explicit background: thm:tl5-hf, thm:tl5-hf4 and their sharpenings through thm:tl5-hfaleph. Each ends "established in this paper for no background at 10 l5". Neither the introduction nor the list of further results mentions this. | Intro: after "([[thm:ten-l5]])" add "; existence on a whole region close to an explicit background is reduced to explicit inequalities on the background, its residual and the data, and these are established for no background at 10 l5 ([[thm:tl5-hf]], [[rem:tl5-beyond]])". Theorem chapter: "; for data close to an explicit background, existence on a whole region is reduced to explicit inequalities on the background, its residual and the data ([[thm:tl5-hf]], [[thm:tl5-hf4]], and with sharper constants [[thm:tl5-hfaleph4]], [[thm:tl5-hfaleph]]), and these are established for no background at 10 l5 ([[rem:tl5-beyond]])." |
| m4 | m | 03-theorems.md:42 | "λ ≤ λ_Ω := min(1, δ0)/10" | The body calls this number λ1: eq:lambda-one 05-inequalities.md:17, 06-uniform-existence.md:23, 09-past-construction.md:73. That clashes with the threshold λ1 of thm:settling (03-theorems.md:290). The reader of chapter 3 has no way to match λ_Ω with the body. | "λ ≤ λ_Ω := min(1, δ0)/10 with δ0 = q0 − a as in [[sec:domain]] (written λ1 in [[eq:lambda-one]], and not the threshold λ1 of [[thm:settling]]; a condition the construction imposes, …)" |
| m5 | m | 03-theorems.md:349 | "settles to the change of mass on each region r ≤ R, the horizon included" | thm:rw-settling (b), 64-rw-gauge.md:353–358, holds on {r_♭ < r ≤ R′, t_* ≥ T′}; the scope chapter says the same (90-scope.md:164–165). | "on each region r_♭ < r ≤ R′, the horizon included" |
| m6 | m | 03-theorems.md:363–367 | "at the other damping parameters h = 1/γ_C ∈ (0, 10⁻⁶) with the same gauge parameters, for the index sets as the proofs construct them, lower bounds …, upper bounds …" | thm:tr-transfer 71-explicit-constants.md:5816–5817 assumes that the parameter point (h, 1/100, 1/100) is admissible. Its lower bounds hold "at every h … at which the parameter point … is admissible" (71:5835–5836), and rem:tr-scope 71:5838–5842 says this is not decided at any such h. The scope chapter carries the condition (90-scope.md:82–89). | "…with the same gauge parameters at which the parameter point is admissible, which is not decided at any of them, for the index sets as the proofs construct them, …" |
| m7 | m | 00-front.md:32–36 | "…among them an upper bound for λ0 at a numerical point; for the loss d with which the settling proof applies the Nash–Moser theorem, a lower bound at every point … which grows like …, and, at a parameter point not shown to lie in it, …, 1.403 × 10²⁰ < d < 1.42556 × 10³⁸;" | The clause has no verb, and "which grows" can attach to the point rather than to the bound. Content: thm:ec-lb-proved 71:1747, rem:ec-lb-unbounded 71:1828, thm:loss-d 71:1482, thm:uc-integer 71:2811. | "…among them an upper bound for λ0 at a numerical point, and the loss d with which the settling proof applies the Nash–Moser theorem is bounded below at every point of the set on which settling is proved at which the damping parameter is at least 10⁶, by a bound that grows like the inverse square of the gauge parameter and like the square of the damping parameter, so that d is unbounded on that set, while at a parameter point not shown to lie in it, for one admissible choice of the index sets, weights, orders and inner products, 1.403 × 10²⁰ < d < 1.42556 × 10³⁸;" |
| m8 | m | 27-s08-iota-normal.md:1096, 1664 | "#### Proof of Proposition 3.1" and "#### Proof of Proposition 5.1", written out by hand. They print as "18.3.6 Proof of Proposition 3.1" and "18.5.6 Proof of Proposition 5.1". | No Proposition 3.1 or 5.1 exists: 3.1 is thm:main and 5.1 is lem:sobolev. The propositions proved are prop:ii-f-3-1 = Proposition 18.13 (27:727) and prop:ii-f-5-1 = Proposition 18.25 (27:1299). The next line names them correctly, so the error does not mislead. | "#### Proof of [[prop:ii-f-3-1]] {#sec:ii-f-3-6}" and "#### Proof of [[prop:ii-f-5-1]] {#sec:ii-f-5-6}". The assembler resolves keys in headings, so these print as Propositions 18.13 and 18.25. |
| n1 | n | 00-front.md:37 | A one-line source fragment, "μ0 = √72 l5², timelike". | Source layout only; it does not change the rendered text. | Removed when the paragraph tail was rewrapped to 120 columns. |
| n2 | n | 00-front.md:38 | "at the physical wavelength 10 l5" | The body says "prescribed wavelength": thm:ten-l5's title (87:584), 01:159, 03:402, and 90-scope. | "at the prescribed wavelength 10 l5" |
| n3 | n | 00-front.md:20–22 | "When μ0 > √72 l5², … converging to it at O(λ), and after the shell every sphere's mass is the limit's to O(λ²)." | prop:mean-mass (03-theorems.md:101) holds for every μ0 ≥ √72 l5², and before the shell as well as after it. The sentence ties it to μ0 > √72 l5² and to "after". | "…converging to it at O(λ); before and after the shell every sphere's mass is the limit's to O(λ²)." |
| n4 | n | 01-introduction.md:103 | "(the smallness condition of Theorem 4.2)" | This means [HL18] Theorem 4.2, quoted at 01:24. The paper's own 4.2 is Lemma 4.2. The neighbouring items write "their (1.3)", "his (2.9)" and "their Theorem 1.9". | "(the smallness condition of their Theorem 4.2)" |
| n5 | n | 03-theorems.md:43 | "the data are solved in H^s(S³) with s > 3/2 + 4" | 07-data.md:453–459 fixes s_1 > 3/2 + 4 and s := s_1 + 2. The iterates are bounded at s and contract at s_1, and the solution is in X_s. | "the data are solved in H^s(S³) with s > 3/2 + 6, by a contraction at the index s − 2" |
| n6 | n | 63-own-data.md:18, 22 | Renders as "(Sections Section 44.4 and Section 44.5)" and "(Sections Section 44.6, …)". | The keys render with their kind word, so "Sections" doubles it. | "([[sec:own-orders]] and [[sec:own-sigma]])" and "([[sec:far-homogeneity]], [[sec:cutoff-expansion]], [[sec:own-continuation]] and [[sec:own-vacuum]])" |
| n7 | n | 83-localised-data.md:946 | Renders as "Lemma Lemma 53.13". | Same cause as n6. | "[[lem:loc-cone-frame]] gives" |
| n8 | n | 64-rw-gauge.md:771, 827, 848, 872, 1095 | "Lemma 11" of [HKW18] with no citation key in the sentence. | It is external. An internal number would carry a chapter prefix, so the reference is unambiguous but bare. This is outside the four chapters. | Not applied (optional): "[HKW18, Lemma 11]". |

## 2. Task 1 — claims and numbers against their proofs

Front, introduction and theorem chapter, with the merged values:

| Claim (where stated) | Where proved | Result |
|---|---|---|
| Reduction to 2+1 gravity with target (3/2) dψ² + 2 dω² (00, 01:99) | prop:reduction 02-setting.md:55 | MATCH (statement; not re-derived) |
| Vaidya domain inside or on the horizon iff μ ≥ √72 l5²; r_q = (√72 μ l5²)^(1/4); x_K = l5²√𝒦 (00, 01, 03) | sec:domain 02:237, prop:vaidya 02:172 | MATCH |
| Construction; dμ/dv = (2/9) A² env², the null dust of Isaacson's flux; not strongly (00, thm:main 03:10) | thm:main 03:10 with its proof chapters; checked: Isaacson flux (1/4)(4/3)A²env²r⁻³ = (3/(2r³))(2/9)A²env² | MATCH |
| k = 6, N = K + 3, approximant of order K (03:41) | thm:uniform-existence 06:31, thm:approximant 04:466 | MATCH |
| λ_Ω := min(1, δ0)/10 (03:42) | eq:lambda-one 05:17 | MATCH in value; notation clash (m4) |
| Data in H^s, s > 3/2 + 4 (03:43) | 07-data.md:453 | MISMATCH in index (n5) |
| High-frequency on D_T once λ < l5/10 (03:46–48) | x_K ≤ 1 on D_T, so λ𝒦^(1/4) ≤ λ/l5 | MATCH |
| Envelope: ∫ env_C² = 105/128 = ∫ sin⁸, c bounds; 4th-derivative jump 8π⁴/27 (03:52–63) | lem:envelope-constant 86:69 (1.3240867 < c_e < 1.3240879); jump recomputed | MATCH |
| prop:boundary-spacelike, eq:boundary-margin, δ_b (03:66–76) | Recomputed: g^rr = f, f(r_q) = 1 − √(μ/(√72 l5²)), r_q′ = r_q μ′/(4μ) | MATCH |
| prop:one-zero: at most one zero; exactly one, at O(λ), on columns √μ(v) ≤ v − τ0 − δ1 when μ0 > √72 l5² (00:20–22, 03:80) | 03:80 statement, ch:horizon-mass | MATCH (abstract-level wording; n3) |
| Hawking mass M[S_(v,r)](g0) = μ(v) (03:94) | Recomputed: Θ = −9f/r², M = r²(1 − f) | MATCH |
| prop:mean-mass: O(λ²) outside the shell, O(λ) inside (00:22, 03:38, 03:101) | ch:horizon-mass | MATCH; the abstract over-restricts (n3) |
| thm:past-construction: κ_P = 1/2, V_P, items (P-i)–(P-v) (03:180–197) | 09-past-construction.md:25, 553–562 | MATCH |
| Bondi mass μ(v) + O(λ) during the shell; μ_end + (2/9)λ²A²∫env′² + O(λ³) after (00:23–25, thm:bondi-law 03:218) | 10-bondi.md:790–792 | MATCH |
| Settling (i) to Tangherlini, (ii) to slowly rotating Myers–Perry (00, thm:settling 03:276) | thm:settling-precise 60:66, proof 60:287 (r_♭ ∈ (0, ½√μ_end], K = d_1 + 14) | MATCH |
| Constants d_1 = 22d + 292 + L_P, K = 22d + 306 + L_P, L_P ≤ 43, K < 3.13622 × 10³⁹ (03:312–318) | prop:uc-data-order 71:5614 (K ≤ 22D_NM + 345) | MATCH |
| Interior after the shell up to the curvature boundary (00, 03) | prop:interior 62:72 | MATCH |
| Own data settle without gluing, wider by half-integer orders (00, 03) | thm:own-data 63:40 | MATCH |
| Two crossing dusts; restricted massless Vlasov limits (00, 03) | thm:two-dusts 80:68, thm:vlasov 82:286 | MATCH |
| Upper bound for λ0 at a numerical point (00, 01, 03) | prop:lambda0 86:268, def:lambda0-point 86:20 | MATCH |
| d bounded below wherever γ_C ≥ 10⁶ on the proved set; grows like z⁻² and γ_C²; unbounded (00:32–35, 01:152–155, 03:360–362) | thm:ec-lb-proved 71:1747 (h ≤ 10⁻⁶, γ_C = h⁻¹), eq:ec-lb-numbers 71:1760, rem:ec-lb-unbounded 71:1828 | MATCH |
| d > 2.2456 × 10⁹ z⁻²(1 + 25.15z)⁻² and d > 0.3168 γ_C² (01:153) | eq:ec-lb-numbers 71:1760 (the proof carries 2.24566 and 0.31686) | MATCH |
| 1.403 × 10²⁰ < d < 1.42556 × 10³⁸ at one admissible choice, at a point not shown to lie in the proved set (00:35–36, 01:155–157) | thm:loss-d (ii) 71:1482 (every choice of the weights), thm:uc-integer 71:2811 (D_NM < 1.42556·10³⁸, choice of def:uc-choice 71:2624 with the smaller index sets), rem:ec-point-outside 71:67 | MATCH. The abstract correctly does not use 1.2250·10²⁷: cor:is-lower 71:3611 concerns the index sets as constructed, not those of def:uc-choice |
| d > 1.2250 × 10²⁷ for the index sets as constructed (01:156) | cor:is-lower 71:3611 | MATCH |
| N_NM = 21d + 6 (03:361) | thm:loss-d, eq:uc-integer | MATCH |
| tr-transfer: unbounded near γ_C ∈ (10⁶, 2 × 10⁶); γ_C ≤ 2.1 × 10¹⁰ off a set of length < 1.7 × 10⁻¹¹; condition decided only at 10⁶ (03:363–367) | thm:tr-transfer 71:5816, h_m = 4.76·10⁻¹¹ (71:5753), 𝖩 length < 1.698·10⁻¹¹ (71:6392), prop:tr-mu-small 71:6442, thm:tr-flat 71:6663, prop:tr-flat-lower 71:6711 | MATCH in numbers; omits admissibility (m6) |
| RW gauge settling region (03:349) | thm:rw-settling 64:342 (b) | MISMATCH (m5) |
| Harmonic gauge rate t*^(−min(p_0, 3/2)+ε), p_0 > ½ + 2γ_Υ (03:350–357) | thm:harmonic-rate 66:1127 | MATCH |
| Equality: timelike curves cross the boundary in a layer whose width → 0 (00:36–38, 03:396–399) | thm:layer 84:932 (window W_λ of length 4πλ, level λ¹⁴), cor:layer 84:1020 | MATCH |
| Two cones, [0, 7.2] × [0, 4.5] (03:386) | thm:loc-axis 83:2470; 83:723, 83:3220 | MATCH |
| 10 l5: no separation of scales (λ = 10 l5 is 10 curvature lengths on x_K = 1, more than 2.91 and 0.92 at the horizon) | thm:ten-l5 (a) 87:586–587, prop:tl5-scales 87:36 | MATCH |
| 10 l5: existence on the seed and on a strip (00:38–39, 01:158–160, 03:402–404) | thm:ten-l5 (b) 87:589–593 | MISMATCH in hypothesis: u* < u₀ omitted (m1). Nothing beyond the seed and the strip is claimed: MATCH with rem:tl5-beyond 87:3617 and 57.21–57.43 |

Scope chapter (90-scope.md):

| Claim | Where proved | Result |
|---|---|---|
| sin⁴ envelope C³ not C⁴, covered for no K ≥ 6 (21, 249) | rem:envelope-regularity | MATCH |
| μ0 > √72 l5²: spacelike with uniform margin; equality layer; prop:eq-domain need not shown (30–35) | prop:boundary-spacelike 03:66, thm:layer 84:932, cor:layer 84:1020, prop:eq-domain 84:159 | MATCH |
| δ ∈ (0, 1/2], P > 4, levels λ^(3±δ), windows 4πλ, first reach between λ^P and λ^(3+δ) (35–38) | prop:layer-regions 84:1210 (i)–(ii) | MATCH |
| Factor 1 ± 2λ^(1/10) (39) | rem:edge-criterion 85:2034 (γ = 1/10) | MATCH (statement level) |
| λ0 < 0.0024433 / 0.0019079 / 0.0012228, factor above 409 (50–54) | prop:lambda0 86:268, ~86:302 | MATCH |
| λ1 < δ ≤ 2^−(32d+9), ω̃(2δ) ≤ 2^−(32d+8) | prop:ec-delta-cap 71:1553 | MATCH |
| Forward operators ≤ 20,180 (20,183 at h + h_rem + h_tot) | thm:loss-d (i) 71:1482 | MATCH |
| Lower bounds 2.2456·10⁹…, 0.3168γ_C², N_NM 4.7158·10¹⁰…, 6.654γ_C², log₁₀δ < −2.163·10¹⁰… and −3.052γ_C² | thm:ec-lb-proved 71:1747, cor:ec-lb-delta 71:1794 | MATCH |
| d > 1.403·10²⁰, N_NM > 2.946·10²¹, log₁₀δ < −1.351·10²¹ (72) | thm:loss-d (ii), prop:ec-delta-cap | MATCH |
| d > 1.2250·10²⁷, N_NM > 2.5725·10²⁸ (73) | cor:is-lower 71:3611 | MATCH |
| d below 1.42556·10³⁸, N_NM below 2.99367·10³⁹ (77–78) | thm:uc-integer 71:2811 | MATCH |
| K = d_1 + 14 = 22d + 306 + L_P, L_P ≤ 43, K < 3.13622·10³⁹ (79–80) | prop:uc-data-order 71:5614 | MATCH |
| 2.0517·10¹⁰/μ(h); h_μ ∈ (5·10⁻⁷, 10⁻⁶); h ≥ 4.76·10⁻¹¹ outside a set < 1.7·10⁻¹¹; admissibility not decided; h♭ (82–92) | thm:tr-transfer 71:5816, prop:tr-mu-small 71:6442, rem:tr-scope 71:5838, thm:tr-flat 71:6663, prop:tr-flat-lower 71:6711 | MATCH |
| N′ = 13 used only in the explicit-constants chapter (94) | lem:fwd-orders 71:471 | MATCH (reference; value not re-derived) |
| e_Υ ≤ ½ and γ_Υ ≤ ¼ suffice (99) | prop:tf-gauge-explicit 32:912 ("then z ≤ ⅛ and Λ_tf ≤ 41/64"); recomputed Λ_tf(¼, ½) = 0.6406 | MATCH |
| Resolvent bounds on {6/5 ≤ r ≤ 4} for 0 < \|σ\| ≤ 3; 11.477 for 3 ≤ \|σ\| ≤ 384 (106–108) | prop:morawetz-resolvent-l-ge-1, prop:morawetz-l-zero 70:509, thm:band 70:1402, I at 70:73 | MATCH |
| λ_L < 2.71·10⁻¹² for env_C (117–118) | rem:layer-threshold-size 84:1371 (2.709·10⁻¹² at K = 6, 2.3·10⁻¹² at K ≥ 7) | MATCH |
| RW region r_♭ < r ≤ R′ (164–165) | thm:rw-settling 64:342 (b) | MATCH |
| Uniqueness within 1/50 of Tangherlini, weight a_0 ∈ (0, ½); not attempted at a_0 ≤ ½ (153–155) | prop:own-uniqueness 63:1825, rem:own-low-weight 63:1838 | MATCH |
| Slice bent by at most 0.0012; bands 4.2882–4.5310 and 4.2955–4.5258 (215–217) | thm:loc-bent-slice 83:167, prop:loc-band 83:154–156 | MATCH |
| [0, 7.2] × [0, 4.5] (229) | thm:loc-axis 83:2470, 83:723 | MATCH |
| 10 l5: seed for v ≤ 1/2; strip 1/2 ≤ v ≤ s when u* < u₀, −0.7698 < u₀ < −0.7697; smooth there, C³; trapped leaves, MOTS at or outside the generator (251–256) | thm:ten-l5 87:584 (a)–(c), lem:tl5-seed (a) 87:521–523 | MATCH |
| Local theory for smooth data; staged gluing in C³ (256–260) | thm:tl5-cip 87:1865, prop:tl5-cip-unique, cor:tl5-cip-staged | MATCH |
| No existence claimed beyond the strip (260–263) | rem:tl5-beyond 87:3617, 87:12092–12093 | MATCH in claim; the a priori estimate wording does not reflect thm:tl5-hf (m2) |

The December sections of chapter 57 (57.21–57.43) were checked in particular. They add sharpened conditional theorems
(thm:tl5-hfv to thm:tl5-hfaleph), and each closes with "established in this paper for no background at 10 l5". 57.38
says "No earlier statement changes", and 57.39 says no statement there "changes a constant or a closing condition". No
front or scope number depends on them, and no front or scope sentence claims existence beyond the strip. The edition
claims nothing for Appendix C, and none exists in PAPER.md, which has Appendices A and B only.

## 3. Task 2 — prose text references, counted without sampling

A script went over every reference phrase in the assembled PAPER.md, meaning a kind word (Chapter, Section, Theorem,
Lemma, Proposition, Corollary, Definition, Remark, Part, Appendix) followed by numbers. It checked that each target
exists, that the kind matches under the shared result counter, that any item letter such as "(c)" exists in the result,
and that no kind word is doubled. A second script scanned the chapter sources with every [[key]] masked, to find the
references written out by hand.

- **Phrases found: 28,625.** 1,640 were classed as literature by rule: a citation key in brackets, "[KEY] Theorem",
  "their/his/its/Hintz's", "of/in [KEY]", quotations and block quotes. The remaining 26,985 phrases (29,664 targets)
  were checked as internal.
- **Flagged: 180, all read by hand.**
  - 175 are literature citations the rule did not recognise: 109 in Appendix A, and the others in Hin26, Hin26c,
    Hin26d, Hin23a, HKW18 and BGP passages.
  - 3 are false positives, where a number follows "and" (70:751 "Proposition 48.16 and 3.7436", 71:1836, 71:6611).
  - 2 are genuine (m8).
- **Internal references: 26,810 phrases, 29,400 targets.** Wrong: **5**. Two point to a non-existent proposition, the
  headings of m8 at 27-s08-iota-normal.md:1096 and 1664. Three render with a doubled kind word (n6 ×2, n7). All other
  26,805 resolve to an existing item of the right kind, and every item letter exists. The other 26,808 phrases carry
  [[key]]s, so each points at the item its author keyed. For the four front chapters, each reference behind a claim in
  §2 was also read and is the thing meant.
- **Written out by hand in the sources: 1,824 phrases.** 1,632 are literature by rule. The other 192 were read by hand:
  189 are literature, 1 is literature but ambiguous (n4, 01:103) and 2 are internal (m8). **Internal references written
  out by hand: 2, both wrong.**
- assemble.py --check: 5,511 labels, 0 problems. lint.py --chapters: 62 files, 0 hits.

## 4. Fixed copies

Each fixed copy is in S/pubaudit/front/ under its own name, with only the fixes above applied. Two paragraphs were
rewrapped to keep lines within 120 columns: the abstract tail of 00-front.md and two bullets of 03-theorems.md.

- 00-front.md (m1, m7, n1, n2, n3)
- 01-introduction.md (m1, m3, n4)
- 03-theorems.md (m1, m3, m4, m5, m6, n5)
- 90-scope.md (m2)
- 27-s08-iota-normal.md (m8)
- 63-own-data.md (n6)
- 83-localised-data.md (n7)

With the copies in place:
- the in-memory assembly has 0 problems and 5,511 labels;
- every new key resolves (thm:tl5-hf = Theorem 57.147, thm:tl5-hf4 = 57.157, thm:tl5-hfaleph4 = 57.339,
  thm:tl5-hfaleph = 57.340, rem:tl5-beyond = Remark 57.106);
- lint finds no style hit (its only reports are cross-file labels, which is expected when files are linted alone);
- no line exceeds 121 columns, the limit the existing sources already use.

## 5. Not reached or not re-derived

- Five claims were checked at the level of the statement, not re-derived: prop:reduction's target metric,
  prop:layer-regions (iii), rem:edge-criterion, N′ = 13 and the proof of thm:layer.
- The literature statements in the introduction's comparison (HL, T and LR, with their numbered equations and theorems)
  were not checked against the cited works.
- Outside the four chapters, whether a reference is "the thing meant" was checked by script only (existence, kind, item
  letter), not read sentence by sentence.
