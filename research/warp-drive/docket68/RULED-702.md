# Which rows stand on a ruling that isn't proved (item 702, brief 2)

*[Item 1033, which light is meant here. Its sums use: magnetic lines through the hole, tube or street (no light on its
way; what puts and keeps them there isn't known); the bulk's magnetic filling, loose magnetic charge that keeps light
on our plane (a premise; no light on its way; nothing known makes it). Elsewhere the word means a ray or a cone at
light's pace. (`LIGHTKINDS-1033.md`)]*

*[Item 908: the bulk is all motion at once and never at rest. Where this page says still, static or at rest of the
bulk, it means one arrangement held fixed for the sum. Where it says that the whole is still, at rest or never
changes, it means all motion at once, with no before and after. Where it says rest state, or quiet of the bulk, it
means the lowest state: the least motion, and never none.]*

M, 670: "we will have to revisit all of my rulings that set our model and weren't proven by the math". By your 441 a
ruling isn't a proof. This is the first step of 670's list, row by row.

**A draft for M. Nothing in the register has been changed.** The table is `rulings_audit.json`. Its check is
`rulings_audit.py` (12 checks, 6 mutants, one second). `rulings_table.py` holds the verdicts and wrote the table.

*[Item 705, the same day. M answered both questions of section 9: "Yes" to the first, and to the second, of like sides,
"still to derive". So the labels below are in the register. The field's row is MB, with its complete proof in
`lemmas/FIELD-PROOF.md`. O3, WRITE and GMID read "proved on like sides". The proofs of B7, I1 and B8 are in
`lemmas/RULED-PROOF.md`. The counts are now 51 proved, 16 on QB, 9 on MB, 3 on like sides, 11 computed · theorized and 6
definitions, 96 rows. One thing the field's proof found: it gives a hole a place of rest, and not that it stays there
through the write and its life. MB names that as a second theorized step, since the nine rows need it.]*

## 1. In short

- **14 of the 95 rows make a claim that fails when a ruling the math hasn't derived is taken away.** Twelve of them
  read plainly "proved" today. The other two, I3s and I3, are "computed · theorized" already.
- **They hang on three rulings.** Eleven on 676, the magnetic field that fills the bulk. Two on 686 and 689, the
  sharing with position n: B7 and I1. One on 328, the one light cone: B8.
- **Three more lose their present argument, and nobody knows whether they would fail:** O3, WRITE and GMID, without
  like sides (684, 694).
- **78 rows stand.** Ten of them are about a hole sitting at the middle, and they hold whether or not anything keeps
  it there. I didn't sweep those in.
- **I1's proof computes the throat's area and nothing else.** The area says how much *can* be shared. That so much
  *is* shared is your 137, with 686 and 689. Without it the row says no more than H1 does.
- **Under your two rules** nine rows would read "proved on the magnetic field", and B7, I1 and B8 would read
  "computed · theorized". 54 rows stay plainly proved, where 66 are now.
- **The theorem still follows with none open.** It gets three more named steps.

## 2. What the record already had

- **An audit of this kind was made at 441 and 442** (`pass_audit.py`, `prior_art.py`, `phase2.py`). It lists each
  row's premises among your rulings and what became of each. By it every row passes.
- **It stops at October's rulings.** But for 686, added at 701, nothing from 606 on is in it. `ROWS-684.md` and its
  notes say which rows got a new argument since. `JOIN-701.md` found B7's second half and pointed at I1.
- **I overrule it in three places** (check K5). 137 is marked computed, and what is computed is the area. 328 is
  marked computed, and `gb_cone.py`'s own note says that this proves the one cone in flat space and not on a "curved
  background", which "is M's M-ONE-LIGHT-CONE (328)". 686 is marked computed with its premise named, as 701 found.

## 3. How each row was tested

What does its argument need? Which of that is a ruling? How does each stand? And without it, what happens instead?

| Verdict | Meaning | Rows |
|---|---|---|
| stands | the claim as worded is true without it | 78 |
| **fails** | the claim as worded is false without it, and I can say what happens instead | 11 |
| **fails at its end** | true until the hole has shrunk to the holding size, false for the last part | 3 |
| argument goes | the row's present argument needs it; whether the claim would fail isn't known | 3 |

**"Leans on" is not "hangs on".** A row leans when it is true as worded given the rows it rests on, and one of those
hangs. At 542 "proved on QB" went to the 16 rows that rest on QB itself, and the check finds exactly those. Thirteen
proved rows rest on those 16 and kept their plain "proved". I used the same rule.

## 4. Row I1, "the passage is N bits of entanglement"

- **What its proof shows (read at source).** `axioms.py` takes one number from `i2_capacity.py` I2a: the throat's area
  over 4 ln2 Planck areas. That is N, exactly, and it is the identity row H1 states. The control makes the throat 1
  percent wider and gets 2.01 percent more. Neither file has a state in it, or a second party.
- **Where "entanglement" comes from.** From your 137 (1) alone: "1 - yes". The two papers beside it are about a hole
  with two outsides in a matched thermal state, and the file calls them "no longer load-bearing".
- **Does it need the sharing with position n to be real? Yes.** The area is a ceiling. Three holes that each hold 4
  bits (check K10, exact): one made from a README shared with nothing shares 0 bits with position n. One made from
  shared carriers shares all 4. The first, after half of it has shone away, shares about 1 bit with its own glow, and
  2 at the most. The area is the same in all three.
- **Ours is the first kind,** made at the opening by the README's energy (ARRIVALs), unless what falls in was shared
  beforehand. That is your 689. The record counted it: with nothing shared, "nothing arrives" (`bits_shared` S1).
- **So I1 is two statements.** The throat can hold N shared bits: computed. It does hold them: your ruling. On your
  scale that is "computed · theorized", with the step 701 named for B7.
- **Its complete proof (538) has four steps.** (1) The area is N bits (I2a, C2). (2) A surface of that area shares N
  bits at the most. (3) If what falls in is shared one for one, all N are over there at the bounce (`bits_shared`
  S2, S4). (4) Nothing done here lowers what our side as a whole shares (`MIMIC-687.md`). The named step is (3)'s "if".
- **Who needs I1.** Row I2's third check quotes its shared bits, and stands without them: N bits then need N uses of
  the channel, and the throat holds N. No row rests on I1 in the register's own list.

## 5. The rows, by the ruling they hang on

### 676, the bulk is filled with the magnetic field (not derived)

| | Rows |
|---|---|
| fail without it | O3s, O3gs, WRITEs, ARRIVALs, CLOSEs, E1us, E1xs, and I3s |
| fail at the hole's end | CLOSE, E1u, and I3 |
| lean on those | B3s, B4ds, B3, B4d (all on QB already), E2us, E2xs |
| stand: the hole at the middle | G1, G3, H2tu, O2, Z1ts, Z2rs, B2ts, E4rs, M1s, G0s |

- **What happens instead (the record's estimate, 684 and 697).** A hole under the holding size is balanced at the
  middle of our plane and not held. A body's is off after about 10¹¹ of its clocks, and its write takes 3 × 10²⁸.
  Once off, it sits in the bulk, and its heat goes there and not into our universe, against your 336.
- **The holding size** is 4.5 × 10³¹ bits at the largest ℓ, and about a body's at 46 nm. Every hole shrinks through
  it as it ends, so three large-end rows fail at their end only. What is lost there is 9 × 10¹⁹ J, about 1 part in
  10¹⁹ of the smallest large hole's energy (check K9).
- **It is conditional.** Brief 3 decides whether a body needs 25,000 charges, 2.5 million or none. If none, this
  group goes away again.
- **What would derive it.** A published argument for flat space says that what keeps light on a plane has to be
  magnetic (0710.5051, READ at 675). The record hasn't carried it to a bent bulk with a plane made by the heavy
  field, and whether anyone has is a search still to make. Failing that it stays a ruling, and wants a row.
- **Such a row can't yet be "computed · theorized" by 538.** The hold's figures are estimates (`alike_sides.py`).

### 686 and 689, the sharing with position n (derived in part)

- **Fail without it:** B7 in its second half, and I1. **Lean on those:** H2txs, H2tx, E1xs, E1x, E2xs, E2x, M1P2xs
  and M1P2x.
- **Derived:** how much two cells *can* share; that sharing needs no horizon; that a quiet bulk shares across one; one
  bit for each bit of the README. **Not derived:** that our bulk is in such a state (not every state shares,
  `b7_join` J4); how much is shared; that what falls in is shared; that nature uses the sharing as the join.
- **The eight that lean** say "between universes". Each is computed on the one-way object, whose far side is position
  2 by construction. That this far side is a universe which was there before, and the one you choose (693), is what
  B7 and I1 carry.
- **What would derive it.** The sharing theorem for a bulk with a plane in it; a reason why our bulk is quiet, perhaps
  from 685's still whole; and the amount, by `OPEN-702.md`'s lead. Which partner holds which share is closed here.

### 328, one light cone for every front (derived in part)

- **B8 alone.** With a Gauss-Bonnet term gravity's fronts leave the light cone near a hole (computed, `gb_cone`). So
  one cone for all makes the term zero. That one cone holds on a bent background in the bulk is your 328.
- **Without it** B8 falls back on B6', which is written in Einstein's law. It is then true by your definition and no
  longer a result. The other rows take the law from the definition, so only B8 hangs here.
- **What would derive it.** A causality argument from outside. From memory, not read here: such a term lets gravity's
  waves arrive early unless an endless tower of new particles comes with it (Camanho and others, 2014). It has to be
  read at source first.

### 684 and 694, like sides (derived in part)

- **O3, WRITE and GMID** stand on 698's computation, which needs the same bulk on both sides. With unlike sides they
  had no argument at 671. Nobody found them false. For the small rows like sides only set the count of charges.
- **What would derive it.** If the heavy field of 660 is odd across our plane and its law is even, the two sides are
  mirror images by the solution's own symmetry. Like sides then hang on 660 alone, which says what our plane is.

### The rest

- **273, the bounce:** 16 rows, labelled at 542. **201, your definition B6':** every row but I2, R3 and Z3a is set in
  it. It stands as realizable (441 (2)), and no label follows from it.
- **What the device is to do** (some forty rulings): each is realized or bounded in `phase2.py`. **Older statements
  about nature:** the rows were re-derived without them at 442 to 478. I redid neither.

## 6. The labels, and the counts

**Your two rules.** "Proved on QB" (542 (3)): a proved row that rests on a computed · theorized row says so.
"Computed · theorized" (534, 538): the computations are complete and proved, and the unproved step is named.

| Row | Now | Would read |
|---|---|---|
| O3s, O3gs, WRITEs, ARRIVALs, CLOSEs, E1us, E1xs, CLOSE, E1u | proved | proved on the magnetic field |
| I3s, I3 | computed · theorized | the same, with 676 as a second named step |
| B7, I1 | proved | computed · theorized; named: the sharing (686, 689) |
| B8 | proved | computed · theorized; named: one light cone on a bent background (328) |

| Status | Now | With a row for the field | Without one |
|---|---|---|---|
| proved | 66 | 54 | 54 |
| proved on QB | 16 | 16 | 16 |
| proved on the magnetic field | | 9 | |
| computed · theorized | 7 | 11 | 19 |
| definition | 6 | 6 | 6 |
| rows | 95 | 96 | 95 |

- **"With a row"** is how you had the bounce done. **"Without one"** takes nine proofs, one for each row.
- **The theorem still follows** (check K8: the register's own test, on the relabelled rows). Both labels close a row,
  so none is open. The statement would name three more steps: the field, the sharing and the one cone.
- **Two side findings on the rule itself.** O3s rests on SETTLEs, which is computed · theorized, and reads plainly
  "proved". And the 13 proved rows that rest on the QB rows were never labelled. I only report both.

## 7. Against `OPEN-702.md` and the row drafts

- **G0s comes off the list.** It says that the static hole is unique, which is true with nothing holding it. But its
  draft adds "held at the middle by its charge", and those words would *put* 676 into a row that doesn't need it.
- **O3gs is the other way round.** As worded it covers every disturbance, and the one that takes the hole off our
  plane grows. The draft's "is not part of this row" cures it. Then eight rows are on the field, and 55 stay proved.
- **E1us and E1xs go on it.** Our energy doesn't return from a hole that has left our plane. **B3s, B4ds and B4d lean.**
- **B5c, M1P2xs and FARs** still name 275, which you took back at 684. Their present arguments don't use it.
  *[2027-01-02, 1100: M didn't take 275 back; it is conjecture about the entanglement of two positions]*

## 8. How far to trust this

- **Read:** the register with its bases, and what the brief names. Older premises are `pass_audit`'s list, as it is.
- **Run here, all passing:** `i2_capacity`, `axioms`, `alike_sides`, `charges_in`, `mouth_charge`, `b7_join`,
  `bits_shared`, `mimic_join`. **Computed here:** K8, K9 and K10 only. Every verdict in the table is deduced.
- **Least sure, in order:**
  1. **The eight rows that lean on the sharing.** If "position 2" in them has to mean the universe you chose, which
     was there before, they hang on 686 and 689. Then 21 rows fail without a ruling, and not 14.
  2. **That a hole leaves our plane at all** is the record's estimate, good to a factor of a few, with one sign open
     (brief 3). All eleven rows on 676 rest on it, and on the other side being a real second region (694).
  3. **B8.** The old audit passed 328. I follow `gb_cone`'s own note against it.
  4. **"Fails at its end"** is 1 part in 10¹⁹. Whether that asks for a label or only for the draft's word is yours.

## 9. Two questions for M

1. **Does the magnetic field of 676 get a row of its own, computed · theorized, with the nine rows marked as proved
   on it, and do B7, I1 and B8 become computed · theorized with their steps named?** If yes, 54 rows stay plainly
   proved and the theorem names three more steps. If no, twelve rows go on reading "proved" that hold only on a
   ruling, against your 441.
2. **Do like sides (684, 694) belong to your definition of our universe, beside B6', and so stand as realizable? Or
   are they a ruling still to derive?** If the second, O3, WRITE and GMID would read "proved on like sides" as well.

## 10. All 95 rows

**The letters** say how each ruling stands: **d** derived, computed by the record's own instrument; **o** established
by outside work; **b** derived inside a stated bound; **p** derived in part; **n** not derived; **r** the row was
re-derived without it; **t** taken back by you since; **q** 273, carried by row QB; **f** a definition, standing as
realizable; **–** a direction with no content. "None" means none beyond B6'. "c·t" is computed · theorized.

| Row | Now | Its argument needs | Rulings and readings in it | Without what isn't derived | Label |
|---|---|---|---|---|---|
| G1 | proved | the energy from the hole's size at each end and the first law between; one static hole for each N | 101 o, 131 d, 132 d, 133 o | stands; a row about the hole at the middle | as now |
| G2 | proved | E(N) as a formula, machine-checked, under the reading G5 = G ℓ | none | stands | as now |
| G3 | proved | the horizon's count of bits turned into a radius at each end | none | stands; a row about the hole at the middle | as now |
| H1 | proved | the area law: a horizon holds its area over 4 ln2 cells in bits (published; computed at both ends) | none | stands | as now |
| H3 | proved | an identity between two ways of writing the same constants | none | stands | as now |
| H2 | on QB | 270's one null surface on the one-way object; equal mass of the two faces from the bounce | 270 d | stands | as now |
| H2tu | proved | the hole cut by our plane through its middle | none | stands; a row about the hole at the middle | as now |
| H2txs | proved | position 2's bit area from its own constants (240), on the one-way object | 240 d | stands; leans on rows that hang on 686/689 | as now |
| H2tx | proved | as H2txs, with the large hole's far side (M1P2x) | 240 d, 390 d, 427 b | stands; leans on rows that hang on 686/689 | as now |
| O1a | on QB | the one-way object as built; the bounce's reflection; position 2's face | 270 d, 273 q, 276 d, 277 d, 282 d, 671 p | stands | as now |
| O1bs | on QB | the static hole regular outside; bounded curvature through the bounce | 259 –, 282 d | stands | as now |
| O1cs | on QB | every causal path through the open interiors is complete; the bounce | 282 d | stands | as now |
| O1b | on QB | curvature finite along every part before the bounce; the bounce | 273 q, 422 d, 426 d | stands | as now |
| O1c | on QB | paths complete on the four-dimensional stretch; the bounce; position 2's side by symmetry in time | 273 q, 414 –, 422 d, 426 d | stands | as now |
| O2 | proved | the surface gravity of the hole at each end | none | stands; a row about the hole at the middle | as now |
| O3s | proved | the face stands from the opening through the hole's life: decay of every disturbance (published), the settling (SETTLEs), and something that keeps a small hole on our plane | 158 o, 334 d, 336 o, 676 n, 684 p | **fails** (676): for a README under the holding size (4.5 × 10³¹ bits at the largest ℓ; a body's below about 46 nm) the hole is off our plane after about 10¹¹ of its clocks, 2 × 10⁻¹³ s for a body, against a write of 3 × 10²⁸ clocks; it then sits in the bulk and its heat goes there and not into our universe | proved on the magnetic field and on SETTLEs |
| O3 | proved | the face stands through the large hole's write: published stability for motion alike on both sides, and 698's computation for motion opposite on the two sides | 158 o, 160 d, 334 d, 336 o, 684 p | argument goes (684, 694): with unlike sides 698's argument goes (its section 6); at 671 the row needed an argument and had none | as now |
| O3gs | proved | published decay of every type of disturbance on the small hole; for the one motion that takes the hole off our plane, something that holds it | 676 n | **fails** (676): every disturbance still decays but one: the hole's motion off our plane grows, and it is off in about 10¹¹ clocks | proved on the magnetic field |
| O3g | proved | published linear stability of Schwarzschild; the plane reads it to second order | none | stands | as now |
| Z1q | proved | Gauss's and Israel's equations for a mirror-symmetric plane, which the row names as its own condition | none | stands | as now |
| Z1ts | proved | the small hole's bulk is empty, so no null energy along a radial ray | none | stands; a row about the hole at the middle | as now |
| Z1t | proved | the large hole's bulk is empty outside the horizon; the plane's reading published | none | stands | as now |
| Z2rs | proved | both readings are zero at flat order | none | stands; a row about the hole at the middle | as now |
| Z2r | proved | both readings where the plane reads Schwarzschild | none | stands | as now |
| Z3a | proved | ordinary matter keeps the null energy condition at every point | none | stands | as now |
| Z3bs | on QB | every classical ray keeps the pair rule; the negative part located on the bounce | 177 r, 183 r, 273 q, 318 – | stands | as now |
| Z3b | on QB | as Z3bs at the large end | 177 r, 183 r, 273 q, 318 –, 422 d | stands | as now |
| Z3q | on QB | where the negative part sits, computed on the bounce's symmetric state | none | stands | as now |
| Z3c | proved | w ≥ -1 follows from the null condition for each component and for the whole | 200 d, 201 f | stands | as now |
| Z3d | proved | DESI's fits held against Z3c | none | stands | as now |
| B1 | proved | Gauss and Codazzi on each plane (published); a bulk always carries at least its quiet state | 201 f, 320 d | stands | as now |
| B2 | proved | a local empty bulk exists under any such plane (published) | none | stands | as now |
| B2ts | proved | the small hole's bulk is Tangherlini's, our plane flat through its middle | none | stands; a row about the hole at the middle | as now |
| B2t | proved | the large hole's bulk (published) | none | stands | as now |
| B3s | on QB | every cell of the small trip's spacetime is a row: the hold, the write, the arrival, the closing, the bounce | 162 d, 273 q, 336 o, 353 o, 386 o | stands; leans on rows that hang on 676 | as now |
| B3 | on QB | as B3s at the large end; each bulk complete by itself before the opening | 162 d, 179 d, 273 q, 353 o, 386 o | stands; leans on rows that hang on 676 | as now |
| B4a | proved | outside a ball a two-sided bulk is one piece (exact); two places on one plane joined through the bulk | 282 d | stands | as now |
| B4ds | on QB | regular evolution wherever classical gravity is kept, cell by cell | 162 d, 273 q, 336 o, 353 o, 386 o | stands; leans on rows that hang on 676 | as now |
| B4d | on QB | as B4ds at the large end | 162 d, 179 d, 273 q, 353 o, 386 o | stands; leans on rows that hang on 676 | as now |
| B5a | proved | a plane both of whose sides shrink away pushes outward (exact) | none | stands | as now |
| B5cs | proved | position 2's plane stays positive where the README lands | 139 r, 284 d, 285 d | stands | as now |
| B5c | proved | a ray crossing position n's plane gathers that plane's own push (three_rows W1, exact) | 139 r, 275 t, 276 d | stands | as now |
| B5pu | proved | our own matter keeps the condition | 202 r | stands | as now |
| B5px | proved | the destination's ordinary matter keeps the condition under its own laws | 202 r, 229 o, 284 d | stands | as now |
| B5b | proved | an exact smooth wall keeps null energy at every point | none | stands | as now |
| B6 | proved | between alike sides a plane's bend is its gravity over its bulk's (exact) | 226 d, 691 f | stands | as now |
| B6' | definition | M's definition of our universe, shown realizable and in line with measurement | none | stands | as now |
| B8 | proved | with a Gauss-Bonnet term gravity's fronts leave the light cone near a hole (computed); so one light cone for every front makes the term zero | 201 f, 328 p | **fails** (328): the row falls back on B6', which is written in Einstein's law: true by M's definition, and no longer a result.  As a statement about the bulk the term is then only bounded by measurement; near a small hole gravity's fronts would leave the light cone, and the small end's figures would shift at its order | computed · theorized |
| B7 | proved | within one universe: a still bulk with nothing trapped and a path through it.  Between universes: that our cell and position n share entanglement | 86 r, 100 r, 101 o, 122 r, 140 r, 282 d, 686 p, 689 p | **fails** (686, 689): its first half stands.  Its second half has nothing to say: a bulk in a state that shares nothing is an ordinary state (b7_join J4), and then nothing joins the two before the opening | computed · theorized |
| I1 | proved | the throat's area counts N bits (computed, the same identity as H1); and that this many bits are in fact shared between our side and position n | 137 p, 686 p, 689 p | **fails** (686, 689): the area still counts N, which is row H1 again.  A hole made from a README that is shared with nothing shares nothing when it opens; as it shines it comes to share with our own glow, at most about N/2, and never with position n.  With plain matter and nothing shared, about 1 bit in all arrives (bits_shared S1) | computed · theorized |
| I2 | proved | three published bounds: the area, what is sent, and the channel | none | stands | as now |
| I3s | c·t | the island formula; a hole that stays on our plane to its end, so that its heat is our universe's | 676 n | **fails** (676): as O3s | computed · theorized with 676 as a second named step |
| I3 | c·t | as I3s, the face shrinking through the middle into I3s's end | 676 n | **fails at its end** (676): the hole holds itself until it has shrunk to 4.5 × 10³¹ bits; without charges it then leaves our plane with some 9 × 10¹⁹ J still in it, about 1 part in 10¹⁹ of a large hole's energy, and that part does not return to our universe | computed · theorized with 676 as a second named step |
| E1us | proved | the hole gives its energy back to our universe as heat over its life | 336 o, 676 n | **fails** (676): as O3s | proved on the magnetic field |
| E1u | proved | as E1us for the large hole, over a life of at least 2.417 N clocks | 336 o, 676 n | **fails at its end** (676): as I3 | proved on the magnetic field |
| E2us | proved | position 2's face lets go of its own energy when the README's last part leaves | 110 d, 111 d, 240 d | stands; leans on rows that hang on 676 | as now |
| E2u | proved | as E2us at the large end | 110 d, 111 d, 240 d | stands | as now |
| E1xs | proved | our energy returns to our universe as heat; the README is what crosses | 111 d, 230 d, 240 d, 336 o, 671 p, 676 n, 694 f | **fails** (676): as O3s | proved on the magnetic field |
| E1x | proved | as E1xs at the large end; the bulk's share is bounded | 111 d, 230 d, 240 d, 336 o, 390 d, 427 b, 671 p, 694 f | stands; leans on rows that hang on 686/689 | as now |
| E2xs | proved | as E2us, between universes | 110 d, 111 d, 240 d | stands; leans on rows that hang on 676 and 686/689 | as now |
| E2x | proved | as E2u, between universes | 110 d, 111 d, 240 d | stands; leans on rows that hang on 686/689 | as now |
| E3 | proved | the ledger's arithmetic at both ends | 110 d, 111 d, 155 r, 239 d, 240 d | stands | as now |
| E4rs | proved | no field energy outside the hole in five dimensions; the plane's reading | none | stands; a row about the hole at the middle | as now |
| E4r | proved | no bulk stress outside the horizon; the plane's reading | none | stands | as now |
| R0 | definition | M's definition of the read | none | stands | as now |
| R1 | definition | M's definition, realized: held whole, released whole, recovered by inverting the interior's map | none | stands | as now |
| R2 | definition | M's definition of the build | none | stands | as now |
| R3 | proved | exactness at the instant over the mass window | none | stands | as now |
| R4 | proved | the corridor's length as a difference of trajectories | 155 r | stands | as now |
| R5 | proved | what the closing energy activates; the copy under position 2's laws | 155 r, 239 d, 240 d | stands | as now |
| R6 | definition | M's definition of the room | none | stands | as now |
| RECON | definition | M's definition, bounded to the reconstructible region | none | stands | as now |
| ENCODE | proved | one fixed exact code, the same at every point of the lattice | 131 d, 136 d, 146 d, 147 d, 148 d, 437 b, 438 d | stands | as now |
| M1s | proved | the plane's reading of the small hole at its middle | 282 d | stands; a row about the hole at the middle | as now |
| M1 | on QB | the plane's reading of the large hole, through the bounce's map | 273 q | stands | as now |
| M1P2xs | proved | position n's own outside as the far side of the one-way object | 275 t, 282 d | stands; leans on rows that hang on 686/689 | as now |
| M1P2x | proved | as M1P2xs at the large end, if position n's ℓ and push are ours | 390 d, 427 b | stands; leans on rows that hang on 686/689 | as now |
| FARs | proved | a deep enough far surface on our plane's bulk is untrapped at every ℓ | 139 r, 166 d, 226 d, 275 t, 318 – | stands | as now |
| FAR | proved | as FARs with the large hole; a published far field | 139 r, 166 d, 226 d | stands | as now |
| WRITEs | proved | the hole keeps its size while the README is written, which takes 8.63 × 10¹⁴ clocks for the example and 3 × 10²⁸ for a body; so something has to keep it on our plane that long | 163 o, 334 d, 336 o, 676 n, 684 p | **fails** (676): as O3s | proved on the magnetic field |
| WRITE | proved | the large hole is static (published); 698's computation for motion opposite on the two sides | 334 d, 336 o, 684 p | argument goes (684, 694): as O3: with unlike sides the row had no argument at 671 | as now |
| ARRIVALs | proved | the README's energy forms the face all at once (computed); then its bits follow over the write | 109 r, 136 d, 162 d, 163 o, 240 d, 285 d, 340 d, 386 o, 676 n | **fails** (676): the face forms as before.  The bits do not follow: for a README under the holding size (4.5 × 10³¹ bits at the largest ℓ; a body's below about 46 nm) the hole is off our plane after about 10¹¹ of its clocks, 2 × 10⁻¹³ s for a body, against a write of 3 × 10²⁸ clocks; it then sits in the bulk and its heat goes there and not into our universe | proved on the magnetic field |
| ARRIVAL | proved | the README's energy forms the large hole at the opening as a null shell in the bulk | 162 d, 198 d, 386 o, 432 d, 437 b | stands | as now |
| G0s | proved | no static disturbance of the small hole is regular and dies away, order by order | none | stands; a row about the hole at the middle | as now |
| GMID | proved | the family of static holes between the ends, computed at two resolutions; no mode that stays put | 684 p | argument goes (684, 694): the family was computed for mirror sides; 'no zero mode opposite on the two sides' is 698's, for like sides only | as now |
| SETTLEs | c·t | the end state and linear settling proved; the nonlinear proof is the named step | none | stands | as now |
| SETTLE | proved | published nonlinear stability for data with no spin, to second order in ℓ/r0 | none | stands | as now |
| SETTLEa | c·t | published and named steps outside the symmetry class | none | stands | as now |
| CLOSEs | proved | the hole shines its energy away into our universe over its life, staying on our plane to the end | 336 o, 676 n, 694 d | **fails** (676): as O3s | proved on the magnetic field |
| FACE2s | on QB | the white hole as the bounce's reflected state, open only for the release | none | stands | as now |
| CLOSE | proved | as CLOSEs for the large hole | 139 r, 336 o, 676 n | **fails at its end** (676): as I3 | proved on the magnetic field |
| FACE2 | on QB | as FACE2s at the large end | none | stands | as now |
| SOURCEs | c·t | the source's proof with its named steps | none | stands | as now |
| SOURCE | c·t | as SOURCEs at the large end | none | stands | as now |
| QB | c·t | the interior quantised from general relativity's own Hamiltonian; quantum mechanics at Planck curvature is the named step | none | stands | as now |
