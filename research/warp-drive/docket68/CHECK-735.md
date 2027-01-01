# The numbers of item 735, worked a second time
*[Item 1033, which light is meant here. Its sums use: light stirred up inside the hole (room that changes fast shakes
it out of light's unrest; never seen for room); the light in the hole's glow (made at the hole's edge by known law;
never seen for a hole). The stirring holds for any wave whose energy can't be negative, with rest mass or without.
(`LIGHTKINDS-1033.md`)]*

What is checked: `lemmas/throat_width.py`, `handover_735.py`, and the pages that lean on them. My script is
`check_735.py` (10 checks, 5 mutants caught, about 35 s). It takes nothing from the record's code. My numbers were done
before I opened the two scripts. Units: the mouth's radius is 1, a clock is r_h/c. Labels: exact, computed, estimate,
READ, assumed, deduced. **agrees / differs / wrong** is my verdict on each claim.

## 0. What goes against the pages, first
1. **"What a one-to-one law can carry over, it can carry back as much" is wrong as it stands** in `HANDOVER-735.md`,
   section 1. It holds for two quantum rooms that both start evenly mixed. As a capacity it fails. A law on two equal
   rooms can carry 2 bits over and at most 1 back (B1). Enough survives: what can carry over can carry something back.
2. **The 3.0 hours hang on one switch (C).** That hole is born at 147 MeV, just under the 150 MeV where the record lets
   quarks run free. Put the switch at 157 MeV and it is 3.9 hours. At 200 MeV it is 6.4, and at 100 MeV it is 2.7. Say
   "about 3 to 4 hours, 2.7 to 6.4 by where quarks run free".
3. **"A quarter" isn't the figure for the middle (B4).** Half way through it is a half. A quarter is the average over
   the whole exchange. The page says "on average" now, so it is right. The script's header says "in the middle".
4. **"Full pairs" is too strong for any stirring (D).** The amount is right. As pairs one can surely get back, only
   n(1 - (g - 1)s) is safe, and that runs out in half the time.
5. **At a = 0.99 stirring isn't what empties the hole first (A3).** The far mouth's own glow, in light alone, takes E in
   4 × 10³⁶ clocks. Stirring takes 3 × 10³⁷. The table's column is right for stirring only.
6. **f never negative proves nothing by itself (A4).** Three more things are needed.

## A. Throats (computed; free light, a shape that holds still, an empty start)
**A1. B at w = 1.13. agrees,** to 0.02 to 1 percent. Mine is a power series, checked by a second way to 10⁻⁸. The
script cuts the way into slabs, and that is the whole difference.

| a | l = 1 | l = 2 | l = 3 | theirs |
|---|---|---|---|---|
| 0.26 | 9.988 | 1.913 | 0.5124 | 9.986, 1.911, 0.5118 |
| 0.5 | 0.8964 | 0.04541 | 0.01026 | 0.8963, 0.04538, 0.01025 |
| 0.9 | 1.063 × 10⁻⁴ | 2.44 × 10⁻⁸ | 3.64 × 10⁻⁷ | 1.063 × 10⁻⁴, 2.42 × 10⁻⁸, 3.64 × 10⁻⁷ |

**A2. agrees.** At leading order the inside is l(l+1)κ²/cosh²(κx), which throws nothing back for whole l. B/κ⁴ at w = κ
settles at 0.1316, 0.0242 and 0.0107 for l = 1, 2, 3. The script prints 0.129, 0.0233 and 0.0101: slabs again, 2 to 6
percent. With l(l+1) + ½ in place of l(l+1) it fails, as it should.

**A3. agrees with the hill outside; the count without it has no value.** E = 4.14 × 10²⁷.

| a | claimed | mine, stirred and gone | by the surface's own glow, light only |
|---|---|---|---|
| 0.5 | 8 × 10²⁶ | 7.9 × 10²⁶ | 2.5 × 10³⁰ |
| 0.75 | 9 × 10²⁸ | 8.7 × 10²⁸ | 1.2 × 10³¹ |
| 0.9 | 10³¹ | 1.1 × 10³¹ | 2.4 × 10³² |
| 0.99 | 3 × 10³⁷ (page) | 3.1 × 10³⁷ | **4 × 10³⁶** |

*[Item 743 (`GLOW-743.md`, 2): the last column takes a white mouth to glow as a hole does. It has no glow of its own.
The column is up to 2.3 times too large, and close to right near the full width.]*

- *Which is right for energy that leaves:* the one with the hill, Γ.
- *The other helper's 2 × 10²⁶ and 7 × 10²⁸* (`LITERATURE-735.md`, 5). Without the hill each l adds about c/l, with c
  = 0.44 at a = 0.5 and 0.0024 at 0.9. So the sum has no end. Theirs is cut at l = 10⁹. At 0.9 that cut sets the figure.
- *What becomes of the rest (deduced):* it is made all the same. It comes out of the far surface, is thrown back by the
  hill, and falls in again there. It costs the hole nothing. But it stays near the far face and presses on it. So it
  bears on how long the face lasts, not on how long E lasts.
- Not counted: particles other than light. They would shorten the times. The last column assumes a glow like a hole's.

**A4. f never negative at a = 1: agrees that it isn't; wrong if it is offered as the whole proof.** The proof needs:
1. *A shape that has stood still for all time.* Then each wave keeps its w. If a plain wave's pitch doubles at once,
   0.125 quanta are made, with nothing below nought anywhere (exact). Opening, feeding and closing all change the shape.
2. *A wave whose energy can't be negative.* Light, and any neutral wave, will do, with rest mass or without. A charged
   wave under an electric pull won't. In my example 1.7 are made for one in, with f above nought (exact).
3. *An empty start,* as told by t, also for what comes out of the surface itself.

With all three it is a proof, and a general one: the total energy is kept and can't be below nought, so empty stays
empty. "No wave changes the sign of its energy" (W1) is then right. The page's "nothing is stirred up at all (exact)"
should carry the words "once it has stood still, for light and neutral waves".

## B. The hand-over
**B1. wrong as a capacity; agrees for evenly mixed rooms.**
- *The proof that holds (exact).* Keep a record of each room's start outside. The four parts are in one pure state. So
  the entropy of (theirs in, theirs out) equals that of (ours in, ours out), and those are the two amounts. My random
  maps: equal to 10⁻¹⁵. If one is nought, so is the other, and the law is two separate turns. This is what C2 works.
- *Plain bits.* Of the 24 one-to-one maps of a bit and a bit, 8 are uneven. A copy: 1 over, 0 back.
- *Quantum bits.* Two rooms of 2 quantum bits. Ours picks which of four turns acts on their first bit. If theirs starts
  as a full pair within its own room, the four ends are perfectly apart: 2 bits over. Back, only their first bit touches
  us, so never more than 1 bit, and 1 is reached.
- *So 276 stands as the page has it:* no law is strictly one-way. A blank start there is what keeps us from hearing.

**B2. agrees (exact), for two alike.** The whole swap commutes with the energy, so it is the same at every point, for any
pulls inside each and any states. Mine: off by 4 × 10⁻¹⁶. One after another: off by 0.63 and 0.79, then back at the end.

**B3. agrees (exact, 200 random models).** The energy put in is 2 (⟨V⟩ apart - ⟨V⟩), V the coupling, "apart" the hole and
the light with their link cut. Written out, V = Σ A·B gives -2 Σ (⟨AB⟩ - ⟨A⟩⟨B⟩). Nothing else enters, since each
hole and each light alone looks as before. In the script's model ⟨V⟩ apart is nought, so it is just -⟨V⟩, summed over
both sides. Never negative from the ground state, because no state lies lower. **Not so from any state:** from the top
state I get -37. A README's hole isn't in its ground state. So "never negative" is safe for blank holes only, or for two
at one heat (deduced).

**B4. differs in the words.** A quantum leaves at angle t of the swap (0 to 90 degrees) and stirs the hole it leaves. The
part left behind is sin²(2t)/2: nought at both ends, **a half in the middle**, a quarter on average. My models give 0.50
half way and 0.25 a quarter of the way. "Left behind" is the README's pairing that stays here. A quantum that hardly
touches the hole's state costs less.

## C. A hole's life
| | claimed | mine |
|---|---|---|
| share that passes the hill, spin 0, ½, 1 | 1.003, 0.999, 0.687 (record) | 1.004, 1.000, 0.688 |
| smallest l: r_h, life | 1.52 × 10⁹ l₅, 9.6 × 10²⁷ clocks, 4.5 min | same, 9.67 × 10²⁷, 4.6 min |
| largest l: life | 1.5 × 10²⁸ clocks, 3.0 h | 1.56 × 10²⁸, 3.1 h |
| glow over the life | 1.65 N, 1.63 N | 1.65, 1.63 |
| README out; energy left | 85 and 88 percent; 0.39 | 84.8 and 88.0 percent; 0.39, 0.38 |

- **agrees.** I left out the bulk's own waves, and that is the 1 to 2 percent.
- **3.0 h or 7.8 h? 3.0 h, by the record's own rule.** The older script (`handover.py`, `life`) says "kinds fixed": it
  keeps the list of particles at birth, 147 MeV, with no free quarks. But the hole heats up as it shrinks. It passes 150
  MeV with 4 percent of E gone, and then it glows three times as strongly. With the list frozen I get 8.1 h, and 7.8 with
  the bulk's waves. At the smallest l both agree, since quarks are free from the start. The range is in section 0, 2.
- **The 85 and 88 percent: agrees, with the count put rightly.** For a hole filled to the brim by the README, it is all
  out when *glow so far, less the room left, is N*. My exact states bear it out: with 3 bits of glow for 2 of room, 0.75
  is out at 0.4 left, 0.99 at 0.2. The plain reading, "the glow still to come is less than the room left", never happens,
  because the glow always has 1.65 times more to give than the room. With the switch at 157 MeV the 88 becomes 90.

## D. The bond
**agrees for the amount (exact states, 60 bits, largest gap 0.5 of a pair).** Half the mutual information between hole
and partners is ½ [n + (n + sn) - gsn] = n(1 - (g - 1)s/2). It needs only that the hole stays full and the glow stays as
mixed as it can be. It ends at s = 2/(g - 1).
- *As full pairs, with one simple kind of stirring* (Clifford turns), I counted them: 29, 20 and 23, where the claim is
  30, 20 and 24. So right but for one or so.
- *For any stirring* only n(1 - (g - 1)s) is sure. Half way that is 30 of the claimed 45 (g = 2). It ends at
  s = 1/(g - 1). So "the full pairs last two thirds of a write to two writes" is, for sure pairs, a third to one write.

## Not checked
The other family (TF), the bulk's wave (W5), throats under 0.26 at high w, W7 to W10, and C1, C5, C6, C9, C11.
