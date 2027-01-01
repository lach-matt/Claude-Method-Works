# Does the list of moves need ways without an end? (item 991)

*[Item 1033, which light is meant here. No sum here relies on light. Elsewhere the word means light's pace or a ray or
a cone at light's pace. «light sees the ways flat» is a rule for measuring distances; nothing need run there.
(`LIGHTKINDS-1033.md`)]*

*[2026-12-29.]* The board's own answer to 991, checked by the second reader of 983; the two pages of 983 are set right
by it (`WORDS-991.tsv`). `lemmas/ends_991.py` (e01 to e10; 10 broken copies caught); `lemmas/Ends991.lean` (core, 3
theorems, 3 false copies refused). F: the pace turned over; *room*: the sum of F⁻⁶ over the hidden ways. *Held*: the
room is neither nought nor endless, and a rim, if there is one, lets the wave stand. 441, 484, 746, 908, 971 hold.

**The answer.** *The board is right, with one word changed.* The list 10, 11, 12, 13, 16 doesn't ask whether the ways
end. It holds for any region of four plain flat ways, with a rim or without. **But "no way comes round on itself" is a
little too weak:** a cone has no straight way that closes, and it leaves 14. *What carries the list is: no gluing.*
"Never 36" asks nothing of the ways at all. *My own page leaned on 959 for nothing* (`CHECK-STAND36-983.md`, 2).
## 1. The proof (by hand; a region of plain flat ways, a flat sky alike at every hidden place)
1. *A move takes the whole to the whole.* Then a move and a step of our sky, less the two in the other order, is a move
   as well. Do that to a pull inward twice and to a tip or a stretch once: what comes out goes along the hidden ways as a
   shift or as a step in size.
2. *A step in size* makes k² rooms of one. Shut (Lean `no_step_in_size`; e06). *A shift* that keeps region and pace needs
   whole endless lines of one pace. Shut. So no pull, tip or stretch is left, rim or no rim.
3. *Left are stiff moves.* A ball with over half the room meets its own image under each (Lean `large_parts_meet`), so
   none leads far off, and the group is compact. It has a fixed spot, not always one inside the region: a shell has 16,
   too (e03). So it is made of turns: 0, 1, 2, 3, 4 or 6.
4. Four lead anywhere on the skin, and so do three that act alike: region and pace are round, and it is six. ∎
- *Tried with rims, an even pace inside (e01):* box 10, disc and two stretches 11, two discs 12, ball and stretch 13,
  ball 16. *A sky that grows evenly:* the same.
## 2. The smallest premise
- **(a) The list:** held; light sees the hidden ways as plain flat; *and no loop in them brings anything back shifted or
  turned.* Shifted is the rolled-up sheet: up to 14. **Turned is the cone** (exact, e04): call each place one with the
  place a quarter round on in two pairs of ways at once. No straight way closes, the room has an end, 14 moves are left.
  *With any gluing whatever it is 10 to 14 or 16, never 15* (e05).
- **(b) "Never 36":** held, a flat sky alike at every hidden place, and moves of the whole. Nothing on ends, loops or
  flat ways: at most 20 (e08). *Proof:* as in 1; a tip that shifts would raise a function at every turn, while a room
  with an end brings it back again and again (Lean `rises_never_returns`).
- **Does "nothing outside" work in a proof?** *Once, as a definition:* a move of the bulk takes all of it to all of it.
  Asked only from inside, a mere box has all 36 (e02). *As "inextendible" it does nothing:* the rolled-up sheet has no
  edge and nothing outside, and leaves 14. A region cut off at a rim could be continued, and has the list.
## 3. Item 991, (b) and (e)
- **(b) Half.** Right for falls. But the room with an end is that of the part in which our sky's time runs. Told on,
  638's far half has endless room (e09), unless a second sky cuts it. So "held" is said of our part, and the list too. A
  move of the whole that keeps our plane keeps that part, so it adds none. And one part may be continued in more than one
  way (READ, hep-th/9210123, p. 5: A, B, C), so "the whole" isn't told by our part.
- **(e) Right for 638** and all ways endless by light's count: never by our clock, 3.5e-18; 5.6e-14 s by what falls.
  *Wrong for a last place that light reaches:* 6.2 bends down that takes 1.1e-15; 1.7e-11 s (e10).
- *(a) there:* where a way ends at a rim a shift is shut by the rim, not by an endless room.

**For M, in plain words.** Your sharper word costs the list nothing: ten to sixteen stand whether the ways inward run on
or end at the bulk itself. They need only that nothing in there is glued to itself, neither rolled up nor closed to a
cone. "Never 36" needs not even that. "Nothing is outside" does one thing in the proof: it says that a move must carry
the whole bulk onto itself.
