# Brief R-NS06: read the repair of Chapter 16, Step 6 (prop:ii-d-3-6 below t_* = 1)

You are an independent reader in the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency
Limits of Vacuum Spacetimes". The paper is at /home/user/Claude-Method-Works/research/warp-drive/paper/reader/
(chapters in chapters/; 25-s06-regularity.md is printed Chapter 16, 26-s07 Chapter 17, 28-s09-forward.md Chapter 19,
71 Chapter 49). Scratch root: S=/tmp/claude-0/s/973586964190/scratchpad. Your directory: $S/fullread/R-NS06/.
Write nothing in the repository.

## Why you are reading

A writer (N-S06) found that Step 6 of sec:ii-d-5 and Step 6 of sec:ii-d1-7 apply prop:ii-d-3-6 with t_(*,−) := ½.
At that value the proposition's commutant and kernels reach ℐ⁺ ∩ {1/16 ≤ t_* < 1}, outside Ω = {t_* ≥ 1}, where
P is not given and the threshold's margin Re_(h_I) p_1 ≥ p̄_1 − δ′ is not stated. The writer graded it m and wrote an
11-patch repair: a gap scale ω_0 ∈ (0, 1] in prop:ii-d-3-6 (ω_0 = 1 the old statement), the condition
t_(*,−) − ω_0/2 > 1 − η_0, P read as P^ext of lem:ii-e-1-2 below t_* = 1, and both Step 6s taking t_(*,−) := 1,
ω_0 := η_0/2. The writer's report is $S/fullread/N-S06/FINDINGS.md (md5 dd116f09); the patches are
$S/fullread/N-S06/patches.json (md5 5610c7f5; 10 in 25-s06-regularity.md, 1 in 28-s09-forward.md). The writer put
it at about 90 % that the gap is real and 85 % that the repair is complete and correct. It has had no other reading.

Your reading decides whether this set goes into the merge as it stands, with your changes, or not at all.

## What to do

Build the text as the merge will print it: `sh $S/merge/run_trial25.sh $S/fullread/R-NS06/base` (it copies
chapters/ there and applies every confirmed and pending list, ending with N-S06's set; it writes nothing else). Build
the same without N-S06's set for comparison: `sh $S/merge/run_trial24.sh $S/fullread/R-NS06/base0`.

Read the patched prop:ii-d-3-6 (statement and whole proof) and both Step 6s yourself, before reading the writer's
reasoning. Then check, independently:

1. **The gap.** Is it real at t_(*,−) = ½ as printed? Could u = 0 on {t^♭ < 1}, or anything else in the text,
   already save the step? Is t_(*,−) − ½ > 1 (staying inside Ω) really unavailable, because B must be elliptic on all
   of R over Ω_* and the e_− term must sit where u = 0?
2. **The repair's statement.** The ω_0 scaling of every gap (½, ⅜, ¼, ⅛ of λ) and the new condition. Is ω_0 = 1 the
   old statement exactly? Is the one sentence about [Hin26c, Proposition 7.9] accurate?
3. **P^ext in the collar.** That P^ext has the normal form eq:ii-e-1-1 there and that eq:ii-b-7-4, lem:ii-c-4-1 and
   lem:ii-d-3-4 hold for it on t_* ∈ [1 − η_0, 1]; that h_I is the h_I of eq:ii-e-1-2, so that lem:ii-e-1-2 (iii)
   gives Re_(h_I) p_1 ≥ p̄_1 − 2δ′ there.
4. **The threshold.** Q_ε ≥ 4(p̄_1 − 2δ′ − ½ − α_I) = 8δ′ at R in the collar and ≥ 12δ′ over Ω; c = 4δ′; that every
   later step of the proof that used the old constant still closes.
5. **The supports**, in exact arithmetic for t_(*,−) = 1, ω_0 = η_0/2, λ ≤ ω_0/8: supp Ψ ⊂ {t^♭ ≥ 1 − 7η_0/32};
   the set of φ_E; its part on R in {t^♭ ≤ 1 − 3η_0/16 − λ/8}; the e_− kernel quantised within η_0/32 of the diagonal
   in t_*, inside {t_* < 1 − η_0/8}², hence in {t^♭ < 1}² where u = 0, with K close to ℐ⁺ (|t^♭ − t_*| < η_0/32).
   Is the order −∞ change really absorbed by ‖χ̃u‖?
6. **Both Step 6s**: B elliptic on R ∩ {t^♭ ≥ 1}; the points of E over (ℐ⁺)°; V_(I,out) a neighbourhood of
   R ∩ {t^♭ ≥ 1}; the Conclusions. The remark at lines about 1286–1291 (t_(*,−) lowered by less than 3η_0/4, kδ′ below
   that room); prop:ii-d1-3-2 for P^ext (lem:ii-d1-3-1 (b) from lem:ii-c-3-4's normal form, by lem:ii-e-1-2 (ii),
   (iii), as in lem:ii-e-4-2); sec:s06-remarks (1); Chapter 19's lem:ii-f1-2-1 (b).
7. **Order of choices and circularity.** η_0 depends only on P, α_I, h_I, fixed before Step 6; nothing in
   lem:ii-e-1-2, eq:ii-e-1-1, lem:ii-e-1-1, eq:ii-e-1-2 or Seeley's operator uses a result of Chapter 16; no new loop.
8. **Every later use** of prop:ii-d-3-6, both Step 6s and the changed remark, in all chapters (the writer's section 5
   lists them; check the list is complete by searching the labels yourself), and Chapter 49's count (d = 20,180 must
   stand: no new site and no new increment).
9. **The name η_0**: Chapter 16 also uses η_0 as a local constant in the proof of prop:ii-d-4-2. Say whether the
   scopes meet; if they do, rename the local one in your set.
10. Grade anything you find M / m / n ("REPAIR NEEDED" if it needs a new argument of more than a few sentences).

## What to deliver

- $S/fullread/R-NS06/REVIEW.md: your verdict on the gap and on the repair (CONFIRMED, CONFIRMED WITH CHANGES or NOT
  CONFIRMED), points 1–9 one by one, every use with a verdict, grades and confidence.
- $S/fullread/R-NS06/patches.final.json only if you change the set: the whole set, in its format, each "old"
  occurring exactly once at its turn in the order of run_trial25.sh; it will replace N-S06's set.
- $S/fullread/R-NS06/checks/: any checks, and, if you change the set, a script applying it in merge order and running
  assemble.py --check and lint.py --chapters in a tree under $S/fullread/R-NS06/ (copy assemble.py, lint.py, STYLE.md
  and OUTLINE.md from the paper's directory beside a chapters/ directory); both must report 0. Do not use
  $S/merge/check.sh: it rewrites a shared directory another agent may be using.

## House rules for chapter text

- New lines at most 120 characters. No wrapped line may begin with "|", "=", "-", "+", "*", ">" or "N." (a number
  and a full stop).
- No file names, program names or code in chapter text.
- Keep labels and the paper's notation; do not renumber.
- Do not read or cite method/, drive/, extracted/ or recovered/.

Hand back with the files' md5s and a short report.
