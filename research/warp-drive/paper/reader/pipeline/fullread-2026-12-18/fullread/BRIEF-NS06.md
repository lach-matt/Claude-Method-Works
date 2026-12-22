# Brief N-S06: settle and, if real, repair a pre-existing point in Chapter 16 Step 6

You work on the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum
Spacetimes". The paper is at /home/user/Claude-Method-Works/research/warp-drive/paper/reader/ (chapters in chapters/).
Printed chapter numbers: 23-s04-compactified.md is Chapter 14, 24-s05-*.md Chapter 15, 25-s06-regularity.md
Chapter 16, 26-s07-energy.md Chapter 17. Scratch root: S=/tmp/claude-0/s/973586964190/scratchpad. Your directory:
$S/fullread/N-S06/. Write nothing in the repository.

## The point

The confirming reader of another repair (C-NS04, $S/fullread/C-NS04/CONFIRM.md, section 4) raised this, outside its
own set, as a tentative m at about 70 %. It is pre-existing; the original referee of Chapter 16 (RR10) did not flag
it. Quoted:

> Chapter 16 Step 6 (s06:1101) applies prop:ii-d-3-6 with t_(*,−) := ½. That proposition's kernels lie near
> cl(ℐ⁺ ∩ {t_* ≥ 0}) (its (2)), and its commutant reaches down to t_*^♭ ≈ t_(*,−) − ⅜ − λ/2. Its threshold uses an
> h_I with Re_(h_I) p_1 ≥ p̄_1 − δ′, built only near cl(ℐ⁺ ∩ Ω) (s06:532–533). Near ℐ⁺ at t_* < 1 that region leaves
> Ω, where P is not given: P^ext exists only for t_* ≥ 1/2; its p_1 margin is given only for t^♭ ∈ [1 − η_0, 1]
> (lem:ii-e-1-2 (iii)). … Chapter 17 handles the analogous point with the time-localised prop:ii-e-3-2 and P^ext
> (lem:ii-e-3-3 (a)). A likely route is to take t_(*,−) near 1, with the gaps ½, ⅜, ¼ scaled to η_0, so that the
> commutant stays in P^ext's collar; u vanishes on {t^♭ < 1} in any case.

## What to do

Build the text as the merge will print it: `sh $S/merge/run.sh $S/fullread/N-S06/base` (it copies chapters/ there and
applies every confirmed patch list, including the repaired (P2) of Chapter 16, which now brings in Chapter 17's
P^ext; it writes nothing else). Line numbers in the quote are from the unpatched text; find the passages.

1. Decide, independently, whether the point is real: trace exactly which operator prop:ii-d-3-6 needs on which set,
   where its commutant and kernels lie for t_(*,−) = ½, and whether P (or P^ext, via the repaired (P2)) is given
   there with the p_1 margin the threshold uses. Note that u vanishes on {t^♭ < 1}: say whether that alone saves the
   step (a commutator argument may need the operator where the commutant lives, not only where u lives).
2. If it is not real, say why and stop.
3. If it is real, grade it and write the repair. Prefer the smallest change that keeps every statement: for example
   t_(*,−) near 1 with the gaps scaled to η_0, as suggested, or the time-localised route Chapter 17 uses. Check that
   prop:ii-d-3-6's hypotheses allow the new choice, that every constant chosen after it still can be, and every later
   use of Step 6's conclusion (including Chapter 49's count of constants and derivatives, file 71, if Step 6 feeds
   it).
4. Grade M / m / n; "REPAIR NEEDED" if the repair needs a new argument of more than a few sentences (write it anyway).

## What to deliver

- $S/fullread/N-S06/FINDINGS.md: the verdict with reasoning, the grade, the repair and its argument, every later use
  with a verdict, confidence.
- $S/fullread/N-S06/patches.json if you patch: format {"id","file","old","new"}, ids N-S06-1, …; each "old" must occur
  exactly once in the base built above (your patches apply after every list in run.sh).
- $S/fullread/N-S06/checks/: any checks, with negative controls where a check can fail, and a script that applies
  your patches to a copy of the base and runs assemble.py --check and lint.py --chapters in a tree under
  $S/fullread/N-S06/ (copy assemble.py, lint.py, STYLE.md and OUTLINE.md from the paper's directory beside a chapters/
  directory); both must report 0. Do not use $S/merge/check.sh (it rewrites a shared directory).

## House rules for chapter text

- New lines at most 120 characters. No wrapped line may begin with "|", "=", "-", "+", "*", ">" or "N." (a number
  and a full stop).
- No file names, program names or code in chapter text.
- Keep labels and the paper's notation; do not renumber.
- Do not read or cite method/, drive/, extracted/ or recovered/.

Hand back with the files' md5s and a short report.
