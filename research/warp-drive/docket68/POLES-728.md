# Magnetic poles, and whether two gravities can flip them (item 728, the magnetic half)
*[Item 1033, which light is meant here. Its sums use: a magnetic pole's lines (no light on its way; the pole makes
them, and nobody has seen one); a magnet's lines (charge that moves, and spin; no light on its way); magnetic lines
through the hole, tube or street (no light on its way; what puts and keeps them there isn't known). Elsewhere the word
means small weight or light's strength, 1/137 with us. What counts here is poles and lines; light comes in only by its
handedness. (`LIGHTKINDS-1033.md`)]*

M, 728: "Yes, and look at magnetic polar rotation and if two gravities or gravity from two directions can flip magnetic
poles".

Script: `lemmas/poles.py` (32 checks hold; 4 mutants each fail as they must; 8 seconds). Nothing in the record was
changed. Labels are the record's: exact, computed, estimate, READ, assumed, deduced. Where READ is followed by
"recalled", the paper was not opened for this page. *[Looked up since, in `LITERATURE-728.md`: the twist's quantum law
(1607.08879), that it takes two tilted holes with every mirror broken (2002.01593), and the flip-flop (1410.3830). They
agree.]*

**Words used here.** A *pole count* is the magnetic flux through a closed surface, in whole charges. *Turned over* means
the magnet's axis has swung round in space, north where south was. *Flipped* means the count itself changed sign.

## 0. What goes against the result, first

1. **Section 3's reading at position n rests on which outside region position n is.** I take it as the far region that
   the README comes out into, across the bounce (deduced, section 3). The signs are worked by hand on a picture of the
   bounce, and the script only repeats that bookkeeping (D2). *[Shown since for the mean shape of a still hole, exactly:
   a README that falls in from our side never turns back along the line, so it comes out on the far side
   (`lemmas/push_steps.py` S6).]*
2. **The papers on the twist, the two-body swings and the flip-flop are recalled, not read.** One of them goes against
   the question as the board had put it (section 1, the last row). *[It has been checked, and holds: see above.]*
3. **The worked example is a rigid spinning body with the pulls averaged round each path.** Its second pull is held
   fixed in direction, which real bodies don't do. With the real Moon the two directions blend into one (computed).
4. **Two directions make a full turn-over rarer, not commoner** (computed, section 1). That is the opposite of what
   the question hopes.
5. **The corridor figures use the on-plane, four-dimensional formulae** and assume 676's hold of magnetism on our plane.
6. **The record's holder is fallen-in charges. For those, section 3's answer is "nothing to read at n".** The case with
   a sign to compare is flux that threads the hole from birth (674, section "the way without particles"), and how a
   mouth is born with it is open in the record.

## In short

- **Gravity can't flip a pole count. Not one gravity, not two, not from any directions** (exact). The count is a sum
  that doesn't use the shape of space at all.
- **Gravity can turn a magnet over in space.** That is a rotation: both poles go round together.
- **Two pulls from two directions help in one way and hurt in another** (computed). They make a new unsteady axis, and
  a pole near it swings right over quickly. But fewer starting directions swing right over than with one pull.
- **At position n a threading flux reads opposite to ours, and so does an electric one** (deduced). It is a matter of
  which way is "out". No clock runs backward, and nothing is flipped.
- **Fallen-in charges read as nothing at n** (exact). 676's share at the bounce is less than one whole charge.
- **A turned magnetic sign can't change G, or any amount** (exact).

## 1. Plain physics: what gravity can and can't do to a magnet

**The exact part.**
- Maxwell's law, in any gravity whatever, reads the same with every field's sign turned (exact). The energy, the push
  and the stress of the field are the same for F and −F (computed, exact; A1). So gravity is pulled the same by a
  north as by a south, and it has nothing with which to prefer one.
- **What that forbids.** No gravity, still or moving, single or double, can make a north out of a south. If one history
  is allowed, the same history with every pole swapped is allowed in the same gravity.
- **Stronger still.** The pole count on a closed surface is a sum of the field over that surface. No length, no clock
  and no G enters it (exact). It changes only when a whole charge crosses the surface.
- **What is allowed.** Gravity moves and turns things. It can carry a magnet round until its north points where its
  south did. And it carries a flip through unchanged: a magnet that reverses for its own reasons, as the Earth's does,
  reverses just the same inside any gravity.
- The record has part of this: "Gravity cannot tell electric from magnetic" (WARPTHEOREM.md, line 4846, exact).

**The ways gravity turns a magnet.**

| Way | What it does | Gravities needed | Do two directions help? |
|---|---|---|---|
| Pull on a spinning body's bulge | the axis circles the pull's axis; the tilt is kept (exact) | one | see below |
| Two-body swing (Kozai-Lidov) | a third body tips a pair's path, past 39.23° (computed) | two, tilted | all of it |
| Path flips (the swing's next order) | the pair's path turns right over (READ, recalled) | two, outer not round | yes |
| Black-hole flip-flop | a hole's spin goes from along to against the path (READ, recalled) | two holes | yes |
| Frame dragging | a spinning source drags a nearby axis round its own | one, spinning | as the first row |
| Drag on light's plane | light's plane of swing turns (READ, recalled); no pole is touched | one, spinning | no |
| Electric into magnetic (the duality turn) | see the last paragraph | none; it is a symmetry | no |

Frame dragging checked on the published test's own case: a gyroscope 642 km up turns 6,638 thousandths of an arcsecond
a year from the Earth's mass and 41 from its spin (computed; C1). The test's figures are 6,606 and 39 (READ, recalled).

**The worked example (computed; B1 to B5).** The Earth is a spinning magnet. The Sun and the Moon pull on its bulge
from two directions, 5.1° apart.

| | Result |
|---|---|
| Sun's strength, Moon's strength | 17.4 and 38.0 arcseconds a year |
| the pole's circling | 50.40 arcseconds a year, once in 25,715 years (measured: 50.38) |
| the tilt, with the Moon's path turning in 18.6 years | stays between 23.4390° and 23.4441° |
| its nod | 9.23 arcseconds (measured: 9.2) |

So the real two pulls never turn the Earth's pole over. The Moon's path itself turns, 1,400 times for each circling of
the pole. The two directions blend into one, and one pull keeps the tilt.

**One pull: the rule (exact; B3).** The part of the axis along the pull's own axis never changes. The widest swing is
twice the tilt. A full turn-over needs a tilt of exactly 90°, and there the pull vanishes and the axis doesn't move.
Close to it the swing is nearly full but slow.

**Two pulls held in two fixed directions, 60° apart (computed, B4; exact in form).** Nothing is kept now but the
energy. The motion is the one a thrown tennis racket makes. There are three special axes: two steady, and a middle one
that is unsteady, 43.6° from the Sun's. A pole that starts near the middle axis swings right over, and back, again and
again.

| Start: how far from "right over" it gets | One pull (tilt near 90°) | Two fixed pulls (start near the middle axis) |
|---|---|---|
| within 2° (a turn of 178°) | 670,000 years | 113,000 years |
| within 0.2° | 6.7 million years | 163,000 years |
| within 0.02° | 67 million years | 212,000 years |
| exactly 180° | never | never (it takes for ever) |

The script holds the two-pull time against the exact formula (it returns to its start to within 0.0001° after 226,930
years).

**But two directions make it rarer (computed; B5).** Take every starting direction of the axis alike. The share whose
swing is wider than 170°:

| | Share of all directions |
|---|---|
| one pull | 8.7 % (exact: sin 5°) |
| two pulls 5.1° apart | 6.5 % |
| two pulls 30° apart | 3.0 % |
| two pulls 60° apart | 2.1 % |
| two pulls 90° apart | 1.9 % |

**So, to M's question, exactly.** Gravity from two directions can turn a magnet's pole right over in space, and can do
it faster than one. It needs the two directions to hold still against each other, the pulls to be uneven (gradients,
not plain pulls), and the axis to start near the middle one. It is a rotation. A compass carried along with the magnet
shows no change. The pole count is untouched.

**Electric into magnetic.** Maxwell's law without charges is unchanged when electric and magnetic are mixed by any
angle. That holds in any gravity (computed, exact; A1), still or not. Quantum effects break it only where gravity
twists, where "R R-dual" isn't zero (READ, recalled: Agullo, del Rio and Navarro-Salas 2017). Three things follow.
- A still hole has no twist. A spinning one has, but it is opposite above and below and adds up to nothing (computed,
  exact from the recalled closed form; C3).
- **Two bodies in a plain circle add up to nothing too** (deduced; READ, recalled, del Rio and others 2020). Their path's
  plane is a mirror, and the twist changes sign in a mirror. It takes two bodies whose spins lean out of line. The
  board's first wording, "two bodies circling", was too wide.
- What the twist changes is the handedness of light: how many right-turning photons against left-turning. It makes
  no pole count. Nothing known does.

## 2. The discrete turns (computed; D1)

"+" means unchanged, "−" means the sign turns. The table is fixed by asking that Maxwell's law with magnetic charge,
and the force law, keep their form. The script's first mutant (magnetic charge even under time) fails.

| | Time turned round | Mirror (space turned inside out) | Both |
|---|---|---|---|
| electric charge | + | + | + |
| magnetic charge | − | − | + |
| electric field | + | − | − |
| magnetic field | − | + | − |
| a magnet (its north-to-south arrow) | − | + | − |
| an electric pair (plus-to-minus arrow) | + | − | − |

- **A magnet in a flat mirror** (one direction turned): lying along the glass, its image has north and south swapped.
  Standing square to the glass, its image points the same way in space, so toward the glass where the magnet points
  away. That second case is the whole of section 3.
- **Both together leave both kinds of charge alone** and turn both kinds of arrow.
- **The leaks** (READ: `LIGHTLAW-665.md` section 2, `SHARED-671.md` section 1; computed, E2). Each leak is a plain amount
  of the separate field: b + A cos(θ + 2πk/6). It has no arrow and no handedness, so it is **even** under time and even
  in a mirror. The light field θ is an angle that turns in time. Turning time round runs its turning backward and moves
  no resting value.
- **694's turned sign is something else** (exact; E2). To turn every leak about its mean is a half turn of θ. With six
  copies that is the same six leaks with copy k renamed k + 3. It is 671's own breath: in on one copy, out on another.
  With five copies it would not be a renaming. Neither time turned round nor a mirror makes a half turn of θ.

## 3. In the corridor

**Two cases, which must not be mixed.**

**(a) Charges that fell in: the record's holder, 15,500 for a body.**
- A sphere round our mouth reads 15,500, whatever happens inside (exact; the record's 694, section 4).
- **A sphere round position n's face reads nothing** (exact). Its count was zero before, and it changes only if a whole
  charge crosses that sphere. None may (386, 680).
- **676's share fits this, by 709** (deduced). 676 allows 1 part in 10⁶ to 3 in 10⁵ of our mouth's magnetism through
  the bounce. Of 15,500 charges that is 0.016 to 0.47 of one charge (computed; E1). Magnetism moves only in whole
  charges (709). So the count that reaches position n is none. What 676 bounds is field strength at the bounce.
- **If one charge did cross,** position n would have a loose north, and its face would read one south: the charge's
  own line, still coming out on our side. Position n's total stays zero (exact). That is M's 679 to the letter.
*[Items 764 and 767, 2026-12-27: M rules that the README's own charge may come out at position n (764), and that the
opposite reading of one line is a turned sign, as in 694 (767). The heavy magnetic charges still can't cross.]*

**(b) Flux that threads the hole from birth** (674; Misner and Wheeler's "charge without charge").
- **What is kept** (exact; A2). The same whole number of lines passes every sphere, at every depth and at every time.
  This holds in any still hole and for any inside history at all, QB's mean shape and the bounce included. The bounce
  can squeeze the lines: the field is 5.3 × 10⁸ times stronger at the least sphere than at our mouth (computed; E1).
  It can't cut one, add one or reverse one.
- **What a person at position n reads** (deduced; D2). Opposite to ours. Lines that come out of our mouth go in at
  position n's face. The same holds for the still two-sided hole and for QB's mean shape.
- **Why.** The README goes inward along the corridor and keeps going the same way. So it comes out into the region
  where "away from the hole" points the opposite way along the corridor. The lines haven't turned. "Out" has.
- **An electric flux reads opposite too** (deduced; D2). So it has nothing to do with magnetism being odd in time.
- **Whose time runs forward?** Everyone's. The bounce's mirror is a sameness of the shape. It isn't done to any clock.
  The person at n has a forward clock, and the lines are the same lines. If one did compare by the mirror itself, the
  mirrored reader would have a backward clock and would read our own signs. Putting the clock forward again turns
  both the electric and the magnetic reading. Geometry's "time turned round" is the textbook one together with a swap
  of every charge's sign, which is why magnetism isn't singled out.
- **Is it a real difference?** As a sum, yes, and exactly: our count plus position n's is zero (Gauss). As a name, no.
  Which pole is called north at n is a convention, fixed only by carrying a handedness through the corridor.

**M's 679 and 710** hold exactly in both cases. In any one universe, the mouth's count and the loose counts add up to
what they were. Across the corridor: our count + position n's count = the charges inside. Read one side, know the
inside, and the other side is told. In case (a) the "other pole" of our 15,500 is not at position n. It is on our own
side, the souths left loose when the pairs were parted (679), and on the far side of our plane (694).

**Figures** (computed; estimate, on-plane formulae; E1). 15,500 charges are 6.41 × 10⁻¹¹ weber. At our mouth the field
is 7 × 10²² tesla at the least ℓ and 1.2 × 10²⁰ at the largest. Its energy outside the hole is 15 and 0.6 joules, against
1.5 × 10¹⁹ and 6 × 10¹⁷ for the hole.

## 4. Two gravities in the corridor

- **Ours and position n's, meeting at the bounce.** The pole count needs no G and no shape (section 1). Two different
  gravities on the two sides of the bounce leave it as it was (exact). The same goes for an electric count.
- **Gravity through our plane from both sides (671).** A line through our plane is a north from one side and a south
  from the other (694). That is section 3's "which way is out" again, for our plane in place of the corridor. The
  tide through the plane pulls both ends alike and turns neither.
- **Can either turn a leak's sign?** No term for it. A leak is even under time and in a mirror (section 2). The breath
  moves each leak up and down smoothly about its mean, and the half turn that swaps the signs is a state of the light
  field, not something a gravity does.
- **Is there any term in the record's laws that ties a difference, a gradient or a twist of gravity to a sign?** I
  found none (searched the pages and `lemmas/` for the twist term, a five-dimensional A-F-F or A-R-R term, and a
  term with R R-dual). Light's law in the record is plain Maxwell with a strength that depends on depth (675), and
  that reads the same with the sign turned. The leaks' law has odd powers of a leak (665), so one leak's sign alone is
  not a symmetry, but gravity enters it without a sign. If such a term were added, it would be new physics, and it
  would change light's handedness or an electric count. It could still not change a pole count.

## 5. What it says for our plane and position n

- **The bounce does not turn the magnetic sign.** For fallen-in charges there is nothing at position n to have a sign.
  For threading flux the reading is opposite because "out" is opposite, and the electric reading goes with it.
- **Does that count as 694's "turned sign"?** It is the same mechanism as 694's "one line for two cells". But 694's
  ruling was given for a field that stands differently in the two cells (each leak off its mean the other way). Here no
  field stands differently. Whether an opposite reading of one unchanged line makes another cell is M's to rule.
- **If it did count, what would differ in amounts (687)?** Nothing. Energy, pressure and every amount go as the field
  squared, and are the same for either sign (exact; A1).
- **And its gravity?** The same. **A turned sign can't change G.** G is the number that says how hard any energy bends
  space. A field's sign doesn't enter the energy, so it can't enter G (exact, for any law that reads the same with the
  sign turned). In the record G follows from ℓ, and ℓ from our plane's push (659). The magnetic sign enters neither.
- **So the magnetic sign gives no way for our plane to become position n's.** The gap of 727 stays where it was.

## Settled

- No gravity, single or double, from any directions, changes a pole count (exact).
- Two fixed pulls can turn a magnet right over in space, faster than one pull and for fewer starting directions
  (computed). The real Sun and Moon don't.
- The signs of charges, magnets and leaks under time turned round and a mirror (computed).
- Fallen-in charges give position n a count of zero; 676's share is under one whole charge (exact; computed).
- Threading flux is the same whole number at every depth and time, through any bounce (exact).
- A turned magnetic sign changes no amount and no G (exact).

## Not settled

- That position n is the far region in section 3's picture, for a real hole. It is exact for the mean shape of a still
  one (`push_steps.py` S6). If position n's face opened on the near side, it would read our own sign.
- Whether an opposite reading of an unchanged line is "a turned sign" in 694's sense (M's to rule).
- The recalled papers: the twist's quantum law, the mirror argument for a plain circling pair, the flip-flop.
- Whether a mouth can be born with threading flux (open since 674; untouched here).
- The eight-dimensional form. A charge there is a sheet through all four outside directions (727). I used the
  five-dimensional picture, in which the count is the same sum.

## What it would change in the register (proposed only)

- Nothing has to change. One sentence could be added to FACE2s: "Of a body's magnetic charges, position n's face reads
  none (709, 728)." It answers `ROWS-676.md`, where "a little magnetism may get through the bounce".
- If M wants it recorded: "No gravity changes a magnetic count; a threading flux reads opposite at position n, as an
  electric one does." The first half is exact. The second waits on the first point under "Not settled".

## What broke

- **The board's first idea on the twist.** Two bodies in a plain circle give no net twist, by mirror symmetry (recalled).
- **The hope in "from two directions".** It lowers the share of directions that turn right over, from 8.7 % to 2 %.
- **The board's first lead, as two things.** "Time turned round flips the poles" and "in at one mouth, out at the other"
  are one effect, and time's part in it cancels: the electric reading turns as well.
- **My first draft** said that one pull at a tilt of exactly 90° turns the pole right over. The pull is zero there.
