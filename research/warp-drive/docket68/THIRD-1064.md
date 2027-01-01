# Where can a third state across a plane lie? Built in numbers and run (item 1064)
Second reader: `CHECK-THIRD-1064.md`; its corrections are worked in. *[The board's own page, 2027-01-01.]*
`lemmas/third_1064.py` (own code, t01 to t10; 10 broken copies caught; 10 s); second road `lemmas/check_third_1064.py`
(c01 to
c14; 14 caught). Builds on `TWOSTATES-1062.md`. **Words.** *Plane*: a turn of a field from one side to the other. *Grip,
a*: matter's weight far off the plane times the plane's half thickness, a pure number. *Second, third*: the first and
the
next state across that has a weight; the lowest weighs nothing. *Lost*: over the weight that matter has far off the
plane, the *edge*. *Ratio*: the third's weight over the second's.

**The answer.** *Yes, a third can lie under 1.41 times the second; in the plain plane it always does.* The board had
told
M the forecast the wrong way round. **The 1.41 belongs to the plain plane only:** the ratio goes by the plane's shape
and
may be anything from just over 1 to just under 2. **But 2 is a real bound, and proved:** for any plane of a field that
only grows, the third weighs less than twice the second. And *by twice the second's weight either a third has come or
matter is lost.* If neither happens, no such plane is there.
## What was built
A hill, the energy of a field by its value; from it the field's turn, ds = dF/√(2V); matter tied to the field, heavy as
a × field; its states across, as the singular values of ∂ + M on a grid (so the weightless one is nought exactly). Two
grids and two boxes agree to 1 in 1,000 for the one shape tried (t10); the second road has the same numbers without a
grid. The plain plane gives back the known ladder √(n(2a − n)) (t01, t03, c01).
## What came out
| plane | ratio where a third first comes in | greatest | at strong grip | check |
|---|---|---|---|---|
| plain: a fourth-power hill, field tanh | 1.155 (a = 2; exact) | under 1.414 | 1.414 | t02, c06 |
| sine hill | 1.13 | under 1.414 | 1.414 | t04, c06 |
| steep walls, flat top (1 − F⁸)² | 1.29 | 1.414 | 1.414 | t04, c06 |
| sixth power, soft middle | 1.34 | 1.49 | 1.414 | t04, c06, c07 |
| sixth power, very soft middle | 1.56 | 1.71 | 1.414 | t04, c06, c07 |
| dead middle: field nought over a stretch, then hard over | 1.84 | goes to 2 | – | t05, c05 |
| three layers: a great turn in the middle (half the climb), two lesser ones outside | – | goes to 1 (1.10, 1.05, 1.03 for layers 1, 1.5, 2 apart) | – | t06, c08 |
| 3,000 drawn by lot, fields that only grow; 2,549 had a third under 0.97 of the edge | 1.004 to 1.996; half of them under 1.41 | – | – | t07 |

*With two states only,* matter is lost from 1 to 1.155 times the second on (plain plane; exact, t08); for other shapes
under 2 (exact), the latest seen 1.84 with like sides, 1.92 with unlike ones (c05).
## Why never over 2
The states that weigh are those of −v″ + (M² + M′)v = E²v, and M² + M′ is nowhere under nought if M only grows. Let v be
the second's wave, k its weight, tan t = k v/v′. Then t′ = k − (M² + M′) sin²t / k. For a state of weight 2k the same
angle runs by T′ = 2k − (M² + M′) sin²T / 2k. As sin²2t ≤ 4 sin²t, 2t never gets ahead of T. When t has made its half
turn, T has made a whole one: a state is there under 2k. ∎ The same with n for 2. In print for a closed stretch (READ,
1703.02373, p. 2). One field with a hill always grows, for F′ = √(2V); so this holds for every hill, if matter's weight
grows with the field. Unlike far ends are allowed.
## What goes against it
1. **If the field goes back through nought, be it by a hair, there's no bound** (by 5 in 100 of its climb: 90 times, if
   the stretch is long; c09). That takes two fields, or a tie that doesn't grow with the field. If it goes back more
   slowly than its own square, the bound holds (exact).
2. One way only, no gravity (it moves the ratio by some 5e-14; 7e-16; c14). With a second wall, a further state
   may lie at any weight, for that wall has its own ladder; so one weight alone tells no shape.
3. It is a model in numbers. Nobody has seen a second state.
## What it's good for
The ratio is one reading of the plane's shape as matter feels it: under 1.155 the plain plane is out, over 1.41 too.
Next
to 1 it takes layers. Over 1.41 it takes a soft or dead middle, if the two sides are alike (seen); a lopsided plane gets
to 1.48 without (c13). *The hill doesn't follow from it alone:* a sine hill with matter at half the angle has the very
same states as the fourth power (exact, c12).

*A forecast that could fail:* if a second copy of one kind is found, both hands, then by twice its weight there's a
third, or hard knocks lose matter out of our sky. If neither comes, or the third lies at twice or more, no single plane
of a field that only grows holds them.

**For M, in plain words.** Yes, it can happen. A third state can lie under 1.41 times the second, and in the plainest
plane it always does. The board had told you that the wrong way round. What would speak against the picture is something
else, and it's now proved: for any plane made by one field, the third is always lighter than twice the second. So by
twice the second's weight a third must show up, or matter must start to get lost. If neither comes, the picture is
wrong.
Between one and two, the third's place tells something about the plane's shape, though not all. With several fields
there
may be no such limit. It's a model in numbers, and nobody has seen a second state yet.
