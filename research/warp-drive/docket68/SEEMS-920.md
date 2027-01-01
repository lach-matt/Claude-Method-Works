# What one arrangement of many looks like from inside, and whether that reads as a weaker sky (item 920, sums)

*[Item 1033, which light is meant here. Its sums use: the oldest light in our sky (heat of the hot start). Elsewhere
the word means light's pace. (`LIGHTKINDS-1033.md`)]*

*[A helper's page, 2026-12-29. Second reader: `CHECK-SEEMS-920.md`; its corrections are worked in and marked Q2. Print:
the sister page, `SEEMSPRINT-920.md`.]* Script: `lemmas/seems_920.py` (s01 to s18, own code, 18 broken copies caught, 6
s). `lemmas/Seems920.lean` (Lean core, 6 broken copies refused). Forecasts, saved before any run: `PRE-920.txt`. Table:
`SEEMS-920.tsv`. 441, 459, 746, 908 hold. READ: opened by me, or in the record. **Words.** *Pace*: how fast the sky
grows for its weight. *g*: the sky's G over the laboratory's; the hint says 0.9920(25) (READ, `DATA-907.md`). *Lack*: 1
− g. *Clumps*: galaxies and larger heaps. *First light*: when the sky was 1,090 times smaller. *Rings*: the pattern on
the oldest light. *Edge*: our sky's horizon. *Power*: ten times.

**The answer.** **Who reads many skies as one finds a sky that grows too slowly for its weight, never too fast (theorem;
for flat skies, pace and weight read with the same shares; Q2). But we are inside one of them, and there the lack is
nought but for our own least motion, 1e-122 (Q2). And what the bulk brings by itself is 17 to 120 powers too small.** *A
neighbour's smooth weight has the wrong sign.* **One reading stays alive with the data: not a weaker pull but a blur.**
Rings that differ in width by 0.8 in 100, laid over one another, read as this hint. Nothing we have makes them yet, but
they leave a mark that no weaker G has. *(Q2) As patches over two degrees wide the lens maps nearly shut it; as a trade
of atoms it can be a third of the hint at most.*
## 0. What goes against it, first
1. **From inside there is no lack.** Each sky of the sum keeps the plain law by itself (that is how the sum is built;
   Lean `one_sky_plain` only writes it down; least motion leaves 1e-122 now, 5e-114 at first light, Q2). The mean of all
   is for an onlooker outside; by M's own 72 and 822 that is nobody in our sky. In 1981 a balance felt its own
   arrangement, not the mean (READ, 907).
2. **The laboratory isn't in the hint** (computed, s11). Were G alike for all, but 0.8 in 100 off the laboratory's, the
   fit would read nought. *Compared are the sky's pace and the pull between clumps, both in the sky.* So M's "relative"
   is right, but not as laboratory against sky.
3. **The widest angles can't tell** (exact count, s15). Down to 6 degrees a change of all heights by 0.8 in 100 is 0.17
   errors; the oldest light alone gives 2.1, and that would take 10 in 100. *The hint isn't read off the edge.*
4. **What weighs has the wrong sign** (Lean `weight_wrong_way`; s11). *And the blur needs no superposition and no edge:
   it is a mix within our own sky, its size put in.*
## 1. The target (s01)
The hint is the plain law plus something of weight **−0.0080 of the whole, at all times, that doesn't clump:** −6.3e-12
J/m³ now (0.04 hydrogens a m³), −3.3e-3 J/m³ at first light. It thins as the whole does. *By weight: 0.24 kinds of
neutrino too few at first light, or one part in 80 of the dark matter. On print's rule: 0.8 in 100 of all bits that our
edge can hold, 2.6e120.* **Or, just as well: clumps that pull 0.8 in 100 harder than they weigh** (s11).
## 2. The three readings
| reading | sign | asked | what we have | short by |
|---|---|---|---|---|
| **A1** sharing, as weight | **wrong** | 398 bits in one wave | one: 8e-123; at first light 4e-114 | 120; 111 powers |
| **A2** sharing, as a count | **right** | 2.6e120 bits | 403 (805); a hole's 3e101; 4e103 (896) | 118; **19; 17** |
| **B1** the mean of many skies | **right** | paces unlike by 0.09, warmth by 0.06 (Q2) | least motion: 1e-61 | 120; at first light 111 |
| **B2** what neighbouring terms add | right | – | under 1e-23 at first light | 21 or more |
| **C1** a neighbour's smooth weight | **wrong** | below nought | 0.8 in 100 reads as +1.1 (0.9 to 1.1) | – |
| **C2** heat; fading dark energy | **heat: never weaker (Q2);** dark energy: open | – | 0.17 kinds: +0.25 in the light alone, +0.02 with distances (full sky spectra, Q2); 0.05: −0.07 to +0.36 | – |
| **C3** the clumps' own binding | right | 0.8 in 100 | 1.0e-6 of matter, and only now | 4.4 powers |
| **C4** a neighbour plane, loose | right | 0.8 in 100 more pull | over 1/3 for its own stuff | *40 times too much* |
| **C5** rings of unlike width | **right** | 0.8 in 100 unlike | nothing known | *open* |
- **A. Sharing.** *(1)* A wave that shares has, seen alone, more than its least energy, and more the more it shares
  (exact, s06); that is 833's "energy of its own". That speeds the sky up. Only the tie lies below nought, twice as deep
  as the two gain (weak tie, s07). *(2)* **The strongest thought for M.** In print Einstein's law follows if every small
  cut shares alike per area, with G = 1/(4ħ × that count) (READ, `A4-geometry.md`). I put this at our sky's edge: *if
  the edge shares by x more per area than a small cut, then g = 1/(1 + x)* (exact on that rule, s08). That gives the
  sign and "the same at all times"; x is 0.0081. **Against it:** the bits aren't there (at first light the hole is 14;
  12 powers short); *(Q2) bits that are a fixed number, as the 403 and the hole's ways, drop out of the rule altogether,
  for it counts only what grows with the edge (exact); to stay at 0.0081 they would have had to grow 5e8 times since
  first light;* the edge would hold more than the rule's top; and at first light it was 0.2 Mpc wide, less than today's
  clumps, which keep the laboratory's G. So it must be the *edge* that shares, not any cut of that size.
- **B. Overlap.** *(1)* **For any number of skies, with any shares: (mean pace)² ≤ mean weight** (Lean
  `never_stronger`). So g = 1/(1 + s²), s how far the paces differ (s03). *(Q2) That is the pace for the weight. How
  fast the pace slows lacks nothing (exact), and the pull between clumps comes out too strong, by 5 to 6 in 100.* *It
  hangs on the clock inside.* By age all flat skies of dust have one pace, whatever they hold; by warmth they differ,
  and 24 in 100 more or less matter would do. Then the lack is nought at three minutes, 0.8 in 100 at first light, later
  1.4, now 0.13: *not "always the same".* Such a mean also smears the rings, and that reads as a lack, too (C5): with
  both, 8 in 100 are enough (s17). *(2)* The tie of 903 with dust as the clock (s02): the mean room of every such sum
  obeys **pace² = plain law × (1 − weight/greatest weight)** (exact, if nought at size nought). It thins twice as fast
  as weight, so the first minutes' helium leaves under 1e-23 of it at first light. Terms d spreads apart touch as
  e^(−d²/8) (exact, s05).
- **C. A law that knows one universe.** My small model of the oldest light, clumps and distances (s10) meets print's
  lengths to 1 in 100, the clumps' extra growth (3.9 for 3.5) and its errors to a factor 2. *It tells signs and rough
  sizes.* Ranges: 300 other guesses of its errors. **A neighbour in our own arrangement does weigh, but the wrong way.**
  Smooth, it speeds the sky up and the clumps lag. *Held and clumping with ours it is just dark matter: nothing shows*
  (exact). **Loose in the depth,** its clumps pull ours by 4/3 of their weight, and its stuff pulls itself harder still:
  (extra, ours on ours) × (extra, theirs on theirs) = 1/9 (exact for slow planes, own derivation, s16). The first is
  under 1/3, by the Sun's light under 1.3e-5; so the second is over 1/3, or 8,900. *0.008 can't be had.*
- **C5, the blur** (s17). Lensing by clumps smears the rings by 2.8 in 100 of their width. Any other smear looks like
  more clumps, and too many clumps for the pace is just the hint: 8 in 100 more smear reads as −0.8 (9 to 11 by full sky
  spectra, Q2). Rings unlike by 0.79 (0.84 to 0.87, Q2) in 100 from patch to patch do it. *If dark matter is a
  neighbour's (635, 853), our atoms and their stuff could trade places from patch to patch, the sum staying even: pace
  and clumps don't feel that, the rings do.* *(Q2) Print has known this trade for some fifteen years.* It asks 11 to 13
  (Q2) in 100 of trade (estimate). **Against it:** nothing in the record makes such a trade or keeps its sum even to
  1e-5; print's limit is 6.6 (95 in 100; READ, 1704.03461), so it can be a third of the hint at most (Q2). A lens map
  sees half of any stretch that fills a patch of two degrees or more, by 2.4 to 3.6 errors here, and hardly any of a
  finer one (Q2); with the map the lack should shrink from 0.8 to 0.3 to 0.5 (Q2) (estimate); it is 0.72(22), stars
  added (READ, 2609.40176); three pairs of print's fits stand 0.8 to 3.6 errors off the blur, 0.7 to 2.1 off a plain
  weaker G (Q2).
- **Does a share weigh that much anywhere in the bulk?** It could (s18): a bit in each wave over 0.4 mm long, 3,900 times
  the heat the sky allows; or a bit as short as the walls' reach in each (10; 2.3 km)³. *Both: wrong sign.*
## 3. The edge seen
| what our widest waves could feel | how much | how sure |
|---|---|---|
| **(i)** what lies evenly beyond light's edge | nought | exact (shells) |
| – a wave wider than our sky, as bend | 2.4e-5 at most now, 6e-8 at first light: 2.5; 5.2 powers short | s14, estimate |
| **(ii)** the far face; **(iii)** places along the walls | under 2e-63 of our gravity; no edge there | READ, 914 |
| **(iv)** the sky before it was ours, a hole | heat, at most 0.6 in 100 of the weight at first light (C2) | s15 |
- **M is right that others would show at the edge first. But there the oldest light has only 957 numbers to read, and
  this hint isn't in them.** *With ℓ:* weight over our plane's push, 8e-55 at first light, wrong sign.
## 4. What would show it
| mark | plain weaker G | blur | an edge that shares | mean of skies |
|---|---|---|---|---|
| **smear of the rings beyond what the lens map gives** | **none** | **10 in 100** (Q2) | none | 7 in 100 |
| G by the first minutes' helium | 0.8 low | the laboratory's | 0.8 low | the laboratory's |
| the lack, with the lens map added | stays 0.8 | 0.3 | stays | shrinks |
| atoms for dark matter, patch by patch | even | uneven by 6 to 10 | even | even |
- **The number to look up first: how much more smeared the rings are than the lens map accounts for.** Blur asks 1.10
  (Q2), a weaker G 1.00; *(Q2) it is in print: 1.063(33) over 1.025(17) in the hint's own data (READ, 2511.04733;
  2504.20038), so 1.037(37); 1.037(48) by 2506.20707, eq. 60. It settles nothing.* Under 0.03 is wanted. *(Q2) Better:
  the hint's fit again with the smear free and the map in; the error of g is then 0.0027.* *Second:* the hint without
  angles over 6 degrees; if it goes, M's edge is back (s15 says it stays).
## 5. Verdict
- **Falls by the sums:** sharing as weight, a neighbour's smooth weight (sign); a loose neighbour (too strong); the mean
  of skies, for one inside (exact), and by 111 to 120 powers if least motion is to make it.
- **Stands as a thought, 17 powers short at best, and the bits we know are of the wrong kind (Q2):** the edge that
  shares more. *It alone has the hint's whole form. The whole may have more ways than the hole (686), but a free number
  is no result.*
- **Alive, but narrowed (Q2):** the blur, if it isn't made in wide patches or by a trade of atoms. *It is "seems" to the
  letter: nothing pulls more weakly.* 746: all stay open.
- **How sure.** *Exact:* the theorem, s02, s05 to s08, s16. *Small model:* s10 to s12, s17. *Least sure:* print's rule
  for a whole sky; the trade. *Not done:* a full code of the oldest light. **Forecasts that failed:** heat as a
  *stronger* sky (open); a mean of lengths (it hung on marks; gone). *C5 wasn't foreseen: found later, knowing the hint.*

**For M, in plain words** *(Q2, the second reader's text)*. Not yet, and mostly no. Your word "seems" is still open: a
sum that takes something for granted can report a weaker pull that isn't there, and what is measured leaves room for
that. Your reason for it finds no support so far. Someone who saw many universes as one would find a sky that grows too
slowly for its weight; that is proved. But we live inside one, and there the effect is far too small to measure. The
hint isn't read at the edge of our sky, but in the fine pattern of the oldest light. The shared bits we know of are too
few, and of the wrong kind. One idea is left, a slight blur of that pattern; most ways to make it are nearly shut. One
test needs no new telescope: fit the hint again with that blur left free. If the weakness goes, "seems" was right. If
not, it counts against your bulk.
