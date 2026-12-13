# P-CONT: existence beyond the strip, the continuation statement (draft for merge)

Written by P-CONT on 2026-12-13, finished 04:27 UTC (`date -u`). A draft in the scratchpad: no repository file has been
edited and nothing is committed. It is to be checked independently before anything is merged.

## 0. Head

**What it is.** A new theorem, `thm:tl5-beyond`, with a lead paragraph and a full proof, stating existence of the vacuum
spacetime beyond the strip of `thm:ten-l5` (b) for the three cases (1, D_A), (2, D*) and (1, D*) of Appendix C, on the
tilted domain D^κ(D) of each case's region, in the wave gauge, with uniqueness; and the old and new text of every site
that must change so that the paper says one thing about what is claimed beyond the strip (12 sites in 5 files, plus the
insertion).

**The decision it implements.** `notes/DECISIONS.md`, entry of 2026-12-13, third and fourth items (SCOPE-W C10 (b) and
(c)): the continuation statement concludes about the background and the vacuum family, with the approximant ĝ an
instrument of the proof and not the subject of the conclusion; a result on D* restricts to D_A; the remarks that say no
existence is claimed beyond the strip, and chapter 01's sentence, are brought into line; the double-null form is not
claimed (parked in `notes/parked/DOUBLE-NULL.md`), and the remark says in one sentence that it would need
`thm:tl5-dn`'s hypotheses for ĝ, which are not established. How I read "about the background and the vacuum family" is
item 1 of section 5: part (a) of the theorem names only the seed, the problem's data and the vacuum metric; ĝ enters
only parts (b) and (c), as the reference metric of the gauge and of uniqueness, which the brief asks to be stated.

**Merge condition (the decision's own):** merged only when the certificates it rests on are complete, that is when the
markers of section 4 close. Before that it also needs, in the tree: Appendix C (`proofs/P-APPC2.md`) merged as
`app:approximant`, with `P-APPCPEND` before or with it (Appendix C's Placement items 1 to 3); and S-DATA's
`lem:appc-data` merged into Appendix C with its markers admitted (`notes/reports/S-DATA.md` l.355 and l.424–447). Of the
61 labels the new text cites, 59 are defined at the md5s below (in chapters/ or in `proofs/P-APPC2.md`);
`thm:tl5-beyond` is defined here, and `lem:appc-data` is S-DATA's proposed label.

**Written against** (branch ccr-af9edcf6-9a60sz; HEAD 1699697a when finished; the md5s of these files were the same at
712a9292 and 9e501f27, when the reading began):

| file | md5 |
|---|---|
| chapters/87-ten-l5.md (12,093 lines) | 102eaeba528380ac7603eeddbef2c08b |
| chapters/01-introduction.md | 4e6e04811fbff3a08f48bec349c51434 |
| chapters/00-front.md | 4aff1eb53a06d5866215971edc4d3d64 |
| chapters/03-theorems.md | 96b8f1503762381ac56b273b9ce5a9e6 |
| chapters/90-scope.md | 6c2ae85849c0545e8bcda3128e836eee |
| proofs/P-APPC2.md (Appendix C) | a0e957744ba5f030344d021d992104e3 |
| notes/DECISIONS.md | 0a9eb3735967b03ae47ff8187437f044 |
| notes/reports/SCOPE-W.md | e9aa2a37d7b00bfe8f5e21a8135b4be5 |
| notes/reviews/R-SCOPE-W.md | 547fcd4cb9bbcfb1e7f297658a1ca4ca |
| notes/reports/S-DATA.md | 14cc57cfa82233d548f35dd6521c5a07 |
| notes/reports/S-DATA-LEMMAS.md | 8463185c9d1c4fcabb66f09eb39644d4 |
| WRITER-BRIEF.md | e78d2faab1864b4db0e4a1c1af80876b |
| STYLE.md | 991a0b238a9ae05b937fe81a2a2d67a4 |

**How to merge.** Every old text below was copied by line range, by program, from the file with the md5 given; every
new text has lines of at most 120 characters and passes `lint.py` with no hit other than references to labels defined
elsewhere and the pending markers of section 4. In chapters/87-ten-l5.md apply the changes from the bottom up, so the
line numbers hold: 12092–12093, 4766–4773, 3617–3631, the insertion after 3615, 3574–3579, 3544–3546, 2548–2549,
602–604, 21–23. The other four files have one site each. If a file's md5 differs at merge, locate each site by its old
text. Optional bookkeeping (OUTLINE.md, crosswalk) is at the end of section 2.
