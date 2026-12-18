### Placement

Each item names the place, the old text and the new text, as lines of the chapter source. Line numbers are those of the
current sources and serve only to find the place.

*1. Block A1, chapter 81.* The text of Block A1 from "In the coordinates (z, y) of [[lem:class-leaf]] near a point p" to
the end of the proof of [[lem:class-leaf-tame]] (without the heading "Block A1" and its first paragraph) is inserted in
[[sec:class-planar-shear]] after [[rem:class-leaf-numerics]], whose last line is "0.146 and 2.91. No proof uses these
observations." (line 1363), and before the heading of [[sec:class-axes-stability]] (line 1365), with one blank line
before and after. It defines lem:class-leaf-arc, eq:class-leaf-arc and lem:class-leaf-tame.

*2. Block A2, chapter 81.* The text of Block A2 from "*Space-time norms.*" to the end of [[rem:class-kato-memory]] is
inserted in [[sec:class-kato]] after [[rem:class-kato-model]], whose last line is "proof uses these observations." (line
875), and before the heading of [[sec:class-off-axes]] (line 877), with the first paragraph of Block A2 (from "It solves
[[eq:class-kato-system]] when") kept as its opening paragraph, without the words "The text of this block goes into
[[sec:class-kato]] after [[rem:class-kato-model]]." It defines eq:class-trace, lem:class-mixed-product,
lem:class-kato-history, thm:class-kato-memory and rem:class-kato-memory.

*3. Block B, chapter 83.* The section of Block B, from its heading "### Further dust families at the axes {#sec:loc-t5}"
to the end of [[rem:loc-t5-scope]] (without the line "### Block B. …" and its paragraph), is inserted as a new section
of [[ch:localised-data]] immediately after the section on perturbations that reach the axes (the section of the
development whose results this section cites as [[pending:t3-setting]] and its companions) and before the section on
large data at the axes, if that is placed after it; in any case after [[sec:loc-cone-proof]] and before [[sec:loc-kid]].
This section extends the preceding one to further families and is cited by nothing that the large-data section needs; it
precedes that section because it rests on the same small-data construction. It defines sec:loc-t5, sec:loc-t5-families,
def:loc-t5-family, lem:loc-t5-dichotomy, lem:loc-t5-tubes, lem:loc-t5-jets, sec:loc-t5-times, eq:loc-t5-times,
lem:loc-t5-times, lem:loc-t5-faces, sec:loc-t5-system, lem:loc-t5-forcing, lem:loc-t5-residual, lem:loc-t5-existence,
sec:loc-t5-dependence, lem:loc-t5-energy, lem:loc-t5-past, lem:loc-t5-constraints, sec:loc-t5-theorem,
lem:loc-t5-uniqueness, thm:loc-t5, prop:loc-t5-cut and rem:loc-t5-scope. Wherever the section says "the preceding
section", the coordinator replaces the words by [[sec:…]] of that section once its key is fixed, and each
[[pending:t3-…]] marker by the label of the result named in the report.

*4. Chapter 83, the paragraph after [[prop:loc-cones]] (the loss sentence).* The cones development (item 4 of its
Placement) ends this paragraph with the sentences "For cone data that carry dust and are not small, and for data whose
perturbation reaches an axis, no development is asserted by [[thm:loc-cone-development]] ([[rem:loc-cone-scope]]). No
result of the other chapters uses these developments.", and the section on perturbations that reach the axes shortens
that list of excluded cases. Old: those closing sentences, in the form in which the earlier sections leave them. New:

For cone data that carry dust and are not small, no development on the whole rectangle is asserted. Further dust
families are admitted at the points where a cone meets an axis when they cross that cone there and carry no density near
the corner circles of the axes ([[thm:loc-t5]]); for a family that carries density where it is tangent to a cone
along an axis generator, a development is asserted only on regions that avoid that axis near the points concerned
([[prop:loc-t5-cut]], [[rem:loc-t5-scope]]). Densities that are only bounded, or are measures, are not covered. No
result of the other chapters uses these developments.

If the earlier sections keep further cases in that list (large data on a neighbourhood of the cones, say), they stay;
only the case of non-adapted families at the points where a face meets an axis is replaced by the sentence on further
families above.

*5. Chapter 81, [[rem:class-scope]], its last two lines (lines 1670–1671).* Old:

polarisation of the waves for a non-radial family, and the limits that carry massless Vlasov matter are taken up in
[[ch:vlasov]].

New:

polarisation of the waves for a non-radial family, and the limits that carry massless Vlasov matter are taken up in
[[ch:vlasov]]. For the characteristic problem the same alternative at an axis, gradient a multiple of dv or of du,
decides whether a further family crosses a cone at its axis generator or is tangent to it ([[lem:loc-t5-dichotomy]]).

*6. The section on perturbations that reach the axes (its clause on further families).* Every further family is tangent
to one cone along the axis generator through a corner circle ([[lem:loc-t5-dichotomy]]), where the jets of its phase on
that cone are not determined. That section's further families must therefore be carried only near the tubes of their
densities, by cut-offs ξ_A as in the paragraph before [[lem:loc-t5-jets]], whatever their densities near the axes; its
statement and its system should say so, and [[rem:loc-t5-scope]] (iii) records it. If that section also carries the
closures of the adapted families on the slices of τ0 with the time τ0, nothing else in it changes: [[sec:loc-t5-system]]
only adds the bend of τ and the further families' closure times.

*7. Chapter 83, opening paragraph, chapter 03 "More families", chapter 90.* No change is required by this section beyond
those of the earlier sections; where those sentences list the cases not covered, the case "non-adapted families that
cross a face where it meets an axis" becomes "further families that carry density where they are tangent to a cone at an
axis" ([[thm:loc-t5]], [[prop:loc-t5-cut]]).

*8. Appendix A.* No new entry. The proofs use [[thm:std-bh-embedding]], [[thm:std-bh17-embedding]], [[thm:std-gn-moser]]
and [[cor:std-moser-product]], already there, and no other published result.

### Crosswalk rows

New rows, one per label, in chapter order, each given as its four fields (label; source; source_name; note), to be
written with tab separators. The source is "P-CIVP5" with the line of the label in this file.

For crosswalk/81-class-system.tsv, after the row of rem:class-kato-model:

Row 1. eq:class-trace; P-CIVP5:125; P-CIVP5 Block A2, display; trace of a space-time Sobolev function on the slices; the
extension E_b beyond b.
Row 2. lem:class-mixed-product; P-CIVP5:137; P-CIVP5 Block A2, Lemma (Products at one time); new: H^σ1 · H^σ2 ⊂ H^σ on
unit cubes; time derivatives of compositions.
Row 3. lem:class-kato-history; P-CIVP5:161; P-CIVP5 Block A2, Lemma (The linear problem with forcing in a space-time
space and a history); new: the linear step of GN-T5 §2.6 written in full; history matched at t1.
Row 4. thm:class-kato-memory; P-CIVP5:211; P-CIVP5 Block A2, Theorem (Kato's iteration with memory); new: GN-T5
condition C1, integrated hypotheses (M0)–(M2), (M1′) in place of (F1)–(F2); S-T5 §4.3 M4 step 3 (contraction on each
slice) not used.
Row 5. rem:class-kato-memory; P-CIVP5:274; P-CIVP5 Block A2, Remark (Why the hypotheses are integrated); GN-T5 §2.4
mechanism stated without the model; no proof uses it.

For crosswalk/81-class-system.tsv, after the row of rem:class-leaf-numerics:

Row 6. lem:class-leaf-arc; P-CIVP5:18; P-CIVP5 Block A1, Lemma (Two states compared along one arc); new: GN-T5
conditions C2 and C7 (§6.2), one-sided, on arc-closed sets, by the Volterra form and the Hardy average; implies GN-T3
T3-2(b) at order 0.
Row 7. eq:class-leaf-arc; P-CIVP5:27; P-CIVP5 Block A1, display; pointwise one-sided bound.
Row 8. lem:class-leaf-tame; P-CIVP5:82; P-CIVP5 Block A1, Lemma (The planar shear on the ball 𝔅′); new: GN-T5 §2.2
lighter form of lem:class-leaf-differences (a), bound linear in 𝒩_k on the ball 𝔅′.

For crosswalk/83-localised-data.tsv, after the rows of the section on perturbations that reach the axes:

Row 9. sec:loc-t5; P-CIVP5:288; P-CIVP5 Block B, section heading; Tier 5 (S-T5, GN-T5): Route M for crossing families;
statement W for tangent families.
Row 10. sec:loc-t5-families; P-CIVP5:316; P-CIVP5 Block B, subsection; families and their type at an axis.
Row 11. def:loc-t5-family; P-CIVP5:318; P-CIVP5 Block B, Definition (Further families); S-T5 §1.2; GN-T5 C3 as (F-a);
(H×) follows from (F-b); corner condition (F-c).
Row 12. lem:loc-t5-dichotomy; P-CIVP5:335; P-CIVP5 Block B, Lemma (Crossing and tangency at the axes); S-T5 §1.2
dichotomy (crossing/grazing).
Row 13. lem:loc-t5-tubes; P-CIVP5:353; P-CIVP5 Block B, Lemma (The tubes avoid the tangency sets); GN-T5 §1.3 (C3),
proved by continuous dependence.
Row 14. lem:loc-t5-jets; P-CIVP5:385; P-CIVP5 Block B, Lemma (Cone data and jets with further families); S-T5 M0 with
GN-T5 C4; sources of the cone constraints; transverse jets on the crossing sets.
Row 15. sec:loc-t5-times; P-CIVP5:417; P-CIVP5 Block B, subsection; closure times.
Row 16. eq:loc-t5-times; P-CIVP5:432; P-CIVP5 Block B, display; t_A := τ0 − χ g_A, τ := τ0 + K ρ² χ (GN-T5 §1.1).
Row 17. lem:loc-t5-times; P-CIVP5:436; P-CIVP5 Block B, Lemma (The closure times and the evolution time); S-T5 M1 as
built in GN-T5 §1.1, (a)–(d) proved.
Row 18. lem:loc-t5-faces; P-CIVP5:466; P-CIVP5 Block B, Lemma (The face sections are leaves of each family); S-T5 M2 by
the leaf criterion of Tier 3 (GN-T3 §1.2).
Row 19. sec:loc-t5-system; P-CIVP5:482; P-CIVP5 Block B, subsection; the system with memory; closures per family on the
slices of t_A; ξ_A.
Row 20. lem:loc-t5-forcing; P-CIVP5:501; P-CIVP5 Block B, Lemma (The forcing term); S-T5 M4 hypotheses verified:
(M0)–(M2), (M1′) by coarea (Fubini) over the t_A-foliation.
Row 21. lem:loc-t5-residual; P-CIVP5:530; P-CIVP5 Block B, Lemma (The forcing term is smooth across the faces); S-T5 M6
/ GN-T5 §3 (GN-M3), written in full in the t_A-slicing.
Row 22. lem:loc-t5-existence; P-CIVP5:564; P-CIVP5 Block B, Lemma (Existence on space-time); thm:class-kato-memory (b).
Row 23. sec:loc-t5-dependence; P-CIVP5:574; P-CIVP5 Block B, subsection; dependence on the past and constraints.
Row 24. lem:loc-t5-energy; P-CIVP5:576; P-CIVP5 Block B, Lemma (Energy on a region with memory); integrated Gronwall
(GN-T5 §2.6, where M5 enters).
Row 25. lem:loc-t5-past; P-CIVP5:585; P-CIVP5 Block B, Lemma (The past of the faces); S-T5 M5 (P) with GN-T5 C7:
one-sided bound, closure under the arcs of Û only.
Row 26. lem:loc-t5-constraints; P-CIVP5:603; P-CIVP5 Block B, Lemma (The constraints); S-T5 M5 (F) on the slice-triangle
of the bent time (GN-T3 §4.2), tubes from 𝒦_A″.
Row 27. sec:loc-t5-theorem; P-CIVP5:640; P-CIVP5 Block B, subsection; uniqueness, theorem, statement W.
Row 28. lem:loc-t5-uniqueness; P-CIVP5:642; P-CIVP5 Block B, Lemma (Dependence on the past faces); S-T5 M7 / GN-T5 §4
(C5): rectangles with past faces in the cones, by exhaustion with triangles.
Row 29. thm:loc-t5; P-CIVP5:672; P-CIVP5 Block B, Theorem (Development with further families at the axes); S-T5 M8;
class C^(k−3), smoothness not proved.
Row 30. prop:loc-t5-cut; P-CIVP5:712; P-CIVP5 Block B, Proposition (Families tangent to a cone: a development off the
axes concerned); statement W of S-T5 §4.4 with GN-T5 W1–W4; N closed under the generators.
Row 31. rem:loc-t5-scope; P-CIVP5:745; P-CIVP5 Block B, Remark (What the theorem does not give); grazing families open
(S-T5 §5.1); Tier 3 family clause (C4); Route S; regularity.
