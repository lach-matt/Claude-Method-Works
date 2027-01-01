# Both walls let go: the cubic sign, two ways; and what a stretch does to the anchor's sound (8174411802, 8174716199)

*[Item 1033, which light is meant here. Its sums use: X-rays led along a gap between two walls of charge, 5.11 keV a
quantum (quick electrons that are bent or stopped could make them; the page doesn't say who does).
(`LIGHTKINDS-1033.md`)]*

*[A helper's page, 2026-12-29; one hand. No second reader yet.]* Script: `lemmas/grip_946.py` (13 checks, 19 wrong
versions, all caught; 30 s, 10 s). Guide, vacuum and anchor are `grip_916.py`'s, `grip_906.py`'s, `grip_910.py`'s; all
else is new. Their paper isn't here: I checked the entries. **Words.** *L* = 3.977e-10 m, rates in c/L, lines in Bc/μ0,
stiffness in U0 = Bc²/μ0, costs in their common units. *k*: how fast a bend winds; under nought it winds as the lines do.
*x*: distance from the axis; *h*: the ring field, round the guide; *Z*: lines along it. *Tie*: spring between a wall's
face and a filling, U0/L. *Slip*: a wall sliding out of its weak edge. Computed unless marked.

**The answer.** *The cubic term is right, sign and factor,* by two roads that share nothing. **Stretching their anchor
changes its sound across the gap by one new number, l (C112 = 2l), and by nothing else that counts:** *yes, it needs a
third-order constant of its own, and none of their inputs gives it.* Every figure of theirs that comes with its inputs is
right. *But 1.350 isn't enough:* that is for endless bends; the worst length asks 20.
## 0. What goes against it, first
1. **Of us, `GRIP-916.md`, 3:** "over nought from 26.9 Bc" holds only if the lines outside come along. *Let the walls
   slip and a long bend with k under nought gains at 60 too:* k² times the ends' push.
2. **Of both, at 43.47:** the slip must be thinner than 12.0 pm at kL = −0.05, 4.6 pm at −0.01, or nothing is gained.
   *Ions follow the lines only down to 17 pm.* So this bend, and any cure in the walls, rests on a law that ends there.
3. **Of them:** no known surface has 60.74 nΩ at this light, let alone 40 (4). *I can't rebuild 91.30, 90.00, 77.77:*
   tie, inertia, the well's depth aren't given. *[948: they are given now; I get 91.52, not 91.302: `GRIP-948.md`, 3.
   952: settled, 91.302 is right for their walls.]*
4. *Not worked:* light in the turned walls; the ends; more ripples with a filling. arXiv and NIST wouldn't open here;
   what I have from there is marked *extract* (a search's own words).
## 1. Their first question: the cubic sign (A1, A2, A4)
**W = −k² ∫x h² dx + 2k³ ∫x² h Z dx + rest, and the rest is of order k⁴.** At 43.47: 423,647; 217,692; 1.906e8 by hand.
- **First road, by hand.** *Walls:* the known form for one ripple gives −k² x h² + 2k³ x² h Z before k⁴. *Gap, lines g
  along it:* ψ0 = −C/x + kgx (C = 718.7) meets both moved faces exactly. Its end terms cancel the walls' own, and −k²
  ∫xψ0² is left: −k² ∫x h² + 2k³ ∫x² h g. *The k² of the operator moves ψ by k², and the cost by its square:* k⁴. The
  logs there are of the two radii, not of k.
- **By numbers,** least cost over all shapes, three biases, kL from −0.005 to −0.0006: what is left after the first term,
  over the second, runs straight to 0.998, 1.000, 1.000. *The gap alone, both signs of k: right to 2 in a million.*
- **Second road: push and twist only.** The guide pushes its ends with 3.26451 TN and twists them with 1334.41 N m (2π
  ∫x² h Z). Their frame: d1′·d2 = +ξ²κ³/2, *right, sign and factor* (numbers to 1e-7). A filling with F = 3.26451 TN and
  M = −1334.41 N m adds ξ²(Fκ² + Mκ³)/2 and *cancels both terms to the last digit.* **So the two roads agree.**
- **For k over nought there is no place to slip:** both walls drag the lines outside, +6.9e5 k² at 43.47. *Reach:* there
  k⁴ beats k³ from kL = −0.0023 on (1.1 μm long). At −0.05 the two terms give −1114; true is −445.
- **"Leading tension = 3.26451 TN": right.** A string's pull costs Tk²ξ²/2, the ends' push gains as much. *Without the
  twist the cubic term asks for a bit more:* 3.2665 TN at 43.47, 3.588 at 60. 98 GPa needs 33 m² for that; in the gap
  it's 3.3e28 Pa.
## 2. Both walls free (A3, A5, C1 to C3)
- **3463.11, −3722.76, 3685.07, −297.34: all right.** With no width of slip −445. Rate 0.00106 at most. *Weight only
  slows it* (29,084 times: 9e-6); *a spring on the width can't feel equal motion* (exact). **Right.**
- **Slip of fourth order: right. 1.350: right, 1.3496 by mine,** *if* the filling is a solid of their anchor's shear all
  across the gap (stretch modulus twice that), tied to both faces. Its own bending is 28 times the lines' k⁴; without it
  the ties would need 40.2. *The entry doesn't say.*

| what fills the gap | what it asks |
|---|---|
| **their solid, stretched and twisted** | ties: 1.35 for endless bends, 3.0 at −0.01, 19.6 at −0.05, **20 at the worst (−0.056)** *[948: with no slip width; 12.9 at half-width 0.005 L.]* |
| the same, not stretched | firm ties, and still no bend longer than 283 nm is held (kL under 0.0088); at −0.05 shear over 3,937 |
| a neutral field where every slope costs | firm ties, and 2,107 for all lengths (992 at −0.05) |
- *20 is 1.1e7 N/m an ion,* a five-millionth of their old 5.56e13: "strong contact" is cheap beside that. Our 245 U0
  (`GRIP-916.md`, 4) was for 60 Bc.
- **At 43.47 a trace is enough in the walls:** any solid there from 1e-6 U0 on (1.5e19 Pa) stops the slip, and without
  slip every bend tried costs. A crystal of carbon nuclei as dense would have 0.0095 (*extract:* 0.1194 n Z²e²/a); bare
  protons wouldn't freeze (3.8 where it takes some 100, recalled). *Against it:* 0, 2.
## 3. Their second question: the stretch (D1)
- **0.627 in 100: right** *[948: 0.6286 by their law, whose pull is x − 1/x.]* (0.6266: 3.26451 TN over the gap at
  modulus 2 × 168103 U0). The stress is 3.3e17 times 98 GPa.
- **Straight across the pull** (e the stretch, ν the pulling-in; known law, own derivation):
  ρ0 W² = λ + 2μ + 2e [ l(1 − 2ν) − 2νm − ν(λ + 2μ) ]. **With λ = 0: 2μ + 2l e.** *Stress, shape, m, n drop out.*
- **On the tilt** (the sound runs off straight by (k_z/k)² = 0.0067): + (4m + 6μ) × 0.0067 e. Only there do stress, shape
  and m come in; n never does. The twist does nothing at first order.
- **By size.** 1064 radians of sound cross the gap; ring to ring is 0.59 in 100 of weight. *Usual constants* (*extract:*
  steels, l = −46 to −461 GPa, so C112/C11 = −0.33 to −3.3, a rail steel −1.8; diamond some −2): the modulus is off by
  1.1 in 100, **the sound by 6.0 radians (1.1 to 11), two rings.** With all three taken as nought: 0.11. *Their own test
  step, 0.15 in 100 of weight, is 0.80 radians and costs 12 points of 90.*
- **So l/μ has to be known to 0.24,** or 90.00 can't be told from 77.77. λ and μ don't give it; l = 0 is a choice. *And
  in any known solid none of this has a meaning here:* waves of 20 and 14 pm are ten times shorter than the step between
  atoms.
## 4. The light (B1 to B4)
- **1.0015:** ours is 131.7, 207.2 with the step carried on to nought (130, 205: a finite one). *It is a ring's flank:* a
  millionth more weight is 2.4 in 100 more loss. Theirs lie 0.24, 0.24 and −0.33, −0.92 millionths off. **Both sets agree
  with ours; n = 3072 is enough for that.** *Brake against the room in both, by their words;* against the ions it moves
  by 1e-5 of itself, so that isn't what sets B134 and B141 apart.
- **0.25993678 Rs/Z0: right to every digit** (own ring wave, one loop; plain shape 0.2592). 60.74 nΩ, 0.24319: right.
- **Is 60.74 nΩ near anything real? No.** *Best cavities:* 0.63 nΩ at 1.3 GHz (*extract:* arXiv 1907.00147). They live on
  pairs bound by 3 meV; this light has 1.7 million times that, so a superconductor is plain metal to it. *The best plain
  mirror I can work out,* smooth beryllium: 1.1 mΩ (estimate; its absorption an *extract*), 18,000 times too much.
- *Our older walls, read as one Rs* (estimates, `GRIP-869.md`): loose nuclei 7.5, 13 mΩ; a cold held crystal 46 nΩ with
  the current, 35 μΩ against. 60.74 is a rub of 1.7e-5, 2.4e-5: *the same ask as the old 2e-5.*
- **Moving walls:** 40 nΩ alone leaves 93.30, so theirs lose 0.022 per metre more. *Plausible:* at Γ = 1e-11 a ring costs
  over 0.1 per metre at only 0.4 in 100 of all weights. *Hypothetical by their own word:* the well (25.23 fm; ions stand
  178 fm apart, a proton's least swing is 13 fm).
*For our record:* `GRIP-946.tsv`, 12 sentences: 7 stand, 3 get a number or a limit, 1 is mended (0, 1), 1 is answered.

**For M, in plain words.** Our partner asked two things. First, whether a sign in their sum for how the guide buckles is
right. It is; I found it twice, once from the magnetic lines, once from nothing but how hard the guide pushes and twists
its ends. They now hold it with a stretched and twisted filling. That works, if it is fixed to the walls firmly enough,
some fifteen times firmer than they say. Second, whether stretching the filling spoils their sum for the light. It does:
the stretch shifts the filling's own ringing by about two whole steps, and nobody can say how far without one more
property of a stuff nobody has. The mirrors they need are also far better than any known at such light. I'd mend one
sentence of ours.
