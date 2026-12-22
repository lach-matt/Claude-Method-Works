# W-DEC: why the proved W rises at (1, D_A), and how far admissible choices bring it down

W-DEC, 2026-12-11. Work in S/wdec (S = the session scratchpad). Repository read only; nothing committed. Every W is
log₁₀ in the record's normalisation. "Proved" means an outward-rounded enclosure over every cell of a cover of D^κ;
everything at nodes or points, and every target, is FLOAT and says so.

## Summary

1. WPF's rise of +0.6314 decades over the record at (1, D_A) splits exactly into: the record's maximum node lies outside
   D^κ (−0.109) and the text's weight φ(τ₁, τ₂) replaces the evaluator's φ(u, v) (+0.090), both WPF's findings; PORT-B's
   choices and letter-free parts at the nodes (+0.358); PORT-B's face tables (+0.047); the query's cells (+0.245).
2. The +0.358 is all first order: the first-order family (PORT-B reuses its zeroth-order forms with ℓ_γ = 0; the
   evaluator has its own forms and L per face) +0.217, the coarse 𝔷′/𝔯_♯ table +0.105, 𝔲₁'s single s_u +0.034. 𝔲₀, t,
   the zeroth-order forms, 𝔥 and 𝔤₁ move W by at most 10⁻⁴, because 𝔨_rec leads at the W node.
3. Every evaluator choice is admissible under chapter 87, so none of them makes the record too low. WPF's two findings
   stand: the out-of-domain node puts the record 0.109 too high, and the evaluator's φ puts it 0.090 too low.
4. The lowest proved W is **11.591370 at WPF's leaf** (+0.2943 over the record, −0.3371 against WPF) and **11.588716 at
   RC7cr's rule-row leaf** (+0.2949 over its record). It comes from new admissible choices, each proved, behind a switch
   and selftested, and W settles there: the point floor is within 0.002 and refinement stops after four rounds.
5. With the evaluator's rates (FLOAT), the (1, D_A) pins become (−20.76, −20.91) against WPF's (−21.09, −21.24). The
   (2,1) margin is 0.97 (0.70 after R-PHI-C; 0.65 and 0.38 with WPE's depth-2 cost) and RC7cr's margin 0.49 (0.22 after
   the allowance). (2, D_A)'s +0.86 has the same anatomy.

**The decomposition** (signed shift of W, record → WPF's proved W; nodal steps FLOAT, the ends exact):

| choice or step | (1, D_A) | (2, D_A) |
|---|---|---|
| record's maximum node outside D^κ | −0.109176 | 0 |
| text φ(τ₁, τ₂) for the evaluator's φ(u, v) | +0.090431 | +0.065246 |
| first-order family: zeroth-order forms, ℓ_γ = 0 (PORT-B) for its own forms with L (evaluator) | +0.217010 | +0.324975 |
| first-order letter-free parts: the coarse 𝔷′, 𝔯_♯ table for the evaluator's | +0.104688 | +0.080542 |
| 𝔲₁: one s_u for the pointwise optimum | +0.033695 | +0.081901 |
| z coefficients in 𝔨_rec | +0.004630 | +0.012967 |
| K_rec^r at 𝔥 = 2·10⁻⁴ for the evaluator's K(υ) at HMAX; u1n | −0.001990 | −0.001666 |
| zeroth order: 𝔲₀ rule, 𝔶₀^h and t, forms, ingredients | +0.000131 | +0.000259 |
| 𝔤₁ (text 1 + 2𝔰_♭ for G1X = 1.02): on W / on 𝔤₁C_S^h | 0 / −0.0084 | 0 / −0.0086 |
| PORT-B's face tables over its cover | +0.046912 | +0.069357 |
| the cell part: WPF's query cells | +0.245077 | +0.231135 |
| **total** | **+0.631409** | **+0.864715** |

**Admissibility.** 𝔲₀, 𝔲₁, both families of face forms, 𝔶₀^h and t, 𝔥 = HMAX ≥ 𝔰₁, and G1X ≥ 𝔤₁ are admissible
choices of the evaluator (the last two conservative), and each can be made per cell in a proved evaluation through a
rule with a proved cell enclosure. The evaluator's 𝔰₁ misses the 𝔵 condition by 10⁻¹⁸ to 10⁻¹⁶ (WPH's F1), which is
below 10⁻¹⁵ decades on W. Its weight φ(u, v) (record 0.090 too low at the nodes) and its out-of-domain maximum node
(0.109 too high) are WPF's findings, not choices.

**Costs.** One leaf from nothing takes about 2,250 CPU-s: the evaluator dump 119, the base build 248, O2 on 9,817 cover
cells 837, the ζ₀ cover build 356, and the final run 691. A second leaf adds 673. Peak memory is 1,043 MB (the
evaluator) and 792 MB in the proved runs.
