# The law that joins all 36 to all 36, as theorems (item 899)

*[Item 1033, which light is meant here. Its sums use: anything that moves as light does, of whatever kind (so no maker
has to be named). Elsewhere the word means a ray or a cone at light's pace. «light's letters» are eight numbers that
tell how a thing without rest mass runs; no wave is needed. (`LIGHTKINDS-1033.md`)]*

*[Item 908: the bulk is all motion at once and never at rest. Where this page says still, static, quiet or at rest of
the bulk, it means one arrangement held fixed for the sum.]*
*[A helper's page, 2026-12-28. Second reader: `CHECK-LAW36-899.md`; its corrections are worked in and marked Q2.]*
Files: `lemmas/Law36.lean` (Lean 4.33, core only, 21 s; nothing left open; axioms: propext, Classical.choice,
Quot.sound; five controls inside; of eight broken copies seven refused, one not through in 59 s),
`lemmas/law36_prove_899.py` (own code; 43 checks, 6 s; 27 broken copies, all caught, 5 s). No search. 441, 459, 746
hold. *Textbook in kind (recalled); new is what it says of our bulk.* **Marks.** **[L]** proved by Lean, for any number
of letters and any numbers that add and multiply as the real ones do. **[Z]** proved by z3 for all real numbers, eight
directions. **[P]** exact, whole numbers and fractions, on the tables named. **Words.** *Part* S: a form with equal
corners. *Move* X: a straight-line flow z' = X z of the *letters* z. *Pairing* W: a table with opposite corners, nowhere
nought; P = W⁻¹ *drives*, W *is kept* (J standard: both ±J). **The law.** *A part is an energy, H = z·S z/2, and its
move is the flow which that energy drives:* **X = P S.** **The answer.** *The board's algebra holds, for every pairing.
Beyond it: "a part drives a flow and loses nothing by it" already forces a pairing (T0). No other rule treats all alike
(T2). The walls' fifteen never come by this law on the eight directions, whatever the pairing; on light's eight letters
they do, exactly (T5).*
## 0. What goes against it, first
1. **It is cheap** (exact): any pairing does it, with 2, 4, 6, 8 letters: 3, 10, 21, 36. It knows no gravity.
2. **Every pairing marks out directions in our sky** (T6). Our three turns alone keep none. One that pairs ours with the
   outside also picks a state of rest: no boost keeps it. That stands against 328's one light cone.
3. **"The only rule" leans on all 36 turns; the bulk's ruler allows ten at most,** and with those ten 13 rules pass
   (T2d). *T0 needs no turns: of the 13 two lose nothing, and they are pairings (`CHECK-LAW36-899.md`, c14) (Q2).*
4. **The walls' fifteen aren't moves of this law** (T5). 870's link and this law are two things.
## T0. Why a pairing at all
*Let every part drive a straight-line flow, two together the sum. If none changes its own energy, the flow is z' = P S
z, one P for all, with opposite corners (that the slope comes out by itself: `CHECK-LAW36-899.md`, 5). If none is idle,
P is nowhere nought, and the number of directions even. For the pushes of a thing at rest all 36 are idle; with its
places counted in none is, and the pairing is place with push (Q2).*
- **By hand.** The slope is v = S z, and H changes at the rate v·P v. S = 1 makes v anything: put eᵢ, then eᵢ + eⱼ, and
  Pᵢⱼ = −Pⱼᵢ. In an odd number det P = −det P = 0. *In general P is pairing + rubbing.* **Machine.** [L]
  `no_loss_needs_a_pairing` (its middle step: no loss for any slope), and back *(Q2)*; [Z] T0z; [P] T0a, T1b. *Broken:*
  with rubbing in P energy goes.
## T1. All to all
*For any pairing, S → P S takes the parts one to one onto the moves that keep it, XᵀW + W X = 0. 36 to 36.*
- **By hand.** X = P S gives W X = S and XᵀW = −S. Back: if X keeps W, (W X)ᵀ = −XᵀW = W X, a part. A part is free on and
  above the diagonal: 8 + 28 = 36. **Machine.** [L] `all_to_all`, `parts_are_free`, `thirty_six`; [Z] T1z; [P] T1a: three
  pairings without pattern, all moves that keep them found by solving: 36, each from a part. *Broken:* W with equal
  corners.
- **Nought somewhere** (P, T1d): a table that pairs only two of the eight joins 15 parts and leaves 21 idle; four 26; six
  33. *One bundle of lines isn't enough. That 15 is an accident, not 870's; of the table's kind are only 3, 10 and 21 of
      them (Q2).*
## T2. Alike, and the only one
*Turn the letters by any A that keeps the pairing: part and move turn alike. Up to a factor no other linear rule does.*
- **Alike.** AᵀW A = W gives A P = P A⁻ᵀ, so P (A⁻ᵀS A⁻¹) = A (P S) A⁻¹. **The only one.** W times the rule is a rule F
  from forms to forms that goes along with brackets. For one letter u, u² commutes with u² and with u w for each w not
  paired with u; so F(u²) does. {u², F} = 2u{u, F} = 0: F lacks u's partner. {u w, F} = u{w, F} = 0: F lacks w's partner,
  for each such w. Left: F(u²) = c u². Turns that keep the pairing take any letter into any other: one c for all. Squares
  of letters make up every form. **Machine.** [L] `alike`; `only_rule_to_moves`, any number of letters, standard pairing
  (T7 brings any other to it); [P] T2b: 1,296 unknown numbers, **the space has size 1**; still 1 if the rule may lead to
  any of the 64 flows. *Broken:* with only the 16 turns that keep ours and outside apart, 4 rules.
## T3. 10, 16, 10
| if P pairs ours only with outside (name in print) | the move reads | changes | in words | among themselves |
|---|---|---|---|---|
| ours × ours, 10 (shape) | ours | outside | **a kick:** the place changes the push | leave one another alone |
| ours × outside, 16 (stream) | each its own | each its own | **stretch 10, turn 6** of ours, the outside mirrored | close |
| outside × outside, 10 (push) | outside | ours | **a run:** the push changes the place | leave one another alone |
- **By hand.** With W = (0 C; −Cᵀ 0) and S = (A B; Bᵀ D), P S has rows (−C⁻ᵀBᵀ, −C⁻ᵀD) and (C⁻¹A, C⁻¹B). *The names
  "kick" and "run" take the outside four as pushes: that is candidate (a).*
- **If P pairs some of ours with one another** the counts stay, the kinds don't. *Ours leave one another alone if and
  only if P pairs no two of ours,* for {u², v²} = 4 P(u, v) u v. One pair inside: 3 kicks, 4 mixed, 3 that turn the pair
  in itself. Two pairs: no kick, all ten turn ours among themselves. *If the outside four are read as our pushes,* lines
  through our own sky put a pair of ours into W, not into P: ours still commute, the outside pushes no more. *In
  `LAW36-DEFINE-899.md` the letters are the eight pushes, and the lines are P itself (Q2).* **Machine.** [L]
  `ours_change_outside`, `ours_commute_iff`; [P] T3a to T3e, all 105 along the axes. *Broken:* one pair inside ours.
## T4. Energy and flow: 36 is all
*(i) A flow keeps the pairing if and only if it comes from a part. (ii) The bracket of two moves is the move of their
energies' bracket. (iii) Such flows, and only they, keep all four amounts of disorder of every filling.*
- **By hand.** (i) The rate of EᵀW E is Eᵀ(XᵀW + W X)E; then T1. (ii) P S P T − P T P S = P (S P T − T P S), and that is
  a part. (iii) A spread Σ goes to E Σ Eᵀ, and E Σ EᵀW = E (Σ W) E⁻¹: same det(t − Σ W). Back: let X = P (S + A), A with
  opposite corners. For Σ = u uᵀ + v vᵀ the amounts' squares change as W(u, v) times u·A v; nought for all u, v means A =
  0. **Machine.** [L] `all_to_all`, `brackets_agree`, `bracket_is_part`; [P] T4a (all 630 pairs), T4b (finite flows),
  T4c. *Broken:* each of the 28 other flows breaks the pairing and an amount.
## T5. The two fifteens
- **Where the walls' fifteen lie: outside the law.** At a spot: 5 shifts and 10 turns, of our four and the depth (deduced
  from 870). *Shifts* come from energies with one letter, *turns* from opposite corners.
- **No pairing helps** (exact): *all pairings that those ten turns keep are nought on our four and the depth.* Keep the
  turn of a with b, and a pairs with no third; keep a with c too, and a pairs with nothing. The straight pairing keeps
  one of the ten, time with depth; along the axes none keeps more than four (P, T5h). [L] `two_turns_too_many`.
- **The atom's fifteen** (P, T5a to T5c) need the pairing *and a second form* K, of four plus and four minus, with (P
  K)² = −1 *(Q2)*. The parts that go along with K are 16: *ten couples, a part of ours with one outside, and six
  between.* Less K itself: 15. **K is a ruler with four times, and the sixteen are its turns that keep the pairing.**
  *If the wall ways counted like time* (`PAIR-893.md`, 3), they would be 16 of the bulk's own 28 turns (T5j).
- **One pairing by which both fifteens come from the same forms? On the eight directions of our bulk: no** (exact). The
  ten turns leave three directions alone, and no letter (T5g). **On the eight letters of light in our four: yes, and only
  one** (exact, T5i): each of the fifteen, times light's push, is one form in its letters; just one pairing, up to a
  factor, lets these forms move light's place as they should; they are the atom's fifteen. *`FLOW36-892.md`, 3.3, made
  exact.* [L] `fifteen_keep_a_pairing`, `fifteen_keep_a_ruler`.
## T6. One time
*No pairing's quarter turn (j² = −1) keeps a ruler G with one time; with 0, 2, 4, 6 or 8 times one does.*
- **By hand.** Let e be time's direction, u = j e. The ruler is kept: u·u = −1. G j has opposite corners: e·u = 0. But
  what is square to time is like space, u·u ≥ 0. *Any odd number of times:* det j = 1, so det G j < 0, yet a table with
  opposite corners has det ≥ 0. **Machine.** [L] `no_quarter_turn`; [Z] T6x; [P] T6a, T6b. *Broken:* two times.
- **What survives:** T0 to T4 and the atom's side of T5; they use no ruler. **What falls:** of the bulk's 28 turns only
  ten, six or four carry the law along (three, two or no equal sizes among the pairs without time; T6c).
- **Our sky** (exact). Its three turns alone keep only pairings that are nought on x, y, z. If the three wall ways turn
  along, the straight one is kept. A boost never keeps a pairing of ours with the outside, whatever turn of the outside
  goes along: a stretch can't match a turn. [L] `two_turns_too_many`, `no_boost`; [Z] T6y, T6z; [P] T6d.
## T7. Which pairing?
- **28 numbers, all alike** if letters may be turned and stretched at will: take u, find v with W(u, v) = 1, go on in
  what is paired with neither (P, T7a). **With the ruler given four sizes stay,** one for time's pair, three for the
  rest; the other 24 are turned away (T7b, T7c). **Along the axes** 105; 24 pair ours only with outside, of two kinds:
  time with depth (6), time with a wall (18).

| what physics must still supply | how much |
|---|---|
| that every part moves these eight numbers, and none loses energy *(Q2)* | one yes or no: *for the pushes of a thing at rest no, for places and pushes yes; then the pairing is there (T0) (Q2)* |
| who is whose partner, if ours go with outside | 12 numbers: a state of rest 3, our ways 3, the outside's 6 |
| four sizes, each an action for an area | 4; *if alike, one length* λ, by ħ/λ². The law itself leaves the factor free |
| a second form K, for the atom's fifteen *(Q2)* | 20 more (P, T7f), or a ruler with four times |
## What is proved, and what isn't
- **Proved, in a sentence:** *give eight directions a pairing nowhere nought, and each of the 36 parts, as an energy,
  drives just one of the 36 moves that keep it, all to all, alike under every turn that keeps it, by the one such rule.*
- **Not proved by any of it:** that our bulk has a pairing, or which; that gravity's parts act as energies on eight
  directions; that those are the atom's letters; the order of the shells. *A refused copy of the Lean file shows that a
  hypothesis is used; that it is needed, the controls show.*

**For M, in plain words** *(Q2, one text for the two pages)*. Your law can be defined, and as mathematics it is proved.
Each of gravity's 36 parts is one move of whatever has a push: 36 to 36, everywhere. In the bulk at rest these moves are
only drifts, and none touches another. The table's 36 do act on one another. Your electric and magnetic pair makes ours
do so too: a charge on lines. On magnetic lines three parts join in. Where an electric and a magnetic charge stand at
one spot, our own ten do. All 36 do only if lines run through all eight directions. Against it: we know of no such lines
outside, and the bulk's bend speaks against them. The law of force is old and measured; new is what it says of the two
36s. It gives the table's moves and no atom. Why pairs at all? A rule that gives every part a motion and loses no energy
has to pair. If you agree, it goes on the map.
