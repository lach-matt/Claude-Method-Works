# Matter with two states across a plane (item 1062)
Second reader: `CHECK-PAIRS-1060.md`; its corrections are worked in.
*[A helper's page, 2027-01-01.]* Builds on `EXCLUSION-1056.md` and `FOURPAIRS-1060.md`.
`lemmas/twostates_1062.py` (own code, r01 to r15; 15 broken copies caught; 2 s), `lemmas/TwoStates1062.lean` (core, 5
theorems; 5 false copies refused; **[L]**), `TWOSTATES-1062.tsv`. READ: opened by me, page of the pdf. Pairs: ℓ = 0.667
nm, an example; 10.607 µm. **Words.** *Turn*: how the field goes from one side of our plane to the other. *Thickness, d*:
the turn's width, the field going as tanh(y/d). *Edge*: the weight that matter has far off the plane, M; over it matter
runs off. *Grip, a*: M × d / ħc, a pure number. *First, second*: the states across, by weight. *Partner*: the second one
as we'd see it. *TeV*: a thousand protons' weight.

**The answer.** **(1)** *There is a second state as soon as the grip is over one, and just two up to a grip of two*
(exact, and in print). Nothing known gives the grip. **(2)** *In our sky the second is a far heavier copy of each kind,
with both hands:* 1 to 1.73 times ħc/d, so 4.9 to 8.5 TeV for a plane 4e-20 m thick, 990 to 1,700 for 2e-22 m. It falls
back in some 1e-28 to 1e-26 s. Our families aren't such states. **(3)** *Two states nearly alike in weight take two
sheets.* Then «here» and «there» are the two hands of one thing, and it goes over only from less than some 110
thicknesses away. **(4)** *By count two states carry a tie, by price and time they don't:* a body's pairs would cost
46,000 to 230,000 times the README's energy, and be gone at once. **(5)** *Nothing new for the theorem.*
## What goes against it, strongest first
1. **The second state doesn't stay.** It lasts 1e-26 s at best; the quickest write on record takes 7e-8 s.
2. **The price** (4): weight, for each and every pair.
3. **Sixteen states aren't there.** With walls as thin as the record's not even five are: two, so one bit (r15). With
   two states a wall, one step up is under the edge, two together never ([L] `one_step_under`, `two_steps_over`). Of
   sixteen patterns five are left.
4. **The grip is free.** At one or under there is no second state at all. 973's «walls that hold two levels» was a
   choice, and it still is one; it just has a law now: M d between ħc and 2 ħc.
## 1. When are there two?
*Each state weighs √(n(2a − n)) × ħc/d, n = 0, 1, 2 ... below a* (exact, r01). Print has the same count: besides the
weightless one «int[2 m_f/m_s]» more (READ abstract, 0709.3668; p. 6).

| the field's hill | thickness, by the field's own weight m | two states if |
|---|---|---|
| fourth power, two places of rest | 2 ħ/mc | matter weighs ½ to 1 times m far off |
| sine, matter feels half the angle (1056) | ħ/mc | 1 to 2 times m |
| any other | – | **enough for a second:** M × (the turn's room) > 2 ħc, the room being 1 − field² summed across (exact, new as far as I know; tried on three shapes, r02) |
- So a sheet with no thickness holds one state at any grip (r01).

| | weight² in (ħc/d)² | hand | shape | in the sheet's mirror |
|---|---|---|---|---|
| **first** | 0 | one | one hump, densest where the field is nought | even |
| **second** | 2a − 1 | **both** | its own hand: two humps, nought in the middle; the other hand: one hump | odd; the other hand even (r03) |
| edge | a² | both | runs off | – |
- **With gravity** the edge sinks slowly down the depth, so each state that weighs can leak. The odds go as exp(−2(M/k)(β
  − tanh β)), cosh β = M/m (READ, hep-th/0006046, p. 12; own road, r06). With our ℓ that is nothing, unless the grip is
  over one by less than 4e-4; 7e-5.
- **Whole-turn things** tied by the square of the field: none without weight; two from a² = 2 on (exact, r04). *The
  turning field's own waves:* the fourth power has two, the sine just one. *Light,* if a layer as thick holds it by
  locking (675): a second at some π ħc/d, 3,500; 28 TeV (estimate).
## 2. The second one in our sky
- **What it is:** the same charges as the first, both hands, so weight without the Higgs. One for each known half-turn
  kind and each way that holds two: with four ways alike four partners, 1 + 8 states a kind, and no more under the edge
  (r05). *A wall thinner than half our plane's thickness puts its own step over our plane's edge* (exact, r15; second
  reader). The record's walls reach no farther than 8e-25 m; if none is thicker than it reaches, there is one partner,
  our plane's own.
- **Its life** (estimate at a = 1.5, r07; no gravity in it. In print a plane much thinner than the bulk's bend keeps its
  shaking as «a wide resonance» and all amounts go over evenly: READ abstract, hep-th/0508102; so gravity changes
  little). It falls by shaking the plane: 1e-28; 1e-26 s. An electron's also by the Higgs, in 5e-18; 6e-16 s. Light
  can't knock it down, for light lies evenly across, and the two states have nothing in common (exact, r08). Times by
  our clocks; it sits on our own plane.
- **Shut out by machines:** nothing of the kind is seen. Heavier electrons with a push of their own are out below 5.6 TeV
  (READ abstract, 2001.04521). By light and colour partners come only in pairs, and there a heavy top is out below 1.27
  TeV (READ abstract, 2210.15413). So a plane 4e-20 m thick isn't shut out yet.
- **Our three families?** *No,* by one try and no more. In any such row the third weighs under √2 times the second ([L]
  `third_under_root_two`). Tau over muon is 16.8, top over charm 136, bottom over strange 45 (r08). And families have one
  hand each under the weak force, a partner has both. 1002 has it otherwise, too: two fields that go round three times
  together.
## 3. Two states nearly alike: two sheets
**(a) The next sheet of the same field** holds the *other* hand (1056). So one thing without weight here and one there
join to a single thing with weight, one hand on each sheet. What joins them falls as e^(−a × gap/d) (exact far off, r09;
the second reader has the same. 0709.3668's abstract says twice as steep: its bound, eq. 36, is on the weight's square).
**(b) With both hands on both sheets** there is «here» and «there», each split into both-plus and both-minus. A thing
put here is wholly there after πħ/(2 × what joins them), and back; if the two weights differ by more than that, hardly
any goes over (exact, r10). **(c) Our own sheet split in two:** the wave that is *both* has no weight, «here less there»
has a small one (r11). That is the second state come near.

| to go over once takes | a second | a year | our sky's age |
|---|---|---|---|
| gap in thicknesses, a = 1 | 70; 65 | 87; 82 | **110; 106** |
| a = 2 | 36; 33 | 44; 42 | 56; 54 |
- **So matter's reach is 2e-20; 2.3e-18 m at the most.** The nearest spot on record, c(n)'s, is 1.7e-17; 4.2e-16 m off,
  some 95,000; 19,000 thicknesses. *Nothing goes over there, ever* (r10).
- **Measured:** neutrons don't get lost: under 3.1 in 1e11 a knock (READ, 2111.01519, p. 1), none out of a nucleus in
  9e29 years (READ abstract, 2205.06400). In print just this is the search for a second sheet beside ours (READ abstract,
  1604.07861). It shuts out sheets that our matter feels nearer than some 27 to 32 thicknesses over a, if a neutron's
  three quarks have to pass together (estimate, r12). What has a charge stays, if light is held here (675).
- **For M's «sharing»:** it isn't that. Sharing is that a geometry *can* form there (1030). Here one and the same thing
  is in two places. *For «position n»:* only for a sheet laid closer than any on record. What speaks for M: one thing can
  be both here and at n at once, by plain law.
## 4. Ties
| | bits a thing, at the most | how sure |
|---|---|---|
| one way, two states | 1 | exact |
| four ways, sixteen patterns | 4 | exact, *if* all sixteen stay |
| **four ways alike, what is under the edge** | **2.32** (five patterns) | exact, [L] `five_of_sixteen` |
| the record's walls, each thinner than half our plane | 1 (two patterns) | exact, r15 |
- **The g's pattern.** The uncut wave and the wave stepped up in all four ways, half and half, tie the four ways of one
  thing in full (1060). That second wave is under the edge only from a grip of 7.46 on, so with eight states a wall, not
  with two (exact, r14). *With two states a wall the g has no state to live in.*
- **The README's 1.4e28 pairs** take 1.4e28 such things on either side, 6e27 if five patterns are used. A body has 4.2e28
  nucleons; so the number isn't what is in the way.
- **The price:** on the mean one partner a pair, 2.8e22 J at ℓ = 10.607 µm, 3.5e24 J at 0.667 nm: 46,000; 230,000 README
  energies; with five patterns 32,000; 160,000 (r13). Thinner ties give more bits for the energy, but only as a
  logarithm: to come down to the README's own energy they'd take 2^46,000 things.
- **Two sheets cost nothing:** «here» and «there» weigh alike, one bit a thing. *But* then the sheets have to be that
  near.
- **What undoes such a tie.** In one sheet: falling back. Gravity knows the two apart, for one weighs 5 TeV more. Between
  two sheets gravity hardly does, by gap/ℓ, 1e-10 at most; light does at once if the thing has a charge; any knock here
  tells «here».
- **So 1060's open point is closed:** matter with two states across a plane *could* carry a pair, and it doesn't pay.
## 5. New for the theorem? Forecast
**No.** The theorem counts bits and doesn't ask what carries them. No row, premise or word changes. *For the record:*
973's sets 1, 8, 24, 32, 16 at two levels a wall are all there only at a square crossing that nothing disturbs; under the
edge are the 1 and the 8 (it says as much).

**Forecast that could fail.** If a partner of a known kind is found, with both hands, at a weight m₂, then either no
third comes, and from 1.16 m₂ at the latest hard knocks *lose* matter out of our sky; or a third comes under 1.41 m₂. A
third at twice m₂ with nothing lost on the way kills this picture. *[1064: 1.16 and 1.41 are the plain plane's. For
every plane of one field that only grows, the third lies under twice m₂, and by then a third has come or matter is lost:
proved, `THIRD-1064.md`, `CHECK-THIRD-1064.md`.]*

*Least sure:* the neutron's 27 to 32; light's second; the lives to a factor of some ten.

**For M, in plain words.** Yes, matter can have two states across a plane, if it feels the plane's field strongly enough.
Nobody knows if ours does. The second state would be a copy of each particle, thousands of protons heavy, and would fall
back almost at once. Our three families aren't that. Two states close in weight need two planes, and then one thing can
be here and there at once. But matter crosses only from extremely near, and even c(n)'s place is far too far. So such
matter could carry ties, but at tens of thousands of times the README's energy, and not for long enough. The theorem
stays as it is.
