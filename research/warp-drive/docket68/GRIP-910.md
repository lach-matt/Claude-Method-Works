# An anchor that rings, the bulk as the tie, and lines that take the push away (issue #7, 8167942643, 8168548800)

*[Item 1033, which light is meant here. Its sums use: X-rays led along a gap between two walls of charge, 5.11 keV a
quantum (quick electrons that are bent or stopped could make them; the page doesn't say who does); a magnet's lines
(charge that moves, and spin; no light on its way). (`LIGHTKINDS-1033.md`)]*

*[A helper's page, 2026-12-29; one hand. No second reader yet.]* Script: `lemmas/grip_910.py` (14 checks, 17 wrong
versions, all caught; 33 s, 37 s). Light and electrons are `grip_906.py`'s; all else is new. No search. **Words.** *L* =
3.977e-10 m, rates in c/L, light at 10.3 (5.11 keV). *q* = k² − w². *Anchor*: the layer the ions are tied to. *γ, Γ, ν*:
rub of tie, anchor, electrons. *Budget*: 1.53e29 Pa. *Sheet*: our plane. *w*: the three short ways, where the walls reach
*a*. Pairs: light with, against the inner wall's current (1, 2); smallest, largest ℓ (3, 4). Computed unless marked.

**The answer.** *Every number of both entries comes out.* **But their anchor rings:** its loss, 0.57, runs from 0.4 to
over 100 when its weight is off by 2 in 1,000. **A width? Yes,** and with it their tie stays stiff. **A stiffness on the
sheet? The leak's own,** weak and not where they need it. *Nothing in our map ties a laboratory's ions along the guide.*
**A force against the push on the ions? No magnetic field gives one. But plain lines along the core take the push away
altogether, current kept.** *The load isn't gone, it moves out:* 270 m³ of holder for each metre of guide.
## 0. What goes against it, first
1. *Of us:* `GRIP-906.md` gave "3e-5 at most" at the weak faces. **That is for ν against the ions.** Against the room:
   4e-3, 7e-3: 16, 9 in 100 of 0.0280, 0.0809, so our test there fails. Against the ions it passes, 3 in 10,000.
2. **No field of the record has a direction along the guide,** as their tie needs. Ours are plain numbers at each place,
   or gravity. What they do to ions is stated for the heavy one only; "gravity-strong" below is my assumption.
3. **The turned lines (5) aren't shown steady.** A twisted bundle buckles beyond some 19 nm (known limit, recalled).
   *[916: wrong for this guide. A lone bundle does from 35 nm; and a return current that ends the ring field needs at
   least 43.47 Bc outside. With that much, and the return wall held, no bend tried gains: `GRIP-916.md`, 0, 3.]*
4. Sums on the bulk take 638's shape as *one arrangement, held fixed for the sum* (3, last line).
## 1. The moving anchor (A1, A2, A5)
| | theirs | ours |
|---|---|---|
| q | 0.032920904, 0.065005799 | 0.032921, 0.065006 |
| loss per metre; of it the tie; the anchor | 0.57268, 0.96298; 0.02250, 0.07195; 0.55018, 0.89102 | 0.5726, 0.9628; 0.02250, 0.07194; 0.5500, 0.8905 |
| weight; paces | 29083 protons each, 7.804e32 J/m³; 0.05779, 0.08173 | the same |
- **5,101 budgets of weight.** It isn't a push, so nothing bears it. *It has to be there:* 8.7e15 kg/m³, **1.07 kg per
  metre,** and it fills the light's gap, dark to light. As cold neutrons it would push with 13 budgets. Its shear is 17.
- **It rings.** Its shear wave is 14 pm long and crosses some 5,500 times before Γ stills it:

| anchor's weight | × 0.9992 | × 1 | × 1.001 | × 1.0015 | × 1.0036 | no echo (Γ = 0.1) |
|---|---|---|---|---|---|---|
| loss per metre | 0.46, 0.77 | 0.573, 0.963 | 2.9, 4.7 | **130, 205** *[946: 131.7, 207.2 with the step carried on to nought; a millionth more weight is 2.4 in 100 more loss.]* | 0.41, 0.71 | **5.2e3, 8.5e3** |
- 0.15 in 100 of weight is 3 pm of thickness. The peaks come every 0.5 in 100. *An anchor uneven by that loses about as
  much as one with no echo* (estimate). **So 0.57 asks for a layer even to some 0.05 in 100.**
## 2. The sweep (A3, A4)
- **To 0.57704, 0.97026: right, if ν brakes against the room** (+0.00435, +0.00727). Knocks hand their push to the ions,
  and then it's +7e-6, +5e-6. *They should say which.* *[946: against the room, they say (entry 8174411802).]*
- **2e-5 through the walls: right** (+0.1257, +0.0891), **and it is the first-order sum** (+0.1258, +0.0887). Per unit of
  rub: 6,290 a metre for light with, nearly all in the outer wall; 4,430 against, in the inner.
- **Our knocks stand.** With loose nuclei's own rub (1.84 outer, 4.60 inner) that sum gives 1.2e4, 2.1e4; we had 1.3e4,
  2.2e4. Their 2e-5 is one loose nucleus in 92,000 or 230,000. A cold crystal's 0.08, 60 are 1.3e-5, 0.014 of rub.
## 3. A field of the bulk as the tie (B1, B2, B4, C2)
- **6Mc²/(Dℓ): right** (by hand and by numbers). The field is nought on the sheet, X its signed mean over |z| ≤ D, M its
  whole weight per ion. Weight per depth goes as (1+|z|/ℓ)⁻³. *ℓ is used rightly:* the walls of 638 sum in as 2a³/15.
- **The newer 2 tanh v sech²v and ℓt/(3L²): right by our 660** (exact). There the sine of the field's angle is tanh(z/t),
  its cos² sech²; shift that in depth, and the weight is their own. So D = 2t. *It answers a shift across the depth, not
  along the guide,* as they say themselves.
- **It is a spring, not an anchor:** the heavy layer and its ringing stay.
- **No waves shed into it for q > 0: right** (exact; even guide, small light), for gravity's held and loose waves and the
  leak field too: at its leak, 2.58, its waves' weight² along us starts at nought. Under 0.86 that would fail.
- **O(h): right for three short ways.** *One* keeps 0.78 of the stiffness (D = a), *two* lose it slowly, *three* as
  h. **New:** the compliance grows only by the factor 1 + 0.010 a³/(h t²) (by hand; numbers to 3 in 100).
- *And with the bulk all motion?* A law with squares only answers alike, whatever swings in it (exact). It stands.
## 4. A width, or a stiffness on the sheet? (B2, B3, B5)
| of our map | what it gives | size | on ions in a laboratory? |
|---|---|---|---|
| **heavy field** (659, 660) | *width across the depth* | t = 1.8e-22; 2.2e-20 m at strength one, 1e-19 at most | holds them to the sheet, alike all along: **no push along the guide** (exact) |
| **walls** (638, 754) | *width along w,* if made of fields: 0.4 to 0.8 a a side | a = 0.9 to 3.4e-26; 2.1 to 8.4e-25 m | matter sits where they cross (807); its holder isn't worked |
| **grain of the eight** | no width is finer | 0.3 to 0.6 a | – |
| **leak field** (649, 660) | ***stiffness on the sheet,*** 3.4 Mc²/ℓ² for a field alike on both sides, nought for an odd one | 3e-13; 2e-15 of 3Mc²/(ℓt) | not stated |
| gravity's own term (650) | the same kind; nought since 654 | 0 | – |
- **So their caveat doesn't bite us:** the tie is softer by 3e-8 at most, by half only at h = 1.2e-35 m, under a Planck
  length. *The leak's term is no cure by itself:* it lies all along w, so a ball gets round it, O(h) again.
- **The price:** 5.56e13 N/m asks M = 1.5e-8; 0.029 protons (14 eV; 27 MeV). Cheap, but nothing we have gives M.
- **By gravity's strength** (estimate, the depth's extra in): 2e-18; 2e-14 N/m at the ions' spacing, 3e-9; 5e-5 if the
  anchor's lumps are as small as a proton. **Short by 2e22; 1e18 at best.**
## 5. The newer entry: the bound, and a force against the push (C1, C3, C4)
- **The bound is right** (exact: ∫f dr = −[σ_r] − ∫(σ_r − σ_φ)dr/r). So are 7.5623e28 Pa (inward), 3.3186e28, 2.96e-18.
  *For this push's own shape S is 3.61e28.* The outer wall: 1.467e28 outward, S over 6.9e27.
- **Can magnetism push the ions the other way? No** (exact). It does nothing to a charge that stays put. Their push is
  *electric:* the field that lets electrons drift across the lines. Let the ions drift along, and 6 in 100 of the current
  is left at most. *All pushes on a wall add up to the change in the lines' own from face to face, whoever makes them*
  (exact).
- **676's can't either:** the bulk's magnetic filling keeps light's lines on the sheet, a push across the depth; and
  lines through the bulk are refused (675).
- **What does it: plain lines along the core,** 98.7 Bc = 4.36e11 T, 7.6e28 Pa, turning into the ring field in the wall.
  Then the current runs *along* the lines, lengthwise as much as before at each place. No drift, no electric field, **no
  push on any ion** (exact; numbers to 2e-9). It asks a part round the guide, 3.5e17 A/m, by the same electrons, pace
  0.28 at most, and 2.3e9 least poles at each end, or lines that come back outside. *The gas's own 1.5e27 Pa* takes 1 in
  100 more. In the outer wall the lines must turn right round, and the ring field runs on outside.
- **A field can't hold itself** (exact). The round load, 4.0e12 N a metre, only moves out. 98 GPa bears 496 T, which the
  ring field of 6.3e9 A has 2.5 m out. Till there it holds 7.9e13 J per metre: **at least 270 m³, 940 t of diamond, for
  each metre.** A core field 1 in 100 off leaves 1.5e27 Pa on the wall, unless it settles by itself.
- *Not worked:* the buckling (0.3), the ends, and the light. By its old shape it sees lines turned by 2° on average. *The
  stiff tie is still needed* for the light's own shaking of the ions.

**For M, in plain words.** Our partner's sums are right. But the heavy layer they added rings like a bell: a hair
heavier, and the light is lost. Your bulk gives their spring a thickness, not a grip on ordinary matter: a pull like
gravity's is a billion billion times too weak. The push on the heavy particles can be taken away with plain magnetic
lines down the middle. Something far outside must still bear the load: hundreds of tons for each metre.
