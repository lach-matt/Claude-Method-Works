# CHECK-LAW-909: the second reader on the law that the bulk is never at rest (item 909)

*[Item 1033, which light is meant here. No sum here relies on light. Light is named as one thing whose place and push
were measured never both settled. (`LIGHTKINDS-1033.md`)]*

*[Second reader, 2026-12-29. Q3: `CHECK-HISLAW-916.md`.]* `lemmas/check_law_909.py` (own code, written before I opened
theirs; k1 to k15, 15 broken copies caught; 2 s; `--words` tries section 9). `lemmas/CheckLaw909.lean` (Lean 4.33, core
only, no gaps; 9 broken copies refused). Theirs run: 22, 23, 15 checks, broken copies caught. **READ by me:**
2605.05375; 2203.01982; 2603.29230; 2611.31247; Page and Geilker 1981. *FROM4D's other print: not opened.* 441, 459, 746
hold. **LAW, BREAK, FROM4D**: the pages. *Unit shape*: 27 of a spot's 28 numbers, all but the size.

**Verdict.** *The law stands, in three grades that rest on unlike things.* LAW's (A) holds, and more can be proved (1).
BREAK is right: "that is why the whole shows no change" isn't in it (4). FROM4D's step proves "isn't" (5).
## 0. What goes against it, first
1. **M's "can never be" isn't shown by all we have built.** Shown is "isn't". *(Q3) For the whole "can't be" follows
   from the plain law and the matter in our sky.* For every patch it hangs on gravity answering each thing as it is,
   "because it is a superposition" on gravity being quantum. Neither is measured in full.
2. **If gravity is plain and shakes, M's reason falls and the law stays:** one shape at a time, by chance.
3. **Einstein's plain law allows a bulk at rest, but not one like ours, with matter all through its flat, even sky
   (exact, `CHECK-HISLAW-916.md`, 1; Q3)** (exact; all three pages). So plain gravity gives "never" for the whole, not
   for a patch, and no "because".
4. **The strongest part is proved on a grid of spots only.** That a whole obeying all ties exists isn't shown. *For a law
   of smallest steps it is silent; "never both" stays.*
5. **It says "there", not "how much":** over a metre, 1e-35. M's 822, every speed alike, doesn't follow.
6. *Quantum law can also be read with one true arrangement and a guiding wave* (BREAK, 3; recalled). In its lowest state
   that arrangement stands still; the odds of all we can see are the same.
## 1. LAW's theorem (A): right, and more can be proved
- **For smooth sets its proof holds** (redone; Lean `one_way_out`, `sharpest`). For others it names no theorem. So:
- **(A′) Hold all other spots of the grid just as they are. If the whole has weight at one shape of this spot, it has
  weight at *every* unit shape there, however far off, each at some size.** The size's logarithm is off by at most 1.08
  of the way between the two shapes.
- *Proof* (by hand; k1, k2). In size and unit shape the push squared is |∇|² − (7/6)∂², one cone everywhere (Lean
  `size_apart`). Say q had no weight at any size in reach. Grow a lens round q: way from q + c × (the size's clock) + M ×
  (change of the rest) < r, with c under 1. Its face has push squared 1 − c² or more, never nought. By Holmgren's theorem
  (1901; for lenses John, 1949; recalled) no solution ends at such a face, if the law is made of power series. So the
  lens never meets the weight; but at r = the way to the known shape it must. Let M grow, and the rest stays put. ∎
- *Einstein's tie is of power series, and the order of the pushes doesn't matter. Fields with a push of their own only
  add plus signs, so their heights are open as well. The spots of a bare sheet are left out.*
- **From spot to spot** (Lean `all_spots`): *every choice of unit shapes for all spots at once is there, at some sizes.*
  **No proof has come nearer to M's "everything everywhere all at once" (212, 820): every shape in one kind of space,
  though not all alike.**
- **"One history is shut out" needs only the count, and more falls:** no *list* of histories will do, not even an endless
  one. Each fills 8 ways of 27, so none of the room, and noughts add to nought (k14; Lean `no_list`).
- **BREAK's 0.3 doesn't touch it** (k5; Lean `from_four_up`, `not_in_three`):

| directions | open a spot | one history has | of the open, marks | truly unlike |
|---|---|---|---|---|
| three | 2 | 3: room for it | 2 | **0** |
| **our four** | 5 | 4: shut out | 3 | **2** |
| **eight** | 27 | 8: shut out | 7 | **20,** the kinds of gravity's wave |
*So BREAK's "the waves do it" and LAW's count are one thing.* LAW's 19 leaves out the history's clock too.
## 2. (B) "No push is settled at any spot": who is right, where?
| claim | verdict |
|---|---|
| B, at a spot, whole law | **LAW is right** (exact on a grid, k6). For a stretch q(pq − x²)/2 is left, never nought. For a shear a cubic that is blind to size; by A′ it would have to be nought for every shape |
| "the 28 pushes go by marks" (BREAK, 0.2) | **BREAK is right, so B is no sign of motion.** LAW says it too (0.2). It stays out of the law's words |
| "a flat closed bulk's sizes may be without push" | **only with its waves left out.** With them in, a settled total push of the size would pin the bend at every spot, and A forbids that (by hand; slopes computed, k7) |
| undriven angles; counts | **BREAK is right for totals:** each tie is blind to a common turn. At one spot never (k15). *They are charges and counts, not the bulk's shape* |
## 3. Does BREAK's second half carry over to the full law?
**Yes on a grid, in other words.** The whole has no time, so a spot's size has to be the clock. By A′ any span of it,
however short, holds all nearby unit shapes. So no number made of unit shapes is settled for any span, the 20 that are
blind to marks included (Lean `nothing_settled`). At *one* reading a single shape is possible, with its pushes wide open
(k3: 1 shape, then 3, 4, 7): BREAK's "only as a limit". *Only for small waves stay:* the floor of 0.976 and "over one
swing" (redone, right, k8).
## 4. "That is why the whole shows no change"
**It leaves the law.** A whole in which nothing moves shows no change either (exact, k13; Lean
`no_change_tells_nothing`). No rest and no change come from the same tie, neither from the other. *LAW's own line is
true,* if gravity is quantum and nothing is outside; *FROM4D's "because it's all motion at once" isn't.* And 638 as drawn
has an end, where its energy is a clock (`CHECK-ACROSS-903.md`, 4). **True, beside the law:** *"Seen as a whole it shows
no change, for nothing outside it keeps time (212). That is no rest."*
## 5. FROM4D
| asked | found |
|---|---|
| the step "our sky's warmth falls, so no move in time leaves the bulk as it is" | **right** (k11; Lean `no_idle_move`). Such a move would keep each plain number on our plane, and warmth and bend fall along every way in time. *It takes* the bulk with our plane in it, and a sky even on the whole; no quantum gravity, no number of directions |
| is it proof for M's 908? | **for "isn't", as long as our sky thins. Not for "can never", nor for "in no patch":** the step puts the motion at the plane. The waves bring it to every depth, one share at each (exact, by hand) |
| the middle row: plain, answers thing by thing, so it shakes | **right, and it takes one line** (exact, k12; Lean `left_means_shared`): *what is left of a thing in two places at once is at most the overlap of gravity's two answers.* Sharp, unlike answers leave nothing. Matter is seen in two places at once, so such a gravity is blurred. Print asks for a law without memory (READ, 2203.01982, V (i)); this asks only that no chance is below nought, in any number of directions |
| 2605.05375 (READ, v2) | "Mathematical consistency requires spacetime to evolve stochastically" (p. 1). Room between molecules and wave detectors: about 5 powers of ten at the narrowest, 16 at the widest, "preliminary" (pp. 19, 23). Another paper leaves none, if two bounds are "naively combined" (READ, 2603.29230, 13) |
| 1981 (READ, all four pages) | lead balls set by a radioactive source, ten runs: the balance followed the balls that were there, not the mean. Gravity from the mean is "mathematically inconsistent" if outcomes are singled out, "inconsistent with nature" if not. "This does not prove that gravity is quantized" |
| one cell to move | laws that follow what is recorded aren't the way out but a case of the middle row (READ, 2611.31247, 2): they shake wherever something is recorded |
| **how near is "never" without quantum gravity?** | **one condition short:** that gravity answers each thing as it is. For recorded outcomes it does (1981). *Way out left, for a patch (Q3):* a gravity that feels the mean wherever nothing is recorded |
## 6. One law, final words
| grade | the law | in signs |
|---|---|---|
| **(I) sure now,** if the bulk is there | **"The bulk isn't at rest. Our sky grows and thins in it, and gravity's waves run through it. So no way in time leaves plane and bulk as they are. What this rests on is measured. It needs no quantum gravity, only that our plane is a part of the bulk."** | no ξ in time with L_ξ g = 0; warmth 4.50 K at redshift 0.68, 2.725 K now |
| **(II) if gravity answers each thing as it is,** quantum or not | **"Nor can it be at rest, in any patch where a field keeps the rule of place and push. If gravity is quantum, its shape and push are never both settled. If it isn't, its shape shakes by chance. Only a patch under a gravity that feels the mean alone could rest (Q3)."** | [h, π] = iħ; else: what is left of a thing in two places a, b ≤ Σ_z √(p(z∣a) p(z∣b)), z the shape |
| **(III) if gravity is quantum** | **"The bulk is never at rest, because it is a superposition. By gravity's own rule no single shape, no single history and no list of them will do. At every spot every shape is there, each at some size. Twenty ways of being unlike are open, the twenty kinds of gravity's wave."** | H₀(x)Ψ = 0 at each spot ⇒ all 27 numbers of the unit shape open; one history has 8 |

- **908 (3):** "never at rest": (I) sure; "can never be": (II); "because": (III). **685** stands, exact, and (III) gives
  its superposition a second reason, without a clock. **817,** "always a superposition of all motion": (III); "entirely"
  isn't shown, nor 822's "alike". **212, 820** gain a theorem (1). No register row moves.
- **902's objection:** its condition, "in a bulk at rest", is gone. What stays: in the bulk's least motion a move adds
  nothing to what two places share; they share by that motion (`CHECK-MOTION-908.md`, 2).
- *A lead for 903:* "'at n' can be missing" (`CHECK-ACROSS-903.md`, 0.2) is a small web's. By A′ it is there (deduced).
## 7. The support from 4D, from the ground up
| step | standing |
|---|---|
| 1. Nothing we cool comes to rest: helium, a bead at 0.04 quanta, hydrogen's shift | measured |
| 2. A place and its push are never both settled | measured for matter and light; one line of algebra for any number of directions |
| 3. Our sky grows and its warmth falls; gravity's waves pass, some 490 seen | measured |
| 4. Our plane is a part of the bulk, our gravity its wave at every depth. **So (I)** | exact, given 212 and 638 |
| 5. The fields we measure are the bulk's, seen as a sum over the depth. Then no patch of it is without their motion | exact for free fields; that they are the same: 843 |
| 6. Gravity answers each thing as it is. **So (II)** | measured where outcomes are recorded; else believed. The step: exact |
| 7. A gravity that is plain and shakes has little room left. If none, it is quantum | bounds read, preliminary |
| 8. Then its tie, whose plain half is measured here, leaves every shape open; from our four directions up no history fills that. **So (III)** | proved on a grid; deduced without |
## 8. For a map
> *(Q3)* *"The bulk of eight directions is never at rest. Our sky grows in it, and gravity's waves run through it;
> that is measured. By Einstein's law it can't lie at rest as long as anything that weighs fills our sky. If that law
> holds every single time, which isn't measured yet, it is many shapes at once."*
- *"No change of the whole" is left out: beside "our sky grows" it could be read two ways.*
- *Sizes redone* (k10): 0.293 (l₈/s)³, 1.6 l_P/s, 2e-14. LAW's 0.057, BREAK's 0.07 and FROM4D's 1 to 6 % agree.
## 9. Words to change (each old one stands once)
| page | old → new |
|---|---|
| **In `LAW-NEVER-REST-909.md`:** | «No second reader yet.» → «Second reader: `CHECK-LAW-909.md`; its corrections are worked in and marked Q2.» · «> **"A bulk of eight directions is never at rest: no state that its law allows settles both its shape and its push, at > any moment or in any patch, however small. The whole is never one history alone, but many laid over one another. And > the one rule that denies it rest is why the whole shows no change."**» → «> **"The bulk is never at rest, because it is a superposition. By gravity's own rule no single shape, no single history and no list of them will do. At every spot every shape is there, each at some size. Twenty ways of being unlike are open, the twenty kinds of gravity's wave."** *(Q2: the third of three grades, if gravity is quantum. The first two, "isn't" and "can't be", ask for less: `CHECK-LAW-909.md`, 6.)*» · «Without that half less is left, but not nothing (2).» → «Without that half "never" falls and "isn't" stays: measured, if our plane is a part of the bulk (`FROM4D-909.md`, 3, Q2).» · «The law says "open", not "evenly all".» → «The law says "every shape, each at some size" (Q2), not "evenly all".» · «"neither half alone" falls; "never both" stays (recalled).» → «"neither half alone" falls, and floor 4 is silent (Q2); "never both" stays (recalled).» · «*Sets that aren't smooth: by a known theorem (recalled).*» → «*Sets that aren't smooth (Q2): by another road, which shows more. All other spots held as they are, a spot has* every *unit shape, each at some size (by hand, from Holmgren's theorem, 1901, recalled; `CHECK-LAW-909.md`, 1).*» · «and is shut out; of the 27, 19 at least are truly unlike histories.**» → «and is shut out, and so is any list of histories, even an endless one (Q2); of the 27, 19 at least are truly unlike histories: all but 7 marks and the history's own clock.**» · «**a patch, yes** (by the count): no wave of gravity, and one history has room» → «**not shut out by A:** no wave of gravity, all that is open is marks (Q2), and one history has room. *Never both, floor 1, holds there too*» · «By a clock inside, the same whole swings (c10).» → «By a clock inside, the same whole swings (c10). *But "no change" tells nothing by itself: a whole in which nothing moves shows none either. So this line stands beside the law, not in it. And it takes a whole with nothing outside (212): 638 as drawn has an end, where its energy is a clock (Q2).*» · «let the tie swing, and after twelve turns they share 6 bits.» → «let the tie swing, and after twelve turns they share 6 bits (a spring shaken hard; in our bulk real motion adds next to nothing, `MOTION-908.md`, 2, Q2).» · «**For M, in plain words.** Your law can be derived, and most of it is proved. Shape and push can never both be settled, in any patch, in any state. Gravity's own rule goes further: the whole can't be one history alone, not even a moving one, but very many laid over one another. So "because it is a superposition" comes out of the rule. The same rule says why the whole shows no change: the motion inside just balances the bend. This begins at our own four directions, where one history has two ways out, the two kinds of gravity wave. In eight there are twenty. Against it: Einstein's plain law does allow a bulk at rest. The full proof needs gravity to be quantum, which no data show yet. Without that, this is left: if anything moves, the bulk's shape can't be wholly at rest. And at its least the motion is tiny.» → «**For M, in plain words.** Your law stands, in three steps that aren't equally sure. *It isn't at rest:* sure, if our plane is a part of the bulk. Our sky grows in it, and gravity's waves run through it. *It can't be, in any piece:* true if gravity answers each thing as it is. Then its shape is open, or it shakes. One way out is left: a gravity that feels only the average. *Because it is a superposition:* true if gravity is quantum. Then no single shape or history will do. Every shape is there at every spot, each at some size. That is close to your "everything everywhere all at once". It begins at our own four directions. Against it: Einstein's plain law allows a bulk at rest, and no data show yet that gravity is quantum. That the whole shows no change has another reason: nothing outside it keeps time. For you: may the check page's sentence go on the map?» |
| **In `BREAK-909.md`:** | «No second reader yet.» → «Second reader: `CHECK-LAW-909.md`; its corrections are worked in and marked Q2.» · «*So the tie alone gives no motion. The waves do.*» → «*So this proof gives no motion. The count does (`LAW-NEVER-REST-909.md`, A; Q2): from four directions up the tie leaves more open than one history can fill, and what is over are just the kinds of wave.*» · «5. **"It is all motion at once" isn't proved, only "never none".**» → «5. **"It is all motion at once": more than "never none" can be proved, less than "all alike" (Q2).** In the full law, on a grid, every unit shape is there at every spot, each at some size (`CHECK-LAW-909.md`, 1).» · «¦ **flat, bare, closed: its 28 sizes** ¦» → «¦ **flat, bare, closed, its waves left out (Q2): its 28 sizes** ¦» · «drives them after all (computed, c5), unless partners of half a turn cancel it ¦» → «drives them after all (computed, c5), unless partners of half a turn cancel it. *With the waves in, the size's total push can't be settled (by hand, Q2)* ¦» · «**falls as worded** (0.2, 0.3); stands for the 20 kinds of wave» → «**true in the quantum law (`LAW-NEVER-REST-909.md`, B; Q2), but no sign of motion** (0.2); what counts are the 20 kinds of wave» · «not shown; "never none" is» → «shown as "every shape, each at some size", on a grid (Q2); "all alike" isn't» · «there the second half is owed.» → «there the second half holds on a grid only (`CHECK-LAW-909.md`, 3, Q2).» · «*Owed:* the second half in full law.» → «*Owed:* the second half in full law without a grid (Q2).» · «least motion of one kind, as a change of length ¦» → «least motion of one kind, as a change of shape (of a length: a third of it, Q2) ¦» · «**For M, in plain words.** I tried some twenty ways to build a bulk at rest. By Einstein's plain law it works: a bulk could lie at rest for ever. By quantum rule it can't. One arrangement without push isn't possible, not even for a moment, and that takes one line. From four directions on gravity has waves, and none of them stays without push, in no piece of the bulk and for no time. So your law holds if gravity is quantum, and "because it is a superposition" comes out with it. Against it: no data show yet that gravity is quantum. Some things do stay put: counts, and the mean over an endless bulk. That the whole shows no change has another reason, so I'd leave it out of the law. For us the least motion is far too small to see. For the bulk, at its own size, it is percents.» → «**For M, in plain words.** Your law stands, in three steps that aren't equally sure. *It isn't at rest:* sure, if our plane is a part of the bulk. Our sky grows in it, and gravity's waves run through it. *It can't be, in any piece:* true if gravity answers each thing as it is. Then its shape is open, or it shakes. One way out is left: a gravity that feels only the average. *Because it is a superposition:* true if gravity is quantum. Then no single shape or history will do. Every shape is there at every spot, each at some size. That is close to your "everything everywhere all at once". It begins at our own four directions. Against it: Einstein's plain law allows a bulk at rest, and no data show yet that gravity is quantum. That the whole shows no change has another reason: nothing outside it keeps time. For you: may the check page's sentence go on the map?» |
| **In `FROM4D-909.md`:** | «No second reader yet.» → «Second reader: `CHECK-LAW-909.md`; its corrections are worked in and marked Q2.» · «**So there is no such move. No quantum gravity is used,» → «**So there is no such move, for as long as our sky thins (Q2). No quantum gravity is used,» · «proved for every law of that kind (READ, 2203.01982; near it 2301.10261)» → «proved for every such law without memory (READ, 2203.01982; near it 2301.10261), and with memory too, by one line on chances (`CHECK-LAW-909.md`, 5, Q2)» · «"results inconsistent" with it, but that "does not prove" gravity quantum (READ, Page and Geilker 1981; it holds if no outcome is ever singled out). Kinds that follow what is recorded are alive (READ, 2611.31247)» → «"results inconsistent" with it if no outcome is ever singled out, and the law itself "mathematically inconsistent" if one is; that "does not prove" gravity quantum (READ, Page and Geilker 1981; Q2). Kinds that follow what is recorded are alive, but belong to the row above: they shake where something is recorded, and may rest only where nothing is (READ, 2611.31247, 2; Q2)» · «By one paper a gap is left; by another the first such law is out (READ, 2603.29230).» → «By one paper a gap is left, 5 powers of ten wide at the narrowest and 16 at the widest, "preliminary" (Q2); by another the first such law is out, if two bounds are "naively combined" (READ, 2603.29230).» · «*The proofs name no number of directions,* so they carry over to eight (deduced from their abstracts).» → «*The proofs name no number of directions* (2605.05375 works in our four); the one line on chances needs none, so it holds in eight (exact, Q2).» · «And it can't come to rest while anything in it keeps the rule of place and push, if gravity answers it. The whole shows no change, because it's all motion at once."*» → «And it can't come to rest while anything in it keeps the rule of place and push, if gravity answers it as it is, thing by thing."* *Beside the law, not in it (Q2): "Seen as a whole it shows no change, for nothing outside it keeps time. That is no rest."*» · «**For M, in plain words.** You asked for full support from four dimensions. For one half of the law we have it. Nothing has been found without motion, not even at the least warmth. Gravity's waves are measured, some 490, and in your bulk each one is the bulk's own shape swinging, at every depth. Our sky grows. From that alone it follows, without quantum gravity, that the bulk isn't at rest. The word "never" is the other half. It follows if gravity is quantum, and that isn't measured yet. If gravity isn't, it would have to shake: "never at rest" would hold, but your "because it is a superposition" wouldn't. One way out is left, a gravity that feels only the average of things. An experiment of 1981 speaks against its simplest form. So, given the bulk: not at rest is sure. Never at rest is well founded, not measured.» → «**For M, in plain words.** Your law stands, in three steps that aren't equally sure. *It isn't at rest:* sure, if our plane is a part of the bulk. Our sky grows in it, and gravity's waves run through it. *It can't be, in any piece:* true if gravity answers each thing as it is. Then its shape is open, or it shakes. One way out is left: a gravity that feels only the average. *Because it is a superposition:* true if gravity is quantum. Then no single shape or history will do. Every shape is there at every spot, each at some size. That is close to your "everything everywhere all at once". It begins at our own four directions. Against it: Einstein's plain law allows a bulk at rest, and no data show yet that gravity is quantum. That the whole shows no change has another reason: nothing outside it keeps time. For you: may the check page's sentence go on the map?» |
| **In `FROM4D-909.tsv`:** | «the way out is alive in this form; it follows chance records» → «a case of plain gravity that shakes, where something is recorded; the way out only where nothing is (Q2)» |

**For M, in plain words.** Your law stands, in three steps that aren't equally sure. *It isn't at rest:* sure, if our
plane is a part of the bulk. Our sky grows in it, and gravity's waves run through it. *It can't be, in any piece:* true
if gravity answers each thing as it is. Then its shape is open, or it shakes. One way out is left, for a piece (Q3): a
gravity that feels only the average. *Because it is a superposition:* true if gravity is quantum. Then no single shape
or history will do. Every shape is there at every spot, each at some size. That is close to your "everything everywhere
all at once". It begins at our own four directions. Einstein's plain law does allow a bulk at rest, but not ours, with
matter all through its flat, even sky (Q3). Against it: a piece may rest a while, and no data show yet that gravity is
quantum. That the whole shows no change has another reason: nothing outside it keeps time. For you: may the check
page's sentence go on the map?
