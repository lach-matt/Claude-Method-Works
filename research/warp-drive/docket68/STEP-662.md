# Can the step be derived, and is the strength one? (item 662)
*[Item 1033, which light is meant here. Its sums use: the separate field of 649 (no light; its source was never told).
Elsewhere the word means small weight. «the light field» is one that weighs little, no light. (`LIGHTKINDS-1033.md`)]*

M, 662, on the step from the balance point to our leak: "can it be derived, question for the cypher program perhaps".
On ℓ still being unknown: "at this current time". On the heavy field's strength being one: "only if all the math
supports it".

Carried as M-DERIVE-STEP, a question, and M-STRENGTH-IF, a ruling with a condition. Instruments: `lemmas/ell_step.py`
(Q0-Q7, selftest 7/7, mutants 3/3) and `cypher-step-2026-12-23/step_on_cypher.py`, which runs the cypher program. No
register row changes.

**In short.**
- **Not from what we have.** Our equations, solved exactly, give a step of zero, and so no dark energy at all. The
  cypher program agrees: it does not return the step.
- **The step and ℓ are one unknown, not two.** The dark energy is measured, so finding ℓ gives the step, and finding
  the step gives ℓ.
- **One more equation would fix both.** The natural one is our plane's thickness. Its size fits, if ℓ is about 12 to
  26 nm. But its exact number is not fixed, and in its simplest forms it has the wrong sign.
- **Strength one is allowed, but nothing in the math picks it out.** So your condition is not met, and I have not taken
  it as ruled.

## 1. Why the derived step is zero (computed)

The separate field has two numbers, its leak and its mass. There are two demands on it (654): every witness sees the
same dark energy, and nothing is left over. Two demands fix two numbers, and the answer is the balance point: a leak of
2.594 and a mass² of −2.736/ℓ².

I looked for something small that the balance might have missed. Our plane has a thickness, t, and that adds
corrections in powers of t/ℓ. I worked out the first of them. The two numbers shift by about 2 × t/ℓ, which is 5 parts
in 10¹⁵, and the balance is exact again. The same happens at every power, because the equations have the same form
(deduced).

So a step that is not zero needs a third thing to cause it. Nothing in the theorem does that now.

## 2. What the cypher program says

I gave it the equations as rows of powers, as at 648, and asked whether each quantity is fixed by the rest.

| Given | Is the step fixed? | What it says |
|---|---|---|
| what we have: the dark energy measured, and put down to the step | **no** | one direction is free: step and ℓ move together |
| and the heavy field's strength | **no** | the same direction is still free |
| what we have, and ℓ measured | **yes** | all five of its methods agree |
| what we have, the strength, and the step put down to our plane's thickness | not decided | no direction is free any more, but ℓ comes out only as a ninth power, and the program works in whole powers. On ℓ⁹ four of its five methods agree |

The free direction is an exact law the program found in the rows: **1·ℓ + 4·c₄ + 4·step = 0**, on the powers (c₄ is the
pure number ρℓ⁴ gives). In words, the step goes as ℓ⁴. So it is not two things unknown, but one.

This fits two of your rulings. At 201 our universe is defined by two numbers, σ and its offset. At 650 each universe
has its own leak. Then the step is part of what says which universe this is, and not something the bulk decides.

**How the step and ℓ are tied:**

| If ℓ is | the step is |
|---|---|
| 10.607 μm, the top of the window | 0.03 |
| 8.24 μm | 0.011 |
| 1 μm | 2.4 × 10⁻⁶ |
| 0.667 nm, the bottom | 5 × 10⁻¹⁹ |

## 3. The best candidate: our plane's thickness (computed)

If the step came from the thickness, it would be a pure number C times t/ℓ. Since 659 ties t to ℓ, the dark energy
would then go as 1/ℓ⁴·⁵, and the measured value would give ℓ:

| C | ℓ | heavy field's mass, at strength one |
|---|---|---|
| 1 | 12 nm | 260 TeV |
| 3 | 16 nm | 230 TeV |
| 10 | 21 nm | 200 TeV |
| 30 | 26 nm | 180 TeV |

All of these lie inside the window, with no tuning, and that is worth knowing. At 8.24 μm C would have to be 5 × 10¹²,
so for an ℓ of microns the thickness cannot be the cause.

**Then I calculated C, and it does not hold up:**
- Kept as simple as possible, C is −2.2, −2.3 or −3.3, by whether the leak, the mass or their ratio is held. The sign
  is wrong. Our universe would be pulled in, not pushed apart.
- The sign is not firm either. Whether ℓ is read from G or from the bulk's bend, and whether the leak is counted by the
  plane's thickness or by the heavy field's mass, differ by a few parts in t/ℓ. That is as big as the effect, and moves
  C to anywhere from −7.9 to +3.3.

So this is not a derivation. To make it one, something has to say exactly what the leak is, and why.

**Others I sized:** our universe's expansion is 10⁶⁰ times too small at 8.24 μm. The reach of the three other walls
would need an ℓ of 1 to 5 nm, and I did not take it further.

## 4. The heavy field's strength (computed; the cypher program)

| Does the math … | |
|---|---|
| allow a strength of one? | **Yes.** It lies between the floor and the ceiling for every ℓ in the window |
| contradict it anywhere? | **No.** The field's equations hold at any strength, and no leak and no row depends on it |
| single it out? | **No.** The program does not return the strength, even with ℓ known. It does once the heavy field's mass is known too |
| agree on what "one" is? | **No.** It depends on how the strength is counted |

The last line matters most. Set each of these to one, and see what 659's count gives:

| What is set to one | 659's strength | Mass at 8.24 μm |
|---|---|---|
| 659's own count, M³/f² | 1 | 10 TeV |
| the same, with one full turn counted as 2π | 1/4 | 7 TeV |
| the field's first interaction with itself | 1/4 | 7 TeV |
| the mass⁴ equal to our plane's push | 2 | 12 TeV |
| the thickness² equal to ℓ times our Planck length | 8.4 | 17 TeV |

Your paper's fourth premise, that no pure number is chosen, points to one, but only after someone has said how to count.
Item 380 of the record found the same earlier: a coefficient of one is itself a convention. So the math supports a
strength *near* one, 7 to 17 TeV here, but not one exactly. You asked for all of it, so the strength stays open.

## 5. What is open

- **ℓ**, unknown at this time, and the step with it.
- **What a third demand could be:** something that says what the leak is exactly. *[Item 663 (`FOURTH-663.md`): M
  proposes another field as the cause. An ordinary one is swallowed by the balance. A constant, four-index field is
  not, and its first step can be the dark energy.]* *[Item 664 (`LIGHT-664.md`): M rules that it is a light field. It
  sets how far our leak is from balance, and the step is there because it has not finished rolling.]*
  *[Item 665 (`LIGHTLAW-665.md`): with the light field's law the balance is exact at rest, and the step is how far we
  are from rest.]*
- **The heavy field's strength.** A measurement of its mass, with ℓ, would settle it.
- I set the heavy field's own quantum energy aside, as your law of 653 does for the plane's energy. If it were counted,
  the balance point itself would move (658: 2.15 in place of 2.58), but the count of demands would not.
