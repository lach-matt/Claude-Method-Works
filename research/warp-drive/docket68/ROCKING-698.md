# Does a large hole stay on our plane? (item 698)
*[Item 908: the bulk is all motion at once and never at rest. Where this page says that the whole is still, at rest or
never changes, it means all motion at once, with no before and after.]*

M, 698: "Yes please", to the board's question whether to work on O3 next, the last row that needs an argument. O3 says
that the corridor survives its hold at the large end, whatever disturbs it.

Instruments: `lemmas/odd_motion.py` (10 checks, 3 mutants) and `lemmas/brane_modes.py` (the solver, 3 checks, 2
mutants). Five agents worked beside me: one read the record, one read published work, one worked the physics without
seeing my results, one wrote its own code for the same numbers, and one tried to break the argument. **The register
itself has not been changed.**

## 1. In short

- **It stays.** Push a large hole a little off our plane and it comes back. That goes for every hole above about 4.5 ×
  10³¹ bits at the largest ℓ. Below that our plane's thickness wins, and the charges hold the hole, as 684 and 697
  found.
- **What was missing.** Published work had checked only disturbances that are the same on both sides of our plane. A
  hole moving off our plane is the opposite kind: what one side gains, the other loses.
- **What settles it.** I looked for an opposite disturbance that grows, on a hole about as wide as ℓ, and none fits.
  Then I looked for one that stays put, since that is where growth would have to begin. There is none at any size from
  0.1 to 20 ℓ. For still larger holes there is a published result.
- **Rows:** O3 stands with a new argument, and WRITE gets the argument it lacked. **92 stand, none needs an argument,
  and 3 don't hold as worded** (B4a, B5a and B6).
- **Not settled:** how hard a large hole can be knocked before it no longer comes back.

## 2. Two kinds of disturbance

At 684 you set the same bulk on both sides of our plane. Then every small disturbance splits into two parts that never
mix (computed, exact):

| | alike on both sides | opposite on the two sides |
|---|---|---|
| what it is | both sides do the same | what one side gains the other loses |
| our plane's own shape | changes | does not change at first order |
| example | an ordinary gravity wave | a hole moving off our plane |
| published for large holes | yes, for round ones | no |

The opposite part is close to your 671, gravity in on one side and out on the other, like a breath. That link is my
reading.

## 3. What was found

**Growth can only be steady (computed, exact at first order).** A disturbance has energy of motion and energy of
position. On our side of our plane the energy of motion is never below nothing, because of the way our plane bends in
our bulk. So a disturbance can rock, die away, or grow steadily. It can't rock and grow at once. Outside a round wall
the bend has the other sign, and there published work does find runaways (READ, 1504.07580).

**Nothing grows on a hole 1.13 ℓ wide (computed).** I put steady growth into the solver at one rate after another and
looked for a disturbance that fits. A fit would be a number at 0.

| Rate, in the hole's own steps | 0 | ½ | 1 | 1½ | 2 | 2½ | 3 |
|---|---|---|---|---|---|---|---|
| lowest number | 3.0 | 5.1 | 4.2 | 3.8 | 4.3 | 5.8 | 6.1 |

The same at 0.36 and 4.1 ℓ: 4.7 or more at 1, 2 and 3 steps.

**And none stays put at any size (computed).** If you change the hole's size, growth can only begin at a size where
some disturbance stays put. That would again be a number at 0.

| Hole's radius on our plane, in ℓ | 0.20 | 0.36 | 0.64 | 1.13 | 2.10 | 4.07 | 8.12 |
|---|---|---|---|---|---|---|---|
| round | 3.09 | 3.01 | 3.00 | 3.00 | 3.00 | 3.00 | 3.01 |
| one lobe | 5.39 | 4.84 | 4.58 | 4.41 | 4.35 | 4.29 | 4.26 |
| two lobes | 5.22 | 4.76 | 4.53 | 4.38 | 4.33 | 4.27 | 4.24 |

The second code, written apart from mine, has the round ones from 0.107 to 20 ℓ: 2.94 to 3.00.

**Why it is 3 at every size (exact, AGENT, checked by me).** One disturbance has the number 3 exactly in any bulk of
ours, whatever hole is in it. The hole's own lowest one is almost that. For a small hole it is the hole moving off our
plane.

**Beyond 20 ℓ (READ, 1104.4489).** For a very large hole with our plane's shape held fixed: "our solution cannot have
negative modes which respect the static axisymmetry". That is for round ones. They add that they did not follow motion
in time.

**A small hole (estimate).** From a tenth of ℓ down, on a plane taken as thin, it comes back in about 2ℓ/c without
rocking. The hold behind that is 684's, 1 in the units of the check (item 887; 1.07 at 684). The second code reads it
off whole holes that lean between slightly unlike bulks: 1.20 at 0.107 ℓ and 1.10 at 0.057 ℓ; *item 887: that lean also
holds a change of size, and with it taken out the hold is 1.* The agent that hadn't seen 684 also found it.

**The part that is alike on both sides.** Published work covers the round ones. I computed those with one and two
lobes at six sizes up to 4.1 ℓ, and none runs away either.

## 4. The rows

The register has not been changed.

| Row | Was | Now | Why |
|---|---|---|---|
| O3 | needs an argument | **stands, new argument** | section 3 |
| WRITE | stands | **stands, new argument** | 684 passed it on a check at rest that wasn't enough for O3. It has the same argument now |
| O3g | stands | stands, a word to add | "and motion opposite on the two sides (odd_motion)". It now has a computation behind it |
| GMID | stands | stands, a word to add | the same, for the sizes in between that a hole shrinks through |
| SETTLE | stands | stands, a word to add | it starts from a formation alike on both sides, which leaves no opposite part to settle |

G1, O3gs, G0s, Z1q, H2tu, I3, CLOSE and E1u touch the same motion and keep their verdicts.

**92 rows stand, none needs an argument, 3 don't hold as worded** (B4a, B5a and B6).

## 5. Corrected

- **WRITE at 684.** I let it stand on the same check at rest that held O3 back. That was not consistent.
- **ROWS-684 said** that the published stability "covers all motion alike on both sides". It covers the round part
  only.
- **`pair_hole.py` H6** says that no disturbance of the held hole stays put. It took that from the family of holes
  having no turning point. It is computed now for like sides.

## 6. Tested against your rulings

- **141,** planes static relative to each other: that is about two planes. A hole rocking a little about ours doesn't
  touch it.
- **164, 334 and 336,** the hold lasts the hole's life: a hole shrinks through all these sizes in its life, and none
  lets it slip by itself. At the largest ℓ its own heat still throws it off below 4.5 × 10³¹ bits, which is why it
  takes its charges (684, 697). That has not changed.
- **671,** gravity as a breath, and **685,** stillness belongs to the whole: the opposite part is that kind of motion.
- **684:** all of this needs the same bulk on both sides. With unlike sides a small hole slides off, as 671 found.

## 7. What is open

- **A hard knock.** All of this is for small pushes. By an estimate, throwing a large hole off takes energy of the
  order of the hole's own.
- **Motion in time was not followed.** I tried, and that solver failed its own test on a hole known to be stable, so I
  don't use it. Section 3 stands in its place.
- **Deduced, not computed:** rates between the half steps and above 3, and more lobes than four. The numbers rise
  there, and very fine shapes see an empty plane, where nothing grows (1504.07580, eq. 4.13; my check agrees).
- **No one has published this** for a hole larger than ℓ, for or against, as far as two searches could find.

## 8. Sources

- READ by me: Figueras, Lucietti and Wiseman 2011 (1104.4489), section 4.4 and the discussion; Figueras and Wiseman
  2011 (1105.2558), which argues in the same way for round ones that are alike on both sides; Andrade, Kelly, Marolf
  and Santos 2015 (1504.07580), sections 2.3 to 5: flat planes in this bulk are stable from both sides, and round
  walls are not from outside.
- READ by an agent: Prabhu and Wald 2015 (1501.02522), that the energy of motion round a hole is never below nothing
  when there is no plane; Flachi, Pujolàs, Sasaki and Tanaka 2006 (hep-th/0604139), small holes on a plane without
  weight; Wang and Choptuik 2016 (1604.04832), holes that form and settle with the mirror imposed.
