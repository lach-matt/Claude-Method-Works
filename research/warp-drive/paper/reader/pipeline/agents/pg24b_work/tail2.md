## 7. Checks (on the scratch copy)

The scratch copy is the current `chapters/`, `crosswalk/`, `assemble.py` and `lint.py`, in
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pg24b/. T1–T45 were
applied to chapter 33 at HEAD (md5 147ca162…), with T41 in its variant for the current text, and the 16 crosswalk rows
of section 9 were added.

Before the texts were applied:

    $ python3 lint.py --chapters
    chapters: 62 file(s), 4652 label(s) defined, 0 hit(s)
    $ python3 assemble.py --check
    labels 4652, computations cited 0, problems 0

After:

    $ python3 lint.py --chapters
    chapters: 62 file(s), 4668 label(s) defined, 0 hit(s)
    $ python3 assemble.py --check
    labels 4668, computations cited 0, problems 0
    $ python3 assemble.py; python3 lint.py --paper
    PAPER.md: 0 hit(s)

Further checks:

- **Resolved lines.** No line of the assembled PAPER.md exceeds 121 characters. The conservative test,
  with every new label resolved as "Proposition 49.999", also finds no line over 121.
- **Crosswalk.** 216 rows for 216 labels, in chapter order; the 200 old rows keep their order.
- **Typography.** No backslash in chapter 33. No wrapped line starts with "+ ", "- ", "* ", "> ", "#", "=" or "|"
  (lint).
- **Old texts.** Each of the 45 old texts occurs exactly once in the chapter at HEAD, and no two overlap. Applying them
  to that chapter reproduces the checked scratch chapter exactly. The variant A old text of T41 occurs exactly once in
  the new text of P-G1 C33-11 as P-G1 now stands, and the 45 texts also apply after P-G1's (section 8).

## 8. Overlap with P-G1

proofs/P-G1.md exists. Its chapter-33 old texts, as P-G1 stands in its fix round, were compared with those of this file
in the chapter at HEAD. P-G1 gives the line numbers of an earlier chapter, two lower than the ones here from line 127 on.

- **C33-11 and T41 overlap.** C33-11 replaces the whole "For Q: …" paragraph, including the sentence that T41 replaces.
  T41 is therefore given in two variants. P-G1 merges first, so use variant A, given below T41; its old text is the last
  two lines of C33-11's new text, which P-G1 states it keeps unchanged. If T41 were merged on the current text instead,
  C33-11 would have to stop before "Collecting", and its last paragraph ("Collecting, the Q-terms add at most
  (9C₂ + 2)𝔛⁻² + C′_𝔛h to the coefficient −c_0 of ‖Aω‖², …") would go into T41's first sentence.
- **C33-12 and T7 share one sentence.** The old text of T7 ends with "[[lem:iv5-0-5]] (6) on supp ψ′." at the start of
  line 1536, and the old text of C33-12 is that whole line. Both new texts keep these words in place, so either order
  works: after C33-12 the old text of T7 is found once, and after T7 the old text of C33-12 is. After both, the line is
  "[[lem:iv5-0-5]] (6) on supp ψ′. Q enters with a lower bound, the adjoint pairing containing +h⁻¹⟨AQAω, ω⟩:", 106
  characters.
- **C33-20 and T34.** C33-20 inserts a paragraph before the sentence "This gives [Hin26a, (B.39)], …", which T34
  replaces. If both are merged, insert C33-20's paragraph before T34's new text; P-G1 says the same.
- **Adjacent but not overlapping.** T42 (line 1465) and C33-9 (line 1466); T5 (line 1507) and C33-10 (line 1508).
- **No other overlap.** C33-1 to C33-10 and C33-13 to C33-19 share no characters with T1–T45; C33-4 inserts before
  line 1398, which no text here touches.
- **Simulated merge in P-G1's order.** All of P-G1's chapter-33 texts (C33-1 to C33-20, with C33-4 the new section and
  C33-3 the deletion) were applied to the chapter at HEAD, and then T1–T45 with variant A for T41. Each of the 45 old
  texts occurs exactly once in the chapter after P-G1, no two overlap, and the paragraph of C33-20 ends up immediately
  before the new text of T34. The combined chapter has no line over 121 characters and no backslash. The P-G1 reader
  ran the full merge in this order (P-G1, then T1–T45 with variant A) and found every old text once, lint 0 hits and
  assembly 0 problems.

