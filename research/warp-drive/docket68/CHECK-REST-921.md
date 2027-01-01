# The second reader on "at rest" in Einstein's law (item 921: law, break)

*[Item 1033, which light is meant here. Its sums use: anything that moves as light does, of whatever kind (so no maker
has to be named). Elsewhere the word means light's pace. (`LIGHTKINDS-1033.md`)]*

*[Second reader, 2026-12-29.]* `lemmas/check_rest_921.py` (own code, c01 to c31 before I opened theirs, c32, c33 after;
33 broken copies caught; 2 s; `--words` tries section 9). `lemmas/CheckRest921.lean` (Lean 4.33, core only; 9 broken
copies refused). Theirs run: 28 and 41 checks, every broken copy caught, both Lean files pass. **READ by me:**
2008.11888 (Th. 3 and its proof); in passages, through a text reader: 1807.06209, hep-th/0605071, the abstract of Nucl.
Phys. B 260 (1985) 569. 441, 459, 746 hold. L, B, Mo, Pr: `RESTLAW-`, `RESTBREAK-`, `RESTMOTION-`, `RESTPRINT-921.md`.
*Draws*: (D − 3) × weight + all pushes above nought, for one at rest and for all who move. *Whole at rest*: a clock by
which nothing changes, *and nothing turns*.

**Verdict.** *Both pages' sums stand, all of them.* **What falls is each page's last line on who is left:** a whole
full of energy, even, no void, no edge, no constant, no wall, rests by his law, and neither page has it (1). *M's 320,
484 and "thins out nowhere" together don't give M's sentence; "draws" has to be said.* The theorem for ever is right,
and stronger than written: such a whole doesn't just move, it ends (2). **The text on both maps is right as worded
(8).**
## 0. What goes against it, first
1. **The wound field** (1). It breaks M's sentence with every premise M has given.
2. **L's theorem has no say on our bulk.** 638 has sheets, and sheets push apart. *What speaks for ours is 916's sum
   alone:* matter all through our flat, even sky. "For the bulk the constant alone is enough" misleads (3).
3. **484 can't be leaned on hard.** It says that a sum with such an edge "failed", not that a thing moves. A time that
   is a ring its letter doesn't reach (918). *And in 638 as drawn a falling stone meets the far end in 1.6 ℓ/c of its
   own.*
4. **B's "the sky grows or shrinks, or the whole turns" leaves one out:** the outside ways can move, and our sky's
   ruler stay (exact, c33: what weighs here runs as light outside, those ways grow as t^(2/5)).
## 1. The one both lists miss: a field wound round a ball
- **Flat sky (three ways) times a ball of four, a weightless field wound once round the ball, so that each spot of the
  ball has a value of its own.** His law holds in eight exactly, at any size (c08), if κ × strength² = 3. Energy above
  nought, the same at every spot. No constant, no wall, no void, no edge, all clocks alike, nothing moves.
- **Why the theorem lets it by:** its pushes add up to −5 × its weight, so it draws just nought (exact; Lean
  `wound_draws_not`, for any numbers of ways). *It doesn't weigh along our sky, so 916 and the maps aren't touched.*
- *In four:* a round sky with a field wound round it, any size (c09). *Kin:* L's own b2, a net of strings, "at any
  size".
- **In print since 1980, 1984** (Omero, Percacci; Gell-Mann, Zwiebach): "a strictly flat Minkowski space" is left
  (READ, hep-th/0605071). Shakes: "free of tachyonic instabilities", one loose size (READ, 1985). *So no knife's edge:*
  pushed, it drifts as a power of time (exact, c32). **Nothing in it is matched by hand but the field's strength, once
  for all.**
- *Against it:* nobody has seen such a field. Our record has windings (755, 761), but none of this kind that I found.
## 2. No rest for ever, sharply
> **If every track meets one moment just once, and everything there draws all who move or rest by at least c, then no
> track lasts longer than π√(n/c) from first to last, at rest, moving or turning. So nothing there rests for ever.**
- *Proof (own road).* Take two spots on a track, further apart than that. Between them there is a longest way, one of
  free fall, L long (known: where a moment settles all). Push its middle aside by sin(πs/L), in each of the n ways. The
  gains in length add up to ½∫[pull × sin² − n(π/L)² cos²] ≥ (L/4)(c − nπ²/L²), above nought. So one is longer. ∎ (c01;
  Lean `nothing_lasts`.) *No moment of rest, no closed room, nothing on far clocks or on bounds is asked.*
- **L's road** (Hawking's, from a moment of rest: (π/2)√(n/c)): **holds** (c02). **B's:** closed, a sum: holds (c06).
  Endless, "by hand", with bounds: *same result, no bounds needed.* But what *moves* must be drawn, too: a floor under
  the pull at rest alone isn't enough. A room that opens as e^(r²) keeps light in, and rests (c05).
- **How thin is thin enough?** In a whole at rest the least pull within light's reach d is at most nπ²/4d² (exact, any
  number of directions; c03). For our sky's matter alone, 5.7e10 light years. *That is Pr's theorem of 1995 and its
  6e10, and the step to a bulk that Pr only deduced.*
- **Does 320 do? No.** It gives "something". Needed: that it draws, and that it thins out nowhere, or a closed whole.
- *The tube and the bent bulk don't slip through:* light gets out in 1.57 a, and in 1.57 ℓ, that one just at the bound
  (c04, c12). With time as a ring they do, and 484's letter is silent (Lean `ring_of_time_has_no_moment`); that is M's
  to say (918).
## 3. The two pages, claim by claim
| claim | verdict | what I found |
|---|---|---|
| L 2: bend + pace² = 2κ × energy; B 1 | **holds** | L a1, B a1; waves on the side of energy (c23) |
| L 3's theorem; B 3's box | **holds; stronger** | 2. For matter as thin as ours an end within 1.1e11 years: *it says nothing of our sky either, whose dark energy pushes apart* |
| L 3: "for the bulk the constant alone is enough ... by 484" | **holds with a change** | with no sheets nothing lasts longer than π/√(1/ℓ² + 3/a²), some 1e-34 or 3e-33 s (c07). *An end, not a motion.* M's words: "If you are calculating anything involving a chaucy horizon, you have already failed": so no case, rather than a case that moves |
| L 2: flat room with lumps, 2008.11888 | **holds** | word for word; "Let n ≤ 7", so rooms of seven ways, a bulk of eight, are in. *It is about how a room closes (rings), not that it is flat; our bulk's constant, below nought, isn't allowed in it* |
| L 2: "Here 320 by itself is enough" | **holds with a change** | *Only gravity's waves in it? Still true, and L didn't say so:* at rest bend = nought there, so flat, so no wave (c23, Lean `rings_hold_nothing`); nor may the room just halt its growth everywhere. Asked besides 320: rings, which nobody measured, and nothing below nought (light's least motion in a ring is, recalled) |
| L 2: the tear, a5, a6 | **holds** | exact form: (ℓ/n) ln(1 + 2 × push/matter) (c17); 41, 36 ℓ. More weight further down only hastens it (c18, Lean); a sheet below nought would save it |
| L 2: Σ clock × extra weight = 0, a7 | **holds, first order** | own road: the sum clock × (bend − bare energy) is flat under any small change, spot by spot and at each sheet (c19, c20) |
| L 2: the bulk's sum is our sky's law; G₄ = 15G₈/(2a³ℓ), a8 | **holds, first order** | 6H² Σ = 2κ₈ρ, Σ = 2ℓa³/15 (c21); in five for any amount (c22) |
| L 1, 3, III: "a clock by which nothing changes" | **holds with a change** | Gödel's whole has such a clock. L has to add "and nothing turns"; B has it |
| B 4: Σ (weight + push) = Σ turning²/4 + ends | **holds** | own road, any clock, ruler and turn, exact (c16); Gödel's in eight, matter evenly in a flat sky (c15) |
| B 4: "the sky grows or shrinks, or the whole turns" | **falls as put** | 0.4. "Something moves, or it turns" is right |
| B 4: charge along our sky; the five words | **holds** | exact (c14); L's "wide, bare" case is its kin |
| B 4: "flat" is enough for a universe | **holds** | with a constant *below* nought one moment of rest is open, never more (c31); ours is above |
| L 4: 1.00; 0.77; 257; 0.47; 158; 4e13 years | **right** | c26, c27; 0.0007 ± 0.0019 READ. *The 0.095 is the edge of 99 in 100, the 0.0030 of 95* |
| L 5, B 2: rate² = (n − 2 + nw)c²/a², any D | **exact** | own run (c28); 2.1e10, doubling 1.5e10 years |
| net of walls, constant below nought: only swings | **right, any D** | it swings at c/a, and its size is the constant's own length (c10, c28) |
| L 5: 141 steps, 3e12 years, never 6e12 | **right, for a size with a least swing** | 2.6e-62 (c29). *That is gravity's own quantum (909, III), more than "gravity answers the least motion" (II)* |
| L 5, IV: "his law plus one premise ... can't stay" | **holds with a change** | against it Pr 0.3: least motion that trades with matter keeps such a sky swinging for ever (READ there). *No rest, but no end* |
| B 2: hole, stars, charge 1 on 1.1e18, warm room | **right** | redone by hand; the ball of a field that is its own charge: their run only |
| B 3: "one atom more" and no rest | **holds** | the road of c20, by hand: Σ clock × what is put in = nought |
| B 5: rest as "no push, time's own among them" | **right, and empty** | as B says |
## 4. What is, and what his law allows on paper (923)
**The sky of 1917 is a model.** B says "not ours". L keeps ours apart in its section 4, but its 0.2, "both are things
our bulk has", mixes the two, and neither page cites 923. *By his law and what is measured our sky is never at rest.
"By his law alone, no whole whatever" is false on paper:* 1917, the wound field and the rest of 5.
## 5. The wholes at rest, one list (no void, no thinning out, no edge)
| whole | in L? | in B? | set by hand |
|---|---|---|---|
| round, 1917, matter or light | yes | yes | amount against constant |
| matter and a constant, eight: ball of two × ball of five, more (c11) | yes | **no** | the same |
| round, clocks unlike from side to side, push | yes | **no** | the same |
| round, net of walls | yes | yes | the same |
| magnetism wrapped, a constant (c12) | yes, four | yes, four and eight | the same |
| 638 with its walls | yes | yes | sheets against constant |
| **a field wound round a ball (1)** | **no** | **no** | **the field's strength; any size** |
- *Out, as it thins out:* flat sky, a field's lines outside, print of 1987 (exact in eight, c13). B has it as "magnetic
  universe"; L lacks it. It is no void, has no constant, and rests: *it, not the charged star, is the best case that
  "no void" isn't enough.* *Out, as it turns:* Gödel's; B's "falls by 484's reason" isn't in 484's letter (918).
- **"Each needs an amount set by hand": right for all but the wound field.** That the list is whole nobody has shown.
- *Do L and B clash?* Nowhere in a number. Where they differ B is right on turning, L on the proof and on closed rooms.
  *Mo and Pr agree with both; but Pr's 3a, "an evenly filled one needs a constant above nought, or weight below", falls
  by 1, too.*
## 6. The law, shortest and true
> **"By Einstein's law no bulk can lie at rest while anything that weighs fills our flat, even sky."**
> *Conditions:* his law holds in eight directions, at least on the mean; our sky is a part of the bulk; the depth fades
> or ends at a hole's edge; nothing there weighs less than nought; a whole that turns doesn't count as at rest.

*Beside it, for any whole:* **where everything draws, and thins out nowhere, nothing lasts for ever, at rest or not.**
## 7. How sure
*Surest:* 1, 2, c14 to c21. *Least sure:* how the wound field's outside shape stands shakes in eight (print shows it
for its kind, an abstract only); that no other whole is missing. *Not opened:* 1109.0282, 1110.4096, gr-qc/0302094.
## 8. The text on both maps
**"By Einstein's law it can't lie at rest as long as anything that weighs fills our sky": right as worded.** Gödel's
whole doesn't lie at rest, for it turns, as a top does. Charge spread along a sky could rest only if its pull went off
into endless room, and "it" is our bulk, whose depth fades. The wound field doesn't weigh. *Nothing to change; the
conditions of 6 belong in the small print.*
## 9. Words to change (¦ is the table's line; each old text stands once)
| page | old → new |
|---|---|
| **In `RESTLAW-921.md`:** | «No second reader yet.» → «Second reader: `CHECK-REST-921.md`; its corrections are worked in and marked Q2.» · «(320 and a little more; 484). It isn't true» → «(320 and a little more; 484). It needn't be true» · «of a room that also holds something that pulls apart.**» → «of a room that also holds something that pulls apart, or that doesn't draw at all (Q2).**» · «*Both are things our bulk has.*» → «*Both are things our bulk has. (Q2) All this on paper: these are models, and what is measured of our actual sky says no to each (923; 4).*» · «¦ a whole, for ever ¦ a clock by which nothing changes ¦» → «¦ a whole, for ever ¦ a clock by which nothing changes, *and nothing turns (Q2)* ¦» · «Here 320 by itself is enough: something is in it, so it moves.**» → «Here 320 is enough: something is in it, so it moves, even if that is just a wave of gravity's own (Q2: at rest no bend is below nought there, so there is none, and no wave).**» · «ln(2 × push/matter), and the room» → «ln(1 + 2 × push/matter) (Q2), and the room» · «(exact, a8; in five for any amount, a6)» → «(exact to first order, a8, Q2; in five for any amount, a6)» · «- **The sum, any room, any D** (exact, b1):» → «- **The sum, any room, any D, nothing turning (Q2)** (exact, b1):» · «outside, thinning as 1/r⁴, and rests (exact, f1).» → «outside, thinning as 1/r⁴, and rests (exact, f1). *(Q2) So does a flat sky in eight with nothing but a field's lines outside (print, 1987; exact); it thins out, too.*» · «> lives longer than (π/2)√(n/c) after it.*» → «> lives longer than (π/2)√(n/c) after it. (Q2) No moment of rest is needed: nothing in it, at rest, moving or turning, lasts longer than π√(n/c) from first to last (`CHECK-REST-921.md`, 2).*» · «- **For the bulk the constant alone is enough:** it draws» → «- **What the bulk's constant does by itself (Q2: no word on ours, which has sheets):** it draws» · «f7). *Without sheets no bulk with it is at rest for ever, bare or full, by 484.* Only sheets» → «f7). *(Q2) Without sheets, and if every moment settles what comes, nothing in it lasts longer than π/√(1/ℓ² + 3/a²), some 1e-34 or 3e-33 s. That is an end and no motion. 484 says that a sum with such an edge has failed; and a time that is a ring its letter doesn't reach (918).* Only sheets» · «but all that is left holds something that pulls apart (Lean `only_a_pull_apart`):» → «but all that is left holds something that pulls apart (Lean `only_a_pull_apart`), or a field that doesn't draw at all *(Q2: flat sky times a ball of four ways, a weightless field wound once round it: energy even everywhere, no constant, no wall, any size; exact, in print since 1980; `CHECK-REST-921.md`, 1)*:» · «by the one data set that leans to round, 0.095 (READ, p. 41), 8 times» → «by the one data set that leans to round, 0.095 (99 in 100, Q2; READ, p. 41), 8 times» · «909's grade II. Matter's least motion is» → «909's grade II (Q2: the 141 steps ask for more, a least swing of the size itself, grade III; and in print a least motion that trades with matter holds such a sky in a swing without end, `RESTPRINT-921.md`, 0.3). Matter's least motion is» · «for the bulk its constant does it, 638*;» → «for a bulk without sheets its constant; on 638, with its sheets, this row is silent (Q2)*;» · «the bulk even along it: *a premise*;» → «the bulk even along it: *a premise*; nothing turns: *a premise (Q2)*;» · «horizons, nothing filled only with what weighs rests for ever.» → «horizons, nothing filled only with what draws together lasts for ever, at rest or not.» · «rests. Rooms that also hold what pulls apart may rest, like Einstein's round one; the least» → «rests. On paper, rooms that also hold what doesn't draw may rest, like Einstein's round one, a model and not our sky; the least» · «beyond his law. May we say that the bulk's energy nowhere thins out to nothing?» → «beyond his law.» |
| **In `RESTBREAK-921.md`:** | «No second reader yet.» → «Second reader: `CHECK-REST-921.md`; its corrections are worked in and marked Q2.» · «ten kinds of whole hold energy» → «eleven kinds of whole (Q2) hold energy» · «with an amount set by hand.** *For a universe» → «with an amount set by hand, but one (Q2: 3).** *For a universe» · «(exact in four, any size). *But it thins out.*» → «(exact in four, any size). *But it thins out.* **(Q2) One that doesn't:** a flat sky times a ball of four ways, a weightless field wound once round it, no constant, no wall, any size (exact; in print since 1980; `CHECK-REST-921.md`, 1).» · «2. **M's 922 doesn't touch the round sky of 1917.**» → «2. **M's 922 doesn't touch the round sky of 1917 (Q2: on paper; our actual sky is measured to be none, 923).**» · «falls by 484's reason» → «it turns, so it isn't at rest; 484's letter is silent there (918, Q2)» · «the round one with a net of walls; magnetism wrapped, with a constant» → «the round one with a net of walls; magnetism wrapped, with a constant; *(Q2) a round one with clocks that run unlike; a round one with a field wound round it*» · «*a star in the wrapped one (deduced)*» → «*a star in the wrapped one (deduced)*; *(Q2) a ball of two times a ball of five, matter and a constant; **a flat sky times a ball, a field wound round it, any size***» · «**So none on my list stands without a balance set by hand.**» → «**So none on my list stands without a balance set by hand, but the wound field (Q2): there only the field's strength is set, once for all sizes.**» · «(own, by hand, with Harnack's inequality, known; tried in three and» → «(own, by hand, with Harnack's inequality, known; *Q2: proved another way, `CHECK-REST-921.md`, 2*; tried in three and» · «*It asks that energy and bend stay bounded, and no constant above nought.*» → «*(Q2) It asks for no such bounds if things that move are drawn as well (weight + push nowhere below nought). Without either, a room that opens fast enough rests (exact).*» · «is left has to hold something that pushes apart: a constant above nought, walls, sheets.**» → «is left has to hold something that pushes apart, a constant above nought, walls, sheets, or a field whose pull is just nought (Q2).**» · «gives M's sentence; he put the constant in» → «gives M's sentence for all that pulls (Q2); he put the constant in» · «out at the ends, something always moves: the sky grows or shrinks, or the whole turns**» → «out at the ends, something always moves: the sky or the outside ways grow or shrink (Q2), or the whole turns**» · «reaches no edge, then only a few are left. The best known is Einstein's round sky of 1917. Each needs an amount set» → «reaches no edge, then only a few are left. The best known is Einstein's round sky of 1917, a model and not ours. Most need an amount set» · «even sky, it can't rest. Either the sky grows or shrinks, or the whole turns. One question:» → «even sky, it can't rest: something in it moves, or the whole turns. One question:» |
| **In `M-RULINGS-2026-10-03.md`:** | «With our matter a change doubles and doubles in some 2e10 years;» → «With our matter a change grows by e in 2.1e10 years and doubles in 1.5e10 (Q2);» · «an electron at rest turns 8e20 times a second (exact, as an angle).» → «an electron at rest turns by an angle of 7.8e20 a second, 1.24e20 whole turns (Q2).» · «energy doesn't thin out to nothing far away, or that it is spread evenly.» → «energy doesn't thin out to nothing far away, and (Q2) that it draws: a flat sky times a ball with a weightless field wound round it is even, no void, and rests (exact, `CHECK-REST-921.md`, 1).» · «until something more ends it, the least motion say.» → «until something more ends it, the least motion say. *(Q2) On paper it isn't alone, `CHECK-REST-921.md`, 1 and 5.*» |
| **In `CHECK-HISLAW-916.md`:** | «no torn end, no room without end.» → «no torn end, no room without end. *(Q4) (e) Nothing turns: a whole that turns can hold matter all through a flat, even sky while nothing in it changes (Gödel's, in eight, exact; `CHECK-REST-921.md`, 5).*» |

**For M, in plain words.** The sentence on both maps stands: while anything that weighs fills our sky, the bulk can't
lie at rest. Your wider sentence, "while it contains energy", doesn't, not even with your answer about the void and
your rule on horizons. Both pages had missed a whole: a flat sky with a small round ball at each place and a field
wound round it. It is full of energy everywhere, has no edge, and rests by his law. One word is missing: the energy has
to draw together. Then it is proved for any shape, and more: such a whole can't last at all. That proof doesn't speak
of our bulk, which has sheets; there the matter in our sky does the work. Einstein's round sky of 1917 is a model, not
our sky. One question for all four pages: may your sentence say "while anything that weighs fills our sky"?
