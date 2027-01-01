# Two bodies of mass that swing as a pair: does gravity make them share, and could it be seen? (item 904, pair)

*[Item 1033, which light is meant here. Its sums use: the electric pull (made by charge that is there; no light on its
way). Elsewhere the word means small weight. «light's pull» here is the electric pull of charges; the page is about
gravity's. (`LIGHTKINDS-1033.md`)]*

*[A helper's page, 2026-12-28. Second reader: `CHECK-PAIR-904.md`; its corrections are worked in and marked Q2.]* Files:
`lemmas/pair_bodies_904.py` (b1 to b22, 22 broken copies, all caught; 1 s), its `.tsv` (all numbers; 27 rows of
sources), `lemmas/Pair904.lean` (Lean 4.33, core only, no gaps). READ: opened by me at the place named; *(x)*: extract
only; *there*: by `PRINT36-902.md`. 441, 459, 746 hold. **Words.** *Share*: entanglement. *Hollow*: what holds a body
near its place (own swing w). *Slope*: how a pull changes from spot to spot, its tide. *Tie* K: gravity's slope times
the weight, 2Gm²/d³ for two like balls d apart. *Jolt*: a knock from anything else, warmth too. *Middle*: the pair's
common centre. **Sets of 36:** only the table's moves and gravity's parts occur.
## The answer
- **If gravity obeys quantum law as light does, yes: a pair that is cold and left alone always shares** (exact). M's
  pair is the plainest case there is. *It takes for granted that a body in two places pulls from both; nobody has seen
  that,* so it is no proof yet.
- **How much hangs on one ratio, own swing over gravity's.** Gold balls that all but touch: 0.3 bits if it is 1.1, 0.014
  if 2, 3e-5 if 10. Bound by nothing but their pull, two bodies whose gap is at rest are *never* unshared, whatever
  their middle does (exact; follows from a theorem of 1991) *(Q2)*.
- **Seen: no.** Neither size nor swing stands in the way, but jolts. The quietest free weights that I found are jolted 9
  powers of ten too often even in the best shape there can be (4.6 powers in push), 12.5 at the distance that they had
  *(Q2)*.
- **All the moves that a pair in a plane could make are the table's 36; 16 mix the two bodies** (exact). *(Q2) Gravity
  itself uses few: a double star 11, two bodies over one another on two planes 10. The moves that keep the pair's whole
  turning are that turning and hydrogen's fifteen.*
## 0. What goes against it, first
1. **All of it stands on one step: the pull is a law between two places that are both unsure.** So light's pull works in
   every atom. For gravity it is taken over. If gravity is only given, nothing here shares (`SHARE36-902.md`, E2).
2. **Pushed harder, it shares no more** (exact, b21): a kick moves the clouds and leaves the share. Only what widens or
   narrows them helps: a cold start, or springs shaken in step (READ, 2511.09169, eq. 20).
3. **An even pull makes no share, only its slope does** (exact). A share is largest at the edge of falling together.
4. **Slow bodies can't show gravity's delay,** 3e-13 of a swing (exact, b20), and only that would speak for gravity's own
   quanta (READ, 2601.03214, 1). *On that point a swinging pair is the worst witness.*
5. **None of 862's sixteen passages is used,** still weight with still weight, our own ten. *No way opens.*
## 1. What M can mean, each worked
| pair | share | its two ways of swinging | how sure |
|---|---|---|---|
| **(a) in like hollows** | P1; three ways give up to half as much again *(Q2)* | together: w. Against, along: w² − 4Gm/d³; across: w² + 2Gm/d³ | exact, b1 to b3 |
| **(b) held by their own pull only** | never nought; 0.39 bits at least for like bodies if the middle is a bell *(Q2)*, with no upper end | the middle goes free; against: round one another | exact; the 0.39 computed, `check_pair_904.py`, c5 *(Q2)* |
| (c) let go unshared, in hollows | P3; gold at 1.1: up to 0.8 bits and back in 70 minutes | as (a) | exact, b10 |
| (c) let go free | osmium, 100 µg each, 0.3 mm apart: 0.01 *(log-negativity)* in 0.8 s | both spread | READ, 1906.08808, eq. 6; b11 |
| (c) one quantum of swing in one body | **1 bit half-way**; then all is in the other, unshared | a beat; gold, w ten times gravity's: 5.3, then 10.6 hours | exact for a weak tie, b12 |
| (d) hydrogen, by light's pull | 44 bits if its middle is spread over 1 µm | the like case: same law, other strength | exact; READ, quant-ph/9709052, eq. 22 |
| (d) neutron over the Earth, seen in 2002 | some 1e-42 bits | gravity's first step, 1.4 peV | READ, hep-ph/0306198; estimate, b16 |
- **P1 (exact, any two weights, any hollows).** *At rest they share if and only if there is a tie.* With q the one way's
  swing over the other's, *for two like bodies:* **bits = g(½(√q + 1/√q)),** g as in `SHARE36-902.md`, 2. *(Q2) Unlike
  weights m, m′ in like hollows: g(ν), ν² = 1 + ¼(√q − 1/√q)² · 4mm′/(m + m′)².* *By hand:* the lowest cloud is a bell
  with table W, and W² = A, the pull's own table; A₁₂ = W₁₂(W₁₁ + W₂₂), so W mixes just if A does.
- **P2 (by numbers: READ, 1903.04896; it follows from a theorem of 1991: what splits in two ways is a bell, doi
  10.1088/0305-4470/24/2/016, abstract READ; Q2) (Q2).** *Two bodies bound by a pull 1/r share in the pair's lowest
  state, whatever state their middle is in, pure or mixed (Q2).* By hand: say the cloud splits, C(middle)·B(gap) =
  f(x)·g(y). Take logarithms; move x, y and both by a small u. Then B's second step is the same at every gap, for one
  and the same middle. But at gap nought e^(−r/a) has a peak, second step −2u/a; elsewhere it goes as u². ∎ [Lean
  `never_split`: like bodies, whole places, whole logarithms; a toy.] *(Q2) Balls that can't overlap: each may be found
  at a spot, never both; so the same.* *Only a spring can split, its middle a bell of one set width.* Each tenfold
  spread of the middle adds 10 bits (exact limit).
- **P3 (exact).** *Two like bodies, each let go from its own hollow's rest: bits = g(ν) *(Q2)*, ν² = 1 + ¼(q − 1/q)²
  sin²(w₋t):* nought again after each half turn.
## 2. What it needs, and how near anything is
- **Size falls out, as the board said** (exact; READ, 1906.08808, 1901.05827). Touching balls: one turn in 64 minutes for
  gold, 59 for osmium, 280 for water. *Size counts for the spoilers:* hits from outside weigh as 1/size, and one spare
  charge on each outweighs gravity under 1.9 µg (exact, b9). *So: dense, close, large, slow.*
- **Coldness, P4** (exact, b5): *warm, they share if and only if coth·coth of the two ways is under q.* 5e-15 K for the
  slowest gold. **The board's 1e-14 holds for slow swings only:** at one a second 3e-12 K will do, at a thousand 1.5e-9,
  but then for 4e-15 and 7e-27 bits.
- **The one ratio, P5 (exact).** *Let jolts add D₁, D₂ a second to the two pushes' spreads squared (D₁₂ jointly). If
  D₁D₂ ≥ D₁₂² + (ħK)² no unshared quiet start ever comes to share; if less, every one that is as sharp as can be shares
  at once, if only for a moment (Q2).* By hand: turn the one push round; the pair is unshared just if what is left is
  still a state. The tie spoils that by ħK between the pushes; jolts mend it by D. The same line: READ, 1311.4558, eq.
  17; its eq. 22 is the sum of both *(Q2)*. *The swing drops out.* Touching gold: one jolt in 41 minutes at most at the
  slowest swing, in 6.8 hours at ten times it *(Q2)*.
- **What shape can do, P6 (exact, own proof; READ, 2411.12631, Theorem 1).** *K ≤ 2πGρm for two that don't overlap.* In
  waves K = 4πG⟨ρ₁|P|ρ₂⟩ with P between 0 and 1; bodies apart have nothing in common, so P gives them ½ at most. Touching
  balls have 1.05, discs 2.1 (computed), of 6.28. *So loss a second × warmth must be under 3e-17 K/s for gold.*

| the quietest | jolts above that line, powers of ten |
|---|---|
| **free metal cubes in space, 1.9 kg, 2018 (abstract READ, PRL 120, 061101)** | **9.2; 12.5 at their own 0.38 m** |
| hung mirrors, 10 kg in effect, 11 quanta, 77 nK, 2021 (READ, 2102.12665) | 11.1 |
| a bar of 1 mg on a thread, 140 nK as inferred, 2026 (READ, 2611.03159) | 12.6 |
| a hovering grain, 2024 (READ, 2304.02408); 0.43 mg held by magnets, 2023 (READ, 2303.03545) | 13.6; 14.9 |
| 1.3 mg of gold at 0.37 K, 2026 (READ, 2611.08619); a gold ball of 90 mg, 2021 (READ, 2009.09546) | 14.4; 16.7 |
- *Computed from what they print, the best shape lent to all; two balls that touch have 0.8 powers more to go.* *(Q2)
  New in May 2026: a 6.3-mg ball hung on magnets at 5 mK, ringing for 114 hours: 10.0, if it is as cold as its bath
  (READ, 2605.09632).* Lightest pair whose plain pull was measured: 7.6 mg each, October 2026 *(x)*. **I found no report
  of a share by gravity up to December 2026** *(four searches, two hands)* *(Q2)*.
- **In the sky** (estimates, sizes recalled, b15). Two old neutron stars 2.4 hours round: their light gives 1e-3 of the
  jolts allowed, thin gas 1e4 times too many: the nearest natural pair I found. Earth and Moon: falling dust, 1e22 times.
## 3. Is a share that is known by law enough? What is "seen"?
- **It is as much as (E) has for the empty bulk's 36 moves: a theorem on a law taken for granted.** Seen of that law:
  gravity enters a thing's own quantum steps (neutrons). Not seen: a source in two places. *No ruling fills it (441).*
- **The outside sees one body** (exact): an even push moves the middle, never the gap. And between *middle* and *gap*
  nothing is shared; between *body* and *body* it is. *A share is always one of two named things.*
- **Seen can mean three things.** (i) The share itself. (ii) **Quietness:** a pull that can't make shares *must* jolt the
  two by ħK (P5); a pair found quieter tells, with no share looked for (READ, 1311.4558, abstract). (iii) A swing that
  goes over better than plain signals bring it, with next to nothing ever shared *(Q2)* (READ, 2302.03075, IV.2).
- **The critics.** *A plain gravity could do it* (READ there): not for bodies that stay apart *(x, Beijing, November
  2026)*; with joint jolts yes, at 0.41 of the full rate at most, for plates that interleave, and for wide ones that
  slide past each other on two sides of a plane (READ, 2612.39828, App. E; Q2) *(Q2)*. *It says nothing sure of a
  carrier* (READ, 2206.00558, abstract). **A swinging pair can answer the first, by (ii), if each one's jolts are its
  own. It can't answer the second** (0.4).
## 4. What it says for the 36
- **Gravity's part that acts:** the still pull, time × time, by its slope. Dragging adds 1e-54 of it for two still 1-kg
  balls (estimate); waves share about 1e-55 (READ there).
- **One way each: ten moves** (exact, b17); like bodies treated alike use six. **A still pair of like bodies is an
  unshared still state moved by one single move of the ten, (Q2)** place × push with push × place, by ¼ ln q (exact,
  b4); in the ten's bulk of four a boost (READ there, 1607.05785). *So at ten M's sentence holds for a swinging pair: a
  move makes the share; the same ten lead from any quiet state to any other. They lead about among the pair's states,
  not in our bulk.*
- **In a plane, two ways each: 36 = 10 + 10 + 16, the table's own set** (exact, b17); the slope uses two of the 16,
  three as the pair turns. *(Q2) That is what a pair could do; gravity itself reaches 9 to 13 of them. The moves that
  keep the pair's whole turning are the turning and hydrogen's fifteen; ten of these tell no left from right and are the
  ten of `TEN-902.md`; without tie and turning its steps hold 1, 4, 9, 16 states.* Two that go round stay in their plane
  as a track; in the lowest state the gap points every way *(Q2)*. *Three ways each: 78 = 21 + 21 + 36, a count 6 × 6
  and none of the three sets.*
- **On two planes, ours and n's** *(one gravity for both and the gap held: assumed, `DEPTH-823.md`)*. **There a pair can
  do what it can't in one sky: lie one over the other and swing right through,** with no hollow (deduced). *(Q2) Such a
  tie singles out no way: all goes on within the ten, and the theorem of `TEN-902.md` holds for the pair, once for each
  way (exact). Against it: there a plain gravity with joint jolts could do it too, whatever the shape (deduced).*

| two like bodies on planes side by side | one swing | needs | how sure |
|---|---|---|---|
| wider than the gap, any size: w² = 8πGρ/3 | gold 32 minutes; our own density 2.3 hours | 1e-14 K; 2.4e-15 K | exact for even balls, b18 |
| two READMEs' whole weights, planes 1.2; 2.0 r apart | 6.4; 17.8 clocks | weak pull; *(Q2)* a picture: both lie in the one hole that they would make, 1.41 r wide | estimate, b19 |
- *Here more pull means more share, with no edge to fall over.* At the hole it is thrice as steep down the depth.
## 5. For M's work
- **738's "building then bouncing and then diminished" is just what a pair does when let go** (exact, P3), each half
  swing: 3.2; 8.9 clocks at the README's hole (estimate). *740's:* a quantum goes over whole in half a beat (b12).
- **What it can't give is the amount:** some 91 bits a way at the README's hole, 93 at most (estimate; Q2), of 2.5e28
  *(Q2)*.
## 6. For 902, and what I hand on
> *"Two bodies that gravity draws together share when at rest, unless something jolts them more than gravity ties them.
> In a plane all the moves that they could make are the table's 36; what makes the share is one that mixes the two."
(Q2)*
- **Wrong if:** a pair under P5's line, started broad, shares nothing. **Owed:** a source in two places; jolts at n; the
  holder in the sum. *To check:* P2's step at gap nought; the 9.2 (jolts split evenly between the two cubes).

**For M, in plain words** *(Q2, )*. The page's yes stands: if gravity obeys quantum law, two bodies tied by it share
when cold and left alone. Nobody has seen it. My three corrections don't change that. Your guess about the 36 is better
founded than the page knew. All moves that two bodies in a plane could make are the table's 36. Those that keep the
pair's turning are the fifteen that turn hydrogen's places into one another. Without turning, such a pair has hydrogen's
counts: 1, 4, 9, 16. Against it: gravity alone uses only about ten of the 36, and a real pair moves in three directions.
New: let two bodies lie over one another, on our plane and n's. Then the ten moves that can make them share also lead
from any of their states to any other. Those are the pair's states, not places. It opens no way.
