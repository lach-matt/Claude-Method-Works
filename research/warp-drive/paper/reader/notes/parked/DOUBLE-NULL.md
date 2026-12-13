# Parked: the double-null form of the continued spacetime

**What this is.** The parking document for one piece of work that the reader's edition of "Five-Dimensional Vaidya Black
Holes as High-Frequency Limits of Vacuum Spacetimes" does not do: putting the vacuum metric it continues beyond the
strip into the paper's own double-null gauge. It says what that would add, what it would cost, what it would need from
storage and how to resume it. Written by S-DN, a scoping analyst, on 2026-12-13 (finished 04:39 UTC), for this path:
`research/warp-drive/paper/reader/notes/parked/DOUBLE-NULL.md`.

> **Fixed copy by R-S-DN** (review `S/reader/reviews/R-S-DN.md`, S the session's scratchpad; to be filed as
> `notes/reviews/R-S-DN.md`). S-DN's document as committed at 2268b2ab (`notes/reports/S-DN-DOUBLE-NULL.md`, md5
> 49d366f9) with these changes only: the corollary names the collar and ε_* among its hypotheses (m3) and its proof
> sketch gains two sentences (n9); D6's status, §2.3 and the Risks answer the collar question (m2); §2.4 says which
> constants are upper bounds (m1), what the grid check changed (n3) and both uses of ε_* (n8); §2.5's proof remark (n2),
> its budget for (1, D*) (n5) and its estimate for the unmeasured sharpenings (m8, also in the summary and T0); E1, E3,
> E6 and step 5 run the double-null module on a copy of the store (m7) and name the code in force (m5); §4 is brought
> up to the repository at 6eaba9e9, where `pipeline/` now holds A6, A7, A8 and part of A10, with A3 and A4 at
> `notes/parked/dn/` and the recipe to rerun them (m4, m5, m6, n4, n12); the region's exact loss (n1), E3's F4 caveat
> (n13), line references (n6, n10), the search of Appendix C (n7) and the name of the decision (n11); and, at the
> coordinator's request, the citations of `proofs/P-CONT.md` brought to its reader's fixed copy (md5 c59b09d2, commit
> 4685ca64), which keeps `thm:tl5-beyond` word for word and adds per-case merging (its §6) and the rate markers. Line
> numbers "87:N" and "C:N" are unchanged in meaning (the two files have not changed).

**Status: parked by the author on 2026-12-13, not dropped.** The author is not sure whether their warp work will need
the double-null form, so the work is kept identifiable and resumable from the repository, by the warp session or by the
paper's own session.

**Where the decision is.** `notes/DECISIONS.md`, the entry headed "2026-12-13: E's enclosures here, no D* references or
pilots, the statement on the background, double-null parked" (line 100 of that file at md5 0a9eb373), its fourth item
(C10 (c)). The obligation comes from SCOPE-W's item C10 (c) in `notes/reports/SCOPE-W.md` (the reader's fixed copy, md5
e9aa2a37; lines 587–600, and inventory item 11 at line 126), reviewed in `notes/reviews/R-SCOPE-W.md` (md5 547fcd4c).

**How to read the citations.** "87:N" is line N of `chapters/87-ten-l5.md` at md5 102eaeba528380ac7603eeddbef2c08b, and
"C:N" is line N of `proofs/P-APPC2.md` at md5 a0e957744ba5f030344d021d992104e3, both as they stood on 2026-12-13. If
either file has changed, find the line by its label. Reports are cited by their paths under `notes/`. Each figure is
labelled PROVED (follows from text already in the paper), computed (a number from a run, with its run named), FLOAT (a
floating-point measurement, not an enclosure), or estimated (a judgement, not a measurement).

**The finding in one paragraph.** The double-null form would turn the existence statement in the wave gauge into a
solution of the paper's own characteristic problem, in its gauge, on an explicit region, which is what `thm:ten-l5` (b)
leaves unestimated. Half of the hypotheses of `thm:tl5-dn` are already met by the continuation statement. The other half
are new and reduce to one inequality chain in the C²-distance ε between the solution and the approximant ĝ on a
three-dimensional slice. As the theorem and its conversion `lem:tl5-hf-conversions` (b) stand, that chain needs a
closeness 𝔰_*^ℵ of about 10⁻¹⁷ for (1, D_A) and below 10⁻¹⁰⁰ for the two D* cases (FLOAT, §2.4), while the continuation
theorem gives 𝔰_*^ℵ ≤ (31/40) 𝔰₁, about 9 × 10⁻⁵ for (1, D_A) and 4 × 10⁻⁵ for (2, D*) (C:1288, `notes/reports/WPH.md`
lines 741 and 429). The shortfall is about 13 decades for (1, D_A) and more than 100 for D*, and no computation in the
present pipeline closes it. Resuming therefore starts with text, not with a run: a sharpened `sec:tl5-dn`, or another
route to the double-null chart (§3.1). Two sharpenings measured here (a time-dependent rate and a weight on the slopes)
leave about 7, 11 and 15 decades for (1, D_A), (2, D*) and (1, D*) (the last against (2, D*)'s budget, as (1, D*)'s is
not quoted); two more (a frame form of ε, and a time-dependent weight on the angular slope) are not measured, and by a
rough estimate (not a bound, §2.5) might close the rest for (1, D_A) and leave a few decades for D*. That is undecided
until it is measured (step T0, about one CPU-hour). Once the text is right, the
enclosures cost a few CPU-hours per case on the jets pass's store (§3.2).

---

## 1. The statement the double-null form would add

### 1.1 What `thm:tl5-dn` gives

`thm:tl5-dn` (87:3427–3532, "Double-null coordinates for a metric close to the background") takes a smooth G-invariant
vacuum metric g on the box

    B := [−10, u_m] × [1/2, v_m] × S³,   u_m := u* − κ′(v* − 1/2),   v_m := v* − κ(u* + 10)   (87:3428–3429),

tilted relative to a background ĝ and inducing the data on N ∩ B, and, when its hypotheses hold, gives:

- **Coordinates.** Functions ũ, ṽ and a map ỹ to S³ on a closed set D″ ⊂ B. ũ is constant on the outgoing null
  hypersurfaces of g through the leaves of N₀ and equals u on N₀; ṽ is constant on the ingoing null hypersurfaces of g
  through the leaves of N₁ and equals v on N₁; ỹ is constant along the outgoing generators. These hypersurfaces have no
  caustics and do not cross on D″ (87:3448–3451, conclusion (a)).
- **The region.** Ψ := (ũ, ṽ, ỹ) is a G-equivariant diffeomorphism of D″ onto

      D′ := [−10, u* − η] × [1/2, v* − η] × S³,
      η := max(κ′(v* − 1/2) + η₀^out, κ(u* + 10) + 3η₀^in)   (87:3443, eq:tl5-dn-region),

  equal to the identity on N ∩ D″, and on the slice |ũ − u| ≤ η₀^out and |ṽ − v| ≤ η₀^in (87:3453–3454, conclusion
  (b)). The loss η is the tilt plus an explicit multiple of ε.
- **The gauge.** g̃ := (Ψ⁻¹)*g is a smooth G-invariant vacuum metric of the class in the gauge of `sec:cone-constraint`
  (double-null, the paper's own gauge), with g̃ = g_N on N ∩ D′ (87:3456–3458, conclusion (c)).
- **The regularity.** R, P, Q, W and β of g̃ are smooth functions of (u, v, x) up to the axes (87:3457). For the data of
  `def:tl5-problem` at a stage with smooth data, g̃ is a solution in the sense of `thm:tl5-cip` with u* − η and v* − η
  in place of u* and s (87:3458–3460).

It gives no bound of g̃'s fields against ĝ's, and it does not use uniqueness or existence in the double-null gauge: it
is applied to a metric already known to exist (`rem:tl5-dn-use`, 87:3534–3540).

The paper already states the conditional form of this for each level-four theorem: "If moreover the hypotheses of
`thm:tl5-dn` hold for this ε, then the metric g̃ that theorem gives on D′ is a smooth G-invariant vacuum metric of the
class in the gauge of `sec:cone-constraint`, equal to g_N at every point of N ∩ D′" (`thm:tl5-hf4`, 87:5157–5160), and
`thm:tl5-hfaleph4` carries it over with 𝔰_*^ℵ in place of 𝔰_* (87:12000–12007, the clause at 12006–12007). The other
uses of `thm:tl5-dn` are pointers to it: 87:2010–2011 (the section's opening), 87:2549 (`rem:tl5-wg-continuation`),
87:3575–3577 (after `lem:tl5-continuation`), 87:4747–4751 and 4761–4762 (`thm:tl5-hf` and its proof), 87:4769–4770 (the
paragraph after it), 87:4784 (`rem:tl5-hf-level`: the double-null step needs |D̂²h| at every point).

### 1.2 Where it would sit, and the wording

It would be a corollary placed directly after the continuation statement, `thm:tl5-beyond` ("Existence beyond the strip,
on the first stage"), whose draft by P-CONT is on this branch as `proofs/P-CONT.md`, now in its reader's fixed copy
(md5 c59b09d2, commit 4685ca64, review `notes/reviews/R-P-CONT.md`; S-DN read the draft at md5 606cabd5, and the fixed
copy keeps the statement of `thm:tl5-beyond` word for word). It is to be merged when its markers close, possibly one
case at a time (its §6). If the merged label, cases or parts differ, the corollary follows them: it is stated only for
the cases of `thm:tl5-beyond` that are merged, each with its own double-null marker. Proposed wording, with the markers
in the style of Appendix C:

> **Corollary {#cor:tl5-beyond-dn}** (The double-null form on the three regions.) Let (σ, D) be one of the cases of
> [[thm:tl5-beyond]], g the solution of its (b), and u_m, v_m, B as in [[thm:tl5-dn]] with κ = κ′ = 1/100 and v* = 7/2.
> Put ε̄ := ε_𝔰 𝔰_*^ℵ, with ε_𝔰 of [[eq:tl5-hf-eps]] on B ∩ M_σ for the approximant ĝ of the case and 𝔰_*^ℵ of
> [[thm:tl5-hfaleph4]]. Let ρ ∈ (0, 1] be such that 𝒪̂ ⊃ [−10 − ρ, u_m + ρ] × [1/2 − ρ, v_m + ρ] × S³ and ε_* be as
> in [[def:tl5-dn-constants]], both as given for the case in Appendix C, and suppose that the constants of
> [[def:tl5-dn-constants]] of the two families of [[thm:tl5-dn]], formed for ĝ with this ρ and ε_*, satisfy the
> hypotheses of [[lem:tl5-dn-family]] for both families, η₂^in η₀^out < 1/2 and η < min(u* + 10, 3), with ε̄ in place of
ε [[pending:computational-appc-dn-1a]] > [[pending:computational-appc-dn-2d]] [[pending:computational-appc-dn-1d]].
Then, with η formed with ε̄: > > (a) the conclusions (a)–(c) of [[thm:tl5-dn]] hold for g, with D′ = [−10, u* − η] ×
[1/2, 7/2 − η] × S³; in > particular g̃ := (Ψ⁻¹)*g is a solution of the first stage at the seed σ on D′ in the sense of
[[thm:tl5-cip]], with > u* − η and 7/2 − η in place of u* and s; > > (b) the metric equal to the seed on [−10, u* − η] ×
[0, 1/2] × S³ and to g̃ on D′ is a solution of > [[def:tl5-problem]] on [−10, u* − η] × [0, 7/2 − η] × S³, of class C³
and smooth on each of the two pieces, and it > is the only solution there whose restrictions to {v ≤ 1/2} and {v ≥ 1/2}
are smooth ([[cor:tl5-cip-staged]] (c)).

The proof is short once the markers close: `thm:tl5-beyond` (b) gives g with the hypotheses on the metric (§2.2, items
D1–D5 and D7); g is the solution `thm:tl5-hfaleph4` gives (P-CONT's Step 4, and the uniqueness in (b)), so ε ≤ ε̄ and
|g − ĝ|_k̂ < κ_m/2 hold for it (87:5157 through 87:12000–12007); the quantities η₀, η₁ and η₂ of eq:tl5-dn-eta
(87:3336–3338) are nondecreasing in ε for fixed constants, so the hypotheses at ε̄ give them at ε (this sentence must be
written: the text does not say it, §2.3); `thm:tl5-dn` at the true ε then gives (a)–(c) on D′(ε) ⊇ D′(ε̄), which
restrict to D′(ε̄) with D″ replaced by D″ ∩ Ψ⁻¹(D′(ε̄)); and (b) is `cor:tl5-cip-staged` (c) (87:1934–1942) with u* − η
in place of u*, s = 7/2 − η, and u* − η < u₀. Estimated length: one page for the statement and proof.

With u* = −2 and −11/10 the floors of η are κ(u* + 10) = 0.08 and 0.089 and κ′(v* − 1/2) = 0.03 (C:1275–1277), so the
region would be about [−10, −2.08] × [0, 3.42] for D_A and [−10, −1.189] × [0, 3.411] for D*, less a further
max(3η₀^in, η₀^out − 0.05) for D_A and max(3η₀^in, η₀^out − 0.059) for D* in both directions, which is 3η₀^in unless
η₀^out exceeds 3η₀^in by more than 0.05 (PROVED from 87:3443 once η₀ is bounded).

### 1.3 What it adds that the wave-gauge statement does not

In plain terms, for a reader of the warp work:

- **The wave-gauge statement** (the continuation statement, `thm:tl5-beyond` in P-CONT's draft) gives a vacuum metric g
  on the tilted domain D^κ, written in coordinates in which the surfaces {v = constant} are spacelike rather than null,
  close to ĝ in the sense 𝔰 ≤ 𝔰_*^ℵ, and inducing the prescribed data on the two cones. It says nothing about where g's
  own null cones through the leaves of the data are, beyond the tilt; it is not a solution of the paper's
  characteristic problem `def:tl5-problem`, whose solutions are in the double-null gauge (87:572–578), so the paper's
  results stated for solutions do not apply to it directly.
- **The double-null corollary** would give the solution of the paper's own problem, in the paper's gauge, unique, on
  an explicit region: u from −10 to u* − η and v from 0 to 7/2 − η, about 2.9 in v beyond the seed. `thm:ten-l5` (b)
  asserts such a solution only on a strip whose width "is not estimated" (87:602–604, 87:3630–3631). Its null
  coordinates are those of the data: ũ labels the outgoing cones from N₀, ṽ the ingoing cones from N₁, and on the slice
  they differ from the coordinates of the wave gauge by at most η₀^out and η₀^in. Every result the paper states for "a
  solution on a set D" then applies on that region; for instance the bound e^(−2W) ∂_vR ≤ 1 − u⁻² of
  `prop:tl5-leaves` (87:636–642). (The trapped-leaf clause of `prop:tl5-leaves` and `thm:ten-l5` (c) concerns leaves
  with −1 < u < 0, which these regions, u ≤ u* − η < −1.189, do not reach; so on these regions it adds nothing.)
- **The four things the continuation statement disclaims.** P-CONT's new `rem:tl5-beyond` (`proofs/P-CONT.md` §2.6, new
  text at lines 332–366, and its §5 item 6, line 736) says that the wave-gauge metric is not claimed to be a solution of
  `def:tl5-problem`, nor to agree after a change of coordinates with the strip solution of `thm:ten-l5` (b), nor to join
  the seed across v = 1/2 in a common chart, and that the metrics from (1, D_A) and (1, D*) at the first seed are not
  claimed to be isometric. On the corollary's regions the first and third would be its part (b); the second and fourth
  would follow from the uniqueness in `cor:tl5-cip-staged` (c) (87:1939–1942), applied to restrictions to the common
  part of two regions (a short argument still to be written; estimated half a page).
- **What it does not add.** No estimate of the fields of g̃ against ĝ's (87:3534–3540 says only that the loss of
  region is controlled); nothing about the second stage (v > 7/2); nothing for u > u* − η.

So the double-null form matters if the warp work needs the spacetime as a characteristic solution in null coordinates
attached to the data (to follow the ingoing cones, read Vaidya-like quantities along them, or apply results phrased in
the double-null gauge). If it needs only existence of a vacuum development close to ĝ, the wave-gauge statement
suffices.

---

## 2. The obligations, per case

### 2.1 The cases

The cases are (1, D_A), (2, D*) and (1, D*) (`notes/DECISIONS.md`; C:15–18), with D_A = [−10, −2] × [1/2, 7/2] and
D* = [−10, −11/10] × [1/2, 7/2] in (u, v), v* = 7/2 and κ = κ′ = 1/100 (C:1275–1277). Each case has its own approximant
ĝ (C:102, `def:appc-approximant`) and its own solution g. The numbers that enter `thm:tl5-dn` (PROVED from 87:3428 and
the definitions):

| case | u* | u_m | v_m | T^out = v_m − 1/2 | T^in = u_m + 10 | floor of η |
|---|---|---|---|---|---|---|
| (1, D_A) | −2 | −2.03 | 3.42 | 2.92 | 7.97 | 0.08 |
| (2, D*), (1, D*) | −1.1 | −1.13 | 3.411 | 2.911 | 8.87 | 0.089 |

The box B lies in D^κ by `lem:tl5-wg-domains` (d) (87:2137). The restriction of a D* solution to D^κ(D_A), which
P-CONT's draft states as its (c), would give a fourth possible corollary (seed 2 on D_A, with the (2, D*) approximant on
the D_A box); it needs nothing new beyond the D* case's enclosures restricted to the smaller box.

### 2.2 Each hypothesis, and what meets it

"Met" means met by the continuation statement once its own markers close (its proof is P-CONT's; the markers are
Appendix C's certificates, parameters and targets, the rate markers `computational-appc-rates-*` that P-CONT's site 2.14
adds to Appendix C, the data checks and (X), (T), as P-CONT's §4 lists them per case). "New" means nothing in the
present pipeline establishes it.

| # | hypothesis of `thm:tl5-dn`, with its line | status, all three cases | what must be bounded, and against what | by-product or own computation |
|---|---|---|---|---|
| D1 | ĝ a background (`def:tl5-wg-background`, 87:2023), κ, κ′ as in `def:tl5-wg-domains` (87:2110), B ⊂ D^κ (87:3427–3429) | met (P-CONT's Step 1; tilts 1/100, C:1275–1277; B ⊂ D^κ by 87:2137 (d)) | — | — |
| D2 | g_N data in the gauge on N satisfying the constraints (87:3429–3430) | met (`cor:tl5-cip-staged` (a), 87:1922, with u* < u₀) | — | — |
| D3 | g smooth, G-invariant, vacuum on B, tilted on B (87:2116), with (a)–(c) of `def:tl5-cip-development` (87:1700) on N ∩ B, ι the inclusion (87:3430–3431) | met (`thm:tl5-hfaleph4` with (F4_W) of `thm:tl5-wg`, restricted to B ⊂ D^κ; tilt from \|g − ĝ\|_k̂ < κ_m/2) | — | — |
| D4 | the reference metric: ĝ_σ smooth Lorentzian near B_ρ, ê null, orthogonal to ∂_z, ĝ(ê, ∂_r) < 0 (87:3285–3289) | met once D6 holds (the proof, 87:3464–3466, by `lem:tl5-dn-geodesic` (c)) | — | — |
| D5 | the metric: g_σ satisfies (i)–(iii) (87:3291–3294) for both families | met (the proof, 87:3466–3467) | — | — |
| D6 | one ρ ∈ (0, 1] with 𝒪̂ ⊃ [−10 − ρ, u_m + ρ] × [1/2 − ρ, v_m + ρ] × S³ (87:3433–3434) | existence **met** (compactness, from P-CONT's Step 1); a **value new** | R > 0 (and the fields defined) on the collar u ∈ [−10 − ρ, −10) and v ∈ [1/2 − ρ, 1/2); u_m + ρ < −1 is automatic for ρ < 0.1 | own computation, seconds. The certificates' first ξ-box starts 2 × 10⁻⁴ before u = −10, and no box starts below v = 1/2 (C:67); so for ρ up to about 2 × 10⁻⁴ the u-collar at v ≥ 1/2 may already lie in certified boxes (to be checked). The fields are defined on {ξ < 0} (C:117–120), and below v = 1/2 the correction is (v − 1/2)⁴ times a polynomial (C:110–113), so R ≥ R_s − ρ⁴ · (a bound of Σ χ_i ψ_j G^R_ij there). ρ need only exceed η₀ (D10). The weights are defined there: Φ is defined on ℝ (`def:appc-pou`, C:71–79), and with c′₁ = 2 and d′ = 3/80 (C:47), ψ₁ = 1 and ψ₂ = 0 for v < 2 − 3/80, and χ₁ = 1 for ξ < c₁ − d; so in the corner below v = 1/2 and left of u = −10, R = R_s + (v − 1/2)⁴ G^R_11, a polynomial certified only on its own box. P-CONT's Step 1 (`proofs/P-CONT.md` lines 115–135) proves that 𝒪 = {u < −1 : R > 0 for every x} is open and contains D̄ ∪ N⁺; as [−10, u_m] × [1/2, v_m] is a compact subset of it, a ρ ∈ (0, 1] with the collar in 𝒪̂ = 𝒪 × S³ exists. What is new is a value, which must exceed η₀ and fixes the tube of `def:tl5-dn-constants` |
| D7 | the families as listed, with β̂ := dϑ(b̂), β := dϑ(b), b̂ and b tangent to M_σ (87:3436–3439) | met (the shift of the class is (1 − x²)s ∂_x, C:115) | — | — |
| D8 | ε_* ∈ (0, 1]: for every k-jet within ε_* of ĝ's, k ≤ 2, over B_ρ, (g_μν) Lorentzian, g_zz ≥ min ĝ_zz/2, \|B̃\| ≥ min \|ĝ(ê, ∂_r)\|/2 (87:3322–3325) | **new** (the text says only that ε_* exists by compactness) | a value of ε_* from min Ω̂² and min γ̂ over B_ρ; any ε_* ≥ ε̄ will do, and a small one keeps the maxima over 𝒥_k close to ĝ's values | own computation, part of E3 below |
| D9 | the constants of `def:tl5-dn-constants` (87:3326–3341): L, L₂, Λ₀, Λ₀′, Λ₁, Λ₂, M₁, Ĵ, Ĵ⁻, b_min, b_∞, for both families | **new** | suprema over the tube 𝒯 and over 𝒥_k of explicit functions of ĝ's 3-jet on the slice; for the outgoing family Ĵ = Ĵ⁻ = b_min = 1 and b_∞ = 0 exactly (β̂ = 0) | own computation (E3, E4). The jets pass's store holds the cell cover and the letters per cell, not the jets (`--keep-jets` is off; `notes/reports/WP-D.md` §3.4–3.5); `addq` recomputes the jets at 0.04–0.19 CPU-s per cell. So the cover is a by-product and the jets are cheap; the constants are not |
| D10 | for both families (`lem:tl5-dn-family`, 87:3358–3359): ε ≤ ε_*, η₀ < ρ, η₀ < r₁ − r₀, Ĵ⁻ η₁ ≤ 1/2, η₁ (1 + 2(Ĵ + 1)/b_min) ≤ 1/2 | **new; not meetable as the text stands** (§2.4) | η₀, η₁ of eq:tl5-dn-eta (87:3336–3338) with ε̄ = ε_𝔰 𝔰_*^ℵ in place of ε. Binding: η₁^in (1 + 2(Ĵ^in + 1)/b_min^in) ≤ 1/2 | exact arithmetic on E3–E6 |
| D11 | η₂^in η₀^out < 1/2 (87:3440–3441) | new; follows wherever D10 holds (the η's are then ≪ 1) | — | exact arithmetic |
| D12 | η < min(u* + 10, v* − 1/2) (87:3445) | new; follows: the floors 0.08 and 0.089 against 3 | — | exact arithmetic |
| D13 | the bound of ε itself: ε ≤ ε_𝔰 𝔰_*^ℵ (87:5157–5158 through 87:12000–12007; eq:tl5-hf-eps, 87:4578–4586) | half met: the inequality is PROVED; its two numbers are not computed | ε_𝔰 := sup over B ∩ M_σ of max(ν², ν³ + 2νΓ̂_s, ν⁴ + 5ν²Γ̂_s + 2νΓ̂′_s + 2Γ̂_s²), norms of k (`def:tl5-hf-frame`, 87:3680); and 𝔰_*^ℵ | ε_𝔰: own computation (E5). 𝔰_*^ℵ: **by-product** of H's run on the final store (𝔰_*^ℵ[Y_ℵ], `notes/reports/WPH.md` lines 38, 101–113), already planned on the main line |

What is already met (D1–D5, D7) is exactly what the continuation statement proves about g, ĝ and g_N. Everything new
(D6, D8–D13) is a statement about the size of ĝ's geometry on the slice and about one number of the main line,
𝔰_*^ℵ.

### 2.3 What the text leaves unstated

- 87:4769–4770: "The hypotheses (X) and (T) of `thm:tl5-wg-data` that give G^♯, and those of `thm:tl5-dn`, are
  conditions on the background of the same kind." No route to verify them is given, and none of their sizes is
  discussed. `notes/reports/P-HF.md` line 45 records the same: they "need a separate verification once ĝ is fixed".
- 87:12092–12093: the hypotheses of `thm:tl5-hfaleph4` (and with them the double-null clause) "are established in this
  paper for no background at 10 l5". P-CONT's draft rewrites that sentence (`proofs/P-CONT.md` §2.8): with the
  continuation statement they hold for the three backgrounds. The double-null clause still needs D6 and D8–D13.
- 87:5157–5158 (and 87:4749–4751): "If moreover the hypotheses of `thm:tl5-dn` hold for this ε". The hypotheses are
  stated for the true ε, which is not computable; checking them through the bound ε̄ needs that η₀, η₁, η₂ are
  nondecreasing in ε for fixed constants. That is true by the form of eq:tl5-dn-eta (87:3336–3338), but it is not said.
- 87:3322–3325: ε_* "exists by compactness". No value; one is needed for D10's ε ≤ ε_* and for the maxima over 𝒥_k in
  Λ₀, Λ₀′, Λ₁, Λ₂.
- 87:3433–3434: the collar of width ρ outside B. Its existence follows from P-CONT's Step 1 by compactness (D6), but no
  value is given anywhere, and Appendix C's boxes start at the region's edge (C:67).
- 87:3534–3540 (`rem:tl5-dn-use`): ε "is bounded through the a priori estimate", with no word on the size this needs.
- 87:4578–4586: ε_𝔰 is defined and never evaluated.
- `proofs/P-APPC2.md` does not mention `thm:tl5-dn`, ε_𝔰 or the collar: "tl5-dn" does not occur, and "double-null" occurs
  only at C:125 and C:137, for ĝ's own double-null form (ρ occurs, in other senses).

### 2.4 The measurement: how small ε must be

A small measurement was made to decide whether D10 can be met at all. Script and results: §4, item A3. Method (FLOAT):
the constants of D9 and the number ε_𝔰 of D13 were evaluated on a grid of 24 × 17 × 13 points of B ∩ M_σ in (u, v, ϑ),
from exact jets of order 3 of the slice metric of ĝ, for two stand-ins of ĝ: G0's double-precision global Chebyshev
interpolant of each seed's reference solution (`appC_R528_264_40_48.npz` for seed 1, `appC2_R528_264_40_48.npz` for
seed 2), and the exact seed of `lem:tl5-seed`. L was taken over the corners of a tube of radius ρ = 10⁻³; the other
constants on the tube's axis and at ĝ's own jets (ε_* → 0 in the maxima over 𝒥_k, while the inequality ε ≤ ε_* was not
imposed, ε_* being taken as 1; both favour closing); the reference generators of the ingoing family were integrated by
the trapezoid rule on the grid. Then the largest ε for which D10–D12 all hold was found by bisection, and 𝔰_req :=
ε_max/ε_𝔰 is the closeness the text's route ε ≤ ε_𝔰 𝔰_*^ℵ would need.

L, Λ₀, Λ₁, M₁, Ĵ, Ĵ⁻ and b_min are values at points inside the set over which the definition takes its maximum (or
minimum, for b_min), so the true constants are at least as unfavourable. L₂, Λ₀′ and Λ₂ are not: `dnconst.py` (lines 311,
313 and 315) takes sums of the absolute entries of the bilinear maps D_Y²F̂, D²𝔑 and ∂_(j²)𝔊, which bound their norms at
the point from above, by at most a factor of 4 for L₂ and 6 for Λ₀′ (the norm is at least the largest column sum). Only
L₂ matters (η₁ is linear in it; the Λ₀′ and Λ₂ terms carry ε without e^(LT)), so the figures below may be too strict by
up to about 0.6 decade. The η's are monotone in each constant. So, apart from that, from the difference between G0's
interpolant and the production ĝ and from the trapezoid rule along the generators, the true requirement can only be
stricter than the 𝔰_req below. (The grids are consistent at the best λ: a coarser grid, 12 × 9 × 7 with ρ = 0.05, gave
the same requirement for the seed on D_A to within a factor of 1.1 there, −11.18 against −11.15; at λ = 1 the two differ
by a factor of about 17, −16.85 against −15.61, through L on the larger tube.)

| case, stand-in | L^out | L^in | ∫L^in dt | b_min^in, Ĵ^in, Ĵ⁻^in | ε_𝔰 | log₁₀ 𝔰_req, the text as it stands | with ∫L(t) dt | with ∫L(t) dt and the weight λ (best λ) | log₁₀ (31/40)𝔰₁ |
|---|---|---|---|---|---|---|---|---|---|
| (1, D_A), G0 seed 1 | 1 | 1.17 | 7.99 | 0.90, 1.11, 1.13 | 2.72 × 10⁴ | −16.8 | −15.6 | −11.5 (0.21) | −4.05 |
| (1, D_A), exact seed | 1 | 1.04 | 7.97 | 1, 1, 1 | 2.72 × 10⁴ | −15.6 | −15.4 | −11.2 (0.19) | |
| (2, D*), G0 seed 2 | 1 | 12.9 | 10.6 | 0.91, 1.14, 1.13 | 2.72 × 10⁴ | −108.8 | −18.5 | −15.8 (0.41) | −4.41 |
| (1, D*), G0 seed 1 | 1.53 | 19.2 | 11.2 | 0.51, 2.06, 1.95 | 2.71 × 10⁴ | −158.7 | −20.7 | −19.2 (0.49) | not quoted here |
| D*, exact seed | 1 | 8.69 | 10.2 | 1, 1, 1 | 2.72 × 10⁴ | −76.0 | −17.9 | −13.8 (0.23) | |

All FLOAT, from the runs of item A3 (grid 24 × 17 × 13, ρ = 10⁻³; the last three columns from `solve.py` on the stored
constants). L is at λ = 1 on the tube; ∫L^in dt is over u ∈ [−10, u_m] at λ = 1. The other constants of (1, D_A) on G0's
stand-in: Λ₀ = 0.50 for both families, Λ₁ = 0.56 (out) and 0.75 (in), L₂ = 14.1 and 23.7, Λ₂ = 5.4 and 6.2, Λ₀′ = 1.09
and 1.01, M₁ = 20.5 and 14.0, b_∞^in = 0.057; in the D* cases L₂^in reaches 23 (seed 2) and 189 (seed 1), and seed 1's
shift reaches |β̂| = 0.95 near u = u_m. The last column uses 𝔰₁ = 1.16 × 10⁻⁴ for (1, D_A) and 5.0 × 10⁻⁵ for (2, D*)
(`notes/reports/WPH.md` lines 741 and 429).

Where the numbers come from: ε_𝔰 is ν⁴ + 5ν²Γ̂_s + … with ν = |∂_ϑ| = R e^(−(P+Q)) ≈ 11.7, the largest areal radius on
B (at u = −10, v = v_m); the coordinate C²-distance on the slice weighs the angular second derivatives by R⁴. The
binding inequality is η₁^in (1 + 2(Ĵ^in + 1)/b_min^in) ≤ 1/2, and η₁ ≈ T Ĵ L₂ (Λ₀ + Λ₁T) ε e^(2LT): the exponential
appears twice, once through η₀. For the ingoing family L ≥ 1, first because the rows (r, z) of D_Y F̂ are (0, 0, 1, 0)
and (0, 0, 0, 1), and second because its (q, q) entry Γ̂^u_uu − 2Γ̂^ϑ_uϑ = ∂_u ln Ω̂² − 2∂_uR/R exceeds 1 near u = u_m:
the coordinate angular velocity of a perturbed generator grows as the areal radius falls along the ingoing cone. So
e^(2L^in T^in) ≈ 10⁸ for D_A, and 10¹⁰⁰ to 10¹⁴⁸ for the D* cases, where L^in is 13 to 19: near u_m ≈ −1.13 the
lapse grows as Ω̂² ∝ 1/f(−u) toward the horizon at u = −1 (for the seed, ∂_u ln Ω̂² ≈ 5.2 and −2∂_uR/R ≈ 3.5 at
(u_m, v_m), checked by hand), and seed 1's shift adds to it.

**Conclusion (FLOAT, robust in the direction stated).** As `thm:tl5-dn` and `lem:tl5-hf-conversions` (b) stand, the
hypotheses can be verified only if 𝔰_*^ℵ is about 10⁻¹⁷ or less for (1, D_A), and below 10⁻¹⁰⁰ for the D* cases. The
continuation theorem gives 𝔰_*^ℵ ≤ (31/40) 𝔰₁ (`lem:appc-closing`, C:1288), with 𝔰₁ = 1.16 × 10⁻⁴ recorded for (1, D_A)
and 5.0 × 10⁻⁵ for (2, D*) (`notes/reports/WPH.md` line 741 and line 429), and the closing binds near 𝔰_*
(`notes/reports/COMB27.md`), so the computed 𝔰_*^ℵ will sit near its budget. Certificates below their targets lower it
only in proportion to the margin (in (1, D_A) B₃ = 1.13 × 10⁻²³ against ϱ_t = 3.4 × 10⁻²¹, `STATUS.md`), a few decades
at most. **The gap is about 13 decades for (1, D_A) and more than 100 for D*, and no computation closes it.**

### 2.5 What would change that

Measured on the same stand-ins, for text that is not written (FLOAT, indicative):

- **A time-dependent rate.** `lem:tl5-dn-gronwall` (87:3346–3357) holds with ∫ L(t) dt in place of L(b − a), L(t) the
  maximum over the tube at time t; its proof changes in two lines (ψ := ∫ Lφ and the factor e^(−∫L) in place of
  ψ := ∫ φ and e^(−L(t−a))). Alone this gains about one decade for (1, D_A), because
  the unit rows keep L(t) ≥ 1; for D* it removes most of the loss (from between 10⁻⁷⁶ and 10⁻¹⁵⁹ to between 10⁻¹⁸ and
  10⁻²¹), because there the rate is large only near u_m.
- **A weight on the slopes.** The same lemma holds in the norm max(|r|, |z|, |p|/λ, |q|/λ), whose fibres are convex.
  With both changes, at the best λ, 𝔰_req ≈ 10⁻¹¹·⁵ for (1, D_A), 10⁻¹⁵·⁸ for (2, D*) and 10⁻¹⁹·² for (1, D*):
  still about 7, 11 and 15 decades short (the last against (2, D*)'s budget). The ingoing ∫L is then 3.3, 6.7 and 8.3.
  That is the growth of the coordinate angular velocity of a perturbed ingoing generator, δq ∝ Ω̂²/R² (from the
  conserved angular momentum R² dϑ/dλ and dλ ∝ Ω̂² du): for the seed it predicts ∫L ≈ 2.6 on D_A and 4.8 on D* along the
  generator at v = v_m, and 3.11 and 4.92 at the worst generator (v = 1/2 and v ≈ 2.03), against 3.1 and 5.4 measured.
- **A frame form.** Measuring the angular components in lengths (z and q weighted by R e^(−(P+Q))) and replacing the
  coordinate C²-distance ε by the frame quantity sup max(|h|, |D̂h|, |D̂²h|) itself, with Λ₀, Λ₁, Λ₂ re-formed in that
  norm, removes ε_𝔰 ≈ 2.7 × 10⁴ from the chain and lowers the R²-sized entries of L₂ and Λ₁. The length weight changes L
  as well: with q̃ = ℓq, ℓ = R e^(−(P+Q)), the (q, q) entry gains (ln ℓ)′, so ∂_u ln Ω̂² − 2∂_uR/R becomes about ∂_u ln
  Ω̂² − ∂_uR/R along the ingoing generators. **Not measured.** Its gain is about 4.4 decades from ε_𝔰, plus what it
  saves in Λ₁T, L₂T and ∫L^in (estimated).
- **A time-dependent weight on the angular slope.** In the norm max(|r|, |z|, |p|/λ, |q|/w(t)) with w proportional to
  Ω̂²/R² along the reference generator, the (q, q) entry loses (ln w)′, which is the part of ∫L^in that δq ∝ Ω̂²/R²
  explains; but the z row then carries w(t) and the entries coupling z and r into q carry 1/w(t), so the gain is less
  than the whole. **Not measured.** If it removed all of ∫L^in but a residual of about 0.7 (G0's 3.27 on D_A against the
  seed's 2.6 at v = v_m), it would gain about 2.3, 5.2 and 6.6 decades for (1, D_A), (2, D*) and (1, D*) (each unit of ∫L
  counts twice, through η₀ and η₁). With the full 4.4 decades of the frame form as well, about 0.7, 1.7 and 3.8 decades
  would remain, less what the frame form saves in Λ₁T and L₂T, perhaps half a decade. That is a rough estimate, not a
  bound, and it may err either way: the gains of the length weight and of w overlap, and the coupling entries limit w;
  but the residual may be smaller than 0.7, since ∫L(t) dt takes the maximum over the generators and the seed's
  prediction at the worst generator is 3.11 on D_A, equal to the exact seed's measured 3.1, and 4.92 on D* against 5.4
  (R-S-DN, from the closed form of `lem:tl5-seed`). Whether the gap closes is **undecided**; T0 (§3.1) decides it,
  measuring the changes together.
- **Another route.** Show that g's null cones from the data have no caustics by transport (Raychaudhuri) estimates for
  their null second fundamental forms, with g's curvature controlled by D̂²h through 𝔰, instead of by a coordinate
  Grönwall argument. Such a route would compare ε with O(1) quantities of the background. Not costed beyond an estimate:
  10–20 pages of text (estimated).
- **Lowering 𝔰_*^ℵ.** Tighter targets lower 𝔰_*^ℵ roughly in proportion: a few decades at most, against the 7 to 15
  that remain after the measured sharpenings. It could close what the two unmeasured ones leave, if they leave little.

---

## 3. Method and cost

### 3.1 First, the text (it decides whether anything else is worth doing)

| step | what | route | inputs | cost | label |
|---|---|---|---|---|---|
| T0 | measure the frame form and the time-dependent weight of §2.5 before writing them | extend the script of item A3 (run as A3 says) with length weights ℓ = R e^(−(P+Q)) on (z, q), the weight w(t) on q, per generator, and the frame ε, applied together, with L, L₂, Λ₀, Λ₁ and Λ₂ re-formed in that norm, on G0's stand-ins for all three cases, and on the production ĝ for (1, D_A) if `case.txt` is at hand (A5, A7) | items A3, A4 | about 1 CPU-hour and one analyst | estimated |
| T1 | a sharpened `sec:tl5-dn`: time-dependent rate, weighted norm, frame form | rewrite `def:tl5-dn-constants` (87:3321–3345), `lem:tl5-dn-gronwall` (87:3346–3357), the proofs of (b)–(d) of `lem:tl5-dn-family` (87:3358–3424) where they use the norm, the definition of η in `thm:tl5-dn` (87:3439–3445), `rem:tl5-dn-use` (87:3534–3540), and the conversion `lem:tl5-hf-conversions` (b) (87:4578–4590) or a new frame conversion | the chapter | 4–8 pages changed, one writer, two readings | estimated |
| T2 | if T0 shows that T1 cannot close: the geometric route of §2.5 | a new section replacing the coordinate argument | the chapter, `sec:cone-constraint` | 10–20 pages, one writer, two readings | estimated |

Earlier scoping had costed a double-null lemma at 8–10 pages assuming C^(1,1) control (`notes/reports/S-H123.md`
line 379, item L9). Nobody has evaluated the magnitudes before this document (`notes/reports/P-HF.md`,
`notes/reports/P-H29.md`).

### 3.2 Then the enclosures, per case

Each quantity is enclosed once the text of T1 or T2 fixes what it is. As the text stands now:

| # | quantity | route | reuses | CPU-hours per case | label |
|---|---|---|---|---|---|
| E1 | a value of ρ, with R > 0 on the collar (D6; existence is already proved) | exact rational arithmetic on the element files' coefficients: below v = 1/2, R_s minus ρ⁴ times a bound of G^R_11 (the only element there) just outside its box; for u < −10, first check whether the certified first ξ-boxes, which extend 2 × 10⁻⁴ beyond u = −10 (C:67), already cover the collar | the element files, `prodbg.py` (items A5, A7) | < 0.01 | estimated |
| E2 | ε_* (D8) | closed form from enclosures of min Ω̂² and min γ̂ over B_ρ | E3's per-cell output | < 0.01 | estimated |
| E3 | L(t) (or L), L₂, Λ₀, Λ₀′, Λ₁, Λ₂, M₁ (D9) | one module run by `wpd.py addq` on a copy of the jets pass's store (`notes/reports/WP-D.md` §3.5), never on the main line's store: `addq` writes a sidecar per chunk and registers the name in `config.json`, which changes the store digest that H's output is bound to (`notes/reports/WP-PROV.md` §8.4). Per cell, Ball enclosures of the slice metric's jets to order 3 in (u, v, ϑ) from the cell's field jets (with x = cos 2ϑ), the Christoffel symbols and their derivatives to order 2, the entries of D_Y𝔉 and D_Y²𝔉 over the tube, and their derivatives in the jet over the balls 𝒥_k; then an aggregator taking maxima per t-column (for L(t)) and over all leaves | the jets pass code in force (`wpd.py` 15288c29 with its `gf/`, or 042da6c7 once installed after DONE.json; item A8) and a copy of its store (item A9), the engines `bjet`, `ball`, `cells`, `prodbg.py` with WP-GF's fix (item A7); this scoping's float code as the reference (item A3) | jets 0.04–0.19 CPU-s per cell (WP-D §3.5), the module about 0.5–2 CPU-s per cell; 9,100–13,000 cells for (1, D_A) (WP-D §5.4, where F4 makes every row ±2×) gives 1.5–8 CPU-h; the D* stores are larger (deeper u* column, WP-D §5.4 F4): 3–20 CPU-h each | estimated |
| E4 | Ĵ, Ĵ⁻, b_min, b_∞ of the ingoing family (D9) | monotone bounds along t-columns from E3's per-cell enclosures of β̂, ∂_ϑβ̂, ∂_vβ̂: b_min ≥ exp(−∫ max \|∂_ϑβ̂\| du), \|∂_c ẑ\| ≤ ∫ max \|∂_vβ̂\| e^(∫ max \|∂_ϑβ̂\|) du, and so on. The outgoing family's are exact | E3 | < 0.01 | estimated |
| E5 | ε_𝔰 (D13), or its frame replacement under T1 | per cell, ν, Γ̂_s, Γ̂′_s in the norm of k (`def:tl5-hf-frame`, 87:3680), in the same module | E3 | included in E3 | estimated |
| E6 | 𝔰_*^ℵ (D13) | read from H's output set bound to the main line's final store digest (not to the copy E3 runs on) and one 𝔰₁^Ξ (`notes/reports/WP-PROV.md`; `STATUS.md`: every H output set is bound so) | the provider and H (item A10) | 0: a by-product of the main line | — |
| E7 | the inequalities D10–D12 | exact arithmetic on E1–E6 | — | seconds | — |

Total per case, estimated: about 2–8 CPU-hours for (1, D_A) and 3–20 for each D* case, plus about half again for the
readers' reruns. For comparison, the main line's E is costed at 1,100 to 1,400 CPU-hours (`STATUS.md`, its paragraph
"Running (2026-12-13, 03:49 UTC)").

### 3.3 The text to write

- The corollary of §1.2 and its proof, beside the continuation statement in `sec:tl5-beyond` (87:3542 onward): about one
  page, with the monotonicity sentence of §2.3.
- The sites that, once P-CONT's draft is merged, say the double-null form is not claimed or is conditional, each to
  point to the corollary for its cases: the second paragraph of the new `rem:tl5-beyond` ("Putting it into the gauge
  of `sec:cone-constraint` would need the hypotheses of `thm:tl5-dn` for ĝ, which are not established; so it is not
  claimed ...", `proofs/P-CONT.md` §2.6, lines 353–354), the new sentences at 87:2548–2549 and 87:3574–3579 (§2.3 and
  §2.5 there), and chapter 90's new sentence at 90:260–266 ("It is not claimed in the double-null gauge", §2.12 there).
  Then the statements of what is proved beyond the strip that P-CONT changes (87:21–23, 87:602–604, 01:158–160,
  00:38–39, 03:401–404), where the corollary's region would be added. The conditional sentences stay as they are:
  87:2010–2013, which P-CONT's site 2.15 rewrites to say the passage holds "under explicit conditions on the two
  metrics", and 87:4747–4751 and 87:5155–5160, which P-CONT leaves alone (its §5, lines 783–784). All line numbers are
  those before P-CONT's merge, at the md5s P-CONT lists in its head.
- Appendix C: a subsection giving the double-null enclosures per case and the three markers, and a row in
  `sec:appc-outcomes` (C:1229); by then Appendix C carries P-CONT's site 2.14 (the rate markers), so its line numbers
  will have moved.
- T1 or T2 of §3.1.

### 3.4 The reader checks

- Two independent readings of the changed `sec:tl5-dn` (or the new section), to the paper's rule that a chapter is
  confirmed when a second reading finds no Major and no minor finding.
- A reading and rerun of the `addq` module and the aggregator, with negative controls, as R-WP-D and R-WP-PROV did
  (`notes/reviews/`), including the check that every enclosure contains the float reference of item A3.
- A reading of the corollary, its markers and the changed sites, and `lint.py` on the chapter.

---

## 4. What resuming needs from storage

The session's scratch directory is ephemeral, and the warp session cannot see it. The checkpoint branch
`ccr-af9edcf6-checkpoint` is never merged; its head was cbc0bcb (2026-12-12) on 2026-12-13 (`git ls-remote`), and it
holds about 3 GB. **Clone it on its own** (for example `git clone --single-branch --branch ccr-af9edcf6-checkpoint
<repository URL> <new directory>`); **never fetch it into a working clone of the main branch or of this branch.**

"Scratch only" below means: not tracked on this branch (checked with `git ls-files`, again by R-S-DN at 6eaba9e9), and
not in the list of files saved to the checkpoint branch by 2026-12-06 (`pause_keep.txt` in scratch), and created or
changed after the last push to the checkpoint branch (2026-12-12 00:36 UTC). Such files are lost when the container is
reclaimed.

| # | artefact | needed for | where now | where it should be kept | if lost, regenerate by |
|---|---|---|---|---|---|
| A1 | `chapters/87-ten-l5.md`, `proofs/P-APPC2.md` | everything | this branch | this branch | — |
| A2 | the reports cited: `notes/DECISIONS.md`, `notes/reports/SCOPE-W.md`, `S-DATA.md`, `S-DATA-LEMMAS.md`, `WP-D.md`, `WP-PROV.md`, `WPH.md`, `COMB27.md`, `P-HF.md`, `P-H29.md`, `S-H123.md`, `PROD-PREP.md`, `I-RULE.md`, the `G0*.md` reports; `notes/reviews/R-SCOPE-W.md`, `R-WP-D`, `R-WP-PROV`; `rule/README.md`; `STATUS.md` | the method and the numbers | this branch | this branch | — |
| A3 | this scoping's code and results: `dnconst.py` (the measurement), `solve.py` (the requirement from stored constants, in log space), `summ.py`, `sprof.py` (the shift's profile), `lib/jets.py` and `lib/sources.py` (copies of G0's, md5 bd4c1e8a and 44b8cb1b), the result files `r_1A_g0.json`, `r_1D_g0.json`, `r_2D_g0.json`, `r_1D_seed.json`, `t_seed_med.json`, `t_seed_small.json` with their `.err` logs and `runs.log`, and `NOTES.md` (about 75 KB without the tables; md5s of all but `NOTES.md` in `MD5SUMS` beside them) | §2.4, T0, the float reference for E3 | this branch, `notes/parked/dn/` (commit 2268b2ab; `md5sum -c MD5SUMS` there passes) | there | rerun, given A4. `dnconst.py` (lines 12–13) and `sprof.py` (line 4) name this session's scratchpad, so: copy `notes/parked/dn/` to a work directory W outside the repository and the two tables into W/g0/; set line 12 of `dnconst.py` to `HERE = 'W'` and line 13 to `sys.path.insert(0, HERE + '/lib')`, and `HERE` in `sprof.py` likewise; then from W run `python3 -I -B dnconst.py CASE SOURCE 24 17 13` (CASE 1A, 1D or 2D; SOURCE g0 or seed; `-B` because `-I` ignores PYTHONDONTWRITEBYTECODE), about 2 minutes wall and 15 CPU-s each (R-S-DN's rerun of 1A g0 reproduced `r_1A_g0.json` byte for byte), and `python3 -I -B solve.py r_*.json` |
| A4 | G0's float interpolants `appC_R528_264_40_48.npz` (seed 1, md5 078cdcab) and `appC2_R528_264_40_48.npz` (seed 2, md5 793bdecf), 1.29 MB each | the stand-ins of §2.4 and T0 | this branch, `notes/parked/dn/` (commit 2268b2ab), which `pipeline/README.md` also names as their place for the frozen post-pass modules | there | from the reference solutions as the G0 reports describe (`notes/reports/G0*.md`); not cheap, so keep them |
| A5 | the production element files of each case | E1, and ĝ for the jets pass | (1, D_A): the checkpoint branch, in 95 MB parts with sha256s (commits 111d536 segment 0, a87b093 segment 1, ce86f26 and 067d0d8 segment 2, 530925a and 78ec739 segment 3, b1e9d6b and 17d857f segment 4, b13fe4b and 27d25cc segment 5; the head cbc0bcb carries the assembled case, `case.txt` 135.9 MB, sha256 51bac7e8…, with `digests.txt`, which `prodbg.py` reads, as STATUS.md's (1, D_A) production paragraph records); D*: not yet produced | the checkpoint branch | rerunning the production with the rule (`rule/README.md`; about 112 core-hours, 31 hours on four cores, for (1, D_A), `notes/reports/PROD-PREP.md` §4) |
| A6 | the production case configuration and the small part of its case directory, and the D* cases' when they exist | rebuilding ĝ | this branch, `pipeline/prod-cfg/` (commit 6eaba9e9): `cfg/s1A.cfg` (md5 19fcb095, parameter digest e725aa99…), the production scripts, the segment check records, `out/digests.txt` and the sha256 files of every element file and hand-off; `case.txt`, the hand-offs and the element files are on the checkpoint branch (A5) | there | `notes/reports/PROD-PREP.md` and `notes/reports/I-RULE.md` |
| A7 | `prodbg.py` (md5 0cb8e30e, 48,933 bytes), `elements.py` (3540b16c), `elemfile.py` (6150d0c5), `phic.py` (22124672): the provider of the production ĝ, used with WP-GF's fix (`gffix.py` 1e5294a6, `gphi_gf.py` f8d9d1b1), without which the χψ blend inflates the radii (`notes/reports/WP-GF.md` §0) | E1, E3, T0 on the production ĝ | this branch, `pipeline/wpd/code/` and `pipeline/wpd/gf/` (commit 6eaba9e9), and `pipeline/prodbg/rphig_code_fix/` with the independent reader of `case.txt`, `myghat.py` | there | — |
| A8 | the jets pass's code as p1A runs it: `wpd.py` 15288c29 (WP-GF's patch, installed 2026-12-12 18:28 UTC; it loads `gf/gffix.py` 1e5294a6 and `gf/gphi_gf.py` f8d9d1b1 beside itself and refuses any other md5), to be replaced after DONE.json by 042da6c7 (WP-GF §7 step 4); `wpd.py.v1` 1477e3e6 (R-WP-D's fixed copy, the base of both patches and the rollback, not the code in force); `run/wpd_run.sh` 5ddaf2fa and `run/worker.sh` dfb8bd63 (bf878311 after DONE.json); the engines `che`, `tmk`, `ball`, `cells`, `bjet`, `cells3`, `letters`, `tm`, `k3b` (md5s in `notes/reports/WP-D.md` §9) | E3–E5 | this branch, `pipeline/wpd/` and `pipeline/gf/` (commit 6eaba9e9); the versions installed after DONE.json are to be staged then (`pipeline/README.md`, "To stage after hand-back") | there | not regenerable except by rewriting; WP-D §9 and WP-GF name every file |
| A9 | the jets pass's store for each case: `S/wpdp/runs/p1A` for (1, D_A) (its pass was running when this was written, about 415 MB; never to be touched while it runs), and the D* stores when they exist | E3–E5 through `addq`, on a copy (§3.2, E3) | scratch | the checkpoint branch, packed by the pass's own `finish` and moved by the fixed `move` (WP-D §7), as the main line plans | rerunning the pass: 47–105 core-hours for (1, D_A) (WP-D §5.4) |
| A10 | the provider and H | E6 | the frozen provider and H on this branch, `pipeline/prov/` (from `S/prov_p1A/`: storeprov 81e6e73f, hbind 318d04ce) and `pipeline/wph/` (`h.py` f9c4165b), commit 6eaba9e9; `S/wpprov2/` (25 MB, the patched provider, which supersedes `pipeline/prov/` for the run plan) scratch only, to be staged after hand-back (`pipeline/README.md`) | this branch (code and small records); bulk outputs to the checkpoint branch | the reports `notes/reports/WP-PROV.md`, `WPH.md` |
| A11 | the data checks and (X), (T): S-DATA's and WP-DN0/1's code and outputs (`S/sdata/` 48 KB, `S/rsdata/` 148 KB, `S/wpdn0/` 6.8 MB, `S/wpdn1/` 53 MB on 2026-12-13 at 05:00 UTC) | the continuation statement on which the corollary rests | scratch only; listed for staging after hand-back in `pipeline/README.md` | this branch (code and records), by the main line; bulk outputs to the checkpoint branch | `notes/reports/S-DATA.md`, `S-DATA-LEMMAS.md` |
| A12 | P-CONT's draft of the continuation statement | the corollary's wording and label | this branch, `proofs/P-CONT.md`, R-P-CONT's fixed copy (md5 c59b09d2, commit 4685ca64; the draft S-DN read was 606cabd5, commit eeb34c03); P-CONT's and R-P-CONT's working notes remain in scratch (`S/pcont/`, `S/rpcont/`) | this branch; chapter 87 when its markers close | — |
| A13 | the checkpoint branch itself (A5, the hand-offs, the saved state 5de4ed47) | A5, A7 | GitHub | GitHub, not deleted while this work is parked | — |

**Still to move into the repository (scratch only and needed):** `S/wpprov2/` (A10) and A11, both scheduled in
`pipeline/README.md` ("To stage after hand-back"), and the jets-pass files installed after DONE.json (A8). A3 and A4 were
committed with this document (2268b2ab); A6, A7, A8 as it runs now and A10's frozen part with `pipeline/` (6eaba9e9).
(A12, P-CONT's draft, was saved to this branch while this document was written, and replaced by its reader's fixed copy
at 4685ca64.) A9 goes to the checkpoint branch when the pass finishes, as planned; until then the store is live and is
never to be touched.

---

## 5. How to resume

The main line runs (1, D_A) first, then the D* cases. Nothing here is on its critical path, and steps 1–4 can be done at
any time, since they need only text and the float stand-ins.

1. **The author decides whether to claim the double-null form at all**, on §1.3 and on the gap of §2.4. If not, nothing
   more is done; keep this file, and keep A3 and A4 so the measurement can be repeated.
2. **Scoping (T0).** An analyst extends the script of A3 (run as A3 says) to the frame form and the time-dependent
   weight of §2.5 and measures the requirement for all three cases (about 1 CPU-hour). A reader checks it. Outcome: T1
   closes, T1 does not close but T2 might, or neither.
3. **The author decides between T1 and T2** (or to stop), on step 2's figure.
4. **Text.** A writer drafts T1 or T2; two independent readings. It changes only `sec:tl5-dn` and the conversion, so it
   can be merged on its own once confirmed.
5. **(1, D_A) enclosures**, after the main line has (1, D_A)'s final store and H's run on it. Preconditions: a copy of
   the store, restored from the checkpoint branch (A9) or copied after H's binding is recorded, never the main line's
   own; `case.txt` from the checkpoint branch (A5); the `wpd.py` then in force (A8). A builder writes the `addq` module
   and the aggregator (E1–E5, E7), runs them on that copy, and reads 𝔰_*^ℵ from H's output bound to the main line's
   digest (E6). A reader reruns them.
6. **The corollary**, its proof, the changed sites and Appendix C's subsection (§3.3), by a writer; a reader. The marker
   for (1, D_A) closes with step 5.
7. **The D* cases**, after their productions, stores and H runs: step 5 again for (2, D*) and (1, D*), and their
   markers.
8. **Merge** with the paper's pull request when the markers close, as for every other result.

**Decisions the author would need to take.**

- Whether to claim the double-null form (step 1), and for which cases: (1, D_A) alone would be cheaper.
- T1 or T2 (step 3).
- Whether the checkpoint branch may still be deleted "once the runs are certified" (`notes/DECISIONS.md`, entry of
  2026-11-28): if the double-null work stays parked, the element files (A5) and the stores (A9) are needed to resume it
  without rerunning the productions and the jets pass.
- Whether to move the remaining scratch-only artefacts of §4 (`S/wpprov2/` and A11) into the repository now; the rest
  is there (§4).

**Risks.**

- **No route may close.** The two sharpenings measured leave about 7, 11 and 15 decades for (1, D_A), (2, D*) and
  (1, D*) (the last against (2, D*)'s budget); the frame form and the time-dependent weight are unmeasured. If T0 finds
  a gap of more than a few decades, only T2 remains, and it is not costed beyond an estimate. The D* cases are the
  harder: the lapse grows toward the horizon at u = −1, 0.1 beyond D*'s edge, and seed 1's shift is of order one there.
- **𝔰_*^ℵ sits near its budget.** The closing binds near 𝔰_* (`notes/reports/COMB27.md`), so the computed value will not
  be much below (31/40) 𝔰₁ unless the certificates' margins lower it.
- **Loss of scratch.** Every item marked scratch only in §4 is lost when the container is reclaimed. A3, A4, A6–A8 and
  A10's frozen part are now in the repository; `S/wpprov2/` and A11 are not yet, nor the jets pass's store (A9) until
  the pass's `move`.
- **Deletion of the checkpoint branch** after certification would force a rerun of the productions (about 31 hours on
  four cores for (1, D_A)) and of the jets pass before any enclosure.
- **The continuation statement may change.** The corollary's wording follows P-CONT's statement. Its reader's fixed copy
  (c59b09d2) kept the label, the cases and the conclusion, and its §6 lets the cases be merged one at a time, in which
  case the corollary is stated for the merged cases only; if its label, cases or
  conclusion change, §1.2 must follow.
- **The collar below v = 1/2.** Settled (D6): Appendix C's partition of unity is defined there and only the element
  (1, 1) contributes; what remains is a value of ρ (E1).
- **The stand-ins.** §2.4's figures are on G0's float interpolants, not on the production ĝ. Both approximate the same
  reference solutions, so the difference should not move a figure by as much as a decade (estimated), but T0 should
  repeat the measurement on the production ĝ through `prodbg.py` (in `pipeline/`, A7), which needs `case.txt` from the
  checkpoint branch (A5). The exact seed is not a
  stand-in for D*: it lacks the shift, and its requirement differs from G0's by tens of decades there.
