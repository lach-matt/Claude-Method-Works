# CHECK-STATEMENT-829: second reader of the warp chain as one statement (item 829)

*[Item 1033, which light is meant here. Its sums use: the README as charge along the lines (no light; what sends it
isn't known); magnetic lines through the hole, tube or street (no light on its way; what puts and keeps them there
isn't known); the hole's glow (made at the hole's edge by known law, never seen for a hole; 2 to 7 parts in 100 of it
are light); anything that moves as light does, of whatever kind (so no maker has to be named). (`LIGHTKINDS-1033.md`)]*

*[A helper who didn't write it, 2026-12-28. It reads the first edition, kept in `lemmas/data/statement829_first/`; its
changes are in the second, `STATEMENT-829.md`.]* Script: `lemmas/check_statement_829.py` (c1 to c12, 12 wrong versions,
all caught, 5 s each; own interpreter, their program only as a black box). Pairs: smallest; largest ℓ. 441, 459, 746
hold. *E, r, clock, joint, ?thing* as there. *Closed here: how shares are found, told apart or read, coupled sides,
quiet light.* **Verdict.** *It is one statement, and the logic is sound:* my own walk, without Z3, bears out all 76
verdicts for M's shape. **But it proves less than "51 hold" sounds like,** it can't see a shape that gives way in
mid-trip, and four amounts are wrong. With my changes it still fits together: 83 joints, 55 hold, none clashes, 28 are
open.
## 0. What is wrong, first
| | what | why | label |
|---|---|---|---|
| 1 | "51 hold" is mostly bookkeeping | 16 ask about a tube, a ring or a second hole (the page says so). 9 more are true because the shape was *set* so ("the hole is the README", "an instant"). 17 are the list's own books. **Only 9 rest on an amount that a page worked.** Say it in 0.2 | exact, c4 |
| 2 | a step may break the shape, and nobody notices | S08 speaks of the letters a, b, D, not of what stands there. The way may shrink, the planes part, the lines go, the flip come before the write: 51, 0, 25 again | exact, section 1 |
| 3 | "No hole is left" (S14.N1) holds in all nine shapes for nothing | also in 823's, where a hole of E stands. ?hole_ended is taken for granted in S13, and no joint asks for it. L792 and H823 owe one thing more | exact, c5 |
| 4 | the write isn't 0.02; 3 s (0.7, G07) | the glow was taken "as on a plane". But the lines end *on* this hole, and along them it gives itself away 8e7; 3e6 times faster. The write that keeps E takes **2.6 μs; 1.7 ms for one kind of charge, and brings 0.47 E along** that goes out as glow. A longer one costs more: one second asks 2e5; 300 E. S02.N1 leaves this out | exact for one lane, my own sum (c6); `EDGE-850.md` has the like |
| 5 | the bill in M's shape is 4 E, not 4e-5; 1e-3 E | the file puts the small one, for a place 0.003; 0.016 as wide as the README. See 5 | exact, c7 |
| 6 | the leaks must fit far better than "2 in 10,000" (Q4) | that is their mean, "to 2 or 1 in 10,000". Their *swing* must fit too: "It wants the two planes alike to 1e-11 or 1e-14", and that "goes against 785's "own strength"" | READ: BRIDGE-790's check, TURN-788 |
| 7 | "an instant" was set to 2 clocks | strokes that pay last 13 to 64 of ours, and at 3 the file calls it a clash. To M an instant is less than a blink (849) | READ, `CHECK-FLIP-841.md`, 1 |
## 1. Is it one statement?
- *On the list:* yes, every name (c1). *But nine state quantities are never asked for,* in_middle among them, and
  ring_theirs is used nowhere. *Not on the list:* the bits shared beforehand (`DESIGN.md` had them), what stays behind,
  which side E takes. *All else stays as it was:* yes (c2).
- *K1 to K8 are checked at every step.* But K1, K4, K5, K6 keep only because no step ever writes what they speak of. They
  guard against a slip and prove nothing. *Twelve wrong chains of my own* (`--broken`, `--broken after`):

| noticed as it stands: 6 | not noticed: 6 | with my changes: 11 |
|---|---|---|
| half of E comes home; 0.6 of E stays; the hand turns too; poles of one sign; rest mass over; E booked nowhere | the way shrinks to 0.3; the planes part; the lines go; the flip before the write; their clock stands still | noticed |
| – | the copy stands without what arrived | only the END's list gets shorter, 10 things to 2 |
## 2. Does each joint say what its page says?
20 joints drawn (seed 829) and all 41 of the seven steps, 48 in all (c9). *Not blind:* I had seen their verdicts before
I opened the pages, some only at the line named. **I differ at two, S13.N1 and S13.N3** ("all is over", "the middle is
empty"): they hold only because S12 books all of E as out. By `ONEHOLE-834.md` a part is still in the hole when the
planes come off. *Of the 20,* S06.N4, S06.N6, S08.N3, S10.N7 don't speak of this shape; S07.N4, S10.N9 hold by choice.
- *S06.N5:* a clock late: "a face starts as a point and is full size a clock later" (READ, `CHECK-ONE-798.md`).
- *S08.N2:* "Sideways nothing pushes and nothing holds"; S09.N1 asks that. *S08.N4* isn't "exact" but computed.
## 3. What to change, id by id
**All 63 changes, what stands and what to put: `lemmas/data/statement829_first/changes_829.tsv`** (`--changes`; `--write
DIR` makes the file). Tried in their program: its selftest passes, all shapes run. Then run `--numbers` and `--check`.
Q: the question of its section 6.
| id | put | from | Q |
|---|---|---|---|
| S00.G27, S01.N3, S01.G2 (new) | `shared` = 0; need `entangler and reaches_both`; then `shared` = 1 | 842, 843 | new; 9 |
| S06.N8 | `shared == 1 and sharing_used` | 842 | 9 |
| S08.N7 (new) | `gap == d and poles_ours == q and poles_theirs == -q and ring_ours == w and hole == beside + e_now and tube == a` | 0.2 | 4, 6, 8 |
| S11.N8 (new) | `in_middle == object and tube == a and gap == d and poles_ours == q and poles_theirs == -q` | 162, 163, 740 | 12 |
| S11.N5, G35, below_lines | G35 + `and (not (same and into) or below_lines == K_owed)`; words: 4 E at its own width, whatever goes through | 836, FLIP | 11 |
| S11.N6, let_out | words: *the bits turn from black to white at one stroke*. How order and energy leave is S12: "They leave together" | FLIP | 12 |
| S12.N5 (new) | `not gather or to_n`: by itself the shape gives each plane half, as a mean; one hand on whole lines does better | ONEHOLE 3 | new |
| S12.N6 (new) | `not into or rest_out`: when the planes come off, 0.99, 0.63, 0.36, 0.16, 0.06 of E is left at D = 2.0, 1.6, 1.2, 0.8, 0.5 r | ONEHOLE 0.2 | new |
| S12.G1 to G5 | if `not gather or (let_out and to_n and white_held and (not into or rest_out))`; G8 (new): `shared` = 0 | the same | 12, 13 |
| S12.N1, white_held | words: 4 to 8e18; 1.5 to 3.4e20 clocks with ten; six kinds, 0.1 to 0.2 μs; ms; by M "the corridor itself which is also the README" keeps it | FLIP 2, 849, 850 | 13 |
| S13.N2, G48 | words: they close if E takes 10 to 20 clocks or more to go (it takes 3e7; 2e10 at the least); at a true stroke a tube stays that only widens | ONEHOLE 2 | 14 |
| S13.N4 (new); S14.N4 (new) | `hole == 0 or hole_ended`; `clock_theirs == clock_ours` | 0.3; OPEN-SHARED, C02 | 14; – |
| S02.N1, G51, supply | `+ feed`; feed, G54 (new): `feed*T*tracks == K_lane*bits` | 0.4 | 2 |
| G07, T; K_edge (new) = 18 ln 2 | for one hole on lines `T**2*tracks**2 == K_edge*K_lane*bits**2` | 0.4 | 2, 13 |
| S04.N4, K_leak | 0.0001; words: only if their *own* leak is as strong as ours; the swing beside the mean | 843, TURN-788 | 4 |
| K_instant; M830's flip | 64; 44 | 832, 849 | 12 |
| words only | S01, S06.N5, S08.N2, S09.N1, S15.N3, S16.N1, G04, G25, G30; chosen_near, stroke (841), mouth_held, throat_open, filled, e_share | – | 3 to 16 |

*Wait till they have second readers:* S12.N6; S13.N2 with G48. *A choice:* D = 1.65 r is the window's worst edge: 0.6 of
E stays. At 0.5 r all 83 joints read the same and 0.06 stays, but the dark energy fares worse. 845 to 848 touch S04.
## 4. The 16 questions, in the order of the trip
| | still a question? | what is left, and who can answer it |
|---|---|---|
| new | **missing: the sharing comes first** (842 to 844): "first we need to entangle the two positions" | how N bits get shared, and by what law that opens the way (**9 belongs here**): sums. The machine waits by 135 |
| 1 | answered in kind (718): "in which I see a quantum computer setup", as 842's | nothing now; waits by 135 |
| 2 | yes. Its second half isn't: the sharing costs nothing beyond E (`CHECK-SHARING-833.md`) | E, and half an E for the glow: sums |
| 3 | three in one. "Unsettled till n" is ruled (719, 740); what *keeps* it so isn't known | writer, balance, *one hand* (new): sums |
| 4 | two in one. That leaks differ is ruled (650, 785, 843) | the field: sums. The match, against 693 "whatever we chose to entangle to" and 847's range: sums, then a **measurement** (ℓ; gravity close by) |
| 5 | yes. *That* it is near only then is ruled (126) | what does it: sums |
| 6 | **no more:** "opening position 1 automatically opens position 2" (136; 90) | only the poles on theirs, 3e-8; 5e-11 E: sums |
| 7 | **no more:** "Yes, the bulk is filled with this field" (676) | only a **measurement** shows it |
| 8 | yes, by M's own word: "we are both still thinking about this" (841). S06.N5 and N7 are one | M and the board; sums |
| 10 | yes; "or an aim that follows it" | sums |
| 11, 12 | **asked twice:** one debt, row QB. *When* is answered: "once the README witnesses itself in position n" (740), at one stroke (832). By 841 don't list the flip as not worked | the law that turns the bits, and its 4 E: sums |
| new | **missing: which side? And the rest of E?** | what keeps the lines whole till the last part is over, and lets them tear then: sums |
| 13 | **answered at 850** | whether it holds: sums, at work. `EDGE-850.md` (no second reader): by known law no; as a law of its own yes, at the smallest ℓ |
| 14 | mostly answered (390): "it closes when there is nothing contained within the corridor"; the run in time agrees | its second reader |
| 15 | half. Where E goes is ruled: "Position 2's expansion" (155), its room there (280, 284) | what catches it; the dose: sums |
| 16 | half. Whose matter is ruled: "the matter is supplied by position n" (785) | is any there, a hair from us: **measurement**. One "now" (136, "rebuild is likely instantaneous"): sums |

*Also missing:* how small a README may be (S05.N3, N5). *So:* 1, 6, 7, 13 are answered. **None needs a ruling now.**
## 5. "Two of your own words pull at each other": no
The bill goes by the *width* of the place, not by what goes through (836): "the place, where the two faces meet (794), c
wide" is 4 E for charge too (`INSTANT-830.md`, 4). 162, 163, 432 say how wide and whole; 764, 770 say what it is like.
No word of M's asks for a narrow place. That was ours. And 770 (3), "once we reach it we have already passed it", and
106, "bits are held on both horizons simultaneously", then "held only at the horizon of position 2", ask for no way
through. **Put:** *"Your words don't pull at each other. At the README's own size the flip asks for four times its energy
below nought, whatever it is written in, if light and clocks have to be turned there. The thousandth was for a narrower
place that we had put in, not you. The signs flip for nothing. What makes all the bits flip is still ours to find. What
keeps their edge open till the README has left you've answered at 850, and we're testing it."* In section 8 strike
"nothing is left over" (S12.N6) and "missing from every shape": 13 are, 16 without the test shape. With mine 25, not 21.
## 6. What stands, and what is better than the page says
*Stands:* the list, the frame, the counts, "only one family goes through", 0.1 to 0.6. *Better:* the clash of 0.3 goes at
the pace that E can really take (ONEHOLE); no exact distance is asked; M's 842 to 850 go in without a new clash.
**For M, in plain words.** The one statement holds together; I tried hard to break it. Your hole that is the README is
still the only shape whose steps fit. But most of the "holds" are bookkeeping; nine rest on a worked amount. Your new
words go in without a clash: the sharing first, the bulk's fields as what is common, the corridor that keeps its own
edge open. Two things are worse than we told you. The hole's own magnetic lines empty it fast, so the write has to be
done in millionths to thousandths of a second. And some of the energy stays behind when the planes let go. Four of the
sixteen questions you had already answered, and none needs a ruling from you now.
