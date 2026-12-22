# Brief R-W-NS04: read W-NS04's repair of N-S04-M1 (Chapter 14, thm:ii-a1-5-4 hypothesis (B))

You are an independent reader for one repair in the reader's edition of "Five-Dimensional Vaidya Black Holes as
High-Frequency Limits of Vacuum Spacetimes". The paper is at
/home/user/Claude-Method-Works/research/warp-drive/paper/reader/ (chapters in chapters/). Printed chapter numbers:
23-s04-compactified.md is Chapter 14, 25-s06-regularity.md Chapter 16, 26-s07-energy.md Chapter 17,
28-s09-*.md Chapter 19, 71-explicit-constants.md Chapter 49. Scratch root: S=/tmp/claude-0/s/973586964190/scratchpad.
Your directory: $S/fullread/R-W-NS04/. Write nothing in the repository.

## History

1. N-S04 ($S/fullread/N-S04/FINDINGS.md, md5 80124b38) found N-S04-M1, graded M: hypothesis (B) of thm:ii-a1-5-4
   asks for 𝖧𝗌 ≤ 0 on a neighbourhood in phase space, the proof of prop:ii-a1-5-3 uses that neighbourhood, and the
   uses at s06 (about lines 1045–1049, 1111–1114, 1638–1640), s07 (722, 1287) and s09 (543, 615) cite a sign that
   their sources (s05 prop:ii-c-5-1 (2), s07's slab orders, s09 lem:ii-f-7-3 (b)) give only on the characteristic
   set or on ∂Σ^±. It also found n1 at s07:722, now patched (N-S04/patches.final.json, applied before the repair).
2. R2-AF ($S/fullread/R2-AF/REVIEW.md, md5 d46cc41a) confirmed the gap, recommended route (b), listed six items the
   repair must cover, corrected an order (q_ε has order 2𝗌 − m + δ), resolved the Chapter 49 (D5) question (the
   increment stays 2; d = 20,180 stands) and raised a tentative n about segments passing into Ω∖Ω_* and s07's
   r-slabs.
3. W-NS04 ($S/fullread/W-NS04/REPAIR.md, md5 67f5794d; patches.json, md5 973cbfd0, 17 patches) wrote route (b): a
   second form of (B) asking for 𝖧𝗌 ≤ 0 only at the points of Char(L) in a neighbourhood of the segments, added as a
   paragraph "The second form" in the proof of prop:ii-a1-5-3. In outline: 𝖧 ≠ 0 on γ gives |dℓ_∞| ≥ c_ℓ near Char
   uniformly up to the faces (ℓ_∞ := ρ_∞^m ℓ); a gradient-flow retraction onto Char and Hadamard's lemma split
   𝖧_f𝗄 = f_− + g̃ℓ_∞ with f_− ≤ 0; f_− replaces 𝖧_f𝗄 in Q_ε; the leftover term is the symbol of
   Υ_ε = Ǎ_ε^* Op(υ) Ǎ_ε L with υ = 2ζg̃ρ_∞ log ρ_∞⁻¹, q_ε = ǎ²υ of order 2𝗌 − m + δ and Υ_ε of order 2𝗌 + δ; it is
   absorbed in lem:ii-a1-4-1 by a weak × strong limit in Step 1 and by eq:ii-a1-4-4 with (c) in Step 2, for δ ≤ ½;
   perturbations use c_ℓ/2 and η_ℓ/2. Patches: 9 in s04, 3 in s06, 1 in s07 (line 1287), 4 in Chapter 49. Route (a)
   was rejected because it would change prop:ii-c-5-1 (2), which s08, s10, s18, s19 and Chapter 65 use. W-NS04 judged
   R2-AF's tentative n real, pre-existing and independent of the route, and left it unpatched with a recommended
   direction. Its confidence is about 85 %, the residual risk in three prose-level steps: the b-frame lower bound at
   the faces; the uniform Lipschitz bounds for z and y up to the faces; curve length across ρℬ charts.

## What to do

Read the text as the merge will print it. Build it with `sh $S/merge/run_trialNS.sh $S/fullread/R-W-NS04/base`
(it copies chapters/ to that directory and applies every confirmed patch list and then W-NS04's patches; it writes
nothing else). Then, independently and before relying on W-NS04's scripts:

(a) Decide whether the gap is real, with your own argument or model.
(b) Check every step of the second form: the lower bound |dℓ_∞| ≥ c_ℓ uniformly up to the faces; the retraction and
    the Hadamard split and the sign of f_−; the symbol and order of Υ_ε and q_ε; the absorption in both steps of
    lem:ii-a1-4-1 and the condition δ ≤ ½; the perturbation clause, including the case where Char(L′) misses the
    box. Give each of the three residual steps a written argument or a counterexample.
(c) Check every later use: s04's structural citations (about lines 27, 489, 1421, 1563, 2345, 2380, 2498); s06
    (including 212 and 303); s07 (722 and 1287); s09 (543 and 615 — is lem:ii-f-7-3 (b) really stated on the
    null-bicharacteristic flow, so that it gives the second form?); Chapter 49's (D5) list, orders, increment and
    d = 20,180, and the boxes [−71, 71] and [−51, 38] at all 13 parameter sets. Search all chapters, the front matter,
    03-theorems and 90-scope for thm:ii-a1-5-4, prop:ii-a1-5-3 and lem:ii-a1-4-1.
(d) Check that R2-AF's six items are covered.
(e) Judge R2-AF's tentative n (Ω∖Ω_*, s07's r-slabs). If it is real and a short patch closes it, write the patch.
(f) Grade anything you find M / m / n ("REPAIR NEEDED" if it needs a new argument of more than a few sentences).

## What to deliver

- $S/fullread/R-W-NS04/REVIEW.md: verdicts on the gap and each step, every later use with a verdict, the six items,
  the tentative n, grades, confidence.
- $S/fullread/R-W-NS04/patches.final.json only if you change W-NS04's set or add to it: then the whole set, in its
  format ({"id","file","old","new"}), each "old" occurring exactly once in the unpatched chapter and once at its turn
  in the merge; it will replace W-NS04/patches.json. If you change nothing, write no patch file.
- $S/fullread/R-W-NS04/checks/: exact checks with negative controls where a check can fail, and a script that
  applies your final set in the merge order and runs `sh $S/merge/check.sh <dir>` (both must report 0).

## House rules for chapter text

- New lines at most 120 characters. No wrapped line may begin with "|", "=", "-", "+", "*", ">" or "N." (a number
  and a full stop).
- No file names, program names or code in chapter text.
- Keep labels and the paper's notation; do not renumber.
- Do not read or cite method/, drive/, extracted/ or recovered/.

Hand back with the files' md5s and a short report: verdicts, any changes, checks run, confidence.
