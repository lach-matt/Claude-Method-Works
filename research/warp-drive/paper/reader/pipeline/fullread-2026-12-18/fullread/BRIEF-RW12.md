# Brief: reader of the written repair for RR12-M1 (R-W-RR12)

You are the independent, adversarial reader of a repair written for one major finding of the full re-read
of the reader's edition (P = /home/user/Claude-Method-Works/research/warp-drive/paper/reader/). Your job is
to try to break the repair. You did not write it, and you should not assume it is right.

General conduct, grades (M / m / n), patch format and the checks a patch must pass are as in
/tmp/claude-0/s/973586964190/scratchpad/fullread/BRIEF-RR2.md (md5 aa9d85e7). Read that first and follow
it wherever it applies. Where this brief and that one differ, this one governs.

## What you are given

All under S = /tmp/claude-0/s/973586964190/scratchpad/fullread/:

- The finding: RR12/FINDINGS.md, finding RR12-M1 (Chapter 18, file P/chapters/27-s08-iota-normal.md,
  lem:ii-f-3-4 (c)/(e) feeding prop:ii-f-3-1). The unit's other, already-settled patches:
  RR12/patches.final.json (md5 91d4e7cb).
- The second reader's review: R2-G/REVIEW.md, which confirmed RR12-M1 as REPAIR NEEDED and proposed a
  route (restrict to the constructed order and extend (C3)).
- The repair: W-RR12/REPAIR.md (md5 bde2df6f) and W-RR12/patches.json (md5 ce6039d3, 6 patches, all in
  27-s08-iota-normal.md), with its checks in W-RR12/checks/. The writer took route B: weaken the
  hypothesis of prop:ii-f-2-5 to ς𝖧_z𝖻 ≤ g_z·Re(λ_z w_𝐦⁻¹𝐠_z) + ℓr_z (with conditions on r_z) and add
  three steps to its proof. The writer's own confidence: the gap is real ~95 %, the repair complete and
  correct ~80–85 %, the residual risk in the operator-level remainder bookkeeping and in the
  componentwise M̃ of prop:ii-f-4-3.

## What to do

1. **The gap.** Confirm or refute, independently, that the old hypothesis of prop:ii-f-2-5 (the sign on a
   whole neighbourhood) is not shown for 𝖻_+, for P at z = 1 and for P̃ at z = 1 + iy, and at ρ_sf > 0.
   Recompute the writer's counterexamples (W-RR12/checks/c03) by your own route; do not just rerun them.
2. **The new hypothesis and its proof.** Read the repaired statement and proof of prop:ii-f-2-5 as the
   patches leave them, against the chapter's calculus. Test each added step at operator level:
   (a) the f ≤ Cρ device taken from Chapter 11 (s02) for the remainder;
   (b) the g-part as ½(Op(q)λ𝐏 + adjoint), absorbed by the ‖G𝐏u‖ term with one 𝐞 to spare — check the
   orders exactly;
   (c) the r-part, bounded into β, or in case (B) absorbed by half of F_B by Cauchy–Schwarz for M̃ ≥ 0 —
   check that M̃ ≥ 0 is available where it is used, including componentwise in prop:ii-f-4-3.
   Say for each whether it holds, and if not, what is missing.
3. **lem:ii-f-3-4 (c) as repaired.** Check the verification of the new condition for P (Hadamard's lemma
   with p̂ = w_𝐦⁻¹G_(ι,1), λ = 1, r = 0), for P̃ (λ = z, r of form (B)) and for the adjoint (dual order,
   ς = −1, λ conjugated). Check (e) and the adjoint in prop:ii-f-3-1 as patched.
4. **Every later use.** REPAIR.md §4 tables the uses. Do not rely on the table: search all chapters for
   every label whose statement the repair touches (at least prop:ii-f-2-5, lem:ii-f-3-4, prop:ii-f-3-1,
   prop:ii-f-4-3, prop:ii-f-6-2, thm:ii-f-8-1, lem:iii-g-4-5, prop:iii-g-4-6) and say for each use whether
   it still holds after the repair, and why.
5. **The same-kind gap the writer reported in Chapter 11 (s01).** prop:i-a-5-2 (d) asks for the sign "near
   γ" while (O2) gives it on Σ only; it reaches prop:ii-f-3-1 through lem:ii-f-3-5 → thm:i-a-7-2. Decide
   whether this gap is real and grade it. If it is real and the same device closes it in a few sentences,
   write the patch; if it needs more than a few sentences, say REPAIR NEEDED and describe the repair.
   Check also that the remark in s02 at about lines 874–877 ("could not be absorbed") does not conflict.
6. **The patches.** Apply RR12/patches.final.json and then W-RR12/patches.json (and any patch of yours) to
   a scratch copy of P (copy assemble.py, lint.py, STYLE.md, OUTLINE.md and chapters/; never write in P).
   Every old string must occur exactly once at the moment it is applied; no new line over 120
   characters; no wrapped line starting with "|"; no file or program names or code in chapter text. Run
   `python3 assemble.py --check` and `python3 lint.py --chapters` in the scratch copy: both must be clean.

## What to write

Into S/R-W-RR12/ (create it):

- REVIEW.md: a verdict for the gap, for each of steps 2(a)–(c), for item 3, for each later use, and for the
  s01 gap — each CONFIRMED, CONFIRMED WITH CHANGES or REFUTED, with the reason; then an overall verdict on
  the repair (CONFIRMED / CONFIRMED WITH CHANGES / REFUTED) and your own confidence.
- patches.final.json: the complete set of W-RR12 patches as they should be applied — identical to
  W-RR12/patches.json if you change nothing, otherwise with your changes (keep ids, add RW12-… ids for
  new ones). Patches for s01 go in the same file with ids RW12-s01-….
- checks/: any script you run, each with a negative control where one is possible.

Do not edit anything in the repository. Do not scan method/, drive/, extracted/ or recovered/. If a write
is refused, do not try another route: put the full text of each file in your final message after a line
reading "=== <file name> ===". Your final message is a short hand-back: the verdicts, the counts by grade
of anything new, the md5 of each file written, and your confidence.

Budget: about three hours. If time runs out, write what you have and say what you did not reach.
