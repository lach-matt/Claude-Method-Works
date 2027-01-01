# The second reader on "seems weaker": our superposition seen from inside (item 920: sums, print)

*[Item 1033, which light is meant here. Its sums use: the oldest light in our sky (heat of the hot start). Elsewhere
the word means small weight. «light alone» is the oldest light taken by itself. (`LIGHTKINDS-1033.md`)]*

*[Second reader, 2026-12-29.]* `lemmas/check_seems_920.py` (own code, own sky spectra by the code CAMB with own steps;
k01 to k19, 19 broken copies caught, 5 s). `lemmas/CheckSeems920.lean` (Lean core, 7 broken copies refused). Theirs run:
18 of 18 and 20 of 20, broken copies caught, their Lean step passes. S, P: `SEEMS-920.md`, `SEEMSPRINT-920.md`. 441,
459, 746, 908 hold. **READ by me** (passages): 2609.40176; 2506.20707; 2511.04733; 2504.20038; 1511.04441; 1605.08439;
1704.03461; 1701.07039; 2302.05873; 2504.16932; 2606.20795; 2612.18978. *P's other works: not opened.* **Words** as in S
and P. *Smear*: how much more smeared the rings are than the plain law says (1 = just as much). *Map*: the same strength
read from a map of the bent light. *Warmth*: how far a sky's length is off at one temperature. *Error*: one standard
error.

**Verdict.** *S's theorem holds, for the pace and not for the pull; from inside the effect is nought but for our own
least motion; S's edge and P's fog are weaker than told; S's blur is nearly shut as S builds it.* (1) The number S asks
to look up is in print, and settles nothing: 1.037(37), where a weaker G asks 1.00 and the blur 1.10. (2) Two of P's
four slips aren't there in the data from which the hint was read. (3) P's fog test can't tell what P says it tells. (4)
**One fit with data that exist can decide: the hint again, with the smear free and the map in.** It isn't done. *[Done
since, 927: the blur is out as the hint's maker, `FIT-927.md`.]*
## 0. What goes against the pages, strongest first
1. **A lens map does see a blur, if the blur is made patch by patch** (own sum, k14; READ, 1605.08439: the two "share
   the same structure"; 1704.03461). It answers to a patch-wide stretch by half. Rings unlike by 0.84 in 100 in patches
   over two degrees wide would stand out in the maps by 2.4 to 3.6 errors; the trade of atoms by 5.
2. **The trade has been in print for some fifteen years, and has a top:** 6.6 in 100 (95 in 100; READ, 1704.03461,
   abstract, table 3; my sum gives 1.8 errors at that top). The hint asks 11 to 13 by my fit, not 6 to 10. *So it can
   be 0.22 to 0.27 of the hint's 0.8 in 100, a third at most.* One hand found 8 in 100 liked at 2.3 errors in 2017,
   with older data and the maps' own answer left out (READ, 1701.07039).
3. **P's light things and bend: two slopes come from the step taken** (k15). P moves one way only and holds today's
   pace, so the rings shift too far for a straight line. By that road I get P's 0.026 and 0.22; both ways, ring angle
   held: 0.0145 and 0.63. And the hint's own light has 3.03(14) kinds and a bend *inward*, −0.013(6) (READ, 2511.04733,
   8.3, 8.4).
4. **A fog of 0.074 takes only 0.21 off the 0.8** (k16; P's own slope says the same). All of it asks 0.113.
5. **Shared bits that are a fixed number do nothing at the edge** (exact, k08): the rule counts only what grows with
   it.
## 1. The theorem: who reads many skies as one
- **My proof** (exact, any number of skies; Lean `lack_is`, `never_faster`). Give each sky its share w, pace u and
  weight u². Then *(shares × mean weight) − (mean pace)² = every pair once: w₁w₂(u₁ − u₂)².* That is never below
  nought, and it is nought only if all the skies that have a share keep one pace. **Holds.**
- **Conditions, and each is needed.** (i) Flat skies, or the bend counted: one sky bent outward turns the sign (Lean
  `bend_turns_it`). (ii) Shares not below nought (`unfair_turns_it`). (iii) *Pace and weight read as plain means with
  the same shares.* If the weight is read from lengths or as a middle of ratios, the sky seems *stronger* (k02). S's
  "never" needs these words. (iv) A clock that tells the skies apart: by age all flat skies of dust have one pace.
- **In our sky with matter, light and dark energy: holds** (k03). Paces unlike by 9.0 in 100 give 0.8 in 100 at first
  light, which is matter per heat unlike by 24. The same skies then lack nought at three minutes, 1.4 at 1 + z = 11 and
  0.13 now. *So P's "at all times alike" falls* (READ, 2302.05873, eq. 25: it goes as 1 + w).
- **For the pull it doesn't hold.** *How fast the pace slows* is straight in the weight: its mean lacks nothing (exact;
  `braking_plain`). *The pull between clumps* turns round: heavier skies have larger clumps, so it seems too
  **strong,** by 4.7 in 100 at first light, 5.7 later (k04, estimate; the sign exact, `clumps_stronger`). **Say "grows
  too slowly for its weight".**
- **3.3 in 100 against powers of ten: no clash, three rulers** (k05). *(a)* P's 3.3 is a spread of warmth, not of pace;
  in pace it is 4.9. *(b)* P's law compares with the plain sky at the same warmth, S with the mean weight of the same
  skies; there the asked spread is 6.0 in warmth, 8.9 in pace. P's 3.3 would leave S a lack of only 0.24. *(c)* The
  powers of ten are what least motion *has:* 1e-61. I get P's 15/4 by a road of my own, and it hangs on a choice: 27/8
  if the plain sky is matched in length and not in time.
- *P's 1e-5 is a top, too:* waves of the common kind, that carry all stuff alike, do nothing here (READ, 2302.05873,
  II).
## 2. From inside one sky
- **"Nought (exact)": holds with a change.** S's Lean step says u² = u²; it writes the claim down and doesn't show it.
  And a sky of one sharp pace has no size at all; one that has a size keeps a spread, by S's own s04. **So: nought but
  for 1e-122 now, 5e-114 at first light** (k06). *That is 908 to the letter, and 120 powers short.*
- **Can one inside see the mean? I find three honest ways; each has its cost.**
- *One gravity for all skies, pulled by the mean.* Then pace² = mean weight, exactly: **no lack** (k07), and clumps
  look too faint. Cost: the hint's sign; and 1981 shuts it out, if nothing is ever dropped (907).
- *What our sky holds no record of.* There one must take the mean, and the theorem's lack is real for us. Cost: the
  pace *is* on record. Such skies' rings differ by 2 in 100, and the smear would read 1.6; it reads 1.06(3). At two
  errors up the pace can hide 0.18 of the 0.8 (k12).
- *The mean over far places of our own sky.* A blur and a slower mean pace. Cost: no other universe is in it; maps see
  it (0.1); common waves give nought (1).
- **So M's 212 and 685 aren't touched, and don't help here:** the whole may be the superposition, and each who is in it
  still reads one sky. *To have it otherwise the law needs a piece that joins two skies (question 6);* then sign and
  size have to come from that piece, and nobody has written it. The board's "by 907 the overlap fades" stands.
## 3. The edge that shares 0.81 in 100 more
- **g = 1/(1 + x): holds** on print's rule, sign and "same at all times" too (k08). Asked: 2.6e120 bits; short of 403
  by 117.8, of the hole's by 18.9 to 16.8. **The arithmetic holds; the comparison falls:** 403 and the hole's ways are
  fixed numbers and drop out (0.5). To keep x they would have had to grow 5e8 times since first light, as the edge did.
- *And what two sides share can't be made to grow by anything done on each side alone* (recalled, a theorem of quantum
  law): bits shared at birth would need the neighbour's touch ever since. So it is the wrong kind, not only too few.
## 4. The blur
- **How good is S's small model? Good here** (k11, own full spectra, noise set until the errors meet print's: 0.0037,
  0.0025, 0.0022 for g, 0.033 for the smear). It asks 8 in 100 more smear and rings unlike by 0.79; I get 9 to 11, and
  0.84 to 0.87. *Its heat isn't good:* it leaves the sign open; full spectra say +0.25 for a hole's heat in the light
  alone, +0.02 with distances: **never weaker.** "A neighbour's smooth weight has the wrong sign" **holds** (k15).
- **Is it shut out by the measured smear? No.** The hint's own data: smear 1.063(33) (READ, 2511.04733, 8.1), map
  1.025(17) (READ, 2504.20038): ratio **1.037(37)** (estimate: each is held against its own plain law). One group's fit
  of both: 1.079(38), 1.041(31) (READ, 2506.20707, eq. 60): 1.037(48). Off a weaker G by 0.8 to 1.0 errors, off the
  blur (1.10) by 1.4 to 1.8 (k12).
- **By the map in the hint's own fits:** S's "shrinks to 0.3" is 0.3 to 0.5 here. Print's three pairs stand 0.8 to 3.6
  errors off the blur, 0.7 to 2.1 off a weaker G (k13). *Leans against the blur; decides nothing.*
- **So "alive" holds with a change.** Not in patches over two degrees (0.1), not as the trade (0.2). Left: patches
  finer than that, where a ring width of one's own hardly means anything, or a smear along the depth of first light.
  Neither has a maker. *It was found knowing the hint, as S says itself.*
## 5. P's straight-line fit
- **Too much lensing, −0.6: holds** (mine −0.6; light alone −0.5). But 1.083(25) is no new reading: the light alone has
  1.052(32), and its authors call the rest "a rephrasing" of the strain (READ, 2506.20707, VII.D.1).
- **Fewer light things, −0.6: falls.** −0.3 in the light alone, −0.02 with distances, and gone from the hint's own
  data.
- **Bend outward, −0.4: holds with a change:** −0.3; light alone +0.2, and there the sky bends inward.
- **Thicker fog, −0.45 for 0.09: holds.** The first growth's term, and "too far little" for a mark on the widest waves:
  not redone; the widest angles' 0.17 errors are right (k09).
- **The test "fog to 0.002" falls as put.** If the fog is 0.060, this way is shut; if it is 0.074, three quarters of
  the hint are left and nothing is told. *Nor is it new:* the hint's authors name it (READ, 2609.40176, after S5),
  others have pressed for it since 2025 (READ, 2504.16932). 0.074 is only the floor of what the strain asks; its middle
  is 0.090(10) (READ, 2606.20795, fig. 4).
## 6. Do the pages agree?
- **Yes on the main thing:** nothing from outside gives the hint in size; the widest angles don't carry it; what weighs
  has the wrong sign; the old excess of smear is the way in which "seems" could be true.
- **Mend:** 3.3 against 9 (1); "same at all times" (S no, P yes: S is right); more heat (S open) and fewer light things
  (P weaker): one law, P's sign, half its size; S's error "0.05" against P's 0.025 to 0.032: smear alone against smear
  and map as one; one test each: S's is the better one.
- **With 907 and 914: agree** (3.3 errors, 6.4 of 8.6, 1981, 1.011(18), 2e-63). *A seam:* 907 calls the fit "days"; a
  spectrum takes 2 s here, so a chain of some 10,000 takes hours, once the data are fetched (estimate).
- **The board's first thoughts:** for (a), "the kind of place fits", **falls;** for (b) READ now: that term is gone
  before first light; for (c) holds, but the laboratory isn't in the fit: *compared are the sky's pace and the pull
  between its own clumps.* Against (b): 1e-61 counts squared, 1e-122. Against (a), (c), (d) hold.
- *S's loose neighbour holds* (k17): if only 2.4 in 100 of all matter were theirs, our pull would fit; but theirs on
  itself would then be 213 times that of all matter.
## 7. The best plain answer, and what would settle it
**Not yet for "seems"; no, so far, for the reason.** *"Seems":* left-out things can read as a weaker pull, and the
smear leaves room. *"Our superposition":* from inside it gives nought. *"The edge":* the hint isn't read there. **What
settles it, with open data:** the hint's fit with the smear free and the map in. The error of g then grows from 0.0022
to only 0.0027 (k16), so a true 0.8 would still stand at 3 errors. *If the lack stays, the blur and the old excess are
out, and it counts against 638; if it goes, "seems" was right.* Beside it one number for blur by patches, from the
map's widest waves. **Owed: I couldn't fetch the data here; it needs the three groups' cleaned spectra, the joint map
and the 13 distances.** *Surest:* k01, k05, k08. *Least:* k13, and what lies under two degrees.
> **One who saw many skies as one would find a sky that grows too slowly for its weight. We see one.**
## 8. Words to change (¦ is the table's line; each old text stands once; mark Q2)
*In both pages the whole part "For M, in plain words" gives way to the text at this page's end.*
| page | old → new |
|---|---|
| **In `SEEMS-920.md`:** | «No second reader yet.» → «Second reader: `CHECK-SEEMS-920.md`; its corrections are worked in and marked Q2.» · «**Who reads many skies as one finds a sky that pulls too weakly, never too strongly (theorem). But we are» → «**Who reads many skies as one finds a sky that grows too slowly for its weight, never too fast (theorem; for flat skies, pace and weight read with the same shares; Q2). But we are» · «inside one of them, and there the lack is nought (exact). And what» → «inside one of them, and there the lack is nought but for our own least motion, 1e-122 (Q2). And what» · «yet, but they leave a mark that no weaker G has.» → «yet, but they leave a mark that no weaker G has. *(Q2) As patches over two degrees wide the lens maps nearly shut it; as a trade of atoms it can be a third of the hint at most.*» · «Each sky of the sum keeps the plain law by itself (exact; Lean `one_sky_plain`). The» → «Each sky of the sum keeps the plain law by itself (that is how the sum is built; Lean `one_sky_plain` only writes it down; least motion leaves 1e-122 now, 5e-114 at first light, Q2). The» · «paces unlike by 0.09 ¦» → «paces unlike by 0.09, warmth by 0.06 (Q2) ¦» · «¦ **C2** heat; fading dark energy ¦ **open** ¦ – ¦ 0.17 kinds: −0.17 to +0.28; 0.05: −0.07 to +0.36 ¦ 5 times or so ¦» → «¦ **C2** heat; fading dark energy ¦ **heat: never weaker (Q2);** dark energy: open ¦ – ¦ 0.17 kinds: +0.25 in the light alone, +0.02 with distances (full sky spectra, Q2); 0.05: −0.07 to +0.36 ¦ – ¦» · «short); the edge would hold more than the rule's top; and» → «short); *(Q2) bits that are a fixed number, as the 403 and the hole's ways, drop out of the rule altogether, for it counts only what grows with the edge (exact); to stay at 0.0081 they would have had to grow 5e8 times since first light;* the edge would hold more than the rule's top; and» · «So g = 1/(1 + s²), s how far the paces differ (s03).» → «So g = 1/(1 + s²), s how far the paces differ (s03). *(Q2) That is the pace for the weight. How fast the pace slows lacks nothing (exact), and the pull between clumps comes out too strong, by 5 to 6 in 100.*» · «8 in 100 more smear reads as −0.8. Rings unlike by 0.79» → «8 in 100 more smear reads as −0.8 (9 to 11 by full sky spectra, Q2). Rings unlike by 0.79 (0.84 to 0.87, Q2)» · «It asks 6 to 10 in» → «*(Q2) Print has known this trade for some fifteen years.* It asks 11 to 13 (Q2) in» · «print's limit is near 6 (recalled). And a lens map sees no blur: with it the lack should shrink from 0.8 to 0.3» → «print's limit is 6.6 (95 in 100; READ, 1704.03461), so it can be a third of the hint at most (Q2). A lens map sees half of any stretch that fills a patch of two degrees or more, by 2.4 to 3.6 errors here, and hardly any of a finer one (Q2); with the map the lack should shrink from 0.8 to 0.3 to 0.5 (Q2)» · «stars added (READ, 2609.40176), 2 errors off.» → «stars added (READ, 2609.40176); three pairs of print's fits stand 0.8 to 3.6 errors off the blur, 0.7 to 2.1 off a plain weaker G (Q2).» · «¦ **none** ¦ **8 in 100** ¦ none ¦ 7 in 100 ¦» → «¦ **none** ¦ **10 in 100** (Q2) ¦ none ¦ 7 in 100 ¦» · «Blur asks 1.08, a» → «Blur asks 1.10 (Q2), a» · «the error is some 0.05 (recalled), under 0.03 is wanted.» → «*(Q2) it is in print: 1.063(33) over 1.025(17) in the hint's own data (READ, 2511.04733; 2504.20038), so 1.037(37); 1.037(48) by 2506.20707, eq. 60. It settles nothing.* Under 0.03 is wanted. *(Q2) Better: the hint's fit again with the smear free and the map in; the error of g is then 0.0027.*» · «**Stands as a thought, 17 powers short at best:**» → «**Stands as a thought, 17 powers short at best, and the bits we know are of the wrong kind (Q2):**» · «- **Alive:** the blur.» → «- **Alive, but narrowed (Q2):** the blur, if it isn't made in wide patches or by a trade of atoms.» |
| **In `SEEMS-920.tsv`:** | «0.17 kinds at most	open	-	reads as -0.14 (-0.17 to +0.28) in 100	5 times or so» → «0.17 kinds at most	never weaker (Q2)	-	+0.25 in the light alone, +0.02 with distances, in 100 (Q2)	-» · «nothing known; atoms against dark weight 6 to 10 in 100» → «nothing known; atoms against dark weight 11 to 13 in 100, print allows 6.6 (Q2)» · «right, never the other way» → «right, never the other way, for the pace and flat skies (Q2)» |
| **In `SEEMSPRINT-920.md`:** | «No second reader yet.» → «Second reader: `CHECK-SEEMS-920.md`; its corrections are worked in and marked Q2.» · «None of them needs another universe.*» → «*(Q2) In the data from which the hint is read two of them aren't there: 3.03(14) kinds of light things, no bend outward (READ, 2511.04733, 8.3, 8.4).* None of them needs another universe.*» · «fall to 1.8 if its value stays.» → «fall to 1.8 if its value stays (with the lens map in it grows only 1.2 times, Q2).» · «¦ **−0.6;** light alone −0.5 ¦ alive, 1.6 to 3.3 errors ¦» → «¦ **−0.6;** light alone −0.5 ¦ alive, 1.6 to 3.3 errors; smear alone in the hint's own data 1.063(33) (READ, 2511.04733, 8.1, Q2) ¦» · «¦ light alone 2.82(12), not 3.044 ¦ **−0.6** in the light alone ¦ 1.9 errors; helium against ¦» → «¦ light alone 2.82(12), not 3.044; in the hint's own data 3.03(14) (Q2) ¦ −0.3 in the light alone, nought with the maps (own steps both ways, Q2) ¦ gone from the hint's own data (Q2); helium against ¦» · «¦ **−0.4;** light alone +0.1 ¦ alive, 2 to 2.5 errors ¦» → «¦ **−0.3;** light alone +0.2 (Q2) ¦ alive with the maps, 2 to 2.5 errors; the hint's own light alone bends inward, −0.013(6) (Q2) ¦» · «¦ **weaker, at all times alike** ¦ see below ¦ the form, yes ¦» → «¦ **weaker, but as 1 + w, so not at all times alike (Q2)** ¦ see below ¦ the sign, yes; the form, no (Q2) ¦» · «- **The first row is the only law I found with the hint's own form.** The» → «- **The first row is the only law I found with the hint's sign both at first light and today (Q2).** The» · «0.8 in 100 asks for a spread of 3.3 in 100 among the skies (in print: far» → «0.8 in 100 asks for a spread of 3.3 in 100 in warmth, 4.9 in pace, against a plain sky at the same warmth; against the mean weight, as `SEEMS-920.md` counts, 6.0 and 8.9 (Q2) (in print: far» · «the oldest light shows some 1e-5, worth 4e-10 (q7).» → «the oldest light shows some 1e-5, worth 4e-10 at most (q7): waves of the common kind do nothing here (READ, 2302.05873, II, Q2).» · «- **The reading: the fog, from» → «- **A reading that can shut one way, not decide (Q2): the fog, from» · «0.074 up: 7 errors apart, 2.3 today (q17).» → «0.074 up: 7 errors apart, 2.3 today (q17). *(Q2) But 0.074 takes only 0.21 off the 0.8; all of it asks 0.113. The hint's own authors name this test (READ, 2609.40176, after S5). What decides is the hint's fit with the smear free and the lens map in.*» |
| **In `SEEMSPRINT-920.tsv`:** | «FOR in form and sign; AGAINST in size» → «FOR in sign; AGAINST in form (goes as 1 + w) and size (Q2)» |
| **In `M-RULINGS-2026-10-03.md`:** | «*(a) The kind of place fits.*» → «*(a) The kind of place fits [worked: it doesn't; the hint is read in the rings, down to 6 degrees it is worth 0.17 errors].*» · «light in 2016; to be READ).» → «light in 2016; READ since: it works while the sky first grew and is 1e-110 at first light).» · «sky fitted to a law that knows of one universe only;» → «sky fitted to a law that knows of one universe only [worked: the laboratory's G is put in; compared are the sky's pace and the pull between its own clumps];» · «our sky is some 1e-61, and 0.008 is asked for.» → «our sky is some 1e-61, and it counts squared: 1e-122, where 0.008 is asked for.» · «    before one looks.» → «    before one looks.⏎    *[2026-12-29, worked and second-read:]* `SEEMS-920.md`, `SEEMSPRINT-920.md`, `CHECK-SEEMS-920.md`. **Not yet for "seems"; no, so far, for the reason.** One who saw many skies as one would find a sky that grows too slowly for its weight, never too fast (theorem). From inside one sky that effect is nought but for 1e-122. The hint isn't read at the edge. The shared bits we know of are 17 powers too few and of the wrong kind. A blur of the oldest light's rings would read as the hint; as wide patches or as a trade of atoms it is nearly shut. Owed: the hint's fit with the smear of the rings free and the lens map in, from open data.» |

**For M, in plain words.** Not yet, and mostly no. Your word "seems" is still open: a sum that takes something for
granted can report a weaker pull that isn't there, and what is measured leaves room for that. Your reason for it finds
no support so far. Someone who saw many universes as one would find a sky that grows too slowly for its weight; that is
proved. But we live inside one, and there the effect is far too small to measure. The hint isn't read at the edge of
our sky, but in the fine pattern of the oldest light. The shared bits we know of are too few, and of the wrong kind.
One idea is left, a slight blur of that pattern; most ways to make it are nearly shut. One test needs no new telescope:
fit the hint again with that blur left free. If the weakness goes, "seems" was right. If not, it counts against your
bulk.
