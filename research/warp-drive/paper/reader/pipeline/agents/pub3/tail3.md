
## 7. Checks run

- P-D0's sixteen old texts (md5 1265f3bd…) were matched against chapter 71 at HEAD (md5 bb53f3e8…): each occurs once,
  as whole lines; applied in P-D0's order each still occurs once. The result (md5 1b1056fa…) is the base of the old
  texts above.
- Every old text of section 6 occurs exactly once in its chapter with P-D0 applied, and the texts are pairwise
  disjoint; U1–U10 and U16–U53 also occur verbatim once at HEAD.
- Scratch copy = the working tree (chapters 71, 00, 01, 03 and 90 equal to HEAD) + P-D0 (T1–T16) + U1–U53 (all sixty
  texts, parsed back from this file and applied by matching): `python3 -I lint.py --chapters`: 62 files, @@LABELS@@
  labels, 0 hits; `python3 -I assemble.py --check`: labels @@LABELS@@, computations cited 0, problems 0; the
  assembled-paper check (assemble.number, resolve, lint.scan_text with assembled=True) prints `[] 0`. Plain
  `assemble.py` was not run.
- Every new line has at most 121 characters, also after its labels resolve, and no wrapped line starts with "+ ", "- ",
  "* ", "> ", "#", "=" or "|". The new texts name no file, program or code.
- The chain formulas reproduce HEAD's 21 integers at HEAD's inputs and P-D0's two at P-D0's (section 3); all integers
  at the choice are exact, all decimals outward, and every comparison printed in a proof was asserted in exact rational
  arithmetic.

## 8. Merge notes

- Order: P-D0 (T1–T16) first, then these texts; or both together by matching old texts.
- P-D0's fix round has landed in the file (md5 1265f3bd…): T14 and T15 change thm:is-d0, T16 makes thm:tr-transfer (iii)
  take the index sets as constructed, and the new texts of T3 and T5 are revised. No text here touches thm:is-d0,
  lem:is-flat-uses or the first two lines of thm:tr-transfer (iii); U42 replaces only the last two lines of (iii)
  (N₁), so it is disjoint from T16 and applies before or after it. No text here cites thm:is-d0 by its title.
- R-P-D0 m4's list of sites is covered: rem:uc-missing (U21), R_base (U28), sec:cs opening (U23), rem:cs-sharpness
  (U27), prop:tr-fail (U46), the line after prop:tr-mu-small (U47), the sec:tr statements (U41a, U42, U43a, U43, U44a,
  U44, U45), the P-TR sentences in the chapter 71 opening (U2), rem:ec-point-outside (U3a), rem:ec-lb-unbounded (U6a),
  03-theorems (U50a) and 90-scope (U53), and the crosswalk notes of eq:uc-choice and eq:uc-deltas.
- prop:uc-dependence now allows the index sets as constructed (U20), which thm:tr-transfer (iii) uses (P-D0's T16);
  after P-D0's T6 "a choice as in def:uc-choice" alone would name ℰ^φ_ind.
- Not proved here and not claimed in any text: thm:is-flat-serves at h ≠ 10⁻⁶, and any bound for ℰ^φ_ind at other h.
