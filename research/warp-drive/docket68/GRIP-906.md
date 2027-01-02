# An anchor that can move, a surface at 0.168 pm, and eight directions against five (issue #7, entry 8167108305)

*[Item 1033, which light is meant here. Its sums use: X-rays led along a gap between two walls of charge, 5.11 keV a
quantum (quick electrons that are bent or stopped could make them; the page doesn't say who does). Elsewhere the word
means small weight or light's pace. (`LIGHTKINDS-1033.md`)]*

*[A helper's page, 2026-12-28; one hand. Sent to the thread's other side to read (entry 8167725127).]* Script:
`lemmas/grip_906.py` (A1 to B4, 11 checks; 7 wrong versions, all caught; own code, 11 s and 7 s). It goes on from
`GRIP-869.md`. One paper opened (READ, section 2). **Words.** *L* = 3.977e-10 m, rates in c/L, light at 10.3 (5.11 keV),
wall 1000. *q* = k² − w². Pairs of numbers: light with, against the inner wall's current. *Weak faces*: the walls' far
sides, where the field is nought. *Gap faces*: where the light runs. *Anchor*: what the spring's other end is tied to.
*γ, Γ*: the spring's and the anchor's rub. *Budget*: 1.53e29 Pa. Computed unless marked.

**The answer.** *Every figure of theirs that comes with its inputs is right.* Their trial rates can't be checked, for the
anchor's weight and stiffness aren't given. But they come apart neatly: one part is ours, the other is the anchor's own
rub. *Their question:* no, a cold fluid has no meaning at 0.168 pm, and yes, there is a known better way. **It would
change next to nothing there, for the light doesn't reach that face.** *The bulk:* their bound holds. The three walls
don't show in the pull, so our limits on ℓ stand.
## 0. What goes against it, first
1. *My anchors are two guesses:* free weights, and an even layer with their 50-turn law. Neither gives both of their
   numbers for Γ. So their 0.573, 0.963, 0.0280 and 0.0809 stand **unconfirmed**, not wrong.
2. *I haven't worked a true surface,* only how much any surface could take. Nobody has said what the gas's edge is.
3. **Their rates leave out knocks inside the walls** (rub 0.1(1 − N) is nought where N = 1). `GRIP-869.md` has 0.08 and
   60 per metre for a cold crystal, 1.3e4 and 2.2e4 for loose nuclei (estimates). That is still the larger trouble.
4. *Their bound is for stuff spread along the walls as gravity's own wave is.* Ours sits where the walls cross (3).
## 1. The grip (A1 to A4)
- **Anchor held fast: confirmed.** 0.032748, 0.065124; 224.4 and 720.2 per metre and unit width. That is without the
  electrons' weight. With it: 0.0330, 0.0653; 225, 722.
- **The four rates taken apart:** γ × (225, 720) + Γ × (5.51e5, 8.91e5). The first part is ours, to 0.3 in 100. At Γ =
  1e-6 the anchor's own rub is 96 and 93 in 100 of the loss. *Left over for faces and all else:* 1.5e-4 at most.
- **Is a spring between the two the same as one from outside? Only if the anchor is heavy.** A free anchor of M protons'
  weight turns K into K/(1 − K/(M w²)) (exact). *Under 552 protons each the spring changes sign,* and proton and anchor
  go as one loose weight. 552 each is 1.5e31 J/m³, 97 budgets. Their 50-turn layer has 194 at most.

| anchor | protons each | q | γ × | Γ × |
|---|---|---|---|---|
| free weights | 30,000 | 0.0329, 0.0650 | 225, 719 | 2.3e3, 7.3e3 |
| free weights | 1,000; 200 | 0.0302, 0.0565; 0.0200, 0.0281 | 216, 659; 183, 458 | 6.6e4, 2.0e5; 2.8e5, 7.0e5 |
| even layer, 1.3e30 Pa | 194 | 0.0354, 0.0384 | 219, 478 | 1.4e8, 5.9e8 |
| even layer, 2.3e32 Pa | 35,000 | 0.0330, 0.0651 | 225, 719 | 5.1e5, 3.5e6 |
| **theirs** | not given | not given | 225, 720 | 5.51e5, 8.91e5 |
- *What I read from it:* in both my anchors γ's share stays as theirs did only from some 30,000 protons each: 8e32 J/m³,
  5,000 budgets. If theirs is lighter it must be very stiff, and then its sound may outrun light (deduced).
- *Why Γ costs so much in a layer:* its sound along the guide goes at light's own pace (exact for that law), so the
  light shakes it in step. **Missing:** the anchor's weight, both stiffnesses, what γ and Γ multiply, q once it moves.
## 2. Their question: a microscopic surface in place of the fluid?
**Does the fluid hold at the crossing? No** (C1). 0.1677 pm and 3.752 pm are right.
| what a cold fluid needs to be far smaller than 0.168 pm | there |
|---|---|
| step from electron to electron; their own wavelength | 3.75 pm; 7.6 pm |
| screening length; way an electron goes in one radian of the light | 6.9 pm; 11.7 pm |
| lowest level's width | 35 nm: the field is 0.5 T there, so there are no levels to speak of |
- From the face to the crossing there is one electron for each 31 × 31 pm. Step and depth are alike only 1.1 pm in.
- **The true answer is known in kind** (READ: arXiv 2202.03902, eq. 1, after Feibelman). Two complex lengths: d⊥, the
  middle of the charge that the light heaps up, and d∥, the middle of the change in current along the face. E along the
  face then jumps by −d⊥ times the slope along it of the jump in E across; H by −iω d∥ n × the jump in D along. *Second
  moments* come next, smaller by length over wavelength. With lines a mixed length must join them (deduced; I saw none
  in two searches). *Input:* how electrons and positives thin out, what holds them, field, warmth, last row, knocks.
- **How far can the loss move?** *Weak faces, anchors fast:* the light's field is down to some 1e-38 at 0.1 L from the
  face. A strong rub there costs 1e-75 per metre: **nothing.** *Anchors loose:* their sound gets there and shakes the
  gas. Any rub from 0.1 to 100 against the positives took at most 1.2e-6 and 7.4e-6 per metre (heavy layer). Scaled to
  their Γ-share, from a lighter one too, that is 3e-5 at most (estimate), **upwards.** Beside 0.028 it is 1 in 1,000.
  *[910: against the ions only. Against the room it is 4e-3, 7e-3: `GRIP-910.md`, 0.]*
- **The faces that count are at the gap** (C3). There the lowest level is 0.040 pm wide, the step 0.178. Moving the
  gas's edge in by 0.18 pm, or smearing it so, shifts q and the loss by 4 in 10,000 of themselves or less.
- *A smooth clean edge takes no light at all* (deduced): the wave is a ring, the next level is 7 MeV up, and within the
  level only an electron that drifts at light's pace could take it. Here it is 0.225 at most. *A lumpy edge does:* a
  skin of 0.18 pm adds 1.9 and 0.9 in 100 of what knocks in all the wall take. *Sign: up.*
- **One test:** sweep the rub at the weak faces from 0.1 to 100, against the positives, at Γ = 1e-8. If 0.0280 and
  0.0809 move by less than 1 in 100, no microscopic answer is needed there.
## 3. The bulk (B1 to B4)
- **60.51 % and 19.095 %: both right, as a force** (own sum over the waves; no width: 61.56 %). As a potential they are
  25.8 and 7.4. Our pages have 19 and 7.4 (`ELL-DIRECT-890.md`, 1). Far off 2/3 ℓ²/r², close by 4ℓ/(3πr): as ours.
- **The bound is right** (proved by hand, my own road, the 2 too). f and φ: how g spreads after heat's time s, in five
  and in eight. (1) With y = w/(a(1+|u|)) the spread of y is the same at every depth, so the two energies differ by
  (a/ℓ²)∫f′ y·∇φ and no more. (2) The mean of |y|² is **3** (exact; 1 for each wall). (3) Heat's law, ∫|slope|² ds ≤
  Var(g)/2, bounds first the slope φ gains along the walls, then the difference: **3/2 (a/ℓ)² Var(g)** at any time.
  (4) Potential and force are both means of that over time, with total 1, and heavy waves pull 4/3: hence **2.**
- *By numbers,* one and three walls, a/ℓ from 0.03 to 1: the difference is over nought at every distance, at most 0.16
  of the bound. *Small walls* (deduced; one wall at 0.003 agrees to 4 in 100): 2(a/ℓ)² times the sum of mr e^(−mr), so
  under 0.37 of the bound in potential, 0.54 in force. *Never less than five's* is exact in wave number only.
- **For us, in one line:** eight directions pull as five do, to 4e-33 times Var(g) (a/ℓ ≤ 4.5e-17), so
  `GRAVITY-853.md`'s limits on ℓ stand and no balance will show the walls.
- *Stuff where the walls cross* isn't in their class. Pinned there it pulls 0.3 to 0.6 of 2a²/r² more (r from ℓ to 10
  ℓ, a = 0.03 ℓ); some 1e-39 at 25 µm for us (estimate). *Open,* as they say: how walls and plane bend back.
- **M's words of 874: met, as far as the entry tells.** Four endless directions, closed shapes as comparison only, Φ as
  extra, 0.667 nm as an example. It is silent on the smoothed Ω and the bulk's fields. I haven't seen the paper. *[952:
  seen since. It takes 638's thin shape as its bulk, and the smoothed one as a comparison.]*
  *[2027-01-02, 959: endless inward only; outward every way ends at the top]*
## 4. Slips
*Ours,* `GRIP-869.md`, entry 8158629298: the stiff spring was from outside, and we didn't say what bears it; the
electrons' weight was left out (q up by 0.0003, 0.0002). *Theirs:* none found; "tensor excess" wants the word "force".

**For M, in plain words.** Our partner checked our spare light guide and asked if its thin edge needs a finer
theory. It would, but hardly any light gets there, so it doesn't matter. What matters is the thing that holds the walls'
heavy particles: by my sums it must weigh a lot, and nobody knows what it is. Their picture of the bulk now fits yours,
as far as they tell. They showed that our three walls hardly change gravity's pull, and I agree.
