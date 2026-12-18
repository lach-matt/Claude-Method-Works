# R-W-RR49: independent reading of the repair W-RR49 for RR49-M1 (Chapter 53, the corner term of the density's Borel sum)

Written 2026-12-18, about 08:48 UTC (date -u). Reader R-W-RR49. Started 08:17 UTC.

Read, with the md5 checked against the brief where it gives one: BRIEF-RW49.md (c82a66e1), BRIEF-RR2.md (aa9d85e7),
RR49/FINDINGS.md (f56f5159), R2-Z/REVIEW.md (42975020), RR49/patches.final.json (c4623df7), W-RR49/REPAIR.md
(4d59eb69), W-RR49/patches.json (2e224de8), RR48/patches.final.json (1a86b6ae), R2-V/xunit.json (ad3730b0),
RR51/patches.final.json (d16e83fe), RR45/patches.final.json (8ab997d6, r2-1 only), chapters/83-localised-data.md
(68354adc) and chapters/81-class-system.md (71e1dd94). Line numbers are those of the unpatched chapter unless marked
"patched", which means the scratch copy with RR48, R2-V, RR49 and these patches applied.

## Verdicts at a glance

| Item | Verdict |
| --- | --- |
| The gap (RR49-M1) | CONFIRMED, grade M |
| 2(a) η_A from 𝒦_A′, ů_A and the background | CONFIRMED |
| 2(b) q̂_A supported in the new B_A | CONFIRMED WITH CHANGES (n: "and v ≥ 0", "and u ≥ 0") |
| 2(c) B_A ∩ N satisfies (F-a), (F-b); tangency sets; supp ξ_A ∩ N | CONFIRMED |
| 2(d) Û = Ů on {τ0 ≤ τ_0′}, as η_A ≤ δ_e | CONFIRMED |
| 2(e) the writer's objection; R2-Z's cut-off alternative | CONFIRMED (objection right for the theorem, overstated for prop:loc-t5-cut (b)); recommend the writer's route |
| Later uses (14 sites, below) | each CONFIRMED |
| Composition | CONFIRMED WITH CHANGES: RW49-m1 (m, patch) on RR49-m2; RW49-m2 (m, REPAIR NEEDED) on RR49-r2-2, not caused by W-RR49 |
| Overall | CONFIRMED WITH CHANGES; confidence about 88 % |

New items: M 0, m 2 (RW49-m1 with a patch; RW49-m2 REPAIR NEEDED, outside the repair), n 1 (RW49-n1, folded into
W-RR49-2).

## 1. The gap: CONFIRMED (M)

I built my own model of lem:loc-cone-borel from the lemma's statement and proof (83:985–1031), not from the referee's
or the writer's scripts: `checks/check_rw49_corner.py`, exact rational arithmetic throughout. It differs from both
earlier models in one respect that matters. In the proof the j-th term of a Borel sum has the scale ε_B for j ≤ r
and a smaller, freely chosen ε_j for j > r, and the three sums of the proof (the u-sum f_1, the v-sums that define
ã_j for v < 0, the v-sum of the d_k) choose them independently. The model gives the three sums different ratios (1/2,
1/3 and 3/4 per order above r = 2). The transport field is ∂_u + 2∂_v, the data G((v − 2u − c)/w) with G(s) = (1 −
s²)⁶ (all jets of order above 12 vanish, so the sums are finite and exact), and χ a C³ septic smoothstep. Part 1
reproduces the edge values and the transverse jets of orders 0 to 12 exactly on both edges, at both scales, for four
generators: 𝒦 meeting S_c (two shapes), 𝒦 on N_o only, 𝒦 on N_i only.

What the old text gets wrong:

- The narrow reading of the old B_A (points within 2δ_e "in u or in v" of points of 𝒦_A on the same generator)
  misses the corner box. For the first generator at ε_B = δ_e, q̂ ≠ 0 at 110, 144 and 99 grid points of the box in the
  quadrants u, v > 0, u, v < 0 and u > 0 > v outside that set; 72 of the first lie off the tube with q̂ < 0, for
  example q̂(2/9, 8/9) = −529 868.785 (part 3).
- The old "B_A ∩ N = 𝒦_A" is false under either reading. The N_o strip over a corner point (0, 0, ω) ∈ 𝒦_A contains
  (u, 0, ω) for |u| ≤ 2δ_e, a segment of N_i that is not in 𝒦_A (part 3).
- Under the wide reading the segments of length 2δ_e from 𝒦_A ∩ S_c can leave the crossing sets, where supp ξ_A ∩ N
  must lie (part 6c, a negative control).
- The density step at 3762–3765 then fails. Along the characteristic (5/8 + t, 2t) from a point of N ∖ 𝒦_A, with a
  ξ_A admissible for the old set, the transported density ends at −713 060.79 off the tube, and with another admissible
  ξ_A at −902 830.79 (part 5a). Density appears off 𝒯_A and its sign is lost. This breaks lem:loc-t5-constraints and
  the proof of thm:loc-t5 for families with 𝒦_A ∩ S_c ≠ ∅. Grade M is right.

Which jets each quadrant of the box holds, by a perturbation test (part 4):

- the quadrant u < 0 < v holds only the jets at (0, v);
- u, v < 0 holds only the corner jets;
- u, v > 0 holds a_j(v), b_k(u) and the corner jets;
- u > 0 > v holds b_k(u) and the corner jets.

In the last quadrant the corner jets enter through ã_j and through the d_k. They cancel exactly only when the
higher-order scales of the two v-sums coincide: the control with equal scales shows no change there, and the model with
distinct scales changes at 88 points. So R2-Z's sentence "In the mixed quadrants off the strips the corner terms
cancel" holds only for equal scales, which the lemma does not require. No verdict depends on it, because the repaired
B_A contains the whole box.

## 2. The repair

### 2(a) η_A: CONFIRMED

W-RR49-1 fixes η_A ∈ (0, δ_e] so that A crosses N_o at (0, v, ω) and N_i at (u, 0, ω) for u, v ∈ [0, 2η_A] whenever
(0, 0, ω) ∈ 𝒦_A′. The argument holds:

- 𝒦_A′ ∩ S_c is compact;
- it lies in both crossing sets by (F-b) for 𝒦_A′, a corner point being on both edges;
- the crossing sets are open and defined by g_e and ů_A alone (def:loc-t5-family);
- a compact set inside an open set has a uniform margin along the generators.

The segments of length 2η_A from 𝒦_A ∩ S_c ⊂ 𝒦_A′ ∩ S_c therefore lie in the crossing sets. In the model (part 6) one
η_A, taken from 𝒦′, serves every 𝒦 ⊂ 𝒦′. Part 6b shows the referee's alternative: requiring B_A ∩ N ⊂ 𝒦_A′ drives the
admissible η down to 0.001 as 𝒦 approaches the edge of 𝒦′.

Remark, no patch: η_A also depends on δ_e through η_A ≤ δ_e. δ_e = δ_c/8 is one of "the numbers fixed below in terms
of these" in the setting's list, so "η_A depends only on 𝒦_A′, ů_A and the background" is right in the sense the
setting uses.

### 2(b) The support of q̂_A: CONFIRMED WITH CHANGES (RW49-n1, n)

Term by term, with every scale at most η_A:

- f_1 is nonzero only at |u| < 2η_A, through χ(u/ε_j). For v ≥ 0 it holds a_j(v), the jets at (0, v, ω); these vanish
  unless (0, v, ω) ∈ 𝒦_A. For v < 0 it holds the corner jets, through χ(v/ε′_k), and is nonzero only at |v| < 2η_A
  with (0, 0, ω) ∈ 𝒦_A.
- The second sum is nonzero only at u > 0 and |v| < 2η_A. It holds b_k(u), which vanishes unless (u, 0, ω) ∈ 𝒦_A, and
  the corner jets times χ(u/ε_j), nonzero only at |u| < 2η_A with (0, 0, ω) ∈ 𝒦_A.

So supp q̂_A ⊂ B_A in all four quadrants of the box and at both scales. Part 2 checks this on the grid for four
generators at ε_B = δ_e and ε_B = η_A = 3δ_e/8 and finds no nonzero value outside the new B_A.

The new description in W-RR49-2 is accurate except at its edges. For −2η_A < v < 0 the first clause names "the jets
at the point (0, v, ω) of N if |u| < 2η_A", and that point is not on N: the sum there holds the corner jets (part 4d),
which the third clause covers. The same holds for the second clause at u < 0, where d_k = 0. I agree with R2-Z that
"and v ≥ 0" is needed, and the second clause needs "and u ≥ 0" for the same reason. Grade n, folded into W-RR49-2.

### 2(c) B_A ∩ N, the tangency sets and supp ξ_A ∩ N: CONFIRMED

- B_A ∩ N is 𝒦_A together with the two segments of length 2η_A on the generators through the points of 𝒦_A ∩ S_c.
  This is a union of compact sets, so it is compact.
- (F-b): A crosses both edges at 𝒦_A by (F-b), and on the segments by the choice of η_A, since 𝒦_A ⊂ 𝒦_A′ (RR49-r2-2
  keeps this for the extended data).
- (F-a): the set is compact and meets S_c only in 𝒦_A ∩ S_c, which is disjoint from the circles S_c ∩ axis i by (F-a)
  for 𝒦_A. So it lies at a positive distance from them. The writer's "as it meets S_c only in 𝒦_A" is enough, given
  compactness.
- The crossing sets and the tangency sets are disjoint (lem:loc-t5-dichotomy), so B_A ∩ N avoids the tangency sets.
  The tangency sets lie in N, so B_A avoids them too, and 𝒲 can be shrunk away from the compact B_A without losing the
  conclusion of lem:loc-t5-tubes.
- An admissible ξ_A exists, with supp ξ_A ∩ N in the crossing sets, near the corner included: those sets are open and
  contain both B_A ∩ N and 𝒯̊_A ∩ N = 𝒦_A^♯ ∩ 𝒰^♯.
- ζ_A, which RR49-m1 makes constant along the generators near S_c, still exists. Near a corner point of 𝒦_A the angles
  nearby are those of points of 𝒦_A′ ∩ S_c, since 𝒦_A′ is a neighbourhood of 𝒦_A in N, and by the choice of η_A the
  crossing sets contain the segments [0, 2η_A] over them, with a margin.
- Near the corner B_A meets the bounds of 𝒰^♯ (2880–2882) as the old set did: u, v ≥ −2η_A > −δ_c, and τ ≥ τ0 ≥
  ln((u + δ_c)(v + δ_c)) ≥ ln(9δ_c²/16) > τ_init = ln(δ_c²/4).
- δ_♮ (iv) is unaffected.

With ξ_A = 1 near B_A, part 5b runs the density row along 94 characteristics from N ∖ 𝒦_A and gets q = 0 exactly on
every one. Its diagnostic shows what goes wrong with a ξ_A equal to 1 only on B_A itself, not near it, which the text
does not allow: 7 of the 94 curves pick up the jump of the step that leaves B_A.

### 2(d) Û = Ů on {τ0 ≤ τ_0′}, as η_A ≤ δ_e: CONFIRMED

On {q̂_A ≠ 0} either u, v ≥ 0, or |u| < 2η_A and v > −2η_A, or |v| < 2η_A and u ≥ 0. The inequalities are strict
because χ(x/ε) = 0 at |x| ≥ 2ε. In every case (u + δ_c)(v + δ_c) > (δ_c − 2η_A)², and this is at least (3δ_c/4)² =
9δ_c²/16 exactly when η_A ≤ δ_c/8 = δ_e (part 7; part 7b is the negative control at δ_c/8 + 1/1000).

τ0 ≥ ln((u + δ_c)(v + δ_c)), because the further terms of τ0 in sec:loc-axis-reduced are nonnegative. So q̂_A = 0 on
{τ0 ≤ τ_0′} with τ_0′ = ln(9δ_c²/16). The other sums are taken at δ_e and vanish there as before, so the reason given,
η_A ≤ δ_e, is the right one. This is consistent with RR49-m3, whose residual (b) uses {τ ≤ τ_0′} ⊂ {τ0 ≤ τ_0′}.

### 2(e) The writer's objection and R2-Z's alternative: CONFIRMED; the writer's route recommended

**The objection to "B_A ∩ N ⊂ 𝒦_A′".** It is right for thm:loc-t5. That inclusion forces η_A below the depth of
𝒦_A ∩ S_c inside 𝒦_A′, a property of the pair, while the theorem lets ε_0, C and ε_2 depend only on the 𝒦_A′ (part 6b
shows η → 0). It is overstated for prop:loc-t5-cut (b). There supp(χ_c q_A) ⊂ K_0 := supp q_A ∖ int N_0 for every
χ_c, and 𝒦_A′ is a fixed neighbourhood of K_0, so an η chosen for the pair (K_0, 𝒦_A′) would serve every χ_c. The
objection's first point carries the decision on its own.

**R2-Z's cut-off alternative** is q̂_A := φ_A · (the sum at δ_e), with φ_A = 1 near 𝒦_A′ and supp φ_A ∩ N inside the
crossing sets. It is also correct:

- the jets on N are unchanged, because the sum is flat on N ∖ 𝒦_A;
- the support is in supp φ_A by construction;
- it uses only the lemma's statements;
- its bounds depend on φ_A, hence only on 𝒦_A′.

**Recommendation: keep the writer's route.** It is correct, written and minimal, and it composes with every other
patch set (section 4). It also states which jets the sum holds, which prop:loc-t5-cut (b) needs. The cut-off route
would have to restate that point for φ_A · sum.

R2-Z's further suggestion was to build B_A from 𝒦_A′. I do not adopt it:

- B_A built from 𝒦_A′ need not lie in 𝒰^♯;
- the original text built B_A from 𝒦_A as well;
- in prop:loc-t5-cut, B_A(χ_c) ⊂ B_A(K_0) at the common η_A, so one ξ_A chosen for K_0 serves every cut-off.

That last step is implicit in "ξ_A, ψ_A, t_A built from it" (4013–4014). It is the same before and after the repair,
and I note it without a patch.

## 3. Every later use

Labels touched: lem:loc-cone-borel (newly cited), thm:loc-t5 (newly cited in the setting), def:loc-t5-family and
lem:loc-t5-tubes (used by the new text), and the unlabelled setting, carrying paragraph and formal-state paragraph of
sec:loc-t5. Grep over all 62 chapter files: loc-t5 and loc-cone-borel occur only in 81 and 83. 00-front, 01, 03 and
90 cite neither; 03:381 and 90:212–233 describe the localised-data results without naming the further-family
theorem's construction.

| Use | Verdict and reason |
| --- | --- |
| 83:3381 (the extension paragraph that follows) | CONFIRMED; it uses 𝒦_A, and r2-2 keeps 𝒦_A ⊂ 𝒦_A′. |
| lem:loc-t5-constraints, *The densities* (3762–3768) | CONFIRMED, restored. supp q̂_A ⊂ B_A ⊂ int{ξ_A = 1}; curves from the segments start where q_A = q̂_A = 0 on N; the row is homogeneous; the sign is kept (part 5b). |
| lem:loc-t5-residual (a) | CONFIRMED; it uses jets only, and the jets are unchanged. |
| lem:loc-t5-residual (b) | CONFIRMED; Û = Ů on {τ0 ≤ τ_0′} (2(d)); C now depends on η_A, which is allowed. |
| lem:loc-t5-existence | CONFIRMED; unchanged. |
| lem:loc-t5-past | CONFIRMED; ξ_A vanishes near the tangency sets and the far cuts, and B_A avoids both. |
| lem:loc-t5-times and the faces | CONFIRMED, given RW49-m1 (section 4); the corner box lies at angles away from the axes. |
| thm:loc-t5 (a)–(c) | CONFIRMED; η_A depends only on 𝒦_A′, ů_A and the background. |
| thm:loc-t5 (d) | CONFIRMED; lem:loc-cone-borel (a)'s vanishing clause holds at any ε_B. |
| prop:loc-t5-cut (a) | CONFIRMED; η_A is chosen from 𝒦_A′, the same for every χ_c. |
| prop:loc-t5-cut (b) | CONFIRMED; the sums hold jets at points of N within 2η_A ≤ 2δ_e, so "within 2δ_e" still holds. |
| rem:loc-t5-scope | CONFIRMED; it is not cited and its text is unaffected. |
| 81:1121 (sec:loc-t5) | CONFIRMED; it is about the forcing term only. |
| 81:2536 (lem:loc-t5-dichotomy) | CONFIRMED; the dichotomy is unchanged. |

A pre-existing observation, not caused by the repair and not graded here: prop:loc-t5-cut (b) needs the higher-order
Borel scales (j > r), which the lemma chooses from the norms of the coefficients, to be the same for two cut-offs. The
lemma allows any smaller scales, so a common choice exists; the text does not say so. The same holds for Δ.

## 4. Composition

Checked by applying the patch sets, in order, to a scratch copy (`checks/apply_all.py`; section 5):

- **RR49-m1**: CONFIRMED (2(c)).
- **RR49-m2 (r_A)**: CONFIRMED WITH CHANGES, through RW49-m1 below.
- **RR49-r2-1** (K's supremum over {ρ_i ≤ r_A}): CONFIRMED; unaffected.
- **RR49-r2-2**: CONFIRMED as far as the repair goes, since it supplies 𝒦_A ⊂ int 𝒦_A′. See RW49-m2 for its own
  problem.
- **RR49-m3**: CONFIRMED (2(d)).
- **RR48/patches.final.json**: CONFIRMED; no overlap, and it applies cleanly before.
- **R2-V/xunit.json**: CONFIRMED; it touches lines 1695–3268 and 1210/1213, which do not overlap, and applies cleanly
  before.
- **RR45-r2-1** (83:3259–3261): CONFIRMED. It is about ζ_A near the axes inside F and is consistent with RR49-m1. It
  applies cleanly after everything else.
- **RR51/patches.final.json** (6800–6823): CONFIRMED; it is far from the repair and applies cleanly after.

**RW49-m1 (m), with a patch.** RR49-m2 chooses r_A by a condition on supp ξ_A ∩ N_o alone. Its ψ_A must then be 1
near every point of supp ξ_A ∩ {ρ_i ≤ r_A} with u ≤ 2u_A, and 0 for v ≤ v_A. The set u ≤ 2u_A includes all of P on the
u ≤ 0 side.

ρ_i at (u, v, ω) is ((v + δ_c)/(u + δ_c)) ρ_i(ω). So points of supp ξ_A with u ≤ 0 and v < 0 can have ρ_i below that of
the corner point over them, down to (δ_c − 2η_A)/δ_c ≥ 3/4 of it (where u is near 0). Such points are:

- the repair's corner box at u ≤ 0, v < 0;
- before the repair, the N_i strip over a corner point, (0, v, ω) with v < 0.

When a corner angle of 𝒦_A has r_A < ρ_i(ω) ≤ (4/3) r_A, m2's condition holds on N_o, but ψ_A would have to be 1 near
such a point and 0 at it. No choice of u_A helps (part 8: ρ_i = 0.0904 ≤ r_A = 0.1 at a box point; part 8b is the same
for the old strip). The theorem survives, since a smaller r_A exists, but the text as written permits a choice for which
"this is possible" is false. Grade m. The fault was already in the old text and in m2; the repair enlarges the set it
bites on.

The patch replaces m2's condition with one on the points of supp ξ_A with u ≤ 0 and ρ_i ≤ r_A. It justifies the
condition by compactness and by supp ξ_A, chosen near enough to 𝒯̊_A ∪ B_A, meeting axis i ∩ {u ≤ 0} only where
v > 0. That holds because 𝒯̊_A ∪ B_A has this property, as follows:

- with u ≤ 0, 𝒯̊_A meets N_o only, in 𝒦_A^♯;
- B_A's points with u ≤ 0 lie over points of 𝒦_A on N_o, or over corner points of 𝒦_A;
- 𝒦_A ⊂ 𝒦_A^♯, and 𝒦_A^♯ misses the corner circle on axis i by (F-a).

The outgoing case follows from the sentence "the same holds … with the roles of u and v exchanged". With the new
condition the clash is gone (part 8c), and m2's own condition on N_o follows from it. δ_♮ (ii), K (RR49-r2-1) and
δ_* ≤ r_A are unchanged.

**RW49-m2 (m), REPAIR NEEDED, outside W-RR49.** RR49-r2-2 requires the extended supports of lem:loc-t5-jets (a) to
lie in the interior of 𝒦_A′. That makes ℓ_A, and through β_A the constant C in "their sizes are then at most Cε",
depend on how deep 𝒦_A lies in 𝒦_A′. But thm:loc-t5 lets ε_0, C and ε_2 depend only on the 𝒦_A′. This is the
pair-dependence that W-RR49 rightly avoids for η_A. Without r2-2's clause ℓ_A could be chosen from 𝒦_A′ alone.

No result outside thm:loc-t5's dependence clause is affected. Its one consumer, prop:loc-t5-cut, has every cut-off
support inside K_0, so one ℓ_A chosen for K_0 serves them all. I grade it m. A coordinator reading "breaks a
statement" strictly could grade the dependence clause M.

Sketch of a repair:

1. Choose ℓ_A from 𝒦_A′ alone, so that the ℓ_A-extension of 𝒦_A′ beyond v_1 and u_1 lies in the crossing sets and
   away from S_c.
2. Call 𝒦_A′ together with that extension E_A. It depends on 𝒦_A′ only and satisfies (F-a) and (F-b).
3. Say that the extended supports lie in E_A.
4. Build 𝒦_A^♯ from E_A in place of 𝒦_A′.

The alternative is to add "and the distance from 𝒦_A to N ∖ 𝒦_A′" to the theorem's dependence list.

## 5. The patches

`patches.final.json` holds four patches, all in 83-localised-data.md:

- **W-RR49-1**, unchanged.
- **W-RR49-2**, changed: "and v ≥ 0" in the first clause and "and u ≥ 0" in the second (RW49-n1). The paragraph is
  re-wrapped at 120 characters, and the rest is identical word for word (`checks/make_patches.py` asserts this).
- **W-RR49-3**, unchanged.
- **RW49-m1**, new. It acts on the text RR49-m2 writes, so it must be applied after RR49/patches.final.json.

Checks:

- `python3 chkpatch.py R-W-RR49/patches.final.json` gives W-RR49-1 to -3 occ=1 OK. It reports RW49-m1 as occ=0 BAD,
  by design: chkpatch compares with the unpatched chapter, and RW49-m1's old string is RR49-m2's new text.
- `checks/apply_all.py` applies, to a fresh scratch copy of assemble.py, lint.py, STYLE.md, OUTLINE.md and chapters/,
  RR48/patches.final.json, R2-V/xunit.json, RR49/patches.final.json and these patches, in that order. Every old string
  occurs exactly once at its turn. No touched new line exceeds 120 characters, no wrapped line starts with |, =, -, +,
  *, > or "N.", and there are no file or program names and no code. `python3 assemble.py --check` gives "labels 5511,
  computations cited 0, problems 0"; `python3 lint.py --chapters` gives "62 file(s), 5511 label(s) defined, 0 hit(s)"
  (`checks/apply_all.out`).
- The same run, followed by RR45-r2-1 and RR51/patches.final.json, is also clean (`checks/apply_compose.out`).
- Negative control: these patches applied without RR49 first leave RW49-m1 refused (`checks/apply_negctl.out`).
  The script's `--selftest` refuses an absent and a doubled old string, a 121-character line, a wrapped "- " line and
  a program name, and accepts a good patch.

## 6. Checks run

All of these are in `checks/` and were run at nice 19, one job at a time.

- `check_rw49_corner.py` (output in `check_rw49_corner.out`, ALL OK, about 10 s). Parts 1 to 8 as cited above. Its
  negative controls are 3, 5a, 6c and 7b, and its controls are 4c (equal scales) and 8c.
- `apply_all.py` (outputs in `apply_all.out`, `apply_compose.out` and `apply_negctl.out`), with `--selftest`.
- `make_patches.py`, which writes `patches.final.json` and asserts the re-wrap, the line lengths and the wrapped-line
  starts.
- `rr45-r2-1.json`, RR45's r2-1 alone, used for the composition run.

Two first-run failures of the model were faults of the model, not of the text, and both are fixed and recorded in
the script:

- Part 2 expected values outside the old set in the quadrant u, v > 0 for every corner generator. When 𝒦 reaches 2ε
  along one edge, the old strips already cover that quadrant of the box (w4 at ε_B = η_A).
- Part 5b used a ξ equal to 1 only on B_A. It now uses a ξ equal to 1 on a neighbourhood one step wide, as the text
  requires, and reports the other as a diagnostic.

## Overall

CONFIRMED WITH CHANGES. The gap is real and of grade M. The written repair closes it with the theorem's statement
unchanged: η_A from 𝒦_A′ is the right scale, the corner box is the right addition to B_A, B_A ∩ N satisfies (F-a)
and (F-b), and Û = Ů on {τ0 ≤ τ_0′} for the stated reason. The changes are one n, which makes the jet description
exact at v < 0 and u < 0, and one m in the composition with RR49-m2, given as a patch. A second m, in RR49-r2-2 and not
caused by the repair, is recorded as REPAIR NEEDED. Confidence about 88 %: high on the gap and on 2(a)–(d), which the
exact model checks term by term; lower on RW49-m1's wording and on RW49-m2's grade.
