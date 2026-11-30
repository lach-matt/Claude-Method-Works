# A-APPC2 notes
- start: HEAD 23e2e729, P-APPC2.md 1422 lines md5 47a323770aa0f5e4dc57b3b9922167bf
- draft: appc3/P-APPC2.md (orig copy P-APPC2.orig.md)
## item 3 finding (layout)
- file ALREADY has layout B numerically (first boxes start -1821/200 and 1/2; crosswalk says "layout B"); rule cfgs use same numbers.
- B-SOLV §12's one-ninth wording ("use end moved outward by w/9, rounded outward") does NOT reproduce 5 printed ends:
  v 2.1231 (rule 2.1230), 1.8769 (1.8770); (1,D_A) -6.842 (-6.843); (2,D*) -6.616 (-6.617), -7.105 (-7.104). (1,D*) all match.
- printed ends = rep.py layout_A: m = midpoint rounded nearest (ties even), h = max(b-m,m-a)/0.9 rounded up; then first ends moved.
- plan: edges in B-SOLV wording; other ends by the exact construction (true of the numbers); report.
## progress
- item1: G0w.2 level-4 table confirms targets; hfpsi4 containment at 87:9393-9395 ("hypotheses of hfj4 imply these"); resolve marker (nothing open) - mention grid-sup caveat in handback.
- item2: NRAY: seed1 M=16,184; seed2 only M=16 (brief said both seeds both M) -> state accurately.
- item4: cell.h 340/376/367: (hxid*hvd)*t/e4d, (hvd*hvd)*dot/e4d -> confirmed (rd h_xi)⊗(rd h_v).
- crosswalk @PENDING:N line refs are exact (90 rows) -> must renumber after edits.
- apply.py written and run (draft built from orig)
- draft rebuilt; overlong lines fixed
- DONE: copied to proofs/P-APPC2.md; diff at appc3/A-APPC2.diff
