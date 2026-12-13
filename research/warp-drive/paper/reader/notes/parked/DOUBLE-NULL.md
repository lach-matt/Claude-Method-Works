# Parked: the double-null form of the continued spacetime

**Status: parked by the author on 2026-12-13, not dropped.** The reader's edition of "Five-Dimensional Vaidya Black
Holes as High-Frequency Limits of Vacuum Spacetimes" does not claim the double-null form of the spacetime it continues
beyond the strip. The author is not sure whether their warp work will need that form, so the work is kept identifiable
and resumable from the repository, by the warp session or by the paper's own session. The decision is recorded in
`notes/DECISIONS.md` (the entry of 2026-12-13).

**This file is a placeholder.** The scoping analyst S-DN finished the full parking document on 2026-12-13 at 04:39 UTC:
it is `notes/reports/S-DN-DOUBLE-NULL.md` (md5 49d366f9), with S-DN's short report `notes/reports/S-DN.md`, and its
code, results and the two float interpolants it reads are in `notes/parked/dn/` (`MD5SUMS` there). Its main finding is
that, as `thm:tl5-dn` and its conversion stand, the closeness the theorem needs is out of reach by about 13 decades for
(1, D_A) and by more than 100 for the D* cases (a float measurement, not an enclosure), so resuming starts with text,
not with a run. The document is under independent reading (R-S-DN, started 04:42 UTC). Once an independent reader has
confirmed it, it replaces this file at this path. It will give:

- the statement the double-null form would add;
- each hypothesis of the theorem it rests on, case by case, and which the present pipeline already meets;
- the method and the cost;
- every artefact a resumption needs, and where it is kept;
- the steps to resume.

## What is known now

- **The theorem.** It is `thm:tl5-dn`, "Double-null coordinates for a metric close to the background", in
  `chapters/87-ten-l5.md` at about line 3427 (file md5 102eaeba at the time of writing). It is used at about lines
  2011, 2549, 3575, 4749–4770 and 5157–5158, where `eq:tl5-dn-eps` is the closeness it needs.
- **The obligation.** If the double-null form were claimed, the hypotheses of `thm:tl5-dn` would have to be verified
  for each case's approximant ĝ. The cases are (1, D_A), (2, D*) and (1, D*). No one has costed this. The source is
  SCOPE-W's item C10 (c), in `notes/reports/SCOPE-W.md` (the reader's fixed copy), with its review in
  `notes/reviews/R-SCOPE-W.md`.
- **What is claimed instead.** The continuation statement concludes about the background and the vacuum family, in the
  wave gauge, on D^κ(D) for each case's domain D. This is the author's decision of the same date, and a writer (P-CONT)
  is drafting the statement. The statement is to say in one sentence that the double-null form would need `thm:tl5-dn`'s
  hypotheses for ĝ, and that these are not established.
- **Where the main line's state is kept.** `STATUS.md` in this directory, its "Running" paragraph.
- **The bulk run outputs.** The productions' hand-offs and element files, and later the jets pass's store, are kept on
  the branch `ccr-af9edcf6-checkpoint`. That branch is never merged and is about 3 GB, so clone it on its own; never
  fetch it into a working clone of the main branch.
