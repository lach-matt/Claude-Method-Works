# The second reader on GAP-769 (what holds the two planes apart) and OPEN-NUMERICS-761
*[Item 1033, which light is meant here. Its sums use: anything that moves as light does, of whatever kind (so no maker
has to be named). Elsewhere the word means small weight or a ray or a cone at light's pace. (`LIGHTKINDS-1033.md`)]*

*[The second reader's page, seated 2026-12-27. Its corrections are carried into both pages.]*

Script: `lemmas/check_gap_769.py` (13 checks G1 to G13, 13 mutants, all caught; 16 s and 24 s). Own code from the laws.
Labels as on the pages. Pairs: smallest and largest ℓ. *Half push*: what each of the two sheets has. No paper was
opened: the theorem is judged as the page quotes it.

**Verdict.** *GAP-769's main claims hold,* two of them only with a condition named here. *Two ordinary planes can't do
what 126 asks; two half planes can, in the sums* (section 1). OPEN-NUMERICS: the still shape and the rates hold. **Its
two laws for nearly shut gates don't, and its table leaves out a faster ripple.** Its verdict on the holder stays.
## 0. What is wrong, first
1. **"33 th⁹" and "0.13 th⁷" don't hold below some 5°** (computed, G10; 33 digits, down to ¼° and ½°). Two lobes go as
   **2.0 th⁸**: the power falls from 9.1 to 8.01. One lobe climbs from 7.2 to 8.8, toward some 45 th⁹. *So the two-lobed
   ripple decides a write, not the one-lobed.* The limits get looser: gates open by 1.3e-3 or 5.6e-4, not 8e-4 or 3e-4.
2. **The table's two-lobed row isn't the fastest one at 40, 30 and 25°** (G9). There are two, by my own count. The other
   grows by **0.054, 0.104, 0.063** a clock, not 0.017, 0.016, 0.009. Three lobes stay faster still.
3. **"That balance is a hilltop, always" is too wide** (exact, G4). It holds for the strip's *lowest* state. An angle
   that makes one whole turn between the sheets does hold a sheet off its own turned self.
4. **"It must be there always and everywhere": there, yes; at the same distance, no** (section 1).
5. **If one turned field does both jobs, an edge on the sheet isn't all** (exact). The bulk above then rests at +v and
   the bulk below at −v, so a skin spans the hole of the tube. It is cheap: 3e-7 or 4e-10 of half a push (G6). *One whole
   turn has no such trouble.*
## 1. M's 126: near only at the corridor, and only while it exists
**Two ordinary planes, a whole push each: no.** What stands in the way (G7):

| | small ℓ | large ℓ | |
|---|---|---|---|
| set 3.71 radii apart, they cut each other all round at | 1.5e-13 m | 9.1e-11 m | exact |
| and part again within | 2e4 clocks | 4e5 clocks | exact |
| to miss each other over our sky they stand apart by | 163 ℓ | 143 ℓ | exact; recalled |
| light at half-way is then bluer by | 2e35 | 1e31 | exact |
| a finger of plane, as wide as the README, costs | 2.5 E | 2.5 E | exact |
| the README's own weight shuts it below | 23 to 31 ℓ | 24 to 33 ℓ | estimate |
| under-nought stuff a ray must meet to get away | 3.2e61 J/m³ | 1.3e53 J/m³ | exact; READ |

- **One line says it** (exact). In an empty bulk two such planes cut each other no farther out than light gets on our
  plane in the time it takes to half-way over, plus ℓ. To miss each other over our sky, half-way must be the sky's own
  age away.
- *A small extra at the corridor doesn't mend it* (deduced). Stuff under nought there, some 5e-9 or 8e-12 E in all
  (estimate), undoes the bending but not the depth. All the way over, it is the bulk's own cut again (`MEET-742.md`, 4).
- *A second layer only at the corridor, split off our own plane:* its rim runs back into our plane, so it leads home. And
  it costs 1e42 E or more, as wide as light goes in a write (estimate).

**Two half planes: the second is always there, but its nearness can come and go** (computed, G8; a lead).
- Let the two rest farther apart, and let something pull them together round the throat. Each gets a dimple, the neck
  stands in it, and beyond it the planes are at their old distance. *That is 126's "while the corridor exists".*
- Tried: at rest 8.4 radii apart, 3.8 at the neck. **Steady down to b = 1.11,** round and with 1 to 3 lobes, if the pull
  stays at its place. Pull: 76 half pushes × a², 2e29 or 4e23 N. Cost: 4e-7 or 6e-10 E, and the pull's own weight. Rest
  gaps of 5 to 46 radii held too, with wider rings (`w/b3.py`, `b4.py`).
- *It mends one thing more:* one gap needn't fit the whole sky's READMEs, for each draws its own. *It doesn't mend
  these:* half a push each; one gravity (684, 685); always the same neighbour (693). The gap at rest still needs its
  holder, and the neck its edge.
- **The other way round fails** (computed). If the two rest close, as one plane, and are pushed apart at the neck, the
  neck slides off to one side: it wants the small gap.
- **So the least extra thing is a pull between the sheets that stays round the throat.** What gives it isn't known.
  Loose threads from sheet to sheet would pull, but they'd slide into the throat and be gone (deduced). *Not in it:*
  weight, the edge, how the dimple forms. *[Item 775, `PULL-775.md`: sharing alone gives no pull. The 76 is for a ring
  3.16 radii out; one at 1.7 to 2.2 needs 23 to 41. The pull has to be spread by a quarter of its distance or more, and
  whatever pulls is itself drawn inward. A throat 1.86 radii wide stands at that gap with no pull, against 162.]* *[Item
  781: M allows that throat. And "spread by a quarter" holds only if the pull reaches in to the waist itself. One that
  is nought there, a ring or a shell round the throat, lets the neck slide off sideways at every gap tried
  (`CHECK-EVEN-781.md`, 0.2).]*
## 2. GAP-769, claim by claim
| claim | verdict | why |
|---|---|---|
| sheet and turned self pull, ever more weakly | **with a condition** | lowest state of the strip; no charge or weight |
| the turned field does both jobs, one tuning | holds, exact | two unknowns, three asks; the gap comes out |
| it is steady, +8k/(ℓD) | holds, **and exact** | its 1.273 to 1.384 are mine too, and the alike rate (G1, G2) |
| the edge is cheap, hangs on, leaves the neck steady | holds | and lobes don't grow either (G5) |
| always there, as half a push isn't flat | **with a condition** | section 1 |

- **The theorem's ways out, tried.** *A twisted field:* the neck is a sphere times a line, with no ring in it, so nothing
  comes round it turned without an edge (exact). *A spinning kind, one hand at each sheet,* where an anomaly sits, pulls
  too (exact, G3). *A free value* slides back to alike. *Flux* on the neck thins as 1/r². *Charge:* a sheet with a charge
  per m³ isn't its own mirror, and like charges push. It takes 3e54 or 2e43 J/m³, and our sky would run off in 7e-15 or
  3e-9 s (G6). *Weight:* the strip bends by 1e-7 or less, too little to turn the sign unless the field is over 3,000 gaps
  long (estimate).
- **One whole turn** (exact as a shape; its edge an estimate). The sheet keeps one value, the outer bulk one rest place.
  The edge is a sphere where the angle has no value, in the strip by the throat. It stays if ln(gap/core) is over 2.5 to
  7, and pulls with some 1e-7 or 1e-10 of the wall. *The page has this turn for the heavy field only.*
- **Why the turned field is steady** (exact for one field, any law, any gap, weight in). Q: the shake of lengths ×
  stretch²; f′: the slope; p = 1/(stretch² f′²). Then rate² × ∫p Q²/stretch² = ∫(p Q′² + ⅔ f′² p Q²) + a square over the
  push at each sheet. It needs only that f′ is nowhere nought between the sheets.
- **The edge:** steady necks go on past "a half": at 1.24 of the wall's pull from b = 1.06, with a gap of 1.5 radii.
  Tube, lines and edge together, up to 4 lobes: none grows (tried at b = 1.25).
## 3. OPEN-NUMERICS-761
- **Holds, exact:** the still shape; a layer drawn back at 2a²/r³; th₁ + th₂ kept; the lean, e for each sin²th/cos th ×
  a² E each way (G11).
- **Holds, by my own equations and solver** (G9): 0.2536 + 1.8012i and 0.0307 a clock with open gates, and the table but
  for 0.2. *Its one-lobed row is the ripple that is unlike on the two sides.* **The two laws: wrong below 5°** (0.1).
- **O115 holds:** 1.20246, by my own flux law (4/3, exact) and sum; the data are READ (G13). **O118 holds:** 3,504 rows,
  1,744 shifts; 1,752 noughts are g and beyond, 8 are one-electron ions (G12).
- *Not run again:* the passages in time, the runs of O115 to O117, O004, O119, the ghost holder, 5 lobes and more.
## 4. Words to change
**GAP-769.md.** *0.3.* Old: "**The second plane must be there always and everywhere, not "while the corridor exists"
(126).** A lone sheet with half a push isn't flat: it falls in on itself after" New: "**The second plane must be there
always and everywhere. Its nearness needn't be (`CHECK-GAP-769.md`, 1).** A lone sheet with half a push isn't flat: it
bends in within 1.2 ℓ, and what is spread evenly on it falls in after". *0.5.* Take out "lobed shakes of tube and edge
together;". *1.* Old: "**steady**, nothing below nought" New: "**steady**, exact for one field". *2.* Old: "So whatever
fills the strip," New: "So whatever fills the strip, in its lowest state,". Old: "So the value must be locked to one of
two on a sheet." New: "So the value must be locked to one of two on a sheet, or be an angle that makes one whole turn in
the strip. Then the edge runs in the strip." *3.* Old: "to about a half of σa" New: "to more than the whole of σa (tried
to 1.24)". Add to (2): "Then the bulk above rests at +v and the bulk below at −v, and a thin skin spans the hole of the
tube."
**OPEN-NUMERICS-761.md.** *0.6 and 3.* Old: "33 th⁹", "0.13 th⁷" New: "33 th⁹ down to 5° and 2.0 th⁸ below", "0.13 th⁷
down to 6° and toward 45 th⁹ below". *Table,* two lobes at 40, 30, 25°: "0.054", "0.104", "0.063". Old: "the one-lobed
ripple decides" New: "the two-lobed ripple decides". *Last table:* 1.3 × 10⁻³, 6 × 10⁻⁴; −0.0053, −0.0022 E; 2 × 10⁻⁶, 3
× 10⁻⁷ E; 7 × 10¹⁹, 3 × 10²² clocks.

**For M, in plain words.** Two planes that are each whole, as we took ours to be, can't come near each other for a
corridor: they'd cut through each other, or lie too deep. But if ours is one half of a pair, the other half can lie
farther off and be drawn to us only at the corridor, only while it is open. What draws it, and keeps drawing round the
throat, isn't known.
