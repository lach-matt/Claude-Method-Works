# Brief R-CX: read C-X's rewrite of RR45-M1 (Chapter 51, Step 10 of the proof of thm:class-stability)

You are an independent reader for one repair in the reader's edition of "Five-Dimensional Vaidya Black Holes as
High-Frequency Limits of Vacuum Spacetimes". The paper is at
/home/user/Claude-Method-Works/research/warp-drive/paper/reader/ (chapters in chapters/; 81-class-system.md is
printed Chapter 51, 82-vlasov.md Chapter 52, 83-localised-data.md Chapter 53). Scratch root:
S=/tmp/claude-0/s/973586964190/scratchpad. Your directory: $S/fullread/R-CX/. Write nothing in the repository.

## History

1. Referee RR45 (FINDINGS: $S/fullread/RR45/FINDINGS.md) found RR45-M1, graded M: in Step 10 of the proof of
   thm:class-stability (81:2478–2486 in the unpatched text) the energy set contains points with ζ_A < 1, so the
   defect equation used there does not hold on it. RR45 wrote replacement text.
2. Second reader R2-X ($S/fullread/R2-X/REVIEW.md) confirmed the gap and modified the patch (partition blend, δ1 and
   ε small, arc-closure, off-axes right side). Its final was 8ab997d6.
3. Confirmer C-X ($S/fullread/C-X/CONFIRM.md, md5 19055627) found a further gap in that final. Near an axis point
   of an adapted boundary B of the same family (A = A(B)), the patch said the arc of U′ "lies in Ω_U as in Step 6".
   C-X says this is false there: B_U is a leaf of U and not a level set of u_A until Δ_A = 0, so a level set of u_A
   can cross B_U between the axis and the point. The arc then leaves Ω_U, σ_A[U′] is not the true level-set shear,
   and the display is not the defect equation. Its flat model: such points exist exactly when a > b, in width
   (a − b) r², for example a = 2, b = 1, x = (3/200, 1/10), crossing at r = √2/20. C-X says the case is live in
   cor:class-two-dust (the inner sphere {R = a} is adapted to the ingoing family and the ingoing tube meets it).
4. C-X rewrote RR45-M1 and added RR45-M1-s6 in $S/fullread/C-X/patches.final.json (md5 5e900a34, 7 entries;
   it replaces RR45's set; m1, m2, n1, n2 and r2-1 are unchanged). The rewrite:
   - defines σ_A[□_g u_A] as the true level-set shear σ_u;
   - lets L_A also take the leaves near 𝒦̊_B, the set swept by the past P̊_A-curves through B's axis points;
   - near z_B(τ) uses the arcs of U, compared with σ_u through the slope field ς by
     (r q)′ = G_U − G_(U′) − r ∂_z ς q with q(0) = 0;
   - away from z_B(τ) uses the arcs of U′, through lem:class-leaf-states (c) with D = E_τ;
   - renames the set E_τ (the old name D clashed with the gauge vector D) and states the order of constants:
     ζ_A, then δ1, then δ_*, then ε;
   - adds to Step 6 (RR45-M1-s6) that ζ_A = 1 near 𝒦̊_B, consistent by def:class-admissible (b), (c) and compactness.
   C-X's confidence: about 0.9 that the gap is real, about 0.7 that the rewrite closes it. Its stated residual risk:
   the near-B bound reuses only the first two terms of the proof of lem:class-leaf-states (b); C-X checked the
   identity it rests on but did not re-run that proof in full.

## What to do

Read the text as the merge will print it. Build it with `sh $S/merge/run.sh $S/fullread/R-CX/base` (it copies
chapters/ to that directory and applies every confirmed patch list, with C-X's set in place of RR45's; it writes
nothing else). Then, independently and before relying on C-X's scripts:

(a) Decide whether C-X's gap is real, with your own model or argument. If it is not, say so and stop at (e).
(b) Check every step of the rewrite: the definition of σ_A[□_g u_A]; the enlarged L_A; the slope-field identity and
    its initial condition; the bound near z_B(τ), re-running the proof of lem:class-leaf-states (b) in full, not
    only its first two terms; the use of lem:class-leaf-states (c) with D = E_τ away from z_B(τ), with its
    hypotheses; the partition-blend clause; the order of constants (no circular choice); RR45-M1-s6's consistency.
(c) Check every later use of thm:class-stability and of the changed Step 6 and Step 10, across all chapters
    including the front matter, 03-theorems (about line 374) and 90-scope (about line 195), and in particular
    cor:class-two-dust.
(d) Check that the set composes: RR48's and RR49's finals, R2-V's xunit, R-W-RR49's final and RR51's final all
    touch nearby text in Chapters 51–53; run.sh already applies them, so the base shows whether they compose.
(e) Grade anything you find M / m / n ("REPAIR NEEDED" if it needs a new argument of more than a few sentences).

## What to deliver

- $S/fullread/R-CX/REVIEW.md: your verdict on the gap and on each step, every later use with a verdict, the grade
  of anything new, and your confidence.
- $S/fullread/R-CX/patches.final.json only if you change C-X's set: then it must be the whole 7-entry set (or more)
  in C-X's format ({"id","file","old","new"}), with each "old" occurring exactly once in the unpatched chapter, and
  it will replace C-X's set. If you change nothing, write no patch file.
- $S/fullread/R-CX/checks/: exact checks (stdlib, sympy or mpmath) with negative controls where a check can fail,
  and a script that applies your final set to a copy and runs `sh $S/merge/check.sh <dir>` (assemble.py --check and
  lint.py --chapters must both report 0).

## House rules for chapter text

- New lines at most 120 characters. No wrapped line may begin with "|", "=", "-", "+", "*", ">" or "N." (a number
  and a full stop).
- No file names, program names or code in chapter text.
- Keep labels and the paper's notation; do not renumber.
- Do not read or cite method/, drive/, extracted/ or recovered/.

Hand back with the files' md5s and a short report: verdicts, any changes, checks run, confidence.
