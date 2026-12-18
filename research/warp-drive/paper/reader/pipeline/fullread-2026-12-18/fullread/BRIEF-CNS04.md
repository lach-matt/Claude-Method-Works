# Brief C-NS04: confirm the final repair set for N-S04-M1 (Chapter 14, second form of hypothesis (B))

You are the confirming reader, the last step of a writer → reader → fix → confirm chain, in the reader's edition of
"Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes". The paper is at
/home/user/Claude-Method-Works/research/warp-drive/paper/reader/ (chapters in chapters/). Printed chapter numbers:
23-s04-compactified.md is Chapter 14, 25-s06-regularity.md Chapter 16, 26-s07-energy.md Chapter 17,
28-s09-forward.md Chapter 19, 71-explicit-constants.md Chapter 49. Scratch root:
S=/tmp/claude-0/s/973586964190/scratchpad. Your directory: $S/fullread/C-NS04/. Write nothing in the repository.

## The chain so far

- N-S04 ($S/fullread/N-S04/FINDINGS.md) found N-S04-M1: hypothesis (B) of thm:ii-a1-5-4 needs 𝖧𝗌 ≤ 0 on a
  neighbourhood, while the later uses cite a sign given only on the characteristic set.
- R2-AF ($S/fullread/R2-AF/REVIEW.md) confirmed it and recommended route (b).
- W-NS04 ($S/fullread/W-NS04/REPAIR.md) wrote route (b), a second form of (B), in 17 patches.
- R-W-NS04 ($S/fullread/R-W-NS04/REVIEW.md, md5 239d8e5c) confirmed every step of the second form, gave written
  arguments for the three residual steps, and added three patches. Its final set is
  $S/fullread/R-W-NS04/patches.final.json (md5 167e3196, 20 patches: W-NS04-1..17 verbatim, then):
  - R-W-NS04-1 (m), Chapter 14: the proof of prop:ii-a-9-9 (about s04:2832) still named a neighbourhood with
    𝖧𝗌 ≤ 0, the first form only, while Chapter 16's (P1_k) and Chapter 49's (D11) use it in the second form;
  - R-W-NS04-2 (n), Chapter 16, (P2): near ℐ⁺ the backward segments leave Ω itself; four sentences bring in
    Chapter 17's P^ext (lem:ii-e-1-2) and its paragraph "The order on the extension region" (a forward reference);
  - R-W-NS04-3 (n), Chapter 17, the r-slab definition: the sign is now asked "over it and near its initial faces,
    across which the backward curves of [[lem:ii-e-5-3]] leave it", plus the order below {t^♭ = 1}.

## What to do

Build the text as the merge will print it: `sh $S/merge/run_trial18.sh $S/fullread/C-NS04/base` (it copies
chapters/ there and applies every confirmed list and the pending repairs, R-W-NS04's set among them; it writes
nothing else). Then:

1. Confirm the three additions in full: their mathematics, that the forward reference in R-W-NS04-2 is not circular
   (nothing Chapter 17 proves about P^ext may depend on Chapter 16's results that use (P2)), that R-W-NS04-3 is
   vacuous for the orders the paper constructs as R-W-NS04 says, and that each reads correctly in its paragraph.
2. Read the repaired passages once more as printed: the statement and hypothesis (B) of thm:ii-a1-5-4 with its second
   form, the paragraph "The second form" in the proof of prop:ii-a1-5-3, and every site the 20 patches touch. You
   need not redo R-W-NS04's checks; look for anything a reader of the final text would trip on — a symbol used before
   it is defined, a clash with an existing symbol, a reference to the wrong form, a sentence that no longer parses.
3. Confirm the later uses R-W-NS04 lists still hold in the printed text, including Chapter 49's count d = 20,180.

Grade anything you find M / m / n ("REPAIR NEEDED" if it needs a new argument of more than a few sentences).

## What to deliver

- $S/fullread/C-NS04/CONFIRM.md: a verdict (CONFIRMED, CONFIRMED WITH CHANGES or NOT CONFIRMED) for each of the three
  additions and for the set, with reasons, grades and confidence.
- $S/fullread/C-NS04/patches.final.json only if you change the set: then the whole set in its format
  ({"id","file","old","new"}), each "old" occurring once in the unpatched chapter and once at its turn in the merge
  order; it will replace R-W-NS04's. If you change nothing, write no patch file.
- $S/fullread/C-NS04/checks/: any checks you run, and, if you change the set, a script applying it in merge order and
  running assemble.py --check and lint.py --chapters in a tree under $S/fullread/C-NS04/ (both must report 0). Do not
  use $S/merge/check.sh: it rewrites the shared directory $S/merge/tree, which another reader may be using.

## House rules for chapter text

- New lines at most 120 characters. No wrapped line may begin with "|", "=", "-", "+", "*", ">" or "N." (a number
  and a full stop).
- No file names, program names or code in chapter text.
- Keep labels and the paper's notation; do not renumber.
- Do not read or cite method/, drive/, extracted/ or recovered/.

Hand back with the files' md5s and a short report.
