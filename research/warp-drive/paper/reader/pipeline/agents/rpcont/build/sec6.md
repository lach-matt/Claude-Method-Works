
## 6. If the cases close at different times (added by the review)

The decision merges the statement only when the certificates it rests on are complete. Read case by case, the theorem
is merged with the cases whose markers have all closed, and the text changes as below. In every variant the abstract
(site 2.10), sites 2.3, 2.5, 2.14 and 2.15, and the parts of the remark on the double-null form, the strip solution, the
seed and `thm:main` stand as they are. When the remaining cases close, the text becomes the fixed copy as it stands.

**Variant A: (1, D_A) alone.** Markers: `parameters`, `spot`, `targets`, `lem-appc-data`, and the `-1a` marker of each
of the families `appc`, `appc-data`, `appc-gauge` and `appc-rates`.

- Lead paragraph, as chapter text:

```text
For an explicit background the hypotheses of the last of the level-four existence theorems, [[thm:tl5-hfaleph4]], hold,
and it gives, through [[lem:tl5-continuation]], a vacuum metric on the first stage at the first seed for
−10 ≤ u ≤ −2, less two thin slivers cut off by the tilts. The background is the approximant of [[app:approximant]] of
the case (1, D_A), named there by the first seed of [[def:tl5-seeds]] and the region D_A = [−10, −2] × [1/2, 7/2] in
(u, v) of [[eq:appc-regions]]. Put u* := −2, v* := 7/2 and κ = κ′ := 1/100, so that κ_m = 1/100, let
N₀ := [−10, −2] × {1/2} × S³ and N₁ := {−10} × [1/2, 7/2] × S³, and let D^κ(D_A) be the tilted domain D^κ of
[[def:tl5-wg-domains]], the set of points of [−10, −2] × [1/2, 7/2] × S³ with τ₁ := u + (v − 1/2)/100 ≤ −2 and
τ₂ := v + (u + 10)/100 ≤ 7/2, and D^κ_s(D_A) := D^κ(D_A) ∩ {τ₂ ≤ s}. The tilts satisfy the two conditions of that
definition, as 3/100 < 8 and 8/100 < 3; so N₀ ∪ N₁ ⊂ D^κ(D_A), and D^κ(D_A) is D_A × S³ less two slivers, of width at
most 3/100 in u along u = −2 and at most 8/100 in v along v = 7/2.
```

- Theorem: "Let (σ, D) be one of the cases (1, D_A), (2, D*) and (1, D*), and u*, N₀, N₁ and D^κ(D) as above." becomes
  "Let σ be the first seed and D = D_A, and u*, N₀, N₁ and D^κ(D_A) as above."; (a) and (b) stand with D = D_A; (c) is
  deleted.
- Proof: in Step 1 the corner clause keeps the case (1, D_A) only ("which is less than −4.18; so τ₁ < −4.16 < −2 and
  τ₂ < 2.05 < 7/2, there"); the `-2d` and `-1d` markers are deleted in Steps 1 to 3; Step 5 is deleted.
- Sites 2.1, 2.2, 2.9, 2.11 and 2.12: "at either seed" becomes "at the first seed", "{−10 ≤ u ≤ −11/10, 1/2 ≤ v ≤ 7/2}"
  becomes "{−10 ≤ u ≤ −2, 1/2 ≤ v ≤ 7/2}", and "9/100 in v" becomes "8/100 in v".
- Site 2.4: "gives existence on explicit regions with three explicit backgrounds" becomes "gives existence on an
  explicit region with an explicit background".
- Site 2.6: "not at points with u > −11/10" becomes "not at the second seed, nor at points with u > −2"; the sentence
  "The two metrics that the theorem gives on D^κ(D_A) … are not claimed to be isometric." is deleted; "on D^κ(D)" becomes
  "on D^κ(D_A)".
- Site 2.7: "the backgrounds of [[app:approximant]]" becomes "the background of the case (1, D_A) of
  [[app:approximant]]".
- Site 2.8: "for the three backgrounds of [[app:approximant]], with the data and the choices of their cases" becomes "for
  the background of the case (1, D_A) of [[app:approximant]], with the data and the choices of that case".
- Site 2.12 also: "those of the explicit reference metrics of [[app:approximant]] hold on boxes that cover the region"
  becomes "those of an explicit reference metric of [[app:approximant]] at the first seed hold on boxes that cover such
  a region".

**Variant B: (2, D*) and (1, D*), before (1, D_A).** Markers: `parameters`, `spot`, `targets`, `lem-appc-data`, and the
`-2d` and `-1d` markers of the four families. Part (c) then carries D_A at both seeds.

- Lead: "For three explicit backgrounds" becomes "For two explicit backgrounds", and "one for each of the cases (1, D_A),
  (2, D*) and (1, D*)" becomes "one for each of the cases (2, D*) and (1, D*)"; the rest stands, D_A staying defined for
  part (c).
- Theorem: "one of the cases (1, D_A), (2, D*) and (1, D*)" becomes "one of the cases (2, D*) and (1, D*)"; (a) to (c)
  stand.
- Proof: in Step 1 the corner clause keeps the D* cases only; the `-1a` markers are deleted.
- Sites 2.1, 2.2, 2.7, 2.9, 2.11 and 2.12 stand. Site 2.4: "three" becomes "two". Site 2.8: "the three backgrounds of
  [[app:approximant]], with the data and the choices of their cases" becomes "the backgrounds of the cases (2, D*) and
  (1, D*) of [[app:approximant]], with the data and the choices of those cases".
- Site 2.6: the sentence on the two metrics on D^κ(D_A) at the first seed is deleted, as there is then one, from
  (1, D*).

**Variant C: one D* case, alone or with (1, D_A).** As Variant B with the one D* case, and:

- (2, D*) alone: the summary sites say "at the second seed" for "at either seed"; the remark adds "nor at the first
  seed"; part (c) holds at the second seed only, "At each seed" becoming "At the second seed".
- (1, D*) alone: as the line above with the seeds exchanged; part (c) holds at the first seed.
- (1, D_A) and (2, D*): the summary sites say "at the first seed on the tilted domain of {−10 ≤ u ≤ −2, 1/2 ≤ v ≤ 7/2}
  and at the second on that of {−10 ≤ u ≤ −11/10, 1/2 ≤ v ≤ 7/2}", the slivers "at most 3/100 in u and 9/100 in v";
  part (c) holds at the second seed only; the remark says "not at points with u > −2 at the first seed, nor with
  u > −11/10 at the second", and the sentence on the two metrics is deleted.
- (1, D_A) and (1, D*): the summary sites say "at the first seed" for "at either seed"; part (c) holds at the first seed,
  and the sentence on the two metrics stands; the remark adds "nor at the second seed".
