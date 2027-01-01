# The law that a bulk of eight directions is never at rest: derived and proved (item 909, law)

*[Item 1033, which light is meant here. Its sums use: the bulk's own unrest (needs no maker, if the bulk is there; no
light to see by); light's unrest in empty space (needs no maker). Elsewhere the word means light's pace.
(`LIGHTKINDS-1033.md`)]*

*[A helper's page, 2026-12-28. Second reader: `CHECK-LAW-909.md`; its corrections are worked in and marked Q2; Q3:
`CHECK-HISLAW-916.md`.]* `lemmas/never_rest_909.py` (a1 to d1, own code; 22 checks, 22 broken copies, all caught; 5 s
each way). `lemmas/NeverRest909.lean` (Lean 4.33, core only; 9 broken copies refused). No search, by the brief: print is
*recalled*. 441, 746 hold. **Words.** *Place*: a number of a thing, here one of the 28 that shape the bulk's space at a
spot. *Push*: what leads it on. *Settled*: asked, it has one sure answer; else *open*. *Tie*: what must be nought at a
spot. *History*: one shape of all eight directions, moving or not. *Moment*: a cut through it.
> **"The bulk is never at rest, because it is a superposition. By gravity's own rule no single shape, no single history
> and no list of them will do. At every spot every shape is there, each at some size. Twenty ways of being unlike are
> open, the twenty kinds of gravity's wave."** *(Q2: the third of three grades, if gravity is quantum. The first two,
> "isn't" and "can't be", ask for less: `CHECK-LAW-909.md`, 6.)*
>
> In signs: **[h, π] = iħ, (K + V)Ψ = 0 ⇒ KΨ = −VΨ ≠ 0; at each spot at least 27 of the 28 numbers h are open.** *K:
> what the pushes do; V: bend, constant, sheets, what is in the bulk; Ψ: the whole.*

## 0. What goes against it, first
1. **Einstein's plain law allows a bulk at rest, but not one like ours (Q3).** 638's shape with every push nought obeys
   it (exact, c9). *With matter all through our flat, even sky it doesn't: planes, walls and the constant can't hold
   that (exact, `CHECK-HISLAW-916.md`, 1). "In no patch" and "because" still come from gravity's quantum half, which no
   data show.* Without that half "never" stays for the whole, as long as matter fills our sky, and falls for a patch
   (Q3); "isn't" stays: measured, if our plane is a part of the bulk (`FROM4D-909.md`, 3, Q2) *(Q2)*.
2. **The board's draft had a cheap half.** "Its pushes are never all nought" is true (3, B), but a plain bulk at rest has
   pushes too, along a bent moment. *It proves no motion.* What does is "never one history alone" (3, A).
3. **It is tiny.** At its least motion the shape of our sky is open by 2.6e-35 over a metre. So one arrangement, held
   fixed for a sum, stays a good tool. *That fits 673: never nought, and by scale it can seem so.*
4. **Proved on a grid of spots, as fine as one likes; without a grid only deduced.** *The ties don't quite close on a
   grid (903, a9):* I use one tie at a time, and don't show that a whole which obeys all of them exists.
5. **Not derived: M's 822,** every speed alike. The law says "every shape, each at some size" (Q2), not "evenly all".
6. **If space comes in smallest steps, as loops have it,** "neither half alone" falls, and floor 4 is silent (Q2);
   "never both" stays (recalled).
## 1. What the words mean, so that they can fail
| word | in words | in signs |
|---|---|---|
| **rest;** motion | all that can be asked is settled, places and pushes; motion: something is open | ⟨A²⟩ = ⟨A⟩² for every A |
| at a spot; in a patch | the same, for the 28 + 28 there; for all sums of them over the patch | A made there only |
| rest of the whole | one history, in which nothing changes. *I deny more: any one history, even a moving one* | Ψ is nought off the moments of one g |
| **never** | in no state that the law allows; so at no reading of a clock inside, in no patch | for all Ψ |
| **no change of the whole** | *another thing, and true* | HΨ = 0 |
## 2. The ground: six things, and who needs them
| | standing | needed by |
|---|---|---|
| **G1** place and push don't commute | measured in 4D for matter and light; for the bulk's fields (843) it follows if they are the ones measured here; for gravity a belief | all four floors |
| **G2** at each spot a tie, nought on the whole, with the push squared in it | its plain half is Einstein's law, measured in 4D; as a rule on Ψ a belief | floor 4 |
| **G3** the tie holds the bend: a spot feels the next | measured: gravity's waves travel | floor 4, B |
| **G4** nothing outruns light; a least energy | measured in 4D for fields; for gravity's small waves on 638 exact (753: no mass² below nought) | floor 3 |
| **G5** small moves do little; **G6** four directions or more | G5 usual, loops drop it; G6 ours, 638 | floor 2; floor 4, A |

**The plain floor, no quantum rule at all** (proved, Lean `plain_floor`): what is at a spot is read off shape and push.
*So if one thing moves against another, the bulk's shape or push changes somewhere.* Things do move. **That much of M's
law only asks that Einstein's law, measured here, holds there.** *Not "everywhere":* round an even ball that throbs,
nothing outside changes (known).
## 3. The floors
| floor | what holds | proof |
|---|---|---|
| **1. One pair: never both** | Any state, any law, any number of directions, any patch, for a patch has pairs of its own. *It needs G1 only: the surest part* | Lean `never_both`; a1. If both had one answer, their order wouldn't matter, and iħ would be nought ∎ |
| **the exact class** | A thing can be at rest just when its numbers can all be given one answer each that adds and multiplies as they do | Lean `no_sure_answers`; by hand, that settled answers multiply |
| **2. Neither half alone, on a line** | Spread × spread is ħ/2 at least; in any hollow the least energy lies above the hollow's floor | by hand; a2. Lift all pushes by a hair: a sure push stays sure, with another answer. States with unlike sure answers share nothing, yet a hair changes next to nothing: a clash ∎ |
| **3. A field: at its least motion no patch holds one sure answer** | *If* the law is alike at all places and moments, energy has a least, what is done out of light's reach doesn't disturb, and all states can be made from the least one, *then* nothing asked within a patch has a sure "no", in any state of bounded energy. Eight directions are as good as four | in print (Reeh, Schlieder, 1961; recalled) |
| the same, a free field on any fixed shape | *638's walls are no hindrance: its shape has kinks there, no jumps* | own, by hand; two known steps recalled. Its law is φ̈ = −Aφ. A sure answer in a patch would leave a u, not nought, with u and √A u nought in some other patch. f(y) = e^(−y√A)u obeys f″ = Af, a smooth law with one way more, and starts there without height or slope. So it is nought all over, and so is u ∎ |
| the same, on a grid | **A patch has a sure answer just when √A leads something in it nowhere outside it.** With 14 spots, neighbours tied, no patch up to half the net has one (b2, 60 digits) | own, by hand, exact; b1 |
| **how much, for gravity's own waves** | **In eight, 20 kinds: 0.293 (l₈/s)³. Ours, 2 kinds: 1.6 l_P/s.** Pace c/s | b4, exact for flat space; a soft ball of width s; root mean square |

| thing | push alone nought? | place alone settled? | all at rest? |
|---|---|---|---|
| on a line (gravity's 28, a field's swing) | never; a limit only, spread without end | never | **never** |
| on a ring | **yes, all places alike** (a3); any hill on the ring ends that | never | never |
| two-state thing, a spin s | one of its three numbers, yes | the same | **never:** the spreads add to s or more (a4) |
| the whole turning of two spins that cancel | yes, all three are nought (exact, a4) | – | *yes, but only as to turning* |

| patch | by how much its shape is open | how sure |
|---|---|---|
| l₈, the bulk's grain (4.9e-27 to 2.5e-25 m) | 0.3 | estimate, at the law's edge |
| as wide as 638's walls bend, a = 1.53; 6 l₅ (8.5e-27 to 8.4e-25 m) | 0.057; 0.007, at any ℓ | estimate, the flat formula at its edge |
| the README's hole (8.5e-18; 2.1e-16 m), where gravity runs in five | 2.0e-14, both | estimate |
| a millimetre; a metre; a kilometre of our sky | 2.6e-32; 2.6e-35; 2.6e-38 | computed, for a patch even in the depth |

**Floor 4, gravity's whole law. No size of Ψ is asked, so it is good for the whole.** Two theorems, each from *one* tie:
- **(A) At least 27 of a spot's 28 numbers are open** (by hand; c4 to c7, c12). Say Ψ lies on a smooth set; take its
  sharpest part across the set. The tie has the push squared, so it sharpens that by two orders, times the tie's square
  of the ways across. Nothing else in it, tension, constant, bend or field, can undo that. So the square is nought for
  all ways across, and with one minus sign among 28 that leaves one way at most. ∎ *One arrangement* has none open.
  **One history, at all its moments, by all rulers and clocks, has 8 a spot at most, and is shut out, and so is any list
  of histories, even an endless one (Q2); of the 27, 19 at least are truly unlike histories: all but 7 marks and the
  history's own clock.** *Sets that aren't smooth (Q2): by another road, which shows more. All other spots held as they
  are, a spot has* every *unit shape, each at some size (by hand, from Holmgren's theorem, 1901, recalled;
  `CHECK-LAW-909.md`, 1).*
- **(B) No push is settled, at any spot, at any value** (by hand; engine by Lean `settled_dies`, `settled_dies_twice`;
  c1 to c3). The tie at spot x feels the shape next door, at y, to the second power. Take the push at y twice against
  it: the pushes at x drop out, *in whatever order they stand,* and for the seven stretches a factor is left that is
  never nought (z3). For the 21 shears it can be; but then it is a settled number of the shape at x, and the tie at x
  forbids that. ∎
- **753's undefined product** does nothing on a grid: all orders give the same, and what is left grows as the grid gets
  finer. *Without a grid it is a deduction; nobody has that law.* **638's sheets and constant change nothing:** they
  hold no push of gravity's; a sheet's own place can't be settled either, if it has a tension (exact, c11). **Neither a
  constant nor a bend at large is needed,** only neighbours. *One patch only?* No: each spot has its own proof.
## 4. Turned round: which bulks could be at rest?
| bulk | at rest? |
|---|---|
| quantum half off | **yes,** if nothing in it moves and no matter fills our sky (Q3): 638's shape (c9) |
| flat, bare, no constant, the same at every spot | every push may be nought, all shapes alike (exact, c8); *one shape alone never.* Half a rest; allow neighbours, and it is gone |
| three directions or fewer | **not shut out by A:** no wave of gravity, all that is open is marks (Q2), and one history has room. *Never both, floor 1, holds there too* |
| **four, and all above** | **no** (Lean `one_history_too_small`). Ways out of one history, D(D − 3)/2: 0 in three, **2 in ours,** 20 in eight (exact, c5). **So the law begins at just our four directions.** *The two here are Einstein's two kinds of gravity wave: the waves are measured; that there are just two is tested in part (recalled)* |
## 5. Why the whole then shows no change, in the same breath
**One line, KΨ + VΨ = 0** (Lean `same_breath`; c10). *Read as a sum:* nothing changes, the whole goes over into itself.
*Read as two parts:* what the pushes do is just minus what bend and matter do, and that isn't nought (deduced: V nought
at a spot is again too thin a set). **Were the pushes to do nothing, the tie would fail.** By a clock inside, the same
whole swings (c10). *But "no change" tells nothing by itself: a whole in which nothing moves shows none either. So this
line stands beside the law, not in it. And it takes a whole with nothing outside (212): 638 as drawn has an end, where
its energy is a clock (Q2).* *M's 685 and 908, "because it is a superposition", comes out of the tie and isn't put in.*
## 6. What is new, what would show it wrong, and 902
- **Known:** floors 1 to 3; the tie (DeWitt, 1967). **The joining is ours** (print not searched): 8 against 27, hence
  "from four directions up"; the push next door, blind to the order of the pushes.
- **Wrong if** a thing is found with spread × spread under ħ/2; if two masses that should share by gravity don't (floor 4
  falls; the plain floor, and floors 1 to 3 for the fields, stay); if the whole's law has no push squared.
- **902's objection stays, but not its words.** "In a bulk at rest a move only rules what two places share" put two
  things in one word. What it needs is a state that the move leaves as it is, the least one. *A bulk all in motion, at
  its least, meets that too:* two tied places have both pushes open, share 0.033 bit, and keep just that (computed, d1).
  *What makes sharing is motion above the least:* let the tie swing, and after twelve turns they share 6 bits (a spring
  shaken hard; in our bulk real motion adds next to nothing, `MOTION-908.md`, 2, Q2) *(Q2)*. So say "at its least
  motion", not "at rest". Amounts: a sister's (`r908/motion`).
- *Surest:* floor 1, c1, c4, c5, the count. *Least sure:* that gravity is quantum at all; A without a grid.

**For M, in plain words** *(Q2, one text for the three pages)*. Your law stands, in three steps that aren't equally
sure. *It isn't at rest:* sure, if our plane is a part of the bulk. Our sky grows in it, and gravity's waves run through
it. *It can't be, in any piece:* true if gravity answers each thing as it is. Then its shape is open, or it shakes. One
way out is left, for a piece (Q3): a gravity that feels only the average. *Because it is a superposition:* true if
gravity is quantum. Then no single shape or history will do. Every shape is there at every spot, each at some size. That
is close to your "everything everywhere all at once". It begins at our own four directions. Einstein's plain law does
allow a bulk at rest, but not ours, with matter all through its flat, even sky (Q3). Against it: a piece may rest a
while, and no data show yet that gravity is quantum. That the whole shows no change has another reason: nothing outside
it keeps time. For you: may the check page's sentence go on the map?
