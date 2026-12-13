## 7. What is left

In order of what each is worth, by the measurements above (nodal figures FLOAT):

1. **The first-order family with L per face.** At W the corner's 𝔨_rec is 96 % K_rec^r C₁^Γ, and C₁^Γ uses PORT-B's
   zeroth-order forms with ℓ_γ = 0. The evaluator's L per face alone is −0.069 at the nodes, its forms with L −0.147
   (§2.3); lem:tl5-hfj-face (b) admits a separate first-order family with non-constant forms at the cost 6ℓ_γ. Not
   in the proved code: it needs the first-order face table with L in its cost term, a scan over L per piece, and a
   selftest; a run would cost about what SEL1's scan costs (~100 CPU-s).
2. **ζ₁ from the order-2 ingredients.** The present ζ₁ was made from the evaluator's float letter-free parts; it lowers
   the corner (−0.033 on 𝔨_rec) and raises the node floor (+0.064). One made from the O2 enclosures in use (wdmkz with
   the O2 values) is a few CPU-seconds plus a rerun (~700 CPU-s).
3. **K_rec^r.** PORT-B's K_rec^r is one number for D^κ; enclosed per cover cell by its own lemma's ingredients it would
   lower the C₁^Γ factor directly. Not measured.
4. **The order-2 enclosures over the whole cover and on the query cells.** O2 covers the 9,817 cover cells with
   τ₁ ≥ u* − 0.15 (837 CPU-s); the rest keep the table, which is valid but does not set W. All 24,921 cells would cost
   about 2,100 CPU-s; on the query cells (`covq`) it gave −0.0045 for 317 CPU-s.
5. **A refinement aimed at the query's maximum.** refine_ent stops after four rounds because its target (the largest
   weighted piece bound) is not the query's corner; a refinement of the cover cells under the top query cells is
   worth at most the gap to the point floor (0.002).
6. **𝔥 → the leaf's 𝔰₁.** Admissible, worth ~5·10⁻⁵ decades on K_rec^r: not worth a new table.
7. **(1, D*) and (2, D*), and the proved choices at (2, D_A).** §6 measures (2, D_A)'s node part and its query; the
   new choices (O2, ζ₀) were run at (1, D_A) only. At (2, D_A) O2 needs about 1,950 CPU-s (22,893 cells within 0.02 of
   u*), and ζ₀ a rebuild of its zeta file (wdzeta.make_zeta0 is fixed to (1, D_A)'s node file and μ).
8. **The targets with W lowered, through H.** §5.5 applies WPH's relation; a rerun of WPH's `wnorm.py` with the lowest W
   (and with WPE's rates, at the leaf WPE's rule picks) would replace the relation by H's own numbers.
