# Brief: reader of the written repair for RR49-M1 (R-W-RR49)

You are the independent, adversarial reader of a repair written for one major finding of the full re-read
of the reader's edition (P = /home/user/Claude-Method-Works/research/warp-drive/paper/reader/). Your job is
to try to break the repair. You did not write it, and you should not assume it is right.

General conduct, grades (M / m / n), patch format and the checks a patch must pass are as in
/tmp/claude-0/s/973586964190/scratchpad/fullread/BRIEF-RR2.md (md5 aa9d85e7). Read that first and follow
it wherever it applies. Where this brief and that one differ, this one governs.

## What you are given

All under S = /tmp/claude-0/s/973586964190/scratchpad/fullread/:

- The finding: RR49/FINDINGS.md (md5 f56f5159), finding RR49-M1 (Chapter 53, file
  P/chapters/83-localised-data.md, lines 3372–3377, 3381, 3437–3440, used at 3762–3765): when 𝒦_A meets
  the corner sphere S_c, the corner correction of lem:loc-cone-borel puts the formal density q̂_A, nonzero
  and negative, outside B_A and outside the tube, and B_A ∩ N ≠ 𝒦_A; the density step of
  lem:loc-t5-constraints and thm:loc-t5 (a)/(b) break. The model is RR49/checks/check_borel_corner.py.
- The second reader's review: R2-Z/REVIEW.md (md5 42975020). It confirmed M1 as REPAIR NEEDED, said the
  route works if the scale and B_A come from 𝒦_A′, offered a simpler alternative (multiply the Borel sum
  by a cut-off), and asked the writer to add "v ≥ 0" to the first clause of W-RR49-2. Its final set for
  the unit's other findings is RR49/patches.final.json (md5 c4623df7, 21 patches; m2 renames the family
  radius r_A; its r2-3 was dropped because W-RR49-3 makes the same change).
- The repair: W-RR49/REPAIR.md (md5 4d59eb69) and W-RR49/patches.json (md5 2e224de8, 3 patches, all in
  83-localised-data.md), with its checks in W-RR49/checks/. The writer fixes a scale η_A ∈ (0, δ_e] from
  𝒦_A′ alone, Borel-sums q_A at η_A (the fields stay at δ_e), adds the corner box to B_A, replaces
  "B_A ∩ N = 𝒦_A" by "B_A ∩ N is 𝒦_A plus the generator segments of length 2η_A from 𝒦_A ∩ S_c, compact,
  satisfying (F-a) and (F-b)", and adds the 𝒦_A′ to the setting's dependence list. It refused the
  referee's "B_A ∩ N ⊂ 𝒦_A′" because η_A would then depend on 𝒦_A as well as 𝒦_A′, which it says breaks
  the uniform constants and prop:loc-t5-cut (b). The writer's confidence: about 90 %, the residual doubts
  being a third reading of the old B_A, a use of supp ξ_A near the corner the text does not show, and that
  it did not see R2-Z's review.

## What to do

1. **The gap.** Confirm or refute, independently, that the old text fails when 𝒦_A meets S_c. Build your
   own model of lem:loc-cone-borel's construction from its statement and proof; do not just rerun the
   referee's or the writer's scripts.
2. **The repair.** Read the repaired definitions of B_A and the formal state, and the repaired proof, as
   the patches leave them (RR49/patches.final.json first, then W-RR49/patches.json). Test:
   (a) that η_A can be chosen from 𝒦_A′, ů_A and the background alone, with the segments of length 2η_A
   from 𝒦_A′ ∩ S_c inside the crossing sets, by (F-b), openness and compactness as claimed;
   (b) that q̂_A is supported in the new B_A, term by term from the lemma's proof, at both scales, in all
   four quadrants of the corner box — and whether R2-Z's "v ≥ 0" is needed in W-RR49-2's first clause;
   (c) that the new B_A ∩ N satisfies (F-a) and (F-b), is disjoint from the tangency sets, and that
   supp ξ_A ∩ N still lies in the crossing sets where 3374–3375 need it, including near the corner;
   (d) that "Û = Ů on {τ0 ≤ τ_0′}" holds with the stated reason η_A ≤ δ_e;
   (e) the writer's objection to "B_A ∩ N ⊂ 𝒦_A′", and R2-Z's cut-off alternative: is either simpler and
   correct? Recommend one route.
3. **Every later use.** REPAIR.md tables the uses. Do not rely on the table: search all chapters for every
   label whose statement, proof or constants the repair touches (at least lem:loc-cone-borel,
   lem:loc-t5-constraints, lem:loc-t5-residual, lem:loc-t5-existence, lem:loc-t5-past, lem:loc-t5-times,
   lem:loc-t5-faces, thm:loc-t5, prop:loc-t5-cut, rem:loc-t5-scope) and say for each use whether it still
   holds after the repair, and why. Include Chapter 51 (81-class-system.md: lines 1121 and 2536 are named
   as unaffected), the front matter, 03-theorems and 90-scope.
4. **Composition.** The repair must compose with the unit's other final patches (RR49/patches.final.json,
   in particular m1 on the ζ_A paragraph and m2's radius r_A), with RR48/patches.final.json and
   R2-V/xunit.json (lines 1695–3268 and 1210/1213), with RR45's r2-1 (83:3259–3261) and with
   RR51/patches.final.json (lines 6800–6823). Check that no statement the repair relies on is changed by
   another of those patches.
5. **The patches.** Apply them in this order to a scratch copy of P (copy assemble.py, lint.py, STYLE.md,
   OUTLINE.md and chapters/; never write in P): RR48/patches.final.json, R2-V/xunit.json,
   RR49/patches.final.json, W-RR49/patches.json, then any of yours. Every old string must occur exactly
   once at the moment it is applied; no new line over 120 characters; no wrapped line starting with |, =,
   -, +, *, > or "N."; no file or program names or code in chapter text. Run `python3 assemble.py --check`
   and `python3 lint.py --chapters` in the scratch copy: both must be clean.

## What to write

Into S/R-W-RR49/ (create it):

- REVIEW.md: a verdict for the gap, for each of 2(a)–(e), for each later use and for the composition —
  each CONFIRMED, CONFIRMED WITH CHANGES or REFUTED, with the reason; then an overall verdict on the repair
  (CONFIRMED / CONFIRMED WITH CHANGES / REFUTED) and your own confidence.
- patches.final.json: the complete set of W-RR49 patches as they should be applied — identical to
  W-RR49/patches.json if you change nothing, otherwise with your changes (keep ids, add RW49-… ids for new
  ones). Check it with python3 /tmp/claude-0/s/973586964190/scratchpad/fullread/chkpatch.py.
- checks/: any script you run, each with a negative control where one is possible.

Do not edit anything in the repository. Do not scan method/, drive/, extracted/ or recovered/. If a write
is refused, do not try another route: put the full text of each file in your final message after a line
reading "=== <file name> ===". Your final message is a short hand-back: the verdicts, the counts by grade
of anything new, the md5 of each file written, and your confidence.

Budget: about three hours. If time runs out, write what you have and say what you did not reach.
