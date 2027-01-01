# Do the metallic modes of the layered guide survive a strong field? (issue #7, entry 8156415562)

*[Item 1033, which light is meant here. Its sums use: X-rays led along a gap between two walls of charge, 5.11 keV a
quantum (quick electrons that are bent or stopped could make them; the page doesn't say who does); light in very strong
magnetic lines (made as any light; never measured in lines so strong). (`LIGHTKINDS-1033.md`)]*

*[A helper's page, 2026-12-28; one hand. The board worked the Hall part, the drift's current and the grip again by hand
and agrees; the rest was sent to the thread's other side to read.]* Script: `lemmas/metal_869.py` (N1 to N11; 9 wrong
versions, all caught; 10 s each; own code). It goes on from `RIM-869.md`, 5. No search. **Words.** *L* = 3.977e-10 m,
rates in c/L, light at w = 10.3 (5.11 keV), Bc = 4.414e9 T, b the field in Bc. *q* = k² − w², over nought for a held
wave. *Loss*: share of the power, per metre. *Pace*: how fast the electrons drift along the guide. *475, 1000*: the
thread's two walls.
*[Corrected by `GRIP-869.md`, 5: the even wall at 475 can't exist, for it needs fewer positives than none at one
place, so its rows fall. The greatest pushes are 2.93 and 12.96 N. The knocks were taken 35 and 7 times too few, and
the losses at a given rate 2 to 5 times too small. The walls turn the light back only if the positives are held
stiffly.]*

**The answer.** *As metal modes, no.* In this guide the light's electric field stands across the lines everywhere, and
electrons in their lowest level answer as a metal only along the lines. **But a held wave is left, of another kind: q =
0.028 to 0.052, not 0.159 and 0.107.** The same electrons, drifting sideways, can carry the walls' whole current, and
their drift turns the light back. At the thread's rate of knocks it loses 0.001 per metre (estimate), and leaks 0.006 at
most. *What grips those charges is open, and so is the true rate of knocks.*
## 0. What goes against it, first
1. **The grip.** Each charge must be held against 2.3 N (1000) or 10 N (475), by something that isn't electric. Nothing
   known does that. In sum 7.6e28 Pa on the inner wall, 1.5e28 on the outer: what the gap's layer had to bear anyway.
2. **The knocks.** nu = 2e-7 is put in, not worked out. Electrons that hit loose nuclei as they do with no field have
   0.026 to 0.056 (estimate, recalled formula), 1e5 times more. Then every wave here loses 60 to 500 per metre, the still
   metal 3e4, and the electrons slide across their wall in 2e-12 s. Not worked for the lowest level, or for a crystal.
3. **At 475 the electrons run at 0.999 c.** Fewer can't carry the current at all.
4. **The trip.** The record has no length for this guide. The nearest (READ, entry 8127270874, a ring with these lines):
   3.06e18 m for one swap at the largest ℓ. For 90 in 100 that allows some 7e-22 per metre. No loss on this page is near.
5. *Not worked:* shakes with lobes, the positives' own swing, whether the design can use light with E along the lines.
## 1. The thread's two modes (N1): both come out
- In the round, still metal, own steps: **q = 0.1593942 and 0.1073027, losses 0.28358 and 0.09142, skins 0.84 and 0.40
  pm.** Their thin branch ends at 0.763978, as they say, and 92.84 in 100 is left after a metre at 0.5.
- *What they took:* cold electrons that feel no field, spread evenly through both walls. **What that leaves out:**
- *Their true speed* (0.97, 0.99 c) and weight (4.2, 6.8), still with no field (N7): **1.2e8 and 5.6e7 per metre.** They
  cross 240 pm in one swing of the light and carry its energy off: the extreme anomalous skin effect.
- *A gas only as thick as the current* (N8): **1.4e6 and 1.6e6 per metre.** Light shakes it where its answer passes
  nought. Neither needs a knock. *So 0.28 and 0.09 hold for one case only: sharp-edged, cold, no field.*
## 2. What the electrons really are (N2), b = 93.7 at the inner wall's edge
- **475:** 4.03e37 per m³, one level filled, momentum 0.49 mc, 0.44 c along the lines, 107 pm in one swing of the light.
- **1000:** 1.79e38 per m³, one level filled, 2.17 mc, 0.91 c, 220 pm. *Magnetic length:* 0.040 pm for both.
- *The next level's floor* is at 7.0 MeV, 6.4 (or 5.8) over the topmost electron. More levels fill where b is under 10
  (or 27): the outer 0.28 (or 0.39) of the wall.
## 3. Their answer (N3: one loop, all pairs of levels, any wave number across)
- *Which way the light points* (exact): the lines run **round** only; the windings belong to the unseen fields. The
  current runs **along.** The guide's wave is a ring: electric field outward and along, magnetism on the lines. So its
  electric field is across the lines everywhere, and stays so: the lines turn with it.
- *At 475, full field:* **along the lines −1911** (a metal of rate 450). **Across: 1 + 2.5e-5. Mixed (Hall): 0.227,** 300
  times the vacuum's own 7e-4, which holds the wave when there is no gas. The mixed part is n·e/(ε₀wB).
- *Wave number:* at one skin it changes these by 6e-4 and 1e-3. So the answer is local while the field is strong. *Landau
  damping:* none, for a ring wave has no wave number along the lines at all.
- *Vacuum at 94 Bc:* index 1.00036 for the electric field across, 1.035 along.
## 4. What is left (N4 to N6)
| | q, light with and against the inner wall's current | loss at nu = 2e-7 (estimate) | leaks at most |
|---|---|---|---|
| E across, even gas, 475 | 0.0300, 0.0517 | 0.001, 0.0005 | 0.006 |
| E across, even gas, 1000 | 0.0277, 0.0497 | 0.001 | 1e-14 |
| E across, no gas, or both charges adrift | 0.0352 | | |
| **E along the lines,** 475 and 1000, best two | 5.55, 4.43 | 0.0033, 0.0025; 0.0018, 0.0014 | |
| E along, no gas: held by the vacuum's own pull | 6.15, 4.88 | | |
- **Why the wave across is held** (exact for tied electrons): a drift that carries the current has the mixed answer
  (slope of ln xB)/(k × pace), over 1 in the outer 0.3 of the wall even at c. The light falls off as B^(1/pace). *So it
  never gets to where the field is weak* and electrons wander: hence the tiny leaks.
- *A second road* (N5), the electrons' motion in time: same waves to 1e-6. Ring-shaped shakes don't grow.
- *The plain part across,* at its most, adds 0.001 to 0.002 to q. *E along the lines* is a true metal wave.
## 5. Can such electrons carry the current? Yes, by drift (N9)
- An electron in its lowest level drifts sideways at F/(eB) when pushed with F. Hold a wall against the lines' push, and
  that push gives just the current needed (exact). **Pace: 0.999 c at 475, 0.225 c at 1000.** Two ways to push:
- *On the positives:* they stay, the electrons don't, and a field E = pace × cB stands in the wall, 1.8e19 V/m at 1000,
  nought at both faces. It presses with 1.5e27 Pa at 1000, 2.9e28 at 475: 1 and 19 in 100 of the budget. *It fits.*
- *On the electrons themselves:* then no such field is needed. *Positives that feel only electric forces* drift along
  with the electrons, and the current is gone.
- *A third way:* a dense gas in the core, 6.8e40 electrons per m³ at 25 MeV, pushes back by itself and so carries it
  (`RIM-822.md`, 1). Its nuclei would weigh 300 times the lines (estimate). Light not worked.
- **This is the middle way beside the 24 GeV stream.** Those electrons circle too slowly (1 keV) to be tied, so they
  block light by the plain rule, Ωₚ ≥ 2.2 against 0.76. Tied ones may be many: they turn it back, but don't soak it up.
## 6. The board's first sums, and the thread's others
- *Right:* one level, 0.5 mc, 7 MeV, 0.04 pm; metal along the lines only; no Landau damping, nor anomalous skin there.
- **Wrong:** (a) the lines don't run along. (b) Across them the gas isn't glass of 1 + 1e-3: the plain part is 40 times
  less, the mixed part 200 times more. (c) So the light doesn't go straight through. (d) A gas in its lowest level can
  carry the current, by drift. (e) The sheets are 1 L wide, not 0.1. *`RIM-869.md`, 5:* its bound current stands; its
  rule for "any charged stream" holds for untied charges only.
- *The thread's:* 1.35863% at 38b comes out, and their end-point argument holds. 38 comes out. **The critical share is
  0.001603, as they say** (`rim_869.py` run on steps of 0.005 to 0.00125; our 0.0017 was a coarse grid). 36: not checked.

**For M, in plain words.** Would light still run through our spare guide if its walls were full of electrons? Not the way
our partner worked it out, because the strong magnetism ties the electrons to its lines. But the light is still held, in
another way. And the tied electrons can carry the walls' current after all, by drifting sideways. Two things stay open:
what grips them, and how often they bump into things. Real bumps could spoil it.
