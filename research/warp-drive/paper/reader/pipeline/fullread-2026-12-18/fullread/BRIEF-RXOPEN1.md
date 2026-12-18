# Brief R-XOPEN1: read X-OPEN's repair of the order of constants in Chapter 38 (thm:iv3-2-1, step (ii))

You are an independent reader in the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency
Limits of Vacuum Spacetimes". The paper is at /home/user/Claude-Method-Works/research/warp-drive/paper/reader/
(chapters in chapters/; 45-s26-*.md is printed Chapter 37, 46-s27-nonlinear.md Chapter 38). Scratch root:
S=/tmp/claude-0/s/973586964190/scratchpad. Your directory: $S/fullread/R-XOPEN1/. Write nothing in the repository.

## The finding and the repair

A second reader (R2-O, $S/fullread/R2-O/REVIEW.md, the out-of-unit note in "Own findings") noted, at low confidence,
that 46:287 lowers c "which nothing chosen before it depends on", while 45:121–126 makes R₀ depend on lem:iv2-2-1's c.
X-OPEN ($S/fullread/X-OPEN/REPORT.md, md5 bfe7fef9, Item 1) settled it as grade m:
- the sentence at 46:288 is false as written but harmless alone (n): R₀ (and r_ext, r_1) depend on c only through the
  first step of lem:iv2-2-3, where prop:iv-4-1 is used with δ = c/8 and ρ₁ = ρ₁(δ); once lowered, c is used only for
  geometry;
- the real dependence is in step (ii) of the proof of thm:iv3-2-1 (46:729–731), which runs "the first step of
  lem:iv2-2-3, unchanged" on {ρ′_I > c_♮/4}: at that threshold it needs r_1 above a bound in c_♮, but c_♮ is fixed
  after r_1 (c_♮ < 4/r_1), which is circular; at the original c it covers only {ρ_I > c/4}, leaving a band with no
  H^(k+4) bound that (iii) needs;
- the fix re-cites a bound already proved: Step 3 of thm:iv2-2-4, on Ω_(ext,r_1) with the original c, bounds u in
  H^(k+4)_b where ρ_I > c/4 and u − χ_c u in the edge-b space on Ω_c; ρ′_I − ρ_I = (T″ − 2)ρ₀ρ_I with ρ₀ bounded, so ρ_I
  is bounded below wherever ρ′_I > c_♮/4; where x_I is bounded below the edge-b space is the b-space with an
  equivalent norm (45:174–178); so prop:iv-4-1 is never used at c_♮.
- Patches, all in 46 ($S/merge/extra/xopen-item1.json, md5 05f4d393, ids XOPEN-1..4): XOPEN-1 introduces c_ext, the
  c with which R₀ was fixed, and fixes c ∈ (0, min(c_ext, 1/R_9)]; XOPEN-2 makes the exterior steps of thm:iv3-2-1 use
  c_ext; XOPEN-3 turns lem:iv3-1-1's "and r_ext large" into "(r_ext as above)"; XOPEN-4 rewrites step (ii).
X-OPEN's confidence in the fix is "fairly high", resting on two points: ρ′_I and ρ_I are read in the same chart,
translated in t; and the edge-b and b spaces agree wherever x_I is bounded below.

## What to do

Build the text as the merge will print it: `sh $S/merge/run_trial22.sh $S/fullread/R-XOPEN1/base` (it applies every
confirmed and pending list, X-OPEN's among them; it writes nothing else). Then, independently:

1. Decide whether the circularity in step (ii) is real, by tracing the order in which Chapters 37–38 fix c, R₀, r_ext,
   r_1, R_9, T″, c_♮ and the rest.
2. Check the repair: the two points above; that Step 3 of thm:iv2-2-4 gives exactly the bounds re-cited, on the set
   needed; that the band is covered; that c_ext is used consistently in every place the old c was meant (search all
   of Chapter 38 and every later chapter that cites its constants); and that XOPEN-1's new range for c is compatible
   with every later use of c.
3. Check every use of thm:iv3-2-1 and lem:iv3-1-1 in later chapters, the front matter, 03-theorems and 90-scope.
4. Grade anything you find M / m / n ("REPAIR NEEDED" if it needs a new argument of more than a few sentences).

## What to deliver

- $S/fullread/R-XOPEN1/REVIEW.md: verdicts with reasons, every use with a verdict, grades, confidence.
- $S/fullread/R-XOPEN1/patches.final.json only if you change XOPEN-1..4: the whole set (four or more), in its format
  ({"id","file","old","new"}), each "old" occurring exactly once at its turn in run_trial22.sh's order; it will replace
  xopen-item1.json.
- $S/fullread/R-XOPEN1/checks/: any checks, and, if you change the set, a script applying it in merge order and
  running assemble.py --check and lint.py --chapters in a tree under $S/fullread/R-XOPEN1/ (copy assemble.py, lint.py,
  STYLE.md and OUTLINE.md beside a chapters/ directory); both must report 0. Do not use $S/merge/check.sh.

## House rules for chapter text

- New lines at most 120 characters. No wrapped line may begin with "|", "=", "-", "+", "*", ">" or "N." (a number
  and a full stop).
- No file names, program names or code in chapter text.
- Keep labels and the paper's notation; do not renumber.
- Do not read or cite method/, drive/, extracted/ or recovered/.

Hand back with the files' md5s and a short report.
