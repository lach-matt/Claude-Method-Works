### Placement

Each item names the place, the old text and the new text. Old and new texts are given as lines of the chapter sources,
unindented except where the chapter indents them, each preceded by a line ending "Old:" or "New:". Line numbers are those
of the current chapter sources and of proofs/P-CIVP.md and proofs/P-CIVP2.md, and serve only to find the place. The
section of Block B follows the Tier 3 section ([[pending:tier3-section]]), which is being written; where that section,
Tier 1 or Tier 2 changes a text listed below, the coordinator merges the new texts.

*1. Block A, [[ch:class-system]].* The text of Block A from the statement of [[lem:class-leaf-reference]] through the end
of its proof (without the heading "Block A" and its first paragraph) is inserted in [[sec:class-planar-shear]]
immediately after [[rem:class-leaf-numerics]], whose last line ends "0.146 and 2.91. No proof uses these observations."
(line 1363), and before the heading "### Cauchy stability with the dusts at the axes {#sec:class-axes-stability}" (line
1365), with one blank line before and one after. It defines lem:class-leaf-reference, eq:class-leaf-lipschitz and
eq:class-leaf-wise.

*2. [[ch:class-system]], [[lem:class-leaf-differences]], the definition of H_L (lines 1326–1328).* The subspace TΣ_L in
H_L[Θ_A] must be fixed by the state, as [[lem:class-volterra]] takes H as a function of position. The Tier 3 section may
ask for the same clause; one copy is kept. Old:

be the graphs z = h(r) through the points of the axis near that point, each solving [[eq:class-leaf-volterra]] with
H_L := H_L[Θ_A], the formula of step (1) of [[lem:class-planar-shear]] with Θ_A in place of Θ and the spatial part of
p_A in place of ∇_Σ u; they exist and are unique by [[lem:class-volterra]], and for U near ů they are C¹-close to the

New:

be the graphs z = h(r) through the points of the axis near that point, each solving [[eq:class-leaf-volterra]] with
H_L := H_L[Θ_A], the formula of step (1) of [[lem:class-planar-shear]] with Θ_A in place of Θ, the spatial part of p_A
in place of ∇_Σ u and, for TΣ_L there, the γ3-orthogonal complement in TM3 of the spatial part of p_A, so that
H_L[Θ_A] is a function of position; they exist and are unique by [[lem:class-volterra]], and for U near ů they are
C¹-close to the

*3. Block B, [[ch:localised-data]].* The section of Block B, from its heading through the end of [[rem:civp-axes-scope]],
is inserted as a new section after the Tier 3 section, which follows [[sec:civp-large]], and before the heading "### The
static Killing field and the charge {#sec:loc-kid}" (line 602 of the current chapter), with one blank line before and one
after. Its heading line is the first line of Block B after the heading "Block B". It defines sec:civp-axes,
sec:civp-axes-data, eq:civp-axes-form, def:civp-axes-data, eq:civp-axes-raychaudhuri, sec:civp-axes-jets,
lem:civp-axes-principal, eq:civp-axes-principal, lem:civp-axes-jets, lem:civp-axes-extension, prop:civp-axes-formal,
sec:civp-axes-corner, prop:civp-axes-corner, eq:civp-axes-modified, sec:civp-axes-unique, prop:civp-axes-unique,
cor:civp-axes-maximal, sec:civp-axes-faces, prop:civp-axes-faces, rem:civp-axes-riccati, sec:civp-axes-criterion,
prop:civp-axes-criterion, sec:civp-axes-theorem, lem:civp-axes-free-data, thm:civp-axes, cor:civp-axes-cones,
cor:civp-axes-perturbations and rem:civp-axes-scope, none of which is defined elsewhere. The prefix may be changed to
loc- without other changes.

*4. [[ch:localised-data]], the paragraph after [[prop:loc-cones]], its last sentence, as Tier 2's item 3 writes it
(proofs/P-CIVP2.md, lines 694–695).* Old:

the solution. No development is asserted for cone data that differ from the background's near an axis, for data of
finite regularity or for densities that are not smooth, and no other result of this paper uses these developments.

New:

the solution. For cone data of any size that reach the axes, with or without dust, a development in the gauge on a
neighbourhood of the two cones, unique in the gauge, and a maximal development with a continuation criterion are given
by [[thm:civp-axes]], provided the cones do not focus ([[cor:civp-axes-cones]]); the neighbourhood is not explicit, and a
development of the whole rectangle is not asserted ([[rem:civp-axes-scope]]). No development is asserted for data of
finite regularity or for densities that are not smooth, and no other result of this paper uses these developments.

*5. [[ch:localised-data]], its opening paragraph, as Tier 2's item 2 writes it.* After the parenthesis that closes with
the citation of the small-data theorem and before "On Σ_τ0 the constraints split, after Rácz", insert the sentence:

Data of any size that reach the axes have a development on a neighbourhood of the two cones, unique in the gauge, and a
maximal development, provided the cones do not focus ([[thm:civp-axes]]).

*6. [[ch:scope]], the paragraph on localised data, as Tier 2's item 4 writes its last sentence (proofs/P-CIVP2.md,
lines 720–721).* Old:

near the background's ([[thm:civp-large]], [[pending:civp-tier1-theorem]]). Developments of cone data that differ from
the background's near an axis are not established.

New:

near the background's ([[thm:civp-large]], [[pending:civp-tier1-theorem]]). For data of any size that reach the axes,
a development on a neighbourhood of the two cones, unique in the gauge, and a maximal development with a continuation
criterion exist when the cones do not focus; that neighbourhood is not explicit, and a development of the whole
rectangle is not asserted ([[thm:civp-axes]], [[rem:civp-axes-scope]]).

The citation [[pending:civp-tier1-theorem]] in the old and new texts is the one that Tier 2's wiring replaces.

*7. [[ch:theorems]], the item *More families*, as Tier 2's item 6 writes it (proofs/P-CIVP2.md, line 744).* Old:

  near the axes ([[thm:civp-large]]); and exactly localised vacuum data

New:

  near the axes ([[thm:civp-large]]); for such data of any size and reaching the axes, a development near the two
  cones, unique in the gauge, with a maximal development and a continuation criterion ([[thm:civp-axes]]); and exactly
  localised vacuum data

*8. Unchanged.* [[ch:introduction]] (its text on [[part:further]] already names the development from two null cones, as
Tier 1's item 5 writes it), [[ch:two-dusts]], [[ch:vlasov]] and [[ch:ten-l5]] need no change. [[rem:class-scope]] is not
changed: it concerns the high-frequency construction.

*9. Appendix A and the references.* No new entry. The proofs use [LY22, Theorem 1 (i)] ([[thm:std-ly-extension]]) in
[[lem:civp-axes-extension]] (a), Stein's operator ([[thm:std-sy-extension]]) in [[prop:civp-axes-corner]] and
[[prop:civp-axes-unique]], and the results of chapters 81 and 83; [[thm:std-cctw-strips]] is cited in a remark only.

### Crosswalk rows

New rows, one per label, each given as its four fields (label; source; source_name; note), to be written with tab
separators. The second field is "P-CIVP4" with the line of the label in this file.

For crosswalk/81-class-system.tsv, after the row of rem:class-leaf-numerics:

Row A1. lem:class-leaf-reference; P-CIVP4:6; P-CIVP4 Block A, Lemma (The planar shear about a reference that is not a
solution); new: K-ax of the Tier 4 scoping, parts (o), (a), (b) and the leaf-wise part (b′), no ball and no extension.
Row A2. eq:class-leaf-lipschitz; P-CIVP4:20; P-CIVP4 Block A, display; the leaves of V foliate, difference quotients in
[1/2, 3/2].
Row A3. eq:class-leaf-wise; P-CIVP4:35; P-CIVP4 Block A, display; the leaf-wise estimate, constant independent of D.

Note for the existing row lem:class-leaf-differences: H_L[Θ_A] now names TΣ_L (Placement item 2).

For crosswalk/83-localised-data.tsv, after the rows of the Tier 3 section:

Row B1. sec:civp-axes; P-CIVP4:156; P-CIVP4 Block B, section heading; Tier 4, large data reaching the axes.
Row B2. sec:civp-axes-data; P-CIVP4:177; P-CIVP4 Block B, subsection; data as tensor fields on S³.
Row B3. eq:civp-axes-form; P-CIVP4:183; P-CIVP4 Block B, display; the natural double-null form.
Row B4. def:civp-axes-data; P-CIVP4:202; P-CIVP4 Block B, Definition (Cone data through the axes); any Ω, any b on N_i,
size in C^m, κ-nondegeneracy γ ≥ κγ̊.
Row B5. eq:civp-axes-raychaudhuri; P-CIVP4:219; P-CIVP4 Block B, display; the first cone constraint for ỹ =
(μ_γ/μ_γ̊)^(1/3), regular at the axes.
Row B6. sec:civp-axes-jets; P-CIVP4:234; P-CIVP4 Block B, subsection; the derivatives across the edges.
Row B7. lem:civp-axes-principal; P-CIVP4:236; P-CIVP4 Block B, Lemma (The equations across an outgoing edge); T4-3 in
natural form: no ∂_u², block-triangular invertible ∂_v-part, affine at order one in the class.
Row B8. eq:civp-axes-principal; P-CIVP4:248; P-CIVP4 Block B, display; the ∂_v-principal part of the hierarchy.
Row B9. lem:civp-axes-jets; P-CIVP4:312; P-CIVP4 Block B, Lemma (The derivatives across the edges through the axes);
linear triangular hierarchy at all orders, corner compatibility, bounds, solutions have these jets.
Row B10. lem:civp-axes-extension; P-CIVP4:381; P-CIVP4 Block B, Lemma (Extending and normalising cone data); (a) the
extension of [LY22, Theorem 1 (i)], (b) short pieces by a Taylor polynomial and a rescaled extension of the remainder,
(c) the constraints past an end, (d) the change of angle making b = 0 on N_i.
Row B11. prop:civp-axes-formal; P-CIVP4:440; P-CIVP4 Block B, Proposition (The formal solution through the axes); Borel
about X_0, C_b independent of δ_e.
Row B12. sec:civp-axes-corner; P-CIVP4:474; P-CIVP4 Block B, subsection; the corner theorem.
Row B13. prop:civp-axes-corner; P-CIVP4:476; P-CIVP4 Block B, Proposition (Developments near a corner sphere through the
axes, without smallness); T4-2: thm:class-kato (a) about Û, initial slice T*/2 before the corner, σ depending only on
k, Λ, κ, l.
Row B14. eq:civp-axes-modified; P-CIVP4:552; P-CIVP4 Block B, display; the modified system with the axis closure and
F̃ = 1_P ξ 𝒜(Û).
Row B15. sec:civp-axes-unique; P-CIVP4:674; P-CIVP4 Block B, subsection; uniqueness and the maximal development.
Row B16. prop:civp-axes-unique; P-CIVP4:676; P-CIVP4 Block B, Proposition (Uniqueness in the gauge, without smallness);
T4-4: wave maps from the first disagreement, leaf-wise estimate near the corner, extension about the first solution
elsewhere.
Row B17. cor:civp-axes-maximal; P-CIVP4:764; P-CIVP4 Block B, Corollary (The maximal development); D_max.
Row B18. sec:civp-axes-faces; P-CIVP4:777; P-CIVP4 Block B, subsection; continuation along the generators.
Row B19. prop:civp-axes-faces; P-CIVP4:779; P-CIVP4 Block B, Proposition (Continuation along the generators); T4-5 with
(C), (E), (J), (U); no a priori estimate.
Row B20. rem:civp-axes-riccati; P-CIVP4:854; P-CIVP4 Block B, Remark; the Riccati model where bounded jets fail.
Row B21. sec:civp-axes-criterion; P-CIVP4:862; P-CIVP4 Block B, subsection; the continuation criterion.
Row B22. prop:civp-axes-criterion; P-CIVP4:864; P-CIVP4 Block B, Proposition (Continuation criterion); T4-6.
Row B23. sec:civp-axes-theorem; P-CIVP4:885; P-CIVP4 Block B, subsection; the theorem.
Row B24. lem:civp-axes-free-data; P-CIVP4:887; P-CIVP4 Block B, Lemma (Cone data from free data through the axes); the
data of prop:loc-cones and lem:loc-cone-in through the axes.
Row B25. thm:civp-axes; P-CIVP4:912; P-CIVP4 Block B, Theorem (Developments of cone data of any size through the axes);
T4 (a)–(e).
Row B26. cor:civp-axes-cones; P-CIVP4:949; P-CIVP4 Block B, Corollary (The cones of the two-dust background); the
chapter's data of any size reaching the axes, when the cones do not focus.
Row B27. cor:civp-axes-perturbations; P-CIVP4:965; P-CIVP4 Block B, Corollary (Small perturbations of a background that
is round); Corollary P, conditional on the Tier 3 theorem about a general round background.
Row B28. rem:civp-axes-scope; P-CIVP4:978; P-CIVP4 Block B, Remark (What thm:civp-axes does not give); width,
rectangle, further families, regularity, symmetry.

Notes for existing rows: the paragraph after prop:loc-cones (Placement item 4), the chapter opening (item 5); in
[[ch:scope]] the paragraph on localised data (item 6); in [[ch:theorems]] the item More families (item 7).
