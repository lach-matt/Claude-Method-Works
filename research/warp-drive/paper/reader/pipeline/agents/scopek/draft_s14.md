### 1.4 Level four, D_A: what is left in 𝔛₁𝔜₁, and the admissible rule (task 3)

**What S_M is now (record).** At the writer's admissible optimum, log₁₀ of the two parts of S_M (lem:tl5-hfomega-mixed,
87:11241–11244) and of S_F:

| | 𝔛₁𝔜₁ part | 𝔛₂𝔜₂ part | old 𝔛₁𝔜₁ | old 𝔛₂𝔜₂ | S_F |
|---|---|---|---|---|---|
| s1 D_A | 14.350 | 13.279 | 14.596 | 13.872 | 14.272 |
| s2 D_A | 13.381 | 11.878 | 13.611 | 12.445 | 13.317 |

So round 25 took 0.246 / 0.230 decade off 𝔛₁𝔜₁, and it still leads S_F by 0.078 / 0.064.

**What is in 𝔛₁𝔜₁ (computed, P9, at x = 0.05).**
- 𝔜_(o,t)² = [𝔳₀⁶ R⁻³ (μ c₀ 𝔨₂′ + c₁ L²)]_t (eq:tl5-hfomega-factors, 87:11231): its first part, μ c₀ 𝔨₂′ with c₀ ≈ 𝔲, is
  98.4–99.1 % of it on every face where the new option is taken (median 98.8 %; 98.8 % on the face of largest 𝔛₁𝔜₁,
  which takes the second pair at 𝔲 = 1,075). The column c₁ L², which carries 𝔨_dir, is about 1 %.
- The reason is the admissibility of the part with ϱ: 𝔜′_(o,t) ∝ 𝔲^(−1/2) must not exceed the old one, which pins
  𝔲 at the grid point at or just above 𝔲_M (𝔲 = 768–1,075 on the faces at s1 and 464–649 at s2, record uY, against
  𝔲_M = 750–1,000 and 422–562, P10). The free optimum balances the two parts at a weight about an order lower (the
  writer's free runs; R-P-GRD25 §7).
- 𝔛^Ω_(1,t) = C_(E,3) 𝔵₃^(1/2) [𝔨₂′^(1/2) + ϖ₁^(1/2) (𝔨₂^j)^(1/2)]_t (87:11229): the remainder ϖ₁^(1/2) (𝔨₂^j)^(1/2)
  is 0.07 / 0.11 / 0.36 of it (min / median / max over faces), 0.33 on the face of largest 𝔛₁𝔜₁.

So what is left is the pinned weight, and a third of 𝔛₁ in the remainder at the faces that matter. The joint 𝔨_dir
reaches only the 1 % column (measured +0.0006, §2.1).

**A better admissible rule (deduced).** Containment needs S_M^Ω ≤ S_M^Π and 𝔯_M^Ω ≤ 𝔯_M^Π with the constants formed as
in (a) (R-P-GRD25 m1), and lem:tl5-hfomega-mixed (b) gets them by comparing the integrands term by term (87:11292–11295).
Two relaxations keep that comparison:
- **The text's own forms on both sides of the 𝔜′ condition (SK_YT).** The writer's runs test the evaluator's form
  2 dgam²/𝔲 on both sides, which pins 𝔲 ≥ 𝔲_M. In the text, the new part is c₁ (∂_γ^1)² and the old is 2 |∂_γ|²/𝔲_M
  under the same supremum (R-P-GRD25 §7: "c₁ ≤ 2𝔲⁻¹ ≤ 2𝔲_M⁻¹ and ∂_γ^1 ≤ |∂_γ|"). As (∂_γ^1)² ≈ |∂_γ|²/2 when κ′ ≪ c
  (87:10661–10662), the text's condition admits 𝔲 down to about 𝔲_M/2 for the first pair (c₁ = 2/𝔲) and 𝔲_M/4 for the
  second (c₁ = 1/𝔲). This is the review's "half with ϱ", certified, with nothing new in the text (measured as P′,
  +0.113 / +0.114 at s1 / s2, §2.1): the condition is already stated in the text's forms (87:11237–11238); only the
  evaluator's test was coarser.
- **Products per face (SK_YP).** The comparison is between products: 𝔛^Ω_(1,t) 𝔜′_(o_t,t) ≤ 𝔛^u_(1,t) [𝔨₂]_t^(1/2)
  𝔜′^l_(1,t) and 𝔛^Ω_(1,t) 𝔜_(o_t,t) ≤ 𝔛^u_(1,t) [𝔨₂]_t^(1/2) 𝔜^l_(1,t) [𝔨₂]_t^(1/2) at every t give the term-by-term
  comparison of (b) just as well, since 𝔛^Ω_(1,t) multiplies exactly 𝔜^Ω_(1,t) in S_M^Ω and 𝔜′^Ω_(1,t) in 𝔯_M^Ω and
  nothing else. As 𝔛^Ω_(1,t) is 0.18 decade below 𝔛^u_(1,t) [𝔨₂]_t^(1/2) (median over faces at s1 and s2, record shsm
  X1), this lets 𝔜′ rise by that factor, so 𝔲 can fall by a further factor of about 10^0.35 (deduced; measured under
  P, 𝔲 falls to 87–237 at s1 and 62–143 at s2, §2.1). Drafting: the definition rewritten and one sentence of the proof
  of (b) (§3); the theorem is unchanged, since it holds for every choice.
- **The integral rule** (S_M^Ω ≤ S_M^Π and 𝔯_M^Ω ≤ 𝔯_M^Π as integrals, a Lagrangian choice) is the widest rule that
  keeps containment; its upper figure is the free choice, 0.136 / 0.134 (record). I did not implement it: P already takes
  0.122 of the 0.136 at s1 and 0.124 of the 0.134 at s2 (§2.1), 0.013 / 0.010 short of it. After K, with the S_M family dropped altogether, the
  figure rises [[NSs1]] at s1 and [[NSs2]] at s2 (computed, §2.1); that bounds every further lever on S_M, the integral
  rule included. How much of that ceiling the rule would take I did not measure.

**Certification.** With SK_YT the 𝔜′ condition is tested in the text's forms (new c₁ (∂_γ^1)² against old 2 |∂_γ|²/𝔲_M,
𝔲_M recovered per face from the evaluator's old part). With SK_YP the 𝔛 factors are the evaluator's: the new one bounds
the text's from above (separate suprema: √([𝔨₂′]_t) + [ϖ₁]_t^(1/2) √([𝔨₂^j]_t) against [𝔨₂′^(1/2) + ϖ₁^(1/2)
(𝔨₂^j)^(1/2)]_t), and the old one, C_(E,3) 𝔵₃^(1/2) (1 + [ϖ₁]_t^(1/2)) [𝔨₂]_t^(1/2), is a product of suprema by its
definition (87:11289–11291), which the evaluator forms the same way (levelK.py:382, 1745); so a product that passes in
the evaluator passes in the text, and the whole half with ϱ is certified.

**The 𝔜 half, in the text's forms (computed, P10).** 𝔱_(3,0)(t; 𝔲) := [𝔳₀⁶ R⁻³ (𝔲 + 18𝔲⁻¹ |D̂∂_γ|²)]_t and 𝔱_(3,1)(t; 𝔲)
:= [2𝔲⁻¹ 𝔳₀⁶ R⁻³ |∂_γ|²]_t are separate face suprema (lem:tl5-hfe-face (c), 87:7476–7478), so the text's old
𝔜^l_(1,t) (87:7581) is at least (μ 𝔲_M [𝔳₀⁶ R⁻³]_t)^(1/2). Where that exceeds the evaluator's new 𝔜_(o,t), which bounds
the text's new from above, the condition 𝔜_(o_t,t) ≤ 𝔜_(∘,t) holds in the text's forms. log₁₀ of the ratio, over the
faces at x = 0.05:
- at the writer's own admissible optimum (the Θ run of §2, whose record is the writer's to 10⁻⁹): min 0.048, median
  0.171, max 0.297;
- at K's optimum (§2.1), where 𝔲 has fallen to 87–121: min 0.371, median 0.501;
- at P′'s, where 𝔲 is 200–280: min 0.305.

So round 25's choice, P′'s and K's pass the 𝔜 half in the text's forms too, and R-P-GRD25 n3's caveat is removed for
the runs measured: at s1 as above, and [[P10s2]]. The margin grows under P because the new 𝔜 falls with 𝔲 while the
old one does not move.
