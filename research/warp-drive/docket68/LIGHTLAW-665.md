# The light field's law (item 665)
*[Item 1033, which light is meant here. Its sums use: 664's field of next to no weight, called «the light field» (no
light; its law is the board's choice, and nobody has seen it, unless dark energy is it). Elsewhere the word means small
weight or light's strength, 1/137 with us. (`LIGHTKINDS-1033.md`)]*

M, 665: "Yes, work out the light field's law. That will help to explanation the weakness of the field, and put us on a
path for ℓ".

Carried as M-LIGHT-LAW, a direction with two aims. During the work you also allowed additional agents inside this
session (666, M-AGENTS-IN-SESSION), and I used one to check the main claims separately. Instrument: `lemmas/ell_law.py`
(J0-J9, selftest 9/9, mutants 2/2). No register row changes.

**In short.**
- **I found a law that does it, in closed form.** It is one I chose, and that it rests at nought is put in (654). The
  light field is an angle, as the heavy field is. It is shared by equal copies of the separate field, each one a step
  further round the turn.
- **There must be at least five copies.** With four or fewer, the light field would drag our plane's own energy with
  it and could not be light.
- **That explains the weakness.** Each copy's leak swings strongly, but the copies nearly cancel. What is left is
  small by itself, with no small number put in. This holds if the copies are exactly equal and nothing else moves the
  light field, which is not shown (section 7).
- **It opens a path to ℓ.** Each number of copies has a longest possible ℓ: 13.9 μm for five, 8.8 for six, 6.4 for
  seven, 5.0 for eight.
- **It changes the far future I gave at 664.** The light field does not fall below zero. It swings, pushing and pulling
  in turn.

## 1. What the law has to do (computed; deduced)

At 664 I said the light field must move the leak and the separate field's mass together. **That is not enough.**

Our plane has energy of its own, far larger than the dark energy, and the leak is part of it. A light field that moves
a leak moves that energy as well. It would then be driven about 10⁴³ times harder than what we see, and would
not be light at all. Your law of 653 balances our plane's energy as a fixed amount. It can't also balance
an amount that changes as the light field moves.

So the law has to leave our plane's own energy exactly alone, whatever the light field does.

## 2. The law (computed, exact)

Take the separate field in N equal copies. The light field is an angle θ that they share, each copy one Nth of a turn
from the next:

**leak of copy k = b + A cos(θ + 2πk/N)**

Everything else in the separate field's law stays as at 661. The light field acts only where the heavy field is turning,
which is on our plane.

**Why five.** The leak enters our plane's energy as itself, its square, its cube and its fourth power, and no higher.
Added up over N equal steps of a turn, a power below N doesn't notice the angle. So five copies are the least that work.
I checked all four on the computed plane:

| Copies | First | Second | Third | Fourth |
|---|---|---|---|---|
| 1 | moves | moves | moves | moves |
| 4 | still | still | still | **moves** |
| 5 | still | still | still | still |
| 6 | still | still | still | still |

The fourth is also what makes two witnesses disagree (654). So with five or more copies every witness sees the same dark
energy, automatically. 664's extra condition is gone.

**The energy that is left.** With S(x) = x K₍ν₋₁₎(x)/K₍ν₎(x) + ν − 2, X = (S + b)/A, T_N the Chebyshev polynomial, and
ϑ = Nθ the angle counted from rest:

**V = (ħc/16π²ℓ⁴) ∫ x³ ln[(T_N(X) − cos ϑ)/(T_N(X) − 1)] dx**

- It is zero at rest, and above zero everywhere else.
- It does not depend on what our plane is like inside.
- To better than 1 percent it is a single wave, (1 − cos ϑ)/2, as in the heavy field's law.

So the two are a pair in form as well. The heavy field is a closed angle that turns once through space. The light
field is a closed angle that turns in time.

## 3. Why it is weak (computed; READ)

| Copies | Swing of each leak, at most | What is left over, at most |
|---|---|---|
| 5 | 1.15 | 0.099 |
| 6 | 1.13 | 0.016 |
| 7 | 1.12 | 0.0045 |
| 8 | 1.11 | 0.0017 |

The copies pull against each other. The more there are, the more nearly they cancel, and each one more divides what is
left by about 3 to 6. For comparison, the dark energy needs 0.012 at ℓ = 8.24 μm.

This way of making a field light is known. Hook found it in 2018 (READ, arXiv:1802.10093, abstract): a symmetry
"realized as a shift symmetry on the scalar and as an exchange symmetry on the particles". Di Luzio and others call the
resulting mass "exponentially suppressed" (READ, arXiv:2102.00012, abstract).

## 4. The path to ℓ (computed)

The dark energy is measured, so the law gives ℓ:

**ℓ = 88.1 μm × (D (1 − cos ϑ) / 32π²)^(1/4)**, with D the greatest height in section 3's last column.

**Each N has a longest ℓ.** The swing can't grow without end. It stops where one copy would be as open to our plane as
gravity is, and past that the copy is unstable.

| Copies | Longest ℓ |
|---|---|
| 5 | 13.9 μm, so the window's top, 10.6, still rules |
| 6 | 8.8 μm |
| 7 | 6.4 μm |
| 8 | 5.0 μm |
| 16 | 1.6 μm |

What this gives:
- **If ℓ is ever measured above 8.8 μm, there are exactly five copies.**
  *[Item 667 (`COPIES-667.md`), a correction: only if each leak is carried once.]*
- **ℓ is not sensitive to details.** It goes as a fourth root. Knowing D to a factor of 2 gives ℓ to 19 percent.
- **For five copies, with the light field a quarter turn from rest:**

| ℓ | Mean leak | Swing |
|---|---|---|
| 6.0 μm | 2.53 | 0.75 |
| 8.24 μm | 2.31 | 0.92 |
| 10.6 μm | 2.19 | 1.09 |

So an ordinary swing, 0.75 to 1.1, covers the upper part of the window. ℓ no longer needs a small number to explain it.

There is a second solution for each N with a smaller mean leak. Its longest ℓ is shorter: 8.8 μm for five copies and
5.1 for six.

## 5. What the light field does (computed)

It swings about its rest. For a slope of 1 today, a quarter turn out:
- its mass is about 2 × 10⁻³³ eV, close to our expansion rate (664 had 3 × 10⁻³⁴);
- w is −0.87 now, the same as at 664;
- it pushes for about 16 billion years more;
- then it pulls until about 41 billion years from now, and then it pushes again.

**On your two conditions:** its energy is never below zero, so it always keeps the weak one. It breaks the strong one
near each turning point and keeps it in between. That is "a wave or field moving between the push and pull" (643),
more closely than 664 had it.

**Corrected from 664:** I said its height would pass zero, and that our universe would stop growing in 28 billion
years. That came from carrying a single leak past its balance. With the law, the balance is where the light field
rests, and our universe never stops growing.

## 6. What it changes

- **The separate field** would come in at least five equal copies. That is new, and yours to rule on.
- **The step of 662** is now this: the balance holds exactly at rest, and we are not at rest.
- **Your rulings of 649, 650 and 657 stand.** The dark energy comes through the separate field's leaks, and each
  universe has its own value.
- **G does not change,** because our plane's own energy doesn't.
- **The rows.** None changes. A small hole's life was to be 0.4 percent shorter for one separate field (654). For five
  it would be up to about 2 percent.

## 7. What the law rests on (computed; checked separately)

You allowed agents at 666, so I asked one to try to break the law with its own calculation, not mine. It confirmed the
five-copy rule, the closed form and the numbers. It also found conditions I had not stated. The field is light only if
all of these hold:

| Condition | If it fails |
|---|---|
| The copies are exactly equal, by a true symmetry | our plane's energy feels the light field again. A 1 percent mismatch in one copy is already far too much |
| Each leak follows one single wave, as the heavy field's law does | a second wave needs nine copies, not five |
| Nothing else in the bulk moves the light field | a direct term in our plane's push would drag it. The copies do not forbid one, and gravity is often expected to make one. This is the strongest objection |
| The separate field feels the heavy one no more strongly than gravity would | the leaks would be far larger than one. In the law as we have it a leak b is b/3 of gravity's own strength (exact), so this one fits |

So the law explains the weakness **given** such a symmetry. *[995: it mustn't move light's own strength by more than
2e-8 a reduced Planck unit, or clocks would drift (READ, 2301.03433; at w = −0.87); two metals ask under 3e-5, whatever
w is.]* Whether the bulk has it is not shown.

*[Item 667 (`COPIES-667.md`): the bulk's symmetries are now identified. They forbid every direct push up to the fifth
power, and allow the sixth.]*

The agent also noted that at the very end of the swing one copy has no mass on our plane, and the light field's motion
could then make particles. An ordinary swing avoids that.

## 8. What is open

- **The number of copies.** Five is the least, and gravity has five parts, so one copy for each part would be natural.
  I have not derived that.
  *[Item 667: it can't be so. The bulk's symmetries never repeat after five steps, and gravity's parts cycle only by
  turning our own space. The bulk gives three, or six if our plane's two sides are alike and separate.]*
- **The swing A.** If the most open copy were exactly as open as gravity, the swing would be fixed too.
- **Where the light field is now,** and its reach. To be rolling this slowly it needs a reach of about one Planck unit
  or more for each cycle, unless it started close to its highest point.
- **The heavy field's strength,** and the spin of the separate and light fields, as before.
