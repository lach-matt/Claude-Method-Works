## 6. What is not proved here, and why

### 6.1 The relative index theorem in the index-0 part of prop:iv6-1-1

Steps (i) and (iii) of the index-0 argument (lines 2408–2424) move the b-weight at r = 0 of the map (eq:iv6-1-1) on one
sector. They read the change of index off [Mel93, Theorem 6.5], which is quoted in Appendix A as thm:std-relative-index.

The quoted theorem is stated for b-elliptic operators on a compact manifold with boundary. The operator here is b at
r = 0 and scattering, with radial points, at r = ∞. So the theorem does not apply as quoted, and "[Hin26a, p. 91]" does
not close the gap.

The claim is true, by the standard localisation argument, and a proof needs about a page. Write D := {u ∈ 𝒳_(β₁) :
Pu ∈ 𝒴_β} for β₁ < β, both weights free of roots.

1. Elements of D expand near r = 0, modulo 𝒳_β, in the formal solutions of the normal operator with exponents in the
   strip. This is the Mellin contour shift of lem:i-c-2-3 and lem:i-c-2-7, with the residues kept.
2. Each formal solution, cut off near r = 0, lies in D.
3. So dim D/𝒳_β is the number of roots in the strip, with multiplicity, and ind(P|_D) = ind(P|_(𝒳_β)) + dim D/𝒳_β.
4. Finally, ind(P|_D) = ind(P|_(𝒳_(β₁))), because the range of P on D is that on 𝒳_(β₁) intersected with 𝒴_β, which is
   dense in 𝒴_(β₁).

Step 1 needs the multiplicity count for the matrix indicial polynomials of the sectors, which is not written anywhere in
the paper. This is a published theorem applied beyond its stated hypotheses, not a preprint step, so it is classified
(c) and left open here; the step is being proved separately (proofs/P-RI.md), and this file keeps its marker. As the
reader of this file notes, the multiplicity count may be short: at a root z of a sector's regular matrix indicial
polynomial, Melrose's rank_j(z) is the order of vanishing of its determinant at z (the sum of the partial multiplicities,
by the Smith form), and those determinants are the P_l and p_(v) of prop:np-10-12, whose roots lem:iv4-1-3 (a) counts.

### 6.2 The calculus facts (G1)

These are listed in section 2 as (a-G1) and are left to P-G1, whose texts C33-1 to C33-20 they are:
[Hin26a, §2.3] ×3, [Hin26a, p. 45], [Hin26a, (5.44)–(5.46)], [Hin23d], [Shu92] and [Hin26d] in prop:np-10-65-a.

### 6.3 Details the texts leave at the chapter's own level

- **The h^(1/2) iteration** (T41) enlarges supports by a fixed small amount, using "positivity persists by continuity".
  Each positivity used is strict on a compact set, so this holds; it is not quantified further.

