# Trying to build a bulk at rest, and what is left of the law (item 909, BREAK)
*[A helper's page, 2026-12-28. Second reader: `CHECK-LAW-909.md`; its corrections are worked in and marked Q2; Q3:
`CHECK-HISLAW-916.md`.]* Script: `lemmas/break_909.py` (a1 to e3, own code; 23 checks, 23 broken copies, all caught; 7
s, 5 s). `lemmas/Break909.lean` (Lean 4.33, core only; 4 broken copies refused). No search: what is in print is
recalled. The law's own page wasn't opened. 441, 459, 746 hold. **Words.** *Height*: what a wave or a size is. *Push*:
what leads it on. *Settled*: one value, no spread. *Patch*: a piece of the bulk. *Marks*: rulers and clocks.

## 0. What goes against the draft, first
1. **Einstein's plain law allows a bulk at rest, for ever, but not one with matter all through our flat, even sky
   (exact, `CHECK-HISLAW-916.md`, 1; Q3)** (exact, a1): 638's shape has no push at all and meets every tie. In an
   endless bulk even a shake runs off, and each place comes to rest again (computed, a3). *For a patch nothing in plain
   gravity forbids rest (Q3). There the law is a quantum law, and for gravity itself no data show that half yet.*
2. **"Its pushes all nought" is no test of rest.** The 28 pushes go by marks. A bent slice of nothing, flat and empty,
   has pushes (exact, b1); and in any bulk, however wild, one can lay the slice so that all 28 are nought at a spot
   (exact, b2). *Only the 20 kinds of wave are blind to marks* (first order, c6).
3. **The proof by the energy tie proves too much.** "Were the whole alike for every shape, the tie would fail" is right,
   with a constant or without (exact, c1; Lean `not_alike`). But word for word it holds in *three* directions too, where
   gravity has no wave (exact, c2, c3), and in a round space of that kind nothing moves at all (recalled). *So this
   proof gives no motion. The count does (`LAW-NEVER-REST-909.md`, A; Q2): from four directions up the tie leaves more
   open than one history can fill, and what is over are just the kinds of wave (Q2).*
4. **"That is why the whole shows no change" falls.** The tie does that, moving or not (`STILL-685.md`, 2).
5. **"It is all motion at once": more than "never none" can be proved, less than "all alike" (Q2).** In the full law, on
   a grid, every unit shape is there at every spot, each at some size (`CHECK-LAW-909.md`, 1). What is exact: if the
   energy is limited, every span of pushes has a chance above nought (d7, one wave; for fields in flat space of any size
   a theorem, recalled).
6. **Some things are without push for ever** (2): counts, undriven angles, a flat closed bulk's sizes, an endless mean.

## 1. The law that I couldn't break
> **"If the bulk's shape keeps quantum rule, as every field does that has been tested, the bulk is never at rest. Not
> even for a moment is it one arrangement without push. And in eight directions its shape has twenty kinds of waves: in
> no patch, however small, and for no time, however short, does any one of them stay without push, or stay at one
> height. Over one swing its push is never less, on the mean, than in its least motion. So the bulk is always a
> superposition."**

*Beside it, not in it:* "That the whole shows no change comes from the energy tie. It is no rest."
- **First half: never both** (exact; Lean `never_both`). Height times push, less push times height, is the quantum. Were
  both settled, at any values, that would be nought. *It needs no norm, no wave, no constant and no tie, and holds at
  any strength of the bend, in any number of directions.* So rest as defined, one arrangement and no push, is out.
- **Second half: neither alone, for no time** (exact for small waves on a given shape, 638's too; Lean `never_twice`).
  Push nought for a while means that nothing drives the wave; then its height is settled too, and that is the first
  half. *Held to a patch every wave is driven* (exact, d2). The only one that isn't is gravity's own even wave, Ω⁻³,
  spread over all the depth and all our sky. *No norm is needed here either.*
- **The floor** (exact, d1): over a time T, for any state whatever, mean push² ≥ least motion × √(1 − (sin ωT/ωT)²),
  with ω the swing. From half a swing on that is 0.976 of it or more.
- **What in eight forbids rest?** Kinds of wave, D(D − 3)/2: none in three directions, 2 in our four, 20 in eight (exact,
  c3). *So the second half holds from four on: our own four are its smallest case.* **Edges:** counts have no push, so
  no half speaks of them; a mean over an endless bulk has a grain that goes to nought, so only every patch is held.

## 2. The bulks I built
| bulk | at rest? | why, or why not |
|---|---|---|
| 638 by the plain law | **yes,** bare (exact, a1); **no** with matter all through our sky (exact, Q3) | nothing in that law asks a bare bulk for motion |
| the same, shaken, endless | **each place comes to rest** (computed: 2e-23 left, a3) | a wave along our sky never ends, only thins |
| the same between mirrors | **no:** 0.44 of its most push stays (computed, a3) | strong shakes pass once or twice, then make a hole (one stand-in field, a4); with the mirror at the bent bulk's very end weak ones too (recalled) |
| a round closed bulk, held | **yes, on a knife's edge** (exact, a2) | the least shake grows by e^(√5) each crossing |
| 638 as one sharp quantum shape | **no** (exact) | its pushes are wide open, and the tie fails |
| every shape alike, so push nought | **no** (exact, c1) | *by the bend at each spot;* by the constant too if there is one |
| nought push in a patch only | **no** (exact) | the same proof, inside the patch |
| nought for the 28, not for the fields | **no** (exact) | fields feel a shape's numbers, not its bend. *Unless one is tied to the bend itself, as 908's 3/14: at one value it switches the bend off, and the proof is silent (deduced, c7)* |
| nought for the fields, not for the 28 | **no** (exact) | a field that leans has more energy; `not_alike` again |
| flat, bare, no constant: its waves | **no** (exact) | each wave has its swing |
| **flat, bare, closed, its waves left out (Q2): its 28 sizes** | **without push, with a norm for its shapes** (exact in two ways of space; seven recalled, c4) | nothing drives them. *But then all shapes are there alike: never one arrangement.* Its waves' least energy, −25 ħc/L, drives them after all (computed, c5), unless partners of half a turn cancel it. *With the waves in, the size's total push can't be settled (by hand, Q2)* *(Q2)* |
| **a number that goes round: an angle** | **without push, with a norm** (exact, d3) | again spread evenly over the whole ring |
| **a count: lines, holes, the kind of space** | **settled for ever** | no push of the law leads it on (903) |
| **the mean over an endless bulk** | **settled and without push, in the limit** (exact) | it weighs without end. *638 is that mean. In a closed bulk (212) it is never quite so* |
| a law with no waves, in eight | **without push by its own rule** (recalled) | all shapes alike, no gravity waves: not our law |
| least energy nought, by partners | **no** (exact, d4) | the energies cancel, the swinging stays: 0.5 as before |
| warm; cold | **no** (known) | warmth adds; cold leaves the least motion |
| a hole's inside | **no, by the plain law already** (exact, e3) | no slice with a whole round shell in it is without push: over 10 c/r₀ at 0.8 r₀ |
| where the chance is nought (852), size nought | **nothing there to rest** | an edge, no state |
| one place held by watching it | **no** | it takes someone outside (212: none), and opens the push |
- *The fourth floor, in part:* gravity's waves in our four are the *bulk* in motion only if our gravity is the bulk's.

## 3. The rules it stands on, and how safe each is
- **The norm isn't safe, and isn't needed.** Wholes that meet the ties have no plain norm, and in some kinds of quantum
  law "all pushes nought" has one (recalled). *Both halves go without it.* With it comes more: at every single moment
  each wave's push has a spread. Without it a wave may be without push *at* a moment, and never just after.
- **The ties** hold in whatever order the law's pieces stand: no order brings in the bend (exact).
- **Quantum gravity** is what's assumed. *Without it* the shape could be one arrangement at rest, with only the fields
  in it swinging (deduced). For any quantum field in the bulk both halves hold as they are, with no word on gravity.
- **If fields make all of gravity** (817 by the letter), its 28 have no push of their own; all motion is the fields'.
- **"Patch":** beyond small waves no number of one spot is blind to marks (recalled): there the second half holds on a
  grid only (`CHECK-LAW-909.md`, 3, Q2) *(Q2)*.
- **A guiding wave with one true arrangement** is another way to read quantum law (recalled). There nothing moves in
  the least state, for a real wave has no flow (exact, d6). The odds are the same. *820 is another reading.*
- **If a closed whole has one state only** (disputed; `STILL-685.md`, 7), nothing in it has a spread, seen from outside.

## 4. "Never": how near to none it gets
- **On the mean the push *is* nought** in the least state (exact, d6): the motion shows in its square. **At a moment**
  one wave can have as little push as you like. A hundredth of the least push²: 50 times the least energy, and for under
  1/360 of a swing (exact, d1). *Not all waves at once:* that takes endless energy (recalled).
- **A patch found at rest by chance,** each wave under its own least push: 0.68 a wave. In a box as wide as the walls'
  reach: 1e-6; 1e-679 (a = 1.53; 6 l₅; 34; 4,099 waves; estimate). *Without a grain: exactly nought* (e2).

| ruler | least motion of one kind, as a change of shape (of a length: a third of it, Q2) | *(Q2)* |
|---|---|---|
| **the bulk at its own bend, a/√3** | **0.07; 0.008** (all 20 kinds: 0.3; 0.04), for a = 1.53; 6 l₅, the same for both ℓ | estimate; the law is at its limit there |
| our sky, 1e-10 m; 1 m; all of it | 1.8e-25; 1.8e-35; 1.4e-61 | computed: 1.13 Planck lengths over the ruler |
| *waves seen: 2015; the hum of 2023* | *1e-21; 2.4e-15* | recalled; 2e17; 1e36 times the least motion there |
- **At its own size the bulk trembles by percents.** *638 as one sharp shape is a tool good to that much, no better.*
- **Waves longer than a growing sky reaches** all but stop: (k/aH)² a growth time, 1e-4 at a hundredth (exact, d5).
- **In motion today needs no quantum:** our sky grows, gravity's waves run in it (measured). That isn't yet "never".

## 5. The draft, line by line
| the draft | verdict |
|---|---|
| "The bulk is never at rest." | **stands,** if its shape is quantum; for the whole by the plain law, too, with our sky's matter in it (Q3) |
| "In no state that gravity's law allows" | falls for the plain law and a bare bulk (Q3); say "quantum" |
| "are its pushes all nought, in no part of it, however small" | **true in the quantum law (`LAW-NEVER-REST-909.md`, B; Q2), but no sign of motion** (0.2); what counts are the 20 kinds of wave *(Q2)* |
| "it is never one arrangement alone" | **stands** for any time; at a moment only as a limit, with all pushes open |
| "It is all motion at once" | shown as "every shape, each at some size", on a grid (Q2); "all alike" isn't |
| "and that is why the whole shows no change" | **falls** |
- *Surest:* never both; the floor; 0.1 to 0.4. *Least sure:* the bulk's percents. *Owed:* the second half in full law
  without a grid (Q2).

**For M, in plain words** *(Q2, one text for the three pages)*. Your law stands, in three steps that aren't equally
sure. *It isn't at rest:* sure, if our plane is a part of the bulk. Our sky grows in it, and gravity's waves run through
it. *It can't be, in any piece:* true if gravity answers each thing as it is. Then its shape is open, or it shakes. One
way out is left, for a piece (Q3): a gravity that feels only the average. *Because it is a superposition:* true if
gravity is quantum. Then no single shape or history will do. Every shape is there at every spot, each at some size. That
is close to your "everything everywhere all at once". It begins at our own four directions. Einstein's plain law does
allow a bulk at rest, but not ours, with matter all through its flat, even sky (Q3). Against it: a piece may rest a
while, and no data show yet that gravity is quantum. That the whole shows no change has another reason: nothing outside
it keeps time. For you: may the check page's sentence go on the map?
