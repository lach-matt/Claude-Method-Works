# What the known particles do to our plane's own gravity (item 702, brief 3)
*[Item 1033, which light is meant here. Its sums use: light's unrest in empty space (needs no maker); magnetic lines
through the hole, tube or street (no light on its way; what puts and keeps them there isn't known). Elsewhere the word
means a ray or a cone at light's pace or light's strength, 1/137 with us. The page counts magnetic charges that a body
needs; what would bring them isn't told here. (`LIGHTKINDS-1033.md`)]*

Instrument: `lemmas/particle_part.py` (Q0-Q11, selftest 14/14, mutants 5/5), table `lemmas/data/particle_part.json`.
Nothing in the record is changed. One step is open, and it is marked.

**In short.**
- **The large figure, 5 × 10⁻³⁰ m, does not act on a hole.** It is a term that multiplies the bulk's own curvature,
  and around the record's hole that curvature is exactly zero. So "none" and "2.5 million" both go.
- **The lead's own step is half right.** Row B8 doesn't forbid that term. Row B5b very nearly does, and 660 does.
  But the term drops out for a different reason, the one above, which needs neither.
- **What is left is small at strength one.** The part that doesn't depend on the cut moves the thickness's
  −15 Planck lengths by about +10 percent, the same way as the thickness. I can stand behind −10 to +30 percent.
  *[Item 734 (`SMALL-734.md`, 2): the tube is worked. It is +18 percent, and 3 to 36 over the range of how firmly the
  particles are held.]*
- **Light adds nothing at all.** With 675's cos² law its three parts cancel exactly.
- **A body needs 24,000 to 26,500 charges** at 1.088 × 10²⁹ bits, and 14,700 to 16,200 at 2.5 × 10²⁸. The example
  README needs 0.65 to 0.73 and carries 1.
  *[Item 706: the second count is settled, so 14,700 to 16,200. The run on a tube got as far as two of its three
  momenta. The third asks for functions too small for the computer's numbers, so it was stopped, and the number is
  still owed.]*
  *[Item 734 (`SMALL-734.md`, 2): the number is in, by another way. A body needs 15,200 to 16,400 charges, 15,800 in
  the middle.]*
- **Open:** one more number, from a tube instead of a sphere, before the +10 percent is final. And how tightly the
  particles are held, which the record doesn't say.
  *[Item 734: the first is answered (−1/(96π²), computed). The second is open.]*

## 2. Where the large figure comes from (computed; READ)

The 0.060 is 1/(3π^1.5). It is the standard one-loop term of a spin-½ field whose mass follows the heavy field,
counted down to l₅: (cut/96π^2.5) × m(y)² × R₅. **R₅ is the bulk's curvature, not our plane's.** On a plane with
thickness there is nothing else it could be: the bulk's laws are local, and the plane is only a place where the heavy
field changes. Published work on thick planes writes it the same way, as a "dielectric constant" for gravity that
varies across the plane (READ, hep-th/0304148). Another paper cuts the plane's own waves off "at the scale of the
inverse thickness" (READ, 1309.3090), which is the lead's l₅ → t.

Counting down to l₅ gives three kinds of term, and no others:
- changes to the heavy field's own law. They only reset σ and t, which the record takes from ℓ and the field's mass;
- m² R₅, the large figure;
- changes to the bulk's own constants. B8 covers those.

## 3. Why it doesn't act on a hole (computed, exact)

The record's hole has R₅ = 0 at every point (254; computed again here). A term f(φ) R₅ then adds exactly nothing to
the plane's action, wherever the plane sits in the hole's field. So it neither holds the hole nor pushes it.

A term in the plane's own curvature R₄ is different. R₄ is zero when the plane cuts the hole at its equator and
2 cot²θ/r² when it doesn't. That is 672's hold. The two kinds of term differ by the plane's bend, and only the bend
is felt.

Inside the plane's thickness R₅ isn't zero. There the term changes the heavy field's own law by 7 parts in 10¹¹,
with all 97 counted one way.

## 4. Do the rows forbid it? (computed; deduced)

- **B8, no.** B8 rests on the one light cone (328). A term f(φ) R₅ is Einstein's law again after a change of scale at
  each point, and that keeps every cone. So the lead's step fails as worded.
- **B5b, nearly.** With such a term of strength ξ, the null energy at the middle of the plane is (1 − 2ξ) times
  B5b's square (exact), and far out it has the sign of ξ. So B5b allows 0 ≤ ξ ≤ ½ only. The recorded figure asks for
  ξ of about 5,000.
- **660, yes.** M gave the plane "row B5b's equations", and those have ξ = 0. That is a ruling, not a proof (441).

Section 3 holds whichever of these one accepts.

## 5. The part that doesn't depend on the cut (computed, one loop)

I bent the plane into a bubble of radius a in flat space, where R₅ = 0 and only the bend counts. Its action is
(8π²/3)(s₀ a⁴ + s₂ a² + …). s₀ is the field's share of the plane's push, and r_c = −κ² s₂/6. In five dimensions one
loop has no logarithm, so once the powers of the cut are gone nothing is left to choose.

| One field | s₀ (ħc/t⁴) | s₂ (ħc/t²) |
|---|---|---|
| spin ½, bulk mass ½ of the heavy field's | −0.0006 | −0.0035 |
| spin ½, ¾ | −0.0003 | +0.0032 |
| **spin ½, equal** | **+0.0042 = 1/24π²** | **+0.0434** |
| spin ½, 1½ | +0.057 | +0.45 |
| spin ½, 2 | +0.27 | +2.0 |
| spin ½, 3 | +2.2 | +16 |
| the heavy field's own ripple | −0.0021 | −0.0245 |
| light, cos² law | 0 | 0 |

**Light.** Its first part is 1 at every angular momentum and every radius (to 10⁻¹³), and the other part cancels its
ghosts. I didn't expect that, and I checked it at several points. One caution: under the cos² law light's strength
goes to zero in the bulk, so one loop isn't to be trusted far from the plane.

**Three controls from the same code.**
- A field that feels the plane only weakly must give the thickness's own law, s₂/s₀ = 6⟨y²⟩ = π²/2. It gives
  4.9366 against 4.9348.
- The classical bubble, by the same fit: π²/2 for the heavy field, (π² − 6)/2 for Carter and Gregory's wall, and
  with 673's numbers −15.2 Planck lengths.
- A tightly held spin-½ field must approach a known local energy. At three times the heavy field's mass the code
  gives 0.95 and 0.97 of it.

## 6. The sum (computed; assumed where marked)

With the plane's push and t held fixed, r_c = (the thickness's) × (1 + d), d = g Σ(s₂/π² − s₀/2), g the heavy field's
strength.

| 45 spin-½ fields, all held alike (assumed) | d at strength one | their share of the push |
|---|---|---|
| bulk mass ½ | −0.002 | −0.014 |
| ¾ | +0.020 | −0.006 |
| **equal to the heavy field's** | **+0.10** | **+0.10** |
| 1.2 | +0.26 | +0.31 |
| 1½ | +0.8 | +1.3 |
| 2 | +3.2 | +6.2 |

- In metres at strength one: −2.5 × 10⁻³⁵ m at equal mass. The lead guessed 4 × 10⁻³⁵, either sign.
- The heavy field's ripple adds −0.0014. The Higgs is left out, because its law isn't in the record. Four ripples
  would be −0.006.
- **Past a bulk mass of about 1.2, or a strength of about 3, the particles' loops are most of the plane's push.** Then
  our plane isn't "made by the heavy field" in any plain sense, and this sum means nothing. The record's ceiling for
  the strength (659) counted the heavy field's own ripples only. With 45 fields held at equal mass it is far lower.
  That is a finding for the board to look at.
- d grows with g. At the heavy field's floor it is nothing. At g = 3 it is +0.3.

**Why the sign is safe whatever d is.** Every part, the field's and the loops', is an energy lying at some depth in
the plane, and r_c is minus the sum of energy times depth squared. It can only turn positive if the loops take away
more push than the field supplies.

## 7. The charges (computed on 684's own functions)

| d | body, 1.088 × 10²⁹ bits | body, 2.5 × 10²⁸ bits | example README, 2.74 × 10¹⁵ |
|---|---|---|---|
| −0.1 | 24,000 | 14,700 | 0.65 |
| 0, thickness alone | 24,700 | 15,100 | 0.67 |
| +0.10 | 25,300 | 15,500 | 0.69 |
| +0.26 | 26,300 | 16,100 | 0.72 |
| +0.3 | 26,500 | 16,200 | 0.73 |
| *the recorded term, if it acted: either sign* | *2.5 million, or none* | | |

- With no own part at all a body needs 17,200. At the heavy field's floor it needs 93,000, as before.
- Over the window for ℓ, at strength one, for d from its least to its most: 24,700 to 26,300 at 10.607 μm; 25,200 to
  26,800 at 8.24 μm; 31,000 to 32,300 at 1 μm; 45,500 to 46,400 at 50 nm; 87,900 to 88,400 at 0.667 nm.
- A body's hole is held with nothing added below 45 to 46 nm, whatever d is in this range. 684 had about 50.
  *[Item 823 (`lemmas/own_part_823.py`), a correction: our plane's own part of gravity was taken here to shrink with
  ℓ. By 659's law it is the same 15 Planck lengths at every ℓ. At 10.607 μm nothing changes. Below that the charges
  are more: with the bulk's bend counted a body of 2.5 × 10²⁸ bits asks for 15,800 at 8.24 μm, 22,400 at 1 μm, 31,000
  at 121 nm, 34,600 at 50 nm, 30,000 at 10 nm, and none below 6 nm.]*
- The example's hole is narrower than our plane is thick, so r_c is a rough guide there (672 K10).

## 8. What is assumed

Each known spin-½ particle is one field in the bulk, held by the heavy field, all with the same bulk mass. The
forces follow 675's law. One loop only. t is the heavy field's ħ/Mc, as in 673.

## 9. What is not shown

- **The tube.** A sphere's mean bend isn't zero, so s₂ mixes two bend terms. A hole feels one of them. For the
  thickness, and for any energy that sits locally, the two are equal and opposite, and nothing changes. All three
  controls are of that kind. For a loop at equal mass they need not be, and the second number has to come from a
  tube. A solver for it was written and passed its first checks. The run isn't done, and the solver isn't in the
  record. This is why I give −0.1 to +0.3 and not +0.10.
- How tightly the particles are held. Above 1.2 the answer isn't small.
- Anything at strengths above about 3.

## 10. What changes in the record

Nothing is changed by me. For the board:
- 673's "at most 5 × 10⁻³⁰ m, sign not known" and 684's rows "2.5 million" and "none" can go. The term they rest
  on doesn't act on a hole.
- 684's 25,000 stands, as 24,000 to 26,500. A10's "both fail if the particles' part is as bad as it can be" goes too.
- The nine row drafts that waited on the sign can be finished on "about 25,000", with the tube marked as owed.
