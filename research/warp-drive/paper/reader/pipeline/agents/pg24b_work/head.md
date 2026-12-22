# P-G24b: the remaining preprint steps of chapter 33, stated and proved

Proof file for the coordinator. Nothing in `chapters/` or `crosswalk/` was edited. The placement texts below were applied
to a scratch copy of the tree and checked there (section 7). Every old text is copied from
`chapters/33-s14-constraint-damping.md` at HEAD (the chapter last changed at the P-ADM merge, 54350a5d), md5
147ca1624e75c280f86908a0aa499824. That file includes the F2-G24 fix round and the P-LB, P-T49 and P-ADM merges, so it is not
the file at 003371f6. Each old text occurs exactly once, and no two old texts overlap; both facts were checked by a
script. The line numbers given are those of that file.

## 1. Summary

- **Classification.** Chapter 33 has 248 bracketed citations: [Hin26a] 208, [Hin26] 29, [Hin26c] 4,
  [Hin23d] 2, [Hin26d] 3 (published), [Mel93] 1 (a book), [Shu92] 1 (published). Section 2 classifies every one.
  - (a): about 60 uses are steps used and not proved.
  - (a-G1): 9 sites belong to the semiclassical 3b-calculus, which P-G1 treats.
  - (c): one is a published theorem quoted in Appendix A but applied outside the hypotheses quoted there, the relative
    index theorem. This file does not prove it; see section 6.
  - (b): everything else is attribution, or a name for a statement the paper itself states and proves.
- **What is proved here.** Every (a) outside G1 now has a statement and proof in the paper's notation. The texts are
  T1–T45 in section 5. They give four new results with explicit constants:
  - lem:iv5-2-symbols: the commutator symbol of a product commutant. It defines the b_0, b_R, e, f, … that sec:iv5-2 to
    sec:iv5-5 and thm:iv6-2-1 took from [Hin26a, (5.39)–(5.43), (5.54), (5.57), (5.60), (B.38)].
  - lem:iv5-6-transport: the damping term as a transport term, which replaces [Hin26a, (5.77)].
  - lem:iv5-6-core: the energy estimate with damping, with explicit λ_* and C_*. It replaces [Hin26a, (5.70)–(5.78)].
  - A new proof of prop:iv5-6-1, all four estimates and (eq:iv5-6-1), from lem:iv5-6-core. It holds for every
    h ∈ (0, 1].
- **Further replacements.**
  - prop:iv6-1-1. The estimate (B.20), the dual estimate (B.28), the shift (B.24)–(B.25), the complex-σ decomposition
    (B.29) and pp. 89–90 are replaced by the boundary-face estimates of chapter 20 and the proof of thm:i-c-4-3 of
    chapter 22, with explicit thresholds. The dual estimate is now displayed.
  - thm:iv6-2-1. (B.34)–(B.41) are displayed or defined.
  - prop:iv5-1-3. (5.28) and (5.30) are displayed.
  - thm:iv5-7-3 (b). The classical Cauchy theory "[Hin26a, p. 42]" is replaced by Appendix A (BGP).
  - lem:iv5-0-2 (c) and def:iv5-0-1. Two small citations are replaced by their one-line proofs.
- **def:iv6-0-2.**
  - The definition now says what is asked at complex σ: only the condition at R_out.
  - It now defines admissibility at every real σ₀ ≠ 0.
  - It defines "admissible on a set" with chapter 20's convention: the orders used at complex σ are those for Re σ.
  - Every use was checked (section 4).
- **One statement needs a correction, which the coordinator should put to the author.** The second estimate of
  prop:iv5-6-1 (1) is false as stated ("without support condition"). It needs ω supported at Σ^♯. A counterexample is
  in section 3. Its only use, prop:iv5-7-2 (x), applies it to such ω, so nothing downstream changes. T19 adds the
  hypothesis.
- **Two harmless adjustments, flagged.**
  - T3 adds δ_r < 1/5 to lem:iv5-0-5. Every condition there survives a decrease of δ_r.
  - T8 takes χ_K in prop:iv5-3-1 supported in [0, 2δ_r) and positive there (section 5, the convention of T4), rather
    than ending at (3/2)δ_r, so that b_0 is elliptic on the whole of WF′(B_0) as stated. T8 also widens χ_sf from
    [0, 3/2) to [0, 2), and T11 inherits this. Its derivative stays inside the interval where lem:iv5-0-5 (6) applies, because
    2δ_r < 2/5 < v(1 − δ_sf).

