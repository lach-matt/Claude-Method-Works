# Second reader of SCALE-932 and ONELENGTH-935: ℓ in pixels, and are ℓ and the Planck length one (items 932 to 937)
*[A second reader's page, 2026-12-29.]* `lemmas/check_scale_932.py` (k01 to k21, own code; 21 broken copies, all caught;
2 s). The main sums I did by hand before I opened theirs, the script after. `lemmas/CheckScale932.lean` (Lean 4.33 core;
9 broken copies refused). `CHECK-SCALE-932.tsv`. 441, 459, 746, 908 hold. READ: opened by me. **Words** as on the pages:
*sheet, bend, reach, grain* (l8), *l5, pixel* (2/κ), *N* (ℓ in pixels), *D* (ℓ in l5). *a*: a wall's reach, taken as 1.5
to 6 l5. *Pull*: the bulk's, κ². *k*: κ times a grain. Pairs: ℓ = 0.667 nm, an example; 10.607 μm. "The bulk" in a sum:
one arrangement, held fixed for the sum.

**The verdict.** *Both pages stand. Their laws are right, and every number I did again came out.* Four headlines say too
much. **(1)** "Is the smallest the likeliest? By gravity's own chance yes": that is a chance of gravity's quantum, never
of a universe. **(2)** "One length can't slide": it can, if the walls' reach slides the other way. **(3)** "One length
only where there is no depth": the walls have to be short as well. **(4)** "No test could ever show that they are one": a
hole's last flash could, nearly. **One thing both missed mends more than it breaks: read ℓ as the longest of a universe's
four reaches, and M's 932 is exact with no repair in "smallest".** Then the narrowest, the strongest, the least room and
the one nearest to its own Planck length are one and the same universe, the pixel (exact, Lean).
## 0. What goes against this check, first
1. *"The longest reach" is my reading, a choice.* 201 and 729 read ℓ off our own plane's push. For ours the two are the
   same length; they part only under one pixel, where a wall reaches farther.
2. *All of it is Einstein's law in the bulk of eight, and that law is past its end there.* By M1's count the bulk of
   eight bends 7 to 112 times over its own Planck scale everywhere, round us too (exact for the range; `SHAPE-8D-727.md`,
   0, had said it). So "exact" means exact on the law.
3. *Print:* I held seven of the pages' quotes against the papers' own text, and they are right. I read no more of it.
## 1. The definition M asks for (937)
> **ℓ is how deep a universe's gravity reaches into the bulk: the longest of its four hidden ways. The Planck length is
> how strong that gravity is, told as a length. The more room its gravity fills, the weaker it is: the Planck length
> squared, times the four ways multiplied, is one number, the bulk's own.** *This holds for a flat sky, four sheets, and
> one arrangement of the bulk held fixed for the sum; where the walls are alike and far shorter than ℓ, as we took ours,
> ℓ times the Planck length squared is one number by itself.* *[Item 942: for our sky, which isn't flat, "the four ways
> multiplied" becomes "that room"; the final words are in `CHECK-SKY-942.md`, 1.]*

| sentence | how sure |
|---|---|
| first | **a choice** of what the word means. On it, exact: no such universe has ℓ under 2/κ. Computed: within one ℓ of depth lie 86 in 100 of our gravity's wave, half of it within 0.35 ℓ. In print since 1999: closer than ℓ gravity is stronger |
| second | **a choice** of unit, then exact: the Planck length squared is ħG/c³ |
| third | **exact** on the law: l_P² × ℓa₁a₂a₃ = 7.5 l8⁶, walls alike or not (Lean `room_tie`; READ, `ORIGIN-807.md`, 1, for any shape). That l8 is the bulk's own is M's 811 |
| the condition | exact, Lean; for ours off by some 1e-33 or less, at the pixel by a third |

- **The brief's wording, attacked.** *"In one bulk, ℓ times the Planck length squared is one number"* is wrong as it
  stands. At the pixel it is 0.65 of ours. With walls that bend as 5, 1, 1, not 3, 3, 3, it is 5/27. Down the depth it
  falls with the place's own gravity while ℓ stays. **The room is what mends it:** all four ways, not one.
- *"Deeper, so weaker"* fails too, if the walls may be unlike: at N pixels gravity is anything from 2/N³ to 1.54/N of the
  pixel's (exact, Lean `band`). "More room, so weaker" has no exception.
- *"Strength times depth met is one number at every distance"* (SLIDE-934) is how "depth met" is reckoned there, so it is
  true by itself. It says well what a near look finds; it is no third law, and by force the depth is half as much.
- **What it leaves out:** how long our ℓ is, and why; what moves it; how the near end looks inside our plane; and at the
  pixel nothing says which of the four sheets is "our" plane.
- **Senses of 933, 934 and 936 that it keeps:** a scale (told in pixels, or in own Planck lengths); sliding together,
  opposite ways, with a near look; one amount told twice, where walls are alike.
## 2. What must change
| page | change |
|---|---|
| **In `SCALE-932.md`:** | «No second reader yet.» → «Second reader: `CHECK-SCALE-932.md`; its corrections are marked *(Q2)*.» · «plane's, *a* a wall's. κ²: the bulk's one pull» → «plane's, *a* a wall's; best of all, ℓ is the longest of the four, which for us is our plane's *(Q2)*. κ²: the bulk's one pull» · «likeliest? By gravity's own chance yes, by print's best known rule it's the other end.» → «likeliest? Gravity's own quantum is found thickest there, but that is no chance of a universe (852, 0.1) *(Q2)*; by print's best known rule it's the other end.» · «for a pixel (606), dead for our own ℓ, nearly fits this one.** Taken as a law it would fix the bulk's pull.» → «for a pixel (606), dead for our own ℓ, may hold for this one.** Anything a grain or two wide holds just a few bits, so it's no surprise; taken as a law it would fix the bulk's pull *(Q2)*.» · «4. **"Smallest" has three answers** (exact, s07).» → «4. **"Smallest" has three answers if ℓ is our own plane's reach, and one, the pixel, if it is the longest of the four** *(Q2)* (exact, s07; Lean `least_count_at_pixel`).» · «our theorem asks 22.4 (row M1, 898).» → «our theorem asks 22.4 (row M1, 898). By the bulk's own measure they are past their end everywhere in it, round us too: it bends 7 to 112 times over its Planck scale (`ONELENGTH-935.md`, 0.6) *(Q2)*.» |
| **In `SCALE-932.md`:** | «walls kept, the pull steps (729; G = G₅/ℓ)» → «walls kept, the pull steps (729; G = G₅/ℓ); there is no pixel then, and N only says how many times one ℓ goes into another *(Q2)*» · «length squared: l5³* (exact with the walls kept, Lean `tie`; the pixel's is 0.65 of ours under one pull).» → «length squared: l5³* (exact with the walls kept, Lean `tie`; the pixel's is 0.65 of ours under one pull). *What never moves is the Planck length squared times all four reaches, 7.5 l8⁶, for unlike walls too* *(Q2)*.» · «**1.06 or 0.91 pixels**» → «**1.06 or 0.91 pixels;** by the longest reach 1.7 or 1.5 *(Q2)*» · «new; 89 in 100 lie under 2 pixels» → «new; 89 in 100 lie under 2 pixels, 62 by the longest reach *(Q2)*» · «in a box one grain wide, 0.9 to 5 in 100.» → «in a box one grain wide, 0.9 to 5 in 100, and ours comes down 3 to 7 times too. So 852's "no own Planck length longer than the grain, else the chance passes one" doesn't follow *(Q2)*.» · «past the pixel no four sheets stand.» → «past the pixel, all four ways counted, no four sheets stand *(Q2)*.» · «square one gives k = 1.84 and 0.45 l5; the 0.996 may be luck.» → «square one gives k = 1.84 and 0.45 l5; twelve fair counts ask 0.45 to 1.33 l5, all under the 1.5 we took; the 0.996 is luck, 0.79 to 2.3 by the others *(Q2)*.» · «up to 2.16 times (READ, `CHECK-EDGES-845.md`, 1.5).» → «up to 2.16 times (READ, `CHECK-EDGES-845.md`, 1.5), and may be narrower, down to half a pixel. A growing sky at least as wide as its own reach can be 0.87 pixels *(Q2)*.» · «For the smallest universe it nearly fits.» → «For the smallest universe it may hold *(Q2)*.» |
| **In `ONELENGTH-935.md`:** | «No second reader yet.» → «Second reader: `CHECK-SCALE-932.md`; its corrections are marked *(Q2)*.» · «**k**: ℓ in our Planck lengths.» → «**k**: ℓ in our Planck lengths (`SCALE-932.md` calls that n; its k is the bulk's bend times a grain) *(Q2)*.» · «One length, only where there is no depth.*» → «One length, only where there is no depth and the walls reach no farther either (the ones we took reach 1.5 to 6 times farther)* *(Q2)*.» · «root of D, gravity one over D (exact).» → «root of D, gravity one over D (exact). *In M's pixels:* N is D over 1.7 to 6.9, and our gravity is 0.65 N times weaker than the strongest there can be; D = 1 would be 2.7 to 10.7 times stronger than that, so no universe of our bulk *(Q2)*.» · «In all universes at once they can't.» → «In all universes at once they can't, in the bulk as we took it *(Q2)*.» · «1. **One length can't slide, in time or place** (exact, Lean `one_cannot_slide`):» → «1. **One length can't slide, in time or place, while grain and walls are held** *(Q2)* (exact, Lean `one_cannot_slide`):» · «do, and nobody sees it) or the walls grow unlike.» → «do, and nobody sees it), or the walls' reach slides the other way by as much (exact, Lean `one_length_slides`; gravity then goes as the length's square, and the bulk's pull moves too, against 641), or the walls grow unlike *(Q2)*.» · «(exact, walls kept, Lean `all_alike`), against 650, 656, 687.» → «(exact, walls kept, Lean `all_alike`), against 650, 656, 687. Under M's one pull two unlike ones can each have one length (Lean `one_length_twice`), but only in a bulk that bends harder than ours was taken, by `SCALE-932.md`'s k = 1.33 or more (at 1.43 they'd be 1.4 and 0.8 grains long) *(Q2)*.» · «**shut out** (0.2)» → «**shut out in the bulk as we took it** (0.2) *(Q2)*» |
| **In `ONELENGTH-935.md`:** | «for us 2.7e51; 6.8e59 kinds.» → «for us 2.7e51; 6.8e59 sets of kinds on each side of our plane (`SLIDE-934.md` counts both sides, 5e51; 1.4e60) *(Q2)*.» · «*From 22.4 up* 70 stand.» → «*From 22.4 up* 70 stand, eight of them with the gap below. The one left, GMID, speaks of nobody either: no README of the domain is under 39,600 Planck lengths wide, and its middle ends at 20 ℓ *(Q2)*.» · «nine of the 70 (CLOSE, E1u, what hangs on them)» → «eight of the 70 (CLOSE, E1u, I3, and by CLOSE B3, B4d, E1x, E2u, E2x; SETTLEa only by its small half) *(Q2)*» · «times on either side, that needs ℓ over 4.7e-31 m.» → «times on either side (our mark; with three times 3.8e-33 m), that needs ℓ over 4.7e-31 m *(Q2)*.» · «- **That they are *one* no measurement can show** (deduced); only a law could, such as one bit to a pixel.» → «- **That they are *one* no measurement in sight can show** (deduced). A hole's last flash that kept the plain law up to a tenth of Planck's own warmth would leave ℓ under 1.9 Planck lengths; nobody can watch one so far. A law could, such as one bit to a pixel *(Q2)*.» · «*Sharper:* "only at one spot": with our walls, at none.» → «*Sharper:* "only at one spot": with our walls, at none; from k = 1.33 of `SCALE-932.md` on, at two *(Q2)*.» · «could ever show that they are one.» → «in sight can show that they are one *(Q2)*.» |
| **In `FLOOR-898.md`:** | «in row M1: 22.4 l_P = 3.6e-34 m,** where the bulk's bend is 1 % of its own Planck scale.» → «in row M1: 22.4 l_P = 3.6e-34 m,** where the bulk's bend is 1 % of its own Planck scale. Eight rows of the large end (CLOSE, E1u, I3, B3, B4d, E1x, E2u, E2x) lean on MB for a hole's last part, and MB has room only where ℓ is over some hundred thicknesses of our plane: 4.7e-31 m at strength one. Under that they want another argument (935) *(Q2)*.» · «The 1 % is our choice.» → «The 1 % is our choice, and it is asked of the bulk of five; the bulk of eight bends 7 to 112 times over its Planck scale, everywhere and at every ℓ (`SHAPE-8D-727.md`, 0; 935) *(Q2)*.» |
| **In `CHANCE-852.md`:** | «At the strongest 3 to 49 in 100.» → «At the strongest 3 to 49 in 100. That is how thick the wave stands at the plane, times one grain; in a box one grain wide it is 0.9 to 5, and ours 3 to 7 times less as well (932) *(Q2)*.» · «No universe's own Planck length can be longer than the grain, else the» → «In the bulk as we took it no universe's own Planck length is longer than the grain *(Q2)* (no law: the» · «chance passes one; ours lies 3e8 to 2e10 times under it.» → «chance in a box never passes one, 932) *(Q2)*; ours lies 3e8 to 2e10 times under it.» |
| **In `CHECK-CHANCE-852.md`:** | «(else the chance passes one).» → «(else the chance passes one; no: the thickness does, a box never, so it holds in our range only, 932 *(Q2)*).» |
| **In `M-RULINGS-2026-10-03.md`:** | «best"); (3) a reading: every other universe is a scale of that pixel (M-UNIVERSES-IN-PIXELS).» → «best"); (3) a reading: every other universe is a scale of that pixel (M-UNIVERSES-IN-PIXELS). *[Item 937: exact in 638's shape, if "smallest probable" is the least that can be and ℓ the longest of a universe's four reaches: 2/κ, two to four grains (`SCALE-932.md`, `CHECK-SCALE-932.md`).]*» · «is the greatest strength on the map, some 1e16 to a few 1e19 (`EDGES-845.md`; 9ℓ/16a, exact there).» → «is the greatest strength on the map, some 1e16 to a few 1e19 (`EDGES-845.md`; 9ℓ/16a, exact there). *[Item 937: the two are one number only with the walls kept; under one pull our ℓ is 1.54 times as many pixels.]*» · «belongs to the bulk and not to us.» → «belongs to the bulk and not to us. *[Item 937: two to four grains; "3 to 11" was 16a/9 told in l5, another amount.]*» · «pull harder than about half as hard as we do (9ℓ/16a), against 838 and 839.» → «pull harder than about half as hard as we do (9ℓ/16a), against 838 and 839. *[Item 937: that form is for a long ℓ; at one length the strongest is 1.2 to 16 times ours.]*» · «depth left for a corridor to run in.» → «depth left for a corridor to run in. *[Item 937: by rows O1a and QB it runs through the hole's inside, not down the depth; the map goes, the corridor stays.]*» · «so one length could be only at one spot.» → «so one length could be only at one spot. *[Item 937: with our walls at none; and one length can slide if the walls' reach slides the other way.]*» |

*In "For M" of SCALE one phrase changes, in ONELENGTH one; the rest of both may go to M as they are.*
## 3. What I did myself
**The pixel (1): right, and its premises are fewer than named.** My proof: four squares that add up to κ² can't all be
over κ²/4. *Right angles needn't be asked:* if the pull is one on all sixteen sides of four straight sheets, they stand
at right angles (exact, Lean). *[996: and if it isn't one, 2/κ holds at any angles, κ² the sixteen sides' mean (exact,
Lean).]* *What is asked:* a flat sky, one pull, four straight sheets, 638's four ways. *Without the flat sky:* a growing
one, if at least as wide as its own reach, can be 0.87 pixels deep (exact). *Without straight sheets:* 24 bent ones that
end on each other give 0.71 pixels and 1.33 times the strength (computed); by no shape under half a pixel (exact). *Our
ℓ and a wall's are one law there,* and nothing marks ours. *At N = 0.71 a wall is the longer way, 1.22 pixels:* so
"nearest to its Planck length at 0.71" comes from holding on to our plane where it is no longer the deep way.

**Three rulers (2): they agree, number by number.**
| | ours, 0.667 nm; the roof | what its "1" is | needs *a*? |
|---|---|---|---|
| **N**, pixels | 1.7e16 to 6.9e16; at most 1.1e19 to 4.4e19 | M's smallest universe | yes |
| gravity, strongest over ours, 0.65 N | 1.1e16 to 4.5e16; 7.1e18 to 2.8e19 | the same universe | yes |
| D, ℓ in l5 | 1.2e17; 7.6e19 | none of our bulk: 2.7 to 10.7 times over its strongest | no |
- D is 1.7 to 6.9 N. **Tell M N:** its "1" is a universe that can be, and the word is M's. *One wording for both:* "Ours
  is N pixels deep, 2e16 to 4e19. Its gravity is 0.65 N times weaker than the pixel's, its Planck length √(0.65 N) times
  shorter."

**"One number says both" (3): exact** for universes whose walls have one room. l5 isn't the bulk's own amount: l5³ is 7.5
l8⁶ over the walls' three reaches, so under one pull it differs from the pixel (0.87 of ours) up. *l8 is the bulk's own.*
**"Probable" (4).** Six counts and four verdicts, yes; 642's count for dark energy and the sheet's own wave of 852, 4 are
left out. 44 in 100 of that chance lie at N under 1, where a wall is the deep way; by the longest reach 62 in 100 lie
under 2 pixels.
**One bit (5): no finding, a fair reading.** Four faces by three counts, twelve ways: walls of 0.45 to 1.33 l5, and an
own Planck length of 0.79 to 2.3 grains. All ask shorter walls than we took. Two equations in the record would give k,
this one (1.21) and ONELENGTH's "bend length = grain" (1); they don't agree, and nothing chooses.
**The rows (6).** I took the register's own links: 99 rows, and 31; 28; 40 as the page has them. *Eight lean on MB, not
nine.* Between 22.4 Planck lengths and 4.7e-31 m our plane is a third to a hundredth as thick as ℓ. A strength of a tenth
makes that three times longer. At ℓ under some k = 1.8 to 15 Planck lengths the walls, not ℓ, are where our law ends. 810
tonnes, 13 TeV and 5e-123 are right. *B2, B4a, B10, FAR and FARs "stand" there as mathematics, of a smooth bulk that is
no longer there.*
**Slips named against the board (7):** all right; notes above. **Clash between the pages:** the letter k, and the kinds.
**How sure.** *Surest:* the room, the pixel, `least_count_at_pixel`, the sliding of one length. *Good:* the rows. *Less:*
the flash. *Least:* that M means by ℓ the longest way, and anything said with Einstein's law of a bulk bent past its
Planck scale.

**For M, in plain words.** Both pages hold. Here is the definition I'd give you. ℓ is how deep a universe's gravity
reaches into the bulk, along the longest of its four hidden ways. The Planck length is how strong that gravity is, told
as a length. The more room gravity fills, the weaker it is, and the shorter its Planck length; that room times the Planck
length squared is one number, the bulk's own. Read so, your pixel is exact: in the shape you adopted nothing with a flat
sky can be smaller, and nothing pulls harder. Ours is some ten thousand million million pixels deep, or more, if ℓ is
near a nanometre. What the definition doesn't say is why ours is so deep, or how deep exactly; that has to be measured.
Whether the smallest is also the likeliest stays open. Is "the longest way" what you mean by ℓ?
