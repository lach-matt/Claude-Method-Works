# LANGUAGES-829: the one statement, checked in six other languages
*[Made by `lang_829.py` from the third edition's `warp_chain.json`; no count or verdict in it is typed, but for the
story in section 3. `CHECK-LANGUAGES-829.md` read the page on the second edition; its reader made this run, and nobody
has read it yet.]* Every joint of every shape: `LANGUAGES-829.tsv`. The proofs: `WarpChain.lean`. *E, r, clock, joint,
?thing* as in `STATEMENT-829.md`. *Own sum*: the language worked it out by its own road. *Read off*: the shape's
letters or a bare ?name settle it. *Silent*: it can't say. 441, 459, 746 hold. *Closed here: which partner, how shares
are told apart, the reading at n.*
## 0. What goes against it, first
1. **That they agree says how the statement is written, not how the world is** (441). All read the same file. What is
   wrong or missing there is so in all of them, and an estimate stays one.
2. **Of M's 87 joints, 27 have no sum in them.** They are read off, any language says the same, and they aren't
   counted. Left are 60.
3. **START leads to END, but only with everything there** (exact: Lean): 23 ?things that nobody has, and the amounts
   of S04.N4 and S04.N6. 20 of the ?things no trip can do without; ?chosen_here, ?passes_by and ?supplied only help an
   amount to be right. Before this edition 9 were enough, and the way needn't have opened.
4. **M's shape stands inside what was worked, and what was worked is small** (exact). b may go from 0.6 to 1 and D
   from 0.5 to 1.65, and no joint turns. The way's width can't move at all: one hole as wide as the README is all that
   was worked.
5. **Lean doesn't decide.** It is told what to prove, and its kernel checks each step. Of an open joint it shows that
   it follows *with* the ?things; that it doesn't without them is shown by example, in statistics (for 20 of the
   ?things by Lean too). No proof was found for S10.N5 of T781 and S06.N4 of H823.
6. **Four times a language differed from Z3 at first, and each time the language was wrong** (section 3). Without Z3
   to hold against I might not have seen it.
## 1. Do they agree?
**Yes. No language disagrees with the third edition's verdict at any joint.** In all 10 shapes, 87 joints each. M's:
60 hold, 0 clash, 27 are open. Each joint with a sum in it was worked by at least 2 languages beside Z3, by 4.8 on
average. (The first edition went through as well, and the second, by the same program: no difference.)

| language | its own road | M's shape: of 60 it spoke, agreed, differed | what it is good for |
|---|---|---|---|
| **order** | one least fixed point; ≤ followed like arrows | 49, 49, 0 | who comes before whom; what follows from bare names, with no sums |
| **algebra** | polynomials, exact fractions; yes = 1, no = 0 | 52, 52, 0 | what is equal, lists and energy and signs, for every size at once |
| **geometry** | boxes with exact ends, cut along the depth | 58, 58, 0 | how big, how far, how near; which windows can't meet |
| **information** | different objects sent through, and counted | 12, 12, 0 | whether a list is whole; lanes, room, time |
| **statistics** | 3,000 trips drawn from all the facts allow | 60, 60, 0 | everything; margins; but only as a sample |
| **Lean** | a theorem a joint, over every ordered field | 58, 58, 0 | proof that can't slip: it checks, it doesn't search |

| joints with a sum | Z3 | order | algebra | geometry | information | statistics | Lean |
|---|---|---|---|---|---|---|---|
| S02.N2 S05.N4 S06.N2 S06.N3 S07.N3 S08.N1 S08.N2 S08.N3 S08.N4 S08.N5 S08.N6 S08.N7 S09.N2 S10.N1 S10.N2 S10.N3 S10.N4 S11.N1 S11.N3 S11.N4 S11.N8 S12.N4 S13.N3 S13.N4 S14.N1 S14.N2 S17.N2 S17.N3 | holds | yes | yes | yes | – | yes | yes |
| S01.N1 S03.N1 S05.N1 S11.N2 S12.N7 S13.N1 S15.N1 S17.N1 S17.N4 | holds | yes | yes | yes | yes | yes | yes |
| S03.N3 S04.N3 S05.N5 S13.N2 | holds | – | – | yes | – | yes | yes |
| S10.N10 S14.N3 | holds | – | yes | – | – | yes | yes |
| S05.N3 | holds | – | – | yes | yes | yes | yes |
| S14.N4 | holds | – | yes | yes | – | yes | yes |
| S02.N1 S04.N1 S04.N5 S06.N5 S11.N5 S12.N2 S12.N3 S12.N6 S15.N3 S16.N1 | open | yes | yes | yes | – | yes | yes |
| S04.N4 S04.N6 | open | – | – | yes | – | yes | – |
| S06.N8 S12.N1 | open | yes | yes | yes | yes | yes | yes |
| S12.N5 | open | – | – | yes | – | yes | yes |
| T781:S06.N5 T781:S07.N3 T781:S13.N2 H823:S02.N2 H823:S06.N5 H823:S13.N3 H823:S14.N2 | clash | yes | yes | yes | – | yes | yes |
| T781:S06.N1 | clash | – | – | yes | – | yes | yes |
| H823:S06.N4 | clash | – | – | yes | – | yes | – |

*yes*: its own sum gives Z3's verdict. *–*: silent. The last rows are the clashes of the two other shapes that went
through all six (T781, the empty tube; H823, a hole of E in the tube). The other 7 (M830f M830t M830b M830a T784 L792
ROWS) went through the first five languages: 428 joints with a sum, none differs.
## 2. What each found that Z3 wasn't asked
- *Order.* No circle: a step leans on earlier ones only. The longest chain is the list's own way, S00 S01 S03 S09 S10
  S11 S12 S15 S16 S17. Found again by leaving out one step after the other: the same. S02, S08, S14 and S17 change
  nothing, but if one of their needs isn't met, the trip ends there.
- *Algebra.* If every step comes about, the copy is the object, for whatever object. K1 to K8 keep at every step, from
  any state whatever, in every shape; but K2 at S10 only by the facts, for what the write brings is what the hole
  glows out; and K3 at S05 only since no poles lay there before. So that all energy stays the same isn't mere
  bookkeeping at S10. Lean proves it as well.
- *Geometry.* The six windows, laid over every need that speaks of an amount, one need at a time, all letters free. No
  place in common: window 1, bare tube: S06.N1 S06.N5 S13.N2; 2, tube in a ring: S06.N5; 3, light hole in a tube:
  S06.N4 S06.N5 S13.N3; 4, hole of E in a tube: S02.N2 S06.N5 S13.N3; 5, both planes run into one hole of E: none,
  **it meets them all**; 6, a wide tube with any weight in it up to E: S06.N1 S06.N5 S13.N2.
- *Information.* From light's speed, gravity and h alone: r = 8.489e-18; 2.135e-16 m, E = 1.541e+19; 6.126e+17 J, and
  4 ln 2 = 2.772589 lanes × clocks × energy a bit; the file has the same to 2 in 100,000. To run out in the 49 clocks
  that a known white edge lasts at the most M's README would need 2e+17; 6e+18 times the lanes it has.
- *Statistics.* How sure is what holds, found by leaving out one fact after the other: 29 exact, 8 computed, 14 READ,
  2 estimate, 1 recalled, 2 deduced and 4 yours. Z3's count is the same. **The whole is as sure as its weakest leg,
  and that is none:** 23 ?things, and the amounts of S04.N4 and S04.N6. Of 78 numbers the size of 8 matters to what
  holds in M's shape: depth_lo, bits_body, K_size, K_snap, K_zone, K_into, K_instant and thick_hi. Any other alone may
  be a million times too big or small, and no joint turns, though some then no longer fit one another.
- *Lean.* 435 theorems, all accepted, over every ordered field: so for the real numbers, roots and all. **The first is
  `M830_START_to_END`:** with the 23 ?things, and the amounts of S04.N4 and S04.N6 as asked, every step comes about
  and the END is reached. The second, `no_short_cut`, holds for any shape: a trip that arrives has met every need of
  every step. The third, `M830_can_t_do_without`: it has had 20 of the ?things, whatever the amounts are.
## 3. Where one differed on the way, and why
| joint | who said what | whose fault |
|---|---|---|
| S04.N4 | statistics: clash, 0 of 663 trips | its own: a window 0.0004 wide in a range of 1e40 is never hit by chance. Now ranges are cut at the needs' own borders |
| S10.N2 of T781 | geometry: open | its own: a box had forgotten that two of its sides are one letter. Now it has to name a real place on both sides |
| S13.N1, S15.N1, S17.N1 of M830f | order, algebra: hold | their own: they took S12 as gone through, and there it can't be. Now they are silent unless they can tell |
| S06.N8 | information: holds | its own: it hadn't asked for the ?thing in the need itself |
In the second edition itself no wrong verdict was found, but five gaps in what it *said*. The third has closed them: a
step hangs on its needs, the list leaves the place it has passed, b has its window, the law found for M's 850 is a
test told by depth and no need, and ?hole_ended is asked for where it is used.
## 4. How to check a part yourself
```
python3 lang_829.py --part S10.N10       one joint in every language, with a Lean proof of just that joint
python3 lang_829.py --part S06.N4 H823   the same in another shape;  --part S12: a whole step
python3 lang_829.py --part K2            what never changes, at every step;  --part G20;  --part let_out
lean WarpChain.lean                      all proofs again, without this program (Lean 4, core only)
python3 lang_829.py --run                anew after a change of the file; then --all, --more; under a minute each
```
*Spoiled on purpose* (`--mutants`). Needs turned round: 175 verdicts of 175 turn with them. Changes made wrong: 66 of
76 are noticed; the rest are START's noughts and lines that no joint of M's shape reads. Numbers 30 times too big or
small: 10 of 78. Changes and numbers spoiled in the Lean file, drawn at random: 8 of 9 stop it. Not: S00.G8.
## 5. The trip in one paragraph, from the same file
START: the object stands at position 1 and nothing else has begun. First the two positions are entangled. Then the
object is read at one last instant, into a list. (2 not shown.) The energy for the trip is at hand: one E, and what
the write brings along. (1 not shown.) The list is put onto something without rest mass. (3 not shown.) The chosen
universe's plane rests beside ours. (5 not shown.) Poles, and a ring if there is one, lie ready on both planes. (2 not
shown.) The corridor is there, at one stroke. (3 not shown.) What is to be in the middle from the opening on comes
there: a second hole, or the README's own E, or nothing. All of it stands, and stays in its place. The README goes in
at our mouth. All bits of the README come to the middle. It takes T. What is in the middle collapses, its signs flip,
and it is let go, in one instant. Part by part, this runs along with the write. (2 not shown.) The README comes out at
n, whole and in order, with its energy. (5 not shown.) The corridor shuts. Nothing is left between, and the books are
closed. What came out reaches each part of the copy, and the energy goes by. (2 not shown.) Their matter becomes the
body, under their laws. (2 not shown.) The copy stands at n, the same as the object, and the corridor is gone.
## 6. For M, in plain words
You asked for one statement that any mathematical language can check. Here it is again, mended. Six languages went over
it, each by its own road, and none contradicts another. That says it is written soundly, not that the trip works: they
all read the same file. The last time they found that on paper your copy could stand at n though the corridor never
opened. That is closed. Now each step waits for all that it needs, and a proof program has checked two things: with
everything there, your trip gets from its start to its end; and there is no short cut. Everything means twenty-three
things that nobody has yet, and two amounts that nobody has measured. One thing goes against us at the largest reach of
the bulk. You have said what keeps the edge open: the corridor itself. The one law we have found that would do it is far
too weak there. At a reach of up to two millionths of a millimetre it may just do. So a better law is still owed, and
that is ours to find.
