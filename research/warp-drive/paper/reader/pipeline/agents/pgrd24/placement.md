### Placement

This part, the comparison and the crosswalk rows below are instructions and notes for merging; they are not chapter
text. Old texts are quoted exactly from chapters/87-ten-l5.md at HEAD dc40126f (the chapter 10,466 lines, md5 bc1425dd;
bcf1825e, the head when this was finished, changes STATUS.md only), where sec:tl5-hftheta (P-GRD23, the reader's fixed
copy, md5 f1ecd35c) is merged as Section 57.37 at 87:9644–9896 and sec:tl5-hfxi (P-RIG0, with lem:tl5-hfxi-theta of
P-XITH as Lemma 57.305 and rem:tl5-hfxi-what as Remark 57.306) as Section 57.38 at 87:9897–10466, which ends the
chapter. Lines 87:1–9641 are those of 2a368a83 and 56924576, which SCOPE-D cites. proofs/P-GRD21.md (sec:tl5-hfchi) is
not merged and is not used. Line numbers serve only to find the place.

*1. Where the section goes.* The section above, from its heading (label sec:tl5-hfpi) through the last line of
[[rem:tl5-hfpi-what]], is inserted at the end of [[ch:ten-l5]], after the last line of [[rem:tl5-hfxi-what]], the
closing remark of sec:tl5-hfxi (line 10467 once item 2 is applied), with one blank line before it, as a sibling "###"
section. No number already printed changes. Of the two places the order allows this is the one chosen; the other,
between rem:tl5-hftheta-what and sec:tl5-hfxi, and why not, are in item 4, and a section of P-RES2 merged first at the
end of the chapter is item 5.

*2. The last sentence of [[rem:tl5-hfxi-what]] (87:10465–10466).* Old:

its budget δ^Ξ, and δ_w ≤ δ^Ξ is then a condition on the data on N and on the background there, which (b) reduces to
bounds of Ψ_I, D̂Ψ_I and H on N. None of these statements changes a constant or a closing condition.

New (one line added, of 115 characters, 107 resolved; the two old lines are unchanged):

its budget δ^Ξ, and δ_w ≤ δ^Ξ is then a condition on the data on N and on the background there, which (b) reduces to
bounds of Ψ_I, D̂Ψ_I and H on N. None of these statements changes a constant or a closing condition.
[[sec:tl5-hfpi]] sharpens the first-order step and the directional constants ([[thm:tl5-hfpi4]], [[thm:tl5-hfpi]]).

*3. Nothing else changes.* No earlier text is edited: the sites listed in the Comparison keep their texts, and the new
constants are defined in lem:tl5-hfpi-dir, lem:tl5-hfpi-column, lem:tl5-hfpi-words, lem:tl5-hfpi-c1 and
def:tl5-hfpi-constants by reference to them. Merged at HEAD dc40126f the section is Section 57.39, with Lemmas
57.307–57.311 (transport, dir, column, words, c1), Definition 57.312, Theorems 57.313 (thm:tl5-hfpi4) and 57.314
(thm:tl5-hfpi), Remark 57.315 and the displays (57.219)–(57.226), after (57.216)–(57.218) of sec:tl5-hfxi; the chapter
has 10,871 lines, the section 403 of them, at 87:10469–10871.

*4. The place, and the other one.* The chapter is in the order of the merges, not of the dependences: sec:tl5-hfxi
speaks of round 22's theorems and, since lem:tl5-hfxi-theta, of round 23's, and follows round 23's section. At the end,
after lem:tl5-hfxi-theta, the last sentences of [[rem:tl5-hfpi-what]], which say how lem:tl5-hfxi-theta carries over to
thm:tl5-hfpi4 and thm:tl5-hfpi, refer back to it; no number already printed moves; and the two merged pointer lines stay
where they are. The cost is that a reader of thm:tl5-hfpi4 and thm:tl5-hfpi passes over Section 57.38 (570 lines) to the
theorems they extend, which they name by label. Placed instead between the pointer lines that end rem:tl5-hftheta-what
(87:9894–9895) and the heading of sec:tl5-hfxi (87:9897), the section would be Section 57.38, with Lemmas 57.298–57.302,
Definition 57.303, Theorems 57.304 and 57.305, Remark 57.306 and displays (57.216)–(57.223); sec:tl5-hfxi would become
Section 57.39, with Lemma 57.307, Definition 57.308, Lemmas 57.309–57.314 (lem:tl5-hfxi-theta 57.314), Remark 57.315 and
displays (57.224)–(57.226), its heading moving from 87:9897 to 87:10302; the pointer line of item 2 would replace the
two lines that end rem:tl5-hftheta-what, those two lines, the pointer to sec:tl5-hfxi and lem:tl5-hfxi-theta, would move
to the end of rem:tl5-hfpi-what, and the references of rem:tl5-hfpi-what to lem:tl5-hfxi-theta would point forward. The
crosswalk rows cite the proofs files, not the chapter, and would not change.

*5. Order and re-basing.* The section is built on round 23's theorems as merged at bd323cdc, thm:tl5-hftheta4 and
thm:tl5-hftheta: its constants are those with index Θ with the first-order constants and 𝔨₁ replaced, and its lemmas use
lem:tl5-hftheta-small, lem:tl5-hftheta-rec, eq:tl5-hftheta-s1 and def:tl5-hftheta-constants by label. The changes of the
fixed copy (R-P-GRD23) touch nothing it uses: lem:tl5-hftheta-small enters only for bounds (the proof of
lem:tl5-hfpi-words, through lem:tl5-hfpsi-nl, and the proofs of the theorems), never for the comparisons it now excepts;
lem:tl5-hftheta-rec enters in its form with k₁^(D,r) and k₁^r, which the fixed copy states (87:9759); the index-Θ forms
of 𝔩_D^ψ(𝔚) and 𝔩_J^ψ(𝔚) in def:tl5-hfpi-constants, k₁^(D,r) on the nonlinear part of the first among them, are those of
def:tl5-hftheta-constants (87:9786–9788); and the comparison with the constants with index Θ is at the same 𝔰₁, through
min(𝔟_o, 𝔟_Π) ≤ 𝔟_o, s_Π ≤ |∂_γ| and 𝔨_γ ≤ 𝔨₁ alone, with no property of 𝔵^z. P-RES2 is merged before this section. If
it adds a section after sec:tl5-hfxi, this section goes after that one instead, the pointer line of item 2, unchanged,
is appended to that section's closing remark in place of rem:tl5-hfxi-what, and the numbers of item 3 rise by its
counts; if it edits earlier sections only, only the line numbers here move. The residual enters this section only
through ϱ(p), as P_C and C_(1,ϱ) (the bound k₂^z ϱ(p) of 87:6923–6924, in the proof of lem:tl5-hfpi-words), as in round
23, so a sharper conversion of the residual into ϱ passes through unchanged. If P-RES2 changes a statement this section
uses by label, the section is re-based on it. The last sentences of [[rem:tl5-hfpi-what]] cite lem:tl5-hfxi-theta, its
parts (a) and (c) and items (iii) and (iv) of its proof (87:10281–10442, (iii) and (iv) at 87:10350–10362); if these
change, so do those sentences.
