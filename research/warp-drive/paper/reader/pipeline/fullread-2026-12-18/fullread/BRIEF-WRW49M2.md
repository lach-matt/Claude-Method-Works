# Brief W-RW49M2: write the repair for RW49-m2 (Chapter 53, the dependence of ℓ_A)

You are the writer for one finding in the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency
Limits of Vacuum Spacetimes". The paper is at /home/user/Claude-Method-Works/research/warp-drive/paper/reader/
(chapters in chapters/; file 83-localised-data.md is printed Chapter 53). Scratch root:
S=/tmp/claude-0/s/973586964190/scratchpad. Your directory: $S/fullread/W-RW49M2/. Write nothing in the repository.

## The finding

R-W-RR49 (the reader of the RR49-M1 repair) found RW49-m2, graded m with REPAIR NEEDED. Read
$S/fullread/R-W-RR49/REVIEW.md in full (md5 39f8af2b), especially the paragraph "RW49-m2" in section 4 and the
repair sketch after it. In short: the second reader's patch RR49-r2-2 requires the extended supports of
lem:loc-t5-jets (a) to lie in the interior of 𝒦_A′. That makes ℓ_A, and through β_A the constant C in "their sizes
are then at most Cε", depend on how deep 𝒦_A lies inside 𝒦_A′. thm:loc-t5 lets ε_0, C and ε_2 depend only on 𝒦_A′.
The reader graded it m (its one consumer, prop:loc-t5-cut, has all cut-off supports inside K_0) and noted that a
strict reading could grade the dependence clause M.

Two routes were named:
1. choose ℓ_A from 𝒦_A′ alone; call 𝒦_A′ with its ℓ_A-extension E_A (it satisfies (F-a), (F-b) and depends on 𝒦_A′
   only); say the extended supports lie in E_A; build 𝒦_A^♯ from E_A in place of 𝒦_A′;
2. add "and the distance from 𝒦_A to N ∖ 𝒦_A′" to the theorem's dependence list.

Decide first, independently, whether the gap is real. Then choose a route, preferring the one that keeps
thm:loc-t5's statement unchanged if it holds, and write it.

## The base text

Your patches apply on top of everything already confirmed. Build the base with
`sh $S/merge/run.sh $S/fullread/W-RW49M2/base` (it copies chapters/ to that directory and applies every confirmed
patch list, including RR49/patches.final.json and R-W-RR49/patches.final.json; it writes nothing else). In that base
the sites are near 83-localised-data.md lines 3405–3430 (ℓ_A, "in the interior of 𝒦_A′") and 3560–3565; find every
other use of ℓ_A, 𝒦_A^♯, E_A (if you introduce it), β_A, and thm:loc-t5's dependence clause yourself.

Keep clear of 83-localised-data.md around lines 3255–3265 (RR45-r2-1; a confirm step on RR45 is still running and may
replace its patch). If your route must touch those lines, say so and stop before patching them.

## What to deliver

- $S/fullread/W-RW49M2/REPAIR.md: whether the gap is real; the route and why; the argument in full; every later use
  of a changed label or quantity, each with a verdict; whether thm:loc-t5's statement changes; grade and confidence.
- $S/fullread/W-RW49M2/patches.json: a list of {"id","file","old","new"} objects, ids W-RW49M2-1, -2, …, "file" the
  chapter file name. Each "old" must occur exactly once in the base built above.
- $S/fullread/W-RW49M2/checks/: any exact checks (stdlib or sympy), with negative controls where a check can fail,
  and a script that applies your patches to a copy of the base and runs `sh $S/merge/check.sh <dir>` (assemble.py
  --check and lint.py --chapters; both must report 0).

## House rules for chapter text

- New lines at most 120 characters. No wrapped line may begin with "|", "=", "-", "+", "*", ">" or "N." (a number
  and a full stop).
- No file names, program names or code in chapter text.
- Write in the paper's own register and notation; keep labels; do not renumber.
- Do not read or cite method/, drive/, extracted/ or recovered/.

Hand back with the files' md5s and a short report: verdict on the gap, route, patches, checks, confidence.
