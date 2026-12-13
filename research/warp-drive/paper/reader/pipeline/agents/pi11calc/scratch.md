The reader directory was copied to the scratch directory (no git), items 1–13 and 6a were applied there by matching
each old text (each occurs exactly once) and replacing it by the new text, and the crosswalk row and notes of Section 7
were added there. Then, in the scratch copy:

- python3 lint.py --chapters: exit 0, "chapters: 62 file(s), 4834 label(s) defined, 0 hit(s)" (4833 labels at HEAD
  {{HEAD}}, and the one new label).
- python3 assemble.py --check: exit 0, "labels 4834, computations cited 0, problems 0".
- python3 assemble.py (writing PAPER.md in the scratch copy only), then python3 lint.py --paper: exit 0,
  "PAPER.md: 0 hit(s)". In the assembled text [[lem:iii-i11-2-1]] is Lemma 33.10 and [[lem:s22-c-roots]] Lemma 33.11.

Every new line has at most 121 characters, no wrapped new line starts with "+ ", "- ", "* ", "> ", "#", "=", "|" or a
minus sign, and the labels are lowercase; the new label is lem:s22-c-roots. The computations of [[lem:s22-c-roots]]
(C(2), C(3), P_1(3), P_1(5/2) and f₁ at κ = 3, and the identity of [[eq:s14-f-two]] with the determinant of
[[eq:s14-nl]]) were checked privately by multiplying out the determinant; the text presents only the identities.
