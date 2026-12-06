
### Placement

This part, the comparison and the crosswalk rows below are instructions and notes for merging; they are not chapter text.
Old texts are quoted exactly from chapters/87-ten-l5.md at HEAD 453f8e61, the chapter unchanged since dc40126f, where
sec:tl5-hfxi is merged with lem:tl5-hfxi-theta (Section 57.38 at 87:9897–10466, the chapter 10,466 lines, md5
bc1425dd). Line numbers serve only to find the place.

*1. Where the section goes.* The section above, from its heading (label sec:tl5-hfphi) through the last line of
[[rem:tl5-hfphi-what]], is inserted at the end of [[ch:ten-l5]], after the last line of [[rem:tl5-hfxi-what]] (line
10467, as changed by item 2), with one blank line before it, as a sibling "###" section. No number already printed
changes.

*2. The last line of [[rem:tl5-hfxi-what]] (line 10466).* Old:

bounds of Ψ_I, D̂Ψ_I and H on N. None of these statements changes a constant or a closing condition.

New (one line added, of 121 characters, 103 after the labels resolve; the old line is unchanged):

bounds of Ψ_I, D̂Ψ_I and H on N. None of these statements changes a constant or a closing condition.
[[sec:tl5-hfphi]] bounds the Lie derivatives of the residual in the frame of its components ([[lem:tl5-hfphi-residual]]).

*3. Nothing else changes.* No earlier text is edited, and nothing in the section changes a statement of
[[sec:tl5-hfxi]]: [[lem:tl5-hfphi-residual]] (b) states that (b), (c) and (d) of [[lem:tl5-hfxi-residual]] hold with the
new numbers, by their own proofs. The section uses lem:tl5-hfxi-residual, lem:tl5-hf-residual, def:tl5-hf-frame and
def:tl5-residual, and nothing of lem:tl5-hfxi-thresholds, lem:tl5-hfxi-rates, lem:tl5-hfxi-data, lem:tl5-hfxi-choices or
lem:tl5-hfxi-theta; lem:tl5-hfxi-residual and the residual sentences of the opening of sec:tl5-hfxi and of
rem:tl5-hfxi-what are byte-identical at 453f8e61 to the text this section was written against. Merged at HEAD 453f8e61
the section is Section 57.39, with Lemmas 57.307 and 57.308, Remark 57.309 and the displays (57.219) and (57.220), and
the chapter has 10,614 lines, the section at 87:10469–10614. If another section is merged after sec:tl5-hfxi first, this
one comes after it: the pointer line of item 2 then goes after the last line of that section's last remark, and these
numbers shift by its count; nothing in this section refers to it.

*4. The Θ theorems.* The sharpening is not stated for the ψ theorems alone. Like lem:tl5-hfxi-residual, which the
opening of sec:tl5-hfxi lists among the facts concerning objects common to all the theorems, it bounds the error
𝒮[s_N[2R̂ic]] and the number ϱ of lem:tl5-hf-linfty, and the section's opening says that it serves thm:tl5-hfpsi4,
thm:tl5-hfpsi, thm:tl5-hftheta4 and thm:tl5-hftheta alike.

*5. Round 24.* P-GRD24 (sec:tl5-hfpi), which is merged after this section, provides for it in its Placement (item 5): its
pointer line, unchanged, goes after the last line of [[rem:tl5-hfphi-what]] in place of that of rem:tl5-hfxi-what, with
one blank line and then its section, and its numbers rise by this section's counts: one section, three numbered
statements, two displays and 148 lines. Merged in that order at HEAD 453f8e61 it is Section 57.40, with Lemmas
57.310–57.314, Definition 57.315, Theorems 57.316 and 57.317 and Remark 57.318, and the chapter has 11,019 lines; with
both sections merged, lint reports 0 hits (5,464 labels) and the assembly check 0 problems. The two sections share no
label and no new symbol; P-GRD24 uses Φ_Z for a family of 2-tensor fields inside one lemma, never as an index, and its
residual enters only through ϱ(p), which this section bounds through (c) of [[lem:tl5-hfphi-residual]] without changing
its definition, so P-GRD24 needs no re-basing.
