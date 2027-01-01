# The walls' law from charge alone: does it give the three things? (item 961, direction B)

*[Item 1033, which light is meant here. Its sums use: a light field of the whole bulk (a premise; charges would make
its waves, as they make ours); another universe's own light, or the pace it has there (made by its own charges, if it
has any); the electric pull (made by charge that is there; no light on its way); magnetic lines through the hole, tube
or street (no light on its way; what puts and keeps them there isn't known). Elsewhere the word means small weight or
light's pace. «light» here is the field of charge and where in the bulk it is held. (`LIGHTKINDS-1033.md`)]*

*[A helper's page, 2026-12-29. Second reader: `FOURWAYS-961.md`; its corrections are worked in and marked Q2.]*
`lemmas/page_961_b.py` (b01 to b21, own code; 21 broken copies caught); `lemmas/Charge961.lean` (core; 11 refused);
`PAGE-961-B.tsv`; sealed first: `PRE-961-B.txt`. 441, 746, 908, 955 hold; each sum takes one arrangement, held fixed for
the sum. READ: opened by me. Pairs: ℓ = 0.667 nm; 10.607 μm. **Words.** *Reach*, a: a wall's. *Grain*: the bulk's least
length. *Room*: bulk with no sheet in it; sixteen meet at our place. *Sheet*: our plane or a wall. *R*: a place's
gravity over ours. *Plain law*: a field's energy goes as its square, never below nought.

**The answer. Charge gives none of the three, and two of them come out the other way.** *(1)* It doesn't fix the reach.
*(2)* A place a step along a wall shares **our** light. *(3)* By the plain law **no place behind a sheet like our wall,
and no row of them, can rest there** *(Q2)*. *A weaker place can, if the bulk has a fifth sort of charge
(`FOURWAYS-961.md`, 1): allowed, asked for by nothing.* Our four sheets have four sorts of charge. **Two laws, as
derived.** *Sheets that cross, with the bulk alike in all the rooms between, carry charges that are square to each
other, so four sheets take four sorts at least *(Q2: each sheet may carry some of every sort)*. By the plain law at most
two sheets of one kind rest along a line, one on each side of the top, and two only if they are opposite; with nothing
between them gravity is the same at both.*
## 0. What goes against it, strongest first
1. **One sign decides.** By the plain law more charge makes a room *shallower*. By 729's *deeper,* and then rows may
   stand.
2. **Nobody has seen a sheet with a charge.** From points to sheets is mathematics carried on. *Whole steps for sheets
   are a choice too:* the usual proof needs a partner, and a sheet's would have fewer than no directions: "(−2)-branes,
   and it is not clear what this should be" (READ, hep-th/0004134, p. 6).
3. *A print's guess:* a bulk held by such charges "must be unstable" (READ, abstract, 1610.01533); mine is safe (2). *Nor
   do I tell why three walls push alike (667).*
## 1. The premises (none was taken so that the three things come out)
| | premise | its standing |
|---|---|---|
| P1 | a wall (six ways and time) carries the charge of a seven-form, one number in each room that steps at the wall by the wall's charge | known law for points, carried to sheets in print; *that our sheets are charged:* **choice** |
| P2 | the plain law | law of nature for light; for sheets a **choice**. The rival is 729's |
| P3 | charges are whole; one unit on each sheet, one push for one kind | M's 709, said of magnetism; for sheets a **choice** (0, 2) |
| P4 | the bulk's constant is alike in all sixteen rooms, and each sheet's two sides mirror each other | law of our shape (638, exact) |
| P5 | the bulk is filled with magnetism; no charge gets in | M's ruling (676) |
| P6 | light is held where *our plane's* field turns | 675, as the brief words it |
| P7 | a sheet pushes no more than its charge pulls | a print's guess; used for Q1 only |
## 2. The sheets as charged things
- **Four sheets, four kinds of charge** (exact, b01, b02; Lean `four_sheets`, `one_form`). In a room with signs s,
  n = c + ½ Σ s_i q_i. Its energy ½ n² holds, besides fixed terms, ½ Σ s_i (c·q_i) and ¼ Σ s_i s_j (q_i·q_j). It is alike
  in all sixteen only if each c·q_i and each q_i·q_j is nought. With *one* form these are plain numbers, so only one
  sheet could be charged at all. *Two like sheets that cross come apart,* for the two rooms that are alike join up;
  unlike ones of least push hold only at right angles (exact, b07).
- **Half and half** (exact, Lean `halves`). A mirror and one unit put the form at −½ on one side and +½ on the other.
  *The number steps by one at our walls; the bulk's constant doesn't,* for the energy goes by the square.
- **No second sheet of our wall's own sort straight behind ours** *(Q2)* (exact on P4, b04, b05; Lean `least_room`,
  `no_sheet_behind`). A flat sheet that pushes outward rests just if the room past it is deeper, by 7 × its push × the
  mean slope there. From a half every whole step leads to a room as shallow or shallower. It would run off in 1e-35 to
  2e-33 s (estimate, b19).
- **At most two, P4 or not** (exact, b21; Lean `never_three`, `two_are_level`; *found after the seal*). Along the line
  the slope climbs by h at each sheet, and slope² + b n² is one number. So n² bends down by 2h²/b at *every* room
  between: n turns back there at its peak, and can't do so twice running. ∎ *Two* means our wall and its opposite over a
  level strip, with R = 1 to the letter, never under *(Q2: if no sheet of another sort stands between)*. Nothing sets
  the gap, and near by the two end each other (READ, `STEP-943.md`, 1). *That isn't 638's shape: our wall's sides would
  differ.*
- **c(n) fits this** (deduced). Our plane turned has the opposite charge, and asks for a level strip (READ,
  `SHEETS-904.md`, 0). Charge allows it, and neither asks for it nor holds it.
- *Leaning sheets:* none at least push, for our sixteen rooms meet at one spot only (exact, b08; Lean `one_crossing`);
  with other pushes `NEXT36-947.md`'s stay open. *A sheet of many units* can shed them (b06).
- **Is our plane one unit too?** Of its own kind it may be, never units of a wall's: a wall pushes 2e16 to 5e19 times as
  hard. *At a half no cell has half our push* (READ, `LAW-729.md`, 4), so d(n) has no place in it. *What it gives
  instead:* no room lies deeper than ours, so our bulk can't jump by shedding a sheet (exact, b09).
## 3. The reach
- A wall's push is 12/(κ²a), κ² = 8π G₈ (exact). Print's bound is (α²/2 − 7/6) × push² ≤ charge²/κ² for a sheet in eight
  directions (READ, 1509.06374, eq. 25, my numbers in); α: how the charge hangs on a further field.
- **With no such field it is −7/6, so there is no bound** (exact, b10). Sheets "may be worth considering" (p. 11).
- **With one of the usual strength** (α² = 19/3, recalled): reach ≥ **3.4 grains over g,** g the sheet's charge in
  grains. By 729's law at least push it is 2.6 over g, exactly. The record's 1.7; 3.4 ask g = 2.0; 1.0 or more, ten 0.34.
- **From above: nothing** (exact, b11). Push, charge and constant can be met for any. *One unknown for another.*
## 4. Light
- **Whose?** (exact, b15; Lean `own_along_all`) A step along one wall leaves the other three sheets in common. So a light
  is a place's own along all three walls only if it needs all three. Ours needs our plane (P6): **all share it.** **What
  clears the filling?** (exact counts, b16) If any one sheet does, or our plane alone: one light for all places. If it
  takes all four: one for each, *and that is no law of charge.*
- **The walls don't clear it by themselves** (measured). Light in a wall would run down the depth, ℓ or 12.6 widths of
  hydrogen's inner orbit at the least, with over 1e12 times its room on our plane (b17). Atoms show no such thing.
- **Does the bulk force a light on each wall?** Only if light's own angle makes a whole turn across it. Between filled
  rooms such a sheet can't be blank, by "an anomaly in-flow" that "does not completely determine" what is there (READ,
  1703.00501, p. 18; for our four directions). *In eight* (deduced, b18) its term holds four light fields and not two,
  and gives light no weight. If light sits there it runs free, and atoms forbid that. *So our walls aren't such turns.*
- **Matter.** A lone sheet has no hands. Where all four cross, the bulk's spinor in two copies leaves one hand without
  rest mass (exact, b13; `OPEN-WALLS-761.md`, O082, had it), and a turn back the other (Lean `hands_by_ends`). *A current
  from the bulk* is shut out by 676. So each place's matter adds up to nought by itself, as ours does (b14).
- **So the place fails twice:** it can't rest, and if of our sort we'd have made its electrons (READ, `STEP-943.md`, 2).
## 5. The four questions
| | answer | how sure |
|---|---|---|
| **Q1 reach** | **doesn't follow.** From above nothing. From below only by P7 and a further field: 3.4 grains over the charge | no top: exact. The floor: a guess |
| **Q2 own light** | **opposite,** as 675 is worded: it is ours. Own light needs a law that asks for all four sheets | exact on P6; that 675 means our plane alone: fairly |
| **Q3 alike; one, a row, none** | **alike: doesn't follow.** One unit each, but three kinds; equal pushes take a further symmetry. **Further places: none asked for.** *Like the wall:* opposite, none in 638's shape; if its sides may differ, one twin with R = 1; never a row. *Weaker, by a sheet of a fifth sort:* allowed, one a side for each sort *(Q2)* | exact on P1 to P4 (the twin and "never" on P1 to P3); P2 is the weak one |
| **Q4 what would show** | gravity close up bends with *one* length (some 3 in 100 at 50 μm, largest ℓ); no neighbour along a wall, so a small dying hole's pace counts none there; charge never lost into the bulk (electrons last over 6.6e28 years: READ, abstract, 1509.01223) | *against it would be:* a second bend, a lost charge, a sister electron with our charge. *None of them proves it* |
## 6. The rivals: a row may be allowed, but no law of charge I found asks for one, or for the same along all three walls
| law | reach | own light | places |
|---|---|---|---|
| one form for all four sheets | – | – | shut out by 638's one constant (exact) |
| no charge at all | nothing | ours | none on P4 (exact) |
| **729's law, four forms:** a room's depth goes as its number squared | 2.6 over g at least push | ours | **any number along each wall, each by itself, at any step** (exact at least push, b19; Lean `rival_always`) |
## 7. After the seal: beside the law that the board had chosen (`THREE-950.md`)
- **We agree.** One number for each sheet, their squares added and never mixed. No top on the reach, and nothing gives
  the push. Own light comes only from cos² of *all four* angles multiplied.
- **We differ on one sign.** Its rooms go as −21 (q + B)², deeper with each turn: 729's kind. The print it cites for "one
  turn on, it is the same" has **+½ (q + μφ)²** (READ, 0811.1989, eq. 3, p. 2). With plus a wall is its *other* kind,
  which stands alone as our plane does. "That the walls' turns add up" is a choice in its own table.
- **On light it says too much.** "675's law, for the walls as for our plane": taken sheet by sheet that frees light in
  each wall, and atoms forbid it. It uses the four multiplied, a new choice.
- **Who is right?** *On the reach it is.* Einstein's law asks 5.6 grains without any guess; I hadn't thought of it. *On
  rows* both hold as mathematics; by the one law of charge that nature has shown, light's, it is mine; *the other sign
  is in print as well, for five directions (hep-th/0007044, eq. B.11, p. 26), so it isn't settled (Q2).* *On light*
  neither derives it. **So by this road the row stays a choice, and a more suspect one.**
## 8. Words to change: `FOURWAYS-961.md`, 5

**For M, in plain words.** You were right to suspect it. I started from charge alone, and none of the three things comes
out. Four sheets that cross where we are must carry four different kinds of charge. If charge in a sheet behaves as
light's does, nobody can rest behind a second wall like ours, and no row can; a weaker place takes a fifth sort of
charge *(Q2)*. Anyone there would share our light. The board's law gets its rows because in it more charge makes the
bulk deeper; for light it's the other way round. Both are sound mathematics. Nobody has seen a sheet's charge, so nature
hasn't told us. How far the walls reach, charge doesn't say. One place does fit: our own plane turned round, across the
depth, c(n). Charge allows it, no more.
