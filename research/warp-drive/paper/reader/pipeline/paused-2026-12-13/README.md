# Paused on the author's instruction, 2026-12-13 08:34 UTC

The author asked to pause all work at the weekly usage limit and to lose nothing. Every agent was stopped
and its state is saved here. Nothing in the paper's chapters was changed by any of this work.

## What was finished
- **Publication audits.**
  - PUB-FRONT (0 M, 8 m, 8 n): fixed copies are in `pubaudit/front/`, with the diff in DIFF.patch.
  - PUB-REF (93 verified, 2 mismatches; 0 M, 3 m, 13 n): the fixed copy is `pubaudit/ref/98-references.fixed.md`.
  - The editor's decision: remove IEEE19 and NIST15, which are uncited outside Appendix C.
- **Full re-read, finished units.** Each unit has FINDINGS.md, patches.json and checks/ in `fullread/<unit>/`. All patches apply to HEAD.
  - RR01 (front, Ch 1–6): 0 M, 1 m, 1 n.
  - RR34 (Ch 41–43): 0 M, 2 m, 1 n.
  - RR39 (Ch 49, part 1): 0 M, 1 m, 1 n.
  - RR47 (Ch 53, part 1): 0 M, 1 m, 2 n.
  - RR54 (Ch 56): 0 M, 0 m, 3 n.
  - RR55 (Ch 57, part 1): 0 M, 0 m, 1 n.
  - `fullread/STATUS.tsv` has the detail.

## What was stopped mid-work (resume by relaunching; partial state is in the unit dirs and transcripts/)
- **Re-read units:** RR02–RR14 and RR21. Relaunch each with `fullread/BRIEF-RR.md` (md5 f7625599) and its rows in `fullread/UNITS.tsv`.
- **Second readers:**
  - R2-A (RR39, RR47), with `fullread/BRIEF-RR2.md`.
  - R-PUB-FRONT (`briefs/brief_rpubfront.txt`).
  - R-PUB-REF (`briefs/brief_rpubref.txt`).
- **SITE-2,** placing the paper on the site (`briefs/brief_site2.txt`). Its edit to tools/webindex.py was incomplete. It is saved as `site2/webindex-site2.diff` (it reapplies on this commit), and the file in the tree was returned to HEAD.
- **Never launched:** RR15–RR20, RR22–RR33, RR35–RR38, RR40–RR46, RR48–RR53 and RR56–RR67.
- **After the re-read:** second readers for every unit with M or m; RR34 and RR01 are batch B. Then apply the patches, merging carefully where units touch the same file. RR01-n1's λ1 → λ_Ω rename crosses into 09 and 85, and PUB-FRONT m4 is the same clash. Then rebuild, render, and update the preview and the site.

## Omitted from the copy
`OMITTED.tsv` lists 33 files by path, size and md5. They are the third-party arXiv PDFs fetched by PUB-REF, which can be fetched again, and the assembled-paper working copies over 2 MB, which are regenerated from the chapters.

## Agent transcripts
`transcripts/<unit>.<agent id>.jsonl.gz` holds each stopped agent's transcript, plus those of RR01 and RR34. Each one records what that agent had read and checked when it stopped.
